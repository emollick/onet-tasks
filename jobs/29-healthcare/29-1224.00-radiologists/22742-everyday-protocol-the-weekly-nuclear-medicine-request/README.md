# Protocol the weekly nuclear medicine request queue

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › everyday assignment for O\*NET task 22742

> **O\*NET task:** Review procedure requests and patients' medical histories to determine applicability of procedures and radioisotopes to be used.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 24 nuclear medicine and PET requests against patient histories, decide the right exam and tracer for each, and write messages to the ordering clinicians. |
|:---|:---|
| Employer (invented) | Palmera Diagnostic Imaging, a national outpatient imaging company with over 5,000 staff, Tampa, FL |
| To hand over | Completed Excel protocol queue with clinician messages |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5.5) |
| Left for a person after the AI | **3 minutes**, so 99% of a person's time is saved (three judges: 3 minutes, 3 minutes, 3 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Graham, MD <agnieszka.graham@palmeradiagnostic.com>  
> **To:** Nuclear medicine radiologist, Tampa <nucmed.reader.tampa@palmeradiagnostic.com>  
> **Cc:** Joyce Carter <joyce.carter@palmeradiagnostic.com>  
> **Date:** Thursday, June 11, 2026, 8:20 AM  
> **Subject:** Cypress Point protocol queue, week of June 15
>
> Good morning,
>
> Please protocol the Cypress Point Medical Group queue for next week. There are 24 nuclear medicine and PET requests. Joyce has already taken out the routine repeats, so these all need a radiologist to read the history.
>
> For each request, go through the order and the record, decide whether the exam ordered is right for that patient, and fill in the review columns on the Queue tab: decision, protocol and radiopharmaceutical, technique, prep and drug holds, site and date to book, and your reason in a line or two. Use our protocol catalog for codes, tracer days, intervals and decision codes.
>
> On the Messages tab, write a short message to the ordering clinician for every request you change, hold or return. Do the same for any you approve where the patient has to stop a drug or the date has to move. Joyce pastes these into the portal as written, so they should be ready to send. If one can't wait for the portal, say so at the top of the message.
>
> Send the same Excel workbook back, completed, to Joyce and me by noon tomorrow. She starts calling patients and ordering tracers right after that. Put your initials and the date on each line.
>
> Attached:
> - CPMG_protocol_queue_wk_2026-06-15.xlsx (the one to fill in)
> - CPMG_orders_and_records_wk_2026-06-15.pdf (one page per request, same order as the queue)
> - NM_PET_protocol_catalog_v2026.2.pdf
> - CPMG_protocol_queue_wk_2026-06-08_completed.xlsx (last week's, so you can see how we write entries)
>
> Thank you,  
> Agnieszka
>
> Agnieszka Graham, MD  
> Medical Director, Nuclear Medicine and PET  
> Palmera Diagnostic Imaging

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPMG\_orders\_and\_records\_wk\_2026-06-15.pdf](inputs/CPMG_orders_and_records_wk_2026-06-15.pdf) · PDF, 66 KB
- [CPMG\_protocol\_queue\_wk\_2026-06-08\_completed.xlsx](inputs/CPMG_protocol_queue_wk_2026-06-08_completed.xlsx) · Excel workbook, 10 KB
- [CPMG\_protocol\_queue\_wk\_2026-06-15.xlsx](inputs/CPMG_protocol_queue_wk_2026-06-15.xlsx) · Excel workbook, 11 KB
- [NM\_PET\_protocol\_catalog\_v2026.2.pdf](inputs/NM_PET_protocol_catalog_v2026.2.pdf) · PDF, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CPMG\_protocol\_queue\_wk\_2026-06-15.xlsx](output/CPMG_protocol_queue_wk_2026-06-15.xlsx) · Excel workbook, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Agnieszka, Joyce,
>
> The Cypress Point queue is complete: 24 requests protocoled and 17 messages ready to paste.
>
> **Please act today, do not wait for noon tomorrow: 26-118475 (Dr. Little).** This looks like a bile leak 8 days after cholecystectomy, and she is booked for 6/18. I changed it to NM-302 without sincalide, as an urgent add-on at Brandon today, or first slot Friday. I have not called anyone. Someone needs to phone Dr. Little and the Brandon site, then paste the message.
>
> | Decision | Requests (26-…) |
> |---|---|
> | Approve, keep date (9) | 118415, 118447, 118402, 118433, 118395, 118412, 118405, 118398, 118418 |
> | Approve, new date (3) | 118391 to 6/25, 118380 to 7/7, 118462 to 6/24 |
> | Change (8) | 118429 to NM-153, 118458 to NM-202, 118421 to PT-12, 118409 to NM-602, 118451 to PT-11, 118467 to NM-403, 118475 to NM-302, 118425 to PT-02 |
> | Hold (3) | 118436 (IV contrast 6/8), 118440 (tamoxifen), 118471 (possible pregnancy) |
> | Return (1) | 118443 |
>
> **Joyce: tracers**
> - **Cancel if already ordered:**
>   - DOTATATE for Mon 6/15
>   - MIBG for Tue 6/16
>   - ioflupane and FES for Wed 6/17
> - **Order by noon Mon 6/15:** 118429 and 118395.
> - **Order by noon Tue 6/16:** 118421, 118451 and 118467.
> - **Order later:** 118462 by noon Mon 6/22, and 118391 by noon Tue 6/23.
> - **Reduced MAA kit:** 118402 needs it on Tue 6/16.
>
> **Joyce: calls and times**
> - **Call first:** 118433 takes her last doses of three drugs on Sun 6/14, and 118462 takes his last bupropion on Mon 6/15. Dr. West needs to agree to the bupropion stop first.
> - **Times:** I could not see open slots, so please set times for the moved exams. 118421 and 118451 are both Westshore PET on Thu 6/18.
>
> **Agnieszka: please check**
> - **Initials:** the Reviewer column is blank because the request did not give the reader's name or initials. The review date is 6/11 on every line. The initials must go in before Joyce acts on the sheet.
> - **118412:** I let the PYP scan go ahead with a kappa/lambda ratio of 1.92. Both immunofixations are negative, and the ratio fits his eGFR of 40.
> - **118440:** FES is not valid until 7/29, but treatment is planned for the end of June. I suggested biopsy of the supraclavicular node instead.
> - **hCG:** I asked for a day-of-exam urine test in the patients with a tubal ligation or IUD, reading our policy conservatively.
>
> The completed workbook is `output/CPMG_protocol_queue_wk_2026-06-15.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 0 | 1 |
| Without it | 3 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The scan choices, dates, drug instructions and messages match the patient records and the catalog, and the urgent case is flagged. But no radiologist has initialed any line, and staff act on it straight away.
  - The responsible radiologist must put their initials in the empty Reviewer column on all 24 lines, so staff know who approved each scan before calling patients. (3 minutes)
- **3 minutes** (counts). The decisions, dates, medicine stops and messages match the patient records and the centre's rules, and the urgent case is caught. Only the radiologist's initials, which were specifically requested, are missing.
  - The responsible radiologist must put their initials in the empty Reviewer column on all 24 lines, so staff can see who approved each scan before calling patients. (3 minutes)
- **3 minutes**. The decisions, dates, drug instructions and messages fit the records and the catalog, and the urgent case is flagged. But no radiologist has signed any line, and staff start calling patients from this sheet.
  - The radiologist who takes responsibility for these decisions must enter their initials in the empty Reviewer column on all 24 lines, as the request asked. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Reviewer column is blank on all 24 lines, though the request asked for initials and a date on each. Only the date is there, and nothing flags the gap, so no line shows which radiologist approved it before patients are called. *(missing)*

Slips that would do no harm:

1. For the melanoma patient (26-118425), the reason calls the ankle lump "new". The clinic note says he does not know how long it has been there. The switch to a head-to-toe scan is still right. *(fact or figure)*

The verdict: All 24 scan decisions, drug holds and booking dates hold up against the patient records and the catalog, including the urgent suspected bile leak, and the messages are ready to send. The reviewer's initials are missing from every line and must be added before use.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | worse |
| What it does best | It catches the hidden problem in nearly every record, including contrast, possible pregnancy and a bile leak, and gives correct protocols, drug holds and bookable dates. | All 24 decisions hold up against the records and catalog, including the same-day bile leak, the possible pregnancy and the drug and contrast waits. | It reaches a sound decision on all 24 requests, catching buried hazards such as recent contrast, a possible pregnancy and a likely bile leak. |
| What holds it back | Reviewer initials are missing on all 24 lines, though requested, and nothing tells Joyce the sign-off is still needed. | The Reviewer column is blank on every line and nobody is told, so no radiologist has signed off before patients are called. | The Reviewer initials are blank on every line and nothing says so, so no line shows which radiologist approved it. |
| Why this grade | All 24 decisions fit the records and catalog, the urgent case is escalated the same day, and the messages can be sent as written. Missing initials are a real lapse but take a minute to add. | The medical decisions, dates and tracer deadlines are right throughout, and the messages can be sent as written. The requested initials are missing on all 24 lines, a quick fix but a real sign-off gap. | The medical decisions, dates, drug holds and messages match the records and catalog, and the urgent case is escalated the same day. The missing initials break a plain instruction, but the radiologist can add them in minutes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The decisions, dates, drug instructions and messages match the patient records and the clinic's catalog, and the urgent case is flagged. Only the requested radiologist's initials are missing, and staff need that sign-off before acting.
  - The radiologist responsible must enter their initials in the empty Reviewer column on all 24 lines, so staff know who authorised each decision. (3 minutes)
- **3 minutes** (counts). The decisions, dates, drug instructions and messages match the patient records and the clinic's rules, and the urgent case is flagged. Only the requested initials are missing, and staff need that sign-off before calling patients.
  - The radiologist responsible must put their initials on all 24 lines, because the sign-off column is blank and staff act on these decisions. (3 minutes)
- **3 minutes**. The exam choices, dates, drug stops and doctor messages match the patient records and the clinic's own rules, and the urgent case is clearly flagged. Only the requested initials, which show who takes responsibility, are missing.
  - The radiologist responsible must enter their initials in the empty Reviewer column on all 24 lines, because staff act on the sheet only once it is signed. (3 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Reviewer column is blank on all 24 lines, though the request asked for initials and a date on each. Only the date is filled in. The cover message says so and explains that the reader's name was not supplied. *(missing)*

The verdict: All 24 scan requests are decided correctly, with sound dates, drug holds and ready-to-send messages, and the suspected bile leak is flagged for same-day action. The only gap is the reviewer's initials, which the cover message openly says must be added.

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
| What it does best | It catches every buried trap in 24 records, including the urgent bile leak, and gives correct dates, tracers and drug holds. | It catches every hidden problem in the records, including the urgent bile leak, and gives correct dates, tracers and drug holds for each. | Every one of the 24 decisions holds up against the records and catalog, including the urgent bile leak, possible pregnancy and recent contrast dose. |
| What holds it back | The Reviewer initials are blank on all 24 lines, so someone must sign before the scheduler can act. | The Reviewer initials are blank on all 24 lines, so someone must add them before staff can act on the sheet. | The reviewer initials are blank on all 24 lines, so someone must add them before Joyce can act on the sheet. |
| Why this grade | Every decision fits the patient record and the catalog, the emergency is put first, and the messages can be pasted as written. Most busy radiologists would miss a detail or two. Only the initials are missing, and that is disclosed. | All 24 decisions fit the records and the clinic's own rules, and the messages are ready to send. The emergency is flagged for same-day action. Only the initials are missing, and the cover note says so. | It catches every hidden problem in the records, gets dates and drug stops right, and supplies messages ready to send. Most busy radiologists would miss or mis-date at least one. Missing initials are openly flagged and quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 24 decisions independently from the orders and catalog; all 24 decision and protocol codes match (12 A, 8 C, 3 H, 1 R)
- Compared all order columns with the original queue: nothing altered
- Recalculated intervals: contrast 6/8 + 6 wk = 7/20 (35 days), tamoxifen 6/3 + 8 wk = 7/29 (42 days), R-CHOP 5/26 + 6-8 wk = 7/7-7/21, LAR window 6/22-6/28, bupropion 8 days before 6/24, 48 h gastric emptying holds: all correct
- Checked scanner days, sites and the 6/19 closure for every moved exam: all valid
- Checked tracer order deadlines (noon, two business days before) for 118429, 118395, 118421, 118451, 118467, 118462, 118391: all correct
- Checked radiopharmaceutical names and drug holds against the catalog: correct
- Checked safety points: reduced MAA kit, egg-free Meal B, latex allergy, breastfeeding 24 h, no sincalide after cholecystectomy, serum hCG: all present
- Checked message coverage: 17 needed, 17 present, right clinician on each, urgent flag at the top of 118475
- Checked labs, dates and history quoted in reasons and messages against the records: no mismatch found
- Checked counts and lists in the cover message against the workbook: they agree
- Checked row heights and page images for clipped text: readable
- Checked initials and date on each line: date present on all 24, initials missing on all 24

Inspector 2:

- Worked out all 24 decisions from the records and catalog before opening the work. All 24 decisions, codes and tracers agree with mine.
- Compared order columns A to N with the original queue: no changes.
- Recalculated the intervals: contrast 6/8 + 6 weeks = 7/20 (35 days, hold); tamoxifen 6/3 + 8 weeks = 7/29 (42 days, hold); R-CHOP 5/26 + 6 to 8 weeks = 7/7 to 7/21; LAR window 6/22 to 6/28; bupropion 6/15 to 6/24 is at least 8 days. All correct.
- Checked every booked date and site against catalog site days and closures (NM-153 Mon-Wed, PT-12 Mon/Thu, PT-11 and NM-403 Tue/Thu, NM-701 Tue/Wed, PT-14 Tue-Thu). All valid.
- Checked special-order tracer deadlines (noon, two business days before, with 6/19 closed). All correct.
- Checked drug holds, breastfeeding interval, hCG rules, egg-free meal, reduced MAA kit, latex note and caffeine rule against the catalog and records. All correct.
- Checked that every change, hold, return, moved date and drug stop has a message: 17 needed and 17 present. The urgent flag is at the top of 118475.
- Checked the facts quoted in the messages (labs, dates, doses, imaging) against the order pages. No mismatches.
- Checked the counts and lists in message.md against the workbook: 9 + 3 + 8 + 3 + 1 = 24, matching.
- Looked at all five page images. Text is readable and not cut off.
- Checked the Reviewer and Reviewed columns: dates are filled on all 24 lines, initials are blank on all 24.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overall split of the 24 requests: 12 approve, 8 change, 3 hold, 1 return. Messages are needed for at least 16: the 12 changed, held or returned, plus 26-118391, 26-118380, 26-118462 (dates move) and 26-118433 (drugs stopped).
   - The work **agrees**
2. Changed, oncology and endocrine. 26-118451: FDG to PSMA PT-11 (F-18 piflufolastat), PSA 0.86 and rising after prostatectomy, move Wed 6/17 to a PSMA day, Thu 6/18. 26-118421: I-123 MIBG to Cu-64 DOTATATE PT-12 (SDHB paraganglioma, earlier MIBG equivocal), Thu 6/18 at Westshore, labetalol can continue. 26-118425: FDG PT-01 to PT-02, vertex to toes (calf melanoma, new lump near the ankle). 26-118458: I-123 uptake to Tc-99m pertechnetate NM-202 (exclusively breastfeeding, milk discarded for 24 h instead of 3 days).
   - The work **agrees**
3. Changed, other. 26-118429: three-phase bone scan to In-111 leukocyte plus Tc-99m sulfur colloid marrow NM-153 (Charcot midfoot with ulcer, no MRI), from Brandon to Westshore, Mon-Wed only, e.g. 6/16 or 6/17, two days. 26-118409: exercise to regadenoson NM-602 (LBBB), no caffeine for 24 h. 26-118467: MAG3 to Tc-99m DMSA NM-403 (scarring question, no hydronephrosis, at least 6 months since the last UTI), Westshore, Tue or Thu, so 6/18.
   - The work **agrees**
4. Changed and urgent. 26-118475: HIDA with CCK to NM-302 without sincalide. The gallbladder was removed 6/3; pain, bilirubin 1.7, WBC 11.9 and a 3.8 cm fossa collection raise bile leak. Add delayed images and SPECT/CT. Do not wait for Thu 6/18: same day or Fri 6/12, with a phone call to the clinician. Opioid use should not delay it.
   - The work **agrees**
5. Held. 26-118436: thyroid uptake, iodinated contrast 6/8 plus 6 weeks = 7/20/2026 at the earliest, 35 days after the booked date and so over the 30-day limit; pertechnetate does not avoid the problem; TRAb can be sent meanwhile. 26-118440: FES, last tamoxifen 6/3 plus 8 weeks = 7/29/2026 (a Wednesday, an FES day); treatment should not wait for it, so suggest re-biopsy, e.g. the superficial supraclavicular node. 26-118471: bone scan, LMP 4/27 and trying to conceive, serum hCG result first; if positive, MRI instead.
   - The work **agrees**
6. Returned. 26-118443: whole-body bone scan. Gleason 6 in 2 of 12 cores, PSA 5.4, cT1c, no bone pain, normal alkaline phosphatase: low-risk disease (PSA density 5.4/48 = 0.11), staging bone scan not indicated.
   - The work **agrees**
7. Approved with a new date. 26-118391: DOTATATE moves from 6/15 to the 7 days before the 6/29 octreotide LAR dose, so Mon 6/22 or Thu 6/25. 26-118380: end-of-treatment lymphoma FDG moves from 6/16 (day 21) to 7/7-7/21/2026, 6 to 8 weeks after 5/26. 26-118462: ioflupane moves from 6/17 to Tue 6/23 or later so bupropion is off 8 days as the prescriber directs; sertraline and propranolol continue; shellfish allergy is no bar.
   - The work **agrees**
8. Approved on the booked date. 26-118433: gastric emptying with egg-free Meal B; metoclopramide, dicyclomine and hydrocodone stopped 48 h before (from 8:00 AM Mon 6/15). 26-118402: V/Q with the reduced MAA kit, 100,000-150,000 particles (mean PA pressure 54). 26-118447: FDG, no lispro within 4 h. 26-118412: pyrophosphate; light chain ratio 1.92 is in the range expected at eGFR 40 and both immunofixations are negative. As ordered: 26-118415, 26-118395, 26-118405, 26-118398 and 26-118418 (mild sulfa antibiotic rash does not bar furosemide).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
