# Write the online parts store specification

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 16183

> **O\*NET task:** Identify and develop commercial or technical specifications, such as usability, pricing, checkout, or data security, to promote transactional internet-enabled commerce functionality.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the specification a web agency will price and build an equipment dealer's online parts store from, including twelve sample orders worked out to the penny. |
|:---|:---|
| Employer (invented) | Maitland Roe Equipment, Watertown, NY |
| To hand over | Word specification document with worked order examples |
| Time a person needs from scratch | **35 hours** (three estimates: 32, 35, 36) |
| Left for a person after the AI | **53 minutes**, so 97.5% of a person's time is saved (three judges: 48 minutes, 53 minutes, 63 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Parts store catch-up, Wed 13 May 2026**  
> Notes typed up by Ann Novak, Marketing  
> In the room: Ann, Charlotte Aguilar, Folake Cole, Henry Smith, Sophia Stallworth
>
> Thanks everyone, good one! Typing this up before I forget.
>
> - Launch is still Tuesday 15 September. All 16 branches are in.
> - Folake's pricing and shipping rules are final. So is Henry's tax memo.
> - Guest checkout: yes. We all read Emily's session notes and nobody wants to argue for forced accounts any more. Accounts stay for people who want one, or need one for an ST-125.
> - Emily's other findings: fix at launch whatever the platform lets us fix. Same for the part number searches that come up empty (April search export is in the folder).
> - Oh, and the sale value we send to GA4 and Google Ads is merchandise only. No tax, shipping, cores or battery payments. Last year's service deposits made a mess of our ad numbers.
> - Jeanette made us 12 test orders from real counter tickets. Love these.
> - Somebody please bring better coffee next time.
>
> **Action item: Charlotte**
>
> Write the specification for the parts store: finding a part, product page, pricing, cart, checkout, payment and security. It goes to Jonathan at Salmon River Digital, who will give us a fixed price from it and then build from it. His email says what he needs to see. It should be complete enough that he doesn't have to come back to us with questions.
>
> Please include Jeanette's 12 orders as worked examples, each with every amount down to the total, to the penny. Where an order gets blocked or changed along the way, say what the customer sees. For pickups, add when the order is ready.
>
> One Word document (.docx), please. To me by Wednesday 20 May, so Folake, Henry and Sophia can each check their part before it goes out on the 22nd.
>
> Everything is in the folder. Thank you, Charlotte!
>
> Ann

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Launch\_item\_list\_2026-05-11.xlsx](inputs/Launch_item_list_2026-05-11.xlsx) · Excel workbook, 40 KB
- [PP-31\_Online\_parts\_commercial\_rules.docx](inputs/PP-31_Online_parts_commercial_rules.docx) · Word document, 40 KB
- [Prototype\_session\_notes.docx](inputs/Prototype_session_notes.docx) · Word document, 38 KB
- [RE\_Parts\_store\_what\_we\_need\_in\_the\_specification.eml](inputs/RE_Parts_store_what_we_need_in_the_specification.eml) · email, 5 KB
- [Sales\_tax\_memo\_online\_parts.pdf](inputs/Sales_tax_memo_online_parts.pdf) · PDF, 5 KB
- [Test\_orders\_J\_Howard.xlsx](inputs/Test_orders_J_Howard.xlsx) · Excel workbook, 9 KB
- [site\_search\_terms\_2026-04.csv](inputs/site_search_terms_2026-04.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Parts\_store\_specification.docx](output/Parts_store_specification.docx) · Word document, 90 KB

Parts\_store\_specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Parts_store_specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Parts_store_specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ann,
>
> The parts store specification is ready for Folake, Henry and Sophia to check. It's one 40-page Word document, set up the way Jonathan asked. It covers his 11 topics with 207 launch-day requirements, each with a pass/fail check. It also has 9 items for him to price separately and a Later list.
>
> **Jeanette's 12 orders** are in section 11, worked to the penny. All 12 totals add up when checked back from the finished document.
>
> | Order | Total | Order | Total |
> |---|---|---|---|
> | T01 | \$104.86 | T07 | \$660.66 |
> | T02 | \$202.99 | T08 | \$421.24 |
> | T03 | \$573.03 | T09 | \$107.68 |
> | T04 | \$161.07 | T10 | \$148.88 |
> | T05 | \$95.67 | T11 | \$1,045.76 |
> | T06 | \$314.29 | T12 | \$215.40 |
>
> In T09 and T11, Jeanette has the customer type an address before being stopped. The spec stops them first, because that is what made Emily's battery customer give up.
>
> **Searches:** half of April's site searches found nothing (2,394 of 4,739). Every failed part number search was for a part we do sell. All 83 failed terms are in Appendix A as tests.
>
> **Who checks what**
> - **Folake:** sections 2, 3, 5 and 7, and open items 3 to 6.
> - **Henry:** section 6, the tax in section 11, and open item 7.
> - **Sophia:** section 10 and open items 8 to 10. She asked to sign off on security before it goes out.
>
> Where we had no rule, I chose one and marked it "Set here" (64 places). Those are the lines to read most closely.
>
> **Questions before the 22nd**
> 1. Sophia: can Google's payment script run on the Review and Pay step? Google Pay needs it, but it isn't on her approved list. I assumed yes.
> 2. Folake: can branch and distribution center staff mark orders picked, shipped and ready in the store's admin? Nothing we have says the DMS sends that back, and it triggers the card charge. I assumed yes.
>
> **Needed by 31 July; none of it holds up the price**
> - **You:** part photos and descriptions, because the item list has none and Google won't list a part without a photo. Also the privacy, terms and help page text, and the list of old part pages to redirect.
> - **Folake:** branch hours, holidays, the mail return address, and which machines each part fits.
> - **Jacqueline:** weights for five parts. They are pickup only until then.
>
> Please change "Draft" on the cover and in the footer before it goes to Jonathan.
>
> Charlotte
>
> Files are in /work/output:
> - Parts_store_specification.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 53 minutes | 6 | 1 |
| Without it | 49 minutes | 6 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **44 minutes**. The specification is complete and its 12 order totals hold up. But the developer builds its wording and rules exactly as written, and a few would promise customers wrong refunds or returns, or contradict themselves on a charge.
  - Stop telling farm customers "You don't have to ask" for past tax refunds, or say they must tick the earlier orders, in the screen message, email and worked example. (12 minutes)
  - Settle how shipping is recharged when a part is taken off an order, then make the rule and its example give the same total. (12 minutes)
  - Show which parts count as farm parts before the exemption applies, so the farm-use confirmation customers tick refers to something they can see. (10 minutes)
  - Change the pickup thank-you email so it does not offer returns on electrical parts, fluids and aerosols, which company policy bars unless faulty. (5 minutes)
  - Add pickup-only wording to the "too many" message, so it never says batteries and similar parts can be shipped. (5 minutes)
- **49 minutes** (counts). The specification is complete, and the 12 orders are worked through to the penny. But the developer will build its wording and rules exactly as written, and a few make false promises to customers or contradict themselves.
  - Make the farm tax refund rule and the customer messages agree, so nobody is told a refund is automatic when they must first tick their earlier orders. (15 minutes)
  - Change the pickup thank-you email so buyers of electrical parts, fluids and aerosols are not told they can return them unused. (5 minutes)
  - Reword the shipping rule for when a part is removed from an order, so it produces the \$64.70 total in its own example. (8 minutes)
  - Show customers which parts count as farm parts while their certificate is under review, so the farm-use confirmation they tick refers to something. (8 minutes)
  - Add pickup-only wording to the "too many" message, so it never offers to ship batteries and other parts that cannot ship. (5 minutes)
  - Replace the test for "no branch can supply this" with an example the cart allows, checked against the stock list. (8 minutes)
- **51 minutes**. The specification is thorough, and its prices, taxes and 12 worked orders hold up. But the developer will use its wording exactly, and a few messages would mislead customers about refunds and returns. One charging rule contradicts its example.
  - Correct the farm tax refund messages so customers know they must tick each order for farm use, instead of promising a refund without asking. (15 minutes)
  - Change the pickup thank-you email so it no longer says electrical parts, fluids and aerosols can be returned unless they are faulty. (8 minutes)
  - Settle how shipping is charged when a part is removed from an order, and make the rule and its example give the same total. (12 minutes)
  - Make the farm-use tick box point to parts the customer can actually see marked while their certificate is still being reviewed. (10 minutes)
  - Add separate wording for ordering too many of a pickup-only part, so customers are not told that batteries can be shipped. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Customers who upload a farm tax certificate are told past tax will be refunded and "You don't have to ask". But the refund rule pays only on earlier orders they tick themselves. Anyone who misses the tick is promised money that does not come. *(reasoning or advice)*
2. The pickup thank-you email tells every customer they can return unused parts. Company policy bars returns of electrical parts, fluids and aerosols unless faulty, so a buyer of a \$729.60 drum of fluid would be wrongly told it can go back. *(fact or figure)*
3. When a part is removed from an order, the rule says to charge the lower of the old and new shipping. That gives \$18.00 and a \$83.78 total in its own example, but the example says \$0 shipping and \$64.70. *(reasoning or advice)*
4. Farm customers must confirm that parts marked "Farm exempt" are for farm use, but the mark appears only once the exemption applies. While a certificate is under review nothing is marked, so the confirmation Finance relies on refers to nothing. *(reasoning or advice)*
5. The message for ordering too many always says "We can ship up to" a number, even for batteries and other pickup-only parts that can never ship. Those parts need pickup-only wording. *(wording)*
6. The test for "no branch can supply this" uses 10 of one battery, but the cart limit refuses more than 8 at any branch. The test can never reach the branch list, so it needs a different example. *(does not work)*

Slips that would do no harm:

1. Worked example T08 shows the "Pickup only" message on the product page and in the cart, while the wording section assigns it to the product page only. The two should match. *(wording)*

The verdict: A thorough, well-organized specification: all 12 worked orders are right to the penny, and the search and Google listing figures check out. A few rules contradict their own tests or customer messages, notably on farm tax refunds, returns and recalculated shipping, and need fixing before it goes out.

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
| What it does best | All twelve test orders are worked to the penny, beside numbered, testable rules and exact customer wording that a developer could price and build from. | Numbered, testable requirements cover everything the developer asked for, with all 12 test orders worked to the penny, including dates and customer messages. | All 12 test orders are worked to the penny with dates and customer messages, backed by numbered, testable rules a developer can price. |
| What holds it back | A few customer messages contradict the rules, notably the automatic farm tax refund promise and the email saying all unused parts can be returned. | Some customer wording contradicts the rules, notably the automatic farm tax refund promise and the pickup email saying any unused part can be returned. | Several customer messages promise things policy does not allow, notably automatic farm tax refunds and returns of fluids and electrical parts. |
| Why this grade | It covers everything the developer asked for, with all twelve order totals worked through and gaps assigned to named people. The wrong messages are real but few, easily corrected, and fall within the planned internal review. | A developer could price and build from this with few questions. The order totals hold up, and gaps have owners and fallbacks. The wrong messages and one contradictory shipping rule are quick fixes during the planned internal check. | It covers everything the developer asked for, and the order totals agree with the source rules. A few wrong customer messages and one contradictory refund example need fixing, but each is a short edit during the planned internal check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **48 minutes**. The specification is thorough, covers everything the developer asked for, and its twelve orders add up. A few rules contradict each other on refunds, cart limits and shipping, and the developer would build them as written.
  - Settle with Finance whether past orders get tax refunded automatically or only when the farmer ticks them, then make the rules and customer messages agree. (20 minutes)
  - Rewrite the cart quantity limit so customers who have not chosen a branch can still add parts that branches hold for pickup. (15 minutes)
  - Reword the shipping rule for when a missing part is removed, so it gives the \$0.00 shipping and \$64.70 total its own test expects. (10 minutes)
  - Add the billing ZIP code to the things the declined-card message tells customers to check. (3 minutes)
- **53 minutes** (counts). The specification is thorough, follows the developer's layout, and all 12 orders are worked to the penny. But a few rules contradict each other, and the developer would build them as written, affecting tax refunds and sales.
  - Settle with Finance whether farmers must tick earlier orders to get sales tax refunded, then make the two refund rules, customer messages and open question agree. (20 minutes)
  - Rewrite the cart quantity limit so customers who have not chosen a branch can still add parts that only branches hold, and adjust its message and check. (12 minutes)
  - Reword the rule for shipping after a missing part is removed, so it gives the same \$64.70 total as its own test. (8 minutes)
  - Show which parts qualify as farm parts before the customer ticks the farm-use box, including while the certificate is awaiting approval. (10 minutes)
  - Add the billing ZIP code to the things the declined-card message tells customers to check. (3 minutes)
- **63 minutes**. The document is thorough and all twelve test orders are worked to the penny. But the developer builds exactly what is written, and a few rules contradict each other on tax refunds, cart limits and shipping.
  - Settle with Finance whether farmers must tick earlier orders to get their tax back, then make the refund rules, screen messages and emails all say the same. (25 minutes)
  - Rewrite the cart quantity limit so customers who have not chosen a branch can still add parts that only branches hold, and correct its message and test. (15 minutes)
  - Fix the farm-use confirmation so eligible parts are clearly marked before the customer ticks the box, including customers whose certificate is still awaiting approval. (12 minutes)
  - Reword the shipping rule for when a missing part is removed, so it gives the same charge and total as its own test. (8 minutes)
  - Add the billing ZIP code to the card-declined message, because a wrong ZIP code also causes a refusal. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. One rule refunds sales tax on a farmer's earlier orders only if he ticks them in a list. The tax memo, another rule and the customer emails all promise the refund without asking. The conflict is not pointed out to Finance. *(reasoning or advice)*
2. The cart caps quantity at warehouse stock or the chosen branch's stock. With no branch chosen, customers are refused parts that branches hold. This contradicts the product page rule that a part with no shippable stock can still be added for pickup. *(reasoning or advice)*
3. When a missing part is taken off an order, the rule charges the lower of old and new shipping, which is \$18.00 in its own example. The pass/fail check expects \$0.00 shipping and a \$64.70 total, so the two disagree. *(reasoning or advice)*
4. Customers must confirm that parts marked "Farm exempt" are for farm use, but the mark appears only after they tick and the certificate is approved. Someone awaiting approval confirms parts that carry no mark. *(wording)*
5. Cards are refused when the billing ZIP code does not match, but the decline message says to check only the card number, expiry date and security code. Customers are sent to the wrong fields; it should mention the billing ZIP code. *(wording)*
6. The message says every invented rule is marked "Set here". Several are credited to company sources that never state them, including the 30-day guest cart, the ten-try look-up block and the 24-hour script alert. Reviewers could take them for existing policy. *(fact or figure)*

Slips that would do no harm:

1. Worked order T08 shows the "Pickup only" message on the product page and in the cart. The wording table says it appears on the product page only, so the automated test and the wording list disagree. *(wording)*

The verdict: A thorough, well-organized specification: all 12 test orders are right to the penny and the search and product feed figures check out. A few rules contradict each other, notably on farm tax refunds, cart limits and recalculated shipping, and need fixing before the developer prices it.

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
| What it does best | All 12 test orders are worked to the penny with exact customer messages, backed by numbered requirements that each carry a pass/fail check. | Covers all eleven topics with numbered, testable requirements, and works all twelve real orders to the penny with exact customer wording and ready times. | All 12 test orders are worked to the penny, with exact customer wording, inside a numbered specification with a pass/fail check on each launch requirement. |
| What holds it back | A few rules contradict each other, notably the farm tax refund tick-list, the cart quantity cap and shipping after a part is removed. | A few rules contradict each other, notably the farm tax refund tick, the cart quantity cap and shipping after a part is removed. | A few rules contradict each other, notably farm tax refunds, cart quantity limits and shipping after a part is removed, so the developer would have questions. |
| Why this grade | It covers everything the developer asked for, with consistent order totals, ready-made wording and a short list of open questions. The handful of conflicting rules are quick fixes during the planned internal review. | The developer could price and build from this with few questions. The order totals hold up and gaps have named owners. The handful of conflicting rules are quick fixes that the planned internal review should catch. | It covers everything the developer asked for, with correct order totals and real use of the customer research. The handful of conflicting rules are quick fixes during the planned internal check; most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 12 test orders from the item list, PP-31 and the tax memo (web, MAP and case prices, weights, shipping, taxable amount, tax, total): all 12 match to the cent
- Checked ship, arrival and pickup ready dates and the branch and DC stock behind T08, T09 and T11: all correct
- Recounted the April search export: 4,739 searches, 2,394 with no result, 83 failed terms (37 format, 1 without brand letters, 15 replaced, 30 words or questions). All counts and part mappings in Appendix A match
- Recounted the Google feed: 126 in, 26 out (12 core, 9 class C, 5 no weight), 13 without a GTIN. Correct
- Checked the side examples (T02 core refund \$48.60, T05 later approval \$4.47, T06 line removed \$64.70, T12 plus a belt \$180.08, return dates): correct
- Counted requirements: 207 Must, 9 Should, 8 Later, 64 marked Set here. The document renders to 40 pages. All match the message
- Compared Sophia's security list, Jonathan's 11 topics and Emily's findings with the requirements: all are covered
- Read the requirements against each other and against the source rules for conflicts: found the problems listed
- Looked at all 40 rendered pages: no overlaps or cut-off text seen

Inspector 2:

- Recalculated all 12 orders from the item list, policy and tax table (web price, MAP, case price, weight, shipping, taxable amount, tax, total): all match to the cent
- Checked ship dates, arrival dates and pickup ready times for all 12 orders against the policy and stock: all right, including Geneva, Canton, Gouverneur and Penn Yan
- Checked DC and branch stock less the held-back units for every order line: all orders can be supplied as stated
- Recounted the April search export: 2,394 of 4,739 searches and 83 terms found nothing; the 1,167 / 370 / 13 / 469 / 375 split is right
- Matched all 83 Appendix A terms, counts and target parts to the item list: no errors
- Checked the feed counts (126 in, 26 out, 13 without a GTIN), category discounts, shipping table, belt carton sizes and the part examples used in checks: all right
- Counted requirements: 207 Must, 9 Should, 8 Later, 64 'Set here', no duplicate IDs; matches the message
- Compared Sophia's, Henry's, Folake's, Emily's and Jonathan's points with the requirements: covered, apart from the conflicts reported
- Recalculated side examples: T02 core refund \$48.60, T05 \$7.42 / \$4.47 / \$2.95, T01 line-rounded tax \$7.78: right. ORD-05 does not follow its own rule
- Rendered the document: 40 pages, contents page numbers right, no clipped or overlapping content

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order totals, shipped without a block (merchandise / core / shipping / tax / total): T01 85.14 / 0 / 11.95 / 7.77 / 104.86. T02 124.00 / 45.00 / 18.95 / 15.04 / 202.99 (core does not count toward the \$150 free Ground threshold, and is taxed). T03 526.92 / 0 / free / 46.11 / 573.03 (oil filter case price is held at MAP 24.16, fuel filter case price 39.50).
   - The work **agrees**
2. Farm exemption orders: T04 142.12 + 18.95 shipping, tax 0.00, total 161.07 (every line exempt, so shipping is untaxed; hydraulic filter is held at MAP 79.42). T05 73.77 + 18.95 shipping + 2.95 tax = 95.67 (the toy is taxable, so all of the shipping is taxed: 8% of 36.91).
   - The work **agrees**
3. Zone 2 orders: T06 278.50 + 18.00 oversize (Ground itself is free) + 17.79 tax = 314.29. T07 428.26 + 195.00 flat freight + 37.40 tax = 660.66. T12 134.26 + 68.95 Express + 12.19 tax = 215.40 (Pennsylvania farm exemption is not available online, so the order is taxed and the customer is told to phone a branch).
   - The work **agrees**
4. Pickup orders: T08 379.90 + 10.00 battery payments (untaxed) + 31.34 tax at 8.25% = 421.24, ready Fri 15 May by 5:00 pm. T09 95.07 + 5.00 + 7.61 = 107.68, ready Tue 19 May at noon because the battery comes from the DC. T11 972.80 + 72.96 tax at 7.5% = 1,045.76, ready Mon 18 May at 10:00 am because it was placed after 3:00 pm.
   - The work **agrees**
5. Blocked or changed orders: T09 cannot ship because the battery is counter pickup only (pick up, or remove it). T10 has no Express because of the aerosol; Ground total is 118.90 + 18.95 + 11.03 = 148.88. T11 weighs 513 lb, over the 500 lb online shipping limit (pick up, or phone for a freight quote); it is taxed because the ST-125 is not approved yet, with the 72.96 refunded if it is approved within 90 days.
   - The work **agrees**
6. Order of calculation: list less category discount, rounded, raised to MAP; case price 5% off rounded, MAP again; merchandise subtotal; core charges; battery payments; shipping from weight, class and zone with the free Ground test on merchandise only; tax once on the taxable sum (parts, cores, and all shipping if any line is taxable, never the battery payment); total. The analytics purchase value is merchandise only.
   - The work **agrees**
7. Search: 2,394 of 4,739 April searches (about 51%) returned nothing. 1,180 of those were current part numbers typed with different spacing, hyphens or a missing NV prefix, and 370 were replaced part numbers, together about 65% of the empty searches. Search must therefore ignore spaces, hyphens and case, accept the number without its prefix, and match the Replaces column.
   - The work **agrees**
8. Google feed scope: 126 of the 152 launch items qualify. Left out are 12 with a core charge, 9 in class C, and 5 with no weight (treated as pickup only until weighed).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
