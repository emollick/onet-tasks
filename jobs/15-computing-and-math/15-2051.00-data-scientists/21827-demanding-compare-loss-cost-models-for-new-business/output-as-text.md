# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/build\_scorecard.py

[Open the file](output/code/build_scorecard.py) · Python code, 25 KB

```
"""Figure and Excel scorecard for loss_cost_comparison.py.  Presentation only; no analysis here."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import Workbook
from openpyxl.drawing.image import Image
from openpyxl.styles import Alignment, Border, PatternFill, Side
from openpyxl.styles import Font as _Font
from openpyxl.utils import get_column_letter as L

def Font(**k): return _Font(name="Calibri", **({"size": 11} | k))


BLUE, ORANGE, INK = "#1F5A8A", "#C8641B", "#222222"
HEAD, PICK, GREY = PatternFill("solid", fgColor="1F3A54"), PatternFill("solid", fgColor="E3EEF7"), PatternFill("solid", fgColor="F3F3F3")
THIN = Side(style="thin", color="C8C8C8")
ORDER = ["FS-26", "Larkmoor", "GBM v7", "TWD-26", "NB-2023"]
NAME = {"FS-26": "FS-26 (Tuan's frequency and severity GLMs)", "Larkmoor": "Larkmoor VCI 4.2, with our plan factors", "GBM v7": "GBM v7 (Samuel)",
        "TWD-26": "TWD-26 (Tuan's single Tweedie GLM)", "NB-2023": "NB-2023 (current plan)"}
SHORT = {"FS-26": "FS-26", "Larkmoor": "Larkmoor", "GBM v7": "GBM v7", "TWD-26": "TWD-26", "NB-2023": "Current plan"}


def figure(R, T, path):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.75), sharey=True)
    for a, m, t in zip(ax, ["NB-2023", "GBM v7"], ["FS-26 against the current plan", "FS-26 against the GBM"]):
        x = T["two_way"].query("rival_model == @m")
        a.plot(x.fifth, x["rival"], "-s", color=ORANGE, ms=4.5, lw=1.6)
        a.plot(x.fifth, x["FS-26"], "-o", color=BLUE, ms=4.5, lw=1.6)
        a.plot(x.fifth, x["actual"], "D", color=INK, ms=7, zorder=5)
        a.set_title(t, fontsize=9.5, loc="left", fontweight="bold")
        a.set_xticks(range(1, 6), ["FS-26\nfar lower", "2", "3", "4", "FS-26\nfar higher"])
        a.grid(axis="y", color="#E4E4E4", lw=.7); a.set_axisbelow(True); a.set_ylim(0, 1090); a.set_xlim(.75, 5.9)
        a.spines[["top", "right"]].set_visible(False)
        e = x.iloc[-1]
        for v, lab, c in [(e["FS-26"], "FS-26", BLUE), (e["actual"], "Actual", INK), (e["rival"], "Current" if m == "NB-2023" else "GBM", ORANGE)]:
            a.annotate(lab, (5, v), xytext=(8, 0), textcoords="offset points", color=c, va="center", fontsize=8.5, fontweight="bold")
    ax[0].yaxis.set_major_formatter(lambda v, _: f"${v:,.0f}")
    ax[0].set_ylabel("Loss cost per pet-year")
    fig.tight_layout(w_pad=1.5); fig.savefig(path, dpi=220); plt.close(fig)


class Sheet:
    def __init__(s, wb, title, widths, first=False):
        s.ws = wb.active if first else wb.create_sheet()
        s.ws.title, s.r, s.n = title, 1, len(widths)
        s.ws.sheet_view.showGridLines = False
        for i, w in enumerate(widths): s.ws.column_dimensions[L(i + 1)].width = w
        s.width = sum(widths)
        p = s.ws.page_setup; p.orientation, p.fitToWidth, p.fitToHeight = "landscape", 1, 0
        s.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def text(s, t, bold=False, size=11, gap=0, color="222222"):
        c = s.ws.cell(s.r, 1, t); c.font = Font(bold=bold, size=size, color=color)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        s.ws.merge_cells(start_row=s.r, start_column=1, end_row=s.r, end_column=s.n)
        s.ws.row_dimensions[s.r].height = (size * 1.38) * max(1, -(-len(t) * (size / 11) * 1.04 // s.width))
        s.r += 1 + gap

    def head(s, cells, h=32):
        for i, v in enumerate(cells):
            c = s.ws.cell(s.r, i + 1, v); c.font = Font(bold=True, color="FFFFFF"); c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
        s.ws.row_dimensions[s.r].height = h; s.r += 1

    def band(s, t):
        s.ws.merge_cells(start_row=s.r, start_column=1, end_row=s.r, end_column=s.n)
        s.row([t], fill=GREY, bold=True)

    def row(s, cells, fmts=None, fill=None, bold=False, wrap=False, h=None):
        for i, v in enumerate(cells):
            c = s.ws.cell(s.r, i + 1, v); c.border = Border(bottom=THIN); c.font = Font(bold=bold)
            c.alignment = Alignment(vertical="top" if wrap else "center", wrap_text=wrap or i == 0, horizontal="left" if (i == 0 or wrap) else "center")
            if fmts and i < len(fmts) and fmts[i]: c.number_format = fmts[i]
            if fill: c.fill = fill
        if h: s.ws.row_dimensions[s.r].height = h
        s.r += 1
        return s.r - 1


rng = lambda v, f="{:.3f}": f"{f.format(v[0])} to {f.format(v[1])}"


def workbook(R, T, path):
    wb, M = Workbook(), R["main"]
    # ------------------------------------------------ 1 scorecard
    s = Sheet(wb, "Scorecard", [43, 11, 17, 13, 18, 14, 12, 17, 15, 15, 44], first=True)
    s.text("Loss cost model scorecard for new-business quotes (NB-2027.1)", True, 15)
    s.text("Replaces the 29 September draft. HO-26, claims paid to 31 August 2026 and projected to 12 months.", gap=1, color="555555")
    s.text("Best for this use: FS-26, with the average-claim correction shown on sheet 'FS-26 correction'.", True, 12)
    s.text(f"It ranks new customers by cost better than each of the other four in all 2,000 resamples of the data. Test group: {R['main_pets']:,} pets enrolled 1 October 2025 to 31 March 2026, "
           f"{R['main_py']:,.0f} pet-years, {R['main_claims']:,} claims, ${R['main_lc']:,.0f} a pet-year. Every model is held to its answer on the day of the quote.", gap=1)
    s.head(["Model", "Ranking score (Gini)", "95% range", "FS-26 lead", "95% range of lead", "Resamples FS-26 ahead", "Fit (deviance explained)", "95% range", "Predicted per $1 actual, new customers",
            "Share of claim $ in costliest fifth", "Can the engine run it as delivered?"], 62)
    run = {"FS-26": "Yes. Factor tables must include the average-claim correction.", "Larkmoor": f"Partly. No index for designer crosses ({R['nm_share_new']:.1%} of new pets); those quote on the current plan.",
           "GBM v7": "No. It needs claims history, which is not in the quote call. Scored here as a pet with none.", "TWD-26": "Yes.", "NB-2023": "Yes. In use today."}
    top = s.r
    for m in ORDER:
        x = M[m]
        s.row([NAME[m], x["gini"], rng(x["gini_ci"]), None if m == "FS-26" else f"=B${top}-B{s.r}", None if m == "FS-26" else rng(x["lead_ci"]), None if m == "FS-26" else x["p_ahead"],
               x["fit"], rng(x["fit_ci"], "{:.1%}"), "no dollar level" if m == "Larkmoor" else x["level"], R["top20"][m], run[m]],
              [None, "0.000", None, "0.000", None, "0.0%", "0.0%", None, "0.00", "0.0%"], PICK if m == "FS-26" else None, m == "FS-26", h=33)
        s.ws.cell(s.r - 1, 11).alignment = Alignment(wrap_text=True, vertical="center")
    s.r += 1
    s.text("How to read it", True)
    for t in ["Ranking score (Gini): line pets up from cheapest to costliest by the model, then see how unevenly actual claim dollars fall along the line. 0 means the model sorts no better than chance. Higher is better. It ignores overall level, which the engine sets separately.",
              "The ranges of single scores overlap because all models face the same large claims. The test of one model against another is the range of the lead, which is measured on the same resampled pets each time.",
              f"Fit: share of deviance explained at Tweedie power 1.55, after each model is re-based to the actual total. FS-26 leads every model here too ({R['main']['_first_fit']:.1%} of resamples have it first).",
              "Second place is not settled. Larkmoor, the GBM and TWD-26 are too close to separate on this group.",
              "Costliest fifth: share of all claim dollars that came from the 20% of pet-years the model rated highest."]: s.text(t)

    # ------------------------------------------------ 2 level
    s = Sheet(wb, "Overall level", [44, 19, 19, 16, 17, 18])
    s.text("How far off is each model's overall level?", True, 15)
    s.text("Predicted divided by actual. 0.90 means the model predicts 90 cents for each dollar of claims. The multiplier is what the base loss cost would have to make up.", gap=1)
    for name, v in R["level"].items():
        s.text(name, True, 12)
        s.text(f"Claims paid ${v['paid_usd']/1e6:,.1f}M, projected to 12 months ${v['actual_usd']/1e6:,.1f}M. {v['pet_years']:,.0f} pet-years after sampling weights.", color="555555")
        s.head(["Model", "Predicted $", "Actual $", "Predicted / actual", "95% range", "Multiplier to reach actual"])
        for m in ORDER:
            if m == "Larkmoor":
                s.row([NAME[m], "index only", v["actual_usd"], "n/a", "n/a", "n/a"], [None, None, "#,##0"]); continue
            x = v["models"][m]; r = s.r
            s.row([NAME[m], x["pred_usd"], v["actual_usd"], f"=B{r}/C{r}", rng(x["ci"], "{:.2f}"), f"=C{r}/B{r}"], [None, "#,##0", "#,##0", "0.00", None, "0.00"], PICK if m == "FS-26" else None)
        s.r += 1
    for t in ["Level does not decide the choice. The engine turns each model into relativities and Actuarial solves one base loss cost for whichever is chosen (PA-2026-118, section 2).",
              "A model's level on new customers differs from its level on the whole book, so a base solved on the whole book would miss on new business. The plan applies to first-term quotes only.",
              "New customers have been followed for one or two policy quarters. The first quarter is cheaper (illness cover starts after 14 days), so a full first term will cost more than this group shows. The first-term block covers all four quarters.",
              "GBM v7: the whole-book and first-term blocks use its scores as delivered, with live claims history. All HO-26 and first-term blocks also include July to September 2025, which it was fitted on.",
              f"Larkmoor is relative to its own national panel, so it has no dollar level. Its average on our book is {R['vci_mean_book']:.2f} against a panel average of 1.00.",
              "These levels are for policy quarters starting July 2025 to March 2026. None of them is a forecast of 2027 cost."]: s.text(t)

    # ------------------------------------------------ 3 larkmoor
    s = Sheet(wb, "Larkmoor R2", [46, 22, 24, 26])
    s.text("Larkmoor's 0.68 and our single digits are different measurements", True, 15)
    s.text("Larkmoor averages cost within breed-by-age groups of 100 or more pet-years, then computes R². That removes the luck of the individual pet. Ours are for one pet at a time. "
           "Below, every model is measured both ways on the same pets: those Larkmoor can score, with our plan factors applied to its index.", gap=1)
    for name, v in R["r2"].items():
        s.text(f"{name}: {v['FS-26']['cells']} groups of 100 or more pet-years", True, 12)
        s.head(["Model", "R² on group averages (Larkmoor's method)", "R² one pet, one quarter", "95% range, FS-26 minus this model, one pet"], 48)
        for m in ORDER:
            s.row([NAME[m] + (" *" if m == "GBM v7" and name.startswith("All") else ""), v[m]["r2_cell"], v[m]["r2_row"], None if m == "FS-26" else rng(v[m]["r2_row_fs_minus_this"], "{:+.1%}")],
                  [None, "0.00", "0.0%"], PICK if m == "FS-26" else None)
        s.r += 1
    b = R["r2_min50"]
    s.text(f"With a 50 pet-year minimum on new customers ({b['FS-26']['cells']} groups): " + ", ".join(f"{SHORT[m]} {b[m]['r2_cell']:.2f}" for m in ORDER) + ".")
    s.text("One pet at a time, Larkmoor's R² on new customers is higher than FS-26's, but the range of the difference runs from well below zero to above it. R² squares the errors, so a few very large claims and the older pets that FS-26 over-predicts decide it.")
    s.text("* On all of HO-26 the GBM has live claims history and has been fitted on the July to September quarters. Neither holds at a quote. Use the new-customer block for it.")
    s.text("Larkmoor's published 0.68 is against full vet invoices in its national panel. It states that it has not tested the index against our claims.")

    # ------------------------------------------------ 4 disagreement
    s = Sheet(wb, "Where models disagree", [34, 16, 16, 16, 16, 22])
    s.text("When two models disagree, which one do the claims support?", True, 15)
    s.text("New customers sorted by how much higher FS-26 is than the other model, then cut into fifths. Dollars per pet-year, both models re-based to the actual total.", gap=1)
    for m in ORDER[1:]:
        s.text(f"FS-26 against {NAME[m]}", True, 12)
        s.head(["Fifth of pet-years", "Pet-years", "FS-26", SHORT[m], "Actual", "Closer to actual"])
        for x in T["two_way"].query("rival_model == @m").itertuples():
            r = s.r
            s.row([{1: "1  FS-26 furthest below", 5: "5  FS-26 furthest above"}.get(x.fifth, str(x.fifth)), x.pet_years, x._3, x.rival, x.actual,
                   f'=IF(ABS(C{r}-E{r})<ABS(D{r}-E{r}),"FS-26","{SHORT[m]}")'], [None, "#,##0", "$#,##0", "$#,##0", "$#,##0"])
        s.r += 1
    s.ws.add_image(_img(path.parent / "fig_memo.png", 690), "H3")

    # ------------------------------------------------ 5 robustness
    s = Sheet(wb, "Robustness", [58, 10] + [11] * 5 + [15] + [11] * 5 + [15])
    s.text("Does the answer change if we make other reasonable choices?", True, 15)
    s.text("FS-26 has the highest ranking score in every row. On fit it is behind only where the GBM has already seen the claims. 2,000 resamples of pets for the main test, 1,000 for the others.", gap=1)
    s.head(["Check", "Pets"] + [f"Gini {SHORT[m]}" for m in ORDER] + ["Resamples FS-26 first, Gini"] + [f"Fit {SHORT[m]}" for m in ORDER] + ["Resamples FS-26 first, fit"], 48)
    for c in R["checks"]:
        s.row([c["check"], c["pets"]] + [c[m] if c[m] is not None else "n/a" for m in ORDER] + [c["p_first"]] + [c[m + " fit"] if c[m + " fit"] is not None else "n/a" for m in ORDER] + [c["p_first_fit"]],
              [None, "#,##0"] + ["0.000"] * 5 + ["0.0%"] + ["0.0%"] * 5 + ["0.0%"], PICK if c["check"] == "Main test" else None, h=31 if len(c["check"]) > 56 else None)
    s.ws.freeze_panes = s.ws.cell(5, 2)
    s.r += 1
    s.text("Without the correction FS-26 still comes first, but the lead over Larkmoor is no longer clear. Cats alone are a small group (4,400 pets) and the lead there is likely, not certain.")
    s.text("Resampling measures chance variation in these pets. It does not measure change between now and 2027.")

    # ------------------------------------------------ 6 GBM
    s = Sheet(wb, "GBM v7", [60, 14, 14, 14, 18])
    s.text("Why the GBM led the draft and does not lead here", True, 15)
    g, h, n = R["gbm_seen"], R["history"], R["renewal"]
    s.head(["Ranking score (Gini)", "Pets", "GBM v7", "FS-26", "GBM minus FS-26"])
    def line(lab, pets, a, b): r = s.r; s.row([lab, pets, a, b, f"=C{r}-D{r}"], [None, "#,##0", "0.000", "0.000", "+0.000;-0.000"], h=31 if len(lab) > 58 else None)
    s.band("1. It was tuned and refitted on HO-26 quarters starting July to September 2025")
    for k, v in g.items(): line("First policy quarter. " + k, v["pets"], v["GBM v7"], v["FS-26"])
    s.band("2. It uses the pet's claims in the last 12 months, updated every quarter")
    line("New customers since October, score fixed at the quote (main test)", R["main_pets"], M["GBM v7"]["gini"], M["FS-26"]["gini"])
    line("Same pets, GBM allowed to see claims as they happen; FS-26 at quote", R["main_pets"], h["GBM v7"]["gini"], h["FS-26"]["gini"])
    s.band("3. On renewals, where history is known, it is the stronger model")
    line("First quarter after renewal, October 2025 to March 2026", R["renewal_pets"], n["GBM v7"]["gini"], n["FS-26"]["gini"])
    s.r += 1
    s.text("At a quote the engine makes one call, sends no claims history, and fixes the result for 12 months (PA-2026-118, section 3). New pets have no history with us, so the fair score is the one from the first policy quarter.")
    s.text("A GBM built without claims history could do better or worse than 0.301. That cannot be learned from these scores.")
    s.text("All of these renewal pets also had a July to September quarter in the GBM's fitting data, so treat the renewal gap as promising, not proven.")

    # ------------------------------------------------ 7 segments
    s = Sheet(wb, "By group", [24, 12, 14] + [13] * 5)
    s.text("Actual divided by predicted, by group of new customers", True, 15)
    s.text("Each model re-based to the actual total. Above 1.00 the model is too low for the group; below 1.00 it is too high. Main test group.", gap=1)
    sg = T["segments"].query("sample == 'main'")
    for lab in sg.split.unique() if hasattr(sg.split, "unique") else sg["split"].unique():
        s.head([lab, "Pet-years", "Actual $ per pet-year"] + [SHORT[m] for m in ORDER])
        for _, x in sg[sg["split"] == lab].iterrows():
            s.row([str(x["group"]), x["pet_years"], x["actual"]] + [x[m] for m in ORDER], [None, "#,##0", "$#,##0"] + ["0.00"] * 5, GREY if x["pet_years"] < 450 else None)
        s.r += 1
    o = R["old_fs_ae"]
    s.text("Shaded rows have under 450 pet-years. One or two large claims can move them, so do not read them as findings.")
    s.text(f"Pets aged 9 or more at quote: FS-26 is at {o[0]:.2f} (95% range {o[1]:.2f} to {o[2]:.2f}; {R['old_pets']:,} pets, {R['old_share_claims']:.0%} of claim dollars). It predicts more than these pets have cost so far. On the whole book at the same ages it is at {R['old_fs_ae_book']:.2f}. TWD-26 shows the same pattern.")

    # ------------------------------------------------ 8 correction
    s = Sheet(wb, "FS-26 correction", [12, 12, 16, 18, 20, 22, 24])
    s.text("FS-26 must be multiplied by an average-claim factor", True, 15)
    s.text("FS-26's severity part predicts the logarithm of a claim. Turning that back into dollars directly gives the middle (median) claim. Vet claims have a long expensive tail, so the average claim is higher, and by more for older animals. "
           "The factor is EXP(SD² / 2), using the SDs on Tuan's model card. Nothing is refitted.", gap=1)
    s.head(["Species", "Age band", "SD on model card", "Factor to apply", "SD seen in HO-26", "Factor seen in HO-26", "Single-claim rows checked"], 34)
    for x in T["claim_spread"].itertuples():
        s.row([x.species, x.age_band, x.card_sd, f"=EXP(C{s.r}^2/2)", x.holdout_sd, x.holdout_factor, x.claims], [None, None, "0.00", "0.00", "0.00", "0.00", "#,##0"])
    s.r += 1
    s.text("The spread seen in HO-26 matches the card. The factors seen for young animals run a little above the card, probably because claim costs have risen since FS-26 was fitted.")
    s.text("The factor changes in steps at 12 months, 5 years and 9 years. A dog's FS-26 cost goes up about 47% at its fifth birthday, almost all of it from the step; the current plan steps up 28% there. Worth smoothing before factor tables go to Rating Systems.")

    # ------------------------------------------------ 9 development
    s = Sheet(wb, "Claims development", [20] + [12.5] * 13)
    s.text("Projecting claims paid to 31 August 2026 out to 12 months", True, 15)
    s.text("Cumulative net paid from paid_development_2026-08.xlsx. Factors are dollar-weighted across all rows. Each HO-26 row is projected by the number of months from the month it ended to August 2026.", gap=1)
    s.head(["Quarter ended"] + [f"Month {i}" for i in range(13)], 20)
    a = s.r
    for x in T["triangle"].itertuples(index=False):
        s.row([pd.Timestamp(x[0]).strftime("%b %Y")] + [None if pd.isna(v) else v for v in x[1:]], [None] + ["#,##0"] * 13)
    z = s.r - 1; s.r += 1
    r1 = s.r
    s.row(["Month to next"] + [f'=SUMIF({L(j+3)}{a}:{L(j+3)}{z},">0")/SUMIFS({L(j+2)}{a}:{L(j+2)}{z},{L(j+3)}{a}:{L(j+3)}{z},">0")' for j in range(12)], [None] + ["0.0000"] * 13)
    s.row(["To month 12"] + [f"={L(j+2)}{r1}*{L(j+3)}{r1+1}" for j in range(12)] + [1], [None] + ["0.0000"] * 13, PICK, True)
    s.r += 1
    s.text(f"HO-26 ages run from month 2 (quarters ended June 2026) upward. Overall this raises claims by {R['dev_uplift_book']-1:.1%} on the whole book and {R['dev_uplift_main']-1:.1%} on new customers since October. It does not change the order of the models. The table combines new and existing customers, so a difference in payment speed between them would not show.")

    # ------------------------------------------------ 10 draft
    s = Sheet(wb, "Changes from draft", [34, 58, 58])
    s.text("What changed from the 29 September draft", True, 15)
    s.text("The draft's figures were reproduced exactly from its 'How built' notes (table on the right). The differences below are choices about method, not arithmetic.", gap=1)
    s.head(["Draft", "Why it does not answer this question", "Here"], 20)
    for x in [("Every row of HO-26", "Includes renewals. NB-2027.1 is for first-term quotes only.", "Pets enrolled from 1 October 2025, first term only."),
              ("GBM scored on all quarters", "The GBM was tuned on, then refitted to, HO-26 quarters starting July to September 2025.", "Only customers that no model has seen."),
              ("GBM scores as delivered", "They use claims history updated each quarter. The quote call has none and is fixed for 12 months.", "Each pet keeps its first-quarter score, for every model."),
              ("FS-26 = frequency × EXP(log severity)", "That is the median claim. It understates the average by 25% to 73%, depending on species and age.", "Multiplied by EXP(SD² / 2) from the model card."),
              ("Larkmoor index alone, designer crosses dropped", "The engine adds our plan factors, and quotes the missing pets on the current plan. Dropping them also compared models on different pets.", "Plan factors applied, current plan used for missing pets, all models on the same pets."),
              ("Claims as paid to date", "Recent quarters are not fully paid. June 2026 quarters are about 80% paid.", "Projected to 12 months."),
              ("Each row counted once", "New pets were sampled six times as heavily as existing ones.", "Sampling weights used wherever both are combined."),
              ("Ranked on MAE", f"85% of new-customer rows have no claims, so MAE rewards guessing low. Predicting $0 for every pet scores ${R['mae_zero']:,.2f}, better than all five models.", "Ranking score and deviance, both suited to average cost."),
              ("RMSE and R², averaged into one rank", "Both reflect overall level, which the engine resets. Averaging ranks hides the size of gaps.", "Each model re-based first. Size and range of each lead shown."),
              ("Owner-reported fit", "Five different measures on different data. They cannot be compared.", "Left out."),
              ("No measure of certainty", "", "2,000 resamples of pets.")]:
        s.row(list(x), wrap=True, h=15.5 * max(1, *(-(-len(v) // 54) for v in x)) + 2)
    for i, w in zip("EFGHI", [18, 11, 11, 11, 11]): s.ws.column_dimensions[i].width = w
    for i, v in enumerate(["Draft, reproduced", "Rows", "MAE", "RMSE", "R²"]):
        c = s.ws.cell(4, 5 + i, v); c.font = Font(bold=True, color="FFFFFF"); c.fill = HEAD
    for j, x in enumerate(T["draft"].itertuples()):
        for i, (v, f) in enumerate(zip(x[1:], [None, "#,##0", "$0.00", "$0.00", "0.0000"])):
            c = s.ws.cell(5 + j, 5 + i, v); c.font = Font(); c.border = Border(bottom=THIN); c.alignment = Alignment(vertical="top")
            if f: c.number_format = f

    # ------------------------------------------------ 11 method
    s = Sheet(wb, "Method", [30, 118])
    s.text("Method and assumptions", True, 15, 1)
    for a_, b_ in [("Score to dollars per pet-year", "NB-2023: inc_lc_mo × 12. TWD-26: twd_pp. FS-26: fs_freq × EXP(fs_sev_ln + SD²/2). GBM v7: gbm_exp_paid ÷ exposure_yrs. Larkmoor: vci × deductible factor × reimbursement factor."),
                  ("Main test group", "Pets enrolled 1 October 2025 to 31 March 2026, all their rows in HO-26 (one or two policy quarters). All are in their first term and carry the same sampling weight."),
                  ("Score at quote", "The score on the pet's first policy quarter is used for all its rows. Age, trend date and claims history are therefore as they stood on the enrolment date."),
                  ("Larkmoor fallback", "Larkmoor is scaled so the pets it can score average the same as the current plan does on them. No claims data is used. Scaling it with hindsight to actual claims makes no practical difference (Robustness)."),
                  ("Actual cost", "Net paid by 31 August 2026 × factor to month 12. Payments after month 12 are under 0.3% and ignored."),
                  ("Weights", "Pet-years × pet_wt."),
                  ("Gini", "1 minus twice the area under the curve of cumulative claim dollars against cumulative pet-years, pets sorted by model score. Ties share one point."),
                  ("Deviance explained", "1 minus model deviance ÷ deviance of one flat average. Tweedie power 1.55, from TWD-26's card. Each model re-based to the actual total first."),
                  ("Ranges", "Pets resampled with replacement, keeping all rows of a pet together. 2.5th and 97.5th percentiles. All models use the same resamples. Seed 20261022."),
                  ("Not covered", "Model cost, licence terms, filing effort, customer response to new prices, and cost changes after mid-2026."),
                  ("Code", "loss_cost_comparison.py (analysis) and build_scorecard.py (this workbook and the memo figure).")]:
        s.row([a_, b_], wrap=True, h=15.5 * -(-len(b_) // 112) + 3)
        s.ws.cell(s.r - 1, 1).font = Font(bold=True)
    wb.save(path)


def _img(p, w):
    i = Image(str(p)); i.height, i.width = int(i.height * w / i.width), w
    return i
```

## code/loss\_cost\_comparison.py

[Open the file](output/code/loss_cost_comparison.py) · Python code, 20 KB

```
"""
Loss cost model comparison on HO-26, for the new-business quote engine (NB-2027.1).

Run:   python loss_cost_comparison.py --inputs <folder with the HO-26 package> --out <folder>
Needs: Python 3.10+, numpy, pandas, openpyxl, matplotlib.  Two to five minutes.  Random seed is fixed.
Writes results.json, tables/*.csv, fig_memo.png and loss_cost_scorecard.xlsx into --out.

No model is refitted.  Everything is computed from the score files as delivered.

How each score is put on the same footing (dollars per pet-year, net paid):
  NB-2023   inc_lc_mo x 12
  TWD-26    twd_pp
  FS-26     fs_freq x exp(fs_sev_ln + s^2/2); s = residual SD by species and age band, model card C.
            exp(fs_sev_ln) alone is the median claim, not the average claim.
  GBM v7    gbm_exp_paid / exposure_yrs
  Larkmoor  vci x filed deductible factor x filed reimbursement factor (PA-2026-118 s.4).
            Blank index (designer crosses) falls back to NB-2023 (s.5).

Main test: pets enrolled 1 Oct 2025 - 31 Mar 2026.  GBM v7 was tuned and then refitted on the HO-26
quarters starting Jul-Sep 2025, so these are the only new customers no model has seen.
Each pet keeps the score from its first policy quarter (age at quote, no claims history) for all
later quarters, because the engine calls the model once and fixes the result for the term (s.3).
"""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd

SEED, B = 20261022, 2000
MODELS = ["FS-26", "Larkmoor", "GBM v7", "TWD-26", "NB-2023"]
CLEAN_FROM = pd.Timestamp("2025-10-01")      # first quarter start the GBM has not seen
NEW_FROM = pd.Timestamp("2025-07-01")
AS_OF = pd.Period("2026-08", "M")
P = 1.55                                     # Tweedie power on TWD-26's card, used for the fit measure
SIGMA = {"Dog": {"0": 0.75, "1-4": 1.03, "5-8": 1.34, "9+": 1.48},
         "Cat": {"0": 0.82, "1-4": 1.14, "5-8": 1.48, "9+": 1.61}}
DED = {0: 1.18, 250: 1.00, 500: 0.86, 1000: 0.68}
REIMB = {70: 0.78, 80: 0.89, 90: 1.00}


# ------------------------------------------------------------------ data
def development(path):
    """Volume-weighted month-to-month factors, all rows, chained to month 12."""
    t = pd.read_excel(path, sheet_name="Paid triangle", header=4).iloc[:, :14]
    t = t[pd.to_datetime(t.iloc[:, 0], errors="coerce").notna()]
    m = t.iloc[:, 1:].to_numpy(float)
    link = []
    for j in range(12):
        ok = ~np.isnan(m[:, j + 1])
        link.append(m[ok, j + 1].sum() / m[ok, j].sum())
    link = np.array(link)
    cum = np.append(np.cumprod(link[::-1])[::-1], 1.0)
    return t, link, cum


def load(inp):
    pets = pd.read_csv(inp / "HO26_pets.csv.gz", parse_dates=["enrol_date"])
    rows = pd.read_csv(inp / "HO26_rows.csv.gz", parse_dates=["period_start", "period_end"])
    d = rows.merge(pets, on="pet_id", how="left", validate="m:1")
    for f in ["scores_glm", "scores_gbm_v7", "scores_larkmoor_vci42"]:
        d = d.merge(pd.read_csv(inp / f"{f}.csv.gz"), on="row_id", how="left", validate="1:1")
    assert len(d) == 107791 and d.pet_id.nunique() == 49737
    assert d[["species", "inc_lc_mo", "twd_pp", "fs_freq", "gbm_exp_paid"]].notna().all().all()
    assert (d.vci.isna() == d.match_cd.eq("NM")).all()

    tri, link, cum = development(inp / "paid_development_2026-08.xlsx")
    age = AS_OF.year * 12 + AS_OF.month - d.period_end.dt.year * 12 - d.period_end.dt.month
    d["dev_month"] = age
    d["dev_factor"] = cum[age.clip(0, 12)]
    d["ult_usd"] = d.paid_usd * d.dev_factor

    d["age_band"] = np.select([d.age_mo < 12, d.age_mo < 60, d.age_mo < 108], ["0", "1-4", "5-8"], "9+")
    d["sigma"] = [SIGMA[s][a] for s, a in zip(d.species, d.age_band)]
    d["plan_factor"] = d.deductible.map(DED) * d.reimb_pct.map(REIMB)
    d["wt"] = d.pet_wt * d.exposure_yrs
    d["NB-2023"] = d.inc_lc_mo * 12
    d["TWD-26"] = d.twd_pp
    d["FS-26 uncorrected"] = d.fs_freq * np.exp(d.fs_sev_ln)
    d["FS-26"] = d["FS-26 uncorrected"] * np.exp(d.sigma ** 2 / 2)
    d["GBM v7"] = d.gbm_exp_paid / d.exposure_yrs
    d["vci_plan"] = d.vci * d.plan_factor
    d["trend"] = np.exp(0.116 * (d.period_start - CLEAN_FROM).dt.days / 365.25)
    d["new"] = d.enrol_date >= NEW_FROM
    return d, tri, link, cum


def freeze_at_quote(d):
    """Give every row the pet's first-policy-quarter score.  Only possible for pets whose first
    policy quarter is in HO-26, i.e. enrolled on or after 1 July 2025."""
    n = d[d.new].copy()
    first = n[n.policy_qtr == 1].set_index("pet_id")
    assert first.index.is_unique and set(n.pet_id) == set(first.index) and (n.term_no == 1).all()
    assert (first.prior12_clm_ct == 0).all()
    n["GBM v7 live history"] = n["GBM v7"]
    for c in ["NB-2023", "TWD-26", "FS-26", "FS-26 uncorrected", "GBM v7", "vci_plan", "trend", "age_band"]:
        n[c] = n.pet_id.map(first[c])
    return n


def add_larkmoor(z, scale=None):
    """Index x plan factors, scaled so the pets it can score average the same as NB-2023 does on
    those pets; NB-2023 for the rest.  No claims data is used in the scaling."""
    z = z.copy()
    k = z.vci_plan.notna()
    if scale is None:
        scale = np.average(z.loc[k, "NB-2023"], weights=z.wt[k]) / np.average(z.loc[k, "vci_plan"], weights=z.wt[k])
    z["Larkmoor"] = np.where(k, z.vci_plan * scale, z["NB-2023"])
    return z


# ------------------------------------------------------------------ measures
def measure(z, models, loss="ult_usd", power=P, b=B, seed=SEED):
    """Gini, share of deviance explained (after re-basing each model to the actual total) and
    predicted/actual; point value in row 0, bootstrap by pet in rows 1..b."""
    codes, _ = pd.factorize(z.pet_id)
    npet = codes.max() + 1
    rng = np.random.default_rng(seed)
    w = z.wt.to_numpy(float)
    L = (z[loss] * z.pet_wt).to_numpy(float)
    y = L / w
    pet = lambda v: np.bincount(codes, v, minlength=npet)
    sw, sL = pet(w), pet(L)
    ylog = pet(np.where(y > 0, L * np.log(np.where(y > 0, y, 1)), 0)) if power == 1 else pet(w * y ** (2 - power))
    prep = {}
    for m in models:
        s = z[m].to_numpy(float)
        o = np.argsort(s, kind="stable")
        ends = np.flatnonzero(np.append(np.diff(s[o]) > 0, True))          # ties share one point
        a = pet(L * np.log(s)) if power == 1 else pet(L * s ** (1 - power))
        c = pet(w * s) if power == 1 else pet(w * s ** (2 - power))
        prep[m] = (codes[o], w[o], L[o], ends, pet(w * s), a, c)
    gini = {m: np.empty(b + 1) for m in models}
    fit = {m: np.empty(b + 1) for m in models}
    level = {m: np.empty(b + 1) for m in models}

    def dev(W, T, Y, a, c, k):                                             # deviance of k x score
        if power == 1:
            return 2 * (Y - a - np.log(k) * T - T + k * c)
        q = power
        return 2 * (Y / ((1 - q) * (2 - q)) - k ** (1 - q) * a / (1 - q) + k ** (2 - q) * c / (2 - q))

    for i in range(b + 1):
        n = np.ones(npet) if i == 0 else np.bincount(rng.integers(0, npet, npet), minlength=npet).astype(float)
        W, T, Y = n @ sw, n @ sL, n @ ylog
        mean = T / W
        null = dev(W, T, Y, T * np.log(mean), W * mean, 1) if power == 1 else \
            dev(W, T, Y, T * mean ** (1 - power), W * mean ** (2 - power), 1)
        for m in models:
            co, wo, Lo, ends, sp, a, c = prep[m]
            no = n[co]
            cw = np.append(0, np.cumsum(no * wo)[ends]) / W
            cl = np.append(0, np.cumsum(no * Lo)[ends]) / T
            gini[m][i] = 1 - np.sum(np.diff(cw) * (cl[1:] + cl[:-1]))
            pred = n @ sp
            level[m][i] = pred / T
            fit[m][i] = 1 - dev(W, T, Y, n @ a, n @ c, T / pred) / null
    return gini, fit, level


ci = lambda v: [float(x) for x in np.percentile(v[1:], [2.5, 97.5])]


def summarise(z, models, best="FS-26", **kw):
    g, f, l = measure(z, models, **kw)
    out = {}
    for m in models:
        out[m] = dict(gini=g[m][0], gini_ci=ci(g[m]), fit=f[m][0], fit_ci=ci(f[m]), level=l[m][0], level_ci=ci(l[m]))
        if m != best:
            out[m].update(lead=g[best][0] - g[m][0], lead_ci=ci(g[best] - g[m]), p_ahead=float((g[best] > g[m])[1:].mean()),
                          fit_lead=f[best][0] - f[m][0], fit_lead_ci=ci(f[best] - f[m]), p_fit=float((f[best] > f[m])[1:].mean()))
    others = [m for m in models if m != best]
    out["_first"] = float(np.mean(np.all([g[best][1:] > g[m][1:] for m in others], axis=0)))
    out["_first_fit"] = float(np.mean(np.all([f[best][1:] > f[m][1:] for m in others], axis=0)))
    return out


def relativity(z, m):
    """Score re-based so the group total equals actual, as the engine's base loss cost does."""
    return z[m] * (z.ult_usd * z.pet_wt).sum() / (z[m] * z.wt).sum()


def bands(z, key, k):
    z = z.assign(_k=key).sort_values("_k", kind="stable")
    return z, np.minimum(((z.wt.cumsum() - z.wt / 2) / z.wt.sum() * k).astype(int), k - 1) + 1


def mean_by(z, v, by):
    return (v * z.wt).groupby(by).sum() / z.wt.groupby(by).sum()


def two_way(z, a, b, k=5):
    """Sort pets by how much higher a is than b; compare both with actual."""
    z = z.assign(ra=relativity(z, a), rb=relativity(z, b), act=z.ult_usd / z.exposure_yrs)
    z, q = bands(z, z.ra / z.rb, k)
    return pd.DataFrame({"pet_years": z.exposure_yrs.groupby(q).sum(), a: mean_by(z, z.ra, q), b: mean_by(z, z.rb, q),
                         "actual": mean_by(z, z.act, q)}).rename_axis("fifth").reset_index()


def cell_r2(z, models, min_py=100):
    """R2 the way Larkmoor computes theirs: breed x age-band averages, cells of min_py pet-years
    or more, weighted by pet-years.  Pets with no index are left out for every model."""
    z = z[z.vci_plan.notna()]
    out = {}
    row = row_r2(z, models)
    z = z.assign(cell=z.breed + "|" + z.age_band)
    py = z.exposure_yrs.groupby(z.cell).sum()
    z = z[z.cell.map(py) >= min_py]
    W = z.wt.groupby(z.cell).sum()
    A = (z.ult_usd * z.pet_wt).groupby(z.cell).sum() / W
    abar = np.average(A, weights=W)
    for m in models:
        C = (relativity(z, m) * z.wt).groupby(z.cell).sum() / W
        out[m] = dict(cells=int(len(A)), r2_cell=float(1 - (W * (A - C) ** 2).sum() / (W * (A - abar) ** 2).sum()),
                      r2_row=float(row[m][0]), r2_row_fs_minus_this=ci(row["FS-26"] - row[m]))
    return out


def row_r2(z, models, b=1000):
    """R2 one pet and one policy quarter at a time (exposure weighted, re-based), no cells dropped.
    Row 0 is the point value, the rest are bootstrap resamples of pets."""
    codes, _ = pd.factorize(z.pet_id)
    n, rng = codes.max() + 1, np.random.default_rng(SEED)
    w, y = z.wt.to_numpy(float), (z.ult_usd / z.exposure_yrs).to_numpy(float)
    pet = lambda v: np.bincount(codes, v, minlength=n)
    W, Y, YY = pet(w), pet(w * y), pet(w * y * y)
    S = {m: [pet(w * z[m].to_numpy() ** i * y ** j) for i, j in [(1, 0), (2, 0), (1, 1)]] for m in models}
    out = {m: np.empty(b + 1) for m in models}
    for i in range(b + 1):
        u = np.ones(n) if i == 0 else np.bincount(rng.integers(0, n, n), minlength=n)
        tw, ty, tyy = u @ W, u @ Y, u @ YY
        for m in models:
            p, pp, py = (u @ v for v in S[m])
            k = ty / p
            out[m][i] = 1 - (tyy - 2 * k * py + k * k * pp) / (tyy - ty * ty / tw)
    return out


# ------------------------------------------------------------------ run
def analyse(inp):
    d, tri, link, cum = load(inp)
    new = add_larkmoor(freeze_at_quote(d))
    main = add_larkmoor(new[new.enrol_date >= CLEAN_FROM])
    book = add_larkmoor(d)
    R = {"main_rows": len(main), "main_pets": int(main.pet_id.nunique()), "main_py": main.exposure_yrs.sum(),
         "main_claims": int(main.clm_ct.sum()), "main_lc": (main.ult_usd * main.pet_wt).sum() / main.wt.sum(),
         "nm_share_new": float(main.drop_duplicates("pet_id").vci_plan.isna().mean()),
         "zero_share": float((main.paid_usd == 0).mean()),
         "dev_uplift_main": main.ult_usd.sum() / main.paid_usd.sum(),
         "dev_uplift_book": (d.ult_usd * d.pet_wt).sum() / (d.paid_usd * d.pet_wt).sum(), "link": link.tolist(), "cum": cum.tolist()}
    nm = main.vci_plan.isna()
    lc = lambda z: (z.ult_usd * z.pet_wt).sum() / z.wt.sum()
    R["nm_lc"], R["matched_lc"] = lc(main[nm]), lc(main[~nm])
    R["main"] = summarise(main, MODELS)

    # level
    late = add_larkmoor(d[d.period_start >= CLEAN_FROM])
    first_term = add_larkmoor(d[d.term_no == 1])
    R["level"] = {}
    for name, z in [("Whole book, all of HO-26", book), ("Whole book, quarters starting Oct 2025 - Mar 2026", late),
                    ("First-term rows, scores as delivered", first_term), ("New customers since 1 Oct 2025, score at quote", main)]:
        g, f, l = measure(z, [m for m in MODELS if m != "Larkmoor"], b=1000)
        R["level"][name] = {"actual_usd": (z.ult_usd * z.pet_wt).sum(), "paid_usd": (z.paid_usd * z.pet_wt).sum(), "pet_years": z.wt.sum(),
                            "models": {m: dict(pred_usd=(z[m] * z.wt).sum(), ci=ci(l[m])) for m in l}}
    R["vci_mean_book"] = float(np.average(d.vci[d.vci.notna()], weights=d.wt[d.vci.notna()]))

    # does another reasonable choice change the answer?
    S = []
    def chk(label, z, models=MODELS, **kw):
        s = R["main"] if label == "Main test" else summarise(z, models, b=1000, **kw)
        S.append(dict(check=label, pets=int(z.pet_id.nunique()), **{m: s[m]["gini"] if m in s else None for m in MODELS},
                      **{m + " fit": s[m]["fit"] if m in s else None for m in MODELS}, p_first=s["_first"], p_first_fit=s["_first_fit"]))
    chk("Main test", main)
    chk("First policy quarter only", add_larkmoor(main[main.policy_qtr == 1]))
    chk("Second policy quarter only", add_larkmoor(main[main.policy_qtr == 2]))
    chk("Claims as paid to date, no development", main, loss="paid_usd")
    chk("Only quarters with 4+ months of payments", add_larkmoor(main[main.dev_month >= 4]))
    chk("Paid per row limited to $10,000", main.assign(ult_usd=main.ult_usd.clip(upper=10000)))
    chk("Fit measure with Poisson deviance (the GBM's own objective)", main, power=1)
    chk("Fit measure with Tweedie power 1.9", main, power=1.9)
    chk("FS-26 without the average-claim correction", main.assign(**{"FS-26": main["FS-26 uncorrected"]}))
    chk("TWD-26 with its calendar trend removed", main.assign(**{"TWD-26": main["TWD-26"] / main.trend}))
    k = main.vci_plan.notna()
    best = (main.ult_usd * main.pet_wt)[k].sum() / (main.vci_plan * main.wt)[k].sum() * (main["NB-2023"] * main.wt)[~k].sum() / (main.ult_usd * main.pet_wt)[~k].sum()
    chk("Larkmoor scaled with hindsight to actual claims", add_larkmoor(main, best))
    chk("Only pets Larkmoor can score", main[k])
    chk("Dogs only", add_larkmoor(main[main.species == "Dog"]))
    chk("Cats only", add_larkmoor(main[main.species == "Cat"]))
    chk("Pets enrolled Jul 2025 - Mar 2026 (GBM has seen Jul-Sep claims)", new)
    chk("Same pets, quarters from Oct 2025 (GBM has seen some pets' first quarter)", add_larkmoor(new[new.period_start >= CLEAN_FROM]))
    chk("All first-term rows, scores as delivered, GBM left out", first_term, [m for m in MODELS if m != "GBM v7"])
    R["checks"] = S

    # what claims history is worth to the GBM, and the renewal side
    R["history"] = summarise(main.assign(**{"GBM v7": main["GBM v7 live history"]}), ["FS-26", "GBM v7"], b=1000)
    q1 = new[new.policy_qtr == 1]
    R["gbm_seen"] = {n: {m: measure(z, [m], b=0)[0][m][0] for m in ["GBM v7", "FS-26"]} | {"pets": len(z)} for n, z in
                     [("Enrolled Jul-Sep 2025 (GBM was fitted on these rows)", q1[q1.enrol_date < CLEAN_FROM]),
                      ("Enrolled Oct 2025 - Mar 2026 (GBM has not seen them)", q1[q1.enrol_date >= CLEAN_FROM])]}
    ren = d[(d.term_no > 1) & (d.policy_qtr == 1) & (d.period_start >= CLEAN_FROM)]
    R["renewal"] = summarise(ren, ["FS-26", "GBM v7"], b=1000)
    R["renewal_pets"] = int(ren.pet_id.nunique())

    # Larkmoor's yardstick applied to everyone
    R["r2"] = {"New customers, score at quote (main test)": cell_r2(main, MODELS), "All of HO-26": cell_r2(book, MODELS)}
    R["r2_min50"] = cell_r2(main, MODELS, 50)

    # pictures of fit
    T = {"two_way": pd.concat([two_way(main, "FS-26", m).rename(columns={m: "rival"}).assign(rival_model=m) for m in MODELS[1:]])}
    dec, top = [], {}
    for m in MODELS:
        z, q = bands(main, main[m], 10)
        dec.append(pd.DataFrame({"model": m, "predicted": mean_by(z, relativity(z, m), q), "actual": mean_by(z, z.ult_usd / z.exposure_yrs, q)}).rename_axis("tenth").reset_index())
        loss = (z.ult_usd * z.pet_wt)
        top[m] = float(loss[q >= 9].sum() / loss.sum())
    T["tenths"], R["top20"] = pd.concat(dec), top

    seg = []
    for lab, col in [("Age at quote", "age_band"), ("Species", "species"), ("State", "state"), ("Deductible", "deductible"),
                     ("Breed group", "breed_group"), ("Policy quarter", "policy_qtr")]:
        for zname, z in (("main", main), ("all_new", new)):
            act = (z.ult_usd * z.pet_wt).groupby(z[col]).sum()
            o = pd.DataFrame({"pet_years": z.exposure_yrs.groupby(z[col]).sum(), "actual": act / z.wt.groupby(z[col]).sum()})
            for m in MODELS:
                o[m] = act / (relativity(z, m) * z.wt).groupby(z[col]).sum()
            seg.append(o.rename_axis("group").reset_index().assign(split=lab, sample=zname))
    T["segments"] = pd.concat(seg)
    # interval for FS-26 on older pets
    old = main[main.age_band == "9+"]
    rng, k_all = np.random.default_rng(SEED), relativity(main, "FS-26")
    pp = pd.DataFrame({"a": old.ult_usd * old.pet_wt, "p": k_all[old.index] * old.wt}).groupby(old.pet_id).sum().to_numpy()
    R["old_fs_ae"] = [pp[:, 0].sum() / pp[:, 1].sum()] + np.percentile([(lambda s: s[0] / s[1])(pp[rng.integers(0, len(pp), len(pp))].sum(0)) for _ in range(2000)], [2.5, 97.5]).tolist()
    R["old_pets"], R["old_share_claims"] = len(pp), pp[:, 0].sum() / (main.ult_usd * main.pet_wt).sum()
    oldb = book[book.age_band == "9+"]
    R["old_fs_ae_book"] = (oldb.ult_usd * oldb.pet_wt).sum() / (relativity(book, "FS-26")[oldb.index] * oldb.wt).sum()

    # is the average-claim correction right?  single-claim rows: actual mean / exp(fs_sev_ln)
    one = d[d.clm_ct == 1]
    T["claim_spread"] = pd.DataFrame([dict(species=s, age_band=a, claims=len(x), card_sd=x.sigma.iloc[0],
        holdout_sd=float(np.std(np.log(x.paid_usd) - x.fs_sev_ln, ddof=1)), card_factor=float(np.exp(x.sigma.iloc[0] ** 2 / 2)),
        holdout_factor=x.paid_usd.sum() / np.exp(x.fs_sev_ln).sum()) for (s, a), x in one.groupby(["species", "age_band"])])

    # reproduce the 29 September draft, to show where it came from
    dr = []
    for m, s in [("NB-2023", d["NB-2023"]), ("TWD-26", d["TWD-26"]), ("FS-26", d["FS-26 uncorrected"]), ("GBM v7", d["GBM v7"]), ("Larkmoor", d.vci)]:
        k = s.notna(); p = (s * d.exposure_yrs)[k]; y = d.paid_usd[k]
        p = p * (y.sum() / p.sum() if m == "Larkmoor" else 1); e = y - p
        dr.append(dict(model=m, rows=int(k.sum()), mae=e.abs().mean(), rmse=(e ** 2).mean() ** .5, r2=1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()))
    T["draft"] = pd.DataFrame(dr)
    R["mae_zero"] = float(d.paid_usd.mean())              # MAE of a model that predicts $0 for every pet
    T["triangle"] = tri
    return R, T


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("rerun"))
    a = ap.parse_args()
    (a.out / "tables").mkdir(parents=True, exist_ok=True)
    R, T = analyse(a.inputs)
    (a.out / "results.json").write_text(json.dumps(R, indent=1, default=float))
    for k, v in T.items():
        v.to_csv(a.out / "tables" / f"{k}.csv", index=False)
    try:
        from build_scorecard import figure, workbook
    except ImportError:
        print("build_scorecard.py not found next to this script: numbers written, workbook and figure skipped")
        return
    figure(R, T, a.out / "fig_memo.png")
    workbook(R, T, a.out / "loss_cost_scorecard.xlsx")


if __name__ == "__main__":
    main()
```

## code/README.txt

[Open the file](output/code/README.txt) · text, 1 KB

```
Rerunning the loss cost comparison

  python loss_cost_comparison.py --inputs <folder holding the HO-26 package> --out rerun

Needs Python 3.10 or later with numpy, pandas, openpyxl and matplotlib. Takes two to five minutes.
Keep the two .py files together.

  loss_cost_comparison.py   all the analysis; the docstring states how each score is converted
  build_scorecard.py        writes the Excel scorecard and the memo figure from the results

Output in the --out folder: results.json, tables/*.csv, fig_memo.png, loss_cost_scorecard.xlsx.
The seed is fixed, so the numbers should match the scorecard exactly.
The inputs are read and never changed. No model is refitted.
```

## loss\_cost\_memo.docx

[Open the file](output/loss_cost_memo.docx) · Word document, 131 KB

**To:** Pricing Committee (Chair: Julie Goldberg)  
**From:** Adaeze Gordon  
**Date:** October 19, 2026, for decision October 22

#### Recommendation

**Use FS-26, Tuan Russell’s pair of claim-frequency and claim-severity models, in the quote engine from January.** It needs one correction to turn its output into average dollars, described below. The correction needs no refitting.

- **By how much.** On new customers that none of the models had seen, FS-26 scores 0.334 at sorting pets from cheap to costly. The next best, Larkmoor, scores 0.308. The current plan scores 0.279, so FS-26 is a 20% improvement on what we quote with today.

- **How sure.** We are confident it ranks first of these five. It had the best ranking score in all 2,000 random redraws of the pets and under every alternative test we ran. We are less sure of the size of the lead, and we have not yet seen these customers through a full year.

- **The GBM** is not the right choice for quotes. It is the strongest model on renewals and should be a candidate when that plan opens in the second half of 2027.

#### How the five models compare

The engine calls the model once, when a customer asks for a quote, and holds the answer for 12 months. We tested the models the same way: 24,856 pets enrolled from October 2025 to March 2026, each model held to its answer on day one, against 7,053 claims projected to full payment.

The ranking score (Gini) is 0 if a model sorts pets no better than chance. Higher is better. Leads are calculated before rounding.

| **Model**              | **Ranking score** | **FS-26’s lead (95% range)** | **Can the engine run it?**           |
|------------------------|-------------------|------------------------------|--------------------------------------|
| **FS-26, corrected**   | **0.334**         | **–**                        | **Yes**                              |
| Larkmoor index         | 0.308             | 0.027 (0.012 to 0.043)       | Except designer crosses (8% of pets) |
| GBM v7                 | 0.301             | 0.033 (0.019 to 0.048)       | No, it needs claims history          |
| TWD-26                 | 0.296             | 0.038 (0.027 to 0.048)       | Yes                                  |
| Current plan (NB-2023) | 0.279             | 0.056 (0.039 to 0.073)       | Yes, in use now                      |

Second place is not settled; Larkmoor, the GBM and TWD-26 are too close to separate. The charts show what the lead means in dollars. We sorted pets by how far FS-26 differs from the other model, cut them into fifths, and compared both with actual claims. Each model is scaled to the same total as actual.

(picture: Two line charts comparing FS-26 with the current plan and with the GBM against actual loss cost, by fifth of pets.)

Where FS-26 is furthest above the current plan, the current plan expects \$588 a year, FS-26 expects \$978, and claims ran at \$883. At the other end, the current plan expects \$428 and claims ran at \$244. FS-26 overshoots somewhat at the top, but it is much closer.

#### Why not the GBM

Earlier comparisons showed the GBM ahead. Two things put it there, and neither holds at a quote.

- **It uses the pet’s claims over the past 12 months, updated every quarter.** A new customer has none, and the quote call has no field for it. On the same new customers, the GBM scores 0.347 when it can watch claims arrive and 0.301 when held to the quote.

- **It was tuned and fitted on part of the test data,** July to September 2025. On new pets’ first quarters from those months it scores 0.47. On later pets it had not seen, it scores 0.30.

At renewal the claims history is real, and there the GBM leads FS-26 by 0.53 to 0.41. Those pets were also in its fitting data, so it still needs a clean test before the renewal plan.

#### Why not buy Larkmoor’s index, with its R² of 0.68

Their figure and ours measure different things. Larkmoor averages thousands of pets into breed-and-age groups and asks how well the index predicts each group’s average. Our single-digit figures ask how well a model predicts one pet, where most of the outcome is luck. About 85% of new customers’ policy quarters have no claim at all. Measured the same way, on the same pets, FS-26 is ahead:

| **R², all of HO-26** | **Larkmoor’s method: group averages** | **Our method: one pet, one quarter** |
|----------------------|---------------------------------------|--------------------------------------|
| **FS-26, corrected** | **0.93**                              | **2.9%**                             |
| Larkmoor index       | 0.75                                  | 2.2%                                 |
| Current plan         | 0.53                                  | 1.4%                                 |

On new customers alone, the group figures are 0.93 for FS-26 and 0.83 for Larkmoor. One pet at a time, Larkmoor is nominally ahead there (1.5% to 1.0%), but a few very large claims drive that figure and the gap is within chance.

Larkmoor is a sound index and beats our current plan. But it predicts full vet bills, not what we pay after deductible and reimbursement, and Larkmoor has not tested it on our claims. It also has no value for Goldendoodles and other designer crosses until version 5, planned for late 2027. Those pets cost us more than average (\$566 a year against \$472 for the rest) and would stay on the current plan. We have not compared licence cost.

#### How far off is each model’s overall level

This does not affect the choice. Actuarial sets one base loss cost for whichever model is picked, which closes the gap. It does show how large the adjustment will be.

| **Predicted for each \$1 of actual claims** | **Whole book**          | **New customers, at quote** | **Multiplier needed, book / new** |
|---------------------------------------------|-------------------------|-----------------------------|-----------------------------------|
| **FS-26, corrected**                        | **0.89 (0.85 to 0.94)** | **0.98 (0.93 to 1.03)**     | **1.12 / 1.02**                   |
| GBM v7                                      | 0.87 (0.83 to 0.90)     | 0.65 (0.62 to 0.69)         | 1.15 / 1.54                       |
| TWD-26                                      | 1.01 (0.97 to 1.07)     | 1.13 (1.07 to 1.19)         | 0.99 / 0.89                       |
| Current plan (2022 dollars)                 | 0.44 (0.42 to 0.46)     | 0.58 (0.55 to 0.61)         | 2.28 / 1.74                       |
| Larkmoor index                              | No dollar level         | No dollar level             | –                                 |

Ranges are 95%. Claims are projected to full payment, which adds 6% on the whole book. The GBM’s whole-book figure uses its live claims history. The level differs between new customers and the whole book, so **we suggest Actuarial solves the base on first-term business.** Solved on the whole book, FS-26 quotes would run about 4% to 10% too high.

#### What FS-26 needs before its tables go to Rating Systems on November 6

- **The average-claim correction.** FS-26 predicts a typical (median) claim. The average is higher because of the few very expensive ones: 1.3 times higher for puppies and 3 times for dogs of nine and over. Tuan’s model card has what is needed, and the HO-26 claims bear it out. Uncorrected, FS-26 would predict about half of actual claims and would underprice older pets relative to younger ones. It would still rank first, but its lead over Larkmoor would no longer be clear.

- **A check on older pets.** For new customers aged nine and over, claims have run at 67% of what FS-26 predicts (range 50% to 87%; 1,106 pets). On the whole book at that age it is accurate. Those quotes may be too high, so Tuan should review them before the tables are final.

- **Smoother age steps.** The correction changes at 12 months, five years and nine years. A dog’s cost rises about 47% at its fifth birthday, against 28% in the current plan. The steps should be smoothed if time allows.

#### What this data cannot settle

- **A full first year.** These customers have been followed for one or two quarters. Across all first-term customers and all four quarters, FS-26 still leads the models we could test that way. The GBM could not be.

- **A GBM built without claims history.** We have none to test. It might beat FS-26 or it might not.

- **Results state by state.** Idaho, Nevada and Utah each have too few new customers to judge any model.

- **2027 cost levels.** FS-26 has no cost trend in it, so the base loss cost must carry all of it.

## loss\_cost\_scorecard.xlsx

[Open the file](output/loss_cost_scorecard.xlsx) · Excel workbook, 133 KB

**Sheet: Scorecard**

| Loss cost model scorecard for new-business quotes (NB-2027.1) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Replaces the 29 September draft. HO-26, claims paid to 31 August 2026 and projected to 12 months. |   |   |   |   |   |   |   |   |   |   |
| Best for this use: FS-26, with the average-claim correction shown on sheet 'FS-26 correction'. |   |   |   |   |   |   |   |   |   |   |
| It ranks new customers by cost better than each of the other four in all 2,000 resamples of the data. Test group: 24,856 pets enrolled 1 October 2025 to 31 March 2026, 8,947 pet-years, 7,053 claims, \$480 a pet-year. Every model is held to its answer on the day of the quote. |   |   |   |   |   |   |   |   |   |   |
| Model | Ranking score (Gini) | 95% range | FS-26 lead | 95% range of lead | Resamples FS-26 ahead | Fit (deviance explained) | 95% range | Predicted per \$1 actual, new customers | Share of claim \$ in costliest fifth | Can the engine run it as delivered? |
| FS-26 (Tuan's frequency and severity GLMs) | 0.3344 | 0.309 to 0.360 |   |   |   | 0.0624 | 5.1% to 7.4% | 0.9783 | 0.3939 | Yes. Factor tables must include the average-claim correction. |
| Larkmoor VCI 4.2, with our plan factors | 0.3076 | 0.280 to 0.334 | 0.0269 | 0.012 to 0.043 | 1 | 0.0527 | 4.4% to 6.1% | no dollar level | 0.3885 | Partly. No index for designer crosses (7.9% of new pets); those quote on the current plan. |
| GBM v7 (Samuel) | 0.3009 | 0.274 to 0.327 | 0.0335 | 0.019 to 0.048 | 1 | 0.0525 | 4.2% to 6.3% | 0.6502 | 0.3845 | No. It needs claims history, which is not in the quote call. Scored here as a pet with none. |
| TWD-26 (Tuan's single Tweedie GLM) | 0.2964 | 0.270 to 0.323 | 0.038 | 0.027 to 0.048 | 1 | 0.0478 | 3.8% to 5.8% | 1.1288 | 0.3746 | Yes. |
| NB-2023 (current plan) | 0.2786 | 0.252 to 0.304 | 0.0558 | 0.039 to 0.073 | 1 | 0.0413 | 3.5% to 4.7% | 0.5761 | 0.3683 | Yes. In use today. |
| How to read it |   |   |   |   |   |   |   |   |   |   |
| Ranking score (Gini): line pets up from cheapest to costliest by the model, then see how unevenly actual claim dollars fall along the line. 0 means the model sorts no better than chance. Higher is better. It ignores overall level, which the engine sets separately. |   |   |   |   |   |   |   |   |   |   |
| The ranges of single scores overlap because all models face the same large claims. The test of one model against another is the range of the lead, which is measured on the same resampled pets each time. |   |   |   |   |   |   |   |   |   |   |
| Fit: share of deviance explained at Tweedie power 1.55, after each model is re-based to the actual total. FS-26 leads every model here too (99.9% of resamples have it first). |   |   |   |   |   |   |   |   |   |   |
| Second place is not settled. Larkmoor, the GBM and TWD-26 are too close to separate on this group. |   |   |   |   |   |   |   |   |   |   |
| Costliest fifth: share of all claim dollars that came from the 20% of pet-years the model rated highest. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Overall level**

| How far off is each model's overall level? |   |   |   |   |   |
|---|---|---|---|---|---|
| Predicted divided by actual. 0.90 means the model predicts 90 cents for each dollar of claims. The multiplier is what the base loss cost would have to make up. |   |   |   |   |   |
| Whole book, all of HO-26 |   |   |   |   |   |
| Claims paid \$137.0M, projected to 12 months \$145.7M. 222,357 pet-years after sampling weights. |   |   |   |   |   |
| Model | Predicted \$ | Actual \$ | Predicted / actual | 95% range | Multiplier to reach actual |
| FS-26 (Tuan's frequency and severity GLMs) | 130,126,262.36 | 145,704,304.72 | 0.8931 | 0.85 to 0.94 | 1.1197 |
| Larkmoor VCI 4.2, with our plan factors | index only | 145,704,304.72 | n/a | n/a | n/a |
| GBM v7 (Samuel) | 126,247,285.02 | 145,704,304.72 | 0.8665 | 0.83 to 0.90 | 1.1541 |
| TWD-26 (Tuan's single Tweedie GLM) | 147,869,494.49 | 145,704,304.72 | 1.0149 | 0.97 to 1.07 | 0.9854 |
| NB-2023 (current plan) | 63,782,581.73 | 145,704,304.72 | 0.4378 | 0.42 to 0.46 | 2.2844 |
| Whole book, quarters starting Oct 2025 - Mar 2026 |   |   |   |   |   |
| Claims paid \$94.4M, projected to 12 months \$102.9M. 154,028 pet-years after sampling weights. |   |   |   |   |   |
| Model | Predicted \$ | Actual \$ | Predicted / actual | 95% range | Multiplier to reach actual |
| FS-26 (Tuan's frequency and severity GLMs) | 90,356,953.02 | 102,858,734.60 | 0.8785 | 0.83 to 0.93 | 1.1384 |
| Larkmoor VCI 4.2, with our plan factors | index only | 102,858,734.60 | n/a | n/a | n/a |
| GBM v7 (Samuel) | 87,551,499.84 | 102,858,734.60 | 0.8512 | 0.81 to 0.89 | 1.1748 |
| TWD-26 (Tuan's single Tweedie GLM) | 103,992,023.61 | 102,858,734.60 | 1.011 | 0.96 to 1.07 | 0.9891 |
| NB-2023 (current plan) | 44,219,079.24 | 102,858,734.60 | 0.4299 | 0.41 to 0.45 | 2.3261 |
| First-term rows, scores as delivered |   |   |   |   |   |
| Claims paid \$44.5M, projected to 12 months \$47.3M. 89,119 pet-years after sampling weights. |   |   |   |   |   |
| Model | Predicted \$ | Actual \$ | Predicted / actual | 95% range | Multiplier to reach actual |
| FS-26 (Tuan's frequency and severity GLMs) | 43,858,979.00 | 47,290,793.33 | 0.9274 | 0.87 to 0.98 | 1.0782 |
| Larkmoor VCI 4.2, with our plan factors | index only | 47,290,793.33 | n/a | n/a | n/a |
| GBM v7 (Samuel) | 35,689,919.34 | 47,290,793.33 | 0.7547 | 0.72 to 0.79 | 1.325 |
| TWD-26 (Tuan's single Tweedie GLM) | 50,751,616.55 | 47,290,793.33 | 1.0732 | 1.01 to 1.14 | 0.9318 |
| NB-2023 (current plan) | 24,537,001.24 | 47,290,793.33 | 0.5189 | 0.49 to 0.55 | 1.9273 |
| New customers since 1 Oct 2025, score at quote |   |   |   |   |   |
| Claims paid \$11.5M, projected to 12 months \$12.9M. 26,842 pet-years after sampling weights. |   |   |   |   |   |
| Model | Predicted \$ | Actual \$ | Predicted / actual | 95% range | Multiplier to reach actual |
| FS-26 (Tuan's frequency and severity GLMs) | 12,596,699.28 | 12,876,718.06 | 0.9783 | 0.93 to 1.03 | 1.0222 |
| Larkmoor VCI 4.2, with our plan factors | index only | 12,876,718.06 | n/a | n/a | n/a |
| GBM v7 (Samuel) | 8,372,772.48 | 12,876,718.06 | 0.6502 | 0.62 to 0.69 | 1.5379 |
| TWD-26 (Tuan's single Tweedie GLM) | 14,535,831.31 | 12,876,718.06 | 1.1288 | 1.07 to 1.19 | 0.8859 |
| NB-2023 (current plan) | 7,418,144.96 | 12,876,718.06 | 0.5761 | 0.55 to 0.61 | 1.7358 |
| Level does not decide the choice. The engine turns each model into relativities and Actuarial solves one base loss cost for whichever is chosen (PA-2026-118, section 2). |   |   |   |   |   |
| A model's level on new customers differs from its level on the whole book, so a base solved on the whole book would miss on new business. The plan applies to first-term quotes only. |   |   |   |   |   |
| New customers have been followed for one or two policy quarters. The first quarter is cheaper (illness cover starts after 14 days), so a full first term will cost more than this group shows. The first-term block covers all four quarters. |   |   |   |   |   |
| GBM v7: the whole-book and first-term blocks use its scores as delivered, with live claims history. All HO-26 and first-term blocks also include July to September 2025, which it was fitted on. |   |   |   |   |   |
| Larkmoor is relative to its own national panel, so it has no dollar level. Its average on our book is 1.02 against a panel average of 1.00. |   |   |   |   |   |
| These levels are for policy quarters starting July 2025 to March 2026. None of them is a forecast of 2027 cost. |   |   |   |   |   |

**Sheet: Larkmoor R2**

| Larkmoor's 0.68 and our single digits are different measurements |   |   |   |
|---|---|---|---|
| Larkmoor averages cost within breed-by-age groups of 100 or more pet-years, then computes R². That removes the luck of the individual pet. Ours are for one pet at a time. Below, every model is measured both ways on the same pets: those Larkmoor can score, with our plan factors applied to its index. |   |   |   |
| New customers, score at quote (main test): 19 groups of 100 or more pet-years |   |   |   |
| Model | R² on group averages (Larkmoor's method) | R² one pet, one quarter | 95% range, FS-26 minus this model, one pet |
| FS-26 (Tuan's frequency and severity GLMs) | 0.9312 | 0.0099 |   |
| Larkmoor VCI 4.2, with our plan factors | 0.8282 | 0.0146 | -1.5% to +0.4% |
| GBM v7 (Samuel) | 0.6982 | 0.0101 | -0.9% to +1.0% |
| TWD-26 (Tuan's single Tweedie GLM) | 0.7965 | 0.0103 | -0.6% to +0.5% |
| NB-2023 (current plan) | 0.6304 | 0.0108 | -1.2% to +0.8% |
| All of HO-26: 72 groups of 100 or more pet-years |   |   |   |
| Model | R² on group averages (Larkmoor's method) | R² one pet, one quarter | 95% range, FS-26 minus this model, one pet |
| FS-26 (Tuan's frequency and severity GLMs) | 0.9289 | 0.0292 |   |
| Larkmoor VCI 4.2, with our plan factors | 0.7535 | 0.0216 | -0.1% to +1.7% |
| GBM v7 (Samuel) \* | 0.9338 | 0.1104 | -11.0% to -5.6% |
| TWD-26 (Tuan's single Tweedie GLM) | 0.8152 | 0.025 | -0.2% to +1.1% |
| NB-2023 (current plan) | 0.5308 | 0.0138 | +0.6% to +2.6% |
| With a 50 pet-year minimum on new customers (44 groups): FS-26 0.88, Larkmoor 0.73, GBM v7 0.67, TWD-26 0.70, Current plan 0.53. |   |   |   |
| One pet at a time, Larkmoor's R² on new customers is higher than FS-26's, but the range of the difference runs from well below zero to above it. R² squares the errors, so a few very large claims and the older pets that FS-26 over-predicts decide it. |   |   |   |
| \* On all of HO-26 the GBM has live claims history and has been fitted on the July to September quarters. Neither holds at a quote. Use the new-customer block for it. |   |   |   |
| Larkmoor's published 0.68 is against full vet invoices in its national panel. It states that it has not tested the index against our claims. |   |   |   |

**Sheet: Where models disagree**

| When two models disagree, which one do the claims support? |   |   |   |   |   |
|---|---|---|---|---|---|
| New customers sorted by how much higher FS-26 is than the other model, then cut into fifths. Dollars per pet-year, both models re-based to the actual total. |   |   |   |   |   |
| FS-26 against Larkmoor VCI 4.2, with our plan factors |   |   |   |   |   |
| Fifth of pet-years | Pet-years | FS-26 | Larkmoor | Actual | Closer to actual |
| 1  FS-26 furthest below | 1789.37 | 287.142 | 454.946 | 333.116 | FS-26 |
| 2 | 1789.46 | 352.742 | 455.265 | 356.615 | FS-26 |
| 3 | 1789.64 | 389.766 | 441.435 | 405.674 | FS-26 |
| 4 | 1789.2 | 505.625 | 486.351 | 589.6 | FS-26 |
| 5  FS-26 furthest above | 1789.57 | 863.344 | 560.641 | 713.635 | FS-26 |
| FS-26 against GBM v7 (Samuel) |   |   |   |   |   |
| Fifth of pet-years | Pet-years | FS-26 | GBM v7 | Actual | Closer to actual |
| 1  FS-26 furthest below | 1789.55 | 330.527 | 554.911 | 414.74 | FS-26 |
| 2 | 1789.31 | 370.442 | 478.442 | 395.858 | FS-26 |
| 3 | 1789.52 | 392.812 | 436.736 | 436.577 | GBM v7 |
| 4 | 1789.3 | 459.346 | 422.081 | 443.367 | FS-26 |
| 5  FS-26 furthest above | 1789.56 | 845.492 | 506.46 | 708.079 | FS-26 |
| FS-26 against TWD-26 (Tuan's single Tweedie GLM) |   |   |   |   |   |
| Fifth of pet-years | Pet-years | FS-26 | TWD-26 | Actual | Closer to actual |
| 1  FS-26 furthest below | 1789.33 | 324.356 | 525.221 | 352.529 | FS-26 |
| 2 | 1789.59 | 365.413 | 436.88 | 325.513 | FS-26 |
| 3 | 1789.35 | 427.844 | 438.912 | 435.557 | TWD-26 |
| 4 | 1789.52 | 517.642 | 460.245 | 472.822 | TWD-26 |
| 5  FS-26 furthest above | 1789.45 | 763.378 | 537.385 | 812.221 | FS-26 |
| FS-26 against NB-2023 (current plan) |   |   |   |   |   |
| Fifth of pet-years | Pet-years | FS-26 | Current plan | Actual | Closer to actual |
| 1  FS-26 furthest below | 1789.38 | 222.465 | 427.697 | 243.947 | FS-26 |
| 2 | 1789.47 | 299.185 | 427.83 | 323.43 | FS-26 |
| 3 | 1789.48 | 384.121 | 455.941 | 385.733 | FS-26 |
| 4 | 1789.59 | 514.959 | 498.9 | 562.908 | FS-26 |
| 5  FS-26 furthest above | 1789.33 | 977.932 | 588.276 | 882.635 | FS-26 |

**Sheet: Robustness**

| Does the answer change if we make other reasonable choices? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FS-26 has the highest ranking score in every row. On fit it is behind only where the GBM has already seen the claims. 2,000 resamples of pets for the main test, 1,000 for the others. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Pets | Gini FS-26 | Gini Larkmoor | Gini GBM v7 | Gini TWD-26 | Gini Current plan | Resamples FS-26 first, Gini | Fit FS-26 | Fit Larkmoor | Fit GBM v7 | Fit TWD-26 | Fit Current plan | Resamples FS-26 first, fit |
| Main test | 24856 | 0.3344 | 0.3076 | 0.3009 | 0.2964 | 0.2786 | 1 | 0.0624 | 0.0527 | 0.0525 | 0.0478 | 0.0413 | 0.9985 |
| First policy quarter only | 24856 | 0.3322 | 0.3041 | 0.2995 | 0.2857 | 0.2777 | 1 | 0.0627 | 0.0517 | 0.0528 | 0.0447 | 0.041 | 0.992 |
| Second policy quarter only | 11560 | 0.3383 | 0.313 | 0.3037 | 0.3166 | 0.2809 | 0.987 | 0.0624 | 0.0547 | 0.0524 | 0.0541 | 0.0421 | 0.93 |
| Claims as paid to date, no development | 24856 | 0.3322 | 0.3053 | 0.2986 | 0.2935 | 0.2768 | 1 | 0.0615 | 0.052 | 0.0515 | 0.0467 | 0.0409 | 0.997 |
| Only quarters with 4+ months of payments | 16500 | 0.3122 | 0.2863 | 0.275 | 0.2738 | 0.2627 | 0.996 | 0.0543 | 0.0468 | 0.0416 | 0.0403 | 0.0387 | 0.976 |
| Paid per row limited to \$10,000 | 24856 | 0.3238 | 0.2987 | 0.29 | 0.2853 | 0.2705 | 1 | 0.0577 | 0.0502 | 0.0477 | 0.0435 | 0.0398 | 0.994 |
| Fit measure with Poisson deviance (the GBM's own objective) | 24856 | 0.3344 | 0.3076 | 0.3009 | 0.2964 | 0.2786 | 1 | 0.0678 | 0.0596 | 0.0582 | 0.0512 | 0.0463 | 0.929 |
| Fit measure with Tweedie power 1.9 | 24856 | 0.3344 | 0.3076 | 0.3009 | 0.2964 | 0.2786 | 1 | 0.0197 | 0.0164 | 0.0165 | 0.0152 | 0.0128 | 0.998 |
| FS-26 without the average-claim correction | 24856 | 0.3153 | 0.3076 | 0.3009 | 0.2964 | 0.2786 | 0.827 | 0.0577 | 0.0527 | 0.0525 | 0.0478 | 0.0413 | 0.905 |
| TWD-26 with its calendar trend removed | 24856 | 0.3344 | 0.3076 | 0.3009 | 0.2975 | 0.2786 | 1 | 0.0624 | 0.0527 | 0.0525 | 0.0481 | 0.0413 | 0.997 |
| Larkmoor scaled with hindsight to actual claims | 24856 | 0.3344 | 0.3077 | 0.3009 | 0.2964 | 0.2786 | 1 | 0.0624 | 0.0529 | 0.0525 | 0.0478 | 0.0413 | 0.997 |
| Only pets Larkmoor can score | 22898 | 0.3427 | 0.3173 | 0.3088 | 0.305 | 0.2873 | 0.999 | 0.0652 | 0.0558 | 0.0546 | 0.0505 | 0.0434 | 0.995 |
| Dogs only | 20456 | 0.3057 | 0.2856 | 0.2698 | 0.2618 | 0.2507 | 0.999 | 0.0526 | 0.0459 | 0.0429 | 0.0368 | 0.0316 | 0.989 |
| Cats only | 4400 | 0.319 | 0.2176 | 0.2885 | 0.2955 | 0.2587 | 0.876 | 0.0506 | 0.0251 | 0.0413 | 0.044 | 0.0272 | 0.735 |
| Pets enrolled Jul 2025 - Mar 2026 (GBM has seen Jul-Sep claims) | 36076 | 0.3298 | 0.3002 | 0.3238 | 0.2962 | 0.2721 | 0.814 | 0.0616 | 0.0518 | 0.0627 | 0.0493 | 0.0404 | 0.402 |
| Same pets, quarters from Oct 2025 (GBM has seen some pets' first quarter) | 35647 | 0.3323 | 0.3013 | 0.299 | 0.2966 | 0.2737 | 1 | 0.0622 | 0.0518 | 0.0498 | 0.0487 | 0.0408 | 1 |
| All first-term rows, scores as delivered, GBM left out | 40437 | 0.3497 | 0.2911 | n/a | 0.3179 | 0.2653 | 1 | 0.0719 | 0.0513 | n/a | 0.0586 | 0.0408 | 1 |
| Without the correction FS-26 still comes first, but the lead over Larkmoor is no longer clear. Cats alone are a small group (4,400 pets) and the lead there is likely, not certain. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Resampling measures chance variation in these pets. It does not measure change between now and 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: GBM v7**

| Why the GBM led the draft and does not lead here |   |   |   |   |
|---|---|---|---|---|
| Ranking score (Gini) | Pets | GBM v7 | FS-26 | GBM minus FS-26 |
| 1. It was tuned and refitted on HO-26 quarters starting July to September 2025 |   |   |   |   |
| First policy quarter. Enrolled Jul-Sep 2025 (GBM was fitted on these rows) | 11220 | 0.471 | 0.316 | 0.155 |
| First policy quarter. Enrolled Oct 2025 - Mar 2026 (GBM has not seen them) | 24856 | 0.2995 | 0.3322 | -0.0328 |
| 2. It uses the pet's claims in the last 12 months, updated every quarter |   |   |   |   |
| New customers since October, score fixed at the quote (main test) | 24856 | 0.3009 | 0.3344 | -0.0335 |
| Same pets, GBM allowed to see claims as they happen; FS-26 at quote | 24856 | 0.347 | 0.3344 | 0.0125 |
| 3. On renewals, where history is known, it is the stronger model |   |   |   |   |
| First quarter after renewal, October 2025 to March 2026 | 6310 | 0.5346 | 0.4098 | 0.1248 |
| At a quote the engine makes one call, sends no claims history, and fixes the result for 12 months (PA-2026-118, section 3). New pets have no history with us, so the fair score is the one from the first policy quarter. |   |   |   |   |
| A GBM built without claims history could do better or worse than 0.301. That cannot be learned from these scores. |   |   |   |   |
| All of these renewal pets also had a July to September quarter in the GBM's fitting data, so treat the renewal gap as promising, not proven. |   |   |   |   |

**Sheet: By group**

| Actual divided by predicted, by group of new customers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each model re-based to the actual total. Above 1.00 the model is too low for the group; below 1.00 it is too high. Main test group. |   |   |   |   |   |   |   |
| Age at quote | Pet-years | Actual \$ per pet-year | FS-26 | Larkmoor | GBM v7 | TWD-26 | Current plan |
| 0 | 4144.71 | 410.049 | 1.1168 | 0.9104 | 0.8409 | 1.1016 | 0.87 |
| 1-4 | 3058.17 | 396.96 | 1.0372 | 0.9279 | 1.0833 | 0.9634 | 0.9324 |
| 5-8 | 1346.69 | 740.389 | 0.9708 | 1.2745 | 1.2553 | 1.0831 | 1.352 |
| 9+ | 397.663 | 959.74 | 0.6662 | 1.14 | 1.0712 | 0.671 | 1.2754 |
| Species | Pet-years | Actual \$ per pet-year | FS-26 | Larkmoor | GBM v7 | TWD-26 | Current plan |
| Cat | 1589.51 | 256.837 | 0.9656 | 1.0983 | 0.8797 | 0.9154 | 0.9881 |
| Dog | 7357.73 | 527.879 | 1.0038 | 0.9907 | 1.0146 | 1.0098 | 1.0013 |
| State | Pet-years | Actual \$ per pet-year | FS-26 | Larkmoor | GBM v7 | TWD-26 | Current plan |
| AZ | 784.048 | 389.01 | 0.9833 | 0.9199 | 0.9765 | 0.9806 | 0.9389 |
| CA | 2067.71 | 542.91 | 1.0102 | 1.0107 | 1.0179 | 1.0134 | 1.0623 |
| CO | 876.691 | 486.189 | 1.1364 | 1.0463 | 1.0904 | 1.1104 | 1.0458 |
| ID | 293.715 | 332.557 | 1.2006 | 0.8928 | 1.0434 | 1.247 | 0.8671 |
| NV | 410.632 | 307.19 | 0.7163 | 0.6852 | 0.7246 | 0.719 | 0.6884 |
| OR | 1257.01 | 466.719 | 1.0257 | 1.0091 | 1.022 | 1.0035 | 1.0168 |
| UT | 282.502 | 302.79 | 0.8757 | 0.7668 | 0.871 | 0.8923 | 0.7695 |
| WA | 2974.93 | 518.463 | 0.9833 | 1.0592 | 0.9975 | 0.9916 | 1.0154 |
| Deductible | Pet-years | Actual \$ per pet-year | FS-26 | Larkmoor | GBM v7 | TWD-26 | Current plan |
| 0 | 905.842 | 591.502 | 0.9796 | 0.9453 | 0.9687 | 0.9902 | 0.9585 |
| 250 | 3397.2 | 535.198 | 1.0077 | 1.0235 | 1.0442 | 1.0117 | 1.0219 |
| 500 | 3193.33 | 457.728 | 1.016 | 1.0197 | 1.0102 | 1.0025 | 1.0175 |
| 1000 | 1450.87 | 328.481 | 0.9487 | 0.9244 | 0.8648 | 0.961 | 0.921 |
| Breed group | Pet-years | Actual \$ per pet-year | FS-26 | Larkmoor | GBM v7 | TWD-26 | Current plan |
| Brachycephalic | 1001.68 | 776.892 | 1.0148 | 0.9582 | 1.0456 | 1.0537 | 1.0955 |
| Designer cross | 702.399 | 565.82 | 1.006 | 1.0862 | 1.0045 | 1.0069 | 1.0862 |
| Domestic cat | 1174.29 | 226.804 | 0.9458 | 1.1458 | 0.8661 | 0.908 | 0.928 |
| Giant | 441.424 | 922.622 | 0.863 | 1.0942 | 1.0022 | 0.7976 | 1.3609 |
| Herding L | 682.754 | 486.633 | 1.0838 | 0.9958 | 1.0606 | 1.1053 | 0.9741 |
| Herding S | 309.737 | 394.423 | 0.9977 | 0.9097 | 0.9164 | 1.0122 | 0.8235 |
| Mixed | 1091.31 | 333.301 | 0.9323 | 0.8673 | 0.8825 | 0.9261 | 0.7577 |
| Northern | 254.136 | 345.358 | 0.9621 | 0.937 | 0.9802 | 1.0348 | 0.7431 |
| Pedigree cat | 415.215 | 341.775 | 1.0049 | 1.0192 | 0.9065 | 0.9296 | 1.1249 |
| Small hound | 361.681 | 412.887 | 0.8965 | 0.7688 | 0.8796 | 0.8955 | 0.8398 |
| Sporting L | 1250.08 | 557.218 | 1.0209 | 1.0287 | 1.0271 | 1.031 | 1.0122 |
| Sporting S | 216.542 | 528.247 | 1.2598 | 1.0615 | 1.216 | 1.2231 | 1.0676 |
| Terrier | 368.399 | 431.425 | 0.9576 | 0.9072 | 0.9523 | 1.0182 | 0.9528 |
| Toy | 677.582 | 407.257 | 1.2565 | 1.1742 | 1.2281 | 1.3046 | 0.9999 |
| Policy quarter | Pet-years | Actual \$ per pet-year | FS-26 | Larkmoor | GBM v7 | TWD-26 | Current plan |
| 1 | 6125.36 | 430.752 | 0.8977 | 0.898 | 0.8972 | 0.893 | 0.8974 |
| 2 | 2821.88 | 586.037 | 1.2223 | 1.2213 | 1.2237 | 1.2365 | 1.2231 |
| Shaded rows have under 450 pet-years. One or two large claims can move them, so do not read them as findings. |   |   |   |   |   |   |   |
| Pets aged 9 or more at quote: FS-26 is at 0.67 (95% range 0.50 to 0.87; 1,106 pets, 9% of claim dollars). It predicts more than these pets have cost so far. On the whole book at the same ages it is at 0.98. TWD-26 shows the same pattern. |   |   |   |   |   |   |   |

**Sheet: FS-26 correction**

| FS-26 must be multiplied by an average-claim factor |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FS-26's severity part predicts the logarithm of a claim. Turning that back into dollars directly gives the middle (median) claim. Vet claims have a long expensive tail, so the average claim is higher, and by more for older animals. The factor is EXP(SD² / 2), using the SDs on Tuan's model card. … |   |   |   |   |   |   |
| Species | Age band | SD on model card | Factor to apply | SD seen in HO-26 | Factor seen in HO-26 | Single-claim rows checked |
| Cat | 0 | 0.82 | 1.3996 | 0.8149 | 1.4868 | 437 |
| Cat | 1-4 | 1.14 | 1.9152 | 1.1109 | 2.169 | 780 |
| Cat | 5-8 | 1.48 | 2.9898 | 1.4833 | 2.9471 | 390 |
| Cat | 9+ | 1.61 | 3.6548 | 1.6586 | 3.999 | 241 |
| Dog | 0 | 0.75 | 1.3248 | 0.756 | 1.4819 | 3026 |
| Dog | 1-4 | 1.03 | 1.6997 | 1.0151 | 1.8684 | 5398 |
| Dog | 5-8 | 1.34 | 2.4542 | 1.3331 | 2.4207 | 2654 |
| Dog | 9+ | 1.48 | 2.9898 | 1.4299 | 2.8373 | 1210 |
| The spread seen in HO-26 matches the card. The factors seen for young animals run a little above the card, probably because claim costs have risen since FS-26 was fitted. |   |   |   |   |   |   |
| The factor changes in steps at 12 months, 5 years and 9 years. A dog's FS-26 cost goes up about 47% at its fifth birthday, almost all of it from the step; the current plan steps up 28% there. Worth smoothing before factor tables go to Rating Systems. |   |   |   |   |   |   |

**Sheet: Claims development**

| Projecting claims paid to 31 August 2026 out to 12 months |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cumulative net paid from paid\_development\_2026-08.xlsx. Factors are dollar-weighted across all rows. Each HO-26 row is projected by the number of months from the month it ended to August 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter ended | Month 0 | Month 1 | Month 2 | Month 3 | Month 4 | Month 5 | Month 6 | Month 7 | Month 8 | Month 9 | Month 10 | Month 11 | Month 12 |
| Dec 2024 | 5122867 | 8121711 | 9872458 | 10822428 | 11438825 | 11819758 | 12043661 | 12171865 | 12268649 | 12314736 | 12344423 | 12361297 | 12375167 |
| Jan 2025 | 5595018 | 8495990 | 10186469 | 11109504 | 11717111 | 12130597 | 12346136 | 12472059 | 12559427 | 12602372 | 12631032 | 12647866 | 12661745 |
| Feb 2025 | 5621716 | 8521641 | 10232084 | 11188552 | 11803260 | 12222648 | 12451420 | 12582799 | 12673050 | 12718199 | 12747145 | 12764330 | 12778620 |
| Mar 2025 | 5316228 | 8066926 | 9809090 | 10673964 | 11251054 | 11647144 | 11870273 | 11988009 | 12070925 | 12115138 | 12143311 | 12160361 | 12173414 |
| Apr 2025 | 6126707 | 9397264 | 11386263 | 12437130 | 13094241 | 13521626 | 13759262 | 13907238 | 13998114 | 14046661 | 14078748 | 14097251 | 14112797 |
| May 2025 | 5824436 | 8883947 | 10782830 | 11761118 | 12409328 | 12829903 | 13068360 | 13206253 | 13304843 | 13354624 | 13387246 | 13403871 | 13418450 |
| Jun 2025 | 5643478 | 8734205 | 10626169 | 11691537 | 12334306 | 12766659 | 13002747 | 13147166 | 13240933 | 13290603 | 13320862 | 13338494 | 13352883 |
| Jul 2025 | 6003887 | 9396642 | 11282534 | 12292708 | 12931257 | 13346494 | 13590799 | 13734783 | 13828694 | 13878012 | 13910127 | 13928356 | 13942761 |
| Aug 2025 | 6303763 | 9694584 | 11793199 | 12922327 | 13672211 | 14109374 | 14375378 | 14524580 | 14626220 | 14680195 | 14715827 | 14736009 | 14752363 |
| Sep 2025 | 6981429 | 10477043 | 12556710 | 13699982 | 14448967 | 14919517 | 15188882 | 15344277 | 15453276 | 15506273 | 15542825 | 15562537 |   |
| Oct 2025 | 6872607 | 10533080 | 12703520 | 13829770 | 14609464 | 15081472 | 15363946 | 15525606 | 15637403 | 15693537 | 15729492 |   |   |
| Nov 2025 | 6186696 | 9385601 | 11448118 | 12568186 | 13222583 | 13678871 | 13930523 | 14073357 | 14173532 | 14224110 |   |   |   |
| Dec 2025 | 6656925 | 10460915 | 12648400 | 13788212 | 14527543 | 15021629 | 15315784 | 15475573 | 15583406 |   |   |   |   |
| Jan 2026 | 6749915 | 10375897 | 12643006 | 13884125 | 14678233 | 15204211 | 15492484 | 15657374 |   |   |   |   |   |
| Feb 2026 | 7320292 | 10881867 | 13173520 | 14443025 | 15213346 | 15752481 | 16044047 |   |   |   |   |   |   |
| Mar 2026 | 7035856 | 10768717 | 13133828 | 14374125 | 15147555 | 15669245 |   |   |   |   |   |   |   |
| Apr 2026 | 7229600 | 10975793 | 13208971 | 14457918 | 15247183 |   |   |   |   |   |   |   |   |
| May 2026 | 7751877 | 11822568 | 14478417 | 15806438 |   |   |   |   |   |   |   |   |   |
| Jun 2026 | 8038029 | 12101793 | 14587858 |   |   |   |   |   |   |   |   |   |   |
| Month to next | 1.5288 | 1.2109 | 1.0933 | 1.0547 | 1.034 | 1.0186 | 1.0105 | 1.0071 | 1.0036 | 1.0023 | 1.0013 | 1.0011 |   |
| To month 12 | 2.307 | 1.5091 | 1.2462 | 1.1398 | 1.0808 | 1.0452 | 1.0262 | 1.0155 | 1.0084 | 1.0048 | 1.0024 | 1.0011 | 1 |
| HO-26 ages run from month 2 (quarters ended June 2026) upward. Overall this raises claims by 6.3% on the whole book and 11.5% on new customers since October. It does not change the order of the models. The table combines new and existing customers, so a difference in payment speed between them … |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Changes from draft**

| What changed from the 29 September draft |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The draft's figures were reproduced exactly from its 'How built' notes (table on the right). The differences below are choices about method, not arithmetic. |   |   |   |   |   |   |   |
| Draft | Why it does not answer this question | Here | Draft, reproduced | Rows | MAE | RMSE | R² |
| Every row of HO-26 | Includes renewals. NB-2027.1 is for first-term quotes only. | Pets enrolled from 1 October 2025, first term only. | NB-2023 | 107791 | 173.426 | 679.51 | 0.0006 |
| GBM scored on all quarters | The GBM was tuned on, then refitted to, HO-26 quarters starting July to September 2025. | Only customers that no model has seen. | TWD-26 | 107791 | 227.718 | 672.988 | 0.0197 |
| GBM scores as delivered | They use claims history updated each quarter. The quote call has none and is fixed for 12 months. | Each pet keeps its first-quarter score, for every model. | FS-26 | 107791 | 169.535 | 677.044 | 0.0078 |
| FS-26 = frequency × EXP(log severity) | That is the median claim. It understates the average by 25% to 73%, depending on species and age. | Multiplied by EXP(SD² / 2) from the model card. | GBM v7 | 107791 | 188.977 | 647.445 | 0.0927 |
| Larkmoor index alone, designer crosses dropped | The engine adds our plan factors, and quotes the missing pets on the current plan. Dropping them also compared models on different pets. | Plan factors applied, current plan used for missing pets, all models on the same pets. | Larkmoor | 99135 | 213.899 | 685.559 | 0.0182 |
| Claims as paid to date | Recent quarters are not fully paid. June 2026 quarters are about 80% paid. | Projected to 12 months. |   |   |   |   |   |
| Each row counted once | New pets were sampled six times as heavily as existing ones. | Sampling weights used wherever both are combined. |   |   |   |   |   |
| Ranked on MAE | 85% of new-customer rows have no claims, so MAE rewards guessing low. Predicting \$0 for every pet scores \$129.37, better than all five models. | Ranking score and deviance, both suited to average cost. |   |   |   |   |   |
| RMSE and R², averaged into one rank | Both reflect overall level, which the engine resets. Averaging ranks hides the size of gaps. | Each model re-based first. Size and range of each lead shown. |   |   |   |   |   |
| Owner-reported fit | Five different measures on different data. They cannot be compared. | Left out. |   |   |   |   |   |
| No measure of certainty |   | 2,000 resamples of pets. |   |   |   |   |   |

**Sheet: Method**

| Method and assumptions |   |
|---|---|
| Score to dollars per pet-year | NB-2023: inc\_lc\_mo × 12. TWD-26: twd\_pp. FS-26: fs\_freq × EXP(fs\_sev\_ln + SD²/2). GBM v7: gbm\_exp\_paid ÷ exposure\_yrs. Larkmoor: vci × deductible factor × reimbursement factor. |
| Main test group | Pets enrolled 1 October 2025 to 31 March 2026, all their rows in HO-26 (one or two policy quarters). All are in their first term and carry the same sampling weight. |
| Score at quote | The score on the pet's first policy quarter is used for all its rows. Age, trend date and claims history are therefore as they stood on the enrolment date. |
| Larkmoor fallback | Larkmoor is scaled so the pets it can score average the same as the current plan does on them. No claims data is used. Scaling it with hindsight to actual claims makes no practical difference (Robustness). |
| Actual cost | Net paid by 31 August 2026 × factor to month 12. Payments after month 12 are under 0.3% and ignored. |
| Weights | Pet-years × pet\_wt. |
| Gini | 1 minus twice the area under the curve of cumulative claim dollars against cumulative pet-years, pets sorted by model score. Ties share one point. |
| Deviance explained | 1 minus model deviance ÷ deviance of one flat average. Tweedie power 1.55, from TWD-26's card. Each model re-based to the actual total first. |
| Ranges | Pets resampled with replacement, keeping all rows of a pet together. 2.5th and 97.5th percentiles. All models use the same resamples. Seed 20261022. |
| Not covered | Model cost, licence terms, filing effort, customer response to new prices, and cost changes after mid-2026. |
| Code | loss\_cost\_comparison.py (analysis) and build\_scorecard.py (this workbook and the memo figure). |
