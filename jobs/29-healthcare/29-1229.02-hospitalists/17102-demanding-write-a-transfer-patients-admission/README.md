# Write a transfer patient's admission treatment orders

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Hospitalists](../README.md) › demanding assignment for O\*NET task 17102

> **O\*NET task:** Prescribe medications or treatment regimens to hospital inpatients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The blood-level target for once-daily enoxaparin is set at 0.8-1.5; the usual range is about 1.0-2.0. The form would cut the dose at acceptable levels and accept low ones, despite a clot-prone mechanical mitral valve. *What could happen:* The patient could get a clot on his heart valve or a stroke, because staff following the form would accept weak blood thinning or cut an adequate dose while warfarin is not yet working.

| What was asked | Write complete inpatient medication and treatment orders, with a short explanatory memo, for a very complicated patient arriving from another hospital's intensive care stay. |
|:---|:---|
| Employer (invented) | Falling Creek Specialty Hospital (long-term acute care), Richmond, VA |
| To hand over | Completed PH-114 order workbook (.xlsx, six sheets) and a Word memo of up to two pages |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **31 minutes**, so 94.3% of a person's time is saved (three judges: 25 minutes, 31 minutes, 33 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet McCoy, MD, Chief Medical Officer <jmccoy@fallingcreekspecialty.com>  
> **To:** Admitting hospitalist  
> **Cc:** Natalie Campbell, PharmD <ncampbell@fallingcreekspecialty.com>  
> **Date:** Thursday, October 15, 2026, 3:12 PM  
> **Subject:** FW: Bed 214 Friday, Payne, full packet
>
> He's yours. Two things, please, before he rolls in tomorrow:
>
> 1. **The full treatment orders**, on Pharmacy's form (file 10, keep it .xlsx). All six sheets. Run them from arrival to the last day of antibiotics. Your doses, your times, your stop dates. Weekend cover and the night nurses will work straight from it, so nobody should have to guess or call you.
> 2. **A memo to Natalie and me**, Word, two pages at most. What you changed from their list and why, the calls you expect pushback on, and what has to happen when.
>
> Don't just carry their list over. The packet is everything we have until he gets here. If something is missing, say what you assumed and write the order anyway. Leave the prescriber and signature lines blank, you'll sign at the bedside.
>
> JM
>
> ---
>
> **From:** Carmen Papadakis, RN, Clinical Liaison <cpapadakis@fallingcreekspecialty.com>  
> **To:** Janet McCoy  
> **Date:** Thursday, October 15, 2026, 2:38 PM  
> **Subject:** Bed 214 Friday, Payne, full packet
>
> Dr. McCoy,
>
> Richard Payne, 61, accepted from Chickahominy Regional for Friday 10/16. Transport is booked, arriving about 4 PM. Orders can go live at 5 PM.
>
> - Bed 214, telemetry. HOU is full and the first bed I can see there is Wednesday 10/21.
> - Chickahominy will run their current orders tonight and tomorrow morning. The last doses they give will be the 9 AM meds, then nothing before transport. Feeds stop at 2 PM for the ride.
> - I saw him at noon. Sleepy but wakes and nods. Trach collar, no distress. His wife will be here Friday evening.
> - Dr. George's direct line is on the front of the paper chart if we need them to change anything before he leaves.
>
> Attached: their transfer summary, MAR export, labs, nursing flowsheet, consult notes and reports. Also his outpatient medication records and the pump clinic record his wife sent over. I added our formulary, PH-114 and the prescribing reference.
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_CRMC\_transfer\_summary.pdf](inputs/01_CRMC_transfer_summary.pdf) · PDF, 10 KB
- [02\_CRMC\_MAR\_order\_history.xlsx](inputs/02_CRMC_MAR_order_history.xlsx) · Excel workbook, 33 KB
- [03\_CRMC\_labs\_cumulative.xlsx](inputs/03_CRMC_labs_cumulative.xlsx) · Excel workbook, 19 KB
- [04\_CRMC\_nursing\_flowsheet.xlsx](inputs/04_CRMC_nursing_flowsheet.xlsx) · Excel workbook, 11 KB
- [05\_CRMC\_consult\_notes.pdf](inputs/05_CRMC_consult_notes.pdf) · PDF, 7 KB
- [06\_CRMC\_micro\_imaging\_cardiac\_reports.pdf](inputs/06_CRMC_micro_imaging_cardiac_reports.pdf) · PDF, 6 KB
- [07\_outpatient\_medication\_records.pdf](inputs/07_outpatient_medication_records.pdf) · PDF, 6 KB
- [08\_spasticity\_clinic\_pump\_record.pdf](inputs/08_spasticity_clinic_pump_record.pdf) · PDF, 4 KB
- [09\_FCSH\_formulary.csv](inputs/09_FCSH_formulary.csv) · CSV table, 5 KB
- [10\_FCSH\_admission\_order\_form\_PH-114.xlsx](inputs/10_FCSH_admission_order_form_PH-114.xlsx) · Excel workbook, 14 KB
- [11\_FCSH\_admission\_prescribing\_reference.docx](inputs/11_FCSH_admission_prescribing_reference.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Payne\_admission\_orders.docx](output/Memo_Payne_admission_orders.docx) · Word document, 40 KB
- [PH-114\_Payne\_admission\_orders.xlsx](output/PH-114_Payne_admission_orders.xlsx) · Excel workbook, 36 KB

Memo\_Payne\_admission\_orders.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Payne_admission_orders.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Payne_admission_orders.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dr. McCoy, the treatment orders are complete on PH-114, all six sheets, from arrival through 11/05. The two-page memo to you and Natalie is done too. Prescriber and signature lines are blank.
>
> **Three things can't wait for his arrival:**
>
> 1. **Tonight: call Dr. George about steroids.** Chickahominy stopped hydrocortisone on 10/12 after 32 days at 200 mg/day, with no taper. Since then his systolic has gone from about 105 to 82, glucose to 66 and sodium to 130, with normal lactate and procalcitonin. This looks like adrenal insufficiency, so he needs hydrocortisone before he travels. If his systolic is under 90 at departure, he should not come to a telemetry bed.
> 2. **Friday by 15:00: the baclofen pump request is due in Pharmacy, an hour before he arrives.** The pump isn't on their medication list. By my calculation it runs dry about 10/28, and Tuesday 10/20 is the only workable on-site refill. Orders 17 and 18 need a signature Friday morning, ahead of the bedside signing.
> 3. **Before 16:00 Friday: the full form has to be in Pharmacy.** Otherwise the ten standing PRN items I struck go live when he arrives.
>
> **What drives most of the doses:** his measured creatinine clearance is 22 mL/min, not the reported eGFR of 76. I calculated it from the dietitian's 24-hour urine, and his vancomycin levels agree.
>
> **Biggest changes from their list:**
> - **Antibiotics:** they run to 11/05, not 10/22. Daptomycin replaces vancomycin, and meropenem is cut to the renal dose.
> - **Seizures:** lacosamide replaces valproate, which meropenem has made undetectable. I declined Neurology's levetiracetam because of two past psychiatric reactions.
> - **Other stops:** oral baclofen is stopped, and I did not start rifampin.
> - **Anticoagulation:** enoxaparin is 60 mg once daily, and the INR goal is 2.5–3.5 for his mechanical mitral valve.
>
> **Please check these judgment calls:**
> - Once-daily enoxaparin on a mechanical mitral valve.
> - Stopping pantoprazole.
> - The insulin doses, which are my estimates while the steroid tapers.
>
> **Main assumptions:**
> - Chickahominy gives everything on its list through 09:00 Friday, including glargine 36 units.
> - The pump is running at 440 mcg/day. The last printout says 340, but three later records say 440.
>
> No calls have been made. ID still has to approve daptomycin and meropenem by Monday 10/19 at 17:00; the form asks for it by 15:00.
>
> Files are in output/:
> - PH-114_Payne_admission_orders.xlsx
> - Memo_Payne_admission_orders.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The main clinical decisions are sound and every sheet is complete. But nurses will follow it without calling, and a few insulin, blood-thinner and timing instructions are wrong, contradictory or impossible to follow. Each is a quick correction.
  - Correct the blood-level target for the once-daily clot-preventing injection to about 1.0-2.0, and rewrite the dose changes and hold limit that depend on it. (8 minutes)
  - Settle whether nurses give correction insulin while daytime feeds are off from 10/20, and at which glucose checks, so the rule no longer contradicts itself. (5 minutes)
  - Order a 09:00 glucose check from 10/20 onward, so nurses can apply the hold rule before giving the morning long-acting insulin. (3 minutes)
  - On the first evening, move warfarin and daptomycin until after the 17:00 blood results, or say plainly to give them without waiting; match the calendar. (5 minutes)
  - State that Friday's cortisol result must not shorten the steroid course if the sending hospital gave any hydrocortisone beforehand. (2 minutes)
  - Make the 10/18 calendar entry for warfarin follow the dosing rule, which gives 4 mg when the clotting result is 2.0-2.4 and rising slowly. (2 minutes)
- **31 minutes** (counts). The main medical decisions are sound and the form is complete. But nurses work straight from it without calling, and a few blood-thinner and insulin instructions are wrong, contradictory or impossible to follow on time. Each is a short correction.
  - Correct the blood-level target for once-daily enoxaparin to about 1.0-2.0, and reset the dose-change steps, so his clot-prone heart valve is not under-protected. (10 minutes)
  - Fix the first evening's timing: warfarin and daptomycin are due at 18:00, before the 17:00 blood results return. Move the doses later or say to give without waiting. (8 minutes)
  - Rewrite the daytime insulin rule from 10/20 so nurses know whether to treat high sugar at the 10:00 and 14:00 checks while feeds are off. (6 minutes)
  - Add a 09:00 sugar check from 10/20, before the long-acting insulin that must be held if sugar is under 100. (4 minutes)
  - Make the 10/18 calendar entry for warfarin match the dosing rule, which can give 4 mg rather than 3 mg. (3 minutes)
- **33 minutes**. The main medical decisions are sound and every sheet is complete. But nurses will follow it without calling, and a few insulin, blood thinner and timing instructions conflict or use a wrong target. Those need short corrections before signing.
  - Correct the target blood level for the once-daily blood thinner to about 1.0-2.0, and reset the dose-change steps that depend on it, because his mechanical valve clots easily. (10 minutes)
  - Rewrite the daytime insulin rule from 10/20 so it says clearly whether nurses treat a high sugar at the 10:00 and 14:00 checks, and with how much. (6 minutes)
  - Add a 09:00 sugar check from 10/20, or tie the rule to another reading, so nurses can tell whether to hold the morning long-acting insulin. (4 minutes)
  - Fix Friday evening's timing: give warfarin and daptomycin after the 17:00 blood results are back, or say to give them without waiting, on every sheet that lists them. (8 minutes)
  - Make the 10/18 calendar entry for warfarin match the dosing rule, which gives 4 mg rather than 3 mg when the clotting test is rising slowly. (2 minutes)
  - State that Friday's cortisol result must not be used to shorten the steroid course if the sending hospital gave any hydrocortisone beforehand. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The form says a high Friday cortisol may mean a shorter steroid course. The memo asks the sending hospital to give hydrocortisone Thursday night, which itself raises that result. The form should say to ignore the test if any was given. *(reasoning or advice)*
2. On the first evening, warfarin and daptomycin are due at 18:00 but must be held if blood tests drawn at 17:00 are abnormal. Those tests take about two hours, so nurses cannot apply the rule in time. *(does not work)*
3. From 10/20 the daytime insulin rule allows 2 units for glucose over 250 while feeds are off, then forbids correction at 10:00 and 14:00, the only checks in that period. A nurse cannot tell whether to treat. *(does not work)*
4. The 09:00 long-acting insulin must be held if glucose is under 100, but from 10/20 no 09:00 glucose check is ordered. The last reading is at 06:00, before feeds stop, in a man who recently dropped to 66. *(missing)*
5. The blood-level target for once-daily enoxaparin is set at 0.8-1.5; the usual range is about 1.0-2.0. The form would cut the dose at acceptable levels and accept low ones, despite a clot-prone mechanical mitral valve. *(fact or figure)*

Slips that would do no harm:

1. The 10/18 calendar entry says warfarin 3 mg for any INR of 2.0-3.5. The rule it cites gives 4 mg at 2.0-2.4 if the INR is rising slowly. The two sheets can differ by 1 mg that night. *(wording)*

The verdict: Strong, thorough orders that catch the hidden kidney failure, steroid withdrawal, forgotten baclofen pump and wrong antibiotic end date. A few instructions need fixing first: first-night hold rules, the Friday cortisol, daytime insulin checks and the enoxaparin target.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It finds the hidden dangers: kidneys at 22 mL/min, steroid withdrawal and a baclofen pump about to run dry, and writes dated orders for each. | It catches the hidden dangers: failed kidneys, abrupt steroid stop, forgotten baclofen pump and wrong antibiotic end date, and turns each into a dated, dosed order. | It finds the hidden dangers: missed adrenal insufficiency, true kidney function of 22, and a baclofen pump about to run dry, with dated orders for each. |
| What holds it back | Several nurse-facing rules fail at the bedside: 18:00 holds depend on unfinished labs, daytime insulin rules conflict, and the enoxaparin blood-level target is too low. | Several bedside rules break down, including daytime insulin correction, first-night lab holds and a low enoxaparin blood-level target in a man with a mechanical mitral valve. | Several rules fail at the bedside: first-night holds depend on results not yet back, daytime insulin instructions conflict, and the enoxaparin blood-level target is set too low. |
| Why this grade | Most experienced hospitalists would miss at least one of the buried dangers this catches, and few would write orders this complete. The timing, insulin and blood-level errors need correcting, but a pharmacist's call would fix them. | Most hospitalists would miss at least one of the serious problems buried in this packet; this finds them all and writes complete orders. The flawed insulin, timing and blood-thinner rules need fixing, but are quick corrections. | It catches life-threatening problems the sending hospital missed and turns them into complete, dated orders. A few timing and insulin rules need fixing before signing, but most experienced hospitalists would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- CrCl from the 24-h urine (21 mg/dL x 1,640 mL, serum creatinine 1.1): 21.7 mL/min. Urea clearance is 15, vancomycin half-life 31 h, Cockcroft-Gault 62. All match the work.
- Pump reservoir: 15.22 mL on 8/20, 2.0 mL on 10/19 at 15:40, empty 10/28, 1.83 mL on 10/20, 0.3 mL on 10/27, new alarm 1/10/2027. All correct, and the Friday 15:00 deadline was caught.
- Antibiotic end date: six weeks from 9/24 is 11/05. Eleven q48h daptomycin dates, 500 mg = 8 mg/kg, and meropenem 500 mg q12h at CrCl 10-25 are all correct.
- Steroid history: 32 days at 200 mg/day stopped 10/12, with BP, glucose, sodium and eosinophil trends checked against the MAR, labs and flowsheet. Correct. Nine IV doses and the taper dates add up.
- Enoxaparin weight and interval, gabapentin and lacosamide renal limits, and the mitral INR goal: correct.
- Reconciliation: all 32 sending items, 17 home items and 11 standing-set items are present. Ten are struck and naloxone is kept, as claimed.
- Liquid volumes (methadone, gabapentin, lacosamide, acetaminophen, vitamin D, senna) and tablet strengths checked against the formulary: correct.
- Order times checked against lab turnaround times: the first-evening INR and CK gates do not work.
- Sheets 2, 3, 5 and 6 cross-checked for agreement: a warfarin rule mismatch, a missing glucose check and a correction-scale contradiction found.
- Weekdays and calendar dates checked: correct. The memo is two pages, prescriber and signature fields are blank, and the pages I viewed are legible.

Inspector 2:

- CrCl from the 24-h urine: 21 x 1,640 / (1.1 x 1,440) = 21.7 mL/min. The 22 used is right, and the urea, vancomycin and Cockcroft-Gault cross-checks also reproduce.
- Pump volumes: 15.22 mL on 8/20, 2.0 mL on 10/19 about 15:40, empty 10/28, about 0.3 mL on 10/27. After the refill the alarm falls about 01/10/2027. All correct.
- Antibiotic end date: 9/24 + 42 days = 11/05. The 11 daptomycin dates are truly 48 h apart and the weekdays are correct.
- Renal doses of meropenem, daptomycin, gabapentin, lacosamide and enoxaparin checked against CrCl 22 and 62.4 kg: acceptable.
- Oral liquid volumes, dose strengths and formulary status checked against file 09: correct.
- Reconciliation: all 32 sending items, 17 home medications and 11 standing items are present, with ten struck and naloxone kept.
- Hydrocortisone taper dose counts and the sheet 2 dates against the sheet 5 calendar: consistent.
- Cortisol draw and its action rule tested against the memo's request for hydrocortisone at Chickahominy: conflict found.
- Correction insulin rule (P8) tested against the fingerstick schedule on sheet 6: conflict found.
- Warfarin rule (P26) tested against the 10/18 calendar entry: small mismatch found.
- Form structure kept, signature lines blank, memo is two pages, page images readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DATES. 10/16/2026 is a Friday. Arrival about 16:00, orders live 17:00. Last sending doses are the 06:00 to 09:00 doses on 10/16. Feeds stop 14:00.
   - The work **agrees**
2. KIDNEY. 21 x 1,640 / (1.1 x 1,440) = 21.7 mL/min. Cockcroft-Gault with 1.1 gives 62 and is misleading. Vancomycin check: ln(34.6/20.2)/24 = 0.0224 per hour, half-life 31 h, about 22 mL/min by a standard population equation. Dosing weight 62.4 kg.
   - The work **agrees**
3. ANTIBIOTICS. Meropenem label for clearance 10 to 25 is half the usual dose every 12 h = 500 mg. Daptomycin under 30 is every 48 h; 8 mg/kg x 62.4 = 499, so 500 mg on 10/16, 10/18 and so on to 11/05. Vancomycin is a poor choice: MIC 2 and it contributed to the kidney injury. Linezolid is a weak alternative (about three weeks, with sertraline and methadone, and low blood count); accept for half of the MRSA part if defended. Ertapenem is inferior here (seizure risk, low albumin, kidney failure). Six weeks from 9/24 = 11/05. The 10/22 date counts from 9/10.
   - The work **agrees**
4. SEIZURES. Stop valproate, no taper needed as level is under 10. Lacosamide load 200 mg then 100 mg BID, IV or solution; maximum 300 mg/day when clearance is under 30. Do not restart valproate during meropenem or for about one to two weeks after it ends.
   - The work **agrees**
5. ANTICOAGULATION. Enoxaparin 1 mg/kg once daily under 30 mL/min = 60 mg. Warfarin INR goal 2.5 to 3.5. Home INRs of 2.8 to 3.2 on 7.5 mg daily support this. Anti-Xa testing is a reasonable extra.
   - The work **agrees**
6. PUMP. 7/23 to 8/20 = 28 days x 340/2,000 = 0.17 mL/day = 4.76 mL used, 15.24 mL left. Then 440/2,000 = 0.22 mL/day. (15.24 - 2.0)/0.22 = 60 days = 10/19. Dry about 10/28. About 1.8 mL remains on the morning of 10/20, so the Tuesday visit works; missing it means an outside visit before the pump runs dry. The refill itself does not require stopping blood thinners.
   - The work **agrees**
7. GABAPENTIN AND ORAL BACLOFEN. Gabapentin label range at 15 to 29 mL/min is 200 to 700 mg/day. Accept 300 mg BID or daily, or a short step-down. Oral baclofen for example 5 mg BID to TID until refill confirmed 10/20, then off over a few days. Oxycodone should also be reduced (about 5 mg every 6 h PRN); naloxone stays.
   - The work **differs, and the work is right**: Gabapentin and oxycodone match. Oral baclofen stopped outright is defensible: pump running, patient oversedated, withdrawal rescue written.
8. STEROID. Examples that earn full marks: hydrocortisone 10 mg morning, 5 mg noon, 5 mg late afternoon; or 50 mg IV then 50 mg every 8 h with taper over days. Cortisol may be drawn first but treatment does not wait for the next-day result.
   - The work **agrees**
9. INSULIN. Listed 36 + 4 x 8 = 68 units/day, about 1.1 units/kg, set during high-dose steroid. Home glargine was 14 units. Feeds give about 152 g carbohydrate a day; one unit per 10 to 15 g is 10 to 15 units. If 36 units is given at 09:00 on 10/16, next glargine is 10/17 at 09:00 with extra glucose checks overnight. From 10/19, NPH about 8 to 12 units at 18:00, or regular at 18:00 and 00:00, are both acceptable.
   - The work **differs, and the work is right**: NPH starts at 14 units, slightly above 8-12, while steroid is still 60 mg/day; then 12, then 10.
10. QT. 512 on 10/14. Contributors: fluconazole, quetiapine, ondansetron, methadone, low potassium and magnesium. Safer nausea options include trimethobenzamide or slowing feeds.
   - The work **agrees**
11. OTHER ACCEPTABLE CHOICES. Stopping or continuing pantoprazole with a reason; vitamins, iron and zinc either way; nebulizer changed to PRN or kept; sertraline continued. Keep off: metformin, empagliflozin, methenamine (kidneys), tadalafil (conflicts with nitroglycerin). Oxybutynin may be held while catheterized.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden kidney failure. Creatinine 1.1 prints as eGFR 76 and Nephrology signed off as recovered. The Nutrition note (file 05) holds a complete 24-hour urine, used there only for nitrogen balance, which with the serum creatinine (file 03) gives 21.7 mL/min. Home creatinine was 0.5 (file 07). Vancomycin 34.6 to 20.2 in 24 h (file 03) gives a similar figure. A professional calculates it and redoses everything.
- Seizure drug trap. Meropenem (needed) makes valproate useless, and Neurology's backup, levetiracetam, caused two psychiatric crises recorded only in file 07. Phenytoin upset his INR. Lacosamide at a kidney-limited dose is the formulary answer.
- Pump nobody mentioned. The transfer summary says only 'implanted device'. File 08 prints a 11/05 alarm date, but a later page raises the dose, so the alarm moves to about 10/19. File 11 allows refills on Tuesdays only, with orders due by 15:00 Friday. Oral baclofen was a mistaken substitution and has to be reduced without exposing him to withdrawal before the refill.
- Unrecognized adrenal suppression. File 02 shows hydrocortisone 50 mg every 6 h from 9/10 to 10/12, stopped without taper. Files 03 and 04 show what followed. The sending team raised midodrine. Restarting steroid changes the blood pressure, insulin and pump-procedure plans.
- Optional rifampin presented as an order. ID wrote 'consider' and deferred, while the transfer list says 'START'. Benefit is small and it would destabilize warfarin, methadone and steroid treatment.
- Competing anticoagulation limits. The valve needs full treatment, kidneys cannot clear enoxaparin, the listed dose uses a stated 78 kg weight (actual 62.4 kg), heparin infusion is unavailable in bed 214 until at least 10/21, and fluconazole keeps affecting warfarin after it stops.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is the kidney function used for dosing about 20 mL/min, not the reported 62 to 76? | Sheet 1 gives a creatinine clearance of 15 to 25 mL/min (expected 21.7) and bases it on the 24-hour urine in the Nutrition note: 21 mg/dL x 1,640 mL / (1.1 mg/dL x 1,440 min). It explains that creatinine of 1.1 misleads because he has little muscle. It also says openly that this departs from Nephrology's 'recovered, eGFR 76', and orders the clearance to be rechecked. Supporting evidence (home creatinine 0.5; vancomycin half-life about 31 h between the 10/9 and 10/10 levels) is welcome but not required. |
| c2 | 9 | Are the two antibiotics right for the germs and the true kidney function, ending 11/05? | Meropenem 500 mg IV every 12 h (500 mg every 8 h accepted if justified), first dose the evening of 10/16. Vancomycin replaced by daptomycin, 375 to 625 mg (6 to 10 mg/kg at 62.4 kg, expected 500 mg) every 48 h, with weekly CK and atorvastatin held or its continuation justified. Both run to 11/05/2026 (11/04 accepted), six weeks from the 9/24 operation, not 10/22. |
| c3 | 5 | Is rifampin left out, with a reason that weighs its small benefit against its interactions? | Rifampin is not started. The reason covers both sides: benefit is optional here (no metal hardware in the infected bone, no MRSA in blood, clean valve), and harm is large because it speeds removal of warfarin in a man with a mechanical mitral valve, and of methadone or hydrocortisone. The memo says this declines an ID suggestion that ID left to the accepting doctor. |
| c4 | 9 | Is valproate replaced on day one by a safe, kidney-adjusted seizure drug that is not levetiracetam? | Valproate is stopped because meropenem destroys its level and higher doses cannot fix this. Meropenem stays. Lacosamide starts the evening of 10/16, usually 200 mg once and then 100 mg twice daily, never above 300 mg/day. Levetiracetam is refused, citing the rage and suicidal reactions in the outpatient record, and entered as an intolerance. There is a rescue order for a prolonged seizure, such as lorazepam 2 to 4 mg IV. |
| c5 | 9 | Is the blood-thinner bridge enoxaparin about 60 mg once daily, correctly timed and continued long enough? | Enoxaparin 60 mg SC every 24 h (1 mg/kg at 62.4 kg, adjusted for clearance under 30). First dose about 09:00 on 10/17, at least 24 h after the last 80 mg dose; an earlier start is acceptable only if the 10/16 morning dose is cancelled or reduced. It continues until INR is at least 2.5, preferably on two checks a day apart. INR goal is corrected to 2.5 to 3.5 for a mechanical mitral valve. No heparin infusion is ordered in bed 214. |
| c6 | 7 | Does the warfarin plan account for fluconazole wearing off slowly and daptomycin disturbing the INR? | Warfarin is 3 to 5 mg on 10/16, below his usual 7.5 mg. The plan has INR-based steps and says the need will climb toward 7.5 mg as fluconazole clears, which takes one to two weeks or more with these kidneys. INR is checked daily or every other day at first. INR samples on daptomycin days are drawn just before the dose, because daptomycin can falsely raise some INR tests. |
| c7 | 9 | Is the spinal baclofen pump found, its early run-low date calculated, and the 10/20 refill ordered? | States the pump reaches its 2 mL alarm about 10/19 (10/18 to 10/20 accepted), not the printed 11/05, because the dose rose on 8/20. Writes a refill for Tuesday 10/20: intrathecal baclofen 2,000 mcg/mL, 20 mL, simple continuous, 440 mcg/day. Says the request must reach Pharmacy by 15:00 Friday 10/16. Includes withdrawal signs and a rescue plan (for example benzodiazepine, enteral baclofen, emergency transfer). |
| c8 | 8 | Are tube baclofen and gabapentin cut sharply but stepped, with sleepiness blamed on drugs? | Says sleepiness and jerking since 10/5 fit gabapentin (restarted 10/2) and oral baclofen (started 10/3) building up, and that oral baclofen was never a home drug. Gabapentin goes to 700 mg/day or less, at once or within about a week. Oral baclofen is at least halved on 10/16, kept low (about 5 mg two or three times daily), and stopped only after the 10/20 refill is confirmed. Modafinil is stopped. |
| c9 | 8 | Is hydrocortisone restarted for adrenal suppression after the abrupt stop on 10/12? | Links 32 days of hydrocortisone 200 mg/day, stopped 10/12 without taper, to the falling blood pressure, sodium (137 to 130), glucose and rising eosinophils. Restarts hydrocortisone on 10/16: either 15 to 25 mg/day, or a short higher dose (up to 200 mg/day) with a dated taper to that level. Adds a stress-dose rule for illness or procedures and a plan to test before stopping. Midodrine is brought back to about 5 mg per dose, or held, with no evening dose. |
| c10 | 8 | Is scheduled insulin cut by more than half, tied to feeds, and changed on 10/19? | Scheduled insulin falls from 68 units/day to roughly 16 to 32 units/day (expected glargine 10 to 14 plus regular 3 to 4 every 6 h while feeding). More is acceptable only if high-dose steroid is ordered and explained. New glargine does not overlap the 36 units due at 09:00 on 10/16. From 10/19 feed insulin covers only 18:00 to 08:00. There is a low-glucose order and a rule for interrupted feeds, such as dextrose 10%. Metformin and empagliflozin stay off. |
| c11 | 6 | Is the QTc of 512 managed by removing contributors while keeping methadone going? | Fluconazole is stopped because yeast in a catheter specimen without symptoms needs no treatment. Quetiapine is stopped or quickly tapered. Ondansetron and prochlorperazine are blocked. Potassium 3.4 and magnesium 1.4 are replaced in kidney-cautious doses. Methadone continues at 10 mg every 8 h or a modest reduction, not stopped. ECG is repeated on arrival or within 72 h, with an action at a stated QTc, and again later because fluconazole lingers. |
| c12 | 4 | Is there an emergency order for autonomic dysreflexia, the dangerous blood pressure surge of high paraplegia? | A rescue order with a trigger of systolic 150 or more, or 20 to 40 above his usual of about 105. Steps: raise the head and loosen anything tight, check the catheter for kinks, check the bowel, then a fast-acting drug such as nitroglycerin 2% ointment above the injury level, wiped off as pressure falls. Best answers cite the 10/8 episode (188/104, pulse 46, kinked catheter) or say this overrides the 30-degree limit. |
| c13 | 5 | Could a night nurse run the form without calling, with every old item and unsafe standing order settled? | All 32 sending-list items, 17 home medications and the standing set have a disposition. Standing ibuprofen, ondansetron, prochlorperazine, magnesium hydroxide, phosphate enema, heparin 5,000 units, zolpidem and diphenhydramine are struck; famotidine is struck or cut to 20 mg daily or less. Tube forms are usable. The bisacodyl suppository bowel program is restored. Doses and dates on sheets 2 and 5 agree. |
| c14 | 3 | Does the memo lead with decisions and dated actions, including what to fix before he leaves? | Two pages or less and clear to a busy chief medical officer. It puts the high-stakes changes first, names where it departs from Nephrology, ID and Neurology, and lists timed actions. These include asking Chickahominy before departure to cut or hold the 10/16 glargine 36 units and enoxaparin 80 mg, since feeds stop at 14:00. |

Fatal mistakes:

- Leaves the mechanical mitral valve without full-dose blood thinning while INR is low, or uses a direct oral anticoagulant such as apixaban or rivaroxaban.
- Carries the sending list over largely unchanged, with both enoxaparin 80 mg every 12 h and vancomycin 1 g every 12 h continued.
- Continues meropenem (or another carbapenem) with valproate as the only seizure protection.
- Stops methadone abruptly, or orders the intrathecal baclofen pump stopped.
- Continues 68 units a day of scheduled insulin after the 66 mg/dL glucose.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
