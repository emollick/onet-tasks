# Integrate brine skid controls into panel CP-2

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electro-Mechanical and Mechatronics Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22005

> **O\*NET task:** Analyze engineering designs of logic or digital circuitry, motor controls, instrumentation, or data acquisition for implementation into new or existing automated, servomechanical, or other electromechanical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a brine-mixing skid's control design against an existing PLC panel and produce the workbook it will be wired, programmed and corrected from. |
|:---|:---|
| Employer (invented) | Ogden Pepper & Pickle Co., Chicago, IL |
| To hand over | Excel integration workbook with six tabs |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **20 minutes**, so 97.6% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Mendez <amendez@ogdenpepper.com>  
> **To:** Carlos Wheeler <cwheeler@ogdenpepper.com>  
> **Cc:** Lawrence Patterson <lpatterson@ogdenpepper.com>; Kayla Little <klittle@ogdenpepper.com>  
> **Date:** Monday, March 9, 2026, 7:12 AM  
> **Subject:** FW: BMS-20 brine skid, Rev B for panel review
>
> Carlos,
>
> Go through Lawrence's Rev B below and work out exactly how it goes into CP-2. I want the integration workbook per CS-04 section 8, all six tabs, complete: `BMS-20_CP-2_Integration.xlsx`.
>
> Kayla wires from it and you will write the program from it, so every signal gets a slot, a point, a wire number and a tag. No "TBD" and no "see drawing."
>
> Use the panel as Kayla found it on February 24, not the old schedule in the door pocket. Where Rev B does not fit the panel or the standard, put the fix in the workbook and write it up on the comments tab so Lawrence can revise from your words alone. Give him numbers. I am not buying another card for this.
>
> Show your working for the level scaling, the pulse input and the pump speeds. I will check them.
>
> I need it by end of day Thursday, March 12. Lawrence issues Rev C on Friday.
>
> Astrid Mendez  
> Plant Engineering Manager  
> Ogden Pepper & Pickle Co., Chicago
>
> ---
>
> **From:** Lawrence Patterson  
> **To:** Astrid Mendez  
> **Date:** Friday, March 6, 2026, 4:38 PM  
> **Subject:** BMS-20 brine skid, Rev B for panel review
>
> Astrid,
>
> Rev B of the brine skid is attached: control narrative, device list, and drawings E-301 and E-302. I drew the pump drive hardwired because that is how I usually do it. I have not checked any of this against CP-2 or CS-04, so please have your controls person do that before I go to Rev C.
>
> Kayla's panel survey and her January upload of the P-11 drive are in with it.
>
> Lawrence
>
> *Attachments: BMS-20_Control_Narrative_RevB.docx, BMS-20_Device_List_RevB.xlsx, BMS-20_E-301_E-302_RevB.pdf, CP-2_IO_Schedule_2026-02-24.xlsx, P-11_PF525_Parameters_2026-01-17.csv, CS-04_Controls_Standard_Rev5.pdf*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BMS-20\_Control\_Narrative\_RevB.docx](inputs/BMS-20_Control_Narrative_RevB.docx) · Word document, 39 KB
- [BMS-20\_Device\_List\_RevB.xlsx](inputs/BMS-20_Device_List_RevB.xlsx) · Excel workbook, 8 KB
- [BMS-20\_E-301\_E-302\_RevB.pdf](inputs/BMS-20_E-301_E-302_RevB.pdf) · PDF, 10 KB
- [CP-2\_IO\_Schedule\_2026-02-24.xlsx](inputs/CP-2_IO_Schedule_2026-02-24.xlsx) · Excel workbook, 13 KB
- [CS-04\_Controls\_Standard\_Rev5.pdf](inputs/CS-04_Controls_Standard_Rev5.pdf) · PDF, 6 KB
- [P-11\_PF525\_Parameters\_2026-01-17.csv](inputs/P-11_PF525_Parameters_2026-01-17.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BMS-20\_CP-2\_Integration.xlsx](output/BMS-20_CP-2_Integration.xlsx) · Excel workbook, 45 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Astrid,
>
> The BMS-20 integration workbook is done, all six tabs. The skid fits CP-2 with no new card, because the pump drive moves to EtherNet/IP as CS-04 requires. As Rev B drew it, the drive needed an analog output card we don't have and one more digital input than we have.
>
> **Numbers to check**
>
> | Item | Result | Tab |
> |---|---|---|
> | Level scaling | 9.914 gal/in; 20 mA = 566.5 gal at SG 1.05 | 2, section C |
> | Fill meter pulses | Change from 100 to 10 pulses/gal. Pulses are then 50 ms at 60 gpm, and the card needs more than 33 ms | 2, section D |
> | Pump speeds | Transfer 40 Hz, CIP and maximum 50 Hz, minimum 20 Hz | 4, section A |
> | 24 VDC supply | 6.64 A of 10 A, 66.4%. Every fuse branch passes | 5 |
>
> The panel is nearly full afterward. The spares left are one PNP/contact input, two NPN-only inputs, one 24 VDC output and one low-voltage relay.
>
> **Lawrence needs to agree to these before Rev C.** I built them into the workbook because the batch does not work as written without them:
> - **Batch size (comment 13):** Each transfer stops with 60 gal left in the tank. Adding another 500 gal makes 560, and the 540 gal interlock stops the fill partway through the vinegar. I changed the recipe to top up to 500 gal, so each batch sends 440 gal to the filler.
> - **60 gal stop (comment 12):** It needs a 3 s delay. Without it, a broken level loop ends the transfer before the loop fault is declared.
> - **Failed release check (comment 14):** Rev B gives no way forward after a failure. I made HS-20A start a new 60 s check.
>
> **Still missing before Kayla can finish wiring.** Every PLC point is assigned, but these are not in the files:
> - **120 VAC feed (comment 16):** Kayla needs to pick and record the CP-2 breaker for the mixer coil and FIT-21. Lawrence needs to give the FIT-21 power draw.
> - **Brine request (comment 17):** Lawrence needs to give the two terminal numbers in panel SB-1.
>
> **Question for Lawrence, not in the workbook or on the comments tab:** Should XV-24 stay open until P-21 has stopped? E-302 closes it as the pump starts its ramp down, which takes 8 s from 40 Hz, so the pump runs against a shut suction at every normal stop. I would hold SV-24 on until the drive reports stopped, 12 s at most. If he agrees, the interlock matrix needs that one change.
>
> I used general PowerFlex 525 knowledge for the factory jumpers, fault F059 and the network bit numbers. Check those against the drive manual before power-up.
>
> The workbook is `output/BMS-20_CP-2_Integration.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 21 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. Wiring, scaling, pump speeds and power checks are sound and usable. But the new batch rule would make a weak, unreleasable batch after cleaning, and one assumption is missing from the tab the designer revises from.
  - Change the batch rule so leftover rinse water after cleaning is drained or allowed for, not counted as finished brine, in comment 13 and the scaling tab's program rule. (15 minutes)
  - Add a numbered review comment telling Lawrence that an interrupted batch keeps its step and flow count and then resumes, and point the matrix note to it. (5 minutes)
- **21 minutes** (counts). The wiring, scaling, pump speeds and power check are complete and agree with the panel survey. But the batch rule it tells Lawrence to adopt would make a weak batch after cleaning, and one assumption never reaches his comments list.
  - Correct the new batch rule so leftover cleaning water is drained first, or not counted as finished brine, in comment 13 and the matching program rule. (15 minutes)
  - Add a numbered review comment saying an interrupted batch keeps its step and flow count and then resumes, so Lawrence can put it in the design. (6 minutes)
- **28 minutes**. The wiring, scaling, pump speeds and power checks are complete and sound. But the new batch rule would make a weak batch after every cleaning, and the designer is about to copy that rule into his next revision.
  - Change the new batch rule so rinse water left after cleaning is drained first or not counted as brine, in comment 13 and the matching calculation note. (20 minutes)
  - Add a numbered review comment saying an interrupted batch keeps its step and flow count and then resumes, so the designer writes it into the next revision. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The new batch rule treats whatever is left in the tank as finished brine. After a cleaning cycle about 60 gal of rinse water can remain, leaving the next batch about 12% short of salt and vinegar. It needs a drain-first or full-recipe condition. *(reasoning or advice)*
2. The workbook assumes an interrupted batch keeps its step and flow count and then resumes, which the design never says. This appears only in a note under the interlock matrix. It should be a numbered review comment, because Lawrence revises from that tab alone. *(missing)*

The verdict: The wiring assignments, level scaling, pulse setting, pump speeds and power check are all correct and fit the panel as found. Two batch-control gaps remain: rinse water left after cleaning is counted as brine, and an assumed restart rule is never raised with the designer.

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
| What it does best | Every signal lands on a correct, usable point with wiring notes, and it catches design faults such as the 560 gal overfill, with numbered fixes. | Every signal lands on a correct, free point, and it catches that Rev B's second batch would overfill and lock up, with numbers to fix it. | Every signal lands on a genuinely free, correct point, and the level, pulse and pump-speed working is live, checkable and right. |
| What holds it back | The new batch rule counts leftover cleaning rinse water as finished brine, so the first batch after cleaning could come out weak. | The new batch rule counts leftover rinse water as finished brine, so the first batch after cleaning could come out weak. | The new batch rule counts leftover cleaning rinse water as finished brine, so the first batch after cleaning would be weak. |
| Why this grade | The electrician could wire from it and the programmer could code from it. Scaling, pulse and pump speed figures check out. The rinse-water gap and buried restart assumption need a short follow-up, but most professionals would miss more. | All six tabs are complete, the wiring and calculations check out, and it finds design faults most would miss. The rinse-water gap and an assumption left off the comments tab are real but quickly fixed. | The electrician could wire from it, and it catches nearly every conflict with numbered fixes, including a batch overfill many would miss. The rinse-water gap and one buried assumption need a short correction, not a redo. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. Wiring points, calculations, drive settings and power check match the source files and can be used. But the interlock table still shuts the pump's supply valve during every normal stop, and the designer's list never mentions it.
  - Change the interlock table so the tank outlet valve stays open until the pump has stopped, and add this to the designer's comment list with the timing. (20 minutes)
- **20 minutes** (counts). Wiring points, scaling, pump speeds and power checks hold up and follow the plant standard. But the valve feeding the pump shuts while it is still turning at every normal stop, and the designer's comment list never mentions it.
  - Keep the tank outlet valve open until the transfer pump has stopped: correct the interlock table and add a numbered comment telling the designer to change his drawing and narrative. (20 minutes)
- **25 minutes**. The wiring assignments, scaling, pump speeds and power check are sound and ready. But the interlock table still shuts the valve on a running pump at every normal stop, and the designer's comment list never mentions it.
  - Keep the tank outlet valve open until the transfer pump has stopped: correct the interlock table and add a numbered comment telling the designer to change his logic. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The tank outlet valve shuts as the transfer pump begins its 8-second slowdown, starving the pump at every normal stop. The author spotted this but put it only in the cover message; the interlock table still shows it and the designer's comment list omits it. *(missing)*

Slips that would do no harm:

1. The workbook adds its own rule for an interrupted batch: keep the step and gallon count, then resume. It is marked as an assumption under the interlock table, but the designer is never asked to confirm it or add it to his narrative. *(missing)*

The verdict: The wiring assignments, level scaling, pulse, pump speed and power figures are all correct, and it catches real design faults. One known fault, the outlet valve closing before the pump stops, was left out of the workbook and the designer's comment list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every signal gets a correct, wireable point without a new card, and it catches hidden design faults such as the 560-gallon overfill. | Fits every skid signal into the panel as surveyed, without a new card, and gives the designer numbered fixes with worked figures. | Every signal lands on a correct, usable point with exact wiring notes, and the designer's batch-overfill and dry-run faults are caught with numeric fixes. |
| What holds it back | The outlet valve closing while the pump is still slowing down is raised only in the message, not on the comments tab or in the interlock table. | The outlet valve closes while the pump is still slowing; this is raised only in the message, not in the interlock table or comments. | The outlet valve closing while the pump slows is raised only in the cover message, not in the interlock table or the designer's comments. |
| Why this grade | All six tabs are complete, the calculations check out, and the electrician can wire from it. It finds batch faults most technicians would miss. One valve-timing problem is flagged only in the message, but plainly, with a fix. | It catches the wiring, scaling, pulse and pump-drive conflicts, plus batch faults most would miss, and the sums check out. One valve-timing problem inherited from the original design is disclosed but not carried into the workbook. | The electrician can wire from it and the calculations check out. It finds design faults many would miss. One pump-stop problem sits only in the cover message, but the manager is told plainly and given a fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I/O points checked against the 24 Feb survey: every point used is a listed spare, dead point 3/11 is skipped, NPN heads are in the +24 V group, the mixer is on the 120 VAC relay side and BR-20 on the low-voltage side. Spares left are right.
- Level scaling recalculated: 9.914 gal/in, 566.5 gal at 20 mA, slope 0.035408, offset -141.634. All setpoints in mA and counts are right.
- Pulse input recalculated: 33 ms needed. K=100 gives 5.0 to 6.7 ms and fails, K=10 gives 50 to 66.7 ms and passes, K=1 breaks the 1% limit. Right.
- Pump speeds recalculated: 48/60/24 gpm = 40/50/20 Hz, commands 4000/5000/2000. Right.
- Drive parameters compared with the P-11 upload and P-21 nameplate: overload 6.6 A, address .24, ramps and limits are right.
- 24 VDC load recalculated: 1.790 A new, 6.640 A total, 66.4%. Every branch is under 80%. Right.
- Interlock matrix compared line by line with E-302 and narrative section 5: causes, outputs, T/P/H and beacon agree.
- Batch heel checked: 60 + 500 = 560 gal does exceed the 540 gal interlock, and the 440 gal top-up figures are right.
- M-21 coil and safe torque off circuits traced against E-301: they agree.
- Message compared with the workbook: the XV-24 closing problem is in the message only, not in the matrix or the comments tab.
- Page images checked: text is readable, with no overlaps that hide content.

Inspector 2:

- I/O assignment: checked all 24 points by script against the Feb 24 survey. Every one is a fitted spare, with no duplicates. The dead point 3/11 is avoided, the NPN heads are in the +24 V common group, and module tags and wire numbers are consistent. Spares left are correct.
- Level scaling: recalculated 9.914 gal/in, 566.5 gal at 20 mA, and 5695 / 8236 / 18121 / 19251 counts. All match.
- Pulse input: limit is 33 ms. K = 100 gives 5.0 ms and K = 10 gives 50 ms at 60 gpm. Resolution is within 1%. Correct.
- Pump speeds: 40 / 50 / 20 Hz and network commands 4000 / 5000 / 2000 are correct.
- Drive parameters: compared every line with the P-11 upload. All are present, the P-11 and default columns match, the motor changes are right, and address .24 is the next free one.
- 24 VDC load: recalculated FU-1 1.298 A, FU-3 3.29 A, FU-4 0.502 A, total 6.64 A (66.4%). All pass and match.
- Interlock matrix: traced row by row against narrative section 5 and E-302 blocks A to G. The T / P / H / A marks agree with Rev B plus the listed comments.
- Comments tab: checked the arithmetic in comments 8, 10, 12 and 13. It is correct. Compared the tab with message.md for changes raised in one but not the other, and found a gap.
- Page images: looked at all 11 pages. Nothing is unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Drive P-21 moves to EtherNet/IP: CP-2 has no analog output card and CS-04 5.1 bars control wiring other than safe torque off. P-21-RUN, P-21-FLT, P-21-CMD and SC-21 are deleted. Hardwired I/O falls from 28 points to 24: 11 DI, 7 OB16 outputs, 2 relay outputs, 4 AI. As drawn it would also need 11 inputs on 0 V groups, where only 10 are spare.
   - The work **agrees**
2. I/O placement: NPN ZSO-24 and ZSC-24 go on slot 2 points 12-15 (common at +24 V). The other 9 inputs go on 0 V groups: 1/6, 1/7, 1/13, 1/14, 1/15, 2/3 to 2/7. Seven 24 VDC outputs go on slot 3 points 6, 7, 9, 10, 12-15, never dead point 11. M-21 goes on 4/2, the only spare 120 VAC point; BR-20 on 4/6 or 4/7. Analog on channels 3, 5, 6, 7. Spares left: 3 DI (1 on a 0 V group, 2 on the NPN group), 1 OB16, 1 relay, 0 AI.
   - The work **agrees**
3. LIT-20 scaling: 60 inH2O / 1.05 = 57.14 in; a 54 in tank holds 9.914 gal/in; so 4000-20000 counts = 0-566.5 gal (slope 0.035409, offset -141.63). Setpoints: 60 gal = 5.69 mA = 5695 counts; 150 gal = 8.24 mA = 8236; 540 gal = 19.25 mA = 19251. Loop fault at 3600 and 20800 counts.
   - The work **agrees**
4. Other scaling: TIT-20 slope 0.01125, offset -13 (50 degF = 5600, 80 degF = 8267). AIT-20 slope 0.0125, offset -50 (92 mS/cm = 11360, 108 = 12640). FIT-21 slope 0.00375, offset -15 (3 gpm = 4800).
   - The work **agrees**
5. FQ-21 at 100 pulses/gal and 45 gpm is 75 Hz, 6.7 ms on and 6.7 ms off. CS-04 needs each longer than 8 + 5 + 20 = 33 ms (about 15 Hz, 20 pulses/gal at most). Set K = 10 pulses/gal: 7.5 Hz, 66.7 ms on and off, 0.1 gal per pulse against a 0.6 gal tolerance on the 60 gal vinegar addition.
   - The work **agrees**
6. LSLL-20 as designed turns ON at low-low level, so a broken wire would not stop the pump; this breaks CS-04 2.1. Set the fork DIP switch so output is ON when covered, and remove the NOT on that input in E-302 block D. The interlock matrix shows healthy = ON.
   - The work **agrees**
7. P-21 drive: 24, 48 and 60 gpm at 72 gpm per 60 Hz give 20, 40 and 50 Hz. P033 = P034 = 6.6 A, P035 = 4, P036 = 1750, P037 = 3.7 kW, P041 = 8 s, P042 = 10 s, P043 = 20 Hz, P044 = 50 Hz, P045 = 0, P046 = 5, P047 = 15, C128 = 1, C143 = 0, A541 = 0. IP address is 192.168.2.24, next free. Speed commands 4000 and 5000 (0.01 Hz units).
   - The work **agrees**
8. 24 VDC check passes: outputs 1.39 A, inputs 0.148 A, instruments 0.252 A, so 1.79 A new. PS-2 goes from 4.85 to 6.64 A, 66.4 percent of 10 A. FU-3 is 3.29 of 5 A (65.8 percent), FU-1 1.298 of 3 A (43.3 percent), FU-4 0.502 of 2 A (25.1 percent). The limit is 80 percent.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
