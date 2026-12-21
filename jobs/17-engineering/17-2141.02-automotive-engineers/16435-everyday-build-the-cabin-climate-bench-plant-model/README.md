# Build the cabin climate bench plant model

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16435

> **O\*NET task:** Build models for algorithm or control feature verification testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a Python simulation of a truck cab, rooftop cooler and battery, match it to measured logs, and run a climate controller's seven bench cases against it. |
|:---|:---|
| Employer (invented) | Dutch Kills Mobile Power LLC, Long Island City, New York, NY |
| To hand over | Python plant model, PDF correlation record and bench results CSV |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **15 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Nichols <heather@dutchkillsmobile.com>  
> **To:** David Long <david@dutchkillsmobile.com>  
> **Cc:** Omar Graham, Raul Tesfaye  
> **Date:** Thursday, March 12, 2026, 8:47 AM  
> **Subject:** plant model for the CabinHold bench
>
> Hi David,
>
> Happy almost-spring! Omar has the desk bench ready for the CabinHold controller (firmware 0.9.2), but there's nothing on the other end of it yet. Could you build the plant model? Cab, rooftop unit, battery pack, so the controller thinks it's sitting in T-11 on a hot day in the back lot.
>
> Omar's spec is MS-014, attached. It has the signal names his script expects and how close we need to be to the measured data. Raul's truck log from August and his notes are in there too, plus his pack bench log and the Norrvik sheet for the CT-9. Oh, and the controller, the bench script and the seven bench cases, so you can run the whole thing yourself.
>
> What I need back:
>
> - plant_model.py, which should drop straight into Omar's folder and run
> - the correlation record as a PDF, like section 6 of the spec describes
> - bench_summary.csv from one full run of all seven cases with your model in the loop
>
> Please leave the controller, the cases and the limits as they are. If a case fails, that's fine, that's what the bench is for. Just tell me in your reply which one and what you see the controller doing, so Omar can get going on it. A few lines is plenty.
>
> Tiffany is showing the utility fleet people our bench results on Thursday the 19th, so Tuesday end of day would be lovely. And there are bagels in the kitchen, I over-ordered again.
>
> Thanks!  
> Heather
>
> Attached: MS-014_plant_model_spec_revB.docx, Norrvik_CT-9_performance_data.pdf, pack_bench_log.csv, truck_log_aug2025.csv, truck_test_notes_raul.txt, ech_controller.py, run_bench.py, test_cases.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-014\_plant\_model\_spec\_revB.docx](inputs/MS-014_plant_model_spec_revB.docx) · Word document, 39 KB
- [Norrvik\_CT-9\_performance\_data.pdf](inputs/Norrvik_CT-9_performance_data.pdf) · PDF, 4 KB
- [ech\_controller.py](inputs/ech_controller.py) · Python code, 4 KB
- [pack\_bench\_log.csv](inputs/pack_bench_log.csv) · CSV table, 165 KB
- [run\_bench.py](inputs/run_bench.py) · Python code, 5 KB
- [test\_cases.csv](inputs/test_cases.csv) · CSV table, 1 KB
- [truck\_log\_aug2025.csv](inputs/truck_log_aug2025.csv) · CSV table, 239 KB
- [truck\_test\_notes\_raul.txt](inputs/truck_test_notes_raul.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bench\_summary.csv](output/bench_summary.csv) · CSV table, 1 KB
- [correlation\_record.pdf](output/correlation_record.pdf) · PDF, 860 KB
- [plant\_model.py](output/plant_model.py) · Python code, 12 KB

correlation\_record.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="correlation_record.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="correlation_record.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Heather,
>
> The plant model is done and meets every limit in section 6. On the bench, six of the seven cases pass and **TC-04 fails**. I ran the controller, cases and limits exactly as you sent them.
>
> **For Omar, TC-04 (low pack run into low-voltage disconnect, LVD):** `restarts_after_lvd` is 5, and the limit is 0.
> - **First trip:** it is correct, at 62.8 min. The terminals had been under 12.25 V for 30 s, with the pack at 9 % SOC and drawing 60 A.
> - **What goes wrong:** with the compressor off, the voltage jumps straight to 12.49 V and settles near 12.56 V. That is above the 12.50 V recovery level, so after 60 s the controller leaves LVD, although the pack is still nearly empty.
> - **Result:** once the 180 s off time is up, it restarts and trips again about a minute later. It does this five times, roughly every 4 minutes, which is faster than the CT-9's limit of 10 starts an hour. It only stops when the pack is too low to climb back above 12.50 V.
> - **What I tried, in a scratch copy:** a longer recovery time doesn't cure it, even at 30 minutes. A recovery level of 12.65 V stops the restarts in this case, but a different load could move that number. Holding LVD until the pack sees a charge looks safer.
>
> **For Tiffany, before Thursday:** TC-07 (blocked condenser) passes, but it only checks current and LVD trips. The cab is still at 36 °C after two hours because the current limit holds the compressor near 3,800 rpm. I wouldn't present it as "keeps the cab cool".
>
> **How close the model is (RMS error):**
>
> | Signal | Error | Limit |
> |---|---|---|
> | Cabin air, run A (fitted) | 0.12 °C | 1.0 °C |
> | Cabin air, run B (check only) | 0.26 °C | 1.0 °C |
> | Controller voltage, both runs | 4 mV | 50 mV |
> | Pack bench log, SOC 10 % and up / below 10 % | 1.4 / 2.3 mV | 30 / 80 mV |
>
> - **Less certain areas:** TC-07 is hotter than anything in Raul's log, so the cab is extrapolated there. Below about 39 % SOC, the pack model rests on the bench log alone.
> - **Left out of the scoring:** the nine minutes in run A when the TC2 lead was out.
> - **For you to fill in:** the prepared, checked and date boxes on the record are blank.
>
> Files are in output/:
> - plant_model.py
> - correlation_record.pdf
> - bench_summary.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The model runs as delivered, reproduces the submitted results exactly and reports errors well inside every limit. Only the requested short explanation of the failed test is missing, and Omar needs it to start fixing the controller.
  - Write the few lines requested: the low-battery case (TC-04) fails because voltage recovers after shutdown, so the controller restarts the compressor and trips again, five times. (12 minutes)
- **15 minutes** (counts). The model runs in the bench as supplied, reproduces the submitted results and meets every accuracy limit. Only the requested short explanation of the failed test is missing; the other faults change nothing anyone would do.
  - Write the few lines requested: the low-battery test (TC-04) fails because battery voltage recovers after shutdown, so the controller restarts the compressor and trips again, five times. (15 minutes)
- **15 minutes**. The model runs on the bench, reproduces the submitted results exactly and reports meeting every accuracy limit. But the requested explanation of the failed test, which Omar needs to start fixing the controller, is missing.
  - Write the requested few lines saying the low-battery test (TC-04) fails, because battery voltage recovers after shutdown and the controller restarts the compressor five times, tripping again each time. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The request asked which test fails and what the controller does. Nothing handed in explains it: in TC-04 the battery voltage rebounds after a low-voltage shutdown, so the controller restarts the compressor and trips again, five times. Only a FAIL row hints at this. *(missing)*

Slips that would do no harm:

1. Below 10.5 volts the model overstates the cooling unit's electrical power by up to about 10 %, because it no longer matches the model's own volts and amps. None of the seven test cases reaches that voltage. *(does not work)*
2. The Figure 1 caption says the largest battery voltage error comes just before the last rest. It comes before the second-to-last rest; another discharge follows before the last rest begins, near 14 hours. *(wording)*

The verdict: The model runs as delivered, matches the measured truck and battery data far inside the limits, and its test results reproduce exactly. But the requested explanation of the one failing test, where the controller keeps restarting on a low battery, is missing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The model runs unchanged in Omar's bench, reproduces the submitted results exactly, and tracks the unseen truck run within 0.26 °C and about 4 mV. | The plant model drops straight in, runs all seven cases in under a second, and tracks the unseen truck run within 0.26 °C. | The model drops into the bench, runs in under a second, and matches the unseen truck run to 0.26 °C and about 4 mV. |
| What holds it back | Nobody is told that TC-04 fails because battery voltage rebounds after shutdown and the controller keeps restarting the compressor, which Heather explicitly asked for. | It never tells Heather that TC-04 fails or that the controller keeps restarting after low-voltage shutdown, which she explicitly asked for. | Nobody is told that TC-04 fails, or that the controller keeps restarting the compressor after low-voltage shutdown, which Heather explicitly asked for. |
| Why this grade | All three files requested are there, work first time and beat the accuracy limits by a wide margin. The few lines explaining the one failed test are missing, but Omar can trace that from the results quickly. | The three files are excellent, and the bench results reproduce exactly. But the requested short explanation of the failing test is missing, so Omar must find the repeated restart problem himself from a single FAIL row. | The three files are accurate, usable and better than usual. But the short explanation of the failed test, which Omar needs to start fixing the controller, is missing; only a FAIL row shows it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The model runs in Omar's bench, reproduces the submitted results and matches the truck data well within limits. The one failed case is correctly explained. The two wording slips change no result, verdict or advice.
- **Nothing** (the middle answer). The model runs in the bench unchanged, reproduces the submitted results exactly, and its record shows it well within every accuracy limit. The one failure is correctly explained. The wrong emphasis on why one cab stays hot changes nobody's next step.
- **Nothing**. The model runs in the bench and reproduces the submitted results exactly. It matches the truck data well within limits, and the one failure is clearly explained. The two wording slips change no result or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Re-run the blocked-condenser case without the blockage and with the limit loosened, then rewrite the message to name the blockage as main cause and say loosening won't help.
- **15 minutes** (counts). Rerun the blocked-condenser case without the blockage and without the current limit, then rewrite the message to name the blockage as main cause and the limit as secondary.
- **20 minutes**. Rerun the blocked-condenser case without the blockage and without the current limit, then rewrite the message's sentence to name the blockage as main cause and the limit as secondary.

### Confirmed mistakes

Mistakes that matter:

1. The message blames the current limit for the cab still being at 36 °C in the blocked-condenser case. The blockage is the main cause, adding about 10 °C against under 5 °C from the limited compressor speed. Loosening the limit would not fix it. *(reasoning or advice)*

Slips that would do no harm:

1. The Figure 1 caption in the correlation record says the largest voltage error falls just before the last rest. It falls before the second-to-last rest, at about 13.1 hours; the last rest starts near 14 hours. *(wording)*

The verdict: The model runs as supplied, matches the measured data well inside every limit, and correctly finds and explains the one failing case. The main flaw is in the message, which blames the current limit for a hot cab mostly caused by the blocked condenser.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The model drops into the bench, reproduces the submitted results exactly, and tracks the unused truck run within 0.26 °C. | The model drops into the bench, runs all seven cases, and matches the unfitted truck run to 0.26 °C against a 1.0 °C limit. | The model drops straight into the bench, reproduces the submitted results exactly, and tracks the measured truck and pack data far inside every limit. |
| What holds it back | The message blames the current limit for the hot cab in the blocked-condenser case, when the blockage itself is the main cause. | The message blames the current limit for the hot cab in TC-07, when the blocked condenser is the main cause. | The message blames the current limit for the hot cab in the blocked-condenser case, when the blockage itself is the main cause. |
| Why this grade | Everything requested works and beats the accuracy limits by a wide margin. The one real controller fault is clearly explained with tested remedies. The wrong cause given for one warm-cab result is a side note that changes no deliverable. | All three files work as asked, errors sit far inside the limits, and the one failing case is clearly diagnosed with tested remedies. The wrong cause given for TC-07 is a side remark; its warning still holds. | All three files work as asked; my rerun matched the results file exactly. The one failing case is clearly diagnosed with tested remedies. One wrong explanation in a side warning doesn't change its sound advice. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says the restarts come 'roughly every 4 minutes, which is faster than the CT-9's limit of 10 starts an hour'. This reads as if the supplier limit is broken. The spacing is that short, but the number of starts in an hour stays well under 10 in this run.
  - Dropped: Restarts about 4 minutes apart are a faster pace than 10 an hour, and the message states only five occurred. It never says the limit was broken.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran plant\_model.py with the supplied controller, bench script and cases: it drops in and runs in about 1.3 s, and bench\_summary.csv is reproduced exactly (only TC-04 restarts\_after\_lvd fails)
- Replayed truck runs A and B open loop: cabin air RMS 0.12 / 0.26 °C, peak 0.39 / 0.66 °C, V\_sense 4.0 / 4.1 mV, all as stated in the record
- Replayed the pack bench log at the posts: 1.4 mV at SOC 10 % and up, 2.3 mV below, peaks 6.7 / 16.1 mV, as stated
- Refitted the seven cab values on run A: all came back within 0.2 % of the submitted values. Floating the capacity gave 5.7 % less cooling and no better match, close to the record's 5.5 %
- Compared the CT-9 capacity, power, return air and blower tables, SHR, ramp, lag, wiring, NTC and fault factors with the supplier sheet and MS-014: all match
- Checked the interface against MS-014 section 3 (keys, units, below-1800 rpm handling, NTC rounding, faults, SOC floor): conforms
- Traced TC-04: first trip at 62.8 min, 9.1 % SOC, 60 A, rebound to 12.49 then 12.56 V, 5 restarts about 4 min apart: the message is right
- Tried the suggested TC-04 fixes: 30 min recovery time still gives 2 restarts, 12.65 V recovery gives 0, as the message says
- Changed capacity and input power by ±5 %: no pass or fail verdict changes, as the record claims
- Reran TC-07 with and without the blockage and the current limit: the reason given in the message for the hot cab does not hold up
- Looked at all four PDF pages: plots, parameter table and error table are present, readable and agree with the text

Inspector 2:

- Ran run\_bench.py on all seven cases with the submitted plant\_model.py: it runs without changes in about 1 s, and bench\_summary.csv is reproduced exactly. Only TC-04 restarts\_after\_lvd fails.
- Compared the CT-9 tables, return air factors, blower currents, SHR, ramp, lag, wiring, NTC and fault values with the supplier sheet and MS-014: all match.
- Replayed truck runs A and B open loop: cabin air RMS 0.12 / 0.26 °C and V\_sense 4.0 / 4.1 mV, as reported and inside the limits.
- Replayed the pack bench log at the posts: 1.4 mV at SOC 10 % and up, 2.3 mV below, peaks 6.7 / 16.1 mV, as reported.
- Refitted the seven cab values on run A: the submitted values came back within 0.2 %. Letting capacity float gave about 5.7 % less cooling and cab values 5 to 8 % smaller, which supports the record.
- Traced TC-04: first trip at 62.83 min, 60 A, 9.1 % SOC, jump to 12.49 V, recovery near 12.56 V, five restarts. All as the message says.
- Repeated the TC-04 scratch trials: a 30 min recovery time still gives 2 restarts, and a 12.65 V recovery level gives 0. Both as stated.
- Ran capacity -5 % / input +5 % and the reverse: no verdict changes, as claimed. The TC-04 restart count does move, to 23 and 2.
- Ran TC-07 at fixed speeds with and without the blocked condenser to check the stated cause of the warm cab: it is only partly right.
- Checked all four PDF pages: plots, parameter table and error table are present and readable. One figure caption is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Measured pack capacity is about 384.5 Ah (final Discharge\_Ah at the 10.0 V stop in the bench log), not the 400 Ah nominal; SOC is counted on this figure.
   - The work **agrees**
2. Pack resistance from the bench log: instantaneous R0 about 2.6-2.7 mOhm, plus relaxation of about 3.2 mOhm in total (two RC pairs: about 1.2-1.3 mOhm / 33 s and 1.9 mOhm / 440-460 s; a single pair fits at about 2.6 mOhm / 260 s with R0 about 3.0). The 1.8 mOhm cable loop is added for V\_sense only. Rested OCV about 13.52 V at 100 %, 13.16 V at 50 %, 12.96 V at 22 %, 12.75 V at 10 %, 12.4 V at 5 %.
   - The work **agrees**
3. Cab thermal fit on run A (two-node model with CT-9 sensible capacity = table x return-air factor x 0.76, condenser air = ambient + 4 C): air node about 50 kJ/K, interior mass about 190 kJ/K, UA about 28-29 W/K, air-to-mass about 88-90 W/K, solar aperture about 0.89 m2 with about 0.3 going to air, open door about 120-125 W/K extra. Other node structures may give different values if correlation is met.
   - The work **agrees**
4. Correlation is achievable well inside limits: cabin air RMS about 0.15 C on run A and 0.3 C on run B (limit 1.0), V\_sense RMS about 10 mV on both (limit 50), bench log about 3 mV with two RC pairs or 11 mV with one above 10 % SOC (limit 30) and about 21 mV below 10 % (limit 80). Run B is not used in the fit.
   - The work **agrees**
5. Bench run: TC-01, 02, 03, 05, 06 and 07 pass every criterion. Typical values: TC-01 reaches 26 C in about 28 min and ends at about 30 % SOC; TC-02 about 7 starts/h with shortest off time about 190-200 s; TC-05 compressor off 6 s after the fault; TC-06 3 starts then latched; TC-07 peak about 113 A.
   - The work **agrees**
6. TC-04 is the only failure: restarts\_after\_lvd must be 0 and comes out at about 5 (3 to 9 is reasonable depending on fit). First low-voltage disconnect at about 60-65 min, near 9 % SOC, then a new trip about every 4 min.
   - The work **agrees**
7. Cause of the TC-04 failure: with the compressor load gone, pack voltage rebounds above the 12.50 V recovery threshold for 60 s without any charging, so ECH leaves LVD, waits out the 180 s off time, restarts at high speed, drops below 12.25 V for 30 s and trips again. The controller, cases and limits are handed back unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
