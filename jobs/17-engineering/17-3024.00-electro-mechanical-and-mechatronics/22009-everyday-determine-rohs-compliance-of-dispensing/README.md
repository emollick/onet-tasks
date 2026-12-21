# Determine RoHS compliance of dispensing machine parts

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electro-Mechanical and Mechatronics Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22009

> **O\*NET task:** Determine whether selected electromechanical components comply with environmental standards and regulations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether 31 parts for an industrial vending machine meet EU hazardous-substance rules, complete the determination form, and write to suppliers about the problems. |
|:---|:---|
| Employer (invented) | Waynedale Dispensing Systems, Inc., Fort Wayne, IN |
| To hand over | Completed Excel determination form and Word file of supplier messages |
| Time a person needs from scratch | **12 hours** (three estimates: 10, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#toolaisle-48e-eu**  |  Tuesday, 14 July 2026
>
> **Rebecca Singh**, 8:12 AM  
> Jamal, I need the RoHS determination on the ToolAisle 48E. It's 31 parts, everything new or changed for the EU machine. List is `TA48E_EU_parts.xlsx`. Work it to QWI-27 Rev F.
>
> **Rebecca Singh**, 8:13 AM  
> Fill in QF-118, all three tabs, and send it back as .xlsx. Every part gets a code. Keep the basis short, but an auditor has to be able to follow it back to the paper.
>
> **Jerry Robinson**, 8:16 AM  
> XRF export is in the folder. Two sessions, 8-9 June and 6-7 July. The lab report covers what I sent out after the June one. Nothing from July has gone to the lab.
>
> **Delia Luna**, 8:21 AM  
> Supplier declarations are all in one PDF, alphabetical. That's everything I've got from them.
>
> **Delia Luna**, 8:22 AM  
> Where the supplier has to fix something, I need a message I can send as is. One per supplier, with all their parts in it. Say what's wrong and exactly what we want back. Answers due 31 July. Put them all in one Word file.
>
> **Rebecca Singh**, 8:24 AM  
> Yes, both please. Workbook and Word file by noon Friday. Homer freezes the BOM Monday, and he'll look at the N parts first. First machines ship to Rotterdam 14 September.
>
> **Folder:**
> - `TA48E_EU_parts.xlsx`
> - `QWI-27_RevF_Restricted_Substances.docx`
> - `QF-118_RevD_blank.xlsx`
> - `XRF_TA48E_export.csv`
> - `Lab_report_GMA-26-04417.pdf`
> - `Supplier_declarations_TA48E.pdf`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Lab\_report\_GMA-26-04417.pdf](inputs/Lab_report_GMA-26-04417.pdf) · PDF, 44 KB
- [QF-118\_RevD\_blank.xlsx](inputs/QF-118_RevD_blank.xlsx) · Excel workbook, 15 KB
- [QWI-27\_RevF\_Restricted\_Substances.docx](inputs/QWI-27_RevF_Restricted_Substances.docx) · Word document, 41 KB
- [Supplier\_declarations\_TA48E.pdf](inputs/Supplier_declarations_TA48E.pdf) · PDF, 621 KB
- [TA48E\_EU\_parts.xlsx](inputs/TA48E_EU_parts.xlsx) · Excel workbook, 10 KB
- [XRF\_TA48E\_export.csv](inputs/XRF_TA48E_export.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QF-118\_TA48E.xlsx](output/QF-118_TA48E.xlsx) · Excel workbook, 28 KB
- [TA48E\_Supplier\_messages.docx](output/TA48E_Supplier_messages.docx) · Word document, 40 KB

TA48E\_Supplier\_messages.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TA48E_Supplier_messages.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TA48E_Supplier_messages.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca, Delia: I've completed QF-118 (all three tabs) and written the supplier messages. Of the 31 parts, 20 can be built into an EU machine: 9 are C, 10 are CE and 1 is B. Another 5 are N and 6 are H.
>
> **N: not compliant (Homer, these first)**
>
> | Part | Problem | Fix |
> |---|---|---|
> | 40-1131 idler pulley | Lead is 4,460 and 4,510 ppm; the 6(b)-II cap is 4,000 | Kessinger remakes from lower-lead bar |
> | 42-2012 motor driver board | J4 solder is about 36 % lead; the certificate says SAC305 | Hollister supplies corrected boards |
> | 42-2031 relay | Contact is 9.75 % cadmium; 8(b)-I does not cover relays | Change the part; Tavish's cadmium-free TR-10S-24 is the candidate |
> | 43-3001 door lock solenoid | The yellow chromate failed the Cr VI test at 0.21 µg/cm² | Yulong changes the finish |
> | 45-5006 cord grommet | DEHP is 2.14 %; the limit is 0.1 % | Pell Lake changes the material |
>
> **Before Monday's freeze:** don't freeze the relay as TR-10-24. TR-10S-24 still needs a fit and rating check, and its own QF-118 line. The solenoid and grommet part numbers may also change.
>
> **H: on hold**
> - **Supplier paperwork:** 40-1122 elevator drive, 42-2021 badge reader and 43-3005 fan.
> - **Our lab (Jerry):**
>   - 42-2038 E-stop: PBB/PBDE test, 1 piece.
>   - 44-4005 hinge: Cr VI test, 2 more leaves.
>   - 45-5001 harness: phthalate test, 1 harness. Pell Lake also owes a ten-substance letter for this part.
>
> **Delia:** there are seven messages, one per page, signed with your name. Castellan gets none because the hinge is ours to close. Five messages ask the supplier to stop shipping the failed part, so check you're happy with that before sending.
>
> **Please check**
> - **Reviewed by** is blank for whoever signs. I used 14 July 2026 as the review date.
> - **Lab dates** of 7 August are my estimate. The last job took 18 days from receipt to report, so samples need to reach the lab by 20 July.
> - **Exemptions** are confirmed only through 30 November 2026. The 14 September shipment is fine, but check QL-09 for the 10 CE parts before shipping any machines after that date.
> - **40-1130 drive pulley** passes at 3,580 ppm, but it is the same alloy as the failed idler. Check the mill cert on each new lot.
>
> Files are in output/:
> - QF-118_TA48E.xlsx
> - TA48E_Supplier_messages.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 31 parts are coded soundly and trace back to the evidence. The supplier messages are clear enough to send. The three suppliers' existing declarations already cover all ten substances, and the blank reviewer box is for the reviewer to sign.
- **Nothing** (counts). All 31 parts are coded correctly and trace to the evidence. The supplier messages are clear and sendable. The three suppliers' existing declarations already cover all ten substances, and the blank reviewer box is simply filled at sign-off.
- **Nothing**. All 31 part decisions hold up against the readings, lab report and supplier papers. The three loosely worded requests go to suppliers whose current papers already cover all ten substances, and the reviewer's name is added at sign-off.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The requests for new declarations on the Yulong solenoid, Hollister board and Kessinger pulley do not say they must cover all ten restricted substances. The first two also do not ask for exemptions to be named. The company's procedure requires both. *(missing)*
2. The "Reviewed by" box on the determination form is blank although the review date is filled in. It should carry the reviewer's name or a note that it awaits sign-off. *(missing)*

The verdict: All 31 parts are coded correctly, every screening reading matches the source data, and the seven supplier messages are clear and ready to send. The only flaws are a blank reviewer name and three declaration requests that leave out some required wording.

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
| What it does best | All 31 parts are coded correctly, including the close calls, and each basis points to the reading, lab specimen or declaration behind it. | All 31 parts are coded correctly, and each code traces to a reading number, lab specimen or declaration page that an auditor can follow. | All 31 parts are coded correctly, including the near-limit traps, and each code traces to a reading, lab specimen and declaration page. |
| What holds it back | Three supplier messages ask for new declarations without saying they must cover all ten substances, which could cost another round of letters. | Three supplier messages ask for new declarations without saying they must cover all ten substances, which could cost another round of emails. | Three supplier requests do not spell out that the new declaration must cover all ten substances, and the reviewer's name is left blank. |
| Why this grade | Every part decision is right, including traps most people would trip on somewhere. The seven supplier messages can be sent as they are. The remaining gaps are small wording omissions and one blank reviewer box. | Every part decision holds up against the test data and company procedure, including the borderline ones. The seven supplier messages are specific and can be sent nearly as written. The remaining slips are minor paperwork points. | Every part gets the right decision with a short, traceable reason. The supplier messages can be sent nearly as they stand, with precise requests and fallback dates. Most experienced people would miss at least one borderline reading; the remaining slips are minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 31 parts are coded correctly and trace back to the evidence, and the supplier messages are clear enough to send. The loose wording on two certificates and one lead reading is unlikely to change what suppliers return.
- **Nothing** (counts). All 31 part decisions and 74 readings match the evidence and company rules. Supplier messages are clear and sendable. The loose wording is minor: both suppliers' existing declarations already cover ten substances, and correct solder reads well below the limit.
- **Nothing**. All 31 part decisions match the rules and test evidence, and the supplier letters ask for the right fixes. The loosely worded requests are minor: those suppliers' existing certificates already cover all ten substances, and proper lead-free solder reads well below the limit.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Hollister message and the open-items list accept replacement boards if each solder joint reads under 1,000 ppm lead, without naming a test method. By X-ray screening, the company's own pass line is below 700 ppm, so a reading of 800 would stay on hold. *(reasoning or advice)*
2. The requests for new solenoid and motor-board declarations do not say they must cover all ten restricted substances and name any exemptions. The board request also omits a date. Company rules require all of these, and the other supplier messages mostly spell them out. *(missing)*

The verdict: All 31 parts are coded correctly, every reading is sorted correctly, and the seven supplier messages are clear and ready to send. The only flaws are small: two supplier requests could state more exactly what test reading or declaration wording will be accepted.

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
| What it does best | Every one of the 31 parts is coded correctly, with a short basis citing the reading, lab specimen, declaration page and rule. | All 31 parts are coded correctly, including the borderline ones, and each basis cites the reading, declaration page or lab specimen behind it. | All 31 parts are coded correctly, including the near-limit traps, and each basis traces back to a reading number, lab specimen or declaration page. |
| What holds it back | The Hollister message accepts solder readings under 1,000 ppm without naming a method, and two requests leave out full declaration requirements. | The replacement-board lead criterion and two requests for new declarations are looser than the company's own rules, which could cause a second round with suppliers. | The requests for new solenoid and motor-board declarations do not spell out all ten substances, and the replacement solder limit names no test method. |
| Why this grade | All part decisions hold up against the company rules, including the borderline ones. The supplier messages can be sent almost unchanged, and the cover note warns what not to freeze Monday. Only small wording gaps remain. | Every part got the right decision with evidence an auditor can trace. The supplier messages can be sent nearly as they stand, and the relay is flagged before Monday's freeze. Only small wording gaps remain in two supplier requests. | Every part decision holds up against the company's rules and evidence. The supplier messages are specific and nearly ready to send, and the note flags real freeze and shipping risks. Only small wording gaps remain. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 31 codes independently from QWI-27, the declarations, the XRF export and the lab report: 9 C, 10 CE, 5 N, 6 H, 1 B. Every code matches the submission.
- Recomputed BL/X/OL for all 74 usable XRF readings with code, using the Table 2 limits and 3s: every value, sigma, date and result on the Screening tab matches. QC checks and voided reading 1422 are left out.
- Checked the near-limit cases (40-1122 housing, 42-2024 at 612, 42-2038 Br 288, 43-3005 Br 262, 44-4005 Cr 655, 45-5003 pin at 540): all are sorted correctly.
- Checked the 40-1131 overage against the 6(b)-II cap: 460 and 510 ppm over, against 3s of 210 and 213, so N is correct.
- Checked declaration references, dates, signatures, models, 36-month age, substance coverage and named exemptions against the 16-page PDF: the Y/Part/N entries are right.
- Checked lab specimen results and SVHC flags line by line: they match the lab report and section 9.
- Compared part numbers, descriptions, suppliers and supplier P/Ns with the parts list: no differences.
- Compared the form with the blank QF-118: headings, formulas and dropdowns are intact, and the code counts total 31.
- Open items tab: all 11 N and H parts are listed, with the right closer, test method and piece count. The hinge average arithmetic (two new results totalling under 0.19) is correct.
- Supplier messages: seven, one per page, all needed suppliers covered, and figures, document numbers, dates and contact departments match the inputs. The 31 July deadline is in each.
- Cover message: counts, the 18-day lab turnaround, the 20 July and 7 August dates, the five stop-ship requests and the 30 November exemption date all check out.
- Viewed the Word page images and a rendered Determination page: no clipped or overlapping text that hides content.

Inspector 2:

- Re-sorted all 74 valid part readings against QWI-27 Table 2 in code: every BL/X/OL result, value, sigma, date and test point on the Screening tab matches. QC checks and voided reading 1422 are correctly left out.
- Worked all 31 codes independently from the XRF export, lab report and declarations: all agree (9 C, 10 CE, 5 N, 6 H, 1 B).
- Checked the close calls: 42-2024 Pb 612 vs 628, 42-2038 Br 288 vs 279, 44-4005 Cr 655 vs 634, 43-3005 Br 262 vs 273, and 40-1131 over the 4,000 cap by more than 3s. All are right.
- Checked all 16 declaration pages for signature, date, part numbers, substances, exemptions and PDF page: the references, dates and Y/Part/N entries are right.
- Compared lab specimen results, SVHC flags and exemptions with the sources: all right.
- Compared part numbers, descriptions and suppliers with the parts list, and the form's headings and formulas with the blank: no differences.
- Open items tab: every N and H part is listed, with the right closer, test method and number of pieces. The hinge figure (two new results totalling less than 0.19) is right.
- Supplier messages: seven suppliers are the right set, all figures and document references match, and 31 July 2026 is a Friday. Two small gaps in the acceptance wording are reported below.
- Cover message: the counts, the 18-day lab turnaround, the 7 August estimate and the five stop-ship requests all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Code totals for the 31 parts: C 9, CE 10, N 5, H 6, B 1.
   - The work **agrees**
2. N (5): 40-1131 idler pulley, Pb 4,460 and 4,510 ppm in aluminium (readings 1420, 1421), over the 0.4 % cap of 6(b)-II by more than 3s. 42-2012 motor driver PCBA, J4 hand solder Pb 362,000 and 357,000 ppm (about 36 %, tin-lead), not SAC305 as declared and below the 85 % needed for 7(a). 42-2031 relay TR-10-24, Cd 97,500 ppm in the contact; 8(b)-I is claimed but relays are not on its list. 43-3001 solenoid, Cr VI 0.21 µg/cm², above 0.13. 45-5006 grommet, DEHP 21,400 mg/kg against 1,000.
   - The work **agrees**
3. H (6): 40-1122 worm gearmotor, worm wheel Pb 27,600 ppm fits 6(c) but Brandt & Oehler names only 6(a)-I. 42-2021 badge reader, declaration covers MR-300 and MR-305 models, not MR-310-EU. 42-2038 E-stop, Br 288 ppm (1s 7) is above 300 - 21 = 279, so X, with no lab result. 43-3005 fan, declaration dated 18 March 2022 is more than 36 months old (its Br 262 is BL, limit 273). 44-4005 hinge, Cr 655 ppm is above 700 - 66 = 634 and lab Cr VI 0.11 µg/cm² is inconclusive. 45-5001 harness, six-substance letter and no phthalate lab result on a flexible PVC part.
   - The work **agrees**
4. CE (10) with exemptions: 40-1120 6(a)-I; 40-1130 6(b)-II (3,580 ppm); 40-1134 6(c); 42-2010 7(a) and 7(c)-I; 42-2015 7(a) and 7(c)-I; 42-2018 7(c)-I; 42-2033 8(b)-I (circuit breaker, on the list); 43-3012 7(c)-I; 44-4002 6(c); 44-4011 6(c).
   - The work **agrees**
5. C (9): 40-1140, 40-1141, 42-2024, 42-2036, 43-3002 (Cr VI 0.04), 43-3010 and 43-3014 (Cr X is metallic chromium in stainless), 44-4010 (Cr VI &lt; 0.02), 45-5003 (six-substance letter, phthalate gap closed by lab specimen 11). B (1): 46-6001, Cd 0.0011 %, Pb 0.0038 %, Hg &lt; 0.0001 %, all within Regulation (EU) 2023/1542.
   - The work **agrees**
6. Screening tab: 74 part readings (79 rows in the export less 4 QC checks and voided reading 1422). 17 element results are OL, 12 are X, the rest BL.
   - The work **agrees**
7. SVHC flag Y: lead on 40-1120, 40-1122, 40-1130, 40-1131, 40-1134, 42-2010, 42-2012, 42-2015, 42-2018, 43-3012, 44-4002, 44-4011; cadmium on 42-2031 and 42-2033; DEHP on 45-5006. 42-2021 may be noted as undetermined, since its exemption is claimed only for other models.
   - The work **agrees**
8. Seven supplier messages, answers due 31 July 2026: Brandt & Oehler (declaration naming 6(c)), Hollister (lead-free J4 rework or rebuild, with evidence), Kessinger (pulley from bar certified at or under 0.4 % Pb, or low-lead alloy, with mill cert), Meridian (declaration for MR-310-EU), Pell Lake (ten-substance declaration for the harness, and a grommet free of DEHP), Tavish (compliant relay; TR-10S-24 with AgSnO2 is on its own declaration), Yulong (solenoid with Cr VI-free passivation and test result, and a current fan declaration). Two items are for WDS lab requests instead: PBB/PBDE by IEC 62321-6 on the red E-stop actuator, and Cr VI by IEC 62321-7-1 on two more hinge leaves, averaged with 0.11.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
