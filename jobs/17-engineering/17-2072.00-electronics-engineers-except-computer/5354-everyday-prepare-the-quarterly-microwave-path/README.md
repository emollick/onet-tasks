# Prepare the quarterly microwave path performance report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 5354

> **O\*NET task:** Prepare, review, or maintain maintenance schedules, design documentation, or operational reports or charts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a quarter of radio link monitoring data and outage tickets into a formal performance report, with supporting workbook, for the utilities that share the network. |
|:---|:---|
| Employer (invented) | Piedmont Relay Cooperative, Inc., Atlanta, GA |
| To hand over | Word report with charts and supporting Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#network-engineering** | Tuesday, April 7, 2026
>
> **Edward Hollis** 8:42 AM  
> Q1 path performance report is yours this time. Andrea did Q4 and has moved to the relicensing work. It goes to Alice Garza's Member Communications Committee for the April 16 meeting. I want it by noon Friday so I can review it before it goes out.
>
> **Edward Hollis** 8:44 AM  
> Two files:
> 1. The report, Word, PRC-QPR-2026-Q1. All sections and figures in PRC-ENG-014 Rev 3, same layout as Andrea's Q4.
> 2. The Excel workbook behind it. Every number in the report has to trace to a cell in there.
>
> **Rosa Moretti** 8:51 AM  
> NMS export and NOC ticket log are in the folder. Feb 17 is flagged invalid on all paths, that was our server migration. The alarm receiver was up all day and nothing dropped.
>
> **Edward Hollis** 8:55 AM  
> P07 got its new dishes on Feb 11 and 12. Reggie's completion report is in the folder. Rev F of the data sheet still shows the old ones, so work out the new design RSL yourself and show P07 before and after. I'll issue Rev G, just give me the number.
>
> **Edward Hollis** 8:58 AM  
> Night two ran past its window. The overrun counts against us. Don't soften it.
>
> **Edward Hollis** 9:03 AM  
> Rosa's people passed us RSL warnings on P02 and P04 and nobody has picked them up. For both, I want to know what the data say is wrong and which end to send Reggie to, or that the data can't tell us. He and Joshua Walker are your owners for field work.
>
> **Edward Hollis** 9:06 AM  
> Give a status on each of Andrea's five open items, by number. The committee reads the summary and Table 1 and not much else, so a missed objective goes in the first lines. Four decimals on availability. 99.994 is not "about 99.995".

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NMS\_PM24h\_2026-01-01\_2026-03-31.csv](inputs/NMS_PM24h_2026-01-01_2026-03-31.csv) · CSV table, 133 KB
- [NOC\_Ticket\_Log\_2026Q1.xlsx](inputs/NOC_Ticket_Log_2026Q1.xlsx) · Excel workbook, 9 KB
- [P07\_Antenna\_Change\_Completion\_Report.pdf](inputs/P07_Antenna_Change_Completion_Report.pdf) · PDF, 4 KB
- [PRC-ENG-003\_Path\_Data\_Sheet\_RevF.xlsx](inputs/PRC-ENG-003_Path_Data_Sheet_RevF.xlsx) · Excel workbook, 13 KB
- [PRC-ENG-014\_Rev3\_Quarterly\_Report\_Standard.pdf](inputs/PRC-ENG-014_Rev3_Quarterly_Report_Standard.pdf) · PDF, 6 KB
- [PRC-QPR-2025-Q4\_Path\_Performance\_Report.docx](inputs/PRC-QPR-2025-Q4_Path_Performance_Report.docx) · Word document, 177 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PRC-QPR-2026-Q1\_Path\_Performance\_Report.docx](output/PRC-QPR-2026-Q1_Path_Performance_Report.docx) · Word document, 385 KB
- [PRC-QPR-2026-Q1\_Workbook.xlsx](output/PRC-QPR-2026-Q1_Workbook.xlsx) · Excel workbook, 259 KB

PRC-QPR-2026-Q1\_Path\_Performance\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PRC-QPR-2026-Q1_Path_Performance_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PRC-QPR-2026-Q1_Path_Performance_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Edward, the Q1 report and its workbook are ready for your review. The report follows PRC-ENG-014 Rev 3 and Andrea's layout. The workbook's Trace sheet ties the figures in the text to their cells.
>
> **Missed objectives (first lines of the summary)**
>
> | Path | Result | Objective | Cause |
> |---|---|---|---|
> | P10 | 99.9804% | 99.990% | The modem card at Griffin (GRF) failed on Mar 22, for 5,838 s. The spare had been in the shop since Feb 9. |
> | P07 | 99.9880% | 99.995% | The 2,280 s overrun on night two. Without it the path would have met. |
> | P02, Austell (AUS) receiver | SESR 2.7E-05 | 2.0E-05 | The Dallas (DAL) transmitter is failing. |
>
> P07 and P10 can't meet the objective again until the Q1 2027 report, because Q1 2026 alone uses more than a year's allowance on each.
>
> **Rev G:** the new P07 design RSL is **-37.9 dBm** (it was -42.8), and the design fade margin is 32.6 dB. Measured levels are within 1 dB of that at both ends.
>
> **RSL warnings**
> - **P02: send Reggie to Dallas, not Austell.** The alarm shows at Austell, but the Dallas transmitter has lost 4.9 dB since Feb 9 and Austell's level fell by the same amount. The other direction hasn't changed. On that trend the daily level would have passed the 30 dB margin point about Apr 8, so ask Rosa for a current reading.
> - **P04: the data can't tell us which end.** Both directions lost about 4 dB on Jan 26 and both transmitters are steady. The likely cause is a dish or line fault at one end, so I've proposed one visit with both ends staffed.
>
> **Andrea's items:** 1 to 4 are closed, with item 2 closed 22 days late. Item 5, the McDonough (MCD) battery string, is still open, and I found no order or delivery date for it.
>
> **Before it goes out**
> 1. Fill in the "Prepared by" name and your approval date; both are in brackets.
> 2. Confirm the owners and target dates on new items 6 to 11. They are my proposals, including Apr 17 for P02, Apr 30 for P04 and Apr 30 for your Rev G.
> 3. Check you're comfortable with what members will read. The report says the P10 spare sat unfitted, the Canton (CAN) battery disconnect was left open, and the P04 warning dates from Jan 26 with no work started.
> 4. Fade causes are my judgment, because the NOC uses one code for rain and multipath. Section 2 gives the basis.
>
> I added two things Andrea's report didn't have: Table 5a for P07 before and after, and Table 9 for the new items.
>
> Files are in /work/output:
> - PRC-QPR-2026-Q1_Path_Performance_Report.docx
> - PRC-QPR-2026-Q1_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main figures match the source records, missed targets come first, and both faults are correctly diagnosed. The one slip, 1.5 instead of 1.6 in a side remark, changes no result or decision. Name and approval date get filled at sign-off.
- **Nothing** (counts). The main figures match the source records, missed targets come first, and the fault advice is sound. The one confirmed slip, 1.5 instead of 1.6, changes no conclusion. Name and approval date get filled in at sign-off.
- **Nothing**. The main figures match the source records, missed targets come first, and both fault questions are answered soundly. The one confirmed slip, 1.5 instead of 1.6, changes no conclusion. Name and approval date get filled in at sign-off.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report says that without five bad days in March, Austell's error ratio would have been 1.5E-05. The sum removes those days' errors but still counts their time. Leaving the days out fully gives 1.6E-05, which still meets the 2.0E-05 limit. *(fact or figure)*

The verdict: The report puts both missed availability objectives first, gets the main figures right, and sends the P02 crew to the correct end, Dallas. It says honestly that the P04 data cannot show which end is at fault. The only flaw is one harmless side figure.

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
| What it does best | It diagnoses both unclaimed warnings correctly: send the crew to Dallas for P02, and admit the data cannot pick an end for P04. | It diagnoses both warned paths correctly: send the crew to Dallas for P02, and the data cannot say which end for P04. | It puts the missed objectives first and correctly sends the crew to Dallas for P02, while admitting the data cannot locate the P04 fault. |
| What holds it back | The diagnostic tables are dense for a lay committee, and the preparer's name is left as a placeholder. | The diagnostic text in the watch list is packed into dense table cells, and the preparer's name is left as a placeholder. | Watch-list reasoning is packed into dense table cells, and the preparer name is left as a blank placeholder. |
| Why this grade | Missed targets come first and are stated bluntly, the figures hold up, and every number traces to a live workbook. Field crews get clear, evidence-based directions. The only confirmed error is a harmless rounding-level slip. | Missed targets come first and the maintenance overrun is stated bluntly. Fault findings are sound, and every figure traces to a live workbook with checks. The one confirmed slip is trivial. Most engineers would leave more gaps. | Every requested section, figure and status is there, and the numbers hold up and trace to live workbook cells. The fault findings are sound and the overrun is stated bluntly. Only a harmless rounding-level slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Availability, error and signal figures match the source records, missed targets come first, and both fault calls fit the data. Two correct dates missing from the cross-reference sheet change nothing. Name and approval date get filled at sign-off.
- **Nothing** (counts). The figures I recalculated from the raw records match. Missed targets come first, and both signal warnings get a clear, supported answer. Two correct dates missing from a cross-reference sheet change nothing; name and approval date are filled at sign-off.
- **Nothing**. The figures I recalculated from the raw network data match the report. Missed targets come first, and both fault warnings get clear answers. Two correct dates missing from a cross-reference list change nothing; name and approval date are routine sign-off.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Trace sheet says it lists every number quoted in the report text. It omits the 9 February start of the Dallas transmitter's decline and the five March days of one-way errors. The dates are correct and appear in labels on another sheet. *(missing)*

The verdict: The report is accurate and ready for review: both missed objectives lead the summary, the figures match the source data, and the fault advice for the two warned paths is sound. The only flaw is a few correct dates missing from the workbook's tracing list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It pins the P02 fault on the Dallas transmitter with clear evidence, and says plainly that the data cannot show which end of P04 failed. | It correctly sends the crew to Dallas for P02, says plainly the data cannot locate the P04 fault, and backs both with evidence. | It correctly sends the crew to Dallas for P02, says plainly that the P04 data cannot pick an end, and backs both with figures. |
| What holds it back | The workbook's trace sheet claims to list every number in the text but omits a few dates, and some watch-list cells are dense. | The watch list packs dense technical paragraphs into narrow table cells, and the number-tracing sheet omits a couple of dates it claims to cover. | Some watch-list table cells are dense, and the trace sheet omits a couple of dates it claims to cover. |
| Why this grade | Every required section is there, the figures hold up, and missed targets lead without softening. It tells the manager where to send crews and why. Most experienced engineers would slip on at least one of these points. | Missed targets come first and unsoftened, the figures hold up, both signal faults are diagnosed soundly, and nearly every number traces to a live workbook. Most professionals would slip somewhere among these rules and traps. | Figures I recomputed from the raw data matched. Missed targets come first and the overrun is stated bluntly. Both fault questions are answered soundly, and the workbook uses live formulas. The manager could send it after filling in names and dates. |

<details>
<summary>1 report that did not hold when checked</summary>

- The summary says the new dishes raised the fade margin "from 26.90 dB to 31.65 dB at the weaker end". This pairs two different measures. 26.90 dB is the median for the whole period before the change. 31.65 dB is the last-14-day median. On the same basis the rise is 26.90 to 31.80 dB.
  - Dropped: Q4's published last-14-day margin at Buford was also 26.90 dB (held in Other\_Facts B14), so 26.90 to 31.65 is like for like under standard 5.2.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed gross, excluded and net UAS for all ten paths from the NMS CSV: every figure in Table 1 matches, including P07 41,981 / 39,565 / 2,416 s
- Recomputed rolling UAS and availability from Q2 2025 to Q1 2026: P07 99.9880% and P10 99.9804% missed, the other eight met; all match to four decimals
- P07 overrun from ticket times (11:00:00 to 11:38:00) is 2,280 s and P07 without it is 1,519 s; both correct
- Recomputed ES, SES and SESR for all 20 receivers over valid days: all match, and only P02 at AUS misses (2.68E-05)
- Recomputed quarter and last-14-day median RSL, deviation and fade margin with 17 Feb left out: all rows in Table 5 match
- P07 new design RSL by the data sheet method is -37.89, so -37.9 dBm; the before and after medians in Table 5a match
- P02 diagnosis: DAL transmit power fell 25.1 to 20.2 dBm and AUS RSL fell 4.9 dB, while the other direction stayed flat; sending the crew to DAL is right
- P02 one-way SES: 90 s on 11, 20, 25, 28 and 30 March with none at DAL; confirmed
- P04 diagnosis: about 4 dB lost both ways on 26 Jan, transmitters steady, P03 and P05 did not step; 'cannot tell which end' is right
- Watch list criteria (a) to (d) applied to all paths: P02, P04, P07 and P10 is the correct list
- Outage register, causes, ring coincidence (P04 and P05, 701 s) and Q4 open items 1 to 5 checked against the ticket log: all agree
- Workbook recalculated in LibreOffice: no changed values and no errors; NMS\_Data matches the CSV in all 1,800 rows
- Looked at all eight report pages and Figures 1 to 3c: legible and consistent with the tables
- Compared the Trace sheet with the report text: a few quoted dates have no entry

Inspector 2:

- Recomputed gross, excluded, net and rolling UAS and availability for all 10 paths from the NMS export and ticket times: Tables 1 and 2 match, including P07 at 99.9880% and P10 at 99.9804%
- P07 overrun from ticket times, 11:00:00 to 11:38:00 = 2,280 s: correct, and counted against the path
- ES, SES and SESR for all 20 receivers on the 89 valid days: Table 4 matches. P02 at AUS is 2.68E-05, missed
- Quarter and last-14-day RSL medians, deviations and fade margins: Table 5 and Table 5a match
- P07 new design RSL by the data sheet method: -37.89, rounded to -37.9 dBm, correct
- P02 diagnosis: DAL Tx fell from 25.1 to 20.2 dBm from 9 Feb, AUS RSL fell 4.9 dB, reverse direction unchanged. Sending the crew to DAL is right
- P04 diagnosis: equal step of about 4 dB both ways on 26 Jan, transmitters steady, P03 and P05 did not step. 'Cannot tell which end' is right
- Cause assignment, ring coincidence (P04 and P05, 701 s, CAN) and outage register checked against the ticket log: correct
- Status of the five Q4 open items checked against tickets: correct, including item 2 closed 22 days late
- Watch list criteria (a) to (d) applied to all paths: P02, P04, P07 and P10 is correct
- Workbook NMS\_Data, Tickets and Paths inputs compared cell by cell with the source files: no differences. Formulas are live, no error values, all checks read OK
- All report page images viewed: figures are legible and agree with the tables. Summary is under half a page with the misses first

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. P07 (Buford-Norcross) misses its 99.995% objective. Gross UAS 41,981 s less 39,565 s inside the MOP windows leaves 2,416 s net for Q1 (99.9689%). Of that, 2,280 s is the 11:00:00 to 11:38:00 overrun on 12 Feb and 136 s is rain (48 s on 10 Jan, 88 s on 15 Mar). Rolling four quarters: 588 + 731 + 64 + 2,416 = 3,799 s against 1,577 s allowed, 99.9880%. Without the overrun it would have been 1,519 s and met.
   - The work **agrees**
2. P10 (McDonough-Griffin) misses its 99.990% objective. The Griffin modem card failure on 22 Mar gave 5,838 s (Q1 99.9249%). Rolling: 0 + 0 + 342 + 5,838 = 6,180 s against 3,154 s allowed, 99.9804%. It was the same card as Q4 open item 2, with a spare in the shop since 9 Feb and a 28 Feb target.
   - The work **agrees**
3. The other eight paths meet their objectives. Q1 net / rolling UAS in seconds: P01 64 / 863, P02 212 / 1,168, P03 0 / 0, P04 702 / 820, P05 701 / 765, P06 0 / 41, P08 110 / 1,000, P09 207 / 822. Excluded planned firmware time is P01 118, P02 124, P08 112. Rolling totals drop Q1 2025 and add Q1 2026.
   - The work **agrees**
4. Net UAS by cause: equipment P10 5,838 s; power P04 702 s and P05 701 s; rain P01 64, P02 212, P07 136, P08 110 (73 + 37 unticketed on 4 Mar); multipath P09 207 (166 + 41 unticketed on 19 Mar); maintenance overrun P07 2,280 s; unresolved 0. Rain falls on the 11 GHz paths, multipath on the 25.78 mile 6 GHz path in clear, calm, foggy air.
   - The work **agrees**
5. P07 design RSL after the antenna change is -37.9 dBm: 23.0 + 43.7 + 43.7 - 142.46 FSPL (11.140 GHz, 17.67 mi) - 2.5 - 2.8 - 0.53. The old figure is -42.8 dBm. Quarter medians are BUF -43.6 before and -38.7 after, NOR -43.3 before and -38.5 after (11 and 12 Feb left out). Last-14-day fade margin is 31.65 dB at BUF and 31.95 dB at NOR, so the 30 dB minimum is now met.
   - The work **agrees**
6. P02 is on watch for criteria (a) and (d). The AUS receiver's last-14-day median is -39.15 dBm, 4.45 dB below design, with 206 SES and SESR 2.7E-05 against 2.0E-05. DAL transmit power slid from about 25.1 to 20.2 dBm from about 6 Feb and AUS RSL fell with it, while DAL receive level stayed normal. That points to a failing transmitter at Dallas and rules out antennas and line. Send the crew to DAL.
   - The work **agrees**
7. P04 is on watch for criteria (a) and (b). Both receivers stepped down about 4.3 dB on 26 Jan with the 61 mph gust at Canton and did not recover. Last-14-day deviation is -4.3 dB at CAR and -4.5 dB at CAN, with fade margins of 29.8 and 29.6 dB. Transmit powers are unchanged, so the loss is common to both directions: most likely a dish moved off azimuth, or possibly feed or line damage. RSL alone cannot say which end; the wind record makes Canton the first place to look.
   - The work **agrees**
8. Ring coincidence: P04 and P05 were down together on 24 Feb from 14:22:10 to 14:33:51 UTC (about 701 s), cutting off Canton. Q4 open items: 1 closed (P07 dishes, 12 Feb), 2 closed late after the failure (card fitted 22 Mar), 3 closed (Dallas dehydrator, 14 Jan), 4 closed (Canton rectifiers, 25 Feb, after the outage), 5 still open (McDonough battery string B, target 30 Jun 2026).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
