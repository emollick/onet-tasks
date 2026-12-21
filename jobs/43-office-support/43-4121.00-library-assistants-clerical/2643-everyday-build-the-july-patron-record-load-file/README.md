# Build the July patron record load file

[All jobs](../../../README.md) › [Office support](../../README.md) › [Library Assistants, Clerical](../README.md) › everyday assignment for O\*NET task 2643

> **O\*NET task:** Enter and update patrons' records on computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of library card forms, returned mail and HR and registrar change lists into a checked batch file of new and updated patron records. |
|:---|:---|
| Employer (invented) | Wallin Library, Kent Creek College, Rockford, IL |
| To hand over | Excel workbook with a Load tab and a Hold tab |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#circ-desk**  
> Monday, July 13, 2026
>
> **Keisha Dominguez** 8:47 AM  
> morning! welcome back, hope the lake was good. so... patron records. nobody's keyed any since June 29 and the tray is full 😬
>
> **Keisha Dominguez** 8:49 AM  
> IT has the staff client down for the upgrade till Wednesday, so we can't type them in the normal way. can you put everything in a batch load file instead and I'll run it when the system's back? layout is section 10 of the desk guide
>
> **Keisha Dominguez** 8:52 AM  
> it's these:
> - `desk_forms_0629-0711.pdf`: Carlos scanned the whole tray, 30 applications and change slips, plus the returned mail log on the last page
> - `HR_personnel_changes_July2026.xlsx` from Debra
> - `registrar_changes_0701-0710.csv` from Earl
> - `patron_export_20260711.csv`: all our patron records as of Saturday close, nothing's changed since
> - `patron_records_desk_guide.docx`: new expiration dates are in there
>
> **Carlos Li** 8:55 AM  
> if there's a barcode sticker on the form they already walked out with that card. the red numbers are just my count
>
> **Keisha Dominguez** 8:58 AM  
> so what I need back is one Excel workbook, `patron_load_20260713.xlsx`. Load tab with everybody who's new or changed, and a Hold tab for any forms that can't go in yet so Carlos can call those people
>
> **Keisha Dominguez** 8:59 AM  
> the loader writes over the whole record so pls give it a good look before you send it. noon tomorrow is totally fine. thank youuu 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HR\_personnel\_changes\_July2026.xlsx](inputs/HR_personnel_changes_July2026.xlsx) · Excel workbook, 8 KB
- [desk\_forms\_0629-0711.pdf](inputs/desk_forms_0629-0711.pdf) · PDF, 2.4 MB
- [patron\_export\_20260711.csv](inputs/patron_export_20260711.csv) · CSV table, 279 KB
- [patron\_records\_desk\_guide.docx](inputs/patron_records_desk_guide.docx) · Word document, 40 KB
- [registrar\_changes\_0701-0710.csv](inputs/registrar_changes_0701-0710.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [patron\_load\_20260713.xlsx](output/patron_load_20260713.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Keisha, the batch file is ready, but please check six student K numbers with Earl before you run it. The Load tab has 74 records (35 new, 39 updates), and the Hold tab has 3 forms for Carlos to call about.
>
> **Ask Earl first**
>
> Six new students on his list have K numbers that already belong to other students in our system. The names and birth dates don't match, so these are different people.
>
> | Line | New student | K number | Already on |
> |---|---|---|---|
> | REG-3 | Tessa Childers | K00422303 | Isaac McCarthy |
> | REG-4 | Eric Dombrowski | K00422304 | George Jenkins |
> | REG-6 | Rowan Gillespie | K00422306 | Faith Mendoza |
> | REG-9 | Mali Keovongsa | K00422309 | Xavier Gomez |
> | REG-16 | Avery Haskins | K00422316 | Samantha Thompson |
> | REG-18 | Eleni Petrakis | K00422318 | Hannah Graham |
>
> I entered all six as new, with the numbers as Earl sent them. They won't overwrite the other students, because updates match on patron number. If he hasn't answered by Wednesday, I'd blank INST_ID on those six rows and add the numbers later.
>
> **On hold**
> - **F14, Isabella Torres-Quinn:** she is 16 and there is no guardian name or signature. Her fee is paid.
> - **F21, Howard Stemple:** he owes \$14.50, and there is no renewal fee receipt. The fines were still there at Saturday close.
> - **F26, Lorraine Pruitt:** the \$25 fee isn't paid.
>
> **Worth knowing as you check**
> - **Samuel Oduya (F10):** he had no proof of address, so his card expires 07-31-2026. He said he'd bring his lease.
> - **Raul Jimenez (F15):** I changed his address along with Maxine's, as she asked on her slip.
> - **Linda Novak:** her courtesy card ends 07-02-2026 because Dennis left.
> - **Nia Coleman (F20):** her mail came back 7/1 and she gave us a new address 7/8. I used the new address with no block, but kept the returned-mail note.
> - **Block S:** this went on Amanda Keller, Cody Pruett and Isaiah Steward, who left with items out or money owed.
> - **No barcode yet:** Ewa Szymanski and Erik Lund are in with the barcode blank until their IDs are made.
> - **Hector Reyes (HR-16):** this was only a title change, so he has no row.
>
> I compared every update with Saturday's export, and only the fields that should change are different.
>
> The file is `output/patron_load_20260713.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. Everything else checks out against the forms, lists and existing records. But six new students would share ID numbers with other patrons, so loans and fines could land on the wrong person, and nothing warns Keisha.
  - Ask the Registrar about six new students whose college ID numbers already belong to other library patrons, then correct those rows or pull them from the load until resolved. (20 minutes)
- **20 minutes** (counts). The records match the forms, staff lists and desk rules, and the held forms are right. But six new students share ID numbers with existing patrons, unflagged, so loading now could mix up people's accounts.
  - Ask the Registrar about six new students whose college ID numbers already belong to other patrons, then correct those numbers or pull the six rows before loading. (20 minutes)
- **20 minutes**. Names, cards, dates, blocks and held forms match the paperwork and the desk guide. But six new students share ID numbers with existing patrons, and nobody was warned, so those must be settled before loading.
  - Ask the Registrar about six new students whose college ID numbers already belong to other patrons, then correct those rows or pull them from the load until answered. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Six new students (Childers, Dombrowski, Gillespie, Keovongsa, Haskins, Petrakis) are added with college ID numbers that already belong to other patrons, with no warning. The clash should have been flagged for checking with the Registrar before loading. *(missing)*

The verdict: The load file is accurate and complete: every form, staff change, student change and returned letter is handled by the library's rules. Its one fault is silence about six new students whose ID numbers already belong to other patrons.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 74 records follow the desk guide closely, catching nearly every trap: duplicate slips, expired records, spouse updates, blocks, old notes and card replacements. | Every form, list line and returned letter is keyed to the desk guide, with old notes kept and existing patrons matched correctly. | All 74 load rows follow the desk guide closely, with correct expiration dates, blocks, appended notes, merged forms and preserved existing data. |
| What holds it back | Six new students carry college ID numbers already held by other patrons, and nobody is warned to check with the Registrar. | Six new students go in with college ID numbers already held by other patrons, and nothing warns Keisha to check with the Registrar. | Six new students carry college ID numbers already held by other patrons, and nothing warns Keisha to check with the Registrar before loading. |
| Why this grade | The load file is nearly error-free where most clerks would slip on several records, and the hold list is ready for calls. The unflagged ID clash came from the Registrar's list, and few would spot it. | All 74 records follow the library's rules, and the traps in the forms were handled correctly. It missed six duplicate ID numbers that came from the Registrar's list, which many experienced clerks would also miss while making more keying slips. | The file is almost free of keying errors, handles the tricky cases correctly and holds the right three forms. It silently passes along six duplicate ID numbers from the Registrar's list, which a careful clerk would have flagged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every record I checked against the forms, lists and existing records follows the desk guide, and the right three forms are held. Six clashing student numbers came from the Registrar and are clearly flagged with a fallback.
- **Nothing** (counts). Every form and list line is loaded or correctly held, and updates change only the right details. The six duplicate student numbers come from the registrar's list, are clearly flagged, and won't overwrite anyone.
- **Nothing**. Every record matches the forms, lists and desk guide, and existing details are preserved. The six ID-number clashes come from the Registrar's list, are clearly flagged, and won't overwrite anyone, so the file can be loaded.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load file is accurate and follows the desk guide: 74 records and 3 held forms all match the source papers. It also warns that six new students' ID numbers already belong to other students. No mistakes were found.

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
| What it does best | All 74 records match the forms, staff and student lists and desk guide rules, and it catches six K numbers already belonging to other students. | All 74 records follow the desk guide and match the source papers, and every update changes only the fields that should change. | All 74 records follow the desk guide, with the right person matched, old notes kept, and only the fields that should change altered. |
| What holds it back | The six disputed K numbers are still in the load rows, so Keisha must resolve or blank them before running it. | Six rows still carry ID numbers belonging to other students, so Keisha must get an answer or blank them before running the file. | Six new students are in the load file with K numbers already belonging to others, so Keisha must settle that before running it. |
| Why this grade | The loader overwrites whole records, so accuracy matters most. I checked every row against the sources and found no errors. The right three forms are held, and the message flags an ID conflict most clerks would miss. | Checked against every form and list, I found no keying errors. It handles the tricky cases correctly, holds the right three people, and warns about six clashing student numbers that most clerks would miss. | I checked the file against every form and list and found no errors. It avoids the same-name and old-record traps, holds the right three forms, and warns about duplicate ID numbers most clerks would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 30 forms and the returned mail log from the scans and compared each with its Load or Hold row: names, dates, addresses, phones, emails, receipt numbers and sticker barcodes all match.
- Compared all 39 update rows field by field with the Saturday export: only the fields the paperwork called for changed, and old notes were kept and added to.
- Compared all 26 Registrar lines by script for barcode, birth date, address (local over home), phone and email: all match; the one script flag, '5306 East Dr', is keyed correctly.
- Checked all 17 HR lines for type, department code, expiration, barcode and block: correct. Reyes (title change only) is rightly left out.
- Searched the export for existing records for all 35 adds by K number, birth date, name, phone, email and address: no duplicates of the same person. Darnell Martinez (born 1975) is a different person from Martinez Jr.
- Checked expiration dates against section 3 of the guide for every row that should change: all correct, including 30 days for Oduya, term ends, the retiree's five years and the sponsor's date for courtesy cards.
- Checked block codes against items out and fines: S on Keller, Pruett and Steward; A on Reddy and Hulse; A removed from Kopp; none on Coleman. All correct.
- Searched for courtesy cards tied to departing or changed employees: only Linda Novak and Raul Jimenez, and both were handled.
- Checked the six K number conflicts named in the message: all six are real and there are no others. No barcode is already on another patron's record or used twice.
- Checked the Hold tab: F14, F21 and F26 are the only forms that have to wait, and the reasons, phones and amounts are right.
- Checked the file layout: 21 columns in the right order, every cell formatted as text, one row per person, 35 adds plus 39 updates making 74, as the message says.

Inspector 2:

- Read all 30 forms and the returned mail log from the scans and compared every one with its Load or Hold row: names, addresses, phones, emails, birth dates, barcodes, receipt numbers and dates all match
- Compared all 39 updates field by field with the 07-11 export: only fields supported by a form or list changed, and earlier notes were kept and added to
- Compared all 26 Registrar lines with the Load tab by script: K numbers, names, local or home address, phone, email, birth date, barcode, type, department and expiration are right (East Dr correctly kept as a street name)
- Compared all 17 HR lines: 16 are keyed correctly, and HR-16 (title change only) is correctly left out
- Checked expiration dates against section 3 of the desk guide: new faculty and staff, adjuncts, retiree, alumni, courtesy, community, dual credit, and the 30-day card for Oduya are all right
- Searched the export for existing records for all 35 adds by name, birth date, phone, email, K number and barcode, plus Nowak's former name Lindgren: no duplicate people found
- Checked K number clashes: exactly the six listed in the message, with the existing students named correctly
- Checked blocks: S only on Keller (3 items), Pruett (2 items) and Steward (\$6.25); A on Reddy and Hulse; removed from Kopp; none on Coleman. All follow the guide
- Checked courtesy records tied to employees on the HR list: only Linda Novak is affected, and she is handled correctly
- Checked the Hold tab: F14, F21 and F26 are the only forms that must wait, and the reasons, phones and amounts match the forms and export
- Checked the file format: two tabs, 21 columns in the required order, every cell formatted as text, 14-digit barcodes, no repeated barcodes, no stray spaces
- Checked the counts in the message: 74 rows, 35 adds, 39 updates, 3 holds, all correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The Load tab has 74 rows: 35 adds (A) and 39 updates (U). Adds are 9 from forms (F1, F5, F8, F10, F11, F16, F18, F22, F28), 7 from HR (lines 1-6 and 8) and 19 from the Registrar (lines 1-19). The unchanged records, including Hector Reyes (HR-16, title change only), do not appear.
   - The work **agrees**
2. The Hold tab has exactly 3 forms: F14 Isabella Torres-Quinn (born 9/22/2009, no parent or guardian name or signature), F21 Howard Stemple (renewal, owes \$14.50, which is over the \$10 limit, and \$25 fee not paid), F26 Lorraine Pruitt (no \$25 fee receipt).
   - The work **agrees**
3. People already in the export are updated on their existing record, not added: Raman (F3, K00411873, type 10 to 30, exp 06-29-2027), Sandstrom (F7, expired 2023, exp 06-30-2027), O'Connor-Reyes (F29, was O'Connor, K00404391, type 30, exp 07-10-2027), Brooks (HR-7, former student K00404918, type 22, ADM, exp 06-30-2029), Vang, Mercer and Abbasi (REG-20 to 22, exp 08-31-2027; Abbasi becomes type 11 SWK). Darnell Martinez Jr (F16, born 05-30-2004) is a new record, separate from Darnell Martinez born 07-22-1975.
   - The work **agrees**
4. Multiple papers and shared households: Terrence Boyd has one row with Apt 21 and phone 815-555-7713 (F24 replaces F4). Nia Coleman has one row at 1433 Crosby St Apt 2 with no block (F20 of 7/8 is later than mail returned 7/1). F15 updates both Maxine and Raul Jimenez to 5520 Wansford Way 61109. Maria Lopez on F30 is the community borrower with card 23187000199974, not the student.
   - The work **agrees**
5. Expirations: new FT faculty and staff and Castellano (type 21 to 20) 06-30-2029; adjuncts Szymanski and Delgado 12-18-2026; new undergraduates and graduates 08-31-2027; dual credit 08-07-2026 except Wendt 12-18-2026; Luis Ortega 06-30-2028 (sponsor's date); Andre Whitfield 06-30-2029 (sponsor is new hire HR-1); Samuel Oduya 07-31-2026 (30 days, no proof of address); Walter Peters type 23, 06-30-2031; Joyce Engstrom 07-08-2026.
   - The work **agrees**
6. Leavers: block S for Amanda Keller (3 items, exp 06-30-2026), Cody Pruett (2 items, exp 07-07-2026) and Isaiah Steward (\$6.25, exp 07-08-2026). No block for Dennis Novak, Jonah Ferris, Vivian Nguyen or Greta Lindahl. Linda Novak's courtesy card also ends 07-02-2026 although she is not on the HR list.
   - The work **agrees**
7. Returned mail: new addresses for Curtis Dahl (712 Pearl St, Belvidere 61008) and Beth Carmody (4410 Odana Rd Apt 6, Madison WI 53711). Block A for Monica Reddy and Gary Hulse. Dale Kopp's existing block A is removed because of his new address on F19.
   - The work **agrees**
8. Seven existing records get a new 14-digit card number with the old number kept in the note: Raman, Simmons (lost), Sandstrom, Fahey (damaged), O'Connor-Reyes, Brooks, Mercer. Ewa Szymanski and Erik Lund are added with a blank barcode because their IDs are not made yet.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
