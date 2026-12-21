# Test farm sales against new tax election

[All jobs](../../../README.md) › [Management](../../README.md) › [Investment Fund Managers](../README.md) › everyday assignment for O\*NET task 15670

> **O\*NET task:** Monitor regulatory or tax law changes to ensure fund compliance or to capitalize on development opportunities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a farmland fund's 2026 sale list against a new federal tax-installment election and recommend which offer to take on each property. |
|:---|:---|
| Employer (invented) | Elk Vale Land Partners, LLC, Rapid City, SD |
| To hand over | Two-page Word memo and supporting Excel workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Elk Vale Land Partners, LLC**  
> **Fund I sales meeting, Tuesday, April 21, 2026, 9:00 a.m., Rapid City office**  
> Present: Kathryn Cooper, Pedro King, Delia Thompson, Mark Lockhart, Sean Le  
> Notes: Kathryn
>
> **Discussed**
>
> - Seven Fund I properties are left to sell. Pedro has offers on all of them and nothing is signed.
> - Carmen's alert on section 1062: partners can pay the tax on farmland sold to a farmer over four years. We have not checked any of our sales against it.
> - Some farmer offers are lower than the other offer on the same land. We don't know if the tax timing makes up the difference.
>
> **Action item: Sean, by Monday, April 27**
>
> Go through the sale list against section 1062 and tell us which offer to take on each property. Two files:
>
> 1. **Memo to the partners of the firm (Word, two pages or so).** We will decide from it on the 28th. For each property: does the sale qualify, which offer to take, and what has to change in the closing date or the contract for our investors to get the election. Include what the purchase agreements need to say, and who here has to do what by when.
> 2. **Workbook behind it (Excel, live formulas).** For every offer: the qualification tests, gain, tax, what the four payments are worth to our investors, and what they keep after tax. For each property that can qualify, also show the most we could come down in price for a farmer who signs the covenant before our investors as a group are worse off. Pedro will negotiate from that number.
>
> Judge the offers for the investors as a group. Show separately what each choice does to the IRAs, the foundation and the other tax-exempt partners, since they get nothing from the election.
>
> Use Delia's planning assumptions and the rates in Carmen's email. Hay Creek closed last November, so just say in a line whether it counts.
>
> Files: Pedro's sale list and offers, Delia's tax basis and partners, Mark's lease history, Carmen's alert, Carmen's email of April 20.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Canyon Lake CPA alert 2026-03 section 1062.pdf](inputs/Canyon%20Lake%20CPA%20alert%202026-03%20section%201062.pdf) · PDF, 6 KB
- [Fund I lease history.xlsx](inputs/Fund%20I%20lease%20history.xlsx) · Excel workbook, 8 KB
- [Fund I sale list and offers 2026-04-17.xlsx](inputs/Fund%20I%20sale%20list%20and%20offers%202026-04-17.xlsx) · Excel workbook, 10 KB
- [Fund I tax basis and partners 12-31-2025.xlsx](inputs/Fund%20I%20tax%20basis%20and%20partners%2012-31-2025.xlsx) · Excel workbook, 12 KB
- [Palmer email 2026-04-20.eml](inputs/Palmer%20email%202026-04-20.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Fund I section 1062 memo.docx](output/Fund%20I%20section%201062%20memo.docx) · Word document, 42 KB
- [Fund I section 1062 workbook.xlsx](output/Fund%20I%20section%201062%20workbook.xlsx) · Excel workbook, 57 KB

Fund I section 1062 memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Fund I section 1062 memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Fund I section 1062 memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've written the memo (two and a half pages, dated April 27, from Sean) and the workbook behind it. The election is worth having on three sales: Lame Johnny pasture, Ponca Creek and Owl Butte. Together those three elections are worth about \$46,900 to the taxable partners.
>
> | Property | Qualifies? | Take |
> |---|---|---|
> | Alkali Creek | Land yes, Buyer B no | Buyer B, \$4,642,800, unless Buyer A reaches \$4,618,000 |
> | Bad River | No; an LLC was the tenant for a third of the ten years | Buyer C without the covenant, \$5,800,000 |
> | Lame Johnny pasture | Yes | Buyer D, \$3,894,000, covenant on the pasture only |
> | Lame Johnny lodge | No | Buyer D, \$495,000 |
> | Box Elder | Land yes, developer no | Developer, \$4,650,000 |
> | Ponca Creek | Only if Buyer G takes title himself, not through his LLC | Buyer G, \$6,336,000; if he refuses, Buyer H |
> | Owl Butte | Only if we close on or after August 12 | Buyer J, \$2,688,000, closing August 14 instead of July 31 |
> | Cottonwood Flats | No; owned less than ten years | Buyer K, \$2,736,000 |
>
> - **Hay Creek:** it doesn't count, because it closed before the law covered our sales.
> - **Alkali Creek:** Buyer A is \$22,900 short today. The memo suggests asking him to match Buyer B at \$1,460 an acre.
> - **Tax-exempt partners:** Ponca Creek is the one pick that costs them money, \$3,589 in all. The investors as a group come out \$11,023 ahead.
> - **Pedro's number:** the "Price floor" tab has cells where he can type new prices. The floors there update as he does.
>
> **Please check these before the 28th:**
> - **Every taxable partner elects.** I assumed this throughout. Ponca Creek needs only about half of them, by interest, for Buyer G to stay ahead. The Alkali Creek floor rises if some don't elect.
> - **95% lease test.** The law gives no number for "substantially all" of the ten years, so I set 95%. No property is near that line.
> - **Who does what.** The names and dates are my proposals, built around when each offer lapses. Box Elder comes first, on May 8.
> - **Hunting at Lame Johnny.** The files don't say whether the lodge outfitter's guests hunt the pasture. A farm-only covenant could bar that, so Mark is asked to check.
>
> The memo ends with four questions for Carmen. The main one is who can enforce the covenants after the fund winds up. She should also read the covenant wording before any buyer signs.
>
> Files are in /work/output:
> - Fund I section 1062 memo.docx
> - Fund I section 1062 workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 25 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The recommendations, tax figures and contract terms are sound, and the partners can decide from them. But Pedro negotiates next: the workbook's summary ignores new prices, and one price limit lacks an important condition.
  - Link the new prices Pedro types on the Price floor tab to the Summary and its best-offer check, then test that a changed price flags the wrong pick. (20 minutes)
  - Say in the memo that Ponca Creek's lowest acceptable price rises to about \$6,328,600, leaving about \$7,400 of room, if the three LLC partners cannot elect. (5 minutes)
- **25 minutes** (counts). The recommendations, tax figures and contract terms hold up at today's prices. But Pedro will negotiate from this, and one price limit lacks its warning while the summary page ignores new prices he types in.
  - Make new prices typed on the Price floor tab carry through to the Summary and its best-offer check, so they cannot keep backing a losing offer. (20 minutes)
  - Add to the memo that Ponca Creek's lowest acceptable price rises to about \$6,328,600 if the three LLC partners cannot elect, leaving roughly \$7,400 of room. (5 minutes)
- **26 minutes**. The recommendations, tax figures and contract terms hold up, so the partners can decide from it. But one negotiating limit lacks an important caution, and the workbook's summary can go stale once prices move.
  - Tell Pedro in the memo that the Ponca Creek lowest price rises to about \$6,328,600 if the three LLC partners cannot elect, leaving roughly \$7,400 of room. (6 minutes)
  - Make new prices typed on the workbook's Price floor tab carry through to the Summary and its best-offer check, then test with a changed price. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook tells Pedro to type new prices on the Price floor tab, but they never reach the Summary or its best-offer check. After a price moves, the Summary can keep recommending the losing offer while the check still reads OK. *(does not work)*
2. The memo gives Pedro a Ponca Creek floor of \$6,322,500 without saying it rises to about \$6,328,600 if the three LLC partners cannot elect. That nearly halves his \$13,500 of room. The memo gives the adjusted floor only for Alkali Creek. *(missing)*

Slips that would do no harm:

1. The memo says paying the tax over four years is worth about half of one percent of the price on most sales. On the three sales that use it, the figure is about 0.35% to 0.38%. The dollar amounts are right. *(fact or figure)*

The verdict: The memo picks the right offer on every property, and its tax, after-tax and floor figures hold up. However, negotiated prices typed into the workbook do not update its recommendations, and the Ponca Creek floor lacks a needed warning that it could rise.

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
| What it does best | It gives a correct, decision-ready answer for every property, with the exact closing-date, title and contract changes needed to get the election. | It gets every property's recommendation right, including Ponca Creek's title problem and Owl Butte's 12-day shortfall, with contract terms, dates and named tasks. | It gives the right offer for every property, catches each qualification trap, and turns them into contract terms, price floors and dated tasks. |
| What holds it back | New prices typed on the floor tab never reach the Summary, and the memo omits that Ponca Creek's floor rises if LLC partners cannot elect. | New prices typed on the Price floor tab never reach the Summary, and the memo omits that Ponca Creek's floor may rise. | New prices typed for negotiation never reach the Summary or its check, and the Ponca Creek floor omits its higher figure if LLC partners cannot elect. |
| Why this grade | All the offer choices and floor prices are right, the traps in the files are caught, and the partners can decide from it. The flaws affect later price changes and one safety margin, not today's decisions. | The partners could decide from this memo tomorrow. All eight recommendations hold up and the negotiating floors are sound. The disconnected Summary and missing Ponca Creek caution need a quick fix but change no recommendation at today's prices. | The partners could decide from this memo tomorrow. The recommendations and dollar figures hold up, and hidden problems with title, dates and tenants are caught. The flaws affect later price changes, not the decisions themselves. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every property gets a clear, correct recommendation, with price floors, contract terms and deadlines that match the source files. The one loose percentage is background; the dollar figures beside it are right, and no decision depends on it.
- **Nothing** (counts). My recalculation matched the offer choices, after-tax figures and lowest acceptable prices. The memo covers contract wording, deadlines and effects on tax-exempt partners. One loosely rounded percentage changes no decision, so partners can decide from it.
- **Nothing**. It picks an offer for every property, gives reliable price floors, contract terms and deadlines, and the workbook supports them. The one loose percentage describes the benefit roughly; the dollar figures beside it are right and no decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo's second paragraph says paying the tax over four years is worth about half of one percent of the price on most sales. The workbook shows about 0.36% on the three recommended sales. The dollar figures are right and no decision changes. *(fact or figure)*

The verdict: The memo and workbook pick the right offer on every property, with correct tax figures, price floors, contract terms and deadlines. The only error is one sentence that slightly overstates the tax delay's value as a share of price; it changes no decision.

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
| What it does best | Gives a correct pick, price floor and contract fix for every property, catching the Ponca Creek title and Owl Butte date problems. | It gives the right offer on every property, with correct live floor prices Pedro can negotiate from and contract changes tied to dates. | It gives a correct, decision-ready pick and a reliable walk-away price for each property, backed by a live workbook Pedro can update while negotiating. |
| What holds it back | The memo is dense, runs past two pages, and loosely overstates the election's value as half a percent of price. | The memo is dense with tables, and it overstates the election's worth as about half a percent of price when it is nearer 0.36%. | The memo is dense, with four tables over two and a half pages, and slightly overstates the election's value as a share of price. |
| Why this grade | The partners can decide from it tomorrow. Every offer is tested and priced correctly, the negotiating floors are live formulas, exempt investors are shown separately, and tasks have names and dates. The only slip is one harmless rounded percentage. | Every recommendation and dollar figure holds up, including the easily missed traps on ownership dates, LLC buyers and tenants. The partners could decide from it the next day. The one slip changes nothing. | Every property gets the right answer, including the traps over LLC buyers, the twelve-day shortfall and the tax-exempt partners. Contract terms, deadlines and price floors are ready to use, and the only error is a harmless rounding phrase. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt gain, 25%/20%/3.8% tax, 73.57% taxable share, four-payment value and after-tax proceeds for all 12 offers from inputs/ in separate code: every workbook and memo figure agreed to the dollar.
- Solved the five price floors independently by bisection: \$4,617,973, \$3,875,700, \$4,594,264, \$6,322,422 and \$2,675,737. All match the workbook, and the memo's \$100 rounding and per-acre figures are right.
- Checked the ten-year, covenant, buyer and CCC-902I tests for every property against the leases, offer log, CPA alert and Carmen's email: all conclusions hold (Owl Butte 12 days short on July 31, Bad River LLC tenant for about a third, Ponca Creek 73-day gap = 98%, Hay Creek out).
- Checked the tax-exempt split (IRAs, foundation, endowment, church fund) for each choice: correct and adds up.
- Checked the sensitivity claims (LLC partners at 22%, floor of \$4,623,500, Ponca Creek at \$6,046, about 50% must elect, LLC title trails by \$11,202): correct.
- Checked dates, weekdays, offer expiry dates, the 60-day diligence period, the 30-day tenant notice and the \$1,375 of extra rent: correct.
- Changed inputs and recalculated in LibreOffice (new Buyer A and Buyer B prices, 50% electing, Owl Butte back to July 31, Ponca Creek LLC title): floors, tests and check flags responded correctly with no errors.
- Compared the transcribed prices, basis, improvements, leases and partner interests with the source files: no differences found.
- Viewed the three memo pages and the first eight workbook pages: nothing cut off or overlapping, and the text matches the figures.
- Checked the brief's requested items and the claims in message.md: all present and supported.

Inspector 2:

- Rebuilt gain, 25%/20%/3.8% tax, four-payment value and after-tax proceeds for all 12 offers from inputs/: every figure matches the workbook and memo to the dollar
- Solved the five floor prices independently: 4,617,973 / 3,875,700 / 4,594,264 / 6,322,422 / 2,675,737, all match
- Checked the ten-year, covenant, individual-buyer and effective-date tests against leases, the CPA alert and Carmen's email: all conclusions hold, including Hay Creek
- Recomputed the tax-exempt partner effects, the 50.4% electing share for Ponca Creek and the \$6,046 LLC-partner case: all match
- Checked action dates, weekdays, LOI expiries, Box Elder's 60-day and 30-day periods and the Owl Butte rent of \$1,375: all correct
- Recalculated the workbook in LibreOffice with changed prices, electing share, title and closing date: floors and after-tax figures respond correctly, the Checks tab flags a choice that is no longer best, no formula errors
- Compared source data in the workbook tabs with inputs/: no transcription differences found
- Looked at all three memo pages and workbook print pages 1 to 10: readable, no overlaps or cut-off figures
- Compared the memo's 'about half of one percent of the price' with the workbook's election values: overstated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Who qualifies under section 1062: Alkali Creek (only offer 26-03), Lame Johnny pasture (26-08, not the lodge site 26-09), Ponca Creek (26-10, only if the buyer takes title in his own name rather than his new LLC), Owl Butte (26-04, if closing moves to on or after 8/12/2026) and Box Elder East (only the low farmer offer 26-02). Bad River fails because a family LLC was tenant from 3/2015 to 2/2020. Cottonwood Flats fails because it was bought 11/9/2018 and the ten years end after the fund's 12/31/2027 term. Hay Creek closed 11/20/2025, before the law reached calendar-year sellers (1/1/2026).
   - The work **agrees**
2. Value of the four payments: taxable partners hold 73.5714% (15,450,000 of 21,000,000). At 6%, four equal payments from 4/15/2027 are worth 91.8253% of the tax, so the benefit is 8.1747% of regular tax only (25% and 20% pieces). The 3.8% tax is not spread. Benefit to investors: Alkali Creek 26-03 about \$19,497; Lame Johnny pasture \$14,780; Ponca Creek 26-10 \$22,225; Owl Butte \$9,904; Box Elder 26-02 \$6,121.
   - The work **agrees**
3. Alkali Creek: take Buyer B (26-05, \$4,642,800) as the offers stand. Investors keep about \$4,189,900 against \$4,171,427 from the tenant with the election, \$18,473 better. The most they could give up for the covenant is about \$24,827, so the tenant's offer works at about \$4,617,973 or more, roughly \$22,900 (\$7.20 an acre) above his \$4,595,100. He has hinted at more room, so ask before the 5/15/2026 expiry.
   - The work **agrees**
4. Ponca Creek: take Buyer G (26-10, \$6,336,000) if he takes title individually. Investors keep about \$5,846,905 against \$5,835,882 from Buyer H, \$11,023 better. With LLC title it falls to \$5,824,680 and Buyer H wins. The most to give up from \$6,350,000 is about \$27,578, a floor near \$6,322,422. Tax-exempt partners get about \$3,589 less than under Buyer H (\$1,624,279 against \$1,627,868), which needs disclosing under Sec. 6.3. The 73-day gap between tenants in early 2021 is acceptable per the CPA's email.
   - The work **agrees**
5. Owl Butte: take the only offer (26-04, \$2,688,000) but move closing from 7/31/2026 to between 8/12 and 9/15/2026, which completes ten years from the 8/12/2016 purchase. This adds about \$9,904 for taxable investors and costs the others nothing under the planning assumptions. Investors keep about \$2,460,196. The buyer's CCC-902I is still outstanding. Maximum price concession is about \$12,263.
   - The work **agrees**
6. Bad River: take the no-covenant price (26-07, \$5,800,000). Investors keep about \$5,350,426 against \$5,342,424 at \$5,790,000 with no dependable election, \$8,002 better. If the election did hold, the covenant offer would be worth about \$18,919 more, but the CPA says not to price a sale on it.
   - The work **agrees**
7. Lame Johnny: take Buyer D on both parcels, with the price allocated in the contract and the covenant describing only the 2,360-acre pasture. Pasture gain \$1,200,850, investors keep about \$3,558,121, maximum concession about \$18,300. Lodge gain \$263,988, no election, investors keep about \$429,070.
   - The work **agrees**
8. Box Elder East: take the developer (26-01, \$4,650,000). Investors keep about \$3,812,194 against \$1,167,020 from the farmer. The most the election could justify giving up is about \$55,736, against a \$3,348,000 price gap. Cottonwood Flats: take 26-12 at \$2,736,000 with no covenant. Investors keep about \$2,558,415.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
