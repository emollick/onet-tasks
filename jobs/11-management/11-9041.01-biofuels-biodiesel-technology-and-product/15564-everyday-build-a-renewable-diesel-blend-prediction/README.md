# Build a renewable diesel blend prediction workbook

[All jobs](../../../README.md) › [Management](../../README.md) › [Biofuels/Biodiesel Technology and Product Development Managers](../README.md) › everyday assignment for O\*NET task 15564

> **O\*NET task:** Develop computational tools or approaches to improve biofuels research and development activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel tool that predicts biodiesel and renewable diesel blend properties from component lots, checks them against product limits and finds the highest biodiesel percentage. |
|:---|:---|
| Employer (invented) | Islais Creek Fuel Company, San Francisco, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: 20 minutes; Muse Ember: 30 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#blend-lab** · Thursday, December 10, 2026
>
> **Carolyn Bowman** 9:12 AM  
> hey, got a tool-building one for you. every time a B100 lot shows up the lab makes three or four hand blends and waits on cloud points before anyone knows what we can do with it. I'd like to do that on paper first and only blend the good ones
>
> **Marcus Scott** 9:16 AM  
> yes please. what I want is an Excel workbook where I pick a B100 lot, an R99 lot and a ULSD lot if there is one, punch in vol %, pick the product, and see the predicted blend against the limits, pass or fail. everything in the limits table on the product sheet, including density and Btu/gal. also grams of each to weigh out for a 1 L hand blend
>
> **Marcus Scott** 9:19 AM  
> for cloud point, fit it to our own hand blends, the textbook index runs warm on our stuff. and give me a tab with predicted vs measured for all the old blends. if cloud is mostly within 1 °C I'll trust it
> keep a 1 °C cushion under the cloud limit when it calls pass/fail, in a cell I can change
>
> **Carolyn Bowman** 9:23 AM  
> and I want the highest biodiesel % that still makes each product, whole percents, plus what stops it going higher. have that filled in for what's in the tanks today: all five B100 lots with each of the two R99 lots, all four products
>
> **Marcus Scott** 9:25 AM  
> no macros, the lab PCs block them. and it has to keep working when we add new lots at the bottom of the list
>
> **Carolyn Bowman** 9:27 AM  
> Elizabeth is picking next week's hand blends from it, so Wednesday would be great. just the one .xlsx, with a short how-to tab so Tunde can run it too. thanks!!
>
> 📎 component_lots.xlsx  
> 📎 hand_blends_2025-26.csv  
> 📎 PS-014_Rev7_renewable_blends.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PS-014\_Rev7\_renewable\_blends.pdf](inputs/PS-014_Rev7_renewable_blends.pdf) · PDF, 4 KB
- [component\_lots.xlsx](inputs/component_lots.xlsx) · Excel workbook, 10 KB
- [hand\_blends\_2025-26.csv](inputs/hand_blends_2025-26.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS-014\_blend\_calculator.xlsx](output/PS-014_blend_calculator.xlsx) · Excel workbook, 1.4 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The blend workbook is ready: one .xlsx, no macros, with a how-to tab for Tunde. I checked it in LibreOffice, not in Excel itself, so please open it once on a lab PC before Elizabeth relies on it.
>
> **Can you trust the cloud point?** Yes, for lots like the ones you've already blended. All 48 usable hand blends come out within 1 °C of measured, with a typical miss of 0.5 and a worst of 0.94. They still do when each B100 lot is predicted without its own data. The textbook index gets 27 of 48 and runs 1 °C warm on average, as Marcus said. I left out HB-26-013, which is void.
>
> **Highest biodiesel % for today's tanks, with the 1 °C cushion** (R-26-041 / R-26-044):
>
> | B100 lot | Harbor 20 | Harbor Trial | Fleet 50 | Sierra Winter |
> |---|---|---|---|---|
> | B-26-118 used cooking oil (UCO) | 20 / 20 | 50 / 50 | 13 / 13 | **6** / 10 |
> | B-26-121 corn oil | 20 / 20 | 50 / 50 | 13 / 13 | 10 / 10 |
> | B-26-124 tallow/UCO | 20 / 20 | **42** / 50 | **12** / 13 | **5** / 10 |
> | B-26-125 canola | 20 / 20 | 50 / 50 | 13 / 13 | 10 / 10 |
> | B-26-127 tallow | 20 / 20 | **33** / **41** | **9** / 13 | **4** / 10 |
>
> Cloud point stops the bold ones. The NOx rule stops Fleet 50 at 13%, so its 20% maximum can't be reached. Everything else stops at the product maximum.
>
> **For Elizabeth's picks**
> - **Blends to confirm first:** R-26-044 is colder than any R99 you've hand-blended, and B-26-127 with R-26-041 is also a wider cloud point gap than you've tested. The workbook marks these with a star.
> - **Where that matters most:**
>   - B-26-127 in Harbor Trial with either R99, in Fleet 50 with either R99, and in Sierra Winter with R-26-041.
>   - B-26-124 at 50% in Harbor Trial with R-26-044.
> - **Why to check them:** the nearest past case, UCO with the winter-grade R-25-031, measured 0.3 to 0.9 °C warmer than predicted.
> - **Near misses:** two blends fail the cushioned limit by about 0.02 °C or less, so they're worth a bottle. They are 7% B-26-118 in Sierra Winter and 43% B-26-124 in Harbor Trial, both with R-26-041.
>
> **How it behaves**
> - You type biodiesel % and ULSD %, and R99 fills the balance.
> - A sulfur result of "&lt;1.0" counts as 1.0, so predicted sulfur reads slightly high.
> - New lots go at the bottom of the Lots tab and appear in the drop-downs. To see one on the Max biodiesel tab, pick it there.
> - A lot with a missing result is flagged, not guessed.
> - Btu/gal is calculated from the lot results. The old hand blends never measured it, so I couldn't check it.
> - Limits are PS-014 Rev 7, winter. Type in the new ones when the next revision comes out.
>
> Files are in output/:
> - PS-014_blend_calculator.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It does everything asked: all 48 old blends predict cloud point within 1 °C, the table of highest biodiesel percentages is complete, and a newly added lot works. The wrong flash point note is a side remark that changes no decision.
- **Nothing** (counts). Everything asked for is there and works, including newly added lots. All 48 old blends predict cloud point within 1 °C. The one wrong note, about small flash point misses, changes no pass, fail or blend choice.
- **Nothing**. My recalculation matched all 40 maximum-biodiesel answers. Limits match the product sheet, a newly added lot worked, and all 48 old blends land within 1 °C on cloud point. One wrong explanatory note on flash point changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note says three old blends predict low on flash point because their biodiesel lot was reported only as ">130". Using a typical flash value closes only about 0.1 °C of misses of 1.1 to 1.6 °C, so that is not the cause. *(reasoning or advice)*

The verdict: The workbook does what was asked: its cloud point predictions fall within 1 °C for all 48 old blends, the highest-biodiesel table is right, and newly added lots work. The only fault is a side note giving the wrong reason for three small flash point misses.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The cloud point fit puts all 48 usable old blends within 1 °C, and still does when each biodiesel lot is held out. | Its cloud point fit lands all 48 old blends within 1 °C, and it was also checked by holding out each biodiesel lot. | The cloud point formula, fitted to the lab's own blends, lands within 1 °C on all 48, and it was also checked with each biodiesel lot held out. |
| What holds it back | A note blames three low flash predictions on a ">130" supplier result, which explains only about a tenth of a degree of the miss. | A note blames three low flash predictions on a ">130" lot result, which explains almost none of the miss. | A note wrongly blames low flash predictions on one lot's ">130" result, and tank lots must be re-picked by hand when a tank changes. |
| Why this grade | Everything asked for is there and works without macros. I added a test lot and it flowed through correctly. It also flags blends outside past experience, which most professionals would skip. The only slip is a harmless note. | Everything asked for is there and works without macros: pass/fail, weigh-out grams, the filled-in maximum table with reasons, and room for new lots. It also flags blends beyond past experience. The only slip is a harmless note. | Everything asked for is there and works without macros. I added a test lot and it flowed through correctly. It flags blends beyond past experience, which most professionals would skip. The only error found is a harmless note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It does everything asked, with correct limits and cloud predictions within 1 °C on all 48 past blends. The wrong-unit slip needs an unlikely typing error, is flagged on the Lots tab and gives obviously absurd weights.
- **Nothing** (counts). My recalculation matched all 40 maximum percentages, and a newly added lot worked. A density typed in the wrong unit is flagged on the Lots tab and gives plainly absurd weights; the flash note changes no decision.
- **Nothing**. My recalculation matched all 40 maximum percentages and the cloud point accuracy claim, and a newly added lot worked. The wrong-unit slip is already flagged where lots are entered, and the mistaken flash note changes no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If a new lot's density is typed in the wrong unit, the Lots tab flags it, but the Blend tab still shows a green PASS with absurd weights, such as 0.18 g of biodiesel instead of 176 g. It should say CHECK INPUTS. *(does not work)*
2. A note blames three low flash point predictions on one lot's result being reported only as ">130". Using a typical real value changes them by about 0.1 °C at most, so the misses are ordinary scatter. *(reasoning or advice)*

The verdict: The workbook does everything asked: its cloud point predictions fall within 1 °C on all 48 usable past blends, and the highest-biodiesel table is sound. Two small flaws remain: a mistyped density can still show PASS, and one flash point note gives the wrong cause.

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
| What it does best | Cloud point is fitted to the lab's own blends, checked with each lot held out, and predicts all 48 within 1 °C. | Its cloud point fit matches all 48 usable old blends within 1 °C, holds when each lot is left out, and flags untested combinations. | The cloud point fit matches all 48 usable past blends within 1 °C, and the workbook flags blends that fall outside that experience. |
| What holds it back | A new lot with density typed in the wrong unit still shows a green PASS and absurd weights on the Blend tab. | A new lot's density typed in the wrong unit still shows a green PASS with absurd weights on the Blend tab. | A density typed in the wrong unit is flagged on the Lots tab, yet the Blend tab still shows PASS with absurd weights. |
| Why this grade | Everything asked for is there and works, including when I added a new lot. The answers for today's tanks are right, and it says which predictions need a lab check first. Remaining slips are minor. | Everything requested is there and works without macros. The predictions are tested honestly against past blends, all 40 maximums are filled in with reasons, and the message says which blends to confirm first. Only harmless slips were found. | Everything asked for is there and works without macros: pass/fail, weights, fitted cloud point, history check and all 40 maximums. It also tells Elizabeth which predictions to confirm first. The remaining slips are minor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independently refitted the cloud index to the 48 usable hand blends: best k = 0.0414, RMS miss 0.48 °C, worst 0.94 °C, 48 of 48 within 1 °C. Matches the workbook and the message.
- Redid the held-out check for each of the 12 B100 lots: 48 of 48 within 1 °C, worst 0.98 °C. Matches.
- Recomputed the textbook index (absolute temperature, exponent 0.05): +1.02 °C average bias, 27 of 48 within 1 °C. Matches.
- Recalculated all 40 highest-biodiesel cases (5 B100 lots x 2 R99 lots x 4 products) with the 1 °C cushion, NOx rule and composition caps: every percentage and stopping reason agrees.
- Compared the Limits tab with PS-014 Rev 7: all limits, the 50% fixed ULSD, the 2.75 ratio, the above-5% trigger and the road-product scope are correct.
- Compared every Lots and Hand blends cell with the input files: no differences. The void HB-26-013 is excluded and the 013R rerun is used.
- Checked the mixing formulas for flash, viscosity, cetane, sulfur, acid number, density and Btu/gal, plus the gram weights: all correct.
- Added new B100, R99 and ULSD lots and a new hand blend under the lists and recalculated in LibreOffice: drop-down lists, the Blend tab, the Max biodiesel tab and Pred vs measured all picked them up.
- Tried a missing cloud point, 14% biodiesel in Fleet 50, 7% vs 6% in Sierra Winter, the wrong ULSD %, totals over 100% and a cushion of 0: each gave the right response.
- Checked that the Calc grid and Calc max references line up for all 41 blocks: no misaligned references. No macros in the file.
- Entered a lot with density in g/cm3: the Lots tab flagged it, but the Blend tab still returned PASS.
- Looked at the page images for the How to, Blend, Max biodiesel, Pred vs measured, Limits and Cloud fit tabs: readable and consistent with the cells.

Inspector 2:

- Refitted the cloud point index from the raw CSV: k = 0.0414 on 48 usable blends, RMS miss 0.48 °C, worst 0.94 °C, 48 of 48 within 1 °C. Matches the workbook and message.
- Redid the hold-one-B100-lot-out check: worst miss 0.98 °C, and every k and miss matches the Cloud fit tab.
- Recalculated the textbook index: 27 of 48 within 1 °C, average +1.02 °C. Matches.
- Computed all 40 highest-biodiesel answers (5 B100 lots x 2 R99 lots x 4 products) and what stops each one. All match the workbook and the message.
- Compared the lot data and hand blend data cell by cell with inputs/, and the limits with PS-014 Rev 7. No differences.
- Recalculated density, viscosity, flash, cetane, sulfur, acid number, Btu/gal and grams for 1 L. All correct.
- Added new B100 and R99 lots at the bottom of the list, including text values, "&lt;5" and B99.9, and recalculated in LibreOffice. They appear in the drop-down source lists and calculate correctly; a missing result is flagged.
- Added a new hand blend: it appears on Pred vs measured and in the fit search.
- Tried cushion 0, over-limit blends, a NOx failure, 0% biodiesel, a missing cloud point and a lot pair that fails at 0%. All gave correct results and reasons.
- Checked the message's claims on near misses, range flags, the winter-grade R99 bias and the 13% NOx cap. All hold.
- Viewed rendered pages for How to, Blend, Max biodiesel, Pred vs measured and Cloud fit. Readable, with no macros.
- Tested the note that the >130 flash result makes three blends predict low. The stated cause does not hold.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. The workbook does what was asked and its cloud fit holds up (48 of 48 blends within 1 C), but the Blend tab still passes a lot the Lots tab has already flagged, so Elizabeth could be handed an impossible 0.18 g weigh-out. One wrong explanatory note also needs correcting.
  - Fix the Blend tab so a lot the Lots tab flags (e.g. density typed in g/cm3) shows CHECK INPUTS and no weigh-out instead of a green PASS with a 0.18 g charge. (15 minutes)
  - Correct the Pred vs measured note that blames the three low flash predictions on B-26-006's '>130' result; a typical value moves them about 0.1 C, so the misses are ordinary scatter. (5 minutes)
- **Muse Ember (Meta): 30 minutes**. Otherwise fit for use: cloud fit, limits and highest-% tables check out, but a wrong-unit density can still produce a green PASS and unusable weigh-outs, so that bypass must be closed first.
  - Make the Blend tab show CHECK INPUTS (and blank the weights) when a chosen lot's Lots-tab check is not OK, e.g. density in the wrong unit. (25 minutes)
  - Correct the Pred vs measured note: the >130 flash lot cannot explain the three low flash misses (about 0.1 °C at most); call them ordinary scatter. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cloud point fit: 48 usable hand blends (49 rows less the voided HB-26-013). Power-law index on absolute temperature, T\_blend^x = sum(vol frac \* T\_i^x) in kelvin, least-squares x = 12.1 to 12.2; bias about 0.0 C, RMSE 0.48 C, worst error 0.9 C, so all 48 are within 1 C. The textbook index (x = 20) runs about 1.0 C warm on average; straight-line volume blending runs about 1.2 C cold. Another fitted form is fine if its error is similar.
   - The work **agrees**
2. Harbor 20 highest biodiesel: 20% for all ten lot pairs, limited by the 20% product maximum.
   - The work **agrees**
3. Harbor Trial (cloud target -1 C after the 1 C cushion): R-26-041: B-26-118 50%, B-26-121 50%, B-26-124 43%, B-26-125 50%, B-26-127 34%; R-26-044: B-26-118 50%, B-26-121 50%, B-26-124 50%, B-26-125 50%, B-26-127 41%. Values below 50% are limited by cloud point; those at 50% by the product maximum. Cloud-limited values can move by 1 to 2 points with the fit, and B-26-124 with R-26-044 sits close to the line.
   - The work **agrees**
4. Fleet 50 (50% ULSD fixed on D-26-063, cloud target -9 C): R-26-041: B-26-118 13%, B-26-121 13%, B-26-124 12%, B-26-125 13%, B-26-127 9%; R-26-044: B-26-118 13%, B-26-121 13%, B-26-124 13%, B-26-125 13%, B-26-127 13%. 13% is the NOx rule: 50 / 3.75 = 13.3, so 14% fails R99 >= 2.75 x B100. B-26-124 and B-26-127 with R-26-041 are limited by cloud point instead. Allow +/-1 point on cloud-limited values.
   - The work **agrees**
5. Sierra Winter (cloud target -13 C): R-26-041: B-26-118 6%, B-26-121 10%, B-26-124 5%, B-26-125 10%, B-26-127 4%; R-26-044: B-26-118 10%, B-26-121 10%, B-26-124 10%, B-26-125 10%, B-26-127 10%. 10% is the product maximum; lower values are limited by cloud point. Allow +/-1 point on cloud-limited values.
   - The work **agrees**
6. Example blend, 20% B-26-118 and 80% R-26-041: density 799.4 kg/m3 (volume), viscosity about 3.16 mm2/s (viscosity blending index), cloud about -9.3 C, flash about 70 to 71 C (flash blending index), DCN 72.7, sulfur about 2.0 mg/kg (mass-weighted, &lt;1.0 taken as 0.5; up to 2.4 if taken as 1.0), acid number 0.07, net heat about 122,000 Btu/gal. Passes Harbor 20. For 1 L weigh 175.9 g B100 and 623.4 g R99 (vol frac x density at 15 C).
   - The work **agrees**
7. No lot pair is limited by flash, viscosity, cetane number, sulfur or acid number at its highest biodiesel percentage; only the product maximum, the NOx rule and cloud point bind.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
