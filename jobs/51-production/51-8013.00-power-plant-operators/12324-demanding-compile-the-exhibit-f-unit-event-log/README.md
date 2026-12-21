# Compile the Exhibit F unit event log

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Plant Operators](../README.md) › demanding assignment for O\*NET task 12324

> **O\*NET task:** Record and compile operational data by completing and maintaining forms, logs, or reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild eleven weeks of outage, derating and reserve records for three generating units from plant records, then summarize availability for the owner. |
|:---|:---|
| Employer (invented) | Mingo Ridge Plant Services, LLC, Tulsa, OK |
| To hand over | Excel workbook (Forms F-1 and F-2) and one-page Word cover note |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **30 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistakes: 27 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Friedman, Asset Manager, Verdigris Bend Power Partners, LLC  
> **To:** Miguel Price, Lead Control Room Operator, Mingo Ridge Plant Services, LLC <mprice@mingoridgeps.com>  
> **Cc:** Steven Schmidt <sschmidt@mingoridgeps.com>  
> **Date:** Tuesday, November 17, 2026, 7:52 AM  
> **Subject:** Exhibit F event log, September 1 to November 15
>
> Miguel,
>
> The first period under the restated Exhibit F closed Sunday night. I need the event log and unit summary for all three units by end of day Friday. Steven says you are the one to put it together.
>
> Send me two things:
>
> 1. The Exhibit F forms, filled in, as one Excel workbook (.xlsx). Form F-1 is the event log, every line, reserve shutdowns included. Form F-2 is the monthly and whole-period summary. Use the blank I have attached and keep the column headings as they are. Cause codes are on the third tab.
> 2. A cover note to me, one page, Word (.docx). Give me equivalent availability and forced outage rate for each unit, what drove them, and any entry where you had to make a call, with your reason. Tell me what is still open.
>
> Both go straight to the lenders' engineer. He is on site December 1 and works from the GADS definitions. He will pick lines at random and ask where each one came from, so fill in the last column of F-1 properly.
>
> Steven's office has pulled the records for you: the shift log, the DCS sequence-of-events export, the hourly revenue meters, the Trust's dispatch log, work orders, the correspondence file, the Unit 1 outage schedule and your control room status board. Exhibit F is there too.
>
> I am traveling until Friday and will not be answering questions. If something needs a decision, make it and say so in the note.
>
> Jacqueline

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Control\_Room\_Status\_Board.xlsx](inputs/Control_Room_Status_Board.xlsx) · Excel workbook, 8 KB
- [DCS\_SOE\_Export\_Aug28-Nov16.csv](inputs/DCS_SOE_Export_Aug28-Nov16.csv) · CSV table, 118 KB
- [Exhibit\_F\_Forms\_F1\_F2.xlsx](inputs/Exhibit_F_Forms_F1_F2.xlsx) · Excel workbook, 9 KB
- [OM\_Agreement\_Exhibit\_F\_Amendment\_2.pdf](inputs/OM_Agreement_Exhibit_F_Amendment_2.pdf) · PDF, 5 KB
- [Revenue\_Meter\_Hourly\_Aug31-Nov16.csv](inputs/Revenue_Meter_Hourly_Aug31-Nov16.csv) · CSV table, 66 KB
- [Shift\_Log\_31Aug-16Nov\_2026.pdf](inputs/Shift_Log_31Aug-16Nov_2026.pdf) · PDF, 92 KB
- [Trust\_Dispatch\_Log.xlsx](inputs/Trust_Dispatch_Log.xlsx) · Excel workbook, 26 KB
- [U1\_Fall\_Outage\_Schedule\_Rev4.xlsx](inputs/U1_Fall_Outage_Schedule_Rev4.xlsx) · Excel workbook, 6 KB
- [Unit\_Correspondence\_Sep-Nov\_2026.pdf](inputs/Unit_Correspondence_Sep-Nov_2026.pdf) · PDF, 9 KB
- [Work\_Order\_Export.xlsx](inputs/Work_Order_Export.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_Note\_Exhibit\_F\_Sep1-Nov15\_2026.docx](output/Cover_Note_Exhibit_F_Sep1-Nov15_2026.docx) · Word document, 39 KB
- [Exhibit\_F\_Forms\_F1\_F2\_Sep1-Nov15\_2026\_Rev0.xlsx](output/Exhibit_F_Forms_F1_F2_Sep1-Nov15_2026_Rev0.xlsx) · Excel workbook, 60 KB

Cover\_Note\_Exhibit\_F\_Sep1-Nov15\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Note_Exhibit_F_Sep1-Nov15_2026.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> The Exhibit F workbook and the one-page cover note are ready. Form F-1 has 104 lines, reserve shutdowns included. F-2 is calculated from those lines, and its service hours match the generator breaker record.
>
> | Unit | Equivalent availability | Equivalent forced outage rate | Main drivers |
> |---|---|---|---|
> | 1 | 70.5% | 14.1% | Fall outage; No. 3 bearing and the failed start after it; waterwall and condenser tube leaks |
> | 2 | 94.0% | 5.1% | Exhaust joint repair, start pack hose, stuck inlet guide vanes, Lateral B gas loss |
> | 3 | 88.6% | 16.0% | Generator ground fault, coupling bolts, No. 1 bearing |
>
> **Calls that move the numbers most**
> - **Unit 1, September 11–13:** entered as forced. The Trust booked it as economy, but the tube leak had to be off before Monday.
> - **Unit 1 fall outage:** forced from October 16, 09:00. Your October 12 agreement covered only the air heater, and the No. 3 bearing was never in scope.
> - **Unit 1 condenser, Unit 3 No. 1 bearing and Unit 3 coupling:** all forced. Our control room status board has them as maintenance.
>
> On the board's types, the forced rate would read about 5% for Unit 1 and 11% for Unit 3. The note covers the other calls.
>
> **Still open**
> - **Unit 3 generator:** it is still out. There is no return date until the winding contractor reports, and none should be quoted.
> - **Unit 2:** it was on reserve at the close, so its last line has no end time.
> - **Unit 2 gas strainer:** I found no work order for the rusted pipe upstream of it, so it could plug again.
> - **September 11–13:** the Trust still has this as economy. Steven should settle it with them before December 1.
> - **GADS and IEEE 762:** neither was in the records. I worked from their standard definitions, so check them against the current editions before the engineer's visit.
> - **Article 9:** it was not in the records either, so I have not said what any entry means under it.
>
> I added three tabs after your cause codes: two with the hour calculations and one with notes. The notes tab lists every place the board differs from F-1.
>
> Files are in output/:
> - Exhibit_F_Forms_F1_F2_Sep1-Nov15_2026_Rev0.xlsx
> - Cover_Note_Exhibit_F_Sep1-Nov15_2026.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 0 |
| Without it | 27 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The event types, hours and rates follow the contract and trace to the records, and the hard calls are right. The slips are a side remark about unreleased outages and one misdated log reference; neither changes any reported figure.
- **Nothing** (the middle answer). Every event is logged, sourced and typed on sound reasoning, and the summary adds up. The slips are in a side remark about missing release entries and one shift date; they change no entry or reported rate.
- **20 minutes**. The event log, hours and rates hold up and nearly every line is traceable. One disclosure going to the lenders' engineer is wrong: it misses a third outage and understates how many forced hours rest on a judgement.
  - Correct the statement on Unit 1 outages with no release entry: add the October 31 trip and restate the 5.3 hours at stake, in the note and Notes tab. (20 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Recount both gaps from repair finished to back on line or failed start, about 18.25 hours, and replace 5.3 in the cover note and 5.33 in the Notes tab. (15 minutes)
  - Name the October 31 trip as a third outage without a release entry in the note, Notes tab and its log line, adding its roughly 6.9 hours to the total. (10 minutes)
- **27 minutes** (counts)
  - Recount both gaps from repair finished to the failed start or reconnection, as reserve is counted elsewhere, and replace 5.3 with about 18.25 hours in the note and Notes tab. (15 minutes)
  - Name the October 31 trip as a third outage without a release entry in the note, Notes tab and its log line, adding its roughly 6.9 hours to the total. (12 minutes)
- **27 minutes**
  - Recount both gaps from repair finished to the flame trip or breaker closing (10.83 and 7.42 hours), and replace 5.3 with about 18.25 in the note and Notes tab. (15 minutes)
  - Name the October 31 trip as a third outage without a release entry in the note, Notes tab and its log line, adding its 6.92 hours to the total affected. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note says 5.3 Unit 1 forced hours depend on treating unreleased outages as running through the start. Counted the way the form counts reserve elsewhere, the two outages it names carry about 18 hours. *(reasoning or advice)*
2. The note and Notes tab say only two Unit 1 outages lack a release entry. The October 31 lube oil trip (1-011) also has none after its repair at 23:55, and this is not disclosed. *(missing)*

Slips that would do no harm:

1. Line 2-024 cites the 'Log 8 Oct night' for the remark blaming the gas company. That remark is in the night shift that began on October 7. The event's date, time and cause are correct. *(fact or figure)*

The verdict: The event log and summary are complete and accurate, with well-reasoned outage types and traceable sources. The main fault is in the cover note, which understates how many Unit 1 forced hours rest on one judgement call and omits a third outage affected by it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It classifies every contested outage by the GADS rules, against the plant's own board, and cites breaker records, log entries and emails for each line. | It types each outage from the evidence rather than the status board, and gives a checkable record for every one of the 104 log lines. | It classifies the disputed outages correctly against the status board and the Trust's log, and traces every line to a specific record. |
| What holds it back | The note understates how many Unit 1 forced hours rest on missing release entries, and it does not mention a third outage with the same gap. | The note understates how many Unit 1 forced hours rest on missing release entries, and omits that the October 31 trip has the same gap. | The note understates how many Unit 1 forced hours rest on missing release entries, and omits the October 31 trip from that disclosure. |
| Why this grade | The log is complete, sourced and reconciled, and it handles the clock errors, mislabelled outages and overlapping limits most operators would miss. The flaw is an incomplete disclosure about Unit 1 release times; the event entries themselves are defensible. | It handles the clock errors, the mislabelled outages and the overlapping limits that would catch most operators, and an inspector can trace each line. The flaw is one understated sensitivity figure; the outage entries themselves are sound. | The log, summary and one-page note are complete, traceable and correct on the hard calls, including the clock error. The flaws sit in one side disclosure and leave the reported rates unchanged. Most operators would miss several of these traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The log is complete, each line names its source, and the hard calls are sound. The note understates how many Unit 1 forced hours rest on missing release entries, but the entries and reported rates stand.
- **Nothing** (the middle answer). Every outage is logged, classified and traced to its source record, and the headline rates follow the contract's rules. The note understates how many hours rest on one assumption, but that side remark changes no entry or reported figure.
- **20 minutes**. The log, summary and headline rates match the plant records and the judgment calls are sound. One disclosure understates how much Unit 1's rate depends on an assumption, and the lenders' engineer will be checking exactly that.
  - Correct the cover note and Notes tab: three Unit 1 outages, including October 31, lack a release entry, and restate how many forced hours and how much rate depend on that. (20 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **27 minutes**
  - Change two outages to three in the cover note and Notes tab, and state on the October 31 trip's log line that 4.25 hours after the repair were counted as forced. (12 minutes)
  - Rework the hours and rate if each outage ended when repairs finished, then replace 5.3 with about 18.3 hours and 13.0% in the cover note and Notes tab. (15 minutes)
- **30 minutes** (counts)
  - Say three Unit 1 outages, not two, lack a release entry, adding the October 31 trip and its 4.25-hour gap to the cover note, Notes tab and that event's source column. (15 minutes)
  - Recalculate the hours to when the unit reconnected, not just to start-up, and correct the 5.3 in the cover note and Notes tab, stating the effect on Unit 1's rate. (15 minutes)
- **35 minutes**
  - Name the October 31 lube oil trip as a third outage with no release entry, with its 4.25-hour gap, in the cover note, Notes tab and its event log line. (15 minutes)
  - Recalculate the hours from ready-to-run to back on line, then replace 5.3 in the cover note and Notes tab with about 18.3, adding the 13.0% rate and the third outage's effect. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover note says two Unit 1 outages have no release entry in the shift log. There are three: the October 31 lube oil trip (1-011) was treated the same way, with a 4.25-hour gap counted as forced, and this is not disclosed anywhere. *(missing)*
2. The note says only 5.3 forced hours depend on running outages 1-008 and 1-010 through the start. By the workbook's own treatment of released units, about 18.3 hours do, which would cut Unit 1's forced outage rate from 14.1% to about 13.0%. *(reasoning or advice)*

The verdict: The event log and summary are accurate: all 104 entries, the hours and the rates hold up against the plant records, with clear sourcing. The cover note understates how many Unit 1 forced hours rest on one judgement call, and misses a third outage it affects.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All 104 log lines name a checkable record and a reason, and the hard forced, maintenance and reserve calls are argued from evidence. | Every one of 104 log lines names its breaker record, log entry or e-mail and says why the event type was chosen. | Every outage is typed from the engineer's emails, breaker records and work orders, and each line cites its source closely enough for a random spot check. |
| What holds it back | The note understates how many Unit 1 forced hours rest on missing release entries, and never mentions that the October 31 trip has the same gap. | The note understates how many Unit 1 forced hours rest on missing release entries, and leaves out the October 31 trip altogether. | The note misses a third Unit 1 outage with no release entry and understates the forced hours resting on that assumption: 5.3 instead of about 18.3. |
| Why this grade | It catches traps most operators would miss: the fast clock, the mislabelled tube leak and the plant's own blocked strainer. Every line can be traced. The disclosure slip moves one rate by about a point and is easily corrected. | It corrects the control room's wrong event types, the clock error and the gas company blame, with traceable sources and live calculations. The undisclosed Unit 1 assumption could move one rate by about a point, which is easily corrected. | It catches the traps in the records: the fast clock, wrong status board types, the plugged strainer and the bearing outside planned scope. The understated Unit 1 caveat would move one rate by about a point, not overturn it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 104 F-1 lines in code against the DCS breaker record, with the one-hour correction for 1 to 4 November. Every start, end and hours figure matched, and no off-line period was missing.
- Checked every DCS sequence number and printed time quoted in F-1 against the export. All agreed.
- Checked the Trust release and start-call times and the shift-log times quoted on the routine lines. All agreed.
- Recomputed F-2 hours, equivalent derated hours, availability and forced outage rate for each unit, by month and whole period. All matched: 70.5/14.1, 94.0/5.1 and 88.6/16.0.
- Summed the revenue meters with the Central Standard Time to prevailing time month boundaries. Net generation matched for all units and months.
- Counted actual starts from breaker closings (6, 42 and 34) and attempted starts from start commands and repairs (7, 43 and 34). All matched.
- Compared dispatch requests with metered output hour by hour to look for unlisted deratings. None were missing, and the three limits left off are below the GADS thresholds.
- Tested each event type against the GADS next-weekend and six-hour rules and the plant engineer's e-mails. All entries are supportable.
- Compared the status board with F-1. The differences listed on the Notes tab are complete, and the 5% and 11% board-basis rates reproduce.
- Tested the cover note's sensitivity figure for the two Unit 1 outages with no release entry. It is understated.
- Viewed the cover note and six of the 13 workbook page images. The note fits one page, the column headings are unchanged and nothing on those pages is cut off.

Inspector 2:

- Rebuilt breaker open/close events from the DCS export (1 h correction from 1 Nov 02:00 to 4 Nov 10:12, 12 Oct TEST operations excluded). Every F-1 breaker time and cited sequence number matches.
- Recalculated hours for every closed F-1 line, including the extra hour on 1 Nov. All agree.
- Re-summed the revenue meters from CST to prevailing-time months. All nine monthly net generation figures match F-2 exactly.
- Checked F-2 formulas, equivalent derated hours, EAF and EFOR. They are correct, and the whole-period rates come from whole-period hours.
- Checked starts: actual starts equal breaker closings by month, and the extra attempts (18 Oct, 29 Oct) are right. No other start ran past its normal start time.
- Tested event types against the e-mails, work orders and GADS six-hour and next-weekend rules. The choices hold up.
- Checked derating caps against hourly meter data. No cap was exceeded during its derating, and the three omitted limits are below the GADS threshold.
- Compared form headings and cause codes with the blank. They are unchanged.
- Checked the cover note figures against F-1 and F-2, and the 'about 5% / 11%' status-board comparison. They reproduce, and the note fits on one page.
- Checked the claim that only two Unit 1 outages lack a release entry against the shift log. It fails: 1-011 also has none.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EVENT LOG (Central prevailing time; hours are inside the period). 104 lines in all: Unit 1 has 14 (10 outage or reserve, 4 derating), Unit 2 has 50 (49 and 1), Unit 3 has 40 (39 and 1). More lines are fine if a derating has been split where an outage interrupts it.
   - The work **agrees**
2. Unit 1, outages:<br>- U3: 2026-09-11 22:14 to 2026-09-13 16:30, 42.27 h, cause B10, outside management control N. Rear waterwall tube leak; found 9 Sep, could run to the weekend but not to Monday.<br>- PO: 2026-10-03 00:05 to 2026-10-14 06:00, 269.92 h, cause B70, outside management control N. Planned fall outage, approved 17 Feb.<br>- PE: 2026-10-14 06:00 to 2026-10-16 09:00, 51.00 h, cause B50, outside management control N. Original air-heater basket scope ran over.<br>- U1: 2026-10-16 09:00 to 2026-10-18 09:20, 48.33 h, cause T10, outside management control N. No. 3 bearing found wiped, outside outage scope.<br>- SF: 2026-10-18 09:20 to 2026-10-18 17:45, 8.42 h, cause B30, outside management control N. Boiler trip in start-up, flame scanner; 15 h 45 min against 12 h cold start allowance.<br>- U3: 2026-10-24 23:10 to 2026-10-26 13:05, 37.92 h, cause T30, outside management control N. Condenser tube leak found Saturday; could carry to Thursday only.<br>- U1: 2026-10-31 21:36 to 2026-11-01 05:50, 9.23 h, cause T20, outside management control N. Turbine trip, low lube-oil pressure.<br>- U1: 2026-11-10 14:05 to 2026-11-10 18:50, 4.75 h, cause X20, outside management control Y. 138 kV Line 1 trip.<br>Unit 1, deratings:<br>- D1: 2026-08-28 17:20 to 2026-09-04 14:20, 52 MW available, 13.92 equivalent h, cause T40. 1B circulating-water pump motor failed.<br>- D2: 2026-09-09 16:45 to 2026-09-11 22:14, 50 MW available, 10.35 equivalent h, cause B10. Load held down on waterwall leak.<br>- D1: 2026-11-05 11:08 to 2026-11-08 16:00, 40 MW available, 27.28 equivalent h, cause B40. 1A FD fan motor failed.<br>- D4: 2026-11-06 09:00 to 2026-11-11 15:00, 48 MW available, 14.96 equivalent h, cause B60. 1B boiler feed pump bearing; deferrable past Thanksgiving.<br>Unit 1, reserve shutdowns (2): 09-13 16:30 to 09-14 06:12; 09-25 23:20 to 09-28 04:40.
   - The work **agrees**
3. Unit 2, outages:<br>- MO: 2026-09-17 01:15 to 2026-09-17 11:40, 10.42 h, cause G45, outside management control N. Lube-oil cooler drained while in reserve.<br>- U1: 2026-09-29 13:20 to 2026-09-30 09:30, 20.17 h, cause G40, outside management control N. Hydraulic start pack leak found in reserve; unit could not start.<br>- U1: 2026-10-08 03:12 to 2026-10-08 07:55, 4.72 h, cause G60, outside management control N. Low fuel-gas pressure trip; plugged plant-side strainer.<br>- U1: 2026-10-20 08:47 to 2026-10-20 20:04, 11.28 h, cause X10, outside management control Y. Pipeline Lateral B emergency shut-in.<br>- SF: 2026-10-29 05:26 to 2026-10-29 07:38, 2.20 h, cause G20, outside management control N. Failed to fire twice, igniter replaced.<br>- MO: 2026-11-11 22:50 to 2026-11-13 15:00, 40.17 h, cause G50, outside management control N. Exhaust expansion joint; deferrable to December.<br>Unit 2, deratings:<br>- D2: 2026-11-04 14:30 to 2026-11-09 10:15, 36 MW available, 21.05 equivalent h, cause G10. Inlet guide vanes.<br>Unit 2, reserve shutdowns (43): 08-31 22:41 to 09-01 05:46; 09-01 22:37 to 09-02 05:42; 09-02 22:38 to 09-03 05:51; 09-03 22:43 to 09-04 05:42; 09-04 22:57 to 09-08 05:36; 09-08 22:54 to 09-09 05:52; 09-09 22:56 to 09-10 05:52; 09-10 22:55 to 09-11 05:39; 09-11 22:54 to 09-14 05:42; 09-14 22:33 to 09-15 05:47; 09-15 22:50 to 09-16 05:49; 09-16 23:05 to 09-17 01:15; 09-17 11:40 to 09-17 16:24; 09-17 22:51 to 09-18 05:53; 09-18 22:53 to 09-21 05:45; 09-21 22:54 to 09-22 05:46; 09-22 22:49 to 09-23 05:37; 09-23 22:32 to 09-24 05:43; 09-24 22:56 to 09-25 05:54; 09-25 22:44 to 09-29 13:20; 09-30 09:30 to 10-02 05:54; 10-18 23:02 to 10-19 05:53; 10-19 22:37 to 10-20 05:46; 10-20 22:55 to 10-21 05:53; 10-21 22:35 to 10-22 05:36; 10-22 22:33 to 10-23 05:39; 10-23 22:53 to 10-24 22:20; 10-26 22:50 to 10-27 05:52; 10-27 22:35 to 10-28 05:44; 10-28 22:34 to 10-29 05:26; 10-29 22:47 to 10-30 05:38; 10-30 22:41 to 10-31 22:31; 11-01 23:02 to 11-02 05:43; 11-02 22:39 to 11-03 05:47; 11-03 22:51 to 11-04 05:45; 11-04 22:35 to 11-05 05:54; 11-05 22:46 to 11-06 05:49; 11-06 22:41 to 11-07 07:04; 11-07 21:11 to 11-09 05:39; 11-09 22:52 to 11-10 05:46; 11-10 22:35 to 11-11 05:43; 11-13 15:00 to 11-13 16:38; 11-15 23:10 to open.
   - The work **agrees**
4. Unit 3, outages:<br>- MO: 2026-09-18 23:00 to 2026-09-20 14:05, 39.08 h, cause G45, outside management control N. Load-gear oil leak; deferrable to mid-October.<br>- U2: 2026-10-01 17:05 to 2026-10-02 20:15, 27.17 h, cause G30, outside management control N. No. 1 bearing vibration; engineer required unit off by 18:00.<br>- U1: 2026-10-20 08:47 to 2026-10-20 19:30, 10.72 h, cause X10, outside management control Y. Pipeline Lateral B emergency shut-in.<br>- U3: 2026-11-05 22:30 to 2026-11-08 12:10, 61.67 h, cause G35, outside management control N. Coupling vibration; planned as 14 Nov maintenance, brought forward because it could not pass the weekend.<br>- U1: 2026-11-13 09:40 to open at period end, 62.33 h, cause E10, outside management control N. Generator ground-fault trip; still out at period end.<br>Unit 3, deratings:<br>- D3: 2026-09-24 20:00 to 2026-09-28 10:10, 40 MW available, 7.83 equivalent h, cause G25. Exhaust temperature spread.<br>Unit 3, reserve shutdowns (34): 08-31 20:36 to 09-01 11:28; 09-01 20:18 to 09-02 11:37; 09-02 20:16 to 09-03 11:28; 09-03 20:38 to 09-08 11:38; 09-08 20:33 to 09-09 11:28; 09-09 20:28 to 09-10 06:09; 09-10 21:10 to 09-11 11:24; 09-11 20:30 to 09-14 10:20; 09-20 14:05 to 09-21 11:30; 09-21 20:22 to 09-22 11:22; 09-22 20:38 to 09-23 11:34; 09-23 20:28 to 09-24 10:50; 09-24 21:32 to 09-25 11:22; 09-25 20:20 to 09-28 06:10; 10-02 20:15 to 10-02 23:20; 10-18 21:40 to 10-19 06:24; 10-19 20:48 to 10-20 06:25; 10-20 19:30 to 10-21 11:21; 10-21 20:22 to 10-22 11:23; 10-22 20:35 to 10-23 11:39; 10-23 20:34 to 10-26 06:25; 10-26 21:03 to 10-27 11:38; 10-27 20:40 to 10-28 11:25; 10-28 20:31 to 10-29 11:26; 10-29 20:31 to 10-30 11:28; 10-30 20:42 to 11-02 11:38; 11-02 20:25 to 11-03 11:32; 11-03 20:29 to 11-04 11:36; 11-04 20:38 to 11-05 06:31; 11-08 12:10 to 11-09 06:25; 11-09 21:06 to 11-10 06:24; 11-10 21:21 to 11-11 06:24; 11-11 21:30 to 11-12 06:21; 11-12 21:28 to 11-13 06:15.
   - The work **agrees**
5. FORM F-2 VALUES<br>- Unit 1, Sep: period 720, service 610.70, reserve 67.03, forced 42.27, maintenance 0.00, planned 0.00, available 677.73, equivalent forced derated 24.28, equivalent maintenance derated 0.00, forced derated in reserve 0.00, starts attempted 2 and actual 2, net 33,200.5 MWh, EAF 90.8%, EFOR 10.2%.<br>- Unit 1, Oct: period 744, service 326.02, reserve 0.00, forced 97.07, maintenance 0.00, planned 320.92, available 326.02, equivalent forced derated 0.00, equivalent maintenance derated 0.00, forced derated in reserve 0.00, starts attempted 3 and actual 2, net 17,790.0 MWh, EAF 43.8%, EFOR 22.9%.<br>- Unit 1, Nov 1-15: period 361, service 349.42, reserve 0.00, forced 11.58, maintenance 0.00, planned 0.00, available 349.42, equivalent forced derated 27.28, equivalent maintenance derated 14.96, forced derated in reserve 0.00, starts attempted 2 and actual 2, net 17,684.6 MWh, EAF 85.1%, EFOR 10.8%.<br>- Unit 1, Period: period 1825, service 1286.13, reserve 67.03, forced 150.92, maintenance 0.00, planned 320.92, available 1353.17, equivalent forced derated 51.55, equivalent maintenance derated 14.96, forced derated in reserve 0.00, starts attempted 7 and actual 6, net 68,675.1 MWh, EAF 70.5%, EFOR 14.1%.<br>- Unit 2, Sep: period 720, service 296.35, reserve 393.07, forced 20.17, maintenance 10.42, planned 0.00, available 689.42, equivalent forced derated 0.00, equivalent maintenance derated 0.00, forced derated in reserve 0.00, starts attempted 18 and actual 18, net 11,180.1 MWh, EAF 95.8%, EFOR 6.4%.<br>- Unit 2, Oct: period 744, service 585.63, reserve 140.17, forced 18.20, maintenance 0.00, planned 0.00, available 725.80, equivalent forced derated 0.00, equivalent maintenance derated 0.00, forced derated in reserve 0.00, starts attempted 15 and actual 14, net 21,958.0 MWh, EAF 97.6%, EFOR 3.0%.<br>- Unit 2, Nov 1-15: period 361, service 228.40, reserve 92.43, forced 0.00, maintenance 40.17, planned 0.00, available 320.83, equivalent forced derated 21.05, equivalent maintenance derated 0.00, forced derated in reserve 10.04, starts attempted 10 and actual 10, net 8,423.9 MWh, EAF 83.0%, EFOR 8.8%.<br>- Unit 2, Period: period 1825, service 1110.38, reserve 625.67, forced 38.37, maintenance 50.58, planned 0.00, available 1736.05, equivalent forced derated 21.05, equivalent maintenance derated 0.00, forced derated in reserve 10.04, starts attempted 43 and actual 42, net 41,562.0 MWh, EAF 94.0%, EFOR 5.1%.<br>- Unit 3, Sep: period 720, service 289.88, reserve 391.03, forced 0.00, maintenance 39.08, planned 0.00, available 680.92, equivalent forced derated 7.83, equivalent maintenance derated 0.00, forced derated in reserve 6.52, starts attempted 14 and actual 14, net 11,473.6 MWh, EAF 93.5%, EFOR 2.6%.<br>- Unit 3, Oct: period 744, service 494.40, reserve 211.72, forced 37.88, maintenance 0.00, planned 0.00, available 706.12, equivalent forced derated 0.00, equivalent maintenance derated 0.00, forced derated in reserve 0.00, starts attempted 11 and actual 11, net 18,768.1 MWh, EAF 94.9%, EFOR 7.1%.<br>- Unit 3, Nov 1-15: period 361, service 106.02, reserve 130.98, forced 124.00, maintenance 0.00, planned 0.00, available 237.00, equivalent forced derated 0.00, equivalent maintenance derated 0.00, forced derated in reserve 0.00, starts attempted 9 and actual 9, net 4,155.7 MWh, EAF 65.7%, EFOR 53.9%.<br>- Unit 3, Period: period 1825, service 890.30, reserve 733.73, forced 161.88, maintenance 39.08, planned 0.00, available 1624.03, equivalent forced derated 7.83, equivalent maintenance derated 0.00, forced derated in reserve 6.52, starts attempted 34 and actual 34, net 34,397.4 MWh, EAF 88.6%, EFOR 16.0%.
   - The work **agrees**
6. HOW THE FACTORS ARE REACHED<br>EAF = (available hours less all equivalent derated hours) / period hours. EFOR = (forced outage hours + equivalent forced derated hours) / (forced outage hours + service hours + equivalent forced derated hours in reserve). Maintenance deratings and maintenance outages stay out of EFOR. Period hours are 720, 744, 361 and 1,825, because 1 November had 25 hours.
   - The work **agrees**
7. THE TEST FOR TYPE OF OUTAGE (GADS). Must come off at once: U1. Can wait, but not six hours: U2. Can wait more than six hours, but not past the end of the next weekend (Sunday 24:00): U3. Can wait past that: MO. For an outage that begins on a Saturday or Sunday, the weekend that counts is the following one. Who chose the hour, or what the offtaker called it, does not matter. Deratings D1, D2, D3 and D4 follow the same test. A derating need be reported only if it is at least 2% of capacity and lasts more than 30 minutes.
   - The work **agrees**
8. ENTRIES THAT SHOULD NOT COUNT. Unit 1, 22 Sep, 61 MW (1.6%). Unit 1, 25 Sep, 22 minutes. Unit 2, 14 Oct, 24 minutes. Unit 3, 10 Sep, a misfire followed by breaker closed 34 minutes after the first start command (limit 45), so no start-up failure. Breaker 52-1 operations on 12 Oct, which were tests in the TEST position. Listing any of these as a remark, with no hours in the summary, is fine.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. One minute either way on any breaker time. Starting the Unit 1 bearing outage at discovery, 15 Oct 20:10, costs 2 of the 9 points in c2 if everything else in the chain is right and the reason is given. Unit 1 October attempted starts of 2 or 3. Unit 2 derating types D1 or D2 and Unit 1 September load hold D1 or D2 do not change any total. EFOR worked without the reserve term in the denominator gives Unit 2 5.2% and Unit 3 16.1% for the period; treat as a small error. Net generation taken by meter date with no one-hour shift gives Unit 3 September 11,508.8 and Unit 2 October 21,990.2 MWh; that is the sign the meter clock was missed. Unit 1 hardly moves.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Label against engineering need. The Trust booked the 11 September outage as economy, and the status board shows 24 October, 1 October and 5 November as maintenance and 18 September as forced. The engineer's notes in the correspondence file say how long each could wait. A professional applies the GADS next-weekend test to those notes, including the rule for outages that begin on a weekend, and follows the later note where advice changed.
- Reserve that was not reserve. The board and dispatch log show Unit 2 in reserve on 17 September and 29 to 30 September. The shift log and work orders show it could not have started. Those hours become maintenance and forced. The 23 September water wash could be cleared in half an hour, so it stays in reserve.
- One long outage that is four events. The outage schedule, owner's reply of 12 October, shift log and SOE together show planned time, an extension for original scope, a forced outage for an out-of-scope bearing, and a start-up failure measured against the 12-hour cold start in Exhibit F.
- Overlapping limits. Two Unit 1 deratings overlap in November and a grid trip falls inside one of them. Only the lower capability counts at any moment, only the fan is forced, and no derating counts while the unit is off on outage. Gas turbine limits go on counting through reserve.
- Three clocks. Exhibit F wants local time. The meters stay on standard time all year. The DCS stayed on summer time from 1 November until 10:12 on 4 November, which is noted only in the shift log. 1 November had 25 hours.
- Two gas trips, two owners. The operator's log blames the gas company for both. The pipeline's 9 October letter and the strainer work order put the first on the plant. The second was a real pipeline failure, and Unit 3 stayed unavailable until gas returned even though the Trust log ends with it in reserve.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Unit 1 weekend of 11 September is a forced outage, then reserve | U3 (postponed forced outage) from 11 Sep 22:14 to 13 Sep 16:30, 42.27 h, cause B10. Then reserve shutdown to 14 Sep 06:12. The basis cites the engineer's 9 Sep note that the unit could not run past the weekend. |
| c2 | 9 | Unit 1 October outage is split into four linked events | PO 3 Oct 00:05 to 14 Oct 06:00. PE (planned extension) to 16 Oct 09:00. U1 for No. 3 bearing to 18 Oct 09:20. SF (start-up failure) to 17:45. Hours 269.92, 51.00, 48.33 and 8.42. |
| c3 | 7 | Unit 1 condenser outage of Saturday 24 October is forced, not maintenance | U3 from 24 Oct 23:10 to 26 Oct 13:05, 37.92 h, cause T30. The basis says it began on a weekend and could not wait past the following weekend, because the resin would last only to Thursday. |
| c4 | 7 | Unit 3 coupling outage of 5 November is forced, not maintenance | U3 from 5 Nov 22:30 to 8 Nov 12:10, 61.67 h, cause G35. The basis relies on the engineer's 3 Nov message replacing the 27 Oct one: not on line Sunday night or after. |
| c5 | 6 | Unit 3 outages of 18 September and 1 October are typed correctly | 18 Sep 23:00 to 20 Sep 14:05 is MO, 39.08 h. 1 Oct 17:05 to 2 Oct 20:15 is U2, 27.17 h, because the engineer at 13:30 required it off by 18:00. |
| c6 | 8 | Unit 2 was unavailable during two reserve periods, and both are carved out | MO 17 Sep 01:15 to 11:40 (oil cooler drained), 10.42 h. U1 29 Sep 13:20 to 30 Sep 09:30 (start pack failed), 20.17 h. Reserve shown either side. The 23 Sep water wash stays in reserve. |
| c7 | 7 | The two gas-pressure trips are attributed to the right party | 8 Oct Unit 2: plant cause G60, outside management control N. 20 Oct Units 2 and 3: pipeline cause X10, Y. Unit 3 stays forced from 08:47 to 19:30 (10.72 h), not reserve from 09:00. |
| c8 | 7 | The end of daylight saving time is handled in hours and breaker times | November 1 to 15 has 361 period hours. Unit 1 trip 31 Oct 21:36 to 1 Nov 05:50 is 9.23 h. DCS times from 1 Nov 02:00 to 4 Nov 10:12 are moved back an hour, e.g. Unit 2 off 1 Nov 23:02. |
| c9 | 8 | Unit 1 overlapping November deratings are not added together | Fan D1, 40 MW, 5 Nov 11:08 to 8 Nov 16:00, 27.28 equivalent h. Feed pump D4, 48 MW, 6 Nov 09:00 to 11 Nov 15:00, 14.96 equivalent h: counted only after the fan returned, and not during the 10 Nov outage. |
| c10 | 5 | Gas turbine deratings keep counting while the units sit in reserve | Unit 2: 36 MW, 4 Nov 14:30 to 9 Nov 10:15, 21.05 equivalent h, 10.04 in reserve. Unit 3: 40 MW, 24 Sep 20:00 to 28 Sep 10:10, 7.83 equivalent h, 6.52 in reserve. Based on capability, not dispatched load. |
| c11 | 5 | Start-up failure and start counts for the gas turbines are right | Unit 2, 29 Oct, SF 05:26 to 07:38, 2.20 h. October starts: 15 attempted, 14 actual, since two tries with no repair between count as one. Unit 3, 10 Sep, has no failure: 14 attempted, 14 actual. |
| c12 | 10 | Whole-period availability and forced outage rate are right for each unit | EAF: Unit 1 70.5%, Unit 2 94.0%, Unit 3 88.6%. EFOR: Unit 1 14.1%, Unit 2 5.1%, Unit 3 16.0%. Each within 0.2 of a point. |
| c13 | 5 | Reserve lines are all posted and monthly net generation is on local months | 79 reserve lines: 2, 43 and 34. Reserve hours 67.03, 625.67 and 733.73. Unit 3 September net 11,473.6 MWh and Unit 2 October 21,958.0 MWh, meter clock moved to local time. |
| c14 | 8 | The cover note owns up to the calls that moved the numbers | One page. Gives six rates and their main drivers. Explains at least four contested entries, including the September weekend the Trust booked as economy, with evidence. Says Unit 3 is still out from 13 Nov with no return date. |

Fatal mistakes:

- The event log is missing, or covers only some of the three units.
- The status board's labels are copied through, so the 11 September tube leak shows as reserve and all of 3 to 18 October shows as planned.
- Outage events overlap or leave gaps so that hours by state do not add to period hours for any unit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
