# Write the PA310 power meter calibration datasheet

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22098

> **O\*NET task:** Plan sequences of calibration tests according to equipment specifications and scientific principles.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the full in-house calibration sequence for a model of digital power meter and hand it over as a bench-ready datasheet with limits and blanks for readings. |
|:---|:---|
| Employer (invented) | Kilbourn Standby Power, Inc., Milwaukee, WI |
| To hand over | Excel workbook (calibration datasheet DS-0247 Rev A) |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hey,
>
> Thanks for picking this up. I'm at the Oak Creek line start-up from Monday until after Thanksgiving, so the PA310 power meters are yours.
>
> Short version: we have 14 of these and they've only ever had the factory cal. It runs out in November and we're doing them in house from now on, so we need a datasheet for the model. I've reserved DS-0247, Rev A. I got as far as pulling the files together.
>
> What I need from you is the finished datasheet as an Excel workbook: every test in the order it gets run, with the settings, the standard, the limits and the blanks to write in. One sheet that works for all 14, laid out like DS-0219, ready to print and take to the bench. Error and pass/fail should work themselves out if somebody types the readings in.
>
> What's in the folder:
>
> - PA310_manual_extract.pdf: set-up and spec sections
> - PA310_fleet.csv: where each meter lives and how it's used
> - standards_on_hand.xlsx: what we've got, with uncertainties
> - WI-MET-014: Nancy's rules for writing these. Jean checks against it.
> - DS-0219: one I did last year, for the layout
>
> The cells only use volts, amps, watts and hertz. PF is just calculated from those, so don't bother with it. Nobody uses Wh or harmonics.
>
> It goes to Jean Huang for approval. Samantha Medina is pulling the first two meters off Test Cells 1 and 2 on Monday, November 2, and she'll plan the rest of the swaps from the bench time in your header, so make that number a real one.
>
> The spare, PM-2114, is on my bench if anybody asks. Help yourself to the coffee too.
>
> Benjamin  
> Thursday, October 22

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-0219\_Brightwell\_4560\_RevB.xlsx](inputs/DS-0219_Brightwell_4560_RevB.xlsx) · Excel workbook, 15 KB
- [PA310\_fleet.csv](inputs/PA310_fleet.csv) · CSV table, 2 KB
- [PA310\_manual\_extract.pdf](inputs/PA310_manual_extract.pdf) · PDF, 50 KB
- [WI-MET-014\_Writing\_a\_datasheet\_RevD.docx](inputs/WI-MET-014_Writing_a_datasheet_RevD.docx) · Word document, 39 KB
- [standards\_on\_hand.xlsx](inputs/standards_on_hand.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DS-0247\_Ostrander\_PA310\_RevA.xlsx](output/DS-0247_Ostrander_PA310_RevA.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Benjamin,
>
> DS-0247 Rev A is finished and ready to go to Jean. It has 61 steps on four landscape pages, laid out like DS-0219. I filled in trial readings on every line, and error and pass/fail worked at the limit and just past it. It hasn't been run on a real meter yet.
>
> **Bench time is 1 h 45 min per meter.** That's built from the WI-MET-014 allowances and leaves out the overnight soak and warm-up. All 14 come to about 24.5 hours.
>
> **For Samantha**
> - All 14 meters come due between November 6 and 13; Cells 1 to 4 are first, on the 6th.
> - Cells 1 and 2 come off on Monday the 2nd and soak overnight, so Tuesday the 3rd is the earliest they can be tested.
> - I'd run PM-2114 off your bench before then, once Jean approves. That proves the sheet and the time, and gives Samantha a calibrated spare already set up as Cell 1.
>
> **For Jean**
> - **Method:** AC amps and AC watts are by comparison with MS-031, because MS-022 alone doesn't make 4:1. Everything else is direct.
> - **Tightened limit:** ±10 A DC only reaches a TUR of 3.6, so the accept limit drops from 0.020 A to 0.019 A. MS-031 would be worse there, at 2.9.
> - **Order:** The steps above 10 A run last. Otherwise the meter's shunt needs a 15-minute cool-down before any range of 5 A or lower.
> - **My reading of 3.2:** I ran the 30 V and 10 A ranges in AC as well as DC. Dropping those two points would save 2.5 minutes.
>
> **Check before the first run**
> - I counted two hook-ups, assuming MS-022 gives 0.5 to 20 A from one pair of terminals. If it has a separate high-current terminal, add 5 minutes for each lead move.
>
> **For you**
> - "Written by" is blank for you to fill in.
> - Eleven of the meters run on the floor with the line filter on. The manual's accuracy figures need it off, so we calibrate with it off and put it back afterwards. With it on, the manual adds 0.3 % of reading, so those cells are less accurate than the label suggests. Someone should decide whether that matters.
> - The CTs aren't covered by this sheet.
>
> The file is `output/DS-0247_Ostrander_PA310_RevA.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 1 minute | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 minute**. The tests, limits, running order and bench time follow the lab's rules and the maker's manual, and errors and pass/fail are set to calculate themselves. Only the author's name is missing, and approval needs it.
  - Type the author's name in the blank "Written by" space at the top, because the lab's rules require it before Jean Huang can approve the sheet. (1 minute)
- **1 minute** (counts). The tests, limits, order, pass/fail formulas and 1 h 45 min bench time agree with the manual, standards list and lab rules. Only the author's name is missing, and the approver checks against those rules.
  - Type the author's name in the blank "Written by" space at the top, because the lab's rules require it before Jean Huang can approve the sheet. (1 minute)
- **1 minute**. The tests, limits, running order, automatic pass/fail and 1 h 45 min bench time agree with the manual, standards list and lab rules. Only the author's name, which the lab requires, is missing.
  - Type the author's name into the blank "Written by" space at the top of the sheet before it goes to Jean Huang for approval. (1 minute)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Written by" space in the header is a blank line. The lab's writing rules require the author's name there, so it must be filled in before Jean Huang approves the sheet. *(missing)*

The verdict: A bench-ready datasheet: the test points, standards, limits, running order and 1 h 45 min bench time all check out, and error and pass/fail calculate correctly. The only fault is that the author's name is left blank in the header.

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
| What it does best | All 61 test points, limits and standards follow the lab's rules, in an order that avoids heat waits and needs only two hook-ups. | All 61 points, limits and standards follow the lab's rules, in an order that avoids shunt warm-up waits and extra lead moves. | All 61 test points, limits and methods follow the lab's rules, in an order that needs only two hook-ups and no cool-down waits. |
| What holds it back | The author's name is left as a blank line in the header, which must be filled in before approval. | The author's name is left blank in the header, though the lab's rules require it before approval. | The author's name is left blank in the header, which the lab's rules require before Jean Huang can approve it. |
| Why this grade | The sheet can go to the bench as it stands. Points, limits, uncertainties and the 1 h 45 min bench time check out, and it avoids traps most would hit somewhere. Only the author's name is missing. | The sheet is ready for the bench. Test points, limits, standards and the 1 h 45 min bench time all check out against the lab's rules, and pass/fail calculates itself. Only the author's name needs filling in. | The sheet is ready to print and use. Points, limits, standards and the 1 h 45 min bench time check out against the manual and lab rules, and traps most people would trip on are handled. Only the author's name is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The test points, limits, choice of standards, running order and bench time all follow the lab's rules and the manual. Pass/fail worked on every line when trial readings were entered. It prints cleanly and can go to Jean.
- **Nothing** (counts). The test points, limits, choice of standards, running order and bench time all follow the lab's rules and the manual. It prints cleanly and works out pass or fail itself, so it can go to Jean for approval.
- **Nothing**. The test points, standards, limits, running order and 1 h 45 min bench time all agree with the manual and the lab's own rules. Error and pass/fail formulas are sound, and it prints cleanly. It can go to Jean.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: A complete, bench-ready datasheet: the test points, standards, limits, running order and 1 h 45 min bench time all follow the lab's rules, and error and pass/fail calculate correctly on all 61 steps. Nothing wrong was found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 61 test points, limits and uncertainty ratios follow the lab's rules, in an order that avoids heating the meter's shunt before low-current tests. | Every test point, limit and standard choice follows the shop's rules, in an order that avoids cool-down waits and gives a bench time you can trust. | Every required test point, limit and standard follows the lab's rules, in an order that avoids heating the meter and extra lead changes. |
| What holds it back | The notes and hook-up lines are dense and print small, and one connection assumption about the calibrator's current terminals is left for the bench to check. | It is untested on a real meter, and the two-hook-up count rests on an unconfirmed assumption about the calibrator's current terminals. | The two-hook-up count assumes one calibrator current terminal and is flagged only in the message, so bench time could grow slightly. |
| Why this grade | The sheet can go to the approver as is. Points, limits, standards, test order and the 1 h 45 min bench time all check out against the source files, and the message raises the right practical issues. | The sheet is ready to approve and print. Its limits are correct, it covers all 14 meters, pass/fail calculates itself, and the scheduling time is sound. Most professionals would miss a working level, a rounding rule or the best order. | The sheet is ready for approval and printing. Limits, test points, order and the 105-minute bench time all check out against the manual and lab rules, where most professionals would miss a point or two. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Derived the point list from WI-MET-014 section 3 and the fleet file before opening the work. It came to 61 points (AC V 14, AC A 15, DC V 6, DC A 6, AC W 13, DC W 4, Hz 3). The sheet has the same 61.
- Working levels: 120 V, 480 V, 0.62 A, 3.1 A and 16.7 A are needed. 240 V, 2.7 A, 27.6 V and 7.5 A are not. The sheet agrees.
- Checked the spec limits against manual section 6.2, including the PF 0.5 term and the 1 kHz and DC bands. All correct.
- Checked U against the MS-022 and MS-031 bands and the lowest usable MS-031 range at every step. All correct.
- Direct or comparison choice: AC A and AC W need MS-031, and the other blocks stay direct. DC A at ±10 A has a TUR of 3.64 direct against 2.86 with MS-031, so the choice is right.
- Accept limits: the 0.019 A tightened limit is correct, and every limit is rounded toward zero to the display resolution in manual section 6.3.
- Recalculated the workbook with trial readings on all 61 lines. Readings at the positive and negative limit all gave P. Readings one count past the limit all gave F.
- Order: steps above 10 A come last, the 1 kHz steps have the frequency filter off, and the steps above 11 A fit within the 17 min output limit. No cool-down wait is needed.
- Bench time: 33 × 1 + 28 × 1.5 + 2 × 5 + 20 = 105 min = 1 h 45 min, and 14 meters come to 24.5 h. Both are correct.
- Pre-check and wrap-up: warm-up times, zero-level compensation, the section 2.3 settings, scaling off and restored, no adjustment, and the LIMITED label all match the manual and WI-MET-014.
- Message: due dates, weekdays, the TUR figures and the 2.5 min saving all check against the inputs.
- Page images and print set-up: four landscape pages with a repeated header row, all readable with nothing cut off or overlapping.

Inspector 2:

- Derived the test points independently from WI-MET-014 section 3, the fleet CSV and the manual. Main ranges are AC 300 V / 5 A and DC 30 V / 10 A. Got the same 61 points, including working levels 120 V, 480 V, 0.62 A, 3.1 A and 16.7 A. The 30 V and 10 A AC points are a disclosed judgement call.
- Recalculated all spec limits from manual section 6.2, including the 1 kHz band, DC watts and the PF 0.5 term. All match.
- Recalculated U for every step from the MS-022 and MS-031 tables: band boundaries, lowest MS-031 range, DC power formula and S·sin φ term. All match.
- Checked TURs and method choice. Direct AC A gives 1.5 at 5 A and 1.0 at 20 A, so comparison is right. DC 10 A gives 3.6 direct against 2.9 with MS-031, so direct with a tightened limit of 0.019 A is right.
- Checked accept limits: rounded toward zero to the UUT resolution for each range and power range. All correct.
- Typed readings at the accept limit and one count past it, both signs, on all 61 lines and recalculated. All 61 gave P at the limit and all 61 gave F past it.
- Checked the test order against the manual's shunt cool-down rule and the MS-022 time limit above 11 A. Steps over 10 A are last and need about 6 min against 17 min allowed. No conflict.
- Recalculated bench time: 33 × 1 + 28 × 1.5 + 2 × 5 + 20 = 105 min = 1 h 45 min, or 24.5 h for 14 meters. Matches.
- Checked set-up lines against manual 2.1 to 2.5 and the standards use notes: LFIL, FFIL, CF, scaling, zero-level compensation, phase signs, hook-up and restoring settings. All consistent.
- Checked the message's dates, due dates, count of 11 meters with line filter on, and the 2.5 min saving against the files. All correct.
- Rendered the print: four landscape Letter pages, header row repeated, nothing clipped or overlapping, layout follows DS-0219.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Main ranges from the fleet list: AC 300 V (7 of 12 AC meters) and 5 A (9 of 12); DC 30 V and 10 A (the 2 charger bench meters). Other AC range pairs in use: 600 V x 5 A, 150 V x 20 A, 150 V x 1 A. Working levels to add under WI-MET-014 3.3: 120 V on 150 V, 480 V on 600 V, 0.62 A on 1 A, 16.7 A on 20 A. 240 V, 230 V, 27.6 V and 7.5 A are already within 10 % of range of a point.
   - The work **differs, and the work is right**: Work adds 3.1 A (Test Cell 5). It is 12 % of range from 2.5 A, so rule 3.3 requires it.
2. Applying section 3 of WI-MET-014 gives 60 points: AC V 14, Hz 3, DC V 6, AC A 14, DC A 6, AC W 13, DC W 4. AC V: 15, 30, 60 full range; 120 and 150 V on 150; 30/75/150/225/300 V on 300 plus 300 V at 50 Hz and 1 kHz; 480 and 600 V on 600. AC W: 300x5 at 0.5/2.5/5 A, PF 0.5 lag and lead, 50 Hz and 1 kHz; the other three pairs at unity and 0.5 lag. A few extra points are acceptable.
   - The work **differs, and the work is right**: 61 points, not 60; the extra AC amps point is the required 3.1 A working level.
3. Standards: AC V, Hz and DC V direct from MS-022 (lowest TUR 4.7, at 600 V). AC A and AC W by comparison with MS-031, since MS-022 direct gives only 1.5 at 5 A, 1.0 at 20 A and 1.5 at 1500 W; with MS-031 every AC A and W point is 4.2 or better. DC A and DC W direct from MS-022 (DC W at 300 W is 4.5). MS-021 is out at the vendor.
   - The work **agrees**
4. Only the DC 10 A points (+10 and -10 A) fall under 4:1: spec limit 0.020 A, U 0.0055 A, TUR 3.6 (MS-031 gives 2.9). Accept limit = 0.020 x sqrt(1 - 1/3.636^2) = 0.01923, rounded down to 0.019 A.
   - The work **agrees**
5. Main AC full-scale limits at 60 Hz: 300 V +/-0.45 V (U 0.059, TUR 7.6); 5 A +/-0.0075 A (U 0.00125, TUR 6.0); 1500 W at unity PF spec 2.25 W, accept 2.2 W (U 0.375, TUR 6.0); 750 W at PF 0.5 spec 0.75 + 0.75 + 1.299 = 2.799 W, accept 2.7 W (U 0.56, TUR 5.0). At 1 kHz: 0.90 V, 0.015 A (TUR 4.3), 6.0 W (TUR 4.4).
   - The work **agrees**
6. Other AC power pairs: 600 V x 5 A and 150 V x 20 A, 3000 W +/-4.5 W, and 1500 W at PF 0.5 lag spec 5.598 W, accept 5.5 W. 150 V x 1 A, 150 W spec 0.225 W, accept 0.22 W, and 75 W at PF 0.5 lag spec 0.2799 W, accept 0.27 W.
   - The work **agrees**
7. Set-up must store the user set-up, then turn scaling OFF and line filter OFF (both are ON in most of the fleet), fix ranges, set CF 3, warm up (PA310 30 min, MS-022 30 min, MS-031 60 min) and run zero-level compensation with no current flowing. Wrap-up recalls the user set-up and calls for a LIMITED label (Wh and harmonics not covered). No in-house adjustment.
   - The work **differs, and the work is right**: Settings are written down and re-entered, as DS-0219 does, not stored in memory; everything else matches.
8. Order: V and A are proven before W on the same ranges, and the 20 A range amps and watts go last, together, because the shunt needs a 15 min rest after more than 10 A and MS-022 is limited to 17 min in any 60 at 20 A. Bench time with three hook-ups: 33 direct x 1 + 27 comparison x 1.5 + 3 x 5 + 20 = 108.5 min, about 1 h 50 min. Each extra hook-up adds 5 min.
   - The work **differs, and the work is right**: Order matches. Two hook-ups suffice: 33 + 42 + 10 + 20 = 105 min; extra lead moves are flagged.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
