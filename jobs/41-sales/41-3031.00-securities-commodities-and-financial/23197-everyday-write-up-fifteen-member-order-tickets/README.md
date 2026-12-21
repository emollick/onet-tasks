# Write up fifteen member order tickets

[All jobs](../../../README.md) › [Sales](../../README.md) › [Securities, Commodities, and Financial Services Sales Agents](../README.md) › everyday assignment for O\*NET task 23197

> **O\*NET task:** Complete sales order tickets and submit for processing of client-requested transactions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn one afternoon's client trade requests into fully completed order tickets and a batch sheet, ready for principal approval and entry by the trading desk. |
|:---|:---|
| Employer (invented) | Angeles Crest Investment Services, LLC (brokerage arm of a large credit union), Los Angeles, CA |
| To hand over | Excel workbook of 15 order tickets with batch sheet, and a PDF of the same |
| Time a person needs from scratch | **4 hours** (three estimates: 3.5, 4, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct messages: Latoya Wood, Ashley Smith**  
> **Tuesday, July 14, 2026**
>
> **Latoya Wood** 4:41 PM  
> Ashley, I'm done with members for the day. Five of them gave me orders, all for tomorrow's trade date. I need the tickets written up tonight.
>
> **Latoya Wood** 4:42 PM  
> Everything is in the batch folder: my order notes, Ryan Vargas's message from last night, Jonathan Gilbert's signed letter, the accounts extract, today's security list and the fixed income offering sheet. The blank ticket form and the ticket guide are in there too.
>
> **Ashley Smith** 4:43 PM  
> Got it. One batch?
>
> **Latoya Wood** 4:44 PM  
> Yes, one batch under my code, LA27. One ticket per order, fully filled in, with the batch sheet on the front. You're the preparer. Wilshire branch.
>
> **Latoya Wood** 4:45 PM  
> Two files please. The Excel workbook, which is what Layla King enters from at the desk, and a PDF of the same thing for Arjun Wagner to approve. Name them by batch number, like the guide says.
>
> **Latoya Wood** 4:46 PM  
> Jonathan didn't put a dollar amount on the fund sale in his letter. Work it out from the two purchases. Yasmin's breakpoint needs figuring too.
>
> **Latoya Wood** 4:47 PM  
> Arjun signs first thing and Layla opens the queue at 5:30 am, so both need to be there tonight. Drop them in the folder and I'll send them on.
>
> **Ashley Smith** 4:47 PM  
> On it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACIS-110\_order\_ticket\_blank.xlsx](inputs/ACIS-110_order_ticket_blank.xlsx) · Excel workbook, 11 KB
- [accounts\_LA27\_2026-07-14.xlsx](inputs/accounts_LA27_2026-07-14.xlsx) · Excel workbook, 12 KB
- [fixed\_income\_offerings\_2026-07-14.pdf](inputs/fixed_income_offerings_2026-07-14.pdf) · PDF, 6 KB
- [gilbert\_trust\_letter\_2026-07-14.pdf](inputs/gilbert_trust_letter_2026-07-14.pdf) · PDF, 3 KB
- [order\_notes\_2026-07-14.docx](inputs/order_notes_2026-07-14.docx) · Word document, 37 KB
- [order\_ticket\_guide\_TD-04.pdf](inputs/order_ticket_guide_TD-04.pdf) · PDF, 6 KB
- [security\_list\_2026-07-14.xlsx](inputs/security_list_2026-07-14.xlsx) · Excel workbook, 9 KB
- [vargas\_secure\_message\_2026-07-13.eml](inputs/vargas_secure_message_2026-07-13.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LA27-0715.pdf](output/LA27-0715.pdf) · PDF, 93 KB
- [LA27-0715.xlsx](output/LA27-0715.xlsx) · Excel workbook, 63 KB

LA27-0715.pdf (the first 2 of 16 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LA27-0715.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LA27-0715.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya, batch LA27-0715 is in the folder: 15 tickets with the batch sheet on the front, as the workbook for Layla and a PDF of the same for Arjun. Estimated totals are buys \$329,593.55, sells \$272,346.60 and one exchange of \$14,933.81. The approval and desk boxes are blank.
>
> **The two you asked me to work out**
> - **Jonathan's fund sale (ticket 08): \$141,700.** The bond is \$103,983.33 including 165 days' accrued interest, and the CD is \$75,000.00. Less \$37,318.22 of his cash, that leaves \$141,665.11, rounded up to the next \$100. He keeps the \$10,000 for property tax, plus about \$35.
> - **Yasmin's breakpoint (ticket 11): \$105,913.32, so a 3.50% sales charge.** That is the \$30,000 purchase plus her Redfern shares in the TOD, Roth and SEP accounts. All three are listed on the ticket.
>
> **Before you send it on**
> - **Timing:** the guide says the batch has to be in the desk queue *before* 5:30 am, and the offering sheet prices are only good until then. Arjun needs to sign before Layla opens the queue, or Jonathan's bond and CD and John's Treasury may need repricing.
> - **Duane's DNSC sale (ticket 01):** he wants it working until he cancels, but a GTC order expires after 90 days, on 10/13/2026. You'll need to renew it if he still wants it then. If the stock drops straight through 82.50, the order may not fill.
>
> **How I handled a few items**
> - **Duane's BRTM order (ticket 04):** this replaces LA27-0601-04, 150 shares at 116.50, with a new expiration of 10/13/2026.
> - **Ryan's orders (tickets 05–07):** they are timed at your 2:05 pm call, not his message. BRTB is for \$60,000, and the ticket notes the change from \$50,000 because Arjun may see the original message.
> - **Dollar orders in ETFs:** these are rounded down to whole shares at last close. Ryan's BRTB is 1,194 shares and John's BRTM is 168. Both are market orders, so the final cost will move.
> - **Ryan's fund sale (ticket 06):** \$15,000 pays for ticket 07 and the rest, about \$18,039, goes to his checking. The actual amount depends on tomorrow's NAV.
> - **John's Treasury (ticket 15):** he didn't name lots, so I used his account default, FIFO. That sells all \$25,000 from 2024 and \$15,000 from 2025.
> - **Duane's DNSC proceeds:** your notes don't say where the money goes, so I marked it HOLD. Tell me if he wants it sent out.
>
> I wrote no ticket for John's gold fund question.
>
> Files are in output/:
> - LA27-0715.xlsx
> - LA27-0715.pdf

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

- **Nothing**. All fifteen orders are written up correctly, with the right accounts, prices, amounts and instructions. The fund sale amount and the fee discount are worked out properly, and the workbook and PDF match.
- **Nothing** (counts). All 15 orders match the members' instructions. The fund sale amount, sales-charge discount, interest, dates and totals all recalculate correctly, and the workbook and PDF agree. It can go to the approver and trading desk tonight.
- **Nothing**. All fifteen orders match what the members asked for. The fund sale amount, sales charge tier, accrued interest, dates and totals check out, and both files agree, so they can go to approval and the desk.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All fifteen order tickets match what the clients asked for and follow the firm's ticket guide, including the fund sale amount and the sales charge discount. The totals add up, the workbook and PDF agree, and nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 15 tickets follow the desk guide exactly, with the fund sale, breakpoint, accrued interest, tax lots and expiry dates all worked out correctly. | All 15 tickets are correct, including the \$141,700 fund sale, the 3.50% breakpoint charge, accrued interest, tax lots and the replaced order number. | All 15 tickets are correct, including the \$141,700 fund sale, the 3.50% breakpoint, accrued interest, tax lots and cross-references. |
| What holds it back | A few tickets leave special instructions blank where a short note, such as the raised limit on the replacement order, would help the approver. | Very little; a few special-instruction notes explain the arithmetic rather than tell the desk something it must act on. | No cover note points the approver to the few judgment items; the explanations sit only inside individual tickets. |
| Why this grade | Every order is ticketed correctly, the two requested calculations are right and shown, and both files are ready to approve and enter. Most experienced people would slip on at least one box across fifteen tickets. | Every order is on its own ticket with the right amounts, dates, accounts and codes, and the totals agree. Most experienced preparers would slip on at least one of the many traps in a batch this size. | I rechecked the orders and calculations against the source files and found no errors. Most professionals filling 15 dense tickets in an evening would slip somewhere; this batch can be approved and entered as it stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 15 orders match the members' instructions and the firm's guide. The fund sale amount, sales charge, interest and dates check out, the totals agree, and both files are ready for approval and entry.
- **Nothing** (counts). All 15 orders match the members' instructions, and the prices, interest, fund sale amount, discount level, dates and totals check out. Both files follow the firm's guide and are ready for approval and entry.
- **Nothing**. All 15 orders match what the members asked for, the two worked-out figures are right, and the totals agree. The workbook and PDF follow the firm's guide, so they can go to the approver and trading desk tonight.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 15 order tickets match the clients' instructions and the firm's guide, and the worked-out fund sale, sales charge and bond interest are correct. The workbook and PDF agree, and the cover message flags the real timing risks. Nothing found wrong.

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
| What it does best | All 15 tickets follow the firm's guide, and the fund sale, breakpoint and accrued interest figures are all correct. | All 15 tickets follow the firm's guide, with the fund sale, breakpoint, accrued interest, tax lots and order times all worked out correctly. | All 15 tickets follow the firm's guide, with the fund sale, breakpoint, accrued interest, tax lots and expiration dates worked out correctly. |
| What holds it back | The covering message is somewhat long and repeats handling details already shown on the tickets. | The covering message is long for a busy rep and repeats several routine details already shown on the tickets. | The covering message is somewhat long and repeats handling details already visible on the tickets. |
| Why this grade | Every order became a correct, complete ticket, including the tricky ones where most people slip. The two requested calculations are right, totals agree, and the message flags the real deadline and expiry risks. It can be used tonight. | Every order is captured correctly on the firm's own form, including traps most people would slip on. The sums check out, both files are ready to approve and enter, and the message flags the real timing risks. | Every order is written correctly on the firm's own form, both requested calculations are right, and the message flags the real timing and expiry risks. Most professionals would slip somewhere across 15 detailed tickets. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Order count and sequence: worked out 15 orders from the notes, letter and message; all 15 are present, numbered in member order, with funding sales ahead of purchases, and no ticket for the gold fund question. Correct.
- Account numbers, titles, codes, CUSIPs, symbols and descriptions checked against the accounts extract, security list and offering sheet. All match.
- Ticket 01: stop 84 / limit 82.50, 300 shares, type 2, highest-cost lots 150 @ 96.40 and 150 @ 88.25, GTC expiry 07/15 + 90 days = 10/13/2026. Correct.
- Tickets 02-04: PCW 2024 lots 120 + 180, type 1; KSTL on margin; BRTM 150 at 116.50 replacing LA27-0601-04 with a new 90 days. Correct.
- Tickets 05-07: 60,000 / 50.21 = 1,194 shares = 59,950.74; LKGCX all 1,842.669 shares = 33,039.06; balance 18,039.06 to Checking 4471; time is the 14:05 call. Correct.
- Tickets 08-10: 165 days on 30/360 = 1,833.33 accrued, bond net 103,983.33, CD 75,000 settling 07/22/2026; 178,983.33 - 37,318.22 = 141,665.11, rounded up to 141,700. Correct.
- Ticket 11: breakpoint 30,000 + 33,494.28 + 29,867.63 + 12,551.41 = 105,913.32, so 3.50%; all three accounts listed. Correct.
- Ticket 12: half of 612.418 = 306.209 shares x 48.77 = 14,933.81, exchanged RFNGX to RFNIX in the Roth. Correct.
- Tickets 13-14: HVM 340 x 61.84 = 21,025.60; 20,000 / 118.36 = 168 shares = 19,884.48. Correct.
- Ticket 15: bid 100-02+ = 100.078125; 151/181 days actual/actual = 625.69; net 40,656.94; FIFO lots 25,000 and 15,000; ACH to Savings 2096. Correct.
- SOL/UNSOL, order giver, received time and method checked against the order notes on every ticket. All match.
- Batch sheet: rows agree with the tickets; form formulas are intact and give 15 tickets, buys 329,593.55, sells 272,346.60, exchanges 14,933.81. Correct.
- PDF: 16 pages, batch sheet first, same content as the workbook on the pages viewed and in the extracted text; nothing clipped or overlapping; approval and desk boxes blank.
- Workbook: tabs named 01-15 behind the batch sheet, form labels unchanged, dropdowns kept; both files named by batch number.
- Cover message: every figure and claim checked against the tickets and source files. All hold.

Inspector 2:

- Read the brief, order notes, secure message, trust letter, ticket guide, accounts extract, security list and offering sheet; derived all 15 orders independently: the ticket set, order and numbering match
- Compared account numbers, titles, account codes, symbols, CUSIPs, position type and share quantities on all 15 tickets with the inputs: all match
- Gilbert fund sale: bond accrued 165 days 30/360 = 1,833.33, net 103,983.33, plus CD 75,000.00 less 37,318.22 = 141,665.11, rounded up to 141,700: matches
- Bennett breakpoint: 30,000 + 33,494.28 + 29,867.63 + 12,551.41 = 105,913.32, 3.50% tier, three accounts listed: matches
- Treasury sale: bid 100-02+ = 100.078125, 151/181 actual/actual accrued = 625.69, net 40,656.94, FIFO lots 25,000 and 15,000: matches
- ETF dollar conversions: 60,000/50.21 = 1,194 shares and 20,000/118.36 = 168 shares, rounded down: matches
- Roth exchange: half of 612.418 = 306.209 shares x 48.77 = 14,933.81: matches
- GTC expiration: 07/15/2026 + 90 days = 10/13/2026; the replacement order cites LA27-0601-04 for 150 shares: correct
- Tax lots for DNSC high cost (150 @ 96.40, 150 @ 88.25) and PCW specific 2024 lots (120 and 180): correct
- Solicited/unsolicited marks, received times, received how, pay from and proceeds boxes checked against the notes and guide: correct
- Batch sheet formulas and totals: buys 329,593.55, sells 272,346.60, exchange 14,933.81, count 15; all agree with the tickets
- PDF: 16 pages, batch sheet first; every ticket value in the workbook appears on the matching PDF page, with no clipping or overlap seen
- Form labels are unchanged from the blank, the approval and desk boxes are empty, and both files are named by batch number
- Cover message figures and statements checked against the tickets and inputs: accurate

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch LA27-0715 has 15 tickets: Hunter 01-04, Vargas 05-07, Gilbert 08-10 (fund sale first), Bennett 11-12, Lockhart 13-15. Lockhart's gold fund question is not an order. Files are named LA27-0715.xlsx and .pdf.
   - The work **agrees**
2. Gilbert fund redemption (RFNSX) is \$141,700: muni net 103,983.33 + CD 75,000.00 = 178,983.33, less cash 37,318.22 (47,318.22 less 10,000 kept) = 141,665.11, rounded up to the next \$100.
   - The work **agrees**
3. Verdugo Valley bond, 92448RFK8: principal 102,150.00, 165 days accrued 30/360 (02/01 to 07/16/2026) = 1,833.33, net 103,983.33, YTW 3.65. The Uinta Basin CD is 75,000 at 100, no accrued, settling 07/22/2026.
   - The work **agrees**
4. Bennett breakpoint value is \$105,913.32 (33,494.28 + 29,867.63 + 12,551.41 + 30,000), so the sales charge is 3.50%, combining 5K4-147733, -147741 and -147758. Her Roth exchange is 306.209 RFNGX shares into RFNIX, est. 14,933.81, no charge.
   - The work **agrees**
5. Lockhart Treasury sale: bid 100-02+ = 100.078125, principal 40,031.25, accrued 151/181 days = 625.69, net 40,656.94, ACH to Savings 2096. FIFO lots: 25,000 acquired 08/30/2024 and 15,000 of 02/11/2025.
   - The work **agrees**
6. Dollar requests in whole shares: BRTB 60,000 / 50.21 = 1,194 shares (59,950.74). The phone call raised the emailed 50,000. BRTM 20,000 / 118.36 = 168 shares (19,884.48), paid by the 340-share HVM sale (21,025.60).
   - The work **agrees**
7. Hunter: DNSC sell 300, stop 84.00, limit 82.50, GTC to 10/13/2026, margin type, high-cost lots 150 @ 96.40 and 150 @ 88.25. PCW sell 300 limit 37.25 DAY, cash type, lots 120 @ 44.10 and 180 @ 41.75. KSTL buy 200 limit 41.50 DAY on margin. BRTM buy 150 limit 116.50 GTC to 10/13/2026, replacing LA27-0601-04.
   - The work **agrees**
8. Batch totals by the guide's estimate rules: 8 buys 329,593.55, 6 sells 272,346.60, 1 exchange 14,933.81. Solicited: tickets 02, 05, 08, 09, 10, 11, 14. The rest are unsolicited.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
