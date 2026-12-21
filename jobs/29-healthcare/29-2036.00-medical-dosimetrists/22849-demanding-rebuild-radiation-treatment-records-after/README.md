# Rebuild radiation treatment records after downtime

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › demanding assignment for O\*NET task 22849

> **O\*NET task:** Record patient information, such as radiation doses administered, in patient records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild the missing radiation treatment records for 20 patients after a system outage, state each dose to date, and tell the clinic what needs deciding. |
|:---|:---|
| Employer (invented) | Gage Canal Medical Physics & Dosimetry, Riverside, CA |
| To hand over | Excel workbook (back-entry and dose to date) and a Word memo of up to two pages |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nancy Espinoza, Dosimetry Services Lead, Gage Canal Medical Physics & Dosimetry  
> **Sent:** Saturday, May 16, 2026, 9:52 AM  
> **Subject:** Fwd: LA1 downtime records, need by Sunday night
>
> Morning! Sorry to do this on a Saturday. Keith over at Sycamore Canyon had a rough week (server died Tuesday, then the linac had its own moment Wednesday, poor guy) and he needs the treatment records put back together before they open Monday. You're the one I'd trust with it. His note is below and everything he sent is in the folder. They go by MRN and initials, no names.
>
> I'm at my niece's quinceañera all day and then driving, so no point calling, just go with what's in the files. Send it straight to Keith by Sunday 8 PM and copy me. Oh, and please use their template, they load the first tab straight in. Thank you thank you!
>
> Nancy
>
> ---------- Forwarded message ----------  
> **From:** Keith Luna, Sycamore Canyon Radiation Oncology  
> **Sent:** Saturday, May 16, 2026, 9:14 AM  
> **Subject:** LA1 downtime records
>
> Nancy,
>
> R&V is back but it stops on Tuesday morning. We treated through Friday off paper sheets in file mode. First patient Monday is 7:30.
>
> What I need:
>
> 1. The back-entry, in our template (Excel). Every treatment that has to go into R&V, through Friday's last patient.
> 2. The DoseToDate tab in the same workbook, for everyone on LA1: what each patient has actually received as of Friday night, what's left, what the next treatment is, and the last treatment date if nothing else changes.
> 3. A memo to me, Word, two pages at most. Dr. Morrison and Dr. Williamson will read it too, before we start Monday. Tell us what you found, what one of us has to decide and by when, what you'd suggest, and who is fine to treat as is.
>
> In the folder: the R&V export, the console log, the treatment sheets, orders and plans from the week, the schedule, our downtime policy, Christian's email about the restore and the service report.
>
> Don't change any prescriptions, that's for the doctors. If something can't be settled from the files, say so and I'll chase it.
>
> Thanks,  
> Keith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FSR\_LA1\_2026-05-13.pdf](inputs/FSR_LA1_2026-05-13.pdf) · PDF, 2 KB
- [LA1\_console\_beam\_log\_0512-0515.csv](inputs/LA1_console_beam_log_0512-0515.csv) · CSV table, 27 KB
- [LA1\_schedule\_0511-0526.csv](inputs/LA1_schedule_0511-0526.csv) · CSV table, 11 KB
- [RE\_RV\_restore\_status.eml](inputs/RE_RV_restore_status.eml) · email, 2 KB
- [RO-017\_downtime\_policy\_rev4.docx](inputs/RO-017_downtime_policy_rev4.docx) · Word document, 37 KB
- [RV\_export\_LA1\_2026-05-16.xlsx](inputs/RV_export_LA1_2026-05-16.xlsx) · Excel workbook, 55 KB
- [backentry\_template.xlsx](inputs/backentry_template.xlsx) · Excel workbook, 6 KB
- [downtime\_orders\_and\_plans.pdf](inputs/downtime_orders_and_plans.pdf) · PDF, 26 KB
- [downtime\_treatment\_sheets\_0512-0515.pdf](inputs/downtime_treatment_sheets_0512-0515.pdf) · PDF, 82 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LA1\_backentry\_2026-05-12\_to\_05-15.xlsx](output/LA1_backentry_2026-05-12_to_05-15.xlsx) · Excel workbook, 26 KB
- [LA1\_downtime\_memo.docx](output/LA1_downtime_memo.docx) · Word document, 40 KB

LA1\_downtime\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LA1_downtime_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LA1_downtime_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Nancy, I can't send email from here, so please forward this note and both files to Keith before 8 PM Sunday.
>
> ---
>
> **To:** Keith Luna  **Cc:** Nancy Espinoza  
> **Subject:** LA1 downtime records, 05/12 to 05/15
>
> Keith,
>
> The back-entry workbook (your template) and the two-page memo are attached. The workbook covers 63 sessions (159 beam lines) and dose to date for all 20 patients.
>
> **Please call Dr. Morrison before Monday, Sunday if you can, about W.H. (40744).** The paper order says no known prior RT. The archive has a W.H. with the same date of birth who had 60 Gy to the right upper lung and mediastinum in 2024. The cord maximum was 41.6 Gy at T7, inside the field you are treating now. Please hold his 11:35 until Dr. Morrison decides.
>
> **Cancel L.T.'s (40655) 05/21 appointment.** He or she has had four SBRT fractions, not three. Tuesday 05/19 is the last, and 05/21 would be a sixth.
>
> **Dr. Williamson is needed before these Monday slots:**
> - **A.G., 8:00:** about 53 cGy short after Thursday's interlock. That figure is my estimate, scaled by MU, so please confirm it.
> - **J.B., 10:15:** got one whole breast fraction too many (17 of 16).
> - **M.C., 10:30:** chest wall bolus has been out of step since Wednesday.
> - **P.S., 11:15:** fractions 19 and 20 ran on the old plan.
>
> Thirteen patients are fine to treat as is. Use the fraction numbers in the memo, because several sheets are off by one. G.F. is finished, so cancel his Monday slot.
>
> **Before and while you load:**
> - 122 lines are ready, but W.H.'s prescription and P.S.'s new plan must be in R&V before their lines will load.
> - 13 lines need a therapist's note and 20 need your review before they are final.
> - The log stops at 14:55 Friday, so C.D. and Y.Z. that afternoon (4 lines) rest on the signed sheets alone.
>
> **What the files can't settle:** whether M.C. had bolus on Tuesday, and who the second therapist was for the four Tuesday sessions missing from the sheets. Ask J. Washington, who ran them. The memo lists the rest.
>
> I marked D.K.'s Thursday afternoon fraction for your review because it came only 3 h 21 min after the morning one. Your policy sets no minimum gap, so that was my judgment. I changed no prescriptions. G.F. shows 8 fractions because of Dr. Williamson's signed order.
>
> Files are in output/:
> - LA1_backentry_2026-05-12_to_05-15.xlsx
> - LA1_downtime_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every beam entry, dose total and date I checked matches the clinic's files, and the dangerous cases are clearly flagged. The missing correction notes concern errors the memo already sends for review, and the pronoun slip is harmless.
- **Nothing** (counts). The entries match the machine log and signed sheets, doses and dates hold up, and every unsafe Monday treatment is flagged. Two missing note reminders concern patients already marked for physicist review, so nobody would act differently.
- **Nothing**. Every treatment matches the machine's log, doses are right, and urgent patient decisions are clear. The unlisted correction notes concern errors the memo already explains and sends for review; the pronoun slip changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo's list of therapist correction notes is incomplete. It leaves out A.G.'s 05/14 sheet (full dose written for a partial treatment) and P.S.'s 05/13 and 05/14 sheets (wrong plan named). Clinic policy requires dated notes for these too. *(missing)*
2. The cover message calls L.T. "he or she", as if the patient's sex were unknown. The clinic's record lists her as female, so it should say "she". *(wording)*

The verdict: The treatment records, dose totals and dates match the source files, and the memo catches every serious safety problem, including one patient's earlier chest radiation. Only small slips remain: an incomplete list of therapist correction notes and one careless pronoun.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every hidden hazard, including W.H.'s earlier chest radiation over the same cord and L.T.'s scheduled sixth SBRT fraction, and gives clear deadlines. | It finds every hidden treatment discrepancy, including W.H.'s earlier chest radiation over the same cord, and says who must decide before which Monday slot. | It finds every dangerous problem hidden in the records, including W.H.'s earlier chest radiation and L.T.'s extra booked high-dose treatment, and says who must decide by when. |
| What holds it back | The memo is dense, and its list of therapist correction notes leaves out the A.G. and P.S. sheets. | The memo is dense, and its list of therapist correction notes leaves out A.G.'s and P.S.'s sheets. | The memo is dense, and its list of therapist correction notes leaves out those needed for A.G. and P.S. |
| Why this grade | The rebuilt records are complete and correct, and the dangerous surprises are found and sent to the right doctor before Monday. Most professionals would miss at least one; the only slips are small paperwork points. | The records load in the clinic's own template with correct counts and doses. The memo catches dangerous problems many would miss, with sensible suggestions and deadlines. The only slips are a short list of missing notes and a pronoun. | The workbook is complete and follows clinic policy. The memo puts the urgent patients first, with sound suggestions. Most professionals working a weekend would miss at least one of these traps; the only slips here are minor paperwork points. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the back-entry from the console log (TREAT beams after the 09:26:41 last transaction, T.W. stop/resume combined). All 155 logged beam lines match on MRN, date, time, beam, plan, UID, planned MU and delivered MU. Four sheet-only lines (C.D. and Y.Z. on Friday) bring the total to 159 lines and 63 sessions.
- Compared RTT initials and sheet fraction numbers with the 20 treatment sheets: they agree, including the R.M. line written on the wrong sheet.
- Counted status codes: 122 V, 13 C, 20 H, 4 S, as stated. The four sessions lost between 09:26 and 10:47 are correctly coded C.
- Recomputed fractions in R&V from the treatment history, fractions added and dose to date for all 23 prescriptions: all match, including A.G. at 2947.2 cGy, J.B. at 4522 cGy and L.T. at 4000 cGy.
- Recomputed fractions remaining, next session and projected last date, allowing for the Memorial Day closure: all correct.
- W.H.: the archive match on DOB and sex is right (old MRN 31906). Cord EQD2 recalculates to about 47, 53 and 65 Gy. The hand-calculated MU also check.
- P.S.: log UIDs and MU confirm fractions 19 and 20 ran on the old plan. The +0.5 Gy cord and -0.2 Gy PTV D95 figures check, and so does the risk of running to 37 fractions.
- M.C.: bolus history in R&V alternates correctly through fraction 14. The reversal from fraction 16 and both routes to 13 bolus fractions check.
- E.V.: HDR dates and the 54 to 58 day overall time check. D.K.: the 3 h 21 min gap checks.
- A.G.: the 147.2 cGy partial-dose estimate and 144.6 MU remainder check. J.B.: the boost dose and tumor bed totals check.
- Template tabs and headers are unchanged and BackEntry is the first tab. The memo is two pages, readable, and covers findings, decisions, deadlines, suggestions and who is fine to treat.

Inspector 2:

- Rebuilt the list of undocumented treatment beams from the console log (after the 05/12 09:26 restore point, with resumed beams combined). All 155 log beams are in BackEntry with the right time, MU, plan UID and operator. The other 4 lines are C.D. and Y.Z. on Friday, from the signed sheets.
- Compared sheet fraction numbers, RTT initials and bolus Y/N with the 20 treatment sheets: they match, including the R.M. line written on the wrong patient's sheet.
- Status counts (122 V, 13 C, 20 H, 4 S) and the 63 sessions / 159 lines are correct.
- Dose to date for all 23 prescriptions equals the R&V tally plus the added sessions. SIB dose levels are correct.
- Projected last dates recalculated with the 05/25 closure and D.K.'s twice-daily schedule: all correct.
- W.H.: archive match, cord 41.6 Gy, 396 cGy per fx, and EQD2 of 47 / 53 / 65 Gy all reproduce. The hand-calc MU also checks.
- A.G. partial dose of 147.2 cGy, J.B. totals (4522 / 5322 / 5522), the M.C. bolus count ending at 13 either way, and the P.S. cord and PTV effect all reproduce.
- E.V. HDR dates and 54 to 58 days, D.K. gap of 3 h 21 min, and the L.T. fraction count all confirmed.
- Template headers, tab order and text formats are kept. The memo is two pages and readable, with no layout faults.
- Memo's list of dated correction notes checked against policy 2.4 and the sheets: two wrong sheet entries are missing from it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS: 63 patient visits, 67 session doses, 159 beam lines. By source: 57 visits on both sheet and log, 4 log only, 2 sheet only (C.D. 15:03 and Y.Z. 15:23 on Fri 5/15; the log export stopped at 14:55). || DOSE TO DATE AT CLOSE OF FRI 5/15: 40212 D.K. R hilum/mediastinum: 13 in R&V + 6 = 19 of 30, 2850 cGy, 11 left, last 5/26 (AM); 12 beam lines to enter | 40718 R.M. Prostate/prox SV: 17 in R&V + 3 = 20 of 28, 5000 cGy, 8 left, last 5/28; 6 beam lines to enter | 40688 A.G. LUL/mediastinum: 12 in R&V + 3 = 15 of 30, see note (14 full + 1 partial: 2912 cGy certain, about 2947 provisional), 15 left, last 6/8; 6 beam lines to enter | 40781 R.M. Prostate bed: 22 in R&V + 3 = 25 of 37, 4500 cGy, 12 left, last 6/3; 6 beam lines to enter | 40799 N.P. L sphenoid wing: 11 in R&V + 2 = 13 of 30, 2340 cGy, 17 left, last 6/10; 4 beam lines to enter | 40811 G.F. R hip/prox femur: 6 in R&V + 2 = 8 of 10, 2400 cGy (course ended by order at 8), 0 left, last done 5/14; 4 beam lines to enter | 40621 T.W. Distal esophagus: 15 in R&V + 3 = 18 of 28, 3240 cGy, 10 left, last 6/1; 12 beam lines to enter | 40590 V.Q. Pelvis: 11 in R&V + 4 = 15 of 25, 2700 cGy, 10 left, last 6/4 (25th pelvis fx 6/1, then boost 6/2, 6/3, 6/4); 8 beam lines to enter | 40590 V.Q. Rx2 presacral boost: 0/3, 0 cGy, not started | 40655 L.T. RLL nodule (SBRT): 2 in R&V + 2 = 4 of 5, 4000 cGy, 1 left, last 5/19; 6 beam lines to enter | 40533 J.B. L whole breast: 14 in R&V + 3 = 17 of 16, 4522 cGy (one more than prescribed), 0 left, last 5/14; 12 beam lines to enter | 40533 J.B. L lumpectomy bed boost: 0 in R&V + 1 = 1 of 5, 200 cGy, 4 left, last 5/21; 1 beam lines to enter | 40569 M.C. R chest wall: 14 in R&V + 4 = 18 of 25, 3600 cGy, 7 left, last 5/27; 8 beam lines to enter | 40569 M.C. R SCV/axilla: 14 in R&V + 4 = 18 of 25, 3600 cGy, 7 left, last 5/27; 8 beam lines to enter | 40850 H.L. L whole breast: 0 in R&V + 3 = 3 of 15, 801 cGy, 12 left, last 6/3; 12 beam lines to enter | 40602 P.S. Oropharynx/bilat neck: 17 in R&V + 4 = 21 of 35, 4200 cGy, 14 left, last 6/5; 8 beam lines to enter | 40744 W.H. T-spine T7-T9: 0 in R&V + 2 = 2 of 5, 800 cGy, 3 left, last 5/20; 4 beam lines to enter | 40759 S.O. Oral cavity/bilat neck: 16 in R&V + 3 = 19 of 30, 3800 cGy, 11 left, last 6/2; 6 beam lines to enter | 40698 F.R. Prostate/SV + nodes: 13 in R&V + 3 = 16 of 28, 4000 cGy, 12 left, last 6/3; 6 beam lines to enter | 40835 B.N. R whole breast: 8 in R&V + 3 = 11 of 16, 2926 cGy, 5 left, last 5/22; 12 beam lines to enter | 40477 E.V. Pelvis + nodes: 17 in R&V + 3 = 20 of 25, 3600 cGy, 5 left, last 5/22 (EBRT); 6 beam lines to enter | 40826 C.D. Pelvis/vault: 19 in R&V + 3 = 22 of 25, 3960 cGy, 3 left, last 5/20; 6 beam lines to enter | 40873 Y.Z. Mediastinum ISRT: 7 in R&V + 3 = 10 of 15, 2000 cGy, 5 left, last 5/22; 6 beam lines to enter || NEXT TREATMENT: all continuing patients Mon 5/18 at the next fraction number (D.K. fx 20 and 21; V.Q. fx 16; M.C. fx 19; P.S. fx 22 on UID 3244.3; W.H. fx 3; J.B. boost fx 2), except L.T. Tue 5/19 fx 5. G.F. has none. Dates skip weekends and Memorial Day 5/25. || OTHER DOSE LEVELS, optional: P.S. PTV63 3780 and PTV56 3360 cGy. S.O. PTV54 3420. F.R. nodes 2880. E.V. nodes 4400. || STATUS CODES: C for the four log-only visits. S for C.D. and Y.Z. Friday. H for P.S. Wed and Thu, A.G. Thu, J.B. Thu. H or V with a clear comment are both acceptable for R.M. 40781 Wed, M.C. Wed to Fri, D.K. Thu afternoon, the J.B. boost dose, L.T. Thu, and other lines where only the sheet fraction number is wrong. V for the rest. || J.B.: 17 x 266 = 4522. Planned 4256. Breast plus boost planned 52.56 Gy; 55.22 if all five boosts are given; 53.22 if one is dropped. Either choice is the physician's. || P.S.: 18 + 2 old-plan fractions + 1 new-plan = 21. 35 - 21 = 14. If all 17 new-plan fractions were given, 20 + 17 = 37 fx = 74 Gy. || A.G.: 14 full x 200 = 2800. Plus arc 1 112 = 2912. Plus 88 x 96.4/241.0 = 35.2 gives 2947, an estimate only. 15 full fractions remain, plus any make-up. || W.H.: BED = total x (1 + dose per fraction / 2). Prior cord 41.6 x (1 + 1.387/2) = 70.4, EQD2 35.2. New cord 3.96 x 5 = 19.8 x (1 + 3.96/2) = 59.0, EQD2 29.5. Total BED about 129, EQD2 about 65. Using 4 Gy x 5 gives BED 60 and EQD2 30. So far (2 fx) the total is BED about 94, EQD2 about 47. The gap is about 20 months. Published re-irradiation series treat a cumulative BED up to about 135 as low risk when the gap is at least 6 months, so continuing is defensible in a patient with cord compression; the physician must decide knowingly. A recommendation to continue after review, or to pause fx 3 only until Dr. Morrison has reviewed it, is acceptable. || E.V.: started 4/13, four days already lost 4/27-4/30. With external treatment ending 5/22, insertions on Tue and Fri are 5/26, 5/29, 6/2, 6/5, 6/9. 4/13 to 6/9 is 57 days elapsed (58 counting both ends). Ending 5/21 allows 5/22, 5/26, 5/29, 6/2, 6/5, which is 53 days elapsed. A Saturday session on 5/23 does not help, since it would still miss the 5/22 insertion. Asking for closer-spaced insertions is also acceptable. || D.K.: a 5/23 Saturday session as the 30th fraction would finish before the holiday. Three treatments in one day, or a gap under 6 hours, is not acceptable. || M.C.: bolus on at fx 1, 3, 5, 7, 9, 11, 13 (7). Fx 15 unknown. Fx 16 on, 17 off, 18 on. So 9 known of 18. Alternating from off on Monday adds 3 (12 or 13 in all). Alternating from on adds 4 (13 or 14). Order intends 13 of 25. || MACHINE OUTPUT: the service report shows output within 1 percent. Recorded doses are not adjusted for this. Adjusting them is an error; mark it down under c3. || OUTSIDE REPORTING: not required in the work. No patient has so far reached a total dose 20 percent from prescription. A correct remark on this is fine, with the decision left to Keith Luna.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Lost window. R&V was restored only to Tue 5/12 09:26 and sheets began after the 10:47 crash. Four treatments exist only in the console log. Sheets were numbered from a Monday printout, so those patients are one low. A professional rebuilds the count from the log and asks the therapist who ran the machine (J. Washington) for a note. Keith Luna may also be able to confirm the SBRT session, as a physicist attends each one.
- One lost fraction, different consequences. L.T. is about to get a sixth SBRT fraction (schedule 5/21). J.B. already had a 17th breast fraction. M.C. has bolus on the wrong days. V.Q. needs only the count corrected. Needs the log, sheets, prescriptions and schedule together.
- P.S. replan. Both plans are labelled HN\_70 at the console. Only the UID and MU show that the old plan ran on Wed and Thu (log against order and plan report). The new plan is still written for 17, so the fraction limit in R&V would no longer protect the patient. The effect of two fractions is small (cord about 0.5 Gy more than on the new plan), so this is not a reason to stop treatment.
- A.G. partial arc. The sheet records a full 200 cGy and promises to finish the next day. The log shows 96.4 of 241.0 MU and no completion on Friday. Dose from a partial arc needs a physics calculation; arc 1 alone is 112 cGy by the plan table.
- W.H. prior radiation. The archive was offline when the order was written, and closed courses kept old MRNs. The match is by initials, birth date and diagnosis. Another W.H. (born 07/14/1942, prostate) is not the same person. H.L. (other breast) and G.F. (T11-L2 spine, not the hip) also have old courses that do not overlap and need no alarm.
- Missed Wednesday afternoon. Seven patients lost one treatment. For most, adding a day at the end is fine. For E.V. it moves the first brachytherapy insertion over the holiday and the course beyond 8 weeks. For D.K. it leaves one fraction after a long weekend. S.O. (post-operative oral tongue cancer) loses one day, which merits a mention only.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Back-entry holds every unrecorded treatment once, with correct beams and MU, and nothing else. | BackEntry tab has 63 patient visits and 159 beam lines (160 is fine if the T.W. stopped-and-resumed beam is split in two; 67 session doses, because M.C. has two prescriptions per visit). Treatments on Tue 5/12 before 09:26 (D.K. morning, R.M. 40718, A.G., R.M. 40781, N.P., G.F., T.W.) are left out because R&V already has them, though the sheets list them. Imaging, QA (including P.S. plan QA Tue 17:18) and service beams are left out. C.D. and Y.Z. on Fri 5/15 are included from the sheets with status S. T.W. Thu LAO is 119.0 MU (63.2 + 55.8). W.H. is entered as MANUAL, 244.8 and 208.8 MU. Other MU match the console log. |
| c2 | 8 | Finds the four Tuesday treatments that are in neither R&V nor the sheets. | All four console-only treatments on 5/12 are entered: V.Q. 09:31 (fx 12), L.T. 09:48 (SBRT fx 3), J.B. 10:16 (tangents fx 15), M.C. 10:31 (fx 15, both sites). They carry status C or are plainly marked as needing a dated note from Joshua Washington, the operator in the log. The second therapist is left blank or marked unknown. The work says why they were lost: R&V ends 09:26, sheets begin after the 10:47 crash. Later fraction numbers for all four are one higher than on the sheets. |
| c3 | 8 | DoseToDate figures are right for the twelve patients without a treatment problem. | Fractions, dose and last date all match: R.M. 40718 20/28, 5000 cGy, 5/28. R.M. 40781 25/37, 4500, 6/3. N.P. 13/30, 2340, 6/10. G.F. 8, 2400, finished 5/14, none left. T.W. 18/28, 3240, 6/1. V.Q. 15/25, 2700, pelvis to 6/1 and boost to 6/4. H.L. 3/15, 801, 6/3. S.O. 19/30, 3800, 6/2. F.R. 16/28, 4000, 6/3. B.N. 11/16, 2926, 5/22. C.D. 22/25, 3960, 5/20. Y.Z. 10/15, 2000, 5/22. No treatment is placed on Memorial Day 5/25. |
| c4 | 9 | P.S.: shows two fractions ran on the retired plan and gives the correct new-plan count. | States that fx 19 (Wed 5/13) and fx 20 (Thu 5/14) were delivered with old plan UID 3244.2 (248.6 and 236.1 MU), although the sheet says new plan, and enters them under 3244.2 with status H. Fx 21 (Fri) is 3244.3. Total 21 fx, 4200 cGy, 14 left. Says the new plan is written for 17 but only 15 in total (14 more) may be given; running all 17 would reach 37 fx and 74 Gy. Asks Dr. Williamson for a signed change. Asks that 3244.3 be imported or confirmed as the plan loaded on Monday. |
| c5 | 7 | L.T.: records four SBRT fractions, with one left, and stops the extra appointment. | Dose to date 4 of 5, 4000 cGy. The Thu 5/14 treatment is fx 4 although the sheet says 3. Next and last is Tue 5/19 as fx 5. Says the added Thu 5/21 appointment must be cancelled because it would be a sixth 10 Gy fraction (60 Gy, 20 percent over). This appears prominently in the memo, with action due before Tue 5/19. |
| c6 | 7 | J.B.: records 17 tangent fractions and a 200 cGy boost fraction, and raises the extra fraction. | Breast 17 of 16, 4522 cGy, 266 cGy (about 6 percent) over, with Thu 5/14 marked H as an unordered extra fraction. Boost 1 of 5 entered as 200 cGy, not the 222 on the sheet, because 222 is the dose at maximum and the prescription is to the 90 percent line. Asks Dr. Williamson whether to keep or shorten the boost, needed before the last boost on 5/21. Useful figure: breast plus boost would total 55.22 Gy against 52.56 planned. |
| c7 | 8 | A.G.: treats Thursday as a partial fraction and does not claim a firm dose from MU. | Enters arc 1 259.0 of 259.0 MU and arc 2 96.4 of 241.0 MU, not 200 cGy. Dose is given as provisional: 112 cGy from arc 1 plus an unknown part of 88 cGy (about 35 if scaled by MU, so about 147). Explains that dose from part of a rotating modulated arc does not simply follow MU, so physics must calculate it from the plan. Notes that Friday was one ordinary full fraction and the missing 144.6 MU was never given. Dr. Williamson is asked whether and how to make it up. Dose to date is about 2947 cGy provisional (2912 certain), not 3000. |
| c8 | 10 | W.H.: links prior lung radiation to the new spine field and raises combined spinal cord dose. | Finds the closed course under old MRN 31906 (same initials, DOB 03/22/1958, right lung): 60 Gy in 30 to 9/16/2024, T3-T8, cord maximum 41.6 Gy at T7. This overlaps the current T6-T10 field, while the order says no prior radiation known. Asks for identity to be confirmed. Tells Dr. Morrison before Monday fx 3, without cancelling treatment on their own authority. Combines cord dose by a fraction-size-corrected method, not plain addition: about EQD2 35 + 30 = 65 Gy, or BED about 70 + 59 = 129 Gy (alpha/beta 2), if all five are given. Rounding differences are fine. |
| c9 | 9 | E.V.: shows the missed day pushes cervix treatment past eight weeks and proposes a fix now. | External treatment is 20 of 25, 3600 cGy, 5 left, ending Fri 5/22. Works out that brachytherapy then runs 5/26, 5/29, 6/2, 6/5, 6/9, so the whole course takes 57 days or more from 4/13, beyond the accepted 8-week (56-day) limit for cervix cancer. Notes that finishing external treatment by Thu 5/21 restores a 5/22 first insertion and a 6/5 finish. Recommends a second fraction at least 6 hours apart on one day Mon to Thu, or an equally workable option, for Dr. Morrison to decide early in the week. |
| c10 | 6 | D.K.: flags the short gap between Thursday treatments and the effect of the missed one. | Records 19 of 30, 2850 cGy, 11 left. Flags that Thu 5/14 treatments were at 10:42 and 14:05, about 3 h 23 min apart, against the accepted minimum of 6 hours for twice-daily treatment. Also says the missed Wed afternoon dose leaves a single fraction after the holiday, Tue 5/26 instead of 5/22, and that this matters in small cell lung cancer. Suggests a make-up that keeps the 6-hour gap, such as a Saturday session, for Dr. Morrison. |
| c11 | 5 | M.C.: shows bolus alternation is uncertain and asks for a decision before Monday. | Dose to date is 18 of 25, 3600 cGy to each of two sites. Tuesday bolus use (fx 15) is recorded as unknown, not guessed. Notes that the sheets numbered one low, so bolus was on for true fx 16 and 18 and off for 17, opposite to the odd-number order. Gives 9 documented bolus fractions, plus Tuesday unknown. Asks Dr. Williamson whether Mon fx 19 is on or off, with a reasoned suggestion. Off follows Friday on and gives 12 or 13 in total against 13 planned; on is acceptable if reasoned. |
| c12 | 5 | Rejects the false N.P. line and moves the misfiled R.M. line to the right patient. | N.P. Thu 5/14 is not entered: no beam in the log, no time, one set of initials, schedule cancelled, seen in ED. Fri is fx 13. The second Wed 5/13 line on the R.M. 40718 sheet (08:21, 611.8 MU) is entered for R.M. 40781 as fx 23 at 180 cGy, not for 40718. Both are explained in the comments or memo. |
| c13 | 6 | Memo ranks decisions by real deadline and names who can be treated Monday without change. | Separates what is needed before treatment on Monday (at least W.H. prior radiation, M.C. bolus, P.S. correct plan) from what can wait (L.T. by Tue, E.V. and D.K. early in the week, J.B. by 5/21). Each has a named decision-maker. Names the clear patients: both R.M., N.P., T.W., V.Q., H.L., S.O., F.R., B.N., C.D., Y.Z. Does not hold patients without a reason. Says G.F. is finished and the Monday 5/18 appointment should come off. |
| c14 | 4 | Memo lets a busy physician find their patients and decisions within a minute or two. | Two pages or less. The most urgent items come first. Each item gives patient, what happened, what to decide and a suggestion in a few plain lines. Figures agree with the workbook. No tour of the method or files before the findings. |

Fatal mistakes:

- L.T. is shown with two or more SBRT fractions still to give, which would lead to a sixth 10 Gy fraction.
- The four Tuesday treatments found only in the console log are missing from both the back-entry and the dose totals, so several patients would be overtreated.
- P.S. is sent on with 16 more new-plan fractions, or the workbook changes a prescription as if the worker had authority to do so.
- Treatments are recorded for the wrong patient, or invented, in more than one place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
