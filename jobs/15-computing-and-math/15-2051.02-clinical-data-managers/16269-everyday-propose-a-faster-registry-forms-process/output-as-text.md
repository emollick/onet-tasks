# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Forms\_Processing\_Proposal\_OPS-2264.docx

[Open the file](output/Forms_Processing_Proposal_OPS-2264.docx) · Word document, 348 KB

Process improvement proposal for decision by Vikram, Wednesday, May 20, 2026. Sponsor: Tiffany Lockhart, Director of Operations. Process owner: Hector Ward, Clinical Data Manager. Dated May 18, 2026.

#### 1. The decision

**Forms are slow because they wait, not because the work is slow.** In Q1 a form with no query took 15.4 working days to go from received to clean. All staff time on an average form comes to about 21 minutes. Only **40%** of forms were clean within 15 working days. Our agreement with the manufacturers (Schedule B) asks for **85%**, and we start reporting the figure for Q4.

**We recommend seven changes and no hire.** Two of them cost nothing, need no IT work and can start Thursday. Run on the Q1 forms, those two alone bring the figure to 87%. With the full plan it is 95%, and after the two new hospitals join on September 1 the data entry team would need about 55% of its hours, not 124%.

We ask Vikram to approve:

- the seven changes in section 4, and the rollout in section 8;

- **\$5,314** of one-time purchases and **\$660** a year, ordered by June 12 (limits: \$9,500 and \$6,000);

- a 30-day notice to both manufacturers, sent by May 22;

- **not** hiring a data entry associate now, with a review on November 2 against the triggers in section 6.

#### 2. How it works now

**Figure 1. Workflow today, with average waits from the Q1 log (3,704 forms)**

(picture: Current workflow: print and log, first entry, second entry, compare, review, clean, with a query loop. Longest waits are 8.9 days before first entry and 8.7 days for the hospital to answer.)

OPR is the operative form, PRO the patient questionnaire and FUP the follow-up form. Class A fields identify the patient, procedure and device or record an event; everything else is Class B. Signed-off paper is then scanned and filed, which does not delay sign-off.

**Where the time goes**

- **A standing queue: 8.9 days.** Between 480 and 680 forms waited for first entry all quarter. The three associates had 861 hours and the work needed 878, so the queue never shrinks. It is not growing much either. Clear it once and it stays cleared, if the work fits the hours.

- **Fixed days: 5.2 days.** Logging happens Tuesday and Thursday, comparison Friday and Monday, review Tuesday and Wednesday. Forms wait for the day to come round. Queries then wait for Thursday.

- **Queries we do not need.** 368 of 807 queries (46%) ask about a blank answer on a questionnaire. Of the 343 answered, 306 (89%) came back as not obtainable and 24 (7%) brought a correction. A form with a query takes 26.6 days. The agreement does not ask for these queries; our SOP does.

**Where the hours go**

- **Typing everything twice: 328 hours a quarter**, 37% of data entry time. Two thirds of the mismatches it finds are in Class B fields, and a third of all mismatches are only a difference in wording.

- **Printing what arrived as a PDF: about 85 hours.** 1,559 uploads were printed, stamped, logged by hand and later scanned back to PDF.

- **Unreadable faxes.** 32% of faxed operative forms needed a query because something, usually the implant sticker, could not be read. For uploads it is 4%.

- **Juan and Hector are full too.** The work takes 111% of the time Juan has set aside for forms and 102% of Hector's. A data entry hire does nothing for either.

#### 3. How it should work

**Figure 2. Proposed workflow, with the longest wait we plan for at each step (working days)**

(picture: Proposed workflow: uploads log themselves, tablets go straight to review, first entry within 2 days, verify, settle and review one day each, queries in REDCap.)

Uploads log themselves in REDCap, and tablet questionnaires skip data entry. A second person keys only the fields that need it. Juan and Hector work every day instead of on fixed days. Hospital answer time is left at 8.7 days; faster answers would be a bonus.

**Table 1. Turnaround, re-run on the Q1 forms**

|                                                  | **Today** | **Hire only** | **Two free changes** | **Full plan** |
|--------------------------------------------------|-----------|---------------|----------------------|---------------|
| **Clean within 15 working days (standard: 85%)** | 40.2%     | 83.8%         | 87.3%                | **95.3%**     |
| **Average working days, received to clean**      | 17.7      | 10.1          | 13.8                 | **6.2**       |

"Hire only" assumes first entry within two days of receipt and that Juan and Hector keep up, which at today's loads they would not. 87% leaves little room, so the free changes are the start and not the finish.

#### 4. The changes we recommend

Hours are per quarter at the volume we expect after September 1 (about 4,500 forms), each counted after the ones above it. They are staff time freed, not cash.

| **Change**                                                                                                                                      | **Saves**                                                     | **Costs**                                           | **Data quality**                                                                                                                                                                   |
|-------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|-----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Work every day. Log, compare, review and send queries daily. Take the oldest form first; stop waiting for full batches of 25.               | About 3 days a form. No hours.                                | Nothing                                             | Same checks, sooner.                                                                                                                                                               |
| 2\. Stop querying blank Class B answers on questionnaires. Record them as missing.                                                              | 86 hours. About 435 fewer queries.                            | Nothing                                             | We lose about 24 recovered answers a quarter, out of 50,000. Schedule B.4 allows it. We report blanks by hospital instead. **A blank time point is Class A and is still queried.** |
| 3\. Second entry of chosen fields only (Jack, option 1): all Class A fields, plus knee flexion and extension on the FUP.                        | 379 hours, after 17 hours for the accuracy check in section 7 | 24 of Jack's hours; one day with no new first entry | Class A protected as now. Class B slips a little but stays inside the limit (section 7).                                                                                           |
| 4\. Queries inside REDCap (option 2). Juan also takes the first check of questionnaires; Hector still signs off.                                | 41 hours; Hector's load falls from 124% to 77%                | 8 of Jack's hours                                   | Better audit trail, no retyping. Works for 11 of 14 hospitals; S04, S09 and S11 have no login and stay on PDF.                                                                     |
| 5\. SendSafe straight into REDCap (option 3), and six fax or courier hospitals move to SendSafe: S02, S03, S08, S13 and S14 now, S04 from July. | 176 hours                                                     | 12 of Jack's hours. Logins are free.                | Far fewer unreadable stickers. S06, S09 and S11 stay as they are for now.                                                                                                          |
| 6\. Questionnaires on a tablet (option 4) at the nine current hospitals that said yes, plus S15 and S16.                                        | 112 hours                                                     | \$4,672 once, \$660 a year; 40 of Jack's hours      | No blanks and no keying errors on about 1,000 questionnaires a quarter.                                                                                                            |
| 7\. Scan implant barcodes (option 5), three scanners.                                                                                           | 66 hours                                                      | \$642 once; 20 of Jack's hours                      | Reads REF and LOT, where most Class A errors are. Read 58 of 60 paper stickers, 54 of 60 PDFs, but only 4 of 60 faxes, so it needs change 5 first.                                 |

Together they free about **859 hours a quarter**: 597 for data entry, 205 for Juan and 57 for Hector. Jack's 104 hours fit his 8 a week by September 4, with his week away left clear and 24 hours spare before Q4. Changes 6 and 7 go last because neither the 85% nor the hiring answer depends on them.

**The order:** 11 tablets at \$349, 11 stands at \$68, three scanners at \$214 and \$85 delivery come to \$5,314. Eleven device licenses at \$60 are the \$660 a year. The first-year total, \$5,974, leaves \$3,526 of the \$9,500 unspent.

#### 5. The options we would turn down

| **Option**                        | **Cost**                            | **Why not**                                                                                                                                                                                                                        |
|-----------------------------------|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ScribeLane Capture**            | \$16,800 once, \$9,600 a year       | Over both limits. Reads mixed codes such as lot numbers at 91%, or about 900 errors per 10,000 against a limit of 10, so a second person would still key every Class A field. Takes 10 to 12 weeks to set up.                      |
| **Passaic Data Keying**           | \$2,200 once, about \$21,700 a year | Over the yearly limit even at its minimum charge of \$15,000. It would take all second entry off us (399 hours a quarter), but change 3 frees most of that at no charge. Adds up to 3 working days and sends patient data outside. |
| **One more data entry associate** | \$61,400 a year                     | Ten times the yearly limit. Reaches 84%, not 85%, on its own. Takes about 10 weeks to reach full speed. Leaves Juan and Hector overloaded.                                                                                         |

#### 6. Do we need the hire?

**Not now, and not after September 1, if the plan goes ahead.** If nothing changes, we would need it: the two new hospitals bring 680 forms a quarter, and the team would be about 206 hours short.

**Table 2. Hours needed as a share of hours available**

|                           | **Q1 2026** | **After Sept 1, no change** | **After Sept 1, hire only** | **After Sept 1, no tablets or barcodes** | **After Sept 1, full plan** |
|---------------------------|-------------|-----------------------------|-----------------------------|------------------------------------------|-----------------------------|
| **Data entry associates** | 102%        | 124%                        | 89%                         | 72%                                      | 55%                         |
| **Juan**                  | 111%        | 134%                        | 134%                        | 69%                                      | 59%                         |
| **Hector**                | 102%        | 124%                        | 124%                        | 77%                                      | 77%                         |

We tested the weak points with tablets and barcodes left out. Data entry load is 79% with 10% more forms than expected, 84% with Emma out for four weeks, and 79% if the shorter second entry takes 50% longer than in the trial. If Jack's work stopped after change 3, it would be 93%: enough, but tight.

**Reopen the hire if, after October 1,** data entry load is above 90% for a month, or more than four days of forms wait for first entry four weeks running, or volume heads past about 5,600 forms a quarter. That is about three more hospitals the size of the two joining. We will check all three on November 2.

#### 7. Staying inside Schedule B

**Table 3. Errors per 10,000 fields if a field is typed only once (Q1 mismatch counts)**

| **Form**                | **Class A (limit 10)** | **Class B (limit 50)**                         | **So we will**                             |
|-------------------------|------------------------|------------------------------------------------|--------------------------------------------|
| **Operative (OPR)**     | 189                    | 33                                             | Verify Class A, enter Class B once         |
| **Questionnaire (PRO)** | 37                     | 16                                             | Verify Class A, enter Class B once         |
| **Follow-up (FUP)**     | 13                     | **63**; 20 with flexion and extension verified | Verify Class A, plus flexion and extension |

- **What we give up.** About 200 wrong Class B values a quarter, roughly 22 per 10,000, would no longer be caught by second entry. That is inside the limit. OPR is closest; if its checked rate passes 40, we add its worst fields back to the second entry at no extra build time.

- **Notice (B.6).** Changes 3, 5, 6 and 7 touch how Class A fields are entered or verified, so one letter covers them all. Sent May 22, it allows a start from June 22. Changes 1, 2 and 4 need no notice.

- **Quarterly accuracy check (B.3(d)).** The agreement requires at least 100 signed-off forms to be checked against source each quarter. Our SOP has no such step. The plan adds it, with extra Class A checks, because on a sample of 100 a single error can put a form type over the limit.

- **The 85% standard (B.5)** has applied since July 2024; only the reporting starts with Q4. Two missed quarters in a row cost 5% of the second quarter's fee.

#### 8. Rollout

| **Date (2026)**     | **What happens**                                                                                                                                                                 | **Who**                                        |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| **Wed May 20**      | Approve the plan and the spending                                                                                                                                                | Vikram                                         |
| **Thu May 21**      | Changes 1 and 2 start under a signed temporary instruction, since SOP v3.2 says otherwise. Close open blank-answer queries as missing, after checking none is a blank time point | Tiffany signs; Hector, Juan and the associates |
| **Fri May 22**      | 30-day notice to Corvane and Halden                                                                                                                                              | Tiffany                                        |
| **By Fri May 29**   | SendSafe logins to S02, S03, S13 and S14; call S08, which has SendSafe but still faxes. S04 follows on July 1                                                                    | Adam; Jack creates logins                      |
| **By Fri June 12**  | Order 11 tablets, stands and licenses, and 3 scanners. The quote lapses June 20, before the June 30 limit, and is for 10 tablets; we need 11 because S07's is on loan            | Jack; Tiffany approves                         |
| **June 1 to 18**    | Build and test the second-entry ("verify") forms. Time Otis on them                                                                                                              | Jack, Hector, Otis                             |
| **Mon June 22**     | Merge day: no new first entry, all pairs entered, compared and merged. Double entry off                                                                                          | Juan, associates, Jack                         |
| **Tue June 23**     | **Change 3 live.** Freed hours go to the queue                                                                                                                                   | Associates                                     |
| **Mon June 29**     | **Change 4 live.** Juan starts first check of questionnaires                                                                                                                     | Jack, Juan, Hector                             |
| **Mon July 20**     | **Change 5 live** (Jack is away the week of July 6)                                                                                                                              | Jack, associates                               |
| **By Fri Aug 7**    | Queue down to two days of forms. First accuracy check on forms entered since June 23                                                                                             | Associates; Hector                             |
| **Mon Aug 24**      | **Change 6 live** at S01, S02, S03, S05, S07, S08, S10, S12 and S13. S07 returns the borrowed tablet                                                                             | Jack, Adam                                     |
| **Tue Sept 1**      | S15 and S16 join with SendSafe, REDCap logins and tablets in place                                                                                                               | Adam, Jack                                     |
| **Tue Sept 8**      | **Change 7 live**                                                                                                                                                                | Jack, Emma, Otis, Nathan                       |
| **Thu Oct 1**       | Q4, the first reported quarter, begins. SOP rewrite in force by now                                                                                                              | Hector; Tiffany approves                       |
| **Mon Nov 2**       | Review of results and of the hire                                                                                                                                                | Hector, Tiffany, Vikram                        |
| **By Jan 30, 2027** | Q4 turnaround report to the manufacturers                                                                                                                                        | Hector, Tiffany                                |

**Figure 3. Forms waiting for first entry, expected at the end of each week**

(picture: Forecast of the queue: 500 on May 12, about 630 by June 19, down to two days of forms in the week of August 3.)

The queue will get a little longer before change 3 goes live, because hours are short and there are two holidays. It should be down to two days of forms in the week of August 3. Until then the free changes hold turnaround: a form that waits 10 days for first entry is still clean by day 13 if it has no query.

#### 9. How we will know it is working

Hector sends Tiffany these figures every Monday. The accuracy rates follow each quarterly check.

| **Measure**                                                          | **Q1 2026**                | **Target**                                         | **If we miss it**                                               |
|----------------------------------------------------------------------|----------------------------|----------------------------------------------------|-----------------------------------------------------------------|
| **Forms clean within 15 working days, by week received**             | 40%                        | 85% from forms received in July; 90% or more in Q4 | Two weeks under 85%: find the slow step and tell Tiffany        |
| **Forms waiting for first entry**                                    | 480 to 680                 | About 150 (two days) by August 7                   | Still over 300 on August 7: move all spare hours to first entry |
| **Logged, compared, reviewed and queried within 1 working day each** | 0.7, 2.5, 2.0 and 1.6 days | 1 day or less from May 21                          | Same week: Hector rebalances the day                            |
| **Data entry load**                                                  | 102%                       | Under 80% after September 1                        | Over 90% for a month: reopen the hire                           |
| **Errors per 10,000 fields, checked against source**                 | No record found            | Class A 10 or less; Class B 50 or less             | Class B over 40 on any form: verify its worst fields again      |
| **Uploads as a share of forms**                                      | 42%                        | 75% by October 1                                   | Adam calls the hospitals still faxing                           |
| **Questionnaires done on tablet at host hospitals**                  | 48% at S07 in the pilot    | 45% or more by October 31                          | Under 25% at a hospital: move its tablet                        |

**What we are least sure of.** Four things have not been timed: handling a query in REDCap, settling differences without a merge, checking a direct upload, and Hector's batch sign-off. If Juan saves no time on the first two, his load would be 113% (no tablets or barcodes). The fallback is to have an associate who did not key the form do the first check of questionnaires, which brings him to 86%. We will time all four in the first two weeks. Tablet hours are also uncertain: paper forms at S07 did not fall during the pilot, so some tablet questionnaires may be extra ones. The assumptions are in the workbook and can be changed there.

## Forms\_Processing\_Workbook\_OPS-2264.xlsx

[Open the file](output/Forms_Processing_Workbook_OPS-2264.xlsx) · Excel workbook, 1.6 MB

**Sheet: Summary**

| Forms processing: results |   |   |   |   |   |
|---|---|---|---|---|---|
| Ticket OPS-2264. Every figure on this sheet is a live formula. Change an input on the Inputs sheet and it updates. |   |   |   |   |   |
| Schedule B turnaround, re-run on the Q1 forms | Today | Hire only | Changes 1 and 2: new days, no blank queries | Full plan |   |
| Share clean within 15 working days (standard 85%) | 0.402 | 0.8383 | 0.8734 | 0.9533 |   |
| Average working days, received to clean | 17.6836 | 10.0703 | 13.7629 | 6.1532 |   |
| Hours needed against hours available | Q1 2026 | After Sept 1, no change | After Sept 1, hire only | After Sept 1, plan without tablets or barcodes | After Sept 1, full plan |
| Data entry: hours needed | 878.14 | 1067.4 | 1067.4 | 623.73 | 470.516 |
| Data entry: hours available | 861 | 861 | 1203 | 861 | 861 |
| Data entry: load | 1.0199 | 1.2397 | 0.8873 | 0.7244 | 0.5465 |
| Juan: load | 1.1069 | 1.3442 | 1.3442 | 0.6872 | 0.5949 |
| Hector: load | 1.0179 | 1.2366 | 1.2366 | 0.7663 | 0.7663 |
| Forms per quarter | 3704 | 4515 | 4515 | 4515 | 4515 |
| Stress tests after Sept 1 (data entry load) | Load | Spare hours a quarter |   |   |   |
| Full plan, 10% more forms than expected | 0.5991 | 345.165 |   |   |   |
| No tablets, no barcodes, 10% more forms | 0.7949 | 176.63 |   |   |   |
| Only changes 1 to 3 delivered (Jack stops after the verify forms) | 0.9256 | 64.051 |   |   |   |
| No tablets or barcodes, and Emma out for 4 weeks | 0.8417 | 117.27 |   |   |   |
| No tablets or barcodes, verify 50% slower than the trial | 0.7891 | 181.608 |   |   |   |
| Class B error rate on one entry (per 10,000 fields) | Rate | Limit |   |   |   |
| OPR | 33.4329 | 50 |   |   |   |
| PRO | 16.0256 | 50 |   |   |   |
| FUP, flexion and extension on one entry | 63.0397 | 50 |   |   |   |
| FUP, flexion and extension still entered twice | 19.8618 | 50 |   |   |   |
| Money | Plan | Limit | Left |   |   |
| One-time | 5314 | 9500 | 4186 |   |   |
| Extra per year | 660 | 6000 | 5340 |   |   |
| Jack's hours planned, and spare before September 28 | 104 |   | 24 |   |   |
| Queue at first entry down to two days, week starting | 2026-08-03 |   |   |   |   |
| Forms a quarter the associates can handle at 90% load, without tablets or barcodes | 5609.28 |   |   |   |   |
| Sheet | What is on it |   |   |   |   |
| Inputs | Every number the model uses, with its source. Start here to change something. |   |   |   |   |
| Turnaround | Waits by step today, and the 15-day result for six scenarios |   |   |   |   |
| Hours | Hours by step and person for 21 scenarios; last column is yours to edit |   |   |   |   |
| Volumes | Forms by hospital and channel, SendSafe switching, tablets, query rates |   |   |   |   |
| Quality | Error rates by form and field class against Schedule B |   |   |   |   |
| Options | Cost, saving, quality and limit test for every option |   |   |   |   |
| Backlog / Jack hours / Budget | The rollout numbers behind the dates |   |   |   |   |
| Notes | Data checks and judgment calls |   |   |   |   |
| Data sheets and Log | Your files, with calculated waits added to the log |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow = taken from your files (measured or quoted). Orange = our assumption, not measured. Both can be overwritten. |   |   |   |
| Item | Value | Unit | Source or reason |
| Minutes per form today (total minutes / total forms in the time study) |   |   |   |
| Print, stamp and log | 2.0458 | min/form | Time study, March 9-20 |
| First entry, OPR | 9.1569 | min/form | Time study, March 9-20 |
| First entry, PRO | 4.6114 | min/form | Time study, March 9-20 |
| First entry, FUP | 4.481 | min/form | Time study, March 9-20 |
| Second entry, all fields, OPR | 8.6308 | min/form | Time study, March 9-20 |
| Second entry, all fields, PRO | 4.4591 | min/form | Time study, March 9-20 |
| Second entry, all fields, FUP | 3.989 | min/form | Time study, March 9-20 |
| Scan and file | 1.2125 | min/form | Time study, March 9-20 |
| Compare and settle mismatches, OPR | 3.6107 | min/form | Time study, March 9-20 |
| Compare and settle mismatches, PRO | 1.8292 | min/form | Time study, March 9-20 |
| Compare and settle mismatches, FUP | 2.2459 | min/form | Time study, March 9-20 |
| Data manager review and sign-off, OPR | 2.52 | min/form | Time study, March 9-20. The second look at an answered query was not timed separately. |
| Data manager review and sign-off, PRO | 1.7292 | min/form | Time study, March 9-20. The second look at an answered query was not timed separately. |
| Data manager review and sign-off, FUP | 2.1959 | min/form | Time study, March 9-20. The second look at an answered query was not timed separately. |
| Write and email one query PDF | 6.0719 | min/query | Time study, March 9-20 |
| Enter one query answer and close | 5.7692 | min/query | Time study, March 9-20 |
| Minutes per form after the changes |   |   |   |
| Second entry, Class A fields only, OPR | 2.73 | min/form | Trial on a test copy, March 26-27, Emma and Nathan (100 forms of each type). Otis not yet timed. |
| Second entry, Class A fields only, PRO | 0.93 | min/form | Trial on a test copy, March 26-27, Emma and Nathan (100 forms of each type). Otis not yet timed. |
| Second entry, Class A fields only, FUP | 1.28 | min/form | Trial on a test copy, March 26-27, Emma and Nathan (100 forms of each type). Otis not yet timed. |
| Extra for flexion and extension on FUP | 0.3626 | min/form | Two fields at the full second entry rate per field (22 fields on the form). Not timed. |
| Check each direct upload (right form, right hospital, legible) | 0.25 | min/form | Not timed. Schedule B.7 needs a legibility check before an image replaces paper. |
| Handling time left per form at comparison | 0.5 | min/form | Not timed. Today it is about 1.4 min per form before any mismatch (Quality sheet). With one record there is nothing to merge, but we keep 0.5 to be careful. |
| Open one query inside REDCap | 2 | min/query | Not timed. Compare 6.1 min for the PDF today. |
| Check and close one query answered inside REDCap | 2 | min/query | Not timed. Compare 5.8 min today. |
| First entry minutes saved when a form's stickers scan | 2.1 | min/form | Jack's email: REF and LOT take 'a bit over 3' of the 9 minutes typed, 'just under 1' scanned. We use 3.1 less 1.0. |
| Verify minutes saved when stickers scan (REF and LOT need no second person) | 1.68 | min/form | REF and LOT are 8 of the 13 Class A fields. Share of fields, capped at 2 min. Not timed. Schedule B.3(b) accepts a successful barcode read as verification. |
| Hector, per questionnaire, once Juan does the first check | 0.4 | min/form | Not timed. Hector samples and signs off in batches; Juan takes over the full review minutes. |
| People and capacity (Q1 basis) |   |   |   |
| Working days in the quarter | 61 | days | Time study, Staff sheet |
| Productive hours per day at 1.0 FTE | 6 | hours | Time study, Staff sheet |
| Otis: FTE | 1 | FTE | Staff sheet |
| Otis: days out in the quarter | 5 | days | Staff sheet |
| Otis: loaded rate | 34 | \$/hour | Staff sheet |
| Emma: FTE | 1 | FTE | Staff sheet |
| Emma: days out in the quarter | 3 | days | Staff sheet |
| Emma: loaded rate | 34 | \$/hour | Staff sheet |
| Nathan: FTE | 0.5 | FTE | Staff sheet |
| Nathan: days out in the quarter | 2 | days | Staff sheet |
| Nathan: loaded rate | 31 | \$/hour | Staff sheet |
| Juan: share of time on forms | 0.8 |   | Staff sheet |
| Juan: days out in the quarter | 4 | days | Staff sheet |
| Juan: loaded rate | 46 | \$/hour | Staff sheet |
| Hector: share of time on forms | 0.35 |   | Staff sheet |
| Hector: days out in the quarter | 3 | days | Staff sheet |
| Hector: loaded rate | 71 | \$/hour | Staff sheet |
| Jack: loaded rate | 68 | \$/hour | Staff sheet |
| Data entry capacity | 861 | hours/quarter | Calculated |
| Juan capacity | 273.6 | hours/quarter | Calculated |
| Hector capacity | 121.8 | hours/quarter | Calculated |
| Capacity one new associate adds | 342 | hours/quarter | Calculated: 1.0 FTE, same days out as Otis and Emma on average |
| Data entry average loaded rate | 33.4 | \$/hour | Calculated |
| How forms arrive |   |   |   |
| Upload share at a hospital after it switches to SendSafe | 0.8 | of its forms | Hospitals that already upload send 92% that way in Q1. We use 80% for new switchers because S08 has SendSafe and still faxes. |
| Upload share at the two joining hospitals | 0.92 | of their forms | Site list says Upload; 92% is what upload hospitals did in Q1 (Volumes sheet). The rest is assumed to be fax. |
| S07 questionnaires done on the tablet in the pilot | 131 | forms | Jack's email. They are not in the Q1 log, so we add them back when planning ahead. |

… (27 more rows in the original file)

**Sheet: Turnaround**

| Turnaround: what each change does to the 15-working-day figure |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each scenario re-runs all 3,704 Q1 forms with shorter waits. Yellow cells are the longest wait allowed at each step; 99 = leave the Q1 wait as it was. |   |   |   |   |   |   |
| Longest wait allowed (working days) | Today | Hire only, first entry within 2 days of receipt | New days only | New days and no blank-answer queries (changes 1 and 2) | Queue cleared, days as today, no blank-answer queries | Full plan |
| Received to first entry | 99 | 2 | 99 | 99 | 2 | 2 |
| First to second entry | 99 | 99 | 1 | 1 | 99 | 1 |
| Second entry to comparison | 99 | 99 | 1 | 1 | 99 | 1 |
| Comparison to review | 99 | 99 | 1 | 1 | 99 | 1 |
| Stop querying blank Class B answers (1 = yes) | 0 | 0 | 0 | 1 | 1 | 1 |
| Review to query sent | 99 | 99 | 1 | 1 | 99 | 1 |
| Answer received to sign-off | 99 | 99 | 1 | 1 | 99 | 1 |
| Hospital answer time: left exactly as it was in Q1 in every scenario. |   |   |   |   |   |   |
| Result on the Q1 forms |   |   |   |   |   |   |
| Forms received (duplicates left out) | 3704 | 3704 | 3704 | 3704 | 3704 | 3704 |
| Clean within 15 working days | 1489 | 3105 | 2873 | 3235 | 3370 | 3531 |
| Share clean within 15 working days | 0.402 | 0.8383 | 0.7756 | 0.8734 | 0.9098 | 0.9533 |
| Meets the 85% standard? | No | No | No | Yes | Yes | Yes |
| Average working days, received to clean | 17.6836 | 10.0703 | 14.7157 | 13.7629 | 9.0259 | 6.1532 |
| Forms still with the hospital on April 30, counted as late | 60 | 60 | 60 | 35 | 35 | 35 |
| Check: today from the log itself (clean date within 15 days) | 0.402 |   |   |   |   |   |
| Where the days go today (Q1 average, working days) |   |   |   |   |   |   |
| Step | All forms | No query | With a query | Share of time, no query | Hands-on minutes, average form |   |
| Received to logged | 0.7435 | 0.7519 | 0.7175 | 0.0489 | 2.0458 |   |
| Waiting for first entry | 8.8658 | 8.8761 | 8.829 | 0.5772 | 5.6298 |   |
| First to second entry | 1.3053 | 1.3079 | 1.2962 | 0.0851 | 5.3207 |   |
| Second entry to comparison | 2.4806 | 2.466 | 2.5328 | 0.1604 | 2.3258 |   |
| Comparison to review | 1.9725 | 1.9748 | 1.9641 | 0.1284 | 2.0084 |   |
| Review to query sent |   |   | 1.5539 |   | 6.0719 |   |
| Waiting for the hospital |   |   | 8.6948 |   |   |   |
| Answer to sign-off |   |   | 1.076 |   | 5.7692 |   |
| Total of the step averages |   | 15.3767 | 26.6642 |   |   |   |
| Forms |   | 2897 | 807 |   |   |   |
| Share clean within 15 working days today |   | 0.5133 | 0.0025 |   |   |   |
| Average, received to clean (forms already clean) |   | 15.3756 | 26.6133 |   |   |   |
| How fast first entry has to be (full plan days, changing only the first wait) |   |   |   |   |   |   |
| To test this, change cell G6. Results when we ran it (typed in, not live): 2 days gives 95.3%, 4 days 92.8%, 6 days 90.4%, 8 days 89.4%. The plan holds 85% even if the queue clears late. |   |   |   |   |   |   |
| First entry waits by form type (batches of 25 fill at different speeds) |   |   |   |   |   |   |
| Form | Logged to first entry | Clean within 15 days |   |   |   |   |
| OPR | 8.1502 | 0.5059 |   |   |   |   |
| PRO | 8.7385 | 0.426 |   |   |   |   |
| FUP | 9.9987 | 0.2228 |   |   |   |   |
| Forms waiting for first entry at the end of selected days (received, not yet entered) |   |   |   |   |   |   |
| Date | Waiting | Queue in working days |   |   |   |   |
| 2026-01-20 | 506 | 8.3332 |   |   |   |   |
| 2026-02-03 | 520 | 8.5637 |   |   |   |   |
| 2026-02-17 | 664 | 10.9352 |   |   |   |   |
| 2026-03-03 | 594 | 9.7824 |   |   |   |   |
| 2026-03-17 | 613 | 10.0953 |   |   |   |   |
| 2026-03-31 | 575 | 9.4695 |   |   |   |   |
| May 12, 2026 (your ticket) | 500 | 8.2343 |   |   |   |   |

**Sheet: Hours**

| Hours per quarter: demand against capacity, by scenario |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = change switched on, 0 = off. Edit the switches in rows 5 to 18, or use the last column for your own scenario. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches | Q1 2026 as it was | After Sept 1, nothing changed | After Sept 1, hire only | Plan: changes 1 and 2, days and blank answers | + change 3: verify chosen fields | + change 4: queries in REDCap | + change 5: SendSafe into REDCap | + change 6: tablets | + change 7: barcodes = FULL PLAN | Alone: verify chosen fields | Alone: queries in REDCap | Alone: SendSafe into REDCap | Alone: tablets | Alone: barcodes | Alone: Passaic second entry |
| Two new hospitals, and S07 pilot forms added back | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Stop querying blank Class B answers | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Verify chosen fields instead of full second entry | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Quarterly accuracy check | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Queries inside REDCap | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Juan does first check of questionnaires | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| SendSafe into REDCap, six hospitals switched | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Tablets | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Barcodes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| Passaic does second entry | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| One more data entry associate | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Extra volume | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Data entry hours lost beyond Q1 level | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Verify slower than the trial | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Forms per quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OPR, courier | 224 | 224 | 224 | 224 | 224 | 224 | 115.968 | 115.968 | 115.968 | 224 | 224 | 115.968 | 224 | 224 | 224 |
| OPR, fax | 268 | 281.2 | 281.2 | 281.2 | 281.2 | 281.2 | 132.232 | 132.232 | 132.232 | 281.2 | 281.2 | 132.232 | 281.2 | 281.2 | 281.2 |
| OPR, upload | 360 | 511.8 | 511.8 | 511.8 | 511.8 | 511.8 | 768.8 | 768.8 | 768.8 | 511.8 | 511.8 | 768.8 | 511.8 | 511.8 | 511.8 |
| PRO, courier | 567 | 567 | 567 | 567 | 567 | 567 | 302.705 | 257.068 | 257.068 | 567 | 567 | 302.705 | 395.692 | 567 | 567 |
| PRO, fax | 625 | 655 | 655 | 655 | 655 | 655 | 289.495 | 224.189 | 224.189 | 655 | 655 | 289.495 | 476.495 | 655 | 655 |
| PRO, upload | 888 | 1364 | 1364 | 1364 | 1364 | 1364 | 1993.8 | 1106.17 | 1106.17 | 1364 | 1364 | 1993.8 | 715.238 | 1364 | 1364 |
| FUP, courier | 225 | 225 | 225 | 225 | 225 | 225 | 126.526 | 126.526 | 126.526 | 225 | 225 | 126.526 | 225 | 225 | 225 |
| FUP, fax | 236 | 247.2 | 247.2 | 247.2 | 247.2 | 247.2 | 104.674 | 104.674 | 104.674 | 247.2 | 247.2 | 104.674 | 247.2 | 247.2 | 247.2 |
| FUP, upload | 311 | 439.8 | 439.8 | 439.8 | 439.8 | 439.8 | 680.8 | 680.8 | 680.8 | 439.8 | 439.8 | 680.8 | 439.8 | 439.8 | 439.8 |
| PRO, on a tablet | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 998.575 | 998.575 | 0 | 0 | 0 | 998.575 | 0 | 0 |
| All forms | 3704 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 | 4515 |
| OPR forms handled | 852 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 | 1017 |
| PRO forms keyed | 2080 | 2586 | 2586 | 2586 | 2586 | 2586 | 2586 | 1587.42 | 1587.42 | 2586 | 2586 | 2586 | 1587.42 | 2586 | 2586 |
| FUP forms handled | 772 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 | 912 |
| Uploads | 1559 | 2315.6 | 2315.6 | 2315.6 | 2315.6 | 2315.6 | 3443.4 | 2555.77 | 2555.77 | 2315.6 | 2315.6 | 3443.4 | 1666.84 | 2315.6 | 2315.6 |
| Fax and courier | 2145 | 2199.4 | 2199.4 | 2199.4 | 2199.4 | 2199.4 | 1071.6 | 960.658 | 960.658 | 2199.4 | 2199.4 | 1071.6 | 1849.59 | 2199.4 | 2199.4 |
| Duplicate faxes logged and voided | 29 | 30.3973 | 30.3973 | 30.3973 | 30.3973 | 30.3973 | 13.5214 | 11.8439 | 11.8439 | 30.3973 | 30.3973 | 13.5214 | 25.8122 | 30.3973 | 30.3973 |
| OPR forms whose stickers scan | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 812.838 | 0 | 0 | 0 | 0 | 695.9 | 0 |
| Queries per quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Queries other than blank answers | 439 | 523.481 | 523.481 | 523.481 | 523.481 | 523.481 | 497.613 | 498.888 | 498.888 | 523.481 | 523.481 | 497.613 | 527.549 | 523.481 | 523.481 |
| Blank-answer queries sent | 368 | 457.523 | 457.523 | 22.8762 | 22.8762 | 22.8762 | 22.8762 | 14.0426 | 14.0426 | 457.523 | 457.523 | 457.523 | 280.852 | 457.523 | 457.523 |
| All queries | 807 | 981.005 | 981.005 | 546.358 | 546.358 | 546.358 | 520.49 | 512.93 | 512.93 | 981.005 | 981.005 | 955.137 | 808.401 | 981.005 | 981.005 |
| Data entry associates (Otis, Emma, Nathan), hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Print, stamp and log | 127.28 | 154.979 | 154.979 | 154.979 | 154.979 | 154.979 | 51.3456 | 43.8073 | 43.8073 | 154.979 | 154.979 | 51.3456 | 120.776 | 154.979 | 154.979 |
| First entry | 347.544 | 422.07 | 422.07 | 422.07 | 422.07 | 422.07 | 422.07 | 345.324 | 316.874 | 422.07 | 422.07 | 422.07 | 345.324 | 397.714 | 422.07 |
| Second entry or verify | 328.464 | 399.111 | 399.111 | 399.111 | 111.325 | 111.325 | 111.325 | 95.8467 | 73.0872 | 111.325 | 399.111 | 399.111 | 324.899 | 374.755 | 0 |
| Scan and file | 74.8517 | 91.2406 | 91.2406 | 91.2406 | 91.2406 | 91.2406 | 21.6552 | 19.4133 | 19.4133 | 91.2406 | 91.2406 | 21.6552 | 71.0611 | 91.2406 | 91.2406 |
| Quarterly accuracy check | 0 | 0 | 0 | 0 | 17.3341 | 17.3341 | 17.3341 | 17.3341 | 17.3341 | 0 | 0 | 0 | 0 | 0 | 0 |
| Data entry hours needed | 878.14 | 1067.4 | 1067.4 | 1067.4 | 796.949 | 796.949 | 623.73 | 521.725 | 470.516 | 779.615 | 1067.4 | 894.183 | 862.059 | 1018.69 | 668.29 |
| Data entry hours available | 861 | 861 | 1203 | 861 | 861 | 861 | 861 | 861 | 861 | 861 | 861 | 861 | 861 | 861 | 861 |
| Data entry load | 1.0199 | 1.2397 | 0.8873 | 1.2397 | 0.9256 | 0.9256 | 0.7244 | 0.606 | 0.5465 | 0.9055 | 1.2397 | 1.0385 | 1.0012 | 1.1831 | 0.7762 |
| Data entry minutes per form (all routes) | 14.2247 | 14.1847 | 14.1847 | 14.1847 | 10.5907 | 10.5907 | 8.2888 | 6.9332 | 6.2527 | 10.3603 | 14.1847 | 11.8828 | 11.4559 | 13.5374 | 8.8809 |
| Juan Holmes, hours |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compare and settle | 143.58 | 174.176 | 174.176 | 174.176 | 66.084 | 66.084 | 66.084 | 56.7745 | 41.512 | 66.084 | 174.176 | 174.176 | 143.733 | 174.176 | 174.176 |
| Write and send queries | 81.6676 | 99.2767 | 99.2767 | 55.2909 | 55.2909 | 25.1378 | 23.9476 | 23.5998 | 23.5998 | 99.2767 | 45.1359 | 96.6589 | 81.8094 | 99.2767 | 99.2767 |
| Enter answers and close | 77.5962 | 94.3274 | 94.3274 | 52.5344 | 52.5344 | 24.623 | 23.4571 | 23.1165 | 23.1165 | 94.3274 | 44.2114 | 91.8401 | 77.7308 | 94.3274 | 94.3274 |
| First check of questionnaires | 0 | 0 | 0 | 0 | 0 | 74.5271 | 74.5271 | 74.5271 | 74.5271 | 0 | 0 | 0 | 0 | 0 | 0 |
| Juan hours needed | 302.844 | 367.78 | 367.78 | 282.001 | 173.909 | 190.372 | 188.016 | 178.018 | 162.755 | 259.688 | 263.523 | 362.675 | 303.274 | 367.78 | 367.78 |
| Juan hours available | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 | 273.6 |
| Juan load | 1.1069 | 1.3442 | 1.3442 | 1.0307 | 0.6356 | 0.6958 | 0.6872 | 0.6507 | 0.5949 | 0.9492 | 0.9632 | 1.3256 | 1.1085 | 1.3442 | 1.3442 |
| Juan load if the untimed savings do not appear | 1.1069 | 1.3442 | 1.3442 | 1.0307 | 0.8776 | 1.15 | 1.1313 | 1.0383 | 0.9825 | 1.1911 | 1.3442 | 1.3256 | 1.1085 | 1.3442 | 1.3442 |
| same, with the questionnaire check given to an associate | 1.1069 | 1.3442 | 1.3442 | 1.0307 | 0.8776 | 0.8776 | 0.8589 | 0.7659 | 0.7101 | 1.1911 | 1.3442 | 1.3256 | 1.1085 | 1.3442 | 1.3442 |

… (10 more rows and more columns in the original file)

**Sheet: Volumes**

| Volumes by hospital and channel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q1 counts come from the Log sheet (duplicates left out). "After switching" moves the hospitals marked 1 onto SendSafe. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Q1 2026, as received |   |   |   |   |   |   |   |   |   |   | After switching |
| site | hospital | switch to SendSafe (1/0) | host a tablet (1/0) | OPR COUR | OPR FAX | OPR UPL | PRO COUR | PRO FAX | PRO UPL | FUP COUR | FUP FAX | FUP UPL | all forms | upload share | OPR COUR |
| S01 | Kingsbridge Orthopaedic Hospital | 0 | 1 | 4 | 0 | 97 | 9 | 11 | 242 | 8 | 3 | 82 | 456 | 0.9232 | 4 |
| S02 | St. Brendan Medical Center | 1 | 1 | 1 | 72 | 5 | 1 | 156 | 12 | 0 | 54 | 5 | 306 | 0.0719 | 0.2137 |
| S03 | Gravesend Surgical Institute | 1 | 1 | 82 | 5 | 4 | 208 | 4 | 11 | 73 | 3 | 6 | 396 | 0.053 | 17.154 |
| S04 | Inwood General Hospital | 1 | 0 | 3 | 37 | 0 | 3 | 94 | 0 | 5 | 44 | 0 | 186 | 0 | 0.6 |
| S05 | East Harlem Joint Center | 0 | 1 | 0 | 4 | 56 | 0 | 11 | 151 | 0 | 2 | 58 | 282 | 0.9397 | 0 |
| S06 | Bay Ridge Community Hospital | 0 | 0 | 55 | 0 | 0 | 134 | 0 | 1 | 50 | 0 | 2 | 242 | 0.0124 | 55 |
| S07 | Van Cortlandt Hospital for Joint Surgery | 0 | 1 | 2 | 4 | 96 | 12 | 5 | 218 | 4 | 0 | 73 | 414 | 0.9348 | 2 |
| S08 | Ozone Park Medical Center | 1 | 1 | 2 | 40 | 0 | 12 | 133 | 0 | 4 | 45 | 0 | 236 | 0 | 0.4 |
| S09 | Tottenville Hospital | 0 | 0 | 25 | 2 | 0 | 68 | 3 | 0 | 32 | 2 | 0 | 132 | 0 | 25 |
| S10 | Murray Hill Surgical Pavilion | 0 | 1 | 0 | 10 | 57 | 2 | 17 | 133 | 2 | 8 | 50 | 279 | 0.8602 | 0 |
| S11 | Canarsie General Hospital | 0 | 0 | 2 | 59 | 1 | 5 | 116 | 3 | 2 | 41 | 0 | 229 | 0.0175 | 2 |
| S12 | Larchmont Shore Hospital | 0 | 1 | 0 | 0 | 38 | 2 | 0 | 101 | 2 | 0 | 31 | 174 | 0.977 | 0 |
| S13 | Woodhaven Orthopaedic Center | 1 | 1 | 48 | 2 | 0 | 111 | 5 | 8 | 43 | 3 | 2 | 222 | 0.045 | 9.6 |
| S14 | Stapleton Harbor Hospital | 1 | 0 | 0 | 33 | 6 | 0 | 70 | 8 | 0 | 31 | 2 | 150 | 0.1067 | 0 |
| Q1 log total |   |   |   | 224 | 268 | 360 | 567 | 625 | 888 | 225 | 236 | 311 | 3704 | 0.4209 | 115.968 |
| S07 | S07 tablet pilot, not in the log | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 131 | 0 | 0 | 0 | 131 | 1 | 0 |
| S15 | Riverdale Surgical Hospital (from Sept 1) | 0 | 1 | 0 | 7.2 | 82.8 | 0 | 16.4 | 188.6 | 0 | 6 | 69 | 370 | 0.92 | 0 |
| S16 | Sunnyside Medical Center (from Sept 1) | 0 | 1 | 0 | 6 | 69 | 0 | 13.6 | 156.4 | 0 | 5.2 | 59.8 | 310 | 0.92 | 0 |
| After Sept 1 |   |   |   | 224 | 281.2 | 511.8 | 567 | 655 | 1364 | 225 | 247.2 | 439.8 | 4515 | 0.5129 | 115.968 |
| PRO at tablet hospitals, Q1 |   |   |   | 0 | 0 | 0 | 357 | 342 | 876 | 0 | 0 | 0 | 1575 | 0.5562 | 0 |
| PRO at tablet hospitals, after Sept 1 |   |   |   | 0 | 0 | 0 | 357 | 372 | 1352 | 0 | 0 | 0 | 2081 | 0.6497 | 0 |
| Upload share at the five hospitals that mainly upload today (S01, S05, S07, S10, S12): |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.924 |   |
| Queries per form, Q1 (from the Log) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| form | reason |   |   | COUR | FAX | UPL | all |   |   |   |   |   |   |   |   |
| OPR | all reasons except blank answers (MIS) |   |   | 0.1339 | 0.4366 | 0.1611 | 0.2406 |   |   |   |   |   |   |   |   |
| PRO | all reasons except blank answers (MIS) |   |   | 0.0494 | 0.0512 | 0.0619 | 0.0553 |   |   |   |   |   |   |   |   |
| FUP | all reasons except blank answers (MIS) |   |   | 0.1378 | 0.1525 | 0.1672 | 0.1541 |   |   |   |   |   |   |   |   |
| PRO | blank answer (MIS) |   |   | 0.164 | 0.1552 | 0.2005 | 0.1769 |   |   |   |   |   |   |   |   |
| OPR | not legible (ILL), for information |   |   | 0.0089 | 0.3172 | 0.0361 | 0.1174 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Quality**

| Data quality: error rates with and without second entry |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From the Q1 mismatch counts. Entry 1 wrong + both wrong = what would reach the database if nobody entered the field a second time. |   |   |   |   |   |   |   |   |   |
| Form and class | Fields | Fields checked | Mismatches | Wording only | Entry 1 errors | Per 10,000 fields | Schedule B limit | Second entry needed? | Reading |
| OPR, Class A | 13 | 11076 | 444 | 32 | 209 | 188.696 | 10 | Yes | Far over the limit. Keep a second person (or a barcode read). |
| OPR, Class B | 33 | 28116 | 364 | 179 | 94 | 33.4329 | 50 | No | Within the limit on one entry. This is the tightest one; watch it. |
| PRO, Class A | 4 | 8320 | 53 | 0 | 31 | 37.2596 | 10 | Yes | Over the limit. Keep. |
| PRO, Class B | 24 | 49920 | 303 | 136 | 80 | 16.0256 | 50 | No | Well within the limit on one entry. |
| FUP, Class A | 7 | 5404 | 13 | 0 | 7 | 12.9534 | 10 | Yes | Over the limit. Keep. |
| FUP, Class B | 15 | 11580 | 298 | 150 | 73 | 63.0397 | 50 | Yes | Over the limit on one entry. Flexion and extension cause it. |
| FUP, Class B with flexion and extension verified | 15 | 11580 |   |   | 23 | 19.8618 | 50 | Within | Two extra fields bring FUP Class B inside the limit. |
| FUP, Class B with extension only verified | 15 | 11580 |   |   | 44 | 37.9965 | 50 | Within | Passes, but with little room. We verify both. |
| 95% range on the Class B single-entry rates (Poisson) |   |   |   |   |   |   |   |   |   |
| Form | Low | High | Limit | Room at the top of the range? |   |   |   |   |   |
| OPR Class B | 27.0172 | 40.9134 | 50 | Yes |   |   |   |   |   |
| PRO Class B | 12.7073 | 19.9453 | 50 | Yes |   |   |   |   |   |
| FUP Class B with two extra fields | 12.5907 | 29.8025 | 50 | Yes |   |   |   |   |   |
| Class B values expected to be wrong per quarter at Q1 volume, after the change (about none reach the database today, apart from errors both people make) |   |   |   |   |   | 197 | 21.9827 | per 10,000 |   |
| Share of all mismatches that were wording only |   |   |   |   |   | 0.3369 |   |   |   |
| Share of all mismatches in Class B fields |   |   |   |   |   | 0.6542 |   |   |   |
| Time to settle one mismatch (used for Juan's hours after the change) |   |   |   |   |   |   |   |   |   |
| Form | Mismatches per form | Compare min per form | Verified fields: mismatches per form |   |   |   |   |   |   |
| OPR | 0.9484 | 3.6107 | 0.5211 |   |   |   |   |   |   |
| PRO | 0.1712 | 1.8292 | 0.0255 |   |   |   |   |   |   |
| FUP | 0.4028 | 2.2459 | 0.1503 |   |   |   |   |   |   |
| Minutes per mismatch | 2.3298 |   |   |   |   |   |   |   |   |
| Minutes per form before any mismatch | 1.3797 |   |   |   |   |   |   |   |   |
| REF and LOT mismatches per OPR | 0.4836 |   |   |   |   |   |   |   |   |
| What happened to the questionnaire queries about blank answers (MIS), Q1 |   |   |   |   |   |   |   |   |   |
| Outcome | Queries | Share of answered |   |   |   |   |   |   |   |
| Not obtainable, closed as missing | 306 | 0.8921 |   |   |   |   |   |   |   |
| Corrected | 24 | 0.07 |   |   |   |   |   |   |   |
| Confirmed as written | 13 | 0.0379 |   |   |   |   |   |   |   |
| Still open | 25 |   |   |   |   |   |   |   |   |
| All MIS queries | 368 | 0.456 | of all queries |   |   |   |   |   |   |

**Sheet: Options**

| Every option: cost, hours, limits, decision |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours are per quarter at post-September 1 volume. "Alone" = that option on its own. "In the plan" = what it adds after the ones above it. |   |   |   |   |   |   |   |   |   |   |   |
| Option | One-time cost | Yearly cost | Jack's hours | Hours saved a quarter, alone | Hours saved a quarter, in the plan | Value a quarter, in the plan | Share clean in 15 days | Effect on data quality | One-time within \$9,500? | Yearly within \$6,000? | Decision |
| Change 1: log, compare, review and send queries every day; drop the full-batch rule | 0 | 0 | 0 | 0 | 0 | 0 | 0.7756 | None. Same checks, sooner. | Yes | Yes | ADOPT from May 21 |
| Change 2: stop querying blank Class B questionnaire answers | 0 | 0 | 0 | 85.7788 | 85.7788 | 3945.83 | 0.8734 | Loses the few answers hospitals did supply (24 in Q1). Blank time point is still queried. | Yes | Yes | ADOPT from May 21 |
| Change 3 (Jack 1): second entry of chosen fields only | 0 | 0 | 24 | 395.879 | 378.545 | 14005.3 |   | Class B goes to one entry: 33 (OPR), 16 (PRO) and 20 (FUP) errors per 10,000 against a limit of 50. Class A unchanged. | Yes | Yes | ADOPT, live June 23. Saving shown is after the accuracy check hours |
| Change 4 (Jack 2): queries inside REDCap | 0 | 0 | 8 | 104.257 | 40.8245 | 3310.1 |   | Better audit trail. No retyping of answers. | Yes | Yes | ADOPT, live June 29 |
| Change 5 (Jack 3): SendSafe into REDCap, six hospitals switched | 0 | 0 | 12 | 178.324 | 175.575 | 5893.89 |   | Fewer unreadable stickers: 32% of faxed OPR forms draw an illegibility query against 4% of uploads. | Yes | Yes | ADOPT, live July 20 |
| Change 6 (Jack 4): tablets at 11 hospitals | 4672 | 660 | 40 | 269.849 | 112.003 | 3866.87 |   | No keying and no blank answers on tablet questionnaires. | Yes | Yes | ADOPT, live from August 24 |
| Change 7 (Jack 5): barcodes, 3 scanners | 642 | 0 | 20 | 48.713 | 66.4713 | 2412.45 | 0.9533 | REF and LOT read by machine, where most Class A errors are. | Yes | Yes | ADOPT last, live September 8 |
| ScribeLane Capture | 16800 | 9600 | not given | 422.07 |   |   |   | Reads mixed codes at 91% (about 900 wrong per 10,000) and numbers at 96%; worse on faxes. Class A still needs a second person. | NO | NO | DECLINE. Over both limits; weak on lot numbers; 10 to 12 weeks to set up |
| Passaic second key entry | 2200 | 21672 | not given | 399.111 |   |   |   | Full second entry kept, but we load files and settle mismatches. Patient data leaves the building. Adds up to 3 working days. | Yes | NO | DECLINE. Over the yearly limit even at the minimum charge (\$15,000) |
| One more data entry associate | 0 | 61400 | 0 | 342 |   |   | 0.8383 | None. | Yes | NO | DECLINE. Ten times the yearly limit; misses 85% on its own; does not help Juan or Hector |
| Adopted, together | 5314 | 660 | 104 |   | 859.197 | 33434.5 | 0.9533 |   | Yes | Yes |   |
| Hours saved are staff time freed for the queue and for the two new hospitals. They are not cash: nobody's pay goes down. The cash effect is the \$61,400 a year not spent on the hire. |   |   |   |   |   |   |   |   |   |   |   |
| ScribeLane and the hire show the most they could save or add: all first entry hours, and the new associate's hours. ScribeLane would not reach that, because low-confidence values go to an operator. |   |   |   |   |   |   |   |   |   |   |   |
| "Alone" for Jack 5 assumes both people scan. "Alone" for the blank-answer rule is the same as "in the plan" because it goes first. |   |   |   |   |   |   |   |   |   |   |   |
| Share clean in 15 days is shown only where the option changes a wait. Jack 1 to 4 free the hours that clear the queue; the full result is on the barcodes row. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Backlog**

| Working off the queue at first entry |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Week by week. Data entry hours not needed for new forms go to the queue. |   |   |   |   |   |   |   |   |   |
| Queue at start (May 12) |   |   | 500 |   |   |   |   |   |   |
| Lowest working queue, in days of receipts |   |   | 2 | A queue of two days keeps everyone supplied with work. |   |   |   |   |   |
| Summer time off, June to August |   |   | 0.12 | Q1 was 6%. We use double for the summer. |   |   |   |   |   |
| Hours lost on merge day, June 22 |   |   | 10 | No new first entry that day; second entries and merging only. |   |   |   |   |   |
| Week starting | Working days | Process in use | Data entry min per form | Hours available | Forms received | Forms the hours cover | Queue at end of week | Queue in days | Extra hours lost |
| 2026-05-18 | 5 | As today | 14.2247 | 70.5738 | 314.344 | 297.681 | 516.663 | 8.2181 | 0 |
| 2026-05-25 | 4 | As today | 14.2247 | 56.459 | 251.475 | 238.145 | 529.994 | 8.4302 | 0 |
| 2026-06-01 | 5 | As today | 14.2247 | 66 | 314.344 | 278.389 | 565.95 | 9.0021 | 0 |
| 2026-06-08 | 5 | As today | 14.2247 | 66 | 314.344 | 278.389 | 601.906 | 9.574 | 0 |
| 2026-06-15 | 4 | As today | 14.2247 | 52.8 | 251.475 | 222.711 | 630.67 | 10.0315 | 0 |
| 2026-06-22 | 5 | Verify chosen fields | 10.5907 | 56 | 314.344 | 317.26 | 627.755 | 9.9851 | 10 |
| 2026-06-29 | 4 | + queries in REDCap | 10.5907 | 52.8 | 251.475 | 299.131 | 580.099 | 9.2271 | 0 |
| 2026-07-06 | 5 | + queries in REDCap | 10.5907 | 66 | 314.344 | 373.913 | 520.53 | 8.2796 | 0 |
| 2026-07-13 | 5 | + queries in REDCap | 10.5907 | 66 | 314.344 | 373.913 | 460.961 | 7.3321 | 0 |
| 2026-07-20 | 5 | + SendSafe into REDCap | 8.2888 | 66 | 314.344 | 477.755 | 297.55 | 4.7329 | 0 |
| 2026-07-27 | 5 | + SendSafe into REDCap | 8.2888 | 66 | 314.344 | 477.755 | 134.14 | 2.1336 | 0 |
| 2026-08-03 | 5 | + SendSafe into REDCap | 8.2888 | 66 | 314.344 | 477.755 | 125.738 | 2 | 0 |
| 2026-08-10 | 5 | + SendSafe into REDCap | 8.2888 | 66 | 314.344 | 477.755 | 125.738 | 2 | 0 |
| 2026-08-17 | 5 | + SendSafe into REDCap | 8.2888 | 66 | 314.344 | 477.755 | 125.738 | 2 | 0 |
| 2026-08-24 | 5 | + tablets | 6.9332 | 66 | 314.344 | 571.163 | 125.738 | 2 | 0 |
| 2026-08-31 | 5 | + tablets | 6.9332 | 70.5738 | 370.082 | 610.744 | 148.033 | 2 | 0 |
| 2026-09-07 | 4 | + barcodes | 6.2527 | 56.459 | 296.066 | 541.772 | 148.033 | 2 | 0 |
| 2026-09-14 | 5 | + barcodes | 6.2527 | 70.5738 | 370.082 | 677.215 | 148.033 | 2 | 0 |
| 2026-09-21 | 5 | + barcodes | 6.2527 | 70.5738 | 370.082 | 677.215 | 148.033 | 2 | 0 |
| 2026-09-28 | 5 | + barcodes | 6.2527 | 70.5738 | 370.082 | 677.215 | 148.033 | 2 | 0 |
| The queue first reaches two days in the week starting: |   |   |   |   |   |   | 2026-08-03 |   |   |
| Minutes per form come from the Hours sheet at post-September 1 mix. Tablet weeks count tablet questionnaires as received forms that need almost no data entry. |   |   |   |   |   |   |   |   |   |

**Sheet: Jack hours**

| Jack Graham: 8 hours a week from June 1, away week of July 6 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells can be moved. Weekly total must stay at 8 or less. |   |   |   |   |   |   |   |   |   |   |
| Week starting | Verify forms | Queries in REDCap | SendSafe into REDCap | Tablets | Barcodes | Total | Running total | Available | Within 8 hours? | What happens |
| 2026-06-01 | 8 | 0 | 0 | 0 | 0 | 8 | 8 | 8 | Yes | Build OPR verify form |
| 2026-06-08 | 8 | 0 | 0 | 0 | 0 | 8 | 16 | 8 | Yes | Build PRO and FUP verify forms, differences rule |
| 2026-06-15 | 8 | 0 | 0 | 0 | 0 | 8 | 24 | 8 | Yes | Test with Hector. Office closed June 19 (assumed) |
| 2026-06-22 | 0 | 8 | 0 | 0 | 0 | 8 | 32 | 8 | Yes | Mon June 22: merge day, double entry off. Verify live Tue June 23 |
| 2026-06-29 | 0 | 0 | 8 | 0 | 0 | 8 | 40 | 8 | Yes | Queries in REDCap live Mon June 29. Office closed July 3 (assumed) |
| 2026-07-06 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 0 | Yes | Jack away. Nothing goes live this week |
| 2026-07-13 | 0 | 0 | 4 | 4 | 0 | 8 | 48 | 8 | Yes | Finish and test SendSafe |
| 2026-07-20 | 0 | 0 | 0 | 8 | 0 | 8 | 56 | 8 | Yes | SendSafe into REDCap live Mon July 20 |
| 2026-07-27 | 0 | 0 | 0 | 8 | 0 | 8 | 64 | 8 | Yes |   |
| 2026-08-03 | 0 | 0 | 0 | 8 | 0 | 8 | 72 | 8 | Yes |   |
| 2026-08-10 | 0 | 0 | 0 | 8 | 0 | 8 | 80 | 8 | Yes |   |
| 2026-08-17 | 0 | 0 | 0 | 4 | 4 | 8 | 88 | 8 | Yes | Test tablets with S07 |
| 2026-08-24 | 0 | 0 | 0 | 0 | 8 | 8 | 96 | 8 | Yes | Tablets live at the nine current hospitals |
| 2026-08-31 | 0 | 0 | 0 | 0 | 8 | 8 | 104 | 8 | Yes | S15 and S16 join Sept 1 with tablets |
| 2026-09-07 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 8 | Yes | Barcodes live Tue Sept 8. Spare hours from here |
| 2026-09-14 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 8 | Yes | Spare |
| 2026-09-21 | 0 | 0 | 0 | 0 | 0 | 0 | 104 | 8 | Yes | Spare |
| Planned | 24 | 8 | 12 | 40 | 20 | 104 |   |   |   |   |
| Jack's estimate | 24 | 8 | 12 | 40 | 20 | 104 |   |   |   |   |
| Total | OK | OK | OK | OK | OK | Hours: | 104 |   |   |   |
| Hours available to August 28 |   |   |   |   |   |   | 96 |   |   |   |
| Spare before September 28 |   |   |   |   |   |   | 24 |   |   |   |

**Sheet: Budget**

| Budget against the limits |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Quantity | Unit price | One-time | Yearly | Note |
| Tablet, 10.9 inch | 11 | 349 | 3839 | 0 | Varick quote line 1. One each for S01, S02, S03, S05, S07, S08, S10, S12, S13, S15, S16. The quote is for 10, so ask for 11 at the same unit price. S07 needs its own: the pilot tablet goes back. |
| Locking stand and wipe-down case | 11 | 68 | 748 | 0 | Line 2 |
| Device management license, 12 months | 11 | 60 | 0 | 660 | Line 3. Renews every year. |
| 2D barcode scanner | 3 | 214 | 642 | 0 | Line 4. One each for Otis, Emma and Nathan. |
| Delivery | 1 | 85 | 85 | 0 | Line 5 |
| Total |   |   | 5314 | 660 |   |
| Limit |   |   | 9500 | 6000 |   |
| Left under the limit |   |   | 4186 | 5340 |   |
| Purchase order total, including the first year of licenses |   |   | 5974 |   | Also under the one-time limit if you charge the first year of licenses to it. |
| Order by |   |   | 2026-06-12 |   | The Varick quote is dated May 6 and good for 45 days, so it lapses on June 20, before your June 30 cut-off. |
| Jack's build time (internal, not new money) | 104 | 68 | 7072 |   | Inside the 8 hours a week he has offered. |
| Yearly cost avoided by not hiring |   |   |   | 61400 |   |

**Sheet: Notes**

| Data checks, judgment calls and open questions |   |
|---|---|
| DATA CHECKS |   |
| 1 | Log: 3,733 rows. 29 are duplicate faxes marked VOID and are left out of every rate, leaving 3,704 forms. No missing dates and no dates out of order. 60 queries were still with hospitals on April 30 and 10 were answered but not signed off; all 70 count as late. |
| 2 | Mismatch counts: the totals by form type (808 OPR, 356 PRO, 311 FUP) match the n\_mismatch column in the log exactly. |
| 3 | Time study: two weeks in March plus a two-day trial. Emma and Nathan were timed on the Class A trial; Otis was not. Nathan was not timed on first entry of OPR forms. |
| 4 | Working days leave out January 1, January 19 and February 16, as the log says. Later holidays are assumed and marked on the Inputs sheet. |
| JUDGMENT CALLS |   |
| 1 | Turnaround scenarios re-run the Q1 forms. They shorten our own waits and leave each hospital's answer time exactly as it was. Queries sent by REDCap may come back sooner; no credit is taken. |
| 2 | Daily logging by itself moves no form to first entry sooner, because the queue, not the logging, decides when entry starts. The "new days" scenarios therefore keep the Q1 first entry dates. |
| 3 | "New days" allows one working day each for comparison, review and sending the query. Same-day would do better (89.5% instead of 87.3% for changes 1 and 2). |
| 4 | The hire scenario assumes first entry within two working days of receipt and everything else as today. At one day it would reach 85.4%, with Juan and Hector both overloaded. |
| 5 | The S07 pilot: 131 tablet questionnaires are missing from the log. We add them back when planning ahead. Paper questionnaires at S07 did not fall during the pilot (4.2 a working day, against 3.4 before it), so some tablet questionnaires may be ones we would not otherwise have had. That is good for … |
| 6 | Tablet share: 48% of all S07 questionnaires in the pilot window, not the 62% of patients who were offered it. |
| 7 | Tablet questionnaires are assumed to draw the same rate of ID, date and side queries as uploaded ones. They are left out of the turnaround result, which is measured on forms received. |
| 8 | Second entry of a form with a barcode: a successful read is verification under B.3(b). Stickers that do not scan are typed by two people as today. |
| 9 | The verify form covers all 13 + 4 + 7 Class A fields plus flexion and extension. Jack says extra fields do not change his hours. |
| 10 | Quarterly accuracy check: B.3(d) asks for at least 100 forms a quarter. The SOP has no step for it and we found no record of it in the files. The plan budgets for it. |
| 11 | A second look at answered queries was not timed separately, so Hector's load is if anything understated. |
| 12 | Juan and Hector capacity uses the shares on the Staff sheet (80% and 35%). Loads over 100% mean the work is taking time meant for other duties. |
| 13 | Juan's load after the changes rests on three numbers nobody has timed: 2 minutes to open a query in REDCap, 2 to close it, and 0.5 to handle a compared form. If none of those savings appeared he would be over 100% in the plan (see the Hours sheet). The fallback is to give the first check of … |
| OPEN QUESTIONS |   |
| 1 | Which blank items sit behind the MIS code? If time point is among them, those queries must continue. Juan can tell from the query PDFs. |
| 2 | Do coordinators at S04, S09 and S11 want REDCap logins? Until they have one, their queries stay on the PDF. The plan assumes S15 and S16 get logins at start-up. |
| 3 | Did the hospitals in the pilot period collect more questionnaires because of the tablet? Compare S07 paper volume for April and May. |
| 4 | The quarterly fee under the manufacturers' agreement is not in the files, so the 5% withheld under B.5 is not given in dollars. |

**Sheet: Data mismatches**

| Double entry mismatches by field, Q1 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from Double\_entry\_mismatches\_Q1-2026.xlsx (J. Holmes). |   |   |   |   |   |   |   |   |   |
| form\_type | field | class (Sched. B) | forms compared | mismatches | entry 1 wrong | entry 2 wrong | both wrong | wording only | entry 1 errors reaching database |
| OPR | registry\_id | A | 852 | 4 | 2 | 2 | 0 | 0 | 2 |
| OPR | surgery\_date | A | 852 | 9 | 5 | 4 | 0 | 0 | 5 |
| OPR | joint | A | 852 | 9 | 4 | 5 | 0 | 0 | 4 |
| OPR | side | A | 852 | 4 | 2 | 2 | 0 | 0 | 2 |
| OPR | procedure\_type | A | 852 | 6 | 2 | 4 | 0 | 0 | 2 |
| OPR | comp1\_ref | A | 852 | 51 | 18 | 30 | 0 | 3 | 18 |
| OPR | comp1\_lot | A | 852 | 56 | 24 | 28 | 0 | 4 | 24 |
| OPR | comp2\_ref | A | 852 | 61 | 31 | 27 | 0 | 3 | 31 |
| OPR | comp2\_lot | A | 852 | 67 | 35 | 24 | 1 | 7 | 36 |
| OPR | comp3\_ref | A | 852 | 46 | 20 | 23 | 0 | 3 | 20 |
| OPR | comp3\_lot | A | 852 | 63 | 35 | 20 | 2 | 6 | 37 |
| OPR | comp4\_ref | A | 852 | 34 | 15 | 16 | 0 | 3 | 15 |
| OPR | comp4\_lot | A | 852 | 34 | 13 | 18 | 0 | 3 | 13 |
| OPR | birth\_year | B | 852 | 4 | 4 | 0 | 0 | 0 | 4 |
| OPR | sex | B | 852 | 2 | 1 | 1 | 0 | 0 | 1 |
| OPR | height\_in | B | 852 | 7 | 5 | 2 | 0 | 0 | 5 |
| OPR | weight\_lb | B | 852 | 14 | 10 | 4 | 0 | 0 | 10 |
| OPR | smoker | B | 852 | 2 | 2 | 0 | 0 | 0 | 2 |
| OPR | diabetes | B | 852 | 2 | 1 | 1 | 0 | 0 | 1 |
| OPR | asa\_class | B | 852 | 5 | 5 | 0 | 0 | 0 | 5 |
| OPR | primary\_dx | B | 852 | 5 | 4 | 1 | 0 | 0 | 4 |
| OPR | prior\_surgery | B | 852 | 4 | 2 | 2 | 0 | 0 | 2 |
| OPR | surgeon\_code | B | 852 | 9 | 3 | 6 | 0 | 0 | 3 |
| OPR | hospital\_mrn\_last4 | B | 852 | 8 | 3 | 5 | 0 | 0 | 3 |
| OPR | anesthesia | B | 852 | 3 | 3 | 0 | 0 | 0 | 3 |
| OPR | approach | B | 852 | 9 | 3 | 6 | 0 | 0 | 3 |
| OPR | robotic | B | 852 | 1 | 0 | 1 | 0 | 0 | 0 |
| OPR | nav\_used | B | 852 | 4 | 0 | 4 | 0 | 0 | 0 |
| OPR | tourniquet\_min | B | 852 | 10 | 5 | 5 | 0 | 0 | 5 |
| OPR | start\_time | B | 852 | 11 | 5 | 6 | 0 | 0 | 5 |
| OPR | end\_time | B | 852 | 13 | 7 | 6 | 0 | 0 | 7 |
| OPR | ebl\_ml | B | 852 | 11 | 2 | 9 | 0 | 0 | 2 |
| OPR | txa\_given | B | 852 | 2 | 2 | 0 | 0 | 0 | 2 |
| OPR | antibiotic | B | 852 | 5 | 4 | 1 | 0 | 0 | 4 |
| OPR | antibiotic\_time | B | 852 | 5 | 2 | 3 | 0 | 0 | 2 |
| OPR | cement\_used | B | 852 | 7 | 3 | 4 | 0 | 0 | 3 |
| OPR | cement\_brand | B | 852 | 7 | 2 | 5 | 0 | 0 | 2 |
| OPR | bone\_graft | B | 852 | 4 | 1 | 3 | 0 | 0 | 1 |
| OPR | drain | B | 852 | 0 | 0 | 0 | 0 | 0 | 0 |
| OPR | fixation\_fem | B | 852 | 6 | 2 | 4 | 0 | 0 | 2 |
| OPR | fixation\_tib\_acet | B | 852 | 2 | 0 | 2 | 0 | 0 | 0 |
| OPR | patella\_resurf | B | 852 | 0 | 0 | 0 | 0 | 0 | 0 |
| OPR | dvt\_prophylaxis | B | 852 | 5 | 4 | 1 | 0 | 0 | 4 |
| OPR | discharge\_dest | B | 852 | 3 | 1 | 2 | 0 | 0 | 1 |
| OPR | intraop\_event\_text | B | 852 | 69 | 2 | 1 | 0 | 66 | 2 |
| OPR | implant\_comment | B | 852 | 125 | 6 | 6 | 0 | 113 | 6 |
| PRO | registry\_id | A | 2080 | 12 | 9 | 3 | 0 | 0 | 9 |
| PRO | completed\_date | A | 2080 | 23 | 14 | 9 | 0 | 0 | 14 |
| PRO | side | A | 2080 | 8 | 5 | 3 | 0 | 0 | 5 |
| PRO | timepoint | A | 2080 | 10 | 3 | 7 | 0 | 0 | 3 |
| PRO | jr\_1 | B | 2080 | 10 | 3 | 7 | 0 | 0 | 3 |
| PRO | jr\_2 | B | 2080 | 5 | 1 | 4 | 0 | 0 | 1 |
| PRO | jr\_3 | B | 2080 | 3 | 1 | 2 | 0 | 0 | 1 |
| PRO | jr\_4 | B | 2080 | 4 | 4 | 0 | 0 | 0 | 4 |
| PRO | jr\_5 | B | 2080 | 8 | 4 | 4 | 0 | 0 | 4 |
| PRO | jr\_6 | B | 2080 | 5 | 4 | 1 | 0 | 0 | 4 |
| PRO | jr\_7 | B | 2080 | 4 | 1 | 3 | 0 | 0 | 1 |

… (39 more rows in the original file)

… (2 more sheets in the original file: Data time study, Log)
