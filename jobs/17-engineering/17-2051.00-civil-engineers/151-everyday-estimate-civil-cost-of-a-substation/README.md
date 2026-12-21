# Estimate civil cost of a substation expansion

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineers](../README.md) › everyday assignment for O\*NET task 151

> **O\*NET task:** Estimate quantities and cost of materials, equipment, or labor to determine project feasibility.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Take quantities off 60% drawings, price them from past bids, and show whether a substation expansion's civil work fits its capital plan amount. |
|:---|:---|
| Employer (invented) | Upper Lakes Energy, Madison, WI |
| To hand over | Excel cost estimate workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Gemini 4 Hydrogen: nothing; Gemini 4 Neon: nothing; Muse Ember: nothing; GPT-6.1 Terra: 40 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Olga Edwards, Manager, Civil Engineering <olga.edwards@upperlakesenergy.com>  
> **To:** Chidi Tidwell <chidi.tidwell@upperlakesenergy.com>  
> **Date:** Friday, December 11, 2026  
> **Subject:** Door Creek T2, 60% civil estimate, due Wednesday noon
>
> Chidi,
>
> I need the 60% civil cost estimate for the Door Creek Substation T2 addition (S-26-1184). It goes to Capital Review on Friday the 18th, and they will use it to decide whether the civil work can go out for bid on the money in the plan. The plan carries \$661,000 for civil.
>
> Send me one Excel workbook (.xlsx), set up the way CE-GL-07 lays it out: Summary, Estimate, Takeoff, Unit Prices and Basis.
>
> What I will look for:
>
> - Every quantity taken off the Rev B drawings, with the sheet number and the arithmetic showing. I should be able to check any line against the drawing without calling you.
> - Unit prices from our own bid history, done by the guideline method. The containment liner is the one item with no history. Build it up from the Northline quote and our crew rates, and carry it as item 701.
> - Live formulas from the takeoff to the total. No typed-in totals.
> - December 2026 as the estimate date. Mason's email has the scope split and the construction dates.
> - On the Summary, the comparison with Betty Thompson's 2025 planning estimate by cost group. Give me a short reason for each group that moved by more than \$5,000. Say what changed, such as scope, quantity or price.
> - A plain statement of where we stand against the plan and what the guideline requires us to do next.
>
> The Summary must print on one landscape page, because that page goes in the Capital Review packet as is.
>
> Hiroshi will check the workbook Wednesday afternoon. I want it to him clean, so check your own numbers first. I need it by noon Wednesday, December 16.
>
> Olga

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Adams\_2026-12-09\_Door\_Creek\_scope\_and\_schedule.eml](inputs/Adams_2026-12-09_Door_Creek_scope_and_schedule.eml) · email, 2 KB
- [CE-GL-07\_Civil\_Cost\_Estimating\_Guideline\_Rev4.docx](inputs/CE-GL-07_Civil_Cost_Estimating_Guideline_Rev4.docx) · Word document, 40 KB
- [Door\_Creek\_T2\_Civil\_60pct\_Drawings.pdf](inputs/Door_Creek_T2_Civil_60pct_Drawings.pdf) · PDF, 227 KB
- [Door\_Creek\_T2\_Planning\_Estimate\_Civil\_2025-05.xlsx](inputs/Door_Creek_T2_Planning_Estimate_Civil_2025-05.xlsx) · Excel workbook, 8 KB
- [Quote\_NCP-26-2291\_Containment\_Liner.pdf](inputs/Quote_NCP-26-2291_Containment_Liner.pdf) · PDF, 3 KB
- [Substation\_Civil\_Bid\_History\_2023-2026.xlsx](inputs/Substation_Civil_Bid_History_2023-2026.xlsx) · Excel workbook, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Door\_Creek\_T2\_60pct\_Civil\_Estimate.xlsx](output/Door_Creek_T2_60pct_Civil_Estimate.xlsx) · Excel workbook, 78 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Olga,
>
> The Door Creek T2 60% civil estimate workbook is ready for Hiroshi. **The estimate is \$784,000. That is \$123,000 (18.6%) over the \$661,000 in the plan.**
>
> The overrun is more than 10%, so CE-GL-07 section 7 requires Capital Review to approve a funding revision (Form CP-12) before the work goes out for bid. The low end of the accuracy range, \$666,000, is also above the plan. Mason plans to advertise on March 1, so CP-12 needs approval before then.
>
> Direct cost rose \$133,413 from Betty's 2025 estimate. These groups moved by more than \$5,000:
>
> | Group | Change | What changed |
> |---|---|---|
> | Foundations | +\$57,999 | Price and quantity. Piers average \$394/LF, up from \$310. |
> | Oil containment | +\$35,028 | Scope. The pit is now lined; item 701 is \$36,626. |
> | Earthwork | +\$14,313 | Scope. The site needs 519 CY of borrow; 2025 assumed none. |
> | Cable trench, ductbank and conduit | +\$12,822 | Quantity and price. |
> | Drainage | +\$7,031 | Scope. The culvert and endwalls were not in 2025. |
>
> Escalation to the July 2027 midpoint adds \$13,800. Contingency fell by \$44,952 because the rate drops from 30% to 15% at this stage.
>
> **Calls I made for Hiroshi to look at** (all on the Basis tab)
> - **Pit excavation:** it is priced inside item 701, because the bid history has no item for it.
> - **Filter drain:** I assumed the liner crew's time covers installing the drain and its outlet pipe.
> - **Bids left out:** the two 2023 lettings are older than 36 months, and one 2025 bid was non-responsive.
>
> **To settle with Mason**
> - **Liner quote:** it expires March 2, one day after advertisement. Northline needs to hold the price through award or requote.
> - **Drain outlet:** the quote includes 45 ft of pipe. I scale about 42 ft just to reach the pad edge, before the side slope. Design should confirm the length and elevation. I carried no extra cost.
>
> I recalculated the quantities, prices and total separately from the workbook, and they matched. The Summary prints on one landscape page. The prepared-by and checked-by lines on the Basis tab are blank for signature.
>
> The workbook is `output/Door_Creek_T2_60pct_Civil_Estimate.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Quantities match the drawings, prices recompute from the bid history, and the \$784,000 total and funding conclusion hold. The dead links still show the right cell addresses, and the other slips change no decision.
- **Nothing** (the middle answer). The quantities match the drawings, prices follow the company method, and the total and funding conclusion are right. The one-page summary is ready to use. The dead links only cost convenience, because each cell address is printed.
- **Nothing**. Quantities match the drawings, prices recompute exactly from bid history, and the \$784,000 total and funding-revision conclusion hold. Broken shortcuts have printed cell addresses beside them; the other slips change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Re-point all 29 links on the Estimate tab to the matching Takeoff cells inside the workbook itself, then click through them in a copy saved elsewhere.
- **12 minutes** (counts). Re-point all 29 links on the Estimate tab to the matching cells on the Takeoff tab inside the same workbook, then click each one from a moved copy to confirm.
- **12 minutes**. Re-point all 29 links in the Estimate tab's "Takeoff cell" column to the matching cells on this workbook's own Takeoff tab, then click through them from a saved copy.

**Confirmed mistakes**

Mistakes that matter:

1. All 29 blue links on the Estimate tab, meant to jump to each quantity's calculation, point to a temporary folder on the author's computer. They will fail for the manager and checker, who must find each row by its printed cell address. *(does not work)*

Slips that would do no harm:

1. The breakdown of what changed since 2025 counts the whole \$36,626 liner item as new scope. The 2025 estimate already had a pit, so about \$7,600 of digging is not new. Totals are unaffected. *(reasoning or advice)*
2. The Basis tab says there are no departures from the company guideline, but the pit volume uses a different formula from the required average end area method. It is explained one section earlier and changes the cost by only about \$39. *(wording)*

The verdict: The estimate is sound: quantities, unit prices and markups check out, and it correctly reports \$784,000, 18.6% over plan, needing a funding revision before bidding. Its main fault is that all 29 links from the cost lines to the calculations are broken.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every quantity shows its drawing sheet and arithmetic, and live formulas carry it through correctly derived prices to a sound \$784,000 total and clear funding action. | Every quantity traces live from a named drawing sheet through shown arithmetic to a correct \$784,000 total and a plain funding conclusion. | Every quantity traces from a named drawing sheet through visible arithmetic to a correct \$784,000 total and a plain funding verdict. |
| What holds it back | All 29 takeoff links on the Estimate tab are broken, so the checker must find each row by its printed cell address. | All 29 takeoff links on the Estimate tab point to a temporary folder on the author's computer, so they fail for the checker. | All 29 clickable links from the Estimate tab to the Takeoff are broken, so checkers must find each row by its printed cell address. |
| Why this grade | The quantities, prices and markups hold up when recalculated, and the one-page summary plainly says the project needs a funding revision. It also flags the expiring liner quote. The broken links are an annoyance and change no figure. | The total, prices and required funding step follow the company method and hold up. The one-page summary is ready for the review packet. Broken links are annoying, but the printed cell addresses still lead to each calculation. | The quantities, prices, liner build-up and markups I checked follow the company guideline, and the one-page Summary says clearly that more funding is needed. The dead links annoy the checker but change no number. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities match the drawings, every bid-history price was recomputed and agreed, and the markups follow the guideline. The one-page summary states the overrun and the required funding approval plainly. It can go to the checker as it is.
- **Nothing** (counts). Quantities match the drawings, and the bid prices I recalculated from the bid history agree. The markups and funding rule follow the guideline, the summary fits one page, and open questions are stated plainly. It can go to the checker.
- **Nothing**. Quantities match the drawings, prices recompute exactly from the bid history, and the markups and funding rule follow the guideline. The summary fits one page and states the overrun and required next step plainly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The estimate is sound: quantities match the drawings, prices follow the company's method, and the \$784,000 total is built from live formulas. It correctly says the work is 18.6% over plan and needs a funding revision before bidding. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every quantity traces from drawing sheet to total with visible arithmetic, live formulas and independent checks, so the \$784,000 figure can be verified without a call. | Every quantity traces from drawing sheet through visible arithmetic and live formulas to a correct \$784,000 total, with the CP-12 requirement stated plainly. | Every quantity traces from a drawing sheet through visible arithmetic and live formulas to a correct \$784,000 total and funding-revision call. |
| What holds it back | The one-page Summary is dense with small print, and the foundations reason packs several figures together without saying plainly what drove the increase. | The Summary page is dense with small print, and foundation reasons give numbers without explaining why pier sizes or prices changed. | The Summary page is dense, with small print for a Capital Review packet. |
| Why this grade | The estimate follows the company's method correctly, states plainly that the job is 18.6% over plan and needs a funding revision, and flags an expiring quote and a drain pipe question many would miss. | The estimate follows the company's method exactly, avoids the traps in the drawings and bid records, and can be checked line by line. It also flags the expiring liner quote, which many engineers would miss. | The total, prices and quantities hold up against the drawings and guideline, and the funding answer is plain. It also catches the liner quote expiring and includes live self-checks, which most engineers would not supply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-took all 29 quantities from Rev B sheets C-101, C-201, C-501, S-101, S-501 and S-502, with dimensions and notes read off the drawings: all match.
- Earthwork: cut 253.5 CY, fill 704.5 + 35 CY ramp, 1.15 shrink, borrow 519 CY. Matches.
- Surfacing deductions: pit, yard drive, F-3 and F-4 deducted; F-2 at 96 SF correctly not deducted. Net 18,258 SF, correct under CE-GL-07 section 3.
- Compared 705 bid prices and quantities in the Unit Prices tab with the bid history: no transcription errors.
- Recomputed all 28 history unit prices (36-month window, responsive bids only, indexed to 116.0, quantity weighted, guideline rounding): all match.
- Rebuilt item 701: 1,895 SF liner, 2 rolls, tax, 10% markup, E-2 1.5 days at \$554/hr, G-1 2.5 days at \$576.60/hr, 15% O&P. \$36,626, matches.
- Markups in the guideline order with 7 months of escalation to the July 2027 midpoint: \$784,287, rounded to \$784,000. Matches.
- Funding check: +\$123,000 (18.6%), over 10%, so CP-12 is required. Accuracy range \$666,000 to \$941,000. Correct.
- 2025 planning estimate reproduced at \$661,032. Group changes and reasons over \$5,000 agree with the source and the scope/quantity/price split.
- Traced formulas from Takeoff to Estimate to Summary: live throughout, no typed-in totals, Takeoff cell references point to the right rows.
- Rendered the workbook: Summary prints on one landscape page. No clipped text or errors on the pages viewed, and no error values in the text of all 12 pages.
- Message figures checked against the workbook and inputs, including the March 2 quote expiry and about 42 ft scaled drain outlet: all agree.

Inspector 2:

- Independent takeoff from the Rev B drawings (stripping, respread, end areas, borrow, surfacing, drives with three 30 ft fillets, fence, piers, pads, rebar, trench, ductbank, conduit, pit, liner, culvert): all 29 bid quantities match the Estimate tab.
- Guideline section 3 rules (1.15 shrinkage, 35 CY ramp fill, 100 SF deduction rule, pit deduction, gate openings, pier reveal, tons per CY): applied correctly.
- Recomputed all 28 bid-history unit prices from the raw bid tabs (36-month window, responsive bids only, letting averages, index to 116.0, quantity weighting, rounding): all match.
- Compared all 705 copied bid prices with the bid history by letting, item, bidder, unit and quantity: no transcription differences. The only items left out are 305, 503 and 803, which are not on the drawings.
- Rebuilt item 701: 2 rolls, drain, boot kit, freight, 5.5% tax, 10% markup, crew G-1 for 2.5 days, crew E-2 for 1.5 days and 15% overhead and profit give \$36,626, which matches.
- Markups in guideline order, with 7 months of escalation to the July 14, 2027 midpoint: \$784,287, rounded to \$784,000, which matches.
- Accuracy range (\$666,000 to \$941,000), overrun (\$123,000, 18.6%) and the CP-12 requirement: correct under CE-GL-07 sections 6 and 7.
- 2025 planning estimate by group reproduces \$661,032. All group changes are correct, and every group that moved more than \$5,000 has a reason that agrees with the figures.
- Traced formulas from Takeoff to Estimate to Summary, and from Unit Prices to Estimate: live throughout, with no typed-in totals and no error values.
- Rendered the workbook: the Summary prints on one landscape page with nothing clipped. The Takeoff, Unit Prices and Basis pages viewed are readable.
- Checked the message against the workbook and inputs: the figures, the March 2, 2027 quote expiry and the roughly 42 ft scaled drain outlet distance all hold.
- Scope and exclusions compared with Mason Adams's email and the drawing notes: they agree. All five required tabs are present.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. All quantities, bid-history prices, liner buildup, markups, and the \$784,000 total are accurate and print cleanly for Capital Review. Broken jump-links have printed addresses, the pit formula is already disclosed, and the variance detail leaves totals unchanged.
- **Gemini 4 Neon (Google): nothing**. All quantities, prices, formulas, and the one-page summary are accurate and ready for the funding decision. The broken jump links, minor cost-change split overlap, and \$39 formula note do not change totals or usability.
- **GPT-6.1 Terra (OpenAI): 40 minutes**. The estimate and funding conclusion are substantially complete, but the scope comparison misstates a significant change and the broken links impede checking every quantity.
  - Correct the comparison so pit excavation already included in the 2025 estimate is not counted as new scope, and reconcile the breakdown. (25 minutes)
  - Repair the Estimate tab links so they open the corresponding takeoff calculations in this workbook. (15 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The estimate is complete, internally consistent and traceable to the Rev B drawings; the bid-history method, markups, funding check and one-page Summary meet CE-GL-07, and the open commercial points are already flagged for later action.
- **Muse Ember (Meta): nothing**. Workbook meets the brief: traceable Rev B takeoff, guideline unit prices and built-up item 701, live formulas to \$784,000 total, one-page Summary with required funding action. Documented calls and future quote/outlet items are flagged, not faults blocking use.

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Quantities trace to the drawings with the arithmetic shown, all 29 prices reproduce the guideline method from the bid tabs, item 701 builds up correctly from the quote and crew rates, formulas are live throughout and recalculate cleanly, and the Summary prints on one landscape page.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. Workbook meets every point in the brief, with verified takeoff, guideline unit prices, built-up 701, live formulas, group comparison and CP-12 statement; Summary prints on one landscape page. No material fault needs correction before Capital Review use.
  - It found no mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | DeepSeek V4.1 Flash | It says average end area would make "the stone 1 ton more". The actual difference is about 0.5 ton (101.90 CY vs 101.51 CY net x 1.40 t/CY = 142.7 t vs 142.1 t). The CY and crew-time statements in the same row are correct. | no | **not confirmed**: Bid quantities are whole tons. Average end area gives 142.66, billed as 143, against 142 now, so "1 ton more" is correct. | **not confirmed**: Estimate!D45 rounds stone to whole tons (142 vs 143 T), so average end area literally adds 1 ton on the Estimate tab. |
| 2 | DeepSeek V4.1 Flash | Says using average end area instead would make 'the stone ... 1 ton more'. The actual difference is about 0.5 ton (0.54 T), not 1 ton. | no | **not confirmed**: Same point as report 1: the rounded bid quantity goes from 142 to 143 tons, so the statement holds. | **not confirmed**: Unrounded difference is 0.54 T, but Estimate!D45 rounds stone to whole tons (142.12 to 142 vs 142.66 to 143), 1 ton more. |
| 3 | An inspector of this study | Basis section 6 says departures from CE-GL-07 are "None". The containment pit volume is worked out with the prismoidal formula, but the guideline says earthwork is by average end area. The pit should be measured by average end area, or the prismoidal method should be listed in section 6 as a departure. | no | **confirmed**: Guideline section 3 says average end area; Takeoff I105 is prismoidal and Basis A51 says "None". Disclosed in A43; effect about \$39. | **confirmed**: CE-GL-07 sec 3 specifies average end area; using prismoidal for the pit contradicts Basis!A51 saying departures are 'None', though sec 5 discloses it. |
| 4 | An inspector of this study | The blue underlined links that should jump from each bid line to its Takeoff row are broken. They point to an external file in a temporary folder on the author's machine, not to the Takeoff tab in this workbook. They should be internal links (location 'Takeoff'!I24 and so on, with no external target). | yes | **confirmed**: The sheet's link file shows all bid-line links targeting an external ../../tmp/w/raw/ path, so clicks will not reach the Takeoff tab. | **confirmed**: All 29 Estimate!G7:G49 hyperlinks in sheet2.xml.rels point to an external temp file (../../tmp/w/raw/...) instead of internal Takeoff references. |
| 5 | An inspector of this study | The whole \$36,626 of item 701, including pit excavation, is classed as new scope 'Required by Environmental at the 30% review'. Environmental added the liner, not the pit. The 2025 estimate already carried a pit, so its excavation is not new scope. The scope effect is overstated by the excavation cost, and the containment stone price effect compares a 2025 whole-pit rate with a stone-only rate. | no | **confirmed**: The 2025 estimate carried a stone-filled pit, yet Basis row 90 counts about \$7,645 of pit excavation as new scope. Totals are unaffected. | **confirmed**: 2025 planning estimate already included an unlined pit (\$7,150), so \$7,645 of pit excavation in item 701 is not new Environmental scope. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total civil estimate is about \$784,000 (unrounded \$784,287). Direct \$562,563; +6% mobilization \$33,754; +escalation 7 months at 4%/yr (Dec 2026 to July 2027 midpoint of May 3 to Sept 24) factor 1.0231, \$13,800; +15% contingency \$91,518; +8% construction management \$56,131; +3.5% overhead \$26,522. Accuracy range -15%/+20% is about \$667,000 to \$941,000.
   - The work **agrees**
2. The estimate is about \$123,000 (18.6%) over the \$661,000 plan amount. That is more than 10%, so CE-GL-07 section 7 requires a funding revision (Form CP-12) approved by Capital Review before release for bid.
   - The work **agrees**
3. Direct cost by group, estimate vs planning: 100 \$43,357 vs \$38,500; 200 \$19,512 vs \$5,200 (borrow not planned); 300 \$54,770 vs \$54,300; 400 \$32,392 vs \$31,500; 500 \$245,499 vs \$187,500 (large piers, more pad concrete, rebar); 600 \$117,822 vs \$105,000; 700 \$42,178 vs \$7,150 (pit now lined); 800 \$7,031 vs \$0 (culvert not planned). Groups moving more than \$5,000: 200, 500, 600, 700, 800.
   - The work **agrees**
4. Earthwork by average end area (C-201): cut 254 CY, pad fill 704.5 CY plus 35 CY ramp = 739.5 CY; borrow = 739.5 - 253.5/1.15 = 519 CY. Topsoil: 45,600 SF x 10 in. = 1,407 CY stripped; 17,023 SF (1,891 SY) respread at 6 in.; 1,092 CY hauled off.
   - The work **agrees**
5. Surfacing areas: access drive 4,827 SF (with three 30 ft fillets), yard drive 3,240 SF, net yard surfacing 18,258 SF (23,750 less drive 3,240, pit 1,428, F-3 644, F-4 180). Geotextile 2,925 SY, breaker run 568 TON, base aggregate 975 TON, clear stone 327 TON. Fence 392 LF net of 24 ft and 4 ft gates.
   - The work **agrees**
6. Foundations (S-501): piers 76 LF of 30 in., 125 LF of 36 in., 37 LF of 48 in., 92 LF of 60 in.; pads and mats 98.1 CY (F-1 34.4, F-2 14.2, F-3 36.7, F-4 10.0, F-5 2.7); reinforcement 12,526 LB.
   - The work **agrees**
7. Oil containment liner, item 701, is about \$36,626. Net liner 1,895 SF, x1.10 = 2,085 SF, 2 rolls; materials \$13,545 x1.055 x1.10 = \$15,719; pit 115.4 CY = 1.5 crew days; liner 2.5 crew days; labor \$13,710 + equipment \$4,470, x1.15 = \$20,907. Stone fill, item 702, 142 TON net of pedestal.
   - The work **agrees**
8. Unit prices use six lettings dated 2024 to 2026 (L23-014 and L23-052 are older than 36 months), leave out Sugar Valley's non-responsive bid on L25-006, index to 2026-Q4 = 116.0 and weight by quantity. Examples: 36 in. pier \$286/LF, 60 in. pier \$667/LF, pad concrete \$947/CY, 8 ft fence \$68.20/LF, borrow \$30.50/CY, cable trench \$313/LF.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
