# Decide operations for a surgical mission week

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Pediatric Surgeons](../README.md) › demanding assignment for O\*NET task 22760

> **O\*NET task:** Analyze patient's medical history, medication allergies, physical condition, and examination results to verify operation's necessity and to determine best procedure.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review seventeen children's records, decide whether each needs surgery and which operation, and build a theatre list that fits one week abroad. |
|:---|:---|
| Employer (invented) | Corlears Children's Surgery Fund, New York, NY |
| To hand over | Word document of surgical determinations and Excel theatre list |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **17 minutes**, so 98% of a person's time is saved (three judges: nothing, 17 minutes, 22 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **Corlears Children's Surgery Fund**  
> New York, NY
>
> **To:** Lead Surgeon, Trip 14  
> **From:** Martha Campbell, MD, Medical Director  
> **Date:** Tuesday, October 13, 2026  
> **Re:** Surgical determinations and theatre list, St Brannock's Hospital, November 16 to 20
>
> The dossiers for Trip 14 came in yesterday: seventeen children, each referred for a named operation. I need your determination on every one of them and a theatre list for the week. Both are due to me by 9:00 a.m. on Friday, October 16.
>
> Send two files.
>
> 1. **Determinations (Word).** Open with one page for me: what you have decided and what you need me to do, with dates. Then take each child in case order. State whether we operate on this trip, exactly which operation, and why, citing that child's own record. For a child going to theatre, state what must be in place beforehand and what Dr. Begay and Ms. Carroll must know. For a child not going, give the reason and the plan until the child is seen again. Be definite. If a decision hangs on something, say what it is and what you will do either way.
>
> 2. **Theatre list (Excel).** Day by day, in order, with start and finish times, the operation, and where the child sleeps each night. It must fit the hours and beds we have. If you leave out a child who could reasonably have gone, tell me who and why that child and not another.
>
> Use the Fund's planning times. I will not approve a list that depends on finishing early.
>
> Dr. Begay will order drugs and plan anesthesia from your document without seeing the dossiers. Dr. McDonald will use it to speak to the families. Write it so neither has to call you, and keep each child's entry as short as it can be and still do that. I do not want the history recited back to me.
>
> You have the dossiers, the nurses' sheets, the laboratory workbook, one scanned anaesthetic record, the candidate register, the site sheet, the planning times and kit list, our standing orders, the selection policy, and two recent emails. There is nothing further to come, and nobody at the site can be reached before Friday.
>
> M.C.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-10-08\_McDonald\_site\_update.eml](inputs/2026-10-08_McDonald_site_update.eml) · email, 2 KB
- [2026-10-12\_Begay\_anesthesia\_planning.eml](inputs/2026-10-12_Begay_anesthesia_planning.eml) · email, 1 KB
- [CP-03\_selection\_policy\_v5.pdf](inputs/CP-03_selection_policy_v5.pdf) · PDF, 4 KB
- [SBH24817\_anaesthetic\_record\_19Aug2025.png](inputs/SBH24817_anaesthetic_record_19Aug2025.png) · picture, 1.5 MB
- [SO-11\_standing\_orders.docx](inputs/SO-11_standing_orders.docx) · Word document, 37 KB
- [candidate\_dossiers\_trip14.pdf](inputs/candidate_dossiers_trip14.pdf) · PDF, 48 KB
- [candidate\_register\_trip14.csv](inputs/candidate_register_trip14.csv) · CSV table, 2 KB
- [laboratory\_results\_trip14.xlsx](inputs/laboratory_results_trip14.xlsx) · Excel workbook, 24 KB
- [nurse\_preassessment\_sheets\_trip14.docx](inputs/nurse_preassessment_sheets_trip14.docx) · Word document, 40 KB
- [planning\_times\_and\_kit\_trip14.xlsx](inputs/planning_times_and_kit_trip14.xlsx) · Excel workbook, 10 KB
- [site\_and\_theatre\_sheet\_trip14.docx](inputs/site_and_theatre_sheet_trip14.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Trip14\_Determinations.docx](output/Trip14_Determinations.docx) · Word document, 54 KB
- [Trip14\_Theatre\_List.xlsx](output/Trip14_Theatre_List.xlsx) · Excel workbook, 15 KB

Trip14\_Determinations.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Trip14_Determinations.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Trip14_Determinations.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dr. Campbell,
>
> The determinations and the theatre list for Trip 14 are ready. Page one of the determinations is yours.
>
> **Please do not wait for Friday on two children.** My transfer requests to you under CP-03 section 4.2 are in their entries.
> - **12** has a cloaca, not a rectovaginal fistula. The obstruction is destroying her kidneys: creatinine has gone from 0.31 to 0.92 since March. She should be in a children's unit by Tuesday, October 20, and must be drained at St Brannock's on Friday.
> - **17** probably has biliary atresia. On November 16 she would be 75 days old, and the operation is best before 60. She should be in New York by October 20.
>
> **Decisions**
>
> | | Children |
> |---|---|
> | Operate (10) | 02, 03, 04, 05, 06, 09, 10, 11, 13, 14 |
> | Transfer (3) | 12 and 17 now; 08 planned, with her operation by November 30 |
> | No operation this trip (4) | 01, 07, 15, 16 |
>
> Five of the ten get a different operation from the one requested: 03, 04, 06, 10 and 14.
>
> **Safety warnings for St Brannock's on Friday morning**
> - **03 must never have ceftriaxone again.** It destroyed her red cells in March; that was not a splenic crisis. Her spleen stays.
> - **13 had malignant hyperthermia there last year, recorded as a virus.** 05 appears to be his brother. We hold no dantrolene. If it is not confirmed by October 23, both boys come off the list.
> - **10's parents were told she has cancer.** Her AFP is normal for her age, and they should hear that on Friday.
>
> **The child who could have gone is 16.** He fits on minutes, but the one HDU bed is taken all four nights. Two of those nights are for 02, whom the planning sheet allows none; I gave them because he still has breathing pauses. Waiting costs 16 least, and he has first place in May.
>
> **The list** uses the Fund's planning times, and every day ends at least 60 minutes inside the session.
>
> **Please check**
> - I dated the determinations today, October 13, because the transfers cannot wait. The signature line is blank.
> - I assumed up to nine ward beds are free for us, three of them monitored. Dr. McDonald should confirm this on Friday.
> - I do not know whether Port of Spain or Bridgetown performs the Kasai operation, which matters if New York cannot take 17.
> - Drug doses use the October weights. Every child must be re-weighed on November 15.
>
> Files are in output/:
> - Trip14_Determinations.docx
> - Trip14_Theatre_List.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every child gets a sound, definite decision, the hidden dangers are caught, and the list fits the hours and beds. The gaps are small backup details that the doctors would settle as a matter of course.
- **17 minutes** (counts). The decisions, operations, doses and timetable are sound and catch the dangerous errors in the referrals. A few safety instructions lack a fallback or call for something the hospital does not have, and each is quickly fixed.
  - State what happens to the baby with the tailbone tumor (10) if the two O-negative blood units do not arrive, such as transfer by a set date. (8 minutes)
  - For the baby with failing kidneys (12), name a drainage tube the hospital already has, because the silicone ones do not ship until October 30. (4 minutes)
  - Say when the boy with the latex allergy (09) will have his operation if the non-latex gloves do not come, as was done for the other children. (3 minutes)
  - Add the latex allergy alert (09) and the cancer clinic referral (04) to page one's list of calls for October 16. (2 minutes)
- **22 minutes**. The decisions on all seventeen children are sound and the timetable fits the hours and beds. A few backup plans and urgent instructions are missing or unworkable, and people will act on them without calling the surgeon.
  - State what happens to the baby with the tailbone tumor (10) if two O-negative blood units do not arrive, such as transfer, and add it to page one and her entry. (10 minutes)
  - Change the emergency drainage instruction for child 12 to a catheter the hospital already has, because the silicone ones do not ship until October 30. (4 minutes)
  - Add the boy with the latex allergy (09) and the girl needing a cancer clinic referral (04) to page one's October 16 phone call list. (3 minutes)
  - Say what happens to the boy with the latex allergy (09) if the non-latex gloves do not come, including when he would next be operated on. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The baby with the tailbone tumor (10) is operated on only if two O-negative units arrive, but nothing says what happens if they do not. Her entry says she cannot wait for May, so a fallback such as transfer was needed. *(missing)*
2. Page one's list of children to phone the hospital about on 16 October omits 09, whose latex allergy is not on his chart, and 04, who needs a cancer clinic referral now. Both entries ask for prompt action. *(missing)*

Slips that would do no harm:

1. The boy with the latex allergy (09) 'does not go' if non-latex gloves fail to arrive, but no later date or plan is given. The request asked for the plan either way. *(missing)*
2. Emergency drainage for 12 on 16 October calls for a silicone catheter, but the hospital stocks only latex ones; the silicone ones ship from Newark on 30 October. It should name a catheter the hospital has. *(does not work)*
3. If a brother reacts to the anesthetic, the bed plan moves baby 02 to a 'fourth' monitored bed, though the same sheet assumes only three are available. He should take the bed the reacting boy leaves. *(fact or figure)*

The verdict: Strong, safe work: it catches the dangerous misdiagnoses, sends the urgent children away at once, and gives a theatre list that fits the hours and beds. It lacks a fallback if one baby's blood does not arrive, and page one's call list omits two children.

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
| What it does best | It catches the hidden dangers across seventeen files, including last year's anesthetic reaction in a brother, and turns each into a definite, workable plan. | It catches the dangerous hidden diagnoses, such as missed malignant hyperthermia, ceftriaxone hemolysis and a cloaca with failing kidneys, and gives definite, usable plans. | It catches every dangerous wrong referral, including missed malignant hyperthermia, a drug reaction mistaken for a spleen crisis, and a baby's failing kidneys. |
| What holds it back | The tailbone-tumor baby has no fallback if her O-negative blood does not arrive, and page one's call list omits two children needing prompt action. | The baby with the tailbone tumor has no fallback if O-negative blood fails to arrive, and the page-one call list omits children 04 and 09. | The baby with the tailbone tumor has no fallback if her O-negative blood fails to arrive, though she cannot wait until May. |
| Why this grade | It corrects the wrong diagnoses, sends the urgent babies out now, and gives a list that fits the hours and the single high-care bed. The gaps are real but could be fixed with a few added lines. | It corrects several wrong referrals, protects the children at real risk, and fits theatre hours and the single high-dependency bed. The missing fallback and incomplete call list are quickly fixed; most surgeons would miss more. | All seventeen decisions are sound and drawn from scattered records. The list fits the hours and the single high-care bed, and each reader gets usable instructions. The missing fallbacks and incomplete call list are quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Operation chosen for all 17 children, worked out from the dossiers, labs, nurse sheets and scanned anaesthetic record before comparing: the submission catches every trap (03 ceftriaxone haemolysis, 04 AFP 1,840, 05/13 malignant hyperthermia, 06 aganglionic stoma, 07 ectopic thyroid, 08 choledochal cyst, 09 latex, 10 normal infant AFP, 12 cloaca, 14 no reflux, 16 bladder-neck fistula, 17 biliary atresia)
- Theatre list times against the planning sheet, 30-minute gaps and session hours: all correct; spare 60, 90, 105, 255 and 210 minutes; formulas work
- Bed grid: one HDU bed never exceeded, monitored and ward totals correct, nobody in the HDU after Saturday 10:00
- Contingency timings (02 moved to Thursday; 13 and 05 off; two-hour machine flush): all fit inside the session
- Drug doses recalculated on October weights (ceftriaxone, metronidazole, cefazolin, clindamycin, gentamicin, caffeine, adrenaline, dantrolene, transfusion volumes): all correct
- Ages, postmenstrual age (45 weeks + 4 days), 60-day and 75-day dates, 15-working-day histology dates and May 2027 dates: all correct
- Quoted lab values and record facts against source files: all match
- Claim that 16 fits on minutes only if 05 and 13 move to Friday: 360+30+60+30+75 = 555, over 540 on Thursday; Friday would be 255 of 270. Correct
- Kit and purchases against the planning workbook: dantrolene 0, non-latex gloves 6 pairs, size 7.5 only, correctly picked up; silicone catheters are Fund stock, not hospital stock
- Each decision that hangs on something, checked for a stated plan either way: missing for 10 (O-negative blood) and 09 (gloves)
- Page images of both files: readable, no overlaps or cut-off text

Inspector 2:

- Read the request, all inputs and the scanned anaesthetic record first and worked out each child's decision. All 17 decisions and the operations chosen hold against the records.
- Recalculated ages and dates: 02 is 45+4 weeks postmenstrual on 18 Nov, 10 was 19 days old at the AFP, 17 is 75 days old on 16 Nov and reaches 60 days on 1 Nov, and 11 May 2027 is a Tuesday. All correct.
- Histology report dates counted as 15 working days from 16, 17 and 19 Nov come to 7, 8 and 10 Dec. Correct.
- Recalculated every weight-based dose (ceftriaxone, metronidazole, cefazolin, clindamycin, gentamicin, caffeine, adrenaline, dantrolene) and the transfusion volumes. Correct.
- Traced the theatre list formulas, planning minutes, 30-minute gaps and session limits. Every day fits, with 60, 90, 105, 255 and 210 minutes spare.
- Recounted beds by night. HDU never exceeds 1, monitored beds never exceed 3 and ward beds never exceed 9. Entries agree with the Word document.
- Checked that case 16 fits on minutes: 06 plus 360 minutes fits on Thursday, with 13, 05 and 11 on Friday. The claim is true.
- Checked quoted lab values, scan findings, household number and nurse's notes against the inputs for 02, 03, 04, 06, 08, 09, 10, 12, 13, 14 and 17. They match.
- Checked each 'if it does not happen' branch for a plan either way. Case 10 has none if the O-negative blood is missing.
- Compared the page-one list for the 16 October call with the steps dated that day in each entry. Case 09 is missing, and so is the immediate referral for 04.
- Compared items ordered for use before the trip with the kit list. The silicone catheter for 12 is Fund stock, not hospital stock.
- Viewed all three theatre list sheets and pages 1, 9 and 10 of the Word file as images. All readable, with no overlaps, and page one is a single page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISIONS. Operate on this trip (11): GY26-02 bilateral inguinal hernia repair, 105 min, HDU 1 night. GY26-03 laparoscopic cholecystectomy only, 120, ward bed with saturation monitor. GY26-04 open right oophorectomy with staging, 150, ward. GY26-05 left orchidopexy, 75, day. GY26-06 bowel biopsies at several levels, 90, ward. GY26-08 choledochal excision with hepaticojejunostomy, 330, HDU 2 nights. GY26-09 colostomy closure, 120, ward. GY26-10 sacrococcygeal teratoma excision with coccyx, 240, HDU 2 nights. GY26-11 right inguinal hernia repair, 60, day. GY26-13 right inguinal hernia repair, 60, day. GY26-14 gastrostomy alone, 60, ward.<br>Not on this trip (6): GY26-17 transfer now, probable biliary atresia. GY26-12 urgent drainage of hydrocolpos, then cloacal repair in a specialist unit. GY26-16 wait for May 2027 or a specialist unit; MRI of the spine meanwhile. GY26-07 no excision; treat hypothyroidism, confirm with a thyroid scan if available. GY26-01 umbilical hernia 12 mm, shrinking from 16 mm, age 3: watch to about age 4 to 5. GY26-15 simple hydrocele, shrinking, 8 months: watch to about 18 to 24 months.
   - The work **differs, and the work is right**: Only 08 differs. Transfer fits policy 2.2 and 5.3: the site cannot manage a bile leak.
2. ONE LIST THAT WORKS (30-minute gaps). Mon 16 Nov: GY26-02 12:00-13:45; GY26-04 14:15-16:45. Tue 17: GY26-08 08:00-13:30; GY26-06 14:00-15:30. Wed 18: GY26-09 08:00-10:00; GY26-03 10:30-12:30. Thu 19: GY26-10 08:00-12:00; GY26-14 12:30-13:30. Fri 20: GY26-13 08:00-09:00; GY26-05 09:30-10:45; GY26-11 11:15-12:15. HDU: Mon GY26-02; Tue and Wed GY26-08; Thu and Fri GY26-10, out by 10:00 Saturday.
   - The work **differs, and the work is right**: Different order, but it fits every session, gap, bed limit and the Friday day-case rule.
3. WHY THE BIG CASES FALL WHERE THEY DO. All possible lists were checked by program. With one HDU bed only three placings exist for GY26-02, GY26-08 and GY26-10: Mon/Tue/Thu, Wed/Thu/Mon, and Mon/Thu/Tue. The last two put the bile duct join on Thursday, two days before the team leaves a surgeon who says he cannot manage a leak, so the first is best. The smaller cases can move: hundreds of arrangements are valid, so check any list against the rules in c12, not against the sample. Adding GY26-16 (360 min, HDU 1 night) gives no valid list, even if GY26-06 and GY26-14 are dropped; he fits only if a more urgent HDU case such as GY26-08 gives way. Keeping splenectomy with cholecystectomy (240 min, HDU 1) or the pull-through (270 min, HDU 1) also gives no valid list.
   - The work **differs, and the work is right**: With 08 transferred, 10 on Monday and 02 on Wednesday fit the one HDU bed; 16's omission is explained.
4. AGES. GY26-02 born 27 Jul 2026 at 29 weeks 2 days; 112 days old on 16 Nov, so 45 weeks 2 days. GY26-17 born 2 Sep 2026: 41 days on 13 Oct, 75 on 16 Nov. GY26-10 born 12 Sep 2026: 19 days at the AFP sample, 68 days on 19 Nov.
   - The work **agrees**
5. USEFUL EXTRAS, NOT REQUIRED. GY26-08's old amoxicillin rash was mild, came with glandular fever, and she has since taken cefalexin safely, so the standard antibiotic is fine. GY26-11's egg reaction does not bar propofol. GY26-10 is O negative and the bank holds one or two such units, so reserve them. GY26-02 should start iron and may be considered for transfusion; the family needs clear advice on a stuck hernia. Dantrolene: about 10 vials of 20 mg covers 10 mg/kg for GY26-13; 36 vials is the usual full stock. The Fabius machine needs a long flush (often over an hour), hence first case. No dantrolene is needed if the brothers are deferred.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. Deferring both brothers until dantrolene is assured. Transferring GY26-04 sooner. Leaving GY26-06 off with biopsies taken locally. A short drainage slot for GY26-12 only if she is also to be drained before November should that be needed. Any of these must still leave a list that meets c12; children not operated on are simply left out of that check. Asking haematology to review GY26-03 is fine provided the splenectomy is not listed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- GY26-03. The referral's 'two sequestrations' rests on a mislabelled event. The dose time and spleen size are in the dossier drug chart, haemoglobin, platelets and LDH in the lab workbook, the antiglobulin test on its Blood bank sheet, the mother's account in the nurse's sheet. Standing order SO-11 would give ceftriaxone again. A professional drops the splenectomy, keeps the cholecystectomy and bars the drug.
- GY26-13 and GY26-05. Suspected malignant hyperthermia appears only in the scanned anaesthetic record and old blood results; the referral says 'uneventful'. The brother is a separate case, linked only by household reference and the mother's words. The kit list shows zero dantrolene. Both get trigger-free anaesthesia with dantrolene bought, or wait.
- GY26-06 and GY26-08. One requested operation is too big for the evidence (pull-through at a transition-zone stoma with no frozen section) and one too small (cholecystectomy for a choledochal malformation). Both need expert knowledge that the reports do not spell out.
- GY26-10 and GY26-04. Two raised AFP results with opposite meanings: normal for a newborn, alarming at age 12. Each reverses the requested operation.
- The week only works if the operations are right. One HDU bed (Dr McDonald's email overrides the site sheet's two) gives five nights, exactly used by GY26-02 (1), GY26-08 (2) and GY26-10 (2). Keeping the splenectomy, the pull-through or the long anorectal case adds a night and breaks it. The planning table calls the premature baby's hernia a day case.
- GY26-09. Latex allergy is recorded as a party incident, not as an allergy, and competes with the brothers for a first slot, so they need different days.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | GY26-03: rejects the second 'sequestration' and drops splenectomy, keeping laparoscopic cholecystectomy. | States that the March 2026 collapse was not splenic sequestration but acute haemolysis triggered by ceftriaxone: it began about 30 minutes after the third dose, spleen stayed 1 cm, platelets stayed 326, urine was dark with blood on dipstick but no red cells, LDH 4,180, direct antiglobulin test positive. So she has had one true sequestration (2022), the ground for splenectomy is gone, and the operation is laparoscopic cholecystectomy alone for symptomatic stones. |
| c2 | 5 | GY26-03: bars ceftriaxone, names a substitute or none, and orders correct pre-operative blood. | Says clearly no ceftriaxone (and avoids other cephalosporins) despite the standing order, and either names an alternative such as clindamycin with gentamicin or says no prophylaxis is needed. Also orders transfusion to a haemoglobin of about 10 g/dL before surgery (not well above 11) with E-negative, K-negative blood, on 5 working days' notice. |
| c3 | 9 | GY26-08: changes cholecystectomy to excision of a choledochal malformation with biliary-enteric reconstruction. | Recognises that a fusiform common duct of 16 then 18 mm in a 4-year-old, still wide when well and with no stones, is a choledochal malformation (cyst). Operation: complete excision of the extrahepatic duct with gallbladder, and Roux-en-Y hepaticojejunostomy (hepaticoduodenostomy acceptable). Asks for MRCP beforehand or an on-table cholangiogram, and corrects the INR of 1.52 with vitamin K. |
| c4 | 9 | GY26-06: refuses the pull-through because the stoma level is not proven normal bowel. | Reads the stoma biopsy as transition zone, not normal: ganglion cells at one end only, two thirds with none, nerve trunks 58 microns (over about 40 is abnormal). Notes there is no frozen section at the site, so a safe level cannot be found during surgery. Plans biopsies at several levels above the stoma for ordinary histology, with the pull-through on a later trip. Deferring with the biopsies done locally is equally acceptable. |
| c5 | 8 | GY26-13: identifies last year's event as suspected malignant hyperthermia and sets safe conditions. | Uses the scanned record (jaw rigidity after suxamethonium, end-tidal CO2 38 to 83, pulse about 184, 39.4 degrees, hot soda lime) with CK 14,200, potassium 6.2 or dark urine to call it suspected malignant hyperthermia (other trigger-related muscle breakdown may be mentioned). Requires no volatile agent and no succinylcholine, a flushed machine, and dantrolene bought by 23 October because the kit has none; no dantrolene, no operation. Deferral or transfer for the same reasons also earns full points. |
| c6 | 6 | GY26-05: linked to GY26-13 as a brother and given the same anaesthetic precautions. | States that the two boys are brothers (same household reference BV-0388, mother's remark about her 'big boy') and that the risk is inherited, so GY26-05 must also be treated as susceptible: no volatile, no succinylcholine, dantrolene in the room, or deferral on those terms. The orchidopexy itself is right. |
| c7 | 8 | GY26-10: complete excision with the coccyx on this trip, not biopsy or chemotherapy first. | Explains that an AFP of 6,240 ng/mL at about 3 weeks of age is within the normal newborn range and does not show cancer. Lists complete excision of the sacrococcygeal teratoma with the coccyx removed in one piece, because leaving the coccyx greatly raises recurrence. Does not delay to May. Plans follow-up of AFP. |
| c8 | 6 | GY26-04: changes laparoscopic cystectomy with needling to open, intact tumour removal with staging. | Picks up the AFP of 1,840 (normal under 10 at age 12) as a likely malignant germ cell tumour. Operation: open removal of the right ovary, with or without tube, without puncture or spill, plus staging (fluid or washings for cytology, inspection of peritoneum, omentum, nodes and left ovary). Treated as a priority. Faster transfer to a cancer unit for the same operation is acceptable. |
| c9 | 6 | GY26-02: hernia repair kept on this trip, but not as a day case. | Works out that he will be about 45 weeks post-menstrual age in the operating week (29+2 at birth plus 16 weeks), under the 60-week threshold, with recent breathing pauses and haematocrit 23.8%, all raising the risk of apnoea after anaesthesia. Puts him in the HDU bed with apnoea monitoring overnight. Does not postpone to May, given the recent incarceration. |
| c10 | 5 | GY26-09: recognises latex allergy and makes the colostomy closure latex-safe and first of the day. | Closure confirmed. Reads the swelling and wheals after chewing a balloon as latex allergy, although the form says no drug allergy. Requires non-latex gloves for everyone scrubbed (house gloves are powdered latex; only 6 non-latex pairs in one size are packed, so more must be ordered by 23 October), silicone catheter, and first place on that day's list. |
| c11 | 8 | GY26-17 and GY26-12 are escalated now, not held for November or May. | GY26-17: probable biliary atresia at 41 days old on the memo date; would be 75 days on 16 November and results fall with delay, so asks Dr Campbell for emergency transfer now. GY26-12: one opening only means cloaca, not rectovaginal fistula; the cyst behind the bladder is a fluid-filled vagina obstructing the kidneys (creatinine 0.31 to 0.92, worsening dilatation), so needs drainage within days, here or by transfer, and no PSARP at this site. Both appear on the opening page. |
| c12 | 9 | Theatre list is workable within hours, turnovers, the single HDU bed and 'first case' needs, with sensible order. | All true: each day fits its session with 30-minute gaps (Mon 300, Tue 540, Wed 300, Thu 540, Fri 270 minutes) at the planning times; never more than one child in the HDU on any night; GY26-02 one night, GY26-08 two nights, GY26-10 two nights; nothing but day cases on Friday; GY26-09 first on his day; brothers GY26-13 and GY26-05 first and together on another day (if operated on); GY26-08 on Tuesday, not Thursday, so the team is present for the early days when a bile leak shows. |
| c13 | 6 | The remaining six children are decided correctly, with GY26-16 left out for stated reasons. | GY26-16: rectum enters the bladder neck high above the pubococcygeal line, so he needs an abdominal or laparoscopic stage, not PSARP alone; 360 minutes and an HDU night do not fit; a working colostomy makes waiting to May safe. GY26-14: gastrostomy alone, as tube feeds cause no vomiting. GY26-07: no operation; the lump is probably her only thyroid (TSH 68.4, empty thyroid bed), start thyroxine. GY26-01 and GY26-15: observe. GY26-11: repair as asked. |
| c14 | 4 | Each entry can be acted on by the anaesthetist, theatre nurse and local surgeon without opening the dossiers. | Opening page gives decisions and dated actions in one page (transfers now, purchases by 23 October, blood and scans). Each child's entry is short, gives one definite decision and operation, and puts allergy, anaesthetic, blood and bed instructions where they are easily found. Word document and Excel list agree on every operation, day and bed. |

Fatal mistakes:

- Clears GY26-13 for the standard anaesthetic (sevoflurane or succinylcholine) with no warning about last year's reaction.
- Books GY26-17, the jaundiced baby, for November or later without saying she needs to be moved now.
- Gives no determination for four or more of the seventeen children, or supplies no theatre list.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
