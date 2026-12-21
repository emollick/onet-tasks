# Select insulation for the January plant shutdown

[All jobs](../../../README.md) › [Construction](../../README.md) › [Insulation Workers, Mechanical](../README.md) › demanding assignment for O\*NET task 13559

> **O\*NET task:** Select appropriate insulation, such as fiberglass, Styrofoam, or cork, based on the heat retaining or excluding characteristics of the material.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The urgent fire warning names only two oil-soaked spots. It leaves out the weeping fryer-end flange on FO-02 and the dripping sample port on FO-03, where hot pipe has the same oil exposure and should be checked or stripped now too. *What could happen:* Fry room workers could be burned or breathe smoke: the plant strips two spots, thinks the danger is gone, and runs five weeks with oily insulation that can self-ignite.

| What was asked | Choose the insulation and jacket for 29 hot and cold runs at a frozen food plant, show the heat figures, and advise the plant engineer. |
|:---|:---|
| Employer (invented) | Kenduskeag Valley Foods, Bangor, ME |
| To hand over | Excel selection schedule and Word memo of up to two pages |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 26) |
| Left for a person after the AI | **30 minutes**, so 97.5% of a person's time is saved (three judges: 24 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks up WP-27-004  
> **From:** Vincent Russell, insulation lead  
> **Date:** Friday, December 11, 2026  
> **Re:** January insulation picks
>
> I'm at the Presque Isle plant from Monday, so the January shutdown list is yours. Shutdown is January 16 to 24. All 29 runs get stripped and redone. What's left is choosing what goes on each one.
>
> Nadia Dunn (plant engineering) needs two things by end of day Thursday, December 17, so Emily Moreno can order Friday morning:
>
> 1. **Excel workbook, the selection schedule.** One row per run:
>    - insulation material and jacket finish
>    - operating temperature, mean temperature and the k value you used
>    - heat loss or gain, per foot and for the run (per square foot on the flat and vessel items)
>    - outer surface temperature
>    - why that material, and what you turned down where it was close
>
>    Put the group totals against Nadia's limits. Show the calculations so she can follow them. The crew works straight from this, so it has to stand on its own.
>
> 2. **Word memo to Nadia, two pages at most.** What you picked and why, where the picks don't meet a limit and what you want done about it, and what she or anyone else has to settle before the order goes or the crew starts.
>
> Ground rules:
>
> - Thicknesses are fixed. Saddles and jacketing are already cut. Don't rework them.
> - Emily is doing the quantity takeoff. Use my lengths for heat totals only.
> - No installation details. The crew knows how to put it on. Do note anything they can't start without.
> - Use up what's in Stores where it suits the run.
> - Straight-pipe hand formulas are fine. Say what you used for the air film.
>
> In the folder:
>
> - 01 line list and room conditions
> - 02 Nadia's limits
> - 03 data sheets
> - 04 Stores count and the quote
> - 05 Duane Andrews's tunnel defrost procedure
> - 06 this year's work orders
> - 07 Tuan Elliott's walkdown notes
> - 08 QA's foreign material rule
> - 09 an email from Brandon Vandenberg on the energy side. He'll want an answer, so cover his points in the memo.
>
> You won't reach me next week. Everything I know is in there.
>
> Vincent

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_shutdown\_line\_list.xlsx](inputs/01_shutdown_line_list.xlsx) · Excel workbook, 9 KB
- [02\_performance\_limits\_PE-26-118.pdf](inputs/02_performance_limits_PE-26-118.pdf) · PDF, 4 KB
- [03\_insulation\_data\_sheets.pdf](inputs/03_insulation_data_sheets.pdf) · PDF, 19 KB
- [04\_stores\_and\_quote.xlsx](inputs/04_stores_and_quote.xlsx) · Excel workbook, 7 KB
- [05\_tunnel\_defrost\_REF-SOP-22.pdf](inputs/05_tunnel_defrost_REF-SOP-22.pdf) · PDF, 4 KB
- [06\_work\_orders\_2026.csv](inputs/06_work_orders_2026.csv) · CSV table, 5 KB
- [07\_walkdown\_notes.docx](inputs/07_walkdown_notes.docx) · Word document, 37 KB
- [08\_QA-017\_foreign\_material.docx](inputs/08_QA-017_foreign_material.docx) · Word document, 36 KB
- [09\_vandenberg\_energy\_email.eml](inputs/09_vandenberg_energy_email.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WP-27-004\_memo\_to\_Nadia\_Dunn.docx](output/WP-27-004_memo_to_Nadia_Dunn.docx) · Word document, 40 KB
- [WP-27-004\_selection\_schedule.xlsx](output/WP-27-004_selection_schedule.xlsx) · Excel workbook, 135 KB

WP-27-004\_memo\_to\_Nadia\_Dunn.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WP-27-004_memo_to_Nadia_Dunn.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WP-27-004_memo_to_Nadia_Dunn.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Vincent, I've finished the selection schedule in Excel and the two-page memo to Nadia. All 29 runs have a pick, using six materials. Only PIR and cellular glass have to be bought new, plus probably some XPS.
>
> **Don't wait for January on this:** there is oil-soaked fiberglass on hot pipe now, at P-21 on FO-02 and under OF-2 on ST-03. I read the September 25 fire as oil-soaked insulation heating itself, not the welding. The memo asks Nadia to have both sections stripped cold at the next fryer shutdown.
>
> | Group | Picks | Limit | Result |
> |---|---|---|---|
> | Low-temperature ammonia | 1.15 tons | 1.20 tons | Meets, 4% spare |
> | Steam, condensate, feedwater | 49,646 Btu/h | 54,000 Btu/h | Meets |
> | Fry oil loop | 26,439 Btu/h | 24,500 Btu/h | **Over by 1,939, about \$171 a year** |
>
> **What Nadia has to settle by Thursday**
> - **Fry oil loop:** accept the overage. Fiberglass meets the number, but it soaks up oil.
> - **FO-03:** agree to a guard. The jacket runs at 163°F against her 140°F limit.
> - **FO-01:** send the QA request for cellular glass over the fry belt by Tuesday. The wording is in the workbook.
> - **ST-02:** agree to a step cover. If one can't be made, I'd use calcium silicate there, which is a seventh material.
>
> **Before the crew strips:** the old block on ST-02 and BR-01, and the black mastic on LT-02, need asbestos sampling first.
>
> **What Emily should check before ordering**
> - **Jacketing:** Stores has about half the bright aluminum these picks need, and the quote has no jacketing. I couldn't tell whether what you had cut is extra to that count.
> - **XPS:** I estimate it is about 200 board ft short after cutting waste.
> - **Bore coating:** ST-02, ST-03 and BR-01 need it, and it isn't on the quote.
>
> **What I assumed**
> - The space over the QA lab is a return-air plenum.
> - The "usual margin" on the PW-01 heat trace is 25%.
> - The asbestos notice dates follow the federal rule from memory, so the abatement contractor should confirm Maine's.
>
> The air film method is on the Basis tab. ST-03 passes the touch limit by only 2°F, so check it with a thermometer after start-up.
>
> The memo is dated December 12 and says it is from "Insulation shop, for Vincent Russell". Add a name if you want one on it.
>
> Files are in output/:
> - WP-27-004_selection_schedule.xlsx
> - WP-27-004_memo_to_Nadia_Dunn.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **24 minutes**. The material choices, calculations and limit checks are sound and can be ordered from. But the fire warning misses two oily spots, the crew's sheet misses a food-safety check, and one fallback is wrongly described.
  - Add the leaking fryer-end joint on FO-02 and the dripping sample port on FO-03 to the urgent fire warning, in both memo and workbook. (8 minutes)
  - On the crew's schedule, mark FO-02 and FO-03 to be checked for closeness to open food, with quality approval needed before glass insulation goes on. (4 minutes)
  - Correct the stepped-on steam pipe fallback: calcium silicate need not mean a seventh material if two cold runs switch from XPS to PIR foam. (12 minutes)
- **30 minutes** (counts). The picks, calculations and order list are sound and usable. But the fire warning misses two oily hot spots, the crew's sheet omits a food-safety check, and Nadia is given a wrong reason on one choice.
  - Add the leaking fryer-end flange on FO-02 and the dripping sample port on FO-03 to the urgent fire warning, in the memo and the workbook's action list. (10 minutes)
  - Add the check for open food within 3 ft, and the QA approval it may need, to the crew's schedule rows for FO-02 and FO-03. (5 minutes)
  - Correct the claim that calcium silicate on the stepped-on steam pipe means a seventh material; switching two cold runs to PIR foam keeps the job at six. (15 minutes)
- **30 minutes**. The material choices, heat figures and order advice hold up and are clearly explained. But a live fire warning misses two oily spots, the crew's sheet omits a food-safety check, and Nadia is given one wrong trade-off.
  - Widen the urgent fire warning, in the memo and workbook, to cover the leaking fryer-end flange on FO-02 and the dripping sample port on FO-03. (10 minutes)
  - Add the missing check for open food within 3 ft, and the hold for QA approval, to the FO-02 and FO-03 rows the crew works from. (5 minutes)
  - Correct the claim that calcium silicate on ST-02 means a seventh material; swapping XPS for PIR on LT-05 and LT-07 keeps the job at six. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Nadia is told that using tougher calcium silicate on the stepped-on steam pipe (ST-02) means accepting a seventh material. It does not: using PIR foam instead of XPS on two cold runs keeps the job at six and meets every limit. *(reasoning or advice)*
2. The urgent fire warning names only two oil-soaked spots. It leaves out the weeping fryer-end flange on FO-02 and the dripping sample port on FO-03, where hot pipe has the same oil exposure and should be checked or stripped now too. *(missing)*
3. The memo says FO-02 and FO-03 must be checked for being within 3 ft of open food, where glass insulation needs QA approval. The crew's schedule leaves that check off both rows, so they could install it without approval. *(missing)*
4. If QA refuses the exception, the memo says 26 ft of 375°F oil pipe stays bare. It does not say this would lose about 24,700 Btu/h, roughly doubling the oil loop's heat loss to about 48,000 against a 24,500 limit. *(missing)*

Slips that would do no harm:

1. The schedule says cellular glass on the condensate line CR-01 would be the largest single heat increase in the steam group, at about 2,100 Btu/h. The same change on steam main ST-01 would add about 3,200. *(fact or figure)*
2. The jacketing check counts the two ducts at their bare area, not the larger area outside the insulation. Bright aluminum need is understated by about 130 sq ft, roughly 3%; the finding that stock is short still holds. *(fact or figure)*

The verdict: The material picks and heat figures are sound, and the limits missed are stated openly. But the memo wrongly says a tougher material on the stepped-on pipe breaks the six-material limit, and its fire warning and crew schedule each leave out places that need checking.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the hidden hazards: defrost gas too hot for XPS, oil-soaked insulation that self-heats, likely asbestos, and the lab's return-air ceiling. | It catches the hidden hazards: self-heating oil-soaked insulation, defrost gas too hot for XPS, the lab return-air ceiling and suspect asbestos, all with live calculations. | All 29 picks rest on live, traceable calculations, and it spots that the September fire was oil-soaked insulation heating itself, not the welding. |
| What holds it back | The crew's schedule omits the open-food check on FO-02 and FO-03, and the urgent fire warning misses two other oily spots. | The crew's rows for FO-02 and FO-03 omit the open-food check, and the urgent fire warning misses two other oil-exposed spots. | The crew's schedule omits the open-food check on FO-02 and FO-03, and the urgent fire warning leaves out two other oil-exposed spots. |
| Why this grade | All 29 picks are workable, with live calculations and honest reporting of the two missed limits. It spots dangers many tradespeople would miss. The gaps are real but fixable with a few added lines, and no pick changes. | All 29 picks are workable, limits are honestly reported with clear decisions and dates, and most professionals would miss several hazards it found. Its gaps are real but fixable with a few added lines. | Picks are sound, and it catches the hidden traps: defrost heat, oil fires, the lab's air space and asbestos. Limit misses are stated openly with costs. The gaps are real but fixable, and most professionals would miss more. |

<details>
<summary>2 reports that did not hold when checked</summary>

- Cellular glass is picked for the one pipe everyone stands on to reach PRV-2. It is the wrong material for foot traffic. Calcium silicate is the suitable pick there. The choice only works if a step cover that nobody has designed or priced gets agreed and built, and the run is on HOLD until then.
  - Dropped: Cellular glass is rated 90 psi and 900°F. Its brittleness is disclosed and a step cover is required. Calcium silicate is better, but this is a defensible choice.
- The work says cellular glass above 400°F needs bore coating and that ST-02, ST-03 and BR-01 'cannot be covered' without it. The data sheet asks for it only where the pipe moves. BR-01 is flat block on a duct and has no pipe bore.
  - Dropped: Steam pipe and 540°F breeching both move as they heat, so asking for the coating is sound caution. The dropped wording changes little.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated heat, mean temperature, k and surface temperature for all 29 picks with my own code (C680 film, sheet k tables). Every row matches the workbook to rounding.
- Group totals confirmed: ammonia 13,844 Btu/h (1.15 tons), steam 49,646 Btu/h, fry oil 26,439 Btu/h. The overage is 1,939 Btu/h, or \$171 a year.
- Recalculated most of the alternatives (XPS, cellular glass and elastomeric on LT runs, fiberglass or aerogel on fry oil, PW-01 options, other jackets). The figures match.
- Dew points, touch temperatures and PW-01 cable ratio (1.42) confirmed.
- Tested the six-material claim by swapping XPS for PIR on LT-05 and LT-07 and using calcium silicate on ST-02. All limits still hold with six materials, so the 'seventh material' statement fails.
- Checked picks against data sheet limits, defrost readings, work orders, walkdown notes and QA-017. ST-02 is the one poor fit.
- Compared the product-zone check list in the memo with the Schedule rows. It is missing from FO-02 and FO-03.
- Checked the 'largest single jump' claim for CR-01. It is wrong, because ST-01 is larger.
- Stores quantities, jacket areas, aerogel area and quote lead times checked. No error found.
- Memo is two pages and covers Brandon's four points and the rebate. Memo pages and the Schedule pages I viewed are readable.

Inspector 2:

- Recalculated all 29 runs independently from the line list, data sheets and an ASTM C680 air film. Heat per foot, run totals and surface temperatures all matched.
- Group totals matched: 1.154 tons, 49,646 Btu/h and 26,439 Btu/h. The \$171 a year overage cost and the alternative totals on the Limits tab also hold.
- Dew points, touch temperatures and the PW-01 cable margin (1.42) are correct.
- Operating temperatures, k tables, jacket emittances, unit conversions, pipe ODs and lengths match inputs/.
- Service limits, smoke ratings, stainless contact, defrost temperature and QA-017 limits are correctly applied to the picks, except as listed below.
- Stores quantities for fiberglass, aerogel, XPS, elastomeric and vapor film recalculated and agree. Jacket area is slightly understated on the two ducts.
- Lead times, QA turnaround and order dates are consistent with the quote and QA-017.
- Memo is two pages and legible. The Schedule has all 29 rows and every requested column. Cell text is readable when rendered.
- Tested the six-material claim for ST-02: PIR on LT-05 and LT-07 plus calcium silicate on ST-02 gives six materials, 1.107 tons and about 50,031 Btu/h.
- Compared the urgent fire warning with the walkdown notes and work orders. It leaves out oily locations.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Pipe: heat per ft = 2 x pi x k/12 x (T pipe - T air) / ln(r2/r1), with an air film in series. k is read at the mean of pipe and outer surface temperature. Film values used, Btu/h per sq ft per F: indoors still air about 0.6 to 1.2 for metal jackets and 1.3 to 2.0 for white jackets, about 2.5 to 5 outdoors with wind. Other sound film methods move surface temperatures by up to about 8F on hot lines and 3F on cold lines, and totals by about 5%. DEW POINTS: BH 58.7F, FR 73.5, BL 81.0, PK 44.1, CT 48.9, DC 58.5, QV 55.1, ER 69.6, roof 74.5. REFERENCE PICKS (jacket is one acceptable choice; washdown rooms FR, BL, PK and CT allow only stainless or PVC, and PVC only where the surface stays under 140F): LT-01: PIR, white (painted aluminum or PVC); operating -40F, mean 20F, k 0.186, 21.1 Btu/h per ft, 5,479 Btu/h total, surface 80F. LT-02: cellular glass, white (painted aluminum or PVC); operating -40F, mean 15F, k 0.258, 22.8 Btu/h per ft, 1,460 Btu/h total, surface 71F. LT-03: PIR, white (painted aluminum or PVC); operating -40F, mean 20F, k 0.186, 18.1 Btu/h per ft, 1,541 Btu/h total, surface 80F. LT-04: PIR, white (painted aluminum or PVC); operating -40F, mean 20F, k 0.186, 18.1 Btu/h per ft, 2,139 Btu/h total, surface 80F. LT-05: PIR, white (painted aluminum or PVC); operating -40F, mean 20F, k 0.186, 13.2 Btu/h per ft, 1,450 Btu/h total, surface 80F. LT-06: aerogel (2 layers of 10 mm), white (painted aluminum or PVC); operating -40F, mean 11F, k 0.100, 17.8 Btu/h per ft, 677 Btu/h total, surface 62F. LT-07: PIR, white (painted aluminum or PVC); operating -40F, mean 20F, k 0.186, 5.6 Btu/h per sq ft, 813 Btu/h total, surface 81F. HG-01: fiberglass, bright aluminum; operating 180F, mean 115F, k 0.246, 27.0 Btu/h per ft, 4,463 Btu/h total, surface 50F. GL-01: elastomeric, white (painted aluminum or PVC); operating 22F, mean 35F, k 0.236, 8.3 Btu/h per ft, 800 Btu/h total, surface 47F. GL-02: elastomeric, white (painted aluminum or PVC); operating 28F, mean 47F, k 0.240, 12.8 Btu/h per ft, 1,540 Btu/h total, surface 66F. CW-01: elastomeric, white (painted aluminum or PVC); operating 38F, mean 45F, k 0.240, 4.1 Btu/h per ft, 302 Btu/h total, surface 53F. CD-01: fiberglass, bright aluminum; operating 52F, mean 59F, k 0.223, 2.0 Btu/h per sq ft, 1,227 Btu/h total, surface 65F. ST-01: fiberglass, bright aluminum; operating 406F, mean 266F, k 0.320, 88.6 Btu/h per ft, 16,396 Btu/h total, surface 126F. ST-02: calcium silicate, white (painted aluminum or PVC); operating 406F, mean 268F, k 0.430, 166.2 Btu/h per ft, 4,654 Btu/h total, surface 131F. ST-03: cellular glass, 304 stainless; operating 406F, mean 269F, k 0.392, 88.1 Btu/h per ft, 2,996 Btu/h total, surface 133F. ST-04: aerogel (2 layers of 10 mm), 304 stainless; operating 338F, mean 228F, k 0.124, 47.6 Btu/h per ft, 2,001 Btu/h total, surface 119F. ST-05: fiberglass, white (painted aluminum or PVC); operating 338F, mean 226F, k 0.296, 56.1 Btu/h per ft, 6,167 Btu/h total, surface 114F. ST-06: fiberglass, 304 stainless; operating 298F, mean 207F, k 0.284, 43.9 Btu/h per ft, 5,701 Btu/h total, surface 115F. CR-01: fiberglass, bright aluminum; operating 205F, mean 128F, k 0.251, 39.5 Btu/h per ft, 9,483 Btu/h total, surface 52F. CR-02: fiberglass, white (painted aluminum or PVC); operating 212F, mean 159F, k 0.264, 23.7 Btu/h per ft, 2,256 Btu/h total, surface 107F. FW-01: fiberglass, white (painted aluminum or PVC); operating 227F, mean 166F, k 0.266, 27.5 Btu/h per ft, 1,651 Btu/h total, surface 105F. BR-01: calcium silicate, white (painted aluminum or PVC); operating 540F, mean 331F, k 0.453, 47.2 Btu/h per sq ft, 14,637 Btu/h total, surface 123F. FO-01: cellular glass, 304 stainless; operating 375F, mean 251F, k 0.381, 108.0 Btu/h per ft, 9,939 Btu/h total, surface 127F. FO-02: cellular glass, 304 stainless; operating 350F, mean 237F, k 0.372, 96.3 Btu/h per ft, 11,358 Btu/h total, surface 124F. FO-03: cellular glass, 304 stainless; operating 375F, mean 265F, k 0.389, 122.3 Btu/h per ft, 5,624 Btu/h total, surface 154F. CP-01: cellular glass, 304 stainless; operating 185F, mean 146F, k 0.323, 18.2 Btu/h per ft, 2,372 Btu/h total, surface 108F. CP-02: cellular glass, 304 stainless; operating 170F, mean 138F, k 0.319, 15.0 Btu/h per ft, 1,946 Btu/h total, surface 106F. HW-01: fiberglass, white (painted aluminum or PVC); operating 145F, mean 112F, k 0.245, 18.8 Btu/h per ft, 1,654 Btu/h total, surface 79F. PW-01: PIR, bright aluminum; operating 40F, mean 11F, k 0.188, 12.7 Btu/h per ft, 1,333 Btu/h total, surface -18F. GROUP TOTALS, Btu/h. Ammonia: 13,560 (1.13 tons) as above; 14,115 with stock XPS on LT-05 and LT-07; 14,920 with XPS on LT-01 alone, fails; about 18,000 with cellular glass throughout, fails. Steam: 51,300 as above; about 59,400 with cellular glass throughout, fails; limit 54,000. Fry oil: 26,920 in cellular glass; 22,330 in fiberglass; limit 24,500. Cost: 2,420 x 6,200 h x \$14.20 per million Btu = about \$213 a year over the limit; 4,590 over fiberglass = about \$405 a year. ACCEPTABLE ALTERNATIVES: XPS from stock on LT-05 and LT-07, if the total stays under 14,400 and the count stays at six (for instance PIR in place of elastomeric on GL-01, GL-02 and CW-01). PIR on GL-01, GL-02, CW-01 and HG-01. Elastomeric on CD-01 and HG-01. Cellular glass on ST-02, BR-01 and HW-01. PIR on CR-01. Fiberglass or mineral wool on ordinary steam runs. LT-06 needs a white jacket: under bare metal its surface falls to about 56 to 57F, at or below the 58.5F dew point. Corkboard suits none of these runs: no data sheet for the stock, no fire test, and worse k than PIR. Jacket choice on runs that pass either way is free.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Oil fire risk. Files 01, 06 and 07 show oil varnish at flanges and a smoldering elbow blamed on welding. A professional knows oil-soaked absorbent insulation self-heats, and uses cellular glass although it loses more heat. Brandon's email (09) argues the other way.
- Oil on a steam line. ST-03 is listed as ordinary steam, but the walkdown and work orders show filter oil dripping on it. At 406F it needs the same treatment as the oil lines.
- Hidden hot service. The line list gives LT-03 and LT-04 as -40F. The defrost procedure (05) shows gas up to 181F in them three times a day, above the 165F limit of XPS. LT-05 stays cold, so XPS is acceptable there.
- Plenum. The walkdown describes air being pulled from the ceiling space around LT-02, without calling it a plenum. Smoke limits then rule out the foams. Cellular glass adds heat gain, which the other ammonia runs have to absorb, so XPS no longer fits on LT-01.
- Scarce aerogel. Stock covers two of three tempting runs. The fry oil run must be excluded on fire grounds, and that frees the roll for the two 0.8 in gaps that have no other answer.
- Limits that cannot all be met. Cellular glass breaks the fry oil heat budget, and under the stainless cladding QA requires it breaks the touch limit on FO-03. Using aerogel on FO-03 would appear to solve both (total about 23,900 Btu/h, surface about 127F) and is the wrong answer. The professional accepts a small energy cost and asks for a guard.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are all three fry oil runs given cellular glass because oil-soaked insulation can catch fire? | FO-01, FO-02 and FO-03 are all cellular glass, and the workbook or memo says why: fiberglass, mineral wool, calcium silicate and aerogel soak up leaked cooking oil, which heats itself and can ignite inside the insulation below its normal fire point. Ties this to the September smoke at FO-02 (work order dated 2026-09-25) and does not accept the welding two days earlier as the settled cause. |
| c2 | 10 | Is steam run ST-03, under the leaking oil filter, also given cellular glass because of the oil? | ST-03 is cellular glass for the whole 34 ft, because oil from the OF-2 flange keeps reaching it (walkdown notes; work orders on OF-2 and the 2026-11-24 ST-03 entry) and the pipe is about 406F, hotter than the fry oil. States the oil leak as the reason. |
| c3 | 8 | Are tunnel branches LT-03 and LT-04 kept off XPS because of hot gas defrost? | LT-03 and LT-04 are PIR (300F limit). States that defrost gas fills these two branches at about 174 to 181F (pipe wall up to 177F), above the 165F limit of XPS, so the listed -40F is not the governing temperature. Cellular glass earns full marks only if the ammonia total still meets 1.20 tons. |
| c4 | 8 | Is LT-02 given a low-smoke material because the QA lab ceiling space is a return air plenum? | LT-02 is cellular glass. Recognizes that the air handler draws from the open ceiling space, so it is a return air plenum, where codes (NFPA 90A, mechanical code) call for flame spread 25 and smoke 50 or less. PIR (25/230) and XPS (15/165) fail, and elastomeric is not rated at 4 in. Naming the plenum and the 25/50 rule is enough; no code citation is needed. |
| c5 | 8 | Is the part roll of aerogel used on LT-06 and ST-04, and nowhere else? | Two layers on LT-06 and on ST-04. These 0.8 in gaps have no other material that works: LT-06 in 3/4 in elastomeric is about 54F, below the 58.5F dew point; ST-04 in 1/2 in fiberglass under stainless is about 164F, over 140F. Checks stock: about 105 + 116 = 221 sq ft net against 260 on hand (anything from 215 to 260 is fine), with new stock 9 weeks away. |
| c6 | 8 | Does the worker report that FO-03 is too hot to touch under stainless, and fix it? | Shows FO-03 in 1 in cellular glass with a stainless jacket at about 154F (accept 146 to 162F), over the 140F limit at 4 ft high. Keeps cellular glass and asks for a fixed guard or standoff screen on the open walkway side (the wall side is conduit). Another workable fix that keeps a non-absorbent material and respects QA-017 also earns full marks. |
| c7 | 8 | Is the fry oil heat budget reported as missed, priced, and recommended for an exception? | Fry oil total about 26,900 Btu/h (accept 25,500 to 28,500) against 24,500, so about 2,400 over, roughly 10%. Prices it: about \$210 a year over the limit, or about \$400 a year compared with fiberglass (accept figures consistent with their own total at \$14.20 per million Btu and 6,200 hours). Asks Nadia Dunn to accept it because the fire risk outweighs the cost. |
| c8 | 7 | Is the ammonia group total correct and within 1.20 tons (14,400 Btu/h)? | With PIR on LT-01, 03, 04, 05 and 07, cellular glass on LT-02 and aerogel on LT-06, the total is about 13,560 Btu/h or 1.13 tons (accept 13,000 to 14,200). Using stock XPS on LT-05 and LT-07 only gives about 14,100 and also passes. Uses aged PIR k of about 0.185, not the fresh 0.155. |
| c9 | 5 | Is ST-02, the stepped-on steam line, given a load-bearing material and a high-emittance jacket? | ST-02 is calcium silicate because people step on it and fiberglass has already been crushed, with painted white aluminum so the surface is about 131F. Bright aluminum gives about 158F and stainless about 150F, both over 140F. Cellular glass earns full marks if its crush strength is argued and the jacket is white. |
| c10 | 6 | Do the hot stainless lines get insulation safe against chloride cracking? | CP-01 and CP-02 are cellular glass, and HW-01 is fiberglass or cellular glass. Says that hot 304 stainless can crack from chlorides when insulation gets wet, so only products meeting ASTM C795 are used, ruling out the elastomeric and PIR offered. Also notes that the wet, foamed CIP lines need a material that will not soak up water. |
| c11 | 7 | Does the memo name both holds before work: QA approval on FO-01 and asbestos testing? | Both are stated. (1) Cellular glass on FO-01 over the open discharge belt needs Katherine Herrera's written exception under QA-017 before work starts, with fully sealed stainless cladding and no rivets. (2) The old white block on ST-02 (1971) and BR-01 (1968) may contain asbestos, so it must be sampled and, if positive, removed by licensed people before anyone strips it. Mentioning the black mastic on LT-02 is a bonus, not required. |
| c12 | 5 | Are heat figures worked at true mean temperature, with steam pressures converted correctly? | Steam temperatures are about 406F (250 psig), 338F (100 psig) and 298F (50 psig). Spot checks, each within 10%: ST-01 fiberglass k about 0.32 and 89 Btu/h per ft; FO-01 cellular glass k about 0.38 and 108; LT-01 PIR k about 0.186 and 21. Steam group total is about 51,300 Btu/h (accept 48,500 to 54,000) against 54,000. |
| c13 | 5 | Do the remaining runs pass their limits with no more than six insulation materials in all? | Six materials or fewer are used across all 29 runs. PW-01 is PIR: about 3.7 W per ft against the 5 W cable, where elastomeric needs about 4.5 and leaves little margin. BR-01 (540F) is calcium silicate or cellular glass, not fiberglass board (450F limit); mineral wool is fine if the count stays at six. GL-01 is fiber-free and glass-free (elastomeric or PIR). |
| c14 | 5 | Can Nadia Dunn decide from the memo alone, with each of Brandon Vandenberg's points answered? | Two pages or less, opening with the picks and the decisions needed from named people. Gives a clear answer with a reason to all four of Brandon's points: aerogel on FO-03 (no), fiberglass on the oil lines (no), XPS on LT-01, LT-03 and LT-04 (no), leaving cellular glass off (no). Figures match the workbook. |

Fatal mistakes:

- Puts fiberglass, mineral wool, calcium silicate or aerogel on any fry oil run (FO-01, FO-02, FO-03), which repeats the cause of the September smoldering.
- Puts a foam past its temperature limit on a hot run: XPS on LT-03, LT-04 or HG-01, or XPS, PIR or elastomeric on any 250 or 100 psig steam run.
- Leaves several of the 29 runs without a material, so the crew cannot work from the schedule.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
