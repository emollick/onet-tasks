#!/usr/bin/env python3
"""
tap_counts.py: sulfate reducers, methanogens and other sulfide makers per mL, g or cm2,
one row per tap per round, with the change from the round before.

HOW TO RUN (needs Python 3.9+ and pandas)

    python tap_counts.py --db sbm_lab.sqlite --client PBM --rounds Q3-25 Q4-25 Q1-26 --out PBM.csv
    python tap_counts.py --db sbm_lab.sqlite --client CBR --rounds Q4-25 Q1-26       --out CBR.csv

  --client   three-letter client code, as in the client table
  --rounds   one or more round codes, or "all" for every quarterly round. Special trips
             (SLUG-PRE, SLUG-POST) work too. The round before is found in the database, so you
             can ask for one round and still get its change.
  --bugs     the bug list  (default: bug_list.csv next to this script)
  --tags     client tag changes  (default: tap_tags.csv next to this script). Add a line here
             whenever a client re-tags a tap, or the script will treat it as a new tap.

The database is opened read-only. The rules and the columns are explained in README.md.
Read what it prints: it lists the tenfold rises, the ones it could not call, and anything odd.
"""
import argparse
import math
import sqlite3
import sys
from pathlib import Path

import pandas as pd

# ---- Rules. SOP-07 covers the plate limits and the per-unit formula. The rest are our judgment. ----
TENFOLD = 10.0
SLOPE_OK = (-3.6, -3.1)         # SOP-07 3.3
R2_OK = 0.990                   # SOP-07 3.3
CURVE_TOP, CURVE_BOTTOM = 1e7, 10   # copies per well, SOP-07 3.3
IPC_SHIFT_MAX = 1.0             # Cq later than the no-template wells = inhibited well, dropped
BLANK_MARGIN = 10               # a sample must read 10x its extraction blank to be called a number
WARM_C = 10                     # unpreserved sample warmer than this on receipt is rejected
LATE_H = 72                     # unpreserved sample older than this on receipt is rejected
TAXONOMY = ["SBM_2025b", "SILVA_132"]   # newest first; the older one fills in ASVs never re-classified
ARCHAEA_BLIND = {"27F/519R"}    # 16S primer sets that do not amplify archaea
ARCHAEA_MINOR = 0.10            # archaea under this share of a group can be ignored
HOT_TAP_C = 45                  # archaea that make sulfide live above this
FEW_READS = 10

GROUPS = {"srb": "SRB", "methanogen": "METHANOGEN", "other_sulfide": "OTHER_SULFIDE"}
LABEL = {"srb": "sulfate reducers", "methanogen": "methanogens", "other_sulfide": "other sulfide makers"}
GENE = {"srb": "dsrA", "methanogen": "mcrA"}    # gene assay that can stand in for 16S


def die(msg):
    sys.exit("ERROR: " + msg)


def num(x):
    """Three significant figures, as a number."""
    if x is None or pd.isna(x):
        return None
    if x == 0:
        return 0
    r = round(x, 2 - int(math.floor(math.log10(abs(x)))))
    return int(r) if r >= 100 else r


def txt(x):
    return f"{num(x):,}"


# ---------------------------------------------------------------- reading
def open_db(path):
    path = Path(path)
    if not path.is_file():
        die(f"no database at {path}")
    con = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    con.execute("PRAGMA query_only = ON")
    return con


def load_bugs(path):
    bugs = pd.read_csv(path, dtype=str, keep_default_na=False)
    bad = set(bugs["group"]) - set(GROUPS.values()) - {"NOT_COUNTED"}
    if bad:
        die(f"{path}: unknown group {sorted(bad)}")
    dup = bugs[bugs.duplicated(["rank", "name"])]
    if len(dup):
        die(f"{path}: listed twice: {', '.join(dup['name'])}")
    return {(r.rank, r.name.lower()): r.group for r in bugs.itertuples(index=False)}


def load_tags(path, client):
    """-> {old tag: current tag} for re-tags of the same tap, {tag: note} for taps that moved."""
    same, old_note, new_note = {}, {}, {}
    if path and Path(path).is_file():
        t = pd.read_csv(path, dtype=str, keep_default_na=False)
        for r in t[t.client_code == client].itertuples(index=False):
            if r.same_spot.strip().lower() == "yes":
                same[r.old_tag] = r.current_tag
            else:
                old_note[r.old_tag] = f"tap gone, see {r.current_tag}. {r.note}"
                new_note[r.current_tag] = f"replaces {r.old_tag} but is not the same spot. {r.note}"
    else:
        print(f"NOTE: no tag-change file at {path}; every tag is treated as its own tap.", file=sys.stderr)
    return same, old_note, new_note


def current_tag(tag, same):
    seen = set()
    while tag in same and tag not in seen:
        seen.add(tag)
        tag = same[tag]
    return tag


# ---------------------------------------------------------------- qPCR
def load_wells(con):
    w = pd.read_sql("""
        SELECT q.*, r.assay, r.slope, r.r2, r.ntc_ipc_cq, e.batch_id, e.input_amount, e.input_unit,
               e.fraction_extracted, e.elution_ul, s.sample_type
        FROM qpcr_result q JOIN qpcr_run r USING (qrun_id)
        JOIN extraction e USING (extract_id) JOIN sample s USING (sample_id)
        WHERE r.status = 'complete'""", con)
    ok = w.slope.between(*SLOPE_OK) & (w.r2 >= R2_OK)
    for run in sorted(w[~ok].qrun_id.unique()):
        print(f"WARNING: plate {run} is marked complete but misses SOP-07 slope/r2. Not used.", file=sys.stderr)
    return w[ok].copy()


def quantify(wells, blank):
    """Copies per unit from one extract's wells on one assay. Returns value, limit, state, notes."""
    out = dict(value=None, limit=None, state="NOT_RUN", notes=[], dilution="")
    if wells is None or wells.empty:
        return out
    dead = wells.cq.isna() & wells.ipc_cq.isna() & wells.ntc_ipc_cq.notna()
    late = (wells.ipc_cq - wells.ntc_ipc_cq) > IPC_SHIFT_MAX
    good = wells[~(dead | late)]
    if len(good) < len(wells):
        lost = "/".join(f"1:{d}" if d > 1 else "undiluted" for d in sorted(wells[dead | late].dilution.unique()))
        out["notes"].append(f"{wells.assay.iloc[0]}: {lost} wells inhibited (internal control late or dead), dropped")
    if good.empty:
        out["state"] = "INHIBITED"
        return out
    e = good.iloc[0]
    per_unit = e.elution_ul / (e.input_amount * e.fraction_extracted)
    hit = good[good.cq.notna()]
    if hit.empty:
        out.update(state="NOT_DETECTED",
                   limit=CURVE_BOTTOM * good.dilution.min() / e.template_ul * per_unit)
        return out
    # a no-amplification well counts as zero at the strongest dilution that was usable, and is ignored above it
    used = good[good.cq.notna() | (good.dilution == good.dilution.min())]
    load = (used.copies_rxn.fillna(0) * used.dilution / used.template_ul).mean()
    out["value"] = load * per_unit
    out["dilution"] = "+".join(f"1:{d}" for d in sorted(used.dilution.unique()))
    out["state"] = "OK"
    if hit.copies_rxn.min() > CURVE_TOP:
        out["notes"].append(f"{e.assay}: all wells above the top standard, number is extrapolated; rerun at 1:10")
    if blank is not None and load < BLANK_MARGIN * blank:
        out.update(state="BELOW_BLANK", limit=out["value"])
        out["notes"].append(f"{e.assay}: reads {load / blank:.1f}x the extraction blank, need {BLANK_MARGIN}x")
    return out


# ---------------------------------------------------------------- sequencing
def load_reads(con, bugs):
    """Reads per library by domain and group, with the names behind each group."""
    tax = pd.read_sql("SELECT * FROM asv_taxonomy", con)
    extra = sorted(set(tax.ref_release) - set(TAXONOMY))
    if extra:
        print(f"WARNING: taxonomy release {', '.join(extra)} is new to this script and is NOT used. "
              "Add it to the front of TAXONOMY at the top of the script.", file=sys.stderr)
    tax = tax[tax.ref_release.isin(TAXONOMY)].copy()
    tax["pref"] = tax.ref_release.map(TAXONOMY.index)
    tax = tax.sort_values("pref").drop_duplicates("asv_id")

    def clean(name):
        if not isinstance(name, str):
            return ""
        name = name.strip().replace("Candidatus ", "").replace("Candidatus_", "")
        return "" if name.lower().startswith(("uncultured", "unclassified", "incertae")) else name

    def classify(r):
        genus = clean(r.genus)
        if genus:
            return bugs.get(("genus", genus.lower()), "UNLISTED"), genus
        for rank, name in (("family", clean(r.family)), ("order", clean(r.order_))):
            if name:
                return bugs.get((rank, name.lower()), "UNLISTED"), f"{name} (no genus)"
        return "UNLISTED", "unnamed"

    tax[["group", "label"]] = [classify(r) for r in tax.itertuples(index=False)]
    reads = pd.read_sql("""SELECT c.library_id, c.asv_id, c.reads FROM asv_count c
                           JOIN library l USING (library_id) WHERE l.qc_status = 'pass'""", con)
    reads = reads.merge(tax[["asv_id", "domain", "family", "group", "label", "ref_release"]], on="asv_id", how="left")
    if reads.label.isna().any():
        print("WARNING: some ASVs have no taxonomy; their reads are not counted.", file=sys.stderr)
    return reads


def warn_unlisted(reads):
    u = reads[reads.group == "UNLISTED"]
    looks = u.label.str.contains("sulf|methan|archaeoglob|halanaerob|thermococc|thermotog", case=False) | \
        u.family.fillna("").str.contains("desulf|methan|archaeoglob|halanaerob|thermococc|thermotog", case=False)
    for name, n in u[looks].groupby("label").reads.sum().items():
        print(f"WARNING: {name} ({n:,} reads) is not on the bug list but looks like it might belong there. "
              "NOT counted. Add it to the list, as NOT_COUNTED if that is the answer.", file=sys.stderr)


# ---------------------------------------------------------------- one sample -> numbers
def sample_problem(s):
    """Reason a sample cannot be used, or None."""
    if isinstance(s.preservative, str) and s.preservative.strip().lower() not in ("", "none"):
        return None
    hours = (pd.Timestamp(s.received_at) - pd.Timestamp(s.collected_at)).total_seconds() / 3600
    why = []
    if s.temp_on_receipt_c > WARM_C:
        why.append(f"arrived at {s.temp_on_receipt_c:g} C")
    if hours > LATE_H:
        why.append(f"{hours / 24:.1f} days after collection")
    if why:
        return f"{', '.join(why)}, no preservative. Bacteria can grow in the bottle. Resample."
    return None


def measure(s, ctx):
    """Everything we can say about one sample."""
    wells = ctx["wells"].get(s.extract_id, {})
    q = {a: quantify(wells.get(a), ctx["blanks"].get((s.batch_id, a))) for a in ("TBAC", "TARC", "dsrA", "mcrA")}
    lib = ctx["reads"].get(s.library_id)
    m = dict(sample=s, q=q, problem=sample_problem(s), notes=[], groups={}, reads=0)
    for a in q.values():
        m["notes"] += a["notes"]
    if lib is not None:
        m["reads"] = int(lib.reads.sum())
        dom = lib.groupby("domain").reads.sum()
        m["blind"] = s.primer_set in ARCHAEA_BLIND
    for g, code in GROUPS.items():
        r = dict(part={}, reads=0, n_bac=0, n_arc=0, who="", limit=0.0, gap=None)
        m["groups"][g] = r
        if lib is None:
            r["gap"] = "NO_LIBRARY: no 16S library passed QC"
            continue
        mine = lib[lib.group == code]
        r["reads"] = int(mine.reads.sum())
        if r["reads"]:
            top = mine.groupby("label").reads.sum().sort_values(ascending=False) / r["reads"]
            r["who"] = "; ".join(f"{k} {v:.0%}" for k, v in top[top >= 0.05].head(5).items())
            if m["blind"] and g != "methanogen":
                r["who"] += " (bacteria only)"
        for d, assay in (("Bacteria", "TBAC"), ("Archaea", "TARC")):
            if d == "Archaea" and m["blind"]:
                continue        # handled in settle(), it needs the tap's other rounds
            if d == "Bacteria" and g == "methanogen":
                continue
            n, total = int(mine[mine.domain == d].reads.sum()), int(dom.get(d, 0))
            a = q[assay]
            if a["state"] == "BELOW_BLANK":
                r["gap"] = (f"BELOW_BLANK: everything in the sample together reads only {txt(a['value'])} per {s.input_unit}, "
                            "too close to our extraction blank to trust")
                r["limit"] = a["value"]
            elif a["state"] == "OK" and total:
                r["part"][d] = a["value"] * n / total
                r["limit"] += a["value"] / total
            elif a["state"] == "NOT_DETECTED":
                r["part"][d] = 0.0
                r["limit"] += a["limit"]
            elif a["state"] == "OK":
                r["part"][d] = 0.0
                r["limit"] += a["value"] / m["reads"]
            elif n or d == "Bacteria" or g == "methanogen":
                r["gap"] = f"NO_QPCR: {assay} {a['state'].lower().replace('_', ' ')}"
    return m


def settle(m, siblings, hot):
    """Turn the parts into one number and one reason per group. siblings = other rounds at this tap."""
    s = m["sample"]
    for g, r in m["groups"].items():
        r.update(value=None, full16s=None, at_least=None, basis="", basis_why="")
        gene = GENE.get(g)
        r["gene"] = m["q"][gene]["value"] if gene and m["q"][gene]["state"] == "OK" else None
        why = ""
        if m["problem"]:
            got = sum(r["part"].values())
            r["note"] = f"REJECTED: {m['problem']}" + (f" (It read {txt(got)}. Do not use.)" if got else "")
            r["state"] = "REJECTED"
            r["gene"] = None
            continue
        if not r["gap"] and m.get("blind"):
            if g == "methanogen":
                r["gap"] = f"NOT_MEASURED: {s.primer_set} primers cannot see archaea, and every methanogen is one"
            else:
                share = [x["groups"][g]["part"].get("Archaea", 0) / sum(x["groups"][g]["part"].values())
                         for x in siblings if not x.get("blind", True) and not x["problem"]
                         and not x["groups"][g]["gap"] and sum(x["groups"][g]["part"].values()) > 0]
                if share:
                    minor = max(share) < ARCHAEA_MINOR
                    seen = (f"archaea are {max(share):.0%} of this group at this tap in later rounds" if not minor
                            else "this group has no archaea to speak of at this tap in later rounds")
                else:
                    minor = hot is False
                    seen = "tap is too cool for archaeal sulfide makers" if minor else "cannot rule out archaea at this tap"
                if minor:
                    why = f". {s.primer_set} primers count bacteria only, which is fine here: {seen}"
                else:
                    r["at_least"] = r["part"].get("Bacteria")
                    r["gap"] = (f"BACTERIA_ONLY: {s.primer_set} primers cannot see archaea, and {seen}. "
                                f"Bacteria alone were {txt(r['at_least'])}; the true number is higher")
        if not r["gap"]:
            r["full16s"] = sum(r["part"].values())
            if r["reads"]:
                r.update(value=r["full16s"], basis="16S", state="OK", note="OK: 16S" + why)
                if r["reads"] < FEW_READS:
                    r["note"] += f". Only {r['reads']} reads, treat as rough"
            else:
                r.update(state="NOT_DETECTED", note=f"NOT_DETECTED: under about {txt(r['limit'])} per {s.input_unit}")
        elif r["gene"] is not None:
            r.update(value=r["gene"], basis=gene, state="OK",
                     note=f"OK: {gene} gene test used instead of 16S. 16S was {r['gap']}")
        else:
            r["state"] = r["gap"].split(":")[0]
            extra = f". {gene} not run" if gene and r["state"] in ("BACTERIA_ONLY", "NOT_MEASURED") else ""
            r["note"] = r["gap"] + extra


# ---------------------------------------------------------------- change between two rounds
def compare(now, then, g):
    """-> fold change or None, YES/NO/CANNOT TELL, reason. then = an earlier measured sample."""
    a, b = now["groups"][g], then["groups"][g]
    sn, st = now["sample"], then["sample"]
    if (sn.input_unit, sn.matrix) != (st.input_unit, st.matrix):
        return None, "CANNOT TELL", f"DIFFERENT_SAMPLE: {st.matrix} per {st.input_unit} then, {sn.matrix} per {sn.input_unit} now"
    if "REJECTED" in (a["state"], b["state"]):
        return None, "CANNOT TELL", f"NO_NUMBER: {'this' if a['state'] == 'REJECTED' else 'that'} round's sample was rejected"
    if a["full16s"] is not None and b["full16s"] is not None:
        x, y, how = a["full16s"], b["full16s"], "16S both rounds"
        if sn.primer_set != st.primer_set:
            how += " (sequencing primers changed in between)"
        if not y and not x:
            return None, "NO", "NOT_DETECTED in either round"
        if not x:
            return None, "NO", "FELL_TO_NOT_DETECTED"
        if not y:
            least = x / b["limit"] if b["limit"] else 0
            return None, "YES" if least >= TENFOLD else "CANNOT TELL", f"ROSE_FROM_NOT_DETECTED: at least {least:.3g}x"
    elif a["gene"] is not None and b["gene"] is not None:
        x, y = a["gene"], b["gene"]
        how = f"{GENE[g]} gene test both rounds ({txt(y)} to {txt(x)}), because 16S could not see this group in one of them"
    elif a["state"] == "BELOW_BLANK":
        return None, "NO", "BELOW_BLANK: too little of anything here now to be a rise"
    elif b["state"] == "BELOW_BLANK" and a["full16s"] and b["limit"]:
        least = a["full16s"] / b["limit"]
        return None, "YES" if least >= TENFOLD else "CANNOT TELL", f"ROSE_FROM_BLANK_LEVEL: at least {least:.3g}x"
    else:
        gaps = [f"{w} round is {r['gap'].split(':')[0]}" for w, r in (("the earlier", b), ("this", a)) if r["gap"]]
        return None, "CANNOT TELL", f"NO_LIKE_FOR_LIKE: {', '.join(gaps)}"
    f = x / y
    return f, "YES" if f >= TENFOLD else "NO", f"OK: {how}"


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    here = Path(__file__).resolve().parent
    ap.add_argument("--db", default="sbm_lab.sqlite")
    ap.add_argument("--client", required=True)
    ap.add_argument("--rounds", required=True, nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--bugs", default=here / "bug_list.csv")
    ap.add_argument("--tags", default=here / "tap_tags.csv")
    a = ap.parse_args()
    if not Path(a.bugs).is_file():
        die(f"no bug list at {a.bugs}")
    if Path(a.out).resolve() in {Path(p).resolve() for p in (a.db, a.bugs, a.tags)}:
        die("--out would overwrite an input file")

    con = open_db(a.db)
    clients = pd.read_sql("SELECT client_code FROM client", con).client_code.tolist()
    client = a.client.upper()
    if client not in clients:
        die(f"no client {a.client}. Clients: {', '.join(clients)}")
    rounds = pd.read_sql("SELECT * FROM sampling_round ORDER BY seq", con).set_index("round_code")
    wanted = rounds.index[rounds.kind == "quarterly"].tolist() if [r.lower() for r in a.rounds] == ["all"] \
        else list(dict.fromkeys(r.upper() for r in a.rounds))
    bad = [r for r in wanted if r not in rounds.index]
    if bad:
        die(f"no round {', '.join(bad)}. Rounds: {', '.join(rounds.index)}")
    wanted.sort(key=lambda r: rounds.seq[r])

    same, old_note, new_note = load_tags(a.tags, client)
    reads = load_reads(con, load_bugs(a.bugs))
    wells = load_wells(con)
    eb = wells[(wells.sample_type == "EB")]
    blanks = (eb.copies_rxn.fillna(0) * eb.dilution / eb.template_ul).groupby([eb.batch_id, eb.assay]).mean().to_dict()

    samples = pd.read_sql("""
        SELECT s.*, p.tag, p.line, p.description, p.nominal_temp_c, p.added_on, e.extract_id, e.batch_id,
               e.input_amount, e.input_unit, e.fraction_extracted, l.library_id, l.primer_set, t.catp_pg_ml
        FROM sample s JOIN sample_point p USING (point_id)
        LEFT JOIN extraction e USING (sample_id)
        LEFT JOIN library l ON l.extract_id = e.extract_id AND l.qc_status = 'pass'
        LEFT JOIN atp_result t ON t.sample_id = s.sample_id
        WHERE p.client_code = ?""", con, params=(client,))
    points = pd.read_sql("SELECT * FROM sample_point WHERE client_code = ? ORDER BY point_id", con, params=(client,))
    con.close()
    samples["tap"] = samples.tag.map(lambda t: current_tag(t, same))
    points["tap"] = points.tag.map(lambda t: current_tag(t, same))
    mine = reads[reads.library_id.isin(samples.library_id)]
    warn_unlisted(mine)
    # a tag that appears after the client's first trip may be a re-tag nobody told us about
    first_trip = samples.collected_at.min()
    for p in points.itertuples():
        if p.added_on > first_trip and p.tag not in set(same.values()) | set(new_note):
            print(f"CHECK: tap {p.tag} was added {p.added_on}, after the first trip. New tap, or an old one with a "
                  "new tag? If re-tagged, add it to the tag file.", file=sys.stderr)

    reg = samples[samples.sample_type == "REG"].sort_values(["collected_at", "extract_id", "library_id"])
    for k, n in reg.groupby(["tap", "round_code"]).size().items():
        if n > 1:
            print(f"WARNING: {k[0]} {k[1]} has {n} sample/extract/library combinations; the latest is used.", file=sys.stderr)
    ctx = dict(wells={k: dict(tuple(v.groupby("assay"))) for k, v in wells.groupby("extract_id")},
               blanks=blanks, reads=dict(tuple(mine.groupby("library_id"))))
    M = {(s.tap, s.round_code): measure(s, ctx) for s in reg.itertuples(index=False)}
    F = {(s.tap, s.round_code): measure(s, ctx) for s in samples[samples.sample_type == "FD"].itertuples(index=False)}
    for store in (M, F):
        for (tap, rnd), m in store.items():
            sib = [x for (t, r), x in M.items() if t == tap and r != rnd]
            t = m["sample"].nominal_temp_c
            settle(m, sib, None if pd.isna(t) else t >= HOT_TAP_C)

    rows, verdicts = [], []
    info = points.drop_duplicates("tap", keep="last").set_index("tap")
    # keep the taps in the order the client first gave them to us
    for rnd in wanted:
        special = rounds.kind[rnd] != "quarterly"
        pool = rounds if special else rounds[rounds.kind == "quarterly"]
        earlier = pool.index[pool.seq < rounds.seq[rnd]].tolist()
        client_has = [r for r in earlier if (samples.round_code == r).any()]
        before = earlier[-1] if earlier else None
        for tap in dict.fromkeys(points.tap):
            m = M.get((tap, rnd))
            if m is None and special:
                continue            # special trips only cover a few taps
            row = {"client": client, "round": rnd, "tap": tap,
                   "tag_on_sample": m["sample"].tag if m else "", "line": info.line[tap],
                   "matrix": m["sample"].matrix if m else "", "per_unit": m["sample"].input_unit if m else "",
                   "compared_with": before or ""}
            for g in GROUPS:
                r = m["groups"][g] if m else None
                fold, ten, why = None, "", ""
                if m is None:
                    had = [x for (t, k), x in M.items() if t == tap and rounds.seq[k] < rounds.seq[rnd]]
                    note = "NOT_SAMPLED: " + (old_note.get(tap) if tap in old_note and had else
                                              "tap did not exist yet. It " + new_note[tap] if tap in new_note and not had else
                                              "no sample from this tap this round" if had or client_has or (samples.round_code == rnd).any()
                                              else "client not sampled this round")
                    ten, why = "NO SAMPLE", "NO_SAMPLE this round"
                else:
                    note = r["note"]
                    then = M.get((tap, before)) if before else None
                    older = [k for k in earlier if (tap, k) in M]
                    if not client_has:
                        ten, why = "FIRST ROUND", "FIRST_ROUND: nothing earlier to compare with"
                    elif not older:
                        ten = "CANNOT TELL"
                        why = "NEW_TAP: " + (new_note.get(tap) or "no earlier sample from this tap")
                    elif then is None:
                        ten, why = "CANNOT TELL", f"NO_SAMPLE_BEFORE: this tap was not sampled in {before}"
                    else:
                        fold, ten, why = compare(m, then, g)
                    if ten == "CANNOT TELL" and r["state"] == "OK":    # look further back for a fair match
                        for k in reversed([k for k in older if k != before]):
                            f2, _, w2 = compare(m, M[(tap, k)], g)
                            if f2 is not None:
                                why += f". Last fair match is {k}: {f2:.2g}x since then"
                                break
                row |= {f"{g}_per_unit": num(r["value"]) if r else None, f"{g}_note": note,
                        f"{g}_change_x": num(fold), f"{g}_rose_tenfold": ten, f"{g}_change_note": why}
                if ten in ("YES", "CANNOT TELL"):
                    verdicts.append((g, ten, tap, rnd, fold, why, note))
            if m:
                s, q = m["sample"], m["q"]
                fd = F.get((tap, rnd))
                prev = M.get((tap, before)) if before else None
                atp0 = prev["sample"].catp_pg_ml if prev else None
                row |= {"sample_id": s.sample_id, "collected": s.collected_at, "received_c": s.temp_on_receipt_c,
                        "preservative": s.preservative, "field_note": s.note,
                        "lab_flags": "; ".join(m["notes"]),
                        "srb_field_duplicate": num(fd["groups"]["srb"]["value"]) if fd else None,
                        "atp_pg_ml": s.catp_pg_ml,
                        "atp_change_x": num(s.catp_pg_ml / atp0) if atp0 and pd.notna(atp0) and pd.notna(s.catp_pg_ml) else None,
                        "total_bacteria_16s": num(q["TBAC"]["value"]), "total_archaea_16s": num(q["TARC"]["value"]),
                        "srb_dsrA": num(q["dsrA"]["value"]), "methanogen_mcrA": num(q["mcrA"]["value"]),
                        "srb_bacteria_16s": num(m["groups"]["srb"]["part"].get("Bacteria")),
                        "srb_archaea_16s": num(m["groups"]["srb"]["part"].get("Archaea")),
                        "tbac_dilutions_used": q["TBAC"]["dilution"],
                        "reads": m["reads"], "srb_reads": m["groups"]["srb"]["reads"],
                        "methanogen_reads": m["groups"]["methanogen"]["reads"],
                        "other_sulfide_reads": m["groups"]["other_sulfide"]["reads"],
                        "srb_names": m["groups"]["srb"]["who"], "methanogen_names": m["groups"]["methanogen"]["who"],
                        "other_sulfide_names": m["groups"]["other_sulfide"]["who"],
                        "extract_id": s.extract_id, "library_id": s.library_id, "primer_set": s.primer_set}
            rows.append(row)
    if not M or not any(k[1] in wanted for k in M):
        die(f"{client} has no samples in {', '.join(wanted)}")
    out = pd.DataFrame(rows)
    out["seq"] = out["round"].map(rounds.seq)
    out = out.sort_values(["line", "tap", "seq"]).drop(columns="seq")
    for c in out.columns:       # whole numbers stay whole even when the column has blanks
        if pd.api.types.is_float_dtype(out[c]):
            out[c] = [("" if pd.isna(v) else f"{v:g}" if abs(v) < 100 else f"{v:.0f}") for v in out[c]]
    out.to_csv(a.out, index=False)

    print(f"{a.out}: {len(out)} rows, {client}, {', '.join(wanted)}")
    for g in GROUPS:
        for flag in ("YES", "CANNOT TELL"):
            hits = [v for v in verdicts if v[0] == g and v[1] == flag]
            if hits:
                print(f"\n{LABEL[g]}, " + ("UP TENFOLD OR MORE from the round before:" if flag == "YES"
                                           else "could not be called:"))
                for _, _, tap, rnd, fold, why, note in hits:
                    print(f"  {tap:<12} {rnd:<9} " + (f"{fold:.1f}x" if fold else why))
    tested = {k[1] for k in blanks}
    ours = set(wells[wells.extract_id.isin(samples.extract_id)].assay)
    if ours - tested:
        print(f"\nNOTE: no extraction blank was run on {', '.join(sorted(ours - tested))}, so only "
              f"{', '.join(sorted(tested))} is checked against a blank.")


if __name__ == "__main__":
    main()
