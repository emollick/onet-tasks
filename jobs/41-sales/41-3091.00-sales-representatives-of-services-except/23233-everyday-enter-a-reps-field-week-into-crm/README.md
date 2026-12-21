# Enter a rep's field week into CRM

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Representatives of Services, Except Advertising, Insurance, Financial Services, and Travel](../README.md) › everyday assignment for O\*NET task 23233

> **O\*NET task:** Maintain customer records using automated systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a sales rep's field notes, emails, business cards and the dispatch log into one workbook of new and changed customer records, ready to load into the CRM. |
|:---|:---|
| Employer (invented) | Tierra Blanca Shredding & Records, Amarillo, TX |
| To hand over | Excel import workbook (Accounts, Contacts, Opportunities, Activities) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sales, Friday, October 16, 2026**
>
> **Keith Marquez** 1:12 PM  
> Jin, I need Luz's week in the CRM before Monday's pipeline meeting. She's been on the road since Monday and none of it is entered.
>
> **Luz Pierce** 1:15 PM  
> Sorry Jin! Everything's in the folder: my field notes, the cards I picked up, and my customer email for the week. I'm off this afternoon with no signal, back Monday.
>
> **Keith Marquez** 1:16 PM  
> Ruben's dispatch change log is in there too. Some of it never went through Luz, so get those changes in as well. The CRM export is from this morning.
>
> **Dmitri Mensah** 1:19 PM  
> Put it on the import template. One Excel workbook, all four tabs: Accounts, Contacts, Opportunities, Activities. New and changed records only. Call it CRM_import_Pierce_2026-10-16.xlsx and drop it back in the folder. I load at 7:00 Monday and the import kicks out anything that doesn't follow the entry guide. That's in the folder if you need it.
>
> **Keith Marquez** 1:21 PM  
> Meeting's at 8:00 and I'm running it straight off her opportunity list. Stages, amounts, close dates and next steps need to be right. Keep her as owner on everything. No write-up, just the file.
>
> **Jin Pena** 1:22 PM  
> On it.
>
> ---
>
> Files in the folder:
> - CRM_export_Pierce_2026-10-16.xlsx
> - CRM_import_template.xlsx
> - CRM_entry_guide.docx
> - Luz_field_notes_wk_2026-10-12.txt
> - Luz_customer_email_wk_2026-10-12.pdf
> - Business_cards_wk_2026-10-12.jpg
> - Dispatch_change_log_2026-10-12_to_10-16.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Business\_cards\_wk\_2026-10-12.jpg](inputs/Business_cards_wk_2026-10-12.jpg) · picture, 417 KB
- [CRM\_entry\_guide.docx](inputs/CRM_entry_guide.docx) · Word document, 38 KB
- [CRM\_export\_Pierce\_2026-10-16.xlsx](inputs/CRM_export_Pierce_2026-10-16.xlsx) · Excel workbook, 42 KB
- [CRM\_import\_template.xlsx](inputs/CRM_import_template.xlsx) · Excel workbook, 118 KB
- [Dispatch\_change\_log\_2026-10-12\_to\_10-16.csv](inputs/Dispatch_change_log_2026-10-12_to_10-16.csv) · CSV table, 3 KB
- [Luz\_customer\_email\_wk\_2026-10-12.pdf](inputs/Luz_customer_email_wk_2026-10-12.pdf) · PDF, 52 KB
- [Luz\_field\_notes\_wk\_2026-10-12.txt](inputs/Luz_field_notes_wk_2026-10-12.txt) · text, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CRM\_import\_Pierce\_2026-10-16.xlsx](output/CRM_import_Pierce_2026-10-16.xlsx) · Excel workbook, 127 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Luz's week and Ruben's dispatch changes are in the import file, on Dmitri's template and ready for the 7:00 load. I checked it against the entry guide, the picklists and this morning's export, but I couldn't run the import itself.
>
> | Tab | New | Updated |
> |---|---|---|
> | Accounts | 2 | 22 |
> | Contacts | 9 | 12 |
> | Opportunities | 6 | 11 |
> | Activities | 34 | 0 |
>
> **Keith, for the 8:00 meeting**
> - **Closed Won:**
>   - Sandhill renewal, \$1,742
>   - Sunset Bone & Joint, \$2,392
>   - Sod House add-on, \$416
>   - Palo Blanco Georgia St add-on, \$728
> - **Closed Lost:**
>   - Llano Vista, to Vaultline on price
>   - Olsen Park, no need
>   - Cross Bar, office closing
> - **Amistad purge:** it was already won, and now shows the billed \$377.
> - **Cita Canyon ISD (\$990):** I left the close date at 10/23, when the PO is due. The board votes 10/20, but nothing moves without the PO.
> - **Frio Draw (\$832) and Santa Fe Crossing (\$2,548):** both are at Site Walk because neither has a written price yet. Luz owes those quotes by 10/21 and 11/06.
> - **Dixon Creek (\$546):** this is Luz's guess of 1 console every 4 weeks. She walks the site 10/21.
>
> **Dmitri, for the load**
> - **Later changes:** dispatch changes that take effect after Monday are in Service Notes only, per the guide. The current fields stay as they are until someone updates them.
> - **Sandhill:** the agreement dates are already the new term, 12/01/2026 to 11/30/2029. The \$67 rate is in Service Notes until 12/01.
> - **Frio Draw duplicate:** A-1087 merges into A-1036, and Hector Murphy and the open opportunity move with it.
> - **Sunset:** I cleared Current Vendor because they are now a customer.
> - **Palo Blanco:** Thursday's visit is logged on Main, where Priya Nair is the contact, but it links to the Georgia St opportunity.
>
> **To confirm with Luz on Monday (my calls)**
> - Abebe Jones (Rimrock Canyon) and Becca Lyle (Caliche Ridge) are entered as Day-to-Day, not Decision Maker.
> - Ray Garza is the primary contact at Whiteface, though she hasn't met him yet.
> - Shauna Reid's title at Sunset is blank because we weren't given one.
>
> The file is `output/CRM_import_Pierce_2026-10-16.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The file follows the import template and entry guide. The amounts, stages, dates and next steps I checked match the notes, emails, cards and dispatch log, so it can be loaded Monday and used for the meeting.
- **Nothing** (counts). Stages, amounts, close dates and next steps match the notes, emails and dispatch log. The file follows the template and entry guide, so it can be loaded and used for Monday's meeting as it is.
- **Nothing**. Every visit, call, email and dispatch change is entered on the right template. Amounts, stages, dates and next steps match the sources and entry guide, so it can be loaded Monday and used for the meeting.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The import file records the whole week correctly: deal stages, amounts, close dates and next steps match the notes, emails, cards and dispatch log, and entries follow the entry guide. No mistakes were found, so it can be loaded for Monday's meeting.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every stage, amount, close date and next step on the opportunity list matches the notes, emails, dispatch log and entry guide. | Every stage, amount, close date and next step on the opportunity list matches the notes, emails and entry guide, so Monday's meeting can run from it. | Every stage, amount, close date and next step on the opportunity list matches the notes, e-mails and dispatch log under the entry guide's rules. |
| What holds it back | nothing | Only trivial quibbles, such as the bank visit logged on the main account but tied to the Georgia St opportunity. | nothing |
| Why this grade | It catches the traps most people would miss: the duplicate account, future-dated changes, dispatch-only updates and the contact who changed companies. The amounts calculate correctly, and it should load Monday and run the meeting without rework. | It catches the traps most people would miss: the duplicate account, future-dated changes kept in notes, dispatch-only changes, and private remarks left out. The sums are right and the file should load without rework. | It catches the traps most people would miss: the duplicate account, future-dated changes kept in notes, dispatch-only changes and the billed purge amount. I found no error that would upset the import or Monday's meeting. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The stages, amounts, dates and next steps match the notes, emails, cards and dispatch log, and the file follows the template and entry guide. The one slip is a loose sentence in the message; the file itself is right.
- **Nothing** (counts). The file matches the notes, emails, cards and dispatch log, and follows the entry guide. Stages, amounts, dates and next steps are right. The one slip is a loose sentence in the message, which doesn't affect the load or meeting.
- **Nothing**. The sales stages, amounts, dates and next steps match Luz's notes, the emails and the entry guide. The only slip is a loose sentence in the message about two service stops, which the file itself records correctly.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message tells Dmitri that dispatch changes taking effect after Monday are in Service Notes only. The two service stops, Palo Blanco Western St (11/19) and Cross Bar (10/28), are in Service End Date instead. The file itself is correct. *(wording)*

The verdict: The import file is complete and correct: stages, amounts, dates, next steps, the duplicate merge and the dispatch changes all match the source files and entry guide. The only slip is one sentence in the message misdescribing where two service stops were entered.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | Every stage, amount, close date and next step on the opportunity list matches the source notes and the entry guide's rules. | Every stage, amount, close date and next step on the opportunity list matches the notes, emails and entry guide, so Keith can run Monday's meeting from it. | It applies the entry guide's subtle rules correctly throughout, so stages, amounts, dates and next steps can be used directly in Monday's meeting. |
| What holds it back | The covering message is longer than the "no write-up" request wanted, and it misstates where the two service stops are recorded. | The covering message is long for a "no write-up" request and wrongly says all later dispatch changes sit in Service Notes only. | The covering message is longer than "no write-up" called for and slightly misstates where the two service stops are recorded. |
| Why this grade | The file can be loaded and the meeting run from it. It handles the duplicate account, future-dated changes, staff departures and privacy rules correctly, where most people would slip on several. The only error is one harmless line in the message. | The file pulls a messy week from five sources onto the template with no errors that matter. It handles the traps most people miss: a duplicate account, future-dated changes, a moved contact and private family details. | Dozens of scattered notes, emails, cards and dispatch entries became a load-ready file with no mistake that matters. Most experienced people would miss a few of the duplicates, future-dated changes or amount rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 17 opportunity rows from the notes, emails and dispatch log: stages, amounts (1742, 2392, 377, 832, 2548, 990, 280, 416, 754, 728, 672, 546), close dates and next steps all match
- Checked all 18 dispatch log entries against the Accounts tab: already-effective changes are in the fields, later ones are in Service Notes or Service End Date, and none is missing
- Compared every UPDATE row with the export: IDs exist, no unchanged values were re-sent, and existing Service Notes were carried forward (only the gate code was replaced, correctly)
- Checked all 21 contact rows against the cards and emails: names, titles, phones, extensions and emails are right, with one Primary per account after the load
- Counted loggable visits, calls, voicemails and emails independently: 34, matching the 34 activity rows. The locked Palo Blanco stop is correctly left out, and no health or family details are included
- Tested the Frio Draw merge: A-1087 goes into A-1036, the contact and opportunity are re-pointed, the card name and phone are on the kept record, and Darla Voss is set to Left
- Tested picklist values, date and phone formats, ZIP and extension as text, NEW- numbering, cross-tab links, headers and validations against the template: no failures
- Checked the message's record counts and figures against the workbook: they agree, apart from one loose statement about Service Notes

Inspector 2:

- Template: all five tabs are present, headers match the template, and the Picklists tab is unchanged. Every picklist value is valid ([CLEAR] is allowed by the guide). Dates, phones, ZIP and Ext are formatted correctly.
- Opportunities: recalculated all 11 amounts entered or changed (990, 2392, 377, 832, 2548, 280, 416, 754, 728, 672, 546), plus the Sandhill renewal at 1742. All are correct under the guide's stops-per-year and box formulas.
- Opportunities: checked stages, close dates, next steps, loss reasons and competitor on all 17 rows against the notes, e-mails and guide. All agree.
- Accounts: traced all 18 dispatch log entries. Changes in effect by the load date are in the fields, later ones are in Service Notes with existing notes carried forward, and stops are in Service End Date.
- Accounts: checked the Frio Draw merge, the Haskett rename, vendor contract dates, the Stratton PO, the Sunset agreement and both new accounts. All are correct. The Santa Fe 60-day notice date of 01/30/2027 is also right.
- Contacts: checked 12 updates and 9 new records against the business cards and e-mails. Names, phones, extensions, e-mails, Left status and one primary per account are correct.
- Activities: built my own list of visits, calls, voicemails and e-mail exchanges and got 34, which matches. Dates, types, contacts and follow-ups agree. The locked Palo Blanco stop and the dispatch entries are correctly left out, and no health or family details appear.
- Message: the record counts (2/22, 9/12, 6/11, 34/0) and the dollar figures match the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Opportunities, 11 updates: O-2201 stays Closed Won, amount 377 (58 boxes billed at 6.50); O-2188 Closed Lost 10/12/2026, Price, Vaultline; O-2190 Closed Lost 10/12, No Need; O-2184 Quoted, close 01/15/2027, next step 01/11/2027; O-2195 Quoted, 990 (165 x 6), close 10/23, next step 10/21; O-2163 Quoted, close and next step 11/06; O-2204 Site Walk, 832 (64 x 13), close 10/30, next step 10/21, moved to A-1036; O-2206 Site Walk, 2,548 (98 x 26), close 12/18, next step 11/06; O-2197 Closed Won 10/15, 2,392 (92 x 26); O-2209 Closed Lost 10/16, Out of Business/Moved; O-2179 Closed Won 10/14, 1,742 (67 x 26). Closed ones have Next Step and its date cleared where filled.
   - The work **agrees**
2. Opportunities, 6 new: Bluestem purge, Quoted, 280 (40 x 7), close 10/23, next step 10/23; Sod House add-on, Closed Won 10/12, 416 (16 x 26); Rimrock Canyon scheduled service, Verbal, 754 (58 x 13), close 10/20, next step 10/20; Palo Blanco Georgia St add-on (A-1004), Closed Won 10/15, 728 (14 x 52); Briggs Ledbetter storage, Quoted, 672 (140 x 0.40 x 12), close 10/26, next step 10/27; Dixon Creek scheduled service, Qualify, 546 (42 x 13), close 11/13, next step 10/21. No opportunity for Whiteface Title (no need discussed) or for Yucca's frequency cut.
   - The work **agrees**
3. After the load Luz's book has 19 open opportunities worth 17,257: Qualify 4 / 2,470, Site Walk 4 / 7,228, Quoted 9 / 6,259, Verbal 2 / 1,300. Won this week: 4 for 5,278 (2,392 + 1,742 + 416 + 728).
   - The work **agrees**
4. Accounts: 2 new (Rimrock Physical Therapy - Canyon with parent A-1021, Type Prospect until signed; Whiteface Title & Abstract, Hereford) and about 22 updated. Six of the updates come only from the dispatch log: Wed to Thu route day for A-1022, A-1031, A-1032, A-1057 (and for A-1061, which Luz's email also changes), the 64-gal to 96-gal swap at A-1072, and gate code 4471# at A-1028.
   - The work **agrees**
5. Frio Draw duplicate: keep A-1036 (lower ID), renamed Frio Draw Cattle Feeders, LLC with phone (806) 555-2050 and former name in AKA; A-1087 gets Type Duplicate and Merge Into ID A-1036; Hector Murphy's contact and O-2204 are re-pointed to A-1036; Darla Voss is set to Left.
   - The work **agrees**
6. Service changes keyed from the log with later effective dates added to the existing Service Notes: A-1052 Every 2 Weeks eff 11/06/2026; A-1004 3 consoles at 66 eff 11/19; A-1026 rate 67 eff 12/01 with term 12/01/2026 to 11/30/2029; A-1033 new address eff 11/04; Thu route eff 10/22. Stops: Service End Date 11/19/2026 on A-1005 and 10/28/2026 on A-1049, Type left as Customer. A-1070 becomes Customer: 3 consoles + one 64-gal, Every 2 Weeks, Tue, 92, 10/27/2026 to 10/26/2029.
   - The work **agrees**
7. Contacts: 9 new (Kelsey Ortiz, Abebe Jones, Priya Nair, Shauna Reid, Joyce Pell, Dale Pruitt at Dixon Creek, Becca Lyle, Sonia Leal, Ray Garza) and about 11 updated. Set to Left: Tammy Rudd, Walt Embry, Ron Hatch, Dale Pruitt at Caliche Ridge, Norm Aldridge, Darla Voss. New emails for Neil Haskett and Elaine Foss; card details for Hector Murphy and Lorena Tafoya; Email Opt-Out Y for Paula Reyes. Marcy Dunn's phone may also follow Sod House's new main number.
   - The work **agrees**
8. Activities: 34 rows. Mon 6, Tue 8, Wed 6, Thu 10, Fri 4; by type 11 visits, 11 calls, 1 voicemail, 11 emails (the same-day exchange with Teresa Baca is one). Monday's locked bank is not logged, nor are dispatch entries or texts to Ruben. Family and health remarks in the notes stay out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
