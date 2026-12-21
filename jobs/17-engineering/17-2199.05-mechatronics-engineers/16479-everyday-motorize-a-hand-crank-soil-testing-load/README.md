# Motorize a hand-crank soil testing load frame

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16479

> **O\*NET task:** Upgrade the design of existing devices by adding mechatronic elements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the motor, sensors and other parts to convert a hand-cranked load frame to powered operation, and produce the costed parts workbook and wiring diagram. |
|:---|:---|
| Employer (invented) | Kearsley Testing Equipment Co., Flint, MI |
| To hand over | Excel design and costed BOM workbook, and 11 x 17 PDF wiring diagram |
| Time a person needs from scratch | **27 hours** (three estimates: 24, 27, 30) |
| Left for a person after the AI | **55 minutes**, so 96.6% of a person's time is saved (three judges: 55 minutes, 55 minutes, 85 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **LF-10 motor version: meeting notes and your action item**  
> Tuesday, August 11, 2026  
> There: Carl Roberts, Roger Dubois, Curtis Ray, Jerry Adams, Duane Drummond, you, me
>
> Thank you all for a good hour this morning, and Curtis for pulling torque readings on three frames last week.
>
> **What we settled**
>
> - The hand-crank LF-10 gets a motor, a load cell and an electronic displacement sensor, and becomes the LF-10M. Roger has two road labs waiting on it.
> - It runs soil CBR at 0.05 in/min up to the full 10,000 lbf, and Marshall at 2 in/min up to 6,000 lbf. Jog is 2 in/min.
> - The load cell replaces the proving ring, good to 1% of reading from 500 lbf up. The sensor replaces the dial: 1 inch of travel, within 0.002 in overall.
> - We use Yuki's KTC-2 console with no firmware changes.
> - It has to run on an ordinary 120 V outlet, and it must never be able to push the frame past proof load, even if the load reading is wrong.
> - The base weldment stays as is. The crank comes off for good.
> - Carl would like parts cost to go up no more than \$2,200 a frame, net of what comes off.
>
> **Your action item: choose the parts and do the electrical design**
>
> 1. An Excel workbook with the drive sizing and selection, the sensor and other part choices, the drive and console settings, limit switch positions, and the full costed LF-10M BOM showing what is kept, removed and added. Please include a tab for Jerry with motor, gearhead and coupling mounting dimensions. He's drawing the bracket and guard from it.
> 2. The wiring diagram, as an 11 x 17 PDF, complete enough for Curtis to build the panel from.
>
> Choose from Duane's price book and the Saginaw Valley quote. DS-07 covers our house rules. The drawing, BOM and data sheets are in the folder too.
>
> Could I have both by Tuesday the 18th? Duane will order that afternoon.
>
> So glad you're taking this one.
>
> Tunde Butler  
> Engineering Manager, Kearsley Testing Equipment Co.  
> tbutler@kearsleytesting.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Halvorsen\_motion\_selection\_guide\_260-E.pdf](inputs/Halvorsen_motion_selection_guide_260-E.pdf) · PDF, 11 KB
- [KT-DS-07\_powered\_bench\_equipment\_rev4.docx](inputs/KT-DS-07_powered_bench_equipment_rev4.docx) · Word document, 40 KB
- [KTC-2\_connection\_sheet\_revC.pdf](inputs/KTC-2_connection_sheet_revC.pdf) · PDF, 7 KB
- [LF-10\_BOM\_revD.xlsx](inputs/LF-10_BOM_revD.xlsx) · Excel workbook, 11 KB
- [LF-10\_crank\_torque\_2026-08-06.csv](inputs/LF-10_crank_torque_2026-08-06.csv) · CSV table, 1 KB
- [LF-10\_general\_arrangement\_revD.pdf](inputs/LF-10_general_arrangement_revD.pdf) · PDF, 8 KB
- [MJ5-24-U\_jack\_data\_sheet.pdf](inputs/MJ5-24-U_jack_data_sheet.pdf) · PDF, 4 KB
- [Price\_book\_and\_motion\_quote\_2026-08-11.xlsx](inputs/Price_book_and_motion_quote_2026-08-11.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [41-W-0107\_LF-10M\_wiring\_diagram\_RevA.pdf](output/41-W-0107_LF-10M_wiring_diagram_RevA.pdf) · PDF, 64 KB
- [LF-10M\_drive\_and\_electrical\_design.xlsx](output/LF-10M_drive_and_electrical_design.xlsx) · Excel workbook, 248 KB

41-W-0107\_LF-10M\_wiring\_diagram\_RevA.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="41-W-0107_LF-10M_wiring_diagram_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Tunde,
>
> The LF-10M workbook and the wiring diagram (41-W-0107 Rev A, 11 x 17) are done. Duane can order from the workbook Tuesday afternoon; none of the open points below changes a purchased part. One point needs your decision before a frame ships.
>
> **What I chose**
> - **Drive:** HS-075 servo, PG80-20 gearhead and HSD-075 drive, with no brake. It is the only combination in the Saginaw quote that meets both tests on 120 V. It gives 381 in-lb at the jack against the 307.5 we need, which is 1.5 times Curtis's highest reading.
> - **Coupling:** CJ095-H. The cheaper urethane version passes on the jack catalog torque but not on Curtis's readings.
> - **Sensors:** LCS-10K load cell, 0.90% worst case at 500 lbf. LP-25 displacement sensor, within 0.0012 in.
> - **Supply:** 11.5 A nameplate against our 12 A limit.
> - **Cost:** up \$2,029.08 a frame net, \$171 under Carl's \$2,200. Jerry's \$185 bracket set is still an estimate, and assembly and panel labor are not included.
>
> **Proof load**  
> The drive torque limit is set at 64%, whatever the load reading says. At that setting a stalled drive stops at about 13,700 lbf on the easiest-running frame. It still restarts at 10,000 lbf on the stiffest, with 4% to spare. The factory setting is 300%, so the limit must be changed before the motor is coupled.
>
> **Your decision: jog speed**
> - If the platen hits something solid at 2 in/min with a false load reading, motor momentum adds to that 13,700. I estimate the peak at 14,600 to 15,700 lbf, depending on frame stiffness, which nobody has measured.
> - I left jog at 2 in/min as agreed. The first frame needs the stall test on the Build checks tab before it ships.
> - If you would rather not wait for that test, set jog to 1 in/min. That keeps the estimate under 15,000.
>
> **Before metal is cut or settings are final**
> - **Jerry:**
>   - The gearhead pilot depth is not in the bulletin, so he needs Saginaw's certified print.
>   - He should measure the jack shaft extension and the jig-hole depth on a frame, because our drawing and the data sheets disagree.
>   - The 1.00 in coupling hub length is my assumption; Wolverine should confirm it.
>   - The motor stands about 15 in out from the base, so the crate needs checking.
> - **Y. Fontenot:** How does the console know the DOWN switch sits at 0.15 in and not at zero? Fallback settings are on the Limits tab.
> - **Duane:** The order list is set for one frame. Change the one cell if you want both labs' frames. The longest lead is three weeks, for the gearhead and the bracket set.
>
> **For Curtis**
> - I wired the drive's enable signal through the contactor as well as the console, so the motor goes free the moment the contactor drops. The seal-in therefore uses the contactor's spare pole.
> - The enclosure must mount with its 16 in side vertical. I assumed it sits on the bench beside the frame.
>
> The drawing is dated 08/18/26. I left drawn, checked and approved blank, and the LF-10M assembly number still needs assigning.
>
> Files are in output/:
> - LF-10M_drive_and_electrical_design.xlsx
> - 41-W-0107_LF-10M_wiring_diagram_RevA.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 2 | 2 |
| Without it | 53 minutes | 2 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The parts, costs and wiring hold up, so ordering can go ahead. But the frame must never be overloaded, and the remedy misses one test speed. One setup step is also in an unsafe order.
  - Extend the overload warning and its remedy to Marshall tests, which run at the same speed as jog, and say what happens if the first-frame crash test fails. (30 minutes)
  - Reorder the first-frame checks so the lower limit switch is set before the machine is driven down to it, then home again after any switch adjustment. (10 minutes)
  - Fill in the drafter's name in the wiring diagram's title block and revision line, as house rules require, and reissue the PDF. (5 minutes)
- **53 minutes** (counts). The parts, costs and wiring are sound, so ordering and panel building can go ahead. But the overload safeguard misses one of the two main tests, and the startup steps would drive the machine down unguarded.
  - Extend the overload warning and its remedy to Marshall tests, which run at the same speed as jogging, and say what to do if the first-frame test fails. (40 minutes)
  - Reorder the first-frame checks so the lower limit switch is set with the motor uncoupled, before the machine is first driven down to find its position. (10 minutes)
  - Fill in the drafter's name in the wiring diagram's title block and revision line, as the house rules require. (3 minutes)
- **55 minutes**. The parts, costs, settings and wiring hold up, so ordering can go ahead. But the overload safeguard misses one of the two main tests, and one start-up step would run the machine down unguarded.
  - Extend the overload warning, stall test and fallback to Marshall tests, which run at the same 2 in/min; slowing only the jog speed does not protect the frame there. (40 minutes)
  - Reorder the first-frame checks so the lower limit switch is set by hand before the machine is first driven down, then home it again after any switch adjustment. (10 minutes)
  - Put the drafter's name in the wiring diagram's title block and revision line, as the house rules require, and reissue the PDF. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The work finds that hitting something solid at 2 in/min could push the frame past its 15,000 lbf proof load, but its only fix is slowing the jog speed. Marshall tests also run at 2 in/min, so the same overload stays possible there. *(reasoning or advice)*
2. The first-frame checks say to home the machine downward before setting the lower limit switch. Homing relies on that switch, so it must be set first. As written, the first descent is unguarded and the stored position is wrong once the switch moves. *(reasoning or advice)*

Slips that would do no harm:

1. The wiring diagram's DRAWN BY box and the revision's BY entry are blank. The company's house rules require the drafter to be named in the title block. *(missing)*
2. The sizing table claims to test every motor and gearhead combination in the quote, but leaves out several ratios for the 1,000 W servo and both steppers. They would all fail, so the chosen drive is still right. *(fact or figure)*
3. The Summary page says all its figures are live from the other tabs, but several limits and the switch positions are typed in. They will not update if the settings change. *(wording)*

The verdict: The parts, settings, costs and wiring are sound and within budget, and the diagram is complete enough to build from. However, the overload remedy ignores Marshall tests at the same speed, and one setup step homes the machine before its limit switch is set.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It picks the one drive that works, sets a torque limit that protects the frame, and backs it with a buildable wiring diagram and costed BOM. | It picks the right drive, coupling, torque limit and settings from measured data, and backs them with a wiring diagram Curtis can build from. | Picks the one drive that works from measured torque, sets a safe torque limit, and backs it with a complete, buildable wiring diagram and costed parts list. |
| What holds it back | It finds that a solid stop at 2 in/min could exceed proof load, but slows only the jog, leaving Marshall tests at that speed exposed. | Its own overload warning at 2 in/min is answered only by slowing the jog, leaving Marshall tests at the same speed exposed. | Its remedy for overload on hitting a solid stop covers only jogging, not 2 in/min Marshall tests, and the first-homing steps are out of order. |
| Why this grade | Parts, settings, wiring and cost are right and ready to order and build from. It raises an overload risk most engineers would miss, though its fix is incomplete and one setup step is out of order. | Parts, settings, cost and wiring are right and ready to order and build from. The homing order and Marshall overload gap need correcting before first run, but most engineers would never have raised the overload risk. | Parts, settings, wiring and cost are right and ready to order and build from. It flags risks most engineers would miss. The overload fix and homing order need correcting before first power-up, but neither changes the order. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. Parts, costs and wiring are sound enough to order and build from. But the overload advice leaves Marshall tests exposed, and the safety test could pass a frame design that breaks the firm proof-load rule.
  - Correct the advice that slowing jog protects the frame: Marshall tests also run at 2 in/min, so give a remedy covering both, in the message and workbook. (35 minutes)
  - Change the first-frame stall test so its 14,500 lbf pass limit allows for how stiffly that frame turns compared with the easiest-running one. (20 minutes)
- **55 minutes** (counts). Parts, costs and wiring are sound, so ordering and panel building can go ahead. But the overload advice could lead the manager to skip a needed test, or pass a frame design that can exceed its safe load.
  - Correct the jog-speed advice in the message and workbook: Marshall tests at 2 in/min carry the same overload risk, so slowing jog cannot replace the first-frame stall test. (30 minutes)
  - Lower or correct the 14,500 lbf stall-test pass mark for how freely the tested frame turns, so an easier-running frame cannot exceed 15,000 lbf. (25 minutes)
- **85 minutes**. Parts, costs and wiring are sound enough to order and build from. But the frame must never exceed its proof load, and the advice and test offered to ensure that leave a gap.
  - Correct the overload advice: slowing jog does not protect Marshall tests, which also run at 2 in/min. Give a safeguard covering both, in the message, workbook and first-frame checks. (60 minutes)
  - Lower or correct the 14,500 lbf pass mark in the first-frame stall test, so a stiff-turning new frame cannot pass when an easier-running one would exceed 15,000 lbf. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says slowing jog to 1 in/min keeps a hard-stop load under the 15,000 lbf proof limit. Marshall tests also run at 2 in/min with the same motor momentum, so the overload risk remains there and is never mentioned. *(reasoning or advice)*
2. The stall test on the first frame passes at 14,500 lbf with no allowance for how freely that frame turns. A new, stiffer-turning frame could pass while an easier-running one would exceed 15,000 lbf. The limit should be corrected or lowered. *(reasoning or advice)*

Slips that would do no harm:

1. The sizing table claims to test every motor and gearhead combination quoted, but 12 are missing: six for the largest servo and six for the steppers. All would fail, so the chosen drive is still right. *(missing)*
2. The Summary tab says all its figures update from the other tabs, but several are typed in, including the switch positions, coupling rating and some limits. They are correct now but would not follow a later change. *(wording)*

The verdict: The parts, settings, costs and wiring diagram are sound and ready to order and build from. The weak spot is overload protection: the slower-jog fallback ignores Marshall tests at the same speed, and the first-frame stall test could pass a setting unsafe on easier-running frames.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | about the same |
| What it does best | Correct, orderable parts, a torque limit proven from measured readings, and a wiring diagram with matching wire list the builder can work from directly. | It picks the one drive that works from measured torque, sets a justified torque limit, and supplies a wiring diagram the panel can be built from. | Picks the one drive that works from measured torque, sets a justified torque limit, and gives each colleague a usable tab and a buildable drawing. |
| What holds it back | It offers slower jog as the cure for momentum overload but misses that Marshall tests run at the same 2 in/min speed. | It says slower jog keeps impact load under proof, but overlooks that Marshall tests run at the same 2 in/min with the same overload risk. | The advice to slow jog ignores that Marshall tests run at the same speed, so the momentum overload risk is only partly dealt with. |
| Why this grade | Parts, settings, costs and wiring are right and ready to use. It raises a momentum overload risk most engineers would miss, though its fix is incomplete and the first-frame test needs a tighter pass limit. | Parts, settings, costs and wiring are right and ready to order and build from. The gap in the impact-load advice is real, but most engineers would not have raised that risk, and a first-frame test is required. | The parts, settings, costs and wiring are right and ready to order and build from. It raises a momentum risk most engineers would miss, though its suggested fix is incomplete and the first-frame test needs a tighter limit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Drive sizing redone from the crank torque CSV: 307.5 in-lb needed, HS-075 + PG80-20 gives 380.8 in-lb at 2,560 rpm. It is the only passing combination, including the ones the table leaves out. Correct.
- Torque limit redone: the window is 62 to 70%. At 64% the stall load is 13,674 lbf on SN 1162, with 4.1% restart margin on SN 0958. Correct.
- Rotor energy and overshoot formula rederived: 14,612 to 15,664 lbf at 2 in/min. The arithmetic is correct, but it is applied only to jog.
- Console and drive settings (PA04, PA08, PA09, P01, P07, P09, P10, P11) checked against KT-TS-31 and Bulletin 260-E: step scale 5,120,000, 170.7 kHz, CCW for UP, INV polarity. Correct.
- Supply: 10.2 + 1.3 = 11.5 A, and 24 V load 1.34 A of 2.5 A. Fuses and inlet meet DS-07. Correct.
- Sensor error: LCS-10K 0.90% at 500 lbf, LP-25 0.0012 in. Correct.
- Limit switch positions, overrun and homing fallback values: correct.
- BOM: all 32 original lines match Rev D, and the added prices match the price book and quote. Net increase \$2,029.08. Correct.
- Mounting stack, unit conversions, hole pattern, weight, moment and reaction direction: correct, with missing data flagged.
- Wiring diagram traced terminal by terminal at high resolution against the wire list, data sheets and DS-07. No wiring error found, and the sheet is 11 x 17.
- Build checks and message read against the design: the jog fallback does not cover the Marshall test rate.
- Summary and Drive sizing tab claims compared with the cells: two overstated claims found.

Inspector 2:

- Sizing: 1.5 x 205 = 307.5 in-lb needed. HS-075 with PG80-20 gives 380.8 in-lb at 2,560 rpm. I swept all motor and gearhead ratios and it is the only 120 V pass. Agrees.
- Torque limit: refitted the crank readings. 64% gives 243.7 in-lb and a 13,674 lbf stall on SN 1162, with a 4.1% restart margin over 234 in-lb. Agrees.
- Rotor overrun: recalculated 30.5 in-lb of rotor energy at 2 in/min and peaks of 14,612 to 15,664 lbf. The arithmetic agrees, but it was applied to jog only.
- Settings: P01 = 5,120,000, 170.7 kHz at 2 in/min, PA09 = 1 for CCW motor and platen up, P11 = INV, P07 = 10,500. All correct.
- Supply: 10.2 + 1.3 = 11.5 A, and 1.34 A on the 2.5 A supply. Fuses, inlet and enclosure fit all agree with the sources.
- Sensors: LCS-10K 0.90% at 500 lbf and LP-25 0.0012 in. Agrees.
- BOM: rebuilt it from the price book and quote. Added \$2,907.80, removed \$878.72, net \$2,029.08. Agrees.
- Limits: 0.15 / 3.85 in switches and 0.25 / 3.75 in soft limits meet DS-07. Agrees.
- Wiring diagram: traced every wire against the terminal tables, DS-07 and the wire list, and zoomed in on the page. Sheet is 11 x 17 and I found no wiring errors.
- Mounting tab: stack-up (3.917 in to pilot face, 14.98 in overall), bolt pattern, loads and torque reaction direction recalculated. Agrees.
- Build checks: ran the stall-test pass limit against all three measured frames. The limit does not protect the easiest-running frame.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Required shaft torque: worst frame is SN 0958, 205 in-lb running at 10,000 lbf and 127 in-lb at 6,000 lbf. Times 1.5 gives 307.5 in-lb (34.7 N-m) at 3.2 rpm for CBR and 190.5 in-lb (21.5 N-m) at 128 rpm for Marshall (64 turns/in).
   - The work **agrees**
2. Drive: HS-075 750 W servo, HSD-075 drive, PG80-20 gearhead, no brake (jack is self-locking). Output 2.39 x 20 x 0.90 = 43.0 N-m (381 in-lb), motor speed 2,560 rpm at 2 in/min. It is the only passing combination: 15:1 gives 286 in-lb, 25:1 needs 3,200 rpm on a 3,000 rpm limit, HS-040 is short on torque, HS-100 needs 240 V, steppers fail at Marshall speed.
   - The work **agrees**
3. Drive torque limit PA13/PA14 about 62 to 69% of rated torque (65% is about 248 in-lb, stalling the easiest frame SN 1162 near 13,900 lbf). Floor is 234 in-lb breakaway on SN 0958 at 10,000 lbf; ceiling is about 266 in-lb, where SN 1162 reaches the 15,000 lbf proof load. Factory 300% is unsafe.
   - The work **agrees**
4. Step scale: factory 10,000 pulses/rev would need 427 kHz at 2 in/min and 12.8 million pulses/in, over the console limits of 200 kHz and 9,999,999. PA08 must be 4,500 or less; 4,000 gives P01 = 5,120,000 pulses/in, 170.7 kHz at 2 in/min and 4.27 kHz at 0.05 in/min. PA04 = 0. PA09 = 1, because the motor faces the jack shaft and must turn CCW facing its own shaft to raise the platen.
   - The work **agrees**
5. Sensors: LCS-10K load cell (0.03% + 0.01% console = 4 lbf, under the 5 lbf allowed at 500 lbf; 3/4-16 threads fit; two STUD-34) and LP-25 potentiometer (about 0.0012 in error, fits the existing 3/8 in clamp). P05 10,000, P06 3.0, P07 10,500, P08 1.000, P11 INV for compression if the cell is wired as its colors state.
   - The work **agrees**
6. Limits: LS-RP11 NC contacts tripping at 0.10 and 3.90 in of travel, soft limits 0.20 and 3.80 in. Coupling CJ095-H (561 in-lb; CJ100-N also meets the rating, CJ095-U at 291 does not), bored 3/4 in with 3/16 key and 20 mm with 6 mm key.
   - The work **differs, and the work is right**: Switches at 0.15 and 3.85 in keep the 0.10 in minimum after setting tolerance; soft limits correctly sit 0.10 inside.
7. Supply: 24 V load about 1.33 A, so DP24-60 (2.5 A x 80% = 2.0 A). Total input 10.2 + 1.3 = 11.5 A, under 12 A; DP24-120 would give 12.8 A. Fuses 15 A for the drive and 3 A for the supply. Contactor coil circuit is E-stop NC, console K2 and DRIVE ON sealed by KM1 13-14, all in series, with KM1 switching line and neutral to the drive and 24 V control power staying on.
   - The work **agrees**
8. Cost: LF-10 Rev D is \$2,061.94. Added parts about \$2,908, removed parts \$878.72 (ring, dial, crank arm, handle, set screw, nameplate, crank decal, manual), net about +\$2,029, LF-10M about \$4,091. Under the \$2,200 cap. Small differences for optional items are fine.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
