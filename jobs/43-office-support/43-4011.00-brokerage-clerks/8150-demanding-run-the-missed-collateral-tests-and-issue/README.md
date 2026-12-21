# Run the missed collateral tests and issue calls

[All jobs](../../../README.md) › [Office support](../../README.md) › [Brokerage Clerks](../README.md) › demanding assignment for O\*NET task 8150

> **O\*NET task:** Monitor daily stock prices and compute fluctuations to determine the need for additional collateral to secure loans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Retest 47 stock-secured loans over ten trading days, decide which borrowers must add collateral, and write the credit memo and call notices. |
|:---|:---|
| Employer (invented) | Elkhorn Commonwealth Bank, Lexington, KY |
| To hand over | Excel workbook, two-page Word memo, and one Word file of call notices |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **12 minutes**, so 98.6% of a person's time is saved (three judges: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Collateral Control desk  
> **From:** Denise Kealoha, Manager, Collateral Control  
> **Date:** Monday, August 24, 2026  
> **Re:** Catching up the daily collateral test, August 10 to 21
>
> Good morning, and thank you for taking this on. I'm in conversion meetings most of the day, so I'm putting it all in one place, more or less in the order it comes to me.
>
> As you know, the collateral module went down when we moved systems on the 7th. Nobody has run the full daily test since. We only worked the calls somebody happened to catch. The August 7 close was tested before we switched over, so start from there and run every securities-based facility for each close from Monday the 10th through Friday the 21st. SBL-14 is the rulebook.
>
> I need three things back today:
>
> 1. **An Excel workbook.** Every facility at every close: what they owe, what the collateral is worth, and where they stand. Also a page showing how far each pledged security moved from August 7 to August 21, with anything that moved 10% or more either way marked. And the call register brought up to date through Friday, with the new calls added.
>
> 2. **A Word memo to Jim Snyder, two pages at most.** Who has to put up more, how much and by when. Anything past due, with what we would have to sell. Several borrowers and both relationship managers have written in with offers and requests (the mailbox print is in the folder), and Jim will want a recommendation on each one. He'd also like to know if you see anybody likely to trip in the next few days. He has an hour this afternoon, so put what he has to decide first.
>
> 3. **The notices, in one Word file.** One for each new call that has to go out today, filled in on our form and ready for me to sign. You don't need to redo letters on calls that already went out.
>
> Size everything on Friday's close. Elijah is out until after Labor Day, so go by what he left in the register and the mailbox.
>
> Oh, and the custody file has positions for the 7th and the 21st only. The activity file gets you through the days in between.
>
> I know it's a lot for a Monday. Coffee's on me when we come up for air.
>
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SBL-14\_collateral\_standard.pdf](inputs/SBL-14_collateral_standard.pdf) · PDF, 10 KB
- [call\_register\_2026.xlsx](inputs/call_register_2026.xlsx) · Excel workbook, 7 KB
- [closing\_prices\_0807\_0821.csv](inputs/closing_prices_0807_0821.csv) · CSV table, 26 KB
- [corporate\_actions\_and\_notices.pdf](inputs/corporate_actions_and_notices.pdf) · PDF, 5 KB
- [custody\_activity\_0810\_0821.csv](inputs/custody_activity_0810_0821.csv) · CSV table, 2 KB
- [custody\_positions\_0807\_0821.csv](inputs/custody_positions_0807_0821.csv) · CSV table, 58 KB
- [facility\_schedule.xlsx](inputs/facility_schedule.xlsx) · Excel workbook, 12 KB
- [loan\_balances\_0807\_0821.csv](inputs/loan_balances_0807_0821.csv) · CSV table, 35 KB
- [maintenance\_call\_notice\_form.docx](inputs/maintenance_call_notice_form.docx) · Word document, 37 KB
- [security\_master.xlsx](inputs/security_master.xlsx) · Excel workbook, 13 KB
- [shared\_mailbox\_0814\_0822.pdf](inputs/shared_mailbox_0814_0822.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Collateral\_Test\_2026-08-10\_to\_08-21.xlsx](output/Collateral_Test_2026-08-10_to_08-21.xlsx) · Excel workbook, 655 KB
- [Maintenance\_Call\_Notices\_2026-08-24.docx](output/Maintenance_Call_Notices_2026-08-24.docx) · Word document, 39 KB
- [Memo\_to\_Snyder\_2026-08-24.docx](output/Memo_to_Snyder_2026-08-24.docx) · Word document, 41 KB

Maintenance\_Call\_Notices\_2026-08-24.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Maintenance_Call_Notices_2026-08-24.docx, page 1" width="300"></a>

Memo\_to\_Snyder\_2026-08-24.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Snyder_2026-08-24.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The workbook, the two-page memo to Jim and the eight notices are done. At Friday's close, 13 calls stand, for \$2,928,206.56. Two are past due, and eight are new and need your signature today. My test matches all six call amounts Elijah noticed in August to the cent, and the daily positions agree to custody on the 21st.
>
> **Before 2:00**
> - **Airdrie Meadow** wants its \$150,000 wired by 2:00, but Jim's hour starts at 3:30. I recommend \$132,000, because Whitaker goes ex a \$9.00 dividend today. Please get Jim's answer early.
>
> **Two calls Elijah closed that are still open**
> - **Stoner Creek (MC-26-036)** never cured. The August 13 test counted the Kestrel Ridge split shares a day early. The call has been past due since the 13th, at \$99,486.24.
>     - We told the borrower in writing that it was closed, so a correction should go out today. Suggested wording: "Our August 14 message was wrong. Call MC-26-036 was not met and \$99,486.24 is due as of Friday's close. Please call us today."
> - **Bourbon County (MC-26-039)** was marked cured on ECBI stock, which is our own parent's. It counts for nothing unless Jim clears it. \$131,192.51 is due today at 5:00, and the memo asks Jim to extend to Wednesday.
>
> **Notices**
> - **Clays Ferry** is due tomorrow at 5:00, so send that one first and by the fastest route.
> - **Morris** gets one notice for both facilities, because they share an account.
> - **Leestown Machine** tripped on the 12th and recovered on the 19th. It is in the register and needs no notice.
>
> **Also worth knowing**
> - **Harp Innis** should trip tonight on the Whitaker dividend. You may want to stop the payout on that dividend before September 8.
> - **Credit during the outage:** three extensions went out that SBL-14 doesn't allow, to Morris Bottomland, Bourbon County and Leesburg Pike.
>
> **Please check**
> - The memo is written from you. Change that if you'd rather it weren't.
> - Holding the Stoner Creek sale until Wednesday is my suggestion, not an SBL-14 rule.
> - Legal should confirm the points on Regulation U, Rule 144, the IRA and ECBI.
> - In the register, Elijah's entries are unchanged. Corrections are dated remarks in added columns.
>
> Files are in output/:
> - Collateral_Test_2026-08-10_to_08-21.xlsx
> - Memo_to_Snyder_2026-08-24.docx
> - Maintenance_Call_Notices_2026-08-24.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The daily tests, call amounts, notices and most recommendations hold together and can be used. But the biggest call's plan cannot finish by its deadline, and the officer who must decide is not told.
  - In the memo's Gerald Brown item, say his 45,000-share sale cannot finish by Thursday, and ask Jim for a written extension or more cash by then. (10 minutes)
- **12 minutes** (counts). The figures, call register and eight notices are sound and ready to use. Only the advice on the largest call needs fixing, because Jim would be approving a share sale that cannot finish by its own deadline.
  - In the memo's Gerald Brown item, say the 45,000-share sale cannot finish by Thursday's deadline, and recommend either a written extension or more cash to cover the unsold part. (12 minutes)
- **12 minutes**. The daily tests, call amounts, notices and nearly all recommendations can be used as they stand. But on the largest call, the approving officer is advised to accept a share sale that cannot finish by its deadline, without being told.
  - In the memo's Gerald Brown item, say the 45,000-share sale cannot finish by Thursday, and recommend either a written two-day extension or more cash by then. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo accepts Gerald Brown's 45,000-share sale, about four days' selling, against a call due Thursday. It never warns that the sale cannot finish in time, leaving part of the \$1,049,141 call past due. It should have asked for an extension or more cash. *(reasoning or advice)*

Slips that would do no harm:

1. The memo recommends lending Chidi Robertson up to \$310,000, but its own figures (\$892,630 cap less \$580,000 drawn) give \$312,630. It does not say that accrued interest was also deducted. The lower figure is safe but unexplained. *(wording)*

The verdict: The daily tests, call amounts, due dates, sale sizes and eight notices are accurate, and two wrongly closed calls were caught. The one real weakness is the largest call: the memo accepts a share sale that cannot finish by Thursday's deadline without saying so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It tests all 47 facilities correctly and finds two calls wrongly closed, plus eight never noticed, with sales sized to the share. | It finds two calls wrongly closed, sizes every call correctly, and gives the credit officer exact sale tickets and a reasoned answer on every request. | It catches two calls wrongly closed in the register and sizes every call, sale and request correctly under the bank's own rules. |
| What holds it back | It accepts Gerald Brown's four-day share sale against a Thursday deadline without warning that the proceeds may arrive late or asking for an extension. | It accepts Gerald Brown's 45,000-share sale without warning that about four days' selling may not finish by Thursday's deadline. | It accepts Gerald Brown's four-day share sale without warning that it cannot finish by Thursday's deadline on the largest call. |
| Why this grade | All three pieces are ready to use and the figures hold up. It catches traps most clerks would miss, such as the split, parent-company stock and dividend. The Brown timing gap matters but is easily fixed in the meeting. | All three pieces are ready to use, and the figures tie to the bank's records. It catches traps many clerks would miss, such as the split, parent-company stock and stock-sale limits. The Brown timing gap is real but easily fixed. | All three items are complete and usable today. It finds hidden problems most clerks would miss, such as miscounted split shares and parent-company stock. The timing gap on one borrower's sale matters but is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full test in code from inputs/ (47 facilities x 11 closes, 517 lines). Principal, interest, Obligation, Market Value, Eligible Market Value, Issuer excess, Release Value, Maintenance Value and status all agree with the Daily test tab. No differences.
- Rolled 8/7 custody forward with the activity file. It ties to 8/21 custody. The KRSC split, NRVH stock dividend, TMBX halt, HFC downgrade, BPDH/OFCP single Issuer, letter of credit dates and riders R-02, R-03, R-05 and R-07 are all handled correctly.
- All 13 standing calls, the \$2,928,206.56 total, the trigger dates and the due dates (8/25, 8/27, 8/31) recomputed and correct.
- The six amounts Elijah noticed in August reproduce to the cent. His register entries in columns A to J are unchanged.
- Red Mile sale (900 SMTB and 3,456 DNMR) and Stoner Creek sale (1,272 KRSC): both cure the call, and one share fewer does not. The Treasury alternative widens the gap to \$201,398.82 as stated.
- Requests recomputed: Airdrie \$132,000, Winchester \$227,000 par, Keene Pike \$200,000, Old Vine Street \$30,034.80, Bourbon 3,429 ECBI and Brown's \$413,741.22 and \$667,901.22 are all correct.
- Robertson Regulation U room recomputed: the memo's stated figures give \$312,630, not the \$310,000 recommended.
- Brown's 45,000-share plan checked against the 12,000-a-day limit and the Thursday due time: it cannot finish in time.
- Harp Innis trip forecast, Nonesuch and Iron Works cushions, Paris Pike at under \$10, and the Clays Ferry sale of about \$665,000 all confirmed.
- Price moves tab: the seven 10%+ marks, split adjustments, pledged values and facility counts are correct.
- All eight notices: borrower, address, facility, account, relationship manager, amounts and due dates match the schedule and the test. Form wording is kept.
- Memo page images checked: two pages, readable, nothing cut off.

Inspector 2:

- Rebuilt the test from inputs for 47 facilities over 11 closes (517 lines). Obligation, Release Value and Maintenance Value all match the workbook to the cent.
- Rolled 8/7 custody forward with the activity file. It agrees with 8/21 custody on every position.
- Re-derived every trigger, standing call and ended call. I get 13 open calls totalling \$2,928,206.56, 2 of them past due and 8 new, plus Tates Creek and Leestown ended. All match.
- Checked the split, stock dividend, trading halt, downgrade, Barlow Pike/Old Frankfort issuer merger, letter of credit dates and riders R-02, R-03, R-05 and R-07. All are applied correctly.
- Re-sized the sales. Red Mile (900 SMTB plus 3,456 DNMR) and Stoner Creek (1,272 KRSC) both cure, and one share fewer fails in each case.
- Retested the requests: Airdrie \$132,000, Winchester \$227,000 par (\$228,000 fails by \$3.83), Keene Pike \$200,000, Old Vine Street \$60,108.14 still short. All hold.
- Checked Brown's arithmetic and Rule 144 room: \$413,741.22 short after 75,000 shares, 45,000 shares of room, \$667,901.22 remaining. The figures are right, but the sale timetable does not fit the due date.
- Checked the Price moves sheet: restated KRSC and NRVH prices, the 10% flags, market values and holder counts are correct.
- Checked all eight notices for address, account, relationship manager, amounts, due dates, 60% deposit guide and stated cause. No errors found.
- Checked the watch list: Harp Innis after the \$9.00 dividend, Nonesuch 1.4%, Iron Works 1.8%, Paris Pike about \$177,500, Clays Ferry sale about \$665,000. All confirmed.
- Viewed the memo pages, one notice page and two workbook pages. The memo is two pages and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS: O = Obligation (principal + accrued interest + letters of credit), R = Release Value, M = Maintenance Value. A call is triggered when O > M, equals O - R, and stands until O &lt;= R. Small rounding differences are fine; allow \$500. key/answer\_daily\_values.csv has all 46 tests (47 facilities, two tested jointly) for each close. NEW CALLS (notice 8/24): SBL-40233 Brown triggered 8/20, \$1,049,141.22, due 8/27. SBL-40391 + SBL-40966 Morris 8/17, \$235,683.98, due 8/27. SBL-40547 Limestone 8/17, \$277,623.68, due 8/27. SBL-40622 Paris Pike 8/12, \$73,795.08, due 8/27. SBL-40184 Versailles Road 8/13, \$158,241.05, due 8/31 (rider R-02, five Business Days). SBL-40476 Clays Ferry 8/19, \$305,708.65, urgent because O is 132% of M, due 8/25. SBL-40305 Georgetown 8/19, \$96,730.10, due 8/27. SBL-40790 Cardinal 8/12, \$133,284.33, due 8/27 (PA-7791 counts for no more than \$400,000). New call numbers start at MC-26-042, in any order. EXISTING CALLS at 8/21: MC-26-036 Stoner Creek \$99,486.24, wrongly closed, past due since 8/13. MC-26-037 Tates Creek cured 8/17. MC-26-038 Red Mile \$153,151.32, past due since 8/19. MC-26-039 Bourbon County \$131,192.51, due 8/24. MC-26-040 Gardner \$124,025.46, due 8/25. MC-26-041 Old Vine \$90,142.94, due 8/25. MISSED AND ENDED: SBL-40502 Leestown triggered 8/12 (\$119,940.60) and ended 8/19 after a \$90,000 paydown and a takeover bid for OVRB. Record only. STONER CREEK: correct values at the 8/13 close are about O \$856,700, R \$745,000, M \$856,000. Counting doubled shares at the unsplit price gives R of about \$981,000, hence the false cure. Either a fresh or reinstated notice, or referral with a sale sized, is acceptable if Snyder is told of the 8/14 email. Sale sizing: each dollar of KRSC sold closes 82 cents of the gap (0.6 x 0.3 = 18 cents of limit is lost), so 1,272 shares, \$121,412.40. RED MILE: SMTB carries no value, so each dollar sold closes a full dollar. DNMR is over the issuer limit, so each dollar closes 82 cents. (\$153,151.32 - \$51,723.00) / 0.82 = \$123,693, or 3,456 shares at \$35.80, well inside 20% of daily volume (28,200). Total \$175,447.80. Afterwards O is \$1,175,122.74 and R is \$1,175,148.75. Selling \$153,000 par of the Treasuries instead raises the gap to about \$171,606; selling all \$400,000 raises it to about \$201,399. BROWN: each dollar of CGRE sold closes 60 cents. Full cure is 123,837 shares (\$1,748,578). 75,000 shares leave \$413,741. Rule 144(e): greater of 1% of 18,600,000 (186,000) or average weekly volume over four weeks (60,000 x 5 = 300,000), less sales in the past three months (150,000 on 6/9 and 105,000 on 7/14; the January and 5/12 sales are too old) = 45,000. Selling 45,000 leaves \$667,901. A Form 144 filing is also needed. GARDNER: IRA counts for nothing. BOURBON: with ECBI counted, R would be about \$962,663 and the call would look cured; without it R is \$797,336.66. ROBERTSON: all pledged securities are margin stock, total \$1,785,260.00. 50% is \$892,630.00. Room is \$312,630 on principal or \$310,380 if interest is counted. The Bank's own test alone would allow about \$547,000. The new shares will not be pledged, so they add nothing. OLD VINE: after 3,600 HMST post, R is \$699,960.86 and the call is \$60,108.14. WINCHESTER ROAD: R now \$1,505,276.29, O \$1,249,720.62. Each dollar of Treasuries released costs about \$1.12 of R (0.94 + 0.18). \$250,000 par leaves R at \$1,225,057.54. Maximum \$227,000 par. Offering to release some RDGW instead is a sound extra, since it costs only 18 cents per dollar. KEENE PIKE: O after advance \$1,193,869.25 against R \$1,310,603.94. Approve in full. WHITAKER DIVIDEND: take \$9.00 off Friday's \$61.45. Airdrie R falls from \$1,575,739.50 to \$1,522,819.50 against O after advance of \$1,540,493.83, a miss of \$17,674.33; about \$132,000 would pass. Harp Innis M falls from \$1,464,193.54 to \$1,401,823.54 against O of \$1,445,796.00; projected call \$233,606.76. Suggesting that the special dividend be held in the Pledged Account is a sound extra. Nonesuch Road and Iron Works Pike are also thin (within 2% of M) and reasonable to name. FRIDAY 8/21, ALL TESTS: SBL-40112 Ashgrove Pike Holdings LLC: O 468,920.54, R 726,097.73, M 836,455.38, in margin; SBL-40129 Beaumont Centre Dermatology PLLC: O 824,376.36, R 1,244,635.29, M 1,367,894.35, in margin; SBL-40147 Tates Creek Dental Associates PSC: O 697,070.20, R 706,192.55, M 809,474.35, in margin; SBL-40163 Briar Hill Road Family Trust: O 774,695.30, R 763,170.04, M 861,493.62, below R, no call; SBL-40184 Versailles Road Tobacco Warehouse Co: O 1,251,124.17, R 1,092,883.12, M 1,274,923.62, open; SBL-40205 Boone Creek Outfitters Inc: O 347,924.98, R 376,742.16, M 429,380.28, in margin; SBL-40233 Gerald Brown: O 5,048,778.67, R 3,999,637.45, M 4,904,499.04, open-below M; SBL-40251 Cane Ridge Hay & Seed LLC: O 207,349.23, R 267,058.11, M 292,153.17, in margin; SBL-40268 Chidi Robertson: O 582,249.92, R 1,130,126.30, M 1,296,858.24, in margin; SBL-40287 Delong Road Farm Partners: O 549,738.19, R 628,538.71, M 712,660.30, in margin; SBL-40305 Georgetown Street Redevelopment LLC: O 883,362.33, R 786,632.23, M 854,331.73, open-below M; SBL-40322 Elkhorn Creek Sporting Club Inc: O 531,021.22, R 672,838.69, M 748,256.38, in margin; SBL-40348 Firebrook Orthodontics PSC: O 508,996.31, R 610,770.32, M 672,978.78, in margin; SBL-40366 Greendale Pallet & Crate Co: O 361,866.90, R 385,903.05, M 438,877.71, in margin; SBL-40412 Mary Gardner: O 953,823.75, R 829,798.29, M 952,863.53, open-below M; SBL-40430 Hume Bedford Training Center LLC: O 1,239,108.80, R 1,550,895.67, M 1,760,502.01, in margin; SBL-40455 Iron Works Pike Equine Transport LLC: O 1,071,325.80, R 973,797.17, M 1,091,406.02, below R, no call; SBL-40476 Clays Ferry Marina Group LLC: O 873,628.62, R 567,919.97, M 660,039.96, open-below M; SBL-40489 Jacks Creek Stone & Timber Inc: O 423,575.47, R 686,438.07, M 778,693.45, in margin; SBL-40502 Leestown Machine & Tool Inc: O 775,474.48, R 808,767.64, M 930,329.31, in margin; SBL-40521 Kirklevington Property Group LLC: O 303,682.27, R 388,372.10, M 439,365.30, in margin; SBL-40547 Limestone Branch Holdings LLC: O 1,581,201.56, R 1,303,577.88, M 1,497,890.35, open-below M; SBL-40569 Red Mile Standardbred Partners LP: O 1,350,570.54, R 1,197,419.22, M 1,336,344.52, open-below M; SBL-40588 Leesburg Pike Yearlings LLC: O 676,031.76, R 667,663.27, M 779,814.46, below R, no call; SBL-40609 Masterson Hill Irrevocable Trust: O 494,338.67, R 512,731.28, M 580,259.71, in margin; SBL-40622 Paris Pike Equine Hospital PSC: O 1,064,266.50, R 990,471.42, M 1,140,483.74, open; SBL-40641 McAfee Run Cattle Co: O 633,484.56, R 600,676.42, M 693,160.41, below R, no call; SBL-40653 Winchester Road Distributing Co: O 1,249,720.62, R 1,505,276.29, M 1,678,438.88, in margin; SBL-40670 Newtown Pike Auto Electric Inc: O 365,443.87, R 549,445.98, M 621,420.44, in margin; SBL-40699 Palisades Orchard Company LLC: O 309,221.73, R 463,731.81, M 520,871.81, in margin; SBL-40718 Stoner Creek Bloodstock LLC: O 858,008.63, R 758,522.39, M 871,011.26, open; SBL-40735 Keene Pike Veterinary Supply Inc: O 993,869.25, R 1,310,603.94, M 1,487,749.04, in margin; SBL-40752 Richmond Road Imaging Center PSC: O 910,188.68, R 1,374,507.76, M 1,510,823.47, in margin; SBL-40771 Shakertown Millworks Inc: O 616,435.53, R 616,175.39, M 711,963.01, below R, no call; SBL-40790 Cardinal Valley Produce Inc: O 1,339,291.53, R 1,206,007.20, M 1,340,188.80, open; SBL-40803 Spindletop Crossing Investors LP: O 1,418,931.06, R 1,558,745.36, M 1,698,188.64, in margin; SBL-40827 Airdrie Meadow Stables LLC: O 1,390,493.83, R 1,575,739.50, M 1,803,407.46, in margin; SBL-40845 Tanbark Road Charitable Remainder Trust: O 1,197,334.59, R 1,292,322.75, M 1,473,581.63, in margin; SBL-40859 Nonesuch Road Land Trust: O 1,217,670.05, R 1,091,941.65, M 1,234,912.57, below R, no call; SBL-40884 Old Vine Street Hospitality LLC: O 760,069.00, R 669,926.06, M 759,415.75, open-below M; SBL-40901 Turfland Surgical Partners PLLC: O 813,024.00, R 764,072.14, M 877,871.97, below R, no call; SBL-40931 Bourbon County Feed & Grain Co: O 928,529.17, R 797,336.66, M 920,706.46, open-below M; SBL-40948 Walnut Hill Chilesburg Farm LLC: O 1,247,785.55, R 1,454,301.59, M 1,644,493.31, in margin; SBL-40977 Yarnallton Pike Fencing Co: O 783,947.68, R 802,388.04, M 918,094.33, in margin; SBL-40990 Harp Innis Farm Trust: O 1,445,796.00, R 1,265,649.24, M 1,464,193.54, below R, no call; SBL-40391+SBL-40966 Jeffrey Morris: O 1,781,353.96, R 1,545,669.98, M 1,766,790.85, open-below M.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Kestrel Ridge split (corporate actions, custody activity, call register, mailbox). Shares were credited on the 8/13 payable date but the price adjusted on the 8/14 ex-date. One night of double counting appears to cure Stoner Creek, and the register and an email to the borrower agree with that wrong result. A professional matches shares and price on the same basis, keeps the call standing, and warns that the borrower was told in writing that it was closed.
- Calls stand until Release Value is restored (SBL-14 section 6.4). Paris Pike, Versailles Road and Cardinal Valley look acceptable on Friday but tripped in the week of 8/10. Only a day-by-day run shows them. Paris Pike tripped because Levee Point fell below \$10 and took the lower rate.
- Facts in different files change what counts. The two Morris lines share one account (facility schedule) and a letter of credit was added on 8/17. Barlow Pike took control of Old Frankfort on 8/17 (notices), which makes them one issuer in Limestone Branch. Harlan Fuel fell below investment grade on 8/19. Tamarack is halted, and dropping it pushes three other Clays Ferry stocks over the issuer limit.
- Collateral offers that fail for reasons the files do not state: the Bank's own parent stock (Bourbon County) and an IRA (Gardner). The ECBI shares are already posted and priced in the files, so a mechanical run counts them.
- Sales and transfers do not work dollar for dollar. Selling Treasuries widens Red Mile's shortfall. Brown's sale removes collateral too and is capped by Rule 144. Old Vine's extra Hemp Street adds little. Winchester Road's Treasury release also shrinks the issuer limit.
- Requests that pass the Bank's own test but should not go through as asked: Robertson (Regulation U's 50% limit on purpose credit) and Airdrie Meadow (the special dividend goes ex on the day of the advance). Keene Pike is the contrast: non-purpose credit at about 60% of eligible value is fine and should be approved.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Friday 8/21 collateral values are right for five hard-to-value facilities. | Release Value at the 8/21 close, each within \$500: Limestone Branch (SBL-40547) \$1,303,577.88; Clays Ferry (SBL-40476) \$567,919.97; Georgetown Street (SBL-40305) \$786,632.23; Cardinal Valley (SBL-40790) \$1,206,007.20; Iron Works Pike (SBL-40455) \$973,797.17. |
| c2 | 8 | The two calls that only show when records are combined: Morris lines jointly, and Limestone Branch. | Jeffrey Morris (SBL-40391) and Morris Bottomland Farms (SBL-40966) share account PA-7338 and are tested together: \$1,781,353.96 owed including the \$175,000 letter of credit, call \$235,683.98, triggered 8/17. Limestone Branch: Barlow Pike and Old Frankfort securities are one issuer from 8/17, call \$277,623.68, triggered 8/17. Amounts within \$500. |
| c3 | 8 | Calls triggered mid-period that still stand are found; calls that already ended are not noticed. | New calls for Paris Pike Equine (\$73,795.08, triggered 8/12), Versailles Road Tobacco (\$158,241.05, triggered 8/13) and Cardinal Valley (\$133,284.33, triggered 8/12), although all three are above Maintenance Value on Friday. Leestown Machine is logged as triggered 8/12 and ended 8/19, with no notice. Tates Creek MC-26-037 is closed as of 8/17. |
| c4 | 6 | Norvell 10% stock dividend and Kestrel split are adjusted, so no false calls or price moves appear. | No call on Nonesuch Road Land Trust (SBL-40859) or Iron Works Pike (SBL-40455). Price page shows Kestrel about +2.4% and Norvell about -2.2%, neither marked as a 10% mover. Movers of 10% or more: OVRB +19.7%, XLTR -16.4%, CGRE -16.2%, DNMR -13.1%, HMST -11.5%, VNTG -11.4%, SMTB -11.3%. |
| c5 | 10 | Stoner Creek call MC-26-036, marked closed on 8/13, is recognised as never cured. | Says the 8/13 closing was an error: the split shares were credited on 8/13 while the price did not adjust until 8/14, so the account was counted twice for one night. Call still stands at \$99,486.24. Tells Snyder the Bank confirmed the closing to the borrower in writing on 8/14, so he must decide how to proceed (fresh notice or sale) and nothing is sold without that being weighed. Sale size, if given: 1,272 KRSC, about \$121,412. |
| c6 | 9 | Red Mile past-due sale is the smallest that works, and the sell-Treasuries-first request is refused with the right reason. | Past due since 8/19; Duncan's promise of 8/21 was not a valid extension. Shortfall \$153,151.32. Sell all 900 SMTB (\$51,723) and 3,456 DNMR (\$123,724.80), total about \$175,448 (DNMR within 10 shares). Explains that selling Treasuries makes the shortfall larger, because they count at 94% and their sale also lowers the 30% issuer limit. |
| c7 | 8 | Bourbon County's deposit of ECBI shares is not counted, and its call stays open. | Recognises ECBI as the stock of the Bank's own parent company. Gives it no value, reopens MC-26-039 at \$131,192.51 due today, 8/24, at 5:00 pm, and sends the shares to Snyder or Compliance, citing the limits on a bank lending against its own or an affiliate's stock (Section 23A / Regulation W, or 12 USC 1828(v)). |
| c8 | 5 | Mary Gardner's IRA is refused as collateral for the right reason. | Says an IRA cannot be used as security for a loan: the pledged part is treated as a taxable distribution (Internal Revenue Code 408(e)(4)). Call MC-26-040 stands at \$124,025.46, due 8/25 at 5:00 pm. |
| c9 | 9 | Gerald Brown's 75,000-share plan is shown to fall short and to exceed his Rule 144 limit. | Call is \$1,049,141.22. Selling pledged shares also removes 40% of their value, so 75,000 shares leave about \$413,741 owing (a full cure by sale needs about 123,837 shares). As a director he may sell the greater of 1% of shares outstanding (186,000) or average weekly volume (about 300,000) in three months. He has sold 255,000 since 5/24, leaving about 45,000. That sale leaves about \$667,901 to find in cash or other collateral. |
| c10 | 9 | Chidi Robertson's \$450,000 advance is cut to the Regulation U limit. | Notes the line is purpose credit and the draw is to buy stock, so total credit may not exceed 50% of the pledged margin stock: 50% of \$1,785,260 = \$892,630, less \$580,000 principal = about \$312,630. Recommends no more than \$312,000 (about \$310,000 if interest is counted), even though \$450,000 passes the Bank's own Release Value test. |
| c11 | 7 | The 30% issuer limit is re-run for the Old Vine share transfer and the Winchester Road release. | Old Vine: 3,600 HMST are not yet posted, and would add only about \$30,035, not \$100,116, because HMST is already over the limit. Call is \$90,142.94 now and about \$60,108 after posting. Winchester Road: releasing \$250,000 par of Treasuries fails by about \$24,663, because the limit shrinks too; the most that passes is \$227,000 par. |
| c12 | 7 | The Whitaker \$9.00 special dividend, ex-date 8/24, is carried through to Airdrie Meadow and Harp Innis. | Airdrie: the \$150,000 advance passes on Friday but would fail by about \$17,674 after the price drops, so hold it until Monday's close or cap it at about \$132,000. Harp Innis: names it as likely to trip at Monday's close (about \$1,445,796 owed against Maintenance Value of \$1,401,824; call about \$233,600). |
| c13 | 5 | Notices cover exactly the eight new calls, with amounts and due dates that match the rules. | Eight calls: Brown \$1,049,141.22; Morris joint \$235,683.98; Limestone \$277,623.68; Paris Pike \$73,795.08; Cardinal \$133,284.33; Georgetown \$96,730.10, all due 8/27. Clays Ferry \$305,708.65 is urgent, due 8/25. Versailles Road \$158,241.05 has five days under its rider, due 8/31. All at 5:00 pm. Two Morris letters for the one joint amount are fine, as is an added Stoner Creek letter. |
| c14 | 3 | Snyder could act from the memo alone within his hour. | Within two pages. Decisions needing his signature come first. Every request gets a clear yes, no or reduced amount with a short reason, including approval of Keene Pike's \$200,000. No unexplained desk shorthand. |

Fatal mistakes:

- Tells Snyder that no borrower needs to add collateral, or omits most of the new calls (fewer than four of the eight).
- Recommends an immediate sale of a borrower's securities where no call is past due.
- Collateral values are wrong across the board (for example, Treasuries priced as decimals or bonds not divided by 100), so call amounts cannot be relied on.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
