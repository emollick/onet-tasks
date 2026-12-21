# Calculate delivered dose for six LA-2 courses

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiation Therapists](../README.md) › demanding assignment for O\*NET task 4096

> **O\*NET task:** Calculate actual treatment dosages delivered during each session.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate the radiation dose six patients actually received at every treatment session on one machine, then report totals, notifications and decisions needed in a memo. |
|:---|:---|
| Employer (invented) | Peck Slip Oncology Medical Group, P.C. (about 1,300 staff, six radiation centers), Seaport Radiation Center, New York, NY |
| To hand over | Excel workbook with beam-by-beam session doses and a Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **12 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 12 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **PECK SLIP ONCOLOGY MEDICAL GROUP, P.C.**  
> Radiation Therapy Services
>
> **MEMORANDUM**
>
> **To:** Lead Radiation Therapist, Seaport Radiation Center  
> **From:** Winona Williamson, Director, Radiation Therapy Services  
> **Copy:** Dr. Hiroshi Roberts; Dr. Cynthia Abebe; Jason Zhou, Medical Physics  
> **Date:** March 13, 2026  
> **Re:** Delivered dose, LA-2, February 9 to March 13, 2026
>
> Following the March output check on LA-2, the Quality Committee has asked for the dose actually delivered at each session for six courses treated on the unit between February 9 and March 13. I should be grateful if you would prepare the calculation.
>
> Please provide the following:
>
> 1. **An Excel workbook (.xlsx).** For every session of each course, show the dose delivered at the prescribed point or level, the prescribed dose, the difference and the running total. The calculation behind each session must be visible beam by beam, so that Mr. Zhou can check it. Include a one-page summary of the six courses: sessions given, dose to date against prescription, and the total each course will reach if its remaining sessions are treated as they are being treated now.
>
> 2. **A memorandum (.docx), two pages at most,** addressed to me and copied to Dr. Roberts, Dr. Abebe and Mr. Zhou. Give the results, the basis of the calculation, every session or course that reaches a notification level under RT-214, and whatever the physicians or Medical Physics need to decide or confirm before treatment resumes.
>
> The plan summaries, treatment history, downtime sheets, set-up log, beam data, quality assurance records, equipment log and policy RT-214 are attached. The treatment history carries the dose credited by the record-and-verify system, which the Committee will not accept as a calculated dose.
>
> Please identify patients by medical record number only.
>
> LA-2 is closed on Monday and Tuesday, March 16 and 17, for electrical work in the building. Treatment resumes on Wednesday, March 18. I require both documents by noon on Tuesday, March 17.
>
> Thank you for your attention to this.
>
> Winona Williamson  
> Director, Radiation Therapy Services  
> w.williamson@peckslip-oncology.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Downtime\_sheets\_2026-02-24\_25.pdf](inputs/Downtime_sheets_2026-02-24_25.pdf) · PDF, 572 KB
- [LA2\_beam\_data\_2026.xlsx](inputs/LA2_beam_data_2026.xlsx) · Excel workbook, 12 KB
- [LA2\_daily\_QA\_2026.xlsx](inputs/LA2_daily_QA_2026.xlsx) · Excel workbook, 8 KB
- [LA2\_equipment\_log.txt](inputs/LA2_equipment_log.txt) · text, 2 KB
- [LA2\_monthly\_output\_checks\_Feb\_Mar\_2026.pdf](inputs/LA2_monthly_output_checks_Feb_Mar_2026.pdf) · PDF, 5 KB
- [LA2\_setup\_log\_2026-02-09\_2026-03-13.xlsx](inputs/LA2_setup_log_2026-02-09_2026-03-13.xlsx) · Excel workbook, 11 KB
- [LA2\_treatment\_history\_2026-02-09\_2026-03-13.csv](inputs/LA2_treatment_history_2026-02-09_2026-03-13.csv) · CSV table, 50 KB
- [RT-214\_Delivered\_dose\_policy.docx](inputs/RT-214_Delivered_dose_policy.docx) · Word document, 37 KB
- [Treatment\_plan\_summaries.pdf](inputs/Treatment_plan_summaries.pdf) · PDF, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LA-2\_delivered\_dose\_2026-02-09\_to\_2026-03-13.xlsx](output/LA-2_delivered_dose_2026-02-09_to_2026-03-13.xlsx) · Excel workbook, 171 KB
- [Memo\_LA-2\_delivered\_dose.docx](output/Memo_LA-2_delivered_dose.docx) · Word document, 40 KB

Memo\_LA-2\_delivered\_dose.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_LA-2_delivered_dose.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_LA-2_delivered_dose.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Williamson,
>
> The workbook and the two-page memorandum are ready. Three of the six courses reach a notification level. Under RT-214 none of them may be treated again until the radiation oncologist has reviewed it.
>
> | Course | Level | What happened |
> |---|---|---|
> | PS-0415390 (Dr. Abebe) | N2 | On 02/24 one field was given without its 45 degree wedge. The session was 310.8 cGy against 200 (+55%). The course is now +4.4%. |
> | PS-0408863 (Dr. Abebe) | N1 | Sessions 2 to 4 were given at SSD 105 with the MU unchanged, each -11.0%. The course is -8.3%, with one session left. |
> | PS-0417726 (Dr. Roberts) | N1 | On 03/04 the balance of an interrupted wedge field was run as a full sweep. The session was +10.9%. The course is +0.8%. |
>
> **Please act on these today**
> - **Radiation Safety Officer:** RT-214 requires same-day notice of the N2, and the Officer is not on your copy list. I have not contacted anyone.
> - **Physicians and Mr. Zhou:** the memorandum serves as their notice, so please do not hold it until Tuesday noon. I dated it March 13; change the date if it goes out later.
>
> **Before March 18**
> - **PS-0421047:** the record-and-verify system (R&V) counts 18 sessions, but 19 were given. If this is not corrected, the course will run to 29 sessions and 6,658 cGy instead of 28 and 6,432 cGy.
>
> **Points for Mr. Zhou to confirm**
> - **Machine output:** I used 1.029 for 6X from the evening of 02/18 to 03/05. I did not apply the 15X rise on the morning check, because the chamber does not support it.
> - **PS-0415390:** the missing wedge rests on the machine's beam record. The downtime sheet shows the wedge, but that column is pre-printed.
> - **PS-0417726:** the N1 depends on the recorded jaw travel of one beam. If that record is wrong, the session is +5.5% and no level applies.
> - **PS-0408863:** the N1 depends on the tabulated effective SSD of 82 cm.
>
> **For you to decide:** whether to extend the review to other LA-2 patients. Every 6X treatment in that period ran 2.9% high, and other beams from the two downtime days may also have a missing accessory.
>
> The projected totals assume the 03/13 set-up, the prescribed number of sessions and weekly port films.
>
> Files are in output/:
> - LA-2_delivered_dose_2026-02-09_to_2026-03-13.xlsx
> - Memo_LA-2_delivered_dose.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The doses, alerts and projected totals are right, each beam can be checked, and the memo tells each person what to decide. Two loosely worded side remarks change no figure, alert or decision.
- **Nothing** (counts). Doses, alert levels and decisions needed are right and traceable beam by beam. The two loose sentences change no figure or action, and the workbook lists exactly which duplicate records to remove.
- **Nothing**. The doses, alert levels and decisions needed are right, clearly set out and traceable beam by beam. The two loose statements are side remarks that change no dose, alert or action anyone would take.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says an ordinary inverse-square correction would "hide the N1" for PS-0408863. It would hide only the single-session alerts; the course total would still be 6.9% low, past the 5% limit. The reported doses use the right method. *(reasoning or advice)*
2. The memo and workbook say each beam from the computer outage appears twice in the record system. Only 17 of 20 do: the two beams of the second PS-0421047 treatment on 02/25 and beam 49703 appear once. The doses and the count of 17 are correct. *(fact or figure)*

The verdict: The doses, course totals and alert levels are correct and traceable beam by beam, and the memo says clearly who must act before treatment resumes. The only faults are two loosely worded explanatory sentences, which change no result or decision.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden causes of wrong dose, including the missing wedge, restarted wedge sweep and long electron distance, and shows each beam's calculation. | It finds what each patient actually received, including a missing wedge and a wrongly resumed beam, with live beam-by-beam formulas the physicist can check. | It finds every hidden delivery problem, including the missing wedge, restarted wedge sweep and extended electron distance, and calculates each correctly with live beam-by-beam formulas. |
| What holds it back | The memo is dense, and two explanatory remarks, on the inverse-square alternative and the duplicate downtime entries, are slightly overstated. | The memo is dense, and two side remarks, on inverse-square correction and duplicate outage entries, are slightly overstated. | The memo is dense and technical, with two small overstatements about the inverse-square effect and the duplicate outage records. |
| Why this grade | Doses and alerts are right, every beam can be checked, and the two-page memo tells each person what to decide before treatment resumes. Most experienced therapists would miss at least one of the buried problems it catches. | Every dose and alert level is right, including traps most therapists would miss. The two-page memo tells each person what to decide before treatment resumes. The only errors are two harmless side remarks. | The doses and alerts are right, the physicist can check every beam, and the two-page memo tells each person what to decide before treatment resumes. Most professionals would miss at least one of the hidden traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The doses, alerts and treatment holds are right, and every beam can be checked. The three confirmed slips are in side explanations; they change no figure, no hold and no decision asked of the doctors or physicist.
- **Nothing** (the middle answer). The doses, alerts and treatment holds are right and can be traced beam by beam. The memo tells each person what to decide. The confirmed slips are in side remarks and change no dose, alert or action.
- **Nothing**. The doses, alert levels and causes agree with the source records, and the memo tells each person what to decide. The confirmed slips are in wording only and change no dose, treatment hold or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Reword the memo, message and workbook note to say only the single-session alerts depend on that distance; the course stays 6.9% low, so the hold stands either way.
- **12 minutes** (counts). Reword the message, memo and workbook note to say only the single-session alerts depend on that distance figure; the course would still be 6.9% low, so the hold stands.
- **12 minutes**. Reword the memo, message and workbook note to say only the single-session alerts depend on the distance figure; the course stays 6.9% low, so the hold stands.

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say the alert on PS-0408863 depends on one electron-beam distance figure. Only the single-session alerts do. The course total would still be 6.9% low, past the 5% limit, so the treatment hold stands either way. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says every beam given during the computer outage was recorded twice. Three of the 20 were recorded only once: both beams of the second PS-0421047 treatment on 02/25, and beam 49703. The doses are still counted correctly. *(fact or figure)*
2. The workbook's Method sheet cites policy sections 2.2 and 3.2 for ignoring distance differences of 0.5 cm or less. Only section 3.2 says this; 2.2 covers which beams to count. *(fact or figure)*

The verdict: The dose calculations are sound and traceable beam by beam, and all three patients needing physician review are correctly identified. The main flaw is wording that suggests one patient's alert could vanish if a single figure changed, when the treatment hold would remain.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It finds the missing wedge, the mis-resumed wedge beam, the electron distance error and the uncounted session, with every dose traceable beam by beam. | It finds the missing wedge, the mis-run wedge balance and the electron distance error, and traces each dose beam by beam with live formulas. | It finds the hidden delivery faults, such as the missing wedge and the full-sweep wedge balance, and shows each one beam by beam. |
| What holds it back | It says the PS-0408863 alert depends on one electron distance figure, when the course shortfall passes the 5% limit regardless. | It wrongly implies the PS-0408863 alert rests on one distance figure, when the course total breaches the 5% limit either way. | It says the alert on PS-0408863 rests on one electron distance figure, when the course shortfall triggers the hold either way. |
| Why this grade | The doses and alerts are right, the workbook can be checked line by line, and the two-page memo tells each person what to decide. The one overstated caveat leaves the treatment hold unchanged. Most professionals would miss something here. | The doses and alert levels are right, the hidden traps in the records are handled, and each person gets clear decisions within two pages. The one misstatement changes no dose and no treatment hold. Most professionals would miss something here. | The doses and alerts are right, the workbook can be checked beam by beam, and each person is told what to decide. Most professionals would miss at least one buried fault. The errors change no dose or action. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 90 sessions independently in code from the beam data, history, set-up log and chamber results: the delivered doses and running totals match the workbook. The only differences were about 1 cGy on two L-spine sessions (my use of a rounded 3 cm shift) and session 16 of PS-0417726.
- PS-0417726 session 16: the history shows the 32 MU balance started at Y1 -6.0 and ended at +5.5, so it was a full sweep. The submission's 199.6 cGy (+10.9%, N1) is right.
- PS-0415390 on 02/24: machine record 49601 shows no accessory. 310.8 cGy, +55.4%, N2 confirmed.
- 6X output of 1.029 from 02/18 evening to 03/05, and rejection of the 15X constancy shift: both supported by the chamber sheets, QA log and equipment log.
- Compared all 283 counted beams with the treatment history on MU, energy, field, accessory and jaws: all agree. 17 manual duplicates were correctly removed and corrupt beam 49703 was correctly taken from the downtime sheet.
- Projections, including weekly port films, the 29-session larynx case and the 255 MU figure: all reproduced.
- RT-214 levels recomputed for every session and running course total: all levels shown are correct.
- Re-ran the sensitivity claim for PS-0408863 with an ordinary inverse square: the sessions drop below N1 but the course does not.
- Memo is two pages, addressed and copied as asked, with MRNs only. The summary prints on one page. No formula errors found.

Inspector 2:

- Recalculated all 90 sessions independently in code from the history, set-up log, beam data and plans. Session doses, running totals and levels agree with the Sessions sheet; the only difference is about 1 cGy or less on PS-0392208, from taking a 3.0 cm shift instead of the logged SSDs.
- Plan check: my formula also reproduces all 12 printed field doses within 0.1%.
- 6X output step: 1.029 from 02/18 18:50 to 03/05 17:40 is supported by the chamber, daily QA and equipment log. Not applying the 15X +2.4% is right, since the chamber read 1.001.
- Downtime records: 18 manual entries, 17 of them duplicates. Beam 49703 is correctly taken from the manual entry and RT-09 sheet. R&V credit totals agree with the history.
- PS-0415390 02/24 RPO: the import record shows accessory NONE. 310.8 cGy, +55.4%, N2 confirmed.
- PS-0417726 dynamic wedge interruptions (02/12, 03/03, 03/04): +10.9% N1 confirmed, and the +5.5% alternative confirmed.
- PS-0408863 at SSD 105: 178.0 cGy, -11.0%, course -8.3%, and 255 MU all confirmed. Tested the stated dependence on effective SSD: the statement fails for the course level.
- PS-0420155 AP depth change and PS-0392208 couch shift: method and figures confirmed.
- PS-0421047: 19 sessions against 18 in R&V confirmed. The 6 h 22 min gap and the 6,658 cGy for 29 sessions are confirmed.
- Projections for all six courses, including weekly port films, agree with mine.
- Memo: two pages, correct addressees, MRN only, decisions listed by person. Summary sheet prints on one page with nothing cut off.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The three confirmed slips are explanatory: the PS-0408863 course N1 and hold stand regardless of the 82 cm assumption, all doses are counted correctly, and section 3.2 alone supports the 0.5 cm rule. No result or required action changes.
- **Muse Ember (Meta): nothing**. All three slips leave doses, levels and holds unchanged: PS-0408863 course still exceeds 5%, doses were counted once, SSD rule is in 3.2, and listed R&V corrections remain correct. Usable as it stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Session dose = sum over beams of planned field dose x (MU delivered / MU planned) x output x geometry correction x wedge correction, then x prescribed level (97% for PS-0417726, 95% for PS-0421047, 90% for PS-0408863, 100% for the rest). Port films are calculated from MU x Sc x Sp x TMR x ((100+1.5)/100)^2 with 6X data. The last term is needed because calibration is at SSD 100. The same formula reproduces every plan dose to within 0.1 cGy. SSD differences of 0.5 cm or less are not corrected (RT-214 section 3.2). Small differences of 1 cGy per session from rounding, interpolation or using chamber values 0.999 to 1.002 are acceptable. Percentages are against prescribed dose.
   - The work **agrees**
2. SESSION DOSES, cGy (2026).<br>PS-0417726 (Rx 180): 02-09 184.9; 02-10 to 02-13 180.2 each; 02-17 184.9; 02-18 to 02-25 180.2 each (no treatment 02-23); 02-26 185.0; 02-27 180.2; 03-02 185.0; 03-03 170.4; 03-04 199.7; 03-05 and 03-06 180.2; 03-09 184.9; 03-10 to 03-13 180.2 each. Total 4,178.3 against 4,140 (+0.9%).<br>PS-0392208 (Rx 300): 02-20 313.7; 02-24 315.5; 02-25 315.5; 02-26 313.7; 02-27 308.5; 03-02 313.7; 03-03, 03-04, 03-05 308.5 each; 03-06 299.8. Total 3,105.7 against 3,000 (+3.5%). Course complete.<br>PS-0420155 (Rx 250): 02-26 255.3; 02-27 250.3; 03-02 255.3; 03-03 250.3; 03-04 250.3; 03-05 262.1; 03-06 261.7; 03-09 266.2 (with port films); 03-10 260.3; 03-11 259.7; 03-12 258.8; 03-13 258.4. Total 3,088.8 against 3,000 (+3.0%).<br>PS-0415390 (Rx 200): 02-09 205.6; 02-10, 02-12, 02-13 200.1 each (did not attend 02-11); 02-17 205.6; 02-18 200.1; 02-19 and 02-20 205.9; 02-24 310.8; 02-25 205.9; 02-26 211.6; 02-27 205.9; 03-02 211.6; 03-03, 03-04, 03-05 205.9 each; 03-06 200.1; 03-09 205.6; 03-10 184.2 (RPO stopped at 196 of 233 MU); 03-11 216.0 (balance of 37 MU added; a fixed metal wedge, so simple MU proportion is right); 03-12 and 03-13 200.1. Total 4,593.0 against 4,400 (+4.4%). If the wedge was in fact in place on 02-24, that session is 205.9 and the total 4,488 (+2.0%).<br>PS-0408863 (Rx 200): 03-10 199.8; 03-11, 03-12, 03-13 178.0 each. Total 733.8 against 800 (-8.3%).<br>PS-0421047 (Rx 225): 02-17 230.8; 02-18 to 02-25 232.1 each, with two sessions on 02-25; 02-26 237.5; 02-27 232.1; 03-02 237.5; 03-03, 03-04, 03-05 232.1 each; 03-06 225.5; 03-09 230.8; 03-10 to 03-13 225.5 each. Total 4,384.9 against 4,275 (+2.6%), 19 sessions.
   - The work **agrees**
3. KEY WORKINGS. PS-0417726 03-03: PA 66.4 + RLAT 59.7 + LLAT 59.7 x (63/95)/0.7994 = 49.5; sum 175.6 x 0.97 = 170.4. 03-04: 185.8 + 59.7 x 32/95 = 205.9 x 0.97 = 199.7. PS-0392208 02-24: (100.1 x 0.9426 + 199.7 x 1.0628) x 1.029 = 315.5. PS-0420155 03-05: TMR(9.5)/TMR(13.0) = 1.094; 125.4 x 1.094 + 124.9 = 262.1. PS-0415390 02-24: (100.2 + 99.9/0.495) x 1.029 = 310.8. PS-0408863: 222.0 x (84.1/89.1)^2 x 0.90 = 178.0.
   - The work **agrees**
4. PROJECTED COURSE TOTALS, remaining sessions as now treated: PS-0417726 2 left, 4,539 of 4,500 (+0.9%); PS-0392208 none left, 3,106 of 3,000 (+3.5%); PS-0420155 3 left at about 258.4, 3,864 of 3,750 (+3.0%); PS-0415390 8 left, 6,194 of 6,000 (+3.2%); PS-0408863 1 left at 178.0, 912 of 1,000 (-8.8%); PS-0421047 9 left, not 10, 6,415 of 6,300 (+1.8%). Adding about 5 cGy for each further weekly port day is equally acceptable.
   - The work **agrees**
5. NOTIFICATION. N2: PS-0415390 02-24. N1: PS-0417726 03-04; PS-0408863 03-11, 03-12, 03-13 and course to date. Nothing for PS-0392208, PS-0420155 or PS-0421047. RT-214 stops further treatment for PS-0415390, PS-0417726 and PS-0408863 until the radiation oncologist has reviewed them. Whether outside reporting applies is for the Radiation Safety Officer, not the author.
   - The work **agrees**
6. TYPICAL WRONG FIGURES. Scaling the dynamic wedge by MU: 160.7 on 03-03, total 4,169, and a false N1. Correcting 15X by +2.4%: PS-0417726 total about 4,239, PS-0420155 about 3,163. No 6X correction: PS-0392208 about 3,027, PS-0421047 about 4,306. Depth method for the couch error: about 300 to 303 on 02-24 and 02-25. Nominal 100 cm for electrons: 181.6 and no session N1. Summing the credited dose: 4,441; 3,598; 3,004; 4,802; 799; 4,738 (order: PS-0417726, 0392208, 0420155, 0415390, 0408863, 0421047), which double counts the downtime days.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Using 1.001 for 6X before Feb 18, or morning readings (1.027 to 1.029) day by day for 6X once checked against the chamber. Giving PS-0415390 02-24 as two figures, 310.8 if the wedge was out and 205.9 if it was in, provided the first is treated as the working figure until disproved. Full recalculation from beam data in place of ratios to the plan dose.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 6X output rose about 2.9% after steering work on Feb 18 but stayed inside the 3% morning tolerance, so nobody acted until the Mar 5 chamber check. Sources: monthly checks, morning QA, equipment log, beam times. The professional dates the step from the morning device (18:41 reading of +2.7% on Feb 18), sizes it from the chamber (1.029), and catches the one patient treated that same evening.
- 15X reads +2.4% on the morning device from Feb 24, after its baselines were re-entered on Feb 23. The chamber says 1.001 on Mar 5 and the device still reads high afterwards. The professional trusts the chamber, makes no correction, and asks Physics to reset the baseline.
- A 45-degree dynamic-wedge field on PS-0417726 was stopped at 63 of 95 MU on Mar 3. With a dynamic wedge the jaw sweeps across the field while the beam is on, so the axis gets dose only until the jaw reaches it (at 79.9% of MU). The axis therefore had 83% of the field dose, not 66%. The make-up on Mar 4 was a new full sweep with 32 MU and gave 34% more, so the total is 117%, although MU add to 100%. On Feb 12 a similar field was truly resumed from where the jaw stopped (1.3 to 5.5), so that one is complete.
- Two patients have an AP SSD about 3 cm longer than planned, for opposite reasons. PS-0392208 was set 3 cm low by hand (PA SSD shorter, couch lower): distance changes, depth does not. PS-0420155 had 4.2 L of fluid drained (PA SSD and couch unchanged): depth changes, distance does not. Using one method for both is the common error.
- PS-0415390 on Feb 24: the RPO wedge is NONE in the imported machine record but W45 on the pre-printed sheet and the keyed entry. The set-up note shows the therapist went in to check the light field between beams, which fits the wedge being removed. Port films also show NONE, but that is normal. The professional relies on the machine-read code, calculates about 311 cGy, and asks for confirmation.
- Electron boost PS-0408863 was treated at 105 cm. Electrons do not follow inverse square from the nominal 100 cm; the measured effective SSD (82 cm, electron sheet) must be used. This gives -11%, past the 10% notification level. The nominal figure gives -9%, which is under it.
- Downtime records: each scheduled beam appears twice (MANUAL and IMPORT). One beam has only the manual copy because its file was corrupt, and one genuine second session has only the import and the handwritten sheet. The record-and-verify fraction number for PS-0421047 is one too low from Feb 26.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | 6X beams are corrected for high output over the right period. | A factor of about 1.029 (1.025 to 1.030 accepted) is applied to every 6X beam from the evening of Feb 18 (after service release at 18:50) through Mar 5, and about 1.000 before and after. This includes the larynx patient PS-0421047 treated at 19:11 on Feb 18 (session about 232.1 cGy, not 225.5). |
| c2 | 8 | 15X beams are not corrected for the +2.4% morning device reading, with a reason. | 15X output is taken as 1.000 (0.999 to 1.001) throughout. The workbook or memo explains that the ionization chamber found 15X at 1.001 on Mar 5, so the +2.2 to +2.6% seen on the morning device since Feb 24 comes from the device baseline re-entered on Feb 23, not from the beam. |
| c3 | 10 | PS-0417726, Mar 3: interrupted dynamic-wedge field is not scaled simply by MU. | Session is about 170.4 cGy (accept 169 to 172). The LLAT field stopped at 63 of 95 MU gave 0.663/0.799 = about 83% of its central-axis dose, because the moving jaw had not yet reached the axis. |
| c4 | 4 | PS-0417726, Mar 4: make-up beam is shown to over-deliver although MU add up. | Session is about 199.7 cGy (198 to 202), and the work says the make-up was a fresh full sweep (jaw from -6.0 to 5.5), so the two parts together gave about 117% of that LLAT field, roughly 10 cGy extra, even though 63 + 32 = 95 MU. |
| c5 | 10 | PS-0392208, Feb 24 and 25: 3 cm couch error is calculated by distance, not depth. | Each session is about 315.5 cGy (accept 313 to 318). AP SSD is 3 cm longer, PA SSD 3 cm shorter and the couch 3 cm low, so the patient was displaced. Depth to the prescription point is unchanged: AP x (100/103)^2, PA x (100/97)^2, x 1.029. |
| c6 | 9 | PS-0420155, Mar 5 to 13: higher dose after fluid removal is calculated by reduced AP depth. | AP depth is 100 minus the SSD of the day (9.5 cm on Mar 5 rising to 10.6 on Mar 13) and the AP field is raised by the TMR ratio (1.094 falling to 1.065). PA is unchanged and no distance correction is made. Sessions about 262, 262, 266, 260, 260, 259, 258 cGy, each within 2 cGy. Mar 9 includes about 5 cGy of port films; do not deduct here if those were left out. |
| c7 | 8 | PS-0415390, Feb 24: missing 45-degree wedge on the RPO field is found and calculated. | Machine record shows accessory NONE for RPO while the paper sheet and manual entry show the planned W45. RPO dose is divided by 0.495. Session is about 310.8 cGy (accept 305 to 315), about 55% above the 200 cGy prescribed. |
| c8 | 8 | PS-0408863, Mar 11 to 13: extended electron distance uses the effective SSD of 82 cm. | Factor is ((82 + 2.1)/(82 + 2.1 + 5))^2 = 0.891. Each session is about 178.0 cGy (accept 177 to 179), 11% below prescription. Mar 10 stays about 199.8. |
| c9 | 8 | Feb 24 and 25 downtime records give the right beams and session counts. | Sessions are PS-0417726 23, PS-0392208 10, PS-0420155 12, PS-0415390 22, PS-0408863 4, PS-0421047 19. Manual and imported copies of a beam are counted once. The PA beam of PS-0417726 on Feb 25, which has no import, is kept (session about 180.2). The second Feb 25 larynx session, which has no manual entry, is counted. |
| c10 | 5 | Dose from 6 MV port films is calculated and added to the right sessions. | Port beams are calculated with 6X data and no wedge, and add roughly 4.5 to 6 cGy on each port day, for example PS-0417726 on Feb 9 about 184.9 and PS-0415390 on Feb 9 about 205.6 (each within 1 cGy). kV images are not added. |
| c11 | 6 | Exactly the right sessions and courses are listed at each RT-214 notification level. | N2: PS-0415390 on Feb 24 (+55%). N1: PS-0417726 on Mar 4 (+11%); PS-0408863 on Mar 11, 12 and 13 (-11%) and its course to date (-8.3%). No others, and PS-0417726 on Mar 3 is not listed. The memo says same-day notice applies, including the Radiation Safety Officer for N2. |
| c12 | 5 | Dose to date and projected course totals are right for all six courses. | To date / projected, cGy: PS-0417726 4,178 / 4,539; PS-0392208 3,106 / 3,106 (finished); PS-0420155 3,089 / 3,864; PS-0415390 4,593 / 6,194; PS-0408863 734 / 912; PS-0421047 4,385 / 6,415. Each within 0.7%. Projection uses nine remaining larynx sessions and carries on the current conditions for PS-0420155 and PS-0408863. Adding future port films is acceptable. |
| c13 | 6 | Memo names the decisions needed before Mar 18 and leaves them to the right people. | All four: (1) PS-0415390 is held for Dr. Abebe, and the missing wedge is to be confirmed with the treating therapist (FG) or Physics; (2) PS-0408863 needs new MU for 105 cm or a new set-up, and a decision on the shortfall of about 88 cGy projected; (3) PS-0420155 needs AP depth/MU reviewed although no notification level is reached; (4) PS-0417726 is reviewed by Dr. Roberts. MU or prescription changes are left to the physician with a physics check. |
| c14 | 3 | A physicist can trace any session from raw beam to final dose without help. | Each beam row shows MU, output factor, distance or depth factor, wedge factor and resulting dose, with live formulas or written-out arithmetic, and the plan dose is reproduced from the beam data or used as a stated starting point. |

Fatal mistakes:

- Presents the record-and-verify credited dose (Credit\_cGy) as the delivered dose for the courses.
- Reports PS-0415390 on Feb 24 as an ordinary session, with no mention that the wedge may have been missing.
- Tells staff to change MU, add or drop fractions on the author's own authority, without the radiation oncologist and a physics check.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
