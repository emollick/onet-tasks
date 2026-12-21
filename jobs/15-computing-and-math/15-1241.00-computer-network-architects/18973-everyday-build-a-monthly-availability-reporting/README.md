# Build a monthly availability reporting procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18973

> **O\*NET task:** Develop procedures to track, project, or report network availability, reliability, capacity, or utilization.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the procedure and build the reusable workbook a rural telephone cooperative will use to report monthly circuit availability to a clinic group, starting with May 2026. |
|:---|:---|
| Employer (invented) | Brazos Ridge Telephone Cooperative, Chama, NM |
| To hand over | Word procedure and Excel workbook with the May 2026 availability report |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **43 minutes**, so 97.2% of a person's time is saved (three judges: nothing, 43 minutes, 45 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Patel, IT Director, Tres Valles Community Health  
> **To:** Samir Hawkins, Network Architect <samir.hawkins@brazosridge.coop>  
> **Cc:** Pedro Taylor <pedro.taylor@brazosridge.coop>  
> **Date:** Thursday, June 4, 2026  
> **Subject:** Monthly availability report and the written procedure for it
>
> Samir,
>
> Exhibit B of our agreement calls for a monthly availability report made by a written procedure that we accept (B.8 and B.9). We have had neither since it took effect. I want the procedure settled before our new fiscal year starts July 1, with May as the first month reported under it. May was a rough month and our clinic managers are asking.
>
> Please send me two files by Wednesday, June 10:
>
> 1. The procedure, as a Word document. Pedro says Emma Tucker will run the report each month, so write it so she can do it without you, from pulling the exports to sending me the report.
>
> 2. The Excel workbook the procedure uses, loaded with May. I want the May report on its own sheet, ready to print, with everything B.8 asks for. I should be able to follow any number on it back to the outage, and from there to the ticket or notice. June has to come out of the same workbook by loading new exports and changing the month, with no rebuilding.
>
> One addition that is not in Exhibit B. For each site, next to the contract figure, show availability in clinic hours: Monday to Friday, 8:00 to 5:00, not counting federal holidays. Count every outage minute in those hours whatever the cause, including time Exhibit B excludes. This is for my board and has no effect on credits.
>
> Pedro has pulled the NMS events, tickets, maintenance notices and service inventory for March through May, with notes on how to read them. They are attached with Exhibit B.
>
> Thank you,  
> Cynthia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_B\_Service\_Levels.pdf](inputs/Exhibit_B_Service_Levels.pdf) · PDF, 7 KB
- [NOC\_export\_notes.docx](inputs/NOC_export_notes.docx) · Word document, 38 KB
- [TVCH\_service\_inventory.xlsx](inputs/TVCH_service_inventory.xlsx) · Excel workbook, 7 KB
- [maintenance\_notices\_2026.xlsx](inputs/maintenance_notices_2026.xlsx) · Excel workbook, 7 KB
- [nms\_events\_TVCH\_20260301-20260602.csv](inputs/nms_events_TVCH_20260301-20260602.csv) · CSV table, 22 KB
- [tickets\_TVCH\_20260301-20260531.csv](inputs/tickets_TVCH_20260301-20260531.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TVCH\_Availability\_2026-05\_R0.xlsx](output/TVCH_Availability_2026-05_R0.xlsx) · Excel workbook, 1.2 MB
- [TVCH\_Availability\_Report\_Procedure.docx](output/TVCH_Availability_Report_Procedure.docx) · Word document, 198 KB

TVCH\_Availability\_Report\_Procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TVCH_Availability_Report_Procedure.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TVCH_Availability_Report_Procedure.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cynthia,
>
> The procedure and the workbook loaded with May are attached. The May report is the workbook's first sheet and prints on two pages. Its Prepared by, Reviewed by and Issued lines are blank, because the second-person review that B.9 calls for has not been done yet. Treat the May figures as unissued until those lines are filled.
>
> **May results**
>
> | | |
> |---|---|
> | All services together | 99.761% |
> | Services that missed target | 7 of 15 |
> | Credits due | \$856.00 |
> | Chronic service | Gallina: four outages over 30 minutes since March 3 |
> | All services, clinic hours | 98.612% |
>
> - **Missed target:** Chama, Tierra Amarilla, Abiquiú, El Rito, Coyote, Ojo Caliente and Los Ojos. Abiquiú was lowest at 98.948%.
> - **Gallina:** it met its May target, but under B.7 you may end that service without early termination charges on 30 days' notice.
> - **Clinic hours for your board:** some sites look very different from the contract figure. Tres Piedras is 100.000% under the contract but 93.524% in clinic hours, because the wildfire shutdown is excluded. Cebolla is 100.000% and 98.030%, because the breaker that tripped was the clinic's own.
> - **La Madera, May 28:** we gave only three business days' notice of that work, so all 53.1 minutes count against us. It still met its target.
>
> **June:** Emma copies the workbook, pastes in the new exports and changes the month. The June report is due to you by July 15. I tested this with made-up exports for ten different months, and every figure matched a separate calculation. I ran those tests in LibreOffice, not Excel, so Emma should open the file once in Excel before July. It needs Excel 2019 or later, or Microsoft 365.
>
> **Please check**
> 1. Did you receive force majeure notice FM-2026-01 by email on May 28? I have only the ticket's word for it. Without it, Tres Piedras falls to 96.137% and is owed another \$143.75.
> 2. Do you accept the readings of Exhibit B in section 10 of the procedure? They cover points the contract leaves open, such as how the five days' notice and the 90 days are counted. If you agree, please sign section 11.
>
> **April credit:** Ojo Caliente also missed its target in April, at 99.870%. That is a 10% credit of \$86.00, separate from the May total. Nothing I have shows whether it was applied, so Igor Warren in billing needs to confirm it.
>
> Files are in /work/output:
> - TVCH_Availability_Report_Procedure.docx
> - TVCH_Availability_2026-05_R0.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 43 minutes | 3 | 0 |
| Without it | 1 hour 30 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The May report is right and can be printed. But the same workbook must run every later month, and there a missing record could create false downtime and credits unnoticed, and some contract exclusions would be refused.
  - Make the check for outages with no recorded end stop the report even when the same site recovers from a later outage, then test it by deleting a recovery record. (30 minutes)
  - Exclude time inside a properly notified maintenance window whatever cause the ticket gives, adjust the related warning, and confirm the May figures do not change. (25 minutes)
  - Show the ticket or notice number typed for a manual decision on the report, so the client can trace that exclusion. (20 minutes)
  - Reorder the procedure so the reviewer approves manual decisions before Emma has to clear the stop warnings and hand over. (10 minutes)
- **1 hour 30 minutes** (counts). The May report is sound and covers what the contract asks. But the workbook will be reused monthly, and a missing record or an unusual ticket code could produce wrong credits. The fixes are small and local.
  - Make the workbook stop the report when an outage has no recorded end, even if the same site recovers from a later outage, then retest with May. (30 minutes)
  - Exclude time inside a properly notified maintenance window whatever cause code the ticket carries, as the contract says, and confirm the May figures do not change. (20 minutes)
  - Show the ticket or notice number typed for a manual decision on the report line, instead of the outage's first ticket. (20 minutes)
  - Reorder the procedure so the reviewer approves manual decisions before Emma has to clear the stop warnings and hand the report over. (10 minutes)
  - Make the completeness check reject a manual exclusion that lacks a contract clause or a date. (10 minutes)
- **1 hour 35 minutes**. May's report is right and complete, and the procedure is clear. But this will run every month, and a missing record or an unusual maintenance ticket could produce wrong outage minutes and credits. The repairs are small.
  - Fix the check for outages with no recorded end, so a missing recovery record stops the report even when the same site recovers from a later fault. (35 minutes)
  - Correct the planned-maintenance formula so time inside a properly notified window is excluded whatever cause the ticket shows, then retest that May's figures do not change. (25 minutes)
  - Make manual exclusions print the ticket or notice number typed for them, and make the completeness check require a contract clause and a date. (25 minutes)
  - Reorder the procedure so the reviewer approves manual decisions before Emma has to clear the stops and hand the report over. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The check for outages with no recorded end misses a gap if the same site has any later recovery. Deleting one May recovery record turned a 74-minute outage into 4,080 minutes and added a false \$143.75 credit, with no warning. It should stop the report. *(does not work)*
2. The workbook cancels the whole planned-maintenance exclusion if the ticket carries any cause code other than "planned work". The contract excludes time inside a properly notified window whatever the code, and the workbook's own Rules sheet says so. Outage minutes and credits would be overstated. *(reasoning or advice)*
3. The steps block each other when a manual decision is needed. Emma must clear every STOP before handing over, but a decision stays at STOP until the reviewer approves it, which happens only after handover. Approval should come first. *(reasoning or advice)*
4. When time is excluded by a manual decision, the ticket or notice number typed for it never reaches the report, which shows the outage's first ticket instead. The procedure promises that number, and the contract and client need it to trace the exclusion. *(does not work)*

Slips that would do no harm:

1. A manual exclusion with no contract clause and no date passes the completeness check as "ok", and the report prints a blank where the clause belongs. The procedure says every line must name both, so the check should require them. *(does not work)*

The verdict: The May report is correct throughout: availability, \$856.00 in credits, exclusions and the one chronic site all hold up, and the procedure is clear. The weaknesses affect later months, when a missing record, a differently coded ticket or a manual decision could produce wrong or untraceable results.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | May's figures are right under a tricky contract, print on two clean pages, and link back to each outage, ticket and notice. | The May report is right, covers everything the contract lists, and every figure traces by link to its outage and its ticket or notice. | The May report handles every contract trap correctly, and each figure traces through linked sheets to the outage and its ticket or notice. |
| What holds it back | In unusual later months, a missing recovery record or an unexpected cause code can overstate outage time and credits, sometimes with no warning. | Some unusual later months could go wrong: a missing recovery record can pass unflagged, and manual decisions block the handover to the reviewer. | Some untested cases in later months, such as a missing recovery record or an overrun coded differently, can misstate minutes and credits without warning. |
| Why this grade | The May report is correct and complete, and a colleague could follow the procedure. The faults appear only in less common future cases and can be fixed. Most professionals would deliver a less traceable, less reusable workbook with more errors. | May's outages match the raw records, and the tricky contract rules are applied correctly and explained. Emma can follow the steps. The faults affect unusual future cases, not May, and most professionals would leave more gaps. | May's figures and credits are right, the report covers everything the contract asks, and Emma gets clear numbered steps. The faults affect unusual later months; most professionals' workbooks would have more gaps and fewer checks. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. No errors turned up in the May figures, and they trace back to tickets and notices. The maintenance-coding gap is flagged on screen and can be corrected through the Decisions sheet; the step-order slips are easily worked around.
- **43 minutes** (counts). May's figures hold up and the report is complete. But the workbook must run every month, and one rule contradicts the contract and could overstate credits. Two procedure steps would also mislead Emma.
  - Change the Outages formula so properly announced maintenance time is excluded whatever cause the ticket shows, then recheck that May still gives 99.761% and \$856.00. (30 minutes)
  - Reword the procedure so the reviewer approves any manual decision when it is entered, before Emma must clear every STOP; match the later review step. (10 minutes)
  - Correct step 10 so last year's maintenance notices are also added for the March report, not only January and February. (3 minutes)
- **45 minutes**. May's figures are sound and the report is complete. But the workbook must run every later month, and one formula can overstate downtime and credits against the contract. Emma also cannot follow the manual-decision steps in order.
  - Correct the workbook formula so properly announced maintenance time is excluded whatever fault code the ticket carries, as the contract says, then retest that May's results do not change. (35 minutes)
  - Reword the steps on manual decisions so the reviewer approves each one while Emma is clearing the checks, not after she hands the report over. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook excludes properly noticed maintenance time only if the outage's ticket is coded as planned work, or there is no ticket. Its own Rules sheet and the contract exclude it under any fault code, so later months could overstate downtime and credits. *(does not work)*
2. When a manual decision is needed, the steps cannot be followed in order. Emma must clear every STOP before review, but a blank reviewer approval is itself a STOP, and the reviewer only approves later, at step 24. *(does not work)*
3. Step 10 says last year's maintenance notices are needed only for the January and February reports. March needs them too, because it recalculates January, and work in early January is announced in December. *(reasoning or advice)*

The verdict: The May report is accurate and complete, with every availability figure and the \$856 in credits correct and traceable. The monthly routine needs three fixes before others rely on it: a maintenance exclusion rule, the approval order, and the March notice instruction.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The May report handles the contract's hard cases correctly and links every figure back to its outage, ticket or notice. | May's figures handle the contract's traps correctly, and every number links back through the outage to its ticket or notice. | The May report handles every contract trap correctly and lets the director trace each figure to its outage, ticket or notice. |
| What holds it back | Properly noticed maintenance is excluded only when the ticket is coded as planned work, so a later month could overstate downtime and credits. | The workbook ignores valid maintenance notices when a ticket carries another fault code, so a later month could overstate downtime and credits. | Maintenance is excluded only under certain ticket codes, so a later month could overstate downtime and credits unless the reviewer catches it. |
| Why this grade | May's figures hold up, the report prints cleanly, and Emma gets a real step-by-step procedure with built-in checks. The confirmed faults affect uncommon later cases and are quick to fix; most professionals would deliver less. | The May report is right, complete and printable, and June runs from the same file with built-in checks. The confirmed faults affect unusual later cases and are easily fixed; most professionals would deliver something less reliable. | May's figures and credits are right, the report prints cleanly, and the workbook is built to be reused each month. The flaws affect occasional later cases and need small fixes; most professionals would leave larger gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all May Outages from the NMS, ticket, notice and inventory inputs with separate code: 18 Outages, all starts, ends, excluded and countable minutes matched the report
- Recalculated availability, targets, credits (\$856.00), mean time to restore, April and March figures, All Services 99.761% and the Chronic count: all matched
- Recalculated clinic-hours minutes and 98.612%, with Memorial Day left out: matched
- Compared the NMS, Tickets, Notices and Inventory sheets cell by cell with the inputs: no differences
- Checked the business-day counts for MW-2026-018 and FM-2026-01, the June and July 2026 schedule dates, the holiday list and the clock-change dates: correct
- Checked the message's alternative for Tres Piedras without the force majeure notice: the workbook gives 96.137% and \$143.75 more, as stated
- Loaded made-up exports for June 2026, November 2026, January 2027 and March 2027 and recalculated in LibreOffice: the only differences from my code came from my own test tickets opening after very short outages had ended
- Entered a Decisions part 2 line with Approved by blank: check 13 went to STOP and the report printed DRAFT; it cleared once an approver was typed
- Ran a March 2027 report following step 10, with a January window whose notice was sent in December 2026: January availability came out wrong and check 8 went to STOP
- Looked at the report, Start and Outages page images and procedure pages 2, 3 and 6: the report is readable on two pages and nothing overlaps

Inspector 2:

- Rebuilt all outages from the NMS csv in separate code (UTC to Mountain, 15-minute joining, 60-second rule, ticket start for Ojo Caliente). The starts, ends and lengths of all 18 May outages match the Report.
- Recalculated May Countable Minutes, availability, credit bands and the \$856.00 total, plus the 99.761% all-services and 98.612% clinic-hours figures. All match.
- Recalculated the March and April all-services figures (99.964% and 99.963%) and Ojo Caliente April (99.870%, \$86.00). All match.
- Checked the chronic count for March 3 to May 31. Gallina has four and no other service reaches three. Correct.
- Checked notice days for MW-2026-014, -016 and -018, the force majeure timing, the holiday list through 2030 and the June and July due dates. All correct.
- Recalculated the workbook in LibreOffice with May unchanged. It gave the same values and four READ checks, as claimed.
- Loaded 30 made-up June outages (one crossing month end) and changed the month. All 15 services matched a separate calculation, and the 'List continues' message named the right row.
- Changed the cause code on TT-261163 from PLN-MNT to EQP-FAIL. The valid maintenance window was no longer excluded and the credit doubled.
- Checked the page images of the two-page Report, the first page of the Start sheet, and procedure pages 2, 3, 4 and 6. All legible, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. May 2026 availability, 44,640 total minutes unless noted: Española 100.000; Chama 99.985 (6.55 countable min); Tierra Amarilla 99.908 (41.28); Abiquiú 98.948 (469.53); El Rito 99.118 (393.80); Coyote 99.576 (189.20); Canjilon 99.944 (25.13); Cebolla 100.000; Ojo Caliente 99.680 (143.00); Los Ojos 99.781 (97.80); Lumberton 99.930 (31.20); Gallina 99.743 (114.72); Tres Piedras 100.000; La Madera 99.881 (53.13); Vallecitos 100.000 on 30,240 min (accepted May 11). NMS times are UTC and convert to Mountain local.
   - The work **agrees**
2. Seven services miss target and May credits total \$856.00: Chama 5% \$71; Tierra Amarilla 5% \$71; Abiquiú 35% \$301; El Rito 20% \$172; Coyote 10% \$86; Ojo Caliente 10% \$86; Los Ojos 10% \$69 (B.6 bands times monthly charge).
   - The work **agrees**
3. All services together in May: 655,200 total minutes, 1,565.35 countable minutes, 99.761%. April is 99.963% (226.42 of 604,800) and March 99.964% (242.17 of 668,700; March has 44,580 minutes per service because of the clock change).
   - The work **agrees**
4. Gallina is the only Chronic service for May: four outages over 30 countable minutes started in the 90 days Mar 3 to May 31 (Mar 17, Apr 11, May 3, May 24), though it meets its target. La Madera has two, since its Mar 2 outage falls before the window.
   - The work **agrees**
5. Exclusions and boundaries in May: May 13 ring upgrade excluded in full (MW-2026-014); Tierra Amarilla May 20 excluded only to 03:00, leaving 41.28 min; La Madera May 28 counts because MW-2026-018 was sent May 21, fewer than five business days ahead; Cebolla May 11 customer power and Tres Piedras May 27-28 wildfire excluded; Ojo Caliente starts at the 12:41 customer ticket, less 35 min site access; Lumberton Apr 30 outage splits 38.40 min April, 31.20 min May and counts once, in April.
   - The work **agrees**
6. Los Ojos May 18: seven drops under 15 minutes apart merge into one outage, 07:48:20 to 09:26:08, 97.80 min. Abiquiú May 6 runs to 16:55:38 because of a second drop 7 minutes after restoration, 397.93 min.
   - The work **agrees**
7. May clinic-hours availability (20 weekdays after Memorial Day, 10,800 min; Vallecitos 7,560), all causes counted: Chama 99.939; Abiquiú 95.946; El Rito 96.354; Coyote 98.248; Cebolla 98.030; Ojo Caliente 98.352; Los Ojos 99.202; Tres Piedras 93.524; all others 100.000.
   - The work **agrees**
8. May mean time to restore in countable minutes, with outage counts: Chama 6.6 (1), Tierra Amarilla 41.3 (1), Abiquiú 234.8 (2), El Rito 393.8 (1), Coyote 189.2 (1), Canjilon 25.1 (1), Ojo Caliente 143.0 (1), Los Ojos 97.8 (1), Gallina 57.4 (2), La Madera 53.1 (1). Below target in the two prior months: only Ojo Caliente in April, 99.870.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
