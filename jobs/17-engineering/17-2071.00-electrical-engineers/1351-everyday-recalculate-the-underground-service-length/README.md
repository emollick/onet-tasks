# Recalculate the underground service length standard

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › everyday assignment for O\*NET task 1351

> **O\*NET task:** Perform detailed calculations to compute and establish manufacturing, construction, or installation standards or specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalculate maximum and minimum underground service cable lengths for an electric cooperative and issue the revised one-page construction standard with its supporting calculation. |
|:---|:---|
| Employer (invented) | Cahaba Valley Electric Cooperative, Birmingham, AL |
| To hand over | One-page Word construction standard and Excel calculation workbook |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **5 minutes**, so 99.2% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Kowalski <mkowalski@cahabavalleyec.com>  
> **To:** Pedro Patterson <ppatterson@cahabavalleyec.com>  
> **Date:** Friday, December 11, 2026 8:12 AM  
> **Subject:** FW: UG-14 is out of date
>
> Morning Pedro,
>
> Floyd's right, UG-14 is overdue. Can you run the numbers and turn out Rev 3? EG-07 was reissued last month, so work from that and not the 2009 basis.
>
> Two things back, please:
>
> 1. UG-14 Rev 3 in Word, dated 12/2026, ready for the crew book. Keep the Rev 2 look and keep it to one page. Max lengths for 25 through 100 kVA pads with all three stock cables, marked so you can see whether flicker or voltage drop sets each one. Add a second table with the minimum lengths for fault current. Fix any notes that don't hold anymore, and leave the approval blank for me.
> 2. The calculation in Excel, with live formulas so I can follow it before I sign.
>
> Attached are the current UG-14, EG-07, Heather's transformer receipts, the nameplate survey Joshua and Caleb did this summer, and the Coosa cable sheet.
>
> Wednesday's fine. Terry is reprinting the book Thursday.
>
> Thanks,  
> Maxine
>
> ---------- Forwarded message ----------  
> **From:** Floyd Watson <fwatson@cahabavalleyec.com>  
> **To:** Maxine Kowalski  
> **Date:** Thursday, December 10, 2026 3:47 PM  
> **Subject:** UG-14 is out of date
>
> Maxine,
>
> We start staking Sterling Ridge Phase 2 after New Year's, and half of it is on 75s and 100s. UG-14 quits at 50 kVA. It also doesn't count car chargers, and it seems like every other house has one now.
>
> The other thing is short runs. An inspector asked Joshua for the fault current at a house about 12 feet from the pad, and all we could tell him was "a lot." If there's a minimum, I'd like it right there on the page so the guys don't have to call.
>
> No big rush, just want it before we set stakes.
>
> Floyd

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coosa\_614-C\_URD\_triplex.pdf](inputs/Coosa_614-C_URD_triplex.pdf) · PDF, 4 KB
- [EG-07\_Service\_Design\_Criteria\_2026-11.pdf](inputs/EG-07_Service_Design_Criteria_2026-11.pdf) · PDF, 5 KB
- [UG-14\_Rev2\_Service\_Lateral\_Lengths.docx](inputs/UG-14_Rev2_Service_Lateral_Lengths.docx) · Word document, 67 KB
- [ac\_nameplate\_survey\_2026.csv](inputs/ac_nameplate_survey_2026.csv) · CSV table, 4 KB
- [xfmr\_receipts\_1ph\_2023-2026.xlsx](inputs/xfmr_receipts_1ph_2023-2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [UG-14\_Rev3\_Calculation.xlsx](output/UG-14_Rev3_Calculation.xlsx) · Excel workbook, 64 KB
- [UG-14\_Rev3\_Service\_Lateral\_Lengths.docx](output/UG-14_Rev3_Service_Lateral_Lengths.docx) · Word document, 65 KB

UG-14\_Rev3\_Service\_Lateral\_Lengths.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="UG-14_Rev3_Service_Lateral_Lengths.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> UG-14 Rev 3 and the calculation workbook are ready. Rev 3 is one page, dated 12/2026, with the approval left blank. I checked the layout in LibreOffice, not Word, so give it a quick look before it goes to Terry.
>
> **What changed**
> - **Maximum lengths are much shorter.** Of the 27 lengths in Rev 2, 22 drop and 5 stay at 400 ft. For example, a 5 ton unit on a 25 kVA pad with 4/0 goes from 260 ft to 85 ft. Anything already laid out from Rev 2 should be rechecked.
> - **What sets the length:** Voltage drop sets most of the lengths under 400 ft, largely because of the charger load. Flicker sets 25 kVA pads at 3-1/2 ton and up, 37.5 kVA at 5 ton, and 50 kVA at 5 ton with 350. They are marked VD and FL.
> - **Bigger pads add little length.** With 4/0 and a 5 ton unit, 50 kVA gives 225 ft, and 75 or 100 kVA gives 230 ft.
>
> **Minimum trench length for 10,000 A, feet**
>
> | Pad kVA | 1/0 | 4/0 | 350 |
> |---|---|---|---|
> | 25 | none | none | none |
> | 37.5 | none | 5 | 10 |
> | 50 | none | 15 | 30 |
> | 75 | 25 | 50 | 80 |
> | 100 | 35 | 75 | 110 |
>
> **For Floyd:** A house 12 ft from a 75 or 100 kVA pad is over 10,000 A with all three cables, at 11,200 to 17,800 A. A new 25 kVA pad gives 5,000 to 6,900 A. The "Fault at length" sheet gives the figure for any trench length.
>
> **Please check before you sign**
> 1. **Note 9 is my addition.** It sends short runs from reconditioned or older pads to Engineering. EG-07 uses new pads only, but our lowest-impedance rebuilt 50 kVA needs 10, 25 and 45 ft, against none, 15 and 30 ft in Table 2. Strike it if you don't want it.
> 2. **Note 8 is also mine.** If a run is too short, it tells crews to use a smaller cable where Table 1 allows, or call Engineering.
> 3. **50 kVA with 1/0 only just earns "none".** It comes to 9,962 A at zero trench. A future pad below the 1.77% lowest impedance we've received could change that.
> 4. **UG-15 and UG-16 haven't been brought onto the new EG-07 yet.** They will be in the same reprinted book, so their lengths may not agree with this page.
>
> Note 4 now has the new limits and the charger. I shortened notes 1, 2, 3 and 7 and the drawing to fit the page, without changing what they say.
>
> I left out pole units, shop rebuilds, and inverter and soft-start compressors, as EG-07 directs. That leaves 51 pads and 45 nameplates.
>
> Files are in output/:
> - UG-14_Rev3_Service_Lateral_Lengths.docx
> - UG-14_Rev3_Calculation.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every length in both tables from the source files and all matched. The sheet fits one page in the old style, its notes are updated, approval is blank, and the spreadsheet formulas are live and traceable.
- **Nothing** (counts). I recalculated every length in both tables from the source files, and all of them match. The page fits one sheet, keeps the old look, has updated notes and leaves approval blank. The spreadsheet formulas are live.
- **Nothing**. I recalculated every length in both tables from the source files and all matched. The sheet fits one page, keeps the old look, has corrected notes and a blank approval, and the spreadsheet formulas are live.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The one-page standard is ready for approval: every maximum and minimum length matches an independent recalculation from the new criteria, and the notes are properly updated. The live-formula workbook is easy to follow and also answers the 12-foot fault current question. No mistakes found.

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
| What it does best | All 45 maximum and 15 minimum lengths match an independent recalculation from EG-07, and the live workbook checks each published length against its limits. | Both tables follow the new criteria correctly, and the live workbook puts every published length back through the limits to prove it. | Every maximum and minimum length checks out against the new criteria, on a one-page standard that keeps the old look. |
| What holds it back | No cover note tells Maxine that many lengths fell sharply from Rev 2 or that reconditioned pads need separate handling; she must find this herself. | No cover message tells Maxine how sharply lengths fell from Rev 2 or that reconditioned pads need longer minimums; she must find both in the workbook. | No cover note tells Maxine how sharply lengths fell from Rev 2 or that reconditioned pads can need longer minimums; she must find both in the workbook. |
| Why this grade | Every length recalculates correctly from the new criteria, the right transformers and compressors were used, and the one-page sheet keeps the old look. The workbook is easy to follow and also answers the inspector's 12-foot question. | The one-page standard is correct, matches the old look and is ready for the crew book. The spreadsheet is traceable and self-checking, and it answers Floyd's 12-foot question. Most engineers would slip somewhere or check less. | An independent recalculation matched all 60 published lengths. The crew page is ready to print, the notes are properly updated, and the live workbook checks itself and answers the inspector's 12-foot question. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. Both tables match my recalculation from the new criteria, and the workbook is live and traceable. But one printed safety note, read literally, could let crews install a short run that exceeds the house breaker's fault rating.
  - Reword Note 8 so a crew switching to a smaller cable must also meet that cable's own minimum length in Table 2, not just the Table 1 maximum. (5 minutes)
- **5 minutes** (counts). Every published length matched an independent recalculation, and the sheet and workbook are what was asked for. But one printed note, followed literally, could let crews install a short run with more fault current than house breakers can handle.
  - Reword Note 8 so a smaller cable may be used only if the run also meets that cable's own minimum length in Table 2, then check the sheet still fits one page. (5 minutes)
- **5 minutes**. The lengths, calculation and one-page layout are sound and follow the new criteria. But one printed safety note, read literally, lets crews pick a smaller cable that still leaves too much fault current at the house.
  - Reword Note 8 so a crew on a too-short run uses a smaller cable only if it meets both the maximum and minimum length tables, otherwise calls Engineering. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Note 8 tells crews on a too-short run to use a smaller cable if Table 1 (maximum lengths) allows it. The smaller cable must also meet its own Table 2 minimum; 12 ft of 1/0 on a 75 kVA pad still exceeds 10,000 A. *(reasoning or advice)*

The verdict: Both length tables are correct, follow the new design guide and trace through a live, checkable workbook, on one page in the old style. One crew note needs fixing: its advice for short runs could still leave fault current above the breaker rating.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All 60 published lengths follow the new criteria and match an independent recalculation, with live formulas the approver can trace. | All 60 published lengths match an independent recalculation from EG-07, backed by a fully live, traceable workbook and a clean one-page standard. | All 60 published lengths and the flicker or voltage-drop marks are right under the new criteria, and the live workbook lets the approver trace each one. |
| What holds it back | Note 8 tells crews to use a smaller cable on short runs without saying it must also meet its own Table 2 minimum. | Note 8 tells crews to use a smaller cable on short runs without saying that cable must also meet its own Table 2 minimum. | Note 8 tells crews to try a smaller cable on short runs without saying it must also meet its own Table 2 minimum. |
| Why this grade | Both length tables are right, the page keeps the old look on one sheet, and the workbook is easy to check. One added note is loosely worded, but it was flagged for review and takes one line to fix. | Every length is right, the awkward source data was filtered correctly, and the page matches the old look. One added note needs a few more words, but it was flagged for the manager's review before signing. | Recalculating from the source files gave the same numbers in both tables. The page keeps the old look and fits one sheet. One added note needs a few more words, and the message flags that note for review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 45 Table 1 maximum lengths from EG-07, the receipts, the survey and the Coosa sheet in separate code: every length and every VD/FL marking matches.
- Recalculated all 15 Table 2 minimum lengths for both L-L and L-N faults: all match.
- Compared the 63 receipts and 51 nameplates in the workbook with the inputs: no differences. The exclusions (pole, reconditioned, INV, SS) follow EG-07, leaving 51 pads and 45 nameplates.
- Checked the Coosa R, X and duct ampacity values and the 75 C correction (1.1976): correct. Design currents of 83 to 114 A are within duct ampacity.
- Changed the 400 ft cap, the charger adders, one transformer impedance and the trench length, then recalculated: the workbook formulas are live and respond.
- Checked the message figures (22 drop and 5 stay, 12 ft fault currents, reconditioned 50 kVA at 10/25/45 ft, 9,962 A): all agree with the workbook.
- Compared the Word page with Rev 2: one page, dated 12/2026, approval blank, look kept, drawing label updated, Rev 2 notes kept in meaning, note 4 updated.
- Worked Note 8 through for Floyd's 12 ft house: the smaller-cable instruction can still leave the fault over 10,000 A.

Inspector 2:

- Recomputed all 45 Table 1 maximum lengths from EG-07, the receipts, the survey and the Coosa data: every length and every VD/FL/400 ft marking matches
- Recomputed all 15 Table 2 minimum lengths with a separate numerical solver for L-L and L-N faults: all match
- Filtered the transformers: 51 new padmounts (13/8/15/9/6 by size), with pole and reconditioned units left out; averages and lowest-impedance units match
- Filtered the nameplates: 45 across-the-line units; highest LRA is 82, 121 and 151 A; inverter and soft-start units left out correctly
- Compared the receipts in the workbook with the source file: 63 of 63 rows identical; the survey columns used in the calculation match too
- Recalculated the workbook: no changed values and no errors; formulas run consistently down the Max length and Min length sheets
- Checked design demand current (up to 114 A) against duct ampacity (165 A and up): passes in all cases
- Checked the figures in the message (22 drop and 5 stay, 12 ft fault currents, 9,962 A, rebuilt 50 kVA at 10/25/45 ft): all correct
- Compared the Word document with Rev 2: one page, same look, dated 12/2026, approval blank, earlier revision history kept, notes 3 and 4 updated, item numbers unchanged
- Viewed the Word page, the drawing, and the Results, Max length and Fault at length pages of the workbook: readable, with nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Inputs from the new (NEW) padmount receipts, average %Z / %R / %X: 25 kVA (13 units) 2.035/1.079/1.726; 37.5 (8) 1.904/0.977/1.634; 50 (15) 1.937/0.946/1.690; 75 (9) 2.028/0.892/1.821; 100 (6) 2.068/0.844/1.888. Pole-type and RECON units are left out; %R = load loss W / (10 x kVA).
   - The work **agrees**
2. Design LRA (highest across-the-line unit in the survey): 82 A for 3 ton and smaller, 121 A for 3-1/2 and 4 ton, 151 A for 5 ton. Design demand currents at 0.95 pf, 240 V: 83.3, 98.7 and 114.0 A, all under the duct ampacities of 165, 245 and 325 A.
   - The work **agrees**
3. Maximum trench length, 3 ton and smaller, ft, order 1/0, 4/0, 350 (V = voltage drop governs, cap = 400 ft limit): 25 kVA 145V, 295V, 400cap; 37.5 kVA 155V, 315V, 400cap; 50 kVA 155V, 315V, 400cap; 75 kVA 155V, 320V, 400cap; 100 kVA 160V, 325V, 400cap.
   - The work **agrees**
4. Maximum trench length, 3-1/2 and 4 ton, ft, same order (F = flicker governs): 25 kVA 95F, 180F, 260F; 37.5 kVA 130V, 265V, 400cap; 50 kVA 130V, 265V, 400cap; 75 kVA 130V, 265V, 400cap; 100 kVA 130V, 270V, 400cap.
   - The work **agrees**
5. Maximum trench length, 5 ton, ft, same order: 25 kVA 40F, 85F, 125F; 37.5 kVA 100F, 190F, 275F; 50 kVA 110V, 225V, 335F; 75 kVA 110V, 230V, 370V; 100 kVA 110V, 230V, 375V. Cable R taken to 75 C (x 1.1976), 15 ft of tails deducted, rounded down to 5 ft.
   - The work **agrees**
6. Minimum trench length for 10,000 A at the meter base, ft, order 1/0, 4/0, 350: 25 kVA none, none, none; 37.5 kVA none, 5, 10; 50 kVA none, 15, 30; 75 kVA 25, 50, 80; 100 kVA 35, 75, 110. Uses the lowest-Z unit and cable at 25 C, 15 ft of tails deducted, rounded up to 5 ft.
   - The work **agrees**
7. Governing fault type: line-to-neutral sets the minimum for 37.5 and 50 kVA, line-to-line sets it for 75 and 100 kVA. Bolted fault at the transformer terminals for the lowest-Z 50 kVA unit (1.77%) is about 11,770 A line-to-line and 18,300 A line-to-neutral.
   - The work **agrees**
8. Notes to change from Rev 2: flicker basis 5% becomes 4.0%, voltage drop is 4.2% with a 7.0 kW vehicle charger included, and the minimum length table and its 10 kAIC basis are added. The revision block gets Rev 3, 12/2026, with approval blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
