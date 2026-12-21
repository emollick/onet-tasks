# Retest and rebuild the gas demand model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21837

> **O\*NET task:** Test, validate, and reformulate models to ensure accurate prediction of outcomes of interest.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a gas utility's failing day-ahead demand model on three winters, then build, validate and document a replacement that drops into the nightly job. |
|:---|:---|
| Employer (invented) | Town Creek Gas Company, Tupelo, MS |
| To hand over | Python script and parameter file, Word model record, and Excel daily test results |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#gas-supply-models** · Tuesday, May 12, 2026
>
> **Debra Chapman** 8:37 AM  
> Season's closed and April is posted. Time to retest the day-ahead sendout model. v2 ran short all winter and I want a replacement ready to load.
>
> **Hassan Russell** 8:41 AM  
> Jan 19 it said 15,720 and we burned 20,754. My guys were hand-adding every cold morning, and by February on the mild ones too.
>
> **Debra Chapman** 8:44 AM  
> Here's what I need:
> 1. Score v2 on each of the last three winters, same rules, so we can see when it went off. Is it just stale, or is the form wrong? I need to know before I sign.
> 2. Build v3, test it under section 4 of the model record, then refit for release.
>
> **Debra Chapman** 8:46 AM  
> Hand over:  
> • `sendout_model.py` and `model_params.json`, v3, ready to drop in  
> • the v3 model record in Word, same form as Cheyenne's v2 record. Put the v2 scores and your reason for the change in there too. Leave the sign-off dates blank for Hassan and me
> • Attachment A in Excel, v3 daily results for the test winter
>
> **Hassan Russell** 8:49 AM  
> Please don't touch the command line or the columns. The nightly job is picky. Last night's input file is in the folder, so run v3 on it before you send it over. It has to run clean through next March.
>
> **Debra Chapman** 8:51 AM  
> Meter counts and Hassan's ops log are in there as well. If v3 misses one of the new limits, write it up as an exception and tell us why.
>
> Noon Friday please. I'm signing that afternoon.
>
> *Files: sendout_daily.csv, weather_daily.csv, firm_meters.xlsx, ops_log.xlsx, model_record_v2.docx, sendout_model.py, model_params.json, nightly_input.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [firm\_meters.xlsx](inputs/firm_meters.xlsx) · Excel workbook, 8 KB
- [model\_params.json](inputs/model_params.json) · JSON data, 1 KB
- [model\_record\_v2.docx](inputs/model_record_v2.docx) · Word document, 41 KB
- [nightly\_input.csv](inputs/nightly_input.csv) · CSV table, 1 KB
- [ops\_log.xlsx](inputs/ops_log.xlsx) · Excel workbook, 8 KB
- [sendout\_daily.csv](inputs/sendout_daily.csv) · CSV table, 56 KB
- [sendout\_model.py](inputs/sendout_model.py) · Python code, 2 KB
- [weather\_daily.csv](inputs/weather_daily.csv) · CSV table, 67 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [attachment\_A\_v3.xlsx](output/attachment_A_v3.xlsx) · Excel workbook, 26 KB
- [model\_params.json](output/model_params.json) · JSON data, 4 KB
- [model\_record\_v3.docx](output/model_record_v3.docx) · Word document, 102 KB
- [nightly\_forecast.csv](output/nightly_forecast.csv) · CSV table, 1 KB
- [sendout\_model.py](output/sendout_model.py) · Python code, 4 KB

model\_record\_v3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="model_record_v3.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="model_record_v3.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra, Hassan: v3 is ready to load. It meets all five limits on the 2025–26 test winter, so no exception is needed.
>
> **Is v2 stale, or is the form wrong?** Both.
> - **Wrong form:** v2 adds the same Dth for every degree, but customers use more per degree as it gets colder. It was already 6.4% short on cold days in 2020–21, a winter it was fitted on.
> - **Stale:** it has no place for the 878 Brewer-Palmetto meters (June 2024) or the Coonewah cook plant (February 2025). The plant runs in all weather, which is why the mild days went short too.
> - **A refit alone would not have fixed it:** v2's form, refitted through October 2025, still ran 14.6% short on cold days last winter.
>
> | | v2 2023–24 | v2 2024–25 | v2 2025–26 | **v3 2025–26** | Limit |
> |---|---|---|---|---|---|
> | L1 absolute error, all days | 7.1% | 9.1% | 15.5% | **4.2%** | 5.5% |
> | L2 bias, all days | −0.8% | −7.6% | −15.3% | **−0.9%** | ±3.0% |
> | L3 absolute error, cold days | 9.8% | 11.8% | 16.7% | **3.3%** | 5.0% |
> | L4 bias, cold days | −9.8% | −11.8% | −16.7% | **−0.7%** | ±3.0% |
> | L5 days outside the band | 20.3% | 33.1% | 71.2% | **7.5%** | 15% |
>
> These leave out estimated and outage days, per section 4. With the five ice-storm days back in, v3's L3 is 5.6%; the record shows both sets.
>
> **Before you sign, Debra**
> - **The design day rises from 20,021 to 27,831 Dth.** Treat it as roughly 26,400 to 28,000, because 10 °F is colder than any day in the data. If peak supply was sized on v2's number, look at that before winter.
> - The preparer's name, the sign-off dates and the v3 change-log date are blank. `released` in the params file is also empty; the script doesn't read it.
>
> **For Hassan**
> - **Stop the hand-adds when v3 loads.** Last winter's cold days split 14 short and 14 long, so adding on top would over-nominate. For Jan 19, v3 gives 20,943 against 20,754 burned.
> - **Still cut by hand in a widespread power outage.** v3 ran 2,300 to 5,100 Dth over on January 24–27.
> - The command line and columns are unchanged. Last night's file ran clean: 2,900, 4,069, 4,036, 2,175 and 1,881 Dth for May 13–17.
> - I also simulated every nightly run through March 31, 2027, and all of them ran clean. That was on Python 3.13, so do one trial run on your 3.9 machine.
>
> **Upkeep:** the params file holds budget meter counts through April 2027 and the plant's shutdown dates through January 1, 2027. Gas Supply should put in actual counts as Billing posts them, and any new shutdown dates. An unlisted weekday shutdown would put the forecast about 980 Dth high.
>
> Files are in output/:
> - sendout_model.py
> - model_params.json
> - model_record_v3.docx
> - attachment_A_v3.xlsx
> - nightly_forecast.csv (v3's output from last night's file)

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new forecast runs cleanly on last night's file and meets all five limits. I recalculated its main figures and they matched. The record clearly answers whether the old model was stale or wrongly built, so it can be signed.
- **Nothing** (counts). I reran the program and refitted the model; the main figures match. It meets all five limits, keeps the fixed file formats, and the record clearly answers why the old model failed. Only names and dates at signing remain.
- **Nothing**. The new forecast runs cleanly on last night's file, its figures can be reproduced from the data, and it meets all five limits. The record clearly explains why the old model failed and is ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The new forecast model runs cleanly on the existing nightly job and meets all five accuracy limits. Its scores, daily results and explanation of why the old model failed all reproduce from the source files. No mistakes found; the extreme-cold figure is properly flagged as uncertain.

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
| What it does best | It shows with tested evidence that v2 was both the wrong shape and stale, and delivers a working replacement that meets all five limits. | It proves v2 was both wrong in form and stale, and delivers a tested replacement whose numbers reproduce exactly from the source data. | It proves with numbers that v2 was both wrong in form and stale, and delivers a working v3 that meets all five limits. |
| What holds it back | The stale-or-wrong-form answer Debra needs before signing sits on page five, with no short cover summary pointing to it. | The stale-or-wrong-form answer Debra needs before signing sits late, in section 7, with no short summary up front. | The record is dense, and the answer Debra needs before signing sits in section 7 with no short summary up front. |
| Why this grade | The script ran cleanly and reproduced its forecast, and my rescoring matched the reported error. It follows the test rules, handles the new plant, customer growth and outages, and warns staff to stop adding gas by hand. | I refitted the model and got the same coefficients and scores. It meets all five limits, follows the test rules, runs cleanly on the nightly file, and clearly explains why the old model failed and what operators should change. | The script ran cleanly on last night's file and the scores I recomputed matched. It follows the test rules, handles plant shutdowns and customer growth, explains v2's failure clearly, and tells Gas Control to stop hand-adding. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I refitted the model, rescored all the winters and ran last night's file; the figures matched. It meets every limit, answers the stale-or-wrong question and warns about the higher peak-day figure. Only names and dates remain blank.
- **Nothing** (counts). The new model runs on last night's file, and its figures were reproduced from the raw data. It meets all five limits, the record answers the stale-or-wrong-form question, and the blanks left are for the signers.
- **Nothing**. Rebuilding the model from the raw data gave the same coefficients, test scores and design day. The script reproduces last night's forecast and runs cleanly past March. The record answers the stale-or-wrong-form question; only sign-off blanks remain.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new forecast model is ready to use: it runs cleanly through March 2027, its scores recompute from the data, and it meets all five limits. The record explains clearly why the old model failed, and no real mistakes were found.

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
| What it does best | It settles stale versus wrong form with a clear breakdown of causes, and delivers a tested replacement that meets every limit. | It proves why the old model failed, splitting the shortfall among cold-day curve, added meters and the new plant, with figures that reproduce. | It splits v2's shortfall into wrong form, meter growth and the new plant, and proves a refit alone would not have fixed it. |
| What holds it back | The record is dense, and the preparer's name and the empty release date are left for others to fill in. | The record is dense, and the live 2026–27 forecasts rest on budget meter counts and shutdown dates that someone must keep updated. | The record is dense, with the v2 verdict late in section 7, and the preparer name and release date are left for others to fill. |
| Why this grade | My rerun reproduced the scores, design-day figure and nightly output. It follows the company's test rules, answers the manager's question directly, and warns about outages, plant shutdowns and peak supply that many professionals would miss. | The new model runs unchanged in the nightly job and meets every limit under the company's own test rules. My refit matched its coefficients. It also warns about the higher design day and stopping hand-adds. | The new model runs as delivered, its v2 scores check out, and it meets every limit under the company's own test rules. It answers the manager's question plainly and warns about the higher design day and hand-adding. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Inputs: 2,007 gas days, none missing, 12 E days, 7 outage days; city gate less transport equals firm sendout on every day. Matches the record.
- v2 rescored independently for 2023-24, 2024-25 and 2025-26, with and without excluded days: all L1-L5 match. 2023-24 also matches the v2 record's own check.
- v3 refitted by OLS on the test window (1,812 days) and the release window (1,988 days): all 8 coefficients match the record and params file in both sets.
- Test winter scored independently: L1 4.2%, L2 -0.9%, L3 3.3%, L4 -0.7% match. L5 differs by one borderline day with a 500 Dth error (coefficient rounding), well inside the 15% limit.
- Attachment A: 151 rows; inputs, actuals, exclusions and forecasts match within 1 Dth. Error, flag, score and monthly formulas are correct.
- Held-out-winter table: v2 form, +meters, +plant, +HDD squared, +holidays and cubic rows reproduced. Worst single winters (L1 4.7%, L3 3.6%, L5 12.3%) confirmed.
- Alternatives tried (other HDD bases, seasonal terms, curved prior-day, Friday, change points): none beat v3's L1 by more than 0.1 point, as claimed.
- Design day: 27,831 from release coefficients and 27,824 from test coefficients confirmed. Cubic and segmented alternatives gave about 26,400 to 27,000, inside the stated range.
- v2 error breakdown (plant, meters, straight-line form, unexplained) and the refit comparison table reproduced for all days and cold days.
- Script run with the standard command on the nightly input: output identical to nightly\_forecast.csv; columns and command line unchanged from v2.
- Simulated 324 nightly runs from 12 May 2026 to 31 March 2027: no errors, no stderr messages, five rows each time.
- Params file: all monthly meter counts match Billing's workbook; plant start, ramp and shutdown dates match the ops log; holiday dates checked.
- Record compared with the v2 form: all sections present, section 4 rules and limits unchanged, sign-off dates blank as asked. Page images and chart are readable and the bars match computed monthly errors.

Inspector 2:

- Refitted v3 by least squares on fcst\_ weather, leaving out E and outage days: 1,812 and 1,988 days. All 8 test and 8 release coefficients match the record and the params file.
- Rescored v3 on Nov 2025 to Mar 2026. L1 to L5 come out at 4.2%, -0.9%, 3.3%, -0.7% and 7.5%; with outage days in, 5.0%, 0.3%, 5.6%, 2.1% and 9.9%. All match.
- Rescored v2 on 2023-24, 2024-25 and 2025-26 with and without E and outage days. All match, and 2023-24 agrees with the April 2024 check.
- Reran the held-out-winter comparison (747 days, 92 cold). The v2 refit, meters, plant, curve, holidays and cubic rows match, and v3 meets all five limits in every held-out winter. The weekend x HDD row matches on L5 (9.5%) only if the term uses the day-off flag; with Sat/Sun only it is 9.2%. No conclusion changes.
- Reran the v2-form refit steps on the test winter (refit, meters, plant, v3). All match.
- Recomputed the table of causes for v2's 2025-26 shortfall: -8.0, -6.2, -0.3 and -0.9 for all days; -4.3, -6.5, -5.1 and -0.7 for cold days. Matches.
- Design day: 27,831 from release coefficients, 27,824 from test, 20,021 from v2. Alternative curve shapes give about 26,400 to 28,000, and straight-line forms 23,000 to 23,600. Matches.
- Checked firm meters, plant start, ramp and shutdown dates, outage dates, E days and holidays against the inputs. All correct.
- Ran v3 on the 12 May input file: no messages, and output identical to nightly\_forecast.csv. The v2 comparison row also matches.
- Simulated 324 nightly runs from 12 May 2026 to 31 March 2027: all exit clean with complete output. Command line and columns are unchanged from v2. Not run on Python 3.9.
- Attachment A: all 151 rows match the source data and the refitted forecasts to within 1 Dth. The summary sheet values match my recalculation.
- Viewed all six record pages and three of the five workbook pages. Nothing overlaps or is cut off, and the chart bars agree with recomputed monthly errors.
- Cold-day advice: 14 short and 14 long is correct, and bias is also near zero on days forecast at 35 F or below, so the advice to stop hand-adds holds.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. v2 by winter, scored on fcst\_ weather with E and Outage days out (L1 absolute error / L2 bias / L3 cold absolute error / L4 cold bias / L5 days outside band): 2023-24 = 7.1% / -0.8% / 9.8% / -9.8% / 30 of 148 (20.3%); 2024-25 = 9.1% / -7.6% / 11.8% / -11.8% / 50 of 151 (33.1%); 2025-26 = 15.5% / -15.3% / 16.7% / -16.7% / 104 of 146 (71.2%). From running the supplied v2 script on weather\_daily.csv. It slipped on cold days in 2023-24 and overall from 2024-25.
   - The work **agrees**
2. With excluded days in, v2 for 2025-26 (151 days, 33 cold) is 15.1% / -14.6% / 15.4% / -14.7% / 106 days. The test winter's excluded days are the five ice-storm days, 24-28 January 2026; it has 146 scored days, 28 of them cold.
   - The work **agrees**
3. v2 is both stale and the wrong form. Refitting the same terms through 31 Oct 2025 still gives about 13.4% / -13.0% / 14.9% / -14.9% on the test winter. Adding meter count and the Coonewah plant to the same straight-line HDD65 shape fixes overall bias (about -1%) but leaves L1 near 6.2%, cold absolute error near 6.6% and cold bias near -6%, so L1, L3, L4 and L5 (about 21%) still miss. Response per degree is steeper in the cold and starts below 65 F.
   - The work **agrees**
4. Level shift has two causes in the files: firm meters rose from 29,730 (Oct 2022) to 31,727 (Jan 2026), including 878 from the June 2024 system purchase, and Coonewah Foods began firm service 3 Feb 2025, adding roughly 900 Dth on weekdays and 300-350 at weekends, independent of weather, with logged shutdowns.
   - The work **agrees**
5. A sound v3 (per-meter load, more than one HDD base or a cold-day slope, prior-day HDD, wind times HDD, weekend and holiday, plant step with shutdowns), fitted through 31 Oct 2025, meets all five new limits on the test winter. Reference: 4.1% / -1.5% / 3.1% / -1.5% / 9 of 146 days (6.2%); other reasonable forms gave L1 4.1-4.6%, L2 -1.0 to -2.7%, L3 3.0-3.5%, L4 -0.7 to -2.8%, L5 6-14%. With storm days in, the reference is 4.8% / -0.4% / 5.2% / +1.2% / 13 of 151.
   - The work **agrees**
6. Design day from release coefficients (refit through 30 Apr 2026, Tuesday in January 2027, 32,039 budget meters, 10 F, prior day 16 F, wind 12 mph): about 26,200 Dth, with reasonable forms giving 25,200-26,800; v2 gives 20,021 Dth. 10 F is colder than any day in the data, so it is an extrapolation.
   - The work **differs, and the work is right**: 27,831 recomputes exactly from the released squared-HDD form; its stated 26,400–28,000 range covers the reference's upper end.
7. v3 must run on the unchanged command line with plain Python 3.9, take only the four nightly input columns, and return gas\_day, forecast\_dth, model\_version. Meter counts through March 2027 (budget rows) and plant shutdown dates belong in model\_params.json. Reference output for 13-17 May 2026 is about 2,890, 4,070, 3,910, 2,170 and 1,890 Dth, against v2's 1,718, 2,851, 2,796, 1,608 and 1,360.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
