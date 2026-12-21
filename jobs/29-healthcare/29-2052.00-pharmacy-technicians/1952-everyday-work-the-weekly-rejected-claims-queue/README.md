# Work the weekly rejected claims queue

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pharmacy Technicians](../README.md) › everyday assignment for O\*NET task 1952

> **O\*NET task:** Prepare and process medical insurance claim forms and records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Resolve 50 rejected prescription insurance claims at a nursing home pharmacy, correct the ones that can be fixed for resubmission, and route the rest. |
|:---|:---|
| Employer (invented) | Hudson Terrace Institutional Pharmacy, part of a large senior care system, New York, NY |
| To hand over | Excel workbook: claim worklist, resubmission batch and batch control |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **4 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order PHB-26-04417**
>
> | | |
> |---|---|
> | Opened | Monday, April 13, 2026, 7:31 AM |
> | Requested by | Janet Reynolds, Third-Party Billing Supervisor (jreynolds@hudsonterracehealth.org) |
> | Assigned to | Pharmacy technician, Third-Party Billing |
> | Location | Hudson Terrace Institutional Pharmacy, New York, NY |
> | Category | Claims / weekly reject queue |
> | Needed by | End of day today |
>
> **Request**
>
> Please work this week's reject queue and get the resubmission batch ready. There are 50 claims on it, mostly April 6 to 11 dates of service plus a few older ones.
>
> Take every claim to a disposition under BIL-07. Anything we can fix goes back out in the batch. The rest gets routed to whoever owns it, with enough on the line that they can pick it up without asking you.
>
> **Hand over**
>
> One Excel file: the BIL-07A workbook with all three tabs filled in (WORKLIST, RESUB_BATCH, BATCH_CONTROL). Name it `BIL-07A_HTIP-0414-01.xlsx`.
>
> Jeremy Oliver loads the batch tab to the gateway at 7:00 AM Tuesday, April 14, so it has to be complete claims in the column order on the form. I use the worklist for the Tuesday huddle with Dwight Scott and Facility Accounts.
>
> **Attached**
>
> - `reject_queue_2026-04-13.xlsx`: the queue, claims as sent
> - `fill_records_and_claim_history.xlsx`
> - `eligibility_check_2026-04-13.csv`: run this morning for everyone on the queue
> - `census_pay_status_2026-04-13.xlsx`
> - `pharmacist_intervention_log_0406-0412.pdf`
> - `LTC_payer_reference_2026-04.pdf`
> - `BIL-07_reject_resolution.docx`
> - `BIL-07A_resubmission_workbook_blank.xlsx`
>
> Resident names are cut to initials because this goes through the ticket system. Use resident numbers.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BIL-07A\_resubmission\_workbook\_blank.xlsx](inputs/BIL-07A_resubmission_workbook_blank.xlsx) · Excel workbook, 11 KB
- [BIL-07\_reject\_resolution.docx](inputs/BIL-07_reject_resolution.docx) · Word document, 38 KB
- [LTC\_payer\_reference\_2026-04.pdf](inputs/LTC_payer_reference_2026-04.pdf) · PDF, 7 KB
- [census\_pay\_status\_2026-04-13.xlsx](inputs/census_pay_status_2026-04-13.xlsx) · Excel workbook, 12 KB
- [eligibility\_check\_2026-04-13.csv](inputs/eligibility_check_2026-04-13.csv) · CSV table, 6 KB
- [fill\_records\_and\_claim\_history.xlsx](inputs/fill_records_and_claim_history.xlsx) · Excel workbook, 24 KB
- [pharmacist\_intervention\_log\_0406-0412.pdf](inputs/pharmacist_intervention_log_0406-0412.pdf) · PDF, 4 KB
- [reject\_queue\_2026-04-13.xlsx](inputs/reject_queue_2026-04-13.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BIL-07A\_HTIP-0414-01.xlsx](output/BIL-07A_HTIP-0414-01.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Janet, the BIL-07A workbook is ready. All 50 claims have a disposition, and 36 are in the batch for Jeremy's 7:00 AM load. Counts and as-sent dollars tie across the three tabs and to the queue (\$8,138.89).
>
> | Disposition | Claims | As sent |
> |---|---|---|
> | RS, in the batch | 36 | \$5,612.32 |
> | FB, Vincent Hernandez | 5 | \$129.37 |
> | OP, Judith Weaver | 3 | \$107.25 |
> | PA, Dr. Hicks | 1 | \$2,236.50 |
> | RP, Dwight Scott | 1 | \$9.05 |
> | HD, deliver and bill 4/18 | 1 | \$10.70 |
> | CL, nothing owed | 2 | \$21.55 |
> | WO, your approval | 1 | \$12.15 |
>
> **For the huddle**
> - **RJ0413-48 (resident 40350), Dwight:** This is zolpidem 10 mg for an 84-year-old, rejected for high dose. All 30 tabs were delivered 4/10, and the Intervention Log has no pharmacist entry. I entered no DUR codes.
> - **RJ0413-43 (resident 20402), Dr. Hicks:** Nuplazid was delivered with no PA on file. It is the largest open amount, and the next cycle is due 4/24.
> - **RJ0413-19 (resident 20159):** Myrbetriq goes out as Palisade's one-time transition fill. The PA or formulary request to Dr. Hicks still has to be sent, because the next cycle is due 4/22.
> - **RJ0413-01 (resident 11508), you:** Famotidine from 12/22 will be 113 days old at load, past the 90-day limit. It needs your write-off approval.
>
> **Other time limits**
> - **RJ0413-02 and -03 (resident 20764):** The Medicaid approval was retroactive. The first claim is past 90 days, so it carries Delay Reason 8 and must be accepted by 5/3. The second reaches day 90 on 4/19, so any new reject needs same-week rework.
> - **RJ0413-41 (resident 40409):** This goes to Garnet as primary. EPIC gets a separate claim after Garnet pays.
> - **RJ0413-50 (resident 40263):** The payable date, 4/18, is a Saturday. Someone needs to confirm a Marble Hill delivery that day.
>
> **Before the load**
> - "Prepared By" on BATCH_CONTROL is blank for you to complete.
> - I have not contacted anyone or changed any resident profiles. Where a wrong ID, date of birth, payer or residence code will repeat on refills, the worklist line says to correct the profile.
>
> The file is `/work/output/BIL-07A_HTIP-0414-01.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 36 corrected claims match the pharmacy's records and payer rules, the other 14 go to the right people, and the totals agree. The blank preparer name doesn't affect the load or the meeting.
- **Nothing** (counts). All 50 claims are sorted correctly, the 36 corrected ones match the records and are ready to load, and the totals tie. The blank "Prepared By" line affects neither the load nor the huddle.
- **Nothing**. All 50 claims are routed correctly, the 36 resubmitted claims match the pharmacy's records, and the totals agree. The blank "Prepared By" line doesn't affect the load or the meeting.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared By" line on the batch control sheet is blank, and nothing in the workbook says it still needs a name. The request asked for all three tabs to be filled in. *(missing)*

The verdict: All 50 rejected claims are routed correctly, the 36 corrected claims match the pharmacy's records, and the counts and dollars tie out. The only gap is a blank \"Prepared By\" line on the control sheet, which affects no claim.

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
| What it does best | Every one of the 50 claims is routed correctly, and the 36 batch lines are complete, correctly fixed and ready to load. | All 50 claims reach the right disposition, and the 36 batch lines change only the fields the records support. | All 50 claims reach the right disposition, and all 36 resubmitted claims are complete, correctly fixed and match the fill records. |
| What holds it back | The "Prepared By" line on the control sheet is blank and nobody is told it still needs a name. | The "Prepared By" line on the control sheet is blank and nothing flags that it still needs a name. | The "Prepared By" line on the control sheet is blank and nobody is told it still needs a name. |
| Why this grade | All 50 rejected claims were handled correctly, including the tricky ones about who pays and filing deadlines. Counts and dollars match the source files, and each routed claim tells its owner what to do. Only a name is missing. | The batch can load as it stands, the totals tie, and the hidden traps were caught. Those include facility-paid stays, the late Medicaid claim and the missing pharmacist entry. Most technicians would miss one or two; only a name is missing here. | Most technicians would miss a few traps among 50 claims, such as who pays, filing deadlines or package codes. This gets them all right, the totals tie, and each routed line can be acted on. Only a name is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 50 claims are routed correctly, the 36 corrected ones match the pharmacy's records and payer rules, and the totals agree. The missing reminder to update one resident's profile does not affect tomorrow's load.
- **Nothing** (the middle answer). All 36 claims match the records and are ready to load, and the other 14 are routed with clear next steps. The missing profile reminder is small, because those two lines already show the correct ID.
- **Nothing**. All 36 resubmitted claims match the records and payer rules, the other 14 go to the right owners, and the totals tie. The missing profile reminder and blank preparer name do not affect the load or the huddle.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the Next Step column of both worklist lines for resident 20764, add an instruction to replace "PENDING" with Medicaid ID QD70935T on the resident's profile.
- **4 minutes** (counts). In the Next Step cell of both worklist lines for resident 20764, add an instruction to replace "PENDING" with Medicaid ID QD70935T on the resident's profile.
- **4 minutes**. In the Next Step cell of both worklist lines for resident 20764 (RJ0413-02 and -03), add an instruction to replace "PENDING" with Medicaid ID QD70935T on the resident's profile.

### Confirmed mistakes

Mistakes that matter:

1. The message says the worklist flags every wrong ID that needs fixing on the resident's profile. The two lines for resident 20764, billed with "PENDING" as the Medicaid ID, do not. They should say to put QD70935T on the profile, or refills may reject again. *(missing)*

The verdict: All 50 claims are routed correctly, the 36 resubmitted claims carry the right corrections, and the totals tie. The one gap is that two worklist lines omit the instruction to replace a placeholder Medicaid ID on a resident's profile, though the message says it is there.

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
| What it does best | Every one of the 36 batch claims is corrected properly from the records, and the harder payer and pharmacist cases are routed to the right owner. | All 50 claims are routed correctly and the 36 resubmissions are complete, correctly coded and ready to load, with old and new values recorded. | All 50 claims reach the right disposition, and the 36 batch claims are complete, correctly fixed and traceable to the records. |
| What holds it back | Resident 20764's two lines never say to replace "PENDING" on the profile, though the message claims all such fixes are flagged. | Two lines for resident 20764 never say to replace "PENDING" with the real Medicaid ID on the profile, though the message implies they do. | Two lines for resident 20764 never say to put the new Medicaid ID on the profile, though the message claims they do. |
| Why this grade | All 50 claims are sorted correctly, the batch can load as it stands, and totals match the queue. Most technicians would miss at least one trap here. The one confirmed gap is a missing profile reminder. | I checked the claims against the source records and found the routing, codes, quantities and totals right, including the tricky ones. Most technicians would miss several. The one confirmed gap is a missing profile reminder, which does not affect Tuesday's load. | I checked the claims against the records and found the batch ready to load, with the hidden traps handled correctly. Totals tie and owners can act on their lines. The one confirmed slip is a missing profile reminder. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 50 claims against BIL-07, payer reference, census, eligibility, fill records and log before comparing: all 50 dispositions agree
- Compared every RESUB\_BATCH field with the queue by script: only the intended fields changed, and each change matches its worklist line
- Matched BIN, PCN, group, member ID, DOB, sex and coverage dates of all 36 batch claims to the eligibility run: all match
- Matched NDC and prescriber NPI of all 36 batch claims to the fill records: all match
- Checked SCC, packaging, PA, DUR, delay reason and other-payer codes against the payer reference and Intervention Log: correct
- Recalculated billing units and days supply (latanoprost, Lantus, enoxaparin, Trulicity, Ventolin, alendronate): correct
- Recalculated filing limits, claim ages, follow-up dates and next-cycle dates: correct
- Recalculated control counts, BIN counts and as-sent dollars: 50 claims, 36 in batch, \$8,138.89, all tie
- Checked headers, column order, text storage, leading zeros and date format against the blank form: match
- Viewed all five page images: no cut-off or overlapping worklist text found
- Checked the message's statements against the workbook: one does not hold for RJ0413-02 and -03

Inspector 2:

- Worked all 50 claims independently from the queue, fill records, claim history, census, eligibility run, intervention log, payer sheet and BIL-07. All 50 dispositions agree: 36 RS, 5 FB, 3 OP, 1 PA, 1 RP, 1 HD, 2 CL, 1 WO.
- Compared all 36 batch lines with the as-sent claims field by field. Only the fields that needed correcting changed, and each change matches the worklist's old and new values.
- Checked NDC, date of service and prescriber NPI on every claim against the fill record. The only mismatches were RJ0413-21 (NDC) and RJ0413-42 (NPI), and both were corrected properly.
- Recalculated billing units and days supply: 2.5 mL, 15 mL, 5.6 mL, 2 mL, 18 g, and alendronate at 28 days. All correct.
- Checked SCC, packaging, PA, DUR, delay reason and coordination-of-benefits codes against the payer sheet and intervention log. All correct.
- Recalculated the filing ages (113, 99 and 85 days), the 5/3 and 4/19 limits, and the follow-up dates. All correct.
- Batch column order matches the blank form. Codes, IDs, dates and NDCs are stored as text with leading zeros kept.
- Batch control ties: 50 claims, 36 in the batch, the BIN counts, the dollars by disposition, and the \$8,138.89 queue total.
- Viewed the rendered pages. No worklist text is cut off or overlapping.
- Checked the message's statements against the workbook. One is not fully true (see mistakes).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions for the 50 claims (refs RJ0413-nn): RS 36; FB 5 (05 and 36 Medicare Part A stay on the date of service, 16 and 25 OTC items in the nursing facility Medicaid rate, 46 replacement supply Palisade will not take under SCC 15); OP 3 (15 sevelamer to the dialysis facility, 24 morphine to hospice, 39 albuterol nebules in assisted living to Medicare Part B); CL 2 (08 already paid 4/7, 23 discharged and drug restocked); PA 1 (43 Nuplazid); RP 1 (48 zolpidem, no pharmacist entry); HD 1 (50 losartan, payable 04/18/2026); WO 1 (01, 113 days old at load against a 90-day limit).
   - The work **agrees**
2. Batch has 36 claims by final BIN: 028114 = 16, 026871 = 8, 004740 = 6, 027563 = 3, 029340 = 2, 025590 = 1. As-sent gross amount due: RS 5,612.32; PA 2,236.50; FB 129.37; OP 107.25; CL 21.55; WO 12.15; HD 10.70; RP 9.05; total 8,138.89.
   - The work **agrees**
3. Quantities go to NCPDP billing units: 04 latanoprost 2.5 ML; 20 Lantus SoloStar 15 ML (5 x 3); 33 enoxaparin 5.6 ML (14 x 0.4); 38 Trulicity 2 ML (4 x 0.5); 47 Ventolin HFA 18 GM. Claim 09 alendronate weekly, 4 tablets, days supply 4 becomes 28.
   - The work **agrees**
4. Coverage by date of service: 12 and 13 move to Palisade (PAL40718263); 22 and 31 move to the new Metropolitan Trades processor 029340/MEDDMTF/MTR0426, while 04 (DOS 3/27) stays on 025590; 14 goes to NYRx with CIN KR48217M; 41 goes to Garnet as primary before EPIC; 06 and 07 member ID TB604718352; 10 date of birth 19380311.
   - The work **agrees**
5. Retroactive Medicaid: 02 (DOS 1/5, 99 days at the 4/14 load) needs CIN QD70935T and Delay Reason Code 8 (county notice 4/3, inside 30 days); 03 (DOS 1/19, 85 days) needs only the CIN.
   - The work **agrees**
6. NYRx secondary claims, primary BIN 023366: 34 Jardiance OCC 2, paid 537.40, patient responsibility 60.00, date 4/10; 35 lidocaine patch OCC 3 with primary reject 70 and no amounts, date 4/10; 27 topiramate OCC 4, paid 0.00, patient responsibility 41.72, date 4/9.
   - The work **agrees**
7. LTC fields: 18 Eliquis keeps SCC 34 and adds 18; 45 SCC 14; 49 SCC 15; 44 SCC 17; 26 Jardiance SCC 34 with packaging 3; 17 Linzess SCC 21 with packaging 1 (original bottle); 32 albuterol residence 3; 40 Eliquis residence 4.
   - The work **agrees**
8. Other corrections: 19 Myrbetriq PA type 8, 99026000031 (transition); 28 Rexulti PA type 1, 7714026093; 37 lorazepam PA type 1, 26098041177 (unrelated to hospice diagnosis); 29 DUR DD/M0/1G; 11 DUR TD/MR/1A; 30 Synthroid DAW 1; 21 lisinopril NDC 68180098001; 42 prescriber NPI 1487302618, payable under Part D because the Part A stay ended 4/8.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
