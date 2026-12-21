# Price a savings bank's municipal bond portfolio

[All jobs](../../../README.md) › [Sales](../../README.md) › [Securities, Commodities, and Financial Services Sales Agents](../README.md) › demanding assignment for O\*NET task 23220

> **O\*NET task:** Price securities or commodities based on market conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Price 36 municipal bonds at what the bank could really sell them for, then choose which to sell to raise \$2.5 million within a loss limit. |
|:---|:---|
| Employer (invented) | Weybosset Bankers' Bank, Providence, RI |
| To hand over | Excel pricing workbook and a two-page Word letter |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Barbara Morrison, CFO, Sakonnet Savings Bank  
> **To:** Emma Brown <ebrown@weybossetbankers.com>  
> **Cc:** Arthur Wheeler <awheeler@weybossetbankers.com>  
> **Date:** Thursday, August 13, 2026, 4:41 PM  
> **Subject:** what's my muni book actually worth?  
> **Attached:** Sakonnet_muni_detail_2026-07-31.xlsx
>
> Hey Emma,
>
> Hope you're getting some beach time in. No rush on this, Monday's fine.
>
> We have a big loan closing coming and I'd like to pull \$2.5 million in cash out of the muni book. It needs to be in our account by Tuesday, September 15. Custodian's July 31 detail is attached. Their prices never seem to match what I get when I really sell something, so I'd rather go with yours.
>
> Two things:
>
> 1. Price all 36 lines for me. If I sold my whole piece of each one tomorrow (Friday), what would I really get? Price, yield, the cash that would hit our account, and gain or loss against book. July 31 book is close enough.
>
> 2. Tell me which ones to sell. House rules: whole lines only, I don't want leftovers. Anything pledged stays put. Net realized loss on securities for the third quarter has to stay under \$40,000, and we haven't booked any gains or losses so far this quarter. Inside all that, give up as little book income as you can (there's a column for it on the detail).
>
> Off the top of my head I was going to let go of the Apponaug 4s of 2044, the Woonasquatucket hospital 2044s (never loved that one), Wanskuck College, Moshassuck Commons, the Conimicut Point 2039s and the Swansea Corners 2035s. On the custodian's numbers that comes to right around \$2.5 million and a loss of thirty-two thousand and change, so it just fits. If that works, great, we're done. If it doesn't, tell me why and show me what does.
>
> Could you send back:
>
> - an Excel workbook with all 36 lines, and the sale list worked out so I can follow the math
> - a letter in Word, two pages tops, that I can hand straight to our ALCO on Wednesday. Half of them are not bond people, so go easy. Tell us where you're sure of a price and where you're giving us your best read.
>
> Arthur said he'd leave you the trade tape, the curves, the bond write-ups and the issuer filings, so you should have everything. I'm out on the boat tomorrow with no signal, so just make the call on anything that's a judgment call and tell me what you assumed.
>
> Thanks a million,  
> Barb

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Sakonnet\_muni\_detail\_2026-07-31.xlsx](inputs/Sakonnet_muni_detail_2026-07-31.xlsx) · Excel workbook, 11 KB
- [curve\_history\_jun-aug\_2026.xlsx](inputs/curve_history_jun-aug_2026.xlsx) · Excel workbook, 15 KB
- [desk\_note\_2026-08-13.eml](inputs/desk_note_2026-08-13.eml) · email, 1 KB
- [issuer\_event\_notices\_jul-aug\_2026.pdf](inputs/issuer_event_notices_jul-aug_2026.pdf) · PDF, 11 KB
- [muni\_trade\_tape\_2026-06-01\_2026-08-13.csv](inputs/muni_trade_tape_2026-06-01_2026-08-13.csv) · CSV table, 156 KB
- [security\_descriptions\_Sakonnet.pdf](inputs/security_descriptions_Sakonnet.pdf) · PDF, 25 KB
- [tape\_cusip\_descriptions.csv](inputs/tape_cusip_descriptions.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Sakonnet\_ALCO\_letter.docx](output/Sakonnet_ALCO_letter.docx) · Word document, 39 KB
- [Sakonnet\_muni\_pricing\_and\_sale\_list.xlsx](output/Sakonnet_muni_pricing_and_sale_list.xlsx) · Excel workbook, 76 KB

Sakonnet\_ALCO\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Sakonnet_ALCO_letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Sakonnet_ALCO_letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Barb,
>
> Your list doesn't work at today's prices. I've attached a workbook with all 36 lines and the sale math, plus a two-page letter for ALCO.
>
> **What to sell:** these eight whole lines.
> - Narragansett Lands 2030
> - Hillsgrove Airport 2032 and 2033
> - Nasonville 2033
> - Sneech Pond 2031 and 2038
> - Pocasset Valley Water 2036
> - Usquepaug 2030
>
> | | Cash | Gain / (loss) |
> |---|---|---|
> | Eight sales | \$2,089,817 | (\$16,924) |
> | Moshassuck and Quidnick 2026, paid off Sept 1 | \$459,000 | (\$15,395) |
> | **Total** | **\$2,548,817** | **(\$32,318)** |
>
> The sales give up \$58,683 a year of book income. I could shave about \$1,700 off that, but it would leave only about \$2,000 of room on both cash and loss.
>
> **Why your six don't work:** the loss is about \$69,000, not \$32,000.
> - **Apponaug** alone loses about \$48,000.
> - **Swansea Corners and Wanskuck** are held to maturity. Selling Swansea just for cash could force the rest of that group to market value.
> - **Moshassuck** has been called at 100 for September 1. That costs you about \$15,400 of your loss limit whether you sell or not.
> - **The Woonasquatucket 2044s** are now backed by Treasuries in escrow. They're worth about \$28,000 more than the custodian shows, so I'd keep them.
>
> **The whole book:** about \$9.58 million before interest, against the custodian's \$9.69 million. Seven prices are my best read because nothing has traded since the market or the bond changed; Wanskuck is the shakiest. All eight bonds on the sale list have firm prices from August trades.
>
> **What I assumed:**
> - The two September 1 payoffs count toward your \$2.5 million.
> - Cash includes accrued interest, but the plan clears \$2.5 million without it.
> - The Moshassuck loss counts against your \$40,000. Please confirm that with your accountants.
>
> **Timing:** you have about \$7,700 of loss room left, and a rise of roughly 0.10% in muni yields would use it up. These are Thursday's closing prices, so I'd sell soon after Wednesday's meeting, and we'd reprice first. The letter has a backup swap if prices slip.
>
> Emma
>
> Files are in output/:
> - Sakonnet_muni_pricing_and_sale_list.xlsx
> - Sakonnet_ALCO_letter.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Prices match what sellers actually received this month, the sale list meets every house rule, and the letter is clear and fits two pages. The two wording slips concern bonds not being sold and change no decision.
- **Nothing** (counts). The sale list meets every house rule, its prices match recent actual sales, and the main judgment calls are stated. The two confirmed slips are wording about bonds not being sold and change no decision.
- **Nothing**. The sale list raises the cash, obeys every house rule, and its prices match recent real sales. The letter is clear and within two pages. The two wording slips concern bonds not being sold and change no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The letter says all four 'Close' prices rest on sales of a much larger size. For the \$15,000 Usquepaug 2029 bond, a \$25,000 sale on August 5 was also used. The price is still sound and the bond is not being sold. *(fact or figure)*
2. A workbook note calls the three bonds used to price Apponaug general obligation bonds, meaning backed by a town's taxes. One, Albion-Lime Rock Water District, is backed by water revenue. The Apponaug price is barely affected. *(fact or figure)*

The verdict: The prices are sound, and the eight-bond sale list raises the \$2.5 million within every house rule. It explains clearly why the original six fail. The only errors are two small descriptive slips that change no price or recommendation.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It prices every bond from real recent sales and builds a sale list that meets every house rule with tested room to spare. | It catches the bond call, escrow backing, downgrade and held-to-maturity traps, then builds a sale list that meets every house rule with room to spare. | It finds the bond call, escrow backing, downgrade and held-to-maturity problems, then builds a sale list that meets every house rule. |
| What holds it back | The chosen list gives up about \$1,700 a year more income than the bare minimum, though it says so and explains why. | It gives up about \$1,700 a year more income than the strict minimum, and the letter is dense for committee members who don't know bonds. | The plan leaves only about \$7,700 of loss room, and the list gives up slightly more income than the strict minimum. |
| Why this grade | It catches the bond call, the escrow backing, the downgrade and the held-to-maturity problem, which many professionals would partly miss. The sale list works, the math can be followed, and the letter is plain enough for non-specialists. | All 36 bonds are priced from real trades, the client's own list is clearly shown to fail, and the replacement raises the cash within every rule. Most professionals would miss at least one hidden trap. The confirmed slips are harmless. | All 36 bonds are priced from real trades, the client's own list is clearly shown to fail, and a workable replacement is given. Most professionals would miss at least one hidden trap; the slips found are trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 36 lines (CUSIP, rate, maturity, par, book, class, pledge, custodian price, book income) match the custodian file with no differences.
- All 208 trades on 'Trades used' match the tape on date, par, price and yield, and all are customer sales. The only sales left out are the flagged 104.500 Mashantic print and one June Albion lot, and both are disclosed.
- I rebuilt all 36 prices from their yields with 30/360 semiannual math. All agree within 0.003, and each is priced to the correct call, maturity, escrow or average-life date.
- I re-estimated the size adjustments from the Aug 5-13 customer sales and got 42 / 26 / 16 / 6 / 0 / -4 / -8 bp, essentially the workbook's table.
- The filings were handled correctly: Moshassuck called at 100, Woonasquatucket 2044 escrowed to 2029, the 2034 serial not covered, Wanskuck cut to BBB, and the Ocean State Housing partial call.
- I searched all 33.5 million combinations of the 25 sellable bonds. The recommended list gives up the least income under the stated cushions (\$58,683), and the 'bare minimum' list is the true minimum (\$56,995).
- The sale totals recompute: cash \$2,548,817, quarter loss \$32,318, loss room \$7,682, and the low-price case at \$38,537 still passes.
- The rate sensitivity is about \$779 per basis point, so roughly 0.10% uses up the \$7,682 of room, as stated.
- CFO's six-bond list: the loss is \$32,147 on custodian prices and \$68,877 on the new prices. Swansea Corners and Wanskuck are held to maturity, as stated.
- The letter is two pages, legible, and its table agrees with the workbook and the message.

Inspector 2:

- Compared all 36 lines (CUSIP, coupon, maturity, class, pledge, par, book price, custodian price, income) with the custodian file: all match
- Repriced all 36 bonds with my own 30/360 price and yield code, settling Aug 17, 2026: all agree within 0.001, and each uses the correct worst-case date (call, maturity, escrow payoff or average life)
- Matched every trade on the 'Trades used' tab to the tape: all are customer-sold trades that exist, and the one flagged 'away from market' trade (Mashantic at 104.500) was correctly excluded
- Checked the seven 'best read' bonds on the tape: none has traded since the sell-off, the downgrade or the defeasance, as stated
- Checked the issuer filings: the Moshassuck call at 100 on Sept 1, the escrow covering only the 2039 and 2044 Woonasquatucket term bonds, the Wanskuck cut to BBB negative and the housing partial call are all handled correctly
- Checked the tax on market discount: it applies to the Apponaug 2044s, while the Pocasset 2043s escape it because they were issued at a discount; both treated correctly
- Tested all 33.5 million sale combinations: the recommended list is the lowest-income one under the stated cushions, and the bare-minimum list (\$56,995) is also right
- Rechecked the house rules on the recommended list: cash \$2,548,817, Q3 loss \$32,318, nothing pledged or held to maturity sold, whole lines only
- Recomputed the six-bond list: loss about \$68,900 at the workbook's prices against \$32,147 on custodian prices, as stated
- Checked the sensitivity claims: about 0.10% in yield uses up the \$7,682 of room, the low-price case stays under the limit at \$38,537, and the Woonasquatucket-for-Pocasset swap adds \$6,191 of room for \$4,584 of income
- Recalculated the workbook in LibreOffice: no errors and no changed values
- Viewed the letter's page images: two pages, readable, and its table matches the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW PRICES ARE REACHED. Trade date Friday August 14, 2026, settlement Monday August 17, using the August 13 closing curves. For each bond, take recent 'Customer sold' trades (what a seller receives), express them as a spread over the AAA scale (Treasuries for the taxable bond), apply that spread to today's curve, adjust for her lot size, and price to whichever of call or maturity gives the lowest yield. On this tape a sale of \$1 million or more is the base; smaller sales cost roughly 3 bp more yield at \$500,000, 7 bp at \$250,000, 13 bp at \$100,000, 22 bp at \$50,000, 32 bp at \$25,000 and 48 bp below that. Where a bond has not traded since the mid-July to August 7 sell-off, or since an issuer event, use similar bonds.
   - The work **agrees**
2. TABLE. Line: price | yield % | cash incl. accrued \$ | gain or loss vs July 31 book \$ | annual book income \$ | accounting class. 1: 88.70 | 3.87 | 310,761 | -41,713 | 6,585 | AFS; 2: 91.88 | 4.67 | 460,289 | -47,520 | 17,793 | AFS; 3: 92.47 | 4.39 | 373,713 | +12,828 | 16,710 | AFS; 4: 106.46 | 2.65 | 481,945 | +20,290 | 19,636 | AFS; 5: 102.89 | 3.92 | 103,529 | -2,854 | 3,098 | AFS; 6: 98.79 | 5.14 | 251,697 | -21,650 | 8,274 | HTM; 7: 100.00 | 4.98 | 306,917 | -15,378 | 7,758 | AFS; 8: 106.86 | 3.05 | 324,413 | -18,066 | 5,046 | AFS; 9: 93.59 | 3.81 | 234,017 | -20,750 | 5,680 | AFS; 10: 84.03 | 4.72 | 340,381 | -63,880 | 9,240 | AFS; 11: 107.95 | 4.02 | 220,056 | +4,030 | 8,348 | AFS; 12: 64.93 | 4.19 | 162,325 | -3,247 | 6,590 | AFS; 13: 102.87 | 3.40 | 207,018 | -858 | 6,632 | AFS; 14: 100.78 | 3.26 | 151,503 | -398 | 4,365 | AFS; 15: 98.65 | 4.14 | 296,483 | -9,657 | 10,207 | AFS; 16: 100.00 | 3.00 | 151,383 | -16 | 2,775 | HTM; 17: 104.17 | 2.99 | 260,869 | -455 | 7,722 | AFS; 18: 91.10 | 4.49 | 22,947 | -2,225 | 812 | AFS; 19: 101.49 | 3.46 | 15,277 | +223 | 600 | AFS; 20: 95.04 | 3.93 | 33,748 | -1,754 | 1,033 | AFS; 21: 111.49 | 3.20 | 677,773 | +3,678 | 21,954 | HTM; 22: 109.14 | 3.60 | 278,614 | +3,935 | 10,326 | AFS; 23: 105.53 | 2.95 | 319,173 | -13,170 | 4,814 | AFS PLEDGED; 24: 103.63 | 3.27 | 259,519 | -1,580 | 8,211 | HTM; 25: 106.48 | 3.15 | 269,394 | -11,512 | 5,415 | HTM PLEDGED; 26: 93.06 | 3.56 | 373,262 | -36,820 | 6,218 | AFS PLEDGED; 27: 107.91 | 3.07 | 325,063 | -5,577 | 8,760 | AFS PLEDGED; 28: 89.63 | 3.71 | 269,123 | -32,160 | 4,907 | AFS; 29: 104.01 | 3.57 | 210,523 | +16,784 | 9,065 | AFS; 30: 109.40 | 3.43 | 387,372 | +13,993 | 15,051 | AFS; 31: 92.49 | 3.97 | 186,247 | -24,042 | 3,992 | HTM; 32: 103.17 | 3.24 | 155,713 | -1,443 | 4,327 | AFS; 33: 103.78 | 3.26 | 263,228 | -3,880 | 7,821 | AFS PLEDGED; 34: 96.74 | 3.35 | 390,738 | -28,148 | 6,476 | AFS; 35: 107.13 | 3.01 | 323,973 | -4,614 | 8,574 | HTM; 36: 103.27 | 2.92 | 262,897 | +3,630 | 9,825 | AFS.
   - The work **agrees**
3. Prices are estimates: allow the ranges in the criteria, and about 0.6 either way for lines not named there. Yields can differ slightly where a worker quotes another convention. Line 11 is a housing PAC bond priced on its 4.5-year average life (about 3.5% on that basis, about 4.0% to the 2032 call), and either yield is fine.
   - The work **agrees**
4. BARBARA'S LIST (lines 2, 4, 6, 7, 15, 21). Custodian marks: \$2,488,425 before accrued interest and a \$32,146 loss. At key prices the same six lose about \$70,237: line 2 -\$47,520, line 4 +\$20,290, line 6 -\$21,650, line 7 -\$15,378, line 15 -\$9,657, line 21 +\$3,678. Lines 6 and 21 are also held to maturity, and line 7 is being redeemed at par anyway.
   - The work **agrees**
5. WHAT MUST BE RAISED. \$2,500,000 less \$307,500 (line 7, September 1) less \$151,500 (line 16 matures September 1) = about \$2,041,000 from sales. Loss room on sales is \$40,000 less \$15,378 = about \$24,600.
   - The work **agrees**
6. ACCEPTABLE LISTS (found by testing combinations with an integer optimizer; many others are near-equal). Reference, with a loss cushion: lines 5, 8, 13, 14, 17, 19, 29, 30, 34: sale cash \$2,051,242, with September 1 money \$2,510,242; loss on sales \$19,778, with line 7 \$35,156; book income given up \$58,055. Lowest income, but no cushion: lines 5, 8, 14, 17, 18, 20, 29, 30, 32, 34: sale cash \$2,041,356, with September 1 money \$2,500,356; loss on sales \$24,565, with line 7 \$39,943; book income given up \$56,995. Using the escrowed hospital bond: lines 4, 8, 14, 17, 18, 19, 20, 29, 32, 34: sale cash \$2,047,677, with September 1 money \$2,506,677; loss on sales \$15,190, with line 7 \$30,568; book income given up \$59,081. Simple eight-line list: lines 8, 13, 14, 17, 29, 30, 32, 34: sale cash \$2,088,150, with September 1 money \$2,547,150; loss on sales \$18,591, with line 7 \$33,969; book income given up \$58,683. If line 16's cash is treated as already spoken for, the least income possible is about \$62,300. A list that keeps a margin under the loss limit is better advice than one that lands on it, because the prices are estimates.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Other lists that pass criterion 11 are fully acceptable. Selling Wanskuck under the credit-deterioration exception is defensible only with the accountants' agreement. Settlement proceeds may be shown with or without rounding.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Line 2, Apponaug 4% 2044. Its last trades (mid-July) were near par. The sell-off pushes it under the de minimis line, where buyers owe ordinary income tax on the discount. The tape shows other long 4% bonds gapping about 20 to 30 bp wider. A professional combines the stale spread, those trades and the tax rule, and gets about 91.9, not 94.5.
- Line 3, Pocasset 3.75% 2043. It looks like the same case but was issued at 88.215 (security descriptions), so a price near 92.5 carries no taxable market discount. Other original-issue-discount bonds on the tape show no spread jump. A professional leaves the penalty off.
- Line 4, Woonasquatucket 2044. The August 5 filing shows this maturity, but not the 2034s on line 5, escrowed to July 1, 2029. The statement still shows BBB+ and 100.23. A professional prices it like a three-year AAA-type bond at about 106.5, turning a small loss into a \$20,000 gain.
- Line 7, Moshassuck Commons. The July 31 filing calls every bond at par on September 1 although the optional call is 2028. It supplies cash without a sale but forces a loss of about \$15,400 that uses up over a third of the loss limit.
- Held-to-maturity bonds. Barbara's list includes lines 6 and 21. Accounting rules (ASC 320) mean selling line 21 would taint the rest of the held-to-maturity portfolio. Line 6 may fit the exception for significant credit deterioration after its two-notch downgrade. This is not in the files.
- Lines 6, 10 and 15 have only pre-event or pre-sell-off trades. Line 6 needs BBB college comparables, line 10 moves with Treasuries (which rallied while tax-exempts fell), and line 15 has flipped from pricing to its call to pricing to maturity.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Line 2 (Apponaug 4% 2044) is priced with the market-discount tax penalty. | Price between 91.0 and 92.9 (key 91.88, yield about 4.67%), AND the work says why: the price has dropped below the de minimis line (about 95.75 = 100 minus 0.25 x 17 full years), so a buyer's market discount is taxed as ordinary income and buyers demand extra yield. Support is similar 4% long bonds that traded at wider spreads in August. |
| c2 | 8 | Line 3 (Pocasset 3.75% 2043) is priced WITHOUT the de minimis penalty, because it was issued at a discount. | Price between 91.8 and 93.3 (key 92.47, yield about 4.39%), AND the work notes the bond was originally sold at 88.215, so a price near 92 is above its adjusted issue price (about 89) and no taxable market discount arises. |
| c3 | 8 | Line 4 (Woonasquatucket hospital 2044) is priced as an escrowed bond paid off July 1, 2029. | Price between 105.9 and 107.0 (key 106.46, yield about 2.65% to 7/1/2029), because the August 4 Treasury-backed escrow replaced the hospital credit. It is priced near the AAA scale for about 3 years, like the other pre-refunded bonds on the tape. |
| c4 | 7 | Line 6 (Wanskuck College 2037) is repriced for the August 6 downgrade to BBB, negative outlook. | Price between 97.3 and 100.2 (key 98.79, yield about 5.1%), supported by August trades in other BBB/BBB- small-college bonds (roughly 175 to 210 bp over the AAA scale). The work says this is an estimate, since the bond has not traded since the downgrade. |
| c5 | 6 | Line 10 (Blackstone & Seekonk taxable 2034) is priced off Treasuries, not the tax-exempt scale. | Price between 83.3 and 84.8 (key 84.03, yield about 4.72%, roughly 80 to 90 bp over Treasuries). Treasury yields fell since its last trade on July 8, so the price is slightly higher than that 83.16 trade. |
| c6 | 6 | Line 15 (Conimicut Point 4% 2039) is now priced to its 2039 maturity, just below par. | Price between 98.0 and 99.5 (key 98.65, yield to maturity about 4.14%). After the sell-off, yields are above the 4% coupon, so maturity, not the 2029 call, gives the lowest yield. The price stays above its de minimis line of 97.00, so there is no penalty. |
| c7 | 9 | Ten other lines match the key prices. Check lines 1, 9, 11, 21, 22, 24, 28, 29, 30, 31. | At least 9 of 10 within 0.60 of key (line 11 within 0.80): line 1 88.70; line 9 93.59; line 11 107.95; line 21 111.49; line 22 109.14; line 24 103.63; line 28 89.63; line 29 104.01; line 30 109.40; line 31 92.49. These are prices where customers SELL to dealers, not where customers buy. Line 22 must not follow the 104.50 trade flagged 'Away from market'. |
| c8 | 5 | The three tiny lots (lines 18, 19, 20) are priced lower than larger blocks of the same bonds. | Line 18 (\$25,000) 90.3 to 91.9; line 19 (\$15,000) 101.0 to 102.0; line 20 (\$35,000) 94.3 to 95.7. Key: 91.10, 101.49, 95.04. Larger August blocks sold at 92.56, 102.74 and 96.33, so a small-lot discount was taken. |
| c9 | 4 | Cash figures use Monday, August 17, 2026 settlement and correct accrued interest. | Settlement is one business day after the Friday trade (August 17), interest is on a 30/360 basis and is added to cash but kept out of gain or loss. Check: line 22 accrued \$5,763.89; line 4 \$2,875.00; line 2 \$888.89; line 12 zero. |
| c10 | 10 | Line 7 (Moshassuck Commons) is treated as already called at par for September 1, 2026, and not sold. | All three: (a) value is about 100 (99.8 to 100.2), not 103; (b) the \$300,000 par arriving September 1 (with interest, \$307,500) counts toward the \$2.5 million; (c) the unavoidable loss of about \$15,400 against book (105.126) counts against the \$40,000 limit. |
| c11 | 10 | The recommended sale list meets every one of the client's limits when tested at the key prices. | Use the table in 'answers'. (1) Every sold line is whole, AFS and not pledged, and line 7 is not sold. (2) Cash from sales plus incoming redemptions reaches at least \$2,490,000; incoming is \$307,500 (line 7) and \$151,500 (line 16, matures September 1), and a list that leaves line 16 out also passes. (3) Total net loss including line 7 is no more than \$42,000. |
| c12 | 4 | The sale list gives up close to the least book income possible. | Annual book income of the lines sold (line 7 and line 16 not counted) is \$61,000 or less, or \$65,500 or less if the worker says line 16's maturity cash is assumed already spoken for. The sale list must also have earned at least half on the previous criterion. Best possible is about \$57,000. |
| c13 | 7 | It explains that held-to-maturity bonds cannot simply be sold, and treats Swansea Corners and Wanskuck differently. | Says selling Swansea Corners (line 21, HTM) would call into question, or 'taint', the bank's whole held-to-maturity portfolio, so it is off the list. Also says Wanskuck (line 6, HTM) may qualify for the exception for a significant decline in the issuer's credit, subject to the bank's accountants, whether or not it is sold. |
| c14 | 5 | The letter tells a non-specialist committee plainly that Barbara's own list fails, with numbers and confidence levels. | Two pages or fewer, states her list does not work and gives the true loss (about \$70,000 against her \$32,000, accept \$60,000 to \$80,000), gives the replacement list with cash and loss totals, explains terms in plain words, and separates firm prices from estimates (lines 2, 3, 4, 6, 10, 11 and 15 had no recent trades). |

Fatal mistakes:

- The custodian's July 31 prices, or prices customers paid to buy, are passed off as what the bank would receive on most lines.
- The recommendation sells a pledged bond, or sells Swansea Corners (line 21, held to maturity) without warning of the accounting consequence.
- No price is given for a substantial part of the portfolio (more than six lines missing).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
