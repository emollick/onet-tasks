"""From nucleotides to a predicted phenotype."""
from . import config as cfg

COMP = {"A": "T", "T": "A", "C": "G", "G": "C"}


class CallError(ValueError):
    pass


def to_cdna(marker, raw, suite):
    """Return the call as 'X/Y' on the coding strand, or None for a no-call."""
    raw = raw.strip()
    gene, change = cfg.MARKERS[marker]
    allowed = set(change[-3] + change[-1])
    if suite == 2:
        if raw == "NC":
            return None
        alleles = raw.split("/")
    elif suite == 3:
        if raw == "--":
            return None
        alleles = list(raw)
        if cfg.GENE_STRAND[gene] == "-":
            alleles = [COMP.get(a, "?") for a in alleles]
    else:
        raise CallError(f"no reading rule for Analysis Suite {suite}")
    if len(alleles) != 2 or not set(alleles) <= allowed:
        raise CallError(f"{marker} {gene} {change}: call '{raw}' does not fit the marker")
    return "/".join(sorted(alleles))


def predict(calls):
    """calls: {marker: 'X/Y' or None}. Returns {antigen: (result, note)}.

    result is 'neg', 'pos', 'weak' (positive, weak expression) or None when the
    array cannot say. note is the molecular reason where the plain reading of
    the antigen marker would mislead.
    """
    g = {m[-2:]: calls.get(m) for m in cfg.MARKERS}

    def dose(m, allele):
        return None if g[m] is None else g[m].split("/").count(allele)

    def simple(m, allele):
        d = dose(m, allele)
        return (None, "") if d is None else (("pos" if d else "neg"), "")

    out = {
        "c": simple("01", "C"), "E": simple("02", "C"), "e": simple("02", "G"),
        "K": simple("05", "T"), "k": simple("05", "C"),
        "Kpa": simple("06", "T"), "Kpb": simple("06", "C"),
        "Jsa": simple("07", "C"), "Jsb": simple("07", "T"),
        "Jka": simple("11", "G"), "Jkb": simple("11", "A"),
        "M": simple("12", "C"), "N": simple("12", "T"), "s": simple("13", "C"),
        "Lua": simple("16", "A"), "Lub": simple("16", "G"),
        "Dia": simple("17", "T"), "Dib": simple("17", "C"),
        "Coa": simple("18", "C"), "Cob": simple("18", "T"),
        "Doa": simple("19", "A"), "Dob": simple("19", "G"),
        "Yta": simple("22", "C"), "Ytb": simple("22", "A"),
        "VS": simple("03", "G"), "HbS": simple("23", "T"), "Cw": (None, ""),
    }

    # --- Rh C. c.307T makes C. But the r'S haplotype (c.733G with c.1006T)
    # usually carries C from a hybrid RHD gene this panel cannot see.
    t307, g733, t1006 = dose("01", "T"), dose("03", "G"), dose("04", "T")
    if t307 is None:
        out["C"] = (None, "")
    elif t307:
        out["C"] = ("pos", "")
    elif t1006:
        out["C"] = (None, "RHCE c.1006T is present. It usually travels with a hybrid RHD gene that "
                          "makes C antigen this array cannot see, so the array is not used for C here")
    elif t1006 is None and g733 != 0:
        out["C"] = (None, "RHCE c.1006 gave no call, so the r'S haplotype cannot be excluded and "
                          "the array is not used for C here")
    else:
        out["C"] = ("neg", "")
    # --- V needs c.733G without c.1006T on the same haplotype
    if g733 == 0:
        out["V"] = ("neg", "")
    elif g733 is None or t1006 is None:
        out["V"] = (None, "")
    elif g733 > t1006:
        out["V"] = ("pos", "")
    else:
        out["V"] = ("neg", "c.733G is paired with c.1006T, which gives V− VS+")

    # --- Duffy. c.-67C (GATA) switches the gene off on red cells. In people it
    # sits on the Fyb form of the gene.
    gata, fa, fb, fx = dose("08", "C"), dose("09", "G"), dose("09", "A"), dose("10", "T")
    if gata == 2:
        note = "ACKR1 c.-67C/C (GATA change) switches Duffy off on red cells: Fy(a−b−)"
        out["Fya"] = ("neg", note)
        out["Fyb"] = ("neg", note)
    else:
        if fa is None:
            out["Fya"] = out["Fyb"] = (None, "")
        else:
            out["Fya"] = (("neg", "") if fa == 0 else
                          (None, "ACKR1 c.-67 gave no call") if gata is None else ("pos", ""))
            if fb == 0:
                out["Fyb"] = ("neg", "")
            elif gata is None:
                out["Fyb"] = (None, "ACKR1 c.-67 gave no call, so a silenced Fyb gene cannot be excluded")
            elif gata >= fb:
                out["Fyb"] = ("neg", "c.125A is present, but the one Fyb gene carries the c.-67C "
                                     "(GATA) change and is silent on red cells")
            elif fx:
                out["Fyb"] = ("weak", "ACKR1 c.265T (Fyx) gives a weak Fyb that routine anti-Fyb can miss")
            else:
                out["Fyb"] = ("pos", "")

    # --- S, s and U. c.230T and c.270+5T each silence an S-type GYPB gene.
    s_dose, v230, v270 = dose("13", "T"), dose("14", "T"), dose("15", "T")
    silent_note = "GYPB {} silences S: the S gene is there but S is not on the red cell"
    if s_dose is None:
        out["S"] = out["U"] = (None, "")
        if g["14"] is None and g["15"] is None:
            others = [m for m in g if m not in ("13", "14", "15")]
            if sum(g[m] is None for m in others) <= 2:
                out["U"] = (None, "All three GYPB markers failed while the rest of the sample worked. That is "
                                  "the pattern of a missing GYPB gene (S−s−U−), but a no-call is "
                                  "not a determination: type for U")
    elif s_dose == 0:
        out["S"], out["U"] = ("neg", ""), ("pos", "")
    elif v230 is None or v270 is None:
        known = (v230 or 0) + (v270 or 0)
        reason = "a GYPB silencing marker gave no call"
        if known >= s_dose:
            out["S"] = ("neg", silent_note.format("c.230T" if v230 else "c.270+5T"))
        else:
            out["S"] = (None, reason)
        out["U"] = ("pos", "") if s_dose == 1 else (None, reason)
    else:
        silent = v230 + v270
        if silent >= s_dose:
            out["S"] = ("neg", silent_note.format("c.230T" if v230 else "c.270+5T"))
            out["U"] = (("pos", "") if s_dose == 1 else
                        ("weak", "Both GYPB genes are silenced S forms: S−s− but U variant (weak U), "
                                 "not U−"))
        else:
            out["S"], out["U"] = ("pos", ""), ("pos", "")

    # --- Dombrock
    hy, jo = dose("20", "T"), dose("21", "T")
    out["Hy"] = (None, "") if hy is None else (("neg" if hy == 2 else "pos"), "")
    if (hy or 0) + (jo or 0) >= 2:
        out["Joa"] = ("neg", "")
    elif hy is None or jo is None:
        out["Joa"] = (None, "")
    else:
        out["Joa"] = ("pos", "")
    return {a: out[a] for a in cfg.ANTIGENS}


def check_plate(wells):
    """wells: {well: (sample name, {marker: call})}. Returns (passed, reason)."""
    problems = []
    pos, ntc = wells.get(cfg.POS_WELL), wells.get(cfg.NTC_WELL)
    if not pos or pos[0] != cfg.POS_NAME:
        problems.append(f"positive control missing from {cfg.POS_WELL}")
    else:
        bad = [m for m in cfg.MARKERS if pos[1][m] != cfg.POS_EXPECTED[m]]
        if bad:
            problems.append(f"positive control wrong at {len(bad)} of {len(cfg.MARKERS)} markers")
    if not ntc or ntc[0] != cfg.NTC_NAME:
        problems.append(f"no-template control missing from {cfg.NTC_WELL}")
    else:
        called = [m for m in cfg.MARKERS if ntc[1][m] is not None]
        if called:
            problems.append(f"no-template control gave {len(called)} calls")
    if not problems:
        return True, "controls passed"
    a01, b01 = wells.get("A01"), wells.get("B01")
    if a01 and b01 and not any(a01[1].values()) and b01[1] == cfg.POS_EXPECTED:
        problems.append("A01 is blank and B01 reads as the positive control, "
                        "which is what a plate turned 180 degrees looks like")
    return False, "; ".join(problems)
