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
