"""SOP-IRL-022 section 3: from determinations to one status per antigen."""
from . import config as cfg


def decide(dets):
    """dets: counted determinations for one donor and one antigen. Each is a dict
    with din, kind ('serology' or 'genotype'), result ('neg','pos','weak'), note.
    Returns (status, reason, closed_by).
    """
    notes = []
    for d in dets:
        if d["note"] and d["note"] not in notes:
            notes.append(d["note"])
    counted = [d for d in dets if d["result"]]
    neg = [d for d in counted if d["result"] == "neg"]
    pos = [d for d in counted if d["result"] in ("pos", "weak")]
    if not counted:
        return cfg.NOT_TYPED, "No usable result on file", "; ".join(notes)
    if pos and neg:
        # 3.1: only a recognized molecular explanation closes a disagreement.
        # Every one on this list (Fyx, U variant, r'S) supports Positive.
        weak = next((d["note"] for d in pos if d["result"] == "weak" and d["note"]), None)
        r_s = next((d["note"] for d in dets if "c.1006T is present" in d["note"]), None)
        if weak or r_s:
            return (cfg.POSITIVE, f"{len(pos)} positive and {len(neg)} negative, closed as positive",
                    weak or r_s)
        return (cfg.UNRESOLVED, f"{len(pos)} positive and {len(neg)} negative, with no recognized "
                                "molecular explanation. Needs a fresh sample", "")
    if pos:
        return cfg.POSITIVE, f"{len(pos)} positive, none negative", "; ".join(notes)
    # "Two or more ... from different donations ... One may be a genotype."
    sero = {d["din"] for d in neg if d["kind"] == "serology"}
    every = {d["din"] for d in neg}
    if len(every) >= 2 and sero:
        return cfg.CONFIRMED, f"Negative on {len(every)} different donations", "; ".join(notes)
    if len(every) >= 2:
        return (cfg.SCREEN, f"Negative on {len(every)} donations, but by array only. "
                            "The SOP lets one of the two be a genotype, not both", "; ".join(notes))
    return cfg.SCREEN, "Negative on one donation only", "; ".join(notes)
