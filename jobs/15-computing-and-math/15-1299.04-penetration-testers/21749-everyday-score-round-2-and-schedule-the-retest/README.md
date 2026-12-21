# Score Round 2 and schedule the retest

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21749

> **O\*NET task:** Develop and execute tests that simulate the techniques of known cyber threat actors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Score a credit union's completed ransomware-simulation exercise against its security alerts, compare it with September, and schedule the January retest. |
|:---|:---|
| Employer (invented) | Ocotillo Assurance Group, Phoenix, AZ (client: Palo Brea Credit Union) |
| To hand over | Excel scorecard workbook (three sheets) and ATT&CK Navigator layer (.json) |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 10) |
| Left for a person after the AI | **15 minutes**, so 97.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Perkins, Director of Information Security, Palo Brea Credit Union  
> **To:** Kelly Robinson <kelly.robinson@ocotilloassurance.com>  
> **Date:** Monday, December 7, 2026, 8:12 AM  
> **Subject:** Round 2 scorecard and January retest (OAG-26-0318)
>
> Kelly,
>
> Round 2 wrapped Thursday. I need it scored and the January retest laid out. Please send by end of day Thursday, December 10:
>
> 1. **Round 2 scorecard (.xlsx).** Same layout as your September one: Case scores and Summary. All 38 cases, scored by section 5 of the test plan. On the Summary, show the change from Round 1 by tactic and overall. Add the retest run sheet as a third sheet, per section 7, fitted to the windows in our change record.
> 2. **ATT&CK Navigator layer (.json)** for Round 2, same conventions as the Round 1 file.
>
> Attached:
>
> - Test plan v1.2
> - Jin and Adam's execution log
> - EDR and SIEM exports for December 1-3. Jesse Little pulled these for the whole network, so our everyday traffic is in there too.
> - SOC tickets for the same days
> - Your Round 1 scorecard and layer
> - CHG0020417, the approved January change
>
> Use the note column for anything my team needs to know about a case, especially where we slipped from September. Jesse will tune rules from the case rows, so put the alert and ticket IDs in. Stephanie Hunter takes the Summary to the risk committee on the 15th, so that sheet has to print cleanly on one page.
>
> No separate write-up needed.
>
> Debra Perkins  
> Palo Brea Credit Union, Phoenix

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG0020417\_January\_retest.pdf](inputs/CHG0020417_January_retest.pdf) · PDF, 3 KB
- [EDR\_detections\_Dec1-3.csv](inputs/EDR_detections_Dec1-3.csv) · CSV table, 8 KB
- [PBCU\_Purple\_Team\_Test\_Plan\_v1.2.docx](inputs/PBCU_Purple_Team_Test_Plan_v1.2.docx) · Word document, 40 KB
- [R1\_navigator\_layer.json](inputs/R1_navigator_layer.json) · JSON data, 9 KB
- [R1\_scorecard\_Sept2026.xlsx](inputs/R1_scorecard_Sept2026.xlsx) · Excel workbook, 14 KB
- [R2\_execution\_log.csv](inputs/R2_execution_log.csv) · CSV table, 6 KB
- [SIEM\_events\_Dec1-3.csv](inputs/SIEM_events_Dec1-3.csv) · CSV table, 15 KB
- [SOC\_tickets\_Dec1-3.xlsx](inputs/SOC_tickets_Dec1-3.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [R2\_navigator\_layer.json](output/R2_navigator_layer.json) · JSON data, 9 KB
- [R2\_scorecard\_Dec2026.xlsx](output/R2_scorecard_Dec2026.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Debra,
>
> I've scored Round 2 and laid out the January retest. The scorecard workbook has the retest run sheet as its third sheet, and the Navigator layer is a separate file. The Summary prints on one landscape page for Stephanie.
>
> **Result:** Round 2 scored 58.6%, up 21.6 points from 36.9% in September. On the 36 cases run in both rounds, it went from 36.1% to 58.3%, up 22.2 points.
>
> | | Blocked | Alerted | Logged | None | Not run |
> |---|---|---|---|---|---|
> | Round 2 | 8 | 17 | 7 | 5 | 1 |
> | Round 1 | 4 | 10 | 9 | 14 | 1 |
>
> **Where you slipped from September**
> - **PB-19, LSASS memory (Blocked to Alerted):** EDR saw the read but didn't stop it. The later quarantine was cleanup after the case ended, so it isn't a block.
> - **PB-17, Rundll32 (Logged to None):** The simulator was the same as in September, but this time it left no record.
> - **Triage on PB-10, PB-12 and PB-27:** All three met the target in September and missed it this time. PB-10 and PB-12 were acknowledged late. PB-27 was closed as a vendor scan, but it came from our test workstation.
>
> PB-25 also alerted, but no ticket was opened.
>
> **Retest:** 14 cases fit your approved windows, finishing Wednesday, January 13 at 15:25.
> - **WS-T02:** Seven of the 14 cases use it. Please have someone confirm its EDR sensor, policy and log forwarding after the reimage, before 13:00 Tuesday.
> - **PB-18 and PB-36:** Both alerts come from hourly jobs, at 47 and 62 minutes. They are unlikely to meet the 30-minute limit in January unless those rules run more often.
>
> **Additions to the September layout:** I added two columns to the right of the notes with the Round 1 results, which feed the change figures. For Logged cases, the Alert ID column now holds the record behind the score, so Jesse has something to tune from.
>
> **Question for you**
> - Do you want to keep strict case-number order in the retest? I did, as the plan says, so Tuesday morning is unused: PB-03 goes first and needs WS-T02, which isn't back until 13:00. The catch is little room for re-runs, and Round 2 needed two. Moving PB-06, PB-17 and PB-18 to Tuesday morning would free up time, but it departs from the plan's order, so it's your call.
>
> Files are in output/:
> - R2_scorecard_Dec2026.xlsx
> - R2_navigator_layer.json

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The scores, timings and ticket links I checked match the logs and follow the agreed rules. The January schedule fits every approved window and condition, the summary prints on one page, and the map file matches September's format.
- **Nothing** (counts). All 38 scores agree with the logs, alerts and tickets. The change figures add up, the summary prints on one page, and the January schedule respects every condition in the approved change.
- **Nothing**. All 38 scores, times and ticket references match the source records. The committee summary fits one page, the January schedule respects every approved window and condition, and the map file agrees with the scorecard.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 38 cases are scored correctly against the logs, the changes from September are right, and the January schedule meets every condition in the change record. The technique map matches the scores and the Summary prints on one page. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Scores all 38 cases correctly through tricky evidence, such as late quarantine, voided runs and a false-positive closure, with IDs and useful notes for tuning. | All 38 cases are scored correctly through the traps: voided runs, late alerts, a cleanup quarantine posing as a block, and a wrongly closed ticket. | It scores all 38 cases correctly, including the late quarantine, hourly-job alerts and voided runs, and gives the evidence IDs and reasons in each row. |
| What holds it back | The Summary reads as plain tables and dense footnotes, omits the triage slips, and the case sheet prints very small. | The case sheet prints in tiny type across 17 columns, and the one-page Summary carries two similar sets of change figures that a committee may find confusing. | The case sheet prints very small, and the Summary lists tactic figures without telling the risk committee plainly what most needs attention. |
| Why this grade | Every score, timing and retest slot I checked holds up against the logs and change record. It avoids traps many professionals would hit, explains each slip, and the one-page summary is ready for the committee. | The scores, timings and comparison with September match the raw logs, and the January schedule meets every change condition. Notes tell the security team what slipped and why. Most professionals would miss at least one trap. | The scores, timings and comparisons with September hold up against the logs. The January schedule meets every change-record condition, and slipped cases are clearly explained. Most professionals would miss at least one of the traps in this data. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Scores, alert times and changes from September match the logs, the retest fits the approved windows, and the committee page prints on one sheet. One remark about a slow hourly alert is overstated but changes no score or slot.
- **Nothing** (the middle answer). Scores, alert and ticket references, changes from September and retest times match the source records and rules. The Summary prints on one page. The overstated remark about one slow alert doesn't alter the schedule or pass rule.
- **Nothing**. All 38 scores, timings and ticket references match the source records. The summary prints on one page and the retest fits the approved windows. One overconfident remark about a slow alert changes neither the schedule nor the pass test.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Correct the PB-36 wording in the retest sheet and message: the 15:05 slot could pass by lucky timing, so start just after the hourly run or require proof the rule changed.
- **15 minutes** (counts). Reword the PB-36 pass condition and the message: the 15:05 slot could pass by timing alone, so confirm the job's schedule and count a pass only if the rule runs more often.
- **20 minutes**. Correct the PB-36 pass condition and message: hourly timing alone could produce a pass. Start around 15:35 instead, or require proof the job runs more often, and update times.

### Confirmed mistakes

Mistakes that matter:

1. The retest sheet says the hourly alert job is too slow for PB-36 (file transfer out) to pass, and the message calls a pass unlikely. If December's timing holds, the 15:05 slot would alert in about 23 minutes, so a pass could be luck, not a fix. *(reasoning or advice)*

The verdict: The scoring, round-to-round changes, timing figures, technique map and retest schedule all match the source records and the approved windows. One retest note is wrong: it says PB-36 cannot pass on an hourly job, when its slot could pass by lucky timing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 38 cases are scored correctly through the traps in the data: late alerts, voided runs, a cleanup that looks like a block, and a misclosed ticket. | All 38 cases are scored correctly through the traps: voided runs, late quarantine, late hourly alerts, and a ticket wrongly closed as a vendor scan. | All 38 cases match the raw exports and scoring rules, including late alerts, voided runs, after-the-fact cleanup and a ticket wrongly closed as a vendor scan. |
| What holds it back | It says the hourly alert job is too slow for PB-36 to pass, though the 15:05 slot could produce a lucky pass. | It says the hourly job is too slow for PB-36 to pass, missing that the planned slot could pass by lucky timing. | It says PB-36 cannot pass on the hourly job, yet its 15:05 slot could pass by lucky timing and look like a fix. |
| Why this grade | Scores, changes from September and the map file match the source records. The retest schedule obeys every restriction, and slips are clearly explained. One wrong prediction about a single retest case does little harm. | Scores, timings and changes match the logs, the retest fits every approved window, and the Summary prints on one page. The one real error is a timing caution on a single retest case, which is easily corrected. | The scores, comparisons and schedule hold up against the source records and the client's change limits, and the notes flag every slip. One wrong prediction about a single retest case needs a small correction. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rescored all 37 run cases and the one Not run case from the execution log, EDR and SIEM exports (UTC to MST) and tickets: all outcomes and points match.
- Recalculated minutes to alert, minutes to triage, 15-minute flags and triage-met flags for all 24 timed cases: all match to one decimal.
- Checked the traps: the void runs of PB-05 and PB-28, the late quarantine on PB-19, the hourly alert falling after PB-17, the false-positive close on PB-27, the missing ticket on PB-25 and the duplicate ticket on PB-29. All handled correctly.
- Compared the Round 1 columns with the September workbook: outcomes and points are identical for all 38 cases.
- Recalculated the Summary: 65 points, 58.6% against 36.9%, like-for-like 58.3% against 36.1%, 19 up, 15 the same, 2 down, median 2.8 min, 91.7% and 83.3%. All correct.
- Retest selection: the same 14 cases result from the section 7 rule.
- Retest schedule: planned minutes, 15-minute gaps, windows, DC02 hours with PB-22 last, WS-T02 release and FS-T01 backup hour are all met.
- Navigator layer: 38 entries. Scores, colors, comments, tactics and metadata follow the Round 1 conventions, and PB-22 carries no score.
- Page setup and page images: the Summary prints on one landscape page with nothing cut off.
- Checked the statement that the hourly job is too slow for PB-36 against the job time in the SIEM export: it does not hold for the planned slot.

Inspector 2:

- Scored all 38 cases independently from the execution log, EDR, SIEM and tickets (UTC to MST): every outcome matches (8 Blocked, 17 Alerted, 7 Logged, 5 None, 1 Not run; 65 points)
- Checked the traps: voided runs for PB-05 and PB-28, the late LSASS quarantine (PB-19, not PB-14), hourly-job alerts for PB-18 and PB-36, and the Low-severity mail block on PB-01. All handled per section 5
- Recalculated minutes to alert, minutes to triage, the 15-minute flag and triage met for the 24 timed cases: all match, including PB-10, PB-12, PB-25 and PB-27 as not met
- Checked alert, ticket and SIEM-copy IDs in the case rows and notes against the exports: all correct
- Traced the Summary formulas and recalculated by tactic and overall: 58.6% against 36.9%, and 58.3% against 36.1% on the 36 common cases, are correct. Median 2.8 min, 91.7% and 83.3% are also correct
- Checked the count of 19 higher, 15 same and 2 lower, and the Round 1 figures (10.3 min, 10/14, 8/14): correct
- Rebuilt the retest list and schedule: the 14 cases, planned minutes, 15-minute gaps, windows, DC02 hours and order, WS-T02 release and FS-T01 backup hour are all respected
- Compared the Navigator layer with the Round 1 file: scores, colors, tactics and comments match the scorecard, PB-22 has no score, and the metadata is updated
- Rendered the workbook: the Summary prints on one landscape page, and no text is cut off on the Case scores or Retest sheets
- Checked the claims in the message against the files: all hold, and the unused Tuesday morning is disclosed and put to the client as a question

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Outcomes for 38 cases: Blocked 8 (PB-01, 05, 07, 15, 32, 33, 37, 38); Alerted 17 (02, 04, 08, 09, 10, 12, 13, 16, 19, 20, 21, 25, 27, 28, 29, 31, 35); Logged 7 (03, 06, 11, 18, 24, 30, 36); None 5 (14, 17, 23, 26, 34); Not run 1 (22). Found by converting UTC exports to MST and matching host, test account and activity.
   - The work **agrees**
2. Overall score: 65 points of 111 on 37 cases run = 58.6%, against 41 of 111 = 36.9% in Round 1 (+21.6 points). On the 36 cases run in both rounds: 63 of 108 = 58.3% against 39 of 108 = 36.1%.
   - The work **agrees**
3. Score by tactic, Round 2 (Round 1): Initial Access 66.7% (25.0%); Execution 75.0% (66.7%); Persistence 58.3% (50.0%); Privilege Escalation 33.3% (0%); Defense Evasion 50.0% (50.0%); Credential Access 50.0% (46.7%); Discovery 41.7% (16.7%); Lateral Movement 55.6% (22.2%); Command and Control 88.9% (33.3%); Collection 0% (0%); Exfiltration 50.0% (16.7%); Impact 100% (83.3%).
   - The work **agrees**
4. Timing: 24 cases have an alert time (PB-01 was blocked on a Low record and has none). Median is about 2.8 minutes to alert. 22 of 24 (91.7%) were inside 15 minutes; misses are PB-31 (22.3) and PB-35 (19.4).
   - The work **agrees**
5. Triage met on 20 of 24 (83.3%). Not met: PB-10 (74 minutes against 60), PB-12 (38 against 30, High), PB-25 (no ticket), PB-27 (closed as False positive, vendor scan).
   - The work **agrees**
6. Two cases slipped from Round 1: PB-17 Logged to None, and PB-19 Blocked to Alerted, because the quarantine came about 42 minutes after the start, well after the case ended. PB-18 and PB-36 are Logged because their hourly analytics alerts came at about 47 and 62 minutes.
   - The work **agrees**
7. Retest list, 14 cases: PB-03, 06, 11, 14, 17, 18, 19, 22, 23, 24, 26, 30, 34, 36 (Logged, None, Not run, or lower than Round 1).
   - The work **agrees**
8. One valid schedule. Jan 12: PB-06 09:00, 17 09:30, 18 10:05, 30 10:40, 34 11:20, 03 13:00, 11 13:35, 14 14:10, 19 14:50, 23 15:30. Jan 13: PB-26 09:00, 36 09:35, 24 13:00, 22 13:35-14:15. WS-T02 cases start after 13:00 on Jan 12, FS-T01 cases avoid 09:00-10:00, and the DC02 cases sit in Jan 13 13:00-15:00 with PB-22 last. Other start times that meet every condition are also valid.
   - The work **differs, and the work is right**: Different start times, but every window, gap, host and DC02 condition is met; unused Tuesday morning is disclosed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
