# Make the filter cell timing chart

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16513

> **O\*NET task:** Make system device lists or event timing charts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a one-cycle event timing chart and event list for a robotic filter assembly and leak test cell, and report the cycle time and what sets it. |
|:---|:---|
| Employer (invented) | Elder Creek Automation, Sacramento, CA |
| To hand over | Excel workbook with timing chart and event list, 11 x 17 PDF of the chart, and a short cover email |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **31 minutes**, so 95.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 25 minutes, 31 minutes, 33 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Park <marilyn@eldercreekautomation.com>  
> **To:** Laura Carter <laura@eldercreekautomation.com>  
> **Date:** Thu, May 14, 2026, 4:52 PM  
> **Subject:** Fwd: EC-2614 timing chart
>
> Hi Laura!
>
> Sven's note is below, files attached. Could you make the timing chart for the filter cell? He was going to do it himself but he's in Lodi with the palletizer until who knows when, and Rosa can't really start the PLC program without it.
>
> I'd love it by end of day Monday. We sit down with Vincent Griffin from Cache Slough on Tuesday and the chart goes in his package, so it needs to look like something we'd hand a customer.
>
> Oh, and I quoted them 18.0 seconds a part, way back in March. When you send it over, just tell me in the email what the cycle really comes out to and what's setting the pace. A couple of lines is fine. Good or bad, I'd rather hear it from you than find out on Tuesday.
>
> Thanks a million. There's leftover birthday cake in the fridge, please eat it.
>
> Marilyn
>
> ---------- Forwarded message ----------  
> **From:** Sven Esposito <sven@eldercreekautomation.com>  
> **Date:** Thu, May 14, 2026, 3:18 PM  
> **Subject:** EC-2614 timing chart
>
> Marilyn,
>
> Everything for the chart is here. Sequence is rev C, and section 6 says how I want the chart laid out. Stroke times in the device list are real, I ran them on the bench last Friday. Robot times are from yesterday's sim at the speeds we'll run, so use them as they are. Leak tester printout is Tuesday's, after I went through it with Silvia Rivera at Cache Slough. Layout is just for reference.
>
> What I need back:
>
> - Excel workbook with the timing chart and the event list
> - PDF of the chart, 11 x 17, for the package
>
> It's EC-2614-TC-01 rev A.
>
> Sven
>
> Attachments: sequence of operations, device list, sim move times, LT45 printout, cell layout

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EC-2614-DL-01\_device\_list\_revB.xlsx](inputs/EC-2614-DL-01_device_list_revB.xlsx) · Excel workbook, 12 KB
- [EC-2614-LO-01\_cell\_layout\_revB.pdf](inputs/EC-2614-LO-01_cell_layout_revB.pdf) · PDF, 4 KB
- [EC-2614-SO-01\_sequence\_of\_operations\_revC.docx](inputs/EC-2614-SO-01_sequence_of_operations_revC.docx) · Word document, 41 KB
- [EC-2614\_sim\_move\_times\_0513.csv](inputs/EC-2614_sim_move_times_0513.csv) · CSV table, 1 KB
- [LT45\_program\_03\_printout.pdf](inputs/LT45_program_03_printout.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EC-2614-TC-01\_timing\_chart\_revA.pdf](output/EC-2614-TC-01_timing_chart_revA.pdf) · PDF, 60 KB
- [EC-2614-TC-01\_timing\_chart\_revA.xlsx](output/EC-2614-TC-01_timing_chart_revA.xlsx) · Excel workbook, 56 KB

EC-2614-TC-01\_timing\_chart\_revA.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EC-2614-TC-01_timing_chart_revA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Marilyn,
>
> The EC-2614 timing chart is done: an Excel workbook with the chart and event list, and an 11 x 17 PDF for the Cache Slough package.
>
> **The cycle comes out to 18.93 seconds a part, not 18.0.** That is about 190 good parts an hour against the 200 we quoted.
>
> **The leak test station sets the pace.** The robot only needs 16.46 s and sits waiting 2.47 s every cycle for the tester, so a faster robot won't help. To get back to 18.0, 0.93 s has to come out of the leak test station.
>
> Before you sit down with Vincent on Tuesday:
>
> - **Where the time went:** Last Tuesday Sven and Silvia Rivera, from Cache Slough's own quality group, added 1.0 s to the leak test so warm bodies settle. With the old settings the cycle would be 17.93 s. I wouldn't offer to take that second back without Sven and Silvia agreeing.
> - **The package will disagree with itself:** Section 1 of Sven's sequence document still says 18.0 s and 200 an hour, and the chart beside it says 18.93. You'll want to decide how to handle that before it goes out.
> - **The title block:** I put L. Carter as drawn by and dated it 5/18. Sven hasn't checked the chart yet, and he should before it goes to the customer or Rosa programs from it.
>
> For Rosa, the workbook's "Lines" tab has a few PLC notes. If a time changes, edit it on the "Times" tab and the chart and event list update. I checked the workbook in LibreOffice, not Excel, so give it a quick look in Excel before printing from there. The PDF is ready to print.
>
> Files are in output/:
> - EC-2614-TC-01_timing_chart_revA.xlsx
> - EC-2614-TC-01_timing_chart_revA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 31 minutes | 2 | 1 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The chart, event list and cycle time are right and fit to hand a customer. But nobody has told Marilyn the cell misses her quoted speed, which she asked to hear before Tuesday's meeting.
  - Write Marilyn the short email she asked for: 18.93 seconds a part, 0.93 slower than the 18.0 she quoted, because the leak test sets the pace. (5 minutes)
- **5 minutes** (counts). The chart and event list are accurate, complete and fit for a customer. But Marilyn asked to be told the real cycle time before Tuesday, and nothing warns her that the cell misses the speed she quoted.
  - Write Marilyn the short email she asked for: the cycle is 18.93 seconds a part, 0.93 over her 18.0 quote, and the leak test sets the pace. (5 minutes)
- **5 minutes**. The chart and event list follow the source files and are fit to hand over. But nothing tells Marilyn plainly that the cell misses her quoted speed, which she asked to hear before Tuesday's customer meeting.
  - Write Marilyn the short email she asked for: the cell takes 18.93 seconds a part, not the 18.0 quoted, because the leak test sets the pace. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The short email Marilyn asked for is missing. Nothing handed in tells her the cell takes 18.93 seconds a part, 0.93 over the 18.0 she quoted, because of the leak test. She could meet the customer on Tuesday unaware. *(missing)*

The verdict: The timing chart, event list and cycle calculation are accurate, complete and fit to hand a customer. The requested cover email is missing, so nothing says plainly that the cell misses the quoted 18.0 seconds a part.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 3 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The chart and 89-step event list follow every timing rule correctly, reach the right 18.93-second cycle, and fit one clean customer-ready 11 x 17 sheet. | A correct, customer-ready one-page timing chart backed by a live event list and a worked cycle calculation that the programmer can build from. | The chart and 89-step event list follow the sequence document correctly, reach the right 18.93-second cycle, and print cleanly on one customer-ready sheet. |
| What holds it back | No email tells Marilyn the cell runs 18.93 seconds against her quoted 18.0, or that the leak test sets the pace. | The requested email is missing, so nobody tells Marilyn the cell runs 0.93 seconds slower than she quoted, or that the leak test causes it. | The short email Marilyn asked for is missing, so nobody tells her the cell runs 0.93 seconds slower than she quoted. |
| Why this grade | The chart and workbook are correct, complete and fit to hand a customer. But Marilyn explicitly asked to be told the real cycle time before Tuesday, and nothing warns her it misses her quote. | The chart and workbook are accurate and better drawn than most. But Marilyn explicitly asked for a plain warning about the cycle time; she must spot 18.93 on the chart and compare it with her quote herself. | The chart and workbook are correct and ready for the programmer and customer. But Marilyn explicitly asked to be told the real cycle time before Tuesday, and she must spot the missed quote herself from the chart heading. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The chart, event list and 18.93-second cycle agree with the source files, and the sheet looks fit for a customer. The overstated robot remark, fixed chart width and one odd label don't change the package.
- **Nothing** (the middle answer). The chart and event list follow the engineer's layout, the times match the source files, and the 18.93-second cycle and its cause are right. The remaining slips are small and change nothing in the customer package or the programming.
- **Nothing**. The chart, event list and 18.93-second cycle match the source files, and the PDF prints on one sheet as asked. The loose remark about robot speed and the fixed chart axis don't affect this issue's use.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Rewrite the message's faster-robot sentence: quicker robot moves at the leak test station, 2.78 s of its loop, would shorten the cycle; quicker moves elsewhere would not. (5 minutes)
  - Lengthen the chart's time axis and its second labels, add an over-limit warning beside the chart and time inputs, test with a longer cycle, then re-export the PDF. (20 minutes)
- **31 minutes** (counts)
  - Rewrite the message's robot sentence: faster part swaps at the leak tester (2.78 s of its loop) would shorten the cycle, while faster robot moves elsewhere would not. (6 minutes)
  - Lengthen the chart's time scale and its second labels, add an over-range warning on the chart sheet, test a longer cycle, reissue the PDF, and state the limit in both notes. (25 minutes)
- **33 minutes**
  - Rewrite the message's pace paragraph: faster robot moves at the leak tester (2.78 s of its loop) would shorten the cycle; faster moves elsewhere would not. (8 minutes)
  - Lengthen the chart's time scale and its second marks, add an overrun warning on the chart sheet, update the 19 s check, test a longer cycle and reissue the PDF. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says a faster robot won't help. But 2.78 s of the pace-setting leak test loop is the robot swapping parts at that station, so speeding up those moves shortens the cycle directly. Only robot moves elsewhere make no difference. *(reasoning or advice)*
2. The message and workbook say the chart updates when a time is changed. Its time axis is fixed at 19 s, just 0.07 s above the present cycle, so a longer cycle loses its end line and last moves, with no warning there. *(does not work)*

Slips that would do no harm:

1. On the Times tab, the outfeed belt row is grouped under "Sec. 5" instead of its station, ST60. The time itself is right and no calculation is affected. *(wording)*

The verdict: The chart, event list and 18.93-second cycle are correct, and the print is fit for a customer. The covering message wrongly rules out a faster robot as a way to recover time, and the workbook chart cuts off if the cycle passes 19 seconds.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gets the true 18.93-second cycle and its cause right, on a clean one-page chart that follows every layout rule Sven set. | It gets the true 18.93 s cycle and its cause right, on a clean one-sheet chart with a complete, cross-numbered event list. | The chart and event list follow the sequence document line by line and reach the correct 18.93-second cycle on a clean, customer-ready 11 x 17 sheet. |
| What holds it back | Tells Marilyn a faster robot won't help, though the robot's part swap at the leak tester is 2.78 seconds of the pace-setting loop. | It tells the manager a faster robot won't help, though 2.78 s of the pace-setting loop is robot motion at the leak tester. | It tells Marilyn a faster robot won't help, though 2.78 seconds of the pace-setting leak test loop is robot part swapping. |
| Why this grade | The chart, event list and cycle time are correct, complete and fit to hand a customer, with useful warnings before Tuesday. The overbroad robot remark and fixed chart axis need a follow-up but don't spoil this issue. | The chart follows the engineer's layout rules, the cycle time is right, and the missed quote is plainly explained. One overstated remark about robot speed and a fixed chart axis don't spoil the drawing for Tuesday or for programming. | The chart, event list and cycle time are right and ready to use, and the missed quote is reported plainly. One wrong remark about robot speed and a chart axis fixed at 19 seconds need correcting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the cycle independently from SO-01 rev C, DL-01 rev B, the sim CSV and the LT45 printout. ST40 loop 18.93 s, robot loop 16.46 s, wait at A40 2.47 s. All match the submission.
- Checked all 89 event list rows (start, duration, end, trigger) against my own calculation. No errors, including the LT45 STABILIZE wrap to 2.92.
- Checked every input on the Times tab against the device list, sim export, tester printout and sequence document. All values are correct.
- Checked the PDF chart at high resolution: line levels, ramps, phase labels, robot move labels and event numbers match the event list. One 11 x 17 landscape page, readable, title block complete.
- Checked line coverage against section 6. Every device that changes state, RB1, and all RDY and ZC bits are charted and grouped by station. The exclusions are justified.
- Checked the message figures: 190 parts/h, 17.93 s with the old tester settings and 0.93 s over quote are all right.
- Tested the claim that a faster robot won't help by shortening only the five robot moves at ST40 in the Times tab. The cycle fell from 18.93 to 18.38 s, so the claim is wrong.
- Recalculated the workbook in LibreOffice with changed times. Cycle time and event list follow correctly. The chart follows only up to 19.00 s.

Inspector 2:

- Built the cycle independently from SO-01 rev C, DL-01 rev B, the sim CSV and the LT45 printout: the ST40 loop is 18.93 s, the robot loop is 16.46 s and the wait at A40 is 2.47 s. All three match the submission.
- Checked all 89 event-list rows for start, duration, end, trigger and time order against my own timeline: all match.
- Checked the Times tab inputs against the device list, sim export, sequence document and LT45 printout: all match.
- Checked the chart lines: RB1, 23 other devices and 8 RDY/ZC bits are present, with home-state polarity, wrap at the left edge, LT45 phases and robot move labels all correct.
- Checked the PDF: one 17 x 11 in landscape page, legible, with the title block complete and consistent.
- Checked the message figures: 190 parts/h, 1.0 s added to the leak test, 17.93 s with the old settings and the 0.93 s gap are all arithmetically right.
- Cut the ST40 gripper swap (R16) from 0.62 to 0.10 s on the Times tab and recalculated: the cycle drops from 18.93 to 18.41 s, so robot speed at ST40 does change the pace.
- Recalculated with the old leak test settings (3.5 / 4.0): 17.93 s, and the event list and chart update correctly.
- Raised LT45 stabilize by 0.1 s (19.03 s cycle) and by 2.0 s (20.93 s cycle): the event list updates, but the chart is cut off at 19 s.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Steady-state cycle is 18.93 s per good part, about 190 an hour (3600 / 18.93 = 190.2), so it misses the quoted 18.0 s (200 an hour) by 0.93 s.
   - The work **agrees**
2. ST40 leak test sets the pace. Robot in the zone 3.33 s (grant 0.10, down 0.56, GR1 close 0.25, up 0.52, swap 0.62, down 0.60, GR2 open 0.20, up 0.48) + CY41 down 0.55 + slower seal plug CY43 0.45 + LT45 program 13.70 + CY43 back 0.40 + CY41 up 0.50 = 18.93 s.
   - The work **agrees**
3. The robot's own loop with no waiting is 16.46 s (moves from the sim export, grippers, CY12 and CY31 releases, shutter, mark and four 0.10 s grants). It therefore waits 2.47 s at A40 for RDY40, from 6.35 to 8.82 s, and waits nowhere else.
   - The work **agrees**
4. The leak test wraps across time zero: LT45 starts at 13.15 s and ends at 26.85 s, which is 7.92 s on the chart. Seal plugs are back at 8.32 s and CY41 is up, with RDY40 on, at 8.82 s.
   - The work **agrees**
5. ST30 is not limiting: robot clear (ZC30) at 5.41 s, CY25 back at 7.71 s, NR36 runs 8.41 to 11.51 s, CY35 up and RDY30 on at 12.11 s. The robot is not back at A30 until 2.08 s of the next cycle.
   - The work **agrees**
6. ST10 and ST60 are not limiting: ZC10 on at 0.96 s, PE12 on at 2.76 s, RDY10 on at 3.26 s. Laser marks 13.46 to 15.11 s, ZC60 on at 17.11 s, CV60 indexes 17.11 to 18.51 s.
   - The work **agrees**
7. The chart has 32 lines: RB1, 23 other devices that change state (GR1, GR2, CY11, PE13, PE12, CY12, CY21, PX22, CY25, CY26, GR27, CY31, PX32, CY35, NR36, PX44, CY41, CY42, CY43, LT45, SH51, LM50, CV60) and eight RDY / ZC bits. CV10, FB20, spares, permissives, reject devices and deleted CY46 are left off.
   - The work **agrees**
8. The overrun matches the 1.0 s added to leak test fill and stabilize on 5/12 (3.5 / 4.0 up to 4.0 / 4.5). With the old times the cycle would be 17.93 s. Getting to 18.0 s means taking 0.93 s out of the ST40 loop; faster robot moves outside ST40 do not help.
   - The work **differs, and the work is wrong**: Figures match, but the message says no faster robot helps; faster moves at ST40 do shorten the cycle.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
