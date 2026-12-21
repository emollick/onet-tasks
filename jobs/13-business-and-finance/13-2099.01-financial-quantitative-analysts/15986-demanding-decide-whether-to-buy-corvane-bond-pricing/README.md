# Decide whether to buy Corvane bond pricing

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15986

> **O\*NET task:** Research new financial products or analytics to determine their usefulness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | The worker tests a machine-learning bond price from a six-month trial and tells a small bond dealer whether to buy it and how to bid. |
|:---|:---|
| Employer (invented) | Elm Fork Municipal Securities, LLC, Dallas, TX |
| To hand over | Word memo of up to four pages with a one-page bidding card, and a live Excel workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 38) |
| Left for a person after the AI | **43 minutes**, so 98% of a person's time is saved (three judges: 38 minutes, 43 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket:** EF-0417  
> **Opened:** Monday, November 16, 2026, 8:12 AM  
> **Requester:** Pedro Crawford  
> **Assigned to:** You (Research)  
> **Priority:** High  
> **Due:** Monday, November 23, 2026, end of day  
> **Subject:** Corvane: do we want it or not
>
> Morning! Finally getting this one out of my head and into the system.
>
> You know we've had the Corvane trial running since May. It's the machine-learning price on muni bonds. Adam Dixon over there wants an order form signed by December 4. Halden's renewal is sitting on my desk too, and they need to hear by December 1 if we're leaving. So I have to settle both at once and I'd rather do it on numbers than on Adam's slides. (Nice guy. Very good slides.)
>
> What I want to know:
>
> - Is it any use to us, for what we do, which is bidding odd lots off the Harborline list? What's it worth in dollars a year?
> - Do we sign? If so, which package and what term?
> - Can we drop Halden and let that pay for some of it? Adam says lots of people do.
> - Should Zach bid any differently because of all this? If so, how exactly? He'll want a rule he can use on a busy morning, not a formula with Greek in it.
> - Joyce has two questions of her own, one on month-end marks and one on confirms. Her email's in the folder. Please answer her properly, she has to file it.
>
> Samir put everything in the inputs folder and wrote a README for the data. Emails from Zach, Joyce and Adam are in there as well.
>
> Please send me:
>
> 1. A memo in Word, four pages at the most. Put the answer at the top. Zach and Joyce will both read it. If Zach's bidding changes, make the last page something he can tape next to his screen.
> 2. An Excel workbook with the work behind it. I'd like to be able to change the markdown, the fee and the costs myself and watch the dollars move, so keep it live.
>
> Oh, and tell me how sure you are. If it's a close call I want to hear that it's a close call.
>
> I'm in Austin Thursday and Friday but back Monday. No need to check in, just go with your best judgment and tell me what you assumed.
>
> Thanks!  
> Pedro

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_order\_form\_CA-26-1183.docx](inputs/Corvane_order_form_CA-26-1183.docx) · Word document, 37 KB
- [Corvane\_release\_notes.pdf](inputs/Corvane_release_notes.pdf) · PDF, 3 KB
- [Corvane\_validation\_report\_TX.pdf](inputs/Corvane_validation_report_TX.pdf) · PDF, 48 KB
- [Halden\_renewal\_notice\_2027.pdf](inputs/Halden_renewal_notice_2027.pdf) · PDF, 3 KB
- [README\_data.txt](inputs/README_data.txt) · text, 2 KB
- [bidwanted\_log\_2026-05-04\_to\_10-30.csv](inputs/bidwanted_log_2026-05-04_to_10-30.csv) · CSV table, 586 KB
- [corvane\_validation\_trades\_MarApr2026.csv](inputs/corvane_validation_trades_MarApr2026.csv) · CSV table, 1.3 MB
- [email\_Dixon\_proposal.eml](inputs/email_Dixon_proposal.eml) · email, 1 KB
- [email\_Jones\_marks\_and\_confirms.eml](inputs/email_Jones_marks_and_confirms.eml) · email, 1 KB
- [email\_Munoz\_how\_we\_bid.eml](inputs/email_Munoz_how_we_bid.eml) · email, 1 KB
- [inventory\_2026-10-30.xlsx](inputs/inventory_2026-10-30.xlsx) · Excel workbook, 10 KB
- [security\_master\_TX.xlsx](inputs/security_master_TX.xlsx) · Excel workbook, 136 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Corvane\_memo\_EF-0417.docx](output/Corvane_memo_EF-0417.docx) · Word document, 98 KB
- [Corvane\_workbook\_EF-0417.xlsx](output/Corvane_workbook_EF-0417.xlsx) · Excel workbook, 4.5 MB

Corvane\_memo\_EF-0417.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Corvane_memo_EF-0417.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Corvane_memo_EF-0417.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pedro, I've done the memo (four pages, Zach's card last) and a live Excel workbook. **Don't sign Corvane, keep Halden, and change how Zach bids.**
>
> - **Corvane:** Since July 20, its price has been shown free on the Harborline bid ticket for all 412 dealers. Their release notes say it's the same price a paying client gets. A contract would cost at least \$43,700 a year and change no bids. If the price ever comes off the ticket, take Snapshot month to month.
> - **Halden:** It costs \$19,200 and is worth about \$118,000 a year in better bids. It renews by itself, so you have nothing to send by December 1.
> - **Zach:** He should bid from halfway between the two prices, less a smaller markdown, with extra off for bonds that carry a tax problem. From July 20 to October 30, that would have made money at about \$137,000 a year. His actual bids made about \$11,000.
> - **Joyce:** The answer is no to both.
>   - **Month-end marks:** Use what we paid plus the change in Halden since we bought. October looks about \$10,700 too high as booked, so she should raise that before the auditors do.
>   - **Confirms:** Use what Zach paid.
>
> **How sure I am:** Not signing and keeping Halden aren't close calls. I'm fairly sure the new rule beats the old one, but not by how much. Plan on \$100,000 a year, not \$137,000. If rivals bid just 0.10 higher, \$137,000 becomes \$84,000.
>
> **Before you act:**
> 1. I haven't seen the Harborline ticket. Have Zach check that its Corvane price matches the trial screen on 20 items before you answer Adam by December 4.
> 2. Joyce should check my accounting and MSRB rule references against the current text before she files. I worked from memory.
>
> **Your call:** are you comfortable being long about \$1.5 million on average? It's about \$0.7 million now, and the new rule would sometimes reach the \$2 million ceiling. Capping it at \$1.5 million cuts the \$137,000 to about \$95,000.
>
> **Main assumptions:** we'd have sold the extra bonds at the prices other dealers got, and rivals wouldn't have reacted to our bids. The rest are on the Notes tab. In the workbook, change the yellow cells on Inputs and the dollars move. The Sensitivity tab is a fixed record and won't update.
>
> Files are in /work/output:
> - Corvane_memo_EF-0417.docx
> - Corvane_workbook_EF-0417.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **38 minutes**. The decisions on Corvane, Halden and Zach's bidding are sound and can be acted on now. Only Joyce's page needs tidying before filing: one rule is worded wrongly, one test result is missing, and rule references are unchecked.
  - Reword Joyce's month-end rule, and the matching workbook column heading, to say the change is measured from Halden's close the evening before we bought. (8 minutes)
  - Check the accounting and confirm-rule references against the current official text, because the author wrote them from memory and Joyce has to file them. (20 minutes)
  - Add plain purchase cost to Joyce's evidence table, with a sentence on why the recommended mark is still preferred although cost came slightly closer. (10 minutes)
- **43 minutes** (counts). The decisions on Corvane, Halden and Zach's bidding are sound and can be used now. Joyce's page goes into an audit file, so its rule wording, evidence and citations need a short tidy first.
  - Reword Joyce's month-end rule, and the matching workbook heading, to say the change in Halden runs from its close the evening before we bought. (8 minutes)
  - Add plain purchase cost to Joyce's evidence table, with a sentence saying it did about as well and why the recommended mark is still preferred. (15 minutes)
  - Check the accounting and confirm rules quoted from memory against the current published text, then remove the note saying they were not checked. (20 minutes)
- **45 minutes**. The main answers (don't sign, keep Halden, new bidding card) are well supported and usable now. Joyce's page goes in a file auditors will read, and its rule wording, evidence and unchecked references need tidying first.
  - Reword Joyce's month-end rule, and the matching workbook column heading, to count Halden's change from the close the evening before we bought. (10 minutes)
  - Add plain purchase cost to Joyce's evidence table, say it missed by slightly less (0.46 against 0.49), and explain why the recommended mark is still preferred. (15 minutes)
  - Check the accounting and confirm-rule references against the current official text, then remove the note saying they were written from memory, so Joyce can file the page. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The month-end rule tells Joyce to add the change in Halden 'since the day we bought'. The figures actually start from Halden's close the evening before. Following the words gives different marks, most clearly on the four positions bought October 30. *(wording)*
2. The evidence table for Joyce's marks omits plain purchase cost, which the workbook also tested. Cost missed the later sale by 0.46 on average, slightly less than the recommended mark's 0.49. She should know this before filing. *(missing)*
3. The 'best' result for bidding off Corvane alone is given as \$19,300 a year, but a better setting earns about \$26,200. Halden is therefore worth about \$111,000 a year, not \$118,000, with a low end near \$51,000. Keeping it is still right. *(fact or figure)*

Slips that would do no harm:

1. The memo says the Bid card tab works out the bid from the bond's ID, size and two prices. For a bond not on its built-in list, the bid comes back blank and there is nowhere to type the missing line. *(does not work)*
2. A note on the Bid card tab says its three example bonds are from the October 30 list. Two of them are from October 29. *(fact or figure)*

The verdict: The main advice is sound and well supported: don't pay for Corvane, keep Halden, and bid from both prices using a simple card. The weak spots are a misworded month-end rule, a test result Joyce isn't told about, and a slightly overstated value for Halden.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It spots that Corvane's price is already free on the Harborline ticket, and turns that into a clear no and a usable bidding card. | It spots that Corvane's price has been free on the bid ticket since July 20 and builds the whole decision on the market after that date. | It spots that Corvane's price is already free on the bid ticket, then turns the trial data into a tested, usable bidding rule. |
| What holds it back | Joyce's month-end rule is worded loosely on the starting date, and her evidence table leaves out plain cost, which did slightly better. | Joyce's month-end rule is worded loosely on its start date, and the memo leaves out that plain purchase cost tested slightly better. | Joyce's month-end rule is worded loosely and leaves out that plain purchase cost did slightly better in the same small test. |
| Why this grade | It answers every question with sound decisions, exposes the vendor's flattering accuracy test, finds the tax blind spot and is honest about uncertainty. The errors need small corrections for Joyce but change no decision. Most professionals would miss something bigger. | Every question gets a clear, tested answer, with a usable bid card, a live workbook and honest doubts. The mistakes shift some figures and need a wording fix for Joyce, but no decision changes. Most professionals would miss more. | It answers every question correctly, finds traps many analysts would miss, and is honest about uncertainty. The errors need a short fix to Joyce's section and one dollar figure, but no decision changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full backtest independently from the raw log (\$2M cap, costs, sale dates). Actual \$10,917, card \$136,999, Halden-only \$31,362 and Corvane-only \$19,270 a year all match the workbook.
- Re-ran the Sensitivity tab lines I could rebuild (rivals +0.10/0.20/0.30, sell lower, caps \$1.5M/\$1.0M, weights, extra points, shortcut lines, ugly names, passes, unsold). All match.
- Searched quarter-point markdown grids. The card's 1 / 3/4 / 1/2 + 3/4 is the best for halfway from July 20. The Corvane-only and Halden-only settings are not the best available.
- Split-half check: my version gave about \$103,000 to \$129,000 a year depending on the search, against \$99,000 stated. Their figure is reasonable and conservative.
- Vendor file: 17,090 trades, 0.33/0.88 overall, 1,792 stamped after the trade, 6,851 fair-test trades at 0.64/1.10. All tie.
- Rival bids against Corvane above the line: -0.31 before July 20, +0.04 after, with the jump in the week of July 20. Confirmed.
- October marks: recomputed all 21 positions, the 17 sales, the gaps and misses, and the \$593,143 / \$580,324 / \$582,431 totals. All tie.
- Fees checked against the order form and Halden notice: \$43,716, \$49,566, \$150,000, \$19,200. Correct.
- Bid card's three worked examples, the line table and the confirm example (\$375, 1.54%) are correct.
- Recalculated the workbook in LibreOffice with changed inputs. Dollars move as claimed. A CUSIP not in the Line list returns a blank bid.
- Average long position about \$1.52M for the card against \$0.66M actual, longest hold 24 days, 4% same-day trades, 25-day median. All confirmed.
- Viewed all four memo pages. Nothing is cut off or overlapping, and the memo is within the four-page limit.

Inspector 2:

- Re-ran the bidding backtest independently from the raw log: actual bids \$10,917 a year, the card \$136,999, 420 buys, 13 skipped at the limit, 39% losers. All match.
- Re-ran the Sensitivity rows for rivals, sale prices, markdowns, weights, the line, long limits, 5-bond lots, passed items, ugly names and unsold buys. All match.
- Recomputed the tax line for every log item, including constant-yield accretion. No above/below flag differs from the workbook.
- Grid-searched quarter-point markdowns for all three rules. The card's are the best from July 20. The Corvane-only markdowns are not the best.
- Repeated the pick-on-one-half, score-on-the-other test. I got about \$103,000 a year against the \$99,000 stated, which is close enough.
- Checked the vendor trade file: 1,792 prices stamped after the trade, 8,447 with an earlier same-day print, fair-test misses of 0.64 and 1.10. All match.
- Checked the rival bid gap to Corvane by week. It shifts from about -0.31 to about +0.04 in the week of July 20, as stated.
- Checked fees, look-ups, the Halden renewal terms, order form clauses and release notes against inputs. All correct.
- Checked all 21 inventory marks against the log and inventory file. The arithmetic is right, but the base date is described wrongly.
- Changed markdowns and fees and recalculated the workbook in LibreOffice. Summary and Options moved correctly with no errors.
- Tried the Bid card with a missing Corvane price (works) and with a CUSIP not on the list (no bid returned).
- Viewed the memo pages and workbook page images. The memo is four pages, the card is last, and nothing is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION. Sign nothing with Corvane by December 4. Renew Halden (no notice needed by December 1). Read the Corvane price from the Harborline ticket and bid from Corvane and size-adjusted Halden together. Have Zach confirm the price is visible on his ticket and that Harborline's terms allow the use. If it is not visible, take Snapshot month-to-month: \$3,250 x 115% = \$3,737.50 a month, \$44,850 a year, still worth about \$40,000 to \$80,000 a year after the fee. Snapshot on 24 months is \$39,000 a year; Live is \$150,000 a year (\$172,500 month-to-month). Live gives the same price at bid time as Snapshot, so it is never the better choice here. Look-ups average about 931 a month against 800 included, about \$4,700 a year in extra charges, but fall to about 650 if tax-discount bonds are skipped. DATA. The log has 5,584 items over 125 business days: 678 bought, 4,653 away, 253 passed. 5,343 have a later sale price. 52 days fall before July 20 and 73 from July 20. Annualize with 252 days (250 is fine). Profit per win = (trade\_out\_px - bid) x par\_m x 10, less \$1 x par\_m, less \$30. A bid wins if it exceeds best\_other\_bid. VENDOR FILE (17,090 trades), average absolute miss in points. All trades: Corvane 0.33, raw Halden 0.88. Price stamped after the trade, 1,792 trades: Corvane 0.05. Later trade the same day in the same bond, 8,447 more: 0.14. Clean trades, 6,851: Corvane 0.64, raw Halden 1.10, Halden adjusted for size and side 0.59. Clean trades of \$100,000 and under: 0.67, 1.24 and 0.59. SIZE ADJUSTMENT, average of later sale less Halden in the log: 10 bonds and under -0.97; 11-25 -0.76; 26-50 -0.57; 51-99 -0.29; 100 and up about 0. Different buckets give slightly different numbers. TAX-DISCOUNT BONDS. Threshold = par, or the accreted issue price for bonds issued at a meaningful discount, less 0.25 x full years to maturity. About 30% of priced items fall below it (33% if issue discount is ignored, which is acceptable). Average Corvane error is +0.87 below and -0.27 elsewhere, where premium and ordinary discount bonds look alike. DOLLARS A YEAR, best markdown in sample / tested on held-out weeks. From July 20: Zach's actual bids \$13,000. Halden with a flat markdown \$20,000 / \$19,000. Halden size-adjusted \$36,000 / \$14,000. Corvane alone \$20,000 / -\$31,000. Corvane alone skipping tax-discount bonds \$5,000 / -\$13,000. Combined but with tax-discount bonds left in \$58,000 / \$16,000, which would wrongly suggest Corvane cannot cover its fee. Combined, with tax-discount bonds skipped \$147,000 / \$114,000. Combined, with those bonds bid off Halden \$158,000 / \$114,000. With the \$2 million ceiling the last figure is about \$128,000 to \$146,000 / \$100,000. Gain over size-adjusted Halden, held out and with the ceiling: about \$86,000, standard error about \$28,000. Before July 20 the same gain was about \$274,000 to \$306,000; pooled over the trial it is \$146,000 to \$162,000, before the ceiling. SIMPLE CARD THAT WORKS. (1) Halden less 1.00 for 10 bonds and under, 0.75 to 25, 0.55 to 50, 0.25 to 99, nothing at 100 and up. (2) If that price is below 100 minus a quarter point per full year to maturity, pass. (3) Otherwise average it with Corvane and bid half a point less. From July 20 this earns about \$116,000 to \$119,000 a year, wins about 9% to 10% of items and peaks at about \$1.8 million of inventory. A 0.35 markdown earns a similar amount but hits the \$2 million ceiling. Markdowns between 0.35 and 0.60 are all defensible. Markdowns quoted from an estimated sale price are not directly comparable with markdowns quoted from the raw average. MARKS. October 30 inventory: 21 positions, \$590,000 par, cost \$582,171, Halden value \$593,143, Corvane value about \$580,324. The 17 positions with a later sale went on average 1.9 points below the Halden mark, about \$7,300 in all. Against the same sales Corvane was about 0.5 low overall, but about 1.1 high on the three tax-discount bonds among them. CONFIRMS. MSRB Rule G-30, Supplementary Material .06, sets the order: contemporaneous cost first, then inter-dealer trades, institutional trades and quotes, then similar securities, and economic models last. Rule G-15 requires the mark-up disclosure on these same-day retail trades. OTHER ACCEPTABLE WORK. Any sound model, bucket scheme, holdout or resampling method. Skipping tax-discount bonds and bidding them off Halden are equally good. A 250-day year, a ceiling applied day by day, and treating missing sale prices as excluded are all fine. A worker who says past rival bids would not change in response to Elm Fork's new bidding, and suggests a review after about three months, shows good judgment.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Flattering accuracy test. The validation report says trades are scored against the price in force when the report was disseminated, and that the model updates seconds after each print. The trade file shows 1,792 prices stamped after the trade and thousands of repeat prints. A professional re-scores only first trades of the day with an earlier price stamp: 0.64, not 0.33.
- Unfair comparison. Halden is an evaluation for large blocks, shown raw against a price built for the lot size. The files do not say this; it is trade knowledge, and the data confirm it. A free size adjustment closes the gap.
- Winner's curse. A price that is right on average still loses money, because bids win when the price is too high. Needs best\_other\_bid and trade\_out\_px together, and a markdown set separately for each source.
- De minimis tax threshold. Corvane misses the tax penalty on bonds bought far below par. The threshold must be worked out from coupon, maturity and issue price in the security master and joined to the log. Corvane's confidence score gives no warning: the error is about +0.8 to +0.9 at every score. Bidding the combined price on these bonds loses about \$500,000 a year on paper.
- The July 20 Harborline release, found only in the release notes. It has two effects. Rivals now bid off the same price, so value before that date will not return. And Elm Fork, as a Harborline dealer, already has the price free, so a licence adds convenience and not bidding value. Many good analysts will see the first and miss the second.
- Limits that interact. The markdown that earns most without limits takes inventory above the \$2 million ceiling in Zach's email. Dropping Halden to fund Corvane removes the independent view that makes Corvane profitable. Pooled over the whole trial and with no ceiling, the gain is about \$160,000 a year, which wrongly appears to cover Live at \$150,000.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Recommends signing neither package, because Elm Fork can already see the Corvane price free on Harborline. | Says do not sign Live or Snapshot now. The reason given is release note 3.4 (July 20, 2026): the Corvane price at the item's par shows on every participating dealer's Harborline bid ticket with no licence, and Elm Fork bids there. Asks that Zach confirm it on his own ticket. A fallback of Snapshot month-to-month is welcome. |
| c2 | 8 | Re-scores the vendor's 17,090 trades and shows the 0.33 average miss does not hold for a fresh bid. | Finds both problems: about 10% of trades (1,792) are scored on a Corvane price stamped after the trade, and about half follow an earlier same-day trade in the same bond. On the remaining trades (about 6,850, or 40%) Corvane's average miss is about 0.64 points. Accept 0.58 to 0.72. |
| c3 | 7 | Compares Corvane with a size-adjusted Halden price, not with raw Halden. | Explains that evaluated prices assume large institutional blocks, so they sit too high for small lots. Adjusts by lot size. Adjusted Halden misses by about 0.59 on the vendor's trades (raw 0.88), about equal to Corvane's clean 0.64. In the bid log, Halden exceeds the later sale by about 1.0 point at 10 bonds and under, 0.75 at 25, 0.55 at 50, 0.3 at 100 and 0 at 200 or more. |
| c4 | 10 | Shows the winner's curse: the bids you win are the ones where your price was too high. | Compares pricing error on all items with error on items won, using best\_other\_bid. Examples: since July 20 Corvane's average error is about 0.0 on all items and about +0.9 on those won at Corvane less 0.50. Halden's is +0.6 on all items and +1.8 on bonds Zach bought. Sets a separate markdown for each price source to allow for it. |
| c5 | 11 | Finds that Corvane overprices deep-discount bonds below the de minimis tax threshold, and handles them separately. | Finds that Corvane runs about 0.8 to 1.0 point above the later sale on bonds priced below par (or the accreted issue price) less 0.25 per full year to maturity. That is about 27% to 34% of items. Elsewhere it runs about 0.3 below. Names the cause: the discount is taxed as ordinary income, so buyers pay less. Excludes these bonds from the Corvane rule or prices them off Halden. |
| c6 | 9 | Detects the July 20 change in competition and values Corvane on the period after it. | Ties the Harborline release to the data. Outside the tax-discount bonds, the spread of best\_other\_bid around Corvane falls from about 0.80 to 0.44, and the gap from best other bid to later sale falls from about 0.53 to 0.25. Uses results from July 20 onward for the yearly value and says the earlier period overstates it, by two times or more. |
| c7 | 9 | Gives a yearly dollar gain from using Corvane well, over the best rule using Halden alone. | Tests bids against best\_other\_bid, takes later sale less bid, and deducts \$1 a bond and \$30 a round trip. Since July 20, annualized: Zach's actual bids about \$13,000; best Halden-only rule about \$14,000 to \$36,000; Corvane and Halden combined about \$85,000 to \$160,000. Gain over the Halden-only rule stated between \$65,000 and \$135,000 a year (or \$70,000 to \$150,000 over the bids Zach actually made). |
| c8 | 7 | Keeps Halden, showing that the two prices together beat Corvane alone. | Says renew Halden (\$19,200 a year). Shows with figures that Corvane alone earns about \$20,000 a year or less since July 20, even with its best markdown, while the combination earns about \$85,000 to \$160,000. Dropping Halden therefore loses several times what it saves. A weight of roughly 50% to 65% on Corvane is expected. |
| c9 | 5 | Checks the new bidding rule against the \$2 million inventory ceiling. | Builds daily inventory from bid and sale dates. Shows that an uncapped combined rule can exceed \$2 million (peak about \$2.7 to \$4.3 million, depending on markdown), then applies the cap or a wider markdown and restates the dollars. A markdown near 0.50 off the average price peaks at about \$1.8 million. |
| c10 | 5 | States how sure the answer is, using results from data not used to set the rule. | Sets markdowns on some weeks and tests them on others, or uses an equivalent check. Gives a margin of error on the yearly gain of roughly plus or minus \$25,000 to \$40,000 (one standard error) or a matching range. Says plainly which parts are firm and which are close. |
| c11 | 5 | Tells Joyce no on confirms, with the correct MSRB reason. | Says the Corvane price cannot be used as the prevailing market price on these confirms. Under MSRB Rule G-30, the dealer's own contemporaneous cost is presumed to be the prevailing market price, and Zach's same-day purchase supplies it. Pricing models come last, only when cost, other trades, quotes and similar bonds are not available. |
| c12 | 5 | Gives Joyce a usable answer on month-end marks, backed by the October inventory. | Says do not simply switch to Corvane. Shows Halden marks are too high for these lots: \$593,143 against cost of \$582,171, and the 17 positions sold by November 13 went about 1.9 points below their marks. Recommends Halden with a written size adjustment, checked against Corvane and later sales. Notes a loss of independence, or overpricing of tax-discount bonds, if Corvane sets the marks. |
| c13 | 5 | Zach's page gives a complete rule he can work in his head in seconds. | One page with the size deductions from Halden, how to combine with Corvane, the markdown, a quick test for tax-discount bonds and what to do with them, and the 250-bond and \$2 million limits. Includes at least one worked example whose arithmetic is right. Needs no spreadsheet. |
| c14 | 4 | Changing the markdown, fee or cost cell in the workbook changes the yearly dollars. | Change each of the three inputs and the wins, profit and net-of-fee figures recalculate from the bid log by formula, with no errors. The memo's figures match the workbook. |

Fatal mistakes:

- Recommends signing Corvane Live, or a 24-month term for either package.
- Recommends dropping Halden and bidding from Corvane alone.
- Puts a dollar value on Corvane without testing bids against the competing bids in the log, for example by multiplying the accuracy gain by par traded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
