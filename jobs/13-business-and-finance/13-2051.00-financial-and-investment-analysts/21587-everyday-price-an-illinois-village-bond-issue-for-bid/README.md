# Price an Illinois village bond issue for bid

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial and Investment Analysts](../README.md) › everyday assignment for O\*NET task 21587

> **O\*NET task:** Determine the prices at which securities should be syndicated and offered to the public.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set coupons, public offering yields and prices for an \$8.95 million village bond issue, work out the syndicate's bid, and draft the wire announcing it. |
|:---|:---|
| Employer (invented) | Halsted Ridge Securities, LLC, Chicago, IL |
| To hand over | Excel pricing workbook and syndicate wire (text file) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **25 minutes**, so 94% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Halsted Ridge Securities, LLC: pre-bid meeting notes**  
> Tuesday, February 24, 2026, 3:30 p.m.  
> Present: Olga Luna, Tariq Friedman, Brittany Nichols, Bobby Begay, Sven Kelly, me
>
> **Village of Ashbury Grove, \$8,950,000 GO Bonds, Series 2026. Sale Wednesday, 10:00 a.m. CT.**
>
> - We are bidding as manager. Bremmer & Stroud and Tri-Rivers are both in. Their price views are attached and do not agree with each other.
> - Spread is as set in the account letter. No shaving it to win.
> - Serials only, no term bonds.
> - Price off today's 3:00 benchmark. If the market moves overnight, Tariq and I will adjust in the morning.
> - Open question: where to stop the 5s and go to 4s.
> - Olga will carry up to \$3.5 million unsold on the account, measured against Brittany's sheet, and not more.
>
> **Action item: pricing analyst. Due to me by 8:00 a.m. Wednesday.**
>
> Set the coupon, reoffering yield and dollar price for every maturity, and the bid that goes with them. Send two files:
>
> 1. **Pricing workbook (.xlsx), live formulas.** I want:
>    - the scale, with the spread to benchmark for each maturity and a short reason for the level
>    - the recent sales you relied on, as spreads to the benchmark on their own sale dates
>    - production, spread, purchase price and TIC
>    - the TIC and purchase price with 5s ending in 2034, in 2035, in 2036, and running all the way out, and which one we bid
>    - the unsold balance by maturity at your scale
>    - a bid sheet laid out like the Village's bid form, so Sven can key from it
> 2. **Syndicate wire (.txt)**, ready to release if we win, in the format of the Linden Heights wire. Leave blank only the release time, the number of bids and the hold-the-price status.
>
> Every figure in the wire must match the workbook. Check the bid against the Notice of Sale before you send it. I will not be rechecking arithmetic at 9:45.
>
> Carolyn Taylor  
> Head of Underwriting

Files that came with it ([all of them as text](inputs-as-text.md)):

- [aaa\_go\_benchmark\_feb2026.csv](inputs/aaa_go_benchmark_feb2026.csv) · CSV table, 2 KB
- [account\_letter\_ashbury\_grove.docx](inputs/account_letter_ashbury_grove.docx) · Word document, 38 KB
- [linden\_heights\_wire\_2026-02-11.txt](inputs/linden_heights_wire_2026-02-11.txt) · text, 2 KB
- [notice\_of\_sale\_ashbury\_grove\_2026.pdf](inputs/notice_of_sale_ashbury_grove_2026.pdf) · PDF, 11 KB
- [presale\_indications\_2026-02-24.xlsx](inputs/presale_indications_2026-02-24.xlsx) · Excel workbook, 7 KB
- [price\_view\_bremmer\_stroud.eml](inputs/price_view_bremmer_stroud.eml) · email, 1 KB
- [price\_view\_tri\_rivers.eml](inputs/price_view_tri_rivers.eml) · email, 1 KB
- [recent\_il\_go\_sales.xlsx](inputs/recent_il_go_sales.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ashbury\_grove\_pricing\_2026-02-25.xlsx](output/ashbury_grove_pricing_2026-02-25.xlsx) · Excel workbook, 108 KB
- [ashbury\_grove\_wire\_2026-02-25.txt](output/ashbury_grove_wire_2026-02-25.txt) · text, 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The pricing workbook and the syndicate wire are ready. We bid **\$9,568,235.85 (106.9077% of par), TIC 3.4675%**, with 5s from 2027 to 2035 and 4s from 2036 to 2041. The spread is \$52,911.00 (\$5.91 per bond), as set in the account letter. The bid meets every term in the Notice of Sale, and every bid figure and price in the wire matches the workbook.
>
> **Where to stop the 5s**
>
> | 5s end in | Purchase price | % of par | TIC | Unsold |
> |---|---|---|---|---|
> | 2034 | \$9,514,720.55 | 106.3097 | 3.4726% | \$3,165,000 |
> | **2035 (bid)** | **\$9,568,235.85** | **106.9077** | **3.4675%** | **\$2,865,000** |
> | 2036 | \$9,620,173.05 | 107.4880 | 3.4731% | \$3,165,000 |
> | 2041 (all the way out) | \$9,910,864.00 | 110.7359 | 3.5918% | \$5,140,000 |
>
> Running 5s all the way out breaks the Notice's 109% maximum price, so we could not bid it.
>
> **The scale.** I started from Fox Bend (February 19), which has the same rating, bank qualification and call date. I moved 2030, 2032, 2033 and 2039 out 1 to 2 bp to reach orders or because the belly is slow. Fox Bend had no 5% 2035 and no 2041. I set those from Linden Heights, Marbrook and our orders.
>
> **The two member views.** Tri-Rivers' scale has a better TIC (3.4594%) but leaves \$7.8 million unsold. Bremmer's fits the limit but comes out at 3.4799%.
>
> **There is no room to tighten across the board.** One basis point tighter throughout takes the unsold balance to about \$7.1 million.
>
> **For you and Olga before 10:00: do soft orders count toward the \$3.5 million limit?** I assumed they do, since they are on Brittany's sheet. On firm orders alone, unsold is \$3,990,000, which is \$490,000 over. To fit on firm orders only, change these spreads on the Inputs sheet:
> - 2027 to +20
> - 2028 to +22
> - 2031 to +33
> - 2033 to +40
> - 2038 to +61
>
> That bid is \$9,565,985.00 with a TIC of 3.4707%, about 0.3 bp worse.
>
> **If the market moves overnight**
> - Enter the change by maturity on the Inputs sheet, column H. The bid sheet and the Notice check update. This assumes buyers keep their spreads to the benchmark.
> - The .txt wire does not update. Copy the text from the Wire sheet into it.
> - If yields fall, the 2041 bond goes above par and the branches' \$500,000 soft order drops out.
>
> On the wire, only the release time, number of bids and hold-the-price status are blank. The signature line on the bid sheet is also blank.
>
> Files are in output/:
> - ashbury_grove_pricing_2026-02-25.xlsx
> - ashbury_grove_wire_2026-02-25.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The bid price, borrowing cost and bond prices hold up when recalculated, meet the Village's rules, and match the wire exactly. The two flawed notes are background wording and change no price, total or decision.
- **Nothing** (counts). The price, borrowing cost and bond prices recompute exactly, the bid meets the Village's rules and the unsold limit, and the wire matches the workbook. The two loosely worded notes change no figure or decision.
- **Nothing**. I recalculated the prices, purchase price and interest cost, and they match. The bid meets the Village's rules and the unsold limit, and the wire agrees with the workbook. The two loosely worded notes change no number or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note says Marbrook's and Kettle Creek's January and February maturities make their spreads look 'a few basis points' tight. For Marbrook the gap is about 9 to 13 from 2033 on, and it reverses in 2027 and 2028. No bid level changes. *(fact or figure)*
2. A note on the unsold sheet says soft orders are the branch estimates and the Illinois fund. The \$1,125,000 counted is all branch estimates; the fund's order is not counted, and a third soft order, from the SMA manager, goes unmentioned. Totals are right. *(wording)*

The verdict: The bid is ready to use: prices, purchase price, interest cost and unsold balance all check out, it meets the sale rules, and the wire matches the workbook. The only faults are two loosely worded side notes that change no figure.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The bid is right to the cent, conforms to the Notice, and each yield is set against comparable sales and actual orders. | The bid recomputes to the cent, satisfies the Notice of Sale, stays inside the unsold limit, and backs each maturity's level with sales and orders. | The bid is correct to the cent, complies with the sale rules, and each maturity's price is tied to a comparable sale and real orders. |
| What holds it back | The bid is inside the unsold limit only if soft branch orders count, and one note misdescribes those soft orders. | Two side notes are loose: one understates the Marbrook maturity-date effect, the other misdescribes which soft orders are counted. | A couple of side notes are loosely worded, including one that misdescribes which soft orders are counted in the unsold balance. |
| Why this grade | My own recalculation matched the prices, purchase price and borrowing cost exactly. The wire agrees with the workbook, the coupon choice is well argued, and the unsold-bond risk is disclosed with a fallback. The slips are only in notes. | My recalculation matched every price, the purchase price and the borrowing cost. The wire matches the workbook. It picks the best coupon switch, warns about reliance on soft orders, and updates easily for a morning market move. | The price and borrowing cost recompute exactly, the wire matches the workbook, and the bid fits every rule and the unsold limit. It also warns that firm orders alone would breach the limit and offers a fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the prices, bid, borrowing cost and unsold total, and all agree. The bid meets the Village's rules and the wire matches. The slightly keener bid left unmentioned differs by a sliver, and the chosen levels are reasoned.
- **Nothing** (the middle answer). I recomputed the price, interest cost and unsold balance, and they match. The bid meets the Village's rules and the wire agrees with it. The two faulty notes leave a sound, well-explained bid unchanged.
- **Nothing**. I recalculated the price and interest cost and they match. The bid meets the Village's rules and the unsold limit, and the wire matches the workbook. The slightly sharper alternative is a pricing judgement; the other slip changes nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Correct the workbook's quarter-point comment, add the 3.4651% bid with its price and \$3,365,000 unsold, and tell Carolyn in summary and message what choosing 3.4675% instead buys.
- **25 minutes** (counts). Add the 3.4651% bid as a worked case, correct the quarter-point comment, and tell Carolyn in the summary and message what the extra cost of our bid buys.
- **30 minutes**. Add the 3.4651% bid as a tested case with its price and unsold bonds, correct the quarter-point comment, and give Carolyn both bids with the trade-off.

### Confirmed mistakes

Mistakes that matter:

1. The workbook says the bid gives up a quarter of a basis point to get under the \$3.5 million unsold limit. Moving 2030 alone does that for about 0.03. Carolyn isn't told that a bid at 3.4651%, against 3.4675%, also fits. *(reasoning or advice)*

Slips that would do no harm:

1. A note says Marbrook's January maturities make its spreads look only "a few" basis points tight. At 2035 and 2041, where Marbrook is quoted as the cheap boundary, the gap is roughly 8 to 12. No bid level changes. *(fact or figure)*

The verdict: The bid, prices, borrowing cost and unsold balance all recompute correctly, meet the Village's terms and match the wire. The one real weakness is that it overstates what the unsold limit costs, so a slightly more competitive bid that also fits goes unmentioned.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The bid price, interest cost and bond prices are exactly right, follow every sale and account rule, and match between workbook and wire. | Prices, purchase price and borrowing cost recompute exactly, and the wire and bid sheet match, so Sven can key the bid without rechecking. | The bid, prices and interest cost recompute exactly, match the wire, and pass every Notice of Sale term, so it can be keyed as delivered. |
| What holds it back | It overstates what meeting the unsold limit costs, so Carolyn is not told a slightly sharper bid of 3.4651% would also fit. | It overstates the cost of meeting the unsold limit and never tells Carolyn that a slightly more competitive bid, 3.4651%, also fits. | It never tells Carolyn that a slightly sharper bid, 3.4651% against 3.4675%, also fits the unsold limit, and it overstates what meeting that limit costs. |
| Why this grade | My recalculation matched the bid to the cent. Everything requested is there, with live checks, and the soft-order risk is raised early. The missed sharper bid is worth only a quarter of a hundredth of a percent. | The bid is correct, follows every sale rule and is ready to submit. It also flags the soft-order question the boss must settle. The missed sharper bid is worth only about a quarter of a hundredth of a percent. | Both files are ready to use and the arithmetic holds when recalculated. It raises the key question about soft orders and offers a fallback. The missed sharper bid is worth only a quarter of a hundredth of a percent. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 15 dollar prices independently (30/360, short first coupon, lower of call or maturity, cut at 3 decimals): all match the workbook and wire.
- Recomputed production \$9,621,146.85, spread \$52,911.00, purchase price \$9,568,235.85 (106.9077%) and TIC 3.4675%: all match.
- Recomputed the four 5s/4s cases (2034, 2035, 2036, all the way out) for price, % of par, TIC and unsold: all match, including the 109% maximum breach.
- Re-ran the order sheet line by line: unsold 2,865 in total and 3,990 on firm orders only, by maturity, both match.
- Recomputed the Bremmer, Tri-Rivers, Fox Bend and firm-only scales, and checked the 1 bp tighter unsold figure: all figures match.
- Checked the bid against every Notice of Sale parameter (price range, rates, minimum coupon, offering price, good faith, serials): it conforms.
- Compared the .txt wire with the Wire sheet line by line: identical. Layout follows the Linden Heights wire and only the three permitted items are blank.
- Recalculated the workbook in LibreOffice with yield moves of -5, -1 and +5 bp, with each 5s switch, and with the firm-only spreads: it updates correctly with no errors.
- Checked comparable-sale spreads and the Village's own trades against the benchmark on each trade date: correct.
- Tested the claim that the bid's concessions from Fox Bend were needed to get inside the \$3.5 million limit: it fails. Only the 2030 move is needed.

Inspector 2:

- Rebuilt all 15 dollar prices independently (30/360, 73-day short first coupon, lower of call or maturity, cut at 3 decimals): all match.
- Recomputed production \$9,621,146.85, spread \$52,911.00, purchase price \$9,568,235.85 and TIC 3.4675%: all match.
- Recomputed the four 5s/4s cases (2034, 2035, 2036, 2041) for price, TIC and unsold: all match. All 5s breaks the 109% cap as stated.
- Re-ran the order sheet order by order: unsold \$2,865,000, or \$3,990,000 on firm orders only. Both match.
- Checked the bid against Notice Section 6 (price range, coupon limits and increments, minimum offering price, good faith): it conforms.
- Compared the .txt wire line by line with the Wire sheet and the Linden Heights format: identical figures, and only the three permitted items are blank.
- Recalculated the workbook in LibreOffice with the market up and down 5 bp, with 5s to 2034, 2036 and 2041, and with the firm-only spreads: formulas stay live and the checks fail when they should.
- Recomputed the Bremmer, Tri-Rivers, 1 bp tighter and firm-only alternative scales: figures match.
- Tested each of the four moves off Fox Bend separately against the \$3.5 million limit: the explanation given for the 0.27 bp cost does not hold.
- Checked the Marbrook spreads against the 2/12 benchmark curve: the size of the stated January-maturity distortion is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Comparable spreads, each yield less the AAA benchmark for that maturity year on the comparable's own sale date: Fox Bend (AA, BQ, 2/19, the closest match) is +18 in 2027, +26 in 2030, +39 in 2034 with 5% coupons, and about +56 to +62 in 2035-2040 with 4% coupons. Marbrook (AA-) is roughly 5 to 8 bp wider, Linden Heights (AA+) roughly 3 to 7 bp tighter, Kettle Creek (insured, not BQ) about 14 to 17 bp wider in 5s, Elmhollow (Aaa) about 8 to 11 bp tighter.
   - The work **agrees**
2. Reference scale off the 2/24 benchmark; a sound scale should be within about 3 bp in most maturities (4 to 5 bp in 2032-2033, where demand is thin). 5% coupons: 2027 2.38, 2028 2.38, 2029 2.42, 2030 2.50, 2031 2.60, 2032 2.71, 2033 2.83, 2034 2.93, 2035 3.05. 4% coupons: 2036 3.29, 2037 3.45, 2038 3.59, 2039 3.74, 2040 3.88, 2041 4.00.
   - The work **agrees**
3. Dollar prices at those yields, 30/360 to 3/18/2026 delivery with a short first coupon on 6/1/2026, truncated at three decimals: 104.350, 106.822, 109.088, 111.031, 112.648, 113.954, 114.928, 115.804, 114.811c, 105.339c, 104.108c, 103.045c, 101.920c, 100.883c, 100.000. Premium bonds due 2035 and later are priced to the 12/1/2034 par call (c). Excel PRICE, which assumes a regular first period, may differ by about 0.01. For other yields, recompute on the same basis.
   - The work **agrees**
4. Underwriting spread is fixed by the account letter whatever the scale: takedown \$37,650.00 + management fee \$6,712.50 (8,950 bonds x \$0.75) + expenses \$8,548.50 = \$52,911.00, or \$5.912 per bond.
   - The work **agrees**
5. At the reference scale with 5s through 2035: gross production \$9,620,717.75, purchase price \$9,567,806.75 (106.9029% of par), TIC 3.4681%. A parallel shift of 3 bp in yields moves TIC to 3.4437% or 3.4938%, so a sound bid should fall at about 3.44% to 3.50%.
   - The work **agrees**
6. Coupon break test at reference yields: 5s ending 2034, TIC 3.4732%, price \$9,514,291.45 (106.3049%); ending 2035, 3.4681%, \$9,567,806.75 (106.9029%); ending 2036, 3.4716%, \$9,621,281.15 (107.5003%); 5s throughout, 3.5866%, \$9,914,689.10 (110.7786%). The first three are within about half a basis point; 2035 is lowest and has insurer and SMA demand for 5s. A 2034 or 2036 break can be defended if the worker's own yields support it.
   - The work **agrees**
7. 5s throughout cannot be bid: the price is above the Notice of Sale maximum of 109% of par, and its TIC is about 12 bp higher because the award is figured to maturity while the bonds are priced to the call.
   - The work **agrees**
8. Unsold balance at the reference scale, counting only indications with the same coupon at or below our yield: \$3,215,000, inside the \$3.5 million limit. By maturity (\$000): 2027 120, 2028 285, 2029 0, 2030 0, 2031 235, 2032 405, 2033 470, 2034 0, 2035 60, 2036 230, 2037 100, 2038 200, 2039 445, 2040 420, 2041 245. The figure depends on the scale chosen, but must be figured this way and stay at or under \$3.5 million. Account shares are 55/25/20: \$4,922,500, \$2,237,500 and \$1,790,000 of liability.
   - The work **differs, and the work is right**: \$2,865,000, counted the same way; yields differ by 1 bp in 2028 and 2037, so more orders fill.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
