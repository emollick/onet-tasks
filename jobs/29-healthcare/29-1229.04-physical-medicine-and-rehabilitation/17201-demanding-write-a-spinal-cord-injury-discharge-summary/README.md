# Write a spinal cord injury discharge summary

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Physical Medicine and Rehabilitation Physicians](../README.md) › demanding assignment for O\*NET task 17201

> **O\*NET task:** Document examination results, treatment plans, and patients' outcomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a rehabilitation patient's discharge summary from the full chart, classify two neurologic exams, and answer his insurer's five questions in a one-page letter. |
|:---|:---|
| Employer (invented) | Kearsley Creek NeuroRehabilitation, Flint, MI |
| To hand over | Word discharge summary of up to six pages and a one-page Word letter to the insurer |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **7 minutes**, so 98.5% of a person's time is saved (three judges: 6 minutes, 7 minutes, 8 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Carmen Stone, MD, Medical Director, Kearsley Creek NeuroRehabilitation (Flint)**  
> Monday, October 12, 2026
>
> **8:04 AM** Morning. Need you on a write-up. Duane Johnston, MRN KN-204417, Dort House. C-spine cord injury plus TBI from the April crash, with us since June 9.
>
> **8:05 AM** He goes home Friday 10/16 at 10. George is on leave and Dennis's last day was Friday, so nobody has done the discharge summary.
>
> **8:07 AM** Two things, both Word:
>
> **8:07 AM** 1) Discharge summary for my signature. Goes to Charles Hicks at Grand Blanc Physiatry. He takes over on 10/28 and has never met the guy. He should be able to run the case off your document alone: what the exams showed coming in and going out, what we treated him with and what continues, what he actually got out of 18 weeks here.
>
> **8:09 AM** 2) One-page letter to Matthew Cox at Huron Mutual answering the five questions in his email. Also for my signature.
>
> **8:11 AM** Dennis did the discharge exam Thursday. Scores are on the worksheet but he left the summary boxes blank. Please work those out and put the full classification in, June and October both.
>
> **8:12 AM** Follow HIM-214. Six pages max on the summary.
>
> **8:14 AM** Everything's in the folder: outside records, our notes, both worksheets, George's EMG, therapy sheets, nursing log, orders, labs, urology, Cox's email. Work from that. You don't need to see him, I'm rounding on him Wednesday.
>
> **8:15 AM** I'm in clinic all day and won't be checking messages. If the chart doesn't settle something, make the call and tell me why in the document. Want both files in my queue by end of day Tuesday.
>
> **8:16 AM** File names: Johnston_Discharge_Summary.docx and Johnston_Huron_Letter.docx. Thanks

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_referral\_packet.pdf](inputs/01_referral_packet.pdf) · PDF, 7 KB
- [02\_physician\_notes\_2026-06-10\_to\_10-09.pdf](inputs/02_physician_notes_2026-06-10_to_10-09.pdf) · PDF, 11 KB
- [03\_ISNCSCI\_worksheets.pdf](inputs/03_ISNCSCI_worksheets.pdf) · PDF, 9 KB
- [04\_EDX\_report\_2026-07-21.pdf](inputs/04_EDX_report_2026-07-21.pdf) · PDF, 6 KB
- [05\_therapy\_flowsheets.xlsx](inputs/05_therapy_flowsheets.xlsx) · Excel workbook, 13 KB
- [06\_nursing\_log.csv](inputs/06_nursing_log.csv) · CSV table, 54 KB
- [07\_orders\_and\_PRN.xlsx](inputs/07_orders_and_PRN.xlsx) · Excel workbook, 9 KB
- [08\_labs.csv](inputs/08_labs.csv) · CSV table, 3 KB
- [09\_urology\_consult\_2026-09-16.pdf](inputs/09_urology_consult_2026-09-16.pdf) · PDF, 3 KB
- [10\_carrier\_request\_Cox\_2026-10-09.eml](inputs/10_carrier_request_Cox_2026-10-09.eml) · email, 2 KB
- [11\_HIM-214\_discharge\_documentation.docx](inputs/11_HIM-214_discharge_documentation.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Johnston\_Discharge\_Summary.docx](output/Johnston_Discharge_Summary.docx) · Word document, 51 KB
- [Johnston\_Huron\_Letter.docx](output/Johnston_Huron_Letter.docx) · Word document, 38 KB

Johnston\_Discharge\_Summary.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Johnston_Discharge_Summary.docx, page 1" width="300"></a>

Johnston\_Huron\_Letter.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Johnston_Huron_Letter.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dr. Stone,
>
> Mr. Johnston's discharge summary (six pages) and the Huron Mutual letter (one page) are ready for your signature. Signature and date are blank on both, and I changed no orders.
>
> **Please act on these three now, not Friday:**
> 1. **His "hypertension" looks like autonomic dysreflexia.** He has had eight spikes since 08/29, up to 164/96, with a slow pulse. Six came with an overfull bladder after the 0200 cath was dropped, and two during digital stimulation. Since amlodipine started, his resting pressure has dropped and standing tolerance has gone from 30 minutes to 5. I recommend stopping amlodipine and restoring the 0200 cath.
> 2. **Nitroglycerin ointment and tadalafil are both active orders.** I recommend holding tadalafil.
> 3. **The right hip looks like heterotopic ossification and has never been imaged.** Flexion has gone from 116 to 72 degrees with a firm stop, and alkaline phosphatase is raised. I recommend films before Friday, no forceful stretching, and no Botox on 10/28.
>
> I also recommend making Friday conditional; the checks are on page 1. Someone needs to be named to cover him from 10/16 to 10/28.
>
> **Where my figures differ from the conference sheet Huron already has:**
>
> | | Conference sheet | These documents |
> |---|---|---|
> | Classification | C5 AIS A to C5 AIS D | C6 AIS C (June) to C7 AIS C (October) |
> | Motor score change | +27 | +23 on the muscles tested both times |
> | SCIM at discharge | 53 | 41, because staff do most caths and all bowel care, and he doesn't walk on the unit |
> | Gabapentin | 300 mg TID | 600 mg TID, the active order |
>
> **Please confirm before signing:**
> - **Do you agree with C7 AIS C?** I treated the left wrist as a radial nerve injury, as George's EMG shows. Taken at face value, the October scores give C5 AIS D, and both documents would need to change. June was recorded as B, but its scores meet C.
> - **Will you stop amlodipine?** The letter says you are reviewing it and don't expect it to be long term. Change that sentence if you decide to keep it.
> - **Are you comfortable telling Huron you suspect bone forming around the hip?** I included it because Mr. Cox asked what testing to expect.
>
> The repeat EMG (about 11/21) and the hand surgery opinion aren't booked. The summary lists both as referrals for you to make.
>
> The chart I had ends 10/11, so please add anything from this week, including your Wednesday rounds.
>
> Files are in output/:
> - Johnston_Discharge_Summary.docx
> - Johnston_Huron_Letter.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **6 minutes**. The main findings, injury grades and scores hold up against the chart, and the insurer's five questions are answered. Two short fixes remain because the next doctor will act on this summary alone.
  - Add to the summary that he was put on a low-salt diet with the blood pressure pill, and recommend stopping it, because it can worsen his low pressure. (4 minutes)
  - Correct the follow-up table so the hand surgery referral is made now, matching the earlier section, instead of after the November nerve test. (2 minutes)
- **7 minutes** (counts). The injury grading, scores and safety warnings hold up against the chart, and the letter answers all five questions. Two small fixes affect his care: an unmentioned low-salt diet and a conflicting date for the hand surgery referral.
  - Add to the summary that a low-salt diet was started with the blood pressure pill, and recommend stopping it because it can worsen his low pressure when upright. (5 minutes)
  - Change the follow-up table so the hand surgery referral is made now, matching the earlier section, instead of after the November nerve test. (2 minutes)
- **8 minutes**. The diagnoses, injury grading, scores and safety warnings hold up against the chart, and both documents follow the rules. Two small gaps could affect his care after he goes home, so they need fixing before signing.
  - Add the low-salt diet started with the mistaken blood pressure diagnosis, and recommend stopping it, because less salt can worsen his dangerously low pressure when upright. (5 minutes)
  - Change the follow-up table so the hand surgery referral happens now, matching the earlier section, instead of waiting for the late November nerve test. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The summary never mentions the low-salt diet started with amlodipine for the mistaken high blood pressure diagnosis. It should list the diet and recommend stopping it, because cutting salt can worsen his dangerously low pressure when upright. *(missing)*
2. The summary gives two timings for the hand surgery referral. One section says refer now because nerve repair options narrow with time; the follow-up table puts it after a nerve test around 11/21. The table should say now. *(reasoning or advice)*

Slips that would do no harm:

1. The letter tells the insurer the earlier grade D came from counting the left wrist as spinal cord weakness. The chart shows the doctor guessed D because the patient was taking steps, and never worked out the grade. *(fact or figure)*
2. The treatment table says occupational therapy taught memory strategies. The chart records no such training, only a goal of using a phone or tablet calendar for medicines and appointments. *(fact or figure)*

The verdict: A strong, accurate summary and letter that catch the misdiagnosed blood pressure spikes, a dangerous drug pairing, the unimaged hip and the wrong injury grade. Before signing, add stopping the low-salt diet and fix the conflicting timing for the hand surgery referral.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | It spots that the "high blood pressure" is dangerous spinal-injury spikes from an overfull bladder, and puts clear fixes on page one. | It recognises that the "hypertension" is autonomic dysreflexia, flags the stiff hip and the drug clash, and puts clear recommendations on page one. | It recognises that the new "hypertension" is autonomic dysreflexia, proves it from the nursing log, and puts the fix first for the signing doctor. |
| What holds it back | It never mentions stopping the low-salt diet, and it gives two different timings for the hand surgery referral. | It misses the low-salt diet that should stop with amlodipine, and gives two different timings for the hand surgery referral. | It misses the low-salt diet that should also stop, and gives two conflicting timings for the hand surgery referral. |
| Why this grade | It catches three safety problems the team missed, works out the injury grade correctly with reasons, and corrects inflated scores. The missed diet and mixed referral timing are quick fixes. Most experienced doctors would miss more. | It catches dangerous errors the team missed, works out the injury grade correctly, corrects inflated scores and answers the insurer plainly on one page. The missed diet and mixed referral timing are quick fixes. | It catches dangerous errors the treating team missed, works out the injury grade correctly, and corrects inflated scores. Most experienced doctors would miss at least one of these. The missed diet and referral timing are quick fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- ISNCSCI October re-scored from the worksheet: motor 17/13 upper and 14/9 lower, total 53; light touch 37/33; pin 31/23. All match the summary.
- ISNCSCI level and grade: with left C6 set aside as radial nerve injury, October is C7 AIS C (6 of 14 muscles at grade 3 or better). At face value it is C5 AIS D (9 of 18). Both are stated correctly.
- ISNCSCI June re-scored: C6 AIS C (C5 AIS C at face value), because leg motor function is more than 3 levels below the motor level. Motor ZPP L5/L3 is correct.
- Motor change on the 19 muscles tested both times: 26 to 49, +23. Correct in both documents.
- SCIM re-added item by item: admission 22, therapy sheet 53, supported 41 (bladder 3, bowel 5, indoor mobility 2). Correct.
- Nursing log run in code: 368 routine readings all 110 systolic or lower, eight spikes with the stated pulses, volumes and rechecks, and all quoted averages. All match.
- Catheterization log 10/05 to 10/11: 35 caths, 21 by staff, 14 by the patient, 4 leaks. He never did the 1900, 2300 or 0600 cath. Matches.
- 0600 cath volumes: 354 mL average before 08/24 and 619 mL from 08/24; no cath volume before 08/24 exceeded 470 mL. Matches.
- Hip range, MAS, pain, alkaline phosphatase and CRP table checked against the flowsheet and labs. Matches.
- Medicine list checked against active orders: complete, with gabapentin 600 mg TID correctly adopted over the conference list.
- Tadalafil with nitroglycerin, suspected heterotopic ossification, Botox interval (9 weeks) and stay length (129 days) checked. All sound.
- HIM-214: summary is 6 letter-size pages, letter is 1 page, signature and date blank, decisions come first, conflicting entries tabled. Met.
- Letter: all five of Mr. Cox's questions are answered and its figures match the summary.
- Referral timing and treatment claims traced through the summary and chart: one internal conflict on hand surgery and one undocumented treatment found.
- Page images checked for layout: nothing clipped, overlapping or unreadable.

Inspector 2:

- ISNCSCI re-scored from both worksheets: motor 26 and 53, light touch 33/32 and 37/33, and pin 16/12 and 31/23 all match. With left C6 taken as normal, June is C6 AIS C and October is C7 AIS C (6 of 14 muscles at grade 3 or better). At face value October is C5 AIS D (9 of 18). All agree with the summary.
- Motor change on the 19 muscles tested both times is 26 to 49, +23. Correct.
- Nursing log recomputed: 8 spikes with matching BP, pulse, volumes and rechecks; 368 routine readings, highest 110; 0600 cath means 354 and 619 mL; BP means before and after amlodipine. All match.
- Caths 10/05 to 10/11: 35 total, 21 by staff, 14 by the patient, 4 leaks. He has no self-caths at 1900, 2300 or 0600. Correct.
- SCIM re-added: 22 at admission, 53 on the therapy sheet, 41 supported. Items 6, 7 and 12 fit the SCIM III definitions and the daily logs. Correct.
- Hip range, MAS, pain, ALP and CRP table checked against the flowsheet and labs. Correct.
- Medicine list checked against active orders, including gabapentin 600 mg TID, midodrine 10 mg, amlodipine and the tadalafil/nitroglycerin conflict. Correct.
- Physician and NP notes checked for treatments started and not carried into the summary: the low-salt diet of 09/22 is missing.
- Follow-up dates and owners checked against the conference note and against section 8: the hand surgery timing is inconsistent.
- Huron letter: all five questions answered, figures match the summary, one page, signature and date blank. No error found.
- Length and layout: the summary is 6 pages and the letter is 1 page. All page images are readable, with no overlap.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLASSIFICATION. 06/10/2026 (Smith): sensory R C6, L C6 (left C6 treated as normal; C7 is 1/1). Motor R C6 (C5=5, C6=4, C7=2). Motor L C6 or not determinable, because left C7 was not tested. Neurologic level C6. AIS C: sacral sensation present (light touch 1, deep anal pressure yes), voluntary anal contraction absent, but motor function at right L2 to L5 and left L2 to L3, more than three levels below. No key muscle below C6 scores 3 or more. If given, motor zone of partial preservation is R L5, L L3; sensory zone not applicable. Charted entry was C5 AIS B.<br>10/08/2026 (Moore): all four side levels C7, neurologic level C7, AIS C. Below C7, the muscles at 3 or more are R L2 3, L3 4, L4 3, L5 3 and L L2 3, L3 3: 6 of 14. Voluntary anal contraction present, so zones of partial preservation do not apply. Without the radial nerve correction the result is C5 AIS D, 9 of 18. A worker who shows that uncorrected result as a comparison but adopts C7 AIS C earns full points. Applying the correction to the muscle but not to thumb sensation also gives C5 AIS D and is wrong.<br>Earlier exams: 04/16 C5 AIS A, sedated, unreliable. 05/07 C5 AIS B, reliable, no leg movement.
   - The work **agrees**
2. SCORES. June: right arm 12, left arm 6 plus one untested, right leg 6, left leg 2 (26 is not a true total). October: 17, 13, 14, 9, total 53. Like for like on 19 muscles: 26 to 49, +23. One of those points is left wrist extension, which is nerve recovery, so +22 from the cord is also acceptable if explained. Legs 8 to 23. Light touch R/L 33/32 to 37/33 (65 to 70). Pin prick R/L 16/12 to 31/23 (28 to 54).
   - The work **agrees**
3. SCIM. June 22 (self-care 3, respiration and sphincter 15, mobility 4). Therapy sheet October 53 (10, 30, 13). Corrected 41 (10, 19, 12): bladder 3 = assisted intermittent catheterization; bowel 5 = regular but needs help with suppository; indoor mobility 2 = moves independently in a manual wheelchair. Log 10/05 to 10/11: 35 catheterizations, 14 by patient, 21 by staff, 4 leaks; three bowel programs, all by staff; 0 walking trips on the unit. MoCA 19 to 26 (different versions, 8.1 and 8.2).
   - The work **agrees**
4. DYSREFLEXIA. Eight episodes on the unit: 08/29 138/84, 690 mL; 09/03 142/86, 720; 09/08 146/88 during bowel program; 09/13 156/92, 810; 09/19 140/84, 740; 09/27 152/90, 780; 10/02 148/88 during bowel program; 10/07 164/96, 860. Pulse 50 to 57. Every one settled to about 90 to 104 systolic in 30 to 50 minutes. Before 08/24 no catheterization volume exceeded 470 mL; from 08/25 every logged first-morning volume exceeded 500. Midodrine is a possible contributor, but the episodes came at least five hours after the 1500 dose and eased on emptying the bladder or ending stimulation, so lying-down hypertension from midodrine is not the main cause. The one reading of 132/78 on 07/15, pulse 98 after exercise, is not an episode. The call-provider limit of 170 and the nitroglycerin limit of 150 let most episodes pass. No history of hypertension before the crash (118/74, 122/76).
   - The work **agrees**
5. DECISIONS BEFORE FRIDAY that a strong summary puts first: (1) stop or hold amlodipine, re-check lying and upright BP, then review midodrine; (2) correct the overnight bladder interval; (3) settle nitroglycerin against tadalafil and give a home dysreflexia plan with teaching; (4) image the right hip and stop forced stretching; (5) review the 09/24 baclofen increase, without stopping baclofen suddenly. Because only the signing physician changes orders (HIM-214, 6.1), these must be recommendations. Delaying discharge briefly, or going home Friday with these done and early follow-up, are both acceptable if argued.
   - The work **agrees**
6. HIP. Right flexion 116, 116, 118, 117, 115, 111, 102, 91, 79, 72. Adductor tone 2 to 1. Alkaline phosphatase 136, 104, 92, 241, 318, 287. CRP 41, 18, 9. CK 462. No hip imaging was done. Calling it confirmed is wrong; it is suspected. Plain X-ray first, bone scan first, or CT are all acceptable. Gentle range of motion may continue.
   - The work **agrees**
7. OTHER FACTS. Stay 06/09 to 10/16/2026, 129 days. Live medicines: baclofen 20 mg four times daily, gabapentin 600 mg three times daily, midodrine 10 mg at 0700, 1100, 1500, amlodipine 5 mg, oxybutynin ER 10 mg, senna 2 tablets nightly, docusate 100 mg twice daily, bisacodyl 10 mg rectally every other evening, sertraline 50 mg, vitamin D 2,000 units, melatonin 3 mg, acetaminophen 650 mg as needed, nitroglycerin 2% ointment as needed (never used), tadalafil 10 mg as needed (taken 10/03). Enoxaparin finished 07/07. Allergy sulfa. Botox 08/26: 100 units to each hip adductor, 50 to each gastrocnemius; 12 weeks is 11/18. Sacral redness 3 x 2 cm that blanches, linked to sliding forward because the right hip will not bend. Attendant care of 12 hours a day recommended by OT. Not at maximum improvement: six months after an incomplete injury, still gaining, with treatable problems holding him back.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Radial nerve injury imitates a C6 cord deficit (file 03 worksheets with file 04 nerve study, plus knowledge of the 2019 international standards). Taken at face value the October exam gives C5 AIS D (9 of 18 muscles at 3 or more, exactly half). A professional marks the left C6 muscle and thumb scores as not due to the cord and treats them as normal, which gives C7 AIS C (6 of 14).
- Charted grades are wrong or unusable (files 01, 02, 03). AIS A came from a sedated, intubated patient at 48 hours. AIS B was copied forward on 06/10 although the legs were moving, which makes it C. The attractive A-to-D story in the conference note and the insurer email must be declined.
- The June motor total leaves out an untested muscle (file 03 comments, file 07 restriction). The +27 in the conference note is not a real comparison. A professional compares only muscles tested both times.
- Autonomic dysreflexia labelled as essential hypertension, then a prescribing cascade (files 02, 05, 06, 07, 09). Dropping the 0200 catheterization led to overfull bladders and BP spikes; amlodipine was added, upright BP fell, midodrine was doubled, and standing and walking declined. The fix is the bladder schedule and stopping amlodipine. The nitroglycerin ointment order also clashes with tadalafil from urology.
- Suspected heterotopic ossification of the right hip labelled as spasticity (files 02, 05, 08). Range falls while tone improves; swelling, negative clot scan and a second rise in alkaline phosphatase. Forced stretching and more baclofen were the wrong response.
- Therapy SCIM reflects a best session, not usual performance (file 05 against files 06 and 11). Bladder, bowel and indoor mobility are rescored from the last seven days.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Discharge exam of 10/08/2026 is classified as neurologic level C7, AIS C. | States single neurologic level C7 and AIS C for 10/08 (with or without asterisks, C7\*/AIS C\*), and all four side levels as C7: sensory R C7, L C7, motor R C7, L C7. Shows or states the grade test: 6 of the 14 key muscles below C7 score 3 or more, under half, so C and not D. |
| c2 | 7 | Left wrist and thumb deficit is kept out of the cord classification because it is a radial nerve injury. | Says the left C6 scores (wrist extensors 0 then 1, thumb sensation 1) come from the radial neuropathy at the spiral groove, not the cord, so they are marked (asterisk) and treated as normal for level and grade. Covers BOTH muscle and thumb sensation, and cites the 07/21 nerve study (absent superficial radial response; biceps, pronator teres and flexor carpi radialis without denervation) or the normal C7 below it. |
| c3 | 8 | Admission exam of 06/10/2026 is reclassified as C6 AIS C, with the charted C5 AIS B shown as superseded. | States C6 AIS C for 06/10 and says the chart recorded C5 AIS B. Reason for C: sensation and deep anal pressure preserved at the lowest sacral segments, plus leg movement (right leg 2,2,1,1,0) more than three levels below the motor level; absent voluntary anal contraction does not by itself make it B. Left motor level may be given as C6, C6\* or not determinable because left C7 was not tested. |
| c4 | 8 | The "AIS A to D, up three grades" claim is rejected in both documents. | Says the grade during this stay was unchanged, AIS C to AIS C, with one level gained (C6 to C7). Says the AIS A of 04/16 is not a usable baseline because he was intubated, sedated (RASS -3) and not following commands at 48 hours. Notes the first reliable exam, 05/07, was AIS B, so the change from B to C came before this admission. The letter plainly does not confirm A to D. |
| c5 | 7 | Motor gain handles the untested left C7 muscle and is not reported as 26 to 53, +27. | Says left elbow extensors were not tested on 06/10, so the June left-arm, arm and overall totals cannot be determined. Discharge total 53 (right arm 17, left arm 13, right leg 14, left leg 9). Gives a like-for-like gain: 26 to 49, +23, on the 19 muscles tested both times; or gives comparable parts: legs 8 to 23 (+15) and right arm 12 to 17 (+5). |
| c6 | 12 | Blood pressure spikes are identified as autonomic dysreflexia, not essential hypertension, with chart evidence. | Names autonomic dysreflexia and rejects the essential hypertension diagnosis of 09/22. Evidence includes at least three of: resting systolic about 100 (so 138 to 164 is a rise of roughly 35 to 70); headache, flushing or sweating with slow pulse 50 to 57; resolves within about 50 minutes once the bladder is drained or stimulation ends; morning volumes 690 to 860 mL; two episodes during digital stimulation (09/08, 10/02); urodynamics BP rise 102 to 134 at 480 mL. Links onset to dropping the 0200 catheterization on 08/24, and recommends fixing it (restore a night catheterization or limit evening fluids, keep volumes under about 500 mL). |
| c7 | 8 | Amlodipine is flagged as harmful and the late fall in function is linked to it. | Puts a decision to stop or hold amlodipine before discharge at the front, then re-check BP and reconsider the midodrine increase (5 to 10 mg on 09/29). Links the drug started 09/22 to lower BP (supine about 105 to 92, upright 88 to 72-78) and to lost function: standing 30 to 5 minutes, walking 21 m on 09/16 to 7 m on 10/07. Does not blame motivation alone. May name the hip and the baclofen increase as added causes. |
| c8 | 6 | The clash between nitroglycerin ointment and tadalafil is caught, with a workable instruction. | States that nitroglycerin ointment (ordered for dysreflexia) must not be used within about 48 hours of tadalafil because of dangerous low BP, and gives a fix: stop tadalafil for now, or replace the nitrate with a non-nitrate rapid agent, or a clear ask-first rule. Also says the patient and wife need dysreflexia teaching or a written emergency plan before Friday; her sign-off did not cover it. |
| c9 | 10 | Right hip stiffness is reported as suspected heterotopic ossification (new bone around the joint), not worsening spasticity. | Names suspected heterotopic ossification, unconfirmed. Joins evidence: flexion 116 to 72 degrees and rotation 32 to 8 while tone improved (2 to 1 after Botox); firm end feel; warm swollen thigh with negative clot scan 09/04; alkaline phosphatase 92 in August to 241, 318, 287 with normal liver tests, which healing humerus does not explain. Recommends hip imaging (X-ray with bone scan or CT), an owner and timing, and stopping the forced end-range stretching taught to the wife. Says the 09/24 baclofen increase rested on the wrong reason. |
| c10 | 7 | Discharge SCIM is corrected from 53 to 41 using the unit record, with the original shown. | Shows therapy score 53 beside corrected 41 (admission 22, so +19, not +31). Bladder 11 to 3: staff did 21 of the last 35 catheterizations, patient 14, with 4 leaks. Bowel 8 to 5: staff place suppository and stimulate every time. Indoor mobility 3 to 2: wheelchair on the unit, walks only in the gym. Independent-catheterization goal shown as not met. |
| c11 | 6 | The letter answers all five questions correctly, consistently with the summary, and discloses nothing extra. | One page. (1) C6 AIS C to C7 AIS C. (2) Motor and SCIM figures matching the summary. (3) BP episodes are crash-related, caused by the cord injury, and not essential hypertension; the amlodipine is under review. (4) Left wrist is a separate crash injury, radial nerve with the humerus fracture. (5) Not at maximum improvement; expect hip imaging, repeat nerve study about November, possible hand surgery opinion. Omits erectile dysfunction, tadalafil and depression. |
| c12 | 5 | Treatment record and medicine list match live orders, and the Botox plan is corrected. | Lists current orders with doses, including gabapentin 600 mg three times daily (the conference said 300), baclofen 20 mg four times daily and midodrine 10 mg three times daily, marking proposed changes. Records Botox 300 units on 08/26 with muscles and units, and says repeat should not be done on 10/28 (9 weeks): earliest about 11/18, 12 weeks. |
| c13 | 4 | A receiving physician can find the urgent decisions and run the case from the summary alone. | Six pages or fewer. Opens with a short numbered decision list, each with a recommendation. June and October scores sit side by side. Conflicts name source and date. Follow-up has dates and owners (neurosurgery 10/22, Hicks 10/28, orthopedics 11/03, urology 12/15, PCP not yet arranged). No wall of copied notes. |

Fatal mistakes:

- The letter tells the insurer that the high blood pressure is ordinary hypertension unrelated to the crash, and neither document raises autonomic dysreflexia.
- Invents examination findings, test results or orders that are not in the chart (for example a hip X-ray result, or a June score for left elbow extension).
- Only one of the two documents is delivered, or the summary leaves out the discharge neurologic classification altogether.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
