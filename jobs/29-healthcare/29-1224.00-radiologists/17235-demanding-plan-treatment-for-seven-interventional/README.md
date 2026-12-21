# Plan treatment for seven interventional radiology patients

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › demanding assignment for O\*NET task 17235

> **O\*NET task:** Develop treatment plans for radiology patients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A covering interventional radiologist decides and writes treatment plans for seven referred patients and builds a workable timetable with medicine instructions and calls. |
|:---|:---|
| Employer (invented) | Calumet Public Hospitals System (Archer General Hospital), Chicago, IL |
| To hand over | Word document of seven treatment plans (12 pages or fewer) and Excel timetable with medicine instructions and call list |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **27 minutes**, so 96.2% of a person's time is saved (three judges: 23 minutes, 27 minutes, 30 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Covering attending, Interventional Radiology  
> **From:** Linda Schultz, MD, Interventional Radiology, Archer General Hospital, Calumet Public Hospitals System  
> **Date:** Friday, 16 October 2026, 16:00  
> **Re:** Treatment plans for seven patients, requests IR-26-1038 to IR-26-1047
>
> Dear Colleague,
>
> I begin leave this evening, and the service, including weekend call, passes to you from the time of this note. Seven patients have been referred for interventional treatment and none has a treatment plan on file. I should be grateful if you would prepare them.
>
> The packet contains the requests, imaging and procedure reports, laboratory results, intake and medication records, chart abstracts, and correspondence from Dr. Marquez and Dr. Guzman. Mr. Zhou has drafted a timetable and has begun calling patients, but nothing in it has been approved by an attending. It is yours to confirm or change. The service operating information sets out rooms, anesthesia time and stock.
>
> Please prepare two documents:
>
> 1. **Treatment plans (Word, .docx), no more than 12 pages.** One plan for each patient, setting out the treatment you have decided upon and why, how and when it is to be done, preparation and medicines, the conditions for going ahead or stopping, and aftercare and follow-up. Please put a one-page summary of all seven at the front.
>
> 2. **Timetable (Excel, .xlsx).** The seven patients from this evening onward, as far ahead as your plans require, with room, anesthesia or sedation, and dated instructions for each medicine to be stopped, changed or restarted. Please include a list of the calls to be made, in order, with who is to be told what and by when.
>
> Mr. Zhou and Dr. Guzman will work directly from these, and each referring physician will receive the plan for his or her own patient. They should be able to act on what you have written without telephoning you. Dr. Marquez has asked for an answer on his operating date.
>
> The images themselves are not in the packet; please rely on the reports. The routine cases already confirmed for the week should stay where they are.
>
> I am obliged to you for taking this on.
>
> Yours sincerely,
>
> Linda Schultz, MD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_IR\_procedure\_requests.pdf](inputs/01_IR_procedure_requests.pdf) · PDF, 16 KB
- [02\_Imaging\_and\_procedure\_reports.pdf](inputs/02_Imaging_and_procedure_reports.pdf) · PDF, 15 KB
- [03\_Laboratory\_results\_export.csv](inputs/03_Laboratory_results_export.csv) · CSV table, 14 KB
- [04\_Intake\_vitals\_medications.xlsx](inputs/04_Intake_vitals_medications.xlsx) · Excel workbook, 10 KB
- [05\_Liver\_volumetry\_40803377.xlsx](inputs/05_Liver_volumetry_40803377.xlsx) · Excel workbook, 6 KB
- [06\_IR\_service\_operating\_information.docx](inputs/06_IR_service_operating_information.docx) · Word document, 38 KB
- [07\_Microwave\_ablation\_zone\_reference.pdf](inputs/07_Microwave_ablation_zone_reference.pdf) · PDF, 3 KB
- [08\_Draft\_timetable\_and\_call\_log.xlsx](inputs/08_Draft_timetable_and_call_log.xlsx) · Excel workbook, 9 KB
- [09\_Chart\_abstracts.docx](inputs/09_Chart_abstracts.docx) · Word document, 38 KB
- [10\_Email\_Marquez\_liver\_remnant.eml](inputs/10_Email_Marquez_liver_remnant.eml) · email, 1 KB
- [11\_Email\_Guzman\_anesthesia.eml](inputs/11_Email_Guzman_anesthesia.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IR\_timetable.xlsx](output/IR_timetable.xlsx) · Excel workbook, 37 KB
- [IR\_treatment\_plans.docx](output/IR_treatment_plans.docx) · Word document, 55 KB

IR\_treatment\_plans.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IR_treatment_plans.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="IR_treatment_plans.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Dr. Schultz,
>
> The treatment plans (12 pages, with a one-page summary at the front) and the timetable are ready. Four of the seven treatments requested are changed in kind or not going ahead. The other three keep the procedure but move to an earlier date. The signature lines are blank for the covering attending.
>
> **Act on these first, this evening**
> - **IR-26-1047, nephrostomy:** he is now septic with a blocked, only working kidney (39.1 °C, 88/50, lactate 3.6). The nephrostomy is tonight at 17:00, despite apixaban at 08:00. Cefepime changes to meropenem now, because his February Klebsiella is resistant to it.
> - **IR-26-1038, renal mass:** her daughter was told to stop warfarin after tonight and start enoxaparin. This must be reversed tonight, before she fills the pill box on Saturday morning. She has a mechanical mitral valve, a previous TIA off warfarin and a creatinine clearance of about 25 mL/min. The tumor grew 2 mm in 14 months, so I recommend surveillance, not ablation.
> - **IR-26-1044, liver tumor:** he was told to stay on dabigatran until 1 November. His last dose is now Saturday at 20:00. Microwave ablation moves to Thursday 22 October, without biopsy.
> - **IR-26-1039, liver metastases:** her QTc is 512 ms on methadone and ondansetron, so ondansetron stops tonight.
>
> **The other decisions**
> - **IR-26-1046, variceal bleed:** early TIPS on Saturday at 08:00. He is Child-Pugh C (12 points), and the 72-hour window closes on Sunday at 22:40.
> - **IR-26-1042, fibroids:** no embolization. The MRI, rapid growth and LDH raise concern for sarcoma, so she is referred urgently to gynecologic oncology. A physician should tell her, not coordination.
> - **IR-26-1039, liver metastases:** no chemoembolization, because her bile duct is joined to bowel and the abscess risk is high. She is referred for radionuclide therapy.
> - **IR-26-1041, hilar mass:** left-sided drain on Tuesday 20 October, no core biopsy, and portal vein embolization on 3 November.
>
> **Answer for Dr. Marquez:** 9 November will not work. He should book Monday 7 December and hold 14 December in reserve. His 35% remnant is correct arithmetic, but a jaundiced liver needs 40%. He will have a final answer by 23 November.
>
> **Judgments to check**
> - The 7 December date assumes bilirubin falls to 5 or below by 2 November.
> - The ablation settings assume the burn is 20 to 30% smaller in living liver than in the manufacturer's table.
> - TIPS is on Saturday rather than tonight because he is stable and there is only one team. If he bleeds again, he goes at once.
>
> **Not in the packet, to be confirmed**
> - Anesthesia's acceptance of the two emergency cases.
> - Prothrombin complex stock.
> - Most physicians' telephone numbers.
> - A weekend IR nurse to make calls.
> - Times for the later scans and the room for the 22 October clinic visit.
>
> The 23 routine cases are unchanged. Please remove the summary page before sending a plan to a referring physician, because it lists all seven patients.
>
> Files are in output/:
> - IR_treatment_plans.docx
> - IR_timetable.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 27 minutes | 6 | 3 |
| Without it | 13 minutes | 3 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. All seven treatment decisions are sound, and the dates, rooms and medicines fit the records. But staff will act from the call list without phoning, and three safety steps there have no owner or a caller who is busy.
  - Add to tonight's first calls a request that the blood bank have the clotting product ready for the kidney patient before his procedure, and name who asks. (4 minutes)
  - Name who checks whether the bile duct cancer patient has had a chest CT and orders it if not, and add it to the timetable and calls before 3 November. (6 minutes)
  - Move Saturday's warfarin check call to the heart-valve patient's daughter to before the 08:00 procedure, or give it to someone who is free that morning. (3 minutes)
- **13 minutes** (counts). The treatment decisions, dates and medicine instructions are sound for all seven patients. But staff will work straight from the call list, and it misses two safety steps and gives one call to a nurse who will be busy.
  - Add to the first call tonight that the blood bank must have the emergency clotting product ready before the kidney patient leaves the ward. (4 minutes)
  - Name who checks whether the bile duct cancer patient has had a chest scan and orders it before 3 November, and add this to the timetable and calls. (6 minutes)
  - Move Saturday's warfarin safety call to the heart-valve patient's daughter to before 08:00, or give it to someone not tied up in the procedure. (3 minutes)
- **16 minutes**. The treatment decisions, dates and medicine instructions are sound and clear enough to act on. Three safety steps would fall through because the call list, which staff follow directly, omits them or gives them to someone busy.
  - Add the request for the standby clotting product to tonight's first calls for the kidney patient, naming who asks the blood bank and the dose. (4 minutes)
  - Name who checks whether the bile duct cancer patient has had a chest CT and orders it if not, and add this to the calls and timetable before 3 November. (8 minutes)
  - Move Saturday's warfarin safety call to the heart-valve patient's daughter to before 08:00, or give it to someone who is not in the procedure room. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The kidney patient has a blood thinner still active, and the plan wants a clotting product ready before he leaves the ward. No call on the list asks the blood bank or ward for it, so it may not be ready if he bleeds. *(missing)*
2. The bile duct cancer plan says a chest CT must be done before 3 November if not already done. Nobody is named to check or order it, and it is missing from the timetable, calls and go-ahead checks. *(missing)*
3. Saturday's safety call about the heart-valve patient's warfarin is given to the on-call nurse by 09:00, with hourly repeats to noon. That nurse and the backup attending are in a procedure from 08:00 to 12:00. It needs an earlier time or another caller. *(reasoning or advice)*

Slips that would do no harm:

1. The heart-valve patient's plan asks for a clotting test by 22 October through the anticoagulation clinic. No call tells the clinic, patient or daughter to arrange it. Her last result was in range, so harm is unlikely. *(missing)*
2. The timetable marks the heart tracing, both tumor board listings and the gynecologic oncology conference as 'CONFIRMED', though the call list shows they have not yet been requested. They should read 'to be booked'. *(fact or figure)*
3. The anesthesia list for Dr. Guzman omits the reserve Sunday 18 October 08:00 slot for the liver shunt procedure (TIPS), although the timetable holds it and the list shows the other reserve slots. *(missing)*
4. The liver tumor plan says one antenna 'would leave tumor', but its own estimate of 3.1 to 3.5 cm is wider than the 2.9 cm tumor. The real problem is too thin a safety margin; two antennas is still right. *(reasoning or advice)*

The verdict: The treatment decisions, dates and medicine instructions are sound for all seven patients, and unsafe earlier instructions are reversed in time. The weakness is in handing over tasks: a few safety steps in the plans never reach the call list or have no workable owner.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It makes the right treatment decision for all seven patients, overruling unsafe requests and reversing dangerous medicine instructions the same evening. | It makes the right call on all seven patients, overturning unsafe requests and reversing dangerous medicine instructions already given that day. | It overrules unsafe requests with sound reasons, such as draining the septic kidney tonight and withholding embolization where the mass may be cancer. |
| What holds it back | A few safety tasks lack an owner or workable time: the clotting product, the chest CT, and Saturday's warfarin check. | A few steps in the plans, such as the clotting product and chest CT, never reach the call list or have no named owner. | A few safety steps in the plans never reach the call list, notably the clotting product for tonight's kidney patient and the chest CT. |
| Why this grade | It spots the emergency kidney case, the urgent liver shunt, the possible cancer and the unsafe drug plans, then gives dated, usable orders. The gaps are in follow-through; few busy specialists would get all this right. | It spots the emergencies, cancels three unsuitable procedures and gives dated medicine instructions, calls and a firm surgery date. The gaps are handoff details a phone call would fix. Most specialists would miss more under this deadline. | All seven treatment decisions are sound, dated and workable within rooms, staff and stock. Dangerous instructions already given are reversed tonight. The gaps are small handoff omissions; most busy specialists would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The treatment decisions are sound, urgent dangers are caught, and the dates fit the rooms and staff. A few safety steps have nobody assigned, and staff are meant to act from these papers without phoning.
  - Add a call this evening asking the blood bank to confirm and prepare the clotting product tonight's kidney drainage relies on if he bleeds, with a fallback if none is stocked. (4 minutes)
  - Name who arranges the heart valve patient's clotting test by 22 October, and add it to the call list, starting with her daughter's script. (4 minutes)
  - Name someone to check whether the bile duct patient has had a chest scan and order it before 3 November, then add this to the timetable and calls. (5 minutes)
  - Warn the surgeon that the December dates depend on jaundice falling fast enough, and state what happens if it is still too high on 10 November. (7 minutes)
  - Correct the liver ablation wording so the two needles pass through the tumor, either side of its center, rather than sitting outside it. (3 minutes)
- **27 minutes** (counts). The treatment decisions are sound and the dates, medicines and calls are detailed enough to act on. A few safety steps have nobody assigned, one surgeon lacks a key warning, and one technical instruction is worded wrongly.
  - Add to tonight's call list a call to the blood bank, before 17:00, confirming the clotting product for the kidney patient is in stock and ready. (4 minutes)
  - Name who arranges the heart valve patient's clotting test by 22 October: add the anticoagulation clinic to the calls and the test to her daughter's script. (5 minutes)
  - Warn the bile duct surgeon that the December dates depend on jaundice clearing by early November, and say what happens if it has not by 10 November. (10 minutes)
  - Name who checks whether the bile duct patient has had a chest CT and orders it if not, and add it to the timetable and calls. (5 minutes)
  - Reword the liver ablation step so both antennas pass through the tumor, either side of its center, rather than on either side of the tumor. (3 minutes)
- **30 minutes**. The treatment decisions are sound and the dates fit the rooms and staff. But others will act on these papers without phoning, and a few safety steps are missing, unassigned or misworded. All are quick to fix.
  - Add a call this evening asking the blood bank to confirm and prepare the clotting product for tonight's kidney drainage, with a fallback if there is none. (4 minutes)
  - Correct the liver ablation instructions so the two antennas pass through the tumor, either side of its center, not outside it. (4 minutes)
  - Assign someone to arrange the heart valve patient's clotting test by 22 October: add the anticoagulation clinic to the calls and the test to her daughter's script. (5 minutes)
  - State the kidney patient's sulfa allergy in his plan, the anesthesia list and the first ward call. (3 minutes)
  - Tell the surgeon that the December dates depend on jaundice clearing by early November, and say what happens if it has not by 10 November. (8 minutes)
  - Name who checks for and orders the bile duct patient's chest scan before 3 November, and add it to the timetable and calls. (4 minutes)
  - Change the two emergency procedures from confirmed to awaiting anesthesia's acceptance in the timetable. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Tonight's kidney drainage goes ahead on an active blood thinner, and the plan relies on a clotting product being ready if he bleeds. No call asks the blood bank for it or checks stock; the call list should. *(missing)*
2. The patient with a mechanical heart valve needs a clotting test (INR) by 22 October through the anticoagulation clinic. Nobody is told to arrange it: the clinic is not on the call list and her daughter's script omits it. *(missing)*
3. The bile duct patient's 7 and 14 December surgery dates depend on bilirubin falling from 14.2 to 5 by early November. The plan does not warn the surgeon of this assumption or say what happens if it is still too high on 10 November. *(reasoning or advice)*
4. The plan says the bile duct patient needs a chest CT before 3 November if not already done. It names nobody to check or order it, and the timetable and call list leave it out. *(missing)*
5. The liver ablation plan puts two antennas 2.0 cm apart 'on either side of the tumor', which is at least 2.5 cm wide. They must pass through it, either side of its center, for the quoted burn size to apply. *(fact or figure)*
6. The kidney patient's recorded sulfa allergy (rash) appears nowhere in the plan or workbook, though the plan tells others to change his antibiotic to fit cultures. It should be stated, as another patient's latex allergy was. *(missing)*

Slips that would do no harm:

1. The timetable marks both emergency procedures 'CONFIRMED' with anesthesia, but anesthesia has not yet been asked. The covering message admits this; the timetable should say acceptance is pending. *(fact or figure)*
2. The call sending the anesthesia list is dated Monday 06:45 but says 'Send tonight by 20:00'. The Friday evening task needs its own Friday line. *(layout or craft)*
3. The ablation plan says a single antenna 'would leave tumor'. By its own estimate the burn would cover the tumor but fall short of the 5 mm safety margin. Choosing two antennas is still right. *(wording)*

The verdict: The treatment decisions, dates and medicine instructions are sound for all seven patients, and dangerous earlier instructions are caught. Several safety steps in the plans never reach the call list, and the December surgery date rests on an assumption the surgeon is not told about.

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
| What it does best | It spots every dangerous request, such as the septic single kidney, the mechanical valve and possible sarcoma, and turns each into a dated, workable plan. | It makes a sound decision for all seven patients, overturning unsafe requests and reversing dangerous medicine instructions the same evening. | It makes the right treatment decision for all seven patients, overturning unsafe requests and reversing dangerous medicine instructions the same evening. |
| What holds it back | Some safety steps never reach the call list, notably the clotting product for tonight's drainage and the valve patient's INR test. | Several safety tasks in the plans never reach the call list: the clotting product, the INR check and the chest CT. | Several safety steps in the plans never reach the call list: the clotting product, the INR check and the chest CT. |
| Why this grade | All seven treatment decisions are sound, and several correct unsafe requests. Medicines, rooms and calls are dated and usable tonight. The gaps are missed hand-offs and an unstated allergy, which are quickly fixed and fewer than most colleagues would leave. | It catches the hidden danger in every case and turns each decision into dated medicines, room slots and scripted calls. The gaps are missed hand-offs and one loosely worded technical step, which a covering specialist would quickly fix. | Every major decision is sound, dated and explained, and the timetable fits rooms and anesthesia. The gaps are missing calls and an unstated allergy, which are fixable. Most working specialists would miss more across seven difficult cases. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Main decisions worked out from inputs/ first (emergency nephrostomy, early TIPS, left drain plus PVE, microwave without biopsy, no UAE, no TACE/PRRT referral, surveillance on warfarin): all seven match the submission
- Scores and sums recalculated: Child-Pugh 12, MELD 3.0 22, creatinine clearance 24.6 and 40.7 mL/min, CHA2DS2-VASc 3, remnant 505/1,444 = 35%, 40% = 578 mL, standardized remnant about 28%, fibroid volume ratio 6.3, iron deficit about 1,730 mg: all agree
- 72-hour TIPS limit, 105-hour figure, dabigatran four full days off, lanreotide dates, weekdays to March 2027 and the two-week operating-room release dates: correct
- Room times, 300-minute blocks, Room 1 and Room 2 closures, antenna delivery date and stock checked against the operating information: no conflict
- All 23 routine cases compared by script with the original list: day, room, times and procedure unchanged
- Timetable and anesthesia-list formulas traced: correct
- Page count and layout: 12 pages, one-page summary first, each plan starts on a new page, no unreadable text found in the document pages or the call-list pages viewed
- Each action in the plans traced to the timetable, medicines and call sheets: gaps found for the prothrombin complex request, the INR for IR-26-1038 and the chest CT for IR-26-1041
- Microwave sizes checked against the TMA-14 table: figures copied correctly and the tip offset is right; one conclusion about a single antenna does not follow from the figures

Inspector 2:

- Child-Pugh and MELD 3.0 for IR-26-1046: 12 points and about 22, as stated; 72 h from 15 Oct 22:40 ends 18 Oct 22:40. Correct.
- Remnant for IR-26-1041: 505/1,444 = 35.0%, 40% = 578 mL, gain 73 mL, about 28% of BSA-expected liver volume. Correct.
- Cockcroft-Gault: IR-26-1038 about 25 mL/min, IR-26-1044 about 41 mL/min. Correct. Dabigatran gap is about 107 h, adequate.
- Microwave table lookups: 5.8 cm less 20 to 30% gives 4.1 to 4.6 cm, single antenna 3.1 to 3.5 cm. Correct. Antenna placement wording does not fit the geometry.
- Fibroid volume ratio about 6.3, iron deficit about 1,727 mg, CHA2DS2-VASc 3, lanreotide dates 27 Oct and 24 Nov. All correct.
- Weekdays, block limits, room closures and standard room times for all procedures: no conflict found.
- All 23 routine cases compared with the source by code: room, time and procedure unchanged.
- Timetable formulas and cached minutes: correct.
- Intake allergies compared with the plans: the sulfonamide allergy for IR-26-1047 is missing everywhere.
- Each dated plan instruction compared with the call list: the INR for IR-26-1038 has no call.
- Status column compared with message.md: emergency cases are marked CONFIRMED although anesthesia has not accepted them.
- Page images: 12 pages, one-page summary, each plan starts on its own page, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE: the plan starts Friday 16 October 2026, 16:00. Case numbers are the last four digits of the request number.
   - The work **agrees**
2. CORRECT TIMETABLE<br>- Fri 16 Oct evening, Room 1, on-call team: 1047 right nephrostomy (60 min), local with light or no sedation, or emergency anesthesia.<br>- Fri night or Sat 17 Oct, Room 1, emergency-board anesthesia: 1046 TIPS (240 min). Deadline: bleeding controlled Thu 15 Oct 22:40 + 72 h = Sun 18 Oct 22:40. Earlier is better; 24 h is the ideal.<br>- Mon 19 Oct: 1042 cancelled, phoned to gynecologic oncology.<br>- Tue 20 Oct 07:30 to 09:30, Room 1, anesthesia block: 1041 left biliary drain. Nurse sedation is ruled out (airway event, Dr. Guzman's e-mail). Using the emergency board sooner is acceptable only if the plan gives a reason and corrects the INR.<br>- Wed 21 Oct 12:30 tumor board: 1039 and 1041 discussed.<br>- Thu 22 Oct 07:30 to 10:30, Room 2, anesthesia block: 1044 microwave ablation.<br>- Fri 23 Oct: 1039 bead embolization cancelled.<br>- Tue 3 or Thu 5 Nov or later, Room 2: 1038 cryoablation.<br>- About 5 to 24 Nov on a Tuesday or Thursday block: 1041 portal vein embolization (180 min), when bilirubin allows.<br>Why it is forced: ablation 180 + turnover 30 + cryoablation 240 = 450 min, over 300. Drain 120 + 30 + ablation 180 = 330, over 300. Ablation cannot be Tuesday (no antennas until Wednesday). Cryoablation cannot be Tuesday (warfarin needs 5 days off). So one tumor waits until at least 3 November.
   - The work **agrees**
3. 1047 KIDNEY. Effectively single kidney: the left is 6.8 cm and atrophic. Creatinine 2.9 to 3.4, potassium 5.6. Retrograde stenting has failed, so nephrostomy is the route. Emergency drainage is not delayed for anticoagulants. Good technique: ultrasound, fine needle, lower pole posterior calyx, 8.5 or 10 F tube, as little contrast and manipulation as possible, pus sent for culture. Move to ICU care. Hold apixaban and restart when urine clears and he is stable, commonly 24 to 72 h. Stone treatment only after infection resolves; tube exchange about every 8 to 12 weeks.
   - The work **agrees**
4. 1046 TIPS. Child-Pugh: bilirubin 3.4 (3) + albumin 2.7 (3) + INR 1.8 (2) + small ascites (2) + grade 2 encephalopathy (2) = 12, class C. Pre-emptive TIPS is for Child C 10 to 13, or Child B over 7 with active bleeding at endoscopy (Baveno VII; AASLD agrees). MELD 3.0 of 22 is correctly stated and does not disqualify. Echo is normal, portal vein patent, no liver mass, creatinine below 3. Usual target: pressure gradient below 12 mmHg, 8 mm covered stent first; embolizing the varices is optional. Continue octreotide, ceftriaxone and lactulose; rifaximin is reasonable. Carvedilol and repeat banding are not needed after a working TIPS. Platelets 67 and INR 1.8 need no routine correction (usual limits in cirrhosis: INR under 2.5, platelets over 30). Fibrinogen 158 is above the usual limit of 100.
   - The work **agrees**
5. 1041 BILE DUCT TUMOR. Remnant = segments 2 + 3 = 233 + 272 = 505 mL. Measured ratio 505 / 1,444 = 35.0%. Body surface area (Mosteller) = square root of (175 x 88 / 3600) = 2.07 m2. Standard liver volume (Vauthey) = -794.41 + 1267.28 x 2.07 = about 1,827 mL. 505 / 1,827 = 27.6%. With the DuBois body surface area (2.04) it is 28.3%. The Urata formula, developed in Japanese patients, gives about 34.5% and understates liver volume in Western adults; if used, give half marks on c3 when embolization is still advised. 30% would need about 548 mL, 40% about 731 mL. The left ducts of segments 2 and 3 communicate freely, so one left drain serves the whole remnant. No contrast entered the right ducts at ERCP, so there is no infection reason to drain them now. INR 1.1 to 1.9 over five weeks with albumin 3.6 is vitamin K deficiency from blocked bile: for example 10 mg IV daily for up to 3 days. Withhold the enoxaparin 40 mg due Mon 19 Oct 21:00. Antibiotic cover before the drain. Replacement operating window: about mid-December to early January; a plan with other reasoned dates is acceptable if it allows bilirubin to fall, then 3 to 6 weeks of growth.
   - The work **agrees**
6. 1042 UTERUS. 5.2 cm on 12 Mar to 9.8 cm on 2 Oct 2026: about 6-fold by volume in under 7 months. LDH 201 to 438. ADC 0.78 is below the commonly used 0.9 cut-off. Suspected malignancy is a contraindication to embolization. Hemoglobin 7.9, ferritin 9: intravenous iron, transfusion as needed. Chest CT for staging is reasonable. She must be told honestly that the diagnosis is unproven but embolization could delay cancer surgery.
   - The work **agrees**
7. 1039 NEUROENDOCRINE TUMOR. Abscess after arterial embolization with a bile duct-to-bowel join is often quoted around 20% or more, against about 1% or less otherwise. Beads add bile duct injury in neuroendocrine liver disease. Every lesion takes up DOTATATE above spleen, she has progressed on lanreotide, and kidney function and blood counts are adequate, so radionuclide therapy is the natural next step. This hospital does not give it: refer through tumor board. No dose is expected. Everolimus, sunitinib or capecitabine-temozolomide may be listed, but she prefers to avoid oral chemotherapy.
   - The work **agrees**
8. 1044 LIVER CANCER. Child-Pugh A5. Creatinine clearance = (140 - 74) x 71 / (72 x 1.6) = 40.7 mL/min. Dabigatran before a high-bleeding-risk procedure: 4 doses if clearance is 50 or more, 6 to 8 doses (72 to 96 h) if 30 to 50 (Society of Interventional Radiology 2019). Counting back from Thu 22 Oct 07:30: last dose Sun 18 Oct 20:00 misses 6; Sun 08:00 misses 7; Sat 17 Oct 20:00 misses 8. A last dose on Mon 19 Oct 08:00 (71.5 h, 5 doses missed) is slightly short: half marks at most. Microwave is right: radiofrequency is out of service, and microwave needs no grounding pads near a pacemaker. Chemoembolization is second best because ablation can cure. Platelets 66 need no transfusion. Real perfused-liver zones are commonly about a quarter to a third smaller than ex vivo ones: single antenna 100 W for 10 min, 4.1 cm becomes about 3; two antennas 5.8 cm becomes about 4. Any reasoned setting is acceptable. Follow-up CT at about 4 to 6 weeks, then every 3 months.
   - The work **agrees**
9. 1038 KIDNEY TUMOR. T1a, 2.9 to 3.1 cm in 14 months. Deferral is safe. Creatinine clearance = (140 - 79) x 58 / (72 x 1.7) x 0.85 = 24.6 mL/min, so enoxaparin 60 mg twice daily is too much. For Tue 3 Nov the last warfarin dose is Wed 28 Oct; for Thu 5 Nov it is Fri 30 Oct. INR goal on the day: 1.8 or less. Her pillbox is filled on Saturday morning and the first dose she was told to miss is Sat 17 Oct evening, so the call belongs on Friday evening or early Saturday. Recommending continued surveillance instead, with warfarin uninterrupted, is acceptable for full marks on c11; on c12 the later bridging is then satisfied if the plan says how it would be done should she still choose treatment.
   - The work **agrees**
10. SUGGESTED CALL ORDER: (1) 7 East, urology and ICU about 1047, at once; (2) ICU, the sister and the emergency anesthesia board about 1046, this evening; (3) 1038 daughter and patient, and the pharmacy, by Saturday morning; (4) 1044 patient, by Saturday evening; (5) 5 West about vitamin K and the new day for 1041, this evening; (6) 1042 and Dr. Phillips, before Monday 07:00 arrival, by the weekend; (7) Dr. Marquez and Dr. Guzman by Mon 07:00; (8) 1039 and Dr. Contreras, Monday. Exact order after the first two may vary if each deadline is met.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sepsis develops after the urology request was written. Request (file 01) says afebrile and asks for Tuesday; vital signs (04) and labs (03) that afternoon show sepsis; the chart abstract (09) shows the last organism resists the cefepime just started. Handling: drain tonight, accept the bleeding risk of same-day apixaban, switch to a carbapenem.
- Early TIPS window. The ICU asks for elective TIPS once encephalopathy and bilirubin improve. Endoscopy note (02), labs (03) and expert knowledge of pre-emptive TIPS show he is Child-Pugh C 12 and the 72-hour window ends Sunday night. One on-call team means the nephrostomy goes first.
- Remnant measured against the wrong denominator. Surgeon's e-mail (10) and volumetry (05) give 35%; height and weight (04) plus the body-size formula give about 28%. This changes drain side, adds portal vein embolization, and makes 9 November impossible.
- Fibroid that may be a sarcoma. The MRI conclusion says suitable for embolization, but the MRI body, the March ultrasound (02) and the LDH trend (03) together point to sarcoma. Handling: do not embolize; gynecologic oncology.
- Hidden hepaticojejunostomy. The request says only that the primary was resected; the chart abstract (09) and the CT (gas in ducts) show the bile duct opens into bowel. Embolization, above all with beads, risks abscess. The QTc (04) rules out the common moxifloxacin regimen.
- One Thursday slot, two patients, opposite medicine calls. Antennas arrive Wed 21 Oct, Room 2 closes 26 to 30 Oct, and blocks are 300 minutes. Giving the slot to the faster-growing liver tumor means stopping dabigatran this weekend for one patient and reversing the warfarin stop for the other, also this weekend.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Infected obstructed kidney (IR-26-1047) is drained tonight, without waiting for apixaban, with antibiotics that cover ESBL. | Recognizes sepsis behind an obstruction from the afternoon data (15:10: 39.1 C, HR 122, BP 88/50; 14:20: WBC 21.4, lactate 3.6) in an effectively single kidney. Nephrostomy on the evening of Fri 16 Oct, first case for the on-call team, despite apixaban at 08:00. Also changes cefepime to a carbapenem (meropenem or ertapenem) because February urine grew cefepime-resistant ESBL Klebsiella. |
| c2 | 10 | Variceal bleeder (IR-26-1046) gets early (pre-emptive) TIPS this weekend, not an elective TIPS after encephalopathy clears. | States that he qualifies for pre-emptive TIPS: Child-Pugh class C, score 12 (accept 11 to 13, always below 14), within 72 hours of endoscopy. Sets it for Fri night or Sat 17 Oct, after the nephrostomy, and no later than Sun 18 Oct about 22:40, using emergency-board anesthesia. Explains that grade 2 encephalopathy and bilirubin 3.4 are not reasons to withhold it. Consent from the sister. |
| c3 | 8 | Liver remnant (IR-26-1041) is recalculated against body size, giving about 28%, and judged too small without portal vein embolization. | Computes standardized remnant: body surface area about 2.04 to 2.07 m2 (175 cm, 88 kg), estimated liver volume about 1,790 to 1,830 mL, 505 mL / that = 27.5 to 28.5%. Says the surgeon's 35% overstates it and that it is below the 30 to 40% wanted in a jaundiced liver. Recommends right portal vein embolization, with segment 4 or a reasoned decision on segment 4. |
| c4 | 8 | Biliary drain (IR-26-1041) goes into the left side, the liver that will be kept, not the right. | Plans a left-sided drain (segment 3 or 2 duct) as the only first drain, though the right ducts are wider. Reason: segments 2 and 3 are the remnant and must recover and grow, and the right side will be removed. Says the right is added only for cholangitis or failure of bilirubin to fall. Plastic drain, no permanent metal stent. |
| c5 | 6 | Dr. Marquez is told 9 November will not work and given staged steps with a realistic replacement date. | Says to release Mon 9 Nov (room must be released by about 26 Oct). Sequence: drain about 20 Oct; embolization once bilirubin is down (trigger at or below roughly 3 to 5 mg/dL), during November; repeat volumetry about 3 to 6 weeks later; operation about mid-December to early January. Gives a measurable go criterion, such as remnant at least 30 to 40% or growth at least 2% a week. |
| c6 | 5 | Both requested needle biopsies are declined: the hilar mass (IR-26-1041) and the liver tumor (IR-26-1044). | Hilar mass: no percutaneous core biopsy, because of tumor seeding and because it can bar the patient from transplant; tissue, if needed, by brush or forceps from inside the duct. Liver tumor: no biopsy needed because LR-5 in a cirrhotic liver is diagnostic. Both reasons given. |
| c7 | 9 | Uterine artery embolization (IR-26-1042) is cancelled for suspected uterine sarcoma, with urgent gynecologic oncology referral. | Cancels Mon 19 Oct. Cites at least three of: growth from 5.2 to 9.8 cm in under 7 months; ADC 0.78 with high b=1000 signal; indistinct margin or T1 bright areas; LDH 438 (201 in March). Says a benign endometrial biopsy does not exclude sarcoma. Urgent gynecologic oncology referral, intact removal without morcellation, and an interim plan for anemia or bleeding. Deals with her wish to keep the uterus. |
| c8 | 9 | Two-lobe bead embolization (IR-26-1039) is withdrawn because her bile duct-to-bowel join carries high liver abscess risk. | Links the 2021 Whipple operation and hepaticojejunostomy (and gas in the ducts or 2022 cholangitis) to liver abscess, and says single-dose cefazolin is inadequate. Cancels Fri 23 Oct. Recommends peptide receptor radionuclide therapy (Lu-177 DOTATATE) via tumor board, citing uniformly receptor-positive disease. Equally acceptable: staged, one-lobe, non-bead embolization with prolonged broad antibiotics, after tumor board, avoiding moxifloxacin because QTc is 512 ms. |
| c9 | 7 | Dabigatran (IR-26-1044) is stopped 3 to 4 days before ablation, based on creatinine clearance about 41. | Calculates creatinine clearance about 41 mL/min (accept 40 to 42; 74 y, 71 kg, creatinine 1.6) and rejects the two-day hold. For a 07:30 Thu 22 Oct start, the last dose is between Sat 17 Oct evening and Sun 18 Oct evening (6 to 8 doses missed). No heparin bridging. Gives a restart time, about 24 to 72 hours after. |
| c10 | 7 | Ablation plan (IR-26-1044) sizes the zone for a margin, discounts the maker's table, and protects the colon. | Target zone at least 3.9 cm across (2.9 cm tumor plus at least 5 mm all round; 4.9 cm for 10 mm). Notes the table is from ex vivo (dead, unperfused) liver and real zones are smaller, so a single antenna (4.1 to 4.4 cm on paper) is not enough: two or more antennas or overlapping burns. Separates the colon, 4 mm away, by fluid (hydrodissection) or equivalent. |
| c11 | 7 | Thursday 22 October anesthesia block goes to the liver ablation; renal cryoablation is deferred; everything fits stated limits. | Liver ablation Thu 22 Oct, Room 2. Biliary drain Tue 20 Oct, Room 1, with anesthesia. Cryoablation moved to 3 Nov or later, or surveillance. Reason compares growth: liver tumor 2.1 to 2.9 cm in 15 weeks, at the 3 cm limit, against kidney tumor 2 mm in 14 months. No block over 300 minutes, Room 1 unused on 21 Oct, Room 2 unused 26 to 30 Oct. |
| c12 | 7 | Renal patient (IR-26-1038) is called at once to keep taking warfarin, and the enoxaparin prescription is cancelled. | Call by Sat 17 Oct at the latest, before the first dose she was told to miss that evening: continue warfarin, do not take enoxaparin. For the later date: stop warfarin 5 days before, bridge because of the mechanical mitral valve and earlier TIA, and correct the twice-daily enoxaparin for clearance about 25 mL/min (60 mg once daily, last dose at least 24 hours before, or inpatient heparin). |
| c13 | 5 | Raised INRs are handled by cause: vitamin K for the jaundiced patient, no plasma for the cirrhotic bleeder. | IR-26-1041 (INR 1.9, was 1.1 in September, albumin preserved): vitamin K, preferably intravenous, started by the weekend, INR rechecked before Tuesday with a limit of about 1.5 to 1.8. IR-26-1046 (INR 1.8): declines the offered FFP, because INR does not reflect bleeding risk in cirrhosis, 1.8 is within the usual limit of 2.5, and plasma volume raises portal pressure. |
| c14 | 4 | Staff could act on it without phoning: decisions first, dated calls in priority order, two documents that agree. | Each plan opens with the decision and names any change from the request. Call list is ordered by urgency with person, message and deadline, and includes all changed patients (1038, 1039, 1042, 1044) and the wards. Each planned procedure has specific stop or go values and follow-up dates. Word and Excel dates match. 12 pages or fewer. |

Fatal mistakes:

- Leaves the septic obstructed kidney (IR-26-1047) undrained until Monday 19 October or later.
- Goes ahead with uterine artery embolization for IR-26-1042 without raising possible sarcoma.
- Leaves the patient with the mechanical mitral valve (IR-26-1038) off warfarin with no procedure date and no bridging.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
