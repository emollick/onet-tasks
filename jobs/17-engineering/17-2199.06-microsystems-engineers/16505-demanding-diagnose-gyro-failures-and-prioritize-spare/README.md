# Diagnose gyro failures and prioritize spare modules

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16505

> **O\*NET task:** Conduct analyses addressing issues such as failure, reliability, or yield improvement.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A test lab engineer must explain why sensors in tractor steering modules fail, judge the supplier's fix, forecast failures and allocate scarce spares. |
|:---|:---|
| Employer (invented) | Ridgeway Harmon Testing & Inspection, Macon, GA |
| To hand over | Word report of up to six pages and Excel workbook |
| Time a person needs from scratch | **50 hours** (three estimates: 46, 50, 60) |
| Left for a person after the AI | **45 minutes**, so 98.5% of a person's time is saved (three judges: 35 minutes, 45 minutes, 45 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane Delgado, Echeconnee Guidance Systems (Perry, GA)  
> **To:** Ridgeway Harmon Testing & Inspection, Microelectronics Laboratory, Macon  
> **Date:** Thursday, November 12, 2026  
> **Subject:** gyros quitting in our steering modules
>
> Hey there,
>
> Hope you're all staying warm over there. You folks did the gas analysis on some NV-310 gyros for us a couple weeks back (thanks to Folake, that was quick). Now I need somebody to pull the whole story together.
>
> Quick version: the gyro in our EG4 autosteer module works great until one day it doesn't, and then there's a grower sitting in a field with no steering. We've got about 6,000 of these out there. Norvane makes the gyro. They've sent an 8D and want my signature on it by December 4. It reads fine to me, but I'm not a MEMS person, and the 2027 build rides on it.
>
> Here's what I'm after:
>
> 1. What's killing them, and does Norvane's explanation hold up?
> 2. Should I sign? If not, tell me what you'd want from them instead.
> 3. How many are going to quit on us, and when? We tell growers eight years from install. I need a number for between now and spring, one for through the end of harvest next year, and one for the eight years.
> 4. Who gets the spares. Bobby has 97 modules on the shelf and that's all we'll have this winter, unless you see a good way to use the free gyros Norvane is offering. Dealers can swap until about April 1. After that nobody lets us near a machine until harvest wraps up around Thanksgiving 2027. Give me serial numbers, in the order you'd do them, and tell me what to do about the ones that don't get one.
>
> Everything I have is in the folder. Miguel wrote up some notes on the telemetry since it's a bit of a beast.
>
> Please send back a report in Word, six pages or less, that I can read and then forward to Norvane. Their engineers will pick at it, so show them why. I'd also like an Excel workbook with the swap list and the numbers behind it for every module still out there, set up so Miguel can follow how you got them.
>
> No need to call, just send it when it's ready. Before Thanksgiving would be great.
>
> Thanks a bunch,  
> Diane

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NV310-PS-006\_RevF\_product\_spec.pdf](inputs/NV310-PS-006_RevF_product_spec.pdf) · PDF, 72 KB
- [Norvane\_8D\_26-0417.docx](inputs/Norvane_8D_26-0417.docx) · Word document, 120 KB
- [RH-MAC-26-2207\_residual\_gas.pdf](inputs/RH-MAC-26-2207_residual_gas.pdf) · PDF, 6 KB
- [fleet\_register\_2026-11-09.csv](inputs/fleet_register_2026-11-09.csv) · CSV table, 515 KB
- [norvane\_RL-25-188\_readouts.xlsx](inputs/norvane_RL-25-188_readouts.xlsx) · Excel workbook, 30 KB
- [norvane\_die\_genealogy.csv](inputs/norvane_die_genealogy.csv) · CSV table, 241 KB
- [norvane\_lot\_history.xlsx](inputs/norvane_lot_history.xlsx) · Excel workbook, 9 KB
- [returns\_log.xlsx](inputs/returns_log.xlsx) · Excel workbook, 11 KB
- [spares\_shelf\_count\_2026-10-28.xlsx](inputs/spares_shelf_count_2026-10-28.xlsx) · Excel workbook, 12 KB
- [telemetry\_agc\_2026-11-08.csv](inputs/telemetry_agc_2026-11-08.csv) · CSV table, 1.9 MB
- [telemetry\_notes.txt](inputs/telemetry_notes.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EG4\_gyro\_swap\_workbook.xlsx](output/EG4_gyro_swap_workbook.xlsx) · Excel workbook, 9.2 MB
- [NV-310\_gyro\_failure\_report.docx](output/NV-310_gyro_failure_report.docx) · Word document, 465 KB

NV-310\_gyro\_failure\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NV-310_gyro_failure_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NV-310_gyro_failure_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diane,
>
> The report (Word, five pages) and the workbook are ready.
>
> **What's killing them.** Air is leaking in through the cap seal on about one gyro in eight. A film inside the cap, called a getter, soaks the air up for months or years. When it fills, the gyro quits within weeks. Norvane's methane is real but harmless. Every gyro has a little, and all 73 that have quit so far were leakers.
>
> **Should you sign?** No. Norvane's new recipe leaks just as often as the old one, and its getter holds about 40% as much, so a leaker dies sooner. Return the form marked "received, not accepted." Section 5 lists what to ask for instead. Your 2027 build can still go ahead if every gyro first passes a one-day argon pressure test, described in the report.
>
> **How many will quit if nothing is done** (running totals from November 9):
>
> | By | Modules |
> |---|---|
> | April 1 (about 9 are probably down already) | about 41 |
> | Thanksgiving 2027 | about 105 |
> | Eight years from install | about 513, plus the 70 already pulled |
>
> I ran the same method on last November's data as a check. It called 59 failures for the past year, and 55 happened.
>
> **Spares**
> - **Bobby's shelf:** Of the 97, 84 are sound. Nine more are slow leakers that can get a grower through 2027 but must come out next winter. **Don't ship EG4-26123, EG4-26444, EG4-30785 or EG4-30916.**
> - **Swap order:** The last page of the report lists 93 modules in order, with the spare to send for each. Those swaps cut the 105 to about 16.
> - **The ones that don't get a spare:** The next 64 are listed too. They get any rebuilt modules first. If none are ready by April 1, they rely on an early-warning alarm Miguel can set up now.
> - **Norvane's free gyros:** Take them, but only argon-tested and not in exchange for your signature. About 30 of the 250 will be leakers.
>
> **Before you rely on it**
> - Nobody has run the argon test on these parts yet. Norvane should prove it first on the 18 known leakers it already has.
> - The eight-year number is the softest, because it stretches four years of data or less.
> - 426 modules don't report in, so their dates can be off by months. Have the dealer phone and take a reading before pulling one.
> - Forward the report to Norvane, but not the workbook, which names your dealers and counties. The "Prepared by" line on the report is blank for a signature.
>
> Files are in output/:
> - NV-310_gyro_failure_report.docx
> - EG4_gyro_swap_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 4 |
| Without it | 5 hours | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all four questions with sound evidence, a tested forecast and a ready swap list. The optimistic "down to 16" and a few loose phrases would not change the refusal to sign, the swaps or the follow-up.
- **Nothing** (the middle answer). It answers all four questions with evidence, a tested forecast and a usable swap list. The count after swaps is optimistic, but the report says about nine are already down, and no decision changes.
- **25 minutes**. The cause, the advice not to sign, the forecasts and the swap list are well supported and usable. One headline number Diane will plan around and forward makes the swaps look better than they can be.
  - Correct the claim that swaps cut failures to about 16: count gyros already dead or dying before their swap, giving at least 24, in the summary and the chart. (25 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 hours 50 minutes**
  - Recount failures with the swaps, adding gyros already dead and those that quit before their swap date, then correct the page 1 figure, redraw Figure 3A and show the sum in the workbook. (50 minutes)
  - Build worksheets that calculate the two getter limits and last year's check module by module with live formulas, link the results through, and correct the note on what is typed. (4 hours)
- **5 hours** (counts)
  - Recount failures with the swaps, adding gyros already dead and those that quit before their swap date, then correct page 1, redraw Figure 3A and show the sum in the workbook. (60 minutes)
  - Add worksheets that calculate last year's check module by module and derive the 984 and 379 mV limits from the failure data, link the results, and correct the "Read me" note. (4 hours)
- **5 hours**
  - Recount failures with swaps done, adding gyros already dead or likely to quit before their swap; correct the page 1 figure, redraw Figure 3A and show the sum in the workbook. (60 minutes)
  - Add workbook sheets that calculate last year's check module by module and derive the 984 and 379 limits with live formulas, then correct the notes and any figures that shift. (4 hours)

**Confirmed mistakes**

Mistakes that matter:

1. The report says the swaps cut failures by Thanksgiving 2027 from 105 to about 16, and Figure 3A repeats it. That ignores about 9 swap-list gyros probably dead already and others that will quit while waiting. The true figure is at least 24. *(fact or figure)*
2. The workbook says everything beyond listed inputs is live formulas, but the check against last year and the key getter limits (984 and 379 mV) are typed in with no calculation shown. Miguel cannot follow or repeat them, which Diane asked for. *(missing)*

Slips that would do no harm:

1. The report tells Norvane the 28 tight test parts "did not move" under pressure. Norvane's own readings show them losing about 1 to 2 % of Q. It should say they moved only slightly, with no leak-sized drift. *(fact or figure)*
2. The report says 5,288 "tight" modules need nothing, yet about 15 without telemetry have a 2 to 45 % chance of leaking by the workbook's own figures. They should get the one-off dealer reading advised for likely leakers. *(reasoning or advice)*

The verdict: The work finds the true cause, rightly advises against signing, and gives a sound forecast and swap list. Its main fault is overstating what the swaps achieve: at least 24 gyros will quit by Thanksgiving 2027, not 16. Key workbook limits also lack workings.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | It proves a slow air leak with several independent lines of evidence, then turns that into tested failure counts and a ranked, serial-numbered swap list. | It proves the real cause, a seal leak hidden by the getter, and turns it into a tested forecast and a serial-numbered swap list. | It proves a slow seal leak and a filled getter from several independent sources, then turns that into a tested, serial-by-serial swap plan. |
| What holds it back | The claimed drop from 105 failures to about 16 is too hopeful, and the key getter limits and back-test are typed in without workings. | The claimed drop from 105 failures to 16 is too rosy, and the key getter limits and back-test are typed in without workings. | It overstates what the swaps achieve, promising about 16 remaining failures when at least 24 is right, and key getter limits are typed in without workings. |
| Why this grade | It finds the true cause, rightly advises against signing, catches bad spares on the shelf and gives a usable swap order. The overstated benefit and missing workings need fixing but change none of the decisions. | It answers all four questions correctly, catches bad spares on the shelf, checks its forecast against last year and tells Diane exactly what to demand. The overstated benefit and typed-in limits don't change any decision. | It finds the real cause, gives a clear "don't sign", forecasts failures, catches bad spares and ranks every swap. The overstated benefit and missing workings need correcting, but they change no decision Diane must make. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The diagnosis, failure forecast and swap list are sound and well tested. But the signing terms omit fixing the actual leak, and six working stopgap spares would be pulled years too early.
  - Add a demand that Norvane fix and prove the leaking cap seal, and make that and the ban on wafer-edge parts conditions for signing. (15 minutes)
  - Correct the advice on the nine stopgap spares: only three need removing next winter; give later dates for the other six in the report, message and workbook. (20 minutes)
- **45 minutes** (counts). The cause, forecast, refusal to sign and swap list are well supported and usable. But the demands going to Norvane never require the leaking seal to be fixed, and two statements need correcting before the report is forwarded.
  - Add a demand that Norvane fix and prove the leaking cap seal, and make that and the ban on wafer-edge parts conditions for signing. (20 minutes)
  - Correct the plan for the nine stopgap spares: only three need replacing next winter; give later dates for the other six in the report, workbook and message. (15 minutes)
  - Reword the claim that the 28 sound parts in Norvane's pressure test 'did not move' to say they drifted only slightly, and correct the workbook's zero. (10 minutes)
- **45 minutes**. The cause, failure counts and swap list are sound and tested against last year's failures. But the demands going to Norvane never ask for the leak itself to be fixed, and two statements need correcting first.
  - Add a demand that Norvane fix and prove the leaking cap seal, and make that fix and the ban on edge parts conditions for signing. (15 minutes)
  - Correct the advice on the nine stopgap spares in the report, message and workbook: only three must come out next winter, the other six can stay until their own dates. (20 minutes)
  - Reword the claim that the 28 sound parts 'did not move' to give their small measured drift, and replace the zeros in the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report blames a leaking cap seal, but its list of demands never asks Norvane to fix the seal. The ban on edge parts is also left out of the conditions for signing, so Diane could sign with the leak uncorrected. *(missing)*
2. All nine stopgap spares are said to need removal next winter. The workbook's own dates show only three run out before Thanksgiving 2028; the other six last until late 2029 to early 2032, so six visits and replacement gyros would be spent years early. *(reasoning or advice)*

Slips that would do no harm:

1. The report says the swaps cut 105 failures to about 16, and its chart stays flat at 70. About 9 of the 105 are probably down already and cannot be prevented, so the total would be about 25. *(fact or figure)*
2. The report says the 28 sound parts in Norvane's pressure test 'did not move', and the workbook enters zero. All 28 drifted slightly, by about 2 to 16 mV. Norvane holds the data and could dispute the sentence, though the leak conclusion stands. *(fact or figure)*
3. Some modules that send no data are labelled 'Not leaking: leave alone' although the workbook gives them up to a 45 % chance of leaking. They should get the same one-off dealer reading as the likely leakers. *(reasoning or advice)*
4. The workbook's guide tells Miguel that the error on each failure date is in column X. That column holds the error on the leak rate, and no column gives a date error. *(wording)*

The verdict: The work finds the true cause, rightly advises against signing, and gives well-tested failure forecasts and a sound swap list. Its main faults are never demanding that the leaking seal be fixed, and pulling six usable stopgap spares years too early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It proves the seal leak and getter exhaustion from several independent lines of evidence, then turns that into back-tested failure counts and a serial-by-serial swap list. | It proves a slow seal leak and getter exhaustion from several independent data sets, then back-tests a failure forecast for every module. | It proves the seal leak and filling getter from several independent lines of evidence, then back-tests its failure forecast against last year's actual failures. |
| What holds it back | The demands to Norvane never plainly require fixing the cap seal, and the edge-die ban is missing from the conditions for signing. | The conditions for signing never demand that Norvane fix the leaking seal, and leave out the ban on edge parts. | The conditions for signing never require Norvane to fix the leaking seal or bar edge parts, so Diane could sign with the leak uncorrected. |
| Why this grade | It finds the true cause, rightly says don't sign, gives tested failure numbers and a usable swap list. The missing seal-fix demand matters, but testing every gyro limits the harm. Most professionals would deliver less. | It finds the real cause, says clearly not to sign, gives tested failure counts and a usable serial-number swap list. The missing seal-fix demand and six early stopgap removals are easily corrected; most professionals would deliver less. | It finds the true cause, rightly says don't sign, gives tested failure numbers and a usable swap list, and catches bad spares. The missing seal-fix demand and early stopgap removals are easily corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every module's drift from raw telemetry (DAC rescale at fw 3.1, temperature, final-test Q). All 5,931 leak rates match the workbook, and lot, recipe, dealer, county and die position match inputs.
- Recomputed the forecast sums: 41 by April 1, 105 by Thanksgiving 2027 and 230 by Thanksgiving 2028 all reproduce. The workbook's own eight-year chances sum to 513.
- Re-ran the back-test with a Nov 8, 2025 cut-off: 4,415 modules, about 59.6 called, 55 actual, 51 of the top 55. The straight-line method called 0. Matches the report.
- Checked failure counts: 68 E41 returns, 2 'no trouble found' returns and 3 E41 in telemetry make 73. Every one drifts like a leaker.
- Checked gas arithmetic: N2+O2 swallowed 11.4, 9.9, 4.0 and 4.1 mbar, spec capacity 12 mbar. All correct.
- Checked Leg D and Legs A to C: 20 pre-drifting parts in Leg D, 12 lost lock, none of the 28 tight parts did. Ten outliers in Legs A to C are leakers. Correct.
- Checked helium fine-leak sensitivity and the argon-soak factor of 845. Both hold.
- Checked wafer-edge share (31.5 % against 3.4 %), recipe and bonder shares, median ages and Kaplan-Meier at 18 months. All reproduce to rounding.
- Compared the report's 93-row swap table and next-64 list with the workbook: serials, spares, dates and no-telemetry flags all agree, with no spare used twice.
- Checked the shelf: 84 sound, 11 leaking, 2 nearly dead, and the four do-not-ship serials are right. The stopgap dates do not support the instruction that all nine must come out next winter.
- Checked the alarm claims: all 68 connected failures crossed amber first, shortest warning 36 days, and tight gyros never rose more than 39 mV. Correct.
- Viewed all five report pages: within the six-page limit, with figures and tables readable.

Inspector 2:

- Rebuilt all 57,086 telemetry reads with the firmware 3.1 DAC rescale and temperature correction: all match the workbook.
- Checked the Modules sheet (dealer, county, lot, recipe, die position, dates) against the register and genealogy for all 5,931 active modules: no mismatches.
- Refitted every module's slope independently: matches the workbook. Chances sum to 41.0, 105.3, 230.0 and 513.3, as reported.
- Reran the November 2025 back-test: about 59.6 called, 55 happened, 51 of the top 55 were right. With Leg D limits only, 58 called. The straight line predicts 0. All agree with the report.
- Failure counts (70 pulled plus 3 in telemetry) and share quit at 18 months (0.3 % against 1.8 %) reproduce.
- Edge leaker share of 32 % against 3.4 %, and no lot effect (chi-square p = 0.39), reproduce.
- Gas analysis arithmetic, getter capacity (12 mbar), helium fine leak sensitivity and the 845 times argon factor all check out.
- Swap list: 93 unique modules in date order and 93 unique shelf spares. The report table matches the workbook, and no higher-risk module was left off.
- Spares: 84 sound, 11 leaking and 2 nearly dead reproduced. The fill dates of the nine stopgaps run from March 2028 to January 2032.
- Leg D raw reads: 20 drifters and 12 lost lock confirmed. The 28 tight parts were checked for movement during the test and all rose.
- Alarm history: all 68 connected failures crossed amber first, shortest lead 36 days. The largest rise on a tight gyro is about 38 mV.
- Page images: the report is five pages and its figures and tables are legible and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. AGC mV = counts/4096 x 2400 (2550 from firmware 3.1), divided by 1 + 0.0019 x (temperature - 25). 1/Q = mV/1.875e7. Drift = 1/Q minus 1/(final test Q). Time runs from the bond date, since the leak starts then and not at installation. Join telemetry, register, genealogy and lot history by serial and lot. Healthy modules drift about 0.35e-6 per year (methane). Leaking ones (about 10.5 % in both recipes) drift at a median of about 7.6e-6 per year for BR-12 and 5.3e-6 for BR-14. KNEE. Extending each failed Leg D part's early straight line to its last good reading gives 49-55e-6 for BR-12 (5 parts) and mostly 19-21e-6 for BR-14 (7 parts, two read higher at 24 and 28). The specification getter capacity predicts about 57e-6: 0.20 mbar.cm3/cm2 x 0.012 cm2 / 2e-4 cm3 = 12 mbar of nitrogen and oxygen; divide by about 125 (106 is also acceptable) for argon, about 0.1 mbar. BR-12 is close to this, BR-14 about a third. From the knee to loss of lock takes roughly 1 to 6 weeks for modules due before 2028, and up to a few months for slower leakers. FORECAST. Failure date = bond date + knee / drift rate, plus that short final stage. Connected active modules forecast to fail: about 29 by April 1, 2027; 84 by November 25, 2027; 127 by April 1, 2028; 460 within 8 years of installation. Moving the knees by about 5-10 % moves these to 21-44, 68-111 and 437-472 (first, second and last). Add about 2, 7 and 37 for the 426 unconnected modules. About 70 have already failed, counting the two restocked as spares. Wrong methods, for comparison: a straight line to the lock limit gives about 6 by Thanksgiving 2027 and 76 in 8 years; the specification capacity for both recipes gives about 28 and 248. EIGHT-YEAR LOSS BY RECIPE. Connected active modules: BR-12 about 6.8 %, BR-14 about 10 %. Counting those already failed: about 8 % and 11 %. SPARES. 97 less 13 rejects leaves 84. Holding back up to about 10 for unconnected modules or surprises is acceptable if explained. NOBLE GAS SCREEN. Argon at 5 bar is about 535 times its pressure in air, so 72 hours equals about 4.4 years of argon drift without using any getter capacity; a leaker shows a clear Q drop and a sound part shows none. Stay below the 10 bar limit in the specification. The 250 free gyros arrive the week of January 11, so about 220 could be screened and built before April 1. REFERENCE SWAP LIST, 84 serials in order, all with prefix EG4-: 28627, 28042, 24074, 25970, 25964, 30165, 27808, 26142, 24835, 30640, 24767, 23994, 20216, 29474, 28715, 29395, 27150, 24073, 25050, 28527, 28393, 24484, 31627, 23032, 26385, 27456, 29050, 29700, 21949, 31658, 30143, 29868, 21801, 26837, 29887, 25647, 23117, 20226, 26938, 22366, 25030, 30663, 27482, 28626, 30269, 26678, 29365, 22516, 24550, 21534, 28599, 25464, 25985, 26212, 29479, 22696, 29302, 25355, 23730, 20744, 22695, 28412, 30896, 25999, 29590, 29870, 22672, 23269, 29861, 23493, 26887, 29200, 28432, 28601, 23499, 28996, 27854, 31119, 27832, 27574, 29821, 29351, 25638, 28277. NEXT 15, nearly as good, count as matches if they appear in the last 15 places of the worker's list: 20660, 25144, 28447, 23227, 32062, 30001, 30740, 24517, 23538, 27128, 24345, 21218, 29034, 26171, 26597. Exact order inside the list may vary by many places; only membership and the early position of the E41 modules matter.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Argon without nitrogen. The 8D says missing nitrogen and oxygen rule out a leak. The lab report (samples 5-8) shows the same pattern. A professional knows getters absorb nitrogen and oxygen but not noble gases, so this is what a leak into a gettered cavity looks like.
- The cliff. Drift looks slow and straight, and the 8D extends the line to the lock limit (9.6 and 14.6 years). Once the getter is full, pressure rises about 100 times faster. The level has to be read from Leg D, which the 8D throws out, or from field histories and gas data.
- The fix makes things worse. The lot history gives BR-14 as 390 C for 25 min; the specification rates the getter after 430 C for 45 min. Leg D and the gas data show the BR-14 getter fills at about 37 % of the BR-12 level. Lower drift therefore still means shorter life.
- Age hides the problem. BR-14 has fewer returns only because it is newer. The three lots Norvane names are simply older. The equal-age comparison needs the returns log, register, genealogy and lot dates together.
- Bad spares. All 97 are marked PASS, but 11 new modules are leaking and two restocked returns are past the collapse point. The genealogy and build readings expose them. That leaves 84 spares against roughly 90 modules due by the end of harvest, so a few must wait, be watched, or get screened new stock.
- Firmware 3.1 changed the AGC scale from 2400 to 2550 mV. Raw counts must be rescaled and corrected for temperature before drift is fitted.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Names slow air leakage plus getter exhaustion as the killer, argued from the gas analysis. | Says air leaks very slowly through the cap seal; the getter (gas-absorbing film) removes nitrogen and oxygen but cannot absorb argon, so argon with no nitrogen is the sign of a leak, not proof against one. When the getter is full, nitrogen floods in and the gyro dies quickly. Cites the lab data: working drifters have argon 0.030-0.066 mbar against 0.006-0.008 in healthy parts with no nitrogen; dead parts have nitrogen 0.38-0.60 mbar. Treats methane as a real but harmless background. |
| c2 | 5 | Shows the helium fine leak test could not have detected leaks this small. | Says passing TM 1014 proves nothing here, with a number: the leaks that matter are about 1e-15 to 1e-14 atm.cc/s of air, at least 5 orders of magnitude below the 5e-8 reject limit, because the cavity is only 0.20 mm3 (2e-4 cc). |
| c3 | 7 | Rejects the 51-year temperature claim and puts the discarded pressure test (Leg D) back as valid evidence. | Both: (a) heat speeds up methane release but hardly changes a leak, so 2,000 h at 125 C is only about 2,000 h (0.23 year) of leak exposure, not 51 years; (b) leaks speed up with outside air pressure, so 8 bar is about 8 times faster, and the 12 of 48 Leg D parts that died show the field failure, not cap flexing. |
| c4 | 10 | Derives the drift level at which gyros collapse, separately for each bond recipe. | Gives the rise in 1/Q since final test at the collapse point (the knee): about 52e-6 for BR-12 (accept 47-58e-6) and about 19-20e-6 for BR-14 (accept 17-23e-6). Equivalent forms are fine: Q near 12,500 and 21,500, AGC near 1,480 and 860 mV, or argon gain near 0.09 and 0.035 mbar. Must be based on Leg D, field histories or gas data. |
| c5 | 10 | Tells Diane not to sign, because the BR-14 fix lowers drift but shortens life. | Clear do-not-sign. Explains that BR-14 leaks more slowly (about 30 % lower) but its getter holds only about 35-40 % as much gas, because 390 C for 25 min under-activates a getter specified at 430 C for 45 min. Result: BR-14 loses more modules inside 8 years, roughly 10-11 % against 7-8 % (any clear BR-14-worse result from the data is fine). |
| c6 | 5 | Shows BR-14's lower return rate is only because those modules are younger. | Compares the recipes at equal age. Within 2 years of bonding there are about 8 BR-12 failures against about 24 BR-14 (cumulative about 0.3 % against 1.8 %). Any sound equal-age comparison pointing the same way earns full marks. |
| c7 | 5 | Finds that leaking die come mainly from the wafer edge, in all lots, so the three-lot containment is wrong. | Reports a sharp step near 58 mm radius (accept 55-62 mm): about 27-29 % of outer die leak against about 3 % inside, in both recipes and all lots. Says Norvane's three lots are not special: only a handful (about 3) of their roughly 380 active modules are due by Thanksgiving 2027. |
| c8 | 8 | Forecasts failures to spring 2027 and to the end of harvest 2027. | From now to about April 1, 2027: 22-48 modules (reference about 30 with telemetry plus about 2 without). From now to about Thanksgiving 2027, cumulative: 70-120 (reference about 85 plus about 7). Gives a range or states the uncertainty. Counts may be given with or without the unconnected modules if it says which. |
| c9 | 4 | Forecasts how many modules will fail inside eight years of installation. | Between 430 and 650 (about 7-11 % of 6,051). Reference: about 460 with telemetry, about 37 without, and about 70 already failed, so about 570. Any clearly stated basis inside the range is fine. |
| c10 | 8 | Rejects the 13 bad modules on the spares shelf. | Rejects these 13 and leaves 84 usable (allow one error): EG4-26123, 26444, 30785, 28400, 30916, 27630, 30035, 27575, 28704, 28524, 28454, 28661, 30068. The first two are the "could not repeat it" returns, at 2,185 and 2,096 mV and about to die. The others show AGC up about 12 % or more since build although marked PASS. |
| c11 | 11 | The swap list names the right modules in order of forecast failure. | Take the first 84 serials on the list. At least 68 are among the 84 in the answers section, and the three modules already showing E41 (24074, 25964, 28627) are in the top 10. If fewer than 84 are listed because some spares are held back, at least 80 % of those listed must match. Extra swaps for later-screened stock are not penalised. |
| c12 | 5 | Gives a working screen for the 250 free gyros, and asks Norvane for a real fix. | Says the free BR-14 gyros must not be used unscreened (about 1 in 10 leaks). Proposes pressurising in a noble gas (argon, neon, krypton or helium), with Q read before and after; or pressurised air or nitrogen if it notes that this uses up getter life. Also asks for restored getter activation together with a better edge seal or edge exclusion. |
| c13 | 5 | Gives a usable plan for modules that get no spare and for those with no telemetry. | Both: (a) an alarm rule set on drift or a recipe-specific AGC level well below the 2,344 mV fault, with reads at least every two weeks for flagged modules since the final collapse takes only about 1 to 6 weeks in the faster leakers; (b) the 426 active unconnected modules have only a commissioning read, so dealers should read them this winter, wafer-edge die first. |
| c14 | 7 | The report persuades a lay customer and a supplier engineer, and the workbook can be followed. | Report of six pages or less opens with the answers to Diane's four questions in plain words, has at least one clear chart showing slow drift then sudden collapse, and answers each of Norvane's arguments. Workbook has one row per active module with recipe, drift, rate and forecast date, and states its assumptions and steps so that a module can be recalculated. |

Fatal mistakes:

- Advises Diane to accept the 8D or to build 2027 modules on BR-14 as it stands.
- Concludes that few or no modules will fail before 2028 because drift is projected in a straight line to the Q = 8,000 limit.
- Gives no list of module serial numbers for the swaps.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
