"""Write the search page: one HTML file, data inside, nothing fetched.

Two versions come from the same template:
  desk      every unit in the inventory, plus the type history of any past DIN
  hospital  only units that can be offered today
Neither may hold anything but the DIN to identify a donor (SOP 6.1), so donors
become positions in a list ordered by DIN, and the finished file is searched
for donor numbers and phone numbers before it is released.
"""
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from . import config as cfg
from .load import StopBuild

TEMPLATE = Path(__file__).with_name("template.html")


def make_data(db_path, hospital):
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    info = dict(tuple(r) for r in db.execute("SELECT item, value FROM build_info"))
    as_of = info["shelf as of close of business"]
    keys = list(cfg.ANTIGENS)
    ag_ix = {a: i for i, a in enumerate(keys)}
    mk = list(cfg.MARKERS)
    mk_ix = {m: i for i, m in enumerate(mk)}

    units = [dict(r) for r in db.execute("SELECT * FROM unit ORDER BY din, container")]
    if hospital:
        units = [u for u in units if u["status"] == "AVAILABLE" and not u["hold"] and u["expires_use"] > as_of]
    donations = [dict(r) for r in db.execute("SELECT din, donor_no FROM donation ORDER BY din")]
    wanted = {u["donor_no"] for u in units} if hospital else {d["donor_no"] for d in donations}
    order = {}
    for d in donations:
        if d["donor_no"] in wanted:
            order.setdefault(d["donor_no"], len(order))

    texts, text_ix = [""], {"": 0}

    def t(text):
        text = text or ""
        if text not in text_ix:
            text_ix[text] = len(texts)
            texts.append(text)
        return text_ix[text]

    people = [{"s": ["N"] * len(keys), "w": {}, "r": [], "g": []} for _ in order]
    for r in db.execute("SELECT * FROM antigen_status"):
        if r["donor_no"] in order and (r["status"] != cfg.NOT_TYPED or r["explanation"]):
            p = people[order[r["donor_no"]]]
            p["s"][ag_ix[r["antigen"]]] = cfg.STATUS_CODE[r["status"]]
            p["w"][ag_ix[r["antigen"]]] = [t(r["reason"]), t(r["explanation"])]
    calls = defaultdict(dict)
    for r in db.execute("SELECT plate, well, marker, as_exported, cdna_call FROM array_call"):
        calls[f"{r['plate']} {r['well']}"][r["marker"]] = (r["as_exported"], r["cdna_call"])
    suites = {r["plate"]: r["suite"] for r in db.execute("SELECT plate, suite FROM array_plate")}
    arrays = {}
    for r in db.execute("SELECT * FROM determination ORDER BY test_date, id"):
        if r["donor_no"] not in order or (hospital and not r["counted"]):
            continue
        p, a = people[order[r["donor_no"]]], ag_ix[r["antigen"]]
        code = {"neg": "n", "pos": "p", "weak": "w"}.get(r["result"], "-")
        if r["kind"] == "serology":
            p["r"].append([a, r["reported"], r["method"], r["test_date"], r["din"], code, t(r["why_not_counted"])])
        else:
            ref = r["source_ref"]
            if ref not in arrays:
                got = calls[ref]
                arrays[ref] = g = {"d": r["din"], "p": ref, "t": r["test_date"], "v": suites[ref.split()[0]],
                                   "x": [got[m][0] for m in mk], "c": [got[m][1] or "" for m in mk],
                                   "q": ["-"] * len(keys), "y": 0}
                p["g"].append(g)
            arrays[ref]["q"][a] = code
            if r["why_not_counted"] and r["why_not_counted"] != "no prediction possible":
                arrays[ref]["y"] = t(r["why_not_counted"])
    for p in people:
        p["s"] = "".join(p["s"])
        for g in p["g"]:
            g["q"], g["x"], g["c"] = "".join(g["q"]), " ".join(g["x"]), " ".join(c or "nc" for c in g["c"])
    data = {
        "asOf": as_of, "built": info["built"], "hospital": hospital, "text": texts,
        "antigens": [[a, v[0], v[1], v[2], [mk_ix[m] for m in v[3]]] for a, v in cfg.ANTIGENS.items()],
        "markers": [list(cfg.MARKERS[m]) for m in mk],
        "minus": [int(cfg.GENE_STRAND[cfg.MARKERS[m][0]] == "-") for m in mk],
        "units": [[u["din"], u["container"], u["product"], u["abo"], u["rh"], u["collected"], u["expires_label"],
                   u["irradiated"], u["expires_use"], u["volume_ml"], u["status"], u["location"], u["frozen"],
                   u["hold"], order[u["donor_no"]]] for u in units],
        "people": people,
        "dins": {} if hospital else {d["din"]: order[d["donor_no"]] for d in donations},
    }
    db.close()
    return data


def write_page(db_path, out_path, hospital, forbidden):
    data = json.dumps(make_data(db_path, hospital), separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", data)
    # Last gate: no donor number and no phone number anywhere in the file.
    leaks = (set(re.findall(r"[A-Z]\d{6}(?!\d)", html)) & forbidden) | set(re.findall(r"\b\d{3}-\d{3}-\d{4}\b", html))
    if leaks:
        raise StopBuild(f"{len(leaks)} donor identifiers found in {Path(out_path).name}; page not released")
    Path(out_path).write_text(html, encoding="utf-8")
    return len(html)
