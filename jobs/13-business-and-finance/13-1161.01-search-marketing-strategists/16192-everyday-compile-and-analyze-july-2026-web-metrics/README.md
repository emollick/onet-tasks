# Compile and analyze July 2026 web metrics

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 16192

> **O\*NET task:** Collect and analyze Web metrics, such as visits, time on site, page views per visit, transaction volume and revenue, traffic mix, click-through rates, conversion rates, cost per acquisition, or cost per click.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine web traffic, ad, search and order exports into one workbook showing July results by channel and campaign, and explain why web revenue fell. |
|:---|:---|
| Employer (invented) | Fourche Creek Gasket Supply, Little Rock, AR |
| To hand over | Excel workbook with findings page, channel and campaign tables |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#web-numbers** · Tuesday, August 4, 2026
>
> **Kavita Wong** 8:12 AM  
> Fatima is out until the 17th, so the July web metrics are yours. I need one Excel workbook, `web_metrics_2026-07.xlsx`, by end of day Wednesday. Judith and I go through it Thursday morning.
>
> **Kavita Wong** 8:15 AM  
> What goes in it:
> 1. By channel: visits, share of visits, time on site, pages per visit, orders, conversion rate, revenue, average order. July 2026, with June 2026 and July 2025 to compare.
> 2. By ad campaign, Google and Microsoft, same three months: impressions, clicks, CTR, cost per click, spend, orders, conversion rate, cost per order, revenue, ad cost share, and the platform's own conversion count.
> 3. A first tab that prints on one page and says what happened. Web revenue is down on June and ad spend is up by more than a third. I want to know which channel lost it, how much of that is visits, conversion or order size, what date it started and what caused it. Then which campaigns are over the line, and what you would do about each problem.
>
> **Kavita Wong** 8:17 AM  
> Count everything the way the how-we-count sheet says. Formulas live and running back to the data tabs, no typed-in totals. If something is your inference and not in the files, say so.
>
> **Judith Contreras** 8:31 AM  
> July ad bills, for your check: Google \$5,929.82, Microsoft \$362.54. Spend in the workbook should match to the penny.
>
> **Dakota Duncan** 8:40 AM  
> Orders file is pulled this morning, refunds through yesterday are in it. All three months in one file.
>
> **Guadalupe Sanchez** 8:52 AM  
> GA4 and Search Console exports are in the folder too, same three months. Site changes are in the log with the ad changes.
>
> **Kavita Wong** 8:55 AM  
> Everything is in `inputs/`. Don't round until the display.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ga4\_sessions\_by\_day.csv](inputs/ga4_sessions_by_day.csv) · CSV table, 185 KB
- [google\_ads\_campaigns\_by\_day.csv](inputs/google_ads_campaigns_by_day.csv) · CSV table, 40 KB
- [how\_we\_count\_web\_numbers.docx](inputs/how_we_count_web_numbers.docx) · Word document, 37 KB
- [microsoft\_ads\_campaigns\_by\_day.csv](inputs/microsoft_ads_campaigns_by_day.csv) · CSV table, 16 KB
- [search\_console\_pages.xlsx](inputs/search_console_pages.xlsx) · Excel workbook, 13 KB
- [site\_and\_ads\_log.xlsx](inputs/site_and_ads_log.xlsx) · Excel workbook, 7 KB
- [store\_orders.csv](inputs/store_orders.csv) · CSV table, 218 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [web\_metrics\_2026-07.xlsx](output/web_metrics_2026-07.xlsx) · Excel workbook, 842 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kavita, the July workbook is done. The first tab prints on one page. Two fixes are worth making before Thursday because both problems are still costing money.
>
> **What happened**
> - **Revenue:** Web revenue was \$68,126, down \$2,815 (4.0%) on June. Organic search lost \$7,467, and the other channels together gained \$4,651.
> - **Organic loss:** 71% of it is fewer visits, 26% is lower conversion and 3% is smaller orders.
> - **Start and cause:** It began July 13, the day the reach-in pages moved. The log shows 10 redirects, one per make page, and those pages kept 96% of their Google clicks. The 26 model pages have no redirect in the log and kept 4%.
> - **Ad spend:** It was \$6,292, up 37% on June. The walk-in gasket campaign is 85% of that increase.
>
> **Over the line**
>
> | Campaign | Cost per order | Ad cost share |
> |---|---|---|
> | NB_WalkIn_Gaskets | \$68.39 | 30.5% |
> | PMax_AllProducts | \$43.79 | 33.1% |
>
> - **Walk-in:** It went over after the July 6 switch to broad match at \$95 a day.
> - **PMax:** It is over by three orders, and no July change explains it.
>
> **What I would do**
> 1. **Guadalupe, now:** load the 26 missing redirects. The old and new addresses are paired on the Redirect list tab. Organic is running about \$450 a day short.
> 2. **Someone with Google Ads access, now:** put walk-in back to exact and phrase match at \$40 a day. Fatima is out until the 17th, so you will need to name someone. It is spending about \$57 a day more than in June.
> 3. **Same person, this week:** cut PMax to \$25 a day and exclude our brand name. Pause it if August is over the line too.
>
> **My inference, not in the files**
> - I could not open the site, so test a few old model page addresses before loading the redirects.
> - There is no search terms report in the folder. That broad match brought in people who weren't buying is my reading of the numbers.
> - Expect organic to recover over weeks, so August will be low too.
>
> **About the counts**
> - Judith, July spend matches both bills to the penny. I had no bills for June or July 2025, so those months are as the platforms report them.
> - I removed 1,887 junk visits from July. With them left in, visits would look up on June instead of down.
> - July returns are still open, so July revenue may drop a little more.
>
> The workbook is `/work/output/web_metrics_2026-07.xlsx`.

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

- **Nothing**. Orders and revenue match my own recount, and ad spend matches both bills to the penny. The one-page summary says what fell, when, why and what to do, and marks what is inference.
- **Nothing** (counts). Orders, revenue and ad spend match the source files and bills. The one-page summary answers every question asked, names the cause and date, gives clear actions, and marks what is inference. It can go into Thursday's meeting.
- **Nothing**. I recounted orders, revenue and visits from the raw files and they match. Ad spend equals both bills. The one-page summary correctly names the cause, date and over-limit campaigns, gives sensible actions, and labels its guesses.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook can be relied on: its totals match the source files and both ad bills. It traces the lost search revenue to the July 13 page move, names the two overspending campaigns, gives clear fixes and labels its guesses. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It traces the organic loss to 26 model pages moved July 13 without redirects, and supplies the exact redirect list to fix it. | It traces the revenue loss to 26 moved pages without redirects, proves it with dates and page data, and supplies the exact redirect list. | It traces the organic loss to 26 moved pages without redirects and supplies the exact old-to-new address list needed to fix it. |
| What holds it back | The one-page summary is dense, with small type and number-heavy bullets that take effort to absorb in a meeting. | The one-page summary is dense, with small print and many figures packed into long bullets for a Thursday read-through. | The one-page summary is dense, with small print and many figures packed into each bullet. |
| Why this grade | Order and revenue totals match the raw files, ad spend matches the bills, and the formulas are live. It names the cause, date and size of the loss, flags the right two campaigns and gives usable fixes. | Every figure follows the company's counting rules, with live formulas and ad bills matched to the penny. It finds the real cause, separates inference from fact, and gives fixes ready to act on. Few professionals would go this far. | Order and revenue totals match the raw files, and ad spend matches the bills to the penny. It names the channel, date and cause of the loss, flags the right campaigns, gives usable fixes and labels its guesses. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Visits, orders, revenue and ad spend match the source files and both bills. The one-page first tab answers every question asked, formulas are live, and guesses are clearly labelled. It can go into Thursday's meeting as it is.
- **Nothing** (counts). Order counts and revenue match the raw files, July ad spend matches both bills, and the counting rules are followed. The one-page summary explains the loss, its start date, cause and fixes, and labels what is inference.
- **Nothing**. I recounted orders and revenue from the raw file and they match. Ad spend ties to both bills. The front page answers every question asked, names cause and date, and marks guesses as guesses.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook answers every question on a one-page first tab, matches the ad bills to the penny, and correctly traces the lost search revenue to the July 13 page move. Its fixes are specific, its guesses are labelled, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It traces the lost revenue to 26 moved model pages without redirects, proves it several ways, and supplies a ready-to-load redirect list. | It traces the organic loss to 26 model pages moved without redirects on July 13 and hands over a ready-to-load redirect list. | It traces the organic loss to 26 unredirected model pages from July 13 and supplies a ready-to-load redirect list. |
| What holds it back | The one-page first tab is crowded, with small print and long bullet sentences that take effort to read in a meeting. | The one-page summary is dense with small text, and the all-channel split showing visits adding revenue is left unexplained. | The one-page first tab is packed with small text and dense bullets, so it takes effort to read in print. |
| Why this grade | Every question is answered with live, reconciled figures that follow the counting rules. The cause is pinned down with evidence, fixes are specific and assigned, and guesses are labelled. Most professionals would not dig this deep or check this thoroughly. | Order, revenue and ad spend totals match the source files and bills, formulas are live, and counting rules are followed. It finds the real causes, flags both over-limit campaigns, separates inference and gives fixes people can act on immediately. | Every figure follows the house counting rules, formulas are live, and ad bills match to the penny. It finds the real cause of the loss, flags the right campaigns, separates inference from fact, and gives specific fixes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all channel figures (visits, time on site, pages, orders, revenue) for the three months from the raw files in pandas: all match the Channels tab
- Rebuilt campaign impressions, clicks, spend, orders, revenue and platform conversions for nine campaigns over three months: all match the Campaigns tab
- July ad spend: Google \$5,929.82 and Microsoft \$362.54, matching both bills to the penny
- Counting traps (phone, counter, cancelled, refunded and TEST orders, Bing / CPC and bing / ppc, the NB\_Walkin\_Doors rename, Singapore and China junk of 1,887 visits): all handled by the how-we-count sheet
- Over-the-line test (above \$40 an order and above 20% share): only NB\_WalkIn\_Gaskets and PMax\_AllProducts fail in July, none in June or July 2025, as reported
- Organic loss split: visits -\$5,322, conversion -\$1,953, order size -\$191, adding to -\$7,467; 71% / 26% / 3% confirmed and the order-of-split effect is disclosed
- July 13 start date: daily organic visits, the same-weekday June comparison (-1,568 visits, -\$8,579) and the 218 to 153 a day drop fit the files and the site log
- Page groups: 10 make and 26 model pages, 96% and 4% of clicks kept, model page orders 93 to 45 with 1 after the move: all confirmed
- Walk-in before and after July 6: cost per click \$1.94 to \$2.24, conversion 5.4% to 3.0%, \$57 a day extra, about \$245 per extra order: confirmed
- Orders and GA4 data tabs compared row by row with the raw files: 1,635 and 2,639 rows, no differences
- Formulas trace to the data tabs through named ranges, with no error values and no typed-in totals; the checks formula covers 18 checks and all pass
- Redirect list: 26 old and new address pairs, each new address present in the July Search Console export
- Rendered the first tab: it prints on one letter page, text is readable and the chart matches the daily data
- Claims in message.md checked against the workbook and inputs: consistent, with inferences labelled

Inspector 2:

- Rebuilt all three months by channel from the raw GA4 and orders files using the how-we-count rules: visits, views, engagement seconds, orders and revenue all match the Channels tab
- Rebuilt all nine campaigns for three months from the Google and Microsoft exports and order tags, including the NB\_Walkin\_Doors rename and the Bing / CPC and bing / ppc tags: the underlying totals and rates checked match the Campaigns tab
- July spend against Judith's bills: Google \$5,929.82 and Microsoft \$362.54, both exact
- Junk traffic: 1,887 visits (Singapore 1,019, China 868), direct only, July 21 to 23; none outside the rule
- Order exclusions (phone, counter, cancelled, refunded, TEST) and partial refunds: 460, 493 and 412 orders, all confirmed
- Over-the-line test (above \$40 an order and above 20% share): only NB\_WalkIn\_Gaskets and PMax\_AllProducts fail in July, none in June 2026 or July 2025
- Organic split into visits, conversion and order size: adds to -\$7,466.53; the 71/26/3 shares are right
- July 13 start date: daily visits, the same-weekday June comparison (1,568 visits, \$8,579) and the 93, 45 and 1 model page orders are confirmed
- Search Console page groups: 26 model and 10 make pages; the 96% and 4% kept figures and the average positions are right
- Redirect list: 26 pairs, each new address is in the July export, sorted by June clicks
- Walk-in before and after July 6: \$92.80 a day against \$36.29, 32 orders, about \$245 for each extra order, all confirmed
- Scanned the first seven tabs for typed-in numbers: the only typed values are inputs on Settings and the fit-to-page flags; the 18 checks are live formulas and pass
- Rendered the workbook: the Summary fits one page with no clipped text and a correct chart
- Dates, budgets and names quoted in the summary and message match the site and ads log; inferences are labelled as such

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Web totals on the house rules: July 2026 = 14,896 visits, 460 orders, \$68,125.60 revenue, 3.09% conversion, \$148.10 average order; June 2026 = 15,357 visits, 493 orders, \$70,941.09, 3.21%, \$143.90; July 2025 = 12,906 visits, 412 orders, \$55,370.93, 3.19%, \$134.40. Revenue is down \$2,815.49 (4.0%) on June and up 23.0% on July 2025. Orders are Web only, less cancelled, fully refunded and TEST; revenue is Subtotal less refunded merchandise.
   - The work **agrees**
2. Junk traffic removed: 1,887 sessions (1,903 views), direct, Singapore and China, July 21-23, 2026. Direct is 2,945 visits after removal.
   - The work **agrees**
3. Organic search lost the revenue: \$27,103.24 to \$19,636.71 (-\$7,466.53), visits 6,860 to 5,513, orders 190 to 139, conversion 2.77% to 2.52%, average order \$142.65 to \$141.27. By a log split about -\$5,065 is visits, -\$2,177 conversion, -\$225 order size (a sequential split gives somewhat different figures). Gains in email (+\$2,431.03) and Google Ads (+\$1,638.35) covered most of it.
   - The work **agrees**
4. Start and cause: July 13, 2026, when reach-in make and model pages moved from /gaskets/by-make/ to /reach-in/ with only 10 redirects, one per make page. Organic visits averaged 217.6 a day July 1-12 and 152.7 a day July 13-31; orders 6.2 and 3.4 a day. Search Console model-page clicks fell from 2,371 in June to 1,003 in July (950 old URLs, 53 new). Organic orders landing on model pages: 44 on July 1-12, 1 on July 13-31. Fix is to redirect each old model URL to its new page; that model-page redirects are missing is inferred from the log and the click data.
   - The work **agrees**
5. Ad spend: Google \$5,929.82 and Microsoft \$362.54 for July, matching the bills; total \$6,292.36 against \$4,586.40 in June (+37.2%) and \$3,037.03 in July 2025. Orders tagged to ads 198 against 190 in June; cost per order \$31.78 against \$24.14. Ad revenue \$29,849.07 against \$28,120.82; share 21.1% against 16.3%.
   - The work **agrees**
6. Over the line in July (above \$40 an order and above 20% of revenue): NB\_WalkIn\_Gaskets, \$2,530.32 / 37 orders = \$68.39 and 30.5% of \$8,290.05; and PMax\_AllProducts, \$1,050.92 / 24 orders = \$43.79 and 33.1% of \$3,176.30. NB\_StripCurtains costs \$48.40 an order but is at 19.0%, so it is not over. No campaign was over in June.
   - The work **agrees**
7. NB\_WalkIn\_Gaskets changed on July 6 (budget \$40 to \$95/day, broad match). June: 560 clicks, 5.21% CTR, \$1.94 CPC, 5.36% conversion, \$36.29 an order. July 6-31: 1,079 clicks, 3.42% CTR, \$2.24 CPC, 32 orders, 2.97% conversion, \$75.40 an order. This campaign is \$1,441.76 of the \$1,705.96 rise in ad spend. Action: return to exact/phrase match and the earlier budget.
   - The work **agrees**
8. PMax\_AllProducts: Google claims 41 conversions in July against 24 store orders, so its own report shows \$25.63 an order instead of \$43.79. July 2025 walk-in orders and visits carry the old tag NB\_Walkin\_Doors (26 orders) and must be joined to NB\_WalkIn\_Gaskets; Microsoft Ads needs all three tag spellings joined (18 July 2026, 17 June 2026, 15 July 2025 orders).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
