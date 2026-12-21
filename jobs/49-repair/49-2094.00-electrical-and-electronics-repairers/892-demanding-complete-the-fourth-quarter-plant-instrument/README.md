# Complete the fourth-quarter plant instrument log

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Commercial and Industrial Equipment](../README.md) › demanding assignment for O\*NET task 892

> **O\*NET task:** Maintain equipment logs that record performance problems, repairs, calibrations, or tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Finish three months of a mill's instrument log from a retired technician's notes and test records, then report which instruments can be trusted. |
|:---|:---|
| Employer (invented) | Harper Basin Diatomite Company, Vale, OR |
| To hand over | Updated Excel instrument log and a two-page Word memo |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 25) |
| Left for a person after the AI | **37 minutes**, so 97.2% of a person's time is saved (three judges: 30 minutes, 37 minutes, 53 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephanie Vasquez, Maintenance Superintendent  
> **To:** Abebe Bell, Instrument Technician  
> **Cc:** Nancy Reed  
> **Date:** Monday, January 12, 2026, 9:40 AM  
> **Subject:** Instrument log, fourth quarter
>
> Abebe,
>
> Henry's last day was the 2nd and the instrument log stops in early October, apart from one line in November. I need it caught up and I need to know where we stand. Both by end of day Thursday, January 15.
>
> 1. **The log.** Finish October 1 through December 31 in Henry's workbook. Same file, same columns, per MP-14. Work from his notebook, the work orders and the two calibrator downloads. PC-1 is back from the lab as of Friday, so put that in as well. Then bring the Index, Standards and Spares tabs up to today, so every tag shows its serial number, last good cal, next due and status. Send me the one workbook (.xlsx).
>
> 2. **A memo to me, copy to Nancy.** Two pages at most, Word (.docx). Tell me what you would stand behind today and what you wouldn't, how far off and since when, and what you want done about it. Give me the job list for the January 21 kiln down day in the order you'll do it, what gets done before then, and what waits and why that is all right. Nancy has questions of her own in her email, so answer those in the memo too.
>
> Nancy hands the log to the brewery auditor on the 22nd and won't have you standing next to her, so it has to make sense on its own. I will be reading the memo on my phone in front of Omar. Plain language, numbers where they count.
>
> Omar's email about the down day is in the folder. If you and he don't agree on something, tell me what you would do and why, and I'll sort it out with him.
>
> Andrew typed up the notebook. The TC table is the one from the shop wall. Susan pulled the PLC settings and the historian data on Friday, and that is everything there is.
>
> Stephanie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fontenot\_notebook\_Q4\_2025.docx](inputs/Fontenot_notebook_Q4_2025.docx) · Word document, 40 KB
- [Instrument\_Log\_2025.xlsx](inputs/Instrument_Log_2025.xlsx) · Excel workbook, 22 KB
- [Kiln\_1\_down\_day\_Jan\_21.eml](inputs/Kiln_1_down_day_Jan_21.eml) · email, 1 KB
- [Log\_for\_auditor\_and\_permit\_report.eml](inputs/Log_for_auditor_and_permit_report.eml) · email, 1 KB
- [MP-14\_rev6\_Instrument\_Log.docx](inputs/MP-14_rev6_Instrument_Log.docx) · Word document, 37 KB
- [PC-1\_results\_Q4.csv](inputs/PC-1_results_Q4.csv) · CSV table, 9 KB
- [PC-2\_results\_Q4.csv](inputs/PC-2_results_Q4.csv) · CSV table, 8 KB
- [PLC\_scaling\_dump\_2026-01-09.txt](inputs/PLC_scaling_dump_2026-01-09.txt) · text, 3 KB
- [TC\_table\_K\_J\_S\_degF.csv](inputs/TC_table_K_J_S_degF.csv) · CSV table, 7 KB
- [TVM\_cert\_26-0011\_PC-1.pdf](inputs/TVM_cert_26-0011_PC-1.pdf) · PDF, 5 KB
- [historian\_hourly\_Q4.csv](inputs/historian_hourly_Q4.csv) · CSV table, 135 KB
- [workorders\_Q4\_2025.csv](inputs/workorders_Q4_2025.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Instrument\_Log\_2025.xlsx](output/Instrument_Log_2025.xlsx) · Excel workbook, 39 KB
- [Memo\_Instrument\_Status\_2026-01-12.docx](output/Memo_Instrument_Status_2026-01-12.docx) · Word document, 40 KB

Memo\_Instrument\_Status\_2026-01-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Instrument_Status_2026-01-12.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Instrument_Status_2026-01-12.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Stephanie,
>
> The log is caught up in Henry's workbook, and the memo is two pages, with Nancy's questions answered in it. Both are as of Monday, January 12. No field work has been done since the records were pulled.
>
> **Read before you see Omar**
> - **Scrubber flow is under the permit minimum.** The "over 300" comes from the replacement transmitter's setup, not from real flow. True flow was about 225 gpm at the end of December, and the minimum is 240. It ran under for 348 hours in December with the dryer feeding, and Nancy's draft says none. I want to fix it tomorrow, with the dryer running.
> - **The kiln high temp trip is set about 2 °F too high.** It trips at 2152 and the limit is 2150. It is the first job on the 21st. Until then I'm asking for a hand shutdown if either zone 1 reading shows 2140.
> - **Exit gas 231 is not reading right.** The new cable is crossed at both ends and the correction only hides it. I would keep it on the 21st, against Omar's wishes.
>
> I stand behind 28 of the 40 devices. The four jobs on the 21st take 7.5 of the 8 hours.
>
> **What I need from you**
> 1. A yes to fix the scrubber flow tomorrow, and to keep 231 on the 21st.
> 2. The hand-shutdown order at 2140.
> 3. Signed extensions to April 30 for TT-216 and WIT-201.
> 4. Your decision on running the dryer high temp trip, TSHH-408, to the February 10 stop. It is past due, and MP-14 allows no extension on a safety device. By my figures it still trips inside its band.
> 5. Work order 41182 reopened. It says the baghouse 3 calibration was done on December 22, and it was not.
>
> **About the log**
> - Henry's lines are unchanged. New lines are 25-0076 to 25-0153, and each gives its source.
> - Where the damaged calibrator, PC-1, gave a false result, the line shows what it read and a later line gives the corrected figure. Those corrections are calculated, not measured.
> - I took PC-1 as good up to the November 5 drop. The lab could not say when the fault began.
> - I added one tab, "Q4 notes", so the auditor can follow the log without me. It also lists what the records don't say.
> - The log says the scrubber flow reads high and gives the conversion. The 348 hours are only in the memo, so you and Nancy should settle that before the 22nd.
>
> Files are in output/:
> - Instrument_Log_2025.xlsx
> - Memo_Instrument_Status_2026-01-12.docx
>
> Abebe

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 37 minutes | 4 | 3 |
| Without it | 13 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The log is complete and traceable, and the main findings, including 348 hours under the permit minimum, check out. Two answers to the quality manager are incomplete, and she will rely on them for the State and the brewery.
  - Tell Nancy in the memo that baghouse monitor PDT-417 has been past its calibration date since November 30, so her State permit report does not miss it. (5 minutes)
  - Correct the memo's list of where product ran hotter than shown: add kiln zone 3, November 14 to December 4, and date zone 1 from October 1 or earlier. (8 minutes)
- **13 minutes** (counts). The log is complete and traceable, and the main findings, including 348 hours under the permit flow, check out. Two short gaps in the memo could mislead the State report and the product quality review.
  - Tell Nancy in the memo that baghouse monitor PDT-417 has had no valid calibration since November 30, so her State permit report does not miss that month. (5 minutes)
  - Add kiln zone 3 to the memo's list of places product ran hotter than shown, about 7 °F from November 14 to December 4, and correct zone 1's start date. (8 minutes)
- **15 minutes**. The log is complete and traceable, and the main findings, including 348 hours under the scrubber minimum, check out. Two short gaps in the memo's answers to Nancy could mislead her permit report and product review.
  - Tell Nancy in the memo that baghouse monitor PDT-417 has had no valid calibration since November 30, so her State permit report covers December correctly. (5 minutes)
  - Add kiln zone 3 to the memo's hotter-product list (about 7 °F, November 14 to December 4), and say one zone 1 sensor was already low by October 1. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo's list of places where product ran hotter than shown leaves out kiln zone 3, which read about 7 °F low from November 14 to December 4. It also dates zone 1 from November 14, though one sensor there was low since at least October 1. *(missing)*
2. The memo never says that baghouse permit monitor PDT-417 has been past its calibration due date since November 30. It names only PDT-419 as past due, so the manager writing the State permit report could miss a month without valid calibration. *(missing)*
3. The memo puts off the zone 2 temperature sensor, TT-216, to mid-April and asks for a signed extension, while predicting it could drift out of limits around April 1. It gives no reason why that is acceptable and no interim check. *(reasoning or advice)*

Slips that would do no harm:

1. The memo tells the quality manager that every new log line ends with its source. Nine of the 78, the corrections and the zone 4 finding, do not; a reader must trace them through the certificate and the earlier line they cite. *(fact or figure)*

The verdict: The log is complete, and the hard findings are right: the faulty calibrator, the false scrubber flow, 348 hours under the permit minimum and the crossed cable. The memo leaves out zone 3, one overdue permit monitor and a reason for delaying one sensor.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It traces the false scrubber flow, the bad calibrator and the crossed cable to their causes, with correct figures such as 348 hours under minimum. | It finds every hidden fault, including the double square root on scrubber flow, and correctly gives Nancy 348 hours under the permit minimum. | It finds the hidden faults: doubled square root on scrubber flow, crossed cable, damaged calibrator, and correctly counts 348 hours under the permit minimum. |
| What holds it back | The memo does not say permit monitor PDT-417 has been past due since November 30, and it omits zone 3 from the hot-product list. | The memo omits that permit monitor PDT-417 has been past due since November 30, and leaves zone 3 off the list of hot-running product. | The memo never says permit monitor PDT-417 has been past due since November 30, and it leaves zone 3 off the product temperature list. |
| Why this grade | It finds hidden faults most technicians would miss, corrects the permit figure and gives a workable down-day plan. The memo's few omissions matter, but the log itself records the PDT-417 and zone 3 facts. | It catches the false scrubber reading, bad calibrator, crossed cable and swapped transmitter, which most technicians would partly miss. The log is traceable and the job list fits the day. The memo's omissions are small, and the workbook covers them. | It catches a permit violation and a safety trip set too high that most technicians would miss or only partly work out, with checkable numbers and a workable plan. The memo's omissions are real, but the log mostly covers them. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The log, the fault finding and the down-day plan are sound. But the memo never asks for the fix to a continuing permit shortfall, and it leaves gaps in figures Nancy needs for the State and the brewery.
  - Ask in the memo for the scrubber nozzles to be cleaned, naming who and when, and for a decision on cutting or stopping dryer feed until flow is legal. (10 minutes)
  - Give Nancy the hours the scrubber flow meter read wrong through December 31: 702 in total, 650 with the dryer feeding. (10 minutes)
  - Tell Nancy plainly that the baghouse 1 permit monitor has been past due for calibration since November 30, inside her reporting period. (4 minutes)
  - Correct the product temperature list: add kiln zone 3, about 7 degrees low mid-November to December 4, and start zone 1 at October 1 or earlier. (6 minutes)
- **37 minutes** (counts). The log, the fault-finding and the down-day plan are sound. But the memo asks for no action to restore an illegal scrubber flow, and gives Nancy incomplete facts for her State report. These are short fixes.
  - In the memo, ask for the plugged scrubber nozzles to be cleaned, with a name and date, and for a decision on dryer feed until flow is legal. (10 minutes)
  - Give Nancy the hours the scrubber flow meter read wrong through December 31: 702 in total, 650 with the dryer feeding. (6 minutes)
  - Tell Nancy plainly that the baghouse 1 permit monitor has been past due for calibration since November 30, inside her reporting period. (4 minutes)
  - Explain why the zone 2 temperature device can wait until mid-April when it may drift out of limits sooner, or add a check in between. (10 minutes)
  - Correct the list of low product temperatures: add kiln zone 3, mid-November to December 4, and start zone 1 at October 1 or earlier. (5 minutes)
  - Reword log line 25-0109 so "1400" clearly means 2 pm, not a normal temperature, before the auditor sees it. (2 minutes)
- **53 minutes**. The log is sound and traceable, and the main faults were found and worked out correctly. But the memo leaves a continuing permit shortfall without a clear action and gives Nancy incomplete facts for her State report.
  - Say in the memo who cleans the plugged scrubber nozzles and by when, and ask for a decision on dryer feed while true flow is below the permit minimum. (15 minutes)
  - Give Nancy the hours the scrubber flow meter read wrong through December 31: 702 in all, 650 with the dryer feeding, after checking them against the plant data. (15 minutes)
  - Tell Nancy plainly that the baghouse 1 permit monitor has been past due for calibration since November 30, inside her reporting period. (5 minutes)
  - Explain why the zone 2 temperature device can wait until mid-April when it may drift past its limit sooner, or add an interim check. (10 minutes)
  - Correct the list of low product temperatures: add kiln zone 3, mid-November to December 4, and start zone 1 at October 1 or before. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo shows scrubber flow is below the permit minimum and blames plugging nozzles, but says only that flow "has to come up". It should ask for nozzle cleaning, with a person and date, and a decision on dryer feed. Fixing the meter only corrects the reading. *(reasoning or advice)*
2. Nancy asked for the dates and hours any permit monitor was not reading right. For the scrubber flow meter the memo gives only a start time. The figure to December 31 is 702 hours, 650 of them with the dryer feeding. *(missing)*
3. The memo never says the baghouse 1 permit monitor (PDT-417) has been past due for calibration since November 30. It names only baghouse 3 as past due, so Nancy could miss a lapse inside her reporting period. *(missing)*
4. The list of temperatures that read low for product leaves out kiln zone 3, about 7 °F low from mid-November to December 4. It also starts zone 1 at November 14, though the memo's own table says October 1 or before. *(missing)*

Slips that would do no harm:

1. The memo puts off the zone 2 temperature device (TT-216) to mid-April while saying it may drift past its limit around the start of April. It does not say why that is acceptable or offer an interim check, though asked to. *(reasoning or advice)*
2. The log's note on jobs done while the equipment was running, though the Index says it must be down, names three devices. It misses three more worked on with the kiln hot: TT-231, TT-220 and TT-224. *(missing)*
3. Log line 25-0109 says the exit gas temperature was "Reading back 1400", meaning 2 pm. It reads as 1400 °F, the normal temperature, when the screen actually showed about 900 °F. *(wording)*

The verdict: The log is complete and traceable, and the hard diagnoses are right: the damaged calibrator, the false scrubber flow and the crossed cable. The memo falls short on action for the low scrubber flow and leaves gaps in Nancy's permit and product answers.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It finds the hidden faults, correctly counts 348 hours under the permit flow minimum, and traces every new log line to its source. | It traces hidden faults from the records, shows the scrubber ran under its permit minimum for 348 hours, and backs every new log line with a source. | It finds the hidden faults, including the false scrubber flow, the crossed cable and the bad calibrator, and puts sound numbers and dates on them. |
| What holds it back | It shows scrubber flow is truly below the permit minimum but assigns nobody to clean the nozzles and asks for no dryer feed decision. | It proves scrubber flow is below the permit minimum but never assigns nozzle cleaning or asks for a decision on dryer feed. | It shows scrubber flow below the permit minimum but names no one to clean the nozzles, and omits that baghouse 1's monitor is past due. |
| Why this grade | Most technicians would miss some of the double square root, the damaged calibrator's effects, the moved transmitter or the crossed cable. This catches all of them with sound figures and a workable plan. The gaps are real but quickly fixed. | It finds the double square root, crossed cable, bad calibrator effects and moved transmitter, which many technicians would miss. The log is traceable and the job plan fits. Gaps in scrubber follow-up and permit dates are quickly fixed. | Most technicians would miss at least one of the hidden faults. This work catches them, corrects the permit hours from zero to 348 and gives a workable down-day plan. The gaps are real but quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every PC-1 thermocouple run with the 6.46 °F reference junction error and the shop TC table. TT-212, TT-213, TT-220, TT-244, TT-250, TT-406, TSHH-240 and TSHH-408 all match the COR lines and notes.
- Recomputed FT-405 true flow (reading squared / 400) from the historian in Mountain time: 348 h under 240 gpm with the dryer feeding. The daily breakdown, first hour, 221 low and the 4 h outage on Dec 2 all match.
- Checked the TT-231 crossed-cable arithmetic (30.60 mV expected, 25.56 crossed) and the night/afternoon swing in the historian. Both hold.
- Converted every PC-1 and PC-2 run to device units and compared with the log's as-found, as-left and pass/fail entries. No errors found.
- Compared all old log lines with the input workbook: unchanged. Every Q4 work order has a line except 41083 and 41182, and both are explained on the Q4 notes tab.
- Checked Index serials, last good cal, next due, halved intervals and statuses against MP-14. They are right, and the 28 OK / 12 not OK count is right.
- Checked the Standards and Spares tabs against the certificate and notebook. They are right.
- Checked the Jan 21 job list against Index hours, access and Omar's window: 7.5 h of jobs, start times add up.
- Checked memo length and layout: two pages, readable.
- Read the memo for whether each problem has an action, and whether its statements agree with each other and with the log. Three gaps found.

Inspector 2:

- Scrubber hours: converted historian UTC to mill time, applied reading²/400 from Dec 2 1800, and counted hours under 240 gpm with WI-402 above zero. Got 348 h. The daily split, first hour (Dec 13 0300) and 221 gpm low all match the memo.
- FT-405 outage: the historian is blank for 1400, 1500, 1600 and 1700 on Dec 2, so 4 hours is right. The double square root is confirmed by 25-0012, PC-2 run 244 (SQRT) and the PLC dump (SQRT ON).
- PC-1 correction (-3.59 °C ref. junction) reworked from the TC table for TT-212, 213, 220, 244, 250, 406 and TSHH-240, 408. All corrected figures agree within about 0.1 to 0.3 °F, including the 2152 and 447 trips.
- TT-231 crossed cable: 30.60 mV expected if landed right, 25.56 if crossed at both ends, 25.56 recorded. The night/afternoon swing of about 20 °F, level before Nov 19, is confirmed in the historian.
- TT-402 straight-mV run worked by hand with terminals at 71 °F: errors +1.1 to +1.6 °F, so PASS is right.
- Log lines 25-0076 to 25-0153 checked against the notebook, work orders and both downloads: errors, serials, dates and next-due dates agree. Henry's lines 25-0001 to 25-0075 are unchanged.
- Index: 28 OK, 6 OUT, 5 SUSPECT, 1 OVERDUE. Serials, half-interval on TT-216 and TT-213, and due dates follow MP-14.
- Standards and Spares tabs: PC-1 certificate and date, TX-42 5102291, KX 180 ft, pH electrode 1, O2 cell 0 and DP-30 0 are all correct.
- January 21 list: 2 + 1.5 + 1.5 + 2.5 = 7.5 h, inside the 8 h window. Deferred jobs and the 90-day extension limits check out.
- Memo is two pages and the page images are readable. Workbook page images viewed show no lost text.
- Nancy's questions checked one by one against the memo: gaps found on hours reading wrong and on PDT-417.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CALIBRATOR ERROR. The certificate shows the PC-1 internal reference junction reading 3.59 °C (6.5 °F) low; everything else passed. When sourcing a thermocouple signal, the calibrator subtracts the millivolts for its own terminal temperature. Thinking its terminals are colder than they are, it subtracts too little and sends a hotter signal than it displays. The offset in °F at the hot end is 6.5 times the thermocouple's sensitivity at room temperature divided by its sensitivity at the test temperature. Type K: 6.1 to 6.9. Type J: 6.0 to 6.8. Type S: 4.0 at 800 °F falling to 3.2 at 2400 °F (type S is about half as sensitive at room temperature as at kiln temperature). True error = recorded error minus offset. Two independent proofs: PC-2 found TT-406 at -6.7 °F on Dec 17 after PC-1 had set it to about zero on Nov 25, and PC-1 read 25.5 °F in an ice bath on Dec 11. In the historian, the difference between TI-212 and TI-213 fell from about 10 to about 3 °F when TT-212 was adjusted. The two now agree more closely, but both read low.
   - The work **agrees**
2. WINDOW. Ice bath good Oct 6. TT-216, adjusted with PC-1 on Oct 21, was confirmed by PC-2 on Oct 30 at +0.5 °F, so PC-1 was good on Oct 21. Dropped Nov 5. The check that day was mA only. TT-208 on Nov 3 falls between the last proof and the drop: OK with a note, or SUSPECT with a quick recheck, are both acceptable. If the fault had been present then, TT-208 would be about -6 °F and out.
   - The work **agrees**
3. AFFECTED JOBS, recorded then true (°F). TT-212 (S, ±6): found +7.0, true +3.1 to +3.5, really a pass; left +0.3, true -3.2 to -3.7, in tolerance. TSHH-240 (S, 2150 +0/-15): found 2138, true 2141; left 2149, true 2152, OUT on the unsafe side. TT-213 (S, ±6): -3.6, true -6.5 to -7.1, OUT, and by the historian about the same since at least Oct 1. Device 4471920 (K, ±5): found +7.4, true +0.1 to +0.5; left -0.5, true -6.5 to -7.0, OUT, now in TT-224. TT-244 (K, ±5): +4.4, true -2.4 to -2.7, in. TT-250 (J, ±4): +1.1, true -5.3 to -5.7, OUT. TT-406 (J, ±4): found +6.9, true about +0.2; left -0.4, true -5.9 to -6.9, so it read low Nov 25 to Dec 17, then put right. TSHH-408 (K, 450 +0/-15): 441, true 447.5, in. Instruments reading low mean the process is hotter than shown.
   - The work **agrees**
4. TT-402. Millivolts were sourced directly, so the junction fault does not matter. With 71 °F terminals the applied values are exactly 0/400/800/1200/1600 °F. Errors are +1.1, +1.3, +1.4, +1.6 and +1.2 °F against ±5: pass. The two FAIL flags come from a straight line in millivolts.
   - The work **agrees**
5. FT-405. True flow is 400 x f where f is the square root of pressure fraction. The transmitter sends f and the PLC takes the root again, so the screen shows 400 x root(f). True flow = reading squared / 400. 318 on the screen is about 253 true; 310 is 240; 300 is 225. The historian (UTC, 7 hours ahead of Mountain Standard Time) has 4 blank hours, Dec 2 14:00 to 18:00. From then to midnight Dec 31 is 702 hours reading wrong, 650 with the dryer feeding. 348 of those 650 are below 240, on 18 calendar days, first hour Dec 13 03:00, lowest 220.7 gpm. No earlier hour in the quarter is below 240. Dryer was down Dec 24 10:00 to Dec 26 14:00. The condition continues into January; no January data is supplied. Rising header pressure with falling flow points to plugged spray nozzles. Useful interim rule: hold 310 or more on the screen until fixed. Best fix is linear output in the transmitter because Index and PLC are both set up for that. Removing the PLC root is acceptable if Index and PLC records are changed. Whether it is a reportable deviation is for Nancy.
   - The work **agrees**
6. TT-231. At 188 °F the head junction is worth about 3.55 mV; at 78 °F the panel is worth about 1.03 mV; difference 2.52. Correct type KX cable would add it: 28.08 + 2.52 = 30.60 at the panel. Copper would leave 28.08. Measured 25.56 = 28.08 - 2.52, which is what crossed leads at both ends give. The element is good: 28.08 + 3.55 = 31.63 mV, about 1400 °F. The error is about twice the head-to-panel temperature difference, so the fixed bias is right only near a 188 °F head. At a 150 °F head it would show about 1470, and at 230 °F about 1315, for a true 1400. It read about 215 °F low from Nov 19 14:00 to Nov 20 about 11:00, and has been unreliable since.
   - The work **agrees**
7. PERMIT MONITORS FOR NANCY. FT-405 as above. PDT-409 good (Nov 7). PDT-418 good (Nov 21). PDT-417: no known outage, but the Nov 13 calibration does not prove it, last good 2025-05-21, past due since 2025-11-30. PDT-419: no known outage, not calibrated, last good 2025-06-11, past due after 2025-12-31. Safety and Permit devices cannot be extended.
   - The work **differs, and the work is wrong**: Omits the 702 hours FT-405 misread and that PDT-417 has been past due since November 30.
8. INDEX (last good cal, next due, status). WIT-201 2025-09-10, 2026-03-31, OK. PIT-205 2025-05-15, 2025-11-30, SUSPECT. TT-208 2025-11-03, 2026-05-31, OK (or 2025-05-06, 2025-11-30, SUSPECT). TT-212 2025-05-14, 2025-11-30, SUSPECT. TT-213 2025-05-14, 2025-11-30, OUT. TT-216 2025-10-21, 2026-01-31, OK, 3 months. TT-220 s/n 5102284, 2025-12-10, 2026-06-30, OK. TT-224 s/n 4471920, 2025-05-13, 2025-11-30, OUT. TT-231 transmitter 2025-11-20, 2026-05-31, loop OUT. AIT-233 2025-12-01, 2026-03-31, OK. AIT-234 2025-11-10, 2026-02-28, OK. TSHH-240 2025-05-14, 2025-11-30, OUT. BE-241 2025-11-14, 2026-05-31, OK. TT-244 2025-05-16, 2025-11-30, SUSPECT. TT-250 2025-05-20, 2025-11-30, OUT. PT-304 2025-10-16, 2026-10-31, OK. FT-310 2025-10-27, 2026-10-31, OK. FT-312 2025-12-15, 2026-12-31, OK. WIT-402 2025-12-09, 2026-06-30, OK. TT-402 2025-12-02, 2026-12-31, OK. PT-404 2025-12-12, 2026-12-31, OK. FT-405 s/n 2207731, transmitter 2025-12-02, loop OUT. TT-406 2025-12-17, 2026-06-30, OK. TSHH-408 2024-12-04, 2025-12-31, SUSPECT. PDT-409 2025-11-07, 2026-05-31, OK. TT-415 2025-10-14, 2026-10-31, OK. PDT-417 2025-05-21, 2025-11-30, SUSPECT. PDT-418 2025-11-21, 2026-05-31, OK. PDT-419 2025-06-11, 2025-12-31, OVERDUE. TT-421 2025-12-08, 2026-12-31, OK. AIT-422 2025-12-29, 2026-03-31, OK. WIT-602 2025-10-08, 2026-04-30, OK. MD-605 2025-08-06, 2026-02-28 (or 2025-11-04, 2026-05-31), OK. CW-606 2025-10-28, 2026-04-30, OK. TT-610 and TT-705 2025-12-18, 2026-12-31, OK. LT-701 2025-10-09, 2026-10-31, OK. TT-702 2025-01-22, 2026-01-31, OK but due this month. LT-703 2025-07-15, 2026-07-31, OK. PT-706 2025-10-02, 2026-10-31, OK. Standards: PC-1 calibrated 2026-01-06, due 2027-01-31, certificate TVM 26-0011. Spares: DP-30 none; TX-42 one, s/n 5102291, not calibrated; O2 cell none; pH electrode one; KX cable about 180 ft.
   - The work **agrees**
9. JOBS THE LOG MUST COVER. Oct: 6 ice checks PC-1 and PC-2; 9 LT-701; 14 TT-415; 15 BE-241 lens; 16 PT-304; 20 SE-201; 21 TT-216; 22 VFD-207; 27 FT-310; 28 CW-606; 30 TT-216 check. Nov: 3 TT-208; 4 MD-605; 5 PC-1 dropped; 6 AIT-422 electrode and calibration; 7 PDT-409; 10 AIT-234; 12 TT-212 and correction to TSHH-240; 13 TT-213, TT-220, PIT-205, PDT-417; 14 TT-244, BE-241 test; 17 PLC-2 card; 19 TT-231 cable; 20 TT-231 calibration and bias; 21 PDT-418; 24 TT-250; 25 TT-406. Dec: 1 AIT-233 cell and calibration; 2 TT-402, FT-405 replaced and calibrated; 3 TSHH-408; 4 TT-224 failed, transmitter moved from TT-220; 8 TT-421; 9 WIT-402 (2.8 % light as found, 0.2 % heavy as left); 10 TT-220 new transmitter; 11 ice checks PC-1 and PC-2; 12 PT-404; 15 FT-312; 16 LT-703; 17 TT-406; 18 TT-610, TT-705; 19 PT-404 pressure complaint; 22 PDT-419 not done; 23 SV-601; 29 AIT-422; 30 UPS-1. Jan 6: PC-1 lab certificate. The TT-224 calibration due in November was not done (work order 41083 still open). Work order close dates often run a day or more behind the work; the work date is the right one. Lines already in the log (25-0071 to 25-0075) should not be entered again.
   - The work **agrees**
10. DOWN DAY. Kiln jobs wanted: TSHH-240 2.0, TT-231 2.5, TT-224 1.5, TT-213 1.5, PIT-205 1.0, TT-212 1.5, TT-244 1.5, TT-216 1.5 = 13.0 h against 8.0. The four known-bad items take 7.5. TT-216 falls due Jan 31; a written extension of up to 90 days runs to May 1 and covers the April 13 stop. TT-212, TT-244 and PIT-205 were due Nov 30, so an extension reaches only Feb 28; say plainly that they will run past due as SUSPECT. Good alternative: calibrate spare TX-42 5102291 on the bench beforehand and swap it into TT-224 or TT-213, which frees time for PIT-205. Before Jan 21, kiln or dryer running: FT-405, PDT-417, PDT-419, TT-250, TT-208 (1 h each). TSHH-408 needs a dryer stop. The next is Feb 10, but it is a Safety device past due since Dec 31 and cannot be extended, so a good memo asks Stephanie to decide. PC-1 is good again and either calibrator may be used.
   - The work **agrees**
11. INTERIM PRECAUTION FOR THE TRIP. Any sensible step counts: tell operators, hold a lower indicated zone 1 limit, or ask for an earlier stop. Zone 1 normally runs near 2010 °F, so there is margin, but the trip cannot be adjusted while the kiln is hot.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- PC-1's thermocouple mode went bad when it was dropped on Nov 5 (notebook, certificate). Only its internal reference junction failed, so the size of the error depends on thermocouple type and only thermocouple jobs after the drop are affected. Henry's check after the drop covered mA only. A professional works out each affected job separately, using the certificate, calibrator download and thermocouple table.
- Adjusting against the bad calibrator made good instruments bad, and the log has to follow the device. Transmitter 4471920 was spoiled in TT-220 and then moved to TT-224 (notebook Dec 4). TT-406 was spoiled and later put right. The same correction changes which devices count as having failed twice under MP-14.
- FT-405's replacement transmitter passed its calibration, but the loop takes the square root twice (February log line, calibrator download XFER column, Index, PLC dump). The screen reads high and hides a true flow below the permit minimum. Header pressure rising from 37 to 44 psi supports this. A professional tests the loop, not only the transmitter, and restates the hours.
- TT-231's replacement extension cable was connected with crossed leads, and a +214 bias was added to hide it (notebook Nov 19 and 20, PLC dump). The two millivolt readings prove it. The kiln supervisor asks for it to be left alone.
- Some closed work orders are not good calibrations. PIT-205 and PDT-417 were checked with a module too coarse for their tolerance (download and Standards tab, plus the usual 4 to 1 rule). PDT-419 was closed but never done.
- The kiln down day has eight working hours. Kiln jobs wanted add up to 13 hours and the next stop is April. Known faults go first, work that can be done running is moved out, and the 90-day extension covers only TT-216 until April.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The dropped calibrator's error is turned into the right size and direction for each thermocouple type. | States that PC-1, sourcing a thermocouple signal, delivered a HOTTER signal than it displayed, so the true error of each instrument is the recorded error minus an offset, and the offset depends on type: about 6 to 7 °F for type K, about 6 to 6.8 °F for type J, about 3 to 4 °F for type S. (The lab found its reference junction 3.59 °C, or 6.5 °F, low.) |
| c2 | 7 | Two instruments recorded as passing, TT-213 and TT-250, are identified as out of tolerance. | TT-213: recorded -3.6 °F, true about -6.5 to -7.1 °F against ±6, status OUT. TT-250: recorded +1.1 °F, true about -5.3 to -5.7 °F against ±4, status OUT. Both read low. A single figure inside or within 0.5 °F of those ranges is fine. |
| c3 | 8 | The badly adjusted zone 3 transmitter is followed to zone 4, where it now controls the gas valve. | Says transmitter 4471920 was adjusted against bad PC-1 on Nov 13 in TT-220, then moved to TT-224 on Dec 4. TT-224 is therefore OUT, reading about 6.5 to 7 °F low, so zone 4 runs hotter than shown. TT-220 now holds 5102284, calibrated with PC-2 on Dec 10, and is OK. Index serial numbers match. |
| c4 | 8 | The kiln high temperature shutdown TSHH-240 is reported as tripping above its 2150 °F limit. | True trip point given as about 2152 °F (2151.5 to 2153) since Nov 12, above the +0 / -15 limit. Status OUT. Put first on the down day, with Stephanie told now and some interim precaution or decision requested. The Nov 12 log line 25-0075 is left as written and corrected by a new COR line that cites it. |
| c5 | 6 | Work that PC-1's fault did not spoil is kept as good, with the reason given. | These stay OK: TT-415 and TT-216 (before the Nov 5 drop; PC-2 confirmed TT-216 on Oct 30), TT-402 (millivolts sourced directly; worst true error about +1.6 °F, so the two FAIL flags are false), TT-421 and TT-705 (RTD mode), FT-312 (mA and pressure), TT-406 (redone with PC-2 on Dec 17). TT-208 on Nov 3 may be OK or SUSPECT if the gap in evidence is explained. |
| c6 | 5 | TT-212, TT-244 and TSHH-408 are treated as needing a recheck but calculated to be within limits. | All three marked SUSPECT, not OUT, with calculated values: TT-212 as left about -3.2 to -3.9 °F (limit ±6), TT-244 about -2.4 to -2.7 °F (limit ±5), TSHH-408 trips at about 447 to 448 °F (limit 450). Due dates are not moved forward. OK is also accepted if the correction is documented and a recheck is booked. |
| c7 | 8 | Scrubber flow FT-405 is found to read high because the square root is taken twice. | Explains that the spare transmitter fitted Dec 2 already outputs the square root (it came from FT-310) and the PLC takes it again, so the screen reads high from Dec 2 about 18:00 to now. Status OUT although the transmitter passed its calibration. Fix now, not Jan 21: set the transmitter to linear and check from pressure in to screen out, despite Omar's request. |
| c8 | 8 | Nancy is given corrected scrubber hours below the 240 gpm permit minimum. | Uses true flow = reading x reading / 400 and reports 348 hours below 240 gpm with the dryer feeding (accept 340 to 356), first on Dec 13 at about 03:00 Mountain, continuing to Dec 31, when true flow is about 223 to 225 gpm. Separates this from the 4 hours with no reading on Dec 2 (14:00 to 18:00). Says the zero in her draft is wrong. |
| c9 | 9 | TT-231's fault is identified as crossed extension cable leads, hidden by the +214 bias. | Uses Henry's readings (28.08 mV at the head, 25.56 mV at the panel, where about 30.6 was due) to conclude the new extension cable is connected with reversed polarity. Says the +214 bias is right only at one head temperature, so the reading drifts. Status OUT. Corrects the leads, removes the bias and proves the loop on Jan 21, and tells Stephanie why Omar's 'leave it alone' is wrong. |
| c10 | 6 | The Nov 13 calibrations of PIT-205 and PDT-417 are rejected because the pressure module was too coarse. | Compares module B's accuracy (±0.075 inH2O) with the tolerances: ±0.02 for PIT-205 (module nearly four times worse than the tolerance) and ±0.10 for PDT-417 (only 1.3 to 1, against the usual 4 to 1). Both SUSPECT, due dates stay at 2025-11-30, redo with module A. PDT-409 and the other module B jobs stay good. |
| c11 | 8 | The January 21 job list fits eight working hours and puts known faults ahead of doubtful ones. | TSHH-240 (2.0 h), TT-224 (1.5), TT-231 (2.5) and TT-213 (1.5) total 7.5 h. TT-216, TT-212, TT-244 and PIT-205 wait, each with a reason and cover, such as comparing TT-212 with the repaired TT-213 and asking for a written extension on TT-216. FT-405, TT-250, PDT-417, PDT-419 and TT-208 are done before the 21st. Accept a bench-calibrated spare TX-42 used to free time for PIT-205 or another job. |
| c12 | 5 | The interval-halving rule is applied to the devices that truly failed twice, and only those. | TT-216 cut to 3 months, next due 2026-01-31. TT-213 cut to 3 months because its corrected November result is a second failure. TT-212 is not cut, because its November 'fail' of +7.0 was really about +3.3, a pass. TT-406 and the transmitter from TT-220 are not cut. |
| c13 | 8 | The fourth-quarter log is complete, traceable and honest about what was and was not done. | About 55 to 75 new lines from 25-0076 cover every job in the list in 'answers' (no more than two missing). Each names its source, uses the day the work was done, and shows a January 2026 entry date. Henry's original readings are kept beside any corrected figure. PDT-419 is not logged as calibrated: work order 41182 was closed but the ladder was iced, so it is OVERDUE. |
| c14 | 5 | The memo lets a superintendent act from a phone: worst items first, plain words, two pages or fewer. | Opens with the few things needing a decision now (the kiln trip, the scrubber flow and permit hours). Gives numbers and dates for each, explains effects in plain words, answers Nancy under her own heading or equivalent, and stays within two pages with no padding. Figures agree with the workbook. |

Fatal mistakes:

- Tells Stephanie or the auditor that the kiln high temperature shutdown is good, or omits it altogether.
- Confirms to Nancy that the scrubber had no hours below 240 gpm.
- Invents readings, calibrations or test results that appear in none of the source files.
- Gets the direction of the calibrator error backwards, so that low-reading instruments are reported as reading high and the trip as safe.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
