# Review the axle speed card design

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 20494

> **O\*NET task:** Evaluate project work to ensure effectiveness, technical adequacy, or compatibility in the resolution of complex electronics engineering problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Independently review a colleague's replacement speed-sensor card for light rail cars against its requirements and decide whether pilot boards can be ordered. |
|:---|:---|
| Employer (invented) | Tacony Transit Electronics, Inc., Philadelphia, PA |
| To hand over | Completed design review form (Excel workbook) |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Theresa Perkins <tperkins@taconytransitelec.com>  
> **To:** Ann Harper <aharper@taconytransitelec.com>  
> **Cc:** Tyler Kowalski; Gerald Parker  
> **Date:** Monday, July 13, 2026, 8:12 AM  
> **Subject:** 4417 design review, need it Wednesday
>
> Ann,
>
> Please do the independent review of Tyler's ASC-2 speed conditioner card before we order boards. You haven't touched this job, so you're it. John wants to place the order for the 10 pilot cards on Friday, and TCLRA puts them in cars in August.
>
> The question is whether the card as drawn cures the low-speed dropouts and drops into slot A5 without trouble. It has to hold at the corners of the spec, not just on Hector's bench.
>
> Attached:
>
> - IRD-4417 Rev B, the interface requirements we agreed with William Peters at TCLRA
> - Schematic 4417-SCH-001 Rev A and the parts list
> - Tyler's calculations, 4417-CALC-001 Rev A
> - Hector's bench test results, 4417-TR-001
> - Component data summary CDS-4417
> - EDR-012 Rev D, our derating and review rules
> - Blank DR-07 form
>
> Send me back the DR-07, filled in, as one Excel file. I need:
>
> - A line for every numbered requirement in IRD sections 4 to 6, plus the section 7 pinout, with your own figure next to Tyler's where there is one.
> - Your comments, classed A, B or C, each saying what Tyler has to do or show to close it. Don't redesign it for him.
> - Your check calculations, laid out so he can follow them.
> - A disposition on the cover, with the reasons in a few lines. I'll read that part first and probably forward it to John.
>
> Leave the designer response and closed columns empty. Skip board layout and mechanical. There's no layout yet, and those get their own review.
>
> If it's a hold, say so. I'd rather move Friday than pull cards out of cars.
>
> Theresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4417-BOM-001\_revA.csv](inputs/4417-BOM-001_revA.csv) · CSV table, 2 KB
- [4417-CALC-001\_revA\_design\_calcs.xlsx](inputs/4417-CALC-001_revA_design_calcs.xlsx) · Excel workbook, 11 KB
- [4417-SCH-001\_revA\_schematic.pdf](inputs/4417-SCH-001_revA_schematic.pdf) · PDF, 54 KB
- [4417-TR-001\_bench\_test.xlsx](inputs/4417-TR-001_bench_test.xlsx) · Excel workbook, 16 KB
- [CDS-4417\_component\_data.pdf](inputs/CDS-4417_component_data.pdf) · PDF, 4 KB
- [DR-07\_revF\_design\_review\_form.xlsx](inputs/DR-07_revF_design_review_form.xlsx) · Excel workbook, 10 KB
- [EDR-012\_revD\_derating\_rules.docx](inputs/EDR-012_revD_derating_rules.docx) · Word document, 37 KB
- [IRD-4417\_revB\_interface\_requirements.pdf](inputs/IRD-4417_revB_interface_requirements.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DR-07\_4417\_ASC-2\_design\_review.xlsx](output/DR-07_4417_ASC-2_design_review.xlsx) · Excel workbook, 28 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Theresa,
>
> It's a hold. Please don't place the pilot board order on Friday. The filled-in DR-07 is attached, and the reasons on its cover can go to John as they stand.
>
> **Does it cure the dropouts?** The input half does. At 3 km/h and the largest sensor gap, the weakest signal is 309 mV and the worst card needs 230 mV. The output and supply halves aren't ready, and weak outputs could bring missing pulses back.
>
> **Class A comments, all to close before boards are ordered:**
> 1. **Outputs too weak:** each one drives two receiving cards and must sink 9.1 mA. By our derating rules it can be relied on for 2.2 mA. Tyler counted one receiver.
> 2. **Regulator overheats:** it reaches 150 °C at 45 V in 70 °C air. Our limit is 110 °C and the part's maximum is 125 °C.
> 3. **100 V transient:** it puts 67 V across the regulator, which is rated for 60 V.
> 4. **Cold:** the regulator isn't rated below 0 °C, and the card must work at -25 °C.
> 5. **Axle 3 and 4 outputs swapped:** pins 17 and 18 don't match slot A5.
>
> Hector's tests passed because they used one load, bypassed the regulator in the hot and cold runs, and used a fixture wired from the schematic.
>
> There are also three B and four C comments. Comment 6, on the input resistors, is a B but may change the board, so Tyler should fix it in the same revision.
>
> **To lift the hold:** Tyler sends a revised schematic, parts list and calculations that close 1 to 5, and we re-review. That needs no new boards. He should work 1 and 2 together, because more output drive means more heat in the regulator. I can't give you a new order date until he has a fix for those two.
>
> **Please note:**
> - I dated the form July 15, the day you need it. Change it if you sign off on another day.
> - I marked 5.1, one pulse per tooth, as "Meets" for detection at the input only. Whether the pulse reaches the receivers is under 6.1, which fails.
> - 6.3, the output LOW time, is "Not shown". It has only been measured at room temperature with one load.
> - I suggest the full retest in comment 8 is done on a pilot card before any go into cars. As a Class B comment it doesn't block the build, so that is your call.
>
> The file is `output/DR-07_4417_ASC-2_design_review.xlsx`.
>
> Ann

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

- **Nothing**. It correctly says hold the order, and its five serious faults check out against the source files. One line marked "Meets" is too kind, but its note points to the failing line, so nobody would act differently.
- **Nothing** (counts). It clearly says hold the order, and its five serious faults check out against the source documents. One line is marked too kindly, but its own note and the cover state the problem, so nobody would act differently.
- **Nothing**. It gives a clear, well-supported hold, finds the serious faults and says what closes each. One line marked "Meets" is generous, but its note sends the reader to the failed output line, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The line for requirement 5.1, one output pulse per tooth, is marked "Meets", though the review itself says the receiving cards may see no pulse. It should read "Does not meet" or "Not shown"; the note beside it limits the finding to the input stage. *(reasoning or advice)*

The verdict: A thorough, reliable review that rightly holds the board order and backs all five blocking faults with worst-case figures that check out. Its one slip is marking the one-pulse-per-tooth requirement as met when its own output findings say otherwise.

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
| What it does best | It finds all five board-stopping faults, backs each with worst-case figures, and explains why the bench tests missed them. | It finds all five order-stopping faults, backs each with traceable worst-case figures, and explains why the bench tests missed them. | It finds all five faults that should stop the order, proves each with worst-case figures, and explains why the bench tests missed them. |
| What holds it back | Requirement 5.1 is marked "Meets" although the weak outputs mean the receiving cards may see no pulse. | Requirement 5.1 is marked "Meets" although the review itself says the receivers may see no pulses. | Requirement 5.1, one pulse per tooth, is marked "Meets" although the review itself says the receivers may see no pulse. |
| Why this grade | The cover says plainly to hold the order and why. Every requirement is checked with independent, traceable calculations, and each comment tells the designer what closes it. The one mislabelled line is explained beside it and changes nothing. | The manager gets a clear hold with short reasons she can forward. Every serious fault is found, calculated with live formulas and given a closing action. One requirement line is marked too kindly, but its note explains the limit. | It gives a clear hold with short reasons the manager can forward, backed by traceable calculations and specific closing actions. Most reviewers would miss at least one of these faults; the single mislabelled line changes nothing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The hold decision is right and well supported, with every serious fault found and explained. One line marked "Meets" is too generous, but its note and the message say so, and the failure is recorded elsewhere.
- **Nothing** (counts). The hold is right, and the five serious faults are real and backed by followable sums. One line is marked "Meets" too generously, but its note and the message say so, and nobody would act differently.
- **Nothing**. The hold is right, well supported, and tells the designer what to fix. The generous "Meets" on pulse-per-tooth is explained beside it and in the message, and the output failure is flagged as the first blocking comment.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The form marks "one output pulse per tooth" (5.1, and 5.2 which depends on it) as "Meets", though its own first comment says receivers may see no pulse. It should read "Does not meet" or "Not shown"; the note beside 5.1 admits only the input was judged. *(reasoning or advice)*

The verdict: A sound, well-evidenced review that rightly holds the order and catches the weak outputs, overheating regulator, voltage spike, cold rating and swapped axle pins. Its one slip is marking the pulse-per-tooth requirement as met when only the input side is.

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
| What it does best | It finds all five order-stopping faults, proves each with traceable worst-case figures, and explains why the bench tests missed them. | It finds all five order-stopping faults, backs each with a traceable worst-case calculation, and explains why the bench tests missed them. | It finds all five board-stopping faults, proves each with traceable worst-case figures, and explains why the bench tests missed them. |
| What holds it back | It marks one pulse per tooth as "Meets" although its own first comment says the receivers may see no pulse. | It marks one pulse per tooth as "Meets" although its own first comment says the receivers may see no pulse. | It marks "one pulse per tooth" as "Meets" although its own first comment says the receivers may see no pulse. |
| Why this grade | It rightly stops the order, backs every serious fault with checkable figures, and tells the designer what to prove without redesigning the card. The one questionable "Meets" is explained beside it and does not change the decision. | The hold decision is right and clearly explained. Every requirement is checked with live calculations, and each comment says what closes it without redesigning the card. The one inconsistent "Meets" is openly explained and changes nothing. | The hold is right and clearly explained, every requirement is covered, and the live calculations can be followed. Most engineers would miss one or two of these faults. The one generous "Meets" is openly explained and changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated tooth frequencies and signals from IRD 5.1 and 5.2: 44.2 and 1499 Hz, 309 mV and 45.0 V. All match the form.
- Reworked worst-case thresholds with coil, offset, bias, rail, reference and resistor tolerances: 230 mV highest, 115 mV lowest, signal ratio 1.35. All match.
- Reworked output drive with two receivers: 9.1 mA needed, 2.2 mA available, ratio 0.24. Matches. 6.1 fails as reported.
- Reworked U1 heat with all outputs LOW at 45 V and 70 °C: 41.1 mA, 1.60 W, 150 °C. It is 135 °C at 37.5 V and 141 °C with the bench current. All match.
- Reworked the 100 V, 5 ohm transient: 5.4 A, about 72 V at the U1 input, about 67 V across U1 against 60 V. Matches.
- Ran a separate time-step simulation of R101 heating: 74.5 mW with coil inductance and 81.1 mW without. This confirms the quoted 75 and 81 mW.
- Compared all 22 J1 pins on the schematic image with IRD section 7. Only pins 17 and 18 are crossed, as reported.
- Traced output polarity on sheet 2: SNS+ positive gives output LOW, as reported.
- Reworked LOW time: 56.4 % at 44 Hz and 56.0 % at 1499 Hz. Both match, and the bench range of 49.9 to 55.6 % is quoted correctly.
- Checked statements about bench conditions, document revisions, dates and data sheet limits against the inputs. No errors found.
- Checked that every IRD 4.1 to 6.5 requirement and section 7 has a line, every comment has a class and a closing action, and the response and closed columns are empty. All are in place.
- Checked the disposition, finding and class entries against the form's drop-down lists. All are valid.
- Viewed the cover, requirements and comments pages and one check-calculation page as images. No unreadable or cut-off text was found.

Inspector 2:

- Tooth frequency and signal: reworked 44.2 and 1499 Hz, 309 mV and 45.0 V from the 660 and 584 mm wheels. All agree.
- Input thresholds: reworked the highest (210 mV rising, 230 mV falling) and lowest (115 and 119 mV) with coil, offset, bias and tolerances. Ratios 1.35 and 1.15 agree.
- R101 heating: my own time-step simulation gave 75.0 mW with the coil inductance and 81.6 mW without it. This matches the submission's 75 and 81 mW.
- Output drive: reworked 9.1 mA required against 2.2 mA available, pin near 12.3 V, and 0.56 by Tyler's method with two receivers. All agree.
- Card current and regulator heat: reworked 41.1 mA, 1.60 W, 150 °C at 45 V, 135 °C at 37.5 V, 141 °C on bench current, and the 25.5 V limit. All agree.
- 100 V transient: reworked 5.4 A, 72 V at the U1 input and 67 V across U1 against 60 V. Agrees.
- LOW time: reworked 56.4 % at 44 Hz, 56.0 % at 1499 Hz and the 67 us allowance. All agree.
- Pinout: compared all 22 pins of schematic sheet 1 with IRD section 7. Only pins 17 and 18 are crossed, as reported.
- Bench test claims (one load, 5 V fed at TP1, readings within 30 s, fixture wired from the schematic): all match TR-001.
- Completeness: every IRD ref 4.1 to 6.5 plus section 7 has a line. Response and closed columns are empty, the disposition is a valid form choice, and comment classes count 5 A, 3 B and 4 C as the message says.
- Workbook: no formula errors, and the page images I viewed (1, 2, 4 and 7) were readable with no cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Disposition: Hold and resubmit. The input stage cures the low-speed dropout, but the output drive, supply regulator and pinout each have an open Class A item, and EDR-012 section 5 holds a design with any open Class A comment.
   - The work **agrees**
2. 6.1 does not meet: each output drives two 3.3 k pull-ups, so it must sink about 9.1 mA (2 x 15 V/3.3 k; up to about 9.8 mA at rail and resistor tolerance). LED current is about 5.07 mA, so 100 % minimum CTR x 0.7 x 0.7 gives about 2.5 mA (about 2.2 mA with worst-case LED voltage and rail). Tyler used one load and no derating (5.07 vs 4.55 mA), and the bench used one load. It fails with two loads even before derating.
   - The work **agrees**
3. 4.5/4.1 does not meet, U1 heat: at 45 V with all four outputs LOW, card current is about 36.4 mA and dissipation (45-0.7-5) x 36.4 mA = 1.43 W; 70 C + 1.43 x 50 C/W = about 141 C. Limit is 110 C (EDR-012) and 125 C (data sheet). Tyler got 115 C at 37.5 V and average current, already above 110 C. Even at average current, 45 V gives about 126 C. LM317HVT is also rated 0 to +125 C junction, so it does not cover -25 C. Chamber runs fed +5 V at TP1, so U1 was never tested hot or cold.
   - The work **differs, and the work is right**: 150 °C uses worst-case part values, as EDR-012 requires; the work also shows 141 °C from bench current.
4. 4.2 does not meet, transient: 100 V through 5 ohm puts about 5.5 A in D2, which clamps at about 70 to 72 V (77.4 V data sheet maximum). U1 input to output is then about 66 to 67 V (up to 72 V) against the 60 V absolute maximum. Not tested.
   - The work **agrees**
5. Section 7 does not meet: IRD pin 17 is CH4 and pin 18 is CH3; the schematic has SPD\_OUT3 on 17 and SPD\_OUT4 on 18. Axles 3 and 4 are swapped. The bench fixture was wired to the schematic, so the test could not show it. All other pins agree.
   - The work **agrees**
6. Tooth frequency range is 44.2 Hz (3 km/h, 660 mm wheel) to about 1499 Hz (90 km/h, 584 mm wheel). Tyler used an average 622 mm wheel: 46.9 and 1407 Hz. The bench covered 45 to 1400 Hz, so both ends were missed and need a rerun. Class C or B.
   - The work **agrees**
7. 5.1 to 5.3, input stage meets by calculation: smallest signal is 44.2 x 7.0 = 309 mV peak. Threshold is about 172 to 176 mV nominal with the 860 ohm coil included, about 210 to 230 mV worst case, giving a ratio of about 1.35 against the 1.25 required. Lowest threshold is about 124 mV or more, above the 100 mV noise. Tyler left out coil resistance (159 and 162 mV).
   - The work **agrees**
8. R101 to R401 are over the derating limit: at 45 V peak (30 mV/Hz x 1499 Hz) each dissipates about 73 to 95 mW depending on how the coil is treated, against 50 mW allowed for a 0603 0.1 W part. Not in Tyler's calculations. Class B, or A by judgment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
