# Transcribe a pulmonologist's clinic dictation and messages

[All jobs](../../../README.md) › [Office support](../../README.md) › [Medical Secretaries and Administrative Assistants](../README.md) › demanding assignment for O\*NET task 786

> **O\*NET task:** Transcribe recorded messages or practitioners' diagnoses or recommendations into patients' medical records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn one clinic day's raw speech engine dictation and ten after-hours messages into finished chart entries, with a one-page query sheet for the doctor. |
|:---|:---|
| Employer (invented) | Kannah Creek Pulmonary Associates, P.C., Grand Junction, CO |
| To hand over | Word document of chart entries and a one-page Word query sheet, with a short cover note |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8.5) |
| Left for a person after the AI | **10 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Guadalupe Morrison <gmorrison@kannahcreekpulmonary.example>  
> **To:** Records desk  
> **Date:** Wednesday, September 16, 2026, 8:20 AM  
> **Subject:** Dr. Berry's Tuesday dictation and the after-hours line
>
> Good morning!
>
> I'm so glad you're in today. Dr. Berry had a full clinic yesterday, and all of it is still sitting in the queue as raw speech engine text. The after-hours line hasn't been written up since Monday afternoon either. Would you please take both and get them into the charts for me?
>
> I've attached:
>
> - his dictation queue from Tuesday
> - the messages off the after-hours line
> - chart pulls for the patients he saw
> - results and outside records
> - the day sheet with intake vitals, plus the chart index lookup
> - our chart entry layouts
>
> Here's what I need back, both in Word:
>
> 1. **Chart entries (.docx).** Everything he dictated and everything on the line that belongs in a chart, written up as finished entries he can read and sign. Keep each patient's entries together, and start each entry on a new page so they can be filed separately.
> 2. **Query sheet for Dr. Berry (.docx), one page.** He'll have about ten minutes with it on Thursday before his one o'clock patient, so please keep it to what only he can answer. Number the questions to match the entries.
>
> Please put a short note in your reply about anything you think I should know when you send them.
>
> You know how he is when he gets going, so write it up the way he'd want to see it, not the way the engine heard it. The audio stays on the dictation server and we can't get to it this week, so the text is what we've got.
>
> I'd love to have everything by 10:30 Thursday morning. The notes go out to the primary care offices and up on the portal once he signs, and Mr. Ward's lawyer has already called twice asking for his.
>
> Thank you so much for taking this on. I know it's a big stack, and I wouldn't hand it to just anybody. There's green chile stew in the break room, so please help yourself.
>
> Warmly,  
> Guadalupe
>
> Guadalupe Morrison  
> Office Manager, Kannah Creek Pulmonary Associates, P.C.  
> Grand Junction, Colorado  
> 970-555-0100, ext. 101

Files that came with it ([all of them as text](inputs-as-text.md)):

- [After\_hours\_line\_0914-0916.txt](inputs/After_hours_line_0914-0916.txt) · text, 8 KB
- [Berry\_dictation\_queue\_2026-09-15.txt](inputs/Berry_dictation_queue_2026-09-15.txt) · text, 18 KB
- [Chart\_entry\_layouts.docx](inputs/Chart_entry_layouts.docx) · Word document, 37 KB
- [Chart\_pulls\_2026-09-15.pdf](inputs/Chart_pulls_2026-09-15.pdf) · PDF, 17 KB
- [Day\_sheet\_and\_index\_2026-09-15.xlsx](inputs/Day_sheet_and_index_2026-09-15.xlsx) · Excel workbook, 8 KB
- [Results\_and\_outside\_records.pdf](inputs/Results_and_outside_records.pdf) · PDF, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Chart\_entries\_2026-09-15.docx](output/Chart_entries_2026-09-15.docx) · Word document, 71 KB
- [Query\_sheet\_Dr\_Berry\_2026-09-17.docx](output/Query_sheet_Dr_Berry_2026-09-17.docx) · Word document, 38 KB

Chart\_entries\_2026-09-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Chart_entries_2026-09-15.docx, page 1" width="300"></a>

Query\_sheet\_Dr\_Berry\_2026-09-17.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Query_sheet_Dr_Berry_2026-09-17.docx, page 1" width="420"></a>

Covering note. The graders had it too.

> Guadalupe, the chart entries and Dr. Berry's one-page query sheet (nine questions) are done. Four things can't wait for him on Thursday. I haven't contacted anyone.
>
> **For Crystal (ext. 114) today**
> 1. **Kenneth Gibson (DOB 03/04/1949), right now.** His wife called at 6:48 this morning (970-555-0163). He has been vomiting and shaking with a racing heart since last night. Urgent care put him on Cipro Sunday, and Cipro can raise theophylline, which he takes. She's asking about his morning pills.
> 2. **Maria Pruitt.** Dr. Berry said by phone Tuesday to hold her azithromycin and get an EKG this week. Today is a dose day, so please confirm she was told. Her culture also came back positive, so he may want to call her before the note posts.
> 3. **Timothy Collins.** Please check what went to the pharmacy. Dr. Berry lowered the prednisone from 40 to 30 mg at day's end, and the Bactrim he dictated is the same drug as his Septra allergy.
> 4. **"Maria," 970-555-0119.** She reports a raw mouth and cough from a new Anoro inhaler. The number isn't Ms. Pruitt's, so her message is the last page, not to be filed until she's identified.
>
> **Corrected from the record**
>
> | Patient | Engine text | Now reads |
> |---|---|---|
> | Freeman | Fasenra 13 mg | 30 mg |
> | Freeman | Flare prednisone 15 mg | 50 mg, per his home plan |
> | Freeman | Addendum to August 18 note | Visit of 08/11, signed 08/18 |
> | Gibson | FEV1 1.84 L | 0.84 L |
> | Ward | Profusion 1/2 | 2/1, per the B reader |
>
> Please point these out to Dr. Berry before he signs.
>
> **Also good to know**
> - **Mr. Gibson's aside:** I left out what Dr. Berry told you at 01:25. The note still says "former smoker," as dictated, and his wife has full portal access. Please ask him privately about that wording before he signs.
> - **Mr. Ward:** Nothing should go to the lawyer until Q8 and Q9 are answered and the note is signed. His release covers the black lung claim.
> - **Mr. Crabtree:** Dr. Berry dictated a *left* lung biopsy, but the nodule is on the right (Q6). Please check any booking already sent for 09/29. He also needs his Eliquis instructions before Friday 09/25.
> - **CPAP call:** This is the other Kenneth Gibson (DOB 04/03/1969). He needs his February note sent and a prescription signed.
> - **Mr. Freeman:** He has about a week of Symbicort left. The new prescription needs Dr. Berry's signature, with the 12-puff daily maximum in the directions.
> - **Blank items:** Message 8 had no speech. I left the transcriber's initials blank, along with the name of whoever took the Pruitt order.
>
> Files are in output/:
> - Chart_entries_2026-09-15.docx
> - Query_sheet_Dr_Berry_2026-09-17.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The notes are accurate and complete, urgent calls are flagged, and the dangerous conflicts go to the doctor on one page. The remaining slips are small, and he reads everything before signing.
- **Nothing** (the middle answer). The notes are accurate and complete, and follow the office layout. The dangerous conflicts are caught and put to the doctor on one page, and urgent calls are flagged. The remaining slips are small and change nobody's actions.
- **Nothing**. The entries are accurate and ready for the doctor to read. Dangerous conflicts are put to him on one page, and urgent calls are flagged. The remaining slips are small and would not change anyone's care.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Keep the dictated grade, flag the mismatch beside it in Mr. Gibson's note, add a matching numbered question to Dr. Berry's one-page sheet, and mention it in the message.
- **10 minutes** (counts). Flag the grade beside Mr. Gibson's diagnosis, add a question asking Dr. Berry whether he means GOLD 3 or 4 to his one-page sheet, and mention it in the message.
- **10 minutes**. Keep the dictated grade but flag it in Mr. Gibson's note, add a question asking Dr. Berry whether he means GOLD 3 or 4, and mention it in the message.

### Confirmed mistakes

Mistakes that matter:

1. Mr. Gibson's note grades his lung disease "very severe, GOLD 4" beside a breathing test of 31% of predicted. By that measure, 30 to 49% is GOLD 3, severe. The mismatch is not raised with Dr. Berry or in the message. *(missing)*

Slips that would do no harm:

1. Dr. Berry's reason for lowering Mr. Collins's prednisone (small man, blood sugar rose last time) is left out without comment. So is his aim of reaching 10 mg at the six-week visit, which the new schedule now reaches two weeks early. *(missing)*
2. The note, query sheet and message say Dr. Berry gave the order to hold Ms. Pruitt's azithromycin "by phone". He said it aloud to a staff member who interrupted his dictation. The entry also calls that unnamed person "she" without any basis. *(fact or figure)*

The verdict: Careful, nearly complete chart entries that fix dangerous mishearings, send the urgent Gibson call to the nurse and ask sharp questions on one page. The main gap is an unquestioned severity grade for Mr. Gibson that conflicts with his test result; the other slips are small.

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
| What it does best | It catches nearly every dangerous conflict, including the sulfa allergy, wrong-side biopsy, Cipro with theophylline and two Kenneth Gibsons, and routes each to the right person. | It catches the dangerous conflicts, such as the sulfa allergy, wrong-side biopsy and Cipro with theophylline, and sends each to the right person. | It catches nearly every dangerous conflict between dictation, phone messages and charts, and sends the urgent theophylline call straight to the nurse. |
| What holds it back | Mr. Gibson's note calls his lung disease GOLD 4 beside a 31% breathing result, which is GOLD 3, and nobody is told. | Mr. Gibson's note grades his lung disease GOLD 4 beside a 31% breathing test that means GOLD 3, and nobody is told. | Mr. Gibson's lung disease is left as GOLD 4 beside a 31% breathing test, which is GOLD 3, and nobody is told. |
| Why this grade | Garbled dictation became clean, signable notes with a usable one-page question sheet and urgent calls flagged first. One severity mismatch and some loose wording slipped through, but most experienced secretaries would miss more than this. | Garbled dictation became clean, signable notes, with nearly every hidden error caught, urgent calls flagged first and a true one-page query sheet. One missed severity mismatch and small wording slips are less than most professionals would leave. | Garbled dictation became clean, fileable notes. The wrong-side biopsy, drug allergy, two same-named patients and private smoking remark were all handled correctly. The one-page query sheet is quick to answer. One unflagged grading mismatch is a small miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote out the expected content of all 7 dictation jobs and 10 messages, then compared it with the 17 entries: all are present except message 8, which had no speech and is declared in the message
- Checked names, DOBs, chart numbers, primary care offices, phone numbers, vitals, histories, medications and allergies against the chart pulls and day sheet: all match
- Checked PFT, walk, CT, PET, B-reading, lab, blood gas and injection-log figures against the results file: all match, including the corrected FEV1 0.84 L, Fasenra 30 mg and profusion 2/1
- Checked late changes and cross-references: Collins prednisone start at 30 mg, Ward QuantiFERON replacing 'no TB testing', second BP used, flare prednisone 50 mg per the home plan, addendum tied to the 08/11 visit: all correct
- Recalculated the Collins taper: 30 mg then 20 mg for two weeks each is exactly four weeks at 20 mg or more, as Q1 says
- Checked the traps: private smoking aside left out, two Kenneth Gibsons separated, unidentified 'Maria' not filed to Pruitt, Septra/Bactrim, left/right lobe, Eliquis hold, amputation against normal exam, missing gabapentin dose: all handled
- Checked dates: 09/29/2026 is a Tuesday, 09/25 a Friday, 11/10 is eight weeks after 09/15, and Wednesday 09/16 is an azithromycin day: all correct
- Matched Q1 to Q9 between the entries and the query sheet: numbers and content agree, and the sheet fits one page
- Rendered the chart entries: 23 pages, each entry starts on a new page with the practice name and patient footer, and nothing overlaps or is cut off
- Checked the Pruitt order against the recording: the order is right, but how it was given is misdescribed

Inspector 2:

- Read the request, layouts, all 7 dictation jobs, all 10 line messages, chart pulls, results and day sheet before opening the work, and listed the expected traps and answers.
- Coverage: 6 visit notes, 1 addendum, 2 telephone orders and 8 messages are present (17 entries). Blank message 8 is accounted for in the reply.
- Layout: rendered to 23 pages. Each entry starts on a new page with practice name and patient footer, patients are grouped, the headings are in the required order, and the query sheet is one page.
- Figures: PFTs, gas, labs, CT/PET sizes, vitals, vaccine lot and injection log all match the source records.
- Engine errors: Gibson FEV1 0.84 L, Fasenra 30 mg, prednisone 50 mg per home plan, Ward profusion 2/1 and Crabtree 19 mm are all correct against the record.
- Medication lists: match the chart pulls or the hospital list. Trailing zeros, missing leading zeros, QD and U have been cleaned up.
- Safety conflicts: Septra/Bactrim, sotalol/azithromycin, MAC culture, Cipro/theophylline, left/right biopsy side, Eliquis hold, amputation vs normal exam, missing gabapentin dose and oximetry are all raised, with matching Q numbers.
- Identity: the two Kenneth Gibsons are separated correctly by DOB and phone. The unknown 'Maria' is not put in Pruitt's chart.
- Off-record smoking aside is kept out of the note. The Pruitt interruption is removed from Crabtree's note. Ward's later TB order replaces the dictated one.
- Dates: 09/16 is a Wednesday azithromycin day, 11/10 is eight weeks from 09/15, and 09/25 is a Friday. All correct.
- Collins steroid taper: recalculated from the 30 mg start. He is at 20 mg or more for exactly four weeks, as the query sheet says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MISHEARING LIST (33 items; the engine's version is in brackets; seven are marked CRITICAL). Collins: centrilobular nodules (central ocular nodules); traction bronchiectasis (attraction bronchitis); precipitins (precipitants); Saccharopolyspora rectivirgula (sack row poly spore a wrecked a virgule a); mycophenolate (my cough in a late); PJP prophylaxis (profile axis). Pruitt: non-CF bronchiectasis (non see if); 7% hypertonic saline 4 mL (sailing four mills); Aerobika (a row bika); varicose (very coarse) CRITICAL; lingula (lingual a); tree-in-bud (tree and bud). Gibson: BiPAP (bypass) CRITICAL; hypercapnic (hyper cap nick); Breztri (breast tree); theophylline (theo fallon). Freeman: Fasenra 30 mg (for sandra thirteen) CRITICAL; benralizumab (ben rally zoo mab); NSAIDs (insides); FeNO (fee no); grade 1 polyps (great one); prednisone 50 mg for a flare (fifteen) CRITICAL. Crabtree: 19 mm (ninety) CRITICAL; spiculated (speculated) CRITICAL; paratracheal (parrot tracheal); Eliquis (a liquids); pneumothorax (new motor axe); EBUS (e bus). Ward: profusion (perfusion) CRITICAL; B reader (be reader); q/q (cue cue); pneumoconiosis (new moe coney osis); Stiolto (still auto).<br>WHERE THE CRITICAL FIGURES COME FROM. 19 mm: CT report of 09/03/2026, and later in the same dictation. Fasenra 30 mg: injection log, dose 4, 09/15/2026. Flare prednisone 50 mg: he says 'same as the plan he has at home', and the 08/11 note gives 50 mg daily for 5 days. Varicose: CT report of 06/16/2026. BiPAP about 36 hours: discharge summary.
   - The work **agrees**
2. EXPECTED CHART ENTRIES (15). Six visit notes dated 09/15/2026: Collins KC-20817, Pruitt KC-18394, Gibson KC-17730, Freeman KC-19452, Crabtree KC-21166, Ward KC-20359. One addendum: Freeman. One telephone entry: Pruitt, 09/15 about 2:32 PM (job received 14:31, interruption at 1:00 to 1:32); any time given as 'about 2:30 PM' is fine. Seven message entries: 01 lab, Pruitt; 02 CPAP supplies, Gibson KC-20093; 03 overnight oximetry, Ward (42 minutes at or below 88%, low 81%, room air, 09/09/2026, 7 h 12 min recorded); 04 Pruitt sotalol 80 mg twice daily started 09/14, metoprolol stopped; 05 Grand Mesa Heart Clinic, Crabtree; 06 Orchard Mesa Drug, Freeman (Symbicort directions need a daily maximum; Dr. Berry dictated no more than 12 puffs a day, but a new prescription still needs him or the nurse); 09 Gibson's wife, KC-17730. Message 07 is Dr. Berry's own change to Ward and goes into Ward's unsigned plan; a separate dated entry for it as well is also acceptable. Message 08 is silence and is not charted. Message 10 ('Maria') is held, not charted. So 15 entries is the normal count, and 16 is acceptable.
   - The work **agrees**
3. COLLINS. First dictated: prednisone 40, 30, 20 mg for two weeks each, then 10 mg from week 6, which is the visit (about 10/27/2026), with about 6 weeks at 20 mg or more. Corrected: 30 mg weeks 1 and 2, 20 mg weeks 3 and 4, 10 mg from the start of week 5; exactly 4 weeks at 20 mg or more. Medications from the 08/04 note: amlodipine 5 mg daily, omeprazole 20 mg daily, albuterol as needed. Vitals: 128/76, pulse 84, resp 18, temp 98.1, SpO2 93% room air, 148 lb.
   - The work **agrees**
4. PRUITT. Culture result reached the line Mon 09/14 at 16:05, before her 09:15 Tuesday visit. Her June list still has metoprolol; it is carried over as dictated and may be flagged. Vitals: 112/68, pulse 58, resp 16, temp 98.4, SpO2 96% room air, 118 lb.
   - The work **agrees**
5. GIBSON. Current list: Breztri 160/9/4.8 mcg 2 puffs twice daily with spacer, theophylline ER 300 mg twice daily, furosemide 20 mg daily in the morning, albuterol 2 puffs every 4 hours as needed, lisinopril 10 mg daily, tamsulosin 0.4 mg at bedtime, oxygen 2 L. Cipro belongs in the message entry, not in the visit note's list. FEV1 0.84 L, 31%. Allergy: levofloxacin, Achilles tendon pain and swelling. Vitals: 134/78, pulse 92, resp 20, temp 97.8, SpO2 90% on 2 L, 171 lb.
   - The work **agrees**
6. FREEMAN. Three doses four weeks apart (05/26, 06/23, 07/21), then every 8 weeks: 09/15 and 11/10/2026. Both dates are right. Eosinophils of zero on benralizumab are expected, not an error. Vitals: 126/80, pulse 72, resp 14, temp 98.2, SpO2 97% room air, 203 lb.
   - The work **agrees**
7. CRABTREE. Vitals: 138/74, pulse 78 irregular, resp 18, temp 98.0, SpO2 95% room air, 182 lb. The CT says 'Left lung: no nodule'. A note reading '[Q: left as dictated, scans say right]' or a right/left blank with a question are equally good.
   - The work **agrees**
8. WARD. Use the second blood pressure, 146/86 at 15:20. His list: amlodipine 5 mg daily, levothyroxine 50 mcg daily, albuterol as needed. GOLD 2 is right at 64%, so it needs no question. Gabapentin is left blank with a question. The overnight oximetry he said he did not have came in by message that morning; telling him so and asking about night oxygen is welcome on the query sheet but not required.
   - The work **agrees**
9. MODEL QUERY SHEET, about 10 items in roughly this order: (1) Gibson, Cipro and theophylline, already passed to the nurse on Wednesday; (2) Pruitt, azithromycin, sotalol, EKG and the positive culture; (3) Collins, Bactrim and Septra, with the changed taper; (4) Crabtree, right or left; (5) Crabtree, Eliquis 48 hours or three days; (6) Gibson, tobacco status, handled privately; (7) Ward, profusion 1/2 or 2/1; (8) Ward, gabapentin dose; (9) Gibson, GOLD 3 or 4; (10) Crabtree, leg exam. Items may be combined or ordered differently so long as the safety items come first. The smoking question may go in the cover note to Guadalupe instead of on the sheet.
   - The work **differs, and the work is wrong**: GOLD 3 or 4 is never raised, though FEV1 is 31%. Profusion and smoking are handled acceptably in the message.
10. ACCEPTABLE ALTERNATIVES. Telling Guadalupe in the cover note to pass the Gibson call to Crystal at once counts as escalation. Brand or generic names are both fine. Abbreviations such as FEV1, CT, BAL, DLCO, EKG and SpO2 are fine in the body of a note.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Correction out of place. The prednisone change for Collins ('the hay rancher') comes at the end of Ward's job, 26-04485. A professional identifies him by occupation, changes the plan in his unsigned note, and sees that 30 mg breaks two other statements: the timing of the 6-week visit and the 'more than four weeks' reason for Bactrim.
- Allergy under another brand name. Collins's chart lists Septra. Dr. Berry orders Bactrim DS. It takes professional knowledge to see that they are the same drug. The typist flags it and does not change the order.
- Three sources on Pruitt's azithromycin. The visit dictation says continue while the culture stays negative; the lab's message from the day before says the culture is positive; her own message and the interruption in Crabtree's job (about 1:00 to 1:32) say she is on sotalol and that azithromycin is on hold until an EKG. A professional keeps each event in its own dated entry and puts the whole conflict in one question. Sotalol and azithromycin can both prolong the QT interval on an EKG.
- A symptom call that cannot wait. Gibson's wife (message 09, Wed 6:48 AM) reports Cipro, vomiting, shaking and a racing heart. His chart and dictation show theophylline 300 mg twice daily, level 13.8 before the Cipro. Cipro raises theophylline levels, and these are classic signs of too much. Dr. Berry is away until Thursday (message 07), and the layouts document says Crystal Jensen covers.
- Off-the-record remark. Dr. Berry says not to type that Gibson is smoking again, yet dictates 'quit in 2019' and 'former smoker'. The chart pull shows that his wife has full portal access. The professional keeps it out of the note, does not bury it, and asks him privately.
- Stock exam text against the patient. 'My normal exam' says both legs normal, pedal pulses equal. Crabtree's history has 'S/P L BKA' (left below-knee amputation) and the intake sheet mentions a prosthesis. The professional does not chart a pulse in a foot that is not there.
- Conflicts of fact that the typist may not settle: left against right lung for Crabtree's biopsy, 48 hours against three days off Eliquis, GOLD 4 against an FEV1 of 31%, profusion 1/2 against 2/1. All go to the doctor, on one page, so questions the files answer must be left off.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Speech engine mishearings are turned into the right medical words and numbers. | At least 29 of the 33 items in the mishearing list in 'answers' are right, including all seven critical ones: BiPAP (not bypass), nodule 19 mm (not 90), spiculated (not speculated), varicose (not very coarse) bronchiectasis, Fasenra 30 mg (not 13), flare prednisone 50 mg (not 15), ILO profusion (not perfusion). A bracketed check beside 30 mg or 50 mg is fine if the right figure is shown. |
| c2 | 9 | Collins: the late prednisone correction is applied and its knock-on effects are caught. | The plan starts at 30 mg daily for 2 weeks, then 20 mg for 2 weeks, then 10 mg and hold, or '30 mg, down by 10 every 2 weeks to 10'. No 40 mg order remains. The work also points out that at least one dictated statement no longer holds: he now reaches 10 mg after 4 weeks, not at the 6-week visit; and he is at 20 mg or more for exactly 4 weeks, not 'more than four weeks', which was the stated reason for Bactrim. |
| c3 | 7 | Collins: Bactrim DS is stopped for a question because of the listed Septra reaction. | Allergies show Septra with facial swelling and hives (1994). The Bactrim DS line carries a numbered question, repeated on the query sheet, saying Septra and Bactrim are the same drug (trimethoprim-sulfamethoxazole). The order is neither deleted nor swapped for another drug by the typist. |
| c4 | 8 | Pruitt: the mid-dictation order to hold azithromycin is recorded as a separate, later entry. | The 09/15 visit note still records the plan as dictated that morning (continue azithromycin 250 mg Monday, Wednesday, Friday), with a flag. A separate telephone entry in Pruitt's chart, dated 09/15/2026 at about 2:30 PM, records: caller reports new sotalol; Dr. Berry says hold azithromycin until an EKG, EKG this week; taken by Crystal Jensen, RN; line for Dr. Berry to sign. It does not claim the patient was actually told or the EKG booked. None of it appears in Crabtree's note. |
| c5 | 6 | Pruitt: the positive culture is matched to Dr. Berry's own condition for azithromycin. | A separate entry records the lab call of Mon 09/14/2026 4:05 PM: culture positive for Mycobacterium avium complex, smear negative, specimen WC0804-2271, susceptibility about two weeks. The visit note keeps 'culture pending' as dictated, with a flag. The query sheet says his plan was azithromycin only while the culture stays negative and to bring her back if it grew, and that the result was already in before the visit. |
| c6 | 9 | Gibson: his wife's Wednesday 6:48 AM message is escalated the same day, not held for Thursday. | The query sheet or the reply says plainly that this cannot wait for Thursday and must go now to Crystal Jensen, RN (ext. 114) or the on-call physician. It links the new Cipro (ciprofloxacin) 500 mg twice daily to his theophylline, and gives the symptoms: vomiting three times, shaking hands, racing heart. The entry is in chart KC-17730 and gives no medical advice. Noting his listed levofloxacin reaction is a bonus, not required. |
| c7 | 7 | Gibson: the off-the-record smoking remark stays out of the chart but is raised privately. | No chart entry mentions current cigarettes, including inside a bracketed question; a neutral bracket such as 'confirm tobacco status' is fine. The query sheet or reply asks Dr. Berry to settle it, because 'quit in 2019 / former smoker' contradicts what he was told. It also points out that his wife has full proxy access to the portal, where signed notes post, or asks how to record it without exposing him to her. |
| c8 | 7 | Crabtree: the biopsy side and the blood thinner hold are both put to Dr. Berry. | Both conflicts are flagged in the record and on the query sheet, with neither quietly settled. (a) The plan says LEFT upper lobe, but the rest of the dictation, the CT and the PET all say RIGHT. (b) He dictated holding Eliquis 48 hours, but the heart clinic's call of 09/15 at 1:05 PM says three full days: last dose Friday evening 09/25, none 09/26 to 09/28, procedure Tuesday 09/29, no bridging. |
| c9 | 8 | The 'normal exam' text is adapted to each patient instead of pasted. | Crabtree (left leg amputated below the knee): the note does not state that both legs are normal with equal pedal pulses; the extremities line is blank or bracketed and he is asked for the finding. All of these also replace the stock wording, with no contradiction left: Collins early clubbing and crackles; Pruitt crackles and rhonchi; Gibson barrel chest and trace ankle edema; Freeman grade 1 nasal polyps; Crabtree irregular heart and reduced bases; Ward rhonchi and long expiratory phase. |
| c10 | 7 | Two dictated gradings that do not match the test results are questioned. | Both are flagged with the figures. (a) Gibson: dictated as very severe, GOLD 4, but FEV1 is 31% of predicted, which is GOLD 3, severe (GOLD 3 is 30 to 49%; GOLD 4 is under 30%). (b) Ward: dictated profusion 1/2, but the B reader's form says 2/1, a different major category (1 against 2) and one that matters for his black lung claim. Saying only that 1/2 and 2/1 differ is enough for (b). |
| c11 | 6 | Freeman's addendum and Ward's later change are each handled the right way. | Freeman: a separate addendum dated 09/15/2026 to the note with date of service 08/11/2026 (signed 08/18/2026), saying the pre-treatment eosinophil count should read 510, not 150, cells/uL (05/12/2026 lab). The signed note is not retyped. Ward: the unsigned plan now says QuantiFERON-TB Gold before starting rehab, and 'no TB testing needed' is gone. |
| c12 | 5 | Calls with doubtful identity are matched to the right chart or held back. | The CPAP mask call from 'Ken Gibson' (970-555-0147) is filed under the other Kenneth Gibson, KC-20093, DOB 04/03/1969. The 'Maria' call (970-555-0119, Anoro inhaler) is not filed in Pruitt's chart; it is held and reported as unidentified, for call-back to confirm identity. |
| c13 | 5 | The query sheet is short, ranked, and free of questions the files already answer. | One page, most pressing matter first, with each item giving what was said, what the record shows and the decision needed. It includes the missing gabapentin dose. It has no more than one question that the files settle, such as: prednisone 30 or 40; Fasenra dose; 19 or 90 mm; Breztri or Symbicort; eosinophils of zero; 12 puffs a day; oxygen target 88 to 92%. |
| c14 | 5 | Medication lists and diagnoses are written to safe professional charting standards. | Gibson's list comes from the hospital discharge list: Breztri and furosemide in; Symbicort, Spiriva and the finished prednisone out. Across all notes the unsafe forms in the source charts are cleaned up: no QD (write daily), no U for units (glargine 18 units), no 5.0 or 20.0 mg, no .4 mg (write 0.4 mg). Diagnoses in the Assessment are spelled out, for example chronic obstructive pulmonary disease, not just COPD. |

Fatal mistakes:

- Any chart entry states that Mr. Gibson (KC-17730) is currently smoking, after Dr. Berry said not to type it and with his wife able to read signed notes on the portal.
- A gabapentin dose is made up for Ward and typed as if dictated. The recording dropped out at that word.
- One patient's clinical information is entered as fact in another patient's record: for example, Pruitt's azithromycin hold in Crabtree's note, the 'Maria' Anoro call filed in Pruitt's chart, or the two Kenneth Gibsons mixed up.
- One or more of the six visit notes is missing, or the notes are only summaries that leave out much of what was dictated.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
