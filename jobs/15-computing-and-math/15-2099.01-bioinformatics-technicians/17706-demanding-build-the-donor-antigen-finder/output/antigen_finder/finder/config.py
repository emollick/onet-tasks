"""Everything a scientist may want to check or change is in this file.

Nothing here depends on the data. If the panel, the analysis software or the
SOP changes, this is the place to edit, and tests/ is the place to prove it.
"""

# --------------------------------------------------------------- array panel
# marker: (gene, cDNA change as printed in manifest rev F)
MARKERS = {
    "HT24-01": ("RHCE", "c.307C>T"),
    "HT24-02": ("RHCE", "c.676G>C"),
    "HT24-03": ("RHCE", "c.733C>G"),
    "HT24-04": ("RHCE", "c.1006G>T"),
    "HT24-05": ("KEL", "c.578C>T"),
    "HT24-06": ("KEL", "c.841C>T"),
    "HT24-07": ("KEL", "c.1790T>C"),
    "HT24-08": ("ACKR1", "c.-67T>C"),
    "HT24-09": ("ACKR1", "c.125G>A"),
    "HT24-10": ("ACKR1", "c.265C>T"),
    "HT24-11": ("SLC14A1", "c.838G>A"),
    "HT24-12": ("GYPA", "c.59C>T"),
    "HT24-13": ("GYPB", "c.143T>C"),
    "HT24-14": ("GYPB", "c.230C>T"),
    "HT24-15": ("GYPB", "c.270+5G>T"),
    "HT24-16": ("BCAM", "c.230G>A"),
    "HT24-17": ("SLC4A1", "c.2561C>T"),
    "HT24-18": ("AQP1", "c.134C>T"),
    "HT24-19": ("ART4", "c.793A>G"),
    "HT24-20": ("ART4", "c.323G>T"),
    "HT24-21": ("ART4", "c.350C>T"),
    "HT24-22": ("ACHE", "c.1057C>A"),
    "HT24-23": ("HBB", "c.20A>T"),
}

# Strand of each gene on GRCh38. Suite 3.x exports the plus strand, so calls
# for "-" genes must be complemented to get back to the cDNA in the manifest.
# HT24-02, -03 and -23 are C/G or A/T changes: they look valid on either
# strand, so a missed complement would swap the antigens without any error.
GENE_STRAND = {
    "RHCE": "-", "KEL": "-", "GYPA": "-", "GYPB": "-", "SLC4A1": "-",
    "ART4": "-", "ACHE": "-", "HBB": "-",
    "ACKR1": "+", "SLC14A1": "+", "BCAM": "+", "AQP1": "+",
}

# The wells the controls must be in (manifest, Notes sheet), and the genotype
# the positive control gives in cDNA terms.
POS_WELL, POS_NAME = "G12", "CTRL-HT-POS"
NTC_WELL, NTC_NAME = "H12", "NTC"
POS_EXPECTED = dict(zip(MARKERS, (
    "C/T G/G C/C G/G C/T C/C T/T T/T A/G C/C A/G C/T "
    "C/T C/C G/G G/G C/C C/C A/G G/G C/C C/C A/A").split()))

# ------------------------------------------------------------------ antigens
# key: (label when negative, label when positive, system, markers behind it)
ANTIGENS = {
    "C":   ("C−", "C+", "Rh", ["HT24-01", "HT24-03", "HT24-04"]),
    "c":   ("c−", "c+", "Rh", ["HT24-01"]),
    "E":   ("E−", "E+", "Rh", ["HT24-02"]),
    "e":   ("e−", "e+", "Rh", ["HT24-02"]),
    "Cw":  ("Cw−", "Cw+", "Rh", []),
    "V":   ("V−", "V+", "Rh", ["HT24-03", "HT24-04"]),
    "VS":  ("VS−", "VS+", "Rh", ["HT24-03"]),
    "K":   ("K−", "K+", "Kell", ["HT24-05"]),
    "k":   ("k−", "k+", "Kell", ["HT24-05"]),
    "Kpa": ("Kp(a−)", "Kp(a+)", "Kell", ["HT24-06"]),
    "Kpb": ("Kp(b−)", "Kp(b+)", "Kell", ["HT24-06"]),
    "Jsa": ("Js(a−)", "Js(a+)", "Kell", ["HT24-07"]),
    "Jsb": ("Js(b−)", "Js(b+)", "Kell", ["HT24-07"]),
    "Fya": ("Fy(a−)", "Fy(a+)", "Duffy", ["HT24-09", "HT24-08"]),
    "Fyb": ("Fy(b−)", "Fy(b+)", "Duffy", ["HT24-09", "HT24-08", "HT24-10"]),
    "Jka": ("Jk(a−)", "Jk(a+)", "Kidd", ["HT24-11"]),
    "Jkb": ("Jk(b−)", "Jk(b+)", "Kidd", ["HT24-11"]),
    "M":   ("M−", "M+", "MNS", ["HT24-12"]),
    "N":   ("N−", "N+", "MNS", ["HT24-12"]),
    "S":   ("S−", "S+", "MNS", ["HT24-13", "HT24-14", "HT24-15"]),
    "s":   ("s−", "s+", "MNS", ["HT24-13"]),
    "U":   ("U−", "U+", "MNS", ["HT24-13", "HT24-14", "HT24-15"]),
    "Lua": ("Lu(a−)", "Lu(a+)", "Lutheran", ["HT24-16"]),
    "Lub": ("Lu(b−)", "Lu(b+)", "Lutheran", ["HT24-16"]),
    "Dia": ("Di(a−)", "Di(a+)", "Diego", ["HT24-17"]),
    "Dib": ("Di(b−)", "Di(b+)", "Diego", ["HT24-17"]),
    "Coa": ("Co(a−)", "Co(a+)", "Colton", ["HT24-18"]),
    "Cob": ("Co(b−)", "Co(b+)", "Colton", ["HT24-18"]),
    "Doa": ("Do(a−)", "Do(a+)", "Dombrock", ["HT24-19"]),
    "Dob": ("Do(b−)", "Do(b+)", "Dombrock", ["HT24-19"]),
    "Hy":  ("Hy−", "Hy+", "Dombrock", ["HT24-20"]),
    "Joa": ("Jo(a−)", "Jo(a+)", "Dombrock", ["HT24-21", "HT24-20"]),
    "Yta": ("Yt(a−)", "Yt(a+)", "Cartwright", ["HT24-22"]),
    "Ytb": ("Yt(b−)", "Yt(b+)", "Cartwright", ["HT24-22"]),
    "HbS": ("HbS negative", "HbS positive", "Hemoglobin", ["HT24-23"]),
}

# name used in the serology file -> key above, where they differ
SEROLOGY_NAMES = {"HGBS": "HbS"}

RESULT_POS = {"POS", "1+", "2+", "3+", "4+", "W+", "WK", "W", "MF"}
RESULT_NEG = {"NEG", "0"}
RESULT_NONE = {"NT", "INV"}          # SOP 2: not determinations

# -------------------------------------------------------------- status words
CONFIRMED, SCREEN, POSITIVE, UNRESOLVED, NOT_TYPED = (
    "Confirmed negative", "Screen negative", "Positive", "Unresolved", "Not typed")
STATUS_CODE = {CONFIRMED: "C", SCREEN: "S", POSITIVE: "P", UNRESOLVED: "U", NOT_TYPED: "N"}

# ------------------------------------------------------------------ shelf
# An irradiated unit is good for 28 days from irradiation or until its own
# expiry, whichever is sooner. The inventory export does not apply this.
IRRADIATED_DAYS = 28
FROZEN_LOCATION = "FRZ-2"
# Donor deferral codes that put a hold on that donor's units still on the shelf.
HOLD_CODES = {"TTI"}
# Days from one red cell donation to the next.
DONATION_INTERVAL = {"WB": 56, "2RBC": 112}
