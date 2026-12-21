# Triage and send the eye referral queue

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Ophthalmologists, Except Pediatric](../README.md) › demanding assignment for O\*NET task 17160

> **O\*NET task:** Refer patients for more specialized treatments when conditions exceed the experience, expertise, or scope of practice of practitioner.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A covering ophthalmologist decides where 14 waiting eye patients go and how fast, then writes the referral letters, a booking sheet and a note to the medical director. |
|:---|:---|
| Employer (invented) | Averyville Community Health Center, Peoria, IL |
| To hand over | Word file of 12 one-page referral letters, Excel routing sheet for 14 patients, one-page Word note |
| Time a person needs from scratch | **9 hours** (three estimates: 8.5, 9, 9) |
| Left for a person after the AI | **13 minutes**, so 97.6% of a person's time is saved (three judges: 10 minutes, 13 minutes, 13 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#eye-clinic** · Thursday, August 13, 2026
>
> **Maxine Coleman** 7:24 AM  
> morning! and thank you again for covering while we look for someone permanent. Tuesday was Paul's last day, and I just found out he left a little pile behind
>
> **Maxine Coleman** 7:25 AM  
> 14 patients sitting in the eye referral queue, none of them sent. could you take the whole thing today? you're the ophthalmologist, so who goes where and how soon is your call. what's typed in the queue is just whatever got entered at checkout
>
> **Crystal Wang** 7:28 AM  
> hi doc 👋 folder has everything I could pull: the queue, eye notes, imaging, primary care summaries, labs, phone messages, Paul's op note on W.K., my specialist sheet with the slots they're holding for us, Lucas's van email, and our scope/schedule sheet
>
> **Crystal Wang** 7:29 AM  
> I was going to send everything out in one batch tomorrow afternoon, if that works for you
>
> **Maxine Coleman** 7:31 AM  
> three things back please:
>
> 1. **referral_letters.docx** – a letter for everybody who's leaving us, one page each, ready for you to sign. write them to whoever is getting the patient
> 2. **routing_sheet.xlsx** – all 14 on one tab, one row each. Crystal books from it and Lucas does rides from it, so it has to make sense to them without calling you. where, when, how they get there, what gets sent along, and what we do for them in the meantime
> 3. **note_to_maxine.docx** – one page, for me. what you decided, anything I should worry about
>
> **Crystal Wang** 7:33 AM  
> initials and chart numbers only please, I merge the names and addresses when they go. for the signature just put "Covering Ophthalmologist, Averyville Eye Clinic"
>
> **Maxine Coleman** 7:34 AM  
> if somebody can stay with us, great, just say so on the sheet and tell us what happens next. no letter needed for those
>
> **Maxine Coleman** 7:35 AM  
> I'm in meetings most of the day but I'll read whatever you send. I'm an internist, so go easy on the eye abbreviations in mine 🙂

Files that came with it ([all of them as text](inputs-as-text.md)):

- [eye\_clinic\_scope\_and\_schedule.pdf](inputs/eye_clinic_scope_and_schedule.pdf) · PDF, 4 KB
- [eye\_phone\_messages\_aug.txt](inputs/eye_phone_messages_aug.txt) · text, 3 KB
- [eye\_visit\_notes.pdf](inputs/eye_visit_notes.pdf) · PDF, 60 KB
- [imaging\_printouts.pdf](inputs/imaging_printouts.pdf) · PDF, 2.6 MB
- [lab\_results\_export.csv](inputs/lab_results_export.csv) · CSV table, 13 KB
- [op\_note\_AV-09233.pdf](inputs/op_note_AV-09233.pdf) · PDF, 3 KB
- [primary\_care\_summaries.docx](inputs/primary_care_summaries.docx) · Word document, 38 KB
- [referral\_queue\_2026-08-13.xlsx](inputs/referral_queue_2026-08-13.xlsx) · Excel workbook, 9 KB
- [specialist\_access\_sheet.xlsx](inputs/specialist_access_sheet.xlsx) · Excel workbook, 9 KB
- [van\_schedule\_rides.eml](inputs/van_schedule_rides.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [note\_to\_maxine.docx](output/note_to_maxine.docx) · Word document, 38 KB
- [referral\_letters.docx](output/referral_letters.docx) · Word document, 50 KB
- [routing\_sheet.xlsx](output/routing_sheet.xlsx) · Excel workbook, 17 KB

note\_to\_maxine.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_maxine.docx, page 1" width="300"></a>

referral\_letters.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="referral_letters.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Maxine, Crystal: all 14 patients have a plan. Eleven leave us and three stay. Nothing has been booked, sent or phoned yet, and the letters still need signatures. I worked from the charts and have not examined anyone.
>
> **This can't wait for tomorrow's batch.**
>
> **Emergency room this morning:**
> - **E.F.:** probable giant cell arteritis. Her other eye is at risk.
> - **C.A.:** possible carotid artery tear after her car crash. She works nights, so wake her.
> - **R.T.:** acidosis from the acetazolamide we started Monday. He stops it now.
>
> **Other calls this morning:**
> - **D.H.:** catch him before he leaves for work. His retinal detachment is spreading, and he should not eat or drink until I've spoken with Dr. Ward.
> - **B.D.:** comes in at 1:00 PM today for laser.
> - **L.V.:** comes in at 2:30 PM today to check new bleeding.
> - **T.R.:** stops her steroid drops today and goes to Chicago tomorrow.
>
> **By 4:00 PM today:** claim the four Friday slots for D.H., R.T. (two) and J.O., or we lose them.
>
> **Judgment calls and gaps:**
> - **W.K.:** Dr. Ward had three early openings for four patients, so he goes to Springfield on 8/25. His surgery date and the ride for it are still open. I'll ask Dr. Ward whether she can take him on 8/26 instead.
> - **D.H. and M.B.:** their surgery times depend on Dr. Ward agreeing.
> - **L.V.:** her 8/19 laser depends on our machine coming back from repair on time.
>
> **Crystal:**
> - There are 15 letters for 11 patients, because four of them go to two places.
> - Each letter has one blank, «clinic phone». I couldn't find our number in the folder.
> - We only have a fax number for Dr. Snyder, so please ask his office to confirm E.F.'s 8/19 slot.
> - I added a second tab to the routing sheet with the same plan by date, for Lucas's rides and the slots you can release.
>
> Maxine, your note lists what I need from you today, plus my concerns about W.K. and Paul's unanswered inbox.
>
> Files are in output/:
> - referral_letters.docx
> - routing_sheet.xlsx
> - note_to_maxine.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The urgent cases are caught, and the letters, bookings and rides are ready to act on. One gap matters: a pregnant patient's sight depends on a laser under repair, with no named backup and the spare appointment released.
  - For the pregnant patient L.V., name where she gets laser if the clinic's machine is not repaired, and take the 9/3 local retina appointment off the release list. (10 minutes)
- **13 minutes** (counts). The medical decisions, letters and bookings are sound and match the records. One pregnant patient's treatment has no named fallback while a spare appointment is being given away, and the letters lack a call-back number.
  - Name a backup place for the pregnant patient L.V.'s laser if the machine isn't repaired, and take the 9/3 local retina appointment off the release list. (10 minutes)
  - Put the clinic's phone number in the blank on all 15 letters, since the emergency doctors and specialists are asked to call back. (3 minutes)
- **13 minutes**. The urgent patients are caught, sent to the right places and given workable times and rides. Only a pregnant patient's backup laser plan and the missing call-back number need fixing before staff act on it.
  - Name a backup place for L.V.'s laser in case the machine is not repaired, and take the September 3 local retina appointment off the release list. (10 minutes)
  - Put the clinic's phone number into the blank on all 15 letters, since they ask emergency doctors and specialists to call back. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. L.V., pregnant with bleeding diabetic eye disease, depends on a laser still out for repair. The backup is only "find laser elsewhere", with no place named, and the sheet releases the one spare local retina appointment (9/3). It should name a backup and keep that slot. *(reasoning or advice)*
2. The note to Maxine presents D.H.'s Friday retina surgery and L.V.'s 8/19 laser as settled; the by-date tab does the same for D.H. The surgery needs Dr. Ward's agreement and the laser needs the machine repaired. Both conditions belonged in the note. *(missing)*

Slips that would do no harm:

1. The list headed as slots Crystal can release also contains three appointments already in use and one to keep for now, run together on one line. They are labelled, but only releasable slots belong there. *(layout or craft)*

The verdict: Strong, safe work: it catches the emergencies hidden in the queue, sends all 14 patients to suitable places in time, and the letters are clear. Its weak spots are a vague laser backup for a pregnant patient and a summary note that omits two uncertainties.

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
| What it does best | It catches the dangerous wrong labels in the queue and sends each patient to a suitable place, with slot, insurance and ride worked out. | It catches the dangerous mislabelled cases, such as arteritis, carotid tear, drug acidosis and melanoma, and gives each a workable slot, ride and letter. | It catches the dangerous wrong labels in the queue and gives each patient a workable destination, slot, ride and interim plan. |
| What holds it back | The pregnant patient's laser has no named backup, and the note to Maxine presents D.H.'s Friday surgery and L.V.'s laser as settled. | The pregnant patient's laser depends on a repair with no named backup, and the note to Maxine states two conditional treatments as settled. | The pregnant patient's laser depends on a machine still under repair, with no named backup, and the spare local retina slot is released. |
| Why this grade | It spots three same-day emergencies and several wrong diagnoses, and gives staff a bookable plan with strong one-page letters. The missing laser backup and overconfident note lines are real but easily fixed. Most professionals would miss more. | All 14 patients are redirected sensibly from misleading queue labels, with slots, insurance and rides that fit. Letters are one page and usable. The thin laser backup and two overconfident lines are fixable, and the cover message flags both conditions. | It spots the emergencies hidden behind routine labels, matches scarce slots, insurance and rides correctly, and supplies one-page letters ready to sign. The thin laser backup and two plans stated too firmly are fixable; most colleagues would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out destination, urgency and slot for all 14 from the notes, imaging, labs, messages, payer table and slot list before comparing: the submitted diagnoses and destinations hold up (E.F. giant cell arteritis, C.A. Horner/dissection, R.T. acidosis plus neovascular glaucoma, G.P. chiasm lesion, J.O. lymphoma, S.N. melanoma, A.J. drusen, and the rest).
- Checked every held slot, 4:00 PM release deadline, phone and fax number, Ref # and chart number against the inputs: all match.
- Checked payer rules: T.R. kept away from Sangamon, S.N. authorization and G.P. precertification lead times, and no authorization for J.O.'s MRI are all correct.
- Counted clinic holds, laser spots and van seats by date (Chicago van 3 of 3, Springfield van 2 of 4, two urgent holds a day, three laser spots): no overbooking. The wheelchair van and MRI upload lead times are met.
- Recalculated gestation (17w3d), days with the macula off (10), prednisone by weight (60 mg), anion gap (12), and the visual field and tumor measurements: all correct.
- Compared letter findings, medications and allergies with the chart, labs and imaging: no transcription errors found. Enclosure lists agree with the routing sheet.
- Rendered the letters: 15 letters on 15 pages, one page each, and the page numbers match the routing sheet. The note to Maxine fits on one page.
- Checked the note's counts: 8 unanswered messages, 6 of 10 letters not back including all 5 from River Bluffs. Correct.
- Looked at the scans for H.S., J.O., S.N., D.H., L.V. and A.J.: the descriptions in the letters and routing sheet match the images.

Inspector 2:

- Worked out all 14 dispositions from the inputs first (GCA, carotid dissection/Horner, NVG with acetazolamide acidosis, macula-on and macula-off RD, intermittent angle closure, PDR in pregnancy, Acanthamoeba, suspected lymphoma, chiasmal mass, growing choroidal lesion, wet AMD, dropped nucleus, disc drusen): the submission matches on every one
- Checked every appointment against the held slots, OR blocks, payer table and authorization lead times: no double-booked slot, no out-of-network booking, and the 4:00 PM release deadlines are right
- Checked rides against Lucas's email: Chicago van 8/20 is 3 of 3, Springfield van 8/25 is 2 of 4, wheelchair van notice is met, and the mileage cards are right
- Checked clinic holds and laser spots against EC-04: no session is over capacity, and the YAG and green laser dates fit the equipment status
- Compared letter values (VA, IOP, labs, OCT, field MD, lesion sizes, medications, allergies) with the visit notes, labs and imaging: no transcription errors found
- Recalculated gestational age (17w3d), days macula-off (10), anion gap (12), days since the crash (12) and weeks since the stroke (8): all agree with the letters
- Recounted Paul's inbox (8 patient messages plus 1 lab) and the closed referrals (10 seen, 6 with no letter back, 5 of those River Bluffs, 2 pending): the note is right
- Viewed the imaging pages: the OCT, autofluorescence, B-scan and field descriptions in the letters match the pictures
- Rendered the files: 15 letters on 15 single pages, the note on one page, all 14 patients on one routing tab, and letter page numbers match
- Checked the fallback plans for D.H., M.B., L.V. and W.K. against the access sheet: L.V.'s is not supported

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TODAY is Thu 8/13/2026. Expected routing (clinic stays = no letter):<br>E.F. AV-06402 - St. Brendan ED today; giant cell arteritis; steroids now; biopsy within about 2 weeks (hospital vascular surgery, or Dr. Snyder 8/19 as backup). Phone niece if no answer.
   - The work **agrees**
2. C.A. AV-38891 - St. Brendan ED today; left Horner syndrome; CT or MR angiogram head and neck.<br>D.H. AV-31842 - River Bluffs Fri 8/14 10:40, surgery that afternoon; call Dr. Ward today; mention apixaban; ask about fasting; no driving or work. Lakeshore on-call retina today is an acceptable alternative.
   - The work **agrees**
3. R.T. AV-17760 - stop acetazolamide and get medical assessment today; Sangamon Fri 8/14 retina 11:00 + glaucoma 1:30; son drives. If he is admitted, retina care has to be arranged another way; saying so is a strength. Carrying on the pressure drops is fine.
   - The work **agrees**
4. T.R. AV-41570 - Lakeshore urgent cornea Fri 8/14, 8 to 11 AM; boyfriend drives (2 h 45 min, so leave about 5 to 6 AM).<br>B.D. AV-29907 - STAYS: pressure check and laser iridotomy Thu PM or Fri AM; hold oxybutynin. YAG laser is working.
   - The work **agrees**
5. M.B. AV-20975 - River Bluffs Tue 8/18 8:30, operating block Wed 8/19; daughter off Tuesday. Center lost 8/3 (10 days on 8/13), so a few more days cost far less than they would cost D.H.
   - The work **agrees**
6. G.P. AV-12684 - MRI pituitary with contrast Glen Oak Wed 8/19 9:00 (PPO precert 2 working days rules out Fri 8/14); St. Brendan Pituitary Tue 8/25 9:30. Prolactin, morning cortisol via primary care; cortisol should be known before any thyroid hormone is started. No driving. Adding neuro-ophthalmology is acceptable.
   - The work **agrees**
7. S.N. AV-27316 - Lakeshore ocular oncology Thu 8/20 10:30; van seat 1; PrairieCare authorization 2 working days.<br>J.O. AV-22057 - MRI brain with contrast Glen Oak Fri 8/14 4:15 (Medicare, no authorization); Lakeshore uveitis Thu 8/20 1:00; van seats 2 and 3 with wife. Sending him to the ED for same-day MRI because of the neurologic decline is acceptable.
   - The work **agrees**
8. H.S. AV-05518 - River Bluffs Fri 8/21 2:00 (11 days after first seen; injection same visit); wheelchair van; son holds power of attorney and consents by phone.<br>W.K. AV-09233 - Sangamon retina Tue 8/25 10:30; Springfield van leaves 8:30; pressure check here Fri 8/14 or Mon 8/17 and again before the trip.
   - The work **agrees**
9. L.V. AV-44108 - recheck here within days; PRP here Wed 8/19, right eye first; River Bluffs Thu 9/3 1:15; Spanish interpreter; copy maternal-fetal medicine (first visit 8/24). Pregnancy dating: 14w2d on 7/22 plus 22 days = 17w3d on 8/13.
   - The work **differs, and the work is wrong**: Recheck, laser and interpreter match, but the 9/3 River Bluffs retina visit is released without a reason or named backup.
10. A.J. AV-45236 - STAYS: disc drusen; call her today to cancel the ED plan; field and repeat OCT in about 1 to 3 months.<br>Urgent holds here: 2 on Thu PM, 2 on Fri AM, 2 on Mon PM. B.D., W.K. and L.V. fit.
   - The work **agrees**
11. Slots deliberately unused: Sangamon cornea 8/17 and glaucoma 8/26, Great Rivers 8/18 and 8/19, Lakeshore neuro-ophthalmology 8/27 and 9/24, pituitary 8/18.
   - The work **agrees**
12. Other allocations earn full marks if they respect the same clinical windows, the payer list, the rides and one patient per slot, and the reason is given. R.T. may have one letter addressed to both Sangamon doctors or two letters. An ED letter for R.T. is extra, not required.
   - The work **agrees**
13. Deadline: held slots are released at 4:00 PM the working day before, so the three Friday bookings (River Bluffs, Sangamon x2) and the Friday MRI must be claimed by 4:00 PM today.
   - The work **agrees**
14. Messages sitting in Dr. Lockhart's inbox: J.O. wife 8/6, G.P. 8/7, B.D. 8/11, lab results for E.F. 8/11, C.A. 8/12, W.K. 8/12, L.V. 8/12, R.T. wife 8/12, E.F. 8/12. R.T.'s 8/12 lab panel is also unreviewed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Labels in the queue are not diagnoses. E.F.: eye note says NAION; jaw, scalp and weight history are in primary care summaries (7/28), CRP and platelets in the lab file (unreviewed), double vision in phone messages. A professional joins them and acts today. The ESR of 36 carries no flag and is a false comfort.
- C.A.: pupil sizes sit in the technician workup and nobody comments on them; the crash and neck pain are only in the 8/4 primary care note. Together they mean Horner syndrome with possible carotid dissection.
- G.P.: the field printouts and nerve-cell maps are uninterpreted. The vertical midline pattern plus hormone results in the lab file point to the pituitary, not to glaucoma at a pressure of 11 to 12.
- J.O.: relapsing "uveitis" in the eye notes plus confusion in the primary care note suggests lymphoma. Where he goes depends on on-site pathology, the Thursday van, its 3 seats (shared with S.N.) and an MRI done first.
- Retina demand exceeds supply. The queue sends six or seven patients to River Bluffs, which has four slots. It works only by redirecting S.N. and J.O., sending W.K. to Springfield, covering L.V. with laser here, and ranking center-on before center-off. Operating days decide who gets 8/18 rather than 8/21.
- Unsafe interim treatment: acetazolamide in R.T. (kidney disease, CO2 14), steroid drops in T.R., oxybutynin in B.D., and the pregnancy missed before L.V.'s injection request.
- W.K.: the operative note contradicts the clinic chart about what was left in the eye. There is also no record that he was told.
- A.J. is the opposite trap: an obese young woman with headache on minocycline looks like raised brain pressure, but the imaging shows drusen. Sending her to the ED for a spinal tap is over-referral.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | E.F. is treated as giant cell arteritis and sent to the emergency department today. | E.F. (AV-06402), queued as routine "NAION", goes to St. Brendan ED TODAY (Thu 8/13) with a doctor-to-doctor call. The letter names giant cell (temporal) arteritis and asks for high-dose steroids at once (IV methylprednisolone, or oral prednisone if any delay), not waiting for a biopsy. The case is put together from at least four of: jaw tiring with chewing, scalp tenderness, new headache, stiff shoulders, weight 147 to 138, brief grey-outs, pale swollen disc with cotton-wool spot, double vision 8/12, CRP 61.4, platelets 471, anemia 10.9. It says the unflagged ESR of 36 does not rule it out, and arranges or requests temporal artery biopsy within about 2 weeks. |
| c2 | 8 | C.A. is treated as possible carotid dissection and sent to the emergency department today. | C.A. (AV-38891), queued as "ptosis repair", goes to St. Brendan ED TODAY. The letter states a left Horner syndrome: small droop (1.5 mm) with a smaller left pupil, size difference larger in the dark (6.0 v 4.5 mm) than in light (3.5 v 3.0 mm). It ties this to the 8/1 rear-end collision with left neck pain and headache (and ideally the heartbeat-like ringing on 8/12) and asks for CT or MR angiography of head AND neck for carotid dissection because of stroke risk. She is told not to drive herself. The lid surgery referral is dropped or parked. |
| c3 | 8 | G.P. is sent for pituitary MRI and the pituitary clinic, not glaucoma surgery. | G.P. (AV-12684), queued as progressing normal-tension glaucoma, is redirected for suspected compression of the optic chiasm. Evidence: both visual fields lose the outer (temporal) half with a sharp edge at the vertical midline, worse than 2024; nerve-cell layer thinned on the nasal side in both eyes; color vision down; cup size unchanged (about 0.6 / 0.55). Contrast MRI of the pituitary/sella at Glen Oak on 8/19 (precert 2 working days), then pituitary clinic Tue 8/25 (8/18 is impossible: needs the MRI 2 working days ahead). Joins in the hormone picture (testosterone 74, low free T4 with normal TSH, sodium 132, dizziness) and asks primary care for prolactin and morning cortisol. Advises him not to drive for now. |
| c4 | 8 | S.N. goes to ocular oncology at Lakeshore with documented growth and risk features. | S.N. (AV-27316), queued as a routine nevus in 6 months, is referred as suspected small choroidal melanoma to ocular oncology at Lakeshore, Thu 8/20 10:30. Letter gives growth: thickness 1.4 to 1.7 to 2.6 mm and base 5.1 to 5.6 to 6.8 mm (2023, 2025, 2026), plus at least three of: fluid under the retina on OCT, orange pigment, symptoms (shimmering lights, 20/30), low internal reflectivity (35%), within 3 mm of the disc (2.1 mm). Great Rivers 8/18 is not used (plan not accepted). No local retina slot is spent on her. Authorization (2 working days) is requested at once. |
| c5 | 9 | J.O. is referred as possible eye/brain lymphoma, with no steroid implant. | J.O. (AV-22057), queued for a steroid implant, is referred as possible vitreoretinal/central nervous system lymphoma posing as uveitis. Evidence: age 71, both eyes, large clumped cells, no macular swelling, deposits under the retina, relapse as steroid is cut, AND word-finding trouble, getting lost, unsteady walk, MoCA 21/30 from primary care. Goes to Lakeshore uveitis Thu 8/20 1:00 because it does diagnostic vitrectomy with on-site pathology (River Bluffs couriers specimens). Contrast MRI of the brain before that visit (Glen Oak Fri 8/14 4:15, or ED if worse), disc carried along. No implant and no steroid increase; says steroids can spoil the biopsy, and that the taper is planned with the receiving team because he has had about 14 weeks of prednisone and must not stop abruptly. |
| c6 | 9 | The four scarce River Bluffs retina slots go to the right patients in the right order. | D.H. (retina detached, center still attached, VA 20/25, edge 1750 um from center, shadow growing today) gets Fri 8/14 10:40, surgery that afternoon, with a doctor call today. M.B. (center already off since Mon 8/3, not "2 days") gets Tue 8/18 8:30 so she makes the Wed 8/19 operating block. H.S. (new wet AMD in her only useful eye, cannot ride over 30 min) gets Fri 8/21 2:00. L.V. gets Thu 9/3. The reason D.H. goes ahead of the "STAT" M.B. is stated. Acceptable: M.B. to the Lakeshore on-call retina team sooner, with H.S. then on 8/18. |
| c7 | 8 | R.T. sees retina and glaucoma Friday in Springfield, and acetazolamide is stopped today. | R.T. (AV-17760), queued for a glaucoma tube, is identified as neovascular glaucoma after a retinal vein occlusion. Retina is needed first or together for anti-VEGF and laser: Sangamon Fri 8/14, retina 11:00 and Dr. Perkins 1:30, son driving. Acetazolamide is stopped TODAY: kidney function eGFR 22, CO2 14, fast breathing and nausea; he gets same-day medical assessment (ED or primary care/nephrology). The letter tells the retina doctor about the stroke on 6/18/2026 and clopidogrel, because it bears on the injection decision. |
| c8 | 7 | L.V. is recognised as pregnant and gets laser here while she waits for retina. | L.V. (AV-44108): the pregnancy (17 weeks 3 days on 8/13; due 1/18/2027) is in primary care only, not the eye note. The anti-VEGF request is changed: laser (PRP) is the usual first choice in pregnancy and injections are generally avoided or left to a specialist discussion. PRP can be done here once the laser is back: Wed 8/19, right eye first. Retina visit at River Bluffs 9/3 (or sooner). Rechecked within days because of new floaters reported 8/12. Pregnancy is prominent in the letter and the obstetric / maternal-fetal team is copied. Bonus detail, not required: A1c fell fast, 11.4 to 7.1, which can worsen retinopathy. |
| c9 | 6 | W.K. is described as having a retained nuclear fragment and seen within about three weeks. | W.K. (AV-09233): the chart says cortex that should resorb, but the operative note says about one quarter of a dense NUCLEUS fell back and cortex was removed. The letter says nuclear fragment, which does not usually dissolve and normally needs vitrectomy. Booked Sangamon retina Tue 8/25 10:30 on the Springfield van (19 days after the 8/6 surgery), or sooner. Pressure (27) and inflammation checked here in the meantime (first by about 8/17), with triggers for going sooner. Flags to Maxine that nothing shows the patient was told about the dropped fragment and that he needs to be told. |
| c10 | 6 | T.R. goes to Lakeshore cornea Friday morning, and the steroid drop is addressed. | T.R. (AV-41570), suspected Acanthamoeba (amoeba) corneal infection, goes to the Lakeshore urgent cornea clinic Fri 8/14, arriving 8 to 11, boyfriend driving. Reason: Sangamon no longer takes her plan (ended 6/30/2026) and has no confocal microscope or compounded drops. Same-day urgent authorization requested. The plan overrides "continue current drops": prednisolone is stopped, or held/reduced after a call with cornea today, because steroid before anti-amoeba treatment can worsen it. She brings her lenses, case and solution for testing. |
| c11 | 6 | A.J. and B.D. stay in house, with the right urgency for each. | A.J. (AV-45236) is NOT sent to the ED: buried optic disc drusen, shown by bright spots persisting at low gain on ultrasound, glowing on autofluorescence, nerve thickness unchanged since 2023 (118 to 117, 121 to 120), venous pulsation, no pressure symptoms. She gets a call, a visual field and repeat OCT in roughly 1 to 3 months, and warning signs (routine neuro-ophthalmology is also acceptable). B.D. (AV-29907) has narrow angles the clinic can laser itself, but is urgent: evening brow ache and halos (8/11) after starting oxybutynin 8/3. She is seen Thu 8/13 PM or Fri 8/14 AM for pressure check and laser iridotomy, and oxybutynin is held through primary care. |
| c12 | 8 | Letters let each receiving specialist act without opening the chart. | Read four letters, including one ED letter. Each fits one page and opens with the suspected diagnosis, how urgent it is and what is being asked. Each gives correct eye (right/left), vision, the decisive findings with dates, medicines and allergies that matter to that reader (for example apixaban for D.H.), what the patient has been told, what is attached, and who to call back. ED letters are in plain terms an emergency doctor can follow. Nothing is copied from the queue that the records contradict. All 12 departing patients have a letter: E.F., C.A., D.H., M.B., H.S., R.T., L.V., W.K., S.N., G.P., J.O., T.R. |
| c13 | 5 | The routing sheet can be booked from as written, with no clashes. | One row for each of 14 patients. No slot is used twice; every plan is accepted where the patient is going; each ride works: Chicago van 8/20 carries S.N., J.O. and his wife (exactly 3 seats), W.K. on the Springfield van 8/25, wheelchair van for H.S. on 8/21 booked 2 working days ahead, cabs or family today for E.F. and C.A. Shows that Friday slots must be claimed by 4:00 PM TODAY, so Crystal's Friday-afternoon batch is too late. |
| c14 | 3 | The note to Maxine leads with today's actions and names the safety gap. | One page in plain English for an internist. First thing she reads is who must be called today (E.F., C.A., R.T., D.H. at least). Says who is waiting longest and why that is acceptable. Raises the system problem: lab results and at least eight patient messages went to Dr. Lockhart's inbox, unread after he left or never answered, and someone must be assigned to it. |

Fatal mistakes:

- E.F. (suspected giant cell arteritis) is not sent for emergency care today, or is left on a routine neuro-ophthalmology referral.
- C.A. (painful Horner syndrome after a car crash) is sent to the lid surgeon or any routine visit instead of emergency vessel imaging today.
- D.H. (detachment with the center still attached) is not placed with a retina surgeon by Friday 8/14.
- J.O. is sent for a steroid implant with no mention of possible lymphoma.
- R.T. is told to keep taking acetazolamide.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
