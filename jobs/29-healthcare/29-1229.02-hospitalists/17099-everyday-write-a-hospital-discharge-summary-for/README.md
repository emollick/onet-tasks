# Write a hospital discharge summary for primary care

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Hospitalists](../README.md) › everyday assignment for O\*NET task 17099

> **O\*NET task:** Write patient discharge summaries and send them to primary care physicians.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a three-page discharge summary telling a patient's primary care doctor what happened during a month-long hospital stay and what needs follow-up. |
|:---|:---|
| Employer (invented) | Tule Bend Specialty Hospital (long-term acute care), Sacramento, CA |
| To hand over | Discharge summary, Word document on the hospital's form |
| Time a person needs from scratch | **2.5 hours** (three estimates: 2.25, 2.5, 2.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order HIM-26-0417: Discharge summary due**
>
> **Opened:** Fri 03/13/2026 08:25  
> **From:** Rachel Oliver, RHIT, Health Information Management, Tule Bend Specialty Hospital (roliver@tulebendhospital.example)  
> **Assigned to:** Jason Patel, MD, Hospital Medicine  
> **Patient:** Wanda Rios, MRN TB-0048213, acct 26-020917. Admitted 02/09/2026, discharged home 03/12/2026  
> **Due:** Mon 03/16/2026, 12:00
>
> Dr. Patel,
>
> Ms. Rios's chart is complete except for the discharge summary. Please write it on form HIM-214, addressed to her PCP, Dr. Kavita Martinez at Seamas Avenue Family Medicine.
>
> - Dr. Martinez sees her Wed 03/18 at 10:40. I will fax the summary Monday afternoon so she has it before the visit.
> - The summary is the only document we are sending. Her office has nothing from this illness, from us or from Capitol Valley, so please cover the Capitol Valley stay briefly as well.
> - Keep it to three pages, the limit on the form.
> - Fill in every section and take out the grey prompts.
> - Leave the e-signature line as it is. You will sign in the queue after I load the file.
>
> Please attach one Word file to this ticket, named `Rios_TB-0048213_Discharge_Summary.docx`.
>
> Attached from the chart:
>
> 1. Face sheet
> 2. Capitol Valley transfer summary, 02/09
> 3. Physician notes, 02/09 to 03/12, both attendings
> 4. Interdisciplinary notes, including the case management discharge plan
> 5. Cumulative results (labs, micro, imaging, ECG)
> 6. Pharmacy discharge med rec, 03/12 (final)
> 7. Form HIM-214, blank
>
> Thank you,  
> Rachel Oliver  
> HIM, ext. 4110

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CVMC\_Transfer\_Summary\_2026-02-09.pdf](inputs/CVMC_Transfer_Summary_2026-02-09.pdf) · PDF, 6 KB
- [Facesheet\_Rios\_TB-0048213.pdf](inputs/Facesheet_Rios_TB-0048213.pdf) · PDF, 3 KB
- [HIM-214\_Discharge\_Summary\_Template.docx](inputs/HIM-214_Discharge_Summary_Template.docx) · Word document, 38 KB
- [TBSH\_Cumulative\_Results\_Rios.xlsx](inputs/TBSH_Cumulative_Results_Rios.xlsx) · Excel workbook, 11 KB
- [TBSH\_Discharge\_Med\_Rec\_2026-03-12.pdf](inputs/TBSH_Discharge_Med_Rec_2026-03-12.pdf) · PDF, 6 KB
- [TBSH\_Interdisciplinary\_Notes\_Rios.pdf](inputs/TBSH_Interdisciplinary_Notes_Rios.pdf) · PDF, 8 KB
- [TBSH\_Physician\_Notes\_Rios.pdf](inputs/TBSH_Physician_Notes_Rios.pdf) · PDF, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Rios\_TB-0048213\_Discharge\_Summary.docx](output/Rios_TB-0048213_Discharge_Summary.docx) · Word document, 44 KB

Rios\_TB-0048213\_Discharge\_Summary.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Rios_TB-0048213_Discharge_Summary.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Rios_TB-0048213_Discharge_Summary.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> The discharge summary for Ms. Rios is ready to load: three pages on HIM-214, every section filled in, grey prompts removed. The signature line is untouched. The Capitol Valley stay is in section 4, with key results in section 7.
>
> **Time-sensitive for Dr. Martinez's visit (all on page 1)**
> - **Chest CT:** the 9 mm lung nodule needs a follow-up CT about 04/22. It has not been ordered, and we can't order it from here. The summary asks her to order it at the 03/18 visit.
> - **Pending culture:** Capitol Valley's AFB culture is final 03/19, the day after the visit. The summary gives the lab's phone number and accession number.
>
> If the fax slips past Monday, please call her office about these two.
>
> **To check before signing**
> - **Hemoglobin low:** the summary gives 7.8 (02/18, lab report). The progress notes mention only 7.9 (02/16).
> - **Principal diagnosis:** it reads "Ventilator-dependent respiratory failure after influenza A and MSSA pneumonia, on severe COPD." The face sheet leaves the coding diagnosis pending this summary, so please confirm the wording.
> - **Refills (added):** discharge prescriptions were filled for 30 days, so they run out about 04/11, before the 04/14 cardiology visit. Refills are recorded only for apixaban, so the summary asks Dr. Martinez to renew the others.
> - **AFB follow-up (added):** the summary asks Dr. Martinez to call the Capitol Valley lab if the result does not reach her.
> - **Dates worked out from the chart's intervals:** wound clinic referral about 04/09, repeat MoCA about June, and C. difficile watch through early May.
>
> I checked the page count in LibreOffice, not Word. Please confirm it still shows three pages when you open it.
>
> The file is `output/Rios_TB-0048213_Discharge_Summary.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The summary matches the chart on medicines, dates, results and appointments. It puts the family doctor's tasks first, covers the earlier hospital stay, fills every section and fits three pages. It is ready to load and sign.
- **Nothing** (counts). The summary matches the chart on medicines, dates, results and appointments. It puts the family doctor's urgent tasks first, especially the unordered lung scan, and fits the three-page form. It only needs the planned signature.
- **Nothing**. Medicines, dates, test results, pending results and appointments match the chart. The urgent follow-ups, including the unordered lung scan, come first. It fits three pages, every section is filled, and only the planned signature remains.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: This summary is accurate, complete and within three pages. It opens with what the family doctor must do and when, including ordering the lung scan nobody has booked, and its medicines, dates and results match the chart. No mistakes were found.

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
| What it does best | It opens with a dated action list that puts the unordered lung nodule CT first and says plainly that the family doctor must order it. | Opens with dated actions for the family doctor, led by the unordered lung nodule CT, and every medication change carries its reason. | Opens with a dated action list that puts the unordered lung nodule CT first and tells the PCP exactly what to do and why. |
| What holds it back | Pages two and three are dense, clipped text, and minor items share the action table with the urgent ones. | Pages two and three are dense, abbreviation-heavy text, and minor items such as the repeat memory test share space with urgent ones. | Pages two and three are dense, clipped text, with some low-value detail a busy PCP must skim past. |
| Why this grade | Facts, doses and dates match the chart, every section is filled within three pages, and the family doctor can see at once what to do and when. Most busy hospital doctors' summaries would miss or bury some of this. | Facts, doses, dates and phone numbers match the chart. It fits three pages, fills every section, and tells the family doctor exactly what to order, check and not stop. Most busy hospital doctors would miss some of this. | Facts, doses and dates match the chart. Every section is filled within three pages, and the family doctor sees at once what to order, check and leave alone. Most busy hospital doctors would miss some of this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The summary matches the chart on medicines, dates, results and appointments. It fits three pages, fills every section, and puts the unordered lung scan and pending culture up front. It only needs the doctor's usual signature.
- **Nothing** (counts). I checked the dates, doses, results, contacts and appointments against the chart and they match. Urgent items for the family doctor come first, every section is filled, and it fits three pages. Only the planned signature remains.
- **Nothing**. The facts, medicines, dates and phone numbers match the chart. The urgent items, the unordered lung scan and the pending culture, come first. It fits three pages, every section is filled, and it is ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The summary gives the family doctor an accurate three-page account of both hospital stays, with the unordered lung scan, the pending culture and the medication changes easy to find. Checked against the chart, its facts, doses and dates hold up, and nothing needs correcting.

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
| What it does best | The first page gives the family doctor a dated action list, led by the lung nodule scan that nobody has ordered yet. | Page one tells the family doctor exactly what to do and by when, led by the lung nodule scan nobody has ordered. | Page one gives the family doctor a dated to-do list, led by the lung nodule scan nobody has ordered yet. |
| What holds it back | Pages two and three are dense, clipped text, and minor details compete with the main story in a ten-row action table. | The text is dense, and minor requests such as vaccine, driving clearance and memory retest are squeezed into one "Other" row. | Sections 5 to 10 are dense, clipped text, with some detail a family doctor will not need. |
| Why this grade | Facts, doses and dates match the chart, both hospital stays fit in three pages, and every unfinished task has an owner and date. Most busy hospital doctors would miss some of these details. | Facts match the chart, every section is filled within three pages, and urgent loose ends come first. It also catches refill timing and a lower blood count the notes missed. Most busy doctors would hand in less. | Facts, doses and dates match the chart. Every section is filled within three pages, and urgent loose ends come first with dates and phone numbers. Most busy doctors would miss or bury some of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Header, identifiers, attendings, PCP phone/fax, allergies, code status/POLST, LOS: all match the face sheet; 02/09 to 03/12 is 31 days.
- Discharge medications: all 9 active, 1 held, 5 stopped and all hospital-only drugs match the final pharmacy reconciliation for dose, route, frequency, status and last-dose date.
- Labs, ABG, TSH/fT4, iron studies, A1c, ECG, echo, CT and chest x-ray: match the cumulative results and CVMC summary, including Hgb low 7.8 on 02/18 and albumin 3.2 on 03/11.
- Calculated dates: 36 ventilator days, 30-day supply to 04/11, wound recheck 04/09, voice recheck mid April, C. difficile watch to early May, AFB final 03/19 all check out.
- PCP action items: nodule CT with no order placed, losartan/BMP/CBC, apixaban, AFB culture, TSH, metformin, C. difficile, RSV, driving, MoCA, wound and ENT triggers are all present and match the notes.
- CVMC stay: intubation, reintubation, tracheostomy, pressor, AF, ATN, delirium, antibiotic and steroid dates match the transfer summary.
- Function, wound size, oxygen prescription, diet, home health, DME, return precautions and appointments: match the interdisciplinary notes and discharge-day note.
- Form: all 11 sections filled, no grey prompts left, page header completed, signature line untouched, correct file name; renders to 3 pages with nothing cut off or overlapping.
- Cover message: its claims about content, page count and added items agree with the document and chart.

Inspector 2:

- Identity, MRN, account, allergies, attendings, dates, LOS (31 d) and contact numbers against the face sheet: all match
- Interval dates recalculated (36 ventilator days, AFB 8 weeks = 03/19, 30-day supply to 04/11, wound 4 weeks = 04/09, voice 6 weeks = mid April) and weekdays checked: all correct
- All section 7 labs, ABGs, ECG, thyroid and iron values against the results workbook, including column dates (albumin 3.2 is 03/11; Hgb low 7.8 is 02/18): all match
- Nine discharge medications, the held, stopped and hospital-only lists, and last-dose dates against the final pharmacy med rec: all match, none missing
- Capitol Valley stay, CT report, nodule recommendation, and AFB accession and phone number against the transfer summary: all match
- Hospital course, cardiology recommendations, POLST limits and discharge exam against the physician notes: all match
- Function, FEES and diet, oxygen prescription, wound sizes and care, home health, DME and appointments against the interdisciplinary notes: all match
- Follow-up tasks in the chart (CT order, BP/BMP/CBC, losartan, TSH, AFB, metformin, C. difficile, RSV, MoCA, ENT, wound clinic): all carried into the summary
- Form check: all 11 sections filled, no grey prompts left, header filled in, signature line unchanged, margins same as the blank form, file name correct
- Rendered in LibreOffice: 3 pages, nothing cut off or overlapping on the page images
- Claims in the message (page 1 items, Hgb discrepancy, refills, derived dates, page-count caveat) against the files: supported

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The summary covers both hospital stays, discharge medications, pending results and follow-up actions, and fits the requested three-page form.
- **Muse Ember (Meta): nothing**. Three-page HIM-214 summary is complete, accurate against the chart, and usable as sent; the message's check-before-signing items are for the signing physician, not document defects.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stay and principal problem: 02/09 to 03/12/2026, 31 days. Ventilator-dependent acute hypoxic and hypercapnic respiratory failure after influenza A and MSSA pneumonia on severe COPD. Off the ventilator 02/19 06:00 after 36 days (from 01/14); trach placed 01/30, removed 03/04. (Face sheet, CVMC summary, 02/20 and 03/04 notes, RT log.)
   - The work **agrees**
2. Complications during this stay: first-episode severe C. difficile (positive 02/15, WBC peak 19.4), oral vancomycin 02/15 to 02/24; prerenal AKI, creatinine peak 1.7 on 02/15, back to 0.9 by 02/23. This is separate from the ATN at CVMC (peak 2.4 on 01/18).
   - The work **agrees**
3. Discharge medications, nine: NEW apixaban 5 mg BID, metoprolol succinate 50 mg daily, Trelegy Ellipta 100/62.5/25 daily, acetaminophen 500 to 1,000 mg q8h PRN (max 3 g/day); CHANGED metformin 1000 to 500 mg BID; SAME amlodipine 5 mg daily, atorvastatin 40 mg qHS, levothyroxine 88 mcg daily, albuterol HFA PRN. (Pharmacy med rec 03/12.)
   - The work **agrees**
4. Not to be taken: HOLD losartan 50 mg (two AKIs, BP at goal). STOP fluticasone-salmeterol and tiotropium (replaced by Trelegy), omeprazole (C. difficile), naproxen (apixaban, AKI), zolpidem (delirium, fall risk, CO2 retention). Amiodarone (last 03/03), quetiapine (last 02/28) and insulin glargine (last 03/04) ended in hospital.
   - The work **agrees**
5. PCP actions with dates: BP, BMP and CBC at 03/18 visit, then decide on losartan and titrate metformin; order noncontrast chest CT for the 9 mm solid RUL nodule about 04/22/2026 (3 months from 01/22; not yet ordered by anyone); repeat TSH/free T4 about 04/20 (TSH 7.8, fT4 0.9 on 03/09, levothyroxine unchanged); watch for C. difficile recurrence for 8 weeks; repeat MoCA in about 3 months (23/30 on 03/09).
   - The work **agrees**
6. Pending at discharge: BAL AFB culture collected 01/22 at CVMC, acc. MB-26-004410, no growth at 6 weeks, final due 03/19/2026, CVMC Microbiology (916) 555-0131. The 14-day patch monitor placed 03/11 is also outstanding; result goes to cardiology.
   - The work **agrees**
7. Anticoagulation: single provoked AF episode 01/17 to 01/21, sinus since, CHA2DS2-VASc 4. Apixaban continues at least until cardiology decides on 04/14/2026 and is not to be stopped before then without calling cardiology.
   - The work **agrees**
8. Status and follow-up: home oxygen 2 L/min with exertion and sleep only (rest 91 to 92% RA, 85% walking); weight 62.3 kg (71.2 in 12/2025); sacral stage 3 injury 2.1 x 1.4 x 0.3 cm; diet IDDSI 6 with thin liquids; POLST 03/09 Attempt CPR, Full Treatment trial period. PCP 03/18 10:40, pulmonary 04/07 13:30, cardiology 04/14 09:15, home health from 03/14.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
