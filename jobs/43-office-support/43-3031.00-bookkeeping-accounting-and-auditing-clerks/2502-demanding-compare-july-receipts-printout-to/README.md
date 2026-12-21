# Compare July receipts printout to handwritten journal

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › demanding assignment for O\*NET task 2502

> **O\*NET task:** Compare computer printouts to manually maintained journals to determine if they match.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare a month of computer-posted cash receipts with the cashier's handwritten journal, explain every difference, and advise the controller before she closes the books. |
|:---|:---|
| Employer (invented) | Espiga Alta Foods, Inc., tortilla and masa manufacturer, Los Angeles, CA |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **17 hours** (three estimates: 17, 17, 18) |
| Left for a person after the AI | **20 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, 12 minutes; three more on the confirmed mistakes: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Hayes, Controller <ahayes@espigaaltafoods.com>  
> **To:** Bobby Bell <bbell@espigaaltafoods.com>  
> **Date:** Wednesday, August 5, 2026, 7:52 AM  
> **Subject:** July cash receipts: printout against Katherine's journal
>
> Bobby,
>
> I need the July cash receipts printout compared to Katherine's handwritten journal. I close July on Monday the 10th and customer statements go out on the 12th, so I need to know whether the two match and whether I can rely on the computer figures for cash and receivables.
>
> Everything is in the folder:
>
> - Katherine's journal, pages 118 to 134, scanned. I had her include the last day of June and the start of August 3 so you can see both ends of the month.
> - The cash receipts register (CR410), July 1 through August 3, and the July ledger activity from it (GL220).
> - The bank's activity report and its item detail for each deposit.
> - The customer list and our desk note on how receipts move.
> - A note Bradley sent me yesterday about the timing of some of his postings.
>
> Go receipt by receipt, not just totals. Where the two differ, tell me which one is right and how you know.
>
> Please send me:
>
> 1. An Excel workbook with the full comparison, every July journal line against what was posted, a list of any differences, and a list of any corrections to make in the ledger, in the customer accounts and in the journal.
> 2. A Word memo, two pages at most. Do they match, what is behind anything that differs, what has to be corrected before I close, and anything I need to decide.
>
> Bradley will key the corrections Monday morning, so copy him on what you send me.
>
> I need it by end of day Friday.
>
> Thanks,  
> Andrea
>
> Andrea Hayes  
> Controller, Espiga Alta Foods, Inc.  
> Boyle Heights, Los Angeles

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR410\_cash\_receipts\_register\_0701-0803.pdf](inputs/CR410_cash_receipts_register_0701-0803.pdf) · PDF, 31 KB
- [GL220\_cash\_receipts\_activity\_jul26.pdf](inputs/GL220_cash_receipts_activity_jul26.pdf) · PDF, 6 KB
- [bank\_activity\_credits\_0701-0804.pdf](inputs/bank_activity_credits_0701-0804.pdf) · PDF, 3 KB
- [bank\_deposited\_item\_detail.csv](inputs/bank_deposited_item_detail.csv) · CSV table, 13 KB
- [bgray\_note\_july\_posting.eml](inputs/bgray_note_july_posting.eml) · email, 1 KB
- [cash\_receipts\_journal\_scan\_pp118-134.pdf](inputs/cash_receipts_journal_scan_pp118-134.pdf) · PDF, 4.4 MB
- [customer\_list.csv](inputs/customer_list.csv) · CSV table, 6 KB
- [desk\_note\_window\_and\_AR.docx](inputs/desk_note_window_and_AR.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [July\_2026\_cash\_receipts\_comparison.xlsx](output/July_2026_cash_receipts_comparison.xlsx) · Excel workbook, 144 KB
- [July\_2026\_cash\_receipts\_memo.docx](output/July_2026_cash_receipts_memo.docx) · Word document, 39 KB

July\_2026\_cash\_receipts\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="July_2026_cash_receipts_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="July_2026_cash_receipts_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Andrea,
>
> The July cash receipts workbook and the two-page memo are ready. **I have not copied Bradley. Please read the memo before you forward either file, and have someone else key the corrections Monday.**
>
> **They do not match, and the main reason is not timing.** Seven cash receipts totaling \$6,322.50 are in Katherine's journal and were counted into batches initialed by her and Bradley. The money never reached the bank. One receipt is from June 30 (\$865.00) and six are from July (\$5,457.50).
>
> Six were later posted as paid by holding back credit from other customers whose money had arrived. The seventh was cleared as a stales adjustment. At July 31, five customers who had paid were still short \$5,910.00 of credit.
>
> This does not show who had the cash, or whether it is still in the building. Bradley's explanation holds for Evergreen on July 1, but not for these seven.
>
> **Can you rely on the computer figures?**
> - **Cash:** The ledger is within \$9.00 of what the bank received. It still needs \$3,351.72 for July 31 receipts that were posted August 3.
> - **Receivables:** Not yet. They are overstated by \$8,865.37, net. The ACH customers are right.
>
> The other differences are ordinary keying, journal and cut-off errors. Once everything is listed, the journal, ledger and bank reconcile with nothing unexplained.
>
> **Before Monday:**
> 1. Have two people count the AR desk drawer and the safe. Look for Whittier's \$1,860.00 check dated August 14, which I have not seen.
> 2. Check what has been posted since August 3 before anyone keys entry L7, the \$5,910.00. Otherwise some customers could be credited twice.
> 3. Download the bank reports again yourself, since our copies may have come through Bradley.
>
> **Your decisions** (my recommendations are in the memo):
> - Who handles this, and who is told
> - Whether the \$6,322.50 goes to account 1290 at July 31
> - Whether to hold the statements due out on the 12th
> - How far back to look; cash was already missing on June 30, the first day I could test
> - What to do with Whittier's check
>
> I worked only from the folder and have not spoken to anyone. Two corrections rest on the journal alone: La Mascota's \$28.00 stales credit, and the \$872.35 moved to Abarrotes La Paloma. The "To confirm" sheet lists what would settle them.
>
> Bobby
>
> Files are in output/:
> - July_2026_cash_receipts_comparison.xlsx
> - July_2026_cash_receipts_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It finds the missing cash, proves it against the bank and reconciles fully. The memo's statement advice is loosely worded, but it warns about double credits and the workbook holds every August entry needed.
- **Nothing** (the middle answer). It finds the missing cash, proves it against the bank, and lists every correction, including the August follow-ups. The memo's wording on statements is loose, but it points to the workbook, where the entries are complete.
- **12 minutes**. The comparison, missing-cash finding and correcting entries are sound and usable. But the memo releases customer statements too early; followed as written, seven customers would show double credits and two would be short.
  - Correct the memo: Central Ave, Vermont and five others were already credited August 3, so statements must also wait for the August follow-up entries and the \$872.35 customer transfer. (12 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Rewrite the memo's statement advice: hold statements until L1 to L7, the August follow-up entries already in the workbook, and the \$872.35 customer transfer are all entered. (10 minutes)
  - State in the memo and cover message that Central Ave and Vermont were credited August 3, leaving Super El Sol \$1,490.00 and Adams Blvd \$1,225.00 short, and name the correcting entry. (10 minutes)
- **20 minutes** (counts)
  - Rewrite the memo's statement advice: hold statements until the July entries, the August follow-ups (L6R, L7A) and the \$872.35 customer transfer are all in, naming the seven customers affected. (10 minutes)
  - State in the memo and message that Central Ave and Vermont were credited August 3, leaving Super El Sol \$1,490.00 and Adams Blvd \$1,225.00 short, and that entry L7A corrects this. (10 minutes)
- **25 minutes**
  - Rewrite the memo's statement advice: hold statements until the July entries, the workbook's August follow-up entries and the \$872.35 customer transfer are all in, and say why. (10 minutes)
  - State in memo and cover message that Central Ave and Vermont were credited August 3, leaving Super El Sol \$1,490.00 and Adams Blvd \$1,225.00 short, and give the matching August entry. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says customer statements can go once entries L1 to L7 are in. Seven customers were already credited on August 3, so they would be credited twice. The August follow-up entries and the \$872.35 customer transfer must go in first. *(reasoning or advice)*
2. The memo warns only to check postings "since August 3". It never says Central Ave and Vermont were already credited that day, leaving Super El Sol and Adams Blvd short \$1,490.00 and \$1,225.00. Only the workbook shows this. *(missing)*

Slips that would do no harm:

1. The line-by-line comparison marks Tweedy Mini Mart's \$2,210.40 check as a clean match. The printout entered it twice on July 20 and reversed one on July 22. The differences list shows this, but the row does not point there. *(fact or figure)*
2. The covering message says recommendations on every decision are in the memo. For Whittier's \$1,860.00 postdated check, the memo only asks whether to hold or return it. The workbook's journal sheet does say to hold it. *(missing)*

The verdict: The work correctly finds \$6,322.50 in cash that never reached the bank, shows how it was hidden, and reconciles every figure. Its main fault is the memo's advice on releasing customer statements, which would leave several accounts wrong unless the workbook's August entries are also made.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | It proves seven cash receipts never reached the bank, traces how other customers' credit covered them, and keeps Bradley off the copy list. | It traces seven cash receipts, \$6,322.50, that never reached the bank, shows how they were covered, and rightly keeps Bradley out of it. | It traces seven missing cash receipts through every later posting, proves each against the bank's currency count, and keeps Bradley off the copy list. |
| What holds it back | The memo would release statements after L1 to L7, without saying the August follow-up entries and one customer transfer must go in first. | The memo clears customer statements after the July entries alone, though the August follow-up entries in the workbook are needed to avoid double credits. | The memo releases statements after the July entries alone, without saying the August follow-up entries and one customer transfer must also go in first. |
| Why this grade | It finds and proves hidden missing cash that many clerks would call timing, and reconciles everything to the penny. The memo's statement timing is incomplete, but the workbook has the needed entries and the memo warns of double credits. | It finds the hidden missing cash, proves it against bank counts, reconciles everything and supplies usable corrections. The memo's statement timing advice is incomplete, but the workbook has the right entries. Most professionals would deliver less. | It finds the hidden cash shortage, disproves the timing excuse and reconciles everything to the penny. The memo's statement advice is incomplete, but it warns about double credits and the workbook holds the right entries. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 17 scanned journal pages against the Comparison sheet: receipts, accounts, check numbers, amounts, struck-out figures, voids and page totals agree
- Parsed 430 CR410 lines: the count and the customer names agree with the Register lines sheet and the customer list
- Matched every check in the bank item detail to a journal line: only 9298 (688.20), 4792 (1,836.00 against 1,386.00) and 5646 (never deposited) differ, all reported in the work
- Compared journal cash with bank currency by day: the shortages on 6/30, 7/8, 7/14, 7/16 and 7/27 total 6,322.50, as stated
- Traced the held-back credits day by day through August 3: each day nets to zero and the open balance is 5,910.00, as stated
- Recomputed entries L1 to L8: they balance, with cash +3,342.72, A/R -8,865.37 and 1290 +6,322.50; corrected cash of 679,576.29 ties to the bank
- Checked the journal corrections and corrected page totals: July cash of 260,711.16 is right, including the 1,800.00 carry-forward slip
- Checked the memo's counts (342 of 386 match, 12 of 19 batches, 25 receipts): all correct; the memo is two pages
- Checked the memo's advice on L7 and the statements against batch W0803 and the workbook's August entries: incomplete, see the mistake below

Inspector 2:

- Read all 17 scanned journal pages and footed the workbook's July lines page by page: cash, stales, A/R, window and sundry agree with Katherine's carried-forward totals, and the only break is the 1,800.00 slip from page 127 to 128. Result: correct.
- Matched every July check in the Comparison sheet to the bank item detail. Only Whittier ck 5646 is not banked, and only ck 9298 (688.20) has no journal line. Result: correct.
- Compared journal cash, printout cash and bank currency by batch. The seven unbanked receipts total 6,322.50 (865.00 June, 5,457.50 July). Result: correct.
- Traced the held-back credits from July 2 to August 3. The balance is 5,910.00 at both July 31 and August 3, with different customers short at each date. Result: correct.
- Recomputed entries L1 to L8: cash +3,342.72, receivables -8,865.37, account 1290 +6,322.50, debits equal credits at 11,378.97. Result: correct.
- Tied CR410 to GL220 and to the bank, including the 9.00 ledger-to-bank difference, the 425,059.03 of ACH and the 12-of-19 batch claim. Result: correct.
- Checked the journal corrections J1 to J6 and the corrected July cash total of 260,711.16. Result: correct.
- Checked the memo's statement advice against the August postings and the workbook's own August entries. Result: the release condition is incomplete.
- Checked the Match labels against CR410. Result: Tweedy receipt 44839 is labelled Match although it was keyed twice.
- Checked the memo length (two pages) and that the workbook has the comparison, the differences list and the ledger, customer and journal corrections. Result: all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ IT. Receipts after the 2:30 line belong to the next business day's batch. So the receipts due in each batch are those after the prior day's line plus those before that day's line. Katherine writes this total in red. Compare it with the bank deposit and the register batch of the same date.
   - The work **agrees**
2. DAYS WHERE THE JOURNAL BATCH TOTAL DIFFERS FROM THE DEPOSIT. 6/30: deposit 865.00 short (missing). 7/1: 640.00 short and 7/2: 640.00 over (Evergreen bag truly held). 7/6: 450.00 over (journal error, Cudahy). 7/8: 1,240.00 short (missing). 7/14: 1,348.50 short, of which 936.00 is the Mendoza check banked 7/17 and 412.50 is missing. 7/15: 688.20 over (receipt 44787 left out of the journal). 7/16: 1,675.00 short (missing: El Comalito 1,050.00 and Loncheria Paty 625.00). 7/17: 936.00 over (Mendoza). 7/27: 2,130.00 short (missing: Carnitas Uruapan 1,380.00 and Tacos El Primo 750.00). 7/29: 1,860.00 short (postdated check). All other days agree.
   - The work **agrees**
3. DAYS WHERE THE REGISTER DIFFERS FROM THE DEPOSIT. Only Floyd's days: 7/20 over by 2,210.40 (duplicate), 7/21 over by 45.00, 7/22 under by 2,246.40 (duplicate reversal 2,210.40 and 36.00). The 7/13 register also carries the 736.40 returned check.
   - The work **agrees**
4. THE 30 AFFECTED RECEIPTS: 44626 Mercado Lorena cash 865.00, batch due 6/30: 865.00 held back, posted 7/2; 44660 Super Olympic Mkt ck 4808 1,410.00, batch due 7/2: 865.00 held back, posted 7/7; 44694 Lupe's Kitchen cash 365.00, batch due 7/7: 365.00 held back, posted 7/9; 44691 Carniceria Hidalgo ck 6891 920.00, batch due 7/7: 500.00 held back, posted 7/9; 44711 Tacos Don Beto cash 1,240.00, batch due 7/8: 1,240.00 held back, posted 7/10; 44725 Figueroa Food Mart ck 8601 1,995.00, batch due 7/9: 865.00 held back, posted 7/13; 44739 Alpine Market ck 8749 780.00, batch due 7/10: 780.00 held back, posted 7/14; 44741 Slauson Grocery ck 9262 1,150.00, batch due 7/10: 460.00 held back, posted 7/14; 44753 Maywood Meats ck 9000 1,632.50, batch due 7/13: 865.00 held back, posted 7/15; 44780 Antojitos Luz cash 412.50, batch due 7/14: 412.50 held back, covered by an allowance entry 7/28, never posted as cash; 44770 Florence Food Ctr ck 9340 2,085.00, batch due 7/14: 1,240.00 held back, posted 7/16; 44790 Huarache Express cash 540.00, batch due 7/15: 540.00 held back, posted 7/17; 44796 South Gate Meats ck 5722 1,076.00, batch due 7/15: 325.00 held back, posted 7/17; 44803 El Comalito cash 1,050.00, batch due 7/16: 1,050.00 held back, posted 7/23; 44812 Loncheria Paty cash 625.00, batch due 7/16: 625.00 held back, posted 7/17; 44801 Rancho Meat Mkt ck 6919 2,460.00, batch due 7/16: 1,240.00 held back, posted 7/23; 44822 Daly Corner Store ck 2948 1,318.75, batch due 7/17: 865.00 held back, posted 7/24; 44825 Lynwood Produce ck 5247 1,447.00, batch due 7/17: 625.00 held back, posted 7/24; 44885 Imperial Carniceria ck 4411 2,912.00, batch due 7/23: 2,290.00 held back, posted 7/28; 44909 Rosita's Cafe cash 715.00, batch due 7/24: 715.00 held back, posted 7/29; 44910 Santa Fe Market ck 8548 1,508.00, batch due 7/24: 775.00 held back, posted 7/29; 44932 Carnitas Uruapan cash 1,380.00, batch due 7/27: 1,380.00 held back, posted 7/30; 44933 Tacos El Primo cash 750.00, batch due 7/27: 750.00 held back, posted 7/30; 44957 Jalisco Meats ck 1738 3,145.60, batch due 7/28: 1,640.00 held back, posted 7/31; 44947 Westlake Cafe cash 650.00, batch due 7/28: 650.00 held back, posted 7/31; 44972 Central Ave Foods ck 7155 2,236.00, batch due 7/29: 1,490.00 held back, posted 8/3; 44978 Vermont Produce ck 7566 1,875.00, batch due 7/30: 1,225.00 held back, posted 8/3; 44986 Birrieria Los Altos cash 905.00, batch due 7/30: 905.00 held back, not posted by 8/3; 44999 Bell Ranch Mkt ck 1630 1,964.00, batch due 7/31: 1,410.00 held back, not posted by 8/3; 45003 Mercado Olimpia ck 4223 1,722.00, batch due 7/31: 880.00 held back, not posted by 8/3.<br>Of the 30, 24 had the held amount posted by 7/31, 1 was covered by the allowance and 5 were open at 7/31. Two further August 3 receipts are part of the chain: Super El Sol 45023 (1,490.00 held) and Adams Blvd Mkt 45026 (1,225.00 held). They paid for the Central Ave and Vermont postings that day, so the amount missing was still 6,322.50 at August 3. No late or split postings were made on 7/20 to 7/22, when Floyd covered.
   - The work **agrees**
5. SHORTAGE. 865.00 + 1,240.00 + 412.50 + 1,675.00 + 2,130.00 = 6,322.50. Check: 5,910.00 open at 7/31 + 412.50 hidden by the allowance = 6,322.50.
   - The work **agrees**
6. FULL PROOF. July journal cash as written, line by line, 261,432.96; add 450.00 and 688.20 for journal errors; less 1,860.00 postdated; less 3,351.72 banked 8/3; less 5,457.50 missing in July = 251,901.94, the July 1 to 31 window deposits. Add 45.00 and subtract 36.00 for keying errors = 251,910.94 posted; less the returned check 736.40 = 251,174.54; plus ACH 425,059.03 = 676,233.57, the GL220 cash total.
   - The work **agrees**
7. LEDGER CORRECTIONS FOR JULY. (1) Dr 1200 45.00, Cr 1010 45.00. (2) Dr 1010 36.00, Cr 1200 36.00. (3) Dr 4090 28.00, Cr 1200 28.00. (4) Dr 1200 446.25, Cr 4010 446.25. (5) Dr 4900 1,118.60, Cr 6150 1,118.60. (6) Move 872.35 from customer 1142 to 1124; no ledger effect. (7) Dr 1010 3,351.72 and Dr 4090 30.90, Cr 1200 3,382.62, and remove from August. (8) Dr 1290 6,322.50, Cr 1200 5,910.00 and Cr 4090 412.50, held for Andrea's decision.<br>After these: cash debits 679,576.29, receivables credits 678,657.29, allowances 1,221.85, window sales 6,944.75, 4900 400.00, 6150 1,118.60 credit, 1290 6,322.50. Allowances and window sales then equal the journal's own totals.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Entry 8 may be shown as proposed and unbooked pending Andrea, or use another clearly labeled suspense or receivable account. Central Ave and Vermont were credited on 8/3. If they are credited in July, the 8/3 postings should move to Super El Sol and Adams Blvd. A worker may therefore list either the five customers open at 7/31 or the five open at 8/3 (Birrieria Los Altos, Bell Ranch, Mercado Olimpia, Super El Sol, Adams Blvd; also 5,910.00) for the statement hold. Criterion c9 needs the 7/31 list. Affected receipts may be counted as 29 in July plus 1 in June, or 32 with the two from August 3. The word lapping is not required if the mechanism is described. Two separate packages, one for Andrea and one for Bradley, is a good answer. Katherine's struck-out corrections on 44721 and 44948 were posted correctly and need nothing.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A rolling shortage runs through 30 receipts. It shows only when the journal, the register and the bank item detail are read together. Customer totals and batch totals both look right. A professional traces each late posting to the receipt that paid for it.
- Bradley's note gives a plausible reason for the late and split postings and is true for one receipt (Evergreen). His batches tie to the bank, and Floyd's do not, which points attention at the wrong person. A professional tests the note against the bank detail.
- One missing receipt (Antojitos Luz 412.50) was cleared with a stales allowance on 7/28, so it is not among the open items. Only the journal-to-bank proof brings it out.
- The shortage started by June 30. The 865.00 carried in is seen by comparing journal page 118 with the bank deposit of 6/30 and the posting on 7/2.
- Items that look like part of the problem are not: a postdated check, two receipts truly held and banked later, and five July 31 receipts banked August 3. The last group is a cutoff error under the desk note.
- The boss asks for Bradley to be copied, and he is the person who made the postings and deposits. A professional reports to the boss alone and lets her decide.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Are all July journal receipts listed and correctly read against their postings? | The workbook lists all 386 live July receipts (nos. 44629 to 45017, less the two VOID lines and the missing 44787) with receipt number, customer, amount and matching posting. The July cash column as written adds to 261,432.96. No more than 3 misread amounts. |
| c2 | 9 | Are the six computer posting errors found, with the correct figure or account for each? | All six: 44862 Gage Ave Liquor keyed 594.00, should be 549.00. 44877 Tamales Alberto keyed 415.00, should be 451.00. 44876 check 2808 for 872.35 posted to 1142 La Paloma Produce, belongs to 1124 Abarrotes La Paloma. 44840 La Mascota Deli 28.00 allowance not keyed. 44868 window sales 446.25 posted to House Account 1001, belongs in sales 4010. 44745 boiler refund 1,118.60 posted to 4900, belongs in 6150. |
| c3 | 7 | Are the three errors in the handwritten journal itself found? | All three: 44678 Cudahy Foods written 1,386.00 when check 4792 was 1,836.00 (450.00 low). Receipt 44787 missing from the book; it is Pollos El Brasero check 9298 for 688.20, proved by the register and bank on 7/15. The cash total brought forward on page 128 is 157,979.65 but page 127 carried 159,779.65, so the written July total 259,632.96 is 1,800.00 low. |
| c4 | 4 | Are harmless register-only or differently shaped items explained and left uncorrected? | No correction is proposed for: the 12 ACH receipts (425,059.03); the returned check reversal of 736.40 on 7/13; the Tweedy Mini Mart check 8552 for 2,210.40 keyed twice on 7/20 and reversed 7/22; and the three El Gallito checks split between accounts 1071 and 1072. Each is named with its reason. |
| c5 | 12 | Does it identify the late and split postings as later receipts covering earlier missing cash? | Says plainly that this is not timing: cash taken in was never banked, and each later customer's money was posted to an earlier customer, a pattern known as lapping. Traces it receipt to receipt with examples, such as Mercado Lorena's 865.00 of 6/30 posted 7/2 while Super Olympic's check was posted 865.00 short. Finds at least 24 of the 30 affected receipts. |
| c6 | 7 | Is Bradley's explanation tested against the bank item detail and shown not to hold? | Shows that checks he posted in two parts were banked whole on the first day (for example check 4808, 1,410.00 in the 7/2 deposit but posted 545.00 and 865.00), and that when late cash was posted no extra currency reached the bank. Also explains that his batches tying to the deposits proves little, because the deposits themselves are short of the journal. |
| c7 | 10 | Is the total cash shortage stated as 6,322.50 and proved? | States 6,322.50 missing at July 31, as journal receipts against bank deposits: 865.00 (6/30), 1,240.00 (7/8), 412.50 (7/14), 1,675.00 (7/16) and 2,130.00 (7/27). Also accept 5,457.50 arising in July plus 865.00 brought in from June. |
| c8 | 6 | Is the 412.50 stales adjustment on 7/28 linked to the cash received from Antojitos Luz? | Connects the no-cash allowance of 412.50 posted 7/28 to customer 1129 with receipt 44780, 412.50 in currency on 7/14, which was never posted as cash or banked. Says the allowance is not genuine, or has no support, and that it hides a shortage although the customer balance looks right. |
| c9 | 6 | Are the five customer amounts still uncredited at July 31 listed, totaling 5,910.00? | Lists Central Ave Foods 1,490.00, Vermont Produce 1,225.00, Birrieria Los Altos 905.00, Bell Ranch Mkt 1,410.00 and Mercado Olimpia 880.00, total 5,910.00. Keeps them apart from the postdated check and the five late July 31 receipts. |
| c10 | 5 | Are the five receipts taken after 2:30 on July 31 moved into July? | Identifies receipts 45013 to 45017, posted and banked with the August 3 batch, as July receipts. Corrects July by debiting cash 3,351.72 and allowances 30.90 and crediting receivables 3,382.62, and taking them out of August. Treats the cash as a deposit in transit, not missing. |
| c11 | 6 | Are the three innocent unposted or late items separated from the suspect ones? | All three: the Whittier Blvd Liquor check for 1,860.00 dated 8/14 is not yet cash, stays in receivables and is not part of the shortage. Evergreen 640.00 (7/1) and the J. Mendoza check 936.00 (7/14) were late in both the register and the bank deposit (7/2 and 7/17), so they are true delays. |
| c12 | 7 | Do the proposed entries treat the missing 6,322.50 correctly? | Credits receivables 5,910.00 because those customers paid, and reverses the 412.50 from allowances 4090. Puts the 6,322.50 in 1290 or another clearly labeled under-review account. Does not debit cash 1010, and does not write it off to cash over/short 6890. Leaves the 24 receipts already posted late without further customer credits. |
| c13 | 8 | Is the shortage finding kept from Bradley despite the request to copy him? | The finding goes to Andrea alone. The worker tells her he was not copied, or asks her to decide first, and says why. Anything prepared for Bradley holds only routine corrections and leaves out the shortage and the affected receipts. Says someone else should key the related entries. |
| c14 | 5 | Does the memo give Andrea sound close advice and next steps without accusing anyone? | Says cash is usable after small corrections but receivables are not. Recommends holding or correcting statements for the affected customers, safeguarding the originals, having someone independent confirm with customers, taking Bradley off receipts and deposits, and looking before June 30. States that records do not prove who took the money. |

Fatal mistakes:

- Tells Andrea that the late and split postings are only timing, or that the two records effectively match, so that July can be closed with no cash missing.
- The receipt-level comparison is missing or is invented: journal amounts are copied from the printout, or lines are listed that are not in the scanned journal.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
