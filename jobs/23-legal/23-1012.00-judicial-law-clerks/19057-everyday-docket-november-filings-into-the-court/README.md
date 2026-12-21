# Docket November filings into the court register

[All jobs](../../../README.md) › [Legal](../../README.md) › [Judicial Law Clerks](../README.md) › everyday assignment for O\*NET task 19057

> **O\*NET task:** Enter information into computerized court calendar, filing, or case management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Enter 37 stamped court papers into a water court's case management batch file, with computed deadlines, hearing settings, counsel changes and case status. |
|:---|:---|
| Employer (invented) | Payette Basin Adjudication Court, Boise, ID |
| To hand over | Excel batch workbook (Register, Items, Parties and Status sheets) |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Wang, Adjudication Data Manager, Idaho Water Claims Bureau, Boise  
> **To:** Law Clerk to Judge Collins, chambers@payettebasincourt.org  
> **Date:** Thursday, November 19, 2026  
> **Subject:** Register batch for papers stamped November 2 to 18, due Monday 10:00 a.m.
>
> Good morning,
>
> Your register has not moved since October 30. Our claims database loads from the same batch file as your case management system, so until you load, ours is wrong too. Debra Burns tells me the entries are yours to make. She has put everything on the shared drive:
>
> - the scan packet, 37 papers
> - your register export as of October 30
> - your docketing manual, Revision 6
> - the hearing day calendar
> - the blank batch template
>
> Please enter the whole packet and send me the completed batch workbook (.xlsx, on the template) by 10:00 a.m. Monday, November 23. Name it PBAC_batch_2026-11-19.xlsx. I need all four sheets: Register, Items, Parties and Status.
>
> Because the file loads without anyone looking at it first, I have to be particular:
>
> 1. Every paper, in every subcase it belongs to. I will count them against the cover sheet.
> 2. Every deadline and setting that follows from a paper, worked out to the actual date, with the count shown in Basis. I schedule our supplemental reports from your dates.
> 3. Every existing open item that these papers finish, move or vacate, closed under its own Item ID.
> 4. Counsel and service addresses as they stand at the end of November 18. Our last mailing went to two wrong addresses.
> 5. Only the codes in your manual. No added columns, merged cells, totals or notes outside Remarks.
>
> If a paper and the manual seem to point different ways, follow the manual. I do not need a cover memo, only the workbook.
>
> Thank you,
>
> Linda Wang  
> Adjudication Data Manager  
> Idaho Water Claims Bureau

Files that came with it ([all of them as text](inputs-as-text.md)):

- [batch\_template.xlsx](inputs/batch_template.xlsx) · Excel workbook, 19 KB
- [docketing\_manual\_rev6.pdf](inputs/docketing_manual_rev6.pdf) · PDF, 15 KB
- [filings\_packet\_2026-11-02\_to\_11-18.pdf](inputs/filings_packet_2026-11-02_to_11-18.pdf) · PDF, 101 KB · marked "simulated" for this repository
- [hearing\_day\_calendar.docx](inputs/hearing_day_calendar.docx) · Word document, 37 KB
- [register\_export\_2026-10-30.xlsx](inputs/register_export_2026-10-30.xlsx) · Excel workbook, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PBAC\_batch\_2026-11-19.xlsx](output/PBAC_batch_2026-11-19.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Ms. Wang,
>
> The completed batch workbook is ready: PBAC_batch_2026-11-19.xlsx, on the court's template with nothing added. I have not test-loaded it.
>
> | Sheet | Rows | Contents |
> |---|---|---|
> | Register | 48 | All 37 papers; stamp dates and times match the cover sheet |
> | Items | 54 | 12 existing items closed under their own IDs, 42 new |
> | Parties | 29 | As of the end of November 18, including Ms. Webb's new address |
> | Status | 12 | Only subcases whose status changed |
>
> A few entries may look wrong when you count them or load the file. All but the third follow a specific manual rule.
>
> - **65-20533 has no minutes row for November 12 (packet 17).** It is in the caption, but the minutes say "Not called," and the manual calls for one row per subcase called. Its conference is closed as vacated by the Standard Form 5 filed that morning. Your supplemental report there is due December 28, 2026.
> - **65-20748 has two rows from packet 31.** They are the order granting leave and the objection it deemed filed.
> - **65-22216 opened and closed within the batch.** Its two items are single ADD rows already marked vacated. The manual does not say which packet number such a row carries, so I used the paper that opened them (04). The withdrawal is packet 23. The status ends where it began, so it is not on the Status sheet.
> - **Packet 19 is entered in 65-22231.** The clerk corrected the caption from 65-22261, and Remarks says so.
>
> **One address to check before you mail:** the order in packet 31 says the Bureau's notice to Tamarack Bench Cattle Company went to an address it left in 2024. The register still shows 3300 Tamarack Bench Rd., Donnelly, for that company in 65-21790. No paper in the packet gives a new address or says whether this is the old one, so I left it unchanged.
>
> Law Clerk to Judge Collins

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

- **Nothing**. I checked all 37 papers against the workbook. Entries, calculated deadlines, closed items, addresses and status changes follow the court's manual, and the template is unaltered, so it can be loaded as it stands.
- **Nothing** (counts). All 37 papers are entered in the right cases. The deadlines, closed items, lawyers' addresses and case statuses I checked against the papers and the manual are correct, and the file keeps the template's layout, so it can be loaded.
- **Nothing**. All 37 papers are entered in the right cases. The deadlines, closed items, addresses and status changes I checked against the manual, calendar and papers came out right, and the file keeps to the required template.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook enters all 37 papers, and its deadlines, closed items, counsel addresses and status changes match the court's manual and calendar. It keeps to the template and its codes. No errors were found, so it is ready to load.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | Every paper, deadline, closed item and address checks out against the manual, including the holiday, mailing-day and count-back traps. | Every deadline, closing, counsel change and status follows the manual's rules, including the holiday, mailing-day and count-back traps. | Every paper, deadline, closed item and address checks out against the packet and manual, including the holiday, mailing-day and counsel-change traps. |
| What holds it back | A few Basis notes are terse, and items voided within the batch cite the opening paper rather than the withdrawal. | The two vacated items in 65-22216 cite only the objection, so the withdrawal that closed them is not shown on those rows. | A few Basis notes are terse, such as "next FH day" or "Part 3 responses close", so the reader must know the calendar. |
| Why this grade | This file loads unchecked, so errors would spread. I checked all four sheets against the papers and rules and found no wrong date, missed entry or stale address. Most experienced clerks would slip somewhere in this many entries. | The file loads unchecked, so correctness is everything. All 37 papers are entered, the dates I recomputed hold, old items are closed correctly and addresses are current. Most clerks would slip somewhere in this many linked entries. | The file loads unchecked, so errors would spread. All 37 papers are entered in the right cases, the dates are counted correctly, and the new addresses reach every affected record. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 37 papers are entered in the right cases. The dates, closed items, addresses and statuses I checked follow the court's manual, and the template is unchanged. It can be loaded as it stands.
- **Nothing** (counts). All 37 papers are entered in the right cases. The deadlines, closed items, addresses and status changes match the papers and the court's manual. The template is unaltered, so the file can be loaded as it stands.
- **Nothing**. All 37 papers are entered in the right cases. The deadlines, closed items, addresses and status changes agree with the papers and the court's manual, and the template is intact, so the file can be loaded as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 37 papers are entered on the court's template, and the deadlines, closed items, addresses and status changes hold up against the manual, calendar and filings. The covering message openly explains the few judgment calls. No mistakes were found.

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
| What it does best | Every deadline I recomputed, including mail days, holidays and backward counts, lands on the right date with its count shown. | Every deadline, closure and counsel address I checked against the manual, calendar and papers came out right, including the holiday and mailing-day traps. | Every deadline, closing and address I checked against the papers and manual came out right, including the holiday, weekend and mailing-day traps. |
| What holds it back | The workbook was not test-loaded, and the covering message runs longer than a requester who wanted no memo needs. | The message runs longer than needed for someone who wanted only the workbook, and the file was not test-loaded. | A few entries are slightly awkward in wording, and the file was not test-loaded, though the message says so. |
| Why this grade | All 37 papers are entered in the right cases, the deadlines, closures and addresses check out against the manual, and the template is untouched. Most experienced clerks would slip somewhere in a batch this full of traps. | All 37 papers are entered in the right cases, with correct dates, closures and addresses on the unaltered template. Most clerks would slip somewhere in this many rule-bound entries; this can be loaded as it is. | All 37 papers are entered in the right cases, with correct dates, closings and addresses. Most experienced clerks would slip somewhere in a batch this rule-heavy, and the short message flags the entries likely to raise questions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the register independently from all 37 papers: 48 rows expected, 48 present. Codes, stamp dates and times, Seq continuation, filers, elements and packet numbers all match.
- Multi-subcase papers (03, 04, 17, 20, 30, 31) are split correctly. 65-20533 properly has no minutes row because the minutes say 'Not called', and the message discloses this.
- Recomputed every counted deadline with weekend, holiday and mail rules (APPL, ALTR, CNSL, SRPT, CURE, COMP, RSPD, DECN, OPPD, RPLD, DISP, DISC, WEXH, TBRF): all dates and Basis counts are right.
- Checked each initial hearing date against the hearing day calendar: January 14, 2027 is the first Special Master day at least 14 days after RSPD in every case.
- Compared closings with the 23 open items in the export: the 12 that should close are closed under the right IDs, with correct HELD, MET, VAC or CONT status and dates. The other 11 are correctly left open.
- Checked Parties against the export and packet: Webb's new address is on all 10 of her active records. The Santiago, Berry and Weber appearances, the withdrawal, the substitution and the INA rows are correct.
- Checked Status: the 12 changed subcases, effective dates and packet numbers are right. 65-20418, 65-20547, 65-22216 and 65-22398 are correctly omitted.
- Compared the workbook with the template: same sheets, columns, formats and validation lists, no merged cells, true dates, and text subcase, ISB and packet numbers.
- Checked the message's counts (48, 54, 12 closed and 42 new, 29, 12) and its notes on 65-20533, 65-20748, 65-22216, packet 19 and the Tamarack address: all true to the files.

Inspector 2:

- Packet coverage: all 37 papers are entered, giving 48 Register rows. Every stamp date and time matches both the cover sheet and the stamp on the paper.
- Seq numbers: each continues from the last number in the October 30 export, in stamp order, with the order before the deemed-filed objection in 65-20748.
- Codes, Filed By, entry wording and element abbreviations: checked against Manual Part 2 and the marked boxes on each form; all correct.
- 65-20533 minutes: the minutes say 'Not called' and the manual gives one row per subcase called, so leaving out the row is right and the message discloses it.
- Packet 19: entered in corrected subcase 65-22231 with a Remarks note, as 2.7 requires.
- Computed deadlines: recalculated APPL, ALTR, CNSL, SRPT, RSPD, IHRG, CURE, COMP, DECN, OPPD, RPLD, DISP, DISC, WEXH and TBRF with mail days, holidays and count-back; all match.
- Existing items: the 12 closings carry the right Item IDs, closing status and closed dates. No other existing item was finished, moved or vacated by the packet.
- SF5P in 65-20547: correctly opens and closes nothing. The 65-20291 DISP and trial dates correctly stay open.
- Parties: all of Webb's active records in subcases not decreed carry the new address, including the three new ones. The Santiago substitution, appearances and withdrawal, and the MOVT-to-OBJR change, are correct.
- Status: the 12 changes and effective dates are correct. Leaving out 65-22216, 65-22398, 65-20418 and 65-20547 is right.
- Template: headers, column order, validation lists, text and date formats and widths match the blank template. There are no merged cells or added columns, and the sort order is correct.
- Message: the row counts (48, 54, 12 closed, 42 new, 29, 12) and the statements about the packet match the workbook and inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Register sheet: 49 rows from 37 papers. Multi-subcase papers: 03 (3 rows), 04 (3), 17 (4), 20 (2), 30 (4); paper 31 gives an OLOB row then a deemed-filed OBJ row (QTY, SEA) in 65-20748. Paper 19 goes in 65-22231 (caption corrected from 65-22261), paper 37 once in 65-00000. Seq continues from the export, e.g. 65-20291 Seq 6-10, 65-20748 Seq 5-7, 65-00000 Seq 7.
   - The work **differs, and the work is right**: 48 rows: minutes say 65-20533 was "Not called"; manual 2.8 gives one minutes row per subcase called. Rest matches.
2. New objection subcases 65-22107, 21884, 22215, 22216, 22231, 22340: RSPD 2026-12-07 and IHRG 2027-01-14 13:30 FH (first Special Master day at least 14 days after 12/07; 12/24 is dark). In 65-22216 both are ADD rows closed VAC 2026-11-16 by the withdrawal (paper 23). 65-20748: RSPD 2026-12-11 (11/17 + 21 + 3 mail), IHRG 2027-01-14.
   - The work **agrees**
3. Computed dates: 65-21650 CURE 2026-11-27 (11/09 + 14 + 3 mail = Thanksgiving, rolls to Friday); 65-20366 CNSL 2026-12-14 (11/18 + 21 + 3 mail = Saturday); 65-20533 SRPT 2026-12-28 (11/12 + 45 = Sunday); 65-20102 and 65-20103 APPL 2026-12-28 (11/13 + 42 = Christmas); 65-20275 ALTR 2026-12-15; 65-20733 DECN 2026-12-17; 65-20709 COMP 2026-12-01.
   - The work **agrees**
4. Motion dates: 65-22398 MHRG 2026-12-15 09:30 TC, OPPD 2026-12-08, RPLD 2026-12-11 (12/13 is Sunday, counts back to Friday); 65-20291 MHRG 2027-01-19 09:30 TC, OPPD 2027-01-05, RPLD 2027-01-12.
   - The work **agrees**
5. 65-20611 scheduling order: TRL 2027-04-20 09:00, PTC 2027-04-08 13:30, XCLM 2027-01-22, XOBJ 2027-02-19, DISP 2027-01-20, DISC 2027-03-19 (30 days before is Sunday 3/21), WEXH 2027-03-25, TBRF 2027-04-13. Other set dates: 65-20418 SF5D 2026-12-11 and SCON 2027-01-14; 65-20624 OSCR 2026-12-03 and SHOW 2026-12-10; 65-20366 SCON 2027-01-14; 65-20512 SCON 2027-01-28.
   - The work **agrees**
6. Items sheet: 42 ADD and 12 CLOSE rows. Closed: HELD 11/17 OI-1208, OI-1213, OI-1211, OI-1207; HELD 11/12 OI-1178, OI-1191, OI-1192; MET OI-1164 (RECD, 11/17) and OI-1185 (SF5D, 11/12); VAC OI-1181 (11/12); CONT OI-1175 and OI-1180 (11/18). The partial SF-5 in 65-20547 closes nothing.
   - The work **agrees**
7. Parties sheet: 29 rows. Webb's new address (2450 E. Barber Park Way, Suite 140, Boise 83706) goes on 7 existing records (65-20275, 20512, 20547, 20624, 20655, 20709, 20733) and on her new records in 65-22107, 22215 and 22340. INA: Round Meadow in 65-20418, Lower Paddock in 65-22216, Tamarack Bench MOVT in 65-20748 (re-added as OBJR). Little Willow (65-20366) has no counsel, service M, PO Box 483, New Plymouth. Santiago replaces Berry in 65-20291.
   - The work **agrees**
8. Status sheet: 12 rows. CON: 65-22107 (11/02), 21884 (11/03), 22215 and 22231 (11/04), 22340 (11/06), 20748 (11/17). HLD: 21650 (11/06). STP: 20533 (11/12). DEC: 20102, 20103 (11/13). REC: 20275 (11/17). UND: 20733 (11/17). No row for 22216 (back to UNC), 22398 (still UNC), 20418 or 20547 (still CON).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
