#!/usr/bin/env python3
"""seroseq_call_v1.py   S. Hollis, Sept 2024, last touched 2025-08-25

Calls serovars from a SeroSeq feature export.

    python seroseq_call_v1.py spacer_library_v3.2.xlsx SS26-07_features_P1.csv calls_P1.csv

Each spacer is credited to the first profile in the library that carries it.
Share = reads credited to a serovar / all matched reads. Reported at 1% and up.
Features that match nothing in the library are dropped.
"""
import sys
import pandas as pd

MIN_SHARE = 0.01


def load_library(path):
    prof = pd.read_excel(path, sheet_name="profiles")
    sp = pd.read_excel(path, sheet_name="spacers")
    id2seq = dict(zip(sp.spacer_id, sp.sequence_5to3))
    owner = {}
    for r in prof.itertuples():
        for sid in (r.CRISPR1_array + "-" + r.CRISPR2_array).split("-"):
            owner.setdefault(id2seq[sid], r.serovar)
    return owner


def main(lib, feats, out):
    owner = load_library(lib)
    f = pd.read_csv(feats)
    f["serovar"] = f.feature_seq.map(owner)
    f = f.dropna(subset=["serovar"])
    t = f.groupby(["library_id", "serovar"], as_index=False).reads.sum()
    t["share"] = t.reads / t.groupby("library_id").reads.transform("sum")
    t = t[t.share >= MIN_SHARE].sort_values(["library_id", "share"], ascending=[True, False])
    t.round({"share": 4}).to_csv(out, index=False)
    print(f"{t.library_id.nunique()} libraries, {len(t)} calls -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
