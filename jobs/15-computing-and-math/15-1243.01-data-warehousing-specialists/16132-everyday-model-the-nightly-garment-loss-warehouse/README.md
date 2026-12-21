# Model the nightly garment loss warehouse process

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › everyday assignment for O\*NET task 16132

> **O\*NET task:** Develop data warehouse process models, including sourcing, loading, transformation, and extraction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the nightly warehouse process for tracking lost rental garments, covering data pulls, transformations, loads, outgoing reports, batch timing and what happens when a plant's file is late. |
|:---|:---|
| Employer (invented) | Hiawatha Linen & Uniform, Minneapolis, MN |
| To hand over | Process model diagrams (PDF) and process workbook (Excel) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **48 minutes**, so 96.9% of a person's time is saved (three judges: 35 minutes, 48 minutes, 60 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Danielle Berry <dberry@hiawathalinen.com>  
> **Sent:** Tuesday, February 17, 2026 9:12 AM  
> **Subject:** FW: garment loss, where are we?
>
> Hi! Yolanda's note is below, and this one's yours if you're still up for it. We need the process model for Garment Loss (it'll be PM-07) so Sanjay can start building Monday the 23rd. Friday would be lovely.
>
> Nightly side only: what we pull and how, what happens to it, how it loads, what goes out, and how it all fits in the batch window around what's already there. Plus what we do when Duluth goes quiet again, because it will.
>
> Same two pieces as always, the diagrams as a PDF and the process workbook as an .xlsx. I put PM-03 in the folder so you can see what we did last time, and the guide. PM-07 is a good bit bigger, so don't squash it onto two pages like I did.
>
> Also in there: Yolanda's notes from the 10th, Sanjay's source profile (Albert's file arrival times are a tab in it, I nearly sent those separately), Elijah's table script, and the run log for the last 20 nights. Elijah's tables are settled, so just load to them.
>
> Oh, and Vernon's crew will be running from the late data tab at 2 in the morning. Be kind to them.
>
> Thank you!!  
> Danielle
>
> ---------- Forwarded message ----------  
> **From:** Yolanda Luna <yluna@hiawathalinen.com>  
> **Sent:** Monday, February 16, 2026 4:47 PM  
> **To:** Danielle Berry  
> **Subject:** garment loss, where are we?
>
> Hi Danielle,
>
> Checking in after last week. We wrote off \$212,000 in garments last year and my supervisors are still working from clipboards. The one I can't live without is the route exception list. If it isn't in their inbox by 4:45 they've already started loading up and nobody looks at it.
>
> Jason says the same about his Friday charge file, and Patricia would like her dashboard, please and thank you.
>
> What do you need from me?
>
> Yolanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PM-03\_Plant\_Production\_process\_model.pdf](inputs/PM-03_Plant_Production_process_model.pdf) · PDF, 38 KB
- [PM-03\_Plant\_Production\_process\_workbook.xlsx](inputs/PM-03_Plant_Production_process_workbook.xlsx) · Excel workbook, 9 KB
- [dw\_nightly\_run\_log.csv](inputs/dw_nightly_run_log.csv) · CSV table, 47 KB
- [garment\_loss\_session\_notes\_2026-02-10.docx](inputs/garment_loss_session_notes_2026-02-10.docx) · Word document, 38 KB
- [garment\_loss\_source\_profile.xlsx](inputs/garment_loss_source_profile.xlsx) · Excel workbook, 19 KB
- [garment\_loss\_tables.sql](inputs/garment_loss_tables.sql) · SQL code, 8 KB
- [process\_model\_guide\_v2.3.docx](inputs/process_model_guide_v2.3.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PM-07\_Garment\_Loss\_process\_model.pdf](output/PM-07_Garment_Loss_process_model.pdf) · PDF, 77 KB
- [PM-07\_Garment\_Loss\_process\_workbook.xlsx](output/PM-07_Garment_Loss_process_workbook.xlsx) · Excel workbook, 28 KB

PM-07\_Garment\_Loss\_process\_model.pdf (the first 2 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PM-07_Garment_Loss_process_model.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PM-07_Garment_Loss_process_model.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Hi Danielle,
>
> PM-07 is ready for Sanjay: a 9-page diagram PDF and the four-tab workbook with the same columns as PM-03.
>
> **It fits, and nothing already running moves.** I planned on January 30, the slowest clean night of the last 20. Duluth's file is taken at its latest normal arrival, 1:47 am.
>
> | What goes out | Planned | Due | If a plant file never comes |
> |---|---|---|---|
> | Route exception list | 2:50 am | 4:45 am | 3:47 am, with a line across the top naming the plant |
> | Loss charge file (Thursday's batch) | 2:48 am | Friday 4:15 am | Not sent; it all goes the next Thursday |
> | Garment Loss dashboard | 3:15 am | 7:00 am | 3:59 am, with the plant named |
>
> **When Duluth goes quiet,** the batch waits until 2:45 am and then goes on by itself. The late file comes in with the next batch, and the missing and lost counts for the last five days correct themselves. The late data tab tells Vernon's crew what to do first on each line, and has the emails already worded. There were no phone numbers in the folder, so Vernon may want to add some.
>
> **One for you, before Monday:** can the batch close (P999) finish before PM-07 does? The dashboard has to wait for the existing Power BI refresh, so it ends about 15 minutes after P999. I left P999 where it is, because your guide says nothing existing moves later. Sanjay needs to make sure it doesn't lock anything PM-07 is still logging.
>
> **Before the first charge file** (March 26, if you go live that week), Sanjay's first-time load needs to bring in the charges RAS already has. Otherwise we could bill garments twice.
>
> **To confirm with the others.** These are my assumptions where the notes were silent; the full list is under the Processes table.
> - **Yolanda:** Do garments already charged stay on the route list until they come back? I assumed yes.
> - **Yolanda:** Friday night's batch makes Monday's list, so it arrives Saturday morning. Is that all right?
> - **Jason:** If an earlier night's plant file is still missing on Thursday, should the charge file be held too? I assumed yes.
> - **Patricia:** Are a week's missing and lost counts the position on its last day? I assumed yes.
>
> I added one small thing nobody asked for: an email listing records that have failed a lookup for 10 nights. Your guide calls for it, and I found no existing process that sends it.
>
> Both files say Rev A, February 17, with no name on them, so please add whoever should be there.
>
> Files are in output/:
> - PM-07_Garment_Loss_process_model.pdf
> - PM-07_Garment_Loss_process_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 48 minutes | 5 | 1 |
| Without it | 48 minutes | 7 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **47 minutes**. The plan is thorough, fits the nightly window and covers a silent plant well. But a few rules would be built wrongly, leaving blank dashboard weeks or lost scans, and some night crew instructions could mislead.
  - Change the weekly missing and lost counts to use the latest day counted, so the dashboard is not blank for the current week or on Monday mornings. (10 minutes)
  - Make the scan-cleaning step ignore reads already loaded by the same night's run, so a rerun does not throw away that night's scans. (8 minutes)
  - State that a new garment's first record is backdated, so scans made before it was entered in billing find a match instead of failing for ten nights. (12 minutes)
  - Correct the night crew's instruction on reloading a changed loss policy: it must finish before the daily count starts, or that count must be rerun. (7 minutes)
  - Tell the night crew plainly to email Jason whenever Thursday's charge file is cancelled, including when billing closes late or the wearer pull fails. (6 minutes)
  - Add email wording for a plant file whose row count is wrong, asking Albert for a good copy instead of saying it never arrived. (4 minutes)
- **48 minutes** (counts). The design, timetable and bad-night plan are sound and nearly complete. But a few written rules would give blank dashboard figures or lose scans if built as written, and some night crew instructions contradict each other.
  - Change the weekly missing and lost rule to use the latest day counted, so the dashboard's current week is not blank; correct the diagram, process line and assumption. (12 minutes)
  - Make the scan-cleaning step ignore scans already loaded by the same night's run, so a rerun does not throw away that night's scans. (8 minutes)
  - State that a new garment's first record is backdated, so scans made before it was entered in billing can find it when retried. (12 minutes)
  - Correct the night crew's Thursday instruction: a changed loss policy must be reloaded before the daily count starts, not simply by 02:15. (6 minutes)
  - Make the night crew's instructions agree on emailing Jason when no charge file is coming, and add wording for Albert when a plant file's row count is wrong. (10 minutes)
- **59 minutes**. The design, timetable and late-file plan are sound and complete. But a few written rules would lose scans on a rerun, leave the dashboard's current week empty, or misdirect the night crew. About an hour's corrections fixes them.
  - Change the scan-cleaning step so a rerun ignores reads loaded by the same night's batch; otherwise a 2 a.m. rerun throws away nearly all that night's scans. (10 minutes)
  - Say that a new garment's first record is dated back far enough to cover earlier scans, so those scans clear once the garment is entered. (10 minutes)
  - Change the weekly missing and lost counts to use the latest day counted, so the dashboard shows the current week and the week just ended. (10 minutes)
  - Correct the night crew's sheet so Jason is always told when no charge file is coming, and Albert gets correct wording when a file's row count is wrong. (12 minutes)
  - Correct the Thursday instruction for a changed loss policy: the reload must finish before the daily loss count starts, not simply by 02:15. (5 minutes)
  - Find out where each route's depot code comes from, and add that and the customer table to the inputs of the steps that need them. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Weekly missing and lost counts are taken only from each week's Saturday, which is not counted until Monday night. The current week, and on Monday morning the week just ended, would have no figures. It should use the latest day counted. *(reasoning or advice)*
2. The scan-cleaning step drops reads that match ones already loaded, including its own from the same night. Rerun after loading, it would discard nearly the whole night's reads, though the model says a rerun is safe. It must ignore the current batch. *(does not work)*
3. New garments are often scanned a day or two before being entered in the billing system. The model looks up the garment record as of the scan time but never backdates the first record, so those scans would keep failing instead of clearing as promised. *(reasoning or advice)*
4. If the loss policy changed on a Thursday, the night crew is told to reload it before 02:15. The step that uses it often starts between 01:30 and 02:10, so charges could go out on the old policy. The reload must finish before that step starts. *(reasoning or advice)*
5. When the billing system's day-end is late on a Thursday, the crew's line says do nothing, but the email table says to tell Jason no charge file is coming. A failed wearer pull also cancels the file without listing him. He may not be told. *(reasoning or advice)*
6. Two steps lack inputs the developer needs. The charge step does not list the customer table that holds the account class, and nothing says where the depot code comes from, though the route list must be split into three depot PDFs. *(missing)*
7. When a plant file arrives with the wrong row count, the crew is told to email Albert, but the only wording supplied says the file never arrived. It should say the count did not match and ask for a good copy. *(wording)*

Slips that would do no harm:

1. Four cleaning steps that look up wearers, garments, stops and schedules do not list the shared reject table as read or written. The diagrams say failed rows go there and are retried for 10 nights. *(missing)*
2. The schedule notes say the new work uses one processing slot until the plant files arrive, but its own timetable uses two from 22:00 to 22:03. Nothing else is running then, so the limit of four is safe. *(fact or figure)*

The verdict: A thorough process model with sound timings, cutoffs and missing-plant handling that fits around the existing batch. Before building, fix the weekly dashboard rule, the scan rerun and new-garment lookups, and a few night-crew instructions that contradict each other or come too late.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It fits every new step around the existing nightly batch with live timings, worked cutoffs, and plain instructions for the 2 a.m. crew. | It fits the new work around the existing batch with a correctly derived 02:45 cutoff and a plain, action-first page for the night crew. | It fits 27 new steps around the existing batch with worked cutoffs, and shows clearly what happens when Duluth's file does not arrive. |
| What holds it back | A few processing rules would misbehave if built literally: rerunning the scan clean-up drops the night's reads, and the current week's dashboard counts are blank. | Several build rules are wrong, notably blank current-week dashboard counts and a scan-cleaning rerun that would discard the night's reads. | A few step rules are wrong as written: the dashboard's current week would be blank, and rerunning the scan cleaning would discard the night's reads. |
| Why this grade | It delivers both requested pieces in the house format, catches most traps in the source files, and plans bad nights well. The rule errors are real but fixable in a short review before or during building. | Complete, readable and follows the house guide, with sound timing and good handling of a missing plant file. A few design rules and crew instructions need correcting, but these are short fixes, not a redo. | It follows the house guide, catches most traps in the source data and gives the night crew plain instructions. Several step rules and two crew instructions need correcting, but each is a short fix, not a redesign. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The design is complete, fits the overnight window and meets every deadline. But a few rules, built or followed as written, could lose garment reads or bill on old terms. Each needs only a short correction.
  - State that the repeat-read check ignores reads loaded by the same night's batch, so rerunning that step cannot wipe out the night's reads. (10 minutes)
  - State that a garment's first record also covers earlier dates, so tag reads made before the garment was keyed in find a match when retried. (10 minutes)
  - Correct the night crew's 02:15 loss policy instruction: reload before the daily loss count starts, or rerun that count and everything after it. (10 minutes)
  - Add an email telling Albert a plant file arrived with the wrong row count and needs replacing, and correct "tonight's batch" to "the next batch". (5 minutes)
- **48 minutes** (counts). The plan is complete, fits the overnight window and meets every deadline. But a few rules the developer and night crew would follow literally could lose reads or bill on old terms, so they need short corrections first.
  - Make the repeat-read check (P735) ignore tonight's own loaded reads, so rerunning it cannot wipe out the night's data; correct both the workbook and diagram. (15 minutes)
  - State that a garment's first record reaches back before it was keyed in, so early tag reads of new garments can match instead of failing for good. (15 minutes)
  - Correct the night crew's loss policy instruction: reload before the lost-garment count (P756) starts, or rerun that count and everything after it. (10 minutes)
  - Add an email for a plant file that arrived with the wrong row count, and say the next batch, not tonight's, will pick up the replacement. (8 minutes)
- **60 minutes**. The design is complete, fits the overnight window and meets every deadline. A few rules the developer and night crew would follow literally could lose tag reads, bill on old terms or mislead the plant contact. Each is a short wording fix.
  - Make the repeat-read check ignore reads already loaded by the same night's batch, so rerunning that step cannot wipe out the night's reads. (10 minutes)
  - State that a new garment's first record reaches back before it was keyed in, so earlier tag reads can match it instead of failing every night. (15 minutes)
  - Correct the night crew's Thursday policy-change instruction: reload before the lost-garment count starts, or rerun that count and everything after it. (10 minutes)
  - Add an email to Albert for a file with the wrong row count, and change "tonight's batch" to "the next batch" in the existing one. (10 minutes)
  - Show in the workbook that failed customer, route and wearer lookups go to the shared reject table and are retried, as the PDF says. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the loss policy changed on a Thursday, the night crew is told to reload it before 02:15. The step that decides what is lost has usually started by then, so that week's charge file would use the old rules. It must be reloaded before that step, or later steps rerun. *(reasoning or advice)*
2. Reads of new garments made before they are keyed in are said to clear by themselves. The design matches each read to the garment record valid at that moment and never says the first record reaches back, so these reads could keep failing. *(missing)*
3. The step that removes repeat tag reads also compares with reads already loaded, without excluding tonight's own. Rerun after loading, it would discard the whole night's reads, although the work says it can safely be rerun from its own start. *(does not work)*
4. The crew sheet says that if the step recording RAS's import results (P757) is not fixed by 03:30, there is no route list. The list does not depend on it. The charge file and dashboard do, and the line does not say so. *(reasoning or advice)*
5. When a plant file arrives with the wrong row count, the only email supplied tells Albert it never arrived. He would find it there and might not send a corrected copy. 'Tonight's batch will pick it up' is also wrong after a Friday night. *(wording)*

Slips that would do no harm:

1. In the workbook, the steps that look up customers, routes and wearers do not show failed rows going to the shared reject table or being retried. The PDF says they do, and the reject email depends on it. *(missing)*

The verdict: A thorough, well-timed plan: the schedule, cutoffs and missing-plant handling hold up against the run log and the guide. Before building, fix several night-crew instructions, the unsafe rerun of the tag-read clean-up, and the missing rule for new garments.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It fits the new night's work around the existing batch using the right planning night, cutoff and limits, with live formulas showing every margin. | Fits a complete, buildable nightly design around the existing batch, with correct planning night, cutoffs and slot limits, and a clear plan for missing plant files. | It fits the whole new area round the existing batch with correct timings, cutoffs and a worked-out plan for a missing plant file. |
| What holds it back | A few rerun and recovery instructions are wrong, such as the late policy reload time and the repeat-read step discarding tonight's own reads. | Some rerun and recovery instructions are wrong, notably the repeat-read step that would discard the night's reads if rerun after loading. | A few rerun and late-night instructions are wrong, including the Thursday policy reload time and rerunning the repeat-read step after loading. |
| Why this grade | Sanjay could start building Monday: timings, dependencies, outputs and the Duluth plan are right and clear. The confirmed errors sit in unusual recovery cases and are quick to fix; most professionals would leave more and bigger gaps. | It delivers both pieces in house style, catches most traps in the source files, and gives the night crew plain instructions. The errors sit in uncommon recovery cases and are quick to correct before or during the build. | The developer could start Monday from this. Schedule, cutoffs, business rules and missing-plant handling follow the guide and notes. The confirmed errors sit in uncommon situations and are quick to fix; most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Planning night: recomputed P999 finishes from the run log. Jan 30 is the latest (03:00:42) with no failed step, and Feb 5 is the only night with a failure. Correct.
- Duluth's latest normal .ok is Jan 22 at 01:47:12, with Feb 3 left out as an outage. Correct.
- Pattern codes and minutes checked against the guide and source profile (S1-S4, T1, L1-L6, X1-X3, P756 = 10 + 5 x 2). Correct.
- Schedule formulas traced: list 02:50, charge file 02:48, dashboard 03:15. Missing-plant night: 03:47 and 03:59. Correct.
- P701 cutoff recalculated: 04:15 less 30 less 60 min = 02:45. The route list, dashboard, P716 and P101 workings also check.
- Simulated PM-07 slots against the actual log for all 20 nights. Never more than 4 in use, and the existing batch never exceeds 3 after P211 ends. Claims hold.
- 'Last start that still makes it' table recomputed for P717 to P781. All values correct.
- The 02:15 rerun time for the loss policy was tested against the plan and the four Thursdays in the log. It fails on all of them.
- Session-note rules checked: 21 days, class-based lost, hold, LP not charged, 90-day found credit, skip the file if a plant is missing. All covered.
- Target tables, columns and grains checked against garment\_loss\_tables.sql. Names match; no rule is given for the first garment version's ValidFrom.
- Restart rule checked against the guide's 'any process can be rerun'. P735's comparison with loaded reads conflicts with it.
- All 9 PDF pages and the workbook pages viewed. Legible, with no overlaps that block reading. Four tabs and the same columns as PM-03.

Inspector 2:

- Planning night: Jan 30 has the latest P999 finish (03:00:42) with no failed step. Duluth's latest normal .ok is Jan 22 at 01:47:12. Both correct.
- Pattern minutes for all processes against the guide and measured pull times: correct. P756 = 10 + 5x2 = 20, matching the 5-day longest sync lag.
- Schedule recalculated from the formulas: list 02:50, charge file 02:48, dashboard 03:15, missing-plant night 03:47 and 03:59. All correct.
- Cutoffs recalculated: P701 02:45, StopMate 02:45, RAS 01:45, and the last-start table. All correct.
- Slot use simulated on all 20 nights of the run log: never more than 4, and the existing batch never uses more than 3 after P211. Claims hold.
- StopMate pulls and retries stay outside 00:00-00:30. No overlap of P782 with P990.
- Process numbers, tab names and columns match the guide and PM-03. All three outputs, all sources and all target tables are covered.
- Business rules (21 days, lost by class, hold, LP, one charge per trip, rejects, 90-day credit, Thursday skip) checked against the Feb 10 notes: carried through.
- All 9 PDF pages and a sample of the workbook page images viewed: legible, with no overlaps that hide content.
- Late data tab walked through line by line as night crew: faults found in the P757 line and the Albert email.
- P735 lookup and rerun logic traced with new-garment rejects and a same-batch rerun: faults found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Planning night is business date 2026-01-30 (P999 finished 03:01, latest of the 19 nights without a failed step; 2026-02-05 is excluded because P250 failed). On it RAS day-end (P101) releases at 22:41, DIM CUSTOMER finishes 22:55, DIM ROUTE 22:50 and P990 runs 01:46 to 03:00. All four slots are full from about 22:41 to 22:54, so new RAS pulls start only after that.
   - The work **agrees**
2. Latest RFID arrival to plan on is Duluth at 01:47:12 (business date 2026-01-22). The Feb 3 Duluth file, 10:05 next morning, is an outage and belongs under late data. Latest MPL is 23:48, STC 23:27.
   - The work **agrees**
3. Sourcing: full pull for WEARER (no stamp, hard deletes; deletions flagged in DimWearer), STOP\_SCHED and loss policy; watermark for GARMENT (CHG\_TS), GARMENT\_TAG\_XREF (XREF\_ID, needed because the bulk retag does not touch CHG\_TS) and LR\_IMPORT\_LOG (LOG\_ID); API on synced\_at, not delivered\_at, with a corrected stop replacing the earlier version; RFID files by .ok, count check and etl.FileRegister, not by tonight's date. CUSTOMER and ROUTE are not pulled again: depend on P110/P150 and P111/P151.
   - The work **agrees**
4. Daily loss snapshot restates 5 earlier days (longest lateness is the handheld sync at 5 days; RFID buffering is 3), so it is planned at 10 + 2x5 = 20 minutes.
   - The work **agrees**
5. Critical path runs from the Duluth file: land 2, stage/dedupe 5, scan fact 6, cycle merge 15, loss snapshot 20, route mart 8, emailed list 3 = 59 minutes. Released 01:47-01:48, the route exception list is out about 02:47, roughly 2 hours before 04:45. One more or fewer staging step moves this by 5 minutes.
   - The work **differs, and the work is right**: Profile gives 1:30 per file; three files round to 5 minutes, not 2. Path is 62, list at 02:50.
6. Thursday branch: land 2, stage 5, scan 6, cycle 15, snapshot 20, loss charge 6, file 3 = 57 minutes, so the charge file lands about 02:45 Friday, about 1 h 30 before the 04:15 import.
   - The work **differs, and the work is right**: Same file pickup time: 5 minutes, not 2. Path is 60 minutes, charge file at 02:48.
7. RFID wait cutoff is 02:45. Charge file: 04:15 - 0:30 - 0:57 = 02:48, rounded down to 02:45. Route list alone would allow 04:45 - 0:30 - 0:59 = 03:16, i.e. 03:15. The earliest governs; keeping 03:15 on non-Thursday nights is also defensible if stated.
   - The work **agrees**
8. The Garment Loss dataset refresh (15 min) cannot overlap P990, so it starts after about 03:00 and ends about 03:15, inside the 05:00 window end. If a plant is missing at cutoff: the route list goes with a missing-plant line on top, the dashboard refreshes with the plant shown, the charge file is NOT sent and everything rolls to next Thursday; the late file is picked up the next night and the snapshot corrects itself; charges already sent are not reopened.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
