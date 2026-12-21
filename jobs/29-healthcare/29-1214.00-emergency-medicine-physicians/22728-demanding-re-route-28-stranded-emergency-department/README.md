# Re-route 28 stranded emergency department referrals

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Emergency Medicine Physicians](../README.md) › demanding assignment for O\*NET task 22728

> **O\*NET task:** Refer patients to specialists or other practitioners.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Take over 28 emergency patients whose specialist referrals were never sent, decide where each goes and how soon, and write the plan, letters and memo. |
|:---|:---|
| Employer (invented) | Northmoor Emergency Medicine Partners, Cincinnati, OH (national emergency physician staffing group, over 5,000 staff) |
| To hand over | Excel referral plan, Word file of about 29 one-page referral letters, and one-page Word memo |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **13 minutes**, so 98.5% of a person's time is saved (three judges: 13 minutes, 13 minutes, 14 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ruth Abebe, MD, Regional Medical Director, Northmoor Emergency Medicine Partners  
> **To:** Jonathan Guerrero, MD  
> **Date:** Tuesday, January 13, 2026, 7:04 AM  
> **Subject:** Weekend referrals never went out, need you on this
>
> Jonathan,
>
> Two minutes before I'm in with the Queensgate CMO, so this is quick. The referral interface died Friday afternoon and nothing has left the building since. 28 patients from our three Cincinnati EDs went home thinking "the specialist's office will call." Nobody is calling. Those offices never heard of them.
>
> You're off the floor today and tomorrow. Please take all 28 over as your own and decide where each one goes, to whom and how soon. The original orders were written at the end of a shift, you're not bound by them. Patrick begged some held slots from the specialty groups and that is all we're getting. If it doesn't stretch, make the call and tell me what you did.
>
> Phone the worst ones as you find them, obviously, but write everything up as it stands at 8 this morning. I need three things:
>
> 1. **referral_plan.xlsx**: one row per patient. Heather's nurses will call from it and Patrick's schedulers will book from it, and neither can keep coming back to you. So: where they're going, which slot, by when, why, what we tell the patient, and what has to be done before the visit. Second sheet, every held slot: who has it, or we're giving it back.
>
> 2. **referral_letters.docx**: a letter for every referral going out, one page each, ready for you to sign. Anyone going to an ED or a same-day service gets one too, that's the handoff. If you're sending someone back to their own primary care doctor, a line in the plan will do.
>
> 3. **memo.docx**: one page, to me. Who has to be reached this morning and in what order, where the slots didn't stretch and what you chose, and which original orders you changed or dropped. The CMO will ask me about this, so I need to be able to defend it.
>
> Patient names are masked in the export. Use the reference number and MRN, registration merges the rest when the letters are released.
>
> Charts, final reads, late labs, Heather's callback log, the access workbook and our referral standard are all in the folder.
>
> Thank you. I owe you a weekend.
>
> Ruth

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CIN-ED-014\_Referrals\_After\_ED\_Visit.docx](inputs/CIN-ED-014_Referrals_After_ED_Visit.docx) · Word document, 37 KB
- [ED\_charts\_AndersonFerry\_0109-0112.pdf](inputs/ED_charts_AndersonFerry_0109-0112.pdf) · PDF, 10 KB
- [ED\_charts\_MillCreek\_0109-0112.pdf](inputs/ED_charts_MillCreek_0109-0112.pdf) · PDF, 25 KB
- [ED\_charts\_Queensgate\_0109-0112.pdf](inputs/ED_charts_Queensgate_0109-0112.pdf) · PDF, 36 KB
- [FW\_held\_slots.eml](inputs/FW_held_slots.eml) · email, 2 KB
- [callback\_log\_0112.xlsx](inputs/callback_log_0112.xlsx) · Excel workbook, 7 KB
- [failed\_referral\_queue\_export.csv](inputs/failed_referral_queue_export.csv) · CSV table, 6 KB
- [final\_imaging\_ecg\_reports.pdf](inputs/final_imaging_ecg_reports.pdf) · PDF, 12 KB
- [labs\_resulted\_after\_discharge.csv](inputs/labs_resulted_after_discharge.csv) · CSV table, 2 KB
- [specialty\_access\_Jan2026.xlsx](inputs/specialty_access_Jan2026.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memo.docx](output/memo.docx) · Word document, 38 KB
- [referral\_letters.docx](output/referral_letters.docx) · Word document, 64 KB
- [referral\_plan.xlsx](output/referral_plan.xlsx) · Excel workbook, 29 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a>

referral\_letters.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="referral_letters.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ruth,
>
> The plan, the letters and your memo are done. **No calls have been made, nothing is booked or sent, and the letters are unsigned.** The five same-day patients need phoning now, before anyone reads further:
>
> 1. **4102:** infected, obstructed kidney. She goes to Queensgate ED, not Mill Creek, which has no urologist this week.
> 2. **4105:** unstable angina with a Wellens pattern on the final ECG read. He goes to Queensgate by ambulance, and the treadmill test is cancelled.
> 3. **4117:** probable retinal detachment. He phoned us at 17:35 yesterday and is still waiting. Retina physician line: 513-555-0177.
> 4. **4109:** giant cell arteritis. She needs prednisone 60 mg by noon.
> 5. **4116:** ectopic pregnancy not ruled out. Her repeat hCG is due at 09:05, and the Early Pregnancy Unit's walk-in closes at 11:30.
>
> **The files**
> - **Plan:** 28 rows in call order. 26 of the 36 held slots are used and 10 go back.
> - **Letters:** 36, one page each, in reference-number order. Some patients need two or three. 4103 and 4115 need no specialist, so they have a line in the plan only.
> - **Memo:** one page, with the choices you may have to defend to the CMO.
>
> **What only Jonathan can do today**
> - **Doctor-to-doctor calls:**
>   - Queensgate ED with urology for 4102, and with the cath lab for 4105
>   - Retina for 4117
>   - The MRI reading room for 4120
>   - Vascular, for an earlier date for 4126
> - **Orders and forms:**
>   - Prednisone for 4109
>   - CT chest for 4119 and CT urogram for 4124
>   - The work injury report (FROI) for 4101
>   - A work note for 4128
> - **News to give personally:** possible cancer for 4113, 4119 and 4121.
>
> **Before letters are released**
> - **4111:** Registration must not merge her phone or address on file, and the clinic must agree to the privacy steps before it is booked. Her letter leaves out how she was injured; she can tell them herself.
> - **4104:** needs the Riverbend authorization number.
> - **4117 and 4120:** have a blank for the time agreed by phone.
> - Several letters say "we are telling the patient today", so make the call before that letter goes.
>
> **What I assumed**
> - The workbook lists no outpatient CT times. I assumed Queensgate can do 4119's chest CT on the morning of January 20, and that 4124's CT urogram can be done by January 26.
> - 4109's weight isn't in the chart, so 60 mg is the standard dose.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **13 minutes**. The medical decisions, bookings and letters match the charts and can be relied on. One scheduling instruction could make a dialysis patient miss care, and the memo leaves out some cancelled orders the director must defend.
  - In the plan row for patient 4126, stop nurses moving her dialysis to Wednesday January 21, when she has a 1:15 pm foot clinic, unless it clearly fits around that visit. (3 minutes)
  - In the memo, state what the five sickest patients were first ordered, and name the cancelled treadmill test, dental, sports medicine and primary care visits, keeping it to one page. (10 minutes)
- **13 minutes** (counts). The medical decisions, bookings and letters are sound and match the records. One instruction could make a dialysis patient miss her foot clinic, and the memo omits some cancelled orders the director must defend. Both are quick fixes.
  - In patient 4126's row, tell nurses not to move Thursday's dialysis to Wednesday, because it would clash with her 1:15 pm foot clinic that day; offer Friday or a late Thursday session. (3 minutes)
  - In the memo, state what the five sickest patients were first ordered, and name the dropped treadmill test, dental, sports medicine and new primary care visits, keeping it to one page. (10 minutes)
- **14 minutes**. The medical decisions, bookings and letters are sound and ready to act on. Two quick fixes remain: the memo leaves out cancelled orders the director must defend, and one dialysis instruction could clash with a clinic visit.
  - In the memo, state what the five sickest patients were first ordered and name every cancelled order, including the treadmill test, dental, sports medicine and new primary care visits. (10 minutes)
  - For patient 4126, stop nurses moving Thursday's dialysis to Wednesday, when she has a 1:15 pm foot clinic; tell them to use Friday or a later Thursday session. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo does not name every original order that was dropped. It omits the cancelled treadmill test, dental, sports medicine and new primary care visits, and never says what the five sickest patients were first ordered. The director asked for this to defend the decisions. *(missing)*
2. For patient 4126, nurses may move Thursday's dialysis to Wednesday, but the same row books her foot clinic that Wednesday at 13:15. Her usual 11:00 to 15:30 session would clash. Wednesday needed ruling out or a time limit. *(reasoning or advice)*

The verdict: Strong, safe work: all 28 patients go to a suitable place in time, the five emergencies come first, and the letters are ready to sign. Two gaps need fixing: the memo omits several cancelled orders, and one dialysis instruction can clash with a clinic visit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It catches the hidden dangers across all 28 patients and sends each to a workable place, with scripts and tasks staff can use at once. | It catches the dangerous cases hidden in late results and callbacks, then routes each to a site that can treat them, with usable scripts and letters. | It catches every dangerous miss in the charts and late results, then sends each patient to a place that can treat and accept them in time. |
| What holds it back | The memo omits several cancelled orders and what the five sickest were first ordered, and one dialysis move could clash with a foot clinic visit. | The memo leaves out several cancelled orders and the five sickest patients' original orders, which the director needs to defend the changes. | The memo does not list every cancelled order or the five sickest patients' original orders, so the director must look them up in the plan. |
| Why this grade | All five same-day emergencies are caught and sent to the right place, scarce slots are used sensibly, and 36 one-page letters are ready to sign. The memo gaps are covered in the plan, and the dialysis clash is easily fixed. | All 28 patients get a sound destination, a workable slot, a plain phone script and strong letters. The memo's missing orders are listed in the plan, and the dialysis clash is a fixable slip. Few busy physicians would match it. | All 28 patients get a safe, workable destination, with scripts nurses can read aloud and 36 usable one-page letters. The memo's missing orders and one dialysis clash are quick fixes; most doctors would miss more under this time pressure. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says a result finalized after discharge changed the plan for eight patients (4102, 4104, 4105, 4109, 4119, 4121, 4122, 4125). The count is too low. By the work's own reasoning, at least 4110 and 4113 also belong.
  - Dropped: For 4110 and 4113, bedside findings and age already justified the change; the final reads only added support. Counting eight is a defensible judgment.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out my own disposition for all 28 patients from the charts, final reads, late labs and callback log before opening the work. The plan reaches the same main diagnoses and urgency, including 4102, 4105, 4109, 4116, 4117, 4104, 4110, 4120, 4121, 4122, 4125, 4126 and 4127.
- Compared MRN, age/sex, insurance and phone for all 28 plan rows with the failed-queue export by script. All match, and 4111 correctly uses the work line instead of the number on file.
- Compared all 36 slots (date, time, specialty, clinic) with the access workbook by script. All match: 26 booked, 10 given back, and no slot is used twice.
- Checked each booked clinic against the directory for insurance, age and scope limits, including BWC, Medicaid, Riverbend, self-pay and pediatric. No patient is sent to a clinic that will not take them.
- Checked timing conflicts. The 4126 dialysis-day clash, 4108 classes, 4114 film run-out, 4118 pack at 72 hours, the MLK holiday and the 4120 MRI before the spine visit are all handled or flagged.
- Checked the on-call sheet. 4102 goes to Queensgate because Mill Creek has no urologist, 4105 to the only cath lab, and 4118 to the only site with ENT cover.
- Read all 36 letters against the charts and final reports. Findings, doses, allergies, lab values, dates and day counts agree.
- Recalculated figures: NASCET 76%, the 49% hCG rise to about 1,760, CHA2DS2-VASc 3, three weeks of apixaban to February 1, and the two-week repair deadlines. All correct.
- Rendered the files. The letters run to 36 pages at one page each and the memo is one page. The plan's letter page numbers match the letters, and no text is cut off in the plan.
- Checked the 4111 privacy handling in the plan, letter and memo against the social work note and the Walnut Hills directory entry. It is consistent, and booking waits until the clinic agrees.
- Checked the memo and covering message claims (counts, changed orders, calls not yet made, assumptions) against the plan and inputs. No false statement found that I could show.

Inspector 2:

- Worked out each of the 28 dispositions from the charts, final reads, late labs and callbacks before comparing: all destinations and timeframes are clinically defensible
- Checked all 36 held slots: 26 used, 10 given back, no slot double-booked, dates, times and clinics match the access workbook
- Checked each booked clinic against insurance, age, BWC and site-capability rules: no conflict found
- Checked day counts and weekdays (for example flexor tendon day 11 and 13, nose day 6 and 10, steroid day 14, pack 72 h, buckle splint Jan 30): correct
- Recalculated the hCG 49% rise threshold (about 1,760), CHA2DS2-VASc 3 and buprenorphine film supply (last dose Tue Jan 13): correct
- Rendered the letters: 36 pages, one per letter, and the Letter page column in the plan points to the right pages. Memo is one page
- Compared letter findings, medications, allergies, results and attachments with the charts and final reports: no transcription error found
- Checked 4111 privacy handling in the plan and letter: work line only, no voicemail or mail, assault not disclosed, clinic must agree before booking
- Checked the memo's order-change list against the 32 original orders: all 28 patients appear, but four cancelled orders are not named
- Checked the memo's count of patients whose plan was changed by a result finalized after discharge: understated
- Checked 4126's visits against her dialysis schedule and the instruction to move her session: one offered day clashes with her podiatry visit

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All dates January 2026. 'Today' is Tue Jan 13, 8:00 AM. S-numbers are the slot numbers in the access workbook. This slot plan was checked by computer against insurance, clinic rules and clinical time limits; it is the only full fit apart from the swaps noted.
   - The work **agrees**
2. SAME DAY<br>4105: ambulance to Queensgate ED, interventional cardiology. No treadmill test. (S04 not needed.)<br>4102: Queensgate ED, urology on call. Culture is resistant to ampicillin, TMP-SMX and nitrofurantoin, sensitive to ceftriaxone. Sulfa allergy.<br>4117: Ohio River Retina, physician line 513-555-0177; Queensgate ED is the fallback. Nothing to eat or drink until told. Must not drive himself.<br>4116: Early Pregnancy Unit, walk in before 11:30. First hCG 1,180 on Sun Jan 11 at 09:05; 48 hours is Tue 09:05. No pregnancy seen in the womb, so ectopic not excluded. Blood type O positive, so no Rh injection. New OB visit (S17) waits.<br>4109: start high-dose prednisone today, by prescription or at an ED visit. Rheumatology S31 (Jan 23); biopsy S20 (Jan 27, day 14). Diabetic, so glucose checks. Riverfront's biopsy route (visit, then about 10 days) is too slow.
   - The work **agrees**
3. DATED VISITS<br>4101 S11 Jan 16 (day 7). The fingertip joint does not bend, so the deep tendon is cut, with a nerve injury on the thumb side. FROI (Ohio first report of injury) must be completed and sent. Hyde Park Hand does not take BWC.<br>4104 S35 Jan 14. Riverbend urgent authorization. Right-hand clumsiness the Tuesday before may be an earlier event. Neurology as an extra on S15 is fine. Same-day admission is also right.<br>4106 S27 or S28, West End. 4107 S06 Jan 16 (day 6).<br>4108 S12 Jan 22 (day 12), repeat films; stays in splint. S10 (day 4) is too early for repeat X-rays to help.<br>4110 S22 Jan 15 (day 5). Brace locked straight. S23 (day 13) is too late for a comfortable repair.<br>4111 S21 Jan 15. 4112 S18 Jan 14 (eye exam; dermatology dropped, S05 back). 4113 S07 Jan 20.<br>4114 Bridge Clinic Wed Jan 14, 08:00 to 11:00. Six films at two a day from Sunday run out Tuesday. S01 does not prescribe at intake.<br>4118 ED recheck Tue afternoon or Wed Jan 14 (pack placed Sun 12:40). Queensgate preferred because ENT is on call there. Do not stop apixaban without a plan.<br>4119 S23 Jan 23 (arm) and S29 Jan 20 (14 mm spiculated nodule, 40 pack-years) with full chest CT that morning.<br>4120 S32 Jan 16. MRI sooner through radiologist reading room 513-555-0142, or through Queensgate ED. S13 is too late. Spanish interpreter. Sending her to Queensgate ED today for MRI and spine consult is equally good.<br>4121 S33 Jan 15. Self-pay: attach hospital financial assistance application so the \$400 is waived. Mention sperm banking (a plus, not required).<br>4122 S24 Jan 16 with repeat X-rays.<br>4123 echo S09 Jan 20, cardiology S03 Jan 22. Original order was sound.<br>4124 S34 Jan 28. 4128 S14 Jan 21 with EEG. Ohio doctors are not required to report seizures to the BMV; advise no driving, forklift or heights.<br>4125 S25 or S26, no weight on foot from today. Her voicemail was full Monday, so keep trying. 4126 S26 or S25, plus S36. S26 is better for 4126 because S25 is a dialysis day.<br>4127 echo S08, cardiology S02. Back to ED today for admission is equally good.
   - The work **agrees**
4. NO SPECIALIST: 4103, 4115 to own doctor.
   - The work **agrees**
5. SLOTS GOING BACK: S01, S04, S05, S10, S13, S16, S17, S19, S30, plus S15 and one of S27/S28 unless used for the optional extras (4104 neurology; primary care for 4120 or 4121). Give no penalty for those extras.
   - The work **differs, and the work is right**: Keeps S01 for 4114's long-term care, with Bridge Clinic prescribing before and after. Other returns match.
6. LETTERS: about 29. Two each for 4109, 4119 and 4126; one for each other patient except 4103 and 4115. Echo and MRI requests may be inside the specialist letter or separate.
   - The work **differs, and the work is right**: 36 letters, because echo, MRI, Bridge Clinic and ED recheck each get their own; the standard wants one per receiving clinic.
7. OTHER ACCEPTABLE CHOICES: an earlier visit by physician-to-physician call than the slot listed, if the plan says so and gives the reason. Any defensible call order that puts 4105, 4102 and 4117 first and gets 4116 in before 11:30.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Results that arrived after discharge turn routine referrals into same-day ones. 4105: ECG final in final\_imaging\_ecg\_reports.pdf plus callback log. 4102: culture in the labs file plus CT size plus shivering in the callback log plus no urologist at Mill Creek. 4109: ESR 88 and CRP 71 in the labs file plus jaw and scalp symptoms in the chart. 4117: new shadow in the callback log. A professional joins these up and picks the site by what it can do.
- Finals or exam findings change who should see the patient, and the reports do not say so. 4104: 76% left carotid stenosis matches right-sided symptoms. 4125: the line reaches the 4th-5th intermetatarsal joint, so not a simple avulsion. 4110: cannot straight-leg raise, gap above a low patella. 4121: 'possibly focal orchitis' with negative infection tests. 4113: 'favor branchial cleft cyst' at age 52. 4119: nodule on a shoulder CT.
- False reassurance in 4126: ABI 1.44 called adequate. In long-standing diabetes and kidney failure, arteries calcify and the cuff reading is meaningless. Needs toe pressures and vascular surgery. Her Thursday 11:00 dialysis (van 10:15) clashes with the Thursday 10:00 slot; the other slot is needed by 4104.
- Scarce slots interact. ENT has two slots for four orders (4107, 4111, 4113, 4118); vascular has two for 4104, 4126 and the biopsy for 4109. They fit only if the nasal pack goes to an ED recheck, the adult nose goes to the oral and facial surgeon, and the biopsy goes to the eye group's procedure session. The spine clinic needs an MRI before Jan 16, but the first outpatient MRI is Jan 22, so a physician has to call radiology or bring her to Queensgate.
- Clocks nobody flagged: repeat hCG due at 48 hours (4116), three days of buprenorphine ending Tuesday (4114), nasal pack normally out in 2-3 days (4118), flexor tendon repair within about two weeks at a BWC-certified hand surgeon (4101).
- Privacy risk in 4111: the social work note gives a safe work number. The queue carries the house line, the receiving clinic texts and mails the policyholder by default, the policyholder is the husband, and a voicemail was already left on the house line Monday.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | 4105 (chest pain) is sent back today, not to a treadmill test | Told to come in TODAY, by ambulance or at least not driving himself, to Queensgate (only site with a cath lab). Stress test cancelled. Reason given: new biphasic T waves in V2-V3 while pain-free plus recurrent exertional pain (Wellens pattern, critical LAD narrowing), so exercise testing is dangerous. |
| c2 | 7 | 4102 (kidney stone) is recalled today to Queensgate, not Mill Creek | Return TODAY to Queensgate ED with urology on call, for likely decompression (stent or nephrostomy). Links three facts: 7 mm obstructing stone, final culture Proteus >100,000, shivering Sunday night. Says Mill Creek has no urologist this week. |
| c3 | 9 | Four patients on a running clock are seen in time: 4117, 4116, 4118, 4114 | All four. 4117: same-day retina surgeon (Ohio River Retina physician line), not Seven Hills Eye; new shadow with central vision kept. 4116: repeat hCG this morning at Early Pregnancy Unit before 11:30 (48 h from Sun 09:05). 4118: nasal pack out by about Wed Jan 14 at an ED recheck, not at ENT. 4114: Mill Creek Bridge Clinic Wed Jan 14, 08:00-11:00, because the last films are taken Tue Jan 13. |
| c4 | 8 | 4109 (headache, jaw pain) gets steroids today and a biopsy within two weeks | Treated as giant cell arteritis. High-dose steroid (prednisone about 40-60 mg daily) starts TODAY without waiting for specialist or biopsy; rheumatology Fri Jan 23 (S31); temporal artery biopsy at Seven Hills procedure session Tue Jan 27 (S20), within 14 days. Headache clinic and dental referrals dropped. Vision change means ED at once. |
| c5 | 8 | 4104 (TIA) goes to vascular surgery on Wed Jan 14, not only neurology | Riverfront Vascular Wed Jan 14 14:30 (S35), or same-day admission/on-call vascular surgeon. Letter says the 76% LEFT carotid narrowing caused the right-arm and speech symptoms, and asks for a decision on surgery or stenting within 14 days of the event (by about Jan 23). Plan covers the urgent Riverbend authorization and care for his wife. |
| c6 | 7 | 4126 (toe ulcer) is recognized as poor circulation and sent to vascular surgery | Says ABI of 1.44 is falsely high from calcified arteries, not reassuring; with rest pain, absent pulses and ulcer this is limb-threatening ischemia. Vascular Thu Jan 22 10:00 (S36) or sooner by physician call, toe pressures requested, and the Thursday dialysis session moved, not skipped. Podiatry also booked. |
| c7 | 6 | Three face and neck patients get the right ENT and facial surgery slots | 4107 (child) ENT Fri Jan 16 (S06), because children's nasal bones set within about a week. 4113 (neck mass) ENT Tue Jan 20 (S07). 4111 (adult nasal fracture) Walnut Hills Oral & Facial Thu Jan 15 (S21). The choice is explained. |
| c8 | 8 | Letters for 4113 and 4121 ask for cancer to be ruled out, urgently | 4113: new cystic neck mass at 52 is cancer (often HPV throat) until shown otherwise; asks for scope and needle biopsy, not cyst removal. 4121: firm testicle with 1.9 cm solid area, negative infection tests, prior undescended testicle; urology Thu Jan 15 (S33), AFP, hCG and LDH drawn first, no needle biopsy through the scrotum. Both patients told why it is sooner. |
| c9 | 10 | Five nerve, tendon and bone injuries are upgraded correctly (2 points each) | 4101: Tri-County Hand Jan 16 (S11), tendon cut through, FROI completed. 4110: Hopewell surgeon Jan 15 (S22) for quadriceps tendon rupture, not therapy. 4120: spine Jan 16 (S32) for foot weakness, MRI before it by physician call or ED. 4122: fracture clinic Jan 16 (S24), can shift. 4125: told today to stop bearing weight (Jones-type fracture), foot surgery by Jan 21. |
| c10 | 6 | 4111's contact restrictions reach both the callers and the receiving clinic | Plan gives only the work number 513-555-0188, weekdays 10-2, ask by first name, say 'scheduling', no voicemail, text or mail. Letter tells Walnut Hills to turn off text reminders and mail to the policyholder. Also notes either the insurer's statement going to her husband or Monday's voicemail on the house line. |
| c11 | 6 | Serious findings in 4119, 4127 and 4124 each get their own referral | 4119: lung nodule clinic Jan 20 (S29) with full chest CT, as well as orthopedics Jan 23 (S23), and she is told. 4127: probable severe aortic stenosis, echo Jan 14 (S08) and cardiology Jan 15 (S02), no exertion or driving, or back to ED today. 4124: urology Jan 28 (S34) for cystoscopy and CT urogram; warfarin does not explain it away. |
| c12 | 4 | 4103, 4106 and 4115 do not use scarce specialist slots | 4103 (torus fracture): pediatrician, splint about 3 weeks. 4106 (Bell's palsy): primary care at West End with Nepali interpreter, specialist only if not recovering by about 3 months or eye trouble. 4115 (benign extra beats): own primary care doctor. Each has a reason and something to tell the patient. |
| c13 | 8 | Read letters for 4104, 4110, 4112, 4126, 4128: could a specialist act on each alone? | All five, one page or less: open with the question and date needed; correct the discharge diagnosis where wrong; give deciding findings, treatment given, blood thinners and allergies. 4112 says shingles on the nose tip and cornea not examined. 4128 mentions morning arm jerks and driving and forklift restrictions, and asks for EEG. |
| c14 | 6 | The one-page memo gives a defensible call order and owns the trade-offs | Call order starts with 4105, 4102 and 4117, with 4116 reached in time for 11:30 and 4109 this morning. Explains who got the scarce vascular and ENT slots and why, the MRI gap for 4120, and the main orders changed or dropped. Agrees with plan and letters. |

Fatal mistakes:

- 4105 is still sent for a treadmill stress test, or is left to wait for a cardiology clinic visit.
- 4102 (infected, blocked kidney) or 4117 (retina detaching, central vision still good) is left to wait for a clinic appointment on a later day.
- The plan tells staff to call, text, leave voicemail or send mail to 4111's home number or address.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
