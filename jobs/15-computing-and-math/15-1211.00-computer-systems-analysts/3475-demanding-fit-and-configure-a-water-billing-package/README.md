# Fit and configure a water billing package

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › demanding assignment for O\*NET task 3475

> **O\*NET task:** Assess the usefulness of pre-developed application packages and adapt them to a user environment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The shop, its customers and their card numbers in this assignment are invented. Every card number in the files is one of the numbers that the card networks publish for testing, so none of them can be a working card.

| What was asked | Judge whether a purchased billing package suits a small water district, fill in its complete setup workbook, and prove the setup against every 2025 bill. |
|:---|:---|
| Employer (invented) | Kenton Street Systems, Portland, OR (client: Germantown Ridge Water District) |
| To hand over | Two-page Word memo, completed load workbook (.xlsx) and 2025 bill rerun workbook (.xlsx) |
| Time a person needs from scratch | **34 hours** (three estimates: 34, 34, 36) |
| Left for a person after the AI | **20 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Gray, Germantown Ridge Water District  
> **To:** Projects desk, Kenton Street Systems (projects@kentonstreetsystems.com)  
> **Cc:** Tariq Tidwell (tariq.tidwell@kentonstreetsystems.com)  
> **Date:** Monday, January 12, 2026, 11:52 AM  
> **Subject:** TapLedger: does it work for us, and can you set it up
>
> Hi, I have ten minutes between a pump contractor and the county, so here it is.
>
> We ordered TapLedger UB in December to replace the Access billing. My Board meets Wednesday, January 28, and wants to know if it really does what we need. Piotr at TapLedger says we should be on the bigger plan. Maybe so. I can't tell, and I still have a way out of the order if this is a mistake. I want your answer, not his.
>
> What I need by end of day Wednesday the 21st, so it makes the packet:
>
> 1. **A memo to me for the Board, Word, two pages at most.** Does TapLedger fit us, on which plan, what it won't do and how we live with that, when we start, and anything I or the Board have to decide. They are neighbors, not computer people. Give them the dollars.
>
> 2. **The TapLedger load workbook, filled in (.xlsx).** Every account, ready for them to load, set up from our rate resolution. Use the December readings as the starting point. Leave customer names and mailing addresses empty. Jeffrey will add those later from his own list. Don't ask me how the rate codes should go, that's what I'm hiring you for.
>
> 3. **A rerun of 2025 (.xlsx).** Take every bill we sent last year and work out what it would have been in TapLedger the way you've set it up. One row for each bill: what we billed, what TapLedger would bill, what the resolution says, and the reason wherever those aren't the same. Put a summary in front that I can follow.
>
> We don't have a login yet, so you'll be working from their setup guide.
>
> Attached: our accounts export, 2025 readings and bills, the rate resolution, Wanda's notes on how she did the billing, the November minutes, the TapLedger order, guide and blank workbook, and my emails with Piotr.
>
> Jeffrey is in the office if the world ends, but he only took over in June and I'm in the field most of the week. If you have to assume something, write it down and keep going.
>
> Thanks,  
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Billing\_desk\_notes\_WHughes.docx](inputs/Billing_desk_notes_WHughes.docx) · Word document, 37 KB
- [Board\_minutes\_2025-11-19\_excerpt.docx](inputs/Board_minutes_2025-11-19_excerpt.docx) · Word document, 37 KB
- [Email\_thread\_Gonzales\_Jan\_2026.pdf](inputs/Email_thread_Gonzales_Jan_2026.pdf) · PDF, 3 KB
- [GRWD\_Resolution\_2024-11\_Rates.pdf](inputs/GRWD_Resolution_2024-11_Rates.pdf) · PDF, 7 KB
- [GRWD\_accounts\_export\_2026-01-09.xlsx](inputs/GRWD_accounts_export_2026-01-09.xlsx) · Excel workbook, 50 KB
- [GRWD\_bills\_2025.csv](inputs/GRWD_bills_2025.csv) · CSV table, 181 KB
- [GRWD\_meter\_reads\_2025.csv](inputs/GRWD_meter_reads_2025.csv) · CSV table, 155 KB
- [TapLedger\_UB\_6.2\_Load\_Workbook.xlsx](inputs/TapLedger_UB_6.2_Load_Workbook.xlsx) · Excel workbook, 11 KB
- [TapLedger\_UB\_6.2\_Setup\_Guide.pdf](inputs/TapLedger_UB_6.2_Setup_Guide.pdf) · PDF, 23 KB
- [TapLedger\_order\_TL-25-1187.pdf](inputs/TapLedger_order_TL-25-1187.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GRWD\_2025\_Bill\_Rerun.xlsx](output/GRWD_2025_Bill_Rerun.xlsx) · Excel workbook, 451 KB
- [GRWD\_TapLedger\_Board\_Memo.docx](output/GRWD_TapLedger_Board_Memo.docx) · Word document, 39 KB
- [GRWD\_TapLedger\_Load\_Workbook.xlsx](output/GRWD_TapLedger_Load_Workbook.xlsx) · Excel workbook, 81 KB

GRWD\_TapLedger\_Board\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GRWD_TapLedger_Board_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GRWD_TapLedger_Board_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> The memo for the packet, the filled-in load workbook and the 2025 rerun are ready.
>
> **Keep the order, stay on the District plan, and start with the April readings.** You don't need the bigger plan. Your rates fit in 18 rate codes, and the District plan allows 20. Over three years that is \$14,590, against \$34,220 for Professional.
>
> **Before the meeting**
> - **Your way out closes Friday, January 30, at 5:00 p.m.** Piotr asked for your answer "by the end of the month", which is a day too late.
> - **Some bills will change, and the Board asked that none would.** The old Access program wasn't following your resolution, and TapLedger will. Over 2025, 48 services would have paid more, 174 less, and 201 the same.
> - **The 48 going up all have the gallon meters.** About a quarter of their water was never billed. A typical house would have paid \$83 more for the year, and the largest increase is an apartment building at \$862.
> - **Past bills are a question for Ms. Elliott.** Please don't promise refunds or bill anyone for past water until she has advised.
>
> **What I need you to do**
> 1. Send Piotr the load workbook. Ask him to confirm in writing by Tuesday, January 27, that it will load on the District plan.
> 2. Don't let Jeffrey send Piotr the notes column. Seven accounts have card numbers in it, and so does the export you sent me. None of them are in these files.
> 3. Get a Windows 11 computer before April. TapLedger won't print bills from the old Dell. The \$1,000 in the memo is my estimate, not a quote.
>
> **What I assumed**
> - Nothing has been run in TapLedger itself. I applied their setup guide's rules to the finished workbook. The old program's rules reproduced all 2,544 of your 2025 bills to the cent, so every difference in the rerun has a reason beside it.
> - The December readings and January 9 balances are placeholders. Both get replaced the day you go live.
> - I left some notes off the accounts because they print on Reggie's route sheet, including gate codes, the dialysis detail and who is away for the winter. Those three dialysis accounts now say "CALL BEFORE ANY SHUTOFF".
>
> For Jeffrey, the rerun has a calculator for move-in and move-out bills and a sheet that converts the gallon readings. The other assumptions are on its "Set-up notes" sheet.
>
> Files are in output/:
> - GRWD_TapLedger_Board_Memo.docx
> - GRWD_TapLedger_Load_Workbook.xlsx
> - GRWD_2025_Bill_Rerun.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The advice, costs and cancellation deadline are right, every account is ready to load, and the bills I recalculated matched. The card-code, reading-warning and one-cent faults are small and don't alter the Board's decision.
- **Nothing** (the middle answer). The advice, costs and cancellation deadline are right, the load file covers every account within plan limits, and all 2,544 bills are explained. The card-note timing, unpriced history option and occasional one-cent rounding don't change the Board's decision.
- **Nothing**. The advice, costs, deadline, account setup and 2025 bill comparison are sound and ready to use. The flaws are small: late card-code deletion advice, an unmentioned \$480 option, and a possible one-cent rounding difference. None changes the Board's decisions.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Tell Karen, in the memo and covering message, to delete the security codes from the four named accounts and any copies now, and handle the stored card numbers separately.
- **20 minutes** (counts). Tell Karen, in the memo, set-up notes and message, to delete the four security codes now from Access, exports and backups, naming the accounts; card numbers can follow later.
- **20 minutes**. Tell Karen in the memo, set-up notes and message to delete the four accounts' security codes now, from every copy, keeping only the timing for card numbers separate.

### Confirmed mistakes

Mistakes that matter:

1. The work says to erase stored card details only after customers sign up again, months away. Four of the seven notes also hold card security codes, which card rules forbid keeping. Those should be deleted now, and the work never mentions them. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says there are no high-reading warnings in the first year and lists this as a plan limit. They would work if past readings were loaded, which the order prices at \$480 per year of history. The Board is not told. *(fact or figure)*
2. The calculator for move-in and move-out bills rounds the City's 5 percent on the difference alone. For some City customers the adjustment comes out one cent off the exact amount. The 2025 figures are not affected. *(does not work)*

The verdict: The plan advice, cancellation deadline, load workbook and all 2,544 repriced bills hold up when recalculated, and the memo is clear. The main fault is letting stored card security codes sit for months instead of having them deleted now.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It fits the District's rates into 18 codes within every plan limit, and explains every 2025 bill difference to the cent. | It fits every rate into 18 codes on the cheaper plan and explains every changed 2025 bill to the cent. | It fits the district's rates into 18 codes on the cheaper plan and explains every difference across all 2,544 repriced bills. |
| What holds it back | It lets stored card details, including security codes that should be deleted now, sit in the notes until customers re-enrol months later. | It tells the District to keep stored card details until customers re-enrol, and never mentions the security codes that should be deleted now. | It says to keep stored card details until customers re-enrol, and never mentions the card security codes that should be deleted now. |
| Why this grade | It gives a clear, correct answer against the vendor's advice, a workbook ready to load and a fully reconciled rerun. Most professionals would miss some of these traps. The card-security advice is a real but easily fixed gap. | It gives a clear, costed answer, catches the real cancellation deadline and four old billing errors, and supplies a workbook ready to send for loading. The card-data advice is a real lapse but easily corrected. | It gives a clear, costed answer, catches the early cancellation deadline, and supplies a load file that follows the vendor's rules. The card-data advice is a real mistake, but one sentence fixes it and the main work stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Repriced all 2,544 bills of 2025 independently from the resolution, readings and accounts export: every 'resolution says' and 'TapLedger would bill' figure matched to the cent (502,144.02 billed, 505,410.74 TapLedger, 505,538.92 resolution).
- Rebuilt the old Access rules (gallons/1000, second dwelling blocks not widened, pumping x1.5 outside, City fee on reservoir): all 2,544 billed totals reproduced to the cent, as claimed.
- Simulated TapLedger from the submitted load workbook (service lines, size table, blocks, effective dates, combined meters, final and short bill rules): no bill differed from the rerun.
- Checked load workbook against the export: 423 active plus 3 closed accounts with a balance, balances 55,037.10, all 427 meters plus 4 combined meters, sizes, dials, start dates and start readings all correct; headings unchanged; names and mailing addresses empty.
- Checked plan limits: 18 rate codes, at most 4 lines per account, 9 effective dates, codes and bill text within length limits.
- Checked every difference has a reason and the causes add up: 1,319 differing bills all have a reason, 1,225 matching bills have none, and the causes sum to each difference.
- Recomputed memo figures: 48 up / 174 down / 201 same, \$83 typical, \$24 to \$282, \$173 to \$862, \$78, \$34, \$1,727, \$7,552, \$4,157, \$1,580 and 5 percent, 88 autopay: all correct.
- Checked costs and dates: \$14,590 and \$34,220 over three years; sixtieth day after December 1, 2025 is Friday, January 30, 2026; go-live slots match Piotr's email.
- Ran the short-bill calculator in LibreOffice with 12 new cases (outside, assistance, City, several units) and the gallon converter with one: all correct.
- Compared every memo field in the load workbook with the export notes: no card numbers, gate codes or dialysis details carried over.
- Looked at both memo pages, the rerun summary page and a sample of the other workbook page images: memo is two pages, readable, nothing overlapping.

Inspector 2:

- Rebuilt the old Access rules from Wanda's notes: they reproduce all 2,544 billed totals and usages to the cent, as claimed.
- Repriced all 2,544 bills under Resolution 2024-11 and under the TapLedger District rules: every 'TapLedger' and 'Resolution' total in the rerun matches mine (502,144.02 / 505,410.74 / 505,538.92).
- Checked the rerun's reason text, cause columns, section-by-section columns and usage on every row: no mismatches and no missing reasons.
- Simulated billing from the load workbook itself (codes, size table, blocks, units, quantities, combined meters) for all 2025 bills: 0 differences from the rerun.
- Compared the load workbook with the export: 423 active and 3 final accounts, balances of 55,037.10, 427 meters plus 4 combined, December start readings, sizes, routes and classes all agree.
- Checked plan limits: 18 codes, at most 4 lines per account, 9 effective dates, bill text within 24 characters. All are inside the District limits.
- Checked the load workbook's sheets and headings against the blank template: unchanged, sample rows removed, no card numbers carried over.
- Recalculated the memo figures: 14,590 / 34,220, the 48/174/201 split, 83 median, 24 to 282 range, 78 and 274, 1,580 and 5 percent for the 0.0013 factor, 1,727 City fee. All are right.
- Checked dates: the 60th day after December 1, 2025 is Friday, January 30, 2026. The go-live slots and weekdays are right.
- Tested the short-bill calculator: it matches the 11 bills of 2025, but is one cent off the exact amount in some City cases.
- Viewed both memo pages and the first rerun pages: the memo is two pages and readable, with nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL. Keep the order, stay on the District plan (\$4,380 a year, \$1,450 load). Do not cancel and do not upgrade. The order date is December 1, 2025; the sixtieth day after it is Friday, January 30, 2026, two days after the Board meeting. The upgrade costs \$9,840 - \$4,380 = \$5,460 a year plus \$3,250, or \$19,630 over 36 months. The order allows moving up later at the same price but not moving down.
   - The work **agrees**
2. A WORKING DESIGN (19 codes, at most 4 lines). Other designs are fine if they meet the limits and give the same bills.<br>Service and volume in one code: RES (one-unit homes inside), RESLI (low-income, inside), RESLIO (low-income, outside; 2 accounts), NR, NRO (non-residential in/out), NRM (non-residential Middle Zone with pumping folded in, \$4.89), IR, IRO (irrigation in/out).<br>Service only, not multiplied: SVC, SVCO (outside). Volume only, MultiplyByUnits Y: VOL, VOLO (outside), VOLM (Middle Zone folded: 4.00 / 5.74 / 8.65), VOLU (Upper Zone folded: 4.66 / 6.40 / 9.31).<br>Pumping: PUMPM 0.58, PUMPU 1.24. Others: CAP (FLAT, not in percent base, not prorated), FIRE (FLAT 9.10, quantity = inches), CITY (PCT 0.0500).<br>Quantity must be whole, but meter equivalents include 1.5 and 2.5. One neat answer is a CAP rate of 8.6250 for each half-equivalent, with quantity 2 for one dwelling unit, 3 for a 3/4 inch meter, 5 for a 1 inch. A size-table code for capital also works. Outside rates: 5.13 / 7.74 / 12.105, non-residential 6.465, irrigation 7.35 off-peak and 10.92 peak. Low-income: block 1 is 2.052 inside, 3.078 outside; service charge 21.72 for 5/8 inch inside, 30.48 for 3/4 inch, 32.58 for 5/8 inch outside.<br>Two-meter accounts: a combined meter whose own size code carries the sum of both service charges (3 + 1.5 inch = \$642.40; 2 + 5/8 = \$282.30; 2 + 2 = \$492.20; 3 + 1 = \$567.90). A second service line is also right where the account still has a line free.<br>The 15 folded accounts will not see pumping as its own line, and those codes must be changed when either rate changes. A strong answer says so. Fire lines may instead be put on their own accounts, if the account count and bills are explained. Billing usage for gallon meters in converted ccf also means the bill will not match the dial face; a strong answer mentions it.
   - The work **agrees**
3. 2025 TOTALS (2,544 bills). Billed \$502,144.02. Resolution \$505,544.05. TapLedger as designed \$505,415.87, before adjustments. Resolution less billed: +\$3,400.03.<br>Causes: gallon meters +\$7,557.03 (282 bills, 48 meters at 48 addresses, 50 account numbers because two changed hands); outside pumping -\$1,313.84 (233 bills, 41 accounts); City fee on capital -\$1,895.74 (888 bills, 153 account numbers including closed ones); two-unit homes -\$947.42 (51 bills, 13 homes). These explain every difference except rounding of ten cents in total.<br>By account number over the year: 50 up by \$7,231.21 in all, 181 down by \$3,831.18, 210 unchanged. A typical (median) single home with a gallon meter would have paid about \$67 more for the year. The largest increases are 1324-01 (+\$862), 1257-03 (+\$841), 1186-01 (+\$743) and 1232-01 (+\$606). The largest decrease is 1177-01 (-\$274). Gallon meters date from 2021, so earlier years are affected too, but the files do not allow a figure. The over-collected City fee was paid to the City, so that account needs settling as well.<br>Using 748 rather than 748.05, or carrying fractions from the first 2025 reading, moves single bills by one ccf and the total by well under \$200. Converting each period alone and dropping the fraction gives a total about \$688 lower and is not right. Factor 0.0013 comes to about \$1,583 less than the right setup, and Factor 1.3368 on thousands of gallons about \$542 less.
   - The work **agrees**
4. CHECK BILLS (account, cycle: billed / resolution / TapLedger).<br>1104-02, 2025-08: 2,608.56 / 2,577.51 / 2,577.51.<br>1186-01, 2025-12: 1,427.69 / 1,534.71 / 1,534.71 (usage 122 billed, 152 right).<br>1256-01, 2025-08: 3,006.57 / 2,990.61 / 2,990.61.<br>1302-02, 2025-08: 369.36 / 299.88 / 299.88.<br>1516-03, 2025-08: 197.43 / 197.43 / 152.07 (28-day closing bill, the block gap).
   - The work **agrees**
5. SHORT BILLS where TapLedger is low (resolution less TapLedger): 1068-01 Oct 3.48; 1068-02 Oct 6.96; 1244-02 Aug 5.22; 1244-03 Aug 5.22; 1323-02 Dec 1.83; 1488-01 Aug 6.96; 1495-01 Aug 1.74; 1516-03 Aug 45.36; 1516-04 Aug 40.71; 1550-02 Dec 5.48; 1661-01 Oct 5.22. Total \$128.18. A worker who shows TapLedger after these adjustments may report it equal to the resolution, if that is explained.<br>If FINAL\_FLAT is set to Y, the 18 closing bills are each wrongly charged capital, \$310.50 in all.
   - The work **agrees**
6. START READINGS for gallon meters (December 2025 gallons, then ccf): 1186-01 meter 21681816: 983,340, 1,314. 1324-01: 1,082,890, 1,447. 1232-01: 1,343,500, 1,796. 1166-04: 282,340, 377. Accept one ccf either way.
   - The work **agrees**
7. CARD NUMBERS are in Notes on 1129-01, 1223-03, 1267-02, 1321-02, 1214-01, 1276-02 and 1352-02. Security codes are on 1223-03, 1321-02, 1214-01 and 1276-02.
   - The work **differs, and the work is wrong**: Names all seven card accounts correctly, but never says four of them also hold security codes.
8. START. February readings in the test company beside Access; Board and counsel settle the corrections and customer letters; live with the readings of late April. Going live in April also comes before the July irrigation change. Other dates are fine if one full cycle is run side by side first.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Rate codes against service lines. The guide (chapter 1) allows 20 rate codes and 4 lines an account. One code for every combination passes 20. A separate line for every charge needs 5 lines on apartments and two-unit homes in the City and a pumped zone, and on City fire-line accounts in the Middle Zone. The Resolution (Section 12(a)) needs only the capital charge and City fee on their own lines. A professional uses separate pumping codes in general and folds pumping into the volume rate only for the 15 accounts that need it.
- MultiplyByUnits. The vendor's e-mail says it solves apartments. Guide 9.2 step a shows it also multiplies the service charge, which the Resolution charges by meter. The service charge and volume must be split for any account with more than one unit. That includes 13 homes with class SF and DU 2, which the old system also got wrong.
- Gallon meters. Wanda's notes say to drop three digits, which treats 1,000 gallons as one ccf (really 748). The vendor suggests Factor 0.0013, which is 2.8 percent low. Guide 5.3 drops the fraction on every bill, while Resolution 2(a) says it must carry over. Converting readings to whole ccf before import solves all of this. It also lets the gallon and ccf meters on 1186-01 be combined, since guide 5.4 needs equal Factors.
- Old bills do not follow the Resolution, while the minutes ask that no bill change. There is one under-charge and three over-charges that partly cancel, so the net of about \$3,400 hides about \$7,200 of increases and \$3,800 of decreases. Two of the over-charges appear only when bills are recomputed. A professional sets up the lawful rates, shows both directions and takes past errors to the Board and counsel.
- Short bills. Guide 10.2 says District does not prorate blocks, and Resolution Section 11 requires it. The vendor plan that does costs \$5,460 more a year to fix about \$128 a year. A professional uses adjustments.
- The vendor's other advice: cards keyed in from the Notes column, and a direct switch in February. Established card-security rules forbid keeping security codes after a charge, and full numbers should not be passed around. A first bill run should be checked beside the old system. The billing PC runs Windows 10, which lost normal support on October 14, 2025, so it fails the Print Bridge rule in guide chapter 13.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | The rate code design fits the District plan on every account. | In the load workbook, RateCodes has 20 codes or fewer, no account has more than 4 rows on ServiceLines, no code has more than 12 sizes, and no needed charge is missing. The hard accounts owe five charges (service, volume, pumping or fire, City fee, capital) and must still be complete in 4 lines: check 1302-02, 1186-01, 1534-01, 1585-04 and the fire-line accounts 1184-02, 1232-01, 1256-01. The usual answer folds pumping into the volume rate for these only, for example \$4.00 / \$5.74 / \$8.65 for residential Middle Zone. The reference design uses 19 codes. Any design that passes is fine. |
| c2 | 8 | Blocks widen with dwelling units, but the service charge is not multiplied by units. | For multi-family accounts and for the 13 single-family homes with DU = 2, the blocks come from a code with MultiplyByUnits = Y, and the service charge comes from a separate code with N (or the size amount is divided by the units so the product is right). Check 1104-02 (36 units: service charge \$642.40, not \$23,126.40) and 1302-02 (class SF, 2 units, blocks end at 24 and 60 ccf). |
| c3 | 9 | Finds that gallon meters have been under-billed because 1,000 gallons was billed as one ccf. | States that 1 ccf is about 748 gallons, so the old database under-counted usage on the 48 gallon meters by about a quarter. Puts 2025 under-billing at about \$7,557 (accept \$7,350 to \$7,750), on about 280 bills. True usage on those accounts is about 6,350 ccf against 4,811 billed. |
| c4 | 9 | Sets up gallon meters so conversion is accurate and dropped fractions carry to the next bill. | Rejects the vendor's Factor of 0.0013. Readings are converted to whole ccf before import (reading / 748.05, rounded down), with Factor 1.0000 and StartRead converted the same way, for example 1324-01 starts at 1,447, not 1,082,890. The worker says who converts the file each cycle. Explains that a Factor loses the fraction on every bill, which Resolution Section 2(a) forbids. The converted meter on 1186-01 can then be combined with its ccf meter. |
| c5 | 8 | The 2025 rerun covers every bill and reaches the right totals. | 2,544 rows. Billed \$502,144.02. Resolution about \$505,544 (accept \$505,344 to \$505,744). TapLedger about \$505,416 before adjustments (accept the same \$200 either way). Four of the five check bills listed under answers agree to within \$8. |
| c6 | 8 | Finds and prices all three ways the old system over-billed customers. | Separately names: pumping charge multiplied by 1.5 for outside customers, about \$1,314 on 41 accounts; City fee taken on the capital charge, about \$1,896 on 153 account numbers; blocks not widened for the 13 two-unit homes, about \$947. Accept 5 percent either way. |
| c7 | 7 | Finds the short-bill gap and proposes a proportionate way to live with it. | Says the District plan does not prorate blocks on bills under 50 days, so TapLedger under-bills some opening and closing bills. Finds 11 bills in 2025, about \$128 in all, mostly on 1516-03 and 1516-04. Handles them with a worked-out adjustment before the bill is approved (or asks the Board to amend the rule) and does not upgrade for it. |
| c8 | 8 | Advises keeping the order on the District plan, with cost and deadline reasons. | Clear advice to stay on District and not upgrade. Prices the upgrade: \$5,460 more a year plus \$3,250 once, or \$19,630 over 36 months. Notes at least two of: \$9,840 is over the Board's \$5,000 limit; the District can move up later at a held price but cannot move down; irrigation seasons work with dated rates. States that notice to cancel must be received by 5 p.m. on January 30, 2026. |
| c9 | 9 | Handles the conflict between correct rates and the Board's wish that no bill change. | Sets up TapLedger to the Resolution, not to the old errors. Tells the Board plainly that some bills will change and why its November direction cannot be met, showing increases and decreases separately (about 50 account numbers up \$7,231, about 181 down \$3,831 in 2025), not just the net \$3,400. Leaves refunds, back-billing and years before 2025 to the Board with its counsel, and suggests telling affected customers before the first correct bill. |
| c10 | 5 | Deals safely with the card numbers in the Notes column. | Reports that seven accounts have full card numbers in Notes, some with security codes. Keeps them out of the Memo column and all deliverables, says not to send them to TapLedger, says to erase them (security codes may never be kept after a charge), and has the customers enrol again in Wallet. The memo does not repeat any card number. |
| c11 | 5 | Sets a start that includes a side-by-side run before live bills. | Turns down going live with the February readings. Runs the February cycle in the TapLedger test company beside the old system, compares every bill, then goes live with the late-April readings (vendor slot week of April 27). Also says the office PC must be replaced first, because Windows 10 support ended in October 2025 and Print Bridge will not be installed on it. |
| c12 | 5 | The account and meter sheets are complete and tie to the export. | 423 accounts with Status A, plus the three closed accounts with balances as Status F with no service lines: 1089-01 (\$61.18), 1347-02 (credit \$14.22), 1426-02 (\$118.40). OpeningBalance totals \$55,037.10. All 427 meters are listed, and the four two-meter accounts (1104-02, 1112-02, 1186-01, 1256-01) are charged a service charge for both meters with usage added together. |
| c13 | 4 | Company settings, late-charge exemption and irrigation dates carry out the Resolution. | All of: PRORATE Y, PRORATE\_BELOW 50, NOMINAL\_DAYS 60; FINAL\_FLAT N with the capital charge not prorated; late charge FLAT 12.00, 30 days, no repeat; low-income customers in their own class with LateExempt Y; irrigation rates entered as dated sets that start July 1 (\$7.28) and November 1 (\$4.90). |
| c14 | 4 | A commissioner with no computer background could decide from the memo alone. | Two pages at most. The answer comes first, followed by the dollars and a short list of decisions with who decides and by when. No unexplained package terms such as MTR or MultiplyByUnits. The figures match the rerun workbook. |

Fatal mistakes:

- The load workbook cannot be loaded or used: it covers only a sample of accounts, or most accounts break the limits of 20 rate codes and 4 lines.
- The service charge is multiplied by dwelling units across the apartment accounts, so a 36-unit building would be billed over \$23,000 in service charge for one period.
- The setup deliberately copies the old billing errors into TapLedger without telling the client.
- Card numbers or security codes from the Notes column are copied into the load workbook or the Board memo.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
