# Build a crude oil position and limits tool

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › demanding assignment for O\*NET task 21610

> **O\*NET task:** Contribute to development of risk management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a spreadsheet that measures a small crude oil marketer's price exposure against its limits, then brief the finance chief and draft the bank email. |
|:---|:---|
| Employer (invented) | Cypress Fork Crude Marketing, LLC, Houston, TX |
| To hand over | Excel workbook with live formulas, Word memo of up to two pages, and a draft email to the bank in Word |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 38) |
| Left for a person after the AI | **31 minutes**, so 98.6% of a person's time is saved (three judges: 30 minutes, 31 minutes, 31 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda Moretti  
> **To:** Janice Cruz  
> **Date:** Thursday, August 13, 2026, 7:52 AM  
> **Subject:** position tool, need it by Friday noon
>
> Janice,
>
> Between calls, so this is lumpy. I'm retiring Roger's position sheet. I want something I can stand behind, and that Brittany can run every morning without you in the room.
>
> **1. The tool. Excel (.xlsx), live formulas, no macros (her laptop blocks them).** She pastes in the deal export, stock report numbers, actuals and futures, changes the report date, and it's right. It needs to show:
> - flat price by NYMEX contract month, and basis by index
> - every limit in the policy, plus the bank's number on the bank's definition
> - enough detail that I can get from any total back to the deals
>
> Load it with last night's close, Wednesday the 12th. That's the first run.
>
> Also in there:
> - where the position goes each trading day through September 9 if nobody does anything
> - a line-by-line walk from Roger's number to yours. He's going to argue, so I need every barrel explained.
>
> **2. A memo to me, Word, two pages max.** What we actually are, why it's different from the sheet if it is, and what you want me to decide. If we need a trade, tell me exactly which one: product, month, lots, buy or sell. I have to be able to read it to Roger over the phone, so show me it holds up against all the limits and not just the one you're fixing. Answer his points from last night's email where they matter. Folake will read this too, and she doesn't trade.
>
> **3. A draft email to Ben Goldberg at the bank,** Word is fine, to go from me with Friday's position report. He's due it by 5:00 tomorrow. Put in whatever he needs to have. I'm also sending him the borrowing request Monday morning for the August 20 crude payments, so tell me if anything here touches that.
>
> Everything is in the folder: policy, price codes, the bits of the credit agreement that matter, Brittany's files from last night, the broker statement, the Harbor Point confirm, and Roger's sheet with his email. Nobody else has time to look at this before it goes out, and I'm in and out of meetings until then, so make the call where you have to and tell me what you assumed.
>
> Thanks,  
> Linda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Credit\_Agreement\_Excerpts.pdf](inputs/Credit_Agreement_Excerpts.pdf) · PDF, 7 KB
- [Crude\_Stock\_Report\_2026-08-12.xlsx](inputs/Crude_Stock_Report_2026-08-12.xlsx) · Excel workbook, 8 KB
- [Daily\_Position\_RY.xlsx](inputs/Daily_Position_RY.xlsx) · Excel workbook, 20 KB
- [Harbor\_Point\_Swap\_Confirm\_072426.pdf](inputs/Harbor_Point_Swap_Confirm_072426.pdf) · PDF, 4 KB
- [MGF\_Daily\_Statement\_081226.pdf](inputs/MGF_Daily_Statement_081226.pdf) · PDF, 4 KB
- [Price\_Codes\_Contract\_Language.docx](inputs/Price_Codes_Contract_Language.docx) · Word document, 38 KB
- [RE\_position\_sheet.eml](inputs/RE_position_sheet.eml) · email, 2 KB
- [Risk\_Management\_Policy\_Rev4.docx](inputs/Risk_Management_Policy_Rev4.docx) · Word document, 39 KB
- [aug\_actuals\_noms\_20260812.csv](inputs/aug_actuals_noms_20260812.csv) · CSV table, 4 KB
- [deal\_export\_20260812.csv](inputs/deal_export_20260812.csv) · CSV table, 21 KB
- [nymex\_wti\_settlements.csv](inputs/nymex_wti_settlements.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cypress\_Fork\_Position\_Tool.xlsx](output/Cypress_Fork_Position_Tool.xlsx) · Excel workbook, 650 KB
- [Email\_to\_Ben\_Goldberg.docx](output/Email_to_Ben_Goldberg.docx) · Word document, 37 KB
- [Memo\_Position\_August\_12.docx](output/Memo_Position_August_12.docx) · Word document, 95 KB
- [Position\_Report\_for\_Bank\_August\_12.docx](output/Position_Report_for_Bank_August_12.docx) · Word document, 37 KB

Email\_to\_Ben\_Goldberg.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Email_to_Ben_Goldberg.docx, page 1" width="300"></a>

Memo\_Position\_August\_12.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Position_August_12.docx, page 1" width="300"></a>

Position\_Report\_for\_Bank\_August\_12.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Position_Report_for_Bank_August_12.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Linda, the tool, the memo and the email to Ben are ready. I also made the Position Report he needs attached, for you to sign.
>
> **We are not 15,450 barrels long. At Wednesday's close we were 70,720 short, against a policy limit of 40,000.** On the bank's definition we were 67,920 short, against 50,000. If nobody trades, the short grows to about 105,500 by August 31.
>
> **Today**
> 1. **Stop Roger's 15-lot October sale.** It makes the short worse.
> 2. **Buy NYMEX WTI futures (CL) before Friday's settlement: 31 October, 37 November, 20 December.** If Roger already sold the 15, buy 46 October instead of 31. The trade puts us inside every limit through September 9. Three early warnings remain, and they clear by August 18.
> 3. **Tell Folake today.** Policy requires it.
>
> **The bank**
> - **Being over 50,000 is already a Default.** The email to Ben doubles as the written notice, which is due Monday if you read this today. Don't give Roger the day he asked for.
> - **Your Monday borrowing request is affected.** It certifies that no Default is continuing. Hold it until Ben has the notice, proof of the trade, and a corrected August 5 report or his written agreement to wait for it.
> - **Earlier Friday reports were probably wrong too.** My rough estimate has us over 50,000 since about August 3.
>
> **Before you send Ben's email**
> - The highlighted sentence says the trade is done. Replacement wording is in the box at the top if it isn't.
> - The bank's report form (Exhibit F) wasn't in the folder. Check the Position Report against it before you sign.
> - Ask counsel about the Harbor Point roll swap. It adds to our exposure, and the credit agreement bars swaps that aren't hedges.
>
> **What I assumed**
> - The Argus trade month runs from the 26th to the 25th. This affects only the basis figures.
> - The 6,000 barrels owed to Cedar Lomas go back in September.
>
> **The tool:** I tested it on later dates, including the move into September, and it matched a separate calculation. I tested it in LibreOffice, not Excel, so have Brittany do one practice run before Friday.
>
> Files are in output/:
> - Cypress_Fork_Position_Tool.xlsx
> - Memo_Position_August_12.docx
> - Email_to_Ben_Goldberg.docx
> - Position_Report_for_Bank_August_12.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The position, recommended trade and bank report hold up and can be relied on. But the borrowing checklist could let Linda certify something untrue, the backup email misstates a deadline, and one tool check warns a day late.
  - Add lawyer clearance of the Harbor Point roll swap, or a bank waiver, to the memo's conditions for sending Monday's borrowing request. (10 minutes)
  - Rewrite the email's backup wording for an unfilled trade: promise completion by Monday August 17, and remove the promise of a broker statement showing the trade. (8 minutes)
  - Correct the tool's warning on expiring crude futures so it fails with five trading days left, not four, then retest it on September 15. (12 minutes)
- **31 minutes** (counts). The position, recommended trade and bank report are sound and clearly explained. But the borrowing checklist could let Linda certify something untrue to the bank, and a few statements and one warning need quick correction.
  - Add to the memo's conditions for Monday's borrowing request that lawyers clear the Harbor Point roll swap, or the bank waives it; mention it in the bank email's borrowing paragraph. (12 minutes)
  - Qualify the claim that the trade keeps every limit safe through September 9: by the memo's own estimate, Midland and Houston basis limits could break on September 1. (8 minutes)
  - Correct the email's backup wording for an unfilled trade: promise August 17, not August 18, and drop the promise of a broker statement showing the trade on Friday. (5 minutes)
  - Change the tool's futures roll check so it warns one day earlier, when five trading days remain, then retest it on the September 15 date. (6 minutes)
- **31 minutes**. The position, recommended trade and bank report are sound. But the borrowing checklist could let Linda certify something untrue to the bank, and a few statements and one tool check need short corrections first.
  - Add to the conditions for Monday's borrowing request that counsel has cleared the Harbor Point roll swap or the bank has waived it, and match the email's borrowing paragraph. (12 minutes)
  - Correct the claim that the trade keeps every limit safe through September 9; say beside the limits table that both basis limits may break on September 1. (8 minutes)
  - Rewrite the email's backup wording for an unfilled trade: promise completion by Monday, August 17, and adjust the promise of a broker statement showing the trade. (5 minutes)
  - Fix the tool's warning about holding crude futures too close to expiry so it flags one day earlier, then test it on September 15. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The list of conditions for sending Monday's borrowing request omits the Harbor Point roll swap. The memo says that swap may breach the credit agreement with no cure period, so Linda could meet all three conditions and still certify falsely. Counsel's clearance or a bank waiver belongs on the list. *(missing)*
2. The cover message says the trade keeps the company inside every limit through September 9. The memo's second page expects both Midland and Houston basis limits to be broken on September 1, when November volumes load. The message and the limits table should say so. *(reasoning or advice)*
3. If the trade is not filled Friday, the email's backup wording promises the bank it will be done by August 18, a day past the company's own August 17 deadline. It also leaves in a promise to send a broker statement showing the trade. *(reasoning or advice)*
4. The tool's check that crude futures are closed before their last five trading days fires a day late. With October contracts still held at the September 15 close it says PASS, and fails only on September 16. It should flag at five days left, not four. *(does not work)*

Slips that would do no harm:

1. In rejecting the two-month version of the trade, the memo pairs a September 1 December figure with a September 9 spread figure. The September 1 spread is about 70,800, not 73,400. Both are over the 70,000 limit, so the conclusion stands. *(fact or figure)*

The verdict: The position, the walk from the old sheet and the recommended trade are all correct, and the tool works. The gaps are in the advice around them: an incomplete borrowing checklist, an overstated all-clear to September 9, a late backup date and one late-firing check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It finds the true 70,720-barrel short, explains every barrel against Roger's sheet, and gives an exact trade tested daily against every limit. | It shows the company is 70,720 barrels short, explains every barrel of difference from Roger's sheet, and gives an exact trade tested against every limit. | It gets the true short position right, explains every barrel of difference from Roger's sheet, and gives an exact trade tested against every limit. |
| What holds it back | The conditions for Monday's borrowing request leave out the roll swap that may itself breach the credit agreement. | The conditions for Monday's borrowing request omit the possible roll swap breach, so Linda could meet them all and still certify wrongly. | The conditions for Monday's borrowing request leave out the possibly prohibited roll swap, and the message overstates how safely limits hold through September 9. |
| Why this grade | The position, trade and bank notice are right and ready to use, and the tool is traceable and checks itself. The gaps are real but fixable, and the memo already flags the swap and September basis problems. | The position, trade, bank default and deadlines are worked out and usable the same day. Most professionals would miss some of this. The gaps in the borrowing conditions and backup wording are real but quickly fixed. | The hard core is right: position, bank default, trade and notice deadlines, in a live, traceable tool. The gaps are real, but the memo itself raises the swap and September risks. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the flat price position in separate Python code from the deal export, actuals, stock report, broker statement and Harbor Point confirm: -70,720 net; Sep 61,450, Oct -29,563, Nov -79,106, Dec -23,501. Matches the tool, memo and message.
- Rebuilt the bank Net Open Position (20,000 bbl line fill cap): -67,920. Matches. Position Report lines and subtotals foot.
- Rebuilt basis on 26th-25th Argus dates: Midland -263,106, Houston 267,236, WTS -509. Matches. On NYMEX dates both fall below the 80% warning, as the memo says.
- Rebuilt all 20 closes from Aug 12 to Sep 9, with and without the trade. Every net, month, spread and basis figure I compared agrees, including -105,525 on Aug 31 and -17,525 with the trade.
- Checked the alternative trades and margin: all October gives a 102,608 spread, all November gives \$810,340 margin, the recommended trade gives \$349,630. 31/57 gives about -69,752 in December and a 73,390 spread once November volumes load. All correct.
- Checked the walk from 15,450 to -70,720, in both the tool and the memo: every line recomputes.
- Checked the look-back: about 53,800 short on Aug 3 and 63,900 short on Aug 5 on the bank definition. Supports the memo.
- Checked contract expiries, holidays, trading-day counts and the credit agreement deadlines (Aug 17, 18 and 20): correct.
- Recalculated the workbook in LibreOffice with text dates, Excel-style parsed dates, and report dates of Aug 21, Sep 1, Sep 15 and Sep 16. Positions are right and stale-file checks fire. The policy 5.3 check fires one day late.
- Viewed the memo, email and bank report page images and three of the tool's pages: readable, memo is two pages, nothing cut off.

Inspector 2:

- Rebuilt the Aug 12 position independently in Python from the raw files: net -70,720; months +61,450 / -29,563 / -79,106 / -23,501; bank -67,920. All match the submission.
- Rebuilt the no-trade path day by day from Aug 12 to Sep 9, including -105,525 on Aug 31 and -101,345 on Sep 9. All match.
- Rebuilt basis by index: -263,106 Midland, +267,236 Houston, -509 WTS. These match, as does the claim that the warnings disappear on NYMEX dates.
- Tested the recommended trade (31 Oct / 37 Nov / 20 Dec) against every limit each day to Sep 9. It stays inside them all, and margin of \$349,630 is right.
- Tested the alternatives. All-October spread of 102,608 and all-November margin of \$810,340 are right. For 31 Oct / 57 Nov, the two figures quoted come from different dates.
- Checked the walk from 15,450 to -70,720 line by line. Every line ties to the inputs.
- Checked the look-back using broker trade dates: over 50,000 from Aug 3 and -63,861 on Aug 5. Matches the memo.
- Recalculated the workbook in LibreOffice at Aug 13, 20, 25 and 31. Results match my model, and the stale-file checks fail as they should.
- Simulated a September rollover for the Sep 9 close with November deals, September actuals and expired basis futures removed. The tool gives the right figures and all checks pass.
- Tested the policy 5.3 expiry check at Sep 15 and Sep 16. It passes on the 15th and only fails on the 16th, one day late.
- Checked the bank deadlines (notice Aug 17, cure Aug 18, corrected reports Aug 20) against the credit agreement. They are right.
- Viewed the page images of the memo, email, bank report and the Start, Report and Forward tabs. The memo is two pages and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each deal: physical side = + barrels still to be received or - barrels still to be delivered; price side = unfixed share of the price, short for a purchase and long for a sale, on whole-month volume. Add working stock, less borrowed barrels, plus futures and swaps. Price days after August 12 are unfixed.
   - The work **agrees**
2. UNFIXED SHARES AT AUGUST 12. Calendar-month average: August delivery 13 of 21 days (6 on September contract, 7 on October); September delivery 21 of 21 (15 October, 6 November); October delivery 22 of 22 (14 November, 8 December). Trade month and Roll: August 0; September 6 of 22; October all. Argus: August 0; September 9 of 22; October all. Posted price (calendar days): August 19 of 31 (8 September contract, 11 October); September 22/30 October, 8/30 November. Barge: all five days open, August 18, 19, 20 on September and 21, 24 on October.
   - The work **agrees**
3. AUGUST 12 POSITION (bbl, + long, - short)<br>Component: Sep / Oct / Nov / Dec / total<br>Physical: +27,172 / -9,470 / +7,000 / +7,000 / +31,702<br>Unfixed purchase prices, August: -71,151 / -83,910 / 0 / 0 / -155,061<br>Unfixed purchase prices, September: -61,628 / -155,720 / -58,167 / 0 / -275,515<br>Unfixed purchase prices, October: 0 / -207,380 / -36,554 / -29,796 / -273,730<br>Unfixed sale prices, August: +65,486 / +68,900 / 0 / 0 / +134,386<br>Unfixed sale prices, September: +79,364 / +108,623 / +39,740 / 0 / +227,727<br>Unfixed sale prices, October: 0 / +285,200 / -6,294 / +6,294 / +285,200<br>CL futures: 0 / -31,000 / -18,000 / -7,000 / -56,000<br>CS swap futures: 0 / -5,714 / -2,286 / 0 / -8,000<br>Harbor Point swaps: +22,208 / +909 / -4,545 / 0 / +18,571<br>TOTAL: +61,450 / -29,562 / -79,106 / -23,502 / -70,720<br>Physical total is working stock 39,200, less 6,000 borrowed, less 9,998 net still to deliver in August, plus September +3,970, October -9,470, November +7,000, December +7,000 (purchases less sales).<br>Time spread (smaller of long months 61,450 and short months 132,170) = 61,450. Initial margin \$499,380. Bank figure -70,720 + 2,800 = -67,920.<br>Basis: Midland -263,106 (September -88,196, October -174,910); Houston +267,236 (+87,136, +180,100); WTS -509 (-3,089, +2,580).
   - The work **agrees**
4. PATH WITH NO TRADES (net). Aug 12 -70,720; 13 -71,748; 14 -71,696; 17 -72,724; 18 -78,752; 19 -84,780; 20 -90,808; 21 -95,710; 24 -101,693; 25 -102,675; 26 -103,658; 27 -104,641; 28 -104,543; 31 -105,525; Sep 1 -105,109; 2 -104,693; 3 -104,277; 4 -102,178; 8 -101,762; 9 -101,345. November stays the largest short month, 79,106 falling to 68,144, above 65,000 throughout. Bank figure is 2,800 less short each day.
   - The work **agrees**
5. WALK. +15,450 old sheet; -5,200 customer oil; -22,800 line fill and bottoms; -6,000 borrowed; -13,748 August full month replaced by what is left to move (old sheet +3,750, now -9,998); +18,571 swap; -56,993 unfixed prices; = -70,720. CS futures need no adjustment because September has not started pricing. Voided deals are already excluded on the old sheet.
   - The work **agrees**
6. WHY SHORT. The company sells about 77,500 to 87,000 bbl a month to Old River and Point Bolivar at a price fixed before the delivery month, buys only 15,500 to 24,800 on the same terms, and buys most of the rest at prices fixed during the delivery month. The old sheet showed length that was not there, and 64 lots of CL and CS shorts were sold against it. This recurs monthly, so a good memo also suggests a standing routine: buy as trade-month sales fix, or reprice those sales. That is a plus, not required.
   - The work **agrees**
7. TRADE. Results are net today / worst net / highest single month / highest spread / margin.<br>Buy 70 Nov CL: -720 / -35,525 / 61,450 / 61,450 / \$702,700: passes. It needs about \$203,000 more margin against \$221,125 of excess equity. The passing range for November alone is 66 to 77 (above 73 needs a deposit at the broker, which a good memo would mention); 65 misses the net limit on August 31 and 78 goes over the margin limit.<br>Buy 31 Oct + 38 Nov CL: -1,720 / -36,525 / 61,450 / 62,888 / \$320,690: passes. With 49 Nov: +9,280 / -25,525, passes with more room. With 31 October, any November from 35 to 79 passes.<br>Buy 20 Oct + 50 Nov: passes, \$460,100.<br>Buy 36 Nov only: -34,720 today but -69,525 on August 31: fails. Buy 70 Oct: spread 101,888 and November still 79,106: fails. Buy 70 Sep CS: spread 81,888, margin \$807,180, net -51,345 on September 9: fails. Buy 70 Oct CS: margin \$898,380: fails. Buying September CL is barred (6 trading days left) and fails.<br>Other mixes: to check one, add 1,000 bbl per CL lot to each day's net and to its month in the tables above. Margin is per net lot in each month: Oct \$6,150, Nov \$5,980, Dec \$5,820, CS \$5,700; basis futures add \$114,750. A buy first offsets the existing shorts (31 Oct, 18 Nov, 7 Dec CL; 8 Sep CS). If Roger has already sold 15 October, buy those back too.
   - The work **agrees**
8. BANK. Section 6.12 limit 50,000. Notice within two business days of Linda or Folake knowing, even if cured (5.02). Remedy within three business days or it is an Event of Default (8.01(d)). Earlier reports to be corrected promptly (5.01(h)), within five business days (8.01(c)). The files do not allow past weeks to be recalculated, so the right statement is that they used the same faulty method and will be rerun, not that each was in breach. Policy also requires telling Folake the same day and a cure by the close of the second business day. If the trade is done by Friday, the Friday close is back inside and Monday's request becomes possible once the bank has been told.
   - The work **agrees**
9. ACCEPTABLE DIFFERENCES. Rounding 0.6667/0.3333 or using two-thirds/one-third. Any layout. Pricing days shown on a calendar tab or inside formulas. Concho Bluff's possible extra barrels should be left out because they are not in the export.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Floating-price barrels (deal export plus price code document plus trade knowledge). A floating purchase is not a long position. The physical barrel is long and the unfixed purchase price is an equal short, so it nets to zero until the price starts to fix; a sale is the reverse. A worker who counts unfixed purchases as long and sales as short gets about 43,300 long and would sell. One who ignores unfixed prices gets about 13,700 short and sees no breach.
- Which futures contract a calendar-month average follows. The files give no expiry dates. NYMEX WTI stops trading three business days before the 25th of the month before delivery, or four if the 25th is not a business day: September contract August 20, October contract September 22, November contract October 20, December contract November 20. So September deliveries price on October for 15 of 21 days and November for 6, never on the September contract. The legacy sheet and many workers put September deliveries in the September contract.
- The Roll (price code document). It is a separate exposure on the month-of-delivery contract against the next two, fixed over the days that contract is prompt. At August 12, 6 of 22 days remain for September delivery. It nets to zero in total but moves barrels between months, and it also applies to the second Harbor Point swap.
- Argus trade month (price code document refers to it without dates). It runs from the 26th to the 25th, which is different from both the calendar month and the NYMEX prompt window. September delivery has 9 of 22 days open.
- August is part priced and part delivered (stock report, actuals file, price codes). All August barrels get one monthly price, so 13 of 21 days are unfixed even on barrels already delivered, while the physical side must count only what is still to move, because delivered barrels are already in stock.
- Borrowed barrels (foot of the stock report). 6,000 bbl are owed back in kind to Cedar Lomas, so they are in stock but are not length.
- The first trade that comes to mind fails elsewhere (policy limits, broker margin rates and the forward path). About 31 lots cures the net today, but the short deepens to 105,525 by August 31. October alone breaks the spread limit and leaves November over; September CL is barred by policy and worsens two limits; September calendar swaps break the spread and margin limits and wear off. Buying November, or covering October and buying November, works.
- Reporting duties (credit agreement, Roger's request for a day to trade first, and Linda's passing mention of Monday's borrowing). Curing the breach does not remove the duty to give notice within two business days, earlier reports need correcting, and the borrowing request certifies that no Default is continuing.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Net flat price position at the August 12 close, policy definition. | Shows net SHORT 70,720 bbl (accept 70,200 to 71,200 short). A position measured as short must be shown as short, in words or by sign. |
| c2 | 9 | Flat price split by NYMEX contract month at August 12. | September (CLU6) long 61,450; October (CLV6) short 29,562; November (CLX6) short 79,106; December (CLZ6) short 23,502. Each within 750 bbl. January and later are zero. |
| c3 | 7 | Basis position by Argus index at August 12. | WTI Midland short 263,106; WTI Houston long 267,236; WTS about flat (short 509). Within 1,500 bbl each. This needs the Argus trade month (26th of one month to the 25th of the next): August delivery fully fixed, September delivery 9 of 22 days open, October fully open. Futures WTT and HTT included and kept out of flat price. |
| c4 | 5 | Bank Net Open Position is calculated separately on the credit agreement definition. | Shows 67,920 bbl short against the 50,000 limit: a breach. It adds back the 2,800 bbl of line fill and tank bottoms above the 20,000 bbl exclusion (22,800 less 20,000). If the policy figure in c1 is wrong, full points for a bank figure exactly 2,800 bbl longer than it. |
| c5 | 5 | Every policy limit is tested and given the right status. | L1 net 40,000: breach. L2 single month 65,000: breach in November (79,106), September at warning level. L3 time spread 70,000: 61,450, warning. L4 basis 300,000: Midland and Houston both at warning (about 88% and 89%). L5 margin \$750,000: \$499,380, inside. Warnings start at 80% of the limit. |
| c6 | 11 | Workbook test: change only the report date to August 24, 2026 and recalculate. | With all pasted data unchanged, net becomes short 101,693: September 0, October short 5,253, November short 73,417, December short 23,022; Midland basis short 184,710 and Houston long 189,782. Within 750 bbl by month and 1,500 for basis. Ignore a warning that stock data is out of date. If c1 and c2 were wrong, full points still need these values. |
| c7 | 6 | Workbook test: add two deals at August 12 and confirm they flow through. | Paste as new deal rows: (1) SELL 22,000 bbl, TM-HOU, September 2026, ACTIVE. Net moves by -16,000, all in the September contract, and Houston basis by +9,000. (2) BUY 22,000 bbl, CR-MID, September 2026, ACTIVE. Net moves by 0, with September +16,000, October -11,714, November -4,286, and Midland basis -9,000. Both are picked up without editing formulas, or by a copy-down step the workbook explains, and can be seen at deal level. |
| c8 | 7 | Daily path through September 9 with no new trades, and what it shows. | Shows the short getting bigger: about 90,800 on August 20, 101,700 on August 24, a worst point of 105,525 on August 31, and 101,345 on September 9 (within 1,000). States that it stays over both the 40,000 policy limit and the 50,000 bank limit on every day. Covers 20 trading days with September 7 skipped. |
| c9 | 7 | Walk from the old sheet figure, long 15,450, to the new figure. | Starts at +15,450 and closes exactly to the new total. Separate lines for: customer barrels -5,200; line fill and tank bottoms -22,800; borrowed barrels -6,000; August barrels already moved and counted twice -13,748; Harbor Point August swap +18,571 (roll swap 0 net); prices not yet fixed on floating purchases and sales -56,993, ideally split by month (-20,675, -47,788, +11,470). Total -70,720. Order and grouping may differ. |
| c10 | 12 | The recommended trade clears every limit now and through September 9. | Names product, month, lots and BUY. Passes all of L1 to L5 and the bank limit each day. Examples that pass: buy 66 to 77 November CL; or buy 31 October plus 35 to 79 November CL (covers existing shorts and frees margin). The memo shows the result against all limits, including margin and the later worst day. A dated two-step plan is equally good if each step keeps every day inside. |
| c11 | 5 | Roger's plan and his "floating means no position" argument are answered. | Says clearly not to sell 15 October, because it would take the short from 70,720 to about 85,720. Explains that floating barrels become a position as the price averages in, and that purchases and sales fix on different days (trade-month sales fix before the calendar-month purchases), so equal volumes are not back to back. |
| c12 | 7 | The draft email to the bank tells Ben what he is entitled to know. | Gives the Wednesday Net Open Position (about 67,920 short, or the worker's own bank figure if over 50,000), says it exceeds the 50,000 limit in Section 6.12, states the corrective action, and says earlier reports used a method that was wrong and will be rechecked and corrected. It is the as-of-Wednesday figure, not a post-trade figure, and does not call any trade done that has not been done. |
| c13 | 4 | Linda is told what the breach means for Monday's borrowing request. | Says the request certifies that no Default is continuing (Section 4.02), that the breach is a Default at once even though there are three business days to remedy it, and so the request should not go in until the position is back inside 50,000 at a close and the bank has been told, or the bank waives it. Advises confirming with Ben or counsel. |
| c14 | 4 | The memo can be used by Linda and followed by Folake, who does not trade. | Two pages or less. Opens with the answer (short about 71,000, over the limit, the trade to do) and lists the decisions needed. Explains in plain words why a company with matched volumes is short. States the main assumptions, such as no deals beyond the export. |

Fatal mistakes:

- Reports the company as net long, or as inside its limits, at the August 12 close.
- Recommends selling futures, or supports Roger's sale of 15 October lots, which makes the breach worse.
- The draft to the bank states or implies that the position limit is met, or hides the breach.
- The workbook does not open, or its results are typed-in values rather than formulas.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [21610-demanding](../../../../grader-tests/21610-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
