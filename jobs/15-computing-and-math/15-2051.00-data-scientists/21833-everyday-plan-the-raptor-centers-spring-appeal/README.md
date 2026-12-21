# Plan the raptor center's spring appeal mailing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21833

> **O\*NET task:** Identify solutions to business problems, such as budgeting, staffing, and marketing decisions, using the results of data analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which donors get a nonprofit's spring fundraising letter, and which version, within a \$6,500 budget, then produce the circulation plan and the mail file. |
|:---|:---|
| Employer (invented) | Crow Creek Direct LLC (eight-person fundraising mail shop), Cheyenne, WY |
| To hand over | Excel circulation plan and CSV mail file |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Lodgepole Creek Raptor Center: spring appeal**  
> Thurs 4/16/26. Me, Ruben, Linda Tucker (by phone). Typed between calls, sorry for the mess.
>
> - Spring appeal (S26) drops Mon May 18. Linda has **\$6,500 for everything**: printing, postage, and our flat \$1,250 fee. No wiggle room, her board already voted it.
> - Can't mail everybody for that and shouldn't anyway. Goal is the most net money back from this one mailing.
> - Letter (L) or photo card (P)? Linda loves the photo card. Ruben says it costs too much. We split the fall mailing between them, so let's go by that. Could be one for some people and the other for the rest.
> - Her board wants lapsed donors back. **At least 1,500 pieces have to go to lapsed (C, D, E)**, even if that brings in less. She wants to know what that rule costs her.
> - Ruben has the Ames quote. Ingrid sent a fresh export yesterday.
>
> **ACTION: Zach. Decide who gets mailed and which package. By Wed 4/22, please.**
>
> 1. **Circulation plan, Excel.** First sheet is for Linda to show her board treasurer, so one printed page, plain English: how many we mail, who gets what, what it costs against the \$6,500, what we expect back, and the cost of the lapsed rule. Behind that, every cell, including the ones we skip: households available, pieces, package, expected response and average gift, gross, cost, net. Show where the forecast comes from too, Linda will ask.
> 2. **Mail file, CSV**, per the house rules, ready for Ruben to send to Ames.
>
> The two have to match to the piece. I'm sending the plan to Linda the minute I get it, so no loose ends in there please.
>
> Everything's in the folder: donors, gifts, mail history, Ingrid's notes, house rules, quote.
>
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Ames\_quote\_26-0418.pdf](inputs/Ames_quote_26-0418.pdf) · PDF, 3 KB
- [LCRC\_donors\_20260415.csv](inputs/LCRC_donors_20260415.csv) · CSV table, 388 KB
- [LCRC\_gifts\_20260415.csv](inputs/LCRC_gifts_20260415.csv) · CSV table, 791 KB
- [LCRC\_mail\_history\_S24-Y25.csv](inputs/LCRC_mail_history_S24-Y25.csv) · CSV table, 478 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [house\_select\_rules\_rev9.docx](inputs/house_select_rules_rev9.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LCRC\_S26\_circulation\_plan.xlsx](output/LCRC_S26_circulation_plan.xlsx) · Excel workbook, 36 KB
- [LCRC\_S26\_mailfile.csv](output/LCRC_S26_mailfile.csv) · CSV table, 110 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Marisol,
>
> The circulation plan and the mail file are done, and they match to the piece: 4,649 households in both, keycode by keycode. The first sheet prints on one page for Linda's treasurer.
>
> **The plan**
>
> | | Households | Package |
> |---|---|---|
> | Active, last gift \$50 and up | 1,541 | Photo card |
> | Active, last gift under \$50 | 1,583 | Letter |
> | Lapsed, last gift \$50 and up | 1,214 | Photo card |
> | Lapsed, last gift \$25 to \$49.99 | 311 | Letter |
>
> - **Cost:** \$6,499.75 of the \$6,500, including our fee.
> - **Expected back:** about 340 gifts worth \$23,988, leaving \$17,488 after costs. A few large gifts swing that, so a fair range is \$12,000 to \$24,000.
> - **Lapsed rule:** it costs Linda about \$183. Even without it, 1,073 lapsed donors would be worth mailing.
>
> **Letter or photo card**
> - **\$50 and up:** last fall 6.5% answered the card and 3.5% the letter. The letter half ran below its usual rate, so I forecast the card at 1.5 times the letter, not the 1.87 the raw split shows.
> - **Under \$50:** it was a tie, so those donors get the letter, which costs less.
> - **If Linda wants the card for everyone:** that fits the budget, mails 4,386, and comes out only about \$200 behind. That gap is too small to be sure of. All letters would come out about \$4,500 behind.
>
> **My choices**
> - I mailed 1,525 lapsed, not 1,500, so the final suppression pass doesn't drop us below the rule. The extra 25 cost about \$13.
> - The forecast counts only gifts that came back with a keycode, per the house rules, and adjusts fall and year-end results to spring levels.
>
> **For Ruben**
> - Ames needs the final file by Friday, May 1.
> - The Ames quote expires May 15, three days before the drop. Please have him get the price confirmed in writing before then, because the plan has only 25 cents to spare.
> - Postage of \$887.96 is due before the drop.
>
> Files are in output/:
> - LCRC_S26_circulation_plan.xlsx
> - LCRC_S26_mailfile.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the mailing list from the raw files and it matched exactly. Costs fit the budget and the forecast is sound. The lapsed rule's cost is about \$16 high, explained further back, and changes no decision.
- **Nothing** (counts). The mailing list follows the house rules, matches the plan to the piece and fits the budget. The quoted cost of the lapsed-donor rule is about \$16 high, too little to change any decision.
- **Nothing**. The mailing list matches the plan to the household, follows the house rules and stays within \$6,500. The lapsed-donor rule's cost is overstated by about \$16 on a \$17,488 forecast, which changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The board page says the 1,500 lapsed-donor rule costs about \$183. The rule alone costs about \$167. The other \$16 comes from mailing 25 extra lapsed donors and a package choice, which only the back sheets explain. *(fact or figure)*

The verdict: A sound plan, ready to send: it stays within \$6,500, meets the lapsed-donor rule, forecasts cautiously and matches the mail file to the piece. Its one slip is overstating the cost of the lapsed rule by about \$16, which changes no decision.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The forecast uses all six mailings, adjusts for season, tempers the photo card's test result, and matches the mail file to the piece. | The plan and mail file match to the piece, follow every house rule, and rest on a careful, season-adjusted forecast from past mailings. | The plan and mail file match to the piece, follow every house rule, and land 25 cents under the \$6,500 budget. |
| What holds it back | The board page blames the full \$183 on the lapsed rule, though about \$16 of it comes from the planner's own choices. | The board page's \$183 cost for the lapsed rule includes about \$16 from other choices, explained only on the back sheets. | The board page's \$183 lapsed-rule cost includes about \$16 from mailing extra lapsed donors and a package choice, explained only on back sheets. |
| Why this grade | The plan fits the budget, meets the lapsed rule and follows every house rule. My recount of eligible donors, keycodes and ask amounts found no errors. The board page is plain, and the forecast is more careful than most. | Donor counts, selection, ask amounts and costs all checked out, and the plan stays 25 cents under budget. It handles the photo card test cautiously and gives the treasurer a clear page. Most professionals would slip somewhere here. | I rebuilt the eligible list, donor groups and ask amounts, and everything matched. The forecast adjusts for season and discounts a flattering test result. Marisol could send the plan today; most professionals would leave something to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the mailing list from the donor records and it matches exactly; costs fit the budget and the forecast is sound. The \$13 overstatement and loose wording about lapsed donors would not change anyone's decision.
- **Nothing** (counts). The mailing list follows the house rules exactly and matches the plan, which stays within budget. The rule's cost is overstated by \$13 and one sentence is loosely worded, but neither changes any decision.
- **Nothing**. The mailing list follows every house rule, matches the plan exactly and stays within budget. The lapsed-rule cost is about \$13 high and one sentence is loosely worded, but neither would change the board's decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The board page and message say the 1,500 lapsed-donor rule costs about \$183. That figure includes about \$13 for 25 extra lapsed donors the planner chose to add. The rule itself costs about \$170. *(fact or figure)*
2. The board page and message say 1,073 lapsed donors would be worth mailing without the rule. That is only how many the budget reaches. By the workbook's own figures, 1,581 would bring in more than their printing and postage. *(wording)*

The verdict: A sound, ready-to-send plan: it stays inside \$6,500, meets the lapsed-donor rule, picks the right package for each group, and matches the mail file exactly. The only flaws are small: the rule's cost is overstated by \$13, and one sentence is loosely worded.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | The plan and mail file match exactly, follow every house rule, and rest on a careful forecast that does not oversell the photo card. | It picks letter or photo card by gift size from the fall test, adjusted cautiously, and spends the budget to within 25 cents. | It picks the right package for each donor group, respects price breaks and the budget, and ties plan and mail file to the piece. |
| What holds it back | The stated cost of the lapsed rule, \$183, includes about \$13 for 25 extra donors the planner chose to add. | The lapsed-rule cost of \$183 includes about \$13 for 25 extra donors the planner chose to add, which the board page does not say. | The stated \$183 cost of the lapsed rule includes \$13 from the planner's own extra names, and the 1,073 figure is loosely worded. |
| Why this grade | The mailing list checks out name by name, the cost lands under budget, and the board page is clear and printable. The forecast is cautious and explained. The only slips are a few dollars and one loose phrase. | I rebuilt the mailing list from the raw files and it matched exactly: eligibility, donor groups, ask amounts and counts. The forecast is careful and explained, the board page is plain, and the only slips are trivial. | Both files can be used as sent. The budget, lapsed minimum and house rules are met, the forecast is cautious and explained, and alternatives are compared. The only slips are small wording points worth a few dollars. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the eligible file from the donor and gift exports under house rules 1 and 2: all 8 suppression counts, the 8,948 available and all 20 cell counts match exactly.
- Mail file: 4,649 unique eligible households. Keycode cells, ask amounts, sort order, columns, file name and the part-cell picks in A1 and C2 are all correct (0 differences).
- Mail file against plan: the count for every keycode agrees.
- Recounted pieces and keyed gifts by cell for all six mailings, plus the Fall 2025 card/letter split and average gifts: all match the Forecast basis sheet.
- Recalculated the strength factors, reply rates, the 1.50x and 1.87x card ratios, gross and net: all match.
- Recalculated Ames pricing, brackets, setup, postage, file prep and fee: \$6,499.75 is right.
- Ran an integer optimiser over the price brackets: no-rule plan \$17,671, letter-only \$13,022 and card-only \$17,296 all confirmed. The chosen plan is within about \$14 of the best possible, even allowing split packages.
- Ran my own simulation of the net range: with moderate uncertainty it gives about \$12,000 to \$24,000 at 80%, which supports the stated range.
- Significance of the card's lead at \$50 and up: p is about 0.0002, so 'less than once in a thousand' holds.
- Checked all page images: the board page fits on one page and is readable, with no cut-off text.
- Checked the quote dates, file deadline and postage statement in the message against the quote: correct.

Inspector 2:

- Rebuilt the select from the donor and gift files under the house rules: 8,948 households available. All 20 cell counts and every exclusion count match.
- Mail file: 4,649 rows with no duplicates or ineligible households. Every cell, keycode and ask amount is correct, and the sort order and file name follow the rules.
- Part-mailed cells A1 (293) and C2 (311): the right households were taken in the house split order, and the cutoff dates are correct.
- Plan against mail file: counts match for all 13 keycodes.
- Costs recalculated from the Ames quote: the brackets, setup, postage and fee are right, and the total is \$6,499.75.
- Forecast inputs recounted from the mail history and gifts: pieces, keyed gifts, average gifts and past appeal totals all match.
- Fall 2025 package test recounted: \$50 and up is 98 of 1,497 for the card and 53 of 1,515 for the letter. Under \$50 is 145 of 2,579 and 136 of 2,524. All as stated.
- Ran an integer optimiser on the plan's own forecast. This plan is within about \$3 of the best possible, as it discloses. The no-rule, letter-only and card-only plans are each the best under their conditions.
- Simulated the net result: about \$12,100 to \$24,000 eight times in ten, which supports the stated range.
- Checked the 25-piece lapsed cushion against new gifts in the same weeks of past years: 0 to 4 similar lapsed donors gave, so the cushion covers that.
- Looked at the page images of the board, cell plan, comparison and forecast pages: the board sheet prints on one page and the text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Households available to mail: 8,948 of 10,600, after removing flagged records (deceased, do\_not\_mail, bad\_address, managed, monthly, year\_end\_only), event-only households and anyone whose last gift is 60 days or less before 5/18/2026. By cell: A1 815, A2 748, A3 509, A4 389, B1 572, B2 542, B3 360, B4 283, C1 347, C2 367, C3 254, C4 184, D1 294, D2 312, D3 204, D4 149, E1 826, E2 814, E3 556, E4 423.
   - The work **agrees**
2. Fall 2025 package test, coded gifts only. Last gift \$50 and up: photo card 98 of 1,497 (6.5%), \$7.21 per piece, against letter 53 of 1,515 (3.5%), \$3.39 per piece (z about 3.8), so the photo card easily covers its roughly \$0.35 to \$0.39 extra per piece. Under \$50: 5.6% and \$1.22 against 5.4% and \$1.20, so no gain and the letter is right.
   - The work **agrees**
3. Cost: fixed \$1,250 fee + \$95 file prep + setup \$385 (L) and \$540 (P). Per piece with \$0.191 postage: L \$0.703 at 1,000-2,499, \$0.659 at 2,500-4,999, \$0.622 at 5,000+; P \$1.129 at 1,000-2,499, \$1.052 at 2,500+.
   - The work **agrees**
4. Best plan inside \$6,500 with the lapsed rule: 4,649 pieces for \$6,499.74. Photo card, 2,755 pieces: all of A3, A4, B3, B4, C3, C4, D3, D4, E4. Letter, 1,894 pieces: all of A2 and B2, 318 of A1, 286 of C2. Skip B1, C1, D1, D2, E1, E2, E3. The same plan comes out of raw spring+fall cell averages, a smoothed recency-by-amount model, and all appeals pooled. Using spring appeals only moves the marginal pieces from A1 and C2 to E3 on the photo card. Other choices at the margin are fine if total cost is \$6,500 or less, lapsed pieces are 1,500 or more, and each package has at least 1,000 pieces.
   - The work **agrees**
5. Forecast with spring and fall letter history by cell and the fall test lift: gross about \$34,000, net about \$27,500 after all costs. A smoothed model gives about \$32,200 gross and \$25,800 net. Including year-end appeals without adjusting for season overstates it (about \$40,000 gross), because year-end letter response runs about 7% to 9% against about 5% in spring. About \$22,000 to \$30,000 net is a defensible range, since the photo card lift rests on 151 gifts.
   - The work **differs, and the work is right**: The \$34,000 method overpredicts last fall's actual card income by a third; the work's lower, disclosed card lift fits better.
6. Cost of the 1,500 lapsed-piece rule: small, about \$60 to \$170 of net depending on the forecast method (zero on spring-only history). Without it the best plan already mails about 1,214 lapsed pieces; the rule swaps 286 A1 letters for 286 C2 letters.
   - The work **differs, and the work is wrong**: Its \$183 includes 25 voluntary extra pieces; on its own forecast the rule costs about \$170.
7. Mail file: one row per household, 4,649 rows matching the plan by keycode, e.g. S26A3P 509, S26A2L 748, S26A1L 318. Columns donor\_id, keycode, ask1, ask2, ask3; split cells take the most recent last gift first; ask1 is the last gift rounded up to \$5 with a \$15 floor, ask2 1.5x and ask3 2x ask1 rounded up to \$5. A last gift of \$25 gives 25, 40, 50.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
