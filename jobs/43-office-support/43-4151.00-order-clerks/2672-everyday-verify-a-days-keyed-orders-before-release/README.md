# Verify a day's keyed orders before release

[All jobs](../../../README.md) › [Office support](../../README.md) › [Order Clerks](../README.md) › everyday assignment for O\*NET task 2672

> **O\*NET task:** Verify customer and order information for correctness, checking it against previously obtained information as necessary.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 22 keyed filter and belt orders against customers' purchase orders and company files, correct the entry errors, and write up the orders that must be held. |
|:---|:---|
| Employer (invented) | Dort Filter & Belt Supply, Inc., Flint, MI |
| To hand over | Excel workbook: corrected order headers and lines, corrections log, and holds list with questions |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket OD-26-0047**  
> **Queue:** Order Desk / Verification  
> **Opened:** Tue 01/13/2026, 7:20 AM  
> **Requested by:** Bernice Patterson, Order Desk Supervisor  
> **Priority:** High  
> **Due:** Today, 1:30 PM. Charles Diaz starts pulling at 2:00.
>
> **Subject:** Verify batch 0112 before release
>
> Verify all 22 sales orders keyed from Monday's email, fax and phone orders, SO 261048 to 261069. Tunde Reyes keyed the batch on his second day. Check every field on every order. Do not sample.
>
> Attached:
>
> - `SO_batch_0112_as_keyed.xlsx`: the export, headers and lines
> - `PO_packet_2026-01-12.pdf`: what the customers sent, in order of receipt
> - `Customer_file.xlsx`: accounts, ship-tos, tax certificates
> - `Item_file.xlsx`: items, price levels, superseded items, customer x-ref
> - `Price_agreements_and_quotes.xlsx`
> - `Order_history_2025-11-13_to_2026-01-09.csv`: prior orders for these accounts
> - `OD-07_Order_Verification.docx`: follow it as written
>
> Return one file, `SO_batch_0112_verified.xlsx`, laid out per OD-07 section 5:
>
> 1. Headers and Lines, same columns as the export, corrected in place, Status filled on every order and every line.
> 2. Corrections.
> 3. Holds.
>
> The file loads straight back into the order system, so do not rename, move or add columns on Headers and Lines. Totals must tie to the lines.
>
> The hold questions go out this afternoon in your wording. Write each one so it can be sent without editing.
>
> If an order is right as keyed, mark it and move on. I do not need comments on clean orders.
>
> B. Patterson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Customer\_file.xlsx](inputs/Customer_file.xlsx) · Excel workbook, 17 KB
- [Item\_file.xlsx](inputs/Item_file.xlsx) · Excel workbook, 16 KB
- [OD-07\_Order\_Verification.docx](inputs/OD-07_Order_Verification.docx) · Word document, 38 KB
- [Order\_history\_2025-11-13\_to\_2026-01-09.csv](inputs/Order_history_2025-11-13_to_2026-01-09.csv) · CSV table, 16 KB
- [PO\_packet\_2026-01-12.pdf](inputs/PO_packet_2026-01-12.pdf) · PDF, 208 KB
- [Price\_agreements\_and\_quotes.xlsx](inputs/Price_agreements_and_quotes.xlsx) · Excel workbook, 11 KB
- [SO\_batch\_0112\_as\_keyed.xlsx](inputs/SO_batch_0112_as_keyed.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SO\_batch\_0112\_verified.xlsx](output/SO_batch_0112_verified.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Bernice,
>
> All 22 orders in batch 0112 are checked, every field and line. The verified file is ready to load, and every order total ties to its lines.
>
> | Status | Orders |
> |---|---|
> | Verified as keyed (7) | 261049, 053, 057, 059, 062, 068, 069 |
> | Corrected, release (11) | 261048, 050, 051, 052, 054, 055, 058, 060, 063, 065, 067 |
> | Part release (1) | 261061: line 2 held, lines 1, 3 and 4 release |
> | Held (3) | 261056, 064, 066 |
>
> **For Charles before 2:00:** he needs to pull from the corrected file. These orders would ship wrong, short or late as keyed:
> - **261048:** line 4 is 84, not 48.
> - **261050:** the belt is BX75, not B75. It is due Friday 1/16, not 1/19.
> - **261051:** Genesee sent Revision 1 at 2:47 PM and it was never keyed. Line 2 goes to 60, line 6 is added, and it is due 1/20, not 1/27.
> - **261052:** line 2 is 6 cases, not 6 each.
> - **261054:** it ships to the Ambulatory Pavilion, not Main Campus. Line 3 is MERV 13, not MERV 8.
> - **261060:** this is Burton Commerce Park **II** (10719), shipping to Bldg E.
> - **261063:** two discontinued items are replaced with their PL8 equivalents.
> - **261067:** line 11, on page 2 of the PO, was missed and is now added.
>
> **Holds:** there are five questions on four orders, ready to send.
> - **261056, Owosso:** it matches SO 260977, which shipped 1/9. Send this one first, since the requested date is Thursday 1/15.
> - **261061, Fenton Lakes:** they ordered 10 bag filters, but we sell them only in cases of 4.
> - **261064, Swartz Creek:** the PO uses quote Q-25-1163, which expired 12/31. There are two questions for William Choi, one per line. The account is ship complete, so the whole order waits. I left the disputed prices as keyed.
> - **261066, Lapeer Plating:** the PO ships to 2285 Imlay City Rd, which is not on file.
>
> **Also needs someone:** I-69 Autobody's resale certificate expired 12/31/2025, so 261058 releases with 6% tax. OD-07 does not make this a hold, so no message is written. Someone should ask them for a new certificate.
>
> **How I logged price changes:** a unit price that changed because of an item or UOM correction has its own row on Corrections, because OD-07 does not list unit price among the fields that need no row.
>
> The file is `/work/output/SO_batch_0112_verified.xlsx`.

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

- **Nothing**. Checked against the customers' documents, price files and procedure, every order is right. The keying errors are fixed, totals match, the right four orders are held, and the questions can be sent as written.
- **Nothing** (counts). Every order matches the customer documents, price records and house rules. Keying errors are fixed, totals add up, the right four orders are held, and the questions can be sent as written.
- **Nothing**. Every order matches the customers' documents, price files and procedure. Totals add up, the layout is unchanged for loading, the right orders are held, and the questions can be sent as written.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 22 orders are checked correctly against the customers' documents and company files. Every keying error is fixed and logged with its source, totals tie to the lines, and the hold questions can be sent as written. No mistakes were found.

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
| What it does best | It catches every planted keying error, including the late revision, expired tax certificate and wrong sister company, and traces each fix to its source. | It finds every keying error across 22 orders, including a late PO revision and a missed second page, and every total ties to its lines. | It catches the keying errors across all 22 orders, including the late revision and missed second page, and cites a source for each fix. |
| What holds it back | The two price questions to the salesperson are long and nearly repeat each other, so they read more heavily than they need to. | Some hold questions are long, and the two Swartz Creek price questions to the same salesperson largely repeat each other. | Some hold questions are long, and the two Swartz Creek price questions repeat most of the same text. |
| Why this grade | I rechecked prices, totals and account codes against the source files and found no errors. The right four orders are held or part-held, and the questions can be sent as written. Most clerks would miss something here. | I checked the orders against the customer documents, price files and procedure and found no errors. The right orders are held, the rest can ship, and the questions can be sent as written. Most clerks would miss something. | Corrections, totals and status codes checked out against the customer orders and company files. The right four orders are held, with questions ready to send. Most clerks working to this deadline would miss at least one trap. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 22 orders match the customers' documents, price files and customer records. Totals add up, the column layout is unchanged, the right orders are held, and the questions can be sent as written.
- **Nothing** (counts). All 22 orders match the customers' documents, price files and customer records. Every keying error was caught, totals add up, the layout is unchanged, and the five hold questions can be sent as written.
- **Nothing**. Checked against the customers' orders, price lists and customer file, every keying error was caught and properly corrected, totals add up, the layout is unchanged, and the hold questions can be sent as written.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 22 orders match the customers' documents and the company's price, tax and address files. Every keying error is fixed and logged, totals tie, and the hold questions can be sent as written. Nothing was found wrong.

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
| What it does best | It catches every planted keying error, including the late revision, the missed page-two line and the sister-company account, and applies the hold rules correctly. | It catches every keying error across 22 orders, including the late Genesee revision, the missed page-two line and the expired tax certificate, each with its source. | It catches every planted keying error, including the late revision, missed page-two line and expired certificate, and every total ties to its lines. |
| What holds it back | The two pricing questions to the salesperson are long and largely repeat each other, so they read heavier than a quick message needs to. | The two Swartz Creek price questions are long and largely repeat each other, so the salesperson reads nearly the same message twice. | The two price questions to the salesperson largely repeat each other, and Davison's two-cent price difference is booked without being mentioned. |
| Why this grade | All 22 orders were checked correctly, totals tie, the right four orders are held, and the questions can be sent as written. Most clerks under this deadline would miss at least one trap. | I checked the orders against the customer documents, price files and procedure and found no errors. Totals tie, the right orders are held, and the questions can be sent as written. Most clerks would miss something in this batch. | I checked all 22 orders against the customer documents and price files and found no errors. The right orders are held, the questions can be sent unedited, and most clerks would miss something under this deadline. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 22 orders with the 24 packet pages (PO no., release/revision, dates, ordered by, ship-to, ship via, notes, items, quantities, UOM): all match, apart from the disputed ship-to on 261066, correctly left as keyed
- Checked by code the customer name, ship-to, freight terms, pay terms, tax code and salesperson against the customer file: the only tax difference is 261058 coded MI6, correct because its certificate expired 12/31/2025
- Re-priced every line by quote, then agreement in effect 01/12/2026, then price level, with CS at case pack: all correct; only the held Swartz Creek lines differ, left as keyed per OD-07
- Checked full-case multiples on items we do not break: only 261061 line 2 (10 EA, case of 4) fails, and it is held
- Checked customer x-refs, item descriptions and superseded items: all correct; both SP7 type D replacements entered at their own price
- Compared order history for duplicates: only 261056 matches (SO 260977); 261065 is a new blanket release, 14
- Recalculated all extensions and order totals: every order ties to its lines
- Diffed the verified file against the keyed export: same columns and order, data types and number formats kept, two missed lines added in PO position
- Matched the Corrections rows to the actual changes and cited packet pages: every change is logged or follows from another correction; sources are right
- Recalculated the figures in the Holds questions (664.16, 996.24, 47.16, 23.04, 8.0%, 848.76, 819.80) and checked contacts and dates: all correct
- Checked status codes on headers and lines against OD-07 section 4, and the counts and statements in the message: all consistent
- PO price on 261055 line 2 is 6.78 against our 6.80 (0.3%): booking our price without a hold is right under OD-07

Inspector 2:

- Read all 25 packet pages (text and images) and compared them with every header and line of the verified file: all POs, revisions, dates, quantities, UOMs, ship-tos and notes match the governing document
- Recomputed every unit price from quotes, agreements in date and price levels, with case pack for CS: all match except the two 261064 lines, correctly left as keyed and held
- Recomputed all line extensions and order totals: all tie, no exceptions
- Checked customer name, ship-to, freight, pay terms, salesperson, ship via and tax code against the customer file: the only differences are 261058 (lapsed certificate, MI6 is right) and 261069 (will call, per the PO)
- Checked case multiples on no-break items: only 261061 line 2 (10 against a case of 4) fails, and it is held
- Checked order history for duplicates: only Owosso PO 55190 (SO 260977) matches, and it is held
- Checked customer part numbers against the x-ref, and superseded items against the type D replacements: all correct
- Diffed the keyed export against the verified file: every change has a Corrections row or is a value that follows from one, and no unneeded change was made
- Checked the status codes on headers and lines against OD-07 section 4: all consistent, including the part release and the whole-order holds
- Checked the figures, dates, contacts and history claims in the five hold questions (8.0%, \$47.16, \$23.04, \$664.16, \$996.24, \$848.76, 12/19/2025 prices): all correct
- Checked column names, order, cell types and formats on Headers and Lines against the export: layout unchanged
- Checked the counts and statements in the message against the file: they agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order status: 7 verified as keyed (261049, 261053, 261057, 261059, 261062, 261068, 261069); 11 corrected (261048, 261050, 261051, 261052, 261054, 261055, 261058, 261060, 261063, 261065, 261067); 1 part release (261061); 3 held whole (261056, 261064, 261066). Lines: 105 after two are added to the 103 keyed; 78 V, 16 C, 11 H.
   - The work **agrees**
2. Entry errors against the customer's document: 261048 ln 4 qty 48 to 84; 261050 requested date 01/19 to 01/16 and ln 6 B75 to BX75 at 20.77; 261052 ln 2 UOM EA to CS at 81.60; 261054 ship-to 01 to 03 and ln 3 PL8-24X24X4 to PL13-24X24X4 at 20.71 (x-ref 20014417); 261055 PO 77821 to 77812; 261067 ln 11 added from PO page 2, 5VX900, 4 EA at 31.49.
   - The work **agrees**
3. 261051 was keyed from Revision 0. Revision 1 arrived at 2:47 PM (packet p. 23) and governs: revision 1, requested date 01/27 to 01/20, ln 2 qty 36 to 60, ln 6 added, BG13-24X24X22-8P, 16 EA at 54.20. Order total 3,157.69.
   - The work **agrees**
4. 261060 belongs to account 10719 Burton Commerce Park II LLC, not 10718: ship-to Bldg E, 1605 S Genesee Rd, terms NET 15, and quote Q-25-1187 prices 12.99, 11.70 and 13.96 on lines 1 to 3. Order total 1,482.80.
   - The work **agrees**
5. Corrections from company files: 261058 tax code EX to MI6 (resale certificate expired 12/31/2025); 261063 lines 1 and 2 SP7 items to direct replacements PL8-20X25X1 at 6.47 and PL8-16X20X1 at 5.49; 261065 release 13 to 14 and 2026 agreement prices 7.21, 6.59, 5.35, 79.18 on lines 1 to 4.
   - The work **agrees**
6. Holds: 261056 PO 55190 repeats SO 260977, shipped 01/09 (ask Owosso Castings Purchasing Dept); 261061 ln 2 is 10 bag filters, case of 4, no broken cases, so 8 or 12 (ask Layla Vega), other three lines release; 261064 quote Q-25-1163 expired 12/31/2025, PO 15.02 and 11.00 against 16.33 and 11.96, Ship Complete Y holds the order (ask William Choi); 261066 ship-to 2285 Imlay City Rd is not on file (ask Hector Nunez).
   - The work **agrees**
7. 261055 ln 2: PO price 6.78 against 6.80 is 0.3%, within the 1.0% limit, so it stays at 6.80 and is not a hold. 261065 is a new release on blanket B-2210, not a duplicate.
   - The work **agrees**
8. Merchandise total for the batch is 34,338.70 after correction, against 32,145.53 as keyed. The corrections log has 30 rows if each corrected field is one row and values that only follow from another correction are left out.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
