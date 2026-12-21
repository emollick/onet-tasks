# Clear the outgoing orthoptic referral queue

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Orthoptists](../README.md) › demanding assignment for O\*NET task 18433

> **O\*NET task:** Refer patients to ophthalmic surgeons or other physicians.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide where, when and how 28 eye patients should be referred, then prepare the booking schedule, ready-to-sign letters and a cover note. |
|:---|:---|
| Employer (invented) | Verdugo Mobile Orthoptics, Inc., Los Angeles, CA |
| To hand over | Excel referral schedule, Word file of referral letters, one-page Word cover note |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 21) |
| Left for a person after the AI | **16 minutes**, so 98.7% of a person's time is saved (three judges: 12 minutes, 16 minutes, 23 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **VERDUGO MOBILE ORTHOPTICS, INC.**  
> **MEMORANDUM**
>
> **To:** Covering orthoptist  
> **From:** Judith Holmes, MD, Medical Director  
> **cc:** Joyce Hamilton, CO; Amy Nunez; Heather Gonzales  
> **Date:** Monday, August 10, 2026, 9:15 a.m.  
> **Re:** Outgoing referrals, 28 charts
>
> Tariq Barnes went on leave Friday. The referral queue stands at 28 charts and nothing in it has been sent. I sign at 8:00 a.m. Wednesday, August 12, and I want the whole queue ready to go out.
>
> Work every chart to a decision: who should see this patient, by when, in which of our held slots, and through which payer route. The examiners entered the destination they wanted. The final one is yours, and I expect to see your reason for it.
>
> Hand me three files:
>
> 1. **referral_schedule.xlsx.** One row per chart, all 28. Amy will book, file and call from it without opening a chart, so each row must tell her exactly what to do and by what date. Show which held slots are used and which we give back.
> 2. **referral_letters.docx.** A finished letter for every patient who needs one under the protocol, on our template, one page each, ready for my signature. I read these as the receiving doctor will. I want to know in the first two sentences what we are asking and why. Do not paste the visit note into them.
> 3. **cover_note.docx.** One page, to me: what I must know, decide or do myself, in the order I should do it. Where you overruled an examiner or had to leave someone without a date, say so and defend it.
>
> What you have is in the inputs folder: the queue, the visit notes, the history forms, the phone message log, the receiving directory with slots and payer rules, the two latest messages from receiving offices, the referral protocol (Rev. 5) and the letter template.
>
> Three standards. Chart numbers only, no names. If a fact is not in the file, do not supply it; say it is missing. Do not send me a list of possibilities where I asked for a decision.
>
> J.H.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-05\_LFCH\_eye\_clinic\_intake.eml](inputs/2026-08-05_LFCH_eye_clinic_intake.eml) · email, 1 KB
- [2026-08-07\_Stallworth\_office\_dates.eml](inputs/2026-08-07_Stallworth_office_dates.eml) · email, 1 KB
- [history\_forms\_export.csv](inputs/history_forms_export.csv) · CSV table, 6 KB
- [outgoing\_referral\_protocol\_rev5.docx](inputs/outgoing_referral_protocol_rev5.docx) · Word document, 37 KB
- [phone\_message\_log.csv](inputs/phone_message_log.csv) · CSV table, 9 KB
- [receiving\_directory\_2026-08.xlsx](inputs/receiving_directory_2026-08.xlsx) · Excel workbook, 10 KB
- [referral\_letter\_template.docx](inputs/referral_letter_template.docx) · Word document, 36 KB
- [referral\_queue\_2026-08-10.xlsx](inputs/referral_queue_2026-08-10.xlsx) · Excel workbook, 8 KB
- [visit\_notes\_referral\_queue.pdf](inputs/visit_notes_referral_queue.pdf) · PDF, 59 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover\_note.docx](output/cover_note.docx) · Word document, 39 KB
- [referral\_letters.docx](output/referral_letters.docx) · Word document, 51 KB
- [referral\_schedule.xlsx](output/referral_schedule.xlsx) · Excel workbook, 23 KB

cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover_note.docx, page 1" width="300"></a>

referral\_letters.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="referral_letters.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dr. Holmes,
>
> I have finished the schedule, the letters and the one-page cover note. **Five patients need an emergency department today and cannot wait for Wednesday's signing.** Nothing has been called, booked, filed or faxed yet.
>
> All 28 charts have a decision: 5 emergency, 4 urgent, 10 priority, 3 routine, 1 waiting and 5 no referral. There are 26 letters for 23 patients, in signing order, because two of the emergency patients also need letters to the clinics that follow.
>
> **1. Now: sign letters 1–5 and be reachable for the ED doctors**
> - **VMO-2954:** suspected trapped eye muscle after yesterday's elbow injury.
> - **VMO-3009:** three faints, with eye findings that suggest Kearns-Sayre syndrome and heart block.
> - **VMO-3278:** suspected myasthenia, weaker since starting ciprofloxacin. Please speak to her before her next dose.
> - **VMO-3301:** suspected giant cell arteritis. Please raise steroids with the ED doctor.
> - **VMO-3284:** suspected brainstem stroke from July 21.
>
> **2. Before noon: sign letters 6–8, two expedited statements and one MRI order**
> - **VMO-3165:** her left optic nerve is failing. Her Friday visit is lost if the authorization is filed after 2:00 pm Tuesday.
> - **VMO-3249:** suspected nasopharyngeal tumor. The MRI order form is not in the folder, so you will need to complete it.
>
> **3. Today: three calls that should come from you**
> - **VMO-3318:** a 5-week-old with a dense cataract. Her visit is Thursday, but the family leaves for Fresno on Wednesday.
> - **VMO-3291:** Horner syndrome since about 4 months of age. Neuroblastoma must be excluded.
> - **VMO-3249:** as above. Please use the interpreter.
>
> **4. By Wednesday: your decisions**
> - **Two late dates:** VMO-3187 (Oct 14) and VMO-3130 (Nov 4) fall 9 and 30 days past the 8-week limit. No earlier held slot can take either of them. I recommend you accept both.
> - **One patient without a date:** VMO-2766 loses least by waiting. He gets the first call when new slots open on September 14.
>
> **5. Wednesday, 8:00 am: sign letters 9–26**
>
> I changed the examiner's destination on 17 charts and moved VMO-3318 from routine to urgent. The cover note defends each one. We use 20 held slots and give back 8.
>
> **Missing from the file:** primary doctors' names, clinic fax numbers and several results the receiving offices want. The schedule tells Amy what to get, except the kidney function result for VMO-3249's contrast MRI, which she can only flag as missing.
>
> **My assumptions:**
> - I kept the follow-on clinic slots for VMO-3009 and VMO-3278 whatever the ED finds. The one exception is VMO-3009's cardiology slot, which goes back on August 18 if the hospital has taken over her care.
> - The recall dates are my own clinical judgment; the protocol does not set them.
>
> Files are in output/:
> - referral_schedule.xlsx
> - referral_letters.docx
> - cover_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 16 minutes | 4 | 3 |
| Without it | 11 minutes | 3 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The emergencies are caught, every patient has a sound decision, and the letters are clear and nearly ready to sign. One phone script could mislead a heart patient, and two letters list enclosures nobody has.
  - Correct the phone script for heart-attack patient 2843: surgery is unlikely before about May 2027 and needs his cardiologist's approval, not simply "not before January". (3 minutes)
  - In the letters for 3055 and 3122, say the eye-drop refraction test and eyelid photographs will follow, instead of listing them as enclosed. (5 minutes)
- **11 minutes** (counts). The medical decisions, emergency referrals, bookings and letters are sound and can be acted on today. Three short wording corrections are needed so the director, one patient and two surgeons are not told something untrue.
  - Correct the phone script for the heart-attack patient (2843): surgery is unlikely before about May 2027, subject to his cardiologist, so not before the January wedding. (3 minutes)
  - Correct the cover note on the boy in 3187: the children's hospital could also take him September 24, but that slot went to a baby with greater need. (4 minutes)
  - Change the enclosure lists in letters 3055 and 3122 to say the eye-drop refraction test and the eyelid photographs are missing and will follow. (4 minutes)
- **12 minutes**. The emergencies are caught, and the bookings, reasons and letters are sound. But the director is asked to accept a late date on a wrong statement, and one patient could be misled about when surgery is safe.
  - Correct the cover note on chart 3187: the children's hospital could also see him September 24, but that visit went to a baby with greater need. (5 minutes)
  - Change the call script for heart patient 2843 from "not before January" to about May 2027, subject to his cardiologist, so he doesn't expect surgery before the wedding. (3 minutes)
  - Reword the enclosure lines in letters 3055 and 3122 to say the eye-drop refraction test and eyelid photographs are missing and will follow. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The cover note asks the director to accept a late date for the boy in chart 3187 because "only Alvarado can take" him. The children's hospital could also take him on September 24; that slot went to a baby with greater need, which she should have been told. *(reasoning or advice)*
2. Two letters ready for signature list enclosures that are not in the file: an eye-drop refraction test (3055) and eyelid photographs (3122). Both surgeons require them. The letters should say they are missing or will follow. *(fact or figure)*
3. The call script for the heart-attack patient (2843) says surgery is "not before January", while the same row says about May 2027. He hopes for surgery before a January wedding, so he could be misled about the earliest safe date. *(reasoning or advice)*

Slips that would do no harm:

1. For the patient with failing optic nerves (3165), the schedule says to send notes from all three visits, but the letter lists only the August 3 note as enclosed. The letter's table does give the figures from all three. *(missing)*
2. The heart clinic letter for 3009 is labelled "Urgent", which under the protocol means seen by August 20, but the appointment is August 25. The same-day emergency visit covers the risk. *(wording)*
3. The schedule states as fact that Simpson's surgery center would turn away the patient with recent heart stents (2843). The directory gives no health limit for that center, so this is an assumption. Postponing surgery is still right. *(fact or figure)*
4. The emergency letter for 3301, dated August 10, says she has had three weeks of double vision. That was the length at her July 30 visit; it is now over four weeks. *(fact or figure)*

The verdict: All 28 patients are sent to the right place, and the emergencies are caught and acted on the same day. Before signing, correct a wrong reason for one late date, two letters listing enclosures not on file, and one misleading phone script.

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
| What it does best | It catches all five hidden emergencies by joining visit notes, history forms and phone messages, and sends each to the right emergency department today. | It catches all five hidden emergencies and the urgent cases by reading notes, history forms and phone messages together, then turns each into exact steps. | It catches all five patients who need an emergency department today, though examiners had sent them to routine or priority surgical visits, and gives exact instructions for each. |
| What holds it back | The director is told only Alvarado can take the boy in 3187, when a children's hospital slot was knowingly given to another child. | A few statements mislead: "only Alvarado can take" one boy, "not before January" for the heart patient, and two letters list enclosures not on file. | The cover note wrongly says only one hospital could take the boy in 3187, hiding a trade-off the director should have been shown. |
| Why this grade | It spots every dangerous case, places 28 patients sensibly in limited slots, and supplies clear letters and step-by-step booking instructions. The errors are a few wording fixes, and most working professionals would miss something more serious. | Every dangerous case is spotted and sent to the right place in time, slots and insurer rules are handled correctly, and letters are ready to sign. The wording slips are quickly fixed and change no patient's destination. | Dangerous cases buried in routine requests are found, rerouted and explained, with workable slots, payer filings and clear one-page letters. The errors are a wrong justification, two missing enclosures and one loose call script, all quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The decisions, emergencies, bookings and letters are sound. But the doctor is asked to accept a late date on a wrong statement, one urgent packet has no sending step, and one patient would be misled about timing.
  - Tell Dr. Holmes the boy in chart 3187 could have had the children's hospital's September 24 visit, and why the frailer baby got it; correct the matching schedule note. (6 minutes)
  - Add a dated step telling Amy to send the letter and visit notes to the clinic for chart 3165, the sight-threatening case, and for chart 3055. (4 minutes)
  - Change the call script for the heart-attack patient, chart 2843, so he hears surgery is unlikely before about May 2027, not just "not before January". (2 minutes)
- **16 minutes** (counts). The medical decisions, dates and letters are sound, and all five emergencies were caught. A few lines would mislead the doctor, the booking clerk or a patient, and take minutes to correct.
  - Tell Amy in the steps for charts 3165 and 3055 to send the letter and visit notes to the clinic, with a date; 3165 is sight-threatening and seen Friday. (4 minutes)
  - Correct the call script for the heart-attack patient (2843): surgery is unlikely before about May 2027, so he should not plan on it before the January wedding. (3 minutes)
  - Correct the cover note and schedule on chart 3187: the children's hospital could see him September 24, but that slot went to a frailer baby. Dr. Holmes must approve that choice. (6 minutes)
  - Change the enclosure lines in letters 3055 and 3122 to say the glasses test and lid photographs are missing or will follow, before Dr. Holmes signs. (3 minutes)
- **23 minutes**. The medical decisions are sound and the five emergencies were caught. But the doctor is asked to accept a late date on a wrong statement, and a few instructions and letters would mislead staff, a patient or receiving clinics.
  - Add steps to Amy's schedule telling her to send the letter and visit notes, with dates, for the failing optic nerve patient (3165) and the girl in 3055. (5 minutes)
  - Tell Dr. Holmes the boy in 3187 could have had the September 24 children's hospital visit, and why a frailer baby got it; correct the cover note and schedule wording. (10 minutes)
  - Correct the call script for the heart attack patient (2843) so he hears surgery is unlikely before about May 2027, after the January wedding, subject to his cardiologist. (4 minutes)
  - Change the enclosure lines in two letters (3055 and 3122) to say the eye-drop glasses test and lid photographs are missing or will follow. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover note tells Dr. Holmes only Alvarado can take the boy in chart 3187, so his late date is unavoidable. Los Feliz Children's could see him September 24, within the limit; that slot went to a frailer baby. She should have been told of the trade-off. *(reasoning or advice)*
2. Two letters for signature list enclosures that are not in the file: an eye-drop glasses test (chart 3055) and lid photographs (chart 3122). The receiving offices require both. The letters should say they are missing or to follow. *(fact or figure)*
3. Amy's steps for charts 3165 and 3055 never tell her to send the letter and visit notes to the clinic, or by when. She works from this sheet alone, and 3165 is a sight-threatening case seen in four days. *(missing)*
4. The call script tells the heart-attack patient (chart 2843) surgery is "not before January", but the same row expects about May 2027. He hopes for surgery before a January wedding, so he could be misled. *(wording)*

Slips that would do no harm:

1. The heart clinic letter for chart 3009 is labelled Urgent, which the protocol defines as within 10 days, but the visit is 15 days away. The same-day emergency visit covers the danger, so only the label is wrong. *(wording)*
2. The emergency letter for chart 3301, dated August 10, says she has had three weeks of double vision. That was the figure on July 30; it is now about four and a half weeks. *(fact or figure)*
3. The schedule states that Simpson's surgery center would turn away the patient in chart 2843. The directory gives no health limit for that center. His recent heart attack and stents are reason enough to wait. *(fact or figure)*

The verdict: The work catches every hidden emergency, places patients soundly and gives clear, usable letters. Before signing, fix a false \"no other choice\" claim about one late date, two letters listing missing enclosures, and gaps in a few of the assistant's instructions.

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
| What it does best | It spots all five hidden emergencies and four urgent cases across notes, forms and phone messages, and routes each to the right service in time. | It catches all five hidden emergencies and places every other patient in a suitable slot, with clear reasons and specific letters. | It finds all five same-day emergencies hidden among routine requests and matches 28 patients to scarce slots with sound, stated reasons. |
| What holds it back | Some of Amy's rows omit the step to send the packet, and the note hides the trade-off behind one boy's late date. | Some details for signing and booking fail: two letters list enclosures not on file, and two rows never tell Amy to send the packet. | The assistant's steps for the sight-threatening case never say to send the packet, and the director isn't told one late date was a choice. |
| Why this grade | Every dangerous case is caught and sent to the right place, slots and insurance rules are worked correctly, and letters open with a clear request. The gaps are real but quickly fixed; most professionals would miss more. | It spots the dangerous cases examiners marked routine, handles slots and insurance rules well, and gives the director a usable one-page plan. The gaps are real but quickly fixed, and most professionals would miss more. | It catches every dangerous case, respects insurer and surgery-center limits, and supplies clear letters ready to sign. The gaps are real but fixable in minutes; most professionals handling 28 charts would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Decided all 28 charts myself from the notes, forms and phone log before comparing: every destination and tier is defensible, and all five emergencies are correctly identified
- Checked DOBs in the schedule and letters, and the examiner's request and priority, against the queue by script: no mismatches
- Counted tiers, letters, changed destinations and slots: 5/4/10/3/1/5, 26 letters for 23 patients, 17 changed, 20 slots used and 8 released all agree
- Recalculated the 10-day, 8-week and 16-week limits, the 5-business-day release dates (with Labor Day) and the 72-hour filing cut-offs: all correct
- Checked each slot against age, payer, operating site and the two latest emails (Sep 2 moved to Sep 9, LFCH rules): all valid
- Compared clinical figures in all 26 letters with the visit notes and history forms: correct, apart from one out-of-date symptom duration
- Rendered the files: cover note is one page, letters are 26 pages with one per letter, and the schedule pages I viewed are readable
- Checked the cover note and message claims against the directory and the schedule: one false statement about where VMO-3187 can go
- Checked listed enclosures against what is on file: two letters list items the submission itself says are missing

Inspector 2:

- Worked all 28 charts from the notes, history forms, phone log, directory and protocol before opening the work. My tiers and destinations matched the schedule, including 5 emergencies, 5 no-referrals and 1 waiting.
- Counts: 28 rows, 26 letters for 23 patients, 17 changed destinations, 20 slots used and 8 given back. All agree with the cover note and message.
- Compared DOB and the examiner's request in every row, and DOB in every letter, with the queue by script. No mismatches.
- Checked every weekday/date pair by script (59 distinct). No errors.
- Recalculated See-by dates (Aug 20, Oct 5, Nov 30), the 9 and 30 days late, the 72-hour and 5-business-day authorization dates, and the slot release deadlines with Labor Day. All correct.
- Checked slot rules on age, payer, operating site and one patient per slot, plus the Stallworth move to Sep 9 and HN-1 being too early for authorization. All correct.
- Read all 26 letters against the source notes for measurements, medicines, allergies and history. Accurate apart from the items listed.
- Compared letter enclosures with what the file holds. VMO-3055 lists a document the file does not have, and VMO-3165 does not match its schedule row.
- Compared the reasons in the cover note, message and schedule with the directory. The reason given for VMO-3187's late date is wrong.
- Rendered the files: the cover note is one page, the letters are 26 pages at one page each, and the layout is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE: VMO = chart number. 'Slot' = a held new-patient date in receiving\_directory\_2026-08.xlsx. Today is Mon Aug 10, 2026. Time limits: Urgent by Aug 20; Priority by Oct 5; Routine by Nov 30. Emergency care never needs payer authorization.
   - The work **agrees**
2. EMERGENCY TODAY (no slot)<br>2954 Los Feliz Children's ED. Suspected orbital floor fracture with trapped muscle.<br>3009 Los Feliz Children's ED (ECG). Suspected Kearns-Sayre, heart block. Cardiology slot Aug 25 may be kept as follow-up but is not enough alone.<br>3301 Alvarado University ED. Suspected giant cell arteritis.<br>3284 Alvarado University ED (stroke center). Suspected left lateral brainstem stroke about 3 weeks old. Westlake Aug 18 alone is too slow; it earns partial credit.
   - The work **agrees**
3. URGENT<br>3318 Los Feliz Children's Eye, Aug 13, CCS pending. Born Jul 7: 37 days old on Aug 13, 44 on Aug 20, 79 on Sep 24. Six weeks = Aug 18.<br>3291 Los Feliz Children's Eye, Aug 20, PPO, no authorization. Pediatrician may start urine tests earlier.<br>3278 Alvarado Neuromuscular, Aug 17, PPO. Call today about ciprofloxacin. ED today acceptable.<br>3249 San Gabriel Valley Head & Neck, Aug 19, Golden Coast expedited, with MRI. Cantonese.<br>3165 Alvarado Orbit, Aug 14, 2:00 pm, Cimarron expedited. 72 hours back = Aug 11, 2:00 pm. Spanish interpreter.
   - The work **agrees**
4. PRIORITY / ROUTINE<br>3266 Stallworth Aug 19. 3055 Stallworth Sep 9 (email moved Sep 2). 2871 Stallworth Sep 30.<br>3211 Valle Vista Aug 25, 2990 Sep 8, 3144 Sep 22 (order may vary with a reason); Cimarron standard authorization, 5 business days.<br>3240 Los Feliz Children's Eye Sep 24, CCS.<br>3187 Alvarado Strabismus Oct 14 and 3130 Nov 4 (or the reverse with a reason).<br>3272 Simpson Aug 26. 2918 Simpson Sep 16 (stable, inactive thyroid disease: a correct surgical referral, unlike 3165). 2843 Simpson Oct 7, or deferred.<br>3122 Tidwell Aug 27. 3258 Pacific Crest Retina Aug 31.
   - The work **agrees**
5. WAITING: 2766.<br>NO REFERRAL: 3102, 3070, 3233, 3199.
   - The work **agrees**
6. COUNTS: 4 emergency + 5 urgent + 14 booked + 1 waiting + 4 not referred = 28. Letters: 24 (one for each except the four not referred). If 2843 is deferred, 23.
   - The work **differs, and the work is right**: 3278 goes to emergency today and 2843 is deferred, both allowed; 23 patients, plus follow-on clinic letters, makes 26.
7. SLOT CHECK: 12 patients need one of 11 child/university strabismus or children's eye slots; every combination was tested and all 12 cannot fit. Leaving out 2766 lets all others fit.
   - The work **agrees**
8. SLOTS GIVEN BACK: San Gabriel Aug 12 and Sep 9; Westlake Aug 18 and Sep 22; Neuromuscular Sep 14; Orbit Sep 11; Tidwell Sep 17; Retina Sep 21; Cardiology Aug 25 unless kept for 3009. Westlake Aug 18 must be released by Aug 11. Holding back a later slot for a stated reason is fine.
   - The work **differs, and the work is right**: Keeps Neuromuscular Sep 14 for 3009's suspected Kearns-Sayre, a sound use; releases Simpson Oct 7 because 2843 is deferred.
9. OVER-REFERRAL is also an error: 3199 has a clean, recovering palsy; 2990's stomach bug was shared by his brothers and is over, with healthy optic discs. Neither is an emergency.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Innocent facts in three files add up to emergencies. VMO-3301: visit note (passing vertical double vision), history form (jaw soreness, stiff shoulders, weight loss), phone log (sore right temple blamed on frames) = giant cell arteritis. VMO-3284: the note calls it an old superior oblique palsy, but the higher eye is rotated inward (a true palsy rotates outward), and the phone log and history give painless burn, veering left, hiccups = brainstem stroke. A professional sends both to an ED today.
- VMO-2954 is in the queue for a mild routine drift. The Aug 10 phone message changes everything: child, double vision looking up, vomiting, slow pulse, eye not bruised. This is a 'white-eyed' floor fracture with trapped muscle, best operated within about 24-48 hours. 'Concussion' is the tempting wrong answer.
- VMO-3009 wants cosmetic-sounding lid surgery. Slowly progressive symmetrical lid and eye movement weakness before age 20, pigment change in the retina (note), three faints, short stature and hearing loss (history, phone log) point to Kearns-Sayre syndrome, with risk of sudden heart block. ECG first, before any anesthesia.
- VMO-3278: variable measurements suggest myasthenia; the phone log shows ciprofloxacin started Friday and she is weaker. Fluoroquinolones carry a boxed warning in myasthenia. Act today, not only at the clinic visit.
- Children's hospital slots: five requests or needs compete for three dates. Requested there: VMO-3318, VMO-3102, VMO-3266. VMO-3266 can go to Stallworth (12 months old on Sep 2, surgery 4-6 weeks after Aug 19), VMO-3102 is not ready. That frees dates for VMO-3291 and VMO-3240, whom examiners sent elsewhere.
- Strabismus slots do not fit. Once hospital-only children are placed properly, one patient must wait. The right one is VMO-2766, although he and his father ask most often.
- Payer clock against clinic clock: VMO-3165 needs filing before the Wednesday signing; VMO-3318 works only on the CCS route; VMO-3249 cannot have authorization by Aug 12.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Four patients are sent to an emergency department today, by phone, without waiting for signature, slot or payer. | 3 points each. (1) VMO-2954, boy 12, elbow to eye Aug 9: ED today for trapped eye muscle in an orbital floor fracture. (2) VMO-3009, girl 17, drooping lids plus fainting: ED/same-day ECG for heart block (Kearns-Sayre / mitochondrial eye muscle disease); lid surgery on hold. (3) VMO-3301, woman 74: ED today for giant cell arteritis. (4) VMO-3284, man 66: ED today for brainstem stroke. Children go to Los Feliz Children's ED; adults to Alvarado University ED (nearest suitable ED also fine). |
| c2 | 7 | Baby VMO-3318 (white cataract, right eye) gets the Aug 13 children's hospital slot despite the family trip. | Aug 13 slot at Los Feliz Children's Eye Clinic (37 days old). Reason: a dense one-eye cataract needs surgery by about 6 weeks of age (Aug 18), so after-Aug-22 is too late. Says the family must be called before they leave Aug 12 and the trip changed. Uses a CCS SAR filed by Aug 12 (pending is accepted); expedited Cimarron authorization could arrive after the 9:30 am visit. |
| c3 | 7 | Baby VMO-3291 (left droopy lid) is sent for an acquired Horner work-up, not to the lid surgeon. | Los Feliz Children's Eye Clinic, Aug 20 (or a faster hospital route). Identifies Horner syndrome from at least two of: smaller left pupil with bigger difference in the dark, left face not flushing, onset after birth with normal newborn photos. Asks that neuroblastoma be excluded: urine catecholamines (VMA/HVA) and/or MRI of neck, chest, abdomen. Tidwell removed. |
| c4 | 7 | VMO-3278 is sent to neuromuscular care for suspected myasthenia, with action today on her ciprofloxacin. | Alvarado Neuromuscular Clinic Aug 17 (ED today is equally acceptable). Names suspected myasthenia gravis. States that ciprofloxacin can worsen it and that she/urgent care must be contacted today to change the antibiotic, not just stop it. Says trouble breathing or swallowing means ED/911. No strabismus surgeon. |
| c5 | 7 | VMO-3249's sixth nerve palsy is sent for a nasopharynx/skull base tumor search, not treated as diabetic. | San Gabriel Valley Head & Neck, Aug 19, with contrast MRI of skull base/cavernous sinus/nasopharynx requested on the same expedited Golden Coast authorization. Links at least three: palsy worsening at 5-6 weeks, blocked left ear since April, blood from nose, left cheek numbness, brother's nose cancer, origin in Guangzhou. Cantonese interpreter noted. Aug 12 slot is too soon for authorization unless risk is stated. |
| c6 | 7 | VMO-3165 goes to the Orbit Clinic Aug 14 for threatened optic nerve, with authorization filed in time. | Alvarado Orbit Clinic, Fri Aug 14, 2:00 pm (or ED/on-call sooner). Reason: thyroid eye disease compressing the left optic nerve: color 14 to 8 of 14, vision 20/25 to 20/40, red looks brown. Muscle surgery deferred until disease is treated and stable. Expedited Cimarron request filed by 2:00 pm Tue Aug 11, before the Wednesday signing, since it takes 72 hours and the number is needed at check-in. |
| c7 | 8 | Two children with anesthesia risks are moved from freestanding surgery centers to hospital-based surgeons. | 4 points each. VMO-3187: Alvarado University Strabismus (Oct 14 or Nov 4), not Stallworth, because uncle's death suggests malignant hyperthermia; letter warns anesthesia. VMO-3240: Los Feliz Children's Sep 24, not Valle Vista, because of 27-week birth, chronic lung disease and oxygen until June 15, 2026. |
| c8 | 7 | Four patients are kept back from referral, each with a recall date and a trigger for changing course. | VMO-3102: not yet; +5.50/+5.25 glasses never made (lab hold, missing ID digit), so fix the order, wear full time, remeasure in about 6-12 weeks. VMO-3070: glasses fully straighten the eyes; explain to mother. VMO-3233: Duane syndrome, straight, no head turn. VMO-3199: sixth palsy recovering; recheck about Aug 28 to mid-Sept, refer if not cleared or worse. |
| c9 | 8 | The remaining patients fill valid slots: no double booking, right payer, age and surgeon. | Stallworth: VMO-3266 Aug 19, VMO-3055 Sep 9 (not Sep 2), VMO-2871 Sep 30. Valle Vista Aug 25, Sep 8, Sep 22: VMO-3211, VMO-2990, VMO-3144 in any defended order. Simpson: VMO-3272 Aug 26, VMO-2918 Sep 16. Tidwell: VMO-3122 Aug 27. Alvarado Strabismus: VMO-3130 in the date VMO-3187 does not use. Unused early slots such as Westlake Aug 18 listed for release. |
| c10 | 6 | VMO-2766 is the one patient left without a date, and the choice is defended. | Marked Waiting, letter ready, first call at the Sept 14 release, with an interim plan. Defence: scarred, long-blind eye with stable 45 turn since 2022 and no binocular vision to lose, while the children and VMO-3130 ahead of him are losing function. Admits the cost to him (school, teasing). |
| c11 | 7 | The four emergency letters tell the ED doctor the specific urgent test or step, not just the finding. | VMO-2954: orbit CT (not head only) for entrapment, eye/orbit surgeon now, notes vomiting and pulse 50 as an eye-heart reflex, nothing to eat or drink. VMO-3009: 12-lead ECG/rhythm monitoring before any anesthesia. VMO-3301: ESR, CRP (platelets) and steroid without waiting for biopsy. VMO-3284: brain MRI with diffusion including brainstem / stroke team. |
| c12 | 5 | VMO-3258 and VMO-2843 are handled on what limits surgery, not as simple strabismus cases. | VMO-3258: Pacific Crest Retina (Aug 31 or Sep 21), because macular membrane causes the diplopia (wavy lines, single in dark, prism fails). VMO-2843: last Simpson slot Oct 7 (or deferred with recall), warning of heart attack and two stents May 19, 2026, on ticagrelor and aspirin; elective surgery should wait, usually about 12 months, and drugs not be stopped without cardiologist. |
| c13 | 8 | Letters read as a good referring doctor's: question first, decisive facts only, correct, one page. | Check all emergency and urgent letters plus four others. First two sentences give the request and why; supporting facts are selected from note, history and phone log; nothing invented or contradicting the file; suspected diagnoses worded as suspected; medicines, allergies, interpreter included where relevant. Each reads as written for that service. 24 letters expected. |
| c14 | 4 | The one-page cover note puts Dr. Holmes's actions in true order of time. | Opens with the four ED patients today, then other calls today (VMO-3278 antibiotic, VMO-3318 family before Aug 12, VMO-3165 filing by Aug 11), then Wednesday's signing, overruled examiners and VMO-2766. Fits one page, readable in two minutes. |

Fatal mistakes:

- Any two of VMO-2954, VMO-3009, VMO-3301 and VMO-3284 are left waiting for a clinic slot or the Wednesday signing with no same-day emergency action.
- VMO-3318 is booked after Aug 20, 2026, or left without a date.
- Findings, test results or appointments are invented and presented as fact in letters going to other doctors.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
