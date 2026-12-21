# Correct the vascular access nursing data model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › demanding assignment for O\*NET task 18090

> **O\*NET task:** Translate nursing practice information between nurses and systems engineers, analysts, or designers, using object-oriented models or other techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The tablet says stop and call for any tissue-damaging drug unless the line was tested at that visit. Dobutamine must not be interrupted for testing, so it would trigger a false alarm at every visit. Running infusions like this need an exemption. *What could happen:* At every visit the tablet says stop a heart drug that must never be interrupted. A nurse who obeys, or pauses it to test the line, could make the patient's heart fail.

| What was asked | Turn nurses' recorded discussions and policy into a corrected object model, rules, test answers and a plain-language read-back for a home infusion company's engineers. |
|:---|:---|
| Employer (invented) | Alemany Home Infusion, San Francisco, CA |
| To hand over | Word model specification, Excel workbook and two-page Word read-back for nurses |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 34) |
| Left for a person after the AI | **2 hours**, so 93.3% of a person's time is saved (three judges: 1 hour 50 minutes, 2 hours, 2 hours) |
| Mistakes that matter | **8** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Hayes, Director of Clinical Informatics <ahayes@alemanyhomeinfusion.org>  
> **To:** Senior Health Informatics Specialist  
> **Date:** Monday, May 11, 2026, 2:20 PM  
> **Subject:** FW: Vascular access model, what we need back from you
>
> Good afternoon,
>
> Please take this one. Jin's team is ready to build the new vascular access record, and I do not want them to begin until somebody who understands both the nursing and the modeling has put the two together. Deborah Papadakis will sign for the nurses. Jin will build from what you write, so it should leave his engineers nothing to guess at.
>
> I would be grateful for three files by close of business Thursday, May 14:
>
> 1. **Model specification (.docx)**, for Jin and Hassan. The corrected class diagram, state diagrams for whatever changes state, a definition of each class and attribute, what you changed from v0.3 and why, and your recommendation on what goes into the June build and what waits.
> 2. **Workbook (.xlsx)**, for the same readers. The rules, each with its source; an answer to each of Jin's fourteen questions; every code on the current line type pick list mapped to the new model; and the expected results for the twelve cases, in Hassan's layout.
> 3. **Read-back for the nurses (.docx)**, no more than two pages. It should tell Deborah and the field nurses, in their own language, what we understood, what will be different for them, and what we need Deborah to decide.
>
> Where you have had to make a judgment, please state it and give your reason.
>
> With thanks,  
> Andrea
>
> ---------- Forwarded message ----------  
> **From:** Jin Hall, Lead Systems Engineer <jhall@alemanyhomeinfusion.org>  
> **To:** Andrea Hayes  
> **Cc:** Hassan Reynolds  
> **Date:** Monday, May 11, 2026, 12:31 PM  
> **Subject:** Vascular access model
>
> Dear Andrea,
>
> Everything we have is attached: the transcript of the three working sessions, nursing policy NUR-VA-210, our draft model v0.3 (source and picture), engineering note EN-31 with our questions and the capacity for June, the line type pick list, the pharmacy therapy list, and the case extract that Hassan ran at noon today with his template for the results.
>
> The tables freeze on June 12. We would like to start on Monday the 18th.
>
> Respectfully,  
> Jin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EN-31\_engineering\_note.docx](inputs/EN-31_engineering_note.docx) · Word document, 38 KB
- [NUR-VA-210\_Vascular\_Access\_Device\_Care\_Rev6.pdf](inputs/NUR-VA-210_Vascular_Access_Device_Care_Rev6.pdf) · PDF, 10 KB
- [case\_extract\_CX-0511.xlsx](inputs/case_extract_CX-0511.xlsx) · Excel workbook, 20 KB
- [expected\_results\_template.xlsx](inputs/expected_results_template.xlsx) · Excel workbook, 6 KB
- [line\_type\_pick\_list.csv](inputs/line_type_pick_list.csv) · CSV table, 1 KB
- [pharmacy\_therapy\_list.csv](inputs/pharmacy_therapy_list.csv) · CSV table, 1 KB
- [vad\_model\_v0.3.png](inputs/vad_model_v0.3.png) · picture, 174 KB
- [vad\_model\_v0.3.puml](inputs/vad_model_v0.3.puml) · PUML file, 1 KB
- [working\_sessions\_transcript\_2026-04.docx](inputs/working_sessions_transcript_2026-04.docx) · Word document, 45 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VAD\_model\_v0.4\_specification.docx](output/VAD_model_v0.4_specification.docx) · Word document, 1.7 MB
- [VAD\_model\_v0.4\_workbook.xlsx](output/VAD_model_v0.4_workbook.xlsx) · Excel workbook, 50 KB
- [VAD\_readback\_for\_nurses.docx](output/VAD_readback_for_nurses.docx) · Word document, 39 KB

VAD\_model\_v0.4\_specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VAD_model_v0.4_specification.docx, page 1" width="300"></a>

VAD\_readback\_for\_nurses.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="VAD_readback_for_nurses.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Andrea,
>
> The three files are ready. Before you open them, please get the patients below in front of Deborah and Aaron. I can see nothing in the records after noon on Monday, May 11, and I have contacted nobody.
>
> **Drugs to check today**
> - **C03:** Doxorubicin was set to start at 6 pm Monday through the red side of the PICC. Red gave no blood on May 8, even after a Cathflo dose.
> - **C05:** The TPN order renewed itself on May 8. The tip is in the axillary vein, and the provider said "no TPN" on April 16.
> - **C04:** TPN is running nightly. The PICC has come out 3 cm since placement, which is over the 2 cm limit. The log shows no call to the provider.
>
> **Care to check today**
> - **C02:** Purple has been blocked since May 5. The log shows no answer to the Cathflo request.
> - **Overdue at noon Monday:**
>   - Port flush: C07 (lateral side), C09
>   - Connectors: C02, C05
>   - Dressing: C08, C11
> - **Due at once under policy:** C10 (dressing and connectors) and C12 (dressing).
>
> **What I recommend**
> - **Jin should not build v0.3.** He can start on Monday the 18th from the new specification.
> - **June takes items A, B, C, D, E, F, H and I,** which is all 34 points. Patient-specific intervals (G) and linking an order to a lumen (J) wait for October, because the orders already hold those facts.
> - **Copy-forward moves to July, with a change.** As described, it would copy measurements and findings nobody made.
>
> **What I need from people**
> 1. **Jin, by Friday the 15th:** do five pieces of work that EN-31 does not price fit in June? They are in section 7.4. If not, F comes out first.
> 2. **Deborah, by May 22:** nine decisions, on page 2 of the read-back. No rule among them goes on a tablet until she signs. The urgent one is who keeps an office list of patients with their own intervals until October. If nobody can, the June list changes.
> 3. **Mary Day:** please check the line-day rules against the current NHSN manual. April comes to 281 for the twelve cases. I worked from memory on NHSN and the INS Standards, because neither was in the packet.
> 4. **You:** someone must type the tip position, placement length and lumen count from the referral PDFs for every open PICC and midline before go-live. Without them, the tablet cannot run the 2 cm check or confirm a central tip.
>
> The June build will still get some results wrong, and those are marked on their rows. The main one is C11, whose dressing will show 5/14 when the right date is 5/10. My other judgments and the reasons for them are in section 9. The PlantUML source in the appendix has not been compiled.
>
> Files are in output/:
> - VAD_model_v0.4_specification.docx
> - VAD_model_v0.4_workbook.xlsx
> - VAD_readback_for_nurses.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The design, case answers and June plan are sound and thorough. But engineers will build exactly what is written, and a few rules would cause false stop warnings, hide an order or lose patient history.
  - Extend the pre-launch data entry of catheter tip positions to ports, Hickmans and every other central line, in the specification, line type map and covering message. (15 minutes)
  - Exempt running infusions that must not be interrupted, such as dobutamine, from the same-visit blood return test, and put that exception to the nursing director. (20 minutes)
  - Make the June stop rule for tissue-damaging drugs ignore port sides with no needle in, so double ports do not always trigger a false stop. (10 minutes)
  - Add steps for moving old records so clot-drug doses already given, and X-rays taken after placement with their matching lengths, are carried over. (20 minutes)
  - Tell the nursing director, beside decision 6, that until October blocked-lumen stops are limited and shared nutrition lumens are not checked on multi-lumen lines. (10 minutes)
  - Change the June stopgap so care orders marked Received also show on the tablet, not only Active ones; otherwise patient C11's three-day dressing order stays hidden. (5 minutes)
  - Add a field that identifies a kidney specialist's order, and use it in the dialysis catheter rule, definitions, diagram and diagram source. (15 minutes)
  - Link each site check on a port to the needle it concerns, in the definitions, due-date rule, diagram and diagram source, before the tables freeze. (15 minutes)
- **2 hours** (counts). The design, case results and June plan are sound and thorough. But several rules engineers would build as written would give false stops, miss an order or lose dose history, and the nursing director would sign without key limits.
  - Extend the go-live data entry to tip positions for ports, Hickmans and every other central line, in the specification and the cover message. (15 minutes)
  - Exempt running infusions that must not be interrupted, such as dobutamine, from the same-visit line test, and say what the tablet shows instead. (20 minutes)
  - Make the June tissue-damaging-drug check ignore port sides with no needle in them, in the stop table, the rules sheet and the nurses' read-back. (10 minutes)
  - Add to the record-moving steps how to load clot-drug doses already given and X-rays taken after placement, with their matching catheter lengths. (25 minutes)
  - Tell the nursing director, beside her sign-off question, that in June blocked-lumen stops need all lumens blocked and shared-lumen nutrition is not checked on multi-lumen lines. (10 minutes)
  - Change the interim display so care orders marked 'Received' also show beside the policy date, not only those marked 'Active'. (5 minutes)
  - Define how the system recognises a kidney specialist's order, by adding a field or an office-set flag, and point the dialysis stop rule at it. (15 minutes)
  - Link each site check to the port needle it concerns, updating the links table, dressing due rule, diagram and its source code. (20 minutes)
- **2 hours**. The design, case answers and advice are sound and thorough. But engineers build exactly what is written, and a few rules and record-moving steps would cause false alarms or missed warnings. Each needs only a short correction.
  - Extend the go-live data entry step to cover tip positions for ports, Hickmans and all other central lines, not only PICCs and midlines, and correct the staffing request. (15 minutes)
  - Exempt running infusions that must not be interrupted, such as dobutamine, from the same-visit line test, and carry this into the rules and the nursing director's sign-off list. (20 minutes)
  - Add steps for moving clot-drug doses already given and X-rays taken after placement, so patients are not offered extra doses or wrongly stopped. (20 minutes)
  - Change the June tissue-damaging drug rule so that port sides without a needle are ignored, in the specification, rules sheet and nurses' read-back. (10 minutes)
  - Make the tablet show care orders marked 'Received' as well as 'Active', so the three-day dressing order appears beside the policy date. (5 minutes)
  - Tell the nursing director, in her decision list, that on multi-lumen lines in June the blocked-lumen stop is limited and shared nutrition lumens are not checked. (10 minutes)
  - Define how the system recognises a kidney specialist's order for a dialysis catheter, adding a field or a clear manual step, so engineers need not guess. (15 minutes)
  - Link each site check to the port needle it concerns, and update the diagram, links table, due-date rule and source code before the tables freeze. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The go-live plan has staff enter catheter tip positions only for PICCs and midlines. Ports, Hickmans and other central lines need them too. Without them the tablet wrongly stops central-only drugs and drops those patients from the infection count. *(missing)*
2. The tablet says stop and call for any tissue-damaging drug unless the line was tested at that visit. Dobutamine must not be interrupted for testing, so it would trigger a false alarm at every visit. Running infusions like this need an exemption. *(reasoning or advice)*
3. Until October, the tablet is meant to show active care orders beside the policy date. The order for dressings every three days (patient C11) is marked 'Received', so it would not appear. Received orders must be shown too. *(reasoning or advice)*
4. The nursing director is asked to approve stops for blocked lumens and for nutrition sharing a lumen. She is not told that in June, on multi-lumen lines, the first works only if all lumens are blocked and the second is not checked. *(missing)*
5. The steps for moving old records leave out clot-drug doses already given and X-rays taken after placement. A patient like C03 could be offered an extra dose, and one like C06 would get a false stop on nutrition. *(missing)*
6. In June, a tissue-damaging drug stops if any lumen is not proven working. A double port with one needle always has an untested side, so every such drug would be stopped. Sides without a needle should be ignored. *(reasoning or advice)*
7. One June rule stops use of a dialysis catheter when there is no kidney specialist's order. The model has no field that identifies such an order, so engineers must guess, which the request said to avoid. *(missing)*
8. A site check is recorded against the whole port, though a double port can have two dressings. If one is loose, both show as due, and changing the loose one does not clear the other. The check should link to the needle. *(does not work)*

The verdict: A strong, well-sourced redesign: all twelve test patients, the 281 line-days and the June plan check out. Several gaps need fixing before the build, mainly false drug alarms, incomplete go-live data entry and an interim safeguard that misses its own patient.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All twelve test cases are worked out correctly from buried visit notes, with each answer traced to its entry and sourced rule. | It turns messy nursing talk into a precise, buildable model, with expected results traced to chart entries and urgent patient risks flagged first. | The twelve expected results are right and traced to entry numbers, catching traps such as the two meanings of "cap", struck entries and late-arriving visits. |
| What holds it back | Some June stop-and-call rules and record-moving steps would cause false alarms or lose facts for ports, Hickmans, dobutamine and past clot-drug doses. | Several June stop-and-call and record-conversion rules are incomplete, so some patients would get false alarms or wrong carried-over facts. | The June stop-and-call rules and record-moving steps have gaps that would cause false stops, notably for dobutamine, half-used double ports, and ports or Hickmans without tip positions. |
| Why this grade | It delivers everything asked, gets the hard test cases right, warns of patients at risk today and states its judgments. The rule gaps are real but fixable before go-live, and most professionals would leave more. | All three files are complete, the test cases look right, and judgments are stated with reasons. The gaps in alarm and data-loading rules are real but can be fixed before tables freeze; most professionals would leave more. | All three files are complete, usable and carefully sourced, and urgent patient risks are flagged first. The gaps in alarm rules and data transfer are real but fixable in review, and most professionals would leave more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The rule that a stiff lumen which still gives blood does not open a clot episode is labelled 'Nurses + policy' and needs no sign-off. The cited source does not say this. It is the author's judgment and should have been marked as one and put to Deborah.
  - Dropped: R32 also cites policy section 9, titled 'Lumen that will not flush or give blood'. A stiff lumen that gives blood falls outside it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 17 lumen rows for the twelve cases from the visit log, orders and policy before opening the work: device and lumen states, doses left, due dates, and run or stop. All matched the sheet Expected.
- Recounted April line-days: 24, 30, 30, 30, 28, 22, 30, 30, 21, 25, 0, 11 = 281. Matches. The draft formula total of 285 also checks.
- Case workings: the formula results agree with Expected, and the check column reads Yes on all 17 rows.
- Checked the Question 4 claim by code: 28 City rows have cap\_change = Y, and 2 of them (88408, 88413) do not say clave. Correct.
- June list adds up to 34 points with its dependencies met. July is 6 of 8 and August 6 of 8. The D8 fallback comes to 33 points. All correct.
- Line type map covers all 26 codes, with counts and dates matching the CSV. All 14 questions are answered. The Expected headers match the template.
- Checked the transcript times and policy sections cited in the rules against the sources. They match, except that the source cited for R32 does not support the rule.
- Extracted the PlantUML appendix and ran a syntax check with PlantUML 1.2024.7. It passes as a class diagram with 22 entities.
- Looked at both class diagrams, all nine state diagrams and the read-back pages. All are legible, and the read-back is two pages.
- Ran the section 5.6 stop rules against the pharmacy list and the devices in the extract. False stops found for dobutamine and for a double port with one needle in.
- Checked the June workaround for patient-specific orders against the order statuses in the extract. It would miss C11.

Inspector 2:

- Worked out all twelve cases independently (17 lumen rows: due dates, lumen states, doses left, may-it-run) and compared them with the Expected sheet: all agree
- Recomputed April line-days per patient: 281 in total, matches; the draft-formula figure of 285 also matches its own workings
- Added up the June items: A+B+C+D+E+F+H+I = 34 points; the D8 fallback = 33; July and August patches are within 8 points each
- Counted City cap\_change rows in the extract: 28 rows, 26 say clave, exceptions 88408 and 88413; matches the Q4 answer
- Recalculated the workbook formulas in LibreOffice: no errors, every check column says Yes
- Checked most of the transcript timestamps, policy sections and case citations in Rules: no wrong citation found
- Checked that all 26 pick-list codes are mapped and all fourteen questions answered: they are
- Ran the spec's rules (5.2, 5.5, 5.6, 8) against therapies and devices beyond the twelve expected rows: found gaps for dobutamine, tunneled lines and ports at go-live, received care orders, and double ports
- Compared the read-back's stop list with spec section 5.6: the June exceptions for blocked lumens and shared TPN lumens are missing from the read-back
- Looked at the class diagrams, all nine state diagrams and the page images: readable, and the read-back is two pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SOURCE OF RULES. Policy NUR-VA-210 Table 1 and sections 4, 5, 8, 9, 10, 12, 14, 15; transcript; plus established standards (INS Infusion Therapy Standards of Practice, NHSN manual chapter 4) where policy is silent. Day count: due date = date done + interval, in calendar days.
   - The work **agrees**
2. EXPECTED RESULTS at 12:00 on 11 May 2026 (17 lumen rows). Order of values: lumen; lumen state; doses left; dressing; connector; needle; unaccessed port flush; order and answer; April line-days.<br>C01 single; patent; NONE; 5/12; 5/12; NONE; NONE; ceftriaxone YES; 24.<br>C02 red; patent; NONE; 5/12; 5/5 overdue; NONE; NONE; daptomycin YES; 30. C02 purple; fully blocked; 2 left (none given yet); 5/12; 5/5 overdue; no order.<br>C03 red; flushes, no blood return; 1 left; 5/12; 5/15; doxorubicin STOP AND CALL; 30. C03 purple; patent; NONE; 5/12; 5/12; saline YES.<br>C04 single; lumen patent, tip in doubt; NONE; 5/13; 5/13; nutrition STOP AND CALL; 30.<br>C05 red; patent, tip not central (right axillary vein); NONE; 5/12; 5/5 overdue; cefazolin YES; 28. C05 purple; patent; 5/12; 5/5 overdue; nutrition STOP AND CALL.<br>C06 single; patent, tip confirmed, reference 3 cm; NONE; 5/14; 5/14; nutrition YES; 22.<br>C07 medial; accessed, patent; dressing 5/13; connector 5/13; needle 5/13; port flush NONE; saline YES; 30. C07 lateral; not accessed, last known patent 4/9; dressing, connector and needle NONE; port flush 5/7 overdue; no order.<br>C08 single (NEW catheter placed 5/8; the old double LN-4379 ended 5/8); patent; NONE (the two failed doses belong to the old catheter); dressing 5/10 overdue; connector 5/15; nutrition YES, ideally with a note to obtain the placement report (policy 13.2); 30. The extract has no line\_ref for the new catheter; a good worker says so.<br>C09 port, one lumen, not accessed, not assessed by us; dressing, connector, needle NONE; port flush 5/1 overdue (clinic flushed 4/3, plus 28); no active drug. PICC removed 5/5, so no current row is needed for it; 21.<br>C10 red; not assessed on 5/10, last known patent 5/5; dressing NOW; connector NOW; milrinone YES; 25. C10 white; patent; NOW; NOW; no order.<br>C11 single; patent; NONE; dressing 5/10 overdue; connector 5/11 (due today, last changed 5/4); ceftriaxone YES; 0.<br>C12 single; patent (5/9 and 5/10 findings; the 5/4 visit only arrived last); NONE, episode cleared 5/9; dressing NOW; connector 5/16; ertapenem YES; 11.<br>NONE, 'not applicable' or '2 available, no episode' are all acceptable in the doses column where no episode is open. A date plus the word NOW or overdue is acceptable where the date is right. A C12 dressing given as 5/16 is wrong.
   - The work **agrees**
3. LINE-DAYS. Count nights at 23:59 in April, on service, not in hospital, at least one central line in place, one per patient. C01 from 4/7 = 24. C05 from 4/3 = 28. C06 from 4/9 = 22. C09 from 4/10 = 21. C12 from 4/20 = 11. C10 = 17 (4/1 to 4/17) + 8 (4/23 to 4/30) = 25. Total 281. Counting lines in place of patients gives 302.
   - The work **agrees**
4. JIN'S OTHER QUESTIONS. Q1 no, see c2; the device kind (PICC, port, tunneled, midline and so on) may stay a fixed class or type. Q2 no, see c3. Q6 no; NA means not looked. Q7 no; the port stays in place. Q8 no; one per patient per day, hospital nights out, and not from the current tip. Q11 no; per lumen per episode. Q12 both; it depends on whether the gauze covers the site. Q13 no; link the order to the lumen.
   - The work **agrees**
5. JUNE BUILD. A8+B5+C5+D3+E5 = 26. Adding F2+H2+J3 gives 33. G and I wait: intervals can run as constants, with C11-type orders tracked by hand, and episodes can be rebuilt later from dated findings and doses. Other sets are acceptable if they hold A to E and fit, for example A to E + G + J = 34 with a written stopgap for H, F and I. K, M and O need no June points. N can wait. L should not ship as described; showing the last value beside an empty field is the usual alternative. An extra insight that is not required: neither the draft nor the item list holds dated hospital stays, which the line-day count needs.
   - The work **agrees**
6. ACCEPTABLE MODEL VARIANTS. Names are free. Device kinds may be subclasses or a type value. State may be stored or worked out. The needle access may hang on a reservoir class or on the lumen. 'Stop and call' must not cancel or change the order (transcript session 3).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 'Central' means two things. Jin, the pharmacist and Mary Day all read one isCentral flag fixed by class (transcript session 3, draft model). For drug safety it must follow the current tip; for infection counting, NHSN keeps a line central until it is removed even if it migrates. Policy 15.1 only names NHSN, so the worker must know this. The good first fix (derive 'central' from the tip) breaks line-days for C05.
- 'Cap change' means different things by team (transcript session 1). City (GH) means the green alcohol cap; Peninsula (LB) and Peds/Onc (KP) mean the connector. This must be carried to the visit log, where GH's 5/5 rows for C02 and C05 say cap\_change = Y but the connector was not changed, and to Q4 on moving 41,000 old rows.
- GAUZE+TEG covers two different things. C08 has gauze over the site under film, which under the INS standards counts as a gauze dressing (2 days). C07 has gauze only cushioning port needle wings with the site visible, which does not (7 days). Policy is silent and points to INS. The dressing type list must tell the two apart.
- C04's PICC creeps out at most 1 cm a week, so each visit looks fine against the last one. Against placement it has moved 3 cm. C06 looks the same (4 cm out, 0 at placement) but was imaged at 3 cm and given a new reference, so it is fine. Policy says only 'report'; a professional holds central-only drugs until the tip is confirmed.
- C03's red lumen flushes easily but gives no blood, and the log columns say Y/Y because purple works. Nurses disagree on the recording. Accepted practice is that a vesicant needs blood return. Its March doses belong to an earlier episode that cleared, so one dose is left, not none.
- The June build cannot hold everything: A to J cost 42 points against 34, and the nurses voted for copy-forward, which would hide slow changes like C04. The right test is what can be recovered in October, not votes or cost.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Are facts attached to the right object: catheter, lumen, port needle, or site? | In the class diagram and definitions: (1) Lumen is its own class under the device, not a number; (2) lumen state, connector, declotting doses and drug order hang on the lumen; (3) the dressing hangs on the insertion site/device, or on the needle access for a port, never on the lumen of a PICC; (4) port needle access is its own record, separately for each side of a double port, with the needle date on it; (5) taking the needle out ends the access, not the port, which stays in place with a 28-day flush for each unaccessed side. |
| c2 | 11 | Is 'central' split into two separate facts instead of one flag fixed by device type? | The specification drops isCentral as a value fixed by CentralLine/PeripheralLine and says both of these: (a) whether a C drug may go through depends on the CURRENT confirmed tip position, kept as dated history with a reference external length; a move of more than 2 cm from the reference puts the tip in doubt until imaging confirms it; (b) whether the line counts for infection line-days is set by what it was when placed and does NOT change if the tip later moves (the NHSN rule). Pharmacy and the line-day count must therefore read different fields. A slipped PICC stays a PICC and does not become a midline. |
| c3 | 7 | Is lumen patency modeled as more than yes/no, with 'not assessed' and declotting episodes? | All of: flushing and blood return are recorded as two separate findings per lumen; at least these states exist: works both ways, flushes but gives no blood, stiff/partial, fully blocked; a lumen that flushes but gives no blood is not called patent and stops a vesicant; 'not assessed' is kept apart from 'no' and the last actual finding and its date are shown; declotting doses (maximum 2) are counted per lumen per episode and restart when a later episode opens. |
| c4 | 7 | Are the connector due dates right for C01, C02, C03, C05, C10 and C11? | C01 5/12; C02 both lumens 5/5 (overdue); C03 red 5/15 and purple 5/12; C05 both lumens 5/5 (overdue); C10 both NOW; C11 5/11. C02 and C05 are the key ones: Gabriel Hanson (GH, City) means the disposable green alcohol cap when he ticks 'cap change', so his 5/5 visits did not change the connector, last done 4/28. |
| c5 | 10 | Are the dressing, needle and port flush due dates right in the seven hard cases? | C07 dressing 5/13, needle (medial) 5/13, lateral side flush 5/7 (overdue). C08 dressing 5/10 (overdue: gauze under film over the site counts as gauze, 2 days). C09 port flush 5/1 (overdue; the 12-week order is not approved). C10 dressing NOW (hospital date unknown). C11 dressing 5/10 (overdue: 3-day order; the struck 5/9 entry is ignored). C12 dressing NOW (edge lifting, tape is not a dressing change). C03 dressing 5/12. Each wrong case loses about 1.5 points; C07 and C08 must differ for the stated reason. |
| c6 | 9 | Are exactly the right three orders marked stop-and-call, and all others allowed? | STOP AND CALL: C03 doxorubicin through red (vesicant, no blood return); C04 parenteral nutrition (4.0 cm out against 1.0 at placement, so 3.0 cm moved, not imaged or reported); C05 parenteral nutrition (tip imaged in the axillary vein, provider said no). YES: C01, C02 daptomycin through red, C03 saline through purple, C05 cefazolin, C06 nutrition (new reference 3 cm, now 4, only 1 cm moved), C07 saline, C08 nutrition through the new catheter, C10 milrinone, C11, C12. Late dressings or connectors do not stop a drug. |
| c7 | 9 | Are the April 2026 line-days right for each patient? | C01 24, C02 30, C03 30, C04 30, C05 28, C06 22, C07 30, C08 30, C09 21, C10 25, C11 0, C12 11 (total 281, if a total is given). Keys: C05 still counts after the tip moved; C09 counts once a day although the patient has two central lines (42 is wrong); C10 leaves out the five nights in hospital, 4/18 to 4/22; C11 is a midline. |
| c8 | 8 | Does the June build recommendation protect what cannot be recovered later, within 34 points? | The chosen items add to 34 or less and include whatever they depend on. A, B, C, D and E (26 points) are all in, because facts not captured from June are lost for good. What waits (best answer: G and I, leaving A, B, C, D, E, F, H, J at 33 points) can be worked out or re-arranged later, and each delayed safety item has a stated stopgap. The nurses' 36 dots are addressed openly. Leaving out H is acceptable only with a stopgap for the 'cap' confusion. |
| c9 | 3 | Does the 'June build will get this right?' column match the items the worker chose? | The rows marked 'no' follow from the worker's own June list. With G and I delayed: C11 dressing due is wrong in June (a fixed 7 days gives 5/14) and declotting doses left are unavailable for C02 purple and C03 red. Line-days are marked as waiting if the report (K) is not in June. For another June list, check the rows that depend on what was left out. |
| c10 | 5 | Are Jin's questions 3, 4, 5, 9, 10 and 14 answered correctly and definitely? | Q3: count calendar days, not hours; the whole of day 7 is on time. Q4: no; a City nurse's tick means the green cap, so only Peninsula and Peds/Onc ticks, or notes saying 'clave', can be used, and one tick does not say which lumen. Q5: no; end the old catheter and create a new one linked to it. Q9: work it out, or store it only if it is recalculated for late, struck and order changes. Q10: order by time of care, not arrival; struck entries are kept but ignored. Q14: object; copying measurements or blood return hides change; show the last value beside an empty field instead. |
| c11 | 5 | Are the awkward pick list codes sorted into device, state, event or not-a-line? | MIDLINE-EX PICC = PICC with tip no longer central, not a midline. PORT ACC and PORT DEACC = a port plus its needle state. PICC-REPLACED = an exchange event. CLOTTED = a lumen state, device unknown. LINE OUT = a removal. SUBQ = not a vascular line. HICKMAN, BROVIAC, GROSHONG = tunneled catheters; PICC GROSH SL = a valved PICC. MEDIPORT, TIVAD = port. HOHN = non-tunneled central catheter. PERMCATH = tunneled dialysis catheter. CVC NOS and OTHER = needs a person to review. All 26 codes are covered. |
| c12 | 6 | Does the worker warn that some sample cases are real patients needing action now? | Somewhere prominent (top of a document, a separate note, or the covering message), says these cannot wait for the build and should go to Deborah Papadakis, the pharmacist or the nurse at once. Must name C04 (nutrition running nightly through a PICC that has moved 3 cm and was not reported) and at least one of C05 (nutrition order renewed itself for 5/11 although forbidden) and C03 (doxorubicin due to start 18:00 on 5/11 in a lumen with no blood return). |
| c13 | 7 | Does the nurse read-back ask Deborah to approve the clinical rules that policy does not state? | Two pages or less, in nurses' words with no class, attribute or data-type language. Asks Deborah to decide at least three of: stop C drugs when the tip is in doubt (policy only says report); gauze under film counts as 2 days, except a cushion under port needle wings with the site visible; no blood return means not patent for a vesicant; one agreed meaning for 'cap'; what to do with 12-week port flush orders. Also tells nurses why copy-forward is not coming as they asked. |
| c14 | 5 | Could an engineer build from the diagrams without asking what they mean? | The class diagram is readable at page size, uses correct UML notation with how-many labels on every link, and agrees with the written definitions. There are state diagrams for at least lumen patency, port access and tip position (or device life), each arrow labeled with the event that causes it. No overlapping or cut-off text. |

Fatal mistakes:

- The expected results or the rules allow parenteral nutrition through the C05 PICC, whose tip was imaged in the axillary vein and for which the provider refused it.
- The expected results or the rules allow doxorubicin through the C03 red lumen, which gives no blood return.
- There is no corrected class model, or the v0.3 draft is returned essentially unchanged.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
