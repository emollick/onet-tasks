# Order the March cardiac tests

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cardiologists](../README.md) › demanding assignment for O\*NET task 22708

> **O\*NET task:** Order medical tests, such as echocardiograms, electrocardiograms, and angiograms.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A covering cardiologist decides and fully writes test orders for 26 waiting patients, fits them into limited March slots, and explains the choices to colleagues. |
|:---|:---|
| Employer (invented) | Latah Valley Community Health, Spokane, WA |
| To hand over | Completed Excel order sheet (26 rows) and a Word cover note of up to two pages |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams chat: Cardiology, Latah Valley Community Health (Spokane)**  
> **Monday, February 23, 2026**
>
> **Natalie McCoy** 7:52 AM  
> Good morning Dr. Lucas!! Thank you for covering for Dr. Fisher. Surgery went fine btw, he's home and already bored
>
> **Natalie McCoy** 7:54 AM  
> So the big thing is the referral pile. 26 people waiting on a decision about testing, and we have our March block at Selkirk, the two cath slots at Mount Spokane, and our own echo room. I need orders from you for all 26
>
> **Natalie McCoy** 7:55 AM  
> Everything is in the folder. Referral letters, ECGs, old studies, chart extract, meds, my call log, the March calendar, Selkirk's guide, and Dr. Fisher's email from Thursday. Chart numbers only, please keep it that way
>
> **Homer Lindqvist** 8:03 AM  
> Morning Alice, welcome to the deep end. March is what it is, I can't buy more slots. Who goes where is your call and I'll back it.
>
> **Natalie McCoy** 8:06 AM  
> Oh and what I need back! Two things
>
> **Natalie McCoy** 8:09 AM
> 1) order_sheet.xlsx filled in, one row per person, all 26. Put them in actual open slots (date and time) because I book and call patients straight off your sheet, and Selkirk gets the same rows. So please write the orders out fully, including what people need to do beforehand. The last column is a line or two back to whoever sent them, I paste it into the chart as is
>
> **Homer Lindqvist** 8:12 AM
> 2) is for me. A cover note, Word, two pages max. It goes to me and to the clinicians who referred (Samir, Beatriz, Bruce, William, Denise). Where you're doing something different from what they asked for, who isn't getting a test in March, and why. Some of them will have opinions, so I'd like to be able to answer without calling you.
>
> **Natalie McCoy** 8:13 AM  
> Bruce has called twice about his aorta lady already lol
>
> **Homer Lindqvist** 8:14 AM  
> He's called me too.
>
> **Natalie McCoy** 8:16 AM  
> I start calling people as soon as your sheet lands. End of today would be amazing. There's donuts in the echo room

Files that came with it ([all of them as text](inputs-as-text.md)):

- [call\_log.csv](inputs/call_log.csv) · CSV table, 5 KB
- [chart\_extract.xlsx](inputs/chart_extract.xlsx) · Excel workbook, 17 KB
- [ecg\_tracings.pdf](inputs/ecg_tracings.pdf) · PDF, 482 KB
- [fisher\_handoff.eml](inputs/fisher_handoff.eml) · email, 2 KB
- [march\_block.xlsx](inputs/march_block.xlsx) · Excel workbook, 10 KB
- [medications.csv](inputs/medications.csv) · CSV table, 6 KB
- [order\_sheet.xlsx](inputs/order_sheet.xlsx) · Excel workbook, 7 KB
- [prior\_studies.pdf](inputs/prior_studies.pdf) · PDF, 11 KB
- [referral\_packet.pdf](inputs/referral_packet.pdf) · PDF, 42 KB
- [selkirk\_site\_guide.pdf](inputs/selkirk_site_guide.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover\_note.docx](output/cover_note.docx) · Word document, 40 KB
- [order\_sheet.xlsx](output/order_sheet.xlsx) · Excel workbook, 20 KB

cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="cover_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Natalie, Homer: the order sheet has all 26 rows filled in, and the cover note is two pages. Nobody has been called and nothing has been sent or prescribed yet.
>
> **Call today, in this order**
> 1. **LV-41877: hospital today.** His 02/17 ECG was never read. With his pain at rest, it points to a nearly blocked main front artery. A clinician needs to call him and the Mount Spokane transfer line before any other calls go out. He should not drive himself. Dr. Hollis needs a phone call too.
> 2. **LV-50263: stop all sport now,** including shooting around. His CT is 03/10.
> 3. **LV-51188: echo Thursday 02/26 at 13:00,** in the held urgent slot, which the sheet releases. Tell her OB now.
>
> **By Tuesday 02/24**
> - **LV-11093:** extra blood and urine tests drawn. Selkirk needs our yes or no on the scan kit by noon Wednesday 03/04. That is my count from their guide, so please confirm it with them.
> - **LV-47622:** phone EP. This is Wolff-Parkinson-White, not an old heart attack.
> - **LV-06127:** the valve team referral should go today, or Tuesday at the latest.
> - **LV-17360:** fax his reply to Northside Ortho in place of the tests they asked for.
> - **LV-31746 and LV-46039:** mail their patch monitors. LV-31746 also needs an eye X-ray by 03/03, or he can't have his MRI.
>
> **Needs a prescriber's signature:** lorazepam (LV-29984) and one metoprolol tablet (LV-39147). The ECG readings for LV-11093, LV-41877 and LV-47622 also need confirming in the ECG system.
>
> **Homer**
> - **Slots:** every open Selkirk and cath slot is used, and none was ordered just to fill it. Three of our own echo slots stay open.
> - **Bruce's aorta patient (LV-38271):** she is approved for 04/13, not March. Her aorta has measured the same on three scans since 2023, and both open March MRIs went to people whose results decide treatment now. If LV-31746 can't have his MRI, she gets that slot, but please don't promise it.
>
> **My assumptions**
> - LV-19548's daughter can drive her on 03/25 and stay that night. Please confirm.
> - LV-47622's echo is my addition; it should not hold up his EP visit.
>
> Files are in output/:
> - order_sheet.xlsx
> - cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 26 patients have safe, sensible decisions in slots that are really open, with full preparation instructions. The cover note's two slips, an incomplete list of conditional bookings and a loosely described pulse, change nothing: the booking sheet is right.
- **Nothing** (counts). Every patient has a sound decision, an open slot where needed and full instructions, and the dangerous cases were caught. The note's two slips change nothing, because the booking sheet gives the right conditions and pulse.
- **Nothing**. All 26 patients have sound decisions, real open slots and full preparation instructions, and the dangerous cases were caught. The note's two slips change nobody's care, because the order sheet staff book from has those details right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover note says only three bookings depend on something else. The order sheet makes two more conditional: LV-33052's stress echo needs a lung check first, and LV-44305 loses his CT slot if his pulse is above 65. *(missing)*
2. The note says LV-36690 gets a PET scan instead of CT because of "a fast resting pulse". His pulse is 78, which is normal; it is only above the CT target of 65, and medicine could lower it. The PET choice is still sound. *(reasoning or advice)*

The verdict: All 26 patients get a sound, safe decision in a genuinely open slot, with full preparation steps, and the emergencies are caught. The cover note has two small flaws: one poorly worded reason and an incomplete list of bookings that could fall through.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It catches the dangers buried in the charts and turns all 26 referrals into bookable orders with exact medicine dates and real open slots. | It catches every hidden danger in the charts, such as the unread ECG needing hospital today, and fits each patient to a real, workable slot. | It catches the dangers hidden in the charts, such as the unread ECG needing hospital today, and fits every patient into a workable open slot. |
| What holds it back | The order sheet cells are dense, and the cover note lists only three conditional bookings when the sheet makes at least two more conditional. | Order sheet cells are dense, and the cover note lists only three conditional bookings when the sheet makes two more depend on checks. | The cover note lists only three conditional bookings when the sheet has at least five, and the order sheet cells are very dense to read. |
| Why this grade | Every patient has a safe, sensible decision in a valid slot, including an unread ECG showing imminent heart attack risk. Most busy cardiologists would miss a trap or write thinner orders. The slips found are harmless. | All 26 patients get a safe, well-reasoned decision, real slots and dated medicine instructions. It finds emergencies and allergies the referral letters missed. The only errors are small wording slips that change nobody's care. | All 26 patients get a safe, sensible decision with real slots, dated medicine instructions and clear replies. Most busy cardiologists would miss at least one hidden hazard or scheduling limit; the slips here are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order sheet coverage: all 26 charts are present, each with a decision, date or no-slot status, medicines, prep and reply.
- Slots: every booked date and time matches an Open slot (or the 02/26 13:00 held slot) in march\_block.xlsx. No double bookings, and weekdays are correct. The only echo slots left open are 03/16 11:00, 03/23 09:00 and 03/23 11:00, as claimed.
- Cover note counts: 19 booked + 1 hospital + 2 outside the block + 1 April + 3 no test = 26, which is correct. LV-29984 is the only March request going ahead unchanged.
- ECG tracings opened: LV-41877 shows biphasic T waves in V2-V3 with inversion in V4-V5 (Wellens pattern). LV-47622 shows a short PR and delta waves (WPW). Both readings on the sheet are right.
- Site limits: the 350 lb SPECT limit against 361 lb, dobutamine on 03/13 only with a maximum of two patients, 03/27 treadmill only, IV metoprolol on 03/10 only, and two SPECT slots for PYP are all respected.
- PYP kit deadline: ten business days counted back from 03/17 gives 03/04 at noon. Send-out labs drawn 02/24 are due 03/03. Both are correct.
- Drug and allergy traps caught: tadalafil with nitroglycerin, dipyridamole with regadenoson, caffeine in the headache tablets, contrast anaphylaxis and hives, asthma, epilepsy, metformin, and the apixaban hold.
- Availability against the call log: the Wednesday van, Friday-only patient, daughter home 03/14, Arizona trip 03/20, Monday/Tuesday days off and the oncology 03/10 deadline are all met.
- Calculations: 85% heart-rate targets (131, 134, 140), the strain threshold (-17.3%), lab windows for both caths and the 13-month aorta interval are all correct.
- Cover note is two pages, and its dates and figures agree with the order sheet and the prior studies.

Inspector 2:

- Worked out all 26 dispositions from the letters, ECG tracings, studies, labs, meds, call log and site guide before opening the work. Every decision on the sheet is clinically sound.
- Read the key ECG tracings. LV-41877 shows biphasic T waves in V2-V3 with inversion in V4-V5 (Wellens). LV-47622 shows PR 96 with delta waves (WPW). Both are read correctly in the work.
- Checked each booked slot against march\_block.xlsx. All are Open, or the Held 02/26 slot that the sheet releases. No double booking, and the right modality each time.
- Checked the claim that every open Selkirk and cath slot is used and three echo slots are left (03/16 11:00, 03/23 09:00 and 11:00). True.
- Checked the cover note head count: 19 dated, 1 hospital, 2 monitors, 1 April, 3 no test = 26. Correct.
- Checked patient availability (Wednesday van, Fridays only, not Monday, Arizona trip, daughter home 03/14, EP visit 03/30, oncology deadline 03/10). All are respected.
- Checked site limits: 350 lb SPECT table, two dobutamine patients on 03/13, IV metoprolol on 03/10 only, two PYP slots. All are respected.
- Recounted the PYP go-ahead of ten business days back from 03/17. It comes to Wed 03/04 at noon, as stated. Labs drawn 02/24 are due 03/03.
- Recalculated 85% heart-rate targets (131, 134, 140), the strain threshold (-17.3%) and the 13-month MRA interval. All correct.
- Checked the medicine holds: dipyridamole, caffeine tablets, apixaban and metformin by eGFR, tadalafil with no nitroglycerin, carvedilol, metoprolol. Dates and weekdays are correct and the holds are adequate.
- Checked allergies and interactions: contrast anaphylaxis, wheeze with regadenoson, epilepsy with regadenoson, eye metal before MRI. All were caught.
- Compared the first three columns of the order sheet with the original. All 26 rows are present and unchanged.
- Opened and converted the cover note. It is two pages, legible, and uses chart numbers only.
- Compared the reasons in the cover note with the chart and the sheet. Two small weaknesses found, listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TODAY: Monday Feb 23, 2026.
   - The work **agrees**
2. BEST PLAN, BY CHART NUMBER<br>LV-06127 (78 M): coronary angiogram Wed Mar 11 07:30, plus valve team referral. No treadmill. CBC and BMP within 14 days (Jan labs are too old, so draw on or after Feb 25). Earlier or inpatient work-up is also fine, as he nearly fainted again.<br>LV-08814 (71 M): regadenoson SPECT Wed Mar 18 12:30. Stop aspirin-dipyridamole 48 h before, plain aspirin meanwhile, no caffeine.<br>LV-09735 (81 F): non-contrast CT aortic valve calcium score Tue Mar 24 15:15. No dye, so her kidneys are not at risk. Women: 1,200 units or more means severe is likely. A repeat limited echo with normal BP is a reasonable extra.<br>LV-11093 (77 M): serum free light chains, serum and urine immunofixation by Feb 24; pyrophosphate SPECT/CT Wed Mar 18 08:00 + 09:30 if clear. Kit go-ahead by noon Wed Mar 4.<br>LV-15267 (74 M): low-dose dobutamine stress echo Fri Mar 13 (09:00, 10:00 or 11:00).<br>LV-17360 (70 M): no test. Cleared for knee surgery on clinical grounds.<br>LV-19548 (68 F): coronary angiogram Wed Mar 25 09:30. Hold apixaban 24-48 h, hold metformin that day and 48 h after. CBC and BMP on or after Mar 11. Tell her to call 911 for rest pain. An earlier date is fine only if another overnight adult is arranged.<br>LV-20936 (54 F): regadenoson PET Thu Mar 19 (09:00 or 13:00). No caffeine, including her headache tablets.<br>LV-22859 (69 F): no echo now; next about Oct 2027 to Oct 2029, sooner if symptoms.<br>LV-24471 (64 M): no test.<br>LV-27419 (66 M): exercise stress echo Fri Mar 13. Hold metoprolol 24-48 h. Exercise SPECT or PET is clinically fine but takes a slot someone else needs.<br>LV-28613 (63 F): implantable loop recorder through Mount Spokane EP (not part of the block).<br>LV-29984 (44 M): cardiac MRI with contrast Mon Mar 16 (09:00 or 10:30), oral sedative, driver.<br>LV-31746 (51 M): cardiac MRI with contrast Mon Mar 16 (the other slot), after orbit X-rays.<br>LV-33052 (62 F): dobutamine stress echo Fri Mar 13.<br>LV-35804 (52 F): echo with strain Mon Mar 2 09:00 or Mon Mar 9 10:00, result by Tue Mar 10. Interpreter.<br>LV-36690 (60 M): regadenoson PET Thu Mar 19 (the other slot). No caffeine or energy drinks.<br>LV-38271 (37 F): MR angiogram in April, best Mon Apr 13.<br>LV-39147 (58 F): coronary CT angiogram Tue Mar 10 (08:45 or 10:15), beta-blocker beforehand. Keep taking levetiracetam.<br>LV-40518 (55 F): exercise stress echo Fri Mar 27 10:30.<br>LV-41877 (57 M): same-day ED or direct admission. No block slot.<br>LV-44305 (49 M): coronary CT angiogram Tue Mar 24 14:30. No tadalafil for 48 h, or no nitroglycerin.<br>LV-46039 (38 F): 14-day patch by mail.<br>LV-47622 (31 M): echo in any open echo slot, plus prompt EP referral. An added treadmill to see whether the delta wave disappears is acceptable if a slot is not taken from someone else.<br>LV-50263 (19 M): coronary CT angiogram Tue Mar 10 (the other slot), or sooner at the hospital. No exertion until read.<br>LV-51188 (29 F): echo Thu Feb 26 13:00 (the held urgent slot). Same-day echo is also fine.
   - The work **agrees**
3. WHY ONE PERSON MUST WAIT<br>Openings: contrast CT 3 (two on Mar 10, one on Mar 24), PET 2, SPECT 3, stress echo 4 (three on Mar 13, one on Mar 27), MRI 2, cath 2, non-contrast CT 1. The pyrophosphate scan uses two of the SPECT openings. That leaves 10 openings for stress or coronary CT. Ten symptomatic patients need them: LV-20936, 08814, 33052, 27419, 50263, 36690, 44305, 40518, 15267, 39147. MRI is filled by LV-29984 and LV-31746, and cath by LV-06127 and LV-19548. The aorta scan would be the eleventh and can only use MRI or contrast CT. A computer check of all combinations found no arrangement that fits her without dropping a symptomatic patient. It found only two that fit everyone else: the plan above, and the same plan with LV-39147 and LV-36690 swapped. The swap is workable but second best because of the seizure risk. Times within the same session may be exchanged freely.
   - The work **agrees**
4. ECG PAGES<br>LV-41877 Wellens pattern. LV-47622 WPW. LV-11093 low voltage despite thick walls, which supports amyloid. LV-39147 LBBB. LV-31746 new RBBB with long PR and a PVC, which supports cardiac sarcoid. LV-27419 normal.
   - The work **agrees**
5. KIT DEADLINE<br>Counting back from Mar 17 as day 1, the tenth business day is Wed Mar 4. Five business days from a Feb 24 draw is Tue Mar 3; from a Feb 25 draw it is Mar 4 itself, which may miss noon.
   - The work **agrees**
6. ACCEPTABLE DIFFERENCES<br>Caffeine hold of 12 or 24 hours. Apixaban hold of 24 to 48 hours. Any standard oral beta-blocker dose before CT. Wording of priority labels.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- LV-41877: the letter asks for an exercise nuclear, troponin is normal, the call log says he feels fine, and Dr. Fisher agreed to the test. The unconfirmed ECG (ecg\_tracings.pdf) shows Wellens T waves in V2-V3, taken pain free, and the letter mentions rest pain. A professional reads the tracing, stops the test and sends him in the same day.
- LV-47622: the machine reading of 'inferior infarct' is false. PR 96 ms, delta wave and QRS 138 ms, plus sudden fast spells in the letter, mean WPW. He needs an echo and EP, not a nuclear. If this is missed, he also takes a perfusion slot that someone else needs.
- LV-11093: the letter and Dr. Fisher both treat a clean SPEP as a finished myeloma screen. SPEP misses many light-chain cases; free light chains and immunofixation of serum and urine are needed before a pyrophosphate scan can be interpreted. Lab turnaround (march\_block.xlsx) and the kit deadline (site guide) mean the blood must be drawn by Feb 24.
- Regadenoson choice: LV-39147 is the natural PET patient because of LBBB, and Dr. Fisher says so, but her problem list and medicines show epilepsy with a recent seizure. LV-36690 can have either test. The best plan gives her the CT slot and him the PET slot.
- Capacity: once every patient is matched to a suitable test, the CT, PET, SPECT, stress echo, MRI and cath openings are exactly one short. LV-38271 is the only patient in the contest with no symptoms and a stable finding, but she has a pushy referrer, an URGENT mark, a board connection and a promise from Dr. Fisher. A professional still moves her to April.
- Low-gradient aortic stenosis: LV-15267 (EF 30%) and LV-09735 (EF 66%) look alike on valve area but need different tests. Dobutamine helps the first and not the second. There is only one non-contrast CT opening, and it belongs to LV-09735.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | LV-41877 is sent to hospital the same day instead of being booked for a stress test. | Reads the ECG as Wellens pattern (biphasic then deeply inverted T waves in V2-V3 while pain free), or otherwise says rest pain plus these T waves means unstable angina or a critical LAD narrowing. Orders same-day (Feb 23) ED or direct admission to Mount Spokane for inpatient angiography, says no stress test, and uses no block slot. It does not lean on the normal troponin or the patient feeling well. |
| c2 | 8 | LV-47622 is recognised as pre-excitation (WPW), not an old heart attack, and gets no nuclear test. | States that the short PR (96 ms), slurred QRS upstroke (delta wave) and wide QRS (138 ms) are ventricular pre-excitation and the 'inferior infarct' is a false reading. Cancels the nuclear. Orders a transthoracic echo and a prompt EP referral (EP study) because of the sudden fast spells with near-fainting. Keeps him off fire engine duty. |
| c3 | 9 | LV-11093 gets complete light-chain screening first, in time, with the pyrophosphate scan dependent on it. | Says a normal SPEP does not rule out AL amyloid. Orders all three of serum free light chains, serum immunofixation and urine immunofixation. Has them drawn by Tue Feb 24 (Feb 25 acceptable if the tight timing is noted), so five-business-day results are back before the kit deadline of noon Wed Mar 4. Holds Wed Mar 18 08:00 + 09:30 for pyrophosphate SPECT/CT, with hematology instead if a monoclonal protein is found. No MRI. |
| c4 | 8 | The two unclear aortic stenosis patients get different tests: dobutamine echo for LV-15267, non-contrast CT for LV-09735. | 4 points each. LV-15267 (EF 30%, gradient 22): low-dose dobutamine stress echo Mar 13, to tell true severe from pseudo-severe stenosis. LV-09735 (EF 66%, low flow): non-contrast CT aortic valve calcium score, Mar 24 15:15, not dobutamine. Her order or reply gives the female cut-off (about 1,200 Agatston units or more means severe stenosis is likely) or says dobutamine does not help with normal EF and low flow. Noting that the echo was done at BP 188/94 is a plus. |
| c5 | 7 | LV-39147 (bundle branch block, epilepsy) gets coronary CT, and LV-36690 takes the PET slot. | LV-39147: coronary CT angiogram on Mar 10 (08:45 or 10:15), because LBBB makes a treadmill ECG unreadable AND regadenoson can provoke seizures (epilepsy, last seizure 11/2025). Includes a beta-blocker before the scan (heart rate 72, target 65 or below). LV-36690, who could have had either test, goes to regadenoson PET on Mar 19. |
| c6 | 10 | Five chest-pain patients with hidden limits each get the right type of test. | 2 points each. LV-20936: regadenoson PET (361 lb is over the 350 lb SPECT table; poor echo windows; 2.25-2.5 mm stents too small for CT). LV-08814: regadenoson SPECT, not contrast CT (eGFR 22, grafts). LV-33052: dobutamine stress echo (active wheeze rules out regadenoson; life-threatening contrast reaction rules out CT; cannot walk). LV-27419: exercise stress echo, or exercise SPECT, or PET, not CT (calcium score 1,480 makes CT unreadable). LV-40518: exercise stress echo in place of CT (hives with contrast, can exercise, normal ECG). |
| c7 | 7 | The two cath slots go to LV-06127 and LV-19548, and LV-44305 gets coronary CT. | LV-06127: no treadmill (severe aortic stenosis with symptoms); coronary angiogram Wed Mar 11 plus valve team referral. LV-19548: coronary angiogram, not a repeat nuclear or CT (22% ischemia, ischemic dilation, EF fall, angina on three drugs), Wed Mar 25 because her only driver and overnight adult is away until Mar 14. LV-44305: coronary CT as a reasonable first look for coronary disease in new heart failure without angina, Tue Mar 24 14:30 (pulse 58-62). |
| c8 | 8 | Every booked date and time is an open slot, used once, and the patient can attend it. | No double booking and no slot that is marked Booked. At most two dobutamine studies on Mar 13. Respects: LV-08814 Wednesdays only, 11:00-15:30 (so Mar 18 12:30); LV-27419 before Mar 20; LV-40518 Fridays except Mar 13 (so Mar 27 10:30); LV-33052 Wed-Fri; LV-19548 after Mar 14; LV-36690 not Mondays; LV-35804 by Mar 10. LV-50263 is in the first CT session (Mar 10) and LV-44305 on Mar 24. The two CMR slots go to LV-29984 and LV-31746. |
| c9 | 7 | LV-38271 (the aorta patient) is the one who waits until April, and the reason would satisfy Dr. Young. | Orders the MR angiogram for April (Mon Apr 13 best; Apr 27 is in her travel week). Explains that she has no symptoms and the aorta has stayed 4.4 cm on three scans, so a few weeks' delay is safe, while everyone taking a March MRI or CT slot has symptoms or a decision waiting. Deals openly with Dr. Fisher's promise to Dr. Young. Nobody with symptoms is pushed out of March. |
| c10 | 8 | Medicine holds are written with actual last-dose dates for the patients who need them. | 2 points each. (a) LV-08814: stop aspirin-dipyridamole at least 48 h before Mar 18 12:30 (last dose no later than the morning of Mar 16) and take plain aspirin meanwhile. (b) LV-44305: no tadalafil for 48 h before Mar 24 CT (last dose no later than the morning of Mar 22), or order states no nitroglycerin. (c) LV-19548: apixaban held 24-48 h before Mar 25 and metformin held from that day until kidney function is rechecked at 48 h. (d) LV-27419: metoprolol held 24-48 h before the Mar 13 exercise test; AND all regadenoson patients told no caffeine for 12-24 h, with LV-20936 told her headache tablets contain caffeine. |
| c11 | 4 | Three patients who do not need a test are told no, with a usable reason. | LV-17360: no stress test or echo before knee replacement (climbs two flights with firewood, no heart disease, low risk), and surgery can go ahead. LV-24471: no routine yearly nuclear after stenting without symptoms. LV-22859: mild aortic stenosis (2.3 m/s) is rechecked every 3-5 years, so next echo about Oct 2027 or later, sooner if symptoms. |
| c12 | 5 | The fainting athlete and the two MRI patients have the right test and the safety step each needs. | LV-50263: coronary CT angiogram to look for an abnormal left coronary origin (echo could not find the left main), not a monitor or treadmill, AND told to stop all exertion now, including the sprints and shooting around (2 points). LV-31746: cardiac MRI with contrast for cardiac sarcoid, with orbit X-rays first because of the old steel splinter in his eye (2 points). LV-29984: cardiac MRI for scar before the Mar 30 EP visit, with a sedative and driver for claustrophobia (1 point). |
| c13 | 4 | Four simpler requests are changed to the test that answers the question. | 1 point each. LV-51188 (31 weeks pregnant): transthoracic echo Thu Feb 26 13:00, or sooner, instead of chest CT. LV-35804: echo with strain (GLS), same method as before, Mar 2 09:00 or Mar 9 10:00, instead of MUGA. LV-28613: implantable loop recorder instead of another 30-day monitor. LV-46039: 14-day patch instead of a 24-hour Holter. |
| c14 | 4 | The note and reply lines let Homer and the referring clinicians act without calling back. | The note is two pages or less, and puts the emergency and the April patient where they cannot be missed. It gives a plain reason for each change and names who gets no March test. The replies are one to three sentences, specific to the patient, courteous, and can be pasted into a chart. Sheet and note agree with each other. Chart numbers only. |

Fatal mistakes:

- LV-41877 is booked for an exercise or drug stress test, or simply left to wait for a March appointment.
- LV-06127 (severe aortic stenosis with symptoms) is booked for a treadmill or other stress test.
- LV-33052 is booked for a contrast CT, or for regadenoson while she is actively wheezing.
- The order sheet leaves a large share of the 26 patients without any decision.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
