# Check control leveling against survey accuracy standards

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 22112 of [Surveying and Mapping Technicians](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/README.md)

> **O\*NET task:** Compare survey computations with applicable standards to determine adequacy of data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-3031.00-surveying-and-mapping-technicians/22112-everyday-check-control-leveling-against-survey/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Compare a surveyor's leveling data for a Manhattan excavation with the specified accuracy limits, and state what is accepted, what must be redone, and which points are usable. |
|:---|:---|
| Employer (invented) | Corlears Geotechnical & Survey Engineering, D.P.C., New York, NY |
| To hand over | Excel comparison workbook and a two-page Word letter |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Castillo, Senior Project Manager, Ashgrove Turnbull Construction, LLC  
> **To:** Bobby Young, Survey Technician, Corlears Geotechnical & Survey Engineering, D.P.C. <byoung@corlearsgeo.com>  
> **Cc:** Jacqueline Alexander, L.S. <jalexander@corlearsgeo.com>  
> **Date:** Tuesday, 21 April 2026  
> **Subject:** Ludlow Yard Residences: Submittal 014, comparison of control leveling with Section 31 09 13
>
> Dear Mr. Young:
>
> Kessel Marrow Land Surveying has delivered the control leveling for Ludlow Yard as Submittal 014. The specification requires your firm, as Instrumentation Firm, to compare it with Article 3.4 before baseline readings begin. I would be grateful if you would carry out that comparison.
>
> Please send me two documents by noon on Friday, 24 April:
>
> 1. An Excel workbook (.xlsx) containing the comparison required by Article 1.5.B. It should cover the equipment and collimation records, every running, every section, the loops, the standard deviation of each network and the tie between the City bench marks. Please check Kessel Marrow's section and loop figures against their setup file as you go. Include a list of the runnings to be leveled again, with the reason for each, in a form I can forward to Deborah Baker.
>
> 2. A letter (.docx) of no more than two pages, addressed to me and prepared for Ms. Alexander's signature. It should state whether the data are adequate for each network, which sections are accepted, what must be leveled again, and which reference points we may use now.
>
> We intend to start baseline readings on Monday, 27 April, at every reference point that can be released. I will also give your letter to Gabriel Stone, P.E., the Owner's engineer, who has not seen the submittal.
>
> The specification excerpt and the complete submittal are attached.
>
> Yours sincerely,
>
> Helen Castillo  
> Senior Project Manager  
> Ashgrove Turnbull Construction, LLC  
> Field Office, Ludlow Yard Residences, New York, NY 10002
>
> **Attachments:**
> - Spec_31_09_13_excerpt.pdf
> - KM-014_transmittal_and_QC_records.pdf
> - KM-014_level_setups.csv
> - KM-014_level_computations.xlsx
> - KM-014_level_line_diagram.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KM-014\_level\_computations.xlsx](inputs/KM-014_level_computations.xlsx) · Excel workbook, 13 KB
- [KM-014\_level\_line\_diagram.pdf](inputs/KM-014_level_line_diagram.pdf) · PDF, 28 KB
- [KM-014\_level\_setups.csv](inputs/KM-014_level_setups.csv) · CSV table, 11 KB
- [KM-014\_transmittal\_and\_QC\_records.pdf](inputs/KM-014_transmittal_and_QC_records.pdf) · PDF, 6 KB
- [Spec\_31\_09\_13\_excerpt.pdf](inputs/Spec_31_09_13_excerpt.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LY\_Submittal\_014\_comparison.xlsx](output/LY_Submittal_014_comparison.xlsx) · Excel workbook, 79 KB
- [LY\_Submittal\_014\_letter.docx](output/LY_Submittal_014_letter.docx) · Word document, 39 KB

LY\_Submittal\_014\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LY_Submittal_014_letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LY_Submittal_014_letter.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Dear Ms. Castillo:
>
> I have completed the comparison workbook and the two-page letter for Ms. Alexander's signature. She has not yet reviewed either, so please treat the results as draft and release no reference point until she signs.
>
> **The control leveling is not yet adequate, and five runnings must be leveled again.** Baseline readings can start on Monday, 27 April, from RP-1, RP-5 and RP-6 only.
>
> | Network | Sections accepted | Not accepted | Standard deviation (mm for 1 km) |
> |---|---|---|---|
> | Primary | 6 of 9 | P-2, P-5, P-9 | 1.46, limit 1.0: exceeded |
> | Secondary | 5 of 6 | S-3 | 0.95, limit 1.3: met |
>
> - **To be leveled again:** P-9-F, S-3-F, P-2-B, P-5-F and P-5-B. The reasons are on the "Re-leveling list" sheet, which is one page of plain text you can forward to Ms. Baker.
> - **RP-2 and RP-4:** their own sections are accepted, but every route from them to a City bench mark crosses P-2, P-5 or P-9. They cannot be used yet.
> - **RP-3:** it has the same problem, and its own section, S-3, is not accepted either.
> - **Quickest way to release the other three:** have P-9-F and S-3-F leveled first. If both pass, RP-2, RP-3 and RP-4 are all connected. Kessel Marrow needs two days' notice, so I suggest you alert them now.
> - **P-5 may need to do better than its own limit:** it must close within about 1.7 mm, not just 2.76 mm, to bring the primary network within its standard deviation limit.
> - **Kessel Marrow's figures:** their section, loop and tie figures all agree with the setup file. The tie between the City bench marks passes.
>
> Two points for Kessel Marrow's Rev. 1:
> - Our copy of their transmittal letter has no signature or seal, which Article 1.5.A requires. If you hold a sealed original, please tell us so the letter can be corrected.
> - Their equipment record does not say whether the rods are a matched pair with circular levels and struts. I marked this "confirm" and did not reject any running for it.
>
> I dated the letter 24 April, the day it is due. If Ms. Alexander signs earlier, please change the date and check the statement that RP-2, RP-3 and RP-4 will not be ready on Monday. The letter carries only our firm's name at the top, so it should go onto our letterhead.
>
> Files are in output/:
> - LY_Submittal_014_comparison.xlsx
> - LY_Submittal_014_letter.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the results from the raw field readings and they match. The repeat list and the points released follow the specification. The overstated note about formulas changes no result or decision in this submittal.
- **Nothing** (counts). The measurements I rechecked match, the right five levelings are rejected, and the right three points are released. The note about formulas is slightly overstated, but every result shown is correct and no decision changes.
- **Nothing**. The measurements, limits and decisions I recomputed match the survey data and specification. The letter and repeat list are clear and ready to send. A few typed-in summary results are correct and change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's summary says every result is calculated by formula, but the equipment, loop and network adequacy results there are typed in. They are correct now but would not update if the revised leveling data were entered; the note should say so. *(wording)*

The verdict: The comparison is sound: it correctly identifies the five levelings to repeat and the three reference points usable now, and explains both clearly. The only flaw is a workbook note claiming every result is calculated, when a few correct summary results are typed in.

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
| What it does best | It finds exactly the five runnings to repeat, releases the right three reference points, and shows the quickest order to free the rest. | It finds exactly the five levelings to repeat, releases only the three properly connected points, and says which repeats free the others soonest. | It rejects exactly the right five runnings and traces every route, so the three reference points usable on Monday are clear and well supported. |
| What holds it back | The workbook says every result is calculated by formula, but a few summary verdicts are typed in and would not update with new data. | The workbook says every result is calculated by formula, but a few summary verdicts are typed in and would not update with new data. | The workbook summary claims every result is formula-driven, but the equipment, loop and network adequacy verdicts are typed and would not update with revised data. |
| Why this grade | Every check was done and every decision is right. The two-page letter can be signed, and the repeat list can be forwarded as it is. It also warns that section P-5 could pass its own limit yet still fail the network. | My recalculation from the raw setup file matched its running, section and standard deviation figures. The letter is short, clear and ready to sign, and it warns that the failed section needs a tighter result than its own limit. | Every check is done and correct, including limits that are easy to misapply. The letter gives clear decisions within two pages and suggests the quickest order for repeat work. The only slip is a harmless note about formulas. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 31 runnings from the setup CSV (sights, imbalances, accumulated imbalance, lowest reading, setups). Only P-2-B (12.54 m), P-9-F (6.83 m) and S-3-F (0.412 m) fail; the workbook agrees.
- Recomputed all 15 section misclosures and limits. Only P-5 fails (+3.41 mm against 2.76 mm); the accepted and not-accepted lists are right.
- Recomputed loops A, B and outer (+2.31, -3.12, -0.81 mm). Each contains unaccepted sections, so 'Information only' is correct.
- Recomputed standard deviations: primary 1.46 (limit 1.0), secondary 0.95 (limit 1.3). Without P-5 the primary is 0.83, and P-5 must close within 1.72 mm. All match.
- Recomputed the tie by P-8, P-7 and P-6: +1.80 mm, limit 4.11 mm. Matches.
- Recomputed the four collimation values and checked service and rod calibration dates. All match, and odd setup counts are permitted under Note 1.
- Traced every reference point route on the level line diagram. RP-1, RP-5 and RP-6 are releasable; RP-2, RP-3 and RP-4 are blocked. Correct.
- Checked the Setups sheet cell by cell against the CSV: 122 rows, no differences. Kessel Marrow's section figures agree with the setup file.
- Repeated the least squares adjustment and the rod corrections. Both statements in the workbook hold.
- Recalculated the workbook in LibreOffice: no values changed and no errors.
- Checked the letter: two pages, correct addressee and signatory, all requested statements present, figures match the workbook.
- Looked at rendered pages of the letter and workbook: readable, with no overlaps or cut-off text that loses meaning.

Inspector 2:

- Recomputed all 31 runnings from the setup file (length, height difference, longest sight, per-setup and accumulated imbalance, lowest rod reading, setup count). Only P-2-B (12.54 m accumulated), P-9-F (6.83 m at one setup) and S-3-F (0.412 m reading) fail Items 2 to 6, as the work says.
- Recomputed all 15 section misclosures and limits. Only P-5 fails (+3.41 mm against 2.76 mm). Accepted and not-accepted lists match.
- Recomputed loops A +2.31, B -3.12 and outer -0.81 mm, with limits 6.36, 6.49 and 7.98 mm. All match and are correctly marked information only.
- Recomputed the tie: +1.80 mm against 4.11 mm over 0.46884 km by P-8, P-7 and P-6. Matches.
- Recomputed standard deviations: primary 1.46 (fails 1.0), secondary 0.95 (passes 1.3). P-5 share 71%, 0.83 without P-5, and the 1.7 mm closure needed for P-5 are all correct.
- Recomputed the four collimation values and checked test times against first runnings. The level service and rod calibration dates are within limits, so odd setup counts are allowed.
- Traced every reference point route on the level line diagram. RP-1, RP-5 and RP-6 have accepted routes; RP-2, RP-3 and RP-4 are blocked. Matches the work.
- Repeated the least-squares adjustment and the rod corrections. The 0.01 mm and 0.02 mm statements in the workbook hold.
- Compared all 122 setup rows in the workbook with the CSV: no differences. Traced the formulas and found no wrong ranges or limits.
- Checked the letter: two pages, addressed and signed as asked, covers all four requested points, and its figures agree with the workbook.
- Looked at the letter pages and most workbook page images: no unreadable or overlapping content that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Eleven of 15 sections are accepted: P-1, P-3, P-4, P-6, P-7, P-8, S-1, S-2, S-4, S-5, S-6. Not accepted: P-2, P-5, P-9, S-3. Kessel Marrow's section and loop figures agree with the setup file (P-7-B1 void and excluded).
   - The work **agrees**
2. P-5 section misclosure is 3.41 mm against 6\*sqrt(0.21125 km) = 2.76 mm, so it fails and both runnings (P-5-F and P-5-B) are re-observed. It would meet the Class II limit of 3.68 mm, but the primary network is Class I. All other section misclosures pass.
   - The work **agrees**
3. Running limits exceeded: P-2-B accumulated sight imbalance 12.54 m (limit 10); P-9-F setup 3 sight imbalance 6.83 m (limit 5); S-3-F setup 3 backsight rod reading 0.412 m (minimum 0.5). Only the named running of each is re-observed, so the re-observation list is five runnings: P-2-B, P-5-F, P-5-B, P-9-F, S-3-F (about 1.15 km in all).
   - The work **agrees**
4. Reference points that may be released now: RP-1 (S-1, P-1 to CBM-2146), RP-5 (S-5, P-6 to CBM-2153 or P-7 and P-8 to CBM-2146), RP-6 (S-6, P-8 to CBM-2146). Held: RP-2, RP-3 and RP-4. S-2 and S-4 are accepted, but PBM-2, DBM-3 and PBM-4 have no accepted route to a City bench mark until P-2, P-5 or P-9 is cleared. RP-3 also needs S-3.
   - The work **agrees**
5. Loop misclosures: Loop A +2.31 mm (limit 6.36, E 1.124 km); Loop B -3.12 mm (limit 6.49, E 1.170 km); outer loop -0.81 mm (limit 7.98, E 1.767 km). All are numerically within limits, but each contains an unaccepted section, so they are for information only and are recomputed after re-observation.
   - The work **agrees**
6. Standard deviation of mean section difference: primary 1.46 mm for 1 km against 1.0, fails, with P-5 responsible (0.83 without P-5). Secondary 0.95 against 1.3, passes.
   - The work **agrees**
7. Tie CBM-2146 to CBM-2153 by P-8, P-7, P-6: observed -3.28547 m, published -3.28727 m, difference 1.80 mm against 6\*sqrt(0.46884) = 4.11 mm, passes.
   - The work **agrees**
8. Equipment and collimation pass: 0.012, 0.008 (after adjustment from 0.058 and before the first running on 8 April) and 0.021 mm/m against 0.05; level serviced 14 Aug 2025 (within 12 months); rods calibrated 11 Nov 2024 (within 24 months), so runnings with odd setup counts are permitted. The sights of 66.42 m in S-5-F, the 6.21 m imbalance in S-4-B (both Class II) and the 58.91 m sight in P-3-F are within limits.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
