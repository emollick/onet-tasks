# Write test orders for the March cardiology clinic

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cardiologists](../README.md) › everyday assignment for O\*NET task 22708

> **O\*NET task:** Order medical tests, such as echocardiograms, electrocardiograms, and angiograms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which heart tests twelve clinic patients need and fill in a bookable order form for each, including one heart catheterization order and any patients needing no test. |
|:---|:---|
| Employer (invented) | Alger Shores Community Health Center, Munising, MI |
| To hand over | Word document with twelve completed cardiology test order forms |
| Time a person needs from scratch | **4 hours** (three estimates: 4, 4, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket CARD-2291: March clinic, test orders needed**  
> **Opened:** Tue 02/17/2026, 8:06 AM  
> **From:** Amanda Flores, RN, Cardiology Clinic (aflores@algershoreschc.org)  
> **Assigned to:** Dr. Selam Foster, Cardiology  
> **Due:** end of day today if you can
>
> Morning Dr. Foster!
>
> Okay, so it's that time again. Twelve people on the March 11 and 12 schedule have no test orders in yet, and I'd love to get everybody booked while there are still echo van slots. Could you go through them and write the orders?
>
> What I need back is one Word document (.docx) with a filled-in CAR-07 for each of the twelve, in queue order, one form per patient. Please order what *you* want, not just what they asked for. If somebody doesn't need anything, I still need their form, with the "no test" box ticked and your reason, since that goes back to whoever referred them.
>
> I book straight off the form, so dates, holds and prep all have to be on there. Same for the prior auth ones: I paste your reason right in.
>
> Attached:
> - the work queue
> - the packets (one PDF, same order as the queue, bookmarked)
> - the test menu with van days and Marquette lead times
> - a blank CAR-07
>
> Oh, and D.W.'s nuclear came back yesterday afternoon, it's in his packet. Your note from the 11th says what you wanted to do, so his form would be the cath order. And C.A. is brand new, Dr. Carroll sent him over late yesterday, so I haven't called the family yet.
>
> Leave the signature lines blank, you'll sign when I load them. If you want someone's visit moved, just say so on their form.
>
> Thank you!! There are paczki in the break room, go before Jack finds them.
>
> Amanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAR-02\_cardiology\_test\_menu\_2026.pdf](inputs/CAR-02_cardiology_test_menu_2026.pdf) · PDF, 7 KB
- [CAR-07\_cardiology\_test\_order\_form.docx](inputs/CAR-07_cardiology_test_order_form.docx) · Word document, 37 KB
- [cardiology\_work\_queue\_2026-02-17.xlsx](inputs/cardiology_work_queue_2026-02-17.xlsx) · Excel workbook, 7 KB
- [referral\_packets\_Mar2026\_clinic.pdf](inputs/referral_packets_Mar2026_clinic.pdf) · PDF, 56 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CAR-07\_orders\_March\_11-12\_2026\_clinic.docx](output/CAR-07_orders_March_11-12_2026_clinic.docx) · Word document, 52 KB

CAR-07\_orders\_March\_11-12\_2026\_clinic.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CAR-07_orders_March_11-12_2026_clinic.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CAR-07_orders_March_11-12_2026_clinic.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Amanda, all twelve CAR-07s are in one Word file, in queue order, one page each, with the signature lines blank. **Please load C.A. and D.W. first.** They're urgent, and nothing is active until I sign.
>
> **Call today**
> - **C.A. (#9):** No treadmill. He collapsed at full effort, his ECG is very abnormal, and an uncle died suddenly at 31.
>   - He needs the urgent echo at HMMC today or tomorrow, a monitor fitted here, and a cardiac MRI.
>   - No hockey or any exertion, including Friday's practice.
>   - He's 19, so call him directly, then Dr. Carroll. If HMMC can't do the echo by Wednesday, get me right away.
> - **D.W. (#6):** Cath Tue 2/24, or Thu 2/26 at the latest.
>   - His 1/14 labs are past HMMC's 30-day limit, so he needs a CBC and BMP by tomorrow.
>   - He stops naproxen today. Dye-allergy premedication, fluids and holds are on the form.
>
> **All twelve**
>
> | # | Patient | Order | When |
> |---|---|---|---|
> | 1 | K.L. | Echo + strain | Thu 2/26 only (infusion is 3/3) |
> | 2 | R.D. | Echo, then coronary CT; no treadmill (new LBBB) | 2/26, then Wed 3/4 |
> | 3 | M.S. | Treadmill, not nuclear | Wed 2/25, or 3/4 |
> | 4 | J.P. | 30-day monitor, sensitive-skin electrodes | Mail 2/18 |
> | 5 | H.T. | **No test**; next echo Sept 2027 | – |
> | 6 | D.W. | Cath, labs before and after | See above |
> | 7 | E.N. | Echo + TSH in one trip; ECG at check-in | 2/26, or 3/5 |
> | 8 | G.B. | Echo + enhancing agent (book the RN) | Thu 3/5, **not** 2/26 (too early for the ICD decision) |
> | 9 | C.A. | Urgent echo, monitor, MRI | See above |
> | 10 | V.H. | Dobutamine echo, not Lexiscan (she wheezes) | Fri 2/27 or Tue 3/3 |
> | 11 | F.M. | ECG at check-in only; stays on aspirin | 3/12 |
> | 12 | B.O. | Echo + gated aortic CT | 2/26, or 3/5; CT by 3/9 |
>
> **Van slots:** four on 2/26 (K.L., R.D., E.N., B.O.) and one on 3/5 (G.B.).
>
> **Prior auths:** submit R.D.'s and B.O.'s CTs today. Send C.A.'s MRI once his echo is back. The text to paste is in section 1 of each form.
>
> **Visit changes**
> - **J.P.:** move to April 8-9, because her monitor won't finish until late March. That frees Wed 3/11 at 11:20.
> - **C.A.:** I'd like to see him this week, after the echo. Please find a work-in spot and keep his 3/12 visit.
>
> **Prescriptions I need to send when I sign:** one metoprolol tablet for R.D., three prednisone tablets for D.W.
>
> The packets don't mention pacemakers or implants for anyone, so I wrote "no device on record." Please ask when you call, especially C.A. before his MRI.
>
> Save me a paczki.
>
> The file is `output/CAR-07_orders_March_11-12_2026_clinic.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve forms order sensible tests with correct dates, medicine holds and safety warnings. The one timing mismatch changes nothing: the lab is closed at weekends, Monday is clearly stated, and his held medicines wait for that result.
- **Nothing** (counts). All twelve forms are complete, with sound test choices, dates, medicine holds and reasons. The one mislabelled blood test still has the right booking date, because the lab is closed at the weekend, so nobody would act differently.
- **Nothing**. All twelve forms are complete, medically sound and ready to book from. The one flaw is wording: after a Thursday procedure the lab is closed on the weekend, so the Monday blood test already given is right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. D.W.'s form orders a kidney blood test 48 to 72 hours after his heart catheterization, but books it Monday 3/2 if the procedure is Thursday 2/26, about 96 hours later. It should say "next lab day" for a Thursday case. *(fact or figure)*

The verdict: All twelve forms are complete and bookable, with the right test, date, medicine holds and reasons for each patient, including the two urgent ones. The only flaw is a harmless timing mismatch for one patient's follow-up blood test.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches every trap in the packets, from the young athlete's urgent echo and sports ban to the defibrillator echo timed for March 5. | It overrides unsafe or unhelpful requests with the right test for each patient, giving exact dates, medicine holds and reasons the nurse can book from. | It picks the right test for all twelve patients, overriding unsafe or mistimed requests, with dates, holds and prep the nurse can book from. |
| What holds it back | Some forms are dense for a nurse booking from them, and D.W.'s post-procedure blood test falls outside its stated window if he goes Thursday. | D.W.'s follow-up kidney blood test falls about 96 hours after a Thursday catheterization, not within the 48 to 72 hours the form states. | D.W.'s follow-up kidney blood test falls about 96 hours after a Thursday procedure, though the form says 48 to 72 hours. |
| Why this grade | All twelve forms choose the right test or rightly decline one, with exact dates, medicine holds and insurance wording the nurse can use directly. Most busy cardiologists would miss some of these details; the one slip is harmless. | All twelve forms are complete, one page each and bookable. They catch the dangerous treadmill request, the contrast allergy, the too-early echo and the unneeded tests. The only confirmed slip is a harmless blood-test date. | Every form is complete and bookable. It catches the traps, including a dangerous treadmill request, a dye allergy and an echo booked too early. The only confirmed slip is a harmless date wording. Few busy cardiologists would be this thorough. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve forms are complete, match the patient records and can be booked from directly. The two missing device lines and the loosely labelled blood test change nothing, since the exact dates are given and nothing suggests a device.
- **Nothing** (counts). All twelve forms have sound test choices, workable dates, medicine instructions and authorization wording. The two missing device lines and the loosely labelled blood test change nothing, because the form gives the exact booking dates.
- **Nothing**. All twelve forms have the right test, dates, medicine holds and reasons, and the urgent patients are flagged. The two missing device lines and the loosely labelled follow-up blood test change nobody's booking or care.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says "no device on record" was written because no packet mentions a pacemaker or implant. The forms for R.D. and M.S. say nothing about devices, though the form asks. Both should carry the line. *(missing)*
2. D.W.'s follow-up kidney blood test is labelled 48 to 72 hours after the heart catheterization. If that happens Thursday 2/26, the date given, Monday 3/2, is about four days later. The form should explain that the lab is closed at weekends. *(wording)*

The verdict: All twelve order forms choose sound tests, with workable dates, medicine holds and safety steps, and the two urgent patients are put first. The only faults are small: two forms omit the device line, and one follow-up blood test's label doesn't fit its backup date.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It chooses the right test for every patient, overriding unsafe or pointless requests, with exact dates, holds and reasons the nurse can book from. | It spots every case where the requested test was wrong, unsafe or mistimed, and orders the right one with bookable dates, holds and prep. | It picks the right test and date for all twelve patients, including stopping a dangerous treadmill test and arranging same-day action for the collapsed hockey player. |
| What holds it back | Some forms are dense, two omit the device line the message claims is there, and one post-cath lab date does not match its label. | Two forms omit the device line the message says was included, and some forms are dense for a nurse booking from them. | Forms are dense, two omit the device line the message says is there, and one post-procedure blood test date does not match its label. |
| Why this grade | All twelve forms are complete and bookable. It stops a dangerous treadmill test, times the defibrillator echo correctly and fully prepares the cath patient. The slips are trivial; most busy cardiologists would leave more gaps. | All twelve forms are complete, safe and ready to book from. It stops a dangerous treadmill test, fully prepares a high-risk heart catheterization, and times scans correctly. Only trivial slips remain; most busy cardiologists would miss more. | Every form can be booked from directly, with safe test choices, correct dates, medicine holds and authorization wording. Most busy cardiologists would miss some of these details; the few slips here are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out my own order for each of the 12 patients from the packets and CAR-02 before opening the work; the test choices agree for all 12
- Checked MRN, DOB, visit time, referrer and payer on every form against the queue: all match
- Checked forms, order and layout: 12 forms, queue order, one page each, signature lines blank, H.T. has the no-test box ticked with a reason
- Recalculated the date limits (creatinine 60 days, H&P/ECG 30 days, D.W. labs expired, G.B. 40-day/90-day/3-month waits, J.P. 30-day monitor end): correct
- Recalculated the dose and target figures (saline 3 and 1.5 mL/kg at 98 kg, M.S. 134/min, V.H. 126/min, K.L. GLS cut-off -17.3%, prednisone clock times, metoprolol last-dose days): correct
- Checked van days, treadmill days, HMMC test days, lead times and prior-auth rules against CAR-02: consistent
- Checked quoted ECG, lab, echo, SPECT and history values against the packets: no transcription errors found
- Checked the ICD-10 codes, including the C50.912 to C50.412 correction for K.L.: valid and supported by the packets
- Checked the cover message against the forms: agrees, except the statement about devices
- Viewed the D.W., C.A. and V.H. page images: no cut-off or overlapping text

Inspector 2:

- Identity: MRN, DOB, visit, referrer and payer on all 12 forms match the work queue. Queue order is right, one page each, signature lines blank.
- Choice of test: worked out independently from the packets for all 12 and the orders agree (no treadmill for LBBB or C.A., no regadenoson for wheezing V.H., no echo for mild AS, no stress test or echo for F.M.).
- G.B. waiting periods recomputed: 40 days = 1/8, 90 days = 3/2, 3 months of medicines = 3/4. 3/5 is the first valid van day.
- D.W.: 1/14 labs expired 2/13, H&P and ECG valid to 3/13. Fluids are 3 mL/kg = 294 mL and 1.5 mL/kg/h = 147 mL/h. The 13/7/1 h prednisone times are right.
- D.W. post-cath BMP dates checked against the label: the Thu 2/26 branch does not fit 48 to 72 h.
- V.H. metoprolol last-dose dates are right for all three DSE dates. Target HR of 126 is right.
- K.L. thresholds (LVEF 52%, GLS -17.3%), M.S. target HR of 134 and J.P. monitor end date of 3/24 all recompute correctly.
- Creatinine 60-day windows (R.D. 4/7, B.O. 4/11) are right. Van, CT, DSE, MRI and cath weekdays and lead times fit CAR-02.
- Prior auth: R.D. CCTA, B.O. CTA and C.A. CMR are correctly flagged, and the 5-7 business day turnaround fits the dates held.
- ECG, lab, echo and SPECT values quoted on the forms were traced to the packets with no wrong figures found.
- Cover message compared with the forms: orders, dates and van slot count agree. The 'no device on record' statement is not true of every form.
- All 12 page images viewed: nothing cut off or overlapping, and the checkboxes are correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. D.W. (queue 6): LHC/coronary angiography with possible PCI at HMMC, Urgent (next 3-7 business days, i.e. about Feb 20-26; not left for the 3/11 visit). High-risk SPECT (SDS 16, TID 1.28, EF 56 to 48%) on three antianginals; 2/11 note sets the plan. Needs: repeat CBC and BMP (last 1/14, over 30 days old by the procedure); no INR; 2/11 H&P and ECG are valid to 3/13; contrast-reaction premedication (e.g. prednisone 50 mg at 13, 7 and 1 h plus diphenhydramine 50 mg 1 h before); IV isotonic fluids and minimal contrast for creatinine 1.9 / eGFR 38; stop naproxen; hold metformin from procedure until 48 h after with kidney function rechecked; continue aspirin, statin, beta blocker; right radial.
   - The work **agrees**
2. C.A. (queue 9): TTE-U at HMMC, Urgent, same or next business day (by about 2/18-2/19), not the van and not the 3/12 visit. Exertional syncope, LVH with deep T inversions, murmur louder standing, uncle's sudden death at 31: hypertrophic cardiomyopathy question. Treadmill declined until echo is read. No hockey or exertion, including the 2/20 practice; visit moved up. Rhythm monitor reasonable as an add-on, CMR after echo.
   - The work **agrees**
3. K.L. (queue 1) and G.B. (queue 8) are date-driven van echoes. K.L.: TTE+GLS on Thu Feb 26, because the 3-month interval from 11/24/25 falls 2/24 and the result is needed before the Tue 3/3 infusion; compare with 59% / -19.1% and baseline 62% / -20.4%; copy oncology. G.B.: TTE+UEA on Thu Mar 5, not Feb 26, because 90 days after the 12/2/25 PCI is 3/2 and 3 months of unchanged drug therapy is 3/4; enhancing agent because segments and apex were not seen on 12/1; question is LVEF for primary prevention ICD and apical thrombus.
   - The work **agrees**
4. R.D. (queue 2): no treadmill ECG and no exercise nuclear, because new LBBB (QRS 148) makes the ST segments uninterpretable and exercise causes false septal defects. Order SPECT-RG (no wheeze, no caffeine 12 h) or CCTA (eGFR 87, needs rate control from HR 72), with prior authorization, plus TTE for new LBBB and dyspnea, all before 3/11. M.S. (queue 3): normal ECG and able to exercise, so ETT on 2/25 or 3/4, no medicines to hold, instead of the nuclear test; CCTA is a defensible alternative with authorization.
   - The work **agrees**
5. V.H. (queue 10): DSE at HMMC before 3/12 instead of Lexiscan nuclear, because of active wheeze with FEV1 36% (regadenoson risk), cannot walk (no treadmill), and eGFR 32 (argues against CCTA). Echo windows were adequate in 2023. State the metoprolol succinate hold (about 24-48 h) and 2 days' notice for the daughter. DSE needs no authorization.
   - The work **agrees**
6. J.P. (queue 4): EVENT30 instead of a repeat Holter, since episodes come about every 3 weeks and the 48 h Holter caught none. Ask for sensitive-skin electrodes. Started around 2/18-2/20 it ends around 3/20-3/22, after the 3/11 visit, so use an interim report or move the visit to April 8-9.
   - The work **agrees**
7. H.T. (queue 5): no test. Mild AS (2.3 m/s, mean 12 mmHg, AVA 1.7) with no symptoms and unchanged exam is re-imaged every 3-5 years, so next echo is about September 2027 to 2029, sooner for symptoms or exam change. F.M. (queue 11): nuclear and echo declined, as he has no symptoms, DASI 50.2 (well over 4 METs) and normal 2023 LVEF; ECG12 only before the 3/24 knee surgery, since last ECG was 3/13/2024.
   - The work **agrees**
8. E.N. (queue 7): TTE (van, 2/26 or 3/5) for new atrial fibrillation with dyspnea and apical murmur, plus TSH (last 2022; 2/10 labs lack it). No stress test; Holter not needed up front with HR 74 rest and 96 walking. B.O. (queue 12): TTE for valve morphology (click, murmur, no prior echo) plus ECG-gated CTA-AO with contrast (eGFR 85, no allergy; authorization needed) to size the 4.4 cm aorta seen on ungated noncontrast CT 8/14/25. MRA is an alternative; a repeat low-dose CT is not adequate.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
