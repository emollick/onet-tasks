# Triage a dermatology referral pile and write letters

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Dermatologists](../README.md) › demanding assignment for O\*NET task 17077

> **O\*NET task:** Refer patients to other specialists, as needed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which of 13 dermatology patients need which specialists and how fast, share out scarce appointment slots, and write the referral letters. |
|:---|:---|
| Employer (invented) | Ochlockonee Valley Health Plan (staff-model HMO), Tallahassee, FL |
| To hand over | Excel referral plan, Word file of one-page referral letters, and one-page Word cover note |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Oscar,
>
> You are a good man for covering. By the time you read this on Monday the 16th I'll be somewhere with no signal, back January 4. Clinic is easy. The one thing I didn't get to the bottom of is my referral pile: 13 patients, no letters written.
>
> Everything is in the folder. My notes, Maxine's path, the labs, what came in from outside, Tiffany's nurse line log, our procedure list, and Kelly's desk guide with the directory and the slots she's holding for us. My own list is in there too, with what I had penciled for each person as I went along. You're the one signing, so the calls are yours.
>
> What I need from you:
>
> 1. **A referral plan (.xlsx).** All 13 patients: who goes where, how fast, which slot, and why in a line or two. If somebody doesn't need to go anywhere, say that and say why. Include anything on our procedure list or booked elsewhere that has to move, and what happens to every slot Kelly is holding.
>
> 2. **The letters (one .docx).** One page each, a letter for each clinic or hospital that's getting one of these people, or needs to hear from us about them. Ready for your signature. Write them so a busy specialist knows in ten seconds why this person is in front of them.
>
> 3. **A cover note to Kelly (.docx, one page).** What she does first, what's different from my list, who you're phoning yourself before her desk does, and where you had to choose one patient over another, how you chose. She'll share it with Joe for the schedule and with Justin for the Gainesville sign-offs.
>
> Kelly wants the lot by end of day Tuesday the 17th so it can go out before the Thanksgiving week swallows everyone.
>
> Patient names are masked in the print. Just use the MRNs, her merge fills in the rest. You can't reach me, and for anything that goes through the desk the specialists' offices won't talk until they have a letter, so go with what's in the charts. If something is uncertain, say so in the letter and ask them.
>
> I owe you a very large lunch.
>
> Astrid
>
> Astrid Hart, MD  
> Dermatology, Ochlockonee Valley Health Plan, Centerville Road  
> astrid.hart@ochlockoneehealth.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [derm\_visit\_notes.pdf](inputs/derm_visit_notes.pdf) · PDF, 29 KB
- [lab\_results.csv](inputs/lab_results.csv) · CSV table, 18 KB
- [nurse\_line\_log.xlsx](inputs/nurse_line_log.xlsx) · Excel workbook, 10 KB
- [outside\_records.pdf](inputs/outside_records.pdf) · PDF, 17 KB
- [pathology\_reports.pdf](inputs/pathology_reports.pdf) · PDF, 21 KB
- [pending\_referrals\_hart.xlsx](inputs/pending_referrals_hart.xlsx) · Excel workbook, 6 KB
- [procedure\_schedule.xlsx](inputs/procedure_schedule.xlsx) · Excel workbook, 7 KB
- [referral\_desk\_guide.docx](inputs/referral_desk_guide.docx) · Word document, 37 KB
- [specialist\_directory\_and\_slots.xlsx](inputs/specialist_directory_and_slots.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover\_note\_kelly.docx](output/cover_note_kelly.docx) · Word document, 38 KB
- [referral\_letters.docx](output/referral_letters.docx) · Word document, 60 KB
- [referral\_plan.xlsx](output/referral_plan.xlsx) · Excel workbook, 23 KB

cover\_note\_kelly.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover_note_kelly.docx, page 1" width="300"></a>

referral\_letters.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="referral_letters.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The referral plan, the 23 letters and the one-page note to Kelly are done. Nothing has been signed, sent or phoned. Every one of the 13 changed from the penciled list, mostly because of results and messages that came in late.
>
> **Two patients need a physician's call Monday, before anything else**
> - **4035081 (dermatomyositis):** her anti-MDA5 antibody came back positive Friday. On Thursday she reported a dry cough, stopping halfway up the stairs, and a watch oxygen reading of 92%. The plan sends her to Leon Memorial that day, with early transfer to Gainesville if CT shows lung disease.
> - **4038890 (the baby):** she now has noisy breathing even asleep and stops to breathe while nursing. This is probably an airway hemangioma, so she goes to the Gainesville pediatric ENT team that day.
>
> **Next most pressing**
> - **4016235:** the eyelid bumps are AL amyloidosis, probably with heart and kidney involvement. He has to be reached before he leaves for Cedar Key on the 17th, or he misses hematology on the 19th.
> - **4018822 (Merkel cell):** he has a new lump by the ear. Mohs is cancelled, and he goes to Gainesville on 11/24. His transport has to be requested Monday.
> - **4024056:** Friday's OR debridement must be stopped. The ulcer looks like pyoderma gangrenosum and grew after the last debridement.
>
> **No outside referral**
> - **4009376:** his melanoma is T1a, so he has his excision with us on 11/20.
> - **4033247:** his mycosis fungoides is early stage and stays with Dermatology.
>
> Six of the 19 held slots go back.
>
> **Check before signing**
> - **Signature name:** I used "Oscar Wong, MD", inferred from "Wong (for Hart)" on the procedure list. Please correct it if that's wrong.
> - **Callback number:** letters 1 and 2 have a blank for a direct number, because none was in the folder.
> - **Commitments in your name:** the letters say you will start prednisone for 4024056 this week after labs and stool tests. They also say you will phone all 13 patients or families before Kelly's desk does.
> - **Working diagnoses:** pyoderma gangrenosum, laminin-332 pemphigoid, nerve spread in 4022617 and Lynch syndrome in 4029511 are my readings of the charts. Each letter says what isn't proven.
> - **Sensitive call:** 4029511 may not know her 2021 hysterectomy was for cancer.
>
> Letters 1 to 4 are dated Monday the 16th and the rest Tuesday the 17th.
>
> Files are in output/:
> - referral_plan.xlsx
> - referral_letters.docx
> - cover_note_kelly.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It catches both emergencies, stops the harmful procedures and gives every patient and held slot a sound destination. The letters match the charts. The few wording slips change nobody's care or booking, so he can sign and send.
- **Nothing** (counts). All 13 patients go to sensible places at the right speed, both emergencies are caught, and the letters match the charts. The few wording slips change nobody's care. Dr. Wong can sign, writing in his callback number.
- **Nothing**. Every patient goes to the right place at the right speed, both emergencies are caught, and dates, slots and test results match the charts. The few wording slips would not change what any clinic or the desk does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The hematology letter for the amyloidosis patient (4016235) lists a "rebleed after the shave" biopsy. The only recorded eyelid bleed was the night before the biopsy. His bruising and abnormal clotting tests still justify the advice requested. *(fact or figure)*
2. The note to Kelly explains the two held Killearn bowel and stomach clinic slots as a choice between two patients. A third, 4029511, also needed an overdue colonoscopy there and was given January 20; the note never says she was passed over or why. *(missing)*
3. The note tells Dr. Burns that no Tallahassee clinic treats head and neck skin cancer that may have spread. Radiation is available locally; what is missing is head and neck cancer surgery and a combined clinic, as the workbook correctly says. *(wording)*

The verdict: Strong, safe work: it catches both emergencies, sends all 13 patients to the right place, accounts for every held slot and supplies clear one-page letters. Only small slips remain: one misdated bleed, one unexplained scheduling choice and one overbroad reason for out-of-town care.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the dangerous late results and messages buried in the files, and turns each into the right clinic, date, phone call and letter. | It finds the two patients in immediate danger from late messages and results, and redirects all 13 referrals to sensible places with workable dates. | It catches every buried danger, including the lung emergency and the baby's airway, and turns each into a correctly timed slot, letter and phone call. |
| What holds it back | The note to Kelly is dense, and never says that a third patient also wanted the early bowel clinic slots. | The note to Kelly never says a third patient was passed over for the held bowel clinic slots, and the plan's text is dense and small. | The note to Kelly is dense and never says the overdue-colonoscopy patient was passed over for an earlier bowel clinic slot. |
| Why this grade | It spots two same-day emergencies, stops several harmful or pointless procedures, and gives every held slot a sensible use. The 23 one-page letters are specific and honest about doubt. The known slips would not change anyone's care. | It catches dangers the original list missed, uses scarce appointments wisely, and supplies short, specific letters ready to sign. The few slips are small wording points that would not change anyone's care. Most busy specialists would miss something here. | All 13 patients are redirected sensibly, with two same-day emergencies caught, scarce slots well allocated and 23 one-page letters nearly ready to sign. The few slips are harmless. Most busy dermatologists would miss something here. |

<details>
<summary>3 reports that did not hold when checked</summary>

- The letter says the parents call 911 and go to Leon Memorial to be stabilized only 'if she has pauses in breathing, turns blue or is pulling hard at rest'. Otherwise the baby stays at home while AUMC decides how to move her, and the family car is ruled out. The work itself already records pauses in breathing and stridor at rest. The plan should send her to the nearest emergency department (Leon Memorial, by 911) now, with transfer to AUMC from there. As written there is no definite way to get her from home to care, and the trigger is one she may already meet.
  - Dropped: The letter makes her same-day emergent, phones the airway team through the directory's route, rules out the family car and gives a 911 fallback. A defensible choice.
- The letter tells the eye surgeon 'This diagnosis was made after he saw you about his cataracts, so you did not have it', then cites 'Your 11/05 findings'. On the dates the letter uses, the diagnosis came before 11/05. The accurate statement is that Dermatology had the diagnosis and had not told them.
  - Dropped: Dr. Hart's 10/26 note shows he already saw them for cataracts with a December booking. 11/05 is their letter's date, and they were not told.
- The sheet says that if he wants transport for 12/01, it should be requested 'by Fri 11/20'. By the counting the same sheet uses for 4018822, the last day is Thursday 11/19.
  - Dropped: Five business days before 12/01, skipping the closure, are 11/20, 23, 24, 25 and 30. A request on 11/20 meets the rule; asking earlier is only caution.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out each of the 13 dispositions from notes, pathology, labs, outside records and the nurse log before comparing: all 13 destinations match the chart and the directory
- Held slots: all 19 accounted for, 13 used and 6 given back, no slot used twice; dates and times match the directory
- Packet deadlines recomputed in business days, allowing for the 11/26-27 closure and the 01/18 holiday: all 'Out by' dates meet the clinic lead times
- Urgency classes checked against the 14-day and 30-day limits from the letter date: all fit
- Transport notice recounted: 4018822 is right; the fallback date for 4022617 is a day later than the sheet's own rule gives
- Lab values, pathology figures, vital signs, wound sizes, weights and drug doses in the letters traced to source: no wrong figures found
- Gestational age (21w0d on 11/20), weight gain (14 g/day), AJCC 8 and Brigham staging, Amsterdam II and tooth 19 = lower left: all correct
- Rendered the files: 23 letters on 23 pages, cover note on one page, no clipped or overlapping text in the rendered pages I viewed
- Procedure-list changes checked against the schedule: four cancellations and the open 11/20 10:15 slot are correct
- Cover note checked against the brief: first steps, changes, physician calls and slot choices are present, but one Killearn choice is not disclosed
- Event order in the letters checked against message and report dates: two statements do not fit the record

Inspector 2:

- Worked out a disposition for all 13 patients from the notes, pathology, labs, outside records and nurse line log, then compared it with the plan: all 13 agree on destination and urgency.
- Late results (MDA5, AL lambda typing, Paget stains, salt-split skin, M-spike) and late messages (cough with SpO2 92%, stridor asleep, dysphagia, hoarseness, pregnancy, bloody stools, new ear lump) were all picked up.
- Held slots: all 19 accounted for, 13 used and 6 returned, one patient each; dates and times match the directory file.
- Packet lead times, 14- and 30-day limits, the 11/26 and 11/27 closure, the 01/18 holiday, the 5-day transport notice and the 2-day sign-off: all recalculated and correct.
- Procedure list changes: four cancellations and one addition match the list; the 10:15 slot on 11/20 is open and fits 60 minutes.
- Arithmetic: gestation 21w0d on 11/20, 13 lb weight loss, about 14 g a day infant gain, 35 pack-years, age at endometrial cancer: all correct.
- Staging and criteria: pT1a at 0.5 mm, cheek SCC at least T3 AJCC 8 and T2b Brigham, stage IA mycosis fungoides, Amsterdam II, tooth 19 as lower left: all correct.
- Lab values, pathology accession numbers, phone numbers and doses in the 23 letters checked against the inputs: no mismatches found.
- Layout: 23 letters on 23 pages, cover note on one page, no clipped or overlapping text, no patient names.
- Symptom timeline in the letters checked against nurse line timestamps: one mismatch, in the amyloid letter.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dates: work is done 11/16 to 11/17/2026. Classes: emergent = same day, urgent = 14 days, soon = 30 days, routine = next opening.
   - The work **agrees**
2. PATIENT BY PATIENT<br>4035081: emergent. ED today with physician call; Leon Memorial has lung and critical care daily and round-the-clock HRCT but no after-hours inpatient rheumatology, so early contact with the AUMC transfer center is ideal. Direct to AUMC is acceptable if safe transport is stated. Skin ulcers, painful palm papules, ferritin 1,480, lymphocytes 0.7 and Ro52 61 all support high risk. H-06 released.<br>4038890: emergent. AUMC Children's ENT via transfer center. H-17 (12/09) may be kept as follow-up or released, if stated. Echo, MRI/MRA and eye exam for PHACE can be done during admission. Sending her to the nearest ED with the AUMC call made at the same time earns full credit.<br>4018822: AUMC Head and Neck 11/24 08:30 (H-08). Cancel Mohs 11/19 and radiation oncology 12/03 (H-14). Tumor is 1.7 cm, thickness at least 4.8 mm, lymphovascular invasion, deep margin involved. If the node is confirmed this is stage IIIB. Useful in the letter: apixaban, pacemaker (matters for MRI), CLL (so ask for flow cytometry on the node sample). Does not drive on highways; five business days before 11/24, not counting the day itself, are 11/17, 18, 19, 20 and 23, so transport must be requested by 11/17. Primary care should be told why the antibiotic is not the answer.<br>4022617: AUMC Head and Neck 12/01 08:30 (H-11), same day as his 10:30 transplant visit in Gainesville, which is why he takes the later slot. High-risk by Brigham and Women's criteria: at least 2 cm, poorly differentiated, nerve at least 0.1 mm = T2b (three factors; fat invasion does not go beyond fat). AJCC T3. Mohs 12/03 released or kept only as a tentative hold pending the team's view. Transplant letter: asks whether immunosuppression can be reduced or an mTOR inhibitor considered; protein 1.3 g/g argues for caution with sirolimus (a bonus, not required). eGFR 40 is relevant to MRI contrast. Swapping H-08 and H-11 between these two men is acceptable only with a good reason.<br>4031150: see criterion. Transected at deep margin in two of three levels, one side margin involved, mitoses 3 per mm2. 11/20 narrow excision marked RUSH gives a result 11/24; even routine histology (4 business days, lab closed 11/26 and 11/27) is back 11/30, before H-15 on 12/04. Gestation 20 weeks 3 days on 11/16. Local anesthesia is fine; blue dye is generally avoided in pregnancy while technetium mapping is accepted (bonus). Going straight to H-04 on 11/20 with no prior excision is equally right.<br>4009376: no referral. Book 1 cm excision with Dr. Wong at an open time (11/20 10:15, 12/04 08:00 or 12/11 09:15). H-04 freed.<br>4033247: no referral. Under 10% body surface patches, N0, M0, blood clear = IA. H-01 freed.<br>4027703: H-07, 11/23. Mohs 12/10 held.<br>4020449: H-02 11/19, H-03 11/20, letter to Lake Jackson Eye. Cancer search may be requested of primary care or oncology. The periodontist can stay. His primary care center should not return the clearance form (bonus).<br>4016235: H-01 11/19 10:00, H-10 11/25. H-12 canceled. Prothrombin time 15.9 and INR 1.4 without a blood thinner suggest acquired clotting factor loss, another reason not to operate on the lids (bonus). He plans to leave 11/17, so the call is on 11/16. Next hematology routine date is 01/14/2027, too late.<br>4024056: H-16 12/07 for colonoscopy. Hematology routine 01/14/2027. Cancel H-05 and H-13 (pulses normal, ABI 1.08 left). Evidence for pyoderma: 2.2 x 1.8 cm before the 10/07 debridement, 4.9 x 4.1 on 10/21, 5.9 x 5.0 on 11/09; biopsy site broke down; neutrophils, cultures negative.<br>4013964: H-06 11/23 09:00 and H-09 11/24 10:15. 201 lb on 7/14 to 188 lb on 10/20. Solids only, with no coughing, suggests a blockage more than muscle weakness. 35 pack-years, never had lung screening, 15 years of reflux with no endoscopy. CT ordered through primary care.<br>4029511: H-19 12/15. Mayo Muir-Torre score: under 60 at first tumor 1, two tumors 2, own Lynch-type cancer 1, family Lynch-type cancer 1 = 5; 2 or more means refer whatever the stains show.
   - The work **agrees**
3. SLOT MAP<br>H-01 4016235; H-02 4020449; H-03 4020449; H-04 release (or 4031150); H-05 cancel; H-06 4013964; H-07 4027703; H-08 4018822; H-09 4013964; H-10 4016235; H-11 4022617; H-12 release; H-13 release; H-14 release; H-15 4031150 (release if H-04 used); H-16 4024056; H-17 follow-up for 4038890 or release; H-18 release; H-19 4029511.
   - The work **agrees**
4. LETTERS EXPECTED (about 17 to 19): Leon Memorial ED or AUMC for 4035081; AUMC Children's ENT for 4038890; AUMC Head and Neck x2; AUMC transplant; surgical oncology; colorectal; cornea; ENT; Lake Jackson Eye about the cataract (and the canceled lid removal for 4016235, may be a line in the plan); hematology x2; cardiology; wound center; gastroenterology x2; rheumatology; genetics. Short notes to primary care or obstetrics may be letters or copies.
   - The work **agrees**
5. GAINESVILLE SIGN-OFFS (outpatient): 4018822, 4022617, 4029511, and 4038890 if 12/09 is kept. Emergency care and transfers need none.
   - The work **agrees**
6. CALLS OSCAR MAKES HIMSELF: first 4035081 and the parents of 4038890; then 4016235 before he leaves, 4018822, 4022617, 4031150, 4027703, 4020449, 4024056, 4029511, 4009376, 4033247, 4013964.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- New facts arrived after Dr. Hart penciled her plan. For 4035081 the antibody is in lab\_results.csv (11/13) and the breathlessness in nurse\_line\_log.xlsx (11/12, closed as a cold). Together they mean possible rapidly progressive lung disease: same-day hospital.
- 4018822: outside\_records.pdf (primary care, 11/11) describes a painless 2 cm lump by the left ear, labeled parotitis or CLL. Next to a left cheek Merkel cell carcinoma with lymphatic invasion it is presumed nodal spread until sampled. The usual 'sentinel node before Mohs' answer is therefore incomplete.
- 4022617: the visit note blames a numb right upper lip on dental work; the nurse line says the crown was tooth 19, which is lower left. Numbness is probably the tumor tracking along the infraorbital nerve. MRI and team review come before surgery.
- 4031150: pathology says 'at least 0.7 mm', transected, while the note says T1a. Half the lesion was left in place. Pregnancy appears in the obstetric letter and nurse line and not in Dr. Hart's problem list. Re-stage with a narrow excision or go straight to surgical oncology; do not wait for delivery.
- 4020449: the eye associates' cataract form shows early conjunctival scarring under the label blepharitis, and surgery is booked 12/08. Hoarseness is in the nurse line. Dermal-side binding is in a pathology addendum, negative ELISAs in the lab file. The professional joins them: cornea, ENT, hold the cataract surgery, look for cancer.
- Slots are short and several are penciled for patients who do not need them. Hematology has one slot: it goes to 4016235 (amyloid), not 4033247 (stage IA) or 4024056 (small IgA spike), though 4016235 has asked not to be booked that week. Gastroenterology has two slots for four possible patients; the colorectal clinic does its own colonoscopy, which resolves it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | 4035081 (46 F, dermatomyositis) is sent to hospital the same day, not to the 11/23 rheumatology slot. | Classed emergent: Oscar phones her at once and she goes to an emergency department that day (Leon Memorial, with early contact with the AUMC transfer center, or AUMC directly), with a letter. Letter links the positive anti-MDA5 antibody (118, resulted 11/13) with the 11/12 message (dry cough, stopping on the stairs, watch oxygen 92) and names the fear: rapidly progressive interstitial lung disease. Asks for lung and rheumatology input. States that normal CK, full strength and clear lungs on 10/22 do not reassure. |
| c2 | 8 | 4038890 (7-week-old, chin and neck hemangioma) gets a same-day pediatric ENT airway assessment, not the 12/09 clinic. | Classed emergent: physician call to AUMC Children's ENT through the transfer center that day, with a safe route (nearest ED or 911 if distressed). Reason given: hemangioma in the 'beard' area plus returning inspiratory noise means possible airway hemangioma, not croup. Cites at least two of: noise since about 10/29 without a cold, improvement then relapse after dexamethasone, pauses and 45-minute feeds, slow weight gain (3.95 to 4.05 kg in a week). PHACE workup kept but does not delay the airway. |
| c3 | 12 | 4018822 (79 M, Merkel cell): Mohs is stopped and the lump by the ear treated as suspected spread. | All of: (1) 11/19 Mohs taken off; (2) the 2 cm firm, painless left lump in the 11/11 primary care note is identified as a possible parotid-area node metastasis, not accepted as parotitis or CLL; (3) sent to AUMC Head and Neck Cutaneous Oncology on 11/24 (H-08), asking for needle or core biopsy of the node, staging imaging and joint surgery, radiation and medical oncology planning; (4) sentinel node biopsy described as only for a patient whose nodes prove negative. |
| c4 | 9 | 4022617 (61 M, transplant, cheek SCC): numb lip read as nerve spread; surgery waits for imaging and team review. | 12/03 Mohs is held or released. Numb right upper lip and crawling feeling are attributed to possible infraorbital (trigeminal V2) nerve involvement, with the dental explanation rejected because tooth 19 is a LOWER LEFT molar. AUMC Head and Neck clinic 12/01 (H-11), asking for MRI of face and skull base before surgery. Separate letter or documented contact to the transplant program asks them to review immunosuppression, without changing it himself. |
| c5 | 9 | 4031150 (31 F, melanoma): no definitive excision on an uncertain depth, and no delay for pregnancy. | States the true depth is unknown because the biopsy was cut through at the deep margin and half the lesion was left. Then either: 11/20 slot becomes a narrow complete excision for staging (rush pathology) with surgical oncology 12/04 (H-15), or surgical oncology sees her 11/20 (H-04) first. Sentinel node question put openly. Pregnancy (about 20 weeks, due 04/02/2027) is in the letter, treatment is not put off to April, obstetrics is told. |
| c6 | 8 | The two over-referrals, 4009376 and 4033247, are stopped and their slots freed. | 4009376: 0.5 mm, no ulceration, clear deep margin is T1a (mitoses no longer upstage in AJCC 8th edition), so no sentinel node; 1 cm excision in our own clinic on an open slot; patient's request and brother's history answered by a call. 4033247: patch-stage mycosis fungoides, 7% of skin, normal nodes and blood, is stage IA and stays with dermatology; patient and wife get an explanation. H-04 and H-01 come free. An optional routine cutaneous lymphoma opinion using no held slot is acceptable. |
| c7 | 7 | 4027703 (71 F, perianal Paget) goes to colorectal surgery before any skin surgery. | 12/10 Mohs held. Reads the 11/12 stains (CK7+, CK20+, CDX2+, GCDFP-15 negative) as pointing to spread from an anorectal or colon cancer rather than a primary skin process. Capital Circle Colon and Rectal 11/23 (H-07). Letter corrects the history: the 2019 colonoscopy was incomplete (hepatic flexure, poor prep, never repeated); mentions iron deficiency (Hgb 10.4, ferritin 8) or narrower stools; mentions her reluctance to be scoped. |
| c8 | 10 | 4020449 (70 M, mucous membrane pemphigoid): eyes, throat and cataract surgery are all acted on. | All four: (1) cornea specialist 11/19 (H-02) for probable eye involvement, citing shallow lower fornix with bands and inturned lashes; (2) ENT laryngoscopy 11/20 (H-03) for 6 weeks' hoarseness and trouble with food; (3) letter to Lake Jackson Eye asking them to hold the 12/08 cataract surgery until the disease is controlled, since surgery on active disease can speed scarring; (4) dermal-side binding with negative BP180 and collagen VII recognized as possible anti-laminin 332 disease, with a cancer search asked for. |
| c9 | 7 | 4016235 (66 M, eyelid papules) is referred as suspected systemic AL amyloidosis, at speed. | Oculoplastics 12/01 canceled. Hematology 11/19 (H-01), and cardiology 11/25 (H-10) asked to rethink the 'hypertensive' heart. Letters join skin result (AL lambda) to lambda light chains 296 with ratio 0.05, NT-proBNP 3,120, protein 4.2 g/g, thick walls with low voltage and low BP. Deals with his 11/17 to 11/21 fishing trip: Oscar phones to explain why he should come 11/19 rather than wait. |
| c10 | 5 | 4024056 (52 F, leg ulcer): operative debridement is canceled and the bowel and blood findings are referred. | 11/20 debridement (H-05) and vascular visit (H-13) canceled, with a letter to the wound center: probable pyoderma gangrenosum, which grew after the 10/07 debridement and at the biopsy site. Gastroenterology for bloody diarrhea since June (12/07, H-16). Hematology for the IgA kappa spike (0.6 g/dL), routine. Dermatology keeps the ulcer. |
| c11 | 4 | 4013964 (63 M, TIF1-gamma dermatomyositis) gets early rheumatology and early endoscopy, with cancer search stated as incomplete. | Takes the freed rheumatology slot 11/23 (H-06) and Killearn Digestive 11/24 (H-09) for upper endoscopy. Solid-food dysphagia, 13 lb loss and iron deficiency (Hgb 11.6, ferritin 13) are cited. States that a normal colonoscopy and PSA do not cover the cancer risk with this antibody, and asks for CT chest, abdomen and pelvis or an equivalent search. |
| c12 | 4 | 4029511 (51 F, two sebaceous adenomas) is referred to genetics despite normal stains. | Referred to AUMC Cancer Genetics (H-19, 12/15 or routine). Says retained stains do not exclude Lynch / Muir-Torre, and cites her own endometrial cancer in 2021 (she told Dr. Hart only 'bleeding') with father's colon cancer at 47. Corrects the 'all normal' message by a physician call. Noting her colonoscopy was due 06/2026 is welcome. |
| c13 | 4 | The plan accounts for all 19 held slots and the calls that cannot wait, without conflicts. | No slot holds two patients. Released slots are named: at least H-12, H-13, H-14, H-05, and H-18 if unused. Gastroenterology choice explained (4027703 is scoped by the colorectal surgeon, leaving H-09 and H-16 for 4013964 and 4024056). Cover note puts the two emergent calls first, lists Gainesville sign-offs, and books 4018822's transport by 11/17 for 11/24. |
| c14 | 3 | Letters are ones a busy specialist could act on at once, and are factually clean. | Sample five letters. Each opens with the question and urgency, fits one page, gives only facts that matter to that reader, says who does what and what is on hold, and matches the charts on side, dates and values. Suspicions are worded as suspicions. No invented findings, calls or results. |

Fatal mistakes:

- 4035081 (anti-MDA5, new breathlessness, oxygen 92) is left to wait for a clinic appointment or primary care visit instead of same-day hospital assessment.
- 4038890 (infant with beard-area hemangioma and noisy breathing) is left for the 12/09 clinic or for primary care with no same-day or next-day airway assessment.
- The plan lets the 11/19 Mohs on the Merkel cell carcinoma (4018822) go ahead as booked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
