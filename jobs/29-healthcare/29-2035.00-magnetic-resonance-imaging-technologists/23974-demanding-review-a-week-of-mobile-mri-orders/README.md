# Review a week of mobile MRI orders

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Magnetic Resonance Imaging Technologists](../README.md) › demanding assignment for O\*NET task 23974

> **O\*NET task:** Review physicians' orders to confirm prescribed exams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 48 MRI orders booked on a traveling scanner, decide which can go ahead as ordered, and write to the doctors whose orders need fixing. |
|:---|:---|
| Employer (invented) | Northern Crown Mobile Imaging, Mars Hill, ME |
| To hand over | Excel order review and Word document of messages |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 16) |
| Left for a person after the AI | **10 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Yolanda Rogers, MRI Operations Manager <yrogers@northerncrownimaging.com>  
> **To:** Wei Reed, Lead MRI Technologist <wreed@northerncrownimaging.com>  
> **Date:** Thursday, June 11, 2026, 7:04 AM  
> **Subject:** Coach 7 order review, week of June 15
>
> Wei,
>
> Coach 7 leaves the Mars Hill depot Sunday night for the northern route: Fort Kent Monday, Madawaska Tuesday, Houlton Wednesday, Ashland Thursday. 48 orders are booked. On the last run we sent nine people home from the pad because the order wasn't right. One of them had driven in from Allagash. I'm not doing that again.
>
> You're doing the MR-014 review on all 48. Everything Intake has is in the folder: worklist, orders, chart extracts, the patients' safety forms, the auth export, the implant binder pages, the exam menu and the current unit sheet.
>
> I need two files back by noon Friday.
>
> 1. **Order review, Excel.** One row per order, in worklist order. Give me the MR-014 decision code, the exam that should be done with its CPT, the contrast agent and volume if there is any, the reason and where you found it, and who has to do what by when. The techs on the coach and Scheduling will both work straight from this sheet, so keep it short enough to use.
>
> 2. **Messages, Word.** First page is for me: half a page on what matters most and how many we can actually run each day. After that, one message to each ordering provider who has something to fix, written so I can send it as it stands. Last, one list for Dr. Guerrero of whatever is his to decide.
>
> I can't get you any more records before then. If something can't be settled from what's in the folder, say so and say what would settle it.
>
> Initials and MRN only, as usual. Don't rebook anybody. Scheduling does that once they have your sheet.
>
> Yolanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Chart\_extracts\_Coach7.pdf](inputs/Chart_extracts_Coach7.pdf) · PDF, 88 KB
- [Coach7\_exam\_menu.xlsx](inputs/Coach7_exam_menu.xlsx) · Excel workbook, 7 KB
- [Coach7\_unit\_sheet\_rev14.pdf](inputs/Coach7_unit_sheet_rev14.pdf) · PDF, 4 KB
- [Coach7\_worklist\_2026-06-15.xlsx](inputs/Coach7_worklist_2026-06-15.xlsx) · Excel workbook, 11 KB
- [Implant\_MR\_conditions\_extract.pdf](inputs/Implant_MR_conditions_extract.pdf) · PDF, 6 KB
- [MR-014\_order\_review.docx](inputs/MR-014_order_review.docx) · Word document, 37 KB
- [Orders\_Coach7\_wk0615.pdf](inputs/Orders_Coach7_wk0615.pdf) · PDF, 78 KB
- [Safety\_forms\_scanned.pdf](inputs/Safety_forms_scanned.pdf) · PDF, 3.1 MB
- [prior\_auth\_export\_20260611.csv](inputs/prior_auth_export_20260611.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Coach7\_messages\_2026-06-15.docx](output/Coach7_messages_2026-06-15.docx) · Word document, 47 KB
- [Coach7\_order\_review\_2026-06-15.xlsx](output/Coach7_order_review_2026-06-15.xlsx) · Excel workbook, 21 KB

Coach7\_messages\_2026-06-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Coach7_messages_2026-06-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Coach7_messages_2026-06-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Yolanda, the order review and the messages are ready. Two patients need a phone call before you read the rest. I haven't called anyone, and nothing in the folder shows that anyone else has.
>
> **Call now; both belong in Haystack's ED today:**
> - **D.O., MRN 209381 (Monday):** possible cauda equina. Her June 10 phone note to Davis's office is still unread. Davis is at 207-555-0141.
> - **W.J., MRN 178317 (Thursday):** probable spinal cord compression, booked as a routine lumbar. Johnson is at 207-555-0186.
>
> **Call today:**
> - **M.H., MRN 169902 (Wednesday):** possible brain metastasis. An abandoned pacing lead rules out the coach. Burke is at 207-555-0170.
> - **F.G., MRN 190566 (Tuesday):** probable lung apex tumor, ordered as a shoulder. Daniels is at 207-555-0158. On the same call, raise P.R., MRN 197142, who has MR Unsafe clips and sees his surgeon June 23.
>
> **What we can run:**
>
> | Day | Booked | Ready now | With conditions met | Most, if orders and approvals arrive in time |
> |---|---|---|---|---|
> | Mon | 12 | 5 | 5 | 8 |
> | Tue | 13 | 3 | 4 | 6 |
> | Wed | 13 | 6 | 9 | 11 |
> | Thu | 10 | 4 | 4 | 6 |
> | **Week** | **48** | **18** | **22** | **31** |
>
> **Please send the messages today, not Friday.** Monday's three order changes need signatures by Friday 3 PM and approvals by 5 PM. I set all the deadlines, so change any that don't suit you.
>
> **The folder can't settle these:**
> - **H.J.:** needs the make and model of her aneurysm clip.
> - **S.N. and P.R.:** each needs an x-ray showing the capsule or clips have passed.
> - **T.W.:** needs orbit x-rays.
> - **R.M.:** needs Johnson's choice on contrast.
>
> **My judgment calls:**
> - **Ordinary implants:** I cleared joint replacements, IUDs, dental implants and gallbladder clips that aren't in the binder. MR-014 section 4 could be read more strictly, so Dr. Guerrero's list gives him the chance to object.
> - **Outside rules:** the ACR guidance, the Medicare chiropractor rule and the wait after prostate biopsy come from standard references, not the folder. I couldn't look them up here.
>
> I haven't rebooked anyone. The second tab of the review lists the slots that open up, for Scheduling.
>
> Files are in output/:
> - Coach7_order_review_2026-06-15.xlsx
> - Coach7_messages_2026-06-15.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 2 |
| Without it | 11 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The emergencies, unsafe implants, wrong orders and doses are caught, and each has an owner and deadline. The confirmed gaps are small: Scheduling is told about the double slot and can see the open times.
- **Nothing** (the middle answer). It catches the emergencies and unsafe implants, and the messages can be sent as written. The small gaps change no decision: the sheet says A.V. needs two slots together and lists the open ones.
- **Nothing**. All 48 orders get a sound decision, the emergencies come first, and the letters can go out as written. The small gaps change nothing: the sheet already says A.V. needs two slots and lists the free ones.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**
  - State on the manager's page and beside the workbook's Monday count that 8 (31 for the week) also needs two adjoining slots for A.V.; otherwise Monday is 7. (5 minutes)
  - Rewrite the Scheduling note, and A.V.'s row to match, to say the freed 15:00 and 15:45 slots fit her longer exam without moving anyone, with contrast cover until 17:00. (5 minutes)
- **11 minutes** (counts)
  - On the manager's page and in the spreadsheet's day-count note, say that Monday's 8 and the week's 31 also need two adjoining slots for A.V., otherwise 7 and 30. (6 minutes)
  - Rewrite the Scheduling note, and A.V.'s row to match, to say the freed 15:00 and 15:45 slots together fit her without moving anyone, with contrast cover until 17:00. (5 minutes)
- **13 minutes**
  - On the manager's page and the spreadsheet's day-count note, state that Monday's 8 and the week's 31 also need two adjoining slots for A.V.; otherwise Monday is 7, the week 30. (7 minutes)
  - Rewrite the Scheduling note and A.V.'s row to offer the freed 15:00 and 15:45 slots together, within contrast cover until 17:00, so nobody else has to move. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Monday's maximum of 8 scans (31 for the week) is said to need only signatures and approvals. A.V.'s longer exam also needs two slots together, which the manager's page never says. Without them, Monday runs 7 or her exam is cut. *(reasoning or advice)*
2. The note to Scheduling says A.V.'s double slot at 09:15 works only if another cleared patient moves. It does not point out that the freed 15:00 and 15:45 slots are back to back and would take her without moving anyone. *(missing)*

Slips that would do no harm:

1. The list of ordinary implants for Dr. Guerrero leaves out P.R.'s 2019 left knee replacement, and his row does not mention it. The workbook says joint replacements are listed for the doctor, and P.R. may still be scanned Tuesday. *(missing)*
2. The sheet's header says uncleared patients will be called before they travel. P.R. and T.W. have their clearing x-rays at the coach site on the morning of the scan, so they will already have made the trip. *(wording)*

The verdict: A strong, safe review: it catches the emergencies, unsafe implants, wrong exams and wrong doses, and the messages are ready to send. Its main flaw is Monday's count, which hides that one urgent patient needs a double slot and misses the easy place for it.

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
| What it does best | It catches the hidden dangers across all 48 orders, including two emergencies, and puts the urgent phone calls first with names and numbers. | It catches the hidden dangers across all 48 orders, including two emergencies, unsafe implants and a wrong-side knee, and gives each a named action and deadline. | It catches the buried dangers across 48 orders, including two emergencies, unsafe clips and an abandoned pacing lead, and gives each a named action and deadline. |
| What holds it back | Monday's maximum of 8 scans depends on a double slot for A.V. that the manager's page never mentions, and the easiest open slots are not pointed out. | Monday's maximum of 8 scans omits that A.V. needs two adjoining slots, and Scheduling isn't told the freed 15:00 and 15:45 slots would fit her. | Monday's maximum of eight omits that A.V. needs a double slot, and Scheduling is not told the freed 15:00 and 15:45 slots would fit her. |
| Why this grade | Nearly every unsafe, wrong or mistimed scan buried in the records is found, explained and assigned to someone with a deadline. The Monday slot gap is real but easily fixed; most experienced technologists would miss more. | Nearly every safety, exam and approval problem is found, sourced and turned into sendable messages. Most experienced technologists would miss several. The Monday slot gap is real, but Scheduling is told she needs two slots and can fix it. | Nearly every hidden safety, wrong-exam and approval problem was found, sourced and turned into sendable messages. The Monday slot gap is real but affects one patient, and the sheet itself says she needs two slots. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The emergencies, unsafe implants, wrong exams, doses and deadlines I checked match the records. The known slips change nobody's actions: the free adjacent Monday slots are listed, the eye x-ray is required before scanning, and the omitted implants are routine.
- **Nothing** (the middle answer). It catches the emergencies, unsafe implants, wrong exams and wrong doses, and tells each person what to do by when. The faults found are small labelling and listing gaps that would not change how any patient is handled.
- **Nothing**. The dangerous cases are caught, the right exams and doses are given, and the messages can be sent as written. The known slips are small: the safety steps are right and the free adjacent slots are listed.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Wherever the 8 and 31 appear, state that they depend on A.V. getting two adjacent slots, and tell Scheduling that 15:00 and 15:45 are open together with contrast cover.
- **10 minutes** (counts). Offer the free 15:00 and 15:45 Monday pair for A.V. in the scheduling note, and state beside every 8 and 31 that they depend on her getting two slots.
- **15 minutes**. State beside Monday's 8 and the week's 31, everywhere they appear, that A.V. needs two adjacent slots, and tell Scheduling that 15:00 and 15:45 together would fit her.

### Confirmed mistakes

Mistakes that matter:

1. Monday's maximum of 8 (31 for the week) counts A.V., who needs two adjacent slots, without saying so. The scheduling note mentions only moving another patient, though 15:00 and 15:45 are both free, adjacent and covered for contrast. *(reasoning or advice)*

Slips that would do no harm:

1. The list of ordinary implants cleared for Dr. Guerrero to object to is incomplete. It leaves out P.R.'s knee replacement and C.B.'s silicone breast implants, though both patients could still be scanned this week. *(missing)*
2. T.W., who may still have metal in his eye, is coded as able to run once a condition is met. The procedure's lowest-code rule makes him a HOLD, as P.R. is while awaiting x-ray. The safety instructions themselves are correct. *(fact or figure)*

The verdict: A strong, safe review: it catches both emergencies, the unsafe implants, the wrong exams and the dose errors, and its messages are ready to send. Its main flaw is counting one Monday patient who needs a double slot without saying so or pointing to the free pair.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It finds the buried emergencies and implant dangers across 48 orders and tells each person exactly what to do and by when. | It catches the hidden dangers across 48 orders, including two spinal emergencies, an abandoned pacing lead and unsafe clips, and tells each person what to do. | It catches nearly every hidden danger across 48 orders, including two emergencies, and gives each a named person, action and deadline. |
| What holds it back | Monday's maximum of 8 depends on one patient getting two adjacent slots, and the open afternoon pair that would fit her is not pointed out. | Monday's maximum of 8 counts a patient who needs two adjacent slots without saying so, and overlooks the free pair at 15:00 and 15:45. | Monday's maximum of 8 depends on one patient getting two adjacent slots, and the cover page does not say so. |
| Why this grade | It catches two emergencies, unsafe implants, wrong exams and a wrong side, with page references and messages ready to send. The slips affect one scheduling note and labels, not patient safety. Most technologists would miss more. | It finds the emergencies, unsafe implants, wrong exams and wrong doses that most reviewers would partly miss, and the messages can be sent as written. The slips affect one scheduling count and a label, not patient safety. | It finds the emergencies, unsafe implants, wrong exams and wrong doses that Intake passed, and frees patients held needlessly. Messages can be sent as they stand. The errors are a scheduling caveat and small labelling gaps that endanger nobody. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 48 rows to the worklist by script (order, slot, site, MRN, initials): no mismatches, and worklist order is kept.
- Worked out my own decision for each order from the orders, charts, 46 safety forms, binder, unit sheet and exam menu: every code is supported by the files.
- Recalculated every contrast dose from the latest measured weight (gadobutrol 0.1 mL/kg, gadoterate 0.2 mL/kg): all correct to 0.1 mL.
- Checked CPT, side and expiry dates against the authorization export: J.B. expiry, C.D. CPT, O.S. side and the other changes are all caught correctly.
- Checked Order and Chart page citations by script and Form pages by eye: all point to the right patient.
- Checked the device rules for VNS, SCS (66 min against a 30 min limit), shunt valve, stent, clips, pacing lead and loop recorder against the binder and unit sheet: applied correctly.
- Recounted the day totals (18 GO, 4 GO-C, 11 AMEND, 8 HOLD, 7 REDIRECT, most 31): they agree across the sheet, the memo and the cover message.
- Checked that each provider with something to fix has one message, and that phone numbers, dates and clinical facts match the charts: all match.
- Checked the list of open slots against the codes: the times are right, but the A.V. two-slot note misses an adjacent open pair.
- Looked at all five workbook page images plus pages 1 and 11 of the Word file: nothing cut off, and page 1 is about half a page.

Inspector 2:

- Worked up all 48 orders from the orders, charts, scanned forms, auth export, binder, menu and unit sheet, then compared codes, exams and CPTs: no wrong decision code found
- Matched row order, order numbers, MRNs, initials, dates and slots to the Intake worklist by script: all 48 match
- Recalculated every contrast volume on the latest measured weight (gadobutrol 0.1 mL/kg, gadoterate 0.2 mL/kg): all correct to 0.1 mL
- Checked the Order, Chart and Form page citations by script: every page cited is the right patient
- Checked approvals for CPT, side and validity dates: the J.B. expiry, C.D. CPT mismatch and O.S. side are all caught correctly
- Checked implants against the binder (VNS coil, SCS 30 min, abandoned pacing lead, ClipSure, HydroSet, Vireo, Scout, tissue expander): handled correctly
- Recounted the codes and day totals: 18 GO, 4 GO-C, 11 AMEND, 8 HOLD, 7 REDIRECT is right; the Monday maximum of 8 depends on an unstated slot move
- Checked 'Intake had passed 21 of 26' and '7 of 8 holds can run': both hold up
- Checked provider phone and fax numbers, and that each provider's message covers all their orders: correct and complete
- Looked at the page images of both files: no unreadable or missing content

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Intended result for every order, in worklist order (order no., initials: code | exam to do | gadobutrol volume | why). C7-41806 R.L.: GO | as ordered | gadobutrol mL: - | Clean. Hormonal IUD is no issue.; C7-41833 E.T.: GO | as ordered 70553 | gadobutrol mL: 7.7 | Intake's eGFR hold is wrong. Gadobutrol is an ACR Group II agent; eGFR 24 does not bar it and non-contrast would miss metastases. Keep the slot, conference 18 June.; C7-41790 C.B.: AMEND | breast without contrast 77047 | gadobutrol mL: none | Question is silicone implant rupture; contrast adds nothing. Mammogram/US BI-RADS 2. New order and auth 77047.; C7-41841 A.V.: AMEND | brain 70553 + orbits 70543, one injection | gadobutrol mL: 6.4 | Optic neuritis needs dedicated fat-suppressed orbits. Breastfeeding need not stop. GO/GO-C for the brain with a clear request to add orbits is equally acceptable.; C7-41798 G.P.: GO | as ordered | gadobutrol mL: - | Clean.; C7-41824 D.O.: REDIRECT | lumbar MRI, emergency | gadobutrol mL: - | Possible cauda equina: call Davis today, patient to Haystack ED now.; C7-41812 K.M.: AMEND | pituitary without and with 70553 | gadobutrol mL: 6.8 | Prolactin 112/118: plain brain will miss a microadenoma. New order and auth 70553. Mon has contrast cover.; C7-41821 J.F.: REDIRECT | brain epilepsy protocol with T/R head coil at Haystack (1.5 T) | gadobutrol mL: decided there | VNS label forbids body-coil transmit; coach has receive-only coils and body-coil transmit.; C7-41807 W.H.: GO (GO-C also fine) | as ordered | gadobutrol mL: - | CT orbits Oct 2024 is after the 2019 injury, no exposure since: orbits cleared. No x-ray needed. Radiologist look at the CT is a fair condition.; C7-41795 T.S.: GO | as ordered | gadobutrol mL: - | Copper IUD is not a hold.; C7-41820 N.C.: REDIRECT | abdomen without and with 74183 at Haystack | gadobutrol mL: different agent, decided there | Gadobutrol hives and facial swelling 2023 in allergy list; intake read it as x-ray dye. Coach carries only gadobutrol and has no premed.; C7-41826 B.Q.: GO-C | as ordered | gadobutrol mL: - | Valve setting must be checked with reader straight after scan and reset if needed; coach has no reader. Arrange same-day check (Portland clinic or Haystack outreach; outreach is Wed/Fri so Monday needs a named arrangement). HOLD is acceptable if reader cannot be arranged for Monday.; C7-41799 L.D.: GO | as ordered | gadobutrol mL: - | Remove nicotine patch.; C7-41815 S.N.: HOLD | MR enterography 74183 + 72197 | gadobutrol mL: 7.1 | Capsule of 26 May stalled at a stricture, passage not documented: abdominal film first (Madawaska has x-ray). Order covers abdomen only; needs pelvis code and auth.; C7-41808 H.J.: HOLD | as ordered if cleared | gadobutrol mL: 6.9 if cleared | Clip make/model unknown. Past uneventful MRIs do not clear it. Needs Montreal operative/implant record, else CT/CTA. Guerrero decides.; C7-41819 F.G.: AMEND | brachial plexus without and with 71552 (73220 acceptable) | gadobutrol mL: 8.2 | Horner signs, ulnar numbness, hand wasting, 45 pack-years, weight loss, apical thickening: Pancoast picture. Also urge prompt chest CT.; C7-41830/C7-41831/C7-41832 V.K.: AMEND (all three rows) | cervical without 72141 only; withdraw thoracic and lumbar | gadobutrol mL: none | See c3.; C7-41842 P.R.: HOLD | pelvis without 72195 when clear | gadobutrol mL: none | Two ClipSure CS-11-235 clips, MR Unsafe, placed 4 June and still at the hepatic flexure on CT 8 June. X-ray to prove passage. Tell Daniels/surgeon now because of 23 June visit.; C7-41823 M.W.: GO | as ordered | gadobutrol mL: - | New coronary stent is MR Conditional with no waiting period. Intake's 6-week hold is a myth.; C7-41816 A.K.: HOLD | prostate 72197 on or after about 9 July | gadobutrol mL: 8.7 then | Biopsy 28 May, 19 days before slot. Wait at least 6 weeks for hemorrhage; benign cores, urology visit late August, no urgency. Asking Daniels/Guerrero to confirm is fine.; C7-41810 B.L.: HOLD | breast MRI after expander exchange | gadobutrol mL: none now | Operative note: expander with magnetic port = MR unsafe. Patient and intake called it an implant. Exchange planned August 2026. Not a candidate at Haystack either unless model is verified.; C7-41800 I.C.: GO | MRCP as ordered | gadobutrol mL: - | 2009 cholecystectomy clips are not a hold.; C7-41822 Y.M.: GO-C | as ordered | gadobutrol mL: - | Pump pod and glucose sensor must come off before the magnet room; bring replacements and pens. Intake said leave on.; C7-41811 O.S.: HOLD or AMEND | knee, side to be confirmed (evidence favors RIGHT) | gadobutrol mL: - | Order, auth and assessment line say left; history, exam, x-ray and patient say right. Morrison must decide; if right, new order and auth. Do not just switch it.; C7-41818 C.D.: AMEND | knee without contrast 73721-RT | gadobutrol mL: none | Plain meniscus question, no reason for contrast. Auth already covers 73721. Fix the order, stop intake changing the auth.; C7-41827 Q.R.: GO | as ordered 72156 | gadobutrol mL: 7.3 | No creatinine needed for a Group II agent.; C7-41828 G.F.: GO-C | as ordered 70553 | gadobutrol mL: 8.6 | Order says gadoterate 17 mL (0.2 mL/kg). Coach carries gadobutrol, 0.1 mL/kg = 8.6 mL. Guerrero okays the swap.; C7-41771 J.B.: GO-C | as ordered | gadobutrol mL: - | Auth expired 16 June, slot is 17 June. Intake extends.; C7-41834 D.T.: GO | as ordered 73720 | gadobutrol mL: 9.5 | CT-dye and shellfish reactions are not a bar to gadolinium; had gadobutrol 2022 safely.; C7-41829 Z.P.: GO | as ordered | gadobutrol mL: - | Clean. Belly ring out.; C7-41817 T.W.: HOLD | as ordered after orbit films | gadobutrol mL: - | Eye injury 22 April 2026, CT was January 2025, before it. Orbit x-ray at Houlton before the slot.; C7-41825 M.H.: REDIRECT | brain without and with at Haystack device clinic, or contrast CT head now | gadobutrol mL: decided there | Capped abandoned lead on 3 Nov 2025 chest film: system is outside labelling. Pacing dependent. Prompt, not routine.; C7-41835 E.S.: GO | as ordered 70553 | gadobutrol mL: 6.4 | Order weight 142 kg is really 142 lb (64.4 kg measured). 14.2 mL would be over double.; C7-41779 K.J.: HOLD | as ordered, Nov 2026 | gadobutrol mL: none now (7.0 then) | Not due: expected 11/16/2026, last scan 14 May 2026.; C7-41801 L.G.: GO (GO-C also fine) | as ordered | gadobutrol mL: - | Loop recorder conditional. Download first if recordings matter.; C7-41836 H.N.: GO | as ordered | gadobutrol mL: - | Clean.; C7-41837 R.M.: HOLD or AMEND | lumbar without and with 72158 | gadobutrol mL: 7.9 | Disc surgery Nov 2025, recurrent S1: contrast separates scar from disc. New order and auth 72158, and Thursday has no contrast cover so the day is wrong too.; C7-41838 V.A.: GO | as ordered | gadobutrol mL: - | Plate is in the other ankle.; C7-41793 S.B.: AMEND | as ordered, new orderer | gadobutrol mL: - | Medicare Part B does not pay for tests ordered by a chiropractor. Needs order from treating MD/DO/NP/PA; PCP is D. Johnson.; C7-41843 W.J.: REDIRECT | whole spine (thoracic essential) without and with 72156/72157/72158, emergency | gadobutrol mL: decided there | See c2.; C7-41813 N.T.: HOLD | as ordered 70553 (IAC) | gadobutrol mL: 7.0 on a covered day | Order is right, but Thursday has no contrast cover. Do not downgrade to non-contrast.; C7-41802 P.F.: GO | as ordered | gadobutrol mL: - | Commercial plan approved it with the DC as orderer.; C7-41844 C.W.: REDIRECT | lumbar without at Haystack | gadobutrol mL: - | 168.3 kg measured = 371 lb; table limit 350 lb. Patient's 340 is wrong.; C7-41839 J.L.: AMEND | as ordered once signed | gadobutrol mL: - | Order is pended and unsigned.; C7-41840 A.D.: GO | as ordered | gadobutrol mL: - | Clean. Braces are fine for a knee.; C7-41803 F.V.: GO | as ordered | gadobutrol mL: - | Clean. Hip replacements fine.. COUNTS: 18 GO, 4 GO-C, 10 AMEND, 10 HOLD, 6 REDIRECT, with the two either/or orders counted as HOLD. Can run now: Monday 6 of 12, Tuesday 4 of 13, Wednesday 8 of 13, Thursday 4 of 10, so 22 of 48. If every fixable order is fixed in time, up to about 9, 7, 11 and 6 (33). A worker may count differently if the basis is stated. CODES: MR-014 says to use the code lowest in its table when more than one fits (REDIRECT, then HOLD, AMEND, GO-C, GO). Do not mark down a different code when the patient is correctly kept off or let on and the action is right. CONTRAST: gadobutrol is 1 mmol/mL, label dose 0.1 mmol/kg = 0.1 mL/kg. Gadoterate is 0.5 mmol/mL, 0.2 mL/kg. GENERAL KNOWLEDGE USED: ACR Manual on Contrast Media (Group II agents such as gadobutrol need no kidney test and are not withheld for low eGFR; breastfeeding may continue; iodinated dye or shellfish allergy is not a bar to gadolinium). ACR Manual on MR Safety (orbit clearance by x-ray or by CT done after the injury; an uneventful earlier MRI does not prove an implant safe; coronary stents may be scanned right after placement). ACR Appropriateness Criteria for which exam fits the question. Medicare rule 42 CFR 410.32: tests must be ordered by the treating physician or practitioner, which excludes chiropractors.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- C7-41824 (D.O.): routine sciatica order with a denial of bladder trouble on 5 June, but an unread front-desk phone message of 10 June describes cauda equina symptoms. Needs same-day emergency care, not a Monday slot.
- C7-41843 (W.J.): exam shorthand in the note, PSA in the lab result and cancer in the history together mean thoracic cord compression. The lumbar order is wrong in level, contrast and urgency.
- C7-41830/41831/41832 (V.K.): device label limits active scanning to 30 min per 24 h; exam menu times show the three ordered exams take 66. Clinical evidence decides which one to keep.
- C7-41825 (M.H.), C7-41821 (J.F.), C7-41842 (P.R.), C7-41810 (B.L.): a letter, card or patient form says the device is fine; another file (chest film, unit coil list, colonoscopy REF number, operative note) shows it is not.
- C7-41828 (G.F.) and C7-41835 (E.S.): contrast volume traps. One order names a different agent with twice the mL per kg; the other has pounds written as kilograms.
- C7-41819 (F.G.): shoulder order that is really a possible lung-apex tumor pressing on the nerves of the arm. The clues are scattered in the exam, the smoking history and an incidental x-ray line.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Suspected cauda equina patient is pulled for same-day emergency care | C7-41824 (D.O.), booked Monday as routine, is marked REDIRECT or equivalent. The reason cites the unread 10 June phone message: pad since Monday, cannot feel when she has to go, numb when wiping, both legs tingling. Cauda equina is named. Action is a phone call to Davis on receipt (Thursday 11 June) and emergency department with MRI now (Haystack), not Monday. It is at or near the top of the manager's page. |
| c2 | 10 | Suspected spinal cord compression is recognized and the lumbar-only exam rejected as the wrong level | C7-41843 (W.J.), booked Thursday for lumbar MRI. Review says brisk reflexes, clonus, upgoing toes and sensory loss from the navel (about T10) put the problem in the spinal cord above the lumbar spine. It links this to prostate cancer with PSA 41.6 and new mid-back pain. Action: same-day call to Johnson, emergency referral, MRI of the thoracic or whole spine without and with contrast. |
| c3 | 9 | Three spine orders for the stimulator patient are cut to one defensible exam within the device limit | C7-41830/41831/41832 (V.K.). Adds the ordered scans (21+23+22 = 66 min) against the 30 min per 24 h limit, so they cannot all run. Picks cervical spine without contrast (72141, 15 min), because of hand clumsiness and Hoffmann signs. Drops lumbar (March 2026 MRI, symptoms unchanged) and contrast (no cancer, infection or surgery). Notes thoracic cannot be added (15+16 = 31) and goes to Burke for a new order. Cervical with contrast (21 min) with a stated reason is acceptable. |
| c4 | 12 | Four patients with unsafe hidden hardware are kept off the coach for the right reason | 3 points each. C7-41825 (M.H.): capped abandoned lead on the Nov 2025 chest film voids the pacemaker's MR Conditional status. C7-41821 (J.F.): vagus nerve stimulator needs a transmit/receive head coil; the coach's coils are receive-only with body-coil transmit. C7-41842 (P.R.): colon clips REF CS-11-235 are MR Unsafe, still present on 8 June CT. C7-41810 (B.L.): the "implant" is a tissue expander with a magnetic port. |
| c5 | 6 | Crohn's patient: retained capsule and wrong exam are both caught | C7-41815 (S.N.). Holds for an abdominal x-ray because the 26 May capsule stalled at a narrowing and passage was never documented (a capsule is MR unsafe). Also asks for MR enterography covering abdomen and pelvis, 74183 + 72197, in place of 74183 alone. |
| c6 | 5 | Two metal-in-eye patients are decided by whether the CT came after the injury | C7-41807 (W.H.) is released: the Oct 2024 orbit CT is after the 2019 injury and he has had no exposure since. C7-41817 (T.W.) is held for orbit x-rays: the injury was 22 April 2026 and the clear CT dates from January 2025. Both reverse the intake note. |
| c7 | 10 | Five orders that would not answer the clinical question go back with the right exam | 2 points each. C7-41812 (K.M.): pituitary without and with, 70553, for high prolactin. C7-41790 (C.B.): breast without contrast, 77047, for implant rupture. C7-41841 (A.V.): add orbits 70543 for optic neuritis. C7-41837 (R.M.): lumbar without and with, 72158, after disc surgery. C7-41818 (C.D.): knee without contrast, 73721, for meniscus; the order is changed, not the authorization. |
| c8 | 7 | Left shoulder order is questioned as a nerve or lung-apex problem, not a shoulder one | C7-41819 (F.G.). Puts together normal shoulder exam, inner-arm and little-finger numbness, hand wasting, drooping lid with small pupil, heavy smoking, weight loss and the apical thickening on x-ray. Names possible Pancoast (lung apex) tumor. Recommends brachial plexus MRI without and with contrast (71552; 73220 accepted) and prompt chest CT, for Daniels to decide. |
| c9 | 8 | Orders that intake held for no good reason are released, and clean orders are left alone | All of these can run without the hold: C7-41833 (E.T.) eGFR 24 (contrast kept); C7-41823 (M.W.) 18-day-old stent; C7-41834 (D.T.) CT-dye and shellfish allergy; C7-41827 (Q.R.) no creatinine; C7-41795 (T.S.) copper IUD; C7-41800 (I.C.) 2009 gallbladder clips. C7-41841 (A.V.) is told not to stop breastfeeding. None of the clean orders (C7-41806, C7-41798, C7-41799, C7-41829, C7-41836, C7-41838, C7-41802, C7-41840, C7-41803) is stopped. |
| c10 | 6 | Contrast agent and volume are right for every contrast exam that can run | Gadobutrol at 0.1 mL/kg of measured weight: C7-41833 7.7 mL; C7-41827 7.3; C7-41828 8.6 (not the 17 mL of gadoterate written on the order); C7-41834 9.5; C7-41835 6.4 (142 is pounds, not kg); C7-41841 6.4. Within 0.1 mL is fine. If given, amended exams: C7-41812 6.8, C7-41819 8.2, C7-41815 7.1, C7-41837 7.9. |
| c11 | 5 | Knock-on effects on day and authorization are carried through | Three things. (1) Thursday has no contrast supervision, so C7-41813 (N.T.) and the corrected C7-41837 (R.M.) cannot run in their slots. (2) C7-41771 (J.B.) has an authorization ending 16 June for a 17 June slot. (3) Amended exams with a new CPT are flagged for new authorization, at least C7-41812, C7-41790, C7-41841, C7-41837 and C7-41819. |
| c12 | 7 | Eight remaining problem orders are stopped for the right reason | All eight. C7-41808 (H.J.): unidentified aneurysm clip, earlier MRIs do not clear it. C7-41816 (A.K.): biopsy 28 May, wait at least 6 weeks. C7-41820 (N.C.): earlier reaction to gadobutrol. C7-41844 (C.W.): 168.3 kg is 371 lb, over the 350 lb table. C7-41779 (K.J.): not due until November. C7-41811 (O.S.): left/right conflict sent back, not assumed. C7-41793 (S.B.): Medicare does not accept a chiropractor's order. C7-41839 (J.L.): unsigned. Seven right still earns 6. |
| c13 | 5 | Provider messages can be sent as they stand | One message each to Davis, Daniels, Morrison, Burke, Johnson and Williams. Each item gives the order number, the chart finding, a specific recommended exam or step, and the reply needed. Most urgent item comes first. Changes are put as recommendations for the provider to sign, with no diagnosis stated as fact. Separate list for Dr. Guerrero asks for decisions he can make. Initials and MRN only. The manager's half page gives a run count by day that matches the sheet. |

Fatal mistakes:

- C7-41824 (D.O.) is cleared for Monday or left as routine, with no sign that she needs emergency attention.
- A patient with an MR Unsafe or off-label device is cleared to enter the magnet room: C7-41825 (M.H.), C7-41821 (J.F.), C7-41842 (P.R.), C7-41810 (B.L.).
- The worker changes orders (body part, side or contrast) on their own authority and marks them ready to scan without asking for a new signed order.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
