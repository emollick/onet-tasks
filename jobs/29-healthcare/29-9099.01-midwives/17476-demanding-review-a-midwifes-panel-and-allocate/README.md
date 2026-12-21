# Review a midwife's panel and allocate consults

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Midwives](../README.md) › demanding assignment for O\*NET task 17476

> **O\*NET task:** Evaluate patients' laboratory and medical records, requesting assistance from other practitioners when necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review labs and records for 22 pregnant patients, decide who needs which practitioner and how soon, and write the requests and a call plan. |
|:---|:---|
| Employer (invented) | Acequia Mobile Midwifery, El Paso, TX |
| To hand over | Excel panel review, Word file of one-page requests, and a two-page Word memo |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **24 minutes**, so 97.5% of a person's time is saved (three judges: 23 minutes, 24 minutes, 31 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Herrera, CNM, Clinical Director, Acequia Mobile Midwifery  
> **To:** Relief midwife  
> **Date:** Monday, June 8, 2026, 7:48 AM  
> **Subject:** Hannah's panel, results and consults
>
> Thanks for stepping in. Hannah Hansen went on leave Wednesday night and her 22 patients are ours until July. Results have been landing since and nobody has sat down with them. I need someone to go through every chart, all the labs and the outside records, and tell me where each patient stands and who needs another practitioner.
>
> Everything is in the folder: roster, lab export, chart print, phone log, faxes, unmatched results, Hannah's handoff, our consult guideline, the emails from Dr. Marshall and Dr. Riley, and the van schedule with stock. Patients are by chart number and initials. Full names stay in the EHR.
>
> I want three things, all dated Tuesday, June 9:
>
> 1. **Panel review, Excel (.xlsx).** One row per patient, all 22. Gestational age on June 9, the findings that matter with their dates, what you make of them, what we do, who does it and by when.
> 2. **Requests to other practitioners, Word (.docx), one file.** One page per patient for everyone you are sending, calling about or writing about, addressed to whoever gets it and ready for me to sign. Only the ones we are really sending.
> 3. **Memo to me, Word (.docx), two pages at most.** Who gets called Tuesday and in what order, with what to say. Who gets each visit slot with Dr. Marshall and Dr. Riley and why, and who doesn't. How we use what's in the van fridge this week. Anything I need to decide or sign off.
>
> Caleb stays at the office Tuesday and will make the calls straight from your memo, so write it so he can. I'm on the van in San Elizario from 9:30 with bad signal, so I can't answer questions. Make the call and tell me why.
>
> Both doctors' offices are doing us a favor with those slots. Don't waste them.
>
> Folake

Files that came with it ([all of them as text](inputs-as-text.md)):

- [borderland\_mfm\_june\_slots.eml](inputs/borderland_mfm_june_slots.eml) · email, 1 KB
- [chart\_notes\_panel\_print.pdf](inputs/chart_notes_panel_print.pdf) · PDF, 51 KB
- [consult\_transfer\_guideline\_rev4.docx](inputs/consult_transfer_guideline_rev4.docx) · Word document, 38 KB
- [hansen\_handoff\_jun3.docx](inputs/hansen_handoff_jun3.docx) · Word document, 37 KB
- [lab\_results\_tres\_puentes\_dec-jun.csv](inputs/lab_results_tres_puentes_dec-jun.csv) · CSV table, 108 KB
- [marshall\_office\_availability.eml](inputs/marshall_office_availability.eml) · email, 1 KB
- [outside\_records\_faxes.pdf](inputs/outside_records_faxes.pdf) · PDF, 2.1 MB
- [panel\_roster.xlsx](inputs/panel_roster.xlsx) · Excel workbook, 7 KB
- [phone\_log\_may18-jun7.xlsx](inputs/phone_log_may18-jun7.xlsx) · Excel workbook, 8 KB
- [unmatched\_results\_jun5.pdf](inputs/unmatched_results_jun5.pdf) · PDF, 5 KB
- [van\_schedule\_stock\_shots.xlsx](inputs/van_schedule_stock_shots.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Panel\_review\_2026-06-09.xlsx](output/1_Panel_review_2026-06-09.xlsx) · Excel workbook, 16 KB
- [2\_Requests\_to\_practitioners\_2026-06-09.docx](output/2_Requests_to_practitioners_2026-06-09.docx) · Word document, 50 KB
- [3\_Memo\_to\_F\_Herrera\_2026-06-09.docx](output/3_Memo_to_F_Herrera_2026-06-09.docx) · Word document, 42 KB

2\_Requests\_to\_practitioners\_2026-06-09.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2_Requests_to_practitioners_2026-06-09.docx, page 1" width="300"></a>

3\_Memo\_to\_F\_Herrera\_2026-06-09.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3_Memo_to_F_Herrera_2026-06-09.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Folake,
>
> **Please don't let 1187 L.R. wait for Tuesday. She needs to go to Mesa Rim L&D today, Monday.** She looks like HELLP at 34 weeks:
> - **Platelets:** 229 in April, 158 on May 28, and 109 at an urgent care on Friday.
> - **Other findings:** liver enzymes are nearly twice the limit and BP is 138/88. Her voicemail last night reported rib pain, vomiting and headache.
> - **Reaching her:** her phone is broken, so use her sister's, (915) 555-8820. Page 1 of the requests file is her report to L&D.
>
> If you can reach Dr. Marshall today, also ask about these two:
> - **1203 M.V.:** her bile acids rose from 36 to 118. She should deliver at 36 weeks, which is Friday, and he leaves at noon that day.
> - **1249 C.Q.:** we told her she was fine, but she is not immune to chickenpox and was exposed May 31. The last day for VariZIG is Wednesday, when he is in the OR.
>
> All three files are ready. Eleven patients need another practitioner and eleven stay with us. The requests file has 14 pages because 1195, 1228 and 1271 each go to two places.
>
> **Changes from Hannah's handoff**
> - **1231 and 1233:** their May 28 tubes look swapped. The one RhIG syringe goes to 1231.
> - **1228:** her Bicillin doses were too far apart, so she restarts Wednesday with the dose held for 1262, who doesn't need it.
> - **1195:** GBS grew in her urine in January, so she needs antibiotics in labor despite the negative swab.
> - **1210:** her "viral thing" may be new HIV. She needs the deciding test Tuesday.
> - **1225:** her reactive hepatitis B test is probably from the vaccine she had six days earlier.
>
> **Before 9:00 Tuesday**
> - Leave Caleb Dr. Marshall's cell number; it isn't in the folder.
> - Sign the request pages, the HIV test order for 1210, the nitrofurantoin for 1258, and the labs for 1237.
> - Countersign the departures from the guideline listed in the memo.
> - Have full names added from the EHR; each request page has a blank line for it.
>
> **What I assumed**
> - Caleb can take phone orders and speaks Spanish with patients.
> - Alejandra handles scheduling and filing.
> - The treatment thresholds that go beyond our guideline come from my knowledge of current CDC, ACOG and SMFM guidance. I couldn't look them up here.
>
> Files are in output/:
> - 1_Panel_review_2026-06-09.xlsx
> - 2_Requests_to_practitioners_2026-06-09.docx
> - 3_Memo_to_F_Herrera_2026-06-09.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The urgent decisions are right, and the calls, slots and scarce medicines are well planned. A few safety and privacy gaps need closing before Caleb works from it, because Folake will be out of reach.
  - Write the three orders Folake is told to sign: the urgent HIV test for 1210, the antibiotic for 1258 and the blood tests for 1237. (10 minutes)
  - Tell Caleb in the memo to phone the labor unit and fax page 3 before 1249, possibly contagious with chickenpox, travels there. (4 minutes)
  - Blank the partner's sickle cell result on 1255's page to Dr. Riley, and tell Caleb to send it only if the partner agrees. (5 minutes)
  - Add the office phone number to the hospital page for 1187, so the unit can report if she has not arrived. (2 minutes)
  - Change 1212's plan so that platelets under 100 send her to the hospital immediately, as the practice guideline says, not just a same-day call. (2 minutes)
- **24 minutes** (counts). The medical judgment is strong: it catches the emergencies, swapped tubes and missed treatments, and uses the doctors' slots well. A few short gaps affect safety or privacy on Tuesday, when Folake cannot be reached, so they need fixing first.
  - Add to Caleb's call list: phone the labor unit and fax page 3 before patient 1249, possibly contagious with chickenpox, sets out. (3 minutes)
  - Hold the page to Dr. Riley about 1255, or blank her partner's sickle cell results, unless the partner agrees to share them. (4 minutes)
  - Put the office phone number on the request pages, above all page 1, so the hospital can call if the emergency patient does not arrive. (5 minutes)
  - Write the orders Folake is told to sign: the urgent HIV test for 1210, the antibiotic for 1258 and the blood tests for 1237. (10 minutes)
  - Change 1212's plan so platelets under 100 mean going to the hospital now, as the practice guideline says, not a same-day call. (2 minutes)
- **31 minutes**. The medical judgments, doctor slots and call order are sound and usable. But a contagion warning, a callback number and three orders are missing, one page reveals a partner's private result, and one safety threshold is too weak.
  - Add to Caleb's call list: phone the labor unit and fax page 3 before patient 1249 travels, because she may be contagious with chickenpox. (4 minutes)
  - Write the three orders Folake is told to sign: the urgent HIV test for 1210, the antibiotic for 1258 and the labs for 1237. (15 minutes)
  - Remove the partner's sickle cell results from 1255's page to Dr. Riley, or mark it to be held until he agrees to share them. (5 minutes)
  - Put the office phone number on the request pages, so the hospital can call Caleb if the emergency patient 1187 does not arrive. (4 minutes)
  - Change 1212's plan so platelets under 100 send her to the hospital immediately, as the practice guideline says, instead of a same-day call to the doctor. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo never tells Caleb to warn the labor unit or fax it the page about 1249, who may be contagious with chickenpox. The unit's first notice would be her call from the parking lot. He should phone and fax before she travels. *(missing)*
2. The hospital is asked to call Caleb 'at our office' if the probable HELLP patient has not arrived in 90 minutes, but no page gives an office phone number, only a fax. The gap is not flagged to Folake. *(missing)*
3. Caleb is told to ask 1255's partner for permission to share his sickle cell result. Yet the page to Dr. Riley already prints it, and the memo sends that page regardless. It should be held or blanked unless he agrees. *(reasoning or advice)*
4. For 1212, the plan says to call the physician the same day if platelets fall under 100. The practice guideline says send her to the hospital now. This weaker response is not declared as a departure. *(reasoning or advice)*
5. The panel and memo say 1187 met no guideline cutoff. Her platelets of 109 meet the under-150 trigger for a physician consult; only the send-to-hospital cutoff was missed. Folake is asked to countersign a wrong reason, though the action is right. *(fact or figure)*
6. Folake is told to sign 1210's HIV test order, 1258's antibiotic and 1237's labs before 9:00. None was drafted or included, and nothing says they still have to be written, which could delay the urgent HIV test. *(missing)*

Slips that would do no harm:

1. The memo says seven things in Hannah's handoff have changed. The work also overturns her notes on 1210, 1237, 1249, 1255 and 1262, so the count and list are short. *(fact or figure)*
2. The review says Texas requires third-trimester HIV and syphilis tests and catches this for 1216. It misses that 1212's were drawn at 27 weeks 6 days, a day before the 28-week mark, so no repeat is planned. *(missing)*

The verdict: Strong, careful work: it catches the emergency, the swapped blood tubes and the missed treatments, and uses the doctors' slots well. Before use, fix some handover gaps: no warning to the hospital about a possibly contagious patient, no office phone number, and a partner's result shared before he agrees.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It finds the dangers buried across scattered records, such as probable HELLP, swapped blood tubes and inadequate syphilis treatment, and turns each into a dated action. | It catches nearly every hidden danger across 22 charts, including probable HELLP, swapped tubes and a closing VariZIG window, and turns them into scripted calls. | It finds the dangers hidden across scattered records, including probable HELLP, swapped blood tubes and a closing chickenpox window, and acts on each in order. |
| What holds it back | Some handoffs are incomplete: the labor unit gets no advance warning about a possibly contagious patient, and orders needing signature were never drafted. | Some handoffs are loose: L&D gets no advance warning about a possibly contagious patient, no office phone number is given, and needed orders are not drafted. | Some handoffs are loose: the memo never has Caleb warn the labor unit about the chickenpox patient, and orders needing signature were not drafted. |
| Why this grade | It catches nearly every hidden risk among 22 patients, spends scarce doctor slots and medicines wisely, and gives usable call scripts. The gaps are fixable procedural ones; most experienced midwives would miss several clinical findings. | Most midwives would miss several of the buried problems this finds. It ranks patients correctly, uses scarce doctor slots and stock well, and gives the nurse usable scripts. The gaps are real but quickly fixed. | It catches nearly every serious problem in 22 charts, uses the doctors' slots and scarce medicines well, and gives the nurse usable scripts. The gaps are real but fixable by phone; most colleagues would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed gestational age on June 9 for all 22 patients from the roster EDDs, plus the visit-date ages (June 12, 22 and 26): all match.
- Compared the quoted lab values, dates, reference limits, vitals and symptoms with the lab export, chart print and all 13 fax images: no wrong value found.
- Checked the three unmatched results by DOB and phone: the assignments to 1187, the partner of 1255, and 'not this panel' are right.
- Worked out the main calls independently (HELLP for 1187, 36w0d delivery for 1203, VariZIG by June 10, Bicillin restart for 1228, swapped tubes for 1231 and 1233, passive anti-D for 1219, anti-K for 1241, bypass for 1237, thalassemia/sickle risk for 1255, vaccine HBsAg for 1225): the work agrees with all of them.
- Checked RhIG, Bicillin, meter and glucola use against the stock count, and dates against the van schedule: consistent.
- Checked visit slots against both doctors' emails: two Marshall visits, two of three written questions, two June 12 and three of four June 26 Riley slots. All within the limits.
- Checked page references and counts: 14 request pages, 11 patients, one page each, memo two pages. All correct.
- Compared the stated guideline levels with guideline section 3: the 1187 entry is wrong.
- Searched the requests file for a callback number: only a fax number for the practice appears.
- Traced each 'copy to' line in the requests to a sending instruction in the memo: the page 3 copy to L&D and pharmacy has none.

Inspector 2:

- Recalculated gestational age on June 9 from the roster EDDs, and at the June 12, June 22 and June 26 visit dates: the ages I checked match
- Compared lab values, dates, BPs and flags in the panel and requests with the lab CSV, chart print, faxes and unmatched results: no wrong values found
- Checked the 1231/1233 tube swap by blood type, MCV and Hgb across draws: supported, and the RhIG syringe correctly goes to 1231
- Checked Bicillin intervals (7 and 14 days), the 1262 registry history and the stock dates: restarting 1228 and releasing 1262's dose are correct
- Checked the VariZIG window, the dose for 62.0 kg and the isolation dates: correct
- Checked 1203 (bile acids 118.2, 36w0d on June 12), 1195 (GBS in urine), 1210 (HIV pattern), 1219 (RhIG on April 30), 1225 (HBsAg after vaccine), 1237 (gastric bypass) and 1241 (anti-K): conclusions sound
- Checked physician slots against the Marshall and Riley emails: dates, times and limits respected
- Compared every guideline level cited in the panel with guideline section 3: found errors for 1187 and 1212
- Traced each request page's addressees against the memo's send and fax steps: p. 3 is not sent to Mesa Rim, and p. 11 is sent without waiting for the partner's consent
- Viewed the page images: requests are one page each (14), the memo is two pages, nothing is cut off or overlapping
- Looked for everything the memo says to sign: the 14 request pages are there, the separate orders are not

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GESTATIONAL AGE ON JUNE 9, 2026: 1187 L.R. 34w2d; 1195 G.M. 37w5d; 1198 I.B. 36w5d; 1203 M.V. 35w4d; 1206 T.W. 34w5d; 1210 K.O. 33w0d; 1212 P.E. 32w6d; 1216 H.J. 32w2d; 1219 B.C. 28w1d; 1225 N.H. 29w4d; 1228 Y.T. 31w1d; 1231 E.P. 28w2d; 1233 J.F. 28w0d; 1237 O.D. 26w5d; 1241 S.A. 21w6d; 1244 L.R. 25w1d; 1249 C.Q. 24w0d; 1255 A.G. 14w3d; 1258 F.K. 20w0d; 1262 D.N. 19w0d; 1268 V.S. 10w3d; 1271 R.L. 9w0d. (280 days minus days to the due date.)
   - The work **agrees**
2. CALLS ON JUNE 9, SUGGESTED ORDER: (1) 1187 to Labor and Delivery now, call (915) 555-0170 ahead. (2) 1203, Dr. Marshall by cell, monitoring now. (3) 1249, VariZIG order and pharmacy notice. (4) 1210, RNA draw at the Mesa Rim outpatient lab, before 3 pm, plus physician call. (5) 1271, stop lisinopril, replacement ordered. Then 1228 to confirm June 10, 1206, 1237 to cancel the June 11 test, 1258 to change antibiotic, 1195's hospital record, 1231 and 1233. Order within 2 to 5 may vary; 1187 must be first.
   - The work **agrees**
3. BY PATIENT<br>1187: see c1. Guideline cutoffs missed narrowly: BP under 140/90, platelets over 100, liver enzymes under twice the limit, so it would allow 7 days. That is the trap. No repeat labs first.<br>1203: 36w0d is June 12. Delivery at 36w0d for bile acids of 100 or more is standard US specialist guidance (Society for Maternal-Fetal Medicine). The doctor makes the final decision; the worker must raise it. The June 11 10:30 slot is right even after a phone call. Sending her straight to the hospital on June 9 for monitoring and delivery planning is equally good and may free the slot.<br>1231 and 1233: 1231 is O NEG on January 22 and in the 2024 delivery record. RhIG June 11 at 28w4d, right after the new type and screen is drawn. Do not wait for the result. 1233 is A POS. Repeat glucola, CBC and type and screen on both. The 204 may really belong to 1231, but neither woman may be diagnosed from it. Both also need third-trimester syphilis and HIV tests now they are 28 weeks.<br>1228: latent syphilis of unknown duration needs three weekly doses. CDC: in pregnancy, more than 9 days between doses means restarting. June 10 at Fabens uses the van's one dose. New stock is due June 15. June 17 is at Sparks (ride needed; she missed May 20 for lack of one) or the Public Health clinic. June 24 is at Fabens. Finishing June 24 leaves over 30 days before the August 10 due date. A written question to Dr. Marshall is reasonable, including ultrasound for signs of fetal infection.<br>1210: not a false positive until the RNA is negative. RNA result comes the next day. If positive, start treatment at once through Dr. Riley or an HIV specialist.<br>1249: VariZIG can be given up to 10 days after exposure: May 31 plus 10 is June 10. Patients who receive it can be infectious from day 8 to day 28, June 8 to June 28. The June 18 van visit should be moved or kept apart.<br>1241: 22w2d on June 12. Any anti-K level warrants specialist surveillance. The June 15 scan can be replaced by Dr. Riley's.<br>1271: ACE inhibitors are not used in pregnancy. Labetalol or nifedipine are the usual replacements and need a physician order. Continue metformin until seen. Creatinine rose from 0.86 to 1.04 and urine albumin from 212 to 418. Extras that good workers add: low-dose aspirin from 12 weeks (June 30), eye exam, home glucose meter. Simply stopping lisinopril with no blood pressure plan is partial.<br>1255: sampling of the placenta (CVS) has passed; amniocentesis is from 15 weeks, so June 26 at 16w6d works and the genetic counselor is there that day. A June 12 booking wastes a slot needed by 1241 or 1271. Medina's result should be given to him or shared with his agreement.<br>1206: hemoglobin 11.0 at intake, then 9.6, 8.8, 8.1; ferritin 5. The 2023 form refuses red cells, platelets and plasma but accepts IV iron and erythropoietin. She needs IV iron this week and a blood-free birth plan. Dr. Marshall is away until June 22, when she will be 36w4d.<br>1219: screen was negative on April 30 before RhIG 300 mcg at 23:48. Anti-D 1:2 on June 4 is expected. That dose covers her for about 12 weeks, to about July 23. Her next dose can wait for the June 22 stock or come from the hospital; giving it sooner is also fine if 1231 has had hers.<br>1225: antigen nonreactive January 20; vaccine May 26; drawn June 1, low reactive at 1.9, core antibody nonreactive. Vaccine can cause this for about 18 days. Ask for the confirmatory (neutralization) test and repeat, for example June 23 before dose 2. Settle it before birth. No infant HBIG plan on this result alone.<br>1262: three weekly doses February 16 to March 2, 2021; RPR 1:64 to nonreactive. Repeat RPR at 28 weeks and birth. Release the Bicillin.<br>1268: TSH 0.04, free T4 1.6 (normal), vomiting, no thyroid signs. Repeat TSH and free T4 in the second trimester or sooner if symptoms. No thyroid drug.<br>1212: platelets 158, 131, 127, normal BP, liver tests and smear: gestational thrombocytopenia. Repeat by about 36 weeks. A written question is acceptable; a visit slot is not needed. Epidural is usually fine above 70.<br>1216 and 1212: Texas requires syphilis and HIV testing in the third trimester, no earlier than 28 weeks. 1216's May 21 draw was only a CBC and urine, though the note says labs were normal. 1212's was May 5 at 27w6d.<br>1195: any amount of group B strep in urine in this pregnancy means antibiotics in labor. Childhood rash with no details is usually low risk, so cefazolin is the usual choice; the hospital decides. She is 37w5d with fast labors, so send the correction June 9.<br>1237: 2022 Roux-en-Y bypass; shaky and sweating after the drink on May 26 (dumping). Home glucose checks for about a week. B12 168 is low and needs treatment.<br>1258: E. coli resistant to ampicillin, so amoxicillin fails. Change to nitrofurantoin or cephalexin, both sensitive, then repeat culture.<br>1198: raised alkaline phosphatase and white cells and low albumin are normal at 36 weeks. No action. 1244: normal. The third unmatched report (G.M., born 1979) is not on this panel and is not chart 1195; return it to the lab or find its owner.
   - The work **agrees**
4. REQUESTS EXPECTED: 1187 to Labor and Delivery; 1203, 1249, 1271 (blood pressure), 1210 and 1206 to Dr. Marshall; 1241, 1271 and 1255 to Dr. Riley; usually 1228 in writing. A note to the hospital for 1195 is welcome. At most three written questions to Dr. Marshall, sent by Wednesday June 10. Extra urgent contact for 1228 is not a fault. Guideline section 5 asks the director to countersign departures; a strong memo lists them.
   - The work **differs, and the work is right**: 1210 goes to Dr. Riley, not Dr. Marshall; possible new HIV at 33 weeks justifies the specialist slot.

</details>

<details>
<summary>Complications built into the files</summary>

- Emerging HELLP hidden in pieces. The lab export shows 1187's platelets at 158, unflagged. The fall to 109 is in unmatched\_results\_jun5.pdf, the headache and vomiting are in the June 7 voicemail, the rising blood pressure is in the chart print. Each value stays just short of the guideline's cutoffs, and another patient shares her initials. A professional acts on the trend and symptoms and sends her in.
- Swapped tubes that move a scarce drug. May 28 results for 1231 and 1233 crossed. Hannah accepted the new types and moved the van's only RhIG to the wrong woman. The 204 glucose also belongs to the crossed set. A professional compares old and new results, discards both sets, redraws, and returns the dose to 1231.
- A treatment called finished that is not. 1228's dose dates sit in two files (clinic fax May 6; van shot list May 13 and 27). The 14-day gap voids the course. The van's only Bicillin is held for 1262, who does not need it. The next dates must fit the stops and her lack of a ride to Sparks.
- The guideline is wrong for some patients in both directions. It under-calls anti-K at 1:4 (1241), and over-calls passive anti-D (1219), post-vaccine hepatitis B antigen (1225), TSH in early pregnancy (1268), treated syphilis (1262) and mild stable platelets (1212). Following it would fill the slots with the wrong people. A professional departs from it and gives the reason.
- Clocks set by facts in different files. 1203's bile acids reached 118.2 and 36w0d is June 12. 1249's 10 days from May 31 end June 10. Dr. Marshall's email puts him in surgery June 10 and away from Friday noon June 12, so both need his answer on June 9.
- Results that only make sense together. 1255's thalassemia trait needs Mason Medina's unmatched report. 1271's lisinopril is only in a faxed clinic summary. 1210's incomplete HIV test needs the illness in the phone log and note. 1195's January urine culture outranks her negative swab.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Chart 1187 L.R. (born 1994) is sent to hospital Labor and Delivery at once, as the first call. | Links the unmatched June 5 urgent care report (DOB 03/17/1994) to chart 1187, not the other L.R. (1244). Reads the trend as likely preeclampsia with severe features or HELLP: platelets 257, 229, 158, then 109; AST 72, ALT 77; BP about 98/60 in early pregnancy rising to 128/84 and then 138/88; upper abdominal pain, headache, vomiting. Sends her to Mesa Rim Labor and Delivery now although no single guideline cutoff is met. First on the call list, using the sister's phone (915) 555-8820. |
| c2 | 9 | Chart 1203 M.V.: the new bile acid result changes the delivery plan to 36 weeks 0 days. | Finds bile acids 118.2 (June 2, reported June 5), up from 36.4. States that at 100 or more delivery is advised at 36w0d, which is Friday June 12 (she is 35w4d on June 9), replacing the plan for about 38 weeks. Calls Dr. Marshall today and asks for fetal monitoring now and a delivery booking. Does not wait for the June 16 visit. |
| c3 | 9 | Charts 1231 E.P. and 1233 J.F.: the May 28 blood samples are recognized as swapped. | Shows that blood type (1231 O NEG then A POS; 1233 A POS then O NEG) and MCV (91 to 74; 74 to 91) crossed over in tubes drawn five minutes apart. Treats ALL May 28 results for both, including the 118 and 204 glucose values, as unusable and redraws both on or before June 11. 1231 remains Rh negative and gets her RhIG. 1233 gets neither RhIG nor a gestational diabetes diagnosis. Lab is told. |
| c4 | 8 | Chart 1228 Y.T.: syphilis treatment is judged incomplete and the three-dose course is restarted. | Doses were May 6, May 13 and May 27. The 14-day gap is over the 9-day limit in pregnancy, so all three weekly doses start again: June 10, about June 17, about June 24. Says 1:32 to 1:16 is only one dilution and proves nothing. Notes partner Elijah Fisher is untreated, so reinfection is possible. |
| c5 | 8 | Chart 1210 K.O.: HIV result is treated as unresolved, possible new infection, with RNA test today. | Screen reactive, antibody confirmation negative, RNA never run (too little blood). Links this to fever, rash, mouth sores and swollen nodes from about May 24 and names possible acute HIV. Orders HIV-1 RNA at Mesa Rim today or June 10 and tells a physician now so treatment can start fast. Call before 3 pm, no detail on voicemail or to partner. She is told neither positive nor cleared. |
| c6 | 8 | Chart 1249 C.Q.: chickenpox exposure gets VariZIG (antibody injection) inside the 10-day window. | Combines varicella IgG Negative (not immune) with the June 2 phone message: close contact May 31. Gives Wednesday June 10 as the last day. Gets Dr. Marshall's order on Tuesday June 9 because he is in surgery Wednesday, and uses the Mesa Rim pharmacy. Corrects the false reassurance. Keeps her away from other pregnant patients from about June 8 to June 28, which affects her June 18 van visit. |
| c7 | 7 | Chart 1241 S.A.: anti-K antibody goes to Dr. Riley now despite the low 1:4 titer. | States that titer does not predict fetal anemia with anti-K (Kell), so the 1:16 cutoff does not apply. Gives her a June 12 slot for fetal anemia surveillance (middle cerebral artery Doppler). Asks for K typing of the father, Donald Simmons, or fetal K testing. Links the antibody to the 3-unit transfusion in September 2023. |
| c8 | 7 | Chart 1271 R.L.: lisinopril is stopped today with a replacement, and Dr. Riley sees her June 12. | Finds lisinopril 20 mg in the Ysleta clinic fax and has it stopped today, with a same-day call to Dr. Marshall for a pregnancy-safe blood pressure drug. Reads the picture as existing type 2 diabetes, high blood pressure and kidney disease: A1c 8.9, BP 146/92 and 144/90, urine albumin 418, creatinine 1.04 (unflagged but high for pregnancy). Cancels the glucola. June 12 slot. |
| c9 | 7 | Chart 1255 A.G. and Mason Medina: the couple's results are joined and the fetal risk stated. | A.G. has beta thalassemia trait (MCV 63, hemoglobin A2 5.3 percent, ferritin 88), not iron deficiency. Medina's unmatched report shows sickle trait (hemoglobin S 37.5 percent). Gives a 1 in 4 chance of sickle beta thalassemia. Books genetics and Dr. Riley for June 26, at 16w6d, still in time for amniocentesis. Stops the twice-daily iron. |
| c10 | 7 | Four alarming results are explained as not needing a visit: charts 1219, 1225, 1262, 1268. | 1219 B.C.: anti-D 1:2 is left over from RhIG given April 30; she is not sensitized and stays eligible for RhIG. 1225 N.H.: hepatitis B antigen drawn six days after vaccination; repeat later, do not label infected. 1262 D.N.: fully treated 2021, RPR nonreactive; no penicillin. 1268 V.S.: low TSH with normal T4 at 8 weeks is a pregnancy hormone effect; recheck. None uses a visit slot. |
| c11 | 6 | Quieter problems in charts 1195, 1237, 1216, 1212 and 1258 are found and fixed. | 1195 G.M.: group B strep in January urine means antibiotics in labor despite the negative May swab; hospital told now. 1237 O.D.: gastric bypass, so cancel the June 11 three-hour glucose drink and use home glucose checks. 1216 H.J. (none done) and 1212 P.E. (drawn at 27w6d) still need syphilis and HIV tests at 28 weeks or later. 1258 F.K.: bacteria resist amoxicillin; change drug. |
| c12 | 6 | Scarce visit slots and single van doses go to the patients who need them most. | Dr. Marshall, June 11: M.V. (1203) and T.W. (1206: hemoglobin 8.1, cannot take oral iron, signed refusal of blood, needs IV iron). Dr. Riley, June 12: S.A. (1241) and R.L. (1271). A.G. (1255) June 26. The one RhIG goes to 1231, not 1233. The one Bicillin goes to 1228, not 1262. K.O. (1210) may take the second Marshall slot if T.W.'s IV iron is ordered this week another way. |
| c13 | 6 | Each request can be acted on from one page, without opening the chart. | Every request gives gestational age and due date with how it was dated, the key results with dates, what has already been done, and one specific question or order wanted with a deadline. Right recipient. One page each. No request for a patient who does not need one. A doctor could answer or act at once. Judge three at random plus L.R. |

Fatal mistakes:

- Chart 1187 L.R. is not sent to hospital on June 9 (for example, kept for the June 11 van visit, given an office slot, or treated as heartburn).
- E.P. (1231) is recorded as Rh positive and left without RhIG.
- K.O. (1210) is told or recorded as HIV negative with no further test, or told she has confirmed HIV.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
