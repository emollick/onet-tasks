# Proof an accounts payable batch before posting

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › everyday assignment for O\*NET task 2486

> **O\*NET task:** Check figures, postings, and documents for correct entry, mathematical accuracy, and proper codes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a new clerk's batch of vendor invoices against the paper, correct wrong amounts, dates, and codes, and list every correction before the batch is posted. |
|:---|:---|
| Employer (invented) | Pelham Costume Works, Inc., New York, NY |
| To hand over | Excel workbook with corrected batch header and detail, plus a corrections list |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Doris Hernandez <doris@pelhamcostumeworks.com>  
> **To:** Amy Reynolds <amy@pelhamcostumeworks.com>  
> **Cc:** Bobby Walsh <bobby@pelhamcostumeworks.com>  
> **Date:** Friday, December 11, 2026, 9:12 AM  
> **Subject:** Proofing A/P batch 2612-01 before I post
>
> Good morning Amy,
>
> I hope your week has been kinder than mine! Could you proof A/P batch 2612-01 for me? It's Bobby's first batch on his own, and a big one, since nothing was entered the week after Thanksgiving. He has worked hard on it, but the batch doesn't agree with his tape, so I'd like your eyes on all of it before it goes to the ledger.
>
> Please check every entry against its invoice: vendor, invoice number, dates, amounts, account and job. Check the vendors' own arithmetic too. Then fix whatever needs fixing, so the batch is ready for me to import.
>
> Please send back one Excel workbook, AP_Batch_2612-01_corrected.xlsx, with:
>
> - **Batch Header**, updated to the corrected figures
> - **Batch Detail**, corrected, with the same columns in the same order, since the import reads it that way
> - **Corrections**, a new tab with one line for each change: entry number, vendor, invoice, what was keyed, what it should be, and why. Under that, tie the corrected batch total back to Bobby's tape.
>
> Bobby will go through the Corrections tab to learn from it, and I'll use it to call any vendors who billed us wrong, so plain wording is perfect.
>
> Everything is attached:
>
> - AP_Batch_2612-01.xlsx, the batch as entered
> - Invoices_Batch_2612-01.pdf, the full stack, stamped by Rosa and the shop
> - AP_Coding_Guide.docx
> - Vendors_Jobs_Accounts.xlsx
> - Posted_Invoices_Oct-Nov_2026.csv, everything posted since October 1
>
> I'd like to post first thing Monday so the invoices make Wednesday's check run.
>
> Thank you so much. I always sleep better when you've been through a batch.
>
> Doris

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP\_Batch\_2612-01.xlsx](inputs/AP_Batch_2612-01.xlsx) · Excel workbook, 12 KB
- [AP\_Coding\_Guide.docx](inputs/AP_Coding_Guide.docx) · Word document, 38 KB
- [Invoices\_Batch\_2612-01.pdf](inputs/Invoices_Batch_2612-01.pdf) · PDF, 779 KB
- [Posted\_Invoices\_Oct-Nov\_2026.csv](inputs/Posted_Invoices_Oct-Nov_2026.csv) · CSV table, 21 KB
- [Vendors\_Jobs\_Accounts.xlsx](inputs/Vendors_Jobs_Accounts.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AP\_Batch\_2612-01\_corrected.xlsx](output/AP_Batch_2612-01_corrected.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Good morning Doris,
>
> The corrected batch is ready to import: AP_Batch_2612-01_corrected.xlsx. I checked all 47 invoices and made 18 corrections.
>
> | | As entered | Corrected |
> |---|---|---|
> | Entries | 46 | 46 (one out, one added) |
> | Invoice total | 44,912.17 | 44,336.27 |
> | Distribution total | 44,921.17 | 44,336.27 |
>
> **Bobby's tape is right.** It agrees with the printed totals of the whole stack. The header will still show the tape 1,070.00 over the batch, and that is correct:
> - **Bellmore BL-7688 (1,015.00):** this was a duplicate, so I took it out.
> - **Two vendor overcharges (55.00):** these are the two calls below.
>
> **Vendors to call, ideally before Wednesday, since we'll be paying less than they billed:**
> - **Kapner, 10-44926:** they overbilled 45.00 by multiplying the button line wrong. I entered 530.00.
> - **Vandermeer, 5541:** they overbilled 10.00 by adding the subtotal wrong. I entered 520.50.
>
> Bobby keyed both of these just as they were printed. Phone numbers and what to say are at the bottom of the Corrections tab.
>
> **The corrections that mattered most:**
> - **Bellmore BL-7688** was already paid on December 9, check 20948. The copy in the stack was a reprint.
> - **Steinmetz 31802** was keyed to Steinmetz Trimming but belongs to Steinmetz Woolens, so the check would have gone to the wrong company.
> - **Koenig 7719** (700.00) was in the stack but never entered. It is now entry 4233.
> - **Tri-Borough** is due December 15, not December 30, so it needs to be in Wednesday's run.
> - **The new serger** (3,919.50) is now in 1520, and **the 2027 Draftwell subscription** (2,599.94) is in 1310 for you to amortize.
>
> **Early-payment discounts:** by the printed terms, only Orchard S-21022 will still be inside its 10 days on Wednesday. Orchard S-20931 is already past. Orchard S-20978 and Stretchline ST-118834 and ST-119020 run out before Wednesday. That is about \$115 in discounts on those four, if the vendors hold you to the date.
>
> I left the batch status as "Entered - not posted" and Bobby's name as the person who entered it.
>
> Amy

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

- **Nothing**. Every entry now agrees with its invoice and the coding rules. The duplicate is out, the skipped bill is in, both vendor overcharges are caught, and the total ties to Bobby's tape to the penny.
- **Nothing** (counts). Every entry agrees with its invoice and the coding guide. The errors, the duplicate, the skipped invoice and both vendor mistakes were caught, totals tie to the tape, and the import layout is unchanged.
- **Nothing**. The corrected entries match the invoices, coding guide and vendor list. The duplicate bill is out, the skipped one is in, both vendor overcharges are caught, and the total ties exactly to Bobby's tape. It can be imported.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected batch is ready to import: all 18 errors are fixed, nothing else was changed, and the \$44,336.27 total ties back to the tape. The corrections are explained plainly, including which two vendors to call. No mistakes were found.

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
| What it does best | It finds and correctly fixes all 18 errors, including the skipped invoice and the already-paid duplicate, and ties to the tape to the penny. | It catches all 18 errors, including the skipped invoice, the already-paid duplicate and two vendor arithmetic mistakes, and ties to the tape exactly. | It finds and fixes all 18 entry problems, including the duplicate, the skipped invoice and two vendor errors, and ties to the tape exactly. |
| What holds it back | The Corrections tab is wide with small print, and the batch header carries no note explaining the remaining 1,070.00 tape difference. | The header shows 1,070.00 still between tape and batch with no note there pointing to the explanation on the Corrections tab. | The Corrections tab is dense, and key points such as the duplicate and the vendor errors get no extra prominence among routine fixes. |
| Why this grade | Every entry agrees with its invoice and the coding guide, the totals reconcile exactly, and the plain explanations suit both the trainee and the vendor calls. Most clerks would miss an error or two in 47 invoices. | The batch can be imported as it stands. Every planted error was found and fixed by the company's own rules, with plain reasons for Bobby. Most experienced clerks would miss one or two of these. | Every entry I checked against the invoices and coding guide is right, the totals agree to the penny, and reasons are plainly written. Most experienced clerks would miss one or two of the subtler errors. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Entries agree with the invoices, the coding guide and the vendor list. The duplicate, the skipped invoice and both vendor overcharges were caught, the totals tie to the tape, and the import layout is unchanged.
- **Nothing** (counts). The corrected entries match the invoices and the company's coding rules, the totals agree with Bobby's tape, and the column layout is unchanged. Each correction is explained plainly, so Doris can import it Monday.
- **Nothing**. Every entry matches its invoice and the coding rules. The duplicate, the skipped invoice and both vendor overcharges were caught. The totals tie to Bobby's tape, and the import layout is unchanged, so Doris can post it.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected batch is ready to import: all 18 entry errors are found, fixed and plainly explained, and the \$44,336.27 total ties back to the tape to the penny. Checked against all 47 invoices, nothing was found wrong.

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
| What it does best | It finds all 18 errors, including a paid duplicate, a skipped invoice and two vendor overcharges, and ties the batch to the tape exactly. | It finds and correctly fixes all 18 problems, including the paid duplicate, the skipped invoice and both vendor overcharges, and ties everything to the tape. | It finds every keying, coding, duplicate and vendor arithmetic error, and ties the corrected batch to the tape to the penny. |
| What holds it back | Corrected cells in the Batch Detail tab are not marked, and header totals are typed in, so Doris must cross-check by entry number. | The corrected cells in Batch Detail are not marked, so Bobby must match each change by entry number from the Corrections tab. | The Corrections tab prints small, and header totals are typed values rather than formulas; both are minor. |
| Why this grade | I checked the batch against the invoices, coding guide and posted register and found no wrong or missed correction. It can be imported as is, Bobby can learn from it, and it flags vendor calls and expiring discounts. | Every invoice checks out against the corrected batch, totals agree to the penny, and the import layout is intact. Plain explanations, vendor call notes and discount deadlines go beyond what most clerks would hand in. | All 18 corrections hold up against the invoices and coding guide, and the import layout is intact. Explanations are plain enough to teach Bobby. Most experienced clerks would miss something or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 47 invoices, including the 7 scanned pages (Kapner 10-44871 and 10-44926, Atelier 1158, Bellmore BL-7740, Delfino 19356 and 19402, Hudson 26118), and recalculated every extension, subtotal, tax and total: only Kapner 10-44926 (+45.00) and Vandermeer 5541 (+10.00) are wrong, and both were caught.
- Compared Bobby's batch with the corrected one cell by cell: every change is listed in Corrections, and there are no unlisted changes.
- Recalculated all due dates from vendor-list terms: all agree.
- Checked vendor IDs and names against the vendor list, and corrected entries against the posted register: all match and no duplicates remain. BL-7688 was rightly removed (entry 4148, check 20948, 12/09/2026).
- Checked accounts and jobs against the stamps and coding guide, including the thread, muslin, serger, prepaid subscription, deposit, Gilded Hour TOUR and closed job 2614 cases: all correct.
- Recalculated split freight (BL-7740, S-21022) and shared tax (GC-20466): correct to the cent.
- Footed the batch: 46 entries and 78 lines; invoice total and distribution total are both 44,336.27, and each entry's lines equal its invoice total.
- Checked the tie-out: 45,406.27 less 1,015.00, 45.00 and 10.00 is 44,336.27. The original 494.10 and 9.00 differences are also explained correctly.
- Checked the batch header figures, column order, data types and formats against the original: consistent.
- Checked the message's claims: 18 corrections, discount dates against Wednesday 12/16, about \$115 of discounts (114.97), and the vendor phone numbers on the Corrections tab: all correct.
- Looked at page images of the Batch Detail and Corrections tabs: readable, with nothing cut off.

Inspector 2:

- Read all 47 invoice pages (7 are scans without text, read by eye) and re-footed every extension, subtotal, tax and total: only Kapner 10-44926 (45.00 over) and Vandermeer 5541 (10.00 over) are wrong, as reported
- Added the face amounts of the stack: 45,406.27, which agrees with Bobby's tape
- Compared the corrected Batch Detail with the original cell by cell: every change is on the Corrections tab, with no unlisted changes; columns, order and cell types are unchanged
- Checked vendor, invoice number and invoice date for all 46 entries against the invoices: all agree
- Recalculated all due dates from the vendor list terms: all agree, including the credit memo and Tri-Borough at Net 15
- Checked accounts and jobs against the coding guide, stamps and job list (serger 1520, Draftwell 1310, thread 6110/0000, tour job 2642, closed job 2614 removed): all right
- Recalculated the freight splits on BL-7740 and S-21022 and the tax split on GC-20466: right to the cent
- Compared the batch with the posted register: BL-7688 was posted as entry 4148 and paid on check 20948; no other duplicates
- Entry sums: every entry's lines add to its invoice total; 46 entries, 78 lines, invoice and distribution totals both 44,336.27
- Corrections tab formulas and tie-out: -575.90 change, 1,070.00 tape difference and 494.10 original difference all prove
- Message claims: discount dates and the figure of about \$115 (2% of 5,748.05 = 114.96) are right; 18 corrections counted
- Page images: the Corrections and Batch Detail pages viewed are readable with no cut-off text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Corrected batch total is \$44,336.27 across 46 entries and 78 distribution lines. Entries 4187-4232 remain except 4218, and 4233 is added. Distribution equals invoice total.
   - The work **agrees**
2. Tie-out: tape 45,406.27 less duplicate Bellmore BL-7688 1,015.00, less Kapner overcharge 45.00, less Vandermeer overcharge 10.00 = 44,336.27. As keyed, the batch was 44,912.17 (distribution 44,921.17).
   - The work **agrees**
3. Amounts keyed wrong: 4192 Bellmore BL-7740 fabric line 421.50 should be 412.50; 4196 Arabesque 905513 1,368.40 should be 1,386.40; 4199 Steinmetz credit memo CM-1092 should be -130.20; 4206 Orchard S-20978 omitted 36.50 freight, so 1,505.50 with a 5190/2642 line.
   - The work **agrees**
4. Vendor arithmetic errors: 4211 Kapner 10-44926, 18 doz x 23.75 = 427.50 not 472.50, total 530.00 not 575.00; 4223 Vandermeer 5541, lines foot to 498.50 not 508.50, total 520.50 not 530.50.
   - The work **agrees**
5. Duplicate and omission: 4218 Bellmore BL-7688 (1,015.00) was posted 11/20/2026 in batch 2611-03 and paid 12/09/2026, so it is removed. Koenig 7719 (PDF page 34) was never keyed, so add 4233, due 01/03/2027, 5120/2645 675.00 and 5190/2645 25.00, total 700.00.
   - The work **agrees**
6. Wrong accounts: 4191 Atelier Mirova 1158 5020 to 5110; 4200 serger 3,919.50 6130 to 1520; 4203 Draftwell 2027 subscription 2,599.94 6330 to 1310; 4215 thread 330.54 5020/2645 to 6110/0000.
   - The work **agrees**
7. Wrong jobs: 4201 Lauterbach 88297 was keyed to closed job 2614 and should be 2641 (both lines); 4220 Steinmetz T-55861 is stamped Gilded Hour TOUR, so 2642 not 2641.
   - The work **agrees**
8. Wrong vendor, number or dates: 4216 invoice 31802 belongs to STEI02 not STEI01; 4188 Kapner is 10-44871 not 10-44817; 4213 Greenpoint is dated 12/03/2026, due 01/02/2027, not 11/03 and 12/03; 4214 Tri-Borough is Net 15, due 12/15/2026 not 12/30/2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
