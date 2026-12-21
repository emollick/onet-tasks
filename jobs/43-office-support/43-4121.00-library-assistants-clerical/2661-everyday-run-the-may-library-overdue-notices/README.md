# Run the May library overdue notices

[All jobs](../../../README.md) › [Office support](../../README.md) › [Library Assistants, Clerical](../README.md) › everyday assignment for O\*NET task 2661

> **O\*NET task:** Review records, such as microfilm and issue cards, to identify titles of overdue materials and delinquent borrowers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | List every overdue item and delinquent borrower at a hospital library for May, and prepare the notice letter each borrower will be sent. |
|:---|:---|
| Employer (invented) | Kenduskeag Valley Medical Center, Health Sciences Library, Bangor, ME |
| To hand over | Excel overdue list and Word file of notice letters |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Circulation huddle, Fri May 15, 2026, 8:15 am**  
> Health Sciences Library, Kenduskeag Valley Medical Center  
> Present: Joyce Black, Richard Wagner, Malia Johnston, Elijah Patel, circ desk  
> Notes: Joyce
>
> - Summer hours start June 1. Malia is posting the sign.
> - After-hours cards: Richard keyed four of them in April and the rest since March 23 never got done. Scans of the whole box are in the folder. Anything not stamped as keyed or returned is a live loan.
> - Elijah scanned the shelves, the AV cabinet and the returns truck this morning. If a barcode is in his scan, the item is here, whatever the system says.
> - Jeanette Green starts clearing the June 30 residents on June 1, and the nursing students leave June 12. I need to see who in those groups still owes us.
>
> **ACTION: May overdue run. Circ desk, to Joyce by end of day today.**
>
> 1. **Overdue list (.xlsx).** Run date May 15. Same two sheets and same columns as Richard's April list, sorted by borrower. Add one column, "Leaving by 6/30", and put a Y for any active borrower whose card expires on or before June 30. Include the after-hours loans and put "After-hours card" in Notes for those.
> 2. **Notices (one .docx).** One letter per borrower, one to a page, in list order, ready to go out. Use our standard wording and fill in everything. No brackets or blanks left. I'll send them from here.
>
> Don't change anything in the system. I'll have Richard do the discharges and key the cards from your list on Monday.
>
> In the folder:
> - open_charges_2026-05-15.csv (pulled 7:05 this morning)
> - after_hours_cards_2026-05-15.pdf
> - shelf_scan_2026-05-15.txt
> - borrowers_2026-05-15.xlsx
> - overdue_list_2026-04-17.xlsx (last run, shows what each person was sent)
> - circulation_procedures_sec6_overdues.pdf
> - notice_wording.docx
>
> Joyce

Files that came with it ([all of them as text](inputs-as-text.md)):

- [after\_hours\_cards\_2026-05-15.pdf](inputs/after_hours_cards_2026-05-15.pdf) · PDF, 1.4 MB
- [borrowers\_2026-05-15.xlsx](inputs/borrowers_2026-05-15.xlsx) · Excel workbook, 26 KB
- [circulation\_procedures\_sec6\_overdues.pdf](inputs/circulation_procedures_sec6_overdues.pdf) · PDF, 52 KB
- [notice\_wording.docx](inputs/notice_wording.docx) · Word document, 37 KB
- [open\_charges\_2026-05-15.csv](inputs/open_charges_2026-05-15.csv) · CSV table, 35 KB
- [overdue\_list\_2026-04-17.xlsx](inputs/overdue_list_2026-04-17.xlsx) · Excel workbook, 15 KB
- [shelf\_scan\_2026-05-15.txt](inputs/shelf_scan_2026-05-15.txt) · text, 21 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [notices\_2026-05-15.docx](output/notices_2026-05-15.docx) · Word document, 46 KB
- [overdue\_list\_2026-05-15.xlsx](output/overdue_list_2026-05-15.xlsx) · Excel workbook, 17 KB

notices\_2026-05-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="notices_2026-05-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="notices_2026-05-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Joyce, the May overdue list and the notices are ready. The list has 68 items for 47 borrowers, plus 14 items on Not noticed. There are 44 letters, with a reply date of May 29.
>
> **Sending the notices**
> - **No letter:** Ismail Mohamed, Gavin Moody and Vanessa Whitten have only Billed items, so under 6.7 they get nothing.
> - **By mail:** Leo Attean, Kristen Beaulieu, Renee Flanagan, Andre Norwood, Caleb Pelletier and Elaine Varney. The other 38 go by email.
> - **Final notices:** 8 borrowers are newly billed, \$1,470.78 in all. Ulrich Keene's and Caleb Pelletier's items had no price on record, so I used the \$120.00 default.
>
> **Leaving by 6/30**
> - **On the list, residents:** Wendy Dana, Patrice Hebert, Wesley Hodgdon, Ismail Mohamed, Rachel Ortiz.
> - **On the list, nursing students:** Seth Crosby, Arjun Iyer, Marcus Leighton, Huy Tran.
> - **Overdue but not on the list:** Resident Seth Ingraham has one item claimed returned and another 6 days over, in grace. Nursing student Caleb Knowles has one item 1 day over, also in grace.
> - **Loans out, none overdue yet:** Residents Abdullahi Farah and Ayesha Khan. Nursing students Valerie Beaulieu, Estelle Frost, Eric Leighton, Nathan Nason, Ngozi Okafor and Yan Zhou.
> - **Jeanette:** Please give her names only. The list shows titles, and 6.7 keeps those from program offices.
>
> **For Richard on Monday**
> - **Cards to key:** 14 after-hours cards are still live, and 9 are on the list. These 4 also need keying but aren't on it, because they are in grace or not yet due:
>   - Ethan Pinkham, 31874004313822, taken 4/28
>   - Seth Hodgdon, 31874002108869, taken 4/26
>   - Felicia Higgins, 31874002029271, taken 5/2
>   - Vanessa Norwood, 31874005659199, taken 5/9
> - **Card not to key:** Hannah McKay's book was in this morning's scan, so it only needs reshelving.
> - **Discharges:** 7 charged items turned up in the scan and are marked "Discharge and reshelve". One is Jocelyn Santos's claimed return, which was on the truck.
>
> **Please check**
> - Estelle Leighton's card had no ID. I matched her to 205180 on name and department (Social Work).
> - Vanessa Knowles was on leave in April and is active now, so her item starts at First even though it is 52 days over.
> - Seth Petrov and Danielle Walsh each renewed an item after the April run, so those items start over at First.
>
> I added short notes beyond the ones you asked for, such as separation dates and default prices. Nothing was changed in the system.
>
> Files are in output/:
> - overdue_list_2026-05-15.xlsx
> - notices_2026-05-15.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every overdue item, stage, bill and suspension matches the library's records and rules, and all 44 letters are complete and correctly addressed. The one slip, a doubled period in one letter, changes nothing for the reader.
- **Nothing** (counts). The list and all 44 letters match the loan records, paper cards, shelf scan and library rules, including stages, bills and addresses. The only slip is a doubled period in one letter, which changes nothing.
- **Nothing**. I checked every listed loan, stage, bill and address against the library's records, and all were right. The 44 letters match the list and use the standard wording. One doubled period in one letter changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Wendy Dana's letter has two periods after the book title: "5th ed.. Please return it as soon as you can." There should be one. The meaning is still clear. *(wording)*

The verdict: The overdue list and all 44 letters match the library's records and rules, including stages, bills, suspensions, addresses and after-hours loans. The only fault is a doubled period in one letter, which can be fixed in seconds before sending.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every loan, stage, bill and exclusion follows the library's rules, including handwritten cards, separated staff, renewals and books found on the shelf. | Every overdue item, notice stage, bill and after-hours card is handled by the library's rules, including the awkward cases. | Every loan, stage, bill and suspension follows the library's rules, including tricky cases like after-hours cards, returned leave, renewals and separated staff. |
| What holds it back | One letter has a doubled period after a book title, and nothing points Joyce to the few judgment calls beyond the Notes column. | One letter has a doubled period after a book title, and nothing points Joyce to the few judgment calls beyond short notes. | One letter has a stray double period after a book title, which needs a quick fix before sending. |
| Why this grade | The list and all 44 letters can go out as they stand. Most clerks working through 200-plus loans, handwritten cards and layered rules in a day would get at least one stage, bill or exclusion wrong. | The list matches the source records on stages, dates, bills and leavers, and the letters are complete and ready to send. Most clerks would slip on at least one renewal, returned item or handwritten card here. | I rechecked the list against the charge file, scan, cards and rules and found no errors. All 44 letters are complete and ready to send. Most clerks would miss at least one exception in a run this fiddly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The list and all 44 letters match the loan records, cards, shelf scan and library rules, including stages, bills and addresses. The only fault is a doubled full stop in one letter, which misleads nobody.
- **Nothing** (counts). The list matches the loan records, cards, shelf scan and library rules, and all 44 letters are complete and correctly addressed. The only fault is a doubled full stop in one letter, which misleads nobody.
- **Nothing**. The list matches the loan records, shelf scan, cards and library rules. All 44 letters have the right address, stage and bill. The only flaw is a doubled full stop in one letter, which misleads nobody.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In Wendy Dana's letter (page 10), the sentence saying another borrower is waiting has two full stops after the book title: "5th ed.. Please return it". There should be one. *(wording)*

The verdict: The overdue list and all 44 letters match the library's records and rules: the right people, stages, bills, addresses and dates. They are ready to send. The only flaw is a doubled full stop in one letter.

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
| What it does best | It applies every overdue rule correctly across cards, shelf scan and system records, and gives Joyce 44 letters ready to send. | Every loan, stage, bill and suspension follows the library's rules, including awkward cases such as handwritten cards, renewals, leave and departed staff. | Every item is at the right stage, with shelf finds, leave, renewals, separations and unkeyed cards all handled by the library's own rules. |
| What holds it back | One letter has a doubled full stop after a book title, and the cover message is fairly dense. | One letter has a doubled full stop, and the covering message is dense, with many names to work through. | One letter has a doubled full stop after a book title, and the covering message is rather long. |
| Why this grade | The list, bills and letters held up under close checking, including tricky cases most clerks would trip on. The message also flags who is leaving, what to key on Monday and a privacy risk. Only a stray full stop is wrong. | The list and all 44 letters can be used today. My checks against the loan records found no errors, where most clerks would slip on a stage or card. The message also sets up Monday's work and protects borrower privacy. | My recheck of the list against the loan, scan and borrower files found no errors. All 44 letters are ready to send, and the message flags the judgment calls. Most clerks would miss at least one rule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the overdue run from the charge file, cards, scan, borrower file and April list: 68 listed items for 47 borrowers and 14 Not noticed items, the same as submitted with nothing missing or extra
- Checked due dates, days overdue, stages, prices, \$15 fees, totals, suspensions, Send by and Leaving by 6/30 on every Overdue row: no differences
- Read all 23 after-hours cards: 14 live, 9 on the list, 1 found on the shelf, 4 in grace or not yet due; call numbers, barcodes and IDs match
- Checked the special cases (separated staff, on leave, back from leave, renewed since April, holds, ILL, claims returned but found on the truck, default prices): all handled per section 6
- Compared all 44 notices with the list, borrower file and standard wording: order, addresses, tables, totals and conditional paragraphs are right, with no brackets or blanks left
- Rendered the notices: 44 pages, one letter to a page, nothing cut off or overlapping
- Checked the message's counts, \$1,470.78 billed total, mail list, leavers and discharge count: all correct
- Read the filled-in sentences in the notices: one has a doubled full stop

Inspector 2:

- Rebuilt the overdue run from the charge file, 14 unstamped after-hours cards, shelf scan, borrower file and April list: 68 items, 47 borrowers, same loans as submitted
- Compared due dates, days overdue, stage, price, total, suspension, send-by and Leaving by 6/30 on every Overdue row: no differences
- Read all 23 after-hours cards against the list: barcodes, dates, IDs and loan periods agree; the 9 listed and 5 unlisted cards are handled correctly
- Checked Not noticed: the same 14 items, with the right reasons (shelf, claims returned, leave)
- Checked all 44 letters for address, ID, template, item rows, stage, bill totals, conditional paragraphs and list order: all correct apart from one punctuation slip
- Rendered the notices: 44 pages, one letter per page, no leftover placeholders
- Checked the message's counts, the \$1,470.78 billed total, the mail list, the leaving-borrower names and the notes for Richard: all agree with the files

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Overdue sheet has 68 items held by 47 borrowers: First 39, Second 15, Final 10, Billed 4. Built from open charges plus unkeyed, unreturned after-hours cards, less 16 items in the 1-7 day grace and less the Not noticed items; stage moves one step on from the April list for the same loan.
   - The work **agrees**
2. Notices file has 44 letters: 24 with First wording, 12 Second, 8 Final. The 3 borrowers with only Billed items (Mohamed, Ismail; Moody, Gavin; Whitten, Vanessa) get none. Reply date is May 29, 2026.
   - The work **agrees**
3. Final bills total \$1470.78 over 10 items and 8 borrowers (replacement or default price plus \$15.00 each): Attean, Paige \$207.90; Beaulieu, Kristen \$87.99; Flanagan, Renee \$194.94; Keene, Ulrich \$135.00; Kerrigan, Felicia \$134.95; Norwood, Andre \$250.00; Ortiz, Rachel \$325.00; Pelletier, Caleb \$135.00. Carried Billed items total \$673.89: Mohamed, Ismail \$338.95; Moody, Gavin \$179.99; Whitten, Vanessa \$154.95.
   - The work **agrees**
4. Not noticed sheet has 14 items. Found on shelf 8: McKay, Nicole, Santos, Jocelyn, Martin, Marcus, Neptune, Holly, Dana, Amanda, Leighton, Marcus, Dumont, Simone, McKay, Hannah (Santos's is also claimed returned; McKay, Hannah's is an after-hours card). Claims returned 3: Bishop, Haskell, Ingraham (Seth). On leave 3: Dana, Aaron (2) and Nguyen, Linh.
   - The work **agrees**
5. Nine listed items come only from after-hours cards, all First: Costa, Felicia (due 04/28/2026, 17 days); Costa, Frank (due 05/03/2026, 12 days); Crosby, Seth (due 04/24/2026, 21 days); Deschaine, Caleb (due 04/27/2026, 18 days); Deschaine, Caleb (due 05/04/2026, 11 days); Hodgdon, Wesley (due 05/07/2026, 8 days); Knowles, Nathan (due 04/20/2026, 25 days); Leighton, Estelle (due 04/27/2026, 18 days); Tran, Kim (due 04/21/2026, 24 days). Leighton, Estelle's card has no ID number; name and department match ID 205180.
   - The work **agrees**
6. Suspended borrowers, 14: Attean, Paige; Beaulieu, Kristen; Flanagan, Renee; Hodgdon, Wesley; Keene, Ulrich; Kerrigan, Felicia; Leighton, Marcus; Lunt, Caleb; Mohamed, Ismail; Moody, Gavin; Norwood, Andre; Ortiz, Rachel; Pelletier, Caleb; Whitten, Vanessa. Hodgdon, Leighton (Marcus) and Lunt are suspended for three items, the rest for a Final or Billed item. Hodgdon's third item is an after-hours card. Dumont, Simone is not suspended because her third item was found on the shelf.
   - The work **agrees**
7. Leaving by 6/30, 9 borrowers: Crosby, Seth; Dana, Wendy; Hebert, Patrice; Hodgdon, Wesley; Iyer, Arjun; Leighton, Marcus; Mohamed, Ismail; Ortiz, Rachel; Tran, Huy. Separated staff are not active and are not marked.
   - The work **agrees**
8. Separated staff (Flanagan, Renee; Norwood, Andre; Pelletier, Caleb) go straight to Final and by mail. Attean, Leo; Beaulieu, Kristen; Varney, Elaine also go by mail because they have no email. Knowles, Vanessa is back from leave and starts at First. ILL and waiting-borrower items have no grace: Dana (Wendy), Hatch, Mitchell (Seth), Nason.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
