# Check the rewinder drive cartridge drawings

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Drafters](../README.md) › everyday assignment for O\*NET task 1449

> **O\*NET task:** Review and analyze specifications, sketches, drawings, ideas, and related data to assess factors affecting component designs and the procedures and instructions to be followed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check four junior-drafted machine drawings against the design data, mark every entry on the prints, and log each correction on the mill's check sheet. |
|:---|:---|
| Employer (invented) | Cardwell-Hale Paper Company, Tulsa Tissue Mill, Tulsa, OK |
| To hand over | Marked-up check print (PDF, four sheets) and completed drawing check sheet (Excel) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **18 minutes**, so 97.5% of a person's time is saved (three judges: 18 minutes, 18 minutes, 18 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Scott <carmen.scott@cardwellhale.com>  
> **To:** Mary Moore <mary.moore@cardwellhale.com>  
> **Cc:** Bradley Rivera; Richard Garrett  
> **Date:** Tuesday, June 9, 2026, 7:12 AM  
> **Subject:** RW3-2210 thru 2213: check needed by noon Thursday
>
> Mary,
>
> Bradley has finished the four drawings for the RW-3 draw roll drive cartridge. Please do the full first check. The print set is attached at Rev A.
>
> Check against Richard's data sheet, DDS-26-041 Rev 1, and his layout SK-1. Kimberly's field check of the side frame is SK-2. Julie pulled the purchased part sizes and fit limits for this job. Bradley started these drawings from Rev 0 of the data sheet, so go through the Rev 1 changes item by item.
>
> Follow DS-102 to the letter. Specifically:
>
> - Every dimension, symbol, note, parts list line and title block entry on all four sheets gets marked, yellow or red. I don't want to see anything left white.
> - Every red mark carries the correct value. "Check this" is not a comment.
> - Work out the bearing float, the cover gap, the retaining ring and the cover screw engagement on the Calcs tab, with tolerances. Don't take them off the assembly view.
> - Give each drawing its own disposition code.
>
> Don't change the drawings. Bradley makes the corrections from your marks, and he should be able to do it without coming back to ask you anything.
>
> Send me two files:
>
> 1. The marked check print, all four sheets in one PDF.
> 2. The completed check sheet, DS-102-F1, all tabs, in Excel. The blank is attached with the job information filled in.
>
> Albert wants to saw shaft and housing stock on Monday the 15th, and the outage starts July 13. I need time to recheck Bradley's corrections before then, so noon Thursday is firm.
>
> Carmen
>
> Carmen Scott  
> Drafting Supervisor, Mill Engineering  
> Cardwell-Hale Paper Company, Tulsa Tissue Mill

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DDS-26-041\_Rev1\_draw-roll-cartridge.docx](inputs/DDS-26-041_Rev1_draw-roll-cartridge.docx) · Word document, 41 KB
- [DS-102-F1\_check-sheet\_RW3-2210-set.xlsx](inputs/DS-102-F1_check-sheet_RW3-2210-set.xlsx) · Excel workbook, 10 KB
- [DS-102\_Rev7\_drawing-practice-and-checking.pdf](inputs/DS-102_Rev7_drawing-practice-and-checking.pdf) · PDF, 44 KB
- [RW3-2210\_component-and-fit-data.xlsx](inputs/RW3-2210_component-and-fit-data.xlsx) · Excel workbook, 8 KB
- [RW3-2210\_thru\_2213\_RevA\_for-check.pdf](inputs/RW3-2210_thru_2213_RevA_for-check.pdf) · PDF, 91 KB
- [SK-1\_SK-2\_layout-and-field-check.pdf](inputs/SK-1_SK-2_layout-and-field-check.pdf) · PDF, 1,000 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DS-102-F1\_check-sheet\_RW3-2210-set.xlsx](output/DS-102-F1_check-sheet_RW3-2210-set.xlsx) · Excel workbook, 23 KB
- [RW3-2210\_thru\_2213\_RevA\_check-print.pdf](output/RW3-2210_thru_2213_RevA_check-print.pdf) · PDF, 620 KB

RW3-2210\_thru\_2213\_RevA\_check-print.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="RW3-2210_thru_2213_RevA_check-print.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RW3-2210_thru_2213_RevA_check-print.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Carmen,
>
> The first check is done. All four drawings are code C, so none can go to the shop until Bradley corrects them and you recheck. The marked print and completed check sheet are ready to send.
>
> | Drawing | Cat. 1 | Cat. 2 | Cat. 3 | Code |
> |---|---|---|---|---|
> | RW3-2210 assembly | 2 | 5 | 2 | C |
> | RW3-2211 shaft | 8 | 1 | 1 | C |
> | RW3-2212 housing | 1 | 2 | 1 | C |
> | RW3-2213 covers | 5 | 0 | 1 | C |
>
> **Stock for Monday**
> - **Shaft:** Albert should not saw from the material block on the print. It still says 1045 cold drawn. Rev 1 calls for AISI 4140 HT, 28–32 HRC. The 415 overall and ⌀62 maximum diameter are correct.
> - **Housing:** My marks do not change the material, ⌀210 or 153 length.
>
> **Rev 1 changes not picked up**
> - The assembly still shows 207 to the pulley centerline (should be 217).
> - The pulley-end seal land is still 22 (should be 32).
> - The pulley-end cover is still bored for the 62 seal (should be 65).
> - The shaft material is still 1045.
>
> **The four calculations (worst case, in mm)**
>
> | Check | As drawn | Corrected | Required |
> |---|---|---|---|
> | Bearing float, inboard | 3.50 min | No change | 2.5 min |
> | Bearing float, outboard | –0.40 min; the cover clamps the bearing | 2.60 min with an 8.0 spigot | 2.5 min |
> | Cover gap | 0.23 to 0.65 | No change | 0.2 to 0.7 |
> | Retaining ring play | Ring cannot go in, short by 1.9 | 0.10 to 0.39 with the groove at 29.10 | Over 0, 0.5 max |
> | Screw engagement, coupling end | 9.25 min with M8 × 30 | 14.25 min with M8 × 35 | 12 min |
> | Screw engagement, pulley end | 16.2 min with M8 × 30 | No change | 12 min |
>
> **Questions for Richard (in blue on the print)**  
> Bradley can correct everything without waiting for these answers.
> 1. Is ±0.70 worst case acceptable on the pulley centerline? His data sheet asks for ±0.5, but the part tolerances add up to more. Holding three lengths to ±0.1 would bring it to ±0.40.
> 2. Is 2.33 outboard float acceptable if the bearing ever moves out against the retaining ring? It is 2.60 with the bearing on its shoulder. A 7.8 spigot would hold 2.5 in either position.
>
> **Before you file it**
> - I dated the check June 9 and entered the initials as MM. Correct the date if you want the day it was turned in.
> - The CHECKED blocks are blank, as DS-102 6.1 requires.
>
> Mary
>
> Files are in output/:
> - RW3-2210_thru_2213_RevA_check-print.pdf
> - DS-102-F1_check-sheet_RW3-2210-set.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 18 minutes | 2 | 0 |
| Without it | 15 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every correction carries the right value and source, and all four drawings rightly go back for recheck. The needless "stretch the view" remark shows itself at once on the drawing, and the four lenient grades change no outcome.
- **15 minutes** (counts). The check finds the serious errors and gives correct values with sound calculations. But one instruction would spoil a correct picture, and four required corrections are marked as optional, so the drafter could skip them.
  - Regrade comments 8, 9, 23 and 29 from optional to required corrections, and update the category counts stamped on the three affected drawings. (12 minutes)
  - In comment 11, remove the instruction to stretch the shaft view and say only the number changes, because the picture is already the right length. (3 minutes)
- **15 minutes**. The errors are caught with correct values, the calculations hold and every drawing is rightly sent back. But one instruction would spoil a correct picture, and four required fixes are marked as ones the drafter may refuse.
  - Regrade comments 8, 9, 23 and 29 as required corrections, not optional ones, and update the count stamps on three of the marked drawings to match. (12 minutes)
  - In comment 11, delete the instruction to stretch the shaft picture and say that only the printed number changes, because the picture is already the right length. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Comment 11 correctly changes the shaft's pulley-end seal length from 22 to 32, but also tells the drafter to stretch the view. The view is already drawn at 32, so only the number should change; stretching it would make the picture wrong. *(reasoning or advice)*
2. Comments 8, 9, 23 and 29 are graded as preferences the drafter may decline. They correct missing fit limits, a missing bolt pattern and unboxed hole-circle dimensions, which the drawing standards require. They should be category 2, and the category counts change too. *(reasoning or advice)*

The verdict: A thorough, accurate check: it finds every significant drawing error, gives correct replacement values and sound calculations, and rightly returns all four drawings. One comment wrongly tells the drafter to stretch a correct view, and four required corrections are graded as optional.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the errors that would scrap parts or stop assembly, and gives each one a correct replacement value, a source and a supporting calculation. | It catches the serious errors across all four sheets, and each red mark gives the correct value, its source and a supporting tolerance calculation. | It catches the errors that would scrap parts or stop assembly, and gives each one a correct value, a source and a matching numbered mark. |
| What holds it back | Four corrections required by the standard are graded as optional, and one note tells the drafter to stretch a view already drawn correctly. | Four corrections the drawing standard requires are graded as optional, and one comment wrongly tells the drafter to stretch a view already drawn correctly. | Four corrections the standard requires are graded as optional preferences, and one comment wrongly tells the drafter to stretch a view already drawn correctly. |
| Why this grade | Every sheet is fully marked, the serious errors carry correct values, and the tolerance calculations are thorough. The misgraded comments and one wrong redraw instruction are quick to fix and change no dimension or disposition code. | Both files are complete and usable, and the errors that would scrap parts or stop assembly are caught with correct values. The misgraded comments and one wrong redraw instruction are quick fixes and change no drawing's disposition. | It finds the dangerous errors, supplies correct values and works the clearances with tolerances. The misgraded comments and one stray redraw instruction need a quick fix, but every drawing still correctly goes back for recheck. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The check finds the serious errors, gives correct values and reaches the right verdict on every drawing. But one instruction would spoil a correct view, and five required fixes are marked as ones the drafter may refuse.
  - In comment 11, remove the instruction to stretch the shaft view; say the picture is already drawn at 32 and only the number changes. (3 minutes)
  - Regrade comments 8, 9, 19, 23 and 29 from optional to required (category 2), then correct the category counts stamped on all four drawings and in the message table. (15 minutes)
- **18 minutes** (counts). The check finds the serious errors, gives correct values, and reaches the right verdict on every drawing. But one instruction would spoil a correct view, and five required fixes are marked as ones the drafter may decline.
  - Regrade comments 8, 9, 19, 23 and 29 from optional preference to required correction, then update the category counts stamped on all four sheets and in the cover message. (15 minutes)
  - In comment 11, delete the instruction to stretch the shaft view; it is already drawn at 32 mm, so only the printed number changes. (3 minutes)
- **18 minutes**. The check catches the serious errors with correct values, sound calculations and the right reject codes. But five required fixes are marked as optional, and one instruction would spoil a correct view. Both are quick to fix.
  - Regrade comments 8, 9, 19, 23 and 29 from optional to required, then correct the category counts stamped on all four drawings and in the cover message. (15 minutes)
  - In comment 11, delete the instruction to stretch the shaft view; the picture is already the right length and only the printed number needs changing. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Comment 11 rightly changes a shaft length from 22 to 32 mm, but then tells the drafter to stretch the picture. The picture is already drawn at 32, so only the number needs changing; stretching it would make the view wrong. *(reasoning or advice)*
2. Comments 8, 9, 19, 23 and 29 are graded as preferences the drafter may decline. They fix omissions or conflicts under the company standard, data sheet or drawing code, so they should be category 2. The category counts are therefore wrong too. *(reasoning or advice)*

The verdict: A thorough, accurate check: it finds every expected drawing error, gives correct replacement values and sound calculations, and rightly returns all four drawings. Its faults are one needless redraw instruction and five required corrections labelled as optional.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the serious errors on all four drawings and gives an exact corrected value, source and worst-case calculation for each. | It catches the serious errors on all four sheets and gives the drafter a sourced, correct value for each, backed by worst-case tolerance calculations. | It finds the serious fit, length, material and unit errors on all four sheets and gives each one a correct, sourced value. |
| What holds it back | Five required fixes are graded as optional, and one comment tells the drafter to stretch a view that is already correct. | Five omissions or conflicts are graded as optional preferences, so the drafter could decline them, and one comment wrongly tells him to stretch a correct view. | Five standards or data-sheet omissions are graded as optional, so the drafter could decline them, and one comment wrongly says to stretch a correct view. |
| Why this grade | It catches the errors that would scrap parts or stop assembly, with correct values and full calculations. The misgraded comments and one wrong redraw instruction are quick to fix and change no drawing's return-for-correction result. | It finds the faults that would scrap parts or stop assembly, with correct replacement values and full calculations. The grading slips and one stray redraw instruction are quick to fix and change no drawing's disposition. | The check catches the costly errors, proves the clearances with worked tolerances, and gives usable corrections. The misgraded comments and one stray redraw instruction need a quick fix but leave all four dispositions unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out float, cover gap, ring play, screw engagement and interface stacks independently from DDS Rev 1 and the component data. All Calcs tab nominal, min and max values agree.
- Went through the DDS section 11 changes a, b and c item by item on all four sheets. All missed changes were caught (207, 22.0, ⌀62 H8, 1045).
- Compared every fit limit, thread, keyseat, GD&T frame, finish, parts list line and stores number on the Rev A prints with the inputs. Found no wrong entry marked yellow.
- Checked the zone, as-drawn value and corrected value of all 29 comments against the print. Zones and values are right.
- Measured the as-drawn views from the PDF vectors and page images. The 217, 33, 45, 27.1 groove, ⌀128 and 11 spigot statements hold. The comment 11 statement on the shaft view does not.
- Zoomed in on the assembly seals. The coupling-end lip points outward and the pulley-end lip points inboard, so comment 7 is right.
- Checked comment counts, disposition codes, print stamps and the message table. They agree with each other, and code C is right on all four.
- Tested the categories against DS-102 5.4. Comments 8, 9, 23 and 29 are graded too low.
- Looked at all four marked sheets for unmarked entries and unreadable marks. Found none of consequence.

Inspector 2:

- Checked all four Rev A sheets against DDS-26-041 Rev 1, SK-1, SK-2 and the component data before opening the work. Every wrong value I found is red-marked with the correct value.
- Recalculated all 26 Calcs rows (float, cover gap, ring play, screw engagement, shaft chain, clearances). The formulas and nominal/min/max figures are right.
- Checked alternatives Q1 (three lengths at ±0.1 gives ±0.40) and Q2 (7.8 spigot gives 2.53 min). Both are right.
- Checked corrected values, stores numbers and fit limits against the component data. All agree.
- Counted comments by category against the Disposition tab, the print stamps and the message. They agree, and code C is right on all four sheets.
- Viewed all four marked sheets. Dimensions, notes, parts list lines and title block entries are marked, and the numbered marks match the check sheet lines.
- Measured the views against the redraw instructions. Groove at 27.1, spigot at 11, seal bore at 62, bolt circle at 128 and Section A-A at 33 are as the check sheet says. The shaft pulley-end seal land is not: it is already drawn at 32.
- Compared the assigned categories with the DS-102 5.4 definitions. They are inconsistent for rule-based omissions.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rev 1 changes missed. Assembly RW3-2210: mounting face to pulley centerline 207 must be 217 ± 0.5. Shaft RW3-2211: pulley-end seal land 22.0 must be 32.0 (steps as drawn add to 405, overall is 415) and material AISI 1045 CD must be AISI 4140 HT, 28–32 HRC. Cover RW3-2213-2: seal bore ⌀62 H8 (62.046/62.000) must be ⌀65 H8 (65.046/65.000). Source DDS-26-041 sections 3, 4, 8, 10, 11.
   - The work **agrees**
2. Other shaft errors: pulley-end bearing seat limits 50.018/50.002 are k6, k5 is 50.013/50.002; thread M50 × 2 must be M50 × 1.5 for the stocked lock nut; ⌀38 keyseat depth dimension 37.0 must be 33.0 +0/–0.2 (38 – 5.0); bearing shoulder fillet R2.5 must be R1.5 max; pulley-end seal land finish Ra 1.6 must be 0.2–0.4.
   - The work **agrees**
3. Retaining ring groove: the outboard wall at 27.10 +0.10/0 from the shoulder leaves no room for the ring. Widest bearing 27.00 + thickest ring 2.00 = 29.00 minimum, so change to 29.10 +0.10/0. Axial play is then 0.10 to 0.39, under the 0.5 limit, and the land outboard of the groove is about 5.8, over the 4.5 minimum.
   - The work **agrees**
4. Pulley-end bearing float: the cover spigot drawn 11.0 gives outboard clearance (153.0 – 35.00) – 80.00 – 27 – 11.0 = 0 nominal (–0.40 to +0.52), so the bearing is trapped. Spigot must be 8.0 ± 0.1, recess 10.0, overall 21.5. Clearance is then 3.0 nominal, 2.6 to 3.52, against 2.5 minimum. Inboard clearance is 4.0 nominal, 3.5 to 4.5. The assembly view also shows the spigot touching the bearing and needs the gap.
   - The work **agrees**
5. Coupling-end cover gap is correct as drawn: 8.5 – (35.00 – 27) = 0.5 nominal, 0.23 to 0.65, inside the required 0.2 to 0.7.
   - The work **agrees**
6. Cover screws: M8 × 30 through the 20 mm coupling-end cover with the standoff gap engages about 9.5, under the 12 required (1.5 × 8). Use 6 of M8 × 35, stores no. 31-08035 (about 14.5 engaged, 18 full thread available). The pulley-end cover keeps 6 of M8 × 30 (16.5 engaged). The parts list needs a new item, and item 11 drops from 12 to 6.
   - The work **agrees**
7. Remaining errors. Housing RW3-2212: tapped holes on ⌀128 must be on ⌀130 to match the covers; pilot length 45 is not dimensioned; datum C is used in the control frames but not identified (it is the coupling-end bore). Parts list: housing and cover drawing numbers are swapped (housing is RW3-2212, covers are RW3-2213-1 and -2); item 8, retaining ring DIN 471 50 × 2, stores no. 14-40050, qty 1, is ballooned but not listed. Covers RW3-2213 are on the inch title block CH-C-IN and must be on CH-C-MM.
   - The work **agrees**
8. Disposition is C, correct and return for recheck, for all four drawings. Each sheet carries at least one category 1 comment (DS-102 section 6).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
