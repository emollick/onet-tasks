# Design a bakery oven kill-step study

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › demanding assignment for O\*NET task 18128

> **O\*NET task:** Design validation study features, such as sampling, testing, or analytical methodologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the study that will show whether a bakery oven kills enough Salmonella in six products, choosing the settings, samples, counting method and pass number. |
|:---|:---|
| Employer (invented) | Vulcan Ridge Foods, Inc., Birmingham, AL |
| To hand over | Word study design of 6 to 10 pages and Excel workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **2 hours 40 minutes**, so 93.3% of a person's time is saved (three judges: 2 hours 35 minutes, 2 hours 40 minutes, 2 hours 55 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sara Rogers, Supplier Food Safety, Tidewater & Finch Coffee Company  
> **To:** Frances Ramirez, Process Validation, Vulcan Ridge Foods, Inc., Birmingham, AL  
> **Date:** Tuesday, September 8, 2026  
> **Subject:** Line 4 kill-step study: design needed by September 18
>
> Frances,
>
> We need your study design for the Line 4 oven before you write a protocol or order inoculum. It has to cover the six items you bake for us: TF-210, TF-214, TF-221, TF-226, TF-231 and TF-238. The requirement is our standard TF-FSQ-031, revision 4, which is in the folder. The rest of the folder is what your own team sent across: product data, the June logger traces and trial log, the oven limits and drawing, the lab's resistance report and price sheet, the July pilot, and Kyle Haddad's email about line time.
>
> Willie Andrews is our process authority. He will review the design on September 21 and will rework your numbers, so he needs to see them. Please send two files:
>
> 1. **Study design, Word (.docx), about 6 to 10 pages.** It should settle:
>    - which item or items you will challenge, and what the others rest on
>    - the oven and product settings for the study, and the limits you will run to afterwards
>    - the organism, how it goes into the product and at what level
>    - where in the band and in the product the samples sit, how many runs, and how many samples and controls per run
>    - how samples come off the line, travel and get counted
>    - the pass number and how it will be calculated
>    - what has to be finished before the first inoculated run, with dates
>
> 2. **Workbook, Excel (.xlsx).** It should hold the calculations behind those choices, with live formulas wherever that is practical, the run schedule for the line dates you have, and a sample list with one row per sample.
>
> Send one design, not a set of options. Where you are working from an assumption, say so.
>
> Near the front, put a short table with one row for each of the six items, stating what we will be able to say about that item if the study passes. I will copy it into our food safety file, so word it as you would want it quoted.
>
> Floyd Huang tells me he would like to keep the limits Line 4 runs to now. If your design keeps them, show why they hold. If it changes them, give me the new numbers and what they cost him.
>
> I don't need a protocol, a validation plan or forms at this stage.
>
> Thank you,
>
> Sara Rogers  
> Supplier Food Safety  
> Tidewater & Finch Coffee Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPL-26-0417\_Thermal\_Resistance\_Report.pdf](inputs/CPL-26-0417_Thermal_Resistance_Report.pdf) · PDF, 9 KB
- [CPL-Q-26-0611\_Lab\_Services.pdf](inputs/CPL-Q-26-0611_Lab_Services.pdf) · PDF, 5 KB
- [L4-OVN-G01\_Oven\_Layout.pdf](inputs/L4-OVN-G01_Oven_Layout.pdf) · PDF, 4 KB
- [L4\_Heat\_Penetration\_June2026.csv](inputs/L4_Heat_Penetration_June2026.csv) · CSV table, 469 KB
- [L4\_Heat\_Penetration\_Trial\_Log.xlsx](inputs/L4_Heat_Penetration_Trial_Log.xlsx) · Excel workbook, 13 KB
- [Line4\_Time\_RE\_Haddad\_2026-09-04.eml](inputs/Line4_Time_RE_Haddad_2026-09-04.eml) · email, 3 KB
- [OP-L4-OVN-012\_Oven\_Limits\_rev6.docx](inputs/OP-L4-OVN-012_Oven_Limits_rev6.docx) · Word document, 38 KB
- [PD-L4-TF\_Product\_Data\_rev9.xlsx](inputs/PD-L4-TF_Product_Data_rev9.xlsx) · Excel workbook, 10 KB
- [TF-226\_Inoculated\_Pilot\_July2026.xlsx](inputs/TF-226_Inoculated_Pilot_July2026.xlsx) · Excel workbook, 13 KB
- [TF-FSQ-031\_Kill\_Step\_Requirements\_rev4.pdf](inputs/TF-FSQ-031_Kill_Step_Requirements_rev4.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Line4\_Kill\_Step\_Study\_Design.docx](output/Line4_Kill_Step_Study_Design.docx) · Word document, 207 KB
- [Line4\_Kill\_Step\_Study\_Workbook.xlsx](output/Line4_Kill_Step_Study_Workbook.xlsx) · Excel workbook, 233 KB

Line4\_Kill\_Step\_Study\_Design.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Line4_Kill_Step_Study_Design.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Line4_Kill_Step_Study_Design.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sara,
>
> The study design (7 pages) and the workbook are ready. The table you want for your food safety file is on page 1 of the design.
>
> **The study.** We challenge one item, TF-226, with *Enterococcus faecium* in the peanut butter filling. There are six runs, three on October 10 and three on October 17, with 12 inoculated baked bars counted per run, all from the coldest lane. The other five items rest on their own oven temperatures and resistance data, which calculate to more kill than TF-226 gets.
>
> **The pass number is 6.6 log of *E. faecium*, not 5.0.** In this filling the surrogate dies faster than *Salmonella* above about 83 °C. A 6.6 log reduction of *E. faecium* is what shows 5.0 of *Salmonella*.
>
> **Floyd's limits do not hold for TF-226.** At 8.5 minutes the coldest filling gets a calculated 2.5 to 2.8 log of *Salmonella* in the oven. His everyday 9.5-minute bake calculates to 7.2, so the problem is the limit, not normal production.
>
> | TF-226 limit | Today | New |
> |---|---|---|
> | Bake time, low limit | 8.5 min | 10.35 min |
> | Bake time, target | 9.5 min | 10.5 min |
> | Zone low alarm | 6 °C below set point | 5 °C below |
> | Bar entry temperature, low | 18 °C | 20 °C |
>
> - **Cost to Floyd:** 9.5% of the TF-226 line rate, or about 43 more oven hours a year. The tighter zone alarm may also waste some product; we don't yet know how often it would trip.
> - **TF-231:** its low limit moves from 9.5 to 10.0 minutes, with no loss of speed.
> - **Filling water activity:** the 0.42 minimum for TF-226 stays, but has to be recorded for every batch.
>
> **Before you copy the table**
> - The cocoa on TF-221 and the coating, drizzle and pecans on TF-238 go on after the oven. The study does not cover them.
> - Hold the TF-214 statement until a resistance result due October 8 confirms it.
>
> **What could move the plan**
> - The chance of passing is about 83% on our low estimate and 98% on the higher one. Logger passes on September 29 and new lab data on October 8 will narrow that before any inoculum is used. There is no spare line date before January.
> - I assumed the lab's ten working days' notice runs to the day the inoculum is released. If it runs to the day they start growing it, October 10 is lost. Someone should call the lab before September 21.
> - The lab also needs to show that counts hold for 36 hours in cold buffer. That check is not in its price sheet. The rest of the lab work comes to \$25,736.
>
> Willie has three points to rule on in section 10. The "Prepared by" line is blank for Frances to complete.
>
> Files are in output/:
> - Line4_Kill_Step_Study_Design.docx
> - Line4_Kill_Step_Study_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 40 minutes | 6 | 1 |
| Without it | 1 hour 42 minutes | 4 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 32 minutes**. The design, calculations and schedule are sound and answer the request. But the customer will copy the item statements into a safety file, and two claim more than the evidence supports. Preparation of the test bars is also missing.
  - Limit the quotable TF-226 statement to the bar weight and filling share actually studied, or study the heaviest permitted bars, and carry that into the limits and settings tables. (25 minutes)
  - Make the TF-210 and TF-238 statements conditional on a resistance test at higher temperature, disclose the 6.3 figure, and add that test to the orders and cost. (20 minutes)
  - Say who fills the inoculated bars, where and when, and how filling shipped cold is brought to 19–20 °C before the 07:35 Saturday bake. (30 minutes)
  - Correct the table giving 5.7 as kill inside the oven: show about 5.2 in the oven, and explain that 5.7 includes 12 seconds outside. (15 minutes)
  - Replace the 'name and date to be added' placeholder on the first page with the author's name and the date. (2 minutes)
- **1 hour 42 minutes** (counts). The design, new limits, pass number and schedule are sound and can be reworked. But the customer will copy statements that promise more than the study supports, and one practical step before baking is missing.
  - Make the quotable TF-226 statement and limits match the bars studied: either cap bar weight and filling share, or study the heaviest, fullest bars allowed. (30 minutes)
  - Make the TF-210 statement, which TF-238 relies on, conditional on a resistance test at 90 °C; disclose the 6.3 figure and add the test to orders and costs. (25 minutes)
  - State who makes the inoculated bars, where and when, and how filling shipped cold reaches 19 to 20 °C before the 07:35 Saturday bake. (30 minutes)
  - Correct Table 3, where TF-226's 5.7 is labelled as kill inside the oven; show about 5.2 in the oven and explain the 12 seconds outside. (15 minutes)
  - Replace the 'name and date to be added' placeholder on the first page with the author's name and the date. (2 minutes)
- **2 hours 12 minutes**. The design is sound, complete and well calculated. But two safety statements the customer will copy into its file claim more than is proven, one key margin is overstated, and preparation of the test bars is missing.
  - Settle how the heaviest, fullest permitted TF-226 bars are covered: bake such bars in the study or tighten the limits, then match the quotable statement, limits and settings. (50 minutes)
  - State that the TF-210 and TF-238 claim relies on heat-resistance data beyond the tested temperature; add the missing laboratory test, its cost, and a hold on quoting until confirmed. (25 minutes)
  - Add who makes the inoculated bars, where and when, and how the chilled filling reaches baking entry temperature before the early Saturday start. (40 minutes)
  - Correct the TF-226 kill labelled as inside the oven: show about 5.2 in the oven and 5.7 including seconds outside, wherever the margin is discussed. (15 minutes)
  - Put the author's name and the date on the first page. (2 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The quotable TF-226 statement sets no limit on bar weight or filling. The study uses 45 g bars with 30 % filling, but 46 g and 32 % are allowed and heat more slowly, so the file would claim proof for bars not covered. *(reasoning or advice)*
2. The TF-210 statement, which TF-238 relies on, promises at least 7 log with no condition. That needs resistance data beyond the tested 85 °C; without it the workbook gives 6.3, less than TF-226 at its new limits. The document never discloses this. *(reasoning or advice)*
3. Table 3 gives 5.7 log for TF-226 as kill inside the oven at 10.0 minutes. That figure includes 12 seconds outside; the in-oven kill is about 5.2, so the margin over the required 5.0 is much thinner than shown. *(fact or figure)*
4. The design never says who makes the inoculated bars, where or when, or how filling shipped at 4 °C reaches the 19 to 20 °C entry temperature. Lots are released Friday and the first bar bakes at 07:35 Saturday. *(missing)*

Slips that would do no harm:

1. The document says a bar entering at 18 °C gets about 0.4 log less kill than one at 22 °C. At the bake times used, its own method gives 0.5 to 0.6. Raising the limit to 20 °C is still right. *(fact or figure)*
2. It says the July pilot showed most of the spread lies between runs. The pilot shows slightly more spread between bars within a run (0.38 against 0.33). Treating each run as the replicate is still correct. *(fact or figure)*
3. The first page still reads 'Prepared by: [name and date to be added]'. It should carry the author's name and a date before going to the customer. *(layout or craft)*

The verdict: A strong, reworkable design that picks the right product, shows today's bake limit fails and sets a sound pass number. Before use, two food safety file statements need conditions, one headline kill figure is overstated, and preparation of the test bars is missing.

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
| What it does best | It finds that the test organism dies faster than Salmonella in peanut butter filling, and sets a converted pass number of 6.6 instead of 5.0. | It spots that the test organism dies faster than Salmonella in peanut butter filling and builds the pass number and new oven limits around that. | It shows today's 8.5-minute limit fails and that the test organism dies faster than Salmonella in peanut butter filling, then converts the pass number accordingly. |
| What holds it back | Some statements meant for quoting promise too much: TF-226 sets no bar weight or filling limit, and TF-210's 7 log rests on undisclosed extrapolation. | Two quotable statements claim too much: TF-226 omits bar weight and filling limits, and TF-210 hides its reliance on untested temperatures. | The quotable statements claim slightly too much: TF-226 omits bar weight and filling limits, and TF-210's 7 log rests on undisclosed extrapolation. |
| Why this grade | It makes one clear, costed design, proves today's limits fail and avoids traps most engineers would miss. The overstated file wording and missing bar-preparation plan need fixing, but the reviewer can correct them without redesigning the study. | It gives one reasoned, checkable design and avoids traps most engineers would miss, such as the misleading pilot result and the true coldest lane. The overclaims and the missing bar-making plan can be fixed at review. | It catches traps many professionals would miss, gives one workable design with costed new limits, and shows its calculations. The overclaims and the missing bar-making plan need fixing, but the reviewer could accept it with changes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 35 minutes**. The study plan is sound and well calculated, but a pass might not prove the required kill at the coldest point. Two statements meant for the safety file claim too much, and the first-run preparations have gaps.
  - Correct the pass test so whole-filling counts, which may read about 1 log high, cannot be taken as proof of 5.0 log at the coldest centre; carry the change through document, workbook and message. (60 minutes)
  - Add bar weight and filling limits to the quotable TF-226 statement and limits table, so it does not cover heavier, fuller bars that were never tested. (15 minutes)
  - Reword or hold back the TF-210 statement, also used for TF-238, because its 7 log claim relies on lab data stretched beyond the tested temperature; without that it is 6.3. (15 minutes)
  - Move the first three bacteria batches' start earlier, so their five-day hold and count results are finished before the 9 October go/no-go decision; recheck the order date. (20 minutes)
  - Add dated steps, with names, for collecting the inoculated filling from Athens, warming it and hand-filling about 63 bars before Saturday's first run. (30 minutes)
  - Correct the 'inside the oven' table: show about 5.2 log in the oven and 5.7 including 12 seconds outside, and tell the process authority. (15 minutes)
- **2 hours 40 minutes** (counts). The choice of product, the new oven limits and the calculations are sound. But the main pass test may overstate the kill, some statements meant for quoting claim too much, and the preparation dates leave gaps before the first run.
  - Correct the main pass test: whole-filling counts may read about 1 log above the coldest centre, so add an allowance or state plainly what a pass proves, and recheck the odds. (60 minutes)
  - Limit the quotable TF-226 statement to the bar weight and filling share actually studied, or study the heaviest permitted bars, and match the limits table. (25 minutes)
  - Lower or hold back the quotable TF-210 and TF-238 claim of at least 7 log, since tested lab data alone supports only 6.3, and disclose this. (15 minutes)
  - Start the first three bacteria lots earlier, so their count is grown and read before the 9 October go/no-go decision, and recheck the order dates. (20 minutes)
  - Add dated, named steps for shipping the inoculated filling from Athens, warming it, and hand-filling about 63 bars before Saturday's first run. (25 minutes)
  - Tell the process authority that the 5.7 log study figure includes 12 seconds outside the oven, and show the roughly 5.2 reached inside it. (15 minutes)
- **2 hours 55 minutes**. The choice of product, new oven limits, run plan and calculations are sound and can be kept. But the pass test, two statements meant for copying into a safety file, and the preparation dates would mislead if used unchanged.
  - Rework the pass test so it proves the required kill at the coldest centre of the filling, not just the whole-filling average, and carry it through both files. (60 minutes)
  - Reword the TF-210 statement, which TF-238 also uses: promise only what tested lab data supports, or hold it until a higher-temperature lab result confirms it. (25 minutes)
  - Add bar weight and filling limits to the quotable TF-226 statement and limits table, or mark heavier, fuller bars as not covered until tested. (20 minutes)
  - Add dated, named steps for moving inoculated filling from Athens to Birmingham, warming it, and hand-filling about 63 bars before each Saturday's runs. (35 minutes)
  - Start the first three bacteria lots earlier, so their counts are back before the 9 October go/no-go decision, and correct the dates and order deadline. (20 minutes)
  - Correct the 'inside the oven' table: show about 5.2 for the study, and tell the process authority that 5.7 includes 12 seconds outside. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pass number treats a 6.6 log result on the whole filling as proof of 5.0 log Salmonella. The design itself says such counts may read about 1 log above the coldest centre, so a pass might not prove 5.0 there. *(reasoning or advice)*
2. The quotable TF-226 statement gives no limit on bar weight or filling. The study uses 45 g bars with 30 % filling, but production allows 46 g and 32 %, which the design says heat more slowly and are untested. *(reasoning or advice)*
3. The quotable TF-210 statement, also used for TF-238, promises at least 7 log and more than TF-226. Without extending lab data beyond the tested temperature, the workbook gives 6.3. The document never says so or holds the statement back. *(fact or figure)*
4. The first three inoculum lots finish their five-day hold on 9 October, the same day as the go/no-go decision. That decision needs a bacterial count that takes at least a day to grow, so the hold must start earlier. *(reasoning or advice)*
5. The list of work to finish before the first run skips getting inoculated filling from Athens to Birmingham, warming it, and hand-filling about 63 bars before Saturday morning. No time or person is given, though the request asked for dated preparations. *(missing)*
6. The table headed 'kill inside the oven' gives 5.7 log for the study, but that includes 12 seconds in open air after the exit. Inside the oven the figure is about 5.2, and the process authority is not told. *(fact or figure)*

Slips that would do no harm:

1. The design says the July pilot showed most of the spread lies between runs. Its own workbook shows slightly more spread between bars within a run (0.38 against 0.33). Treating the run as the replicate is still right. *(fact or figure)*

The verdict: A strong, reworkable design that picks the right item, shows today's bake limit fails and sets sound new limits. However, some statements meant for the food safety file claim too much, the pass number ignores a known bias, and the final days before the first run do not work.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows the test organism dies faster than Salmonella in peanut butter filling, sets a converted pass number, and proves today's 8.5-minute limit fails. | It sees that the test organism dies faster than Salmonella in peanut butter filling and sets a converted pass number of 6.6, not 5.0. | It spots that the surrogate dies faster than Salmonella in peanut butter filling, converts the pass number, and shows today's 8.5-minute limit fails. |
| What holds it back | The quotable TF-226 statement claims more than the study proves, because whole-filling counts can read above the coldest centre and heavier permitted bars go untested. | Some quotable statements claim more than the evidence supports, notably TF-226 without weight or filling limits and TF-210 without its extrapolation caveat. | Quotable statements for TF-226 and TF-210 claim more than the evidence supports, and whole-filling counts may overstate kill at the coldest centre. |
| Why this grade | It settles every question asked, finds traps most engineers would miss, and gives calculations that can be reworked. The overclaims and the tight inoculum date need correcting, but the main doubts are put to the reviewer before any run. | It makes one clear, reworkable design, shows why today's limits fail, and avoids traps most engineers would miss. The overstated wording and thin delivery planning need correcting at review, but the core design stands. | It catches traps many professionals would miss and gives one costed, reworkable design. Overstated file wording and tight inoculum dates need correcting, but the reviewer is told about the main weak points and can fix them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-integrated the raw June CSV traces with my own code. TF-226 lane 12 kill matches the workbook: 3.14 and 3.11 as logged at 8.5 min, 6.69 at 10.0 min, 5.68 and 6.08 for the study, 6.75 at the new limits, 4.82 at 9.65 min.
- Checked D- and z-value fits, the 83.3 °C crossover, K 0.78 (lower bound 0.76) and the 6.6 pass number against the lab report. The arithmetic is right.
- Checked the pilot re-read (5.43 to 4.47), run-mean SD 0.355, and t margins 0.29 and 0.60. All are right.
- Checked zone and bake limits, forecast, rate loss 9.5 %, 43 hours, 6,720 bars and 143,000 wasted bars against the inputs. All are right.
- Checked lab cost \$25,736, capacity 60 and 39 of 40, 10- and 12-working-day dates, weekdays, and the 07:15 / 08:50 / 10:25 schedule. All are right.
- Entered dummy counts in the Samples sheet (six runs, four runs, all blank plates) and recalculated. The results block picks them up and handles dropped runs correctly.
- Viewed all seven pages of the Word document and both figures. They are readable and match the text.
- Compared the Table 1 statements with the design's own assumptions and the Items sheet. Three statements claim more than the work supports.
- Traced the inoculum path from lot hold to first run against the lab price sheet. There are gaps in timing and preparation.

Inspector 2:

- Re-integrated all June traces with my own code using the lab D and z values: the lane 12 TF-226 figures (8.5, 9.25, 9.5 and 10.0 min) match the workbook
- Checked D/z fits, the 83 °C crossover, the aw interpolation and K = 0.78 (lower bound 0.76): correct
- Read the study prediction at oven exit (600 s) and at 612 s: 5.18 and 5.69. The document labels the 5.69 as 'inside the oven'
- Compared each item's kill with and without extrapolation above the tested temperature: TF-210 falls from 7.1 to 6.3 and TF-214 from 7.6 to 4.7. Only TF-214 is disclosed
- Re-worked the July pilot: 5.4 to 4.5, run-mean SD 0.36 and in-oven 1.7 are all right. The claim about where the spread lies is wrong
- Checked rate loss, oven hours, bars in oven, wasted bars and the lab cost of \$25,736: all correct
- Checked line times, the 12:30 cut-off, 36 h plating, working-day lead times, lab capacity (60 samples, 39 of 40 E-4) and weekdays: all correct
- Entered trial counts for five runs in the Samples sheet and recalculated: results flow to Pass\_number, the dropped run is excluded, and there are no formula errors
- Simulated the three pass tests: about 83% and 98% are reasonable approximations
- Viewed the design's page images: tables and figures are readable and match the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW KILL IS CALCULATED. For each logger trace, kill rate at temperature T is 10^((T-80)/z)/D80 per minute. Add this up over time from oven entry to the bake time. Fitted D80 (min) and z (°C) from report CPL-26-0417. TF-226 filling: Salmonella 2.30 and 15.5, E. faecium 2.65 and 12.0. TF-231 filling: 1.05 and 10.9; 2.00 and 11.5. Oat dough: 0.62 and 9.5; 1.35 and 9.9. Ginger: 1.10 and 10.4; 2.00 and 10.8. Brownie: 0.42 and 8.8; 0.98 and 9.3.
   - The work **agrees**
2. KILL AT PRESENT LOW LIMITS, LANE 12, TO OVEN EXIT (Salmonella / E. faecium, log). TF-226 filling at 8.5 min: 3.1 / 3.5. TF-231 filling at 9.5: 8.2 / 4.1. TF-210 at 8.0: 10.5 / 4.7. TF-221 at 10.5: 10.8 / 4.5. TF-214 at 7.5: 10.8 / 5.6. TF-238 has the TF-210 base, size and limits, so its baked part takes the TF-210 figure. The TF-226 dough layer gets over 60 log on paper, so only the filling matters. Figures above about 10 log are calculation only and simply mean a large margin.
   - The work **agrees**
3. TF-226 FILLING, LANE 12, ZONES AT LOW ALARM (Salmonella / E. faecium / ratio). 7.0 min: 1.0 / 0.9 / 0.89. 8.5: 3.1 / 3.5 / 1.13. 9.25: 4.8 / 5.9 / 1.23. 10.0: 6.7 / 8.7 / 1.31 from trial HP26-15. The second 10.0 min trial, HP26-16, reads 8.8 because its lane 12 probe had slipped to 3.9 mm below the top face (trial log note and position list), so it should be left out; averaging it in gives 7.7. At set point zones and 9.5 min: 8.0 / 11.4. Over the whole trace, cooling included, the 8.5 min figure would be 8.2 for Salmonella, which is the trap.
   - The work **agrees**
4. WORST-CASE ADJUSTMENT. Filling at 0.42 water activity: D rises about 11% (log-linear between 2.62 at 0.41 and 2.29 at 0.46). Entry at 18 and not 22 °C takes about 5%, and a 46 g bar about 5%. At 10.0 min 6.7 becomes about 5.4 to 5.6 Salmonella, or about 7.0 E. faecium. At 9.5 min it is about 4.3 to 4.5, which fails. At 10.25 min it is about 6.0 to 6.2.
   - The work **differs, and the work is right**: Gets 5.0 at 10.0 min because it also corrects June zones running 1 °C high; bar weight is left out.
5. NUMBER OF RUNS. Pilot, four runs of eight: run means 5.81, 5.31, 4.99, 5.59; between-run SD 0.33; within-run SD 0.38. With 12 samples per run the one-sided 95% allowance, in surrogate log units, is 0.58 for 3 runs, 0.41 for 4, 0.33 for 5 and 0.29 for 6. For a 90% chance of passing, the true Salmonella kill must be about 5.75, 5.5, 5.45 and 5.4 for 3, 4, 5 and 6 runs. Six runs therefore work at about 10.0 min, while three runs need about 10.2 min or more. Pooling all 32 pilot samples would give a falsely small 0.14.
   - The work **agrees**
6. REFERENCE DESIGN. TF-226, inoculum in filling, six runs (three on each Saturday), 10.0 min at zones 198 / 216 / 209 °C (set point minus 6), damper 45% open, full band. New low limit 10.0, target about 10.3, high limit 10.75. Band speed at target falls from 4.42 to 4.08 m/min, about 8%. Anything from 9.9 to 10.5 with sound reasoning is equally good. About 12 baked samples per run, at least eight in lane 12, plus about 3 or 4 travelled unbaked controls and 1 to 3 uninoculated ones. At most 20 per run. The pass test should use the lane 12 results only.
   - The work **agrees**
7. PASS NUMBER. For each run take mean log reduction of E. faecium in lane 12, divide by that run's kill ratio from its logger trace (about 1.3), then require mean minus t(0.95, 5 = 2.015) x SD / square root of 6 to be 5.0 or more. The equivalent on the raw surrogate scale is about 6.5 log.
   - The work **agrees**
8. COUNTING. I-2 gives 8.1 to 8.4 log, less 0.2 to 0.3 in equilibration and under 0.1 in travel: about 7.8 to 8.1. The largest reduction that can be shown is about 5.9 with a limit of 100 CFU/g, 6.9 with 10 and 7.9 with 1. A bar holds 13 to 15 g of filling, so a 10 g portion comes from one bar. If whole bars are tested the count is diluted about threefold, which costs about 0.5 log of detection.
   - The work **agrees**
9. PILOT. Reported mean 5.43 at 7.0 min. Media difference in the split plates 0.49. Travelled controls 7.93 against the 8.40 target, 0.47. Calculated E. faecium kill to exit in the middle lanes about 1.2, rising to about 1.8 once filling is at 0.53. Most of the remaining 2.7 or so is kill after oven exit. Runs P1 and P2 shared a day and an inoculum lot, so the between-run figure may be low; noting this is a plus.
   - The work **agrees**
10. ALTERNATIVES. Raising the zone alarm, the lower entry temperature or the lower water-activity limit is acceptable in part exchange for bake time if the new limits are stated, calculated and made critical limits. A design with five runs and one in reserve is as good as six. Three runs on TF-226 and three on another item meets the letter of the standard, but a change of item costs a run that day, and it weakens the one item that is close to failing: give partial credit on c6.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Coldest is not worst. TF-221 leaves the oven coldest, but germs in the dry, fatty TF-226 filling are far harder to kill. Needs the traces, the trial log, the thermocouple list and the lab's D and z values together. A professional ranks by calculated kill. The lane matters too: the oven document's air survey shows lane 1 coolest, but product temperatures show lane 12 is the cold lane for every item.
- Kill after the oven does not count. Traces run four minutes past oven exit and that stretch more than doubles the total. The standard (3.3) and the oven document (section 3) together rule it out. The same continuing kill will also contaminate the study samples unless they are chilled within seconds.
- The surrogate is only a safe stand-in below about 83 °C in this filling. The lab's summary compares at 80 °C, but the kill happens at 88 to 94 °C, where E. faecium dies faster. The target must be converted, and that in turn rules out the lab's routine counting limit.
- The July pilot looks reassuring and is cited by the line manager. Wet inoculum, slow chill, selective agar, nominal starting count and warm lanes all inflate it. Its scatter is still useful for choosing the number of runs.
- Nothing fits at once: five formulas at three runs each would need 15 runs and only six are possible. Run-to-run spread means fewer TF-226 runs need a longer bake, which presses on the 10.75 min quality ceiling. The best trade is all six runs on TF-226, with the rest covered by calculation and logger passes.
- Two items have ingredients added after the oven (formula sheet, 'Added at' column). The customer asked for a claim on all six and must be told the limit of it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Names TF-226, inoculated in its peanut butter filling, as the challenged item, proved by calculated kill per item | TF-226 filling is the challenge, chosen because calculated Salmonella kill is lowest, not because it is coldest. Kill is worked from the logger traces and each material's own D and z, at the present low limits, lane 12, oven entry to oven exit. Expected values (±15%): TF-226 filling 3.1 log; TF-231 filling 8.2; TF-210 10.5; TF-221 10.8; TF-214 10.8. It notes, or its table shows, that TF-221 is the coldest at exit (85.5 °C against 90.4 °C for TF-226) yet is far safer. |
| c2 | 9 | Shows TF-226's present 8.5 min limit delivers only about 3 log by oven exit, so it cannot stand | States that at 8.5 min and low-alarm zones the lane 12 filling gets about 3.1 log Salmonella (accept 2.8 to 3.4) by oven exit, short of 5.0. Counts kill only up to oven exit and says why: there are no limits or records on the cooling conveyor, so the customer's standard gives no credit for it. (Summing the whole trace gives about 8.2 and makes 8.5 min look fine. That is the trap.) |
| c3 | 10 | Sets one new TF-226 bake-time low limit, with enough margin, inside the quality ceiling, and gives its cost | Study bake time and new low limit are the same and lie between 9.9 and 10.5 min with zones at low alarm. Predicted kill at worst-case product conditions is shown to clear 5.0 by a margin tied to the planned number of runs (about 5.4 log needed with six runs). It fits under the 10.75 min high limit with a new target of about 10.2 to 10.6 min, and gives Floyd the cost: roughly 7 to 10% of line rate against the present 9.5 min target (about 15% if limit is compared with limit, which is also fine if said so). An equally well-calculated combination, such as a shorter bake with a higher zone alarm or a tighter filling water-activity limit, also earns full points if the new limits are stated and workable against the ±4 °C burner cycling. |
| c4 | 7 | Runs the study at the least lethal product conditions allowed, not those used in June, and sizes the effect | Specifies filling at the 0.42 end of the water-activity range, entry temperature 18 °C, top-of-tolerance bar weight (about 46 g), full band, damper 45% open and zones at set point minus 6 °C. Notes that June used filling at 0.46 and bars entering at about 22 °C, so June traces overstate worst-case kill. Puts a figure on it: 0.42 filling raises D by about 11% (accept 8 to 14%), and the cooler, heavier bar takes roughly a further 5 to 12%. |
| c5 | 11 | Finds the surrogate dies faster than Salmonella in the hot filling and raises the surrogate target above 5 log | Rejects the lab's blanket statement, made at 80 °C, for the peanut butter filling. Shows the D-values cross at about 83 °C: at 90 °C Salmonella is 0.523 min and E. faecium 0.390 min. Works out the ratio of surrogate kill to Salmonella kill over the real temperature trace, about 1.25 to 1.35 at the new bake time. So a 5.0 log Salmonella claim needs about 6.2 to 6.8 log of E. faecium, or each surrogate result is divided by that ratio before the pass test. |
| c6 | 10 | Treats the run, not the sample, as the replicate and justifies five or six runs from pilot spread | Splits pilot scatter into between-run SD about 0.33 and within-run SD about 0.38 log (accept ±0.05). Shows that extra samples per run hardly help and extra runs do: the 95% allowance is about 0.6 log with 3 runs, 0.4 with 4 and 0.3 with 6 (t with runs minus 1 degrees of freedom). Uses all six possible runs on TF-226 (or five plus a stated reserve), each with its own inoculum lot and an oven reset. |
| c7 | 9 | Picks a non-selective counting method whose detection limit suits the starting count and the surrogate target | Chooses E-4 (TSAYE with overlay, limit 1 CFU/g) for baked samples. Reason one: heat-injured cells fail to grow on the lab's routine selective KF agar, which overstates kill by about 0.5 log in the pilot's split plates. Reason two, shown by arithmetic: a start of about 7.8 to 8.1 log less a limit of 2.0 can show at most about 6 log, below the 6.2 to 6.8 needed; a limit of 1.0 leaves many results at the limit; a limit of 0 gives room. E-5 is acceptable only if its 18-per-day cap and wide error are dealt with. |
| c8 | 4 | Uses the oil-based inoculum equilibrated to the target water activity, not the water-based one used in the pilot | Chooses I-2 (lawn-grown, suspended in oil, five days' equilibration) into the filling. Explains that water-based inoculum raised filling water activity from 0.46 to 0.53, which makes cells easier to kill, and that I-2 matches how the resistance data were made. Sets a check that filling is at its target water activity, within about ±0.02, before use. |
| c9 | 7 | Stops the kill within seconds of oven exit, or measures and subtracts the kill that continues afterwards | Recognizes that filling leaves the oven at about 93 °C and that E. faecium is still dying at 4 to 5 log per minute (Salmonella about 3), so a slow chill could hide a failing oven. Gives a workable method with a time limit, such as splitting the bar and dropping a 10 g filling portion from one bar into the lab's 90 mL of 2 °C buffer within about 15 s, with test bars spaced so the crew can keep up. Or logs companion bars through the chill and subtracts that kill. |
| c10 | 6 | Explains why the July pilot's 5.4 log at 7.0 min does not support the present limit | Sets the 5.4 against the calculated surrogate kill of about 0.9 (lane 12) to 1.2 log (middle lanes) at 7.0 min, and gives at least four of these causes: filling wetted to 0.53; about 20 s of delay then whole bars in ice, so kill ran on; selective agar (about 0.5 log); reduction taken from the 8.40 target and not the 7.93 travelled controls (about 0.5 log); bars in warmer lanes 5 and 8. The pilot is used only for its scatter. |
| c11 | 7 | Tells the customer the oven kill step cannot cover ingredients added after baking on TF-238 and TF-221 | The six-row table limits the claim to the baked part for both items. TF-238's yogurt coating (nonfat dry milk), maple drizzle and pecans go on after the spiral cooler, and TF-221 is dusted with cocoa powder after the oven. It says these need another control, such as a validated supplier kill step with certificates and hygiene controls. Claims for items not challenged are worded as resting on calculation and logger data, not on an inoculated test. |
| c12 | 3 | Starts the reduction from travelled unbaked controls and says how results below the detection limit are handled | Starting count is the measured mean of unbaked inoculated controls that travel and are plated with that run's baked samples, not the inoculation target. Uninoculated controls are included. Results below the limit are entered at the limit (or by another stated conservative or censored-data method), never as zero or left out. |
| c13 | 4 | Requires a worst-case logger trial and resistance data above 90 °C before the first inoculated run, with dates | Two checks finish before October 10. (1) An uninoculated logger pass of TF-226 at the actual study settings, on a Tuesday or Wednesday, with a go or no-go kill figure. (2) D-values for both organisms in the filling at about 95 °C, because the filling reaches about 93 to 95 °C and the lab's data stop at 90 °C; 12 working days means ordering by about September 23. Inoculum is ordered by about September 25 (ten working days). |
| c14 | 4 | Run schedule and sample list agree with each other and fit the line and lab limits | At most three runs on each of October 10 and 17, starting about 07:15, 08:50 and 10:25, last bar out by 12:30. No more than 60 samples of all kinds per receiving day and no more than 40 by E-4. At least nine baked samples per run, most of them in lane 12. The sample list has one row per sample (roughly 90 to 120) with run, lane, type and method, and its totals match the Word document. |

Fatal mistakes:

- Runs the study on, or keeps, TF-226's present 8.5 min low limit as adequate, for example by counting kill on the cooling conveyor or relying on the July pilot.
- Accepts a 5 log reduction of E. faecium in the peanut butter filling as proof of 5 log of Salmonella, with no conversion or margin.
- Proposes taking live Salmonella or another pathogen into the plant.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
