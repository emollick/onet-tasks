# Model water pump failures and set replacement mileage

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8954

> **O\*NET task:** Process large amounts of data for statistical modeling and graphic analysis, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw maintenance and mileage files into a failure model, then set a pump replacement mileage, forecast next year's breakdowns and choose which tractors go first. |
|:---|:---|
| Employer (invented) | Harpeth Valley Freight Lines, Inc., Nashville, TN |
| To hand over | Modeling file (CSV), Excel workbook, PDF of charts, one-to-two-page Word memo, and R or Python code |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 56) |
| Left for a person after the AI | **71 minutes**, so 97.6% of a person's time is saved (three judges: 65 minutes, 71 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 1 hour 52 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#fleet-analytics**, Monday, March 9, 2026
>
> **Crystal Stallworth** 8:52 AM  
> Morning! Finally got the data pulls for the water pump thing, so it's all yours 🎉
>
> **Crystal Stallworth** 8:53 AM  
> Background, in case Tim never told you: we swap coolant pumps when they die, and too many die on the shoulder of I-24. I want to know if we should be changing them on a schedule during C services instead. If yes, at how many miles, and on which tractors? Same number for everybody or different by duty, whatever the data says.
>
> **Crystal Stallworth** 8:56 AM  
> Oh, and reman vs new. The shops have been fitting a lot of reman since 2022 and I have to tell them whether to keep going.
>
> **Timothy Hollis** 9:04 AM  
> For the budget she also needs pump road breakdowns for FY27 (April 2026 through March 2027), for the tractors we own today. One number if we carry on as we are, one if we do what you recommend. Ranges on both please, and the dollars.
>
> **Crystal Stallworth** 9:07 AM  
> Yes that! Also Logan says the three shops together can fit in about 25 extra pump jobs a month on top of normal work. So I'd want a list by unit number, who goes first, for the first year.
>
> **Crystal Stallworth** 9:08 AM  
> Bryan's cost sheet is in the folder, and Andrew's trade memo. Michelle's data guide explains the codes, she's very proud of it.
>
> **Timothy Hollis** 9:15 AM  
> What to send back:
> - the modeling file you build from the pulls (.csv), with a note on the columns
> - one Excel workbook (.xlsx) with model results, the mileage comparison, the FY27 forecast and the unit list
> - the charts in one PDF, good enough to go on the screen at Maintenance Council
> - a memo to Crystal, one to two pages (.docx)
> - your code, so we can rerun it next quarter. R or Python, either is fine
>
> **Crystal Stallworth** 9:17 AM  
> Council is Thursday the 19th and I'd like a few days with it first, so Monday the 16th? I'll read the memo, Andrew will go straight to the dollars, and Logan will only look at the pictures 😄
>
> **Crystal Stallworth** 9:18 AM  
> Thank you thank you. Coffee on me.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [duty\_assignments.csv](inputs/duty_assignments.csv) · CSV table, 109 KB
- [maintenance\_data\_guide\_MD-07.docx](inputs/maintenance_data_guide_MD-07.docx) · Word document, 38 KB
- [memo\_trade\_cycle\_2026.pdf](inputs/memo_trade_cycle_2026.pdf) · PDF, 3 KB
- [parts\_catalog.csv](inputs/parts_catalog.csv) · CSV table, 3 KB
- [pump\_event\_cost\_FY27.xlsx](inputs/pump_event_cost_FY27.xlsx) · Excel workbook, 7 KB
- [telematics\_odometer\_monthly.csv.gz](inputs/telematics_odometer_monthly.csv.gz) · GZ file, 604 KB
- [unit\_master\_20260306.xlsx](inputs/unit_master_20260306.xlsx) · Excel workbook, 163 KB
- [wo\_lines\_20200701\_20260306.csv.gz](inputs/wo_lines_20200701_20260306.csv.gz) · GZ file, 1.0 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/01\_build\_modeling\_file.py](output/code/01_build_modeling_file.py) · Python code, 4 KB
- [code/02\_fit\_model.py](output/code/02_fit_model.py) · Python code, 8 KB
- [code/03\_policy\_and\_forecast.py](output/code/03_policy_and_forecast.py) · Python code, 18 KB
- [code/04\_charts.py](output/code/04_charts.py) · Python code, 10 KB
- [code/05\_workbook.py](output/code/05_workbook.py) · Python code, 28 KB
- [code/config.py](output/code/config.py) · Python code, 1 KB
- [code/pumplib.py](output/code/pumplib.py) · Python code, 22 KB
- [code/README.txt](output/code/README.txt) · text, 2 KB
- [code/requirements.txt](output/code/requirements.txt) · text, 1 KB
- [code/run\_all.py](output/code/run_all.py) · Python code, 1 KB
- [coolant\_pump\_charts.pdf](output/coolant_pump_charts.pdf) · PDF, 72 KB
- [coolant\_pump\_workbook.xlsx](output/coolant_pump_workbook.xlsx) · Excel workbook, 86 KB
- [memo\_coolant\_pumps.docx](output/memo_coolant_pumps.docx) · Word document, 39 KB
- [pump\_modeling\_file.csv](output/pump_modeling_file.csv) · CSV table, 921 KB
- [pump\_modeling\_file\_columns.txt](output/pump_modeling_file_columns.txt) · text, 3 KB
- [pump\_study/code/common.py](output/pump_study/code/common.py) · Python code, 13 KB
- [pump\_study/code/config.py](output/pump_study/code/config.py) · Python code, 2 KB
- [pump\_study/code/README.md](output/pump_study/code/README.md) · text, 2 KB
- [pump\_study/code/requirements.txt](output/pump_study/code/requirements.txt) · text, 1 KB
- [pump\_study/code/run\_all.py](output/pump_study/code/run_all.py) · Python code, 1 KB
- [pump\_study/code/step1\_model\_file.py](output/pump_study/code/step1_model_file.py) · Python code, 1 KB
- [pump\_study/code/step2\_fit.py](output/pump_study/code/step2_fit.py) · Python code, 10 KB
- [pump\_study/code/step3\_interval.py](output/pump_study/code/step3_interval.py) · Python code, 9 KB
- [pump\_study/code/step4\_forecast.py](output/pump_study/code/step4_forecast.py) · Python code, 17 KB
- [pump\_study/code/step5\_charts.py](output/pump_study/code/step5_charts.py) · Python code, 14 KB
- [pump\_study/code/step6\_workbook.py](output/pump_study/code/step6_workbook.py) · Python code, 29 KB
- [pump\_study/pump\_analysis.xlsx](output/pump_study/pump_analysis.xlsx) · Excel workbook, 243 KB
- [pump\_study/pump\_charts.pdf](output/pump_study/pump_charts.pdf) · PDF, 87 KB
- [pump\_study/pump\_memo.docx](output/pump_study/pump_memo.docx) · Word document, 38 KB
- [pump\_study/pump\_modeling\_file.csv](output/pump_study/pump_modeling_file.csv) · CSV table, 1.2 MB
- [pump\_study/pump\_modeling\_file\_columns.docx](output/pump_study/pump_modeling_file_columns.docx) · Word document, 37 KB

coolant\_pump\_charts.pdf (the first 4 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="coolant_pump_charts.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="coolant_pump_charts.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="coolant_pump_charts.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="coolant_pump_charts.pdf, page 4" width="420"></a>

pump\_study/pump\_charts.pdf (the first 2 of 8 pages):

<a href="preview/5.webp"><img src="preview/5.webp" alt="pump_study/pump_charts.pdf, page 1" width="420"></a> <a href="preview/6.webp"><img src="preview/6.webp" alt="pump_study/pump_charts.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Crystal, Tim: the pump study is done, and everything to open is in `output/pump_study/`.
>
> **Answers**
> - **Schedule:** Yes, change pumps during C services. A planned change costs \$984, against \$5,168 for a road breakdown.
> - **Mileage:** Change at 300,000 pump miles on OTR, and 200,000 on REG and LOC. On cost alone, 200,000 is cheapest for all three. That needs about 32 jobs a month and Logan has 25, and OTR loses the least by waiting.
> - **Reman:** Stop fitting it. By 100,000 miles, 18% of reman pumps had failed, against 1% of new replacements. Leave the 217 reman pumps now in service until they fail.
>
> | FY27, tractors owned today (95% range) | As we are | With the plan |
> |---|---|---|
> | Pump road breakdowns | 167 (141 to 193) | 114 (93 to 136) |
> | Cost of those breakdowns | \$864,000 (\$729,000 to \$998,000) | \$590,000 (\$481,000 to \$703,000) |
> | All pump costs | \$1,039,000 (\$904,000 to \$1,180,000) | \$1,026,000 (\$915,000 to \$1,141,000) |
> | Cash part of all pump costs | \$736,000 (\$640,000 to \$837,000) | \$818,000 (\$739,000 to \$900,000) |
>
> **For Andrew:** year one takes about \$82,000 more cash, because we pay for 300 planned jobs up front. In the long run, total pump cost falls by about \$355,000 a year.
>
> **Before you use it**
> - The 167 may be a little high. Tested on the last two years, the method ran 10% to 15% over.
> - About 14 tractors have probably had a road pump change whose invoice hasn't posted yet. Check Accounts Payable before pulling a unit.
> - Units 5257 and 5280 show no campaign 23-118 pump change.
>
> **An earlier draft is in the same folder**
> - **What it says:** `output/` already held a finished draft of this job, including `memo_coolant_pumps.docx`. Its forecast is nearly the same (168 and 116), but it recommends 200,000 miles for every tractor. Please send out only one version.
> - **My mistake:** I overwrote four of the draft's files before I noticed it.
>     - Its modeling file is restored and matches the draft's saved data.
>     - `config.py`, `run_all.py` and `requirements.txt` are rebuilt, not the originals. They reproduce the draft's pump-life model, and its forecast to within one breakdown.
>
> **Question for you**
> - Can Logan find about 33 slots a month? If so, use 200,000 for everybody, which saves roughly another \$31,000 a year.
>
> Files are in `output/pump_study/`:
> - pump_memo.docx
> - pump_analysis.xlsx
> - pump_charts.pdf
> - pump_modeling_file.csv
> - pump_modeling_file_columns.docx
> - code/ (start with README.md)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The advice, forecast and budget figures are sound and clearly explained. But the shops' list leaves out six tractors with some of the most worn pumps, and a conflicting old draft sits beside the final version.
  - Fix the rounding fault that drops six high-risk tractors, rerun, and update the 300-tractor schedule, reserve list, charts and memo, including the count of due tractors on neither list. (50 minutes)
  - Take the older draft, with its conflicting 200,000-mile advice, out of the folder so only one memo, workbook and chart set goes round. (5 minutes)
  - Correct the workbook note claiming all dollar columns follow the cost inputs, and mark which figures stay fixed until the code is rerun. (10 minutes)
- **71 minutes** (counts). The advice, forecast and budget figures are sound and clearly explained. But the list of who goes first misses some of the likeliest breakdowns, and a conflicting older draft sits in the same folder.
  - Fix the rounding fault that drops six high-risk tractors, rerun, swap about ten places on the first-year list, and update the reserve list, charts, forecast and memo counts to match. (50 minutes)
  - Remove or clearly label the older draft files, which give different mileage advice under the same date, so only one version goes out. (5 minutes)
  - Correct the cost sheet note claiming all dollar columns update, naming the savings, long-run and what-if figures that only change when the code is rerun. (8 minutes)
  - Move the 43% and 30% labels on the pump-wear chart so they no longer cover the neighbouring curves on the council screen. (8 minutes)
- **1 hour 55 minutes**. The main advice, forecast and reman finding are sound and clearly explained. But the shops would work from a list that misses some of the most worn pumps, and a conflicting old draft sits in the same folder.
  - Fix the rounding fault that drops badly worn pumps, rerun the schedule, and carry the new 300-tractor list and any changed figures into the workbook, charts and memo. (60 minutes)
  - Take the older draft's files out of the top folder, so nobody follows its different advice of 200,000 miles for every tractor. (5 minutes)
  - Correct the rule for the 550,000-mile service, which loses money on over-the-road and regional tractors, in the settings, memo, workbook and first chart. (25 minutes)
  - Reword the workbook's costs note to say which dollar figures update when a cost is changed and which need the code rerun. (10 minutes)
  - Say in the memo why eleven of the 631 tractors due appear on neither the schedule nor the reserve list. (5 minutes)
  - Move the 43% and 30% labels on the pump-wear chart so they no longer cover the neighbouring curves. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. A rounding fault in the code leaves some of the worst pumps off the first-year list. Units 5071, 5157, 4947, 4910, 5086 and 5169 appear on neither the schedule nor the reserve list. Ten of the 300 places should go to other tractors. *(does not work)*
2. Two complete sets of files were handed over with the same date and addressee but different advice: 200,000 miles for every tractor, or 300,000 for over-the-road. The old draft sits on top, unmarked; only the message explains it. *(layout or craft)*
3. The memo says 631 tractors are due and offers 300 scheduled plus 320 in reserve. That is only 620. Eleven due tractors are on neither list, and the reader is not told. *(fact or figure)*
4. The workbook says changing a cost input updates its dollar columns. The unit-list savings, long-run yearly costs, reman costs and what-if table are typed-in numbers that stay the same, so anyone testing new costs would read stale figures. *(does not work)*

Slips that would do no harm:

1. The rule to change any pump with 300,000 miles at the 550,000-mile service loses money by the study's own cost model: about \$298 on over-the-road tractors and \$136 on regional. Over-the-road breaks even near 360,000. *(reasoning or advice)*
2. The chart title credits the schedule with cutting cost 35% to 40%, but part of that comes from stopping rebuilt pumps. The schedule alone saves about 32% to 39%. *(wording)*
3. The carry-on-as-we-are case assumes every road breakdown gets a new pump. About a quarter are towed in and repaired in the company's shops, mostly with rebuilt pumps, so the cost of carrying on is understated by 1% to 2%. *(reasoning or advice)*
4. On the pump-wear chart meant for the council screen, the 43% and 30% labels cover parts of the neighbouring curves, so they look attached to the wrong lines. *(layout or craft)*

The verdict: The pump-life analysis, costs, forecast and advice on rebuilt pumps are sound and clearly explained. But the first-year list misses several of the riskiest tractors through a coding fault, and an unmarked older draft with different advice sits beside the final files.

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
| What it does best | It turns messy repair records into clear mileage rules that fit shop capacity, with tested forecasts, honest cash figures and a month-by-month unit list. | It handles the data traps correctly and turns them into clear mileage rules, a reman verdict, a forecast with ranges and a schedule the shops can fit. | It cleans very messy repair records correctly, then gives a clear mileage rule that fits shop capacity, with forecasts tested against past years. |
| What holds it back | An unmarked older draft with different advice sits beside the final files, and a few high-priority tractors are missing from both unit lists. | An older draft with different mileage advice sits unmarked in the same folder, and a code fault drops several of the worst pumps from the list. | Some of the worst pumps are missing from both lists, and an unmarked older draft with different mileage advice sits in the same folder. |
| Why this grade | Every question gets a usable answer, and hidden data traps such as towed-in breakdowns and late invoices are handled. The missed units and leftover draft need tidying, but they do not change the decision or budget. | Every question gets a usable, well-supported answer, including hidden towed-in breakdowns and late invoices many analysts would miss. About ten wrong places in 300, some fixed workbook figures and a leftover draft need tidying but don't change the decisions. | Every question is answered with sound, tested numbers and honest warnings about first-year cash. About ten wrong places in 300 and a leftover draft need fixing, but most professionals would have mishandled more of the data. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says units 5257 and 5280 missed campaign 23-118 and should be done 'at their next C regardless'. The schedule does not do that. Both are only reserves, so a shop working from the list would not change them unless a slot opened.
  - Dropped: The memo openly says both units are only on the reserve list and tells the shop to do them anyway. The workbook also flags them.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief and all inputs, then rebuilt the main counts. 1,518 pump changes, 783 road failures (578 BD plus 205 towed in), 157 CM/WA, 44 ECM resets and 217 reman pumps in service all agree with the workbook.
- Recalculated the cost sheet: \$984 planned, \$1,778 stand-alone, \$1,719 in our shop, \$5,168 road. All correct.
- Refitted the life model from the delivered pump\_modeling\_file.csv and got the same coefficients as the workbook.
- Wrote a separate month-by-month fleet simulation. FY27 came to about 166 road breakdowns with no schedule and about 115 with the plan, which supports 167 and 114.
- Ran pump\_study/code end to end. It finished and reproduced every cell of pump\_analysis.xlsx.
- Ran the rebuilt draft code. The modeling file is identical and the forecast is 168.4 and 116.3 against the saved 168.4 and 116.0, so the message's claim about it holds.
- Checked the unit list: 300 unique units, 25 a month, VINs match, dash-reading notes correct, pump miles meet the rule within tolerance.
- Traced the savings calculation that picks the unit list. It has a bug for tractors sitting at a C-service mileage on April 1. Corrected it and re-ran the selection.
- Reconciled the memo's 631 due tractors with the workbook lists: 300 scheduled plus 320 reserve is 620, so 11 are missing.
- Looked at all 8 charts, both memo pages and the workbook page images. Chart numbers match the workbook. Labels cover part of the curves on chart 3.
- Compared the two sets of deliverables in the folder. They give different rules, forecasts and unit lists.

Inspector 2:

- Reran pump\_study/code end to end (about 6 minutes). It ran clean, and the modeling file is byte-identical. The life model, the 167 and 114 road breakdowns, the dollars, the back-tests and the 631 due / 300 scheduled counts all reproduce.
- Checked pump identification by part number: superseded, vendor and reman numbers, reversals and reposts, booster pumps and reseals excluded. 1,518 pump changes is right.
- Checked ECM resets: 44 resets match the 44 raw odometer drops. Repaired miles agree with disposal odometers and with C services falling at 50,000-mile multiples.
- Checked event costs against Bryan's sheet: \$984, \$1,778, \$1,719 and \$5,168 are right, and so are the cash versions.
- Checked the 130 road breakdowns in the 12 months to 11/05/2025: confirmed.
- Checked units 5257 and 5280: confirmed as the only campaign-group tractors still on the factory pump.
- Checked memo and message figures against the workbook (\$355,000, \$171,000, \$31,000, \$82,000, 22 and 32 jobs a month): they agree.
- Traced the savings calculation behind the unit list: found a fault that drops or under-ranks 14 tractors.
- Recomputed the value of changing a pump at the 500,000 and 550,000 C services from the study's own cost model: the 300,000-mile cut-off at 550,000 loses money on OTR and slightly on REG.
- Looked at all eight final charts and both memo pages: readable and consistent with the numbers.
- Ran the rebuilt draft code: it runs, and it reproduces the draft modeling file exactly.
- Compared the two unit lists in the folder: 224 of 300 units are in common, and 178 of those are in the same month.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DATA. 94,654 odometer readings, 60,632 work order lines, 2,805 tractors (1,431 active), 114 reused unit numbers (separate them by VIN and in-service date), 44 odometer resets after engine computer replacement (add back the earlier mileage). Pumps are identified by part number: new = 421310-WP, 421310-WPA, 421510-WP, V-WTRPMP13, V-WTRPMP15; reman = RX-42131, RX-42151. Seal kits, the booster pump and core charges are not pumps. 1,518 pump replacements on file: 1,361 failures, 82 campaign, 75 while apart.
   - The work **agrees**
2. MODEL, follow-up ended Nov 30, 2025, known-age pumps only: 2,778 pumps, 424 failures (355 new, 69 reman), 258 of them road breakdowns. Weibull, 95% intervals allowing for repeated pumps on a tractor: new pump shape 3.38 (3.14 to 3.64), scale 435,000 miles over-the-road (414,000 to 458,000); reman shape 1.01 (0.84 to 1.22), scale 724,000 (461,000 to 1,137,000). Failure rate against over-the-road: regional 1.32 (1.06 to 1.64), local 1.75 (1.34 to 2.29). Engine family makes no clear difference. Chance of failure by 100,000, 200,000 and 300,000 miles, over-the-road: new 1%, 7%, 25%; reman 13%, 24%, 34%.
   - The work **agrees**
3. SIGNS OF AN ERROR. All 2020 pumps treated as original but entered at their July 2020 mileage: shape 3.0, local ratio 1.29. Same, counted from zero miles: scale 469,000, local ratio 0.85 (local looks safer, which is wrong). All pumps treated as new in July 2020: shape 1.75, local ratio 3.05. One shape for new and reman: 2.5. Campaign and while-apart changes counted as failures: shape 2.6, local ratio 1.30. Current duty used throughout: local ratio 1.57, so check the method as well as the number. No cut for late vendor work orders changes the estimates by under 4%; the effect is on recent monthly counts and on which tractors appear to have old pumps.
   - The work **agrees**
4. COSTS from the cost sheet, downtime included: planned at a C service \$983.60; caught in our shop \$1,718.80; road \$5,167.90. Average unplanned failure: over-the-road about \$4,030, regional \$3,860, local \$3,200.
   - The work **agrees**
5. REPLACEMENT MILEAGE, expected pump cost per tractor over 600,000 miles, no change in the last 100,000 miles. Order is none / 150,000 / 200,000 / 250,000 / 300,000. Over-the-road: \$4,451 / 3,315 / 2,710 / 2,912 / 2,891. Regional: \$4,693 / 3,407 / 2,898 / 3,137 / 3,308. Local: \$4,298 / 3,430 / 2,951 / 3,163 / 3,377. 200,000 is best for every duty, and stays best in at least 199 of 200 redraws of the estimates. It saves about \$1,350 to \$1,800 per tractor over its life. The margin over 250,000 is about 7%, so a worker who picks 250,000 after a proper 600,000-mile comparison and says the two are close should get 8 of the 10 points for c6. Assuming trucks are kept forever gives 242,000, 227,000 and 226,000. Under the old 500,000-mile trade point the answer would be 250,000.
   - The work **agrees**
6. REMAN. A pump fitted with 200,000 miles left costs about \$700 in expected failures net of the \$274 saving for reman, against about \$280 for new (over-the-road). With 300,000 left the figures are about \$1,170 and \$1,000. Changing a working reman pump early does not repay its cost, so reman pumps already fitted are run until they fail.
   - The work **agrees**
7. FY27 FORECAST for the 1,431 active tractors (1,214 with new-type pumps, 217 reman; 22 have a pump of unknown age, so any stated assumption is fine). No change: 297 failures (262 to 338), 176 on the road (149 to 204), about \$1.12 million in all. With 25 planned changes a month: 205 failures (174 to 236), 119 on the road (96 to 140), 300 planned jobs costing \$295,000, about \$1.06 million in all. Without the capacity limit about 700 jobs would be done, leaving about 72 road breakdowns at about \$1.16 million. Road breakdowns by fiscal year, FY21 (nine months) to FY26 (incomplete): 116, 132, 148, 147, 125, 111.
   - The work **agrees**
8. FIRST-YEAR LIST. Reference ranking is expected failure cost to 600,000 miles if left alone, less \$984, less the same cost with a new pump now. The top 300 are all new-type pumps, with about 228,000 to 512,000 pump miles (half above 330,000), and save about \$1,500 to \$2,450 each. Examples near the top: units 5049, 5212, 3866, 4898, 5027 (regional, about 427,000 to 430,000 miles on the original pump). Examples past 200,000 pump miles that should rank low or be left out because trade is near: 5093, 4894, 5017, 5084. A list ranked by pump miles alone shares about 253 of the same 300 units, so look at the ranking basis rather than exact order. Ranking by chance of failure in the next 12 months, with near-trade units removed, is an acceptable alternative.
   - The work **differs, and the work is wrong**: Sound ranking basis and near-trade units left out, but a rounding fault drops high-risk units such as 5071 and 5157.

</details>

<details>
<summary>Complications built into the files</summary>

- Unknown starting pumps. The data guide (section 1) says work orders before July 1, 2020 are lost; the unit master shows 1,457 tractors were in service by then. Their first pumps have unknown age. A professional leaves those pumps out of the life model but uses every pump fitted later.
- Duty changes over time. Tractors move from over-the-road to regional to local as they age. The unit master shows only today's duty; duty\_assignments.csv has the dates. A professional splits each pump's miles at each change.
- Two failure patterns. New pumps wear out and reman pumps fail at a steady rate. Reman average life looks longer (about 720,000 against 390,000 miles) yet reman is worse for the first 350,000 miles or so. This takes separate curves, and the knowledge that scheduled replacement helps only parts that wear out.
- Trade point moved from 500,000 to 600,000 miles (memo FIN-2025-41). It changes the best replacement mileage from 250,000 to 200,000, and it makes the fleet older, so past breakdown counts understate next year. The usual textbook formula ignores the trade point.
- Backlog against capacity. The chat gives 25 jobs a month. The correct trigger puts about 525 tractors past due on day one. The worker has to ration places by expected savings, leaving out reman pumps and tractors near trade.
- Work order meaning. Tow-ins are split over two work orders that are not cross-referenced, good pumps are replaced in campaigns and while-apart jobs, and vendor work orders post weeks late. Each one distorts the failure counts if missed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Pump history counts in the modeling file or workbook match the source files. | One record per pump (or per pump split by duty), with start and end pump miles. For pumps whose installation is known: about 2,750 to 2,870 pumps and 410 to 475 failures. With follow-up ended Nov 30, 2025 the exact counts are 2,778 pumps and 424 failures (355 new, 69 reman). Ended Feb 28 or Mar 6, 2026: 2,866 and 469 (395 new, 74 reman). Accept within 3% for the cut-off used. If records for pumps of unknown age are kept but flagged, use the flagged-out counts. |
| c2 | 11 | Pumps already on tractors at July 1, 2020 are not treated as original pumps of known age. | States that for tractors in service before July 1, 2020 (1,457 of 2,805) earlier pump changes are lost, so the age of the pump then fitted is unknown. Leaves those first pumps out of the life model, while keeping pumps later fitted to the same tractors. Also acceptable: keeps only tractors with low opening mileage (about 100,000 or less), entering them at that mileage; or a model that explicitly handles the unknown age. |
| c3 | 7 | Failure rates by duty use the duty at the time, taken from duty\_assignments.csv. | Pump miles are split where a tractor changed duty. At equal pump mileage, the local failure rate is about 1.75 times the over-the-road rate (accept 1.5 to 2.2) and regional about 1.3 times (accept 1.1 to 1.6). |
| c4 | 8 | Failures and road breakdowns are classified correctly from the work orders. | Campaign (CM) and while-apart (WA) changes end a pump's record without counting as failures. Pumps found bad at a PM (PF) do count. Shop repairs that follow a vendor tow or diagnosis by a few days are counted as road breakdowns. Road share of failures is then about 58% overall (accept 55% to 63%), or about 67% over-the-road, 62% regional and 43% local. |
| c5 | 10 | New and reman pumps get separate failure patterns, not one constant ratio between them. | Finds that new pumps wear out (Weibull shape about 3.4, accept 3.0 to 3.8) while reman pumps fail at a roughly constant rate (shape about 1.0, accept 0.8 to 1.25). Says one reman-to-new ratio does not describe the difference. A non-Weibull method earns full points if it shows the same two patterns in numbers or a chart. |
| c6 | 10 | The replacement mileage is chosen over a 600,000-mile truck life and C-service timing. | Compares cost per tractor over 600,000 miles, with changes only at 50,000-mile C services. Recommends new pumps be changed at about 200,000 pump miles in all duty types. Reference cost per over-the-road tractor: no program about \$4,450; 200,000 about \$2,700; 250,000 about \$2,900; 300,000 about \$2,900. Accept costs within 15%. Two programs split at 200,000 and 400,000 truck miles are the same answer. |
| c7 | 7 | Reman advice rests on failure risk over the miles a tractor has left, not average life. | Advises fitting new pumps rather than reman as the general rule, and setting no mileage trigger for reman pumps already fitted, since they do not wear out with age. Supports it with figures: about 24% of reman fail by 200,000 miles against about 7% of new (over-the-road), so the \$274 saving is lost. May allow that the gap narrows when 300,000 or more miles remain. |
| c8 | 10 | FY27 road breakdown forecast with no change is right, and reflects an aging fleet. | Central forecast of 150 to 205 road breakdowns (reference 176; about 297 pump failures of all kinds, and about \$1.1 million for all of them or \$0.9 million for road only). Built from each tractor's pump type, pump miles, duty and monthly mileage. Says this is above recent years (111 to 148 a year on file) because trades at 500,000 miles have stopped. |
| c9 | 9 | The first-year list respects 25 jobs a month and ranks tractors by savings. | Shows demand exceeds capacity: about 525 tractors already have new-type pumps past 200,000 miles on April 1, 2026 and about 320 more cross it during the year, against 300 slots (accept within 15%). Lists at most about 300 by unit number, ranked by expected cost avoided or by risk over remaining miles and duty. No reman pumps, and no tractors where too few miles remain before trade to repay the \$984 job. |
| c10 | 5 | FY27 result with the program is stated honestly: fewer breakdowns, little first-year saving. | Forecasts about 95 to 140 road breakdowns with 300 planned changes (reference 119). Counts the planned jobs (about \$295,000) and says total first-year spending is close to unchanged, about \$1.06 million against \$1.12 million, with the main payback later. |
| c11 | 4 | Late-posting vendor work orders are recognized and dealt with. | Notes that vendor work orders post about 45 days after the event (90% within about 76 days, longest about 120), so road failures from December 2025 to early March 2026 are incomplete. Ends model follow-up around October to December 2025, or adjusts the recent counts. |
| c12 | 4 | Stated ranges cover both chance and uncertainty in the model. | The road forecast has a range of roughly plus or minus 22 to 40 (reference 149 to 204), built from both year-to-year chance and uncertain estimates, and the method is stated. Model intervals allow for several pumps on one tractor, or the work explains why that does not matter. |
| c13 | 5 | Charts show the pattern clearly and let a viewer check the model against the data. | Includes new against reman failure by pump miles, with the observed curve and fitted curve together and the number of pumps still under observation or a confidence band; and cost against replacement mileage. Axes are in miles and dollars with units, labels are readable on a projector, and titles state the finding. |
| c14 | 2 | The memo gives Crystal her decisions at the start, in plain words. | The replacement mileage, the new or reman answer and both FY27 figures appear in the first half page, and statistical terms are explained or left out. Memo figures match the workbook. |

Fatal mistakes:

- Recommends against any scheduled replacement of new pumps, or recommends running them past 350,000 pump miles.
- Joins files on unit number without separating the 114 reused numbers, or leaves odometer resets in, so that many pumps have negative or impossible mileages.
- Recommends reman as the standard pump because its estimated average life is longer.
- No per-pump modeling file, or results that cannot be traced to the files supplied.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
