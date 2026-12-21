# Recalculate an extruder's wastewater discharge limits

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Environmental Compliance Inspectors](../README.md) › everyday assignment for O\*NET task 10849

> **O\*NET task:** Research and perform calculations related to landscape allowances, discharge volumes, production-based and alternative limits, and wastewater strength classifications, making recommendations and completing documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out new production-based wastewater limits for an aluminum extrusion plant from a year of production and flow data, then complete the limits form. |
|:---|:---|
| Employer (invented) | Chalk Hill Environmental, Inc., Dallas, TX |
| To hand over | Excel calculation workbook and completed limits determination form (Word) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thuy Johnson, Pretreatment Program Manager, Chalk Hill Environmental, Inc.  
> **To:** Gabriel Day  
> **Date:** Tuesday, September 15, 2026, 7:52 a.m.  
> **Subject:** FW: RC-0117 Bois d'Arc Extrusions, annual production report
>
> Gabriel,
>
> Please do the limits recalculation for this one. I need two files by noon on Tuesday, September 22:
>
> 1. The calculation workbook (.xlsx), with live formulas from Caleb's monthly figures through to the final limits. I will trace it cell by cell, so show your units and cite the source of every input.
> 2. Form LD-3 (.docx), every section completed on the blank supplied, ready for my review signature. Leave the reviewer and City lines open.
>
> Follow IPP-12 rev. 6. Use Sanjay's August notes for what drains where. Don't carry the allowances or stream list over from the 2023 form; the plant has changed since then. The City also amended its local limits in January.
>
> The form goes to Sandra as the fact sheet attachment, so the numbers on it must match the workbook exactly. Recommendations should be specific: modify or not, which limits, what monitoring frequency for each pollutant.
>
> Thuy
>
> ---
>
> **From:** Sandra Aguilar, Pretreatment Coordinator, City of Rylie Creek <saguilar@ci.rylie-creek.tx.us>  
> **To:** Thuy Johnson <tjohnson@chalkhill-env.com>  
> **Date:** Monday, September 14, 2026, 3:18 p.m.  
> **Subject:** RC-0117 Bois d'Arc Extrusions, annual production report
>
> Thuy,
>
> Attached is the annual production and flow report from Caleb Kowalski at Bois d'Arc, with their self-monitoring results for the same 12 months. They added a third shift last September. We agreed then to wait for a full year of data before touching the limits, and we now have it.
>
> Please determine whether the permit has to be modified and, if so, what the new limits are. I would like any modification effective November 1, 2026, and I have to allow for a 30-day public notice before that.
>
> Sandra Aguilar

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BDX\_annual\_production\_flow\_report\_2026.xlsx](inputs/BDX_annual_production_flow_report_2026.xlsx) · Excel workbook, 18 KB
- [IPP-12\_limits\_procedure\_rev6.pdf](inputs/IPP-12_limits_procedure_rev6.pdf) · PDF, 8 KB
- [LD-3\_blank\_form.docx](inputs/LD-3_blank_form.docx) · Word document, 39 KB
- [RC-0117\_LD-3\_2023.pdf](inputs/RC-0117_LD-3_2023.pdf) · PDF, 143 KB
- [RC-0117\_self\_monitoring\_results.csv](inputs/RC-0117_self_monitoring_results.csv) · CSV table, 4 KB
- [RC-0117\_site\_visit\_notes\_2026-08-19.docx](inputs/RC-0117_site_visit_notes_2026-08-19.docx) · Word document, 38 KB
- [Rylie\_Creek\_Sec\_40-87\_local\_limits.pdf](inputs/Rylie_Creek_Sec_40-87_local_limits.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RC-0117\_LD-3\_2026.docx](output/RC-0117_LD-3_2026.docx) · Word document, 41 KB
- [RC-0117\_limits\_calculation\_2026.xlsx](output/RC-0117_limits_calculation_2026.xlsx) · Excel workbook, 59 KB

RC-0117\_LD-3\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RC-0117_LD-3_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RC-0117_LD-3_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Thuy,
>
> The calculation workbook and Form LD-3 for RC-0117 are ready for your review. The permit has to be modified. Average daily production is up 37.0% (89,990 to 123,327 lb/day gross extruded) and regulated flow is up 20.6% (54,460 to 65,697 gal/day). Both are over the 20% trigger in IPP-12.
>
> | Pollutant | Daily max., lb/day (existing → new) | Monthly avg., lb/day (existing → new) | Highest result as % of new monthly avg. | Self-monitoring |
> |---|---|---|---|---|
> | Chromium | 0.228 → 0.299 | 0.0936 → 0.123 | 45% | Quarterly |
> | Cyanide | 0.152 → **0.145** | 0.0632 → 0.0829 | 65% | Monthly |
> | Zinc | 0.757 → 0.993 | 0.317 → 0.416 | 69% | Monthly |
> | Oil and grease | 10.4 → 13.6 | 6.23 → 8.17 | 68% | Monthly |
> | TTO | 0.357 → 0.469 | n/a | n/a | None while oil and grease is elected |
>
> - **Cyanide daily maximum goes down.** The City's amended limit of 0.20 mg/L now governs instead of the categorical limit. The highest result was 0.0540 lb/day, 37% of the new limit.
> - **Local-only metals.** The January limits for arsenic, cadmium, copper, lead, mercury, nickel, selenium and silver are all lower than those on the 2023 form, so they need replacing in the permit too. Caleb's file has no results for these metals. I recommended one sample of each by December 31 and no change to current monitoring frequency; both are my judgment, not IPP-12.
> - **Changes from the 2023 form.** The etch bath no longer earns an allowance because it is hauled. Its rinse and scrubber still drain to SP-001, so they count. Reverse osmosis reject is a new dilution stream.
> - **Meter data.** The February FM-4 replacement and the cubic-foot cooling tower meter are both handled in the workbook. The stream total agrees with the outfall meter within 1.9%.
> - **Current compliance.** All 12 months of results were within the existing limits, though zinc reached 90% of its monthly average.
>
> **Before you sign**
> 1. Please check the existing limits against the permit. I took them from the accepted 2023 form because the permit was not in the file.
> 2. I dated Gabriel's "Prepared by" line 09/22/2026, the due date. Change it if needed. The reviewer and City lines are blank.
> 3. For November 1, Sandra should publish the notice by Thursday, October 1 to allow 30 full days.
>
> Files are in output/:
> - RC-0117_limits_calculation_2026.xlsx
> - RC-0117_LD-3_2026.docx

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

- **Nothing**. The limits follow the written procedure, the plant data was copied correctly, and the form matches the workbook. The one-sided meter check is a small flaw; the February figure is sound, and no limit or recommendation changes.
- **Nothing** (counts). The plant's figures were copied correctly, the procedure was followed, and form and workbook agree on every limit. The one-sided meter check is a small gap: February's flow is plainly normal, so no limit or recommendation changes.
- **Nothing**. The limits follow the procedure, the source figures were copied correctly, and the form matches the workbook. The one-sided meter check changes no limit, and the monthly figures beside it show February is normal.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A workbook check says it confirms no flow was lost when a water meter was replaced in February, but it only tests that February is not too high. It should also test for too low. February's actual figure is in range, so no limit changes. *(does not work)*

The verdict: The new permit limits, the recommendation to modify and the monitoring frequencies are all correct, traceable to the source files, and match between form and workbook. The only flaw is one workbook check that tests half of what its label claims, with no effect on results.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every limit traces through live, sourced formulas from the plant's monthly figures to the form, and the plant changes since 2023 are handled correctly. | Every plant change is handled correctly, from the hauled etch bath to the swapped meter, and the form's limits match a fully traceable live workbook. | Every limit traces by live formula from the plant's monthly figures, with each tank's drain, count and rule cited, and the form matches exactly. |
| What holds it back | The February meter check tests only for too much flow, so it does not prove what its label claims. | The form does not say when the 30-day public notice must start, and one workbook check tests only for high February flow. | One workbook check on the replaced water meter only tests for too much flow, and the form does not mention the 30-day public notice timing. |
| Why this grade | The limits are right, including the traps: hauled etch bath, replaced meter, cubic-foot meter, new dilution stream and tighter cyanide limit. The form matches the workbook and is ready to sign. The one slip changes nothing. | The limits are right, including the cyanide limit that now tightens under the City's new rule. The manager can trace every number and sign the form as it stands. Many professionals would miss at least one trap. | It handles every plant change correctly, including the hauled etch tank, new dilution stream, replaced meter and tighter cyanide limit. The form is ready to sign, recommendations are specific, and the only confirmed slip changes no limit. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The limits, flows and monitoring frequencies follow the procedure and match the source records, and the form agrees with the workbook. The one weak cross-check affects no number, and the February flow it tests is correct.
- **Nothing** (counts). The limits, flows and monitoring frequencies are right, follow the procedure, and match between form and workbook. The one weak check on the replaced meter changes no number, because February's figure is correct.
- **Nothing**. The limits, flows and monitoring frequencies follow the procedure and match the source data, and the form agrees with the workbook. The one weak cross-check affects no figure, so the form is ready for review and signature.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's check that no flow was lost when a water meter was replaced in February only tests whether February is too high. Lost flow would make it too low, so a minimum test is needed. February's actual figure is correct. *(does not work)*

The verdict: The new limits, monitoring frequencies and recommendation to modify the permit are correct, traceable to the source files, and match between form and workbook. The only fault is one built-in check that could not catch the error it describes; no result is affected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It traces every monthly figure to correct final limits with live formulas, and catches the hauled etch bath, new dilution stream and lower cyanide limit. | Every tank, drain and water stream is classed correctly and traced by live formula to limits that match the form exactly. | It gets every limit right, including the dropped etch bath allowance, the new reverse osmosis dilution stream and the lower cyanide limit set by the City. |
| What holds it back | The workbook's check on the replaced water meter only tests for too much flow, so it would miss lost flow. | The workbook's check on the February meter replacement tests only for too much flow, so it would miss lost flow. | The workbook's check on the February meter replacement only catches flow that is too high, so it would miss lost flow. |
| Why this grade | The limits are right, every source is cited, and the form matches the workbook. It avoids the traps in the plant changes and amended city limits. The manager could check and sign it with almost no rework. | The new limits are right, including the cyanide limit that falls under the City's amended rule. The workbook is easy to trace, the form is complete, and the message flags what to check before signing. Most professionals would slip somewhere. | All the limits are correct and traceable, the form matches the workbook, and the advice is specific. It avoids traps many professionals would hit and flags what to check before signing. The one slip changes nothing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every off-pound figure from Caleb's monthly data over 297 days (core 123,327; press leakage 52,752; quench 52,457; bath 211,052; rinse 223,977; scrubber 38,291). All match the workbook and form.
- Checked each tank and stage against Sanjay's August notes. Etch and tin color baths excluded, T-8/T-9 counted as one bath, T-4/T-5 as one rinse, W-5 not counted, scrubber counted. All correct under IPP-12 Sec. 3.
- Recomputed flows, including the FM-4 changeout, FM-9 cubic feet and tank log gallons to EQ only. FI 65,697, FD 18,185, FT 86,982, factor 1.0472, outfall meter 1.9% below FT. All match.
- Recomputed all allowances, alternative limits, equivalent concentrations and local limits at FT. All match. Cyanide daily maximum is correctly governed by the 0.20 mg/L local limit (0.145 lb/day).
- Recomputed the highest results and percentages of limit. Chromium 45% gives quarterly; cyanide 65%, zinc 69% and oil and grease 68% give monthly. All correct under IPP-12 Sec. 8.
- Compared the Production, Meters and Tank log sheets with Caleb's report cell by cell, and the 48 results with the CSV. No differences in value.
- Recalculated the whole workbook in LibreOffice. All stored values reproduce and there are no errors.
- Compared the form with the workbook's LD-3 values sheet. The numbers agree, all sections are filled in, and the reviewer and City lines are blank.
- Checked the local limits, 2023 existing limits, dates and the October 1 notice date against the inputs. All correct.
- Tested the logic of the Checks sheet. One check is one-sided and cannot detect what its label says.

Inspector 2:

- Recomputed production averages from the monthly figures over 297 discharge days: core 123,327, leakage 52,752, quench 52,457, bath 211,052, rinse 223,977 and scrubber 38,291 lb/day. All match.
- Traced every tank and press to the August site notes. Hauled etch and tin color baths, parallel anodize cells, counterflow rinse, color rinse, washer stage 5 and etch scrubber are all treated as IPP-12 requires.
- Recomputed flows, including the FM-4 meter replacement, FM-9 cubic feet, flume units and tank log (hauled loads excluded): FI 65,697, FD 18,185, FT 86,982 gal/day, factor 1.0472, outfall meter 1.9% below the stream total. All match.
- Recomputed all allowances, alternative limits, equivalent concentrations, local limits as lb/day and governing limits. All match, including cyanide daily maximum 0.145 lb/day set by the local limit.
- Checked Table A values, the amended local limits and the 2023 existing limits against the source PDFs. No transcription errors.
- Compared the copied production, meter and tank log cells, and all 432 self-monitoring cells, with the inputs. No differences.
- Recomputed the highest results in lb/day using sample-day flow and reporting limits for non-detects. Percentages of 45, 65, 69 and 68 give quarterly, monthly, monthly and monthly, as stated.
- Recomputed the 20 percent test: production +37.0%, regulated flow +20.6%. Both match, and modification is required.
- Compared Form LD-3 with the workbook's LD-3 values sheet and with the cover message. All numbers agree, every section is complete, and the reviewer and City lines are blank.
- Read the workbook formulas: the chain from monthly data to limits is live, and all checks read OK for valid reasons.
- Checked the dates: October 1, 2026 is a Thursday and allows 30 full days of notice before November 1.
- Rendered the form and workbook. No unreadable, overlapping or overflowed cells were seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base period Sept 2025 to Aug 2026, 297 discharge days. Average off-lb/day: core 123,327 (both presses, gross extruded); press leakage 52,752 (Press 1 only); quench 52,457 (water-quenched lb only); cleaning bath 211,052 (anodize x4: cleaner, desmut, anodize, seal; washer x2; etch and color baths are hauled); cleaning rinse 223,977 (anodize x4 + color x1 + washer x2); scrubber 38,291 (anodize lb).
   - The work **agrees**
2. Flows, gal/day: regulated FI 65,697 (FM-1 to FM-6 plus 656 of tank dumps, 194,850 gal/yr sent to EQ); unregulated wash bay 3,100; dilution FD 18,185 (boiler 1,844, cooling tower 6,898 after cu ft conversion, RO reject 9,443); FT 86,982. FM-4 must be joined across the 02/17/2026 meter change (12,751 gal/day). Outfall meter 85,356, 1.9% below FT, within the 10% check.
   - The work **agrees**
3. Combined wastestream factor (FT - FD)/FI = 1.0472.
   - The work **agrees**
4. New permit limits, lb/day, daily max / monthly avg: chromium 0.299 / 0.123; cyanide 0.145 / 0.0829; zinc 0.993 / 0.416; TTO 0.469 daily max only, with oil and grease as the elected alternative; oil and grease 13.6 / 8.17. Sum of Table A allowances x 1.0472.
   - The work **agrees**
5. Cyanide daily maximum is governed by the amended local limit: 0.20 mg/L x 0.086982 MGD x 8.34 = 0.145 lb/day, below the categorical alternative limit of 0.199. It falls about 5% from the existing 0.152. All other limits are categorical and rise about 31% (chromium, zinc, TTO, oil and grease, cyanide monthly average).
   - The work **agrees**
6. Modify the permit: production is up 37.0% (89,990 to 123,327 lb/day) and regulated flow up 20.6% (54,460 to 65,697 gal/day), both over the 20% trigger. Effective November 1, 2026, with the 30-day notice published by about October 1 to 2.
   - The work **agrees**
7. Highest results in 12 months, lb/day and % of new monthly average: chromium 0.0550 (45%, May 6); cyanide 0.0540 (65%, April 7); zinc 0.286 (69%, March 4); oil and grease 5.57 (68%, May 6). Frequency: chromium quarterly; cyanide, zinc, and oil and grease monthly. All results meet both the existing and the new limits.
   - The work **agrees**
8. Anodizing and conversion coating stay under 40 CFR 467 Subpart C as cleaning or etching, PSES existing source; Part 433 does not apply. Remaining local limits carried as concentrations from Ord. 2025-061: As 0.15, Cd 0.07, Cu 1.20, Pb 0.35, Hg 0.0005, Ni 1.10, Se 0.08, Ag 0.60 mg/L, pH 5.5 to 10.5.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
