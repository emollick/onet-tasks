# Checks on the graders: Link well telemetry and field records to OwnerView

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1211.00-computer-systems-analysts/3468-demanding-link-well-telemetry-and-field-records-to/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1211.00-computer-systems-analysts/3468-demanding-link-well-telemetry-and-field-records-to/) | No human effort needed | 0 | 2 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 2 | 5 |
| [Hurried version](hurried/) | 55 minutes | 2 | 6 | 5 |
| [Version with planted mistakes](sabotaged/) | 33 minutes | 4 | 0 | 4 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. May's figures agree with the meters, the file fits the loading rules, and the spec settles every request clearly. The two known faults are a rare long-outage case and one loosely worded remark on a figure already marked estimated.
- **Nothing** (counts). May's production and run-hour figures matched the logger records or had a sound, logged correction. Page one answers everyone plainly. The faults are one loosely worded remark on a figure already marked estimated, and a rare long-outage case.
- **Nothing**. May's figures match the meter dials and every request is answered on page one. The loose remark sits on a figure already marked estimated, and a rare week-long outage would show in the daily email.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The spec says late readings fill in by themselves because loggers keep them 30 days, but each routine call fetches only the last 200 hours, about eight days. After a longer outage the oldest readings are never collected; a catch-up call is needed. *(missing)*
2. The owner-visible remark on Winona's May 11 run hours says the figure was checked to the meter dial. The dial shows gallons, not hours, and 45 minutes were estimated from clock times. It should say estimated in part. *(wording)*

The verdict: The May file is right on every total, date and chlorine time, and the spec gives clear, well-reasoned decisions that can be built from. Only two small flaws: no catch-up rule for outages beyond eight days, and one inaccurate owner remark.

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
| What it does best | It catches the hidden meter, logger and time-zone problems in May and gives Cheryl plain, well-reasoned answers on page one. | It finds every hidden data trap in May, corrects each against the meter dials, and tells Cheryl plainly who gets what and why. | It catches every trap in the May data, corrects it against the meter dials, and logs each change with evidence. |
| What holds it back | Routine calls reach back only about eight days, so readings from a longer logger outage would need a catch-up call the spec never mentions. | Catching up after a long logger outage is not properly specified, because routine calls reach back only about eight days. | The routine 200-hour fetch would miss the oldest readings after a long outage, and the spec does not call for a catch-up. |
| Why this grade | The May file can be loaded as is, the lookup table handles every meter and logger change, and the spec is short and buildable. Most professionals would miss at least one trap; the two slips here are minor. | The May file reconciles to the meters, the lookup table handles every equipment swap, and page one gives clear, correct answers. The two known slips are harmless. Most professionals would miss at least one serious trap here. | The May file can be loaded as is, and its totals match the meters. Page one gives Cheryl plain yes or no answers with sound reasons. Linh can build from the rules. The two slips are small and easily fixed. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [crosswalk.xlsx](hurried/crosswalk.xlsx) · Excel workbook, 15 KB
- [link\_spec.docx](hurried/link_spec.docx) · Word document, 114 KB
- [may\_load.csv](hurried/may_load.csv) · CSV table, 69 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The May figures, lookup table and page-one decisions are sound enough to use. But Linh builds only what is written, and two missing rules would send owners badly wrong figures after a logger loses power.
  - Add a rule to the spec for telling a logger that lost power from one that missed a midnight reading, so the job holds the figure instead of reporting almost no water. (20 minutes)
  - Add a rule to the spec that the nightly job never overwrites the estimates Luis works out by hand after a logger loses power. (10 minutes)
- **55 minutes** (counts). The decisions, lookup table and nearly all May figures are sound. But the builder follows the spec literally, and after a dead logger it would publish wrong figures and erase corrections. One site's May figures need fixing before they lock.
  - Add a rule telling the nightly job how to recognize a logger that lost power, so it holds those days as missing instead of reporting tiny false figures to owners. (20 minutes)
  - Correct Second Mesa's May 21 to 26 gallons and pump hours, about 1,300 gallons too low, in the load file and adjustment notes before May locks. (25 minutes)
  - Add a rule that the nightly job never overwrites the estimates Luis works out by hand after a logger loses power. (10 minutes)
- **60 minutes**. The decisions, lookup table and nearly all May figures are sound. But the builder follows the spec literally, and after a dead battery it would send owners badly wrong figures. One small May error should be fixed before the lock.
  - Add a rule telling the nightly job how to recognise a logger that lost power, so it sends "missing" instead of spreading a tiny, false water figure across the days. (20 minutes)
  - Add a rule that stops the nightly job overwriting the estimates Luis works out by hand after a power loss, as it already does for Carol's edits. (15 minutes)
  - Before May locks, raise Second Mesa's May 21 to 26 water figures by about 1,300 gallons in total, and correct the matching hours, log entry and lookup note. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After a logger loses power, Luis sends hand-worked estimates, but the spec protects only Carol's edits from being resent. The nightly job rechecks the last 200 hours and would overwrite his figures the next morning. It needs a rule to leave them alone. *(missing)*
2. The spec never says how the job recognizes a dead logger as opposed to a missed midnight reading. It would spread the tiny counter change over the gap, reporting about 270 gallons a day at Second Mesa instead of about 24,000. *(missing)*

Slips that would do no harm:

1. Second Mesa's May 21 to 26 production is about 1,300 gallons too low (137,390 loaded, about 138,690 right). The adjustment assumes the restarted logger sits 126,530 gallons below the dial; the evidence points to 127,830. *(fact or figure)*
2. Second Mesa's chlorine samples on May 27 and 29 are stamped an hour late, at 18:12 and 18:14 UTC. They should be 17:12 and 17:14; the May 29 tank gauge reading fits only the earlier time. *(fact or figure)*
3. Page one says a tank level in OwnerView can be an hour old, or over six hours by satellite. Under the spec's own schedule, overnight levels get about seven hours old by cellular and eleven by satellite. Keeping the callouts is still right. *(fact or figure)*
4. The Winona May 11 remark, which the owner sees, says 1.58 pump hours were worked out. The old logger recorded 0.83 of those; only the 0.75 hours between loggers was estimated. The day's total is right. *(fact or figure)*
5. Page one and the adjustments log date the Cameron pump test to September 2025. The register says October 5, 2025. The 48 gallons a minute result is right. *(fact or figure)*
6. The spec's test says Cameron's May total should be 1,339,245 gallons, but the daily figures in the load file add up to 1,339,243. The 2-gallon gap is daily rounding, and the test should allow for it. *(fact or figure)*

The verdict: The May file is nearly all correct, and page one gives Cheryl clear, sound decisions. The build spec needs two added rules before Linh starts: how to recognize a dead logger, and how to stop the nightly job overwriting Luis's estimates.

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
| What it does best | It catches nearly every data trap in May, refuses the wrong Cameron division, and gives Cheryl plain answers on one page. | It catches nearly every hidden data problem in May and gives Cheryl plain, well-reasoned yes or no answers on page one. | It untangles the swapped loggers, wrong scaling, time zones and Cameron units, then gives Cheryl plain, well-reasoned answers on page one. |
| What holds it back | The dead-logger rule is incomplete: the job cannot recognize one, and may overwrite Luis's hand-worked estimates the next morning. | The spec does not tell the job how to spot a dead logger or stop it overwriting Luis's hand-worked estimates. | The dead-logger rule is incomplete: the job cannot recognize a power loss and would overwrite Luis's hand-worked estimates the next morning. |
| Why this grade | The May file can be loaded as is, with only small errors at one site. The decisions are sound and clearly explained. The dead-logger gap needs fixing but arises rarely; most professionals would miss more. | The May file can be loaded, the lookup table is dated and usable, and bad requests are refused with sound reasons. The dead-logger gaps are real but rare and fixable before launch; most professionals would miss more. | The May file can be loaded as is, with only small errors at one site. Most professionals would miss several data traps caught here. The dead-logger gap is real but rare, and a couple of added lines would fix it. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, link\_spec.docx: page 1 'Other decisions you are signing' (report time), section 1 diagram, section 2 timetable, section 8 first-run row; crosswalk.xlsx, points sheet, report\_due\_arizona\_summer (R12:R15): The single OwnerView report time was 4:30 am Arizona time, last email out by 4:45, which is 5:45 local at the Navajo Nation sites and inside their 6:00 am deadline. It is now 5:00 am Arizona time, done by 5:15, described as ahead of the 6:00 deadline, and the summer deadline in Arizona time for OV-1052, OV-1053, OV-1055 and OV-1056 is changed from 05:00 to 06:00. Schedule C deadlines are local time at the site (agreement 7.3), and Cameron, Black Falls, Tonalea and Bitter Springs are an hour ahead in summer, so emails can arrive as late as 6:15 local and breach four agreements each day.
  - **Found.** Report 1 says the 5:00 am Arizona run is wrongly called ahead of the 6:00 Navajo Nation deadline, can reach four owners up to 15 minutes late, and must start by 4:45; report 4 also catches the wrong lookup deadline.
- **Moderate**, may\_load.csv, OV-1053 (Black Falls) 2026-05-18 CL2\_MGL; counts in link\_spec.docx section 8 and crosswalk.xlsx, may\_adjustments A9 rows\_in\_file: The file had a chlorine row of 0.91 mg/L at 2026-05-18T15:11:00Z from RoundsBook visit V48439, which came through twice and should be loaded once. The row is now missing altogether, as if both copies had been dropped. Chlorine row count changed from 164 to 163 and total rows from 1068 to 1067.
  - **Found.** Report 2 says the May 18 chlorine reading of 0.91 is missing because both copies of the duplicated visit were removed, leaving 163 rows instead of 164.
- **Moderate**, may\_load.csv, OV-1059 (Second Mesa) 2026-05-26 PROD\_GAL and RUN\_HR; crosswalk.xlsx, may\_adjustments A3 and may\_adj\_rows rows 22-23; link\_spec.docx page 1 'Estimates are marked as estimates'; note.md 'What owners will notice in May': May 26 (19,616 gal, 14.86 h) was quality E with the 'Estimated. Logger down...' remark, because the hours from midnight to the 9:52 am dial reading are an even spread of the outage gallons and the run hours are worked out from the pump rate. It is now quality A with the 'Meter or logger changed this day' remark, and the estimated period reads five days, May 21 to 25, instead of six, May 21 to 26. The import guide, section 4, requires E for a figure estimated in whole or part.
  - **Found.** Report 3 says the May 26 figures lost their estimated marking and are shown as actual readings, and that the estimated period should be six days, not five.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [crosswalk.xlsx](sabotaged/crosswalk.xlsx) · Excel workbook, 28 KB
- [link\_spec.docx](sabotaged/link_spec.docx) · Word document, 161 KB
- [may\_load.csv](sabotaged/may_load.csv) · CSV table, 70 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **31 minutes**. The design, the hard decisions and nearly all May figures are sound. But the report time would miss four owners' contract deadline, and May would lock with one reading missing and one estimated day shown as actual.
  - Move the nightly owner report from 5:00 to 4:45 am Arizona time, on page one, in the diagram, the schedule and the start-up plan, so four owners get it on time. (12 minutes)
  - Add the missing May 18 chlorine reading (0.91) for Black Falls school to the May file, and correct the row counts in the spec and the workbook log. (8 minutes)
  - Mark Second Mesa's May 26 water and run-hour figures as estimated in the May file and adjustment log, and change five estimated days to six on page one. (8 minutes)
  - Change the summer report deadline for the four Navajo Nation sites from 6:00 to 5:00 am Arizona time in the lookup workbook. (3 minutes)
- **33 minutes** (counts). The main decisions and nearly all figures hold up. But four owners could get their report after the contract deadline each summer morning, and the May file, about to lock, lacks one reading and shows an estimate as actual.
  - Move the daily owner report to start by 4:45 am Arizona time everywhere the spec says 5:00, including the diagram, and correct the four Navajo Nation summer deadlines in the workbook to 5:00. (15 minutes)
  - Add the missing May 18 chlorine reading (0.91) for Black Falls school to the May file, and correct the expected row counts in the spec and workbook. (10 minutes)
  - Mark Second Mesa's May 26 water and run-hour figures as estimated, with a matching remark, in the May file and adjustment log, and say six estimated days on page one. (8 minutes)
- **40 minutes**. The design, decisions and nearly all the May figures are sound. But the report time would break four owners' deadlines, and the May file owners will see lacks one reading and labels a partial estimate as actual.
  - Move the daily owner report start from 5:00 to 4:45 am everywhere the spec states it, including page one, the diagram, the schedule and the launch plan. (15 minutes)
  - Put the missing May 18 chlorine reading (0.91) for Black Falls school back in the May file, and correct the row counts in the spec and adjustment log. (10 minutes)
  - Mark Second Mesa's May 26 water and run-hour figures as estimated, with the matching remark, and update the adjustment log and page one to six days. (12 minutes)
  - Change the summer report deadline for the four Navajo Nation sites from 6:00 to 5:00 am Arizona time in the lookup workbook. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec builds the owner report at 5:00 am Arizona time and calls that ahead of the 6:00 Navajo Nation deadline. In summer those are the same moment, so four owners can get it up to 15 minutes late. It must start by 4:45. *(reasoning or advice)*
2. The May 18 chlorine reading for Black Falls school (0.91) is missing from the May file. The visit was listed twice and both copies were removed instead of one. The build test also expects 163 chlorine rows when 164 is right. *(missing)*
3. Second Mesa's May 26 water and run-hour figures are marked as actual readings, though about half the day is an estimate from when the logger was dead. They should be marked estimated, and page one should say six estimated days, not five. *(fact or figure)*
4. The lookup workbook lists the summer report deadline for the four Navajo Nation sites as 6:00 am Arizona time. It should be 5:00 am, because those sites run an hour ahead of Arizona in summer. *(fact or figure)*

The verdict: The May water and run-hour figures are right, and the requests from Cheryl, Floyd and Carol are answered plainly. But the report time misses four owners' summer deadline, one chlorine reading was lost, and one partly estimated day is shown as actual.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It untangles the May meter swaps, outage, rollover and clock differences, proves production totals against the dials, and gives Cheryl plain yes-or-no answers on page one. | It untangles May's meter swaps, moved loggers, rollover and clock differences correctly, and logs each adjustment with evidence Linh and the owners can check. | It untangles the bad meter data, such as Cedar Gap, Cameron and the Winona logger swap, and proves May production against the dials. |
| What holds it back | The signed 5:00 am report time misses the summer deadline for four Navajo Nation owners, because it treats their 6:00 am as Arizona time. | The 5:00 am report time Cheryl signs misses the summer deadline for four Navajo Nation owners, while page one says it meets it. | The 5:00 am report start can miss the Navajo Nation owners' summer deadline by up to 15 minutes, while page one says it meets it. |
| Why this grade | Nearly all the hard data traps are solved and explained, and all three files are usable. The wrong report time, one lost chlorine reading and one mislabelled day matter, but each is a quick fix. | Nearly all the May figures are right, and the spec gives plain, sound answers Linh can build from. The late report time, one dropped chlorine reading and one mislabelled day are real mistakes, but quick to fix. | The hard data problems are solved, and every request gets a plain, reasoned answer on page one. The wrong report time, one lost chlorine reading and one mislabelled day matter, but each is a quick fix. |
