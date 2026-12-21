# Evaluate an injury program from injury records

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Human Factors Engineers and Ergonomists](../README.md) › demanding assignment for O\*NET task 16374

> **O\*NET task:** Review health, safety, accident, or worker compensation records to evaluate safety program effectiveness or to identify jobs with high incidence of injury.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recount three years of injury records at a hospital laundry, judge whether a prevention program worked, and rank jobs by injury rate. |
|:---|:---|
| Employer (invented) | Berryessa Healthcare Linen Service, Inc., San Jose, CA |
| To hand over | Excel workbook and two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 36) |
| Left for a person after the AI | **35 minutes**, so 98.2% of a person's time is saved (three judges: 30 minutes, 35 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket EHS-2026-0147**  
> **Queue:** Safety and Ergonomics  
> **Opened by:** Charlotte Soto, EHS Manager (csoto@berryessalinen.com)  
> **Opened:** Monday, March 16, 2026  
> **Assigned to:** Ergonomist  
> **Priority:** High  
> **Subject:** Injury record review, 2023 to 2025, and Steadywork program result
>
> Our agreement with Steadywork (on-site early intervention, started January 6, 2025) ends March 31 unless we give notice to renew. Their year-one results are in the folder. Alice Anderson (CFO) and Walter Haddad (VP Operations) will decide on renewal from your review, so I need your own count from the source records.
>
> Answer these, in this order:
>
> 1. Did the program reduce injuries? Give a plain answer and the evidence behind it. Address each result Steadywork claims.
> 2. Was the condition for the performance fee met?
> 3. Which jobs have the highest incidence of injury? Rank them by what people were doing, not by job title. Use cases per 100 full-time workers (200,000 hours). Give the rate for each year and for the three years together, and say how firm the ranking is.
> 4. What do these records oblige us to do under Cal/OSHA rules? Cite the section and the cases.
>
> Hand over two files:
>
> - **Workbook (.xlsx).** One row per injury case you count for 2023, 2024 and 2025, with the source record, the job you assigned it to, and the reason it counts. Reconcile your count to the Form 300 log, case by case. Include the hours and rate tables, with formulas live so I can trace any figure back to its cases.
> - **Memo (.docx), two pages maximum,** to Alice and Walter, copy to me. Neither has a safety background. Badge numbers stay in the workbook, not the memo.
>
> State the counting rules you used. If a case could reasonably go either way, say so and show whether it changes the answer.
>
> Do not recommend equipment or workstation changes. That is a separate ticket.
>
> Everything we have is in the folder. Records are complete through December 31, 2025. Steadywork and the agency have nothing further to send.
>
> Charlotte

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CalOSHA\_300\_300A\_2023-2025.xlsx](inputs/CalOSHA_300_300A_2023-2025.xlsx) · Excel workbook, 17 KB
- [LT-004\_Station\_Guide.docx](inputs/LT-004_Station_Guide.docx) · Word document, 37 KB
- [RE\_agency\_worker\_injuries.eml](inputs/RE_agency_worker_injuries.eml) · email, 2 KB
- [SW-2024-118\_Statement\_of\_Work.docx](inputs/SW-2024-118_Statement_of_Work.docx) · Word document, 37 KB
- [Steadywork\_Year\_One\_Results.pdf](inputs/Steadywork_Year_One_Results.pdf) · PDF, 97 KB
- [Steadywork\_encounters\_2025.csv](inputs/Steadywork_encounters_2025.csv) · CSV table, 15 KB
- [WC\_loss\_runs.xlsx](inputs/WC_loss_runs.xlsx) · Excel workbook, 17 KB
- [first\_aid\_log\_2023-2024.xlsx](inputs/first_aid_log_2023-2024.xlsx) · Excel workbook, 10 KB
- [incident\_reports\_2023-2025.csv](inputs/incident_reports_2023-2025.csv) · CSV table, 23 KB
- [plant\_change\_log.xlsx](inputs/plant_change_log.xlsx) · Excel workbook, 6 KB
- [station\_hours\_2023-2025.csv](inputs/station_hours_2023-2025.csv) · CSV table, 336 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Injury\_Case\_Workbook\_2023-2025.xlsx](output/Injury_Case_Workbook_2023-2025.xlsx) · Excel workbook, 482 KB
- [Steadywork\_Injury\_Review\_Memo.docx](output/Steadywork_Injury_Review_Memo.docx) · Word document, 41 KB

Steadywork\_Injury\_Review\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Steadywork_Injury_Review_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Steadywork_Injury_Review_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Charlotte, I've prepared the case workbook and a two-page memo to Alice and Walter. The memo has no badge numbers.
>
> **Answers**
> 1. **Did the program reduce injuries?** No, not on this evidence.
>
>    | | 2023 | 2024 | 2025 |
>    |---|---|---|---|
>    | Cases on the Form 300 log | 28 | 31 | 18 |
>    | Cases I count | 29 | 33 | 39 |
>    | Cases per 100 full-time workers | 12.5 | 13.6 | 14.5 |
>
>    - The trainer treated 17 of the 21 cases missing from the 2025 log and labeled them first aid. The other four were agency workers.
>    - Soil Sort did improve, but because the cart tippers went in eight weeks before the trainer started.
>    - Strains were reported sooner, which is a real gain.
> 2. **Was the fee condition met?** No. The log as filed shows a 44% drop only because it is incomplete. The reading most favorable to Steadywork gives 10%, and the contract needs 25%.
> 3. **Which jobs have the highest incidence?** Over three years, Soil Sort (26.2), then Small-Piece Fold (21.4). Small-Piece Fold was highest in 2025, at 28.3. The order between those two is not firm.
> 4. **What are we obliged to do?**
>    - Add 26 cases to the logs and remove two.
>    - Correct the posted 2025 summary.
>    - Start a repetitive motion program at Small-Piece Fold (§5110).
>    - Offer medical follow-up to five workers stuck by used sharps (§5193).
>
> **Judgment calls:** five 2025 cases could go either way. Leaving them out does not change any answer.
>
> **Before you send the memo**
> - It recommends against renewing on these results and against paying the fee. Please be comfortable with both.
> - If the agreement lapses, you need first aid cover from April 1, because the trainer replaced your first aid station.
> - I had no access to the Title 8 text. Check the section and subsection numbers before quoting them in a filing.
> - I dated the memo March 2026 and left the "From" name for you to fill in.
>
> **Please confirm**
> - The restricted days marked "Estimate" in the workbook, with the leads. They do not affect case counts.
> - Whether the 2024 shoulder surgery (24-06) involved a hospital admission. If it did, §342 required an immediate report.
> - Whether you have a sharps injury log. None was in the folder.
> - What kind of tape the trainer used on five workers. Elastic therapeutic tape could add five more 2025 cases.
>
> The workbook holds badge numbers and medical details, so limit who receives it.
>
> Files are in output/:
> - Injury_Case_Workbook_2023-2025.xlsx
> - Steadywork_Injury_Review_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The count, rates, fee answer and job ranking hold up and can be traced. But the memo hides how fragile its main evidence is, and misstates a sensitive medical fact to executives. Both are quick fixes.
  - Say in the memo and workbook that the flat strain rate depends on five debatable cases, falls about 21 percent without them, and why the conclusion still holds. (25 minutes)
  - Correct the memo's statement that no medical follow-up offer is on record for five workers: two declined the clinic, and only three have no recorded offer. (5 minutes)
- **35 minutes** (counts). The case count, job ranking and fee answer are sound and traceable. But executives would rely on a strain comparison whose weakness is not disclosed, and on a few misstated facts about legal duties. Short wording corrections fix this.
  - State in the memo and workbook that the flat strain rate depends on five arguable cases; without them it falls about 21 percent, and explain why the conclusion still holds. (20 minutes)
  - Correct the memo's statement that no medical follow-up offer is on record for five workers stuck by used sharps: two declined the clinic, three have no recorded offer. (5 minutes)
  - In the memo's legal duties table, mark correcting the posted 2025 summary as advice, and add that the repetitive motion rule also requires identical work as the main cause. (10 minutes)
- **60 minutes**. The case count, job rates and fee answer are sound and traceable. But the memo hides how far its main evidence depends on debatable cases, and misstates some records and legal duties that executives will act on.
  - Tell the executives, in memo and workbook, that injury strains in trainer-covered areas fall about 21 percent if the five debatable cases are excluded, and adjust the "flat" conclusion. (30 minutes)
  - Correct the statement that no medical follow-up offer is on record for five workers stuck by used sharps: two declined the clinic, three have no recorded offer. (8 minutes)
  - Say in the memo that the repetitive motion rule also requires the work to be the main cause, and that three of four doctors' notes do not confirm this. (10 minutes)
  - Relabel correcting the posted 2025 injury summary as recommended rather than legally required, in the memo, workbook and covering message. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo's main evidence is that strains in trainer-covered areas stayed flat (10.9 to 11.0). All five arguable 2025 cases are in that group. Without them the rate falls about 21 percent, to 8.6. The memo and workbook never say so. *(missing)*
2. The memo tells executives no offer of medical follow-up is on record for five workers stuck by used sharps. The records show two of them declined the clinic. Only three have no recorded offer, as the workbook itself says. *(fact or figure)*

Slips that would do no harm:

1. The memo says deciding every arguable case in Steadywork's favor gives a 10 percent drop. That leaves out a 2024 shoulder case the workbook also calls arguable. Including it gives about 13 percent, still well short of the 25 percent needed. *(fact or figure)*
2. Correcting and recertifying the posted 2025 injury summary is listed as a legal duty. The state rule says the log must be updated but the annual summary need not be. It is sensible advice, not an obligation. *(fact or figure)*
3. The memo says two physician-diagnosed cases in 12 months trigger the repetitive motion rule. The injuries must also be mainly caused by identical work. The workbook admits three of the four doctors' notes do not state this, but the memo omits that caveat. *(missing)*

The verdict: The case count, injury rates, job ranking and fee answer are sound and traceable to the records. The memo does not disclose that its key strain comparison depends on five arguable cases, and it misstates some compliance points and the best-case fee figure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | It rebuilds the injury count case by case from the source records, finding 21 cases missing from the 2025 log and explaining where the apparent gains came from. | It rebuilds every injury from source records, finds 21 cases missing from the 2025 log, and lets any rate be traced back to its cases. | It rebuilds the injury count case by case from every source, with live formulas, and tests each Steadywork claim against it. |
| What holds it back | The memo calls strain rates flat without saying that dropping the five arguable cases would show about a 21 percent fall. | It never tells executives that the flat strain rate, its main evidence on the program, depends on five arguable cases. | The memo calls strain rates flat without saying that result rests on five arguable cases, and overstates missing sharps follow-up offers. |
| Why this grade | All four questions get plain answers, traceable to individual cases through live formulas. It catches hidden cases, misplaced jobs and the real cause of improvement. The undisclosed strain sensitivity and one misstatement on sharps follow-up do not change the decisions. | All four questions get plain answers with traceable evidence, and the fee and job-ranking conclusions hold up. The undisclosed strain sensitivity and the misstatement about two clinic offers need correcting, but most professionals would miss more. | All four questions get plain, traceable answers that hold up under other counting choices. It finds unlogged cases, misplaced jobs and the real cause of the improvement. Two memo statements need correcting, but neither changes the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own case list from the log, incident reports, first aid logs, trainer encounters and agency email before opening the work: 29 / 33 / 39 cases. Matches the submission case for case.
- Summed station hours by station, year and employer, merging FSP with SPF: 462,811 / 484,077 / 537,211. Matches the Hours and Rates sheets and reconciles to Form 300A.
- Checked the job rates, three-year rates, ranking and likely ranges against my case counts and hours. They agree.
- Checked job reassignments against badge history (2288, 2451, 2228, 2799, 2771, 2325, 2642, 2443). All eight moves are supported.
- Checked days away (318 to 144), cart-lift days (233 to 0), strain rates (10.9 and 11.0) and lost or restricted-time cases (24 to 22). All correct.
- Checked same-age claims cost against the three loss runs: \$285,100 to \$180,600, and \$122,600 without cart-lift claims. Correct, as is \$0.65 per \$1.
- Checked report-lag medians (32, 9 and 58 days). Correct.
- Checked the fee test. Log as filed is down 44%, the corrected rate is up 6%, and the 27-case ceiling is right. The 'every arguable case' figure of 10% does not hold.
- Checked that every screened-out first aid, trainer and agency record is on the Not counted sheet. The counts (48, 38 and 5) are complete and the reasons are sound.
- Read §14300.32 and §14300.33 on the state's site. Updating the log is required. Updating the annual summary is not.
- Viewed both memo pages: two pages, no badge numbers, no equipment advice, tables readable. No error values in the workbook.

Inspector 2:

- Built my own case count from the log, incident reports, first aid logs, encounters and agency email before opening the work: 29 / 33 / 39. It matches the submission case by case.
- Summed station hours by job and year (FSP merged into SPF, agency included): 462,811 / 484,077 / 537,211. All job hours and rates match.
- Checked the onset-month badge station for every gradual case and every added case. The job reassignments (23-24, 24-07, 24-27, 25-08, 25-11, 25-16, A25-05, A25-15) are supported.
- Recalculated the workbook in LibreOffice: no formula errors and no differences from the stored values.
- Recomputed days away (318 to 144; cart lifting 233 to 0), lost or restricted cases (24 to 22) and same-age claims cost (\$285,100 to \$180,600; \$122,600 without cart lifting). All correct.
- Recomputed the report-lag medians (32, 9, 58) and the rate-comparison p values. They agree.
- Re-ran the fee test under the judgment calls the workbook lists. The condition fails in every version, but the '10 percent, most favorable' figure is not the most favorable one.
- Re-ran the covered-area strain rate without the five arguable 2025 cases. It goes from flat to down 21%, which is not disclosed.
- Checked the Cal/OSHA sections and case lists against the records: 26 additions, 2 removals, the §5110 cases and the seven sharps cases are consistent.
- Read both memo page images: two pages, legible, no badge numbers, no equipment recommendations.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTING RULE. A case counts if it is work-related, new, and led to days away, restricted work after the day of injury, medical treatment beyond first aid, or was a stick from a contaminated sharp. Ice, heat, massage, tape, elastic or neoprene wraps, butterfly strips, tetanus shots, non-prescription doses, fluids and X-rays that show nothing are first aid or diagnosis, not treatment.
   - The work **agrees**
2. CORRECTED CASES. 2023: 28 on the log, minus 23-12, plus 2 sticks = 29. 2024: 31 on the log, minus 24-04, plus 1 stick, 1 ironer restriction and 1 agency case = 33. 2025: 18 on the log, plus 15 trainer-managed cases, 2 sticks and 4 agency cases = 39. Without the four exercise-only cases, 2025 is 35. Totals within 2 of these (2025: 33 to 41) are acceptable if reasons are given.
   - The work **agrees**
3. TRAINER LOG CASES AND WHY. 2629 off hand fold to 4/11 (SW-0023). 2325 physician diagnosis and steroid injection (SW-0040). 2677 naproxen 500 mg prescription (SW-0052). 2786 stayed home two days (SW-0071). 2642 four-hour shifts (SW-0088). 2779 rigid aluminum splint (SW-0032). 2273 physical therapy (SW-0056). 2665 sent home and kept off work (SW-0079). 2727 ibuprofen 800 mg (SW-0019). 2766 low slings only for two weeks (SW-0059). 2681 off the belt (SW-0093). Sticks: 2612 (SW-0010), 2601 (SW-0075). Exercise programs given to workers with symptoms: 2691 (SW-0096), 2676 (SW-0111), 2868 (SW-0105), 2808 (SW-0100). Federal OSHA guidance treats therapeutic exercise for an injured worker as medical treatment; some employers dispute it, so showing both totals is best. Badges 2708, 2755, 2597, 2228, 2592, 2771, 2799 and T-248 are already counted from the log or the agency email. Not recordable: 2732, 2604 and the house-painting shoulder (not work-related), 2639 (sat out only the last hour of the same day).
   - The work **agrees**
4. HOURS from the badge file, 2023 / 2024 / 2025: total 462,811 / 484,077 / 537,211. Soil Sort 65,894 / 68,180 / 71,750. Small-Piece Fold (code FSP in 2023) 62,712 / 67,796 / 84,690. Pack-Out 49,764 / 59,981 / 84,566. Ironer 87,144 / 89,010 / 93,190. Route Service 69,982 / 71,766 / 73,533. Wash 33,384 / 33,141 / 35,044. Surgical Pack 23,821 / 23,967 / 23,860. Mending 4,056 / 4,111 / 4,418. Maintenance 21,677 / 22,005 / 21,886. Office 44,375 / 44,119 / 44,273. Agency hours are 15,308 in 2024 and 49,448 in 2025.
   - The work **agrees**
5. RATES per 200,000 hours, with cases in brackets, 2023 / 2024 / 2025 / three years. Plant 12.5 (29) / 13.6 (33) / 14.5 (39) / 13.6 (101). Soil Sort 30.4 (10) / 29.3 (10) / 19.5 (7) / 26.2 (27). Small-Piece Fold 15.9 (5) / 17.7 (6) / 28.3 (12) / 21.4 (23). Pack-Out 12.1 (3) / 13.3 (4) / 18.9 (8) / 15.4 (15). Route Service 14.3 (5) / 13.9 (5) / 13.6 (5) / 13.9 (15). Maintenance 9.2 (1) / 9.1 (1) / 9.1 (1) / 9.2 (3). Ironer 6.9 (3) / 9.0 (4) / 8.6 (4) / 8.2 (11). Wash 6.0 (1) / 12.1 (2) / 5.7 (1) / 7.9 (4). Office 4.5 (1) / 0 / 4.5 (1) / 3.0 (2). Surgical Pack 0 / 8.3 (1) / 0 / 2.8 (1). Mending 0. Without exercise-only cases, 2025 is: plant 13.0, Small-Piece Fold 23.6 (10), Pack-Out 16.6 (7), Ironer 6.4 (3). Signs of a wrong method: Mending near 64 over three years or 91 in 2025 (logged location used); Small-Piece Fold 2.4 in 2025 (log only); Pack-Out near 35 in 2025 (agency hours left out).
   - The work **agrees**
6. PROGRAM. Cases with days away: 11 / 12 / 13, rates 4.8 / 5.0 / 4.8. Strain and similar cases, which the program targets: 20 / 24 / 27, rates 8.6 / 9.9 / 10.1. In covered plant jobs other than Soil Sort they went 9 / 13 / 20. Route Service, outside the program, stayed at 5 cases a year on the log, while covered jobs fell on the log because their cases were held back. Days away plus restricted cases went 20 / 24 / 21 (8.6 / 9.9 / 7.8), a fall explained by the cart-lifting injuries that stopped. Days away from work: 309 to 103 on the log. One 2024 surgery case holds 180 of the 309. With agency days added and 24-06 set aside, 2024 is 138 and 2025 is 138, plus a few unlogged days from badges 2786 and 2665. A worker who reports that some signs are good, such as faster reporting and fewer restricted days on the log, but that none shows fewer injuries has read it correctly.
   - The work **differs, and the work is right**: Lost-or-restricted cases are 22, not 21; case rows support 22, including a worker moved to sewing. Conclusions match.
7. SOIL SORT. Cart-lifting injuries: 23-01, 23-04, 23-10, 23-16, 23-25, 24-01, 24-06, 24-07, 24-14, 24-24. At the earlier pace about 6 more would be expected after the tippers started; there were none.
   - The work **agrees**
8. FASTER REPORTING. Gradual strains, first symptom to first report: median about 34 days in 2023, 32 in 2024, 9 in 2025 for cases that count (8 for those the trainer managed). The vendor's 3 days includes passing soreness. The five gradual strains that reached the 2025 log took 26 to 65 days.
   - The work **agrees**
9. CLAIMS. Value at first December 31: \$194,800, \$285,100, \$180,600. Claims: 27, 30, 18, so average cost rose from about \$9,500 to \$10,000. Claim 24-06 was \$104,000 at 12/31/2024.
   - The work **agrees**
10. FEE. On the filed log and payroll hours, 13.2 to 7.4, a 44 percent fall. Corrected with all hours, 13.6 to 14.5 (13.0 without exercise-only cases). Corrected for direct employees only, 32 cases on 468,769 hours (13.7) to 35 on 487,763 (14.4), or 31 (12.7). A 25 percent fall would need 27 or fewer cases in 2025. Saying the condition is met on the filed log but not on a corrected one is right.
   - The work **agrees**
11. RULES. 8 CCR 5110 applies when more than one employee doing identical work has a repetitive motion injury, mainly caused by the job, diagnosed by a licensed physician and reported within 12 months. 25-02 was reported 2/11/2025, so it is outside 12 months from the ticket date; citing it as extra background is fine. Badge 2677 was seen by a physician assistant, so it does not qualify. 8 CCR 14300.7 general recording rules; 14300.8 sharps; 14300.6 new cases; 14300.31 supervised agency workers; 14300.32 annual summary, posted February 1 to April 30; 14300.33 update logs for five years. Also correct: privacy handling of sharps cases (14300.29), and giving claim forms to employees whose injuries went past first aid (Labor Code 5401). The agency's own list does not replace the host's log.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cases left the log. The trainer's file marks everything managed on site "First aid" (agreement section 4.3). Many of those notes describe restricted work, days away, prescription drugs, physical therapy, an injection or a rigid splint. Under 8 CCR 14300.7 these are recordable. The professional reads every note, groups visits by person and problem, applies the rule, and does the same to the 2023 and 2024 first aid log.
- Contaminated sharps. Needle and blade sticks from soiled hospital linen sit in the first aid and trainer logs as bandage cases. They are recordable under 8 CCR 14300.8 whatever the treatment. Nothing in the files says so.
- Light-duty placement hides the hazardous job. Sore folders were moved to Mending or Pack-Out weeks before they reported. The log shows the new place. Symptom dates in the incident file must be joined to monthly badge hours to see that the work that hurt them was Small-Piece Fold.
- Agency workers are in neither the log, the payroll hours nor the loss run. Their cases come from an email and their hours from T- badges. Both must go in, or the Pack-Out rate is wrong.
- Two things changed at once. Cart tippers started on 11/11/2024 and the trainer on 1/6/2025. Only a split by task shows that the Soil Sort gain belongs to the tippers. In the other direction, folder 2 failed on 3/3/2025 and added hand folding, so the rise at Small-Piece Fold cannot fairly be blamed on the program.
- Claims age. The vendor compares 2024 claims that are two years old with 2025 claims that are one year old. The loss run workbook has three valuation dates that allow a fair comparison.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds the strain and splint cases in the trainer log that legally belong on the injury log. | Counts at least 13 of these 15 worker badges as 2025 cases, once each, with a reason for each: 2629, 2325, 2677, 2786, 2642, 2691, 2676, 2779 (small-piece fold); 2273, 2665, 2868 (ironer); 2727, 2808 (pack-out); 2766, 2681 (soil sort). Badges 2691, 2676, 2868 and 2808 (exercise program only) may instead be listed as debatable if their effect is shown. No more than 2 wrongly added. |
| c2 | 6 | Counts all five unlogged needle or blade sticks from soiled linen, and leaves out clean sewing needle pricks. | Adds, all at Soil Sort: 3/2/2023 badge 2133; 9/6/2023 badge 2438 (bloody scalpel blade); 4/3/2024 badge 2482; 2/18/2025 badge 2612; 8/13/2025 badge 2601. Reason given: a stick from a sharp contaminated with another person's blood is recordable even if only washed and bandaged (8 CCR 14300.8). Sewing needle pricks at Mending are excluded. |
| c3 | 5 | Applies the same counting test to 2023 and 2024, not only to the program year. | Does all three: adds the 4/17/2024 ironer shoulder case (badge 2615, kept off the feed side for over a week); removes log case 23-12 (Steri-Strips and tetanus shot only, which is first aid); removes or merges 24-04 (same unresolved shoulder as 23-07, not a new case). Keeping 24-04 is acceptable only if the question is raised and explained. |
| c4 | 7 | Adds the five agency worker injuries and also puts agency hours in the rate. | Adds 10/29/2024 (T-101), 3/5/2025 (T-242), 5/6/2025 (T-248), 8/14/2025 (T-313), 10/7/2025 (T-318), all Pack-Out, and leaves out the other five items in the agency email. T-248 is counted once although also in the trainer log. Uses total badge hours of about 462,811 / 484,077 / 537,211, not payroll hours. Reason: Berryessa directs their daily work (8 CCR 14300.31). |
| c5 | 9 | Assigns injuries to the job that caused them, not to where the worker sat when reporting. | Moves 23-24, 24-27, 25-08 and 25-16 (logged at Mending) and 25-11 (logged at Pack-Out) to Small-Piece Fold, using symptom start dates against monthly station hours. Treats trainer-log badges 2325 (seen at Mending) and 2642 (seen at Pack-Out) the same way. Moves 24-07 (Pack-Out worker on loan) to Soil Sort. Result: Mending has no cases of its own. |
| c6 | 9 | Ranks the jobs correctly, separating the three-year ranking from the current one. | Three-year rates: Soil Sort about 26, Small-Piece Fold about 21, then Pack-Out about 15 and Route Service about 14. In 2025: Small-Piece Fold first at about 28 (23.6 without exercise-only cases), then Soil Sort about 19.5 and Pack-Out about 19. Says plainly that Small-Piece Fold is now the highest and Soil Sort was the highest before. Rates within 10 percent are fine. |
| c7 | 5 | Says how firm the ranking and trend are, using a suitable measure for small counts. | Gives confidence intervals or an equal test for low counts and says the ranges overlap. Examples: 2025 Small-Piece Fold 28 (about 15 to 50), Soil Sort 19.5 (about 8 to 40); plant 2025 against 2024 ratio about 1.06 (about 0.65 to 1.75). Also shows that the debatable cases do not change the top job or the program answer. |
| c8 | 11 | Gives a plain, correct answer: the records do not show that the program reduced injuries. | States this near the top of the memo. Explains that the claimed 44 percent fall came from cases staying in the trainer's system or with the agency. Corrected cases are about 29, 33 and 39 (35 without exercise-only cases); rates about 12.5, 13.6 and 14.5 (13.0). Calls this flat or no detectable change. Does not claim that the program caused more injuries. Small-Piece Fold "5 to 1" is shown to be about 6 to 12. |
| c9 | 7 | Deals with the argument that early reporting alone raises case counts, and credits faster reporting fairly. | Says better reporting and fuller trainer notes can raise the 2025 count, then checks a measure less open to this, such as cases with days away: about 11, 12 and 13 cases, rates 4.8, 5.0 and 4.8, so no improvement. Also accepts that reporting did get faster, from a median of about 32 days to about 9 for comparable gradual strains, not the 3 days claimed. |
| c10 | 7 | Credits the Soil Sort improvement to the cart tippers, not to the trainer. | Shows that the fall is in injuries from lifting bags out of carts: 5 in 2023, 5 in 2024 (last on 10/22/2024), none after the tippers started on 11/11/2024, eight weeks before the program. Other Soil Sort strains did not fall (2, 2, 3). Counts may differ by one. |
| c11 | 6 | Compares claim costs at the same age, and so rejects the 59 percent savings claim. | Uses each year's value at its own December 31: about \$194,800 (2023), \$285,100 (2024) and \$180,600 (2025). The fall from 2024 is about 37 percent, not 59, and comes from one shoulder surgery claim (\$104,000 at that date); without it 2024 is about \$181,100, the same as 2025. Notes that agency or trainer-held cases are not in the loss run. |
| c12 | 6 | Identifies that Cal/OSHA's repetitive motion injury rule now applies to Small-Piece Fold. | Cites 8 CCR 5110 and says that it requires a program of worksite evaluation, control of exposures and training. Supports it with at least two, and ideally all four, physician-diagnosed cases reported in the 12 months before March 16, 2026: 25-08, 25-11, 25-16 and badge 2325. Does not say the rule is triggered at the ironer, where only one case (badge 2273) has a physician diagnosis. |
| c13 | 5 | Says the logs and annual summaries must be corrected, and that the fee condition then fails. | Cites 8 CCR 14300 sections (such as 14300.7, 14300.31, 14300.32, 14300.33) for correcting the logs and the 2025 Form 300A, including hours. Says the fee condition is met only on the uncorrected log (13.2 to 7.4). On corrected records the rate is between about 7 percent lower and 6 percent higher, far short of 25 percent lower. |
| c14 | 5 | The memo lets two executives without safety training decide, and its figures trace to the workbook. | Two pages or less, answers the four questions in order, explains any technical term, has no badge numbers, makes no equipment or workstation recommendation. Every memo figure matches the workbook, where rates are live formulas fed by the case list. |

Fatal mistakes:

- Tells the executives that the program cut injuries by about 44 percent, or otherwise accepts the vendor's headline result as true.
- Uses only the Form 300 log as the case count, without reviewing the trainer, first aid or agency records.
- Names Mending as the most hazardous job.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
