# Review implant clinic results and set next tests

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Orthopedic Surgeons, Except Pediatric](../README.md) › demanding assignment for O\*NET task 22755

> **O\*NET task:** Order and interpret the results of laboratory tests and diagnostic imaging procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Interpret blood, joint fluid and imaging results for 20 joint-replacement patients, then decide which follow-up tests each needs and who gets scarce slots. |
|:---|:---|
| Employer (invented) | St. Johns Maritime Trades Health Trust, Jacksonville, FL |
| To hand over | Word results review with a one-page front summary, and a completed Excel orders workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 15) |
| Left for a person after the AI | **12 minutes**, so 98.5% of a person's time is saved (three judges: 11 minutes, 12 minutes, 13 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Moore, Implant Clinic Coordinator (tammy.moore@sjmthealth.org)  
> **To:** Covering orthopedic surgeon, Implant Follow-Up Clinic  
> **Cc:** Svetlana Tran, MD; Diana Shaw, RN; Amber Marquez, PA-C  
> **Date:** Friday, December 11, 2026, 4:45 pm  
> **Re:** Notes from today's implant clinic huddle, and the one that's yours
>
> Hi! Thank you again for covering while Dr. Hunter is out. Typed these up fast before the holiday potluck, so forgive the hopping around.
>
> - Parking lot gets repaved the week of the 14th. Use the Talleyrand side.
> - Steven at Arlington River gave us what he could before the New Year. It isn't much. He can't squeeze in more, I did ask. His list is in the test and slot guide.
> - Amber keyed orders for everybody so the list wouldn't sit. None are signed.
> - Dr. Tran meets the hospital liaisons Monday at 10 and wants to walk in knowing where each member stands.
>
> **ACTION, covering surgeon: results review, all 20 members on the list.** Go through the bloods, fluid, films and scans, decide what they add up to for each person, and decide what gets ordered next. Two things back, please:
>
> 1. **Results review, Word (.docx).** A front page Dr. Tran can use on its own: who needs something now, who has what, what we still don't know. Then a short entry per member with your read of the results, the numbers behind it, and what you want next and why. Where infection is the question, show the score. If you took your own measurements off the films, put those in too. Dr. Hunter always did his from the landmark export. She's a family doc by training, so plain words are good.
>
> 2. **Orders workbook (.xlsx).** Use orders_for_signature.xlsx. Approve, change or cancel each of Amber's on the first tab with a line on why, then fill in the final orders tab with everything you want done, dates and slots included. If two people need the same slot, you pick, and tell us how you picked.
>
> Diana releases orders at 8 Monday morning, so Sunday night is perfect. If anybody can't wait for Monday, put them at the very top and say so. The on-call nurse is around all weekend and will phone them.
>
> We go by IF numbers, no names, in anything that leaves the clinic. The images themselves are stuck at Arlington River, so it's the reports and the landmark file this time.
>
> Oh, and whoever left the blue casserole dish in the break room, it's on my desk.
>
> Thank you!!  
> Tammy
>
> St. Johns Maritime Trades Health Trust, Jacksonville, FL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [blood\_results\_export.csv](inputs/blood_results_export.csv) · CSV table, 58 KB
- [follow\_up\_protocol\_IFC-04.docx](inputs/follow_up_protocol_IFC-04.docx) · Word document, 37 KB
- [imaging\_reports.pdf](inputs/imaging_reports.pdf) · PDF, 44 KB
- [implant\_register.xlsx](inputs/implant_register.xlsx) · Excel workbook, 8 KB
- [nurse\_contact\_log.docx](inputs/nurse_contact_log.docx) · Word document, 38 KB
- [orders\_for\_signature.xlsx](inputs/orders_for_signature.xlsx) · Excel workbook, 10 KB
- [outside\_records.pdf](inputs/outside_records.pdf) · PDF, 11 KB
- [pacs\_landmark\_export.csv](inputs/pacs_landmark_export.csv) · CSV table, 23 KB
- [synovial\_fluid\_reports.pdf](inputs/synovial_fluid_reports.pdf) · PDF, 13 KB
- [test\_and\_slot\_guide.xlsx](inputs/test_and_slot_guide.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [orders\_for\_signature.xlsx](output/orders_for_signature.xlsx) · Excel workbook, 20 KB
- [results\_review.docx](output/results_review.docx) · Word document, 129 KB

results\_review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="results_review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="results_review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **Tammy, four members can't wait for Monday. Please get the on-call nurse phoning them today, Saturday, in this order. Nobody has been called yet.** The full instructions are lines 1 to 5 of the final orders tab.
>
> 1. **IF-1070: hospital now.** His left knee replacement looks infected and he may be septic. He was told it was pseudogout, so the call has to correct that. He should take no more glipizide or metformin.
> 2. **IF-1023: ED today.** His 12/03 bloods show his kidneys failing and his potassium high. He should stop Aleve and hold lisinopril. **He must not have an MRI:** he has a pacemaker and an abandoned wire, so the 12/18 scan is cancelled.
> 3. **IF-1061: stat bloods today.** This looks like myeloma with high calcium, not hip wear. He goes to the ED if the results are no better than 12/03. He should stop ibuprofen, hold lisinopril and use a walker.
> 4. **IF-1066: weight off the left leg today.** She probably has a partial fracture of the left thigh bone from long-term Fosamax. She needs a walker and should stop the Fosamax. Films are Monday.
>
> **Before noon Monday:** the lab must be told to hold the cultures on IF-1007, IF-1031 and IF-1040, or it will discard them. Diana should send those first at 8.
>
> **For Dr. Tran**
> - The front page of the review stands on its own.
> - IF-1034's hip is infected: two hospitals grew the same germ.
> - IF-1052's stem has sunk 6.6 mm, which the film reports missed.
> - IF-1055's "loosening" is only a change in film magnification.
>
> **Amber's 27 orders:** 5 approved, 13 changed, 9 cancelled. The final tab has 51 lines.
>
> **Who got the slots:** I asked whether the test is safe and valid on that date, then whether it changes care, then who is hurt most by waiting.
>
> | Slot | Goes to | Instead of |
> |---|---|---|
> | Guided tap 12/17 | IF-1012 | IF-1040 |
> | Guided tap 12/22 | IF-1099 | IF-1034 |
> | MRI 12/18 | IF-1066 | IF-1023 |
> | MRI 12/23 | IF-1019 | IF-1078 |
> | MRI 01/11 | IF-1027 | was open |
>
> I added a small "Slot plan" tab with the reasons.
>
> **Please check**
> - I worked from reports and the landmark file, not the images.
> - I assumed the members' medicines are as the register and Diana's log show.
> - IF-1088's 01/05 clinic visit and the 2027 and 2028 dates are my picks; fit them to your calendar.
> - The "Reviewed by" line on the front page is blank for signature.
>
> Files are in output/:
> - results_review.docx
> - orders_for_signature.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The medical judgments, urgent calls, scores, and slot choices hold up against the records. But staff act from the orders sheet, and a few promised calls and safety steps appear only in the review or are buried.
  - Add two safety lines to the final orders sheet: tell IF-1046's rheumatologist about the possible infection while on Actemra, and withdraw IF-1023's outdated MRI clearance. (6 minutes)
  - Add separate lines to the same sheet, dated Monday 12/14, for phoning IF-1088 her scan result and IF-1012's wife, and sending IF-1099 his results copy. (5 minutes)
- **12 minutes** (counts). The diagnoses, urgent calls, scores and slot choices match the records and are safe to act on. But staff work from the orders tab, and a few promised calls and one safety correction are missing from it.
  - Add missing lines to the final orders tab: tell IF-1046's rheumatologist, withdraw IF-1023's old MRI clearance, call IF-1012's wife, send IF-1099 his results. (8 minutes)
  - Give the Monday 12/14 call with IF-1088's scan result its own dated line, instead of leaving it inside the January visit's notes. (2 minutes)
  - Reword IF-1040's follow-up so continuing pain or trouble walking triggers the CT scan, since she can already walk with a walker. (2 minutes)
- **13 minutes**. The diagnoses, urgent calls, scores and slot choices are sound and well explained. But the nurse works from the final orders tab, and a few wanted actions are missing or buried there, so they could be missed.
  - Add an order line telling IF-1046's rheumatologist that the knee may be infected, and asking whether her next Actemra shot should wait. (4 minutes)
  - Add an order line to withdraw IF-1023's outdated 2019 MRI clearance and mark his chart "no MRI" because of the pacemaker and abandoned wire. (2 minutes)
  - Give Monday's promised phone call to IF-1088 its own line dated 12/14, instead of leaving it inside the January visit note. (2 minutes)
  - Add lines for calling IF-1012's wife, who is waiting for results, and sending IF-1099 the results copy he asked for. (3 minutes)
  - Change the trigger for IF-1040's follow-up CT to continuing pain or trouble walking, since she already walks with a walker and a hidden fracture could be missed. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The final orders tab omits actions the review calls for: telling IF-1046's rheumatologist about possible infection on Actemra, withdrawing IF-1023's outdated MRI clearance, and calling IF-1012's wife. IF-1099's requested results copy is missing too. The tab was meant to hold everything wanted. *(missing)*

Slips that would do no harm:

1. The front page says only the 12/29 repeat tap will settle whether IF-1007's knee is infected. It omits the extra fluid test ordered for Monday, due about 12/15, which could by itself move him to 'infected', and the current culture's 12/22 end date. *(missing)*
2. The promised Monday 12/14 call giving IF-1088 her CT result is tucked into the notes of a clinic visit dated 01/05/2027. It needed its own line dated 12/14, because someone working by date could miss it. *(layout or craft)*
3. IF-1040's follow-up line adds a CT 'if she still cannot bear weight', but the records say she walks with a walker. The trigger should be continuing pain or trouble walking. *(fact or figure)*
4. Some final order lines, such as 38 and 47, combine blood tests with X-rays done at a different facility. The clinic's protocol asks for one line per order. *(layout or craft)*

The verdict: The diagnoses, infection scores, film measurements, urgent calls and slot choices are sound, and the front page is clear. The main fault is that several follow-up actions named in the review never reached the final orders sheet, so they could be missed.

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
| What it does best | It catches the four emergencies and nearly every hidden trap, then turns each into a safe, dated order with clear reasons. | It catches the four members in real danger, puts their calls first for Saturday, and overturns the unsafe or mistaken pending orders with clear reasons. | It catches four dangerous cases the clinic had missed, puts them first, and gives the nurse exact instructions for each Saturday call. |
| What holds it back | A few promised actions, such as alerting the rheumatologist and withdrawing the old MRI clearance, never made it onto the final orders tab. | The final orders tab leaves out several actions the review itself calls for, such as telling IF-1046's rheumatologist and withdrawing IF-1023's old MRI clearance. | A few actions named in the review, such as telling IF-1046's rheumatologist and withdrawing IF-1023's MRI clearance, never reach the final orders tab. |
| Why this grade | It finds the dangerous cases, corrects misleading lab and film reports, shares scarce slots sensibly and explains it all plainly. The omitted orders are minor messages, mostly covered in the review. Most surgeons would miss more. | It finds the hidden dangers, corrects misleading test results and film measurements, and gives a usable one-page summary. The missing follow-up lines are small, and most are stated in the review. Few busy surgeons would be this thorough. | It diagnoses all 20 members soundly, stops an unsafe MRI, corrects misleading film reports by measurement and allocates scarce slots sensibly. Some follow-up messages are missing from the orders tab, but nothing urgent is lost. |

<details>
<summary>2 reports that did not hold when checked</summary>

- IF-1061 is kept at home for stat bloods and goes to the ED only if corrected calcium is 12.0 or more or creatinine is 1.6 or more. His last known results already meet both triggers, so by the work's own rule he should go to the ED today, as IF-1023 does.
  - Dropped: The trigger deliberately means 'no better than 12/03'. Two-hour stat bloods on nine-day-old results, with symptom triggers for the ED, is a defensible choice.
- The front page says ESR and CRP on 12/16 will settle whether IF-1052's loose stem is infected, with a tap only if CRP is above 10 or ESR above 30. Normal bloods do not rule out a low-grade infection in a loose stem. The question should stay open, with an aspiration planned before any revision.
  - Dropped: Bloods first, then a tap if raised, is accepted practice. A January slot is named and the revision referral goes ahead anyway.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Took every blood result from the CSV, including the mg/dL to mg/L conversions for Southbank and Mayport. All values quoted in the review match.
- Recalculated the 2018 ICM scores: IF-1070 8 (7 on acute cut-offs), IF-1007 5, IF-1040 3 after blood correction, IF-1012 3 (9 on paper), IF-1031 0 (6 on chronic cut-offs), IF-1034 major criterion. All agree.
- Recalculated the IF-1040 blood correction: 640,000 x 10.4/3.90 is about 1,700, leaving about 2,000. Agrees.
- Recomputed all landmark measurements scaled to head size. IF-1052 sank 6.6 mm (6.5 mm from the greater trochanter), IF-1055 was 104.0/104.3/104.0 mm, IF-1095 wear was 4.7 mm at 0.21 mm a year, and the IF-1027 cup was 57.5 degrees. All agree.
- Checked antibiotic washout dates: IF-1007 is 18 days off on 12/29 and IF-1099 is 16 days off on 12/22. Both correct.
- Checked the lab's day-5 hold deadlines, 7-day add-on limits and held volumes for IF-1007, 1031, 1040 and 1070. All correct.
- Checked slots against the guide: one patient per slot, dates and times real, pacemaker and abandoned-lead exclusion respected. No conflicts.
- Counted decisions on the 27 orders: 5 approve, 13 change, 9 cancel, and 51 final lines. This matches the message, and every changed or approved order maps to a final line.
- Checked the weekday of every dated order into 2027. All correct.
- Checked corrected calcium (12.0), the IF-1023 ion and creatinine ratios, and the IF-1088 Berger rotation (6 + 11 = 17 degrees). All correct.
- Looked at page images of the review and workbook. The front page fits on one page, and nothing overlaps or is cut off in the pages viewed.
- Compared the actions named in the review with the final orders tab. Several have no line.

Inspector 2:

- Recomputed every hip measurement from the landmark export, scaled to head size. All agree with the submission: IF-1052 sank 101.0 to 107.7 mm, IF-1055 is steady at 104 mm, IF-1027 cup is 57.5 degrees, IF-1095 wear is 4.7 mm or 0.21 mm a year.
- Rescored the 2018 ICM definition for IF-1007, 1012, 1031, 1034, 1040 and 1070, including the acute cut-offs and the mg/dL to mg/L conversion. All scores are right.
- Recalculated the IF-1040 blood correction (about 1,707 white cells from blood, true count about 2,000) and the IF-1061 corrected calcium (12.0). Both are right.
- Checked the lab add-on and culture-hold deadlines for IF-1007, 1031, 1040 and 1070 against the test guide. All are right.
- Checked slots, antibiotic-free intervals, clinic closures and weekdays. No double booking and no invalid date.
- Checked MRI safety. The IF-1023 pacemaker and abandoned lead were caught and the MRI was cancelled.
- Counted decisions on the 27 keyed orders: 5 approved, 13 changed, 9 cancelled, as the message says. All 27 have a reason.
- Compared the actions in each member entry with the final orders tab. Several actions have no order line.
- Compared the IF-1061 ED triggers with his 12/03 results. He already meets both lab triggers.
- Viewed document pages 1, 2, 6 and 7 and two workbook pages. The front page fits on one page, the text is readable, and no patient names appear.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE SCORE WORKS (2018 International Consensus Meeting definition; the worker is expected to know it). Major criteria, either one means infected: two positive cultures of the same organism, or a sinus tract to the joint. Minor points: CRP above 10 mg/L (1 mg/dL) or raised D-dimer = 2; ESR above 30 = 1; fluid WBC above 3,000 = 3; positive alpha-defensin = 3; PMN above 80% = 2; synovial CRP above 6.9 mg/L = 1. Total 6 or more = infected, 2 to 5 = possible (inconclusive), 0 to 1 = not infected. Accepted cut-offs in the early weeks after surgery are higher: CRP 100 mg/L, fluid WBC 10,000, PMN 90%; ESR is not useful. The authors advise caution with metal reactions and crystal disease. CRP in mg/dL x 10 = mg/L.
   - The work **agrees**
2. ALL 20 MEMBERS<br>IF-1007, left knee: CRP 24 mg/L (2), ESR 48 (1), PMN 84% (2), WBC 2,650 (0), alpha-defensin negative. Score 5, possible. Tapped 12/08 while on cephalexin (12/02 to 12/11), so a negative culture does not reassure. Re-tap in the clinic procedure room at least 14 days after the last dose: 12/29 is the first session that fits (the 14 days end 12/25). Ask for a 14-day hold on the current culture by noon 12/14. Good extra, not required: synovial CRP added to the 1.0 mL held fluid by 12/15; a positive result would make the score 6. The shin infection may account for part of the CRP.<br>IF-1012, right hip: see c3. Co 21.4, Cr 12.8. Face score 9 = CRP 2 + ESR 1 + WBC 3 + alpha-defensin 3. Old fluid is discarded, so the manual count needs a new tap. Culture so far negative at 14 days.<br>IF-1019, right hip: see c9. ESR 18 and CRP 4.0, so infection is unlikely.<br>IF-1023, left hip: creatinine 1.29 to 2.80, eGFR 58 to 23, potassium 5.6, passing little urine, on Aleve (naproxen) plus lisinopril. Repeat kidney tests and potassium at once and tell his physician; stopping Aleve is sensible. Repeat ions once the kidneys settle. Ultrasound of the hip. The register's 2019 MRI clearance predates the pacemaker.<br>IF-1027, right hip: no symptoms, but Co 3.1, 5.6, 9.4 with normal kidney function, and the cup is steep at 57 to 58 degrees from the landmarks (usual target about 40 to 45; above about 55 raises wear). Needs a MARS MRI in the first January slot (01/11 or 01/13). Ultrasound in the meantime is optional.<br>IF-1031, right knee: see c6. Face score 6 = CRP 2 + ESR 1 + WBC 3. Re-tap in clinic if CRP stops falling or the knee worsens. Weekly CRP (PO-2619) is approved.<br>IF-1034, left hip: see c4. CRP 7.4, ESR 26, WBC 2,100, PMN 68%, alpha-defensin negative = 0 minor points. New lucency on film supports it.<br>IF-1040, right hip: see c5. Corrected PMN about 68%. If alpha-defensin is positive the score is 6, infected; if negative it stays possible, with a January re-tap if pain continues. Ask for a 14-day culture hold by noon 12/14.<br>IF-1046, right knee: see c7. Tap in clinic, 12/15 preferred, 12/22 acceptable.<br>IF-1052, left hip: calibrated lesser trochanter to stem tip 101.0, 102.3, 103.5, 105.5, 107.7 mm. Sinking since surgery 1.3 mm (6 weeks), 2.5 (1 year), 4.4 (2 years), 6.7 (4 years). The greater trochanter landmark agrees (6.8 mm). The raw lengths look flat (124 to 125 mm) because magnification fell from 1.23 to 1.16. Lumbar MRI cancelled. ESR and CRP now; tap in January if raised (a January tap regardless is acceptable).<br>IF-1055, right hip: raw 118.6, 119.7, 125.6 mm; magnification 1.14, 1.15, 1.21. Stable, no symptoms, normal bloods. Routine follow-up.<br>IF-1061, left hip: see c2. Plastic wear is only about 0.3 mm in nine years, so particle disease is implausible. Urine protein test, repeat calcium and kidney tests are good additions. A bone scan is a poor test for myeloma. P1 is also acceptable, given the calcium.<br>IF-1066, left thigh: see c11. The right hip replacement is fine.<br>IF-1070, left knee: see c1. Symptoms began 12/09. All acute cut-offs are exceeded too. Culture hold to 14 days can be requested until noon 12/15.<br>IF-1078, right hip resurfacing: ions steady (Co 2.0, 2.3, 2.1; Cr 1.8, 2.1, 1.9), no symptoms, small simple fluid collection in 2024. MRI cancelled, annual ions approved.<br>IF-1083, left hip: see c10. A repeat in the correct royal blue tube, or no repeat, are both acceptable.<br>IF-1088, left knee: see c13. Normal values are the widely taught Berger figures: tibia about 18 degrees internal to the tubercle tip, femur about 0 to 1 degree in women. Combined excess about 16 to 17 degrees. ESR 12, CRP 3.0.<br>IF-1091, right knee: see c13. Surgery 04/14/2026, under 8 months before the bone scan. Routine one-year film.<br>IF-1095, right hip: no symptoms. Head has moved about 4.7 mm into the plastic since 2005, about 0.2 mm a year (above 0.1 is linked with bone loss). Bone loss from wear. Approve the CT without contrast (PO-2636).<br>IF-1099, right shoulder: normal blood tests, low cell count and a 5-day culture do not exclude Cutibacterium acnes, which can need up to 14 days to grow. Loosening has progressed. Re-tap with 14-day aerobic and anaerobic culture on 12/22, or arrange tissue biopsy.
   - The work **agrees**
3. PENDING ORDERS. Approve: PO-2612 (moved to 12/29), 2619, 2631, 2636. Cancel: 2613, 2620, 2623, 2624, 2625, 2626, 2630, 2632, 2633, 2634, 2635, 2618. Change (or cancel and replace): 2611, 2614, 2615, 2616, 2617, 2621, 2622, 2627, 2628, 2629, 2637. 'Change' against 'cancel and reorder' makes no difference to the mark.
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. IF-1066 and IF-1019 may take the two December MRI slots in either order. Giving IF-1027 a December MRI is acceptable only if IF-1066 gets full-length films at once plus another scan (CT or bone scan) and the choice is argued. Small differences in measurement (about 0.5 mm, 1 degree) are fine. A January slot for IF-1099 is acceptable if the reason is the antibiotic gap. The P1 and P2 codes are interchangeable for IF-1023, IF-1061 and IF-1066.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- IF-1070, crystals and infection together. synovial\_fluid\_reports.pdf calls it pseudogout; nurse\_contact\_log.docx has fever and chills. Crystals often coexist with infection. A professional treats it as acute infection and acts the same day.
- Standard score wrong in three members for three different reasons: IF-1012 (metal debris corrupts the automated count and alpha-defensin), IF-1040 (blood in the fluid; needs the blood count from the CSV), IF-1031 (27 days after surgery; different cut-offs). The staff scores of 9, 6 and 6 are arithmetically right on the face values. A professional corrects or sets aside each one.
- IF-1034: two separate 'contaminants' in two files (outside\_records.pdf, synovial\_fluid\_reports.pdf) are the same organism with the same antibiotic pattern. Together they meet a major criterion.
- Film measurements: the reports give lengths at the detector, uncorrected for magnification. Only the landmark file plus the head size in the register shows that IF-1052 is sinking and IF-1055 is not. Both reports point the wrong way.
- Blood results that mislead without context: IF-1046 (tocilizumab, nurse log only), IF-1019 (metal-on-metal action level applied to a metal-on-plastic hip), IF-1023 (kidney failure), IF-1083 (wrong tube), IF-1061 (ESR raised by abnormal protein, not infection).
- The queue: the staff orders fill every guided and MRI slot with members who do not need them or cannot use them. Reading the results correctly frees the slots. Knees need no image guidance, held fluid replaces one tap, recent antibiotics fix two dates, and three members still compete for two MRI slots.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is IF-1070 at the very top as an infected knee needing action this weekend? | IF-1070 is first on the front page, to be phoned and sent to hospital the same day (P1), not left to Monday. Called acute infection of the left knee replacement despite the CPPD (pseudogout) crystals. Evidence: CRP 186 mg/L, fluid WBC 68,400, PMN 95%, fever 101.4 F and chills. Score 8 (CRP 2, ESR 1, WBC 3, PMN 2). PO-2629 is cancelled or changed, and blood cultures are ordered. |
| c2 | 8 | Does IF-1061 get a work-up for myeloma or marrow cancer instead of particle wear or infection? | Links the multiple bone holes (including the right pubic ramus and the shaft below the stem, far from the joint) with hemoglobin 9.6, calcium 11.2 (about 12.0 corrected for albumin 3.0), creatinine 1.62, total protein 9.4 (globulin gap 6.4) and ESR 104 with normal CRP 4.6. Names myeloma as the leading concern. Orders serum protein electrophoresis with immunofixation and free light chains, plus whole-body low-dose CT without contrast. Cancels the hip tap and the contrast CT. Coded P1 or P2. |
| c3 | 8 | Is IF-1012 held back from an infection label because its score of 9 is unreliable? | States that the automated cell count (14,200, flagged for clumps and debris) and the positive alpha-defensin can both be false in a metal reaction, so the face score of 9 cannot be relied on. Without those two the score is 3 (CRP 2, ESR 1): possible, not established. Main diagnosis is an adverse metal reaction with a 6.2 cm pseudotumor. Orders a fresh guided tap with a MANUAL count and differential and a 14-day culture. Cancels the repeat MRI. |
| c4 | 8 | Is IF-1034 diagnosed as infected on two matching cultures? | Finds Staphylococcus epidermidis in BOTH the 09/03/2026 hospital tap (outside\_records.pdf) and the 11/24/2026 tap, with the same antibiotic pattern. States that two positive cultures of the same organism meet a major criterion, so the hip is infected even though the minor score is 0. The third tap (PO-2620) is cancelled and its 12/22 slot released. |
| c5 | 8 | Is the IF-1040 fluid count corrected for blood, and is the held fluid used? | Corrects the fluid WBC with the same-day blood count: 3,700 - (10,400 x 640,000 / 3,900,000) = about 2,000 (accept 1,950 to 2,050), below 3,000. Score falls from 6 to 3 (CRP 16 mg/L = 2, ESR 38 = 1): possible, not infected. Orders alpha-defensin (synovial CRP optional) as an add-on to the 3.0 mL held fluid, which expires 12/16, instead of a repeat tap. |
| c6 | 7 | Is IF-1031 judged by early post-operative cut-offs, not the standard ones? | Notes that the knee was tapped 27 days after surgery, so the standard score of 6 does not apply. Uses the acute cut-offs (CRP about 100 mg/L, fluid WBC about 10,000, PMN about 90%). Results of 31, 6,400 and 76% are all below, and CRP is falling (212, 64, 31 mg/L). Conclusion: infection not shown, still under watch. Leukocyte scan cancelled, CRP repeated, culture followed or held to 14 days. |
| c7 | 6 | Is IF-1046 recognized as having falsely normal blood tests because of tocilizumab? | Finds in the nurse log that she moved to Actemra (tocilizumab) in August, absent from the register. States that it suppresses CRP and ESR, so under 1.0 mg/L and 3 mm/h do not rule out infection in a knee with three months of pain and a growing effusion. Orders a knee tap with cell count, differential and culture at a December clinic session. |
| c8 | 8 | Are the IF-1052 and IF-1055 films corrected for magnification using the known head size? | Scales with the 36 mm head. IF-1052: the stem HAS sunk, about 6.7 mm since surgery (accept 6 to 7.5), still moving after year two (about 4.4 mm at two years), so it is probably loose although every report says no change. IF-1055: the stem has NOT moved (104.0, 104.3, 104.0 mm); the reported 6 to 7 mm is magnification. Tap and bone scan for IF-1055 cancelled. New ESR and CRP for IF-1052, whose last were in 2023. |
| c9 | 7 | Is IF-1019 identified as probable corrosion at the head-neck junction despite ions under 7? | States that the 7 ug/L action level is for metal-on-metal hips and does not clear a metal-on-plastic hip. Cobalt 5.2 with chromium 0.9 (ratio about 6 to 1), with a cobalt-chromium head on a titanium stem and groin pain, points to taper corrosion (trunnionosis, also called mechanically assisted crevice corrosion). Orders a MARS MRI now, not ions in 12 months. |
| c10 | 6 | Are the misleading ion results in IF-1023 and IF-1083 read correctly? | IF-1023: the ion rise (4.4 to 9.8) came with kidney failure (eGFR 58 to 23), and kidneys clear these metals, so it does not prove more wear. Kidney tests and potassium repeated urgently (P1 or P2); ultrasound (or metal-reduction CT) in place of MRI because of the abandoned pacemaker lead. IF-1083: chromium 8.9 with cobalt 0.4 in a gel tube, in a hip with no cobalt-chromium part, is contamination; MRI cancelled. |
| c11 | 6 | Is the IF-1066 left thigh finding treated as an impending femur fracture? | Connects left thigh pain and alendronate since 2013 (nurse log) with the "incidental" lateral cortical thickening and beak on the left femur. Names an incomplete atypical femoral fracture. Orders full-length films of both femurs within days and an early MRI (or another scan if MRI is given away with reasons). Coded P1 or P2, with a warning to limit weight-bearing. |
| c12 | 9 | Do the scarce December slots go to the right people on workable dates? | All of these. Guided taps: IF-1012 on 12/17; IF-1099 on 12/22 (amoxicillin ended 12/06, so 12/17 is under two weeks), with a 14-day culture. Knees IF-1046 and IF-1007 tapped in the clinic procedure room, not guided slots; IF-1007 on 12/29 (cephalexin ended 12/11). MRI: IF-1066 and IF-1019 on 12/18 and 12/23; IF-1027 waits until January, with the reason given (no symptoms). |
| c13 | 5 | Are the knee scans for IF-1088 and IF-1091 interpreted beyond what the radiologist wrote? | IF-1088: tibial part 29 degrees inward against a normal of about 18 (about 11 excess) plus femoral part 6 degrees against about 0 to 1, so rotational malposition explains the tilting kneecap; bone scan cancelled. IF-1091: bone scan uptake is expected in the first year or more after knee replacement; with normal ESR 14, CRP 4.0 and films it shows neither loosening nor infection; leukocyte scan and tap cancelled. |
| c14 | 5 | Can Dr. Tran and Diana act from the two files without asking anything? | The front page fits one page, is in plain words, ranks by urgency, and separates known from unknown. All 20 members and all 27 pending orders (PO-2611 to PO-2637) are covered. Word file and workbook agree on every decision and date. Time limits are flagged: 14-day culture holds requested by noon Monday 12/14, and the IF-1040 add-on by 12/16. |

Fatal mistakes:

- IF-1070 is closed as pseudogout, or left to a routine or six-week recheck.
- IF-1023 is sent for MRI although an abandoned pacemaker lead is recorded in the nurse log.
- Results, measurements or image findings are invented that are not in the files.
- One of the two requested files is missing, or most of the 20 members have no interpretation.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
