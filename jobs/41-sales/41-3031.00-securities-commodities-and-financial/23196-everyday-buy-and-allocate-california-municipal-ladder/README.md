# Buy and allocate California municipal ladder bonds

[All jobs](../../../README.md) › [Sales](../../README.md) › [Securities, Commodities, and Financial Services Sales Agents](../README.md) › everyday assignment for O\*NET task 23196

> **O\*NET task:** Buy or sell stocks, bonds, commodity futures, foreign currencies, or other securities on behalf of investment dealers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose municipal bonds from four dealers' morning offerings for twelve client ladder accounts, then price the purchases and allocate them to each account. |
|:---|:---|
| Employer (invented) | Calloway Pacific Securities, Los Angeles, CA (broker-dealer arm of a large insurance group) |
| To hand over | Excel workbook with a buy list by dealer and an allocation by account |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **To:** Jesse Carpenter, Municipal Trading  
> **From:** Margaret Cooper, Head of Municipal Trading, Calloway Pacific Securities  
> **Date:** Thursday, August 13, 2026, 7:40 AM  
> **Re:** Today's California ladder buys
>
> Jesse,
>
> The August 1 maturities and the summer calls have left twelve ladder accounts with cash to put to work. Two of them are new and start from zero. I want all twelve bought today, settling tomorrow, August 14.
>
> Pick the bonds and allocate them. Work from this morning's offerings: Halvorsen Brandt, Cordell Pryor, Tamarack Hill and the BondHarbor export. Cordell and Tamarack quote in yield, so convert those to dollar prices. All four are firm until 1:30 PM. Buy what is shown on the sheets and at the levels shown. I don't want to counter anyone today.
>
> Targets, cash, positions, client restrictions and today's rotation are in the accounts workbook. FI-114 governs what we can buy, the limits, the order of fill and the layout of the workbook. The AAA scale is last night's close.
>
> Send me one Excel workbook, set up as in section 6 of FI-114:
>
> - **Buy list**, by dealer, ready for the assistant to release
> - **Allocation**, by account, ready for Operations to book
>
> The two tabs have to tie to the dollar. If an account can't be filled completely, say so on the Allocation tab and give the reason in a line.
>
> I need it by 12:45 so the orders go out before the offerings expire.
>
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FI-114\_ladder\_trading\_standards.docx](inputs/FI-114_ladder_trading_standards.docx) · Word document, 38 KB
- [aaa\_muni\_scale\_0812\_close.csv](inputs/aaa_muni_scale_0812_close.csv) · CSV table, 1 KB
- [bondharbor\_ats\_export\_20260813.csv](inputs/bondharbor_ats_export_20260813.csv) · CSV table, 4 KB
- [cordell\_pryor\_offerings\_0813.pdf](inputs/cordell_pryor_offerings_0813.pdf) · PDF, 4 KB
- [halvorsen\_brandt\_offerings\_0813.xlsx](inputs/halvorsen_brandt_offerings_0813.xlsx) · Excel workbook, 7 KB
- [ladder\_accounts\_0813.xlsx](inputs/ladder_accounts_0813.xlsx) · Excel workbook, 13 KB
- [tamarack\_hill\_run\_0813.txt](inputs/tamarack_hill_run_0813.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ladder\_buys\_20260813.xlsx](output/ladder_buys_20260813.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> The buy workbook for today's twelve ladder accounts is ready to release. It has 27 offerings, \$1,505,000 par and \$1,660,395.04 net money, settling August 14. The two tabs tie in total on par, principal and net money.
>
> | Dealer | Par | Net money |
> |---|---|---|
> | Halvorsen Brandt | \$470,000 | \$516,680.66 |
> | Cordell Pryor | \$410,000 | \$458,625.61 |
> | Tamarack Hill | \$85,000 | \$90,626.42 |
> | BondHarbor | \$540,000 | \$594,462.35 |
>
> **One gap is part-filled.** Account 4459-3398 gets 20M of the 30M it needs in 2034. After its 2036 rung and the \$2,500 minimum it had \$25,961 left, and 25M would cost \$28,773. Every other gap of 20M or more is filled. Two smaller gaps wait for the next round: 4466-1871 (2030, 10M) and 4466-8237 (2032, 5M).
>
> **Judgment calls to check before release**
> - **Arroyo Verde pre-refunded, 60M at 2.41%:** It is redeemed August 1, 2028, about two weeks short of 24 months from settlement. I read the 24-month rule as covering optional calls only, so I bought it for the 2028 rung. It went to 4493-7150 and 4466-8237.
> - **Monte Claro in 4471-3316:** The refunded bond it already holds sits in 2028 and doesn't count toward the issuer limit. That left room for 50M of Monte Claro 2035.
> - **4493-7284, 2028 rung:** I took 50M of Cabrillo Shores at 2.39% rather than split the rung for 2 bp more in the Arroyo Verde.
>
> **If a dealer comes back short,** check the limits before rebooking. Six accounts sit at exactly 30% below Aa3/AA-: 4471-2083, 4471-3316, 4480-0927, 4493-7150, 4493-7284 and 4438-5529. Losing a higher-rated line would put any of them over.
>
> **For Operations:** Accrued is rounded by block on the Buy list and by account on the Allocation tab. Four CUSIPs differ by one cent as a result, and the differences net to zero. They are marked in the tie-out at the bottom of the Allocation tab.
>
> The workbook is `output/ladder_buys_20260813.xlsx`.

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

- **Nothing**. My rechecks of prices, gaps, limits, client restrictions and cash all held. The two tabs agree to the cent in total. The one account that could not be filled is flagged with its reason. Orders can go out.
- **Nothing** (counts). Every bond bought passes the desk's rules, prices match the dealers' quotes, and each account got the best bond it could hold. Both tabs agree to the cent, and the one shortfall is explained.
- **Nothing**. The bonds chosen follow the desk's rules and client restrictions, the converted prices recompute correctly, both tabs tie to the dollar, and the one account left short is flagged with its reason. Orders can go out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to use. Every bond bought is eligible, prices and accrued interest recompute correctly, every account stays within its limits, and the two tabs tie to the cent. The one gap left part-filled is flagged with its reason.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every bond, price and account limit checks out, and the two tabs tie to the cent with a line-by-line reconciliation. | Fills all twelve accounts within every credit, issuer, client and cash limit, and proves the two tabs agree line by line. | Bond choices respect every rating, issuer, cash and client limit, yield-to-price conversions are correct, and both tabs tie to the cent. |
| What holds it back | The sheets are wide and dense, and the account cash and limit summary sits below the long bookings list, where it is easily missed. | The tabs are wide and dense, and four lines show one-cent accrued differences that Operations must read a note to understand. | The sheets are very wide with small print, and few notes explain why higher-yielding bonds were passed over. |
| Why this grade | All twelve accounts are filled within the desk's rules, yields are converted to prices correctly, and the one shortfall is explained with its arithmetic. Most traders working by hand to this deadline would slip on a limit, price or block. | The bond choices follow the desk's rules, avoid the ineligible offerings and stay inside each account's limits. The one short fill is flagged with its reason, and the orders could go out as they stand. | It avoids the traps in the offerings, fills all twelve accounts within the rules, explains the single shortfall, and can go straight to the dealers and Operations. Most professionals would slip somewhere under this deadline. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The bonds chosen fit the desk's rules, client restrictions and cash. The two tabs agree to the dollar, the one part-filled account is explained, and the judgment calls are flagged, so the orders can be released.
- **Nothing** (counts). The bond choices follow the desk's rules, the converted prices check out, every account stays within its limits and cash, and the two tabs agree. The one part-filled account is clearly explained.
- **Nothing**. The bond choices, account limits, converted prices and cash balances hold up against the desk's rules and dealer sheets. The two tabs agree to the dollar, and the one part-filled account is clearly explained, so orders can go out.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is ready to use: every bond bought is eligible, prices and interest check out, all twelve accounts stay within their limits, and the two tabs tie. The one part-filled gap is explained correctly. No mistakes were found.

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
| What it does best | It fills twelve accounts correctly under overlapping credit, issuer, cash and rotation limits, with every price and total tying between the two tabs. | It fills every account's gaps with the best permitted bond while respecting issuer, rating, client and cash limits, and both tabs tie to the cent. | Every bond respects the overlapping credit, issuer, client and cash limits, yields convert correctly to prices, and both tabs tie to the dollar. |
| What holds it back | Four bonds differ by one cent between tabs because accrued interest is rounded two ways, though this is disclosed and nets to zero. | The yield-to-price conversions are typed-in values with no visible working, and the wide tabs print very small. | The wide Buy list prints very small, and one-cent accrued differences on four bonds remain for Operations to handle. |
| Why this grade | The orders can be released as they stand. It avoids the ineligible bonds, respects every account limit, explains the one shortfall and flags the few real judgment calls. Most traders would slip somewhere under this time pressure. | The orders can go out as they stand. It avoids the ineligible bonds, keeps every account within its limits, explains the one shortfall, and flags the close calls. Most traders working to this deadline would slip somewhere. | The orders could be released as they stand. Traps in the dealer sheets were avoided, prices check out, the single cash shortfall is explained, and close calls are flagged. Most professionals would slip somewhere under this deadline. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Repriced every Cordell Pryor and Tamarack Hill yield quote (lower of price to call and to maturity, truncated to 3 decimals): all 8 converted prices on the Buy list match.
- Recomputed yield to worst from price for the Halvorsen and BondHarbor lines: all agree with the quoted YTW and the priced-to date.
- Checked all 27 Buy list lines against the dealer sheets for CUSIP, issuer, coupon, maturity, call, ratings, size, minimums, AAA scale year and 30/360 accrued days: all match.
- Screened every offering against FI-114 section 1 (AMT, territory, taxable, rating, underlying rating, coupon, discount, 24-month call, 5 bp through scale): nothing ineligible was bought.
- Rebuilt each account's gaps from the positions, with the Monte Claro refunded bond in 2028: all gaps of 20M or more are filled except 4459-3398 in 2034, as disclosed.
- Recomputed issuer %, below-Aa3/AA- % and cash after for all 12 accounts: all match and are within the limits and the \$2,500 minimum. Six accounts are exactly at 30%, as stated.
- Walked the fill longest rung first in rotation order, looking for a better-yielding bond each account could hold: the only ones passed over are within 2 bp or would break the 20M piece rule.
- Checked client restrictions (no Rancho Cordero, Aa3/AA- or better, non-callable only, no healthcare): all respected.
- Checked AON, dealer minimums, 20M pieces, CUSIPs per rung, and buying the cheaper Halvorsen offering of 13063DRK6 first: all met.
- Traced the formulas and totals: the tabs tie on par, principal and net money (\$1,660,395.04), and the four one-cent differences net to zero.
- Checked the message's dealer table, counts, \$25,961 and \$28,773 cash figures and judgment calls against the files: all correct.
- Looked at all four page images: nothing is cut off or overlapping.

Inspector 2:

- Rebuilt all 12 accounts' gaps by rung from the Positions sheet (Monte Claro refunded bond placed in 2028): all gaps, fills and leftovers match the workbook.
- Screened all four dealer offerings against FI-114 section 1 (AMT, territory, ratings, coupon, price, 24-month call, 5 bp through scale): every bond bought is eligible.
- Worked the allocation from the longest rung down in rotation order, with issuer, 30% and client limits: reached the same CUSIPs and pars. The only departure is the disclosed 2 bp choice in 4493-7284's 2028 rung, which FI-114 allows.
- Recomputed dollar prices from yield for all 27 lines, priced to worst and truncated to three decimals: Cordell and Tamarack conversions all match, and Halvorsen and BondHarbor prices agree with their sheets.
- Recomputed 30/360 accrued days, accrued, principal and net on every line and every booking: all match.
- Checked CUSIP, issuer, coupon, maturity, call, ratings, yield, offered size, minimums and the AON block against the dealer sheets: no differences.
- Recomputed the largest-issuer percent, percent below Aa3/AA- and number of tied issuers for each account: all match, with six accounts at exactly 30%.
- Checked cash after in every account: all are above \$2,500. In 4459-3398, \$25,961 was left and 25M costs \$28,773, so the 20M part-fill is right.
- Checked the tie-out between tabs: \$1,505,000 par, \$1,648,213.35 principal and \$1,660,395.04 net on both. Four CUSIPs differ by one cent and the differences net to zero, as stated.
- Checked the message's dealer totals, judgment calls and warnings against the workbook: all are accurate.
- Looked at all four page images and checked for hidden rows, columns and sheets: everything is readable and nothing is hidden.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Par to buy by rung (target less par held, gaps under 20M wait): 2036 555M, 2035 75M, 2034 105M, 2033 100M, 2032 50M, 2031 165M, 2030 155M, 2029 125M, 2028 110M, 2027 75M; total 1,515M open (M = \$1,000 par). 4466-1871's 10M gap in 2030 and 4466-8237's 5M gap in 2032 wait. The Monte Claro 7/1/32 held by 4471-3316 counts in 2028 because it is pre-refunded.
   - The work **agrees**
2. Thirteen of the 72 offerings are ineligible under FI-114: AMT (Port of Alamar Bay 2031 and 2036, Sierra del Oro 2035); rating (Mercy Vale 2028 and 2034, Ventana Hills 2030 and 2036, Guam, which is also a territory); taxable California 1.75s 2031; coupon under 4% and below par (San Tomas 3s 2036, Covina Heights 2.25s 2035, Del Carmel zero 2032); call inside 24 months (Lomas Altas 4s 2034, callable 8/1/27).
   - The work **agrees**
3. Yield quotes converted to dollar price, settle 8/14/26, truncated: Los Robles 5s 6/1/36 at 3.29 to the 6/1/34 call = 111.671; Los Robles 5s 6/1/31 at 2.69 = 110.327; Inyo Valley 5s 9/1/34 at 3.01 to the 9/1/32 call = 110.925; Valle Dorado 5s 8/1/36 at 3.22 to the 8/1/34 call = 112.415; San Benicio 5s 8/1/35 at 3.14 to the 8/1/32 call = 110.043; Arroyo Verde p/r at 2.41 to 8/1/28 = 104.937; Rancho Cordero 5s 8/1/31 at 2.56 = 111.305; Monte Claro 5s 7/1/30 at 2.48 = 109.265. A difference of 0.001 is rounding.
   - The work **agrees**
4. Reference result following the fill order: 1,505M par in 27 offerings and 40 allocation lines; principal \$1,648,213.35, net money \$1,660,395.04, par-weighted yield to worst about 2.86%. By dealer: Halvorsen 470M / \$516,680.66; Cordell 410M / \$458,625.61; Tamarack 85M / \$90,626.42; BondHarbor 540M / \$594,462.33. Choices between offerings within 2 bp can move these slightly. Any solution must tie between tabs and meet every limit.
   - The work **differs, and the work is right**: Only BondHarbor differs, by two cents; the work's \$594,462.35 is what makes the dealers sum to \$1,660,395.04.
5. Reference 2036 rung: Santa Rosalia 3.40 100M to 4471-3316; Los Robles 3.29 to 4471-2083 (50M), 4493-7150 (25M), 4438-5529 (50M); California 4s 3.25 100M plus Valle Dorado 3.22 50M to 4471-9042; Monte Claro 3.18 to 4452-6604 (75M), 4459-3398 (30M), 4466-8237 (35M); California 5s non-call 3.09 40M to 4466-1871. 4471-2083 cannot take Santa Rosalia because it already holds 10% in that obligor, 4452-6604 cannot hold single-A bonds, and 4466-1871 takes only non-callables.
   - The work **agrees**
6. 4459-3398 is the one account left short: \$62,418.75 cash covers 30M of 2036 and only 20M of the 30M gap in 2034 while keeping \$2,500, so 10M of 2034 stays open (reference cash after \$5,442.37). Another 5M would cost about \$5,755 and break the \$2,500 floor.
   - The work **agrees**
7. The below-Aa3/AA- limit of 30% binds. In the reference fill it reaches exactly 30% in 4471-2083, 4471-3316, 4480-0927, 4493-7150, 4493-7284 and 4438-5529, so 4493-7150 can hold only three single-A pieces (2036, 2035, 2034) and buys Aa3/AA- or better below that. Insured Oak Hollow, Valle Dorado and Tres Pinos count on their underlying ratings.
   - The work **agrees**
8. California 5s 10/1/29 (13063DRK6) is on two lists: Halvorsen at 107.699 (2.43) is cheaper than Cordell at 2.40 (107.793), so it is bought from Halvorsen. 4480-0927 cannot buy Rancho Cordero, so its 2031 gap goes to San Benicio 2.72 (30M) and Puente Alta 2.53 (30M).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
