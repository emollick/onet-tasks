# Redo the web order fraud screening rules

[All jobs](../../../README.md) › [Protective service](../../README.md) › [Retail Loss Prevention Specialists](../README.md) › everyday assignment for O\*NET task 17579

> **O\*NET task:** Recommend methods to reduce potential financial fraud losses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a music shop's online order fraud rules against six months of orders and disputes, then recommend a new rule set the owner can approve. |
|:---|:---|
| Employer (invented) | Ormewood Music & Pro Audio, Atlanta, GA |
| To hand over | Word recommendation with new screening rules sheet, and Excel backtest workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **5 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, 5 minutes; three more on the confirmed mistake: 5 minutes, 5 minutes, 6 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#web-fraud** | Wednesday, February 18, 2026
>
> **Kelly Yoshida** 9:12 AM  
> Morning Martha! So Lawrence saw the web chargeback line in the year-end and about fell out of his chair. He's asking what we can change so we stop eating these
>
> **Kelly Yoshida** 9:13 AM  
> Can you redo our web order screening rules? Same sheet we've had since 2024, and I don't think it's catching the right stuff anymore. I've got him Monday the 23rd, and if he says yes Brian keys them in for March 2
>
> **Kelly Yoshida** 9:17 AM  
> Dropping files here: July to Dec web orders, Pamela's dispute log (her cost figures are on the 2nd tab), the current sheet, and CartHarbor's page on what the rules can do
>
> **Omar Hussain** 9:21 AM  
> I'm working about 2 holds a day and that's really my limit, averaged out. A lot of them are regulars buying something big, or a church ordering 10 packs of strings 🙃
>
> **Kelly Yoshida** 9:24 AM  
> Right, so no more than 2 a day for Omar please. Also no money for a paid fraud service this year, so it has to work on the plan we have. And Lawrence won't go for making every customer verify at checkout. Some is fine
>
> **Christine Lane** 9:31 AM  
> From Chamblee: please don't slow down every pickup!! We promise 2 hours. I'm ok with the counter checking something though, just tell us what
>
> **Kelly Yoshida** 9:36 AM  
> OK so what I need by end of day Friday:
>
> 1. A Word doc I can hand Lawrence. Your recommendation up front, 2 pages max: what fraud cost us, what you'd change, what it would have saved and what it costs us in holds and annoyed customers. Then the new rules sheet behind it, same layout as the old one, starting on its own page so I can pull it for Brian and Omar
> 2. The Excel with your numbers, old rules vs new ones run against those orders. Pamela will want to look
>
> Thank you!! 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CartHarbor\_Order\_Screen\_rule\_reference.pdf](inputs/CartHarbor_Order_Screen_rule_reference.pdf) · PDF, 5 KB
- [WS-3\_Web\_Order\_Screening\_Rules\_2024-06.docx](inputs/WS-3_Web_Order_Screening_Rules_2024-06.docx) · Word document, 38 KB
- [web\_card\_dispute\_log.xlsx](inputs/web_card_dispute_log.xlsx) · Excel workbook, 12 KB
- [web\_orders\_2025-07\_to\_2025-12.csv](inputs/web_orders_2025-07_to_2025-12.csv) · CSV table, 816 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Web\_Fraud\_Recommendation\_and\_WS-3\_Rules\_2026-03.docx](output/Web_Fraud_Recommendation_and_WS-3_Rules_2026-03.docx) · Word document, 41 KB
- [Web\_Order\_Rules\_Test\_2025-07\_to\_2025-12.xlsx](output/Web_Order_Rules_Test_2025-07_to_2025-12.xlsx) · Excel workbook, 1.5 MB

Web\_Fraud\_Recommendation\_and\_WS-3\_Rules\_2026-03.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Web_Fraud_Recommendation_and_WS-3_Rules_2026-03.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Web_Fraud_Recommendation_and_WS-3_Rules_2026-03.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Kelly, the Word doc for Lawrence and the Excel for Pamela are done. The memo is two pages, and the new WS-3 starts on its own page so you can pull it for Brian and Omar.
>
> **Recommendation:** replace the four current rules with five. Most of the new ones send certain first-time buyers to their card's bank to confirm the purchase at checkout. CartHarbor calls this step-up, and it's on the plan you have.
>
> | July to December orders | Current rules | New rules |
> |---|---|---|
> | Fraud orders stopped, of 59 | 13 | 54 |
> | Fraud loss, with fees | \$33,157 | \$3,768 |
> | Orders held for Omar | 337 (about 2 a day) | 0 in the test |
> | Good customers held or asked to confirm | 321 held | 155 asked (3% of orders) |
>
> - **Where the fraud was:** 20 of the 46 fraud orders we paid for were pickups or e-gifts, which nobody screens today.
> - **Christine:** no pickup gets held unless one email uses two cards in a day. For web pickups of \$250 or more paid by card, the counter checks ID and the card. That is a little over one a day per store.
> - **Lawrence's number:** \$33,157 won't match his year-end line. It leaves out non-fraud disputes, ones we won, and May and June orders.
>
> **Please check before March 2**
> 1. Can CartHarbor and Tidewell confirm step-up works on all four card brands? I assumed it does, and 13 of the 54 stopped orders were Amex or Discover. If it doesn't, use the same rules with Hold, at about 1.3 holds a day.
> 2. Does the pickup screen or slip show the card's last four digits? The counter check needs them.
> 3. Can Tidewell give Omar the card banks' phone numbers? The new sheet says a reply from the phone or email on the order no longer clears a hold.
> 4. Can Brian look up the block list addresses? The export only has stand-in codes, so I listed the order numbers.
>
> **The savings are a best case.** They count every order sent to the bank as fraud we don't pay for. If step-up only does as well as our holds did, the saving is about \$20,700 instead of \$29,400. I also set the limits after seeing these orders, so check results in June.
>
> **One customer to look at:** the buyer on W59525 disputed a \$439 order as fraud, and we lost. They have ordered twice since, including \$299.99 on December 30. I left them off the block list because it's their home address, so you'll need to decide whether to keep selling to them.
>
> The approval and keyed-by lines are blank for signing.
>
> Files are in output/:
> - Web_Fraud_Recommendation_and_WS-3_Rules_2026-03.docx
> - Web_Order_Rules_Test_2025-07_to_2025-12.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 2 |
| Without it | 25 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, savings and rules sheet are sound and fit every limit in the request. The faults found are a narrow column, a rounded dispute delay, a thin timing note and little-used test inputs. None changes Monday's decision.
- **Nothing** (the middle answer). I reran the main figures from the original orders and they match. The rules fit the current plan and Omar's limit, and can be keyed in. The known slips are small and change neither the decision nor the savings.
- **Nothing**. The main figures hold up against the order data, the memo fits two pages, and the rules fit the current plan and Omar's limit. The known slips are small and would not change Lawrence's decision or what Brian sets up.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **18 minutes**
  - On the Inputs tab, turn the three old-rule limits into fixed, unshaded cells and reword the note: only the new rules can be rerun; the old-rules column shows what actually happened. (10 minutes)
  - Add a sentence to the year-end note saying 15 of the 46 losses, about \$10,400 before fees, were disputed in January or February 2026, after checking the dispute log dates. (8 minutes)
- **25 minutes** (counts)
  - On the Inputs sheet, remove the yellow from the three old-rule limits, mark them as fixed history, and reword the note so it promises reruns only for the remaining inputs. (15 minutes)
  - Count the 2026-dated fraud disputes in the log, then add a sentence to the Word note saying 15 losses, about \$10,400, were disputed after year end. (10 minutes)
- **27 minutes**
  - Make the three old-rule limits locked, non-yellow reference figures, and reword the Inputs note to say old-rule results are what actually happened and only the other inputs rerun. (15 minutes)
  - Total the fraud losses disputed in January and February 2026 from the log, then add that 15-case, roughly \$10,400 gap to the memo's year-end note and the workbook's reconciliation. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says changing any yellow input reruns the test. Changing an old-rule limit updates holds and Omar's time, but fraud stopped, fraud losses and lost sales stay frozen, so the old-rules column gives a wrong total. *(does not work)*
2. The note on why the fraud figure won't match the year-end line omits the biggest timing gap it could show: 15 of the 46 losses, about \$10,400, were not disputed until January or February 2026. *(missing)*

Slips that would do no harm:

1. The memo and workbook say disputes take about seven weeks to arrive, and the workbook calls that the average. The log averages 43 to 45 days, a little over six weeks. The advice to check in June still holds. *(fact or figure)*
2. On the workbook's Disputes tab, the total of the fee column shows as ### because the column is too narrow. It should read \$1,280.00; the value underneath is correct. *(layout or craft)*

The verdict: A clear recommendation with a usable rules sheet; its main fraud, hold and savings figures check out against the order and dispute files. The weak spots are old-rule inputs that only partly rerun the test and an incomplete explanation of the year-end gap.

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
| What it does best | It finds where the fraud really happens and fixes it with rules the current plan can run, proven against every order. | It aims bank checks at risky first-time orders, stopping 54 of 59 past frauds while nearly emptying Omar's hold queue on the existing plan. | It finds where fraud slips through and replaces the holds with targeted bank checks that respect every limit the team set. |
| What holds it back | Changing the old-rule limits in the workbook leaves fraud losses frozen, though it promises a full rerun, and the year-end mismatch note omits late disputes. | The workbook promises a full rerun when inputs change, but the old-rules fraud figures stay frozen, so Pamela could get a wrong total. | The workbook promises a full rerun, but changing old-rule limits leaves fraud losses frozen, so Pamela could get a wrong comparison. |
| Why this grade | The owner gets a clear decision in two pages, the rules are ready to key in, and every limit staff set is respected. The main figures hold up; the mistakes touch side uses, not the recommendation. | The two-page case is ready for the owner, the rules sheet can be keyed as written, and every limit in the request is met. The confirmed mistakes sit in side notes and what-if inputs, not the recommendation. | Lawrence gets a clear two-page case with reconciled figures and honest risks, and Brian gets rules he can key in. The faults affect a what-if feature and a side note, not the recommendation or main numbers. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, rules sheet and test numbers answer the request and hold together. The faults are small: Brian would simply switch off an old rule when the system stops him, and the dispute timing doesn't change the advice.
- **Nothing** (the middle answer). The main figures hold up when rerun against the orders, and the advice fits every limit given. The wrong switch-over order would show itself at the ninth rule, and Brian would simply turn an old one off first.
- **5 minutes**. The recommendation, figures and new rules are sound and answer everything asked. One setup instruction can't be followed as written because it exceeds the store's rule limit. The other slips change nothing anyone would do.
  - Rewrite the setup steps on the rules sheet so Brian switches off at least one old rule before adding the fifth new one, because the plan allows only eight. (5 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Rewrite the keying step on the rules sheet: switch off at least one old rule first, add the five new ones, then switch off the rest, noting the eight-rule limit.
- **5 minutes** (counts). Rewrite the keying steps so Brian switches off at least one old rule before adding the fifth new one, and state the plan's limit of eight active rules.
- **6 minutes**. Rewrite the "For keying" steps so Brian switches off at least one old rule before adding the fifth new one, and state the plan's limit of eight active rules.

### Confirmed mistakes

Mistakes that matter:

1. The rules sheet tells Brian to add all five new rules and then switch off the four old ones. That needs nine active rules, but the store's plan allows eight. At least one old rule must come off first, and nothing warns him. *(does not work)*

Slips that would do no harm:

1. The memo and workbook say disputes take about seven weeks to arrive on average. The dispute log works out to a little over six weeks (about 44 days). The advice to check results in June still holds. *(fact or figure)*
2. On the workbook's Disputes tab, the total of the fee column shows as ### because the column is too narrow. It should read \$1,280.00; the value underneath is correct. *(layout or craft)*

The verdict: The fraud costs and the old-versus-new rules test match the source files, and the recommendation fits the limits Kelly set. The main fault is the switch-over instruction, which would hit the plan's eight-rule cap on go-live day; the other slips are minor.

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
| What it does best | It targets first-time buyers with mismatched addresses, pickups and e-gifts, stopping 54 of 59 frauds in the test while nearly emptying Omar's hold queue. | It targets risky first-time orders, including unscreened pickups and e-gifts, and proves the gain with a live, reconciled test on the store's own orders. | It finds where the fraud really happens and targets first-time buyers with bank checks, stopping 54 of 59 fraud orders with almost no holds. |
| What holds it back | The keying steps add five rules before removing four, which breaks the plan's eight-rule limit and will stall Brian until he removes one. | The keying steps add five new rules before removing the old four, which breaks the plan's eight-rule limit and would stop Brian partway. | The keying steps would put nine rules live on a plan that allows eight, and nothing warns Brian to remove an old one first. |
| Why this grade | The rules fit every limit the team set, the numbers check out against the orders, and the savings are honestly labelled a best case. The keying-order mistake is real but takes Brian minutes to work around. | It meets every limit Kelly set, gives Lawrence a clear two-page decision and is honest about the best-case savings. The keying-order mistake is real, but Brian would fix it in a minute by switching off an old rule first. | It answers everyone's limits, proves the new rules on real orders, admits the savings are a best case and gives a fallback. The rule-limit slip would surface while keying and takes a minute to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the fraud set from the log and export: 59 fraud orders, 13 stopped, 46 lost, \$32,237.30 plus \$920 in fees = \$33,157.30. Matches
- Re-ran the old rules on all 4,704 orders: 337 holds, 321 good, 158 of those repeat buyers, 16 fraud. Matches the export and the workbook
- Coded R5 to R9 independently, including 24-hour card counts and dated block-list entries: 54 caught, 5 missed (\$3,667.93), 155 good customers sent to step-up, 0 holds. Matches
- Recalculated lost-sale margin (\$3,388.83 and \$1,551.66), Omar's time, step-up fees and all-in cost. Matches
- Checked the Options tab and the half-year split: rule counts re-run, fees, hold rates and losses spot-checked. Matches
- Compared the Orders tab with the CSV cell by cell: no differences. Formulas are consistent down all 4,704 rows
- Changed the limits to \$500/\$500/\$200 and step-up to 81.25%, then recalculated: the workbook reruns correctly and agrees with the Options tab and the \$20,700 case
- Checked the new rules against the CartHarbor reference (fields, channels, actions, rule and condition limits, rule order): all can be keyed on the Standard plan
- Checked the block list: 33 address keys cover all 36 shipped fraud orders outside the three regular customers, and no good customer's order shares a listed address
- Checked the message's claims (13 Amex or Discover orders, W59525's two later orders, 419 counter pickups, 20 of 46 pickup or e-gift): all true
- Viewed the page images: the memo is 2 pages, the rules sheet starts on its own page in the old layout, and one total cell in the workbook is unreadable
- Measured the time from order to dispute: averages 44.3 days for the 46 fraud losses and 43.0 days for all 64 cases, not 7 weeks

Inspector 2:

- Rebuilt the fraud count from the order export and dispute log: 46 lost, 13 stopped, \$32,237.30 plus \$920 in fees = \$33,157.30. Matches.
- Reran old rules R1-R4 on all 4,704 orders: 337 holds, 16 of them fraud, 321 good, 158 repeat customers. No disagreement with the export.
- Reran new rules R5-R9 independently: 1/34/8/11/0 fraud orders caught, 91/14/50 good customers affected, 5 missed worth \$3,667.93. Matches.
- Recalculated lost margin, Omar's time, step-up fees, all-in cost and the 13-of-16 sensitivity case. All match.
- Recomputed the counts in the Options tab, the all-in cost for the recommended, Hold, doubled-limit, no-limit and verify-everyone rows, and the half-year split. They match to within 15 cents.
- Changed the Inputs cells and recalculated the workbook. The Summary and By rule tabs respond correctly.
- Checked the 419 pickups, 13 Amex/Discover orders, \$3,586 released fraud, W59525 history, Doral and Newark repeat addresses, and 4 cards in 20 minutes. All correct.
- Checked the new rules sheet against the CartHarbor reference. Fields, actions and channel switches are valid, but the keying order breaks the 8-active-rule cap.
- Measured the lag from order to dispute: mean 44.3 days for the 46 fraud losses and 43.0 days for all 64 cases. The work says about 7 weeks.
- Viewed all document and spreadsheet page images. The memo is 2 pages, the rules sheet starts on its own page, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fraud-coded disputes (10.4, 4837, F29, UA02) on July-December 2025 web orders: 49 orders, \$33,722.88. Three were won (\$1,485.58), leaving \$32,237.30 lost or still open, plus \$980 in fees (49 x \$20). The log has 64 disputes; 13 carry non-fraud codes, and 2 fraud-coded ones (\$1,222.90) are on May and June orders outside the export. December is still incomplete because disputes keep arriving.
   - The work **agrees**
2. Current rules held 337 orders (1.83 a day over 184 days): R1 125, R2 86, R3 21, R4 105. They stopped 13 confirmed frauds (\$17,426.14, HELD-CXF) and 3 more were held but released and charged back (\$3,585.93). The other 321 were not shown to be fraud; 13 of these were cancelled by the customer or for no response. The other 46 fraud-coded disputes were never held.
   - The work **agrees**
3. R4 (quantity 5 or more) held 105 orders and found no fraud, so it should go. Holds on customers with prior orders also found none: exempting them from R1 removes 56 holds. All 13 confirmed frauds and 43 of the 49 fraud disputes came from emails with no prior orders.
   - The work **agrees**
4. Where the losses are: 2-Day and Overnight 17 orders, \$14,048.05; store pickup 9, \$9,125.40 (7 at Chamblee); e-gift 11, \$3,800.00; Ground 12, \$6,749.43. Pickup and e-gift are not screened at all today, and together are 20 of the 49 disputes and \$12,925.40.
   - The work **agrees**
5. Narrow rules that work in the data: first-time buyer, 2-Day or Overnight, billing ZIP not matching ship-to, \$400 or more matches 44 orders (15 charged back for \$13,236.20 and 7 confirmed frauds). First-time pickup, billing state not GA, \$400 or more matches 18 orders (8 charged back, \$8,315.41). First-time e-gift of \$200 or more matches 34 orders (10 charged back, \$3,650.00), which suits step-up. Holding every first-time pickup of \$400 or more would instead hold 160.
   - The work **differs, and the work is right**: Uses wider limits (\$250 and \$100, any delivery speed) with step-up; catches more fraud, asks 155 good customers.
6. One workable set that fits the plan: hold first-time orders shipped to a different ZIP at \$400 or more, first-time AVS N at \$200 or more, first-time at \$1,500 or more, and the narrow pickup rule; step-up on first-time e-gifts of \$200 or more. It holds 204 orders (1.11 a day), steps up 34, still flags all 13 confirmed frauds, and flags 37 of the 49 disputes worth \$27,491.76. Other thresholds are fine if average holds stay at or under 2 a day and there are no more than 8 rules of 4 conditions each.
   - The work **agrees**
7. Flagged is not the same as saved. Past reviews stopped 13 of the 16 frauds that were held (81%), so savings should be discounted, and calling the number on the order should be replaced with an independent check. Six fraud-coded disputes (\$3,879.57) are from existing customers shipped to their billing address. Screening will not stop those; signature on delivery and order-history evidence will help.
   - The work **agrees**
8. Beyond the rules: counter checks photo ID and the paying card at pickup for flagged or higher-value orders. Block the repeat addresses A618204 (Doral, FL, 3 disputes) and A277951 (Newark, NJ, 2 disputes).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
