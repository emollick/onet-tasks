#!/usr/bin/env python3
"""Check a CPF and reissue list against SEI-ICD-0042 Rev C. Shares no code with sr2_calibrate.py.

Run:  python3 check_outputs.py <inputs folder> <output folder> <cpf version, e.g. 2.0> <last second, e.g. 2026-12-31T23:59:59Z>
"""
import sys, json, csv, datetime as dt
from pathlib import Path
import openpyxl

inp, out, ver, last = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
P = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")
old = json.loads((inp / "sr2_cpf_v1.2.json").read_text()); new = json.loads((out / f"sr2_cpf_v{ver}.json").read_text(encoding="utf-8"))
BN = ["B", "G", "R", "RE", "N"]; fails = 0
def check(name, ok, note=""):
    global fails; fails += not ok; print(("ok    " if ok else "FAIL  ") + name, note)

check("top-level fields", list(new) == ["sensor", "cpf_version", "issued", "author", "esun_W_m2_um", "epochs"])
check("version, ISO issue date", new["cpf_version"] == ver and bool(dt.date.fromisoformat(new["issued"])))
check("ESUN unchanged", new["esun_W_m2_um"] == old["esun_W_m2_um"])
E = new["epochs"]
check("1 to 8 epochs", 1 <= len(E) <= 8, f"({len(E)})")
check("coverage", E[0]["start"] == "2025-10-15T00:00:00Z" and E[-1]["end"] == last)
check("each epoch starts 1 s after the last ends", all((P(b["start"]) - P(a["end"])).total_seconds() == 1 for a, b in zip(E, E[1:])))
check("all bands, four numbers each", all(list(e["bands"]) == BN and all(set(v) == {"K0", "K1_per_day", "dark_bias", "dark_rate"} and all(isinstance(x, (int, float)) for x in v.values()) for v in e["bands"].values()) for e in E))
ws = openpyxl.load_workbook(inp / "sr2_ops_log.xlsx")["events"]
log = {str(r[0])[:16]: r[2] for r in ws.iter_rows(min_row=2, values_only=True)}
for a, b in zip(E, E[1:]):
    n = (P(b["start"]) - P(a["start"])).total_seconds() / 86400
    step = {k: 100 * (b["bands"][k]["K0"] / (a["bands"][k]["K0"] + a["bands"][k]["K1_per_day"] * n) - 1) for k in BN}
    ev = log.get(b["start"][:16].replace("T", " "))
    check(f"K step at {b['start']}", max(map(abs, step.values())) <= 0.3 or ev is not None, " ".join(f"{k} {v:+.2f}%" for k, v in step.items()) + (f" | log: {ev}" if ev else " | no event"))

def rho(cpf, r, k):       # reflectance without the factors common to both files
    t = P(r["acquired_utc"]); x = float(r["tdi"]) * float(r["t_line_ms"])
    e = next((e for e in cpf["epochs"] if P(e["start"]) <= t <= P(e["end"])), None); p = e["bands"][k]
    return (float(r["q_med_" + k]) - p["dark_bias"] - p["dark_rate"] * x) / (p["K0"] + p["K1_per_day"] * (t - P(e["start"])).total_seconds() / 86400)
arch = list(csv.DictReader(open(inp / "archive_deliveries.csv"))); lst = list(csv.DictReader(open(out / "reissue_list.csv"))); bad = []
for r, l in zip(arch, lst):
    ch = {k: 100 * (rho(new, r, k) / rho(old, r, k) - 1) for k in BN if r["q_med_" + k]}
    w = max(ch, key=lambda k: abs(ch[k]))
    if (l["order_id"], l["reissue"], l["band"]) != (r["order_id"], "Y" if abs(ch[w]) > 3 else "N", w) or abs(float(l["largest_change_pct"]) - ch[w]) > 0.0051: bad.append(r["order_id"])
check("every order listed once, in order", [r["order_id"] for r in arch] == [l["order_id"] for l in lst], f"({len(lst)})")
check("reissue list recomputed from the files", not bad, str(bad) if bad else f"({sum(l['reissue']=='Y' for l in lst)} Y, {sum(l['reissue']=='N' for l in lst)} N)")
print("ALL CHECKS PASSED" if not fails else f"{fails} FAILED"); sys.exit(bool(fails))
