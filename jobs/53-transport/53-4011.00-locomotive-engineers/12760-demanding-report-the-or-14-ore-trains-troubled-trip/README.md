# Report the OR-14 ore train's troubled trip

[All jobs](../../../README.md) › [Transport](../../README.md) › [Locomotive Engineers](../README.md) › demanding assignment for O\*NET task 12760

> **O\*NET task:** Prepare reports regarding any problems encountered, such as accidents, signaling problems, unscheduled stops, or delays.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A locomotive engineer reconciles conflicting crew, dispatcher, signal, shop and recorder evidence into one report and delay statement for a freight train that arrived nine hours late. |
|:---|:---|
| Employer (invented) | Erie, Butler & Monongahela Railroad, Pittsburgh, PA |
| To hand over | Word report of up to six pages and an Excel workbook with the timeline and delay statement |
| Time a person needs from scratch | **22 hours** (three estimates: 16, 22, 22) |
| Left for a person after the AI | **35 minutes**, so 97.3% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistakes: 27 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **Erie, Butler & Monongahela Railroad**  
> Operations, Pittsburgh, PA
>
> **From:** Kelly Silva, Road Foreman of Engines  
> **To:** Engineer, reports desk  
> **Date:** Monday, November 16, 2026  
> **Re:** OR-14, Thursday, November 12. One report for the whole trip
>
> Writing this between two meetings, so it's short.
>
> OR-14 got to Riverton nine hours late on Thursday. Jin Wilson and Guadalupe Bradley had it to Keller, Tyler King and Elijah Carroll brought it in. I'm naming you as the engineer who makes the report under OI-14. You know the territory and you weren't on the train.
>
> I've put everything I have in the folder: both crews' accounts, the train sheet, the CAD export, the recorder download off the 4417, Emma Griffin's email and her logger prints, Rosemary Medina's shop report, the train file, the timetable, the bulletin and OI-14. There isn't any more coming. If something can't be settled from what's there, say so and say who has to settle it.
>
> I need two things:
>
> 1. **The report, in Word, six pages at most.** Put a summary up front that Maxine Castro can use by itself. She signs it as Superintendent and takes it into the steel company's raw materials meeting on Thursday. They will go stop by stop: what happened, why, and how long. Include the list of what other people have to do, with dates.
>
> 2. **An Excel workbook behind it.** The trip timeline on one clock, with where each time came from, and the delay statement: every minute from Halstead to Riverton, the code it goes to and why. Show the working, because the department heads will check their own numbers.
>
> Don't staple everybody's version together. I want to know what happened to that train, and I want it to hold up when Jin, Tunde, Emma or Rosemary reads it.
>
> By noon Wednesday, please. I'm on the road with a new class until then and won't be picking up.
>
> Kelly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAD\_event\_export\_Butler\_Sub\_20261112.csv](inputs/CAD_event_export_Butler_Sub_20261112.csv) · CSV table, 33 KB
- [Crew\_log\_Wilson\_Bradley\_OR-14.pdf](inputs/Crew_log_Wilson_Bradley_OR-14.pdf) · PDF, 4 KB
- [Dispatcher\_bulletin\_316.pdf](inputs/Dispatcher_bulletin_316.pdf) · PDF, 3 KB
- [EBM4417\_event\_recorder\_20261112.csv](inputs/EBM4417_event_recorder_20261112.csv) · CSV table, 2.3 MB
- [Griffin\_email\_signals.eml](inputs/Griffin_email_signals.eml) · email, 1 KB
- [King\_email\_OR-14\_relief.eml](inputs/King_email_OR-14_relief.eml) · email, 1 KB
- [Mechanical\_report\_7214\_and\_4417.pdf](inputs/Mechanical_report_7214_and_4417.pdf) · PDF, 4 KB
- [OI-14\_Trip\_irregularity\_reports.pdf](inputs/OI-14_Trip_irregularity_reports.pdf) · PDF, 5 KB
- [OR-14\_train\_file\_20261112.xlsx](inputs/OR-14_train_file_20261112.xlsx) · Excel workbook, 12 KB
- [Signal\_logger\_prints\_BradyN\_MillSt.txt](inputs/Signal_logger_prints_BradyN_MillSt.txt) · text, 4 KB
- [Timetable\_11\_Butler\_Subdivision.pdf](inputs/Timetable_11_Butler_Subdivision.pdf) · PDF, 7 KB
- [Train\_sheet\_OR-14\_20261112.docx](inputs/Train_sheet_OR-14_20261112.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OR-14\_report.docx](output/OR-14_report.docx) · Word document, 99 KB
- [OR-14\_timeline\_and\_delay\_statement.xlsx](output/OR-14_timeline_and_delay_statement.xlsx) · Excel workbook, 67 KB

OR-14\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OR-14_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OR-14_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kelly,
>
> The report (Word, five pages) and the workbook are done. Page 1 is the summary for Maxine.
>
> **Two things can't wait for the paperwork:**
> - **Mill Street crossing:** Southward trains are getting 6 or 7 seconds of warning instead of at least 20. Emma tested the northward side on Friday and left the crossing in service. It needs flagging before the next southward train.
> - **EBM 4417:** It went back out Friday still set for 40-inch wheels, but it has 42s. It reads 5 percent slow, and its clock is 7 min 41 s behind CAD.
>
> **What happened to OR-14:** It was 544 minutes late. The desk's minutes hold, but four of its seven codes change.
>
> | Where | Min | Desk | Final | Why |
> |---|---|---|---|---|
> | Halstead | 23 | ME | ME | Air test |
> | Marwood | 28 | YD | YD | W-7 in the spur |
> | Brady N | 83 | SG | DD | The desk cancelled 16S in front of the train |
> | Calder S | 86 | MW | DD | Followed from Brady N |
> | Keister Hill | 190 | TH | ME | Old crack in the knuckle |
> | Keller | 123 | HS | ME 65, DD 58 | Followed from Keister Hill and Brady N |
> | Orr's Run | 11 | MW | MW | Slow order |
>
> **What people will push back on:**
> - **Jin:** He saw what he says he saw, but it was not a false clear.
> - **Emma:** Her signal was fine. Her logger is 56 min 40 s fast, not an hour, so the distant showed Clear.
> - **Jin and Guadalupe:** They did not clear at Keller before 17:00. The train stopped at 17:06:36, so there is an hours-of-service report to file.
> - **Tyler:** He is right about the gates. At Orr's Run he opened up half a mile too soon and reached 15.6 mph in a 10.
>
> **Not settled:**
> - Nothing says why the desk cancelled 16S. Maxine needs to ask Tunde, ideally before Thursday.
> - The knuckle lab result is due about December 4.
> - The recorder doesn't match the log on the order of events at Marwood.
> - The recorder shows no set-and-release on Keister Hill after the repair. That one is yours to ask the crew.
>
> **Before it goes up:**
> - The FRA forms and filing dates are from my own knowledge, not the folder. Have whoever files them confirm.
> - Apart from the lab date, the action dates are my proposals.
> - The reporting engineer's name and the signatures are blank.
>
> Files are in output/:
> - OR-14_report.docx
> - OR-14_timeline_and_delay_statement.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 2 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Times, causes and charges agree with the railroad's records, and open questions are named with who settles them. One remark about another train is worded too firmly, but it changes no minutes, charge or action.
- **Nothing** (counts). The times, causes and charges agree with the railroad's records, and open questions are named with someone to settle each. One remark about meeting a local train is worded too firmly, but it changes no minutes, charges or actions.
- **Nothing**. The times, causes and charges I checked follow the records and the railroad's rules, and open questions are named with who settles them. One over-firm remark about another train at Marwood changes no minutes, charge or action.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report and workbook say flatly that a train running on time would also have met the local train W-7 at Marwood. The records show only that W-7 worked there from 06:00, so this should be worded as likely. The minutes and charge do not change. *(reasoning or advice)*

The verdict: A dependable report: it puts every clock on one time, explains all 544 late minutes, charges them by the railroad's rules and flags the unsafe crossing. Its one fault is a harmless claim about another train at Marwood, stated as fact without proof.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It puts every conflicting clock on one time base, then settles each stop, its cause and all 544 minutes with checkable working. | It puts every conflicting clock on one time base, then shows with traceable arithmetic who caused each of the 544 minutes. | It puts every clock on one proven time base, then settles who was right at each stop and charges all 544 minutes by the rules. |
| What holds it back | It states flatly that an on-time train would also have met W-7 at Marwood, when the records only make that likely. | The stop-by-stop text is dense, and it says flatly that an on-time train would have met W-7, which the records only make likely. | The one-page summary mixes internal safety and compliance problems with the customer account, so Castro must hold part of it back in the meeting. |
| Why this grade | It catches the clock and wheel-size errors, corrects the delay charges fairly, flags an unsafe crossing and gives a one-page summary the Superintendent can use. Most experienced engineers would miss some of this. Its one slip changes nothing. | It finds the clock and wheel-size errors behind the conflicting accounts, charges the delay correctly under the railroad's rules, flags an unsafe crossing, and gives a one-page summary ready to use. Few working engineers would get all of that. | It finds the clock errors, the wrong wheel setting, the dispatcher's cancelled signal and the unsafe crossing. Every delay minute is charged with working shown. Most experienced engineers would miss at least one of these. The only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The times, causes and charges follow the records and the railroad's own rules, and urgent safety matters are up front. The gaps are small: open points appear later in the report or workbook, and none changes the delay minutes.
- **Nothing** (the middle answer). The minutes, causes and charges hold up against the records, and urgent safety matters are up front. The gaps are small, mostly covered in later pages, the workbook or the message, and change nobody's decision.
- **20 minutes**. The times, causes and charges are sound and well evidenced. But the Superintendent will use page 1 alone with a customer, and it overstates what is settled. A possible serious speeding matter is also nearly hidden.
  - On page 1, say the split of Marwood's 28 minutes between the blocking train and OR-14's own set-out work is unsettled, and stop saying only two answers are open. (8 minutes)
  - Put the Halstead yard speed in the report: about 31 mph against a 20 limit with the rear still inside, and whether the limit covers the whole train is undecided. (8 minutes)
  - On page 1, say the laboratory result could also move 65 of the Keller minutes, so 255 minutes are at stake, not just Keister Hill's 190. (4 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **27 minutes**
  - Reword page 1 to say the split of Marwood's 28 minutes between the blocked spur and setting out cars is unsettled, list all five open questions, and match the workbook and message. (12 minutes)
  - Check the recorder, then state in the report's Halstead section, open questions and action list: about 31 mph against 20, where and when, and that Silva must rule whether it applies. (15 minutes)
- **35 minutes** (counts)
  - Reword page 1's Marwood line to say the split between W-7 and the set-out is unsettled, correct "two answers" to match the five open questions, and align the workbook and message. (15 minutes)
  - Check the recorder, then state in the report's Halstead section, open questions and action list: about 31 mph against 20, when, and that Silva must rule whether the limit covers the whole train. (20 minutes)
- **35 minutes**
  - Reword page 1's Marwood row and "two answers" paragraph, and the cover message's Marwood line, to say the 28-minute split is unsettled and all five questions remain open. (15 minutes)
  - Check the recorder, then state in the report's Halstead section, open questions and action 10: about 31 mph, 20 limit, rear not clear, Road Foreman to rule whether it applies. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 blames the 28 minutes at Marwood on another train blocking the spur and says only two answers are open. The report's own later pages say that cause is unsettled and list five open questions. The Superintendent could state it as fact. *(reasoning or advice)*
2. The recorder shows the first crew reaching about 31 mph before the rear of the train had left the 20 mph Halstead yard limit. The report only says to settle "the Halstead yard speed", with no figures; the possible 11 mph excess sits in the workbook. *(missing)*

Slips that would do no harm:

1. Page 1 says the laboratory result could change who is charged for Keister Hill. It omits that 65 of the Keller minutes rest on the same finding, so 255 minutes could move, not 190. *(missing)*
2. The Brady N account never says the conductor was reading a bulletin and did not see the signal change. The railroad's instruction asks what the crew saw, and this leaves the engineer as the only eyewitness. *(missing)*

The verdict: The report rebuilds the trip on one clock, accounts correctly for all 544 late minutes and backs each charge with records. Its one-page summary is too sure about the Marwood delay, and a possible 11 mph speeding finding at Halstead is left in the workbook.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It puts every clock and the wheel-size error on one proven basis, then recharges the 544 minutes correctly under the railroad's own rules. | It puts every clock on one standard, finds the real cause of each stop, and reassigns the delay minutes with checkable arithmetic. | It puts every clock on dispatch time and proves from the records that the desk cancelled the signal and an old crack broke the knuckle. |
| What holds it back | Page 1 states the Marwood cause as settled when later pages say it is not, and the possible Halstead overspeed is left in the workbook. | Page 1 states the Marwood cause as settled when later pages say it is not, and the possible Halstead yard overspeed is barely mentioned. | Page 1 states the Marwood cause as settled and counts only two open questions, though the report's later pages list five. |
| Why this grade | It finds what really delayed the train, corrects both crews and the signal maintainer fairly, and flags a dangerous crossing. Most engineers would miss some of this. The Marwood and Halstead gaps need only short edits. | It untangles conflicting accounts, corrects three wrong clocks and a speed error, and flags an unsafe crossing. Most experienced engineers would miss some of that. The page 1 overstatement and buried yard speed are quick fixes. | All 544 minutes are accounted for and charged by the railroad's own rules, and it catches an unsafe crossing and crew overtime. Page 1 overstates Marwood and a possible yard overspeed is buried, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated lateness and growth at all 15 timing points from CAD and the plan: 23, 28, 83, 86, 190, 123, 11 = 544. Agrees.
- Worked the OI-14 5.2/5.3 tests independently: Calder S 86 all to DD; Keller split 58 DD / 65 ME; totals ME 278, DD 227, YD 28, MW 11. Agrees.
- Fitted the 4417 recorder to 23 CAD track occupancies at +461 s and x1.05: all within about 25 ft. Agrees.
- Checked the Brady N logger offset (56:40 fast) and the order of events: approach occupied 2 min 34 s before 16S went to Stop. Agrees.
- Took stop and start times, head and rear mile posts and blocked crossings from the recorder and the consist. All agree to about 0.01 mile.
- Checked the Brady N emergency: 1,860 ft from the signal, about 5 s reaction, about 1,930 ft to stop, engineer-induced flag set. Agrees.
- Checked the Keister Hill break: run 8, steady 12.6 mph, rear pressure falls 2 s before the head, engineer flag 0, no set and release before moving. Agrees.
- Checked Orr's Run: throttle opened with the rear at MP 99.98, peak 15.6 mph, rear clear 19:21:43. Agrees.
- Checked speeds in every restricted zone: main track, A-1, Keller and Riverton are in order. Halstead yard shows 31.1 mph true with the rear still inside the 20 mph limit.
- Checked Mill Street warning times: 31, 30, 31 s, then 7, 6, 7 s southward; 32 to 33 s northward. Agrees.
- Checked the net tons (9,528), train length (5,134 ft), position of EBM 7214 (63rd car) and the share of pull (34 percent). Agree.
- Checked weekdays, the FRA filing dates and form numbers, and action dates. No error found.
- Looked through workbook formulas, cached values and all page images: no formula errors and nothing unreadable. The report is five pages, inside the six-page limit.

Inspector 2:

- Recalculated lateness and growth at all 15 timing points from CAD and the plan: 23, 28, 83, 86, 190, 123, 11 = 544. Agrees
- Applied OI-14 5.2 and 5.3 to Calder S and Keller: all 86 to DD, then 58 DD / 65 ME on a 169:190 basis. Agrees
- Fitted recorder distance x 1.05 to the 23 CAD track occupancies: recorder clock is about 461 s slow and 42 in wheels are confirmed. Agrees
- Matched Brady N logger events to CAD: the logger is 56:40 fast, and the 16S cancel came from desk DS-B1 2 min 34 s after the train passed distant 62.2. Agrees
- Checked recorder data at Brady N and Keister Hill: engineer-induced emergency at Brady N; at Keister Hill the rear pressure dropped first with the engineer flag at 0, run 8 and about 12.6 mph steady. Agrees
- Recomputed head and rear mile posts at every stop and the crossings occupied, including Keister Road in two periods. Agrees to within 0.01 mile
- Checked the Keller arrival against the 17:00 crew limit: OS occupied 17:02:27, rear clear 17:05:40, stopped 17:06:36. Agrees
- Traced Orr's Run speed and rear-end position: 15.6 mph true with the rear still inside the limits. Agrees
- Checked every Mill Street warning time on the print and the clock correction: 7, 6 and 7 s for the last three southward trains. Agrees
- Checked consist figures: 9,528 net tons, 5,134 ft after the set-out, EBM 7214 is the 63rd car. Agrees
- Checked the FRA forms and filing dates against 49 CFR 228.19 and 234.9 from trade knowledge: Dec 30, Nov 27 and Nov 28. Agrees
- Checked workbook formulas, totals and timeline order, and looked at the report and workbook page images: no errors or unreadable parts. The report is 5 pages against a limit of 6
- Compared the page 1 summary with the body: the Marwood cause is stated more firmly on page 1 than the body supports

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLOCKS. CAD is standard (OI-14 section 3.1). Recorder and cab clock + 7:41 = CAD. Best fit over CAD track occupancies is 461 s, plus or minus a few seconds. Brady N logger minus 56:40 = CAD (logger approach occupied 10:46:00 = CAD 09:49:20; OS occupied 10:49:15 = CAD 09:52:35). Mill Street logger is about 2 min 12 s slow; the warning time needs no clock correction because start and arrival are on the same logger.
   - The work **agrees**
2. WHEELS. 42.0 / 40.0 = 1.05. Regression of mile posts on recorded miles gives 1.050. The recorded distance counter adds reverse moves at Marwood (and about 0.017 mile at recoupling), so positions must be re-anchored after Marwood.
   - The work **agrees**
3. TRAIN. Departure: 110 cars, 5,816 ft with power. After 14 limestone cars were set out at Marwood: 96 cars, 5,134 ft with power, 12,444 trailing tons. Length = 0.972 mile.
   - The work **agrees**
4. PLAN AND CAD TIMES (lateness in minutes). Halstead 06:45 / 07:08 (23). Marwood N 07:30 / 07:53 (23). Marwood S 08:16 / 09:07 (51). Brady N 09:01 / 09:52 (51). Brady S 09:04 / 11:18 (134). Calder N 09:20 / 11:34 (134). Calder S 09:24 / 13:04 (220). Keller N 10:12 / 17:02 (410). Keller S 10:15 / 19:08 (533). Orr 10:22 / 19:26 (544). Riverton 10:46 / 19:50 (544).
   - The work **agrees**
5. BRADY N. 09:34:17 signal 16S clears. 09:49:20 head end at distant 62.2. 09:51:53 CAD 'SIG 16S CTL REQ CANCEL DS-B1'; 09:51:54 16S at Stop; the logger shows the same command, 'OFC CTL 16SGZ 1>0'. 09:51:58 to 09:51:59 engineer-induced emergency at about 38.5 mph true (recorded about 36.8). 09:52:18 desk tries to clear 16S again and is rejected by the time lock. 09:52:35 head end passes 16S. 09:53:03 stopped, about 365 ft past, head MP 64.27. Moved 11:14 with permission. No track or switch change came before the drop, and all equipment tested good, so nothing points to equipment failure. Because the distant follows the home, and the home was still at proceed when the train passed 62.2, the distant was Clear. Why the cancel was sent is not in the files: ask the desk and its supervisor. A cautious writer may mark DD as provisional until that interview; give full credit.
   - The work **agrees**
6. CALDER. Stopped 11:39:19, moved about 13:03:30, for track work at MP 90.0 to 95.5 from 12:00 to 13:00. Plan time at MP 95.5 is about 10:11. With only the 51 minutes lost before Brady the train would have been past there by about 11:02, before the track work started. With Brady added (134 late) it could not be. Charge 86 to DD. The two earlier delays (23 and 28) are each under 30 minutes and take no share.
   - The work **agrees**
7. KEISTER HILL. Rear-of-train pressure falls first at about 13:27:05 CAD (recorder 13:19:24); head end brake pipe falls about 2 seconds later (recorder 13:19:26); engineer-induced flag 0, power cut-off flag 1. Throttle 8, 12 mph recorded, current about 681 for minutes before. Stopped 13:27:23 at MP 86.42. The break was about 3,433 ft behind the head end, in the rear half of the train, which fits the rear losing air first. Trailing tons behind the break were about 4,270, so the pull on that knuckle was modest for a 1 percent grade. Recoupled about 16:00, left about 16:33. Equalizing reservoir stays at 90 throughout, so no brake test. For comparison, Marwood shows 90 to 70 and back, with the rear going 88 to 68 and back, at about 08:58 CAD. No continuity test was needed after Brady, because the brake pipe was never parted there.
   - The work **agrees**
8. KELLER. Stopped 17:06:36, head MP 97.56; left 19:04 with King and Carroll. Twelve-hour limit 17:00. Without Keister Hill the train would have reached Riverton about 14:26; without Brady and Calder about 14:47; with both, about 17:36. So both were needed. 123 x 169/359 = 57.9, so 58 DD; 123 x 190/359 = 65.1, so 65 ME. It is fair to add that relief was not called until 16:38, three hours after the train parted; this is an observation, not a separate charge.
   - The work **agrees**
9. ORR'S RUN. Limit MP 100.0 to 100.5 at 10 mph. Rear clears when the head is at about MP 101.47. Head end over 15 mph true from about MP 101.12 (19:20:22 CAD) until the rear cleared (19:21:44). Recorded maximum 14.9, true about 15.6. The speed error at 15 mph is under 1 mph, inside the 3 mph federal tolerance for speed indicators at that speed, so the speedometer was not unlawful; it explains why King believed he was under 15. Conductor Carroll's certification may also be reviewed (49 CFR 242).
   - The work **agrees**
10. MILL STREET. Logger 19:32:07 warning on, 19:32:14 train on the street, 19:32:19 gates down: 7 s. LM-31: 19:56:44 to 19:56:50, 6 s. 13 Nov: 05:04:13 to 05:04:20, 7 s. Earlier southbound trains about 30 s. The fault began after OR-12 (05:42 logger time, 12 Nov) and before OR-14. Each event is an activation failure; OR-14 and LM-31 reports are due 27 November, the 13 November one 28 November.
   - The work **agrees**
11. ACTION LIST WITH DATES. Today: protect and repair Mill Street; correct EBM 4417 wheel setting and clock. Promptly: certification officer review of the 16S pass and the Orr's Run speed; interview on the missing brake test; interview at the dispatching desk on the 16S cancel; set the Brady logger clock. By 27 November: FRA activation failure report. By 30 December: excess service report for Wilson and Bradley. About 4 December: knuckle laboratory result, then confirm or amend the ME code. Keep the recorder, CAD and logger files.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Offsets within 10 seconds and positions within 0.03 mile. A report that gives regulation subjects correctly without section numbers earns full marks. A report that says 'review required' rather than 'violation' is right and preferred.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two clocks and a wheel size. The recorder and cab clock are 7 min 41 s slow (seen only by matching to CAD), and the recorder was never reset from 40 in to 42 in wheels (shop report against recorder header), so speed and distance read 5 percent low. A professional calibrates the recorder before using it.
- Brady N signal. Three people give three wrong or incomplete explanations: 'false clear' (Wilson), 'he had an Approach' (Griffin), 'signal problem' (desk). One line in the CAD export and one in the logger print show a cancel from the dispatcher's desk 2 min 33 s after the train passed the distant. Griffin's mistake is assuming the logger is exactly one hour out. A professional puts all of it on one clock, states the fact and leaves the reason to the desk's supervisor.
- Orr's Run slow order. King says there was 'no trouble with it' and his speedometer stayed under 15. It takes the bulletin limits, the length after the set-out, the recorder, the wheel correction and the knowledge that the limit holds for the whole train to see about 15.5 mph in a 10 mph order, over the certification threshold.
- Brake test after recoupling. The conductor wrote 'air test good', but the recorder shows no reduction between recoupling and departure. The proper test at Marwood earlier in the same file shows what one looks like.
- Hours of service. The crew log (16:58), train sheet (17:00) and crew record (17:00) all agree that the crew made it. CAD and the corrected recorder show 17:05:40 and 17:06:36.
- Knock-on delay. The desk coded Calder to track forces and Keller to crew hours. Under OI-14 section 5 both go back to the earlier delays, and Keller has to be split because neither earlier delay alone would have run the crew out of time.
- Mill Street. The desk closed it and the maintainer tested only the northbound approach and did not read the log. The log shows 6 to 7 seconds' warning for three southbound trains running, against the 20 second federal minimum, which is not stated anywhere in the files.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Recorder and cab clock error is measured and every time is restated on the CAD clock. | States that the locomotive recorder clock, which is also the cab display both crews quoted, runs about 7 min 41 s slow against CAD (accept 7:30 to 7:50), shows how that was found (matching recorder positions or stops to CAD track occupancies), and gives crew, recorder and logger events in CAD time in the timeline. Check: Brady stop 09:53, Calder stop 11:39, Keister Hill stop 13:27, Keller stop 17:06 to 17:07. |
| c2 | 7 | Finds that the recorder and speedometer read 5 percent low because of the wrong wheel size. | Links the 40.0 in wheel setting in the recorder file to the 42.0 in wheels fitted on 29 October (shop report), so true speed and distance are 1.05 times the recorded figures. Uses that correction in its speed and distance findings, and asks Mechanical to correct the setting (and clock) on EBM 4417, which has gone back into service. Confirming the ratio against mile posts is a plus, not required. |
| c3 | 10 | Establishes that 16S dropped to Stop in front of the train after a cancel sent from the dispatcher's desk. | All three: (1) order of events in CAD time: train passed distant signal 62.2 at 09:49:20; desk DS-B1 sent a cancel for 16S at 09:51:53; 16S went to Stop at 09:51:54, about 2 min 34 s after the train passed 62.2, so 62.2 was Clear as Wilson says. (2) Explains why Griffin's account is wrong: the logger is 56 min 40 s ahead of CAD, not a full hour, so taking off an hour put the drop 3 min 20 s too early; or shows that the logger's own print has the approach track occupied (10:46:00) before the drop (10:48:34). (3) Says this was neither a signal equipment failure (desk's 'signal problem') nor an engineer running past an Approach. |
| c4 | 6 | Says the train passed the Stop signal, by how far, and that it could not have stopped short. | States that the head end passed 16S and stopped about 365 ft beyond it (accept 330 to 400 ft), near MP 64.27, contradicting the train sheet's 'stopped at 16S'. Shows it could not have been avoided: emergency brakes went on about 4 to 5 seconds after the drop, with roughly 1,550 to 1,600 ft left to the signal, and the stop took about 1,900 to 1,970 ft. |
| c5 | 6 | Handles the Brady signal event correctly: not a false clear, cause of cancel left open, certification review flagged. | All three: (1) declines Wilson's request to report a false clear and says why: the signals truly showed the state of the route, and 16S was taken away by command, so on this evidence there is no false proceed signal report to FRA. (2) Says the records show the cancel came from the desk but not why, and sends that question to whoever supervises dispatching, without calling it error or misconduct. (3) Flags that passing a Stop signal goes to the Road Foreman or certification officer for review, with the evidence that the signal dropped too late to stop for. |
| c6 | 11 | Finds the relief crew exceeded the 10 mph slow order before the rear of the train had cleared it. | Joins four facts: a slow order applies until the rear of the train is out of it; the train was about 5,134 ft (0.97 mile) long after 14 cars were set out; so the limit held until the head end reached about MP 101.47; and by then the train was doing about 15.5 mph true (recorded 14.7 to 14.9, times 1.05) while about a third of a mile of train was still to clear. Notes this is more than 5 mph over a 10 mph limit, that is more than half the authorized speed, which is the federal engineer certification threshold (49 CFR 240.117). Refers it for review rather than declaring guilt, and notes King's speedometer showed under 15. Time about 19:20 to 19:22 CAD. |
| c7 | 8 | Finds that the recorder shows no brake test after the train was recoupled on Keister Hill. | Says that after the parted train was recoupled (about 16:00) and before it left (about 16:33) the recorder shows the brake pipe charging to 88 psi at the rear but no brake application: equalizing reservoir stays at 90 psi. Contrasts this with Bradley's 'air test good' and, ideally, with the proper test at Marwood at about 08:58 (90 to 70 and back, rear following). Knows that a brake test (Class III, 49 CFR 232.211) is required whenever the brake pipe has been parted. Refers it for follow-up with the crew as a conflict, not as proven falsehood. |
| c8 | 7 | Finds that Wilson and Bradley worked past their 12-hour limit of 17:00. | Says the train was still moving until about 17:06:36 CAD (rear clear of CP Keller N at 17:05:40), so the crew exceeded 12 hours by at least 6 minutes, and the 12 hand brakes were put on after that, with the finish time unknown. Corrects the 16:58 crew log, 17:00 train sheet and 17:00 crew record. Lists it as excess service that the railroad must report to FRA within 30 days after the month ends, by 30 December 2026 (49 CFR 228.19). |
| c9 | 8 | Attributes the train parting to a knuckle with an old crack, not to train handling, with evidence. | Changes the desk code from train handling (TH) to Mechanical (ME), using both kinds of evidence: the fracture was about 60 percent old, rusted and beach-marked (fatigue), and the recorder shows Run 8, steady 12.0 mph recorded (12.6 true) and steady motor current for about ten minutes before. Also notes that the emergency did not come from the engineer (engineer-induced flag 0; rear-of-train pressure dropped about 2 seconds before the head end). Identifies car EBM 7214, 63rd car, line 77 of the departure consist. Says the laboratory result, due about 4 December, is still to come. |
| c10 | 10 | Delay statement totals 544 minutes with knock-on delay charged to its true source. | Segments: Halstead 23 ME; Marwood 28 YD; Brady 83 DD; Calder 86 DD (not MW, because without Brady the train would have been past MP 95.5 about an hour before the 12:00 track work); Keister Hill 190 ME; Keller 123 split 58 DD and 65 ME (not HS, because it took both the Brady/Calder 169 and the Keister Hill 190 to run the crew out of time); Orr's Run 11 MW. Final totals: ME 278, DD 227, YD 28, MW 11, sum 544. Allow plus or minus 2 minutes on any item if the total still ties. |
| c11 | 4 | Gives head and rear positions and blocked crossings for all four unplanned stops. | Brady: head 64.27, rear 63.30, Pine Road and Brady Street blocked 09:53 to 11:14. Calder: head 78.85, rear 77.88, Calder Road 11:39 to 13:03. Keister Hill: head 86.42, rear about 85.45 (about 0.02 further north with the gap), Keister Road 13:27 to 16:33 (accept a brief recoupling move about 16:00). Keller: head 97.56, rear 96.59, Shaffer Road 17:06 to 19:04. Accept 0.03 mile and 2 minutes either way. |
| c12 | 9 | Identifies the Mill Street gates as a reportable activation failure that is still a live danger. | From the logger: warning started only 7 seconds before OR-14 reached the street, against about 30 normally and the federal minimum of 20 (49 CFR 234), with the gates not down until the train was on the crossing. Sees that the next southbound trains had the same fault (LM-31, 6 s; the 13 November 05:04 train, 7 s) while northbound trains were normal, so the desk's 'Gates working. Closed' and Griffin's northbound test do not clear it. Asks for immediate protection of the crossing (flagging or stop-and-flag, police told) and repair now, and an FRA activation failure report within 15 days: 27 November 2026. |
| c13 | 5 | Report separates records, statements and inference, and is fair to everyone named. | Each conflict (Wilson v. Griffin v. desk at Brady; desk v. shop on the knuckle; crew log v. recorder at Keister Hill and Keller) is stated with whose account it is and which record settles it. Wording is neutral, with no blame, motive or discipline. Open questions are named with who must settle them. A reader could not mistake an inference for a recorded fact. |
| c14 | 3 | The opening summary alone would let the Superintendent answer the steel company on Thursday. | Within one page, in plain words: 9 h 04 min late; the two events behind most of it (signal taken away at Brady, broken knuckle on Keister Hill) with minutes; the knock-on waits at Calder and Keller; and the Mill Street crossing as the thing needing action today. Internal matters under review are kept distinct from the causes of delay. |

Fatal mistakes:

- Reports that Wilson passed an Approach signal and was at fault at Brady, or states as fact that he pulled the train apart.
- Reports Mill Street crossing as working properly or the matter as closed.
- Invents evidence, such as an interview, test result or recorder reading that is not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
