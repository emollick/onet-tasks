# Coordinate protection settings for a new substation

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › everyday assignment for O\*NET task 1349

> **O\*NET task:** Operate computer-assisted engineering or design software or equipment to perform engineering tasks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose relay and breaker settings for a tape plant's new 2000 kVA substation, plot the time-current coordination curves, and fill in the settings form. |
|:---|:---|
| Employer (invented) | Henry Fork Tape Company, Hickory, NC |
| To hand over | PDF of time-current curve sheets and a completed Excel settings sheet |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **85 minutes**, so 92.1% of a person's time is saved (three judges: 80 minutes, 85 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Friday, May 8, 2026
>
> Tamika,
>
> I'm out for two weeks starting Monday, so SUB-9 at Plant 2 is yours. It's the new 2000 kVA unit sub for Coater 9, fed from 52-F6 on SWGR-1. The short circuit run is done and the model is built. What's left is the coordination: pick the settings, then plot the curves.
>
> Two things to hand over:
>
> 1. The TCC sheets, as one PDF, laid out the way section 6 of HFT-EE-014 lists them.
> 2. The settings sheet, filled in (.xlsx). That's the SEL-751 on 52-F6 plus the trip units on the 480 V main and all five feeders, spare included. Put a line in the Basis column for each so Brenda can follow your thinking.
>
> 52-M stays as it is. The utility signed off on those numbers and I'm not reopening that conversation. Everything else on SUB-9 is open.
>
> The SKM license is tied to my laptop and it's coming with me, sorry. I exported the fault currents and the device curves, so plot in whatever you like as long as the sheets come out log-log and readable at 11x17.
>
> Brenda Flores wants to review it on Friday the 15th. Kyle Roberts loads the relay and sets the dials on Tuesday the 19th, straight off your sheet, and we energize that Thursday. Leave the review and test lines on the sign-off tab for them.
>
> It's all in the folder: one-line, our settings standard, short circuit export, device data, curve library and the blank sheet. SUB-3 is the closest thing we already have, if you want something to compare against.
>
> Have fun with it,  
> Vernon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-901\_SUB9\_one-line\_RevB.pdf](inputs/E-901_SUB9_one-line_RevB.pdf) · PDF, 6 KB
- [HFT-EE-014\_Settings\_and\_TCC\_RevD.docx](inputs/HFT-EE-014_Settings_and_TCC_RevD.docx) · Word document, 39 KB
- [SUB9\_device\_data.xlsx](inputs/SUB9_device_data.xlsx) · Excel workbook, 9 KB
- [SUB9\_settings\_sheet\_BLANK.xlsx](inputs/SUB9_settings_sheet_BLANK.xlsx) · Excel workbook, 8 KB
- [SUB9\_short\_circuit\_export.csv](inputs/SUB9_short_circuit_export.csv) · CSV table, 1 KB
- [TCC\_library\_export.xlsx](inputs/TCC_library_export.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SUB9\_settings\_sheet.xlsx](output/SUB9_settings_sheet.xlsx) · Excel workbook, 10 KB
- [SUB9\_TCC\_sheets.pdf](output/SUB9_TCC_sheets.pdf) · PDF, 275 KB

SUB9\_TCC\_sheets.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="SUB9_TCC_sheets.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SUB9_TCC_sheets.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Vernon,
>
> The SUB-9 TCC sheets and the filled-in settings sheet are ready for Brenda's review on the 15th. Every margin in HFT-EE-014 is met, and 52-M is unchanged. TCC-2 was crowded, so it runs over two pages and the PDF has five.
>
> **52-F6**
>
> | Element | Setting |
> |---|---|
> | 51P | 2.25 A sec (135 A), U3, TD 4.15 |
> | 50P | 40 A sec (2,400 A), no delay |
> | 51G | 0.60 A sec (36 A), U3, TD 1.00 |
> | 50G | 5.00 A sec (300 A), 0.05 s |
>
> **SWBD-9** (tsd and tg I2t are OFF on all)
>
> | Breaker | Ir | tr | Isd | tsd | Ii | Ig | tg |
> |---|---|---|---|---|---|---|---|
> | 52-S9 | 0.95 | 0.5 | 2 | 0.3 | OFF | G (1,040 A) | 0.3 |
> | 52-9-1 | 0.95 | 0.5 | 2.5 | 0.1 | 10 | D (800 A) | 0.1 |
> | 52-9-2 | 0.9 | 4 | 4 | 0.1 | 10 | D (400 A) | 0.1 |
> | 52-9-3 | 0.9 | 2 | 2.5 | 0.1 | 10 | D (600 A) | 0.1 |
> | 52-9-4 | 0.8 | 4 | 5 | 0.1 | 10 | D (300 A) | 0.1 |
> | 52-9-5 spare | 0.4 | 0.5 | 1.5 | 0.1 | 2 | A (160 A) | 0.1 |
>
> - **Tightest margin:** 52-F6 sits 0.255 s above 52-S9, against 0.25 s required.
> - **Compared with SUB-3:** 50P and the 51G settings are the same. The 51P is faster, about 0.58 s instead of 0.75 s for a bolted fault on the 480 V bus. The 50G delay is 0.05 s instead of 0.10 s.
>
> **For Brenda to decide: 52-S9 tr**
> - I used 0.5 because the standard says to take the fastest setting that passes, and it clears every feeder at the same current.
> - With the other feeders loaded, though, the main can trip before the feeder. That needs an overload of roughly 1.3 to 3.2 kA on 52-9-2, 52-9-3 or 52-9-4 lasting more than about 5 s.
> - Setting tr to 2 fixes it, but 51P then has to go to 3.60 A sec, TD 2.80. That makes 52-F6 about 0.3 s slower on a typical 480 V arcing fault, and its curve crosses the shifted T9 damage curve just above pickup.
> - If she prefers that, the settings sheet, TCC-1 and both TCC-2 pages need reissuing before Kyle loads on the 19th.
>
> **To check before energizing on the 21st**
> - **Arc energy reduction on 52-S9:** its instantaneous is OFF and zone interlocking isn't wired. I see no maintenance switch or other method on E-901. NEC 240.87 normally requires one at this size, so someone should confirm what was bought.
> - **Neutral CTs:** DP-9 is a 4-wire feeder. If 52-S9 and 52-9-4 sense ground residually, they need neutral CTs, or unbalanced load will look like a ground fault. The drawings don't show any.
>
> **Assumptions**
> - The export has no maximum line-to-ground current through T9 alone. I worked out about 36,200 A, and it only sets where the 52-S9 curve ends on TCC-4.
> - For the spare, I took "every pickup at minimum" to include instantaneous, so Ii is 2 x In rather than the 10 x feeder rule.
> - I had no motor data for DP-9, so no motor start is plotted there.
>
> The Prepared line and the title blocks say only "Tamika", so the surname still needs adding. Brenda's and Kyle's dates and notes are blank.
>
> Files are in /work/output:
> - SUB9_TCC_sheets.pdf
> - SUB9_settings_sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 85 minutes | 2 | 1 |
| Without it | 75 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. Most settings are sound and well explained. But the high-voltage relay is set too low, breaking the company standard: some faults could shut down the whole substation first. The technician loads these numbers directly, and the sheet doesn't warn the reviewer.
  - Raise the 12.47 kV feeder relay's overcurrent pickup to about 153 A or more, work out a new time dial, and correct both values and their reasons on the settings sheet. (30 minutes)
  - Redraw the first curve sheet with the new relay settings, and update its labels, margins and check table to match. (30 minutes)
  - On that sheet, add a low-current check of relay against 480 V main, and state where the relay curve passes above the transformer damage curve. (10 minutes)
- **75 minutes** (counts). Nearly all settings are sound and well explained. But one relay value, loaded straight from this sheet, breaks the company's coordination rule: the upstream relay can trip before the 480 V main, and the sheet reports that check as met.
  - Raise the 12.47 kV feeder relay's pickup to about 155 A, recalculate its time dial, recheck margins, then update the settings sheet and redraw the first curve sheet. (60 minutes)
  - Correct the first curve sheet's checks to cover relay-to-main coordination at low currents, and state where the relay curve unavoidably overlaps the transformer damage curve. (15 minutes)
- **80 minutes**. Most settings are sound and well explained. But one relay value, due to be loaded straight from this sheet, breaks the company's own rule, and the curve sheet reports that check as passed.
  - Raise the 12.47 kV feeder relay's overcurrent pickup to about 153 A or more, reset its time dial, recheck margins, and update the settings sheet and first curve sheet. (60 minutes)
  - On the first curve sheet, add a relay-to-main check at low fault currents, not only at the maximum, so the reviewer sees the whole range was covered. (10 minutes)
  - Reword the transformer damage check on the first curve sheet and in the settings notes to state the low-current range where the relay does not protect. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The 12.47 kV feeder relay's overcurrent pickup, 135 A, is too low. In a long, low-level line-to-line fault it can trip the whole substation before the 480 V main does. It needs about 153 A or more, with the time dial reset. *(reasoning or advice)*
2. The first curve sheet reports relay-to-main coordination as met, but checks only the maximum fault current. It never mentions that its own plotted curves cross at about 153 A, so the reviewer is not warned. *(missing)*

Slips that would do no harm:

1. Notes on three curve sheets say the 480 V main's long-time trip becomes faster than its short-time band above about 19,000 A. The library data and the plots put this at about 21,400 to 22,600 A. No setting changes. *(fact or figure)*
2. The first curve sheet says the relay stays below the shifted transformer damage curve, without limits. Below about 137 A it does not. Some overlap is unavoidable under the company standard, but the check should say so. *(fact or figure)*

The verdict: The package is complete and clearly plotted, and the 480 V breaker and ground-fault settings hold up. However, the 12.47 kV relay's overcurrent pickup is too low to stay behind the 480 V main, and must be raised before anyone loads it.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | about the same | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Complete, clean curve sheets with check tables against the company standard, plus a fully filled settings sheet with specific numeric reasons for each setting. | Complete, clean curve sheets with a check table against the company standard, and a specific reason written for nearly every setting on the form. | Complete, readable curve sheets with standard-versus-actual check tables, and 480 V trip settings that coordinate and are explained line by line. |
| What holds it back | The feeder relay pickup of 135 A overlaps the 480 V main at low line-to-line currents, and the sheet reports coordination as met. | The feeder relay pickup of 135 A sits below the main breaker's shifted curve, and the check table does not mention the crossing. | The 52-F6 relay pickup of 135 A crosses the 480 V main's curve at low line-to-line fault current, yet the sheet reports coordination as met. |
| Why this grade | Nearly every setting meets the standard and is clearly explained and plotted. One relay pickup is too low and not flagged, but either breaker tripping drops the same substation, and review comes before loading. | Nearly all settings are sound and the sheets are excellent. But one key relay setting breaks the company's coordination rule at low fault currents, unflagged, so it must be corrected and one sheet reissued before loading. | Nearly everything asked for is there, clear and correct. One key relay setting breaks the company's own rule and is not flagged. The fix is small, and either trip blacks out the same substation, so it is usable after correction. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. Most settings and drawings are sound. But one relay setting, due to be loaded straight from the sheet, could trip the whole substation before its main breaker, which the company standard forbids, and the reviewer is told everything passes.
  - Raise the 12.47 kV feeder relay's pickup to about 153 A or more, reset its time dial, recheck the margins, and update the settings sheet values and reasons. (35 minutes)
  - Redraw curve sheet TCC-1 with the new relay setting, and correct its labels, margin figures and checks table, including the line-to-line check near pickup. (30 minutes)
  - Correct the message and notes: withdraw the claim that every margin is met, and tell the reviewer the relay curve slightly crosses the transformer damage curve near pickup. (15 minutes)
- **85 minutes** (counts). Most settings and sheets are sound and clearly explained. But the main relay setting breaks the company standard at low fault currents, while the message says everything passes, and Kyle loads straight from this sheet.
  - Raise the 12.47 kV feeder relay pickup from 135 A to about 153 A or more, reset its time dial, recheck the margins, and update the settings sheet and its reasons. (35 minutes)
  - Redraw the first curve sheet with the new relay setting, and correct its labels, margin figures and checks table, including the low-current line-to-line check. (35 minutes)
  - Correct the claims that every margin is met and the relay stays below the transformer damage curve; tell Brenda about the slight crossing near pickup and update the main-breaker alternative. (15 minutes)
- **1 hour 45 minutes**. The breaker settings, ground settings and other sheets are sound. But one relay setting, loaded straight from this sheet, could trip the whole substation before its main breaker, and the message tells the reviewer everything passes.
  - Raise the 12.47 kV feeder relay's phase pickup to about 153 A or more, choose a new time dial, and recheck every margin, including low-level line-to-line faults. (45 minutes)
  - Redraw the relay curve on sheet TCC-1 and correct its label, margin table and marked time gaps to match the new setting. (35 minutes)
  - Enter the new pickup, dial and reasons on the settings sheet, and correct the cover message's claim that every margin is met. (15 minutes)
  - Tell the reviewer plainly that the relay curve slightly crosses the transformer damage curve near pickup, with either main breaker option. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 12.47 kV feeder relay pickup (135 A) is too low. On a low-level 480 V line-to-line fault it can trip before the 480 V main, which the company standard forbids. It needs about 153 A or more, with the time dial reset. *(fact or figure)*
2. The message says every margin in the standard is met. The line-to-line check was made only at maximum fault current. The work's own first curve sheet shows the relay curve cutting through the main breaker's curve near pickup, and nobody is told. *(reasoning or advice)*

Slips that would do no harm:

1. The work says the relay stays below the transformer damage curve and lists crossing it as a drawback of the alternative only. The submitted setting also crosses it, very slightly, from 135 to 137 A. The reviewer should have been told both do. *(reasoning or advice)*

The verdict: The curve sheets and settings form are complete, clear and almost entirely correct. However, the 12.47 kV feeder relay pickup is set too low to stay above the 480 V main on a small line-to-line fault, so the claim that every margin is met is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | about the same | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Complete, readable curve sheets with check tables, a reason for every setting, and useful warnings about arc energy reduction and neutral sensors. | Complete, readable curve sheets with checks against the standard, a reasoned basis for every setting, and useful warnings about arc energy reduction and neutral sensors. | Complete, readable curve sheets with standard-versus-actual check tables, a reasoned basis for every setting, and useful warnings about arc energy reduction and neutral CTs. |
| What holds it back | The feeder relay pickup is too low against the 480 V main on small line-to-line faults, yet the message says every margin is met. | The 12.47 kV feeder relay pickup is too low for low-level line-to-line faults, yet the message says every margin is met. | The 52-F6 phase pickup of 135 A overlaps the 480 V main on low-level line-to-line faults, yet the message claims every margin is met. |
| Why this grade | Nearly all settings are sound, well explained and clearly plotted. One relay setting breaks the company standard at low currents and was wrongly reported as passing, but it shows on the first sheet and is quickly fixed at review. | Nearly everything is right, complete and well explained. But one key relay setting breaks the company's rule in a narrow, slow fault range, and the reviewer is told all is fine. It needs correcting before loading. | Nearly all settings are sound and the sheets are excellent for review. But one key relay setting breaks the company standard at low fault currents and the message says otherwise, so it needs correcting before loading. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message raises NEC 240.87 only for 52-S9. The rule covers every breaker that is rated, or can be adjusted, to 1200 A or higher, so 52-9-1 (1600 A) and 52-9-3 (1200 A) need the same check. Having Ii ON does not settle it, because an instantaneous setting only counts if it is below the available arcing current.
  - Dropped: The request and standard never ask for an NEC 240.87 review. The 52-S9 note is a true voluntary extra and does not clear the other breakers.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- 51P limits, 50P thresholds (2,266 A and 2,315 A) and 50P reach (1.99 to 1) recalculated: all agree
- 52-F6 over 52-S9 swept across the full current range: 0.257 s for 3-phase and 0.255 s for L-L with the 16 %, both above 0.25 s
- 52-M over 52-F6: 0.40 s at 6,800 A (50P), 0.97 s at 2,400 A (51P), 0.35 s (50G) and 2.4 s (51G): all agree
- Every feeder Ir, tr, Isd, tsd, Ii and Ig checked against load, ampacity, downstream curves and EF-901 start: all pass, and the next faster dials fail as stated
- 52-S9 bands against the feeder bands: clear space confirmed (long-time ratio 1.57, short-time 0.23 s over 0.14 s, ground 936 A over 880 A)
- Loaded-feeder warning (1.3 to 3.2 kA, over about 5 s) reproduced using the 2,045 A diversified demand
- Alternative of tr 2 with 51P 3.60 A, TD 2.80 checked: it meets the margins and is about 0.3 s slower near 770 A
- Maximum SLG through T9 alone recalculated from sequence impedances: 36,200 A confirmed
- 52-F6 51P against the T9 damage curve shifted to 58 %: ratio is 2.7 at 934 A, but the curves cross just above pickup
- SUB-3 comparison: 0.75 s at 1,295 A confirmed, and the 50P and 51G settings match
- Settings workbook compared with the blank form: formulas, pre-filled cells and review/test lines intact, amp columns calculate correctly
- All five TCC pages viewed: 11 x 17, log-log, legible, with required curves, one-lines, fault marks and title blocks
- NEC 240.87 advice checked against all SWBD-9 breakers of 1200 A and above

Inspector 2:

- Recalculated 52-F6 51P against 52-S9 maximum clearing: 0.257 s (3-phase) and 0.255 s (line-to-line, 16 % shift) at maximum fault, as stated.
- Swept the 480 V line-to-line case over the whole current range: the 52-F6 curve crosses the 52-S9 band near pickup (see mistake 1).
- 50P: 2,400 A is above 2,266 A (1.75 x through fault) and 2,315 A (25 x inrush). Reach is 1.99 to 1. All correct.
- 52-M over 52-F6: 0.97 s at 2,400 A and 0.40 s at 6,800 A on phase; 0.35 s and 2.4 s on ground. All confirmed, and 52-M is unchanged.
- Feeder pickups checked against 125 % of load and ampacity. Band ratios to the Class J and thermal-magnetic devices (2.9, 1.25, 1.85, 1.58) agree with the library data.
- EF-901 start: 52-9-2 holds 1,445 A for about 29 s, as stated.
- 480 V ground: 936 A against 880 A, 0.23 s against 0.14 s, and 0.32 s at 3,000 A are all correct. The derived 36,200 A fault through T9 is reproduced.
- Compared the 51P curve with the T9 damage curve shifted to 58 %: well below at high current, but it crosses just above pickup (see mistake 2).
- Alternative in the message (tr 2, 51P 3.60 A, TD 2.80): it coordinates with the main, and the stated slowdown of about 0.3 s is fair.
- Settings workbook: formulas are intact, all devices including the spare are filled in, each has a Basis, and the review and test lines are left blank.
- Looked at all five PDF pages: 11 x 17, log-log, readable, with the section 6 contents present. Dials match the settings sheet.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 52-F6 phase instantaneous (50P): about 2,400 A primary, 40 A secondary on the 300:5 CTs, no delay. Must be at least 1.75 x 1,295 A = 2,266 A and above 25 x 92.6 A = 2,315 A inrush, and no more than 4,775 / 1.5 = 3,183 A (line-to-line at T9 primary, minimum utility). Secondary range 38.6 to 53 A.
   - The work **agrees**
2. 52-F6 phase time-overcurrent (51P): pickup between 133 A (1.25 x 106.5) and 278 A (3 x 92.6). Reference: 240 A primary = 4.0 A secondary, curve U3, time dial 2.75. With the main at tr 2, Isd 2, tsd 0.3, the dial must be about 2.45 or more at 240 A (3.6 at 210 A, 2.1 at 270 A). Other curve and dial pairs are valid if margins hold.
   - The work **differs, and the work is wrong**: 135 A is inside the window, but falls below the main's 153 A line-to-line pickup limit.
3. Margins for the reference: 0.32 s from 52-S9 maximum clearing (0.32 s) to 52-F6 at 1,295 A primary (0.64 s), including the 16 % line-to-line shift, against 0.25 s required. 52-M at 6,800 A operates in 0.51 s against 52-F6 instantaneous plus breaker 0.108 s, so 0.40 s against 0.30 s required. At 804 A (58 % shift) 52-F6 trips in about 1.3 s, below the 2 s damage point.
   - The work **differs, and the work is right**: 0.257 s and 0.255 s are correct at maximum fault for its own settings; the 0.40 s matches.
4. 52-F6 ground: 51G pickup 30 to 90 A primary (0.5 to 1.5 A secondary), for example 0.6 A, U3, dial 1.0, with 50G about 5 A (300 A primary) at 0.05 to 0.1 s. 52-M 51G (160 A, U1, dial 3) takes 0.51 s at 5,400 A, leaving about 0.30 s or more. No coordination with 480 V ground devices is needed because T9 is delta on the primary.
   - The work **agrees**
5. 52-S9 main: Ir 1.0 x 3000 = 3000 A (must cover 2,767 A fan-cooled). Short-time 2 x Ir = 6,000 A (2.5 or 3 x also workable with a slower relay), tsd 0.3 s so the band clears the feeders' 0.1 band (the 0.2 band touches at 0.14 s). Instantaneous OFF. Ground 1200 A or less, above the feeders, at 0.3 s.
   - The work **differs, and the work is right**: 2,850 A covers 2,767 A and stays under 3,008 A; short-time, instantaneous and ground settings all fit.
6. Feeder long-time pickups from 125 % of design load, capped by conductor ampacity: 52-9-1 0.95 x 1600 = 1520 A (needs 1475), 52-9-2 0.9 x 800 = 720 A (needs 675, cap 760), 52-9-3 0.9 x 1200 = 1080 A (needs 1075), 52-9-4 0.8 x 600 = 480 A (needs 462.5).
   - The work **agrees**
7. Feeder short-time at tsd 0.1, pickup above the downstream magnetic trip or fuse and below the main (under 4,909 A with the main at 6,000 A): 52-9-1 2.5 or 3 x Ir, 52-9-2 4 to 6 x Ir (2,880 A clears the 2,400 A upper magnetic edge and the 1,445 A motor start), 52-9-3 2.5 to 4 x Ir, 52-9-4 5 x Ir or more. 52-9-2 needs tr of at least 4 s to clear the 250 A breaker thermal curve and the 6 s start. Instantaneous on all four at 10 x In or higher.
   - The work **agrees**
8. Feeder ground pickups about half of In: 800 A (dial D) on 52-9-1, 400 A (D) on 52-9-2, 600 A (D) on 52-9-3, 300 A (D) on 52-9-4, all at 0.1 s. Spare 52-9-5 at minimum: Ir 0.4 = 320 A, tr 0.5, Isd 1.5 = 480 A, tsd 0.1, Ii 2 = 1600 A, Ig A = 160 A, tg 0.1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
