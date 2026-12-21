# Complete the avionics work order and status record

[All jobs](../../../README.md) › [Repair](../../README.md) › [Avionics Technicians](../README.md) › everyday assignment for O\*NET task 9935

> **O\*NET task:** Keep records of maintenance and repair work.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write up a finished helicopter avionics work order and log entry from technicians' notes, and bring the aircraft's equipment and inspection status workbook up to date. |
|:---|:---|
| Employer (invented) | Cahaba Ridge Air Medical, Birmingham, AL |
| To hand over | Completed work order (Word) and updated avionics status workbook (Excel) |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alejandra Ivanova, Avionics Supervisor <aivanova@cahabaridgeair.com>  
> **To:** Jin Vega <jvega@cahabaridgeair.com>  
> **Cc:** Betty Dean; Carolyn Stallworth  
> **Date:** Friday, March 20, 2026, 7:42 AM  
> **Subject:** N417CR paperwork, WO 26-0347, need it today
>
> Jin,
>
> Ridge 9 is buttoned up but the paper isn't done. Russell and Dennis are both tied up on N422CR today, so you're writing it up from their notes.
>
> I need two things:
>
> 1. The work order, completed, as a Word file. Use the form Planning opened (attached). Fill in Parts A through F, all ten items, including the one Russell found in the shop. In Part G put in what you can. Part F is the airframe log entry, so write it ready to print and stick in the book.
> 2. The Avionics Status Record, brought up to Rev 43 and dated today. Same workbook, same layout.
>
> Leave signatures and sign-off dates blank. Russell and Dennis will sign their own blocks after lunch, then Betty goes through the package at 3:00. Astrid picks the aircraft up for Cullman tomorrow at 7, and it doesn't move until the book is signed.
>
> Write it to GMM Chapter 8. Carolyn has the FSDO in for a records look next month and this is one they could well pull, so the two files need to agree with each other and with the tags.
>
> Attached:
>
> - WO_26-0347_N417CR.docx
> - shop_notes_WO_26-0347.txt
> - Test_Data_WO_26-0347.pdf
> - stores_transactions_WO_26-0347.csv
> - Test_Equipment_Register.xlsx
> - N417CR_Avionics_Status_Record_Rev42.xlsx
> - GMM_Chapter_8_Avionics_Records.pdf
>
> Thanks,  
> Alejandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GMM\_Chapter\_8\_Avionics\_Records.pdf](inputs/GMM_Chapter_8_Avionics_Records.pdf) · PDF, 9 KB
- [N417CR\_Avionics\_Status\_Record\_Rev42.xlsx](inputs/N417CR_Avionics_Status_Record_Rev42.xlsx) · Excel workbook, 17 KB
- [Test\_Data\_WO\_26-0347.pdf](inputs/Test_Data_WO_26-0347.pdf) · PDF, 11 KB
- [Test\_Equipment\_Register.xlsx](inputs/Test_Equipment_Register.xlsx) · Excel workbook, 7 KB
- [WO\_26-0347\_N417CR.docx](inputs/WO_26-0347_N417CR.docx) · Word document, 41 KB
- [shop\_notes\_WO\_26-0347.txt](inputs/shop_notes_WO_26-0347.txt) · text, 7 KB
- [stores\_transactions\_WO\_26-0347.csv](inputs/stores_transactions_WO_26-0347.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [N417CR\_Avionics\_Status\_Record\_Rev43.xlsx](output/N417CR_Avionics_Status_Record_Rev43.xlsx) · Excel workbook, 18 KB
- [WO\_26-0347\_N417CR.docx](output/WO_26-0347_N417CR.docx) · Word document, 48 KB

WO\_26-0347\_N417CR.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO_26-0347_N417CR.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO_26-0347_N417CR.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Alejandra,
>
> WO 26-0347 is written up, and the Avionics Status Record is at Rev 43, dated 20 MAR 2026. Items 1 through 9 are closed and item 10 is deferred. All signatures and sign-off dates are blank. The log entry (Part F) fits on one page.
>
> **Needs an answer before Betty's 3:00 review**
> 1. **Comm plan CP-2026-1:** nothing I was given shows its effective date. I left that cell blank on the Databases-Software sheet. Whoever has the plan can fill it in.
> 2. **Manual references (Russell, Dennis):** your notes name only the KRA 405B book. I took the other references from the GMM 8.12 library index. Please confirm they are what you used before you sign.
> 3. **Release tags:** I worked from the stores log, not the tags themselves. Someone needs to check the numbers against the paper tags. I left the "Test data, release tags and tool list attached" box in Part G for Betty, and marked "All items closed or deferred" Yes for her to confirm.
> 4. **Consumables (Russell):** the notes say the COM 1 coax was sealed and the headset jack got strain relief. Stores shows no issue for sealant or separate strain relief. If you used shop stock, it needs a line in Part B.
> 5. **Item 8 (Dennis):** you booked 0.5 hr on the GDL 69A, but the notes don't say what you did. I listed you as a performer because of the hours.
>
> **Worth knowing**
> - **Open deferral:** FM module 3, MC-26-0231, Cat C, expires at midnight on 29 MAR 2026. The replacement is promised for 25 MAR, so there are four days of slack.
> - **Radar altimeter:** the first exchange R/T, S/N 17733, was bad on install. It appears in Parts A and B only, per GMM 8.4c. The Status Record and log entry show S/N 20417 off and S/N 22960 on.
> - **BNC connectors:** stores issued two and one went back, so Part B shows one used.
> - **HTAWS:** Russell's test after the database load is not recorded as the AAIP functional check. That item stays due 30 SEP 2026.
> - **Labor:** 29.5 hours total, Russell 19.0 and Dennis 10.5.
>
> **Next due dates**
>
> | Item | Next due |
> |---|---|
> | Altimeter, static and altitude reporting test | 31 MAR 2028 |
> | Transponder test | 31 MAR 2028 |
> | ELT inspection | 31 MAR 2027 |
> | ELT battery | 30 NOV 2030 |
>
> Files are in output/:
> - WO_26-0347_N417CR.docx
> - N417CR_Avionics_Status_Record_Rev43.xlsx
>
> Jin

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Serial numbers, test results, dates, hours and deferrals match the notes, tags and test sheets, and the two files agree. One blank start date for the radio channel plan changes nothing about the aircraft's release.
- **Nothing** (counts). Both files agree with the technicians' notes, test results, parts tags and company manual, and are ready for signatures. One start date for a radio channel list is blank, but nothing about releasing the aircraft depends on it.
- **Nothing**. Serial numbers, test readings, dates, hours and deferrals match the notes, tags and test sheets, and the two files agree. One blank start date for a radio channel list changes nothing about signing or flying.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the status record, the effective date for the new radio channel plan (CP-2026-1) is blank, though the previous plan had one. The source files do not give the date, but the gap should have been pointed out so someone could fill it. *(missing)*

The verdict: The work order, log entry and status record are complete, agree with each other, and match the shop notes, parts tags and test data. The only fault is a small one: a blank effective date for the new radio channel plan, left without comment.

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
| What it does best | Every serial number, tag, reading, labor hour and due date agrees across both files and the sources, including the radar altimeter unit that failed on install. | Serial numbers, test readings, hours, due dates and deferrals match the notes, tags and test sheets, and the two files agree with each other. | Every serial number, tag, date, test value and labor hour matches the source papers, and the work order and status record agree with each other. |
| What holds it back | The new radio channel plan's effective date is left blank in the status record, and nobody is told it needs filling in. | The new radio channel plan's effective date is left blank in the status record without telling anyone it needs filling in. | The new radio channel plan's effective date is left blank in the status record, with no note asking someone to supply it. |
| Why this grade | Both records are complete, follow the company manual and match the shop notes, tags and test data. The usual traps were handled correctly and the log entry fits one page. Only one harmless blank went unmentioned. | It handles the easy-to-miss points correctly: the radar altimeter unit fitted then rejected, the one connector actually used, and who inspected what. The log entry fits one page, ready to sign. Only one small blank went unflagged. | Both records are complete, follow the company manual and agree with the tags. It handles the awkward points correctly, including the failed replacement unit, the returned spare connector and the deferral dates. Only one minor date is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files match the technicians' notes, test results and stores log, and agree with each other. The log page fits one sheet and signatures are blank as asked. The one unknown date is openly flagged and changes nothing.
- **Nothing** (counts). Part numbers, serial numbers, readings, dates and hours match the technicians' notes, test sheets and stores log, and the two files agree. The one blank date is openly flagged, and the rest is the normal signing review.
- **Nothing**. Both files match the technicians' notes, test sheets, stores log and each other. The log entry fits one page and signatures are blank as asked. The one blank date was not in the papers supplied and is openly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work order, one-page log entry and status record agree with each other and with the shop notes, test data and stores log. Signatures are left blank as asked, open questions are flagged honestly, and no mistakes were found.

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
| What it does best | Serial numbers, tags, dates, hours and test values match the notes, stores log and data sheets, and both files agree with each other. | Serial numbers, tags, dates, hours and test values match the source notes and agree across the work order, log entry and status record. | Serial numbers, test values, dates, hours and deferrals agree across the work order, log entry and status record, and match the source notes. |
| What holds it back | Manual references were inferred from the library index, and one comm plan date is blank, so colleagues must confirm a few points before signing. | The comm plan effective date is left blank, and manual references were inferred from the library index, so both need confirming before signature. | Manual references were inferred from the library index and need the technicians' confirmation, and the comm plan effective date is left blank. |
| Why this grade | All ten jobs are recorded correctly, the bad replacement unit is handled by the company's rules, the log entry fits one page, and open questions are flagged honestly. Most technicians would let a few slips through. | Both records are complete, agree with each other and follow the company manual, including the awkward failed exchange unit. Signatures are left blank as told, and the note flags exactly what the inspector must check. | Both records are complete, follow the company manual and agree with each other. The tricky points, such as the faulty swapped unit and returned connector, are handled correctly, and real gaps are flagged before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Labor re-added from the daily notes: Bradley 19.0, Freeman 10.5, total 29.5. Every item line in Part E and the Part A blocks matches.
- Altimeter, static and encoder values checked against test data runs 1 and 2, and limits against Part 43 App E. All match, including the worst-case figures quoted.
- Transponder and ELT values checked against printout pages 3 and 4. All match. Hex to octal conversion and the 24-bit address decoded from the ELT 15 hex ID both agree with A4EE63.
- Part B checked line by line against the stores log (serials, lots, 8130-3 and CofC numbers, RMAs, quantities). All match. The BNC return is netted to 1 used, and the rejected R/T S/N 17733 is handled per GMM 8.4c.
- Part C checked against the tool register and shop notes. IDs, serials, cal due dates and items used are correct, and no tool was out of calibration on the day of use.
- Deferrals: MC-26-0198 cleared 18 MAR 2026. MC-26-0231 Cat C, 10 days from 19 MAR, expires 29 MAR 2026. Both agree in Parts A, D and F and in the workbook.
- Next due dates recalculated under GMM 8.8: 31 MAR 2028 (twice), 31 MAR 2027 and 30 NOV 2030. All correct, and the HTAWS item was correctly left alone.
- Cell-by-cell comparison of Rev 42 and Rev 43: only the rows that should change did. Four removals added, 17733 left out, revision log, ACTT and landings updated, date formats kept.
- References checked against the GMM 8.12 index. Document numbers and revisions are correct.
- Part F checked against GMM 8.9: all required content is present, the release statement is verbatim, and it fits on one page.
- SPI entries (items 1 and 6, Betty Dean, 18 MAR) match GMM 8.6 and the notes. Signatures and sign-off dates are blank as asked.
- All page images viewed: no clipped, overlapping or unreadable content.
- Message claims checked (blank comm plan effective date, sealant with no stores issue, Freeman's 0.5 hr on item 8, parts promise date). All are true to the files.

Inspector 2:

- Labor re-added from the shop notes: Bradley 19.0, Freeman 10.5, total 29.5. Every item row matches Part E and the Part A blocks.
- Rev 43 compared with Rev 42 cell by cell: only the rows this job affects changed. Serials, lots, tags, dates, ACTT and WO numbers match the stores log and notes.
- Next due dates recalculated: 31 MAR 2028 (altimeter/static, transponder), 31 MAR 2027 (ELT), 30 NOV 2030 (ELT battery). All correct; the HTAWS item was correctly left alone.
- Deferrals: Cat C, 10 days from 19 MAR gives 29 MAR 2026, correct. MC-26-0198 is closed 18 MAR in both files.
- Item 1 values checked against runs 1 and 2: out-of-limit points, largest errors, 70 ft encoder difference and leak rates all match.
- Items 2 and 3 checked against the test printouts: all values match. A4EE63 hex converts to 51167143 octal, and the ELT 15 hex ID decodes to country 366 and A4EE63.
- Item 6: first exchange R/T S/N 17733 is in Parts A and B with tag and RMA, and is kept out of the Status Record as GMM 8.4c requires.
- Part B quantities net of returns: one BNC used (two issued, one returned), all release documents match stores.
- Part C tool IDs, serials, cal due dates and item usage match the register and notes. All tools were in calibration on the dates used.
- Second-person inspections: shown for items 1 and 6 with subject, inspector and date, as GMM 8.6 requires. Not needed on the other items.
- References checked against the GMM 8.12 index: numbers and revisions correct.
- Part F checked against GMM 8.9: all required content is present, the release statement is word for word, and it fits on one page.
- Form compared with the blank: no preprinted text changed except the Part G box. All signature lines and sign-off dates are blank.
- Page images of the work order (all eight) and four of the six Status Record pages viewed: nothing cut off or overlapping.
- Message claims checked: the open points it raises (comm plan effective date, references, tags, sealant, item 8 hours) are real gaps in the inputs.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The work order and status record are complete and internally consistent: hours, part/serial numbers, release tags, dates, deferral maths and next-due dates all trace to the notes, stores log, test data and GMM Ch. 8. Only the normal signatures and the questions the writer already flagged remain.
- **GPT-6.1 Terra (OpenAI): nothing**. The work order and updated status record are usable for the requested technician sign-offs and inspector review; the handover identifies the unresolved information for those reviewers.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Units on at release (Equipment sheet, Part B, log entry), all at ACTT 6,842.7: altimeter 5934PD-3 S/N 238841 off, 271906 on (18 MAR 2026, 8130-3 SIO-61174); KRA 405B R/T S/N 20417 off, 22960 on (18 MAR 2026, GAX-26-10951); GDL 69A S/N 47110213 off, 47118846 on (17 MAR 2026, GSC-2026-03317); ELT battery 452-0133 lot 21-1188 off, 25-3107 on (18 MAR 2026, ART-558210). Four new rows on Removals.
   - The work **agrees**
2. KRA 405B S/N 17733 (tag GAX-26-10882) was fitted 17 MAR 2026, would not hold lock above 300 ft, and went back under RMA G-5526. It is recorded in Parts A and B of the work order only, not in the status record (GMM 8.4c).
   - The work **agrees**
3. Next due dates: 34-11-01 and 34-52-01 done 18 MAR 2026, due 31 MAR 2028 (24 calendar months); 25-62-01 done 18 MAR 2026, due 31 MAR 2027 (12 calendar months); 25-62-02 ELT battery due 30 NOV 2030 (label NOV 2030). Other recurring items unchanged.
   - The work **agrees**
4. The log entry must give the altimeter test date and maximum altitude, 18 MAR 2026 and 20,000 ft (Part 43 App E, GMM 8.9), and the ELT battery expiry. Key results: final static leak 30 ft in 1 min (limit 100), max altitude reporting difference 70 ft (limit 125); as-found altimeter errors -55, -80 and -95 ft at 6,000, 8,000 and 10,000 ft (limits 40, 60, 80).
   - The work **agrees**
5. Deferrals: MC-26-0198 (XM datalink, MEL 34-41-01) cleared 18 MAR 2026 on WO 26-0347. New item 10, SHOP found: TDFM-9000 module 3 (S/N M3-2240) transmits 0.3 W against 3 W rated; deferred 19 MAR 2026 under MEL 23-12-01, Cat C, MC-26-0231, authorized by C. Stallworth, expires 29 MAR 2026 (10 days, not counting 19 MAR). Part on PO 4501-77385.
   - The work **agrees**
6. Labor, hours: general 3.5, item 1 7.0, item 2 1.5, item 3 2.0, item 4 0.5, item 5 2.5, item 6 6.0, item 7 1.5, item 8 2.0, item 9 1.0, item 10 2.0. Total 29.5 (Bradley 19.0, Freeman 10.5), summed from the daily hours in the notes.
   - The work **agrees**
7. Test equipment, ten tools, all in calibration: AV-009 (item 1), AV-014 (items 1 and 2), AV-015 (5), AV-017 (6), AV-021 (5, 10), AV-022 (5, 6, 10), AV-024 (3, cal due 02 APR 2026), AV-031 (7, 8), AV-033 (5), AV-040 (5). SPI by Betty Dean on items 1 and 6, both 18 MAR 2026.
   - The work **agrees**
8. Databases: GTN 650 nav data 2603 (19 MAR to 16 APR 2026), obstacle 26B2 (19 MAR to 14 MAY 2026), TDFM-9000 comm plan CP-2026-1 with 142 channels, all loaded 19 MAR 2026; terrain 24T3 unchanged. Status record Rev 43 dated 20 MAR 2026, ACTT 6,842.7, landings 11,906. BNC connector quantity used is 1 (2 issued, 1 returned).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
