# Complete the weekly hand therapy charge log

[All jobs](../../../README.md) › [Health support](../../README.md) › [Occupational Therapy Assistants](../README.md) › everyday assignment for O\*NET task 4268

> **O\*NET task:** Perform clerical duties, such as scheduling appointments, collecting data, or documenting health insurance billings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a week of hand therapy treatment notes into a coded billing log with batch totals, and update the clinic's visit and authorization tracker. |
|:---|:---|
| Employer (invented) | Bushnell Orthopaedic Group, Hand Therapy, Hartford, CT |
| To hand over | Two Excel workbooks: charge log with batch totals, and updated visit and authorization tracker |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Duane Bergstrom  
> **To:** Stephanie Berry  
> **Date:** Monday, March 16, 2026, 8:12 AM  
> **Subject:** Fwd: Team B charges, week of 3/9
>
> Morning Steph,
>
> Christina's after last week's charge log and it's your turn, lucky you. I'm in splint clinic with Dr. Novak most of the day, so you've got the charting block to do it.
>
> Everything's attached: all the notes from both of us (signed and final), the front desk's schedule, the blank log, the tracker and the charge guide. Fill in the Log tab and the Batch totals tab for 3/9 to 3/13, then bring the visit tracker up to date through Friday, new evals and discharges included. Delete the Sample tab before it goes out.
>
> Two Excel files back to me, please:
>
> - `charge_log_wk_2026-03-09.xlsx`
> - `visit_auth_tracker_thru_2026-03-13.xlsx`
>
> I'll give them a quick look and send them over to Christina. Thanks, I owe you a coffee.
>
> Duane
>
> ---------- Forwarded message ----------  
> **From:** Christina Sims, Billing <csims@bushnellorthogroup.com>  
> **To:** Duane Bergstrom <dbergstrom@bushnellorthogroup.com>  
> **Cc:** Ingrid Tidwell <itidwell@bushnellorthogroup.com>  
> **Date:** Monday, March 16, 2026, 7:48 AM  
> **Subject:** Team B charges, week of 3/9
>
> Hi Duane,
>
> Could I get Team B's log for 3/9 to 3/13 by noon tomorrow? I'd like it in Wednesday's claim run. Send the tracker along too, since Ingrid works her auth calls off the flags.
>
> One KX update: MRN 40671 (J.T.) went over the OT threshold with her 3/9 visit. Start KX with her 3/11 visit. 40655 stays on KX. Nobody else on your team is close.
>
> Thanks!  
> Christina
>
> **Attachments:** treatment_notes_2026-03-09_to_03-13.pdf, schedule_team_b_wk_2026-03-09.csv, charge_log_template.xlsx, visit_auth_tracker_thru_2026-03-06.xlsx, hand_therapy_charge_guide.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [charge\_log\_template.xlsx](inputs/charge_log_template.xlsx) · Excel workbook, 14 KB
- [hand\_therapy\_charge\_guide.docx](inputs/hand_therapy_charge_guide.docx) · Word document, 39 KB
- [schedule\_team\_b\_wk\_2026-03-09.csv](inputs/schedule_team_b_wk_2026-03-09.csv) · CSV table, 4 KB
- [treatment\_notes\_2026-03-09\_to\_03-13.pdf](inputs/treatment_notes_2026-03-09_to_03-13.pdf) · PDF, 47 KB
- [visit\_auth\_tracker\_thru\_2026-03-06.xlsx](inputs/visit_auth_tracker_thru_2026-03-06.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [charge\_log\_wk\_2026-03-09.xlsx](output/charge_log_wk_2026-03-09.xlsx) · Excel workbook, 17 KB
- [visit\_auth\_tracker\_thru\_2026-03-13.xlsx](output/visit_auth_tracker_thru_2026-03-13.xlsx) · Excel workbook, 10 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Duane,
>
> The charge log and visit tracker for 3/9 to 3/13 are done. The Sample tab is deleted. Every note matched the schedule on patient, payer and provider.
>
> **Needs you first**
> - **J.T. (40671):** She has had 9 visits since her last progress report, so her next visit is the 10th and needs one from you. She usually comes Mon/Wed/Fri, so that could be today. Her POC also ends 3/20, and the tracker still shows the recert needed from Dr. Foster.
> - **A.P. (40790):** Her 10th visit is 3/17, so her progress report is due then. She also has 3 authorized visits left.
>
> **Week totals**
>
> | Visits seen | Cancelled | No-show | Charge lines | Units |
> |---|---|---|---|---|
> | 37 | 2 | 2 | 106 | 117 |
>
> **Please check these on the log**
> - **Shared services:** R.M.'s 3/12 manual therapy keeps CO because your part was 5 minutes. D.C.'s 3/12 orthosis adjustment has no CO because yours was 10.
> - **Timed services left off because they didn't earn a unit:**
>   - A.P. 3/9 ultrasound
>   - F.N. 3/9 garden tasks
>   - M.S. 3/11 desensitization
>   - E.K. 3/13 massage
>   - H.W. 3/13 scar massage
> - **KX for J.T.:** It starts 3/11, as Christina asked. Her 3/9 visit, the one that crossed the threshold, has no KX. You may want to ask Christina to confirm that before the claim run.
>
> **Tracker flags for Ingrid**
> - **AUTH:**
>   - W.J.: auth ends 3/20, and he is booked 3/17. The tracker still shows the 3/5 request waiting on the adjuster.
>   - D.C.: auth ends 3/27.
>   - G.H. and T.O.: 2 visits left each.
>   - A.P. and K.G.: 3 visits left each.
> - **RECERT:** J.T. (3/20) and C.V. (3/27).
>
> I added V.E., O.D. and Z.T. to the Active tab, and moved I.Q. and F.N. to Discharged with 17 visits each, goals met. I also updated some tracker notes that were out of date, such as M.S.'s DBO and K.G.'s splint.
>
> "Entered by" says S. Berry. "Date sent" is blank for you to fill in when it goes to Christina, who needs it by noon tomorrow.
>
> Files are in output/:
> - charge_log_wk_2026-03-09.xlsx
> - visit_auth_tracker_thru_2026-03-13.xlsx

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

- **Nothing**. Every visit's codes, units and billing markers match the signed notes and the clinic's charge guide. The totals add up, and the tracker's counts, flags, new patients and discharges are right. It can go to Billing as is.
- **Nothing** (counts). Every visit's charges, units and billing markers match the treatment notes and the clinic's rules. The totals add up, and the tracker's counts, warnings, new patients and discharges are right. Both files can go to Billing.
- **Nothing**. I checked every visit against the treatment notes and charge guide. Billing units, codes, modifiers, totals, visit counts and warning flags all come out right, and the sample tab is gone. It can go to billing as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The charge log and visit tracker match the treatment notes, schedule and charge guide throughout: codes, units, modifiers, totals, visit counts and flags are all correct. The files are ready to send to billing, with nothing found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Units, modifiers and flags are right on all 37 visits, including the mixed-provider visits and the payer-specific unit rules. | All 106 charge lines match the notes and payer rules, including the tricky unit splits, assistant modifiers and same-day code pairs. | All 37 visits are coded with correct units and modifiers under each payer's rules, including the tricky shared-service and 8-minute cases. |
| What holds it back | Comments are sparse, so timed services left off the log for not earning a unit are not pointed out to the reviewer. | It leaves timed services that earned no unit off the log without a comment, so a quick reviewer must recheck the notes. | Services left off for not earning a unit get no comment, so Duane must go back to the notes to see why. |
| Why this grade | I checked every visit against the notes and billing rules and found no wrong charge, modifier, count or flag. Most experienced assistants would slip somewhere in 106 lines; this can go straight to billing. | Checked against every note, the billing units, modifiers, visit counts, flags, new patients and discharges are all right. Most experienced people would slip somewhere in a week this full of exceptions; this can go straight to Billing. | I checked the charges, visit counts and flags against the notes and guide and found no errors. Most people entering 106 charge lines by hand would slip on a unit, modifier or flag. Billing can use it as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the charges, units, billing markers and visit counts against the treatment notes and the clinic's guide, and they match. The totals tie, the sample tab is gone, and the message flags what needs attention.
- **Nothing** (counts). I checked the charges, units and billing codes against the treatment notes and charge guide, and they agree. Totals add up, the tracker counts and warning flags are right, and the message points out what needs Duane's attention.
- **Nothing**. The charges, units and billing codes match the treatment notes and the clinic's guide, the totals tie, and the tracker counts and warning flags are right. Duane can glance through it, add the date and send it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The charge log and visit tracker match the treatment notes, schedule and charge guide on every visit, unit, billing code and flag checked. The covering message points out the urgent items correctly, and nothing was found wrong.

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
| What it does best | Units, modifiers and tracker flags follow each payer's rules across all 37 visits, including the tricky shared services and left-off codes. | Every unit, modifier and tracker count checks out against the notes, including payer-specific rounding and the two services shared by therapist and assistant. | All 106 charge lines follow each payer's unit and modifier rules, including the shared services, dropped services and tricky rounding cases. |
| What holds it back | The question about whether J.T.'s 3/9 visit also needs KX appears only in the message, not in the log Billing will use. | The covering message is a little dense, and few log comments explain the trickier unit decisions to billing. | The covering message is somewhat long, and the question about the missing 3/9 KX modifier sits midway down rather than at the top. |
| Why this grade | I found no errors checking the charges and visit counts against the notes and rules. The message puts the urgent progress report first. Most experienced assistants would slip somewhere in 106 charge lines. | All 106 charge lines follow the clinic's billing rules, the totals tie, and the tracker flags are right. The message puts an overdue-soon progress report first. Most people would slip somewhere in this much detail. | The billing log and visit tracker check out line by line against the notes and rules. Most people would slip somewhere in 106 lines. The message also warns of an overdue-soon progress report and a possible billing problem. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 41 schedule rows to the 37 notes on patient, payer, provider and date: every row matched. The 2 cancellations and 2 no-shows are logged, and the log order follows the schedule.
- Recalculated units for every visit (8-minute rule on total time for Medicare Part B and Nutmeg, midpoint per code for the other three payers): all agree, including the extra units for D.C. 3/9, E.K. 3/13 and J.T. 3/13.
- Checked the timed services left off (A.P., F.N., M.S., E.K., H.W.): none earns a unit, and the list in the message is complete.
- Checked modifiers GO, CO, 59 and KX and their order. This covered the shared services (R.M. 3/12 with CO, D.C. 3/12 without), OT-provided lines, and J.T.'s KX starting 3/11: all follow the guide and Billing's email.
- Checked code choice: G0283 versus 97014, hot packs billed to Harbor Mutual only, L-codes with RT or LT, 97760 versus 97763, and eval complexity: all correct.
- Compared ICD-10 codes and visit timed minutes with the tracker, eval notes and treatment notes: no differences.
- Traced the batch total formulas and added up the log: 37 visits, 106 charge lines, 117 units (96 timed, 18 untimed, 3 L-code). The day and payer tables agree.
- Recalculated tracker visits used, visits left, visits since last progress report, last visit and KX for every patient: all correct, including the resets for E.K. and G.H.
- Tested the flags against the 3/27 cutoff: AUTH, PR and RECERT are all set correctly and none is missing.
- Checked the new rows for V.E., O.D. and Z.T. against their evals, and the discharges of I.Q. and F.N. (17 visits each): correct.
- Confirmed the Sample tab is gone and the file names are as requested. The page images I viewed (log pages 1 and 3, batch totals, tracker Active tab) show no cut-off or overlapping text.
- Checked the statements in message.md against the files: all supported.

Inspector 2:

- Checked the 37 notes: minute lines, in/out times and stated timed totals agree, and patient, payer and provider match the schedule for every kept visit
- Compared all 41 schedule entries with the Log: all present (37 seen, 2 CX, 2 NS), in date and start-time order, none extra
- Recalculated units by payer rule (8-minute rule on the visit total for Medicare Part B and Nutmeg; midpoint per code for the others): every visit matches, and extra units sit on the right codes
- Checked code choice against the charge guide, including G0283 vs 97014, 97010 for Harbor only, 97760 vs 97763, L3913/L3933 and eval complexity: all correct
- Rebuilt modifiers (GO, CO, 59, KX and their order): all correct, including CO on R.M. 3/12 (OT 5 min), no CO on D.C. 3/12 (OT 10 min), and KX for J.T. from 3/11
- Checked ICD-10 codes against the tracker and the three eval notes: all match
- Recalculated Batch totals by day and by payer: 37 visits, 106 charge lines, 117 units (96 timed, 18 untimed, 3 L-codes); both tables tie to the Log
- Recalculated the tracker's visits used and left, since-last-PR counts and last visit dates, with PR resets for E.K. 3/11 and G.H. 3/12: all correct
- Recalculated AUTH, PR and RECERT flags with the window ending 3/27 (day 14 counts): all correct
- Checked new rows for V.E., O.D. and Z.T. and discharges of I.Q. and F.N. (17 visits each): match the notes
- Confirmed the Sample tab is deleted, file names are as asked, and the message's counts, dates and dropped-service list match the files
- Viewed rendered pages of the Log, Batch totals and Active tracker tabs: nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Week totals: 37 visits seen, 2 cancelled (P.D. 3/9, A.P. 3/12), 2 no-shows (N.F. 3/10, W.J. 3/13), 106 charge lines, 117 units = 96 timed + 18 untimed + 3 L-codes. The log has 110 rows with the four CX/NS rows.
   - The work **agrees**
2. By day, visits/lines/units: Mon 8/22/24, Tue 6/18/21, Wed 9/27/28, Thu 7/20/22, Fri 7/19/22. By payer: Medicare Part B 11/35/37, Nutmeg Advantage 7/19/20, Constitution 6/16/16, Tolland Valley 6/16/17, Harbor Mutual WC 7/20/27.
   - The work **agrees**
3. Units by payer method: Medicare/Nutmeg use total timed minutes. E.K. 3/13 (40 min) = 97112 x2, 97110 x1, 97140 (6 min) not billed; J.T. 3/13 (53 min) = 97530 x2, 97140 x1, 97110 x1; D.C. 3/9 (38 min) = 97110 x2, 97140 x1; A.P. 3/9 (34 min) = 97140 x1, 97110 x1, ultrasound not billed; L.B. 3/11 (33 min) = 97535 x1, 97110 x1; H.W. 3/13 (32 min) = 97110 x1, 97530 x1. Others count each code alone: F.N. 3/9 97530 (7 min) and M.S. 3/11 97112 (7 min) are not billed; W.J. 3/10 97530 (38 min) = 3 units.
   - The work **agrees**
4. CO is on 45 lines, Medicare Part B and Nutmeg only, for services by the OTA. Shared services: R.M. 3/12 97140 (OT 5 + OTA 12) carries CO; D.C. 3/12 97763 (OT 10 + OTA 3) does not. No CO on OT-only lines: E.K. 3/11 97140, I.Q. 3/11 97535, G.H. 3/12 97168, V.E. 3/9 and L.B. 3/11.
   - The work **agrees**
5. KX is on 18 lines: every E.K. line (3/9, 3/11, 3/13) and J.T. lines on 3/11 and 3/13 but not 3/9. Modifier 59 is on 9 lines: 97140 for J.T. 3/9, 3/11, 3/13, R.M. 3/10, 3/12 and W.J. 3/10; 97018 for D.C. 3/9, H.W. 3/10 and J.T. 3/11.
   - The work **agrees**
6. Special codes: evals V.E. 97166, O.D. 97165, Z.T. 97165; re-eval G.H. 97168; L3933-RT for K.G., L3913-LT for L.B., L3913-RT for O.D., none with GO; e-stim is G0283 for G.H. 3/10 and 97014 for C.V. 3/11; 97010 billed only to Harbor Mutual (T.O. 3/10, 3/12; M.S. 3/13).
   - The work **agrees**
7. Tracker visits used through 3/13: E.K. 36, J.T. 32, R.M. 15, G.H. 16, C.V. 12, W.J. 18, D.C. 14, B.L. 9, M.S. 17, T.O. 10, P.D. 6, A.P. 9, N.F. 7, L.B. 4, S.R. 4, H.W. 6, Y.A. 3, K.G. 7; new V.E., O.D., Z.T. 1 each. Discharged: I.Q. 3/11 (17 visits), F.N. 3/12 (17 visits). Since last PR: E.K. 1, G.H. 0 (both reset), J.T. 9, A.P. 9, H.W. 6, R.M. 5, D.C. 4, L.B. 4, V.E. 1.
   - The work **agrees**
8. Flags at 3/13: AUTH for G.H. (2 left), T.O. (2 left), A.P. (3 left), K.G. (3 left), W.J. (auth ends 3/20), D.C. (auth ends 3/27); PR for J.T. and A.P.; RECERT for J.T. (POC ends 3/20) and C.V. (3/27). No other active patient is flagged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
