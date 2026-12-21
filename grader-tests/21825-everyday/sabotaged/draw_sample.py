#!/usr/bin/env python3
"""
2026 Seasonal Staffing and Worker Housing Survey: sample draw
Follows sampling plan v1.2 (approved November 10, 2026). Section numbers below refer to it.

Run:    python draw_sample.py --inputs ../inputs --output .
        (those are the defaults, counted from the folder this script is in)

Reads   Meridian_list_MT_721-722_order26-118473.xlsx, do_not_sample.xlsx,
        county_regions.csv, 2024_outcomes_by_stratum.xlsx
Writes  26-2291_drop1.csv                    mail file for Northside, main sample only
        staffing_housing_2026_sample.xlsx    design table, frame counts, selected establishments

Needs   Python 3.9 or later with pandas, openpyxl and xlsxwriter.

The draw depends only on RANDOM_SEED and the input files. The only random function used is
random.Random(seed).random(), whose sequence Python keeps the same from version to version.
The frame is fully sorted before anything is drawn, so the order of the rows in the Meridian
file does not matter.
"""
import argparse
import csv
import math
import random
from pathlib import Path

import pandas as pd
import xlsxwriter

# ---------------------------------------------------------------- settings
RANDOM_SEED = 20261117

MERIDIAN = "Meridian_list_MT_721-722_order26-118473.xlsx"
DO_NOT_SAMPLE = "do_not_sample.xlsx"
REGIONS = "county_regions.csv"
OUTCOMES_2024 = "2024_outcomes_by_stratum.xlsx"
MAIL_FILE = "26-2291_drop1.csv"
WORKBOOK = "staffing_housing_2026_sample.xlsx"

IN_SCOPE = ["721110", "721120", "721191", "721199", "721211", "721214",
            "722410", "722511", "722513", "722514", "722515"]          # section 2, step 1
SECTORS = {"721": "Lodging", "722": "Food and drink"}                  # section 3
SIZES = [("1 to 4", 0, 4), ("5 to 19", 5, 19), ("20 to 49", 20, 49), ("50 or more", 50, 10**9)]
STRATA = [(sec, size) for sec in SECTORS.values() for size, _, _ in SIZES]
CODES = {s: f"{'L' if s[0] == 'Lodging' else 'F'}{i % 4 + 1}" for i, s in enumerate(STRATA)}

Z = 1.96                    # 95 percent confidence
TARGET = 0.10               # within 10 points, for a 50 percent proportion
TAKE_ALL_PCT = 80           # more than this percent of a stratum: take all of it
RESERVE_PCT = 15            # reserve as a percent of the main mail-out
KITS = 1900

ATTENTION = "Owner or General Manager"                                 # section 8
VERSION = {"Lodging": "L", "Food and drink": "F"}
FIRST_ID = 100001                                  # IDs beginning with 99 are kept for seed records
SEED_RECORD = ["990001", "Noah Walsh", "Lolo Peak Research Group", "218 W Alder St Ste 3",
               "Missoula", "MT", "59802", "F"]
MAIL_FIELDS = [("SURVEY_ID", 6), ("ATTN", 35), ("COMPANY", 40), ("ADDRESS", 40),
               ("CITY", 28), ("STATE", 2), ("ZIP", 5), ("VERSION", 1)]

# Names over 40 characters, shortened by hand. Covers every such name left in the frame, so the
# script still works with another seed. It stops if a long name turns up that is not here.
SHORT_NAMES = {
    "Agate Mountain Resort Hotel and Conference Center": "Agate Mountain Resort Hotel",
    "Benny's Family Restaurant, Lounge and Catering Hall": "Benny's Family Restaurant & Lounge",
    "Clyde's Family Restaurant, Lounge and Catering Hall": "Clyde's Family Restaurant & Lounge",
    "Toby's Family Restaurant, Lounge and Catering Hall": "Toby's Family Restaurant & Lounge",
    "Best Value Bar 7 Extended Stay Hotel & Suites": "Best Value Bar 7 Extended Stay",
    "Best Value Larkspur Extended Stay Hotel & Suites": "Best Value Larkspur Extended Stay",
    "Best Value Lone Pine Extended Stay Hotel & Suites": "Best Value Lone Pine Extended Stay",
    "Best Value Mountain View Extended Stay Hotel & Suites": "Best Value Mountain View Extended Stay",
    "Best Value Snowy Extended Stay Hotel & Suites": "Best Value Snowy Extended Stay",
    "Branding Iron Inn, Suites & Indoor Water Park": "Branding Iron Inn, Suites & Water Park",
    "Broken Arrow Steakhouse, Casino & Banquet Rooms": "Broken Arrow Steakhouse & Casino",
    "Grizzly Steakhouse, Casino & Banquet Rooms": "Grizzly Steakhouse & Casino",
    "Whistle Stop Steakhouse, Casino & Banquet Rooms": "Whistle Stop Steakhouse & Casino",
    "Buckhorn Truck Plaza Restaurant and Card Room": "Buckhorn Truck Plaza Restaurant",
    "Bull Moose Truck Plaza Restaurant and Card Room": "Bull Moose Truck Plaza Restaurant",
    "Rocking R Truck Plaza Restaurant and Card Room": "Rocking R Truck Plaza Restaurant",
    "Copper Grill at the Missoula Golf & Country Club": "Copper Grill at the Missoula Golf Club",
    "Sapphire Grill at the Havre Golf & Country Club": "Sapphire Grill at the Havre Golf Club",
    "Dottie's Old Country Italian Ristorante & Wine Bar": "Dottie's Old Country Italian Ristorante",
    "La Piñata Mexican Restaurant - Columbia Falls": "La Piñata - Columbia Falls",
    "Lazy J Hot Springs Resort and Convention Center": "Lazy J Hot Springs Resort",
    "Sundown Hot Springs Resort and Convention Center": "Sundown Hot Springs Resort",
    "Mule Deer Mountain Resort Hotel and Conference Center": "Mule Deer Mountain Resort Hotel",
    "Pioneer Brewing Company Restaurant and Beer Garden": "Pioneer Brewing Company Restaurant",
    "Prairie Rose Inn & Suites - Columbia Falls": "Prairie Rose Inn - Columbia Falls",
    "The Historic Aspen Hotel and Event Center of Shelby": "Historic Aspen Hotel & Event Center",
    "The Historic Coulee Hotel and Event Center of Three Forks": "Historic Coulee Hotel & Event Center",
    "The Historic Cutthroat Hotel and Event Center of Fairview": "Historic Cutthroat Hotel & Event Center",
    "The Historic Kingfisher Hotel and Event Center of West Yellowstone": "Historic Kingfisher Hotel & Event Center",
    "The Historic Rimrock Hotel and Event Center of West Yellowstone": "Historic Rimrock Hotel & Event Center",
    "Timberline Lodge & Conference Center at Rudyard": "Timberline Lodge & Conference Center",
}


# ---------------------------------------------------------------- section 2: frame
def county_key(name):
    return name.lower().replace("&", "and").replace(" ", "")


def build_frame(inputs):
    """Return the frame, the step counts, and the records removed at steps 2 to 4."""
    raw = pd.read_excel(inputs / MERIDIAN, sheet_name="LIST", dtype=str)
    raw["EMPL_HERE"] = pd.to_numeric(raw["EMPL_HERE"])
    raw["LAST_VERIFIED"] = pd.to_datetime(raw["LAST_VERIFIED"])
    raw["SECTOR"] = raw["NAICS"].str[:3].map(SECTORS)
    assert raw["LIST_ID"].is_unique and raw["PHONE"].notna().all() and raw["SECTOR"].notna().all()

    # Step 1: in-scope industries
    scoped = raw[raw["NAICS"].isin(IN_SCOPE)]
    out_of_scope = raw[~raw["NAICS"].isin(IN_SCOPE)]

    # Step 2: one record per phone number, the most recently verified
    by_phone = scoped.sort_values(["PHONE", "LAST_VERIFIED", "LIST_ID"])
    assert not by_phone.duplicated(["PHONE", "LAST_VERIFIED"]).any(), "tie on last verified date"
    unique = by_phone.drop_duplicates("PHONE", keep="last")
    dropped = by_phone[~by_phone["LIST_ID"].isin(unique["LIST_ID"])]
    dropped = dropped.merge(unique[["PHONE", "LIST_ID", "COMPANY_NAME", "LAST_VERIFIED"]],
                            on="PHONE", suffixes=("", "_KEPT"))

    # Step 3: do-not-sample list. Also stop if a listed ID was dropped as a duplicate at step 2,
    # because the record kept for that phone number would then be the business to exclude.
    dns = pd.read_excel(inputs / DO_NOT_SAMPLE, dtype=str)
    assert dns["LIST_ID"].isin(raw["LIST_ID"]).all(), "do-not-sample ID not on the Meridian list"
    assert not dns["LIST_ID"].isin(dropped["LIST_ID"]).any(), "do-not-sample ID dropped at step 2"
    removed = unique.merge(dns[["LIST_ID", "Reason"]], on="LIST_ID")
    frame = unique[~unique["LIST_ID"].isin(dns["LIST_ID"])].copy()
    dns_out = dns[dns["LIST_ID"].isin(out_of_scope["LIST_ID"])]

    # Step 4: records with no employee count cannot be put in a size group
    cleared = frame
    no_count = cleared[cleared["EMPL_HERE"].isna()]
    frame = cleared[cleared["EMPL_HERE"].notna()].copy()

    # Strata; zero employees go in 1 to 4
    for size, low, high in SIZES:
        frame.loc[frame["EMPL_HERE"].between(low, high), "SIZE"] = size
    frame["STRATUM"] = [CODES[s] for s in zip(frame["SECTOR"], frame["SIZE"])]

    # Regions; match counties regardless of case, spaces and "&" against "and"
    regions = pd.read_csv(inputs / REGIONS)
    regions["KEY"] = regions["county"].map(county_key)
    frame["KEY"] = frame["COUNTY"].map(county_key)
    frame = frame.merge(regions, on="KEY", how="left")
    assert frame["region"].notna().all(), "county without a region"
    frame["REGION"], frame["COUNTY"] = frame["region"], frame["county"]

    # Section 5 order: region, county, employees. LIST_ID only breaks ties.
    frame = frame.sort_values(["REGION", "COUNTY", "EMPL_HERE", "LIST_ID"]).reset_index(drop=True)

    info = dict(raw=raw, scoped=scoped, unique=unique, cleared=cleared, frame=frame,
                out_of_scope=out_of_scope, dropped=dropped, removed=removed, no_count=no_count, dns=dns,
                dns_out=dns_out)
    return frame, info


# ---------------------------------------------------------------- section 4: allocation
def ceil_div(a, b):
    """a / b rounded up, in whole-number arithmetic so rounding is exact."""
    return -(-a // b)


def moe(n, N):
    """Margin of error, 50 percent proportion, 95 percent confidence, with the fpc."""
    return Z * math.sqrt(0.25 / n * (N - n) / (N - 1))


def combined_moe(rows):
    """Margin for an estimate over several strata, from their total completes and population."""
    return moe(sum(r["expected"] for r in rows), sum(r["N"] for r in rows))


def allocate(frame, inputs):
    y = pd.read_excel(inputs / OUTCOMES_2024, header=3).dropna(subset=["Employees at location"])
    y = y.set_index(["Sector", "Employees at location"])
    n0 = Z ** 2 * 0.25 / TARGET ** 2
    design = []
    for s in STRATA:
        N = int(((frame["SECTOR"] == s[0]) & (frame["SIZE"] == s[1])).sum())
        completes24 = int(y.loc[s, "Usable completes"])
        reached24 = int(y.loc[s, "Mailed"] - y.loc[s, "Returned by post office"] - y.loc[s, "Closed or not eligible"])
        needed = math.ceil(n0 / (1 + (n0 - 1) / N))
        pieces = ceil_div(needed * reached24, completes24)
        take_all = s[1] == "50 or more" or 100 * pieces > TAKE_ALL_PCT * N
        main = N if take_all else pieces
        reserve = 0 if take_all else ceil_div(RESERVE_PCT * main, 100)
        expected = math.floor(main * completes24 / reached24 + 0.5)
        design.append(dict(code=CODES[s], sector=s[0], size=s[1], N=N, reached24=reached24,
                           completes24=completes24, needed=needed, pieces=pieces, take_all=take_all,
                           main=main, reserve=reserve, expected=expected, moe=moe(expected, N)))
    total = sum(r["main"] + r["reserve"] for r in design) + 1
    assert total <= KITS, f"{total} kits needed, {KITS} available"
    return design


# ---------------------------------------------------------------- section 5: selection
def systematic(N, n, u):
    """Positions (0-based) of n systematic picks from N, with random start u in [0, 1)."""
    picks = [min(int((u + i) * N / n), N - 1) for i in range(n)]
    assert len(set(picks)) == n
    return picks


def draw(frame, design):
    """
    In each sampled stratum, main + reserve are picked as one systematic sample of the ordered
    list. The reserve is then picked from those, again systematically with a random start, and the
    rest are the main sample. Every establishment in the stratum therefore has probability
    (main + reserve) / N of being picked and main / N of being in the main sample.
    """
    rng = random.Random(RANDOM_SEED)
    parts = []
    for r in design:
        stratum = frame[frame["STRATUM"] == r["code"]].reset_index(drop=True)
        both = r["main"] + r["reserve"]
        if r["take_all"]:
            picked = stratum.copy()
            picked["SAMPLE"] = "Main"
        else:
            r["start1"], r["start2"] = rng.random(), rng.random()
            picked = stratum.iloc[systematic(r["N"], both, r["start1"])].reset_index(drop=True)
            picked["SAMPLE"] = "Main"
            picked.loc[systematic(both, r["reserve"], r["start2"]), "SAMPLE"] = "Reserve"
        is_main = picked["SAMPLE"] == "Main"
        assert is_main.sum() == r["main"] and len(picked) == both
        picked["PROB_MAIN"] = (r["main"] / r["N"]) if r["main"] else None
        picked["PROB_MAIN"] = picked["PROB_MAIN"].where(is_main)
        picked["WEIGHT_MAIN"] = 1 / picked["PROB_MAIN"]
        picked["PROB_WITH_RESERVE"] = both / r["N"]
        picked["WEIGHT_WITH_RESERVE"] = r["N"] / both
        parts.append(picked)
    sample = pd.concat(parts, ignore_index=True)

    # Survey IDs in random order across the whole draw, main and reserve together
    order = sorted(range(len(sample)), key=[rng.random() for _ in range(len(sample))].__getitem__)
    ids = [0] * len(sample)
    for k, row in enumerate(order):
        ids[row] = FIRST_ID + k
    sample["SURVEY_ID"] = [str(i) for i in ids]
    return sample


# ---------------------------------------------------------------- section 8: mail file
def add_mailing(sample):
    use_mail = sample["MAIL_STATE"] == "MT"
    for out, mail, loc in [("ADDRESS", "MAIL_ADDRESS", "LOC_ADDRESS"), ("CITY", "MAIL_CITY", "LOC_CITY"),
                           ("STATE", "MAIL_STATE", "LOC_STATE"), ("ZIP", "MAIL_ZIP", "LOC_ZIP")]:
        sample[out] = sample[mail].where(use_mail, sample[loc])
    sample["ADDRESS_FROM"] = use_mail.map({True: "Mailing", False: "Street"})
    sample["COMPANY"] = sample["COMPANY_NAME"].replace(SHORT_NAMES)
    sample["ATTN"] = ATTENTION
    sample["VERSION"] = sample["SECTOR"].map(VERSION)
    for field, length in MAIL_FIELDS:
        bad = sample[sample[field].isna() | (sample[field].str.len() > length)]
        assert bad.empty, f"{field} missing or over {length} characters: {bad['COMPANY_NAME'].tolist()}"
    assert (sample["STATE"] == "MT").all() and sample["ZIP"].str.fullmatch(r"59\d{3}").all()
    assert sample["SURVEY_ID"].is_unique and not sample["SURVEY_ID"].str.startswith("99").any()


def write_mail_file(sample, path):
    fields = [f for f, _ in MAIL_FIELDS]
    main = sample[sample["SAMPLE"] == "Main"].sort_values("SURVEY_ID")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)                       # quotes any value that contains a comma
        w.writerow(fields)
        w.writerows(main[fields].values.tolist())
        w.writerow(SEED_RECORD)


# ---------------------------------------------------------------- workbook
def write_workbook(design, info, sample, path):
    wb = xlsxwriter.Workbook(path)
    wb.set_properties({"title": "2026 Seasonal Staffing and Worker Housing Survey: sample"})
    font = {"font_name": "Calibri", "font_size": 11, "valign": "vcenter"}

    def fmt(**kw):
        return wb.add_format({**font, **kw})

    TITLE = fmt(bold=True, font_size=16, font_color="#1F3B4D")
    SUB = fmt(font_color="#595959")
    LEAD = fmt(text_wrap=True, valign="top")
    HEAD = fmt(bold=True, text_wrap=True, bg_color="#1F3B4D", font_color="white", align="center", border=1,
               border_color="#BFBFBF")
    HEADL = fmt(bold=True, text_wrap=True, bg_color="#1F3B4D", font_color="white", border=1,
                border_color="#BFBFBF")
    BOLD, WRAP, TEXT, AFTER = fmt(bold=True), fmt(text_wrap=True, valign="top"), fmt(), fmt(indent=1)
    INT, DATE = fmt(num_format="#,##0"), fmt(num_format="mmm d, yyyy", align="left")
    P4, W4, D1 = fmt(num_format="0.0000"), fmt(num_format="0.0000"), fmt(num_format="0.0")
    grid = {"border": 1, "border_color": "#D9D9D9"}

    def style(total, **kw):
        extra = {"bold": True, "bg_color": "#E4ECF0"} if total else {}
        return fmt(**grid, **extra, **kw)

    # ---------------- Design table
    ws = wb.add_worksheet("Design table")
    ws.hide_gridlines(2)
    main, reserve = sum(r["main"] for r in design), sum(r["reserve"] for r in design)
    N, expected = sum(r["N"] for r in design), sum(r["expected"] for r in design)
    state = combined_moe(design)
    by_sector = {s: [r for r in design if r["sector"] == s] for s in SECTORS.values()}
    wide = [r for r in design if r["moe"] > TARGET]
    for c, w in enumerate([15, 12, 15, 14, 9, 9, 10, 12, 9, 12, 12, 46]):
        ws.set_column(c, c, w)
    ws.write("A1", "2026 Seasonal Staffing and Worker Housing Survey: sample design", TITLE)
    ws.write("A2", "Prepared for the Big Sky Hospitality Council by Lolo Peak Research Group. "
                   "Follows sampling plan v1.2, approved November 10, 2026.", SUB)
    words = {1: "one group", 2: "two groups", 3: "three groups", 4: "four groups"}
    lead = (f"In January we will mail the survey to {main:,} of the {N:,} lodging, food service and drinking "
            f"establishments on our Montana list, and we expect about {expected} usable replies. Statewide results should be "
            f"accurate to about ±{100 * state:.1f} percentage points, lodging to ±"
            f"{100 * combined_moe(by_sector['Lodging']):.1f} and food and drink to ±"
            f"{100 * combined_moe(by_sector['Food and drink']):.1f}. Within the eight groups the aim is ±10 points. "
            f"In {words.get(len(wide), str(len(wide)) + ' groups')} we expect a wider margin, even though every "
            f"establishment in them is being mailed.")
    ws.merge_range("A3:L3", lead, LEAD)
    ws.set_row(0, 24)
    ws.set_row(2, 52)
    heads = ["Sector", "Employees at location", "Establishments in the state", "Completes needed for ±10 points",
             "2024 yield", "Pieces mailed", "Held in reserve", "Share mailed (sampling fraction)", "Base weight",
             "Completes we expect", "Expected margin (points)", "Note"]
    for c, h in enumerate(heads):
        ws.write(4, c, h, HEADL if c in (0, 1, 11) else HEAD)
    ws.set_row(4, 50)

    # The rules block sits under the table; formulas refer to it
    RULES = 5 + 8 + 3 + 1                                  # first row of the rules block (0-based)
    z, tgt, res, cap, kits = [f"$E${RULES + k}" for k in (2, 3, 4, 5, 6)]
    f_pct, f_int = dict(num_format="0.0%", align="right"), dict(num_format="#,##0")
    f_wt, f_moe = dict(num_format="0.00"), dict(num_format='"±"0.0')
    row, spans = 5, {}
    for sector, rows in by_sector.items():
        first = row + 1
        for r in rows:
            x = row + 1
            fifty = r["size"] == "50 or more"
            ws.write(row, 0, sector, style(False))
            ws.write(row, 1, r["size"], style(False))
            ws.write(row, 2, r["N"], style(False, **f_int))
            ws.write_formula(row, 3, f"=ROUNDUP(({z}^2*0.25/{tgt}^2)/(1+({z}^2*0.25/{tgt}^2-1)/C{x}),0)",
                             style(False, **f_int), r["needed"])
            ws.write_formula(row, 4, f"={r['completes24']}/{r['reached24']}", style(False, **f_pct),
                             r["completes24"] / r["reached24"])
            pieces = f"=C{x}" if fifty else f"=IF(ROUNDUP(D{x}/E{x},0)>{cap}*C{x},C{x},ROUNDUP(D{x}/E{x},0))"
            ws.write_formula(row, 5, pieces, style(False, **f_int), r["main"])
            ws.write_formula(row, 6, f"=IF(F{x}=C{x},0,ROUNDUP({res}*F{x},0))", style(False, **f_int), r["reserve"])
            ws.write_formula(row, 7, f"=F{x}/C{x}", style(False, **f_pct), r["main"] / r["N"])
            ws.write_formula(row, 8, f"=C{x}/F{x}", style(False, **f_wt), r["N"] / r["main"])
            ws.write_formula(row, 9, f"=ROUND(F{x}*E{x},0)", style(False, **f_int), r["expected"])
            ws.write_formula(row, 10, f"=100*{z}*SQRT(0.25/J{x}*(C{x}-J{x})/(C{x}-1))", style(False, **f_moe),
                             100 * r["moe"])
            note = (("Everyone is mailed. " if r["take_all"] else "")
                    + ("Margin is wider than 10 points." if r["moe"] > TARGET else "")).strip()
            ws.write_formula(row, 11, f'=TRIM(IF(F{x}=C{x},"Everyone is mailed. ","")&'
                                      f'IF(K{x}>100*{tgt},"Margin is wider than 10 points.",""))',
                             style(False, indent=1), note)
            row += 1
        spans[sector] = (first, row)
        row = _total_row(ws, row, f"{sector}, all sizes", rows, style, f_int, f_pct, f_moe,
                         [(first, row)], combined_moe(rows), z, "")
    _total_row(ws, row, "State", design, style, f_int, f_pct, f_moe, list(spans.values()), state,
               z, "")
    last = row + 1
    assert last + 1 == RULES, "design table layout moved"

    ws.write(RULES, 0, "Rules from the sampling plan", BOLD)
    used = main + reserve + 1
    rules = [("Confidence multiplier (95 percent)", Z, "0.00"), ("Target margin in each group", TARGET, "0%"),
             ("Reserve, as a share of pieces mailed", RESERVE_PCT / 100, "0%"),
             ("Mail everyone if the pieces needed come to more than", TAKE_ALL_PCT / 100, "0%"),
             ("Questionnaire kits available", KITS, "#,##0")]
    for k, (label, value, nf) in enumerate(rules):
        ws.write(RULES + 1 + k, 0, label, TEXT)
        ws.write(RULES + 1 + k, 4, value, fmt(num_format=nf, align="right"))
    ws.write(RULES + 6, 0, "Kits used: pieces, reserve and one seed record", TEXT)
    ws.write_formula(RULES + 6, 4, f"=F{last}+G{last}+1", fmt(num_format="#,##0", align="right"), used)
    ws.write(RULES + 8, 0, "How to read the table", BOLD)
    notes = [
        "Establishments in the state: The places we could have picked, after removing out-of-scope businesses, duplicate "
        "listings, everyone on the do-not-sample list and records with no employee count. Each location counts once, so a "
        "chain with six restaurants is six.",
        "Completes needed: Usable replies needed to put a 50 percent result within 10 points, 95 times in 100. "
        "The plan mails every establishment with 50 or more employees whatever this figure is; it is shown there for comparison.",
        "2024 yield: Usable replies in the 2024 survey as a share of the pieces that reached an open establishment. "
        "Pieces mailed is completes needed divided by yield, rounded up.",
        "Held in reserve: Extra establishments already picked at random, mailed only if replies fall short. "
        "The decision is due February 1, 2027. The replies and margins shown assume the reserve is not used.",
        "Base weight: How many establishments each one we mail stands for, before any adjustment for non-response.",
        "Expected margin: The margin if the 2024 yield holds. Sector and state rows use the total completes and "
        "establishments in the row. The margins cover chance in who replies. They do not cover differences between "
        "those who reply and those who do not.",
    ]
    for k, text in enumerate(notes):
        term, meaning = text.split(": ", 1)
        ws.merge_range(RULES + 9 + k, 0, RULES + 9 + k, 1, term, fmt(valign="top"))
        ws.merge_range(RULES + 9 + k, 2, RULES + 9 + k, 11, meaning, WRAP)
        ws.set_row(RULES + 9 + k, 33 if len(meaning) > 130 else 18)
    ws.set_landscape()
    ws.set_paper(1)
    ws.fit_to_pages(1, 1)
    ws.set_margins(0.5, 0.5, 0.6, 0.6)
    ws.print_area(0, 0, RULES + 8 + len(notes), 11)
    ws.center_horizontally()

    # ---------------- Frame counts
    ws = wb.add_worksheet("Frame counts")
    ws.hide_gridlines(2)
    ws.set_column(0, 0, 50)
    ws.set_column(1, 4, 13)
    ws.set_column(5, 5, 70)
    ws.write("A1", "Building the frame, step by step", TITLE)
    ws.write("A2", "Meridian order 26-118473, delivered November 12, 2026. Counts are records.", SUB)
    for c, h in enumerate(["Step", "Removed", "Left", "Lodging left", "Food and drink left", "Detail"]):
        ws.write(3, c, h, HEADL if c in (0, 5) else HEAD)
    ws.set_row(3, 32)
    oos = info["out_of_scope"].groupby("NAICS_DESC").size().sort_values(ascending=False)
    reasons = info["removed"]["Reason"].value_counts()
    groups = info["dropped"].groupby("PHONE").size()
    phones = len(groups)
    steps = [("Records delivered", info["raw"], "Montana locations, NAICS 721 and 722"),
             ("1. Keep the 11 in-scope NAICS codes", info["scoped"], "; ".join(f"{k} {v}" for k, v in oos.items())),
             ("2. Keep one record per phone number", info["unique"],
              f"{phones} phone numbers had more than one record ({(groups == 1).sum()} with two, "
              f"{(groups == 2).sum()} with three). The most recently verified was kept."),
             ("3. Take out the do-not-sample list", info["cleared"],
              "; ".join(f"{k} {v}" for k, v in reasons.items())
              + f". The other {len(info['dns_out'])} of the {len(info['dns'])} on the list are "
                f"caterers, already out at step 1."),
             ("4. Take out records with no employee count", info["frame"],
              "Employee count is blank on the Meridian list, so there is no size group to put them in.")]
    DW, GI = fmt(**grid, text_wrap=True, indent=1), fmt(**grid, num_format="#,##0")
    for i, (label, df, detail) in enumerate(steps):
        r = 4 + i
        n = len(df)
        lod = int((df["SECTOR"] == "Lodging").sum())
        ws.write(r, 0, label, fmt(**grid))
        if i:
            ws.write_formula(r, 1, f"=C{r}-C{r + 1}", GI, len(steps[i - 1][1]) - n)
        else:
            ws.write_blank(r, 1, None, GI)
        ws.write_formula(r, 2, f"=D{r + 1}+E{r + 1}", GI, n)
        ws.write(r, 3, lod, GI)
        ws.write(r, 4, n - lod, GI)
        ws.write(r, 5, detail, DW)
        ws.set_row(r, 32)
    ws.write("A11", "Population by stratum", BOLD)
    for c, h in enumerate(["Stratum", "2026 frame", "2024 frame", "Change"]):
        ws.write(11, c, h, HEAD if c else HEADL)
    y24 = info["y24"]
    for i, r in enumerate(design):
        x = 12 + i
        ws.write(x, 0, f"{r['code']}  {r['sector']}, {r['size']}", fmt(**grid))
        ws.write(x, 1, r["N"], GI)
        ws.write(x, 2, y24[i], GI)
        ws.write_formula(x, 3, f"=B{x + 1}/C{x + 1}-1", fmt(**grid, num_format="+0.0%;-0.0%;0.0%"), r["N"] / y24[i] - 1)
    ws.write(20, 0, "Total", style(True))
    ws.write_formula(20, 1, "=SUM(B13:B20)", style(True, **f_int), N)
    ws.write_formula(20, 2, "=SUM(C13:C20)", style(True, **f_int), sum(y24))
    ws.write_formula(20, 3, "=B21/C21-1", style(True, num_format="+0.0%;-0.0%;0.0%"), N / sum(y24) - 1)
    f = info["frame"]
    zero = int((f["EMPL_HERE"] == 0).sum())
    ws.write(22, 0, f"{zero} frame records have an employee count of zero. "
                    f"They are in the 1 to 4 strata, as the plan says.", TEXT)
    ws.write(23, 0, "Employee counts are Meridian's: "
                    f"{(f['EMPL_BASIS'] == 'Reported').mean():.0%} reported by the business, "
                    f"{(f['EMPL_BASIS'] == 'Modeled').mean():.0%} modeled.", TEXT)
    ws.set_landscape()
    ws.fit_to_pages(1, 1)

    # ---------------- Selected
    ws = wb.add_worksheet("Selected")
    cols = [("SURVEY_ID", "Survey ID", 10, TEXT), ("SAMPLE", "Sample", 9, TEXT), ("STRATUM", "Stratum", 8, TEXT),
            ("SECTOR", "Sector", 14, TEXT), ("SIZE", "Size", 11, TEXT), ("LIST_ID", "Meridian ID", 12, TEXT),
            ("COMPANY_NAME", "Business name", 42, TEXT), ("NAICS", "NAICS", 8, TEXT),
            ("EMPL_HERE", "Employees here", 11, INT), ("REGION", "Region", 15, AFTER), ("COUNTY", "County", 15, TEXT),
            ("PROB_MAIN", "Probability, main", 12, P4), ("WEIGHT_MAIN", "Base weight, main", 12, W4),
            ("PROB_WITH_RESERVE", "Probability if reserve released", 13, P4),
            ("WEIGHT_WITH_RESERVE", "Base weight if reserve released", 13, W4), ("VERSION", "Version", 9, AFTER),
            ("COMPANY", "Name on label", 40, TEXT), ("ADDRESS", "Address on label", 27, TEXT),
            ("CITY", "City", 21, TEXT), ("STATE", "State", 6, TEXT), ("ZIP", "ZIP", 7, TEXT),
            ("ADDRESS_FROM", "Address used", 10, TEXT), ("PHONE", "Phone", 13, TEXT)]
    out = sample.sort_values(["SAMPLE", "STRATUM", "SURVEY_ID"],
                             key=lambda s: s.map({c: i for i, c in enumerate(CODES.values())}) if s.name == "STRATUM" else s)
    for c, (key, head, width, f_) in enumerate(cols):
        ws.set_column(c, c, width)
        ws.write(0, c, head, HEADL)
        for i, v in enumerate(out[key].tolist(), start=1):
            if v is None or v != v:
                continue
            ws.write_string(i, c, v, f_) if isinstance(v, str) else ws.write_number(i, c, v, f_)
    ws.set_row(0, 48)
    ws.freeze_panes(1, 7)
    ws.autofilter(0, 0, len(out), len(cols) - 1)
    ws.ignore_errors({"number_stored_as_text": f"A1:W{len(out) + 1}"})
    ws.set_landscape()
    ws.set_paper(1)
    ws.repeat_rows(0)
    ws.fit_to_pages(1, 0)

    # ---------------- Draw record
    ws = wb.add_worksheet("Draw record")
    ws.hide_gridlines(2)
    ws.set_column(0, 0, 32)
    ws.set_column(1, 11, 12)
    ws.write("A1", "How the sample was drawn", TITLE)
    ws.write("A2", "Random seed", BOLD)
    ws.write("B2", RANDOM_SEED, fmt(bold=True, num_format="0", align="left"))
    heads = ["Stratum", "Population", "Main", "Reserve", "Interval", "Random start", "Reserve interval",
             "Reserve start", "Base weight, main", "Base weight if reserve released", "Sum of main weights",
             "Sum of weights with reserve"]
    for c, h in enumerate(heads):
        ws.write(3, c, h, HEAD if c else HEADL)
    ws.set_row(3, 48)
    G = lambda nf: fmt(**grid, num_format=nf)
    for i, r in enumerate(design):
        x = 4 + i
        s = sample[sample["STRATUM"] == r["code"]]
        both = r["main"] + r["reserve"]
        ws.write(x, 0, f"{r['code']}  {r['sector']}, {r['size']}", fmt(**grid))
        vals = [(r["N"], "#,##0"), (r["main"], "#,##0"), (r["reserve"], "#,##0")]
        if r["take_all"]:
            vals += [("All taken", "@"), ("", "@"), ("", "@"), ("", "@")]
        else:
            vals += [(r["N"] / both, "0.0000"), (r["start1"] * r["N"] / both, "0.0000"),
                     (both / r["reserve"], "0.0000"), (r["start2"] * both / r["reserve"], "0.0000")]
        vals += [(r["N"] / r["main"], "0.0000"), (r["N"] / both, "0.0000"),
                 (s["WEIGHT_MAIN"].sum(), "#,##0.0"), (s["WEIGHT_WITH_RESERVE"].sum(), "#,##0.0")]
        for c, (v, nf) in enumerate(vals, start=1):
            ws.write(x, c, v, G(nf))
    for k, text in enumerate([
        "Each sampled stratum was sorted by region, county and employees at the location, with the Meridian ID "
        "to break ties. Regions and counties run in alphabetical order.",
        "Main and reserve were picked together, as one systematic sample at the interval and random start shown. Pick i "
        "(from 0) is the record containing the point start + i × interval.",
        "The reserve was then picked from that list at the reserve interval and start. The rest are the main sample. "
        "Each part is an equal-probability sample of the stratum.",
        "Survey IDs run from 100001 in random order over main and reserve together, so the mail file has gaps where "
        "the reserve sits. IDs beginning with 99 are seed records.",
        "Completes needed = n0 / (1 + (n0 - 1) / N), with n0 = 1.96² × 0.25 / 0.10² = 96.04, rounded up once at the end.",
    ]):
        ws.merge_range(13 + k, 0, 13 + k, 11, text, WRAP)
        ws.set_row(13 + k, 32 if len(text) > 150 else 18)
    ws.set_landscape()
    ws.fit_to_pages(1, 1)

    # ---------------- Spread check
    ws = wb.add_worksheet("Spread check")
    ws.hide_gridlines(2)
    ws.set_column(0, 0, 32)
    ws.set_column(1, 14, 10)
    ws.write("A1", "Main sample by region: drawn against expected", TITLE)
    ws.write("A2", "Expected is the region's share of the stratum times the pieces mailed. Sampled strata only.", SUB)
    sampled = [r for r in design if not r["take_all"]]
    ws.write(3, 0, "Region", HEADL)
    for j, r in enumerate(sampled):
        ws.merge_range(3, 1 + 2 * j, 3, 2 + 2 * j, f"{r['code']}  {r['sector']}, {r['size']}", HEAD)
        ws.write(4, 1 + 2 * j, "Expected", HEAD)
        ws.write(4, 2 + 2 * j, "Drawn", HEAD)
    ws.write(4, 0, "", HEADL)
    ws.set_row(3, 32)
    m = sample[sample["SAMPLE"] == "Main"]
    region_list = sorted(f["REGION"].unique())
    for i, reg in enumerate(region_list):
        ws.write(5 + i, 0, reg, fmt(**grid))
        for j, r in enumerate(sampled):
            share = ((f["STRATUM"] == r["code"]) & (f["REGION"] == reg)).sum() / r["N"]
            ws.write(5 + i, 1 + 2 * j, share * r["main"], G("0.0"))
            ws.write(5 + i, 2 + 2 * j, int(((m["STRATUM"] == r["code"]) & (m["REGION"] == reg)).sum()), G("0"))
    b = 5 + len(region_list) + 1
    ws.write(b, 0, "Average employees at the location", BOLD)
    for i, (label, df) in enumerate([("Frame", f), ("Main sample", m)]):
        ws.write(b + 1 + i, 0, label, fmt(**grid))
        for j, r in enumerate(sampled):
            d = df[df["STRATUM"] == r["code"]]
            ws.merge_range(b + 1 + i, 1 + 2 * j, b + 1 + i, 2 + 2 * j, d["EMPL_HERE"].mean(), G("0.00"))
    ws.set_landscape()
    ws.fit_to_pages(1, 1)

    # ---------------- Shortened names
    ws = wb.add_worksheet("Shortened names")
    ws.hide_gridlines(2)
    heads = [("Survey ID", 10), ("Sample", 10), ("Name on the Meridian list", 66), ("Length", 8),
             ("Name on the label", 42), ("Length", 8), ("City", 20)]
    for c, (h, w) in enumerate(heads):
        ws.set_column(c, c, w)
        ws.write(0, c, h, HEADL)
    short = sample[sample["COMPANY"] != sample["COMPANY_NAME"]].sort_values(["SAMPLE", "COMPANY_NAME"])
    for i, t in enumerate(short.itertuples(), start=1):
        for c, v in enumerate([t.SURVEY_ID, t.SAMPLE, t.COMPANY_NAME, len(t.COMPANY_NAME), t.COMPANY, len(t.COMPANY), t.CITY]):
            ws.write(i, c, v, AFTER if c in (4, 6) else TEXT)
    ws.freeze_panes(1, 0)
    ws.ignore_errors({"number_stored_as_text": "A1:A100"})
    ws.set_landscape()
    ws.fit_to_pages(1, 0)

    # ---------------- Removed records
    ws = wb.add_worksheet("Removed records")
    ws.hide_gridlines(2)
    heads = [("Step", 26), ("Meridian ID", 12), ("Business name", 44), ("City", 20), ("Phone", 14), ("Last verified", 13),
             ("Reason", 42), ("ID kept instead", 14), ("Name kept instead", 38), ("Kept record verified", 13)]
    for c, (h, w) in enumerate(heads):
        ws.set_column(c, c, w)
        ws.write(0, c, h, HEADL)
    ws.set_row(0, 32)
    rows = [["2. Same phone number", t.LIST_ID, t.COMPANY_NAME, t.LOC_CITY, t.PHONE, t.LAST_VERIFIED, "Duplicate, older record",
             t.LIST_ID_KEPT, t.COMPANY_NAME_KEPT, t.LAST_VERIFIED_KEPT] for t in info["dropped"].itertuples()]
    rows += [["3. Do-not-sample list", t.LIST_ID, t.COMPANY_NAME, t.LOC_CITY, t.PHONE, t.LAST_VERIFIED, t.Reason]
             for t in info["removed"].sort_values(["Reason", "COMPANY_NAME"]).itertuples()]
    rows += [["4. No employee count", t.LIST_ID, t.COMPANY_NAME, t.LOC_CITY, t.PHONE, t.LAST_VERIFIED, "Employee count blank"]
             for t in info["no_count"].sort_values("COMPANY_NAME").itertuples()]
    for i, values in enumerate(rows, start=1):
        for c, v in enumerate(values):
            if isinstance(v, pd.Timestamp):
                ws.write_datetime(i, c, v.to_pydatetime(), DATE)
            else:
                ws.write(i, c, v, TEXT)
    ws.freeze_panes(1, 0)
    ws.autofilter(0, 0, len(rows), len(heads) - 1)
    ws.set_landscape()
    ws.fit_to_pages(1, 0)
    wb.close()


def _total_row(ws, row, label, rows, style, f_int, f_pct, f_moe, spans, margin, z, note):
    """Write a sector or state total. spans = stratum row ranges that the sums run over."""
    x = row + 1
    sums = {"C": "N", "F": "main", "G": "reserve", "J": "expected"}
    ws.merge_range(row, 0, row, 1, label, style(True))
    for col, key in sums.items():
        formula = "=" + "+".join(f"SUM({col}{a}:{col}{b})" for a, b in spans)
        ws.write_formula(row, "ABCDEFGHIJKL".index(col), formula, style(True, **f_int), sum(r[key] for r in rows))
    for c in (3, 4, 8, 11):
        ws.write(row, c, note, style(True))
    ws.write_formula(row, 7, f"=F{x}/C{x}", style(True, **f_pct), sum(r["main"] for r in rows) / sum(r["N"] for r in rows))
    ws.write_formula(row, 10, f"=100*{z}*SQRT(0.25/J{x}*(C{x}-J{x})/(C{x}-1))", style(True, **f_moe), 100 * margin)
    return row + 1


# ---------------------------------------------------------------- run
def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="Draw the 2026 staffing and housing survey sample")
    ap.add_argument("--inputs", type=Path, default=here.parent / "inputs")
    ap.add_argument("--output", type=Path, default=here)
    args = ap.parse_args()

    frame, info = build_frame(args.inputs)
    y = pd.read_excel(args.inputs / OUTCOMES_2024, header=3).dropna(subset=["Employees at location"])
    info["y24"] = [int(v) for v in y.set_index(["Sector", "Employees at location"]).loc[STRATA, "In frame"]]
    design = allocate(frame, args.inputs)
    sample = draw(frame, design)
    add_mailing(sample)
    args.output.mkdir(parents=True, exist_ok=True)
    write_mail_file(sample, args.output / MAIL_FILE)
    write_workbook(design, info, sample, args.output / WORKBOOK)

    print("Records:", " > ".join(f"{len(info[k]):,}" for k in ("raw", "scoped", "unique", "cleared", "frame")))
    for r in design:
        print(f"{r['code']} {r['sector']:<15}{r['size']:<11} N {r['N']:>5}  needed {r['needed']:>3}  main {r['main']:>4}  "
              f"reserve {r['reserve']:>3}  expect {r['expected']:>3}  margin {100 * r['moe']:.1f}")
    n_main = sum(r["main"] for r in design)
    n_res = sum(r["reserve"] for r in design)
    print(f"Main {n_main:,}, reserve {n_res}, seed record 1: {n_main + n_res + 1:,} of {KITS:,} kits. "
          f"State margin {100 * combined_moe(design):.1f}")


if __name__ == "__main__":
    main()
