# Assess whether two control systems can share one operator

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › everyday assignment for O\*NET task 16395

> **O\*NET task:** Analyze complex systems to determine potential for further development, production, interoperability, compatibility, or usefulness in a particular area, such as aviation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether one night operator can safely run a utility's separate electric and water control systems from a single console, and what must change first. |
|:---|:---|
| Employer (invented) | Llano Grande Engineering, McAllen, TX (client: Mirasol Public Utilities Board) |
| To hand over | Excel compatibility assessment workbook and a two to three page Word letter |
| Time a person needs from scratch | **30 hours** (three estimates: 29, 30, 32) |
| Left for a person after the AI | **75 minutes**, so 95.8% of a person's time is saved (three judges: 74 minutes, 75 minutes, 85 minutes) |
| Mistakes that matter | **5**, and 6 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Reggie Valdez, Operations Superintendent, Mirasol Public Utilities Board  
> **To:** Kimberly Cooper <kcooper@llanograndeeng.com>  
> **Cc:** Liam Fisher <lfisher@llanograndeeng.com>  
> **Date:** Monday, May 11, 2026, 9:42 AM  
> **Subject:** One person, two systems on nights?
>
> Hey Kimberly,
>
> Good having Liam out here last month. He drank all our coffee, but he was good company.
>
> So here's where we're at. Starting Monday, October 5, we want one person covering electric and water from 10 PM to 6 AM at a single console in the electric dispatch room. GridSight and AquaView both stay. What I need from your shop is whether the two can really be worked side by side by one person, and if not, what has to change first.
>
> Two things, please:
>
> 1. An Excel workbook with the compatibility assessment. Go through the two systems item by item: what matches, what clashes, how serious each clash is, and what to do about it. Use Timothy's option numbers so he can go straight to work. Put your check of the night alarm load and the console screens in there too, with the numbers behind them.
> 2. A letter in Word, two or three pages, addressed to Amber Olson, our GM. Give her a straight answer, yes, no or yes with conditions, plus what to buy or change, what it costs, and whether it's done by October 5. It goes in her board packet.
>
> We've got \$25,000 set aside for changes. The console itself is already paid for separately, so only the add-ons on Timothy's list count against that. The board votes Tuesday, May 26, and nothing gets ordered before then. I'd need both files by Wednesday the 20th.
>
> Attached are the display standards for both systems, the April alarm exports, Timothy's change list, the console drawing, and Liam's notes.
>
> If it's a no, just say so. I'd rather hear it now than in October.
>
> Thanks,  
> Reggie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AquaView\_HMI\_Style\_Guide\_WW-HMI-02\_r5.docx](inputs/AquaView_HMI_Style_Guide_WW-HMI-02_r5.docx) · Word document, 125 KB
- [GridSight\_Display\_Standard\_ED-STD-014\_r3.pdf](inputs/GridSight_Display_Standard_ED-STD-014_r3.pdf) · PDF, 109 KB
- [HMI\_change\_options\_2026-05-06.xlsx](inputs/HMI_change_options_2026-05-06.xlsx) · Excel workbook, 8 KB
- [Ops\_console\_layout\_MPUB-OC-01\_revB.pdf](inputs/Ops_console_layout_MPUB-OC-01_revB.pdf) · PDF, 5 KB
- [Site\_notes\_night\_shift\_2026-04-22\_23.docx](inputs/Site_notes_night_shift_2026-04-22_23.docx) · Word document, 38 KB
- [aquaview\_alarm\_export\_2026-04.csv](inputs/aquaview_alarm_export_2026-04.csv) · CSV table, 359 KB
- [gridsight\_alarm\_export\_2026-04.csv](inputs/gridsight_alarm_export_2026-04.csv) · CSV table, 221 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MPUB\_Night\_Console\_Compatibility\_Assessment.xlsx](output/MPUB_Night_Console_Compatibility_Assessment.xlsx) · Excel workbook, 245 KB
- [MPUB\_Night\_Console\_Letter\_to\_GM.docx](output/MPUB_Night_Console_Letter_to_GM.docx) · Word document, 40 KB

MPUB\_Night\_Console\_Letter\_to\_GM.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MPUB_Night_Console_Letter_to_GM.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MPUB_Night_Console_Letter_to_GM.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Reggie,
>
> The assessment workbook and the three-page letter to Amber are ready. The letter needs Kimberly's signature.
>
> **The answer is yes, with two conditions.** As the systems stand today it's a no, and if you can't commit to both conditions it stays a no.
>
> 1. **The changes go in first.** Purchases come to \$16,080 of your \$25,000: A2, A3, C3 and C4 on Timothy's list. Seventeen other items on his list cost nothing. Everything together takes about 101 hours of your staff's time.
> 2. **A second person is seated for planned switching and forecast storms.** A switching order ties the dispatcher to the radio for up to 41 minutes at a time, and an urgent water alarm needs action in under 5. Your on-call supervisor is 25 to 40 minutes out.
>
> **October 5 works** if orders go out May 27. The last safe day is June 8. That allows one week to load the screens and four weeks of training, which are my estimates.
>
> **Night alarms in April, after the changes:**
>
> | | Alarms per night, April | After the changes | Busiest 10 minutes, after |
> |---|---|---|---|
> | 26 ordinary nights | 47 | 26 | 4 |
> | 2 storm nights (April 9 and 17) | 222 | 196 | 25 |
>
> More than 10 alarms in 10 minutes is too many for one person.
>
> **Two things to act on:**
> - **Monitors:** tell the console supplier before June 30 that you want the 1920 x 1080 ones (C2, no charge). Most text is too small on the ones drawn.
> - **A1, the free red/green swap:** please don't use it. The plant room screens would then contradict the lights on the pump panels.
>
> **Questions for you:**
> - How many switching nights do you really have? Raul said about two a week, but the April log shows only one night. I used two, which is about 312 second-person hours a year. That pay isn't in the \$25,000.
> - When does the console arrive? I found no date, and it needs to be in by August 26 for training.
> - Who covers breaks? One person can't leave the console for eight hours.
> - Is Pedro all right with A2? It changes every water screen, including the plant rooms and tablets. He should agree before you order.
>
> The alarm count covers 28 April nights, before storm season. Run it again after the first summer storms.
>
> Files are in output/:
> - MPUB_Night_Console_Compatibility_Assessment.xlsx
> - MPUB_Night_Console_Letter_to_GM.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 5 | 6 |
| Without it | 57 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The answer, costs, alarm counts and two-person rule are sound and well supported. But one recommended setting makes unread water alarms easier to wipe, one pass/fail test cannot be passed, and the board letter misstates a deadline and omits a needed agreement.
  - Rework the water alarm settings so one alarm can still be cleared alone, or keep right-click until that is proven, and correct the risk rating and key tables. (25 minutes)
  - Correct the letter's and workbook's June 8 last order date to an earlier one that leaves time for the final check and any repairs before October 5. (10 minutes)
  - Tell the general manager that the \$11,800 symbols also change plant control rooms and tablets, and that the water operations lead must agree before ordering. (10 minutes)
  - Rewrite the start-or-stop test for water settings, because a typed value is also sent by clicking elsewhere, and say how that remaining risk is handled. (10 minutes)
- **57 minutes** (counts). The answer, costs, alarm counts and screen checks are sound and usable. But one start-up test cannot be passed as written, one setting weakens alarm handling, and the board letter leaves out a side effect and overstates the ordering deadline.
  - Tell the general manager in the letter that the \$11,800 symbols also change plant control rooms and tablets, and that the water operations lead must agree before ordering. (12 minutes)
  - Rewrite the go/no-go test for typed water settings, which also send when you click elsewhere, so it can be passed and names a safeguard for that risk. (15 minutes)
  - Rework the right-click change so staff can still acknowledge one water alarm at a time, or make it wait until another way is proven, and correct the risk rating. (20 minutes)
  - Replace June 8 as the last safe order date, in letter and workbook, with an earlier date that leaves time for the final check and any fixes. (10 minutes)
- **70 minutes**. The answer, costs and alarm counts are sound and usable. But the Board is not told the symbols affect other sites, one setting makes unread alarms easier to clear, and a start test and order deadline are wrong.
  - Tell the Board in the letter that the \$11,800 symbols also change plant control rooms and tablets, and that the water operations lead must agree before ordering. (15 minutes)
  - Rework the right-click change so operators can still acknowledge one water alarm, or make finding a replacement a condition, and correct the related settings and risk rating. (30 minutes)
  - Fix the go/no-go test on water settings: a typed value is also sent by clicking elsewhere, so the test as written would fail and block the start. (15 minutes)
  - Move the last safe order date earlier than June 8 in the letter and workbook, leaving time for the final check and any repairs. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The go/no-go test says do not start unless a water setpoint needs Enter or a confirm step. AquaView also sends a typed value when you click elsewhere, and no recommended change stops that. The test would fail and block October 5. *(reasoning or advice)*
2. The new settings remove right-click, the only documented way to acknowledge one water alarm, leaving only a key that clears every site. The workbook still lowers this hazard from High to Medium, though unread alarms become easier to wipe. *(reasoning or advice)*
3. The letter calls June 8 the last safe day to order. Ordering then ends training on October 5 itself, with no time for the required go/no-go check or any fix. The real cutoff is earlier. *(fact or figure)*
4. The letter rejects the free color swap because it changes plant rooms and tablets, but never says the \$11,800 symbols do too. It also omits that the water operations lead must agree before the order goes in. *(missing)*
5. One of the six operators who will rotate through this seat is red-green color deficient, according to the site notes. Neither file mentions this; the workbook cites only a general population figure, missing the strongest local reason for the new symbols. *(missing)*

Slips that would do no harm:

1. The letter says a pump starts on the first click. The first click only opens the pump's control window; START then acts at once with no confirmation. The hazard is real but misdescribed. *(fact or figure)*
2. The letter says the new symbols take red and green off the water screens. Alarms keep red, and the workbook says the green START and red STOP buttons are still to be confirmed with the vendor. *(wording)*
3. The text-size check tells staff to measure the RUN / STOPPED labels. The new symbols have no STOPPED label; they show OFF for a stopped pump and CLSD for a closed valve. *(wording)*

The verdict: The answer, yes with conditions, is sound, and the clash list, alarm counts, screen figures and \$16,080 package hold up. But the start-up test cannot pass as written, one alarm change adds risk, and the letter gives too late an order date.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Gives a clear conditional yes, backed by live alarm counts, workload and screen calculations, and a decision on every option Timothy listed. | Gives a straight conditional yes within budget, backed by 51 compared items and a live alarm count showing which nights still need two people. | Gives a straight conditional yes, backed by 51 compared items, a decision on every option number, and live alarm, workload and screen-legibility calculations. |
| What holds it back | The letter gives too late an ordering cutoff and does not tell the GM that the new symbols also change plant rooms and tablets. | The go/no-go test would fail on water setpoints that send on a click elsewhere, and the June 8 order cutoff leaves no time for that test. | Some water-side safety details are unfinished: the setpoint go/no-go test, single-alarm acknowledgement, and a last order date that leaves no time for checks. |
| Why this grade | It answers the question plainly, stays within budget, and rightly keeps two people for storms and switching. The slips on setpoints, alarm acknowledgment and the order date need correcting but do not change the decision. | The board gets a clear, costed and dated answer with sound evidence, and the technician gets exact settings. The setpoint test, alarm acknowledgment and order cutoff need correcting, but the decision and purchases stand. | The answer, budget and two-person rule are sound and well evidenced, and staff can build from the settings. The errors are real but can be fixed before October, and most professionals would deliver less depth. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **74 minutes**. The answer, costs and alarm counts are sound and well supported. But the Board would decide without knowing about an alarm-clearing risk, a tight early-morning hour and the true staffing hours, and with a wrong last order date.
  - Settle how one water alarm gets acknowledged once right-click is changed, make that a condition of starting, and tell the GM about the clear-everything key. (25 minutes)
  - Redo the second person's yearly hours using full scheduled or called-in shifts instead of three hours a night, and correct the letter, workbook and message. (15 minutes)
  - Move the last safe order date earlier than June 8, leaving time for the final check and any fixes, in the letter, workbook and message. (12 minutes)
  - Tell the GM that the 5 AM hour is over the workload limit, and that ordinary nights depend on the morning pump sequence being interruptible, which Pedro must confirm. (12 minutes)
  - Rewrite the start-up check on water setpoints so it matches how the system will really behave, or add a fix for values sent by clicking elsewhere. (10 minutes)
- **75 minutes** (counts). The answer, purchases, costs and alarm counts hold up. But the Board would vote on a letter that understates staffing hours, gives too late an order date, and leaves out two safety points the workbook itself raises.
  - Tell the GM that water alarms can then only be cleared all at once, and make a tested way of handling this a condition of starting. (25 minutes)
  - Restate the second person's yearly hours as full scheduled or called-in shifts, not three hours a night, in the letter, workbook and message. (15 minutes)
  - Say in the letter that the 5 AM hour is 78% full, and that Pedro must confirm the morning pump sequence can be interrupted for an alarm. (15 minutes)
  - Move the last safe order date earlier than June 8, leaving time for the final check and any repairs, in the letter, workbook and message. (10 minutes)
  - Reword the start-up check on water settings, which would fail as written because clicking elsewhere still sends a typed value, and say how that risk is handled. (10 minutes)
- **85 minutes**. The answer, purchases and alarm counts are sound. But the Board would vote without knowing about a remaining alarm risk, an overfull hour and the real staffing cost, and one start check would fail as written.
  - Tell the GM that the remaining water acknowledge key clears every site's alarms, possibly unread, and make a tested safe way to acknowledge them a condition of starting. (25 minutes)
  - Correct the second person's yearly hours in the letter, workbook and message: they would work a paid shift, not just three hours a night. (20 minutes)
  - Say in the letter that the 5 AM hour is 78% full, over the 75% limit, and depends on Pedro confirming the morning pump sequence can be interrupted. (15 minutes)
  - Fix the start check on water setpoints, which the recommended changes would fail because clicking elsewhere still sends a typed value; match it to the training rule or require a fix. (15 minutes)
  - Replace June 8 as the last safe order date with an earlier one that leaves time for the final check and repairs, everywhere it appears. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The new settings remove the only documented way to acknowledge one water alarm, leaving a key that acknowledges every alarm at every site. Unread urgent alarms could be cleared. The letter never says so, and it is not a condition of starting. *(reasoning or advice)*
2. The letter calls ordinary nights manageable but omits that the 5 AM hour is 78% full, over the workbook's own 75% limit. It also omits that this assumes the 45-minute morning pump sequence can be interrupted, which nobody has confirmed. *(missing)*
3. The letter calls June 8 the last safe day to order. Counting the plan's own steps, training would then end on October 5 itself, leaving no time for the go/no-go check or to fix a failure. The date must be earlier. *(fact or figure)*
4. The second person is put at about 312 hours a year, counting only three hours a night. The site notes say that person would work a normal scheduled or called-in shift, so the Board would be funding far more paid hours. *(fact or figure)*
5. One go/no-go check requires that no water setpoint is sent without a confirm step or Enter. The recommended changes still send a typed value when the user clicks elsewhere, so the check would fail and block the start. *(does not work)*

Slips that would do no harm:

1. The letter's table shows larger text arriving June 10. The console's larger text comes from the new monitors, which arrive with the console, and the same letter says that delivery date is unknown. *(fact or figure)*
2. The letter says a pump starts on the first click. The first click only opens its control window; the pump starts when START is clicked there. The real gap is that START has no confirm step. *(fact or figure)*
3. The letter says the \$11,800 symbol set takes red and green off the water screens. It removes them from equipment symbols only: urgent alarm rows stay red, and the START and STOP button colors are unconfirmed. *(fact or figure)*
4. The 'busiest 10 minutes' figures of 4 and 25 alarms come from fixed clock slots. Counting any 10-minute stretch gives 5 and 27, and the workbook itself says 5 elsewhere. The conclusion does not change. *(fact or figure)*
5. The workbook says the last night of April is missing from the alarm records. Two are missing, the nights starting April 29 and April 30. The 28-night counts are still right. *(fact or figure)*
6. A screen check refers to the text 'STOPPED' in the new symbol set. Stopped equipment will actually show 'OFF'. *(wording)*

The verdict: The conditional yes, the \$16,080 package and the alarm and screen figures are sound. But the letter hides an overloaded 5 AM hour, understates second-person hours and gives too late an order date, and the new settings leave only an acknowledge-everything key for water alarms.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Gives a straight conditional yes, backed by 51 compared items, a decision on every option number, and live alarm, workload, screen and schedule calculations. | It gives a straight conditional yes, backed by a 51-item comparison, exact settings, a corrected two-clock alarm count and a costed plan within budget. | Gives a straight conditional yes, backed by 51 compared items, live alarm counts, screen legibility checks and exact settings Timothy can build. |
| What holds it back | The letter leaves out the acknowledge-all risk and the tight 5 AM hour, and understates second-person hours and the true order deadline. | The letter leaves out two live risks: one key still clears every water alarm, and the 5 AM hour exceeds its own workload limit. | The letter leaves out known risks: acknowledge-all becomes the only documented water alarm method, and the 5 AM hour is overloaded. |
| Why this grade | The Board gets the right answer, purchases, cost and two-person rule, with deeper evidence than most would supply. Several risks sit only in the workbook and the latest order date is wrong, but recommended May 27 ordering still works. | The answer, purchases, cost and staffing conditions are sound and usable, with deeper evidence than most would supply. The late order date, understated second-person hours and the alarm-clearing key need correcting, but don't overturn the advice. | It answers the question, stays in budget, avoids the tempting free color swap and shows when two people are needed. The order deadline, staffing hours and one alarm setting need correcting, but most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted night alarms from both CSVs (UTC-5, GridSight P4 excluded): 544 electric + 1,123 water = 1,667 over 28 nights. Matches.
- Recomputed the after-fix figures: ordinary nights 47.1 to 26.3, storm nights 221.5 to 196, busiest 10 minutes 4 and 25, 19 flood slots. All match.
- Recomputed the typed-in values: block probabilities (56/64/70% and 40/47/53%), 36 to 58 and 56 to 84 alarms before call-in, 14 P1 alarms on ordinary nights. All match.
- Checked LS-14 (366 alarms, 70 s maximum) and SUB 04 (124 of 125 cleared within 45 s) against the proposed delays. Correct.
- Recalculated text heights, wall display text and luminance ratios from the drawing, standards and site notes. Correct.
- Checked all 28 options against Timothy's list: \$16,080, \$8,920 left, 101 hours, 17 free items. Correct.
- Checked the schedule: A2 arrives Aug 5, training ends Sep 23, 12 spare days, last order date June 8. Correct.
- Recounted the severity tallies (9/14/14/5/9 = 51) and compared the rows with both display standards. Tallies match; wording slips are reported.
- Traced the acknowledge path left after A4 and A5 against AquaView guide sections 4 and 5. Problem found.
- Compared the hourly workload sheet with the Summary, letter and message. The peak hour is not carried forward.
- Viewed the letter pages and the main workbook pages. No unreadable or overlapping parts found.

Inspector 2:

- Re-counted both alarm exports (UTC-5, GridSight priority 4 excluded, 22:00-06:00): 544 electric + 1,123 water = 1,667 over 28 nights. Every nightly total matches the workbook.
- Re-ran the LS-14 90 s, SUB 04 60 s and level 1 log-only fixes: 47.1 to 26.3 alarms on ordinary nights, 221.5 to 196 on storm nights. Matches.
- Re-ran the busiest 10 minutes as a true rolling window: 5 on ordinary nights after fixes and 27 on storm nights, against 4 and 25 reported from fixed clock slots.
- Checked the April 9 and April 17 call-in figures (36 to 58 and 56 to 84 more alarms), the 14 P1 alarms on ordinary nights, and the switching-block chance table. All reproduce.
- Checked costs, staff hours and option decisions against Timothy's list: \$16,080, \$8,920 left, 101 hours, 17 free items. Correct.
- Recalculated text heights and brightness ratios from pixel pitch, distance and luminance. All correct.
- Recalculated the schedule: A2 arrives August 5, training ends September 23. Correct. A June 8 order ends training on October 5 itself.
- Compared the compatibility items with both standards, the figures and the site notes. Descriptions of how each system works are accurate.
- Tested the go / no-go checks against how the systems will behave after the changes. Check 2 cannot pass as written.
- Compared the second-person hours and the early-morning workload with the site notes. Problems found in both.
- Viewed the three letter pages and the main workbook sheets. Nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall answer: yes with conditions. Not workable as configured. Workable on ordinary nights once the AquaView and console changes are in, with a second person on storm nights and during planned switching. A flat no that gives these same conditions as what would change the answer is defensible; an unconditional yes is not.
   - The work **agrees**
2. Most serious clashes, from the two display standards: red means closed/energized in GridSight but stopped/closed/power lost in AquaView, and green is the reverse; F10 executes an armed control in GridSight but acknowledges all alarms at every site in AquaView, on a shared keyboard whose focus follows the pointer; priority 1 is most urgent in GridSight and level 4 is most urgent in AquaView; the GridSight priority 1 warble is nearly the same sound as AquaView level 1, and the AquaView level 4 chime is the GridSight priority 3 chime; GridSight controls are select-check-execute while AquaView START/STOP acts on one click, with CANCEL on the opposite side; AquaView logs out after 15 idle minutes, and switching blocks ran 28 to 41 minutes.
   - The work **agrees**
3. Other clashes: magenta (tagged vs comm failure), gray (telemetry failed vs out of service), blue, flashing (unacknowledged change vs in transition), F5, right-click, mouse wheel stepping setpoints, UTC 24-hour vs local 12-hour time, newest alarm at top vs bottom, black vs light gray background, and LS, BP, TS, PS, OOS, HOLD and 'Station 7' meaning different things. OPEN also means no flow in electric but flow in water, which no option fixes. Matches include LOCAL/REMOTE, trend direction, the three-line banner, left-click to open controls and the F12 home/overview key.
   - The work **agrees**
4. Night alarm load, 22:00 to 06:00 local, 28 nights (224 h), GridSight UTC times shifted by 5 h and priority 4 journal rows left out: GridSight 544 (2.4 per hour), AquaView 1,123 (5.0 per hour), combined 1,667 (7.4 per hour). Each alone is under the usual ISA-18.2 figure of about 6 per hour; combined is over it but under the 12 per hour maximum manageable figure.
   - The work **agrees**
5. Two points make 491 of the 1,667 alarms: LS-14 wet well level HI (366) and SUB 04 RTU COMM FAIL (125). Fixing them with on-delay or deadband (A14, G7) brings the combined rate to as low as about 5.3 per hour (1,176 alarms).
   - The work **agrees**
6. Alarm floods: 19 of 1,344 ten-minute periods have more than 10 combined alarms, 1.4 percent against a 1 percent target; each system alone has 4 (0.3 percent). All 19 fall on two storm nights, April 9-10 and April 17-18, with a peak of 25 in the ten minutes from 01:10 on April 18. The two point fixes do not reduce this, which is why storm nights need a second person. The on-call supervisor is 25 to 40 minutes away, so the call has to go out on the forecast.
   - The work **agrees**
7. Screen legibility on the drawing's 27 in 2560 x 1440 monitors, against a 16 arcminute minimum: GridSight device labels 12.3 and live values 14.4 (M1), AquaView tags 12.2 (M3) and alarm list 14.4 (M4) all fail; GridSight alarm list and AquaView live values pass at 16.7. Option C2 (0.311 mm pitch, no cost, decide by 06/30/2026) raises the lowest to about 16.3, so all pass. GridSight 125 percent scaling leaves labels at 15.4. GridSight wall map live values are 14.0 and need about 23 px or more (G8). The AquaView alarm list at 67 degrees right is outside the normal viewing area and should move inboard (C5). Mean luminance ratio is about 22:1 (112 to 5), over the usual 10:1; night theme A10 brings it to about 3.6:1.
   - The work **differs, and the work is right**: Figures match; it keeps the water alarm list at 67 degrees because process labels fail at 780 mm.
8. Changes belong mostly on the AquaView side, because GridSight colors and keys cannot change before October and match the substation panels and mutual-aid crews. A sound package is A2 grayscale library \$11,800, A3 confirm step \$3,600, C3 separate keyboards \$420 and C4 separate speakers \$260, total \$16,080 of the \$25,000, plus the no-cost items (G2, G4, G6, G7, G8, A4 to A14, C2, C5). Longest lead is 10 weeks from a May 26 vote, to about August 4, plus two weeks of testing, so it is ready before October 5. A1 is weaker than A2: it makes AquaView disagree with the pump station panel lights and still relies on color alone, and one of the six operators is red-green color deficient. C1 (\$64,000, 26 weeks), A15 (16 weeks, \$19,500) and G1 miss the budget, the date or both.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
