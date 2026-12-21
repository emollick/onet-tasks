# Specify a custom cable rewind line

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Engineers](../README.md) › everyday assignment for O\*NET task 9694

> **O\*NET task:** Provide information needed for the development of custom-made machinery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Complete an application data sheet and winding calculations so engineers can start designing a custom machine that rewinds fiber cable onto shipping reels. |
|:---|:---|
| Employer (invented) | Henry Fork Winding Machinery, Inc., Hickory, NC |
| To hand over | Application data sheet (Word) and winding calculation workbook (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **20 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Paul Myers <pmyers@henryforkwinding.com>  
> **To:** Mason Williamson <mwilliamson@henryforkwinding.com>  
> **Date:** Monday, April 20, 2026, 8:12 AM  
> **Subject:** Lyle Creek rewind line, data sheet for engineering
>
> Good morning Mason,
>
> I hope you got some rest after the trade show. While you were gone, Earl and I had a great visit at Lyle Creek Cable in Claremont. They want one custom cut-to-length rewind line to replace two old machines, and I'd love for you to take it from here.
>
> Barbara's group starts the concept on Thursday morning, and they need the application data sheet first. Could you fill in our EF-12 for this machine and work out the winding numbers behind it? Barbara should be able to lay out the machine and start on drives, brakes and shafts from your sheet without going back to Heather Mendez for anything we already know.
>
> I've attached everything we have:
>
> - Earl's visit notes
> - Heather's email with her answers
> - her product list and reel schedule
> - Roger's plan of the bay
> - our blank EF-12 and the ED-07 calculation practice
>
> Heather asked two things of us in her email, the 432 ribbon length and the runoff cables. Please settle both on the sheet.
>
> What I need from you by end of day Wednesday:
>
> 1. The completed EF-12, in Word.
> 2. The winding calculations in Excel, with every put-up on its own row and live formulas, so Barbara can change a speed or a tension and see what moves.
>
> They go to Barbara, with a copy to Marvin for controls and Fatima for the estimate. Leave the signature lines open and I'll walk it over with you Thursday.
>
> Thank you for picking this up. It's a nice job, and I'm glad it's in your hands.
>
> Paul
>
> Paul Myers  
> Vice President, Sales  
> Henry Fork Winding Machinery, Inc.  
> Hickory, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ED-07\_Winding\_Calculation\_Practice\_Rev4.pdf](inputs/ED-07_Winding_Calculation_Practice_Rev4.pdf) · PDF, 5 KB
- [EF-12\_Application\_Data\_Sheet\_Rev6\_BLANK.docx](inputs/EF-12_Application_Data_Sheet_Rev6_BLANK.docx) · Word document, 41 KB
- [Email\_Mendez\_2026-04-15.eml](inputs/Email_Mendez_2026-04-15.eml) · email, 4 KB
- [LCC-F-207\_Rewind\_Bay\_Plan.pdf](inputs/LCC-F-207_Rewind_Bay_Plan.pdf) · PDF, 4 KB
- [PE-0588\_Rewind\_Product\_List\_RevC.xlsx](inputs/PE-0588_Rewind_Product_List_RevC.xlsx) · Excel workbook, 9 KB
- [RS-114\_Reel\_Schedule\_RevF.pdf](inputs/RS-114_Reel_Schedule_RevF.pdf) · PDF, 4 KB
- [Visit\_Notes\_Lyle\_Creek\_2026-04-08.docx](inputs/Visit_Notes_Lyle_Creek_2026-04-08.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EF-12\_Q26-0417\_Lyle\_Creek\_Rewind\_Line.docx](output/EF-12_Q26-0417_Lyle_Creek_Rewind_Line.docx) · Word document, 48 KB
- [Winding\_Calcs\_Q26-0417\_Lyle\_Creek.xlsx](output/Winding_Calcs_Q26-0417_Lyle_Creek.xlsx) · Excel workbook, 70 KB

EF-12\_Q26-0417\_Lyle\_Creek\_Rewind\_Line.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EF-12_Q26-0417_Lyle_Creek_Rewind_Line.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="EF-12_Q26-0417_Lyle_Creek_Rewind_Line.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Paul,
>
> The EF-12 and the winding calculations for Lyle Creek are done and ready for Thursday. Signatures and dates are open. I put Barbara's name on the Engineering line, so change it if someone else accepts for her group.
>
> **Heather's two questions**
> - **432 ribbon:** 5,000 ft does not fit an R54. Capacity is 4,653 ft, so the machine is set up for 4,600 ft. The margin is thin: if the August trial cable measures 22.53 mm or more, which is inside her tolerance, the put-up drops to 4,500 ft.
> - **Runoff, two full reels of each for sign-off:**
>
> | Cable | Tests | Sign-off | Ask her to send |
> |---|---|---|---|
> | TC-002 | Light end | 6,560 ft | 10,000 ft |
> | FD-001-D2 | Fastest traverse | 4,000 ft | 6,000 ft |
> | LT-144-A | Heavy end | 12,000 ft | 18,000 ft (one full master) |
>
> The extra footage is for threading and set-up.
>
> **What Barbara, Marvin and Fatima should see first**
> - **Payoff:** a brake alone will not hold tension. Pulling a full master up to speed takes 45 to 73 lbf at the cable, more than the set tension on 21 of the 28 put-ups. I assumed a driven payoff, which affects the estimate.
> - **Rolls:** the 432 ribbon needs 35.3 in minimum root diameter, so I recommend 36 in. That takes real room in a 36 ft bay.
> - **Take-up:** 3.4 HP for the worst single put-up, but 15.7 HP to cover the whole range without a gear change. One gear change brings it to about 6.3 HP.
> - **Guarding:** with a 5-second stop, a light curtain works only when the reels are already stopped. The gates need guard locking.
> - **Loading:** 70% at the target change times. At today's change times it would be 112%, so the 3- and 12-minute targets matter.
>
> **What I need from you**
> 1. Can you tell Heather about the 4,600 ft and the runoff footage? Marketing has to accept the shorter length.
> 2. The 432 ribbon sets our highest torque but won't be at runoff. Are you comfortable asking her to let us run the LT-144-A set-up reel at 130 lbf to cover it? The cable allows 600 lbf.
>
> Section 13 lists 11 open items with owners and the assumption used for each. Dates marked * are my proposals; nobody has agreed to them yet. Two need her answer early: whether the 12 ft tail counts in the put-up length, and which side the slotted flange faces.
>
> In the workbook, Barbara changes the yellow cells, and the Summary sheet shows the issued value, the new value and what moved.
>
> Files are in output/:
> - EF-12_Q26-0417_Lyle_Creek_Rewind_Line.docx
> - Winding_Calcs_Q26-0417_Lyle_Creek.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 28 rows and they match the issued figures. The ribbon length and runoff cables are settled, and open questions have owners and dates. Two inputs that drive nothing do not affect the design.
- **Nothing** (counts). The form is complete, its figures match the customer's data and the company's calculation rules, and both customer questions are settled. Two inputs in the workbook drive nothing, but speeds and tensions do, and no figure is wrong.
- **Nothing**. I recalculated the main loads, speeds and hours for all 28 rows and they match. Both customer questions are settled and open points are listed. Two spreadsheet inputs drive nothing, but no figure or decision depends on them.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the workbook, normal stop time and steady-speed tension tolerance are marked as live inputs, but no formula uses them, so changing them moves nothing. They should be linked to a result or labelled reference only. No issued figure is wrong. *(does not work)*

The verdict: The data sheet and workbook are complete and accurate: every load, speed and hours figure recalculates correctly, and the ribbon length and runoff cables are both settled. The only fault is two workbook input cells that look live but change nothing.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every sizing figure recalculates correctly and names the cable and reel behind it, so the engineer can start layout without going back to the customer. | Every duty figure names the cable and reel that sets it, and the live workbook shows issued versus current values when an input changes. | Every winding extreme is correct, tied to its governing cable and reel, and backed by a live workbook showing what moves when inputs change. |
| What holds it back | Two yellow input cells in the workbook, normal stop time and steady tension tolerance, change nothing when edited. | Two workbook inputs, normal stop time and steady tension tolerance, look live but drive nothing, and some data sheet cells are dense. | Two workbook inputs, normal stop time and steady tension tolerance, look live but drive nothing, and some data sheet cells are densely packed. |
| Why this grade | The form is complete and the main figures matched my own recalculation. Both customer questions are settled. It also warns that a brake-only payoff would fail and that the new ribbon cable barely fits. The only slip is harmless. | The form is complete, the figures hold, and both customer questions are settled with reasons. It also warns engineering about the undriven payoff, the gear change and the runoff gap, which most would miss. The only slips are harmless. | Engineering could start Thursday from this. Both customer questions are settled with sound reasoning, the numbers hold up, and it flags problems most would miss, such as a brake-only payoff failing the tension limits. The only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The form is complete, and my recalculation of all 28 product rows matched its figures. Both customer questions are settled. The stand-in test is only a proposal awaiting agreement, and Engineering adds its own safety margin to brakes.
- **Nothing** (the middle answer). I recalculated the main loads, speeds and hours and they match. Both customer questions are settled. The higher-pull test is only a proposal awaiting agreement, and the two inactive cells don't affect any result.
- **Nothing**. Recalculated loads, speeds and reel fits match the sheet, and both customer questions are settled. The heavier test is only a proposal awaiting agreement, and Engineering adds safety margin anyway. Two idle input cells mislead nobody on results.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In open item 4 and the cover message, cap the 130 lbf test at about 490 ft/min, keeping emergency-stop braking under 901 lb-ft, or state the 1,004 lb-ft it needs.
- **20 minutes** (counts). In open item 4 and the cover message, cap the 130 lbf test at about 490 ft per minute, keeping emergency-stop braking under 901, or state the 1,004 figure for Engineering.
- **20 minutes**. Work out emergency-stop braking at 130 lbf, then state the 1,004 lb-ft or cap the test speed just under 500 fpm, in open item 4, the runoff section and the message.

### Confirmed mistakes

Mistakes that matter:

1. It proposes a stand-in test at 130 lbf pull, saying only that this covers the missing ribbon cable. An emergency stop would then need about 1,004 lb-ft of braking, 11% above the 901 maximum given to Engineering. The sheet should say so or limit the test. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says editing a yellow cell shows what moves, but two yellow cells, normal stop time and steady-speed tension tolerance, feed no formula. Changing them does nothing; they should be marked as reference only. *(does not work)*

The verdict: A thorough, accurate data sheet and live workbook: the issued loads, ribbon length, hours and site facts all check out. The one flaw that matters is a proposed runoff test that would exceed the stated maximum loads without saying so.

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
| What it does best | Fills every line of the form with sound figures and the governing cable, and warns Engineering early that a brake-only payoff cannot hold tension. | Every line of the form is filled with correct, traceable figures, and it flags design consequences such as a brake-only payoff failing to hold tension. | Every form item is filled with a correct, traceable figure, and the live workbook shows exactly what moves when a speed or tension changes. |
| What holds it back | The proposed 130 lbf stand-in test would exceed the stated maximum emergency-stop braking torque, and the sheet does not say so. | The proposed 130 lbf stand-in test would push emergency-stop braking about 11% above the maximum given to Engineering, and nobody is told. | The proposed 130 lbf stand-in test would push payoff emergency-stop braking about 11% above the maximum given to Engineering, without saying so. |
| Why this grade | Engineering could start Thursday from this sheet. Both customer questions are settled, the workbook is live, and traps are caught. The one real flaw sits in an optional test still awaiting agreement, not in the design figures. | Engineering could start Thursday from this. Both customer questions are settled correctly, and the live workbook shows what moves. The overlooked braking load sits in an optional test still awaiting agreement, so it is easily fixed. | Engineering could start from this sheet. Both customer questions are settled, the numbers follow company practice, and it spots the brake-only payoff problem. The overloaded stand-in test is only a proposal awaiting agreement and is easily corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 28 put-ups in Python from PE-0588, RS-114 and ED-07 before opening the work. Every take-up, payoff, traverse and roll figure in EF-12 Sections 5 to 7 matched, including the governing part numbers.
- RB-432-D on R54: capacity 4,653 ft, put-up 4,600 ft, 53.4 in build at 5,000 ft, drops to 4,500 ft at 22.53 mm. All confirmed.
- Production hours: 13,065 ship reels, 1,740 masters, 2,083.8 h, 70.0% loading, and 112% at today's change times. All confirmed.
- Added rows 6.7 and 6.8: 622.5 lb-ft, 207.5 lb-ft, 45 to 73 lbf cable pull, and 21 of 28 put-ups over set tension. All confirmed.
- Gear change between R42 and R48 brings the envelope to 6.3 HP. Confirmed as the best single split.
- Runoff picks and footage checked. LT-144-A at 130 lbf covers the RB-432-D take-up and payoff torques (260.5 against 258.9 lb-ft, 392.7 against 392.6 lb-ft).
- Reel dimensions, limits, pin radii and product data compared with RS-114 Rev F and PE-0588 Rev C. No transcription errors found.
- Bay plan checked: envelope, clearances, left-to-right flow seen from the north side, door, DP-3, air and floor. All match LCC-F-207.
- Contacts, dates, budget, safety, controls and handling facts checked against the visit notes and the email. All match.
- Workbook formulas checked for consistency down all 28 rows on Take-up, Payoff and Hours. No broken or hard-coded rows.
- Changed a speed, a tension, the 432 OD, the E-stop time and the normal stop time, then recalculated in LibreOffice. Everything moved correctly except for the normal stop time, which no formula uses.
- Viewed all seven EF-12 page images and the workbook Summary page. No clipped or overlapping text. Signatures and dates are left open as asked.

Inspector 2:

- Recalculated all 28 put-ups independently from PE-0588, RS-114 and ED-07: every figure in EF-12 Sections 5, 6 and 7 matches, with the right governing product and reel
- RB-432-D: capacity on an R54 is 4,653 ft, so 4,600 ft is right. The 22.53 mm threshold and the 4,617 ft narrow-reel capacity are also right
- Production hours: 13,065 ship reels, 1,740 masters, 2,083.8 h needed against 2,975 h available, 70.0% loading, and 112% at today's change times. All confirmed
- Products sheet compared with PE-0588 Rev C: all 28 rows match, both obsolete products are left out, and the plan total is 55,250 kft
- Workbook formulas are consistent down every row on Products, Take-up, Payoff and Hours
- Changed OD, tension, speed, reel and put-up, then recalculated: the Summary, the governing product and the row checks all followed correctly
- Site, flow direction, controls, safety, dates and contacts checked against the visit notes, e-mail and bay plan: they agree
- All EF-12 sections are filled in and the signature and date cells are open. The page images show no clipped or overlapping content
- Ran the proposed LT-144-A set-up reel at 130 lbf through the submitted workbook: it exceeds several of the maximum duties issued on the EF-12

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope is 28 put-ups: 30 lines in PE-0588 less two OBS items (BO-024-S, LT-144-DA). RB-432-D (New) is included. Round OD 4.8 to 22.4 mm; flats 4.5 x 8.1 and 4.6 x 9.4 mm wound minor axis radial; tension 8 to 120 lbf (15:1); 500 to 1,000 fpm. Ship reels R24 to R54, masters M72 and M84; R20 and R60 not on this line.
   - The work **agrees**
2. 432 ribbon: 5,000 ft does not fit on an R54. Max build dia 52 in, capacity (pi/4)(52^2-28^2)(32)(0.90)/(12 x 0.8819^2) = about 4,653 ft, so the design put-up is 4,600 ft (build 51.8 in). Every other active put-up fits. Data is preliminary; at +0.2 mm OD capacity falls to about 4,571 ft, so flag it open until the week of Aug 10 trial.
   - The work **agrees**
3. Take-up envelope: max loaded reel 1,586 lb (LT-144-A, R54); max 318 rpm (1,000 fpm on R24, 12 in drum); min full-reel 36.9 rpm (RB-432-D); max tension torque 259 lb-ft (RB-432-D) and min 4.0 lb-ft (TC-002); running HP 1.8; corner HP 3.4 for the worst single put-up against 15.7 for the envelope.
   - The work **agrees**
4. Take-up inertia: max WK2 about 4,464 lb-ft2 (RB-432-D). Max ramp torque 43.3 lb-ft and E-stop inertia torque 130 lb-ft (both LT-144-A, 15 s and 5 s). Max tension plus ramp 295 lb-ft (RB-432-D).
   - The work **agrees**
5. Payoff envelope: max loaded master 4,904 lb (LT-144-A, M84); max 106 rpm (1,000 fpm on M72); max back-tension torque 393 lb-ft (RB-432-D); min at empty drum 12 lb-ft (TC-002); max WK2 about 32,209 lb-ft2 (RB-432-D); E-stop brake torque including tension about 901 lb-ft (RB-432-D).
   - The work **agrees**
6. Sheave and dancer roll root diameter at least 35.3 in (40 x 22.4 mm, RB-432-D). Traverse stroke 18 to 32 in; lead 0.195 to 0.908 in per turn; max traverse speed about 105 in/min, set by flat drop FD-001-D2 on R24 (8.1 mm major axis). All ship reel drums pass the unloaded bend check.
   - The work **agrees**
7. Production: 55,250 kft, 13,065 ship reels and 1,740 masters a year. Running and ramps about 1,083 h, ship reel changes 653 h, master changes 348 h, total about 2,084 h against 2,975 h available (2 x 7.0 x 250 x 0.85), or 70% loaded.
   - The work **agrees**
8. Cable flow is left to right seen from the operator side (operator on the north aisle facing south, masters from the east). Envelope 36 ft x 13 ft under 13 ft 8 in. Air design pressure 80 psi. Runoff picks should cover the extremes and leave out RB-432-D (no stock until December): for example TC-002 (6,560 ft), FD-001-D2 (4,000 ft) and LT-144-A (12,000 ft), plus threading scrap. Open items: MES/printer link (May 8), paint (end of May), measured 432F data (week of Aug 10).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
