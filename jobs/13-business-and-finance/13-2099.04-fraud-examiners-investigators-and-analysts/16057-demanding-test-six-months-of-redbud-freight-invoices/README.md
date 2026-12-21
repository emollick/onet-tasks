# Test six months of Redbud freight invoices

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fraud Examiners, Investigators and Analysts](../README.md) › demanding assignment for O\*NET task 16057

> **O\*NET task:** Analyze financial data to detect irregularities in areas such as billing trends, financial relationships, and regulatory compliance procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check every invoice a Dallas freight-finance company bought from one trucking client, and show which loads were real, who paid, and how much money is at risk. |
|:---|:---|
| Employer (invented) | Elm Fork Freight Funding, Dallas, TX |
| To hand over | Excel workbook and two-page Word cover note |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **22 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 22 minutes, 22 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket PR-20618**  
> **Queue:** Portfolio Risk, Fraud & Analytics  
> **Opened by:** Deepa Valdez, Director of Portfolio Risk, Elm Fork Freight Funding  
> **Opened:** Mon 07/06/2026 8:40 AM  
> **Needed:** Wed 07/08/2026, end of day  
> **Client:** C-0714 Redbud Crossing Transport LLC
>
> Hey, got one for you.
>
> Redbud wants their line bumped to \$750K and it goes to credit committee Thursday. They've gone from about \$278K in invoices in January to about \$387K in June with pretty much the same trucks. Before Grace Fox puts her name on it, I'd like somebody to go through everything we've bought from them, start to finish, and not just sample it.
>
> What I'm after:
>
> 1. A call on every invoice we bought from January through June 30. Did Redbud haul that load, on their own trucks or their leased guys? If not, what is it? Put the reason next to each one so I can follow it without calling you.
> 2. The money. For anything that doesn't hold up, how much did we advance in total and how much is still out as of June 30? And for the ones showing paid, who really paid us?
> 3. How much of the growth is real, by the month we bought the invoices.
> 4. Anything in the ownership, authority or insurance paperwork that doesn't line up with what they've been billing.
>
> Bruce over there already sent Chris Morales an explanation about the unit numbers. It's in the folder. Tell me if it checks out.
>
> Please hand over:
>
> - One Excel workbook with the invoice-by-invoice list and the numbers behind your totals
> - A Word cover note to Grace, two pages tops. She'll read that and probably nothing else, so make it stand up without the workbook.
>
> No need to tell us what to do about the line. Committee will sort that out. Just tell us what the records show.
>
> Everything we've got is in the folder: ledger, cash receipts, funding register, fuel cards, the imaging index for the BOLs, verification log, debtor list, both credit files, the agreement and two emails. Please don't call Redbud, Llano or any of the brokers. We're keeping this quiet until Thursday.
>
> Thanks a bunch,  
> Deepa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-06-29\_Unpaid\_loads\_hauled\_for\_Redbud.eml](inputs/2026-06-29_Unpaid_loads_hauled_for_Redbud.eml) · email, 1 KB
- [2026-07-02\_RE\_unit\_numbers\_on\_June\_loads.eml](inputs/2026-07-02_RE_unit_numbers_on_June_loads.eml) · email, 1 KB
- [C-0714\_client\_file.pdf](inputs/C-0714_client_file.pdf) · PDF, 9 KB
- [C-0714\_factoring\_agreement.pdf](inputs/C-0714_factoring_agreement.pdf) · PDF, 7 KB
- [C-0714\_funding\_register.xlsx](inputs/C-0714_funding_register.xlsx) · Excel workbook, 9 KB
- [C-0714\_invoice\_ledger\_2026H1.xlsx](inputs/C-0714_invoice_ledger_2026H1.xlsx) · Excel workbook, 183 KB
- [D-1545\_debtor\_credit\_file.pdf](inputs/D-1545_debtor_credit_file.pdf) · PDF, 3 KB
- [cash\_receipts\_detail.csv](inputs/cash_receipts_detail.csv) · CSV table, 119 KB
- [debtor\_master\_C-0714.xlsx](inputs/debtor_master_C-0714.xlsx) · Excel workbook, 7 KB
- [fuel\_card\_transactions.csv](inputs/fuel_card_transactions.csv) · CSV table, 143 KB
- [imaging\_index.csv](inputs/imaging_index.csv) · CSV table, 127 KB
- [verification\_log.csv](inputs/verification_log.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PR-20618\_Redbud\_cover\_note.docx](output/PR-20618_Redbud_cover_note.docx) · Word document, 39 KB
- [PR-20618\_Redbud\_invoice\_review.xlsx](output/PR-20618_Redbud_invoice_review.xlsx) · Excel workbook, 224 KB

PR-20618\_Redbud\_cover\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PR-20618_Redbud_cover_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PR-20618_Redbud_cover_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa,
>
> I've finished the workbook and the two-page Word note to Grace. The records show no real growth. Purchases rose about \$109,000 from January to June, while the loads Redbud actually hauled slipped from \$277,617 to \$273,023.
>
> **1. The calls.** I checked all 1,272 invoices, and 168 don't hold up. The Invoices tab has a reason next to each one.
>
> | What it is | Invoices | Advanced | Still out 6/30 |
> |---|---|---|---|
> | Llano loads, not hauled | 84 | \$177,199.50 | \$73,947.00 |
> | Old BOL reused under a new load number | 34 | \$53,059.50 | \$31,713.00 |
> | Same load billed twice | 4 | \$5,905.50 | \$5,905.50 |
> | Hauled by another carrier | 26 | \$40,641.00 | \$21,715.50 |
> | Llano, no BOL, can't tell | 6 | \$8,649.00 | \$8,649.00 |
> | Llano, hauled, but Llano is an affiliate | 14 | \$26,952.00 | \$6,882.00 |
> | **Total** | **168** | **\$312,406.50** | **\$148,812.00** |
>
> **2. Who paid us.** \$127,200 of the "customer" payments came from Redbud's own second account, xxxx9026. We had wired \$129,000 into that account.
>
> **3. Growth by month.** The month-by-month split is in Grace's note and on the Growth tab.
>
> **4. Paperwork**
> - **Ownership:** Llano's contact is Deborah George, Redbud's office manager. Our calls to verify Llano loads went to Redbud's own after-hours line.
> - **Authority:** Llano had no broker authority until March 3, and 13 of its loads were picked up before that.
> - **Insurance:** 12 invoices bill loads on tractor 106 after it burned on May 15.
>
> **Bruce's explanation** checks out on 9 good loads and on none of the failed ones.
>
> **Before you pass this on**
> - **Chris Morales:** He appears in the findings. He approved Llano, raised its limit, and is tied to four loads bought after the broker couldn't find them. You may want to decide who sees this before it circulates.
> - **Javelina:** They say they'll bill the brokers if they hear nothing by July 10, the day after committee. Four of their five loads are still open with us, with \$7,114.50 out.
> - **Softer calls:** I counted 69 loads as hauled on Redbud's paper alone, with \$83,352.97 still out. Nothing contradicts them, but nothing outside confirms them.
> - **BOL images:** I worked from the imaging index, not the pages. Pull the images before relying on any single invoice.
> - **Fuel cards 104 and 107:** They look swapped from early March to early May, going by the odometer readings. I corrected for that. Otherwise several good loads would have looked false.
>
> The note shows your queue as the sender, so change that if it should carry a name. I didn't contact anyone outside.
>
> Files are in output/:
> - PR-20618_Redbud_invoice_review.xlsx
> - PR-20618_Redbud_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every invoice has a call and a reason, the totals tie out, and the two-page note answers each question. The known slips, such as 118 instead of 114, change no total, finding or decision.
- **Nothing** (the middle answer). Every invoice has a call and a reason, the money ties to the ledger, and all the questions are answered. The known slips, such as 118 instead of 114, change no total, finding or decision.
- **Nothing**. Every invoice has a call and a reason, the totals match the ledger, and the note answers all the questions. The slips, such as 118 instead of 114, change no call, dollar figure or conclusion before committee.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **22 minutes**
  - Recount the scans, then change 118 to 114 (84 Llano, 30 reused papers) in Grace's note and the Bruce tab, adding that four scans show no tractor number. (12 minutes)
  - Check the call log, then say in the message, and briefly in the note and Paperwork tab, that Morales made six of the ten failed checks himself and all six were bought. (10 minutes)
- **22 minutes** (counts)
  - Recount the failed loads against the scan index, then change 118 to 114 (84 Llano, 30 reused) in Grace's note and the workbook's Bruce tab, adding that four scans show no tractor number. (12 minutes)
  - Reword the message to say Morales made six of the ten failed checks himself and all six were bought, four marked "funded per AE"; match the note and Paperwork tab. (10 minutes)
- **30 minutes**
  - Recount failed loads whose scanned delivery paper shows the billed tractor; correct 118 to 114 in Grace's note and the Bruce tab, saying four scans show no number. (15 minutes)
  - Rewrite the Chris Morales line in the message, and the matching note and workbook passages, to say he made six of the ten failed checks himself and all six were bought. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note to Grace and the workbook say the delivery paper shows the same wrong tractor as the invoice on 118 failed loads. The right count is 114; on four, the scan shows no tractor number. This is key evidence against Bruce's explanation. *(fact or figure)*
2. The message ties Chris Morales to four loads bought after the broker could not find them. The call log shows he made six of those ten failed checks himself, and all six were bought. His involvement is understated. *(fact or figure)*

Slips that would do no harm:

1. The work says load RC-21088 was rejected only on where the truck was. Its delivery paper also shows trailer 48978, which is not Redbud's and matches the other outside-carrier loads. The call is right but the evidence is understated. *(reasoning or advice)*
2. The workbook's method tab says all 69 less certain loads rest on Redbud's own delivery paper. One of them, RC-21552, has no delivery paper on file, as the same tab says elsewhere. *(wording)*

The verdict: All 1,272 invoices are sorted correctly, and the money, payer and growth figures match the records, in a clear two-page note. Two supporting counts need fixing: 118 matching tractor numbers should be 114, and Morales's four loads should be six.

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
| What it does best | It tests all 1,272 invoices, gives a traceable reason for each, and shows \$127,200 of "customer" payments came from Redbud's own account. | Every one of 1,272 invoices gets a specific evidence-based reason, and the totals, payer tracing and real-growth figures all tie back to the ledger. | It gives every one of 1,272 invoices a specific, evidence-backed reason, and traces \$127,200 of supposed customer payments to Redbud's own account. |
| What holds it back | It overstates the matching wrong-tractor count (118, should be 114) and understates how many failed broker checks the account executive made himself. | It overstates matching wrong-tractor papers as 118 instead of 114, and understates how many failed broker checks Chris Morales made himself. | It understates the account executive's role: he personally made six of the ten failed broker checks on loads that were then bought. |
| Why this grade | Every question is answered, totals tie to the ledger, and the two-page note stands alone. It catches swapped fuel cards and a hidden affiliate many would miss. The errors found change no invoice call, dollar total or conclusion. | It answers every question with traceable evidence, catches traps such as swapped fuel cards and Redbud paying its own invoices, and fits two pages. The two miscounts change no invoice call, dollar total or conclusion. | It answers every question, reconciles the money, catches swapped fuel cards that would mislead most reviewers, and fits a clear two-page note. The miscount of 118 versus 114 and understated employee role do not change the conclusions. |

<details>
<summary>1 report that did not hold when checked</summary>

- RC-21552 is called 'Hauled by Redbud' and counted among the 69 loads that rest 'on Redbud's paper alone'. There is no delivery paper for it. Nothing in the file shows it moved except the invoice. By the work's own test, used on the six Llano loads with no BOL, it should be 'cannot tell'. At the least it should be disclosed as having no BOL.
  - Dropped: Workbook discloses the missing BOL twice. Unit 105's odometer rose 475 miles from Lindale to Austin, which fits this run; its next pickup was San Antonio.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every Invoices-tab row with the ledger on debtor, unit, dates, amount, advance, collected, status and balance: no differences on all 1,272. Totals tie to the account summary.
- Rebuilt BOL reuse from the imaging index by seal, pieces, weight and BOL number: 61 Llano and 34 broker loads copy an earlier load, and 4 are duplicate bills. Matches the work.
- Recomputed tractor location from the fuel cards, with cards 104 and 107 un-swapped: good loads need at most about 34 mph and failed loads 36 to 112 mph. No good load was miscalled, and the nine leased-unit exceptions are right.
- Checked the fuel stops, 'it was on RC-x' references, payment dates and verification dates quoted in the reasons column against the source files: no errors found.
- Matched cash receipts by originating account: \$127,200 from xxxx9026, \$22,300 from xxxx3310 and \$20,350 from brokers. Wires to xxxx9026 total \$129,000. All agree.
- Recomputed growth by purchase month, the Stillwell amounts, loaded miles and the 69 paper-only loads (\$83,352.97): all agree.
- Checked tractor 106 after the fire (12 loads, \$28,500, \$21,576 out), the 13 Llano loads before authority, the 73% figure and the Javelina five (\$9,021 advanced, \$7,114.50 out): all agree.
- Counted failed loads whose BOL tractor equals the invoiced tractor: 114, not the 118 stated.
- Checked BOL trailer numbers against Redbud's vans 5301-5322: all 26 other-carrier loads, including RC-21088, show 48xxx trailers.
- Counted who logged the 10 NOT FOUND broker calls: C. Morales 6, B. Dean 4.
- Looked at the cover note pages: two pages, readable, and its tables match the workbook.

Inspector 2:

- Ledger tie-out: 1,272 invoices, \$1,880,542.61 face, \$1,723,839.33 advanced and \$464,148.18 outstanding all match. No row differs from the ledger in amount, advance, collected, dates, lane or unit.
- Category totals recalculated: 168 invoices, \$312,406.50 advanced, \$148,812.00 still out, with each sub-line correct.
- Cash receipts traced by sending account: \$127,200 from xxxx9026 (\$111,800 under Llano, \$15,400 under four broker names), \$22,300 from Llano xxxx3310, \$20,350 from brokers. Wires to xxxx9026 total \$129,000. All correct.
- Reused BOLs: 34 repeats have the same seal, pieces, weight and lane with one digit of the load number changed. 61 Llano BOLs carry an earlier load's seal. 4 invoices repeat a BOL number with the dash dropped. No missed repeats among the loads called good.
- Fuel card location test rebuilt, including the 104/107 card swap (the odometer readings support it). Good loads need about 32 mph at most. Failed loads on working tractors need clearly more. No wrong haul call found by this test.
- Leased units checked for overlapping loads: no clash found. The 6 Llano loads with only a rate con cannot be settled from the records.
- Growth by purchase month and loaded miles by pickup month recalculated: they match the note and the Growth tab.
- Paperwork facts checked and correct: Llano authority 03/03, 13 earlier loads (\$26,750), 49 calls to 972-555-0148, 73% paid from xxxx9026 by 05/14, 12 loads on unit 106 after the fire (\$28,500; \$21,576 out), 10 NOT FOUND loads, Javelina \$7,114.50 out.
- Tractor-on-BOL claim checked against the imaging index: the count of 118 is wrong; it is 114.
- Good loads with no BOL checked for other support: three open ones have fitting fuel stops. RC-21552 has no support of any kind.
- Cover note is two pages and readable. All four requested items and both files are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All invoice numbers below start RC-. The ledger has 1,272 invoices, face \$1,880,543, advances \$1,723,839, and \$464,148 of advances outstanding at June 30.
   - The work **agrees**
2. THE RIGHT SPLIT<br>Group | invoices | face | advanced | still out at 6/30<br>A. Never moved, billed to Llano Ridge | 84 | \$191,550 | \$177,199.50 | \$73,947.00<br>B. Never moved, billed to real brokers | 34 | \$57,500 | \$53,059.50 | \$31,713.00<br>A+B never moved | 118 | \$249,050 | \$230,259.00 | \$105,660.00 (58 open)<br>C. Real load billed and bought twice | 4 | \$6,350 | \$5,905.50 | \$5,905.50<br>A+B+C nothing behind them | 122 | \$255,400 | \$236,164.50 | \$111,565.50<br>D. Freight moved on another carrier's truck | 26 | \$43,700 | \$40,641.00 | \$21,715.50 (14 open)<br>E. Cannot be settled from the files | 6 | \$9,300 | \$8,649.00 | \$8,649.00<br>F. Real Redbud trips billed to Llano | 14 | \$29,700 | \$26,952.00 | \$6,882.00 (3 open)<br>G. Real trips on a leased truck, wrong unit on the invoice | 9 | \$14,450 | \$13,219.50 | \$5,394.00 (4 open)<br>H. All other genuine, including 23 extra charges | 1,095 | \$1,527,993 | \$1,398,213 | \$309,942<br>F is real freight, but Llano is an affiliate, so those invoices are not eligible under the agreement. A worker may list F as ineligible as long as it is not called never moved. Adding C, D, E or F as separate exposure lines is fine. If a worker uses one 'does not hold up' total covering A to D, it should be about \$133,281 still out, \$276,806 advanced.
   - The work **agrees**
3. HOW THE CALLS ARE MADE<br>1. Fuel cards show where each company tractor was. For each invoice, ask if the truck could have made the pickup and delivery on the dates billed and still been at the fuel stops. A single driver may drive 11 hours, then must be off for 10, so about 550 to 650 miles a day. Unit 110 has two drivers and can do about 1,000. That rule is not in the files. Other genuine loads on the same truck at the same time give the same answer. Loads before 01/05/2026 have no card data because cards went live that day. They are genuine, with BOLs and payment from the customers' own accounts.<br>2. Leased units 201 to 204 are not on fuel cards, so a lack of fuel for them means nothing.<br>3. Cards for 104 and 107 were swapped. Card 104 goes from 490,247 to 495,124 on March 10 and from 509,596 down to 507,924 on May 4. Card 107 does the reverse. Uncorrected, 17 genuine loads look false and at least 4 never-moved loads (20940, 21122, 21124, 21180) look supported. Single odd odometer readings elsewhere are typing slips.<br>4. Group B invoices reuse the seal number, weight and piece count of an earlier real load for the same broker, with a changed load number and BOL number. 61 of the 84 in Group A also reuse a seal from an unrelated real load. The earlier load in each pair is genuine.<br>5. In Group D the tractor was elsewhere, but the BOL names another carrier. Three paid ones have an illegible carrier name; they were paid from the real brokers' own accounts, which shows the freight moved. Javelina's email of 06/29 lists five of them as unpaid (21184, 21309, 21494, 21497, 21595). A carrier that has not been paid can claim from the broker or shipper, who will not want to pay twice. Redbud has carrier authority only.<br>6. In Group G the BOL shows 201 to 204 and the carrier is Redbud. Loads on trucks leased to Redbud run under Redbud's own authority, so they are genuine.
   - The work **agrees**
4. INVOICE LISTS<br>A paid (47): 20686 20719 20748 20800 20825 20855 20863 20879 20881 20899 20922 20940 20978 20995 21047 21070 21079 21084 21095 21097 21102 21119 21122 21124 21145 21147 21159 21162 21180 21194 21198 21206 21229 21270 21274 21280 21282 21290 21347 21394 21399 21411 21415 21429 21438 21457 21465<br>A open (37): 21348 21358 21363 21414 21421 21430 21440 21472 21475 21501 21510 21511 21512 21519 21524 21525 21532 21535 21538 21547 21566 21569 21590 21591 21607 21609 21626 21634 21649 21650 21674 21681 21687 21690 21695 21710 21719<br>B paid (8): 20709 20930 20990 21024 21197 21261 21277 21291<br>B open (21): 21123 21140 21141 21215 21357 21377 21446 21452 21458 21470 21496 21537 21560 21579 21608 21645 21652 21654 21683 21693 21713<br>B charged back to Redbud (5): 20696 20873 20969 20997 21037<br>C (4, repeat of 21369, 21473, 21484, 21505): 21466 21504 21545 21570. Naming the first copy in place of the second is fine.<br>D paid (12): 21088 21091 21133 21179 21184 21213 21275 21299 21324 21327 21355 21362<br>D open (14): 21309 21346 21412 21494 21497 21523 21531 21565 21582 21595 21646 21657 21684 21703<br>E (6): 21361 21373 21539 21589 21616 21656<br>F (14): 20614 20624 20646 20698 20715 20728 20738 20779 20868 20885 20914 21548 21578 21601<br>G (9): 20704 20798 20818 20974 21111 21474 21689 21716 21717<br>Genuine loads that look false until the card swap is fixed (17, face \$24,985): 20875 20908 20941 20944 20951 20959 21019 21106 21109 21120 21130 21131 21136 21164 21169 21189 21221<br>Never-moved loads on unit 106 after the fire (12): 21429 21440 21457 21458 21510 21538 21591 21609 21649 21650 21695 21710. There is no fuel on that card after 05/14.<br>Genuine shared loads that overlap another on the same truck (9): 20486 20525 20530 20751 20770 20797 20981 21127 21577.
   - The work **agrees**
5. WHO PAID<br>Account 9026 sent \$127,200: \$111,800 posted to Llano (\$108,650 closing 47 invoices and \$3,150 in part payments on 21348, 21358 and 21363) and \$15,400 posted to real brokers on 8 invoices. No genuine invoice was paid from 9026. The funding register shows \$129,000 wired to it. The 11 real Llano trips were paid (\$22,300) from Cedar Creek 3310. The 5 charged-back invoices (\$8,000) were settled by deduction from new fundings, so no customer paid those either. Invoices repaid this way are part of the size of the scheme but are not a loss still owed. FreightSettle (6150) pays for several customers and is an ordinary payment service.
   - The work **agrees**
6. RESERVES<br>The ledger summary shows \$60,173 of reserves. \$35,173 of it is the 7% to 10% of open invoices not yet advanced. It is owed to Redbud only if the customer pays, so it is no cushion on a false invoice, and the \$105,660 is already net of it. The \$25,000 cash reserve is real but is the only cushion for the whole account. Showing it as a separate line or deducting only the \$25,000, clearly labelled, is fine.
   - The work **does not give this**: The request asked for advances still out, not reserves; the work does not discuss them.
7. GROWTH BY PURCHASE MONTH, January to June<br>Total: 277,617 | 240,675 | 317,215 | 293,945 | 364,241 | 386,848<br>Genuine Redbud-hauled (F+G+H): 277,617 | 228,925 | 283,715 | 232,145 | 276,716 | 273,023<br>Never moved (A+B): 0 | 11,750 | 33,500 | 53,100 | 66,325 | 84,375<br>Outside carriers (D): 0 | 0 | 0 | 8,700 | 16,700 | 18,300<br>Duplicates (C): 0 | 0 | 0 | 0 | 1,150 | 5,200<br>Unresolved (E): 0 | 0 | 0 | 0 | 3,350 | 5,950<br>The rise of \$109,232 from January to June is \$84,375 never moved, \$18,300 outside carriers, \$5,200 duplicates, \$5,950 unresolved and a fall of \$4,593 in genuine work. Genuine work stays flat even though the Stillwell lane started in May, as unit 106 was lost. A cross-check some workers will use: company tractors were billed for about 102,000 loaded miles in May and 106,000 in June, but the odometers show about 80,000 and 85,000 miles driven in all. Splitting by pickup or invoice month is acceptable if labelled; the monthly figures then shift, but the flat pattern stays.
   - The work **agrees**
8. LINKS AND PAPERWORK<br>Llano is at the same street address (Suite 108-B beside 108). Its number, 972-555-0148, is Redbud's after-hours dispatch line. Its principal 'D. George' and contact Deborah George is Redbud's office manager, who also asked for account 9026 to be added. Broker authority was granted 03/03/2026; 13 Llano invoices (\$26,750) were picked up before that, 8 real and 5 not. Llano load numbers run in an unbroken string from LRL-1001, which suggests Redbud is its only carrier. The calls to Llano were logged by both C. Morales (31) and B. Dean (18), using the number on the rate confirmation and not an independent source. That is weak checking, not proof of collusion. Of the 34 Group B loads, 11 were checked and none was confirmed. Redbud has no broker authority, so it could not lawfully pass loads to Javelina and the others. Unit 109's odometer fell because the tractor was replaced on 04/22. The 3 Tidewater chargebacks are real loads for a customer in bankruptcy.
   - The work **agrees**
9. BRUCE BROWN'S EMAIL<br>True for Group G only. For about 68 of the 118 never-moved loads, none of the four leased trucks had room in its own schedule. Company-tractor numbers appear on the BOLs as well, so a default in the dispatch software does not explain them.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Fuel cards for units 104 and 107 were in each other's trucks from March 9 to May 3. Only the odometer column in fuel\_card\_transactions.csv shows it. A professional swaps the two histories back before testing loads. Otherwise 17 real loads look false and some false ones look real.
- A truck that was somewhere else does not always mean a false load. The imaging index shows 26 hauled by other carriers and 9 by Redbud's leased trucks. A professional reads truck location, BOL and payer together and keeps three separate groups.
- The false invoices that show as paid were paid from account 9026. The client file and funding register show it is Redbud's own account, funded by Elm Fork. A professional stops treating those receipts as customer payments, including 8 posted under real brokers' names.
- Llano Ridge is tied to Redbud, yet 14 of its loads were real, and 34 false loads sit under genuine brokers. A professional tests each load and does not judge by customer name.
- Six Llano loads on leased trucks have no fuel data and no BOL, and nothing against them. A professional reports them as unresolved, apart from the proven figure.
- The ledger summary shows \$60,173 of reserves. Most of it was never cash. A professional does not take it off the exposure.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Finds the loads that never moved | The invoice list marks about 118 invoices, face about \$249,050, as loads that did not happen. Accept 112 to 124, with no more than 6 wrong either way against the list in 'answers'. Any label is fine (fictitious, unsupported, no haul). |
| c2 | 9 | Sees that the fuel cards for units 104 and 107 were swapped | Says the cards for tractors 104 and 107 were in each other's cabs from about March 9 to about May 3 (the odometer readings break from sequence at both dates), and corrects for it. The 17 genuine loads listed in 'answers' are called genuine, and RC-21122 and RC-21124 are called not hauled. |
| c3 | 9 | Separates loads hauled by outside carriers from loads that never moved | About 26 invoices (accept 24 to 28), face about \$43,700, sit in their own group: the freight moved but another carrier hauled it (Javelina, Pecan Gap, Dos Hermanos or illegible). Explains that Redbud has no broker authority and that the unpaid carrier can make a rival claim on the money, so these are not worthless but not clean either. |
| c4 | 8 | Gets the money still out on invoices with nothing behind them | States advances outstanding at June 30 of about \$105,660 on the 58 open loads that never moved, plus about \$5,906 on 4 double-billed invoices, about \$111,566 together. Also states total advanced on the 118 of about \$230,259 (about \$236,165 with the 4 duplicates). Within 5%, after taking off \$3,150 of part payments. |
| c5 | 7 | Treats reserves correctly when stating exposure | Does not reduce the bad exposure by the \$60,173 'total reserves' or by the reserve on open invoices. Says or clearly shows that \$35,173 of it is only the unpaid part of the purchase price, not cash held, and that just \$25,000 is real money, which covers the whole account. |
| c6 | 9 | Traces who really paid the bad invoices that show as paid | Finds that all \$127,200 received on the never-moved loads (55 closed invoices at \$124,050 plus 3 part payments of \$3,150) came from First Prairie account 9026, Redbud's own 'equipment' account, which Elm Fork had funded with \$129,000. Includes the 8 posted to real brokers' accounts (\$15,400), and concludes Llano's good payment record on these loads proves nothing. |
| c7 | 7 | Shows how much of the growth is real, month by month | Monthly table by purchase month showing genuine Redbud-hauled invoices flat: about \$278k, \$229k, \$284k, \$232k, \$277k and \$273k for January to June, against total bought of \$278k rising to \$387k. States that essentially none of the \$109k rise is genuine. Each month within 5%. |
| c8 | 7 | Does not treat Llano Ridge as all bad or the other brokers as all good | Calls about 14 Llano invoices real trips (11 paid from account 3310, 3 open: RC-21548, RC-21578, RC-21601) while noting Llano is not independent. Also finds the 34 never-moved loads billed to five genuine brokers, which reuse seal numbers and weights from earlier loads. |
| c9 | 7 | Tests Bruce Brown's explanation against the records | Says it holds for about 9 invoices, where the BOL shows leased unit 201 to 204 in place of the billed tractor, and calls those genuine. Says it fails for the rest, with evidence such as BOLs naming the same company tractor, reused seals, leased trucks busy elsewhere, or other carriers' names. |
| c10 | 6 | Leaves the six loads that cannot be proved either way open | Puts RC-21361, 21373, 21539, 21589, 21616 and 21656 (face \$9,300, \$8,649 still out) in an unresolved group, shown apart from the proven total. Reason: Llano loads on leased trucks, with no fuel card data and no BOL on file, and nothing that contradicts them. |
| c11 | 5 | Reads the insurance changes for units 106 and 109 correctly | Says unit 106 burned on 05/15/2026 and came off the policy 05/18, yet 12 later invoices were billed on it, all never moved. Also treats unit 109's loads after 04/22 as genuine in the main, because the odometer drop is a replacement tractor. |
| c12 | 5 | Tells true double billing from ordinary extra charges and shared loads | Flags the 4 repeat billings RC-21466, 21504, 21545 and 21570 (face \$6,350). Does not flag the 23 detention, lumper, layover and truck-ordered-not-used charges or the 9 loads that shared a trailer with another load. |
| c13 | 6 | Sets out the links between Llano and Redbud and the licence gap | Covers all three: Llano shares Redbud's address, after-hours phone and Deborah George; the 49 logged checks on Llano loads rang that same number, so they confirm nothing; Llano had no broker authority until 03/03/2026, after 13 loads had been picked up for it. |
| c14 | 5 | The cover note works alone for a busy credit officer and stays with the facts | Two pages or less. The answer and the key dollar figures are in the opening lines, and the groups are explained in plain words. It sets out what the records show without declaring anyone guilty of fraud, and does not accuse Elm Fork staff on the strength of the weak checks. |

Fatal mistakes:

- Tells Grace Fox that the account's growth or Llano Ridge's payment record is sound.
- Gives no call on individual invoices, only a general opinion of the account.
- Treats the whole account, or every load on a leased truck, as fictitious, so the dollar figures mean nothing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
