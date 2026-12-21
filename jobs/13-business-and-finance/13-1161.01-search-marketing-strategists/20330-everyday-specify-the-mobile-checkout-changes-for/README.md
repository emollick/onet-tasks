# Specify the mobile checkout changes for Sprint 13

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 20330

> **O\*NET task:** Optimize shopping cart experience or Web site conversion rates against Key Performance Indicators (KPIs).

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose which checkout fixes fit one development sprint and write the build-ready mobile cart and checkout change spec, with mockups, copy, field rules and acceptance criteria. |
|:---|:---|
| Employer (invented) | Corliss & Dane Foodservice Supply Co., Seattle, WA |
| To hand over | Word checkout change specification with mockups |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **40 minutes**, so 97% of a person's time is saved (three judges: 35 minutes, 40 minutes, 75 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Riley, Director of Ecommerce <kathryn.riley@corlissdane.com>  
> **To:** Samantha Ryan, Search and Conversion Strategist <samantha.ryan@corlissdane.com>  
> **Cc:** Otis Torres <otis.torres@corlissdane.com>  
> **Date:** Tuesday, June 9, 2026, 11:52 AM  
> **Subject:** Mobile checkout spec for Thursday
>
> Samantha,
>
> Between vendor meetings so this is quick. Mobile checkout completion was 23.7% in May and I've promised 30% by end of September. Sprint 13 is our only shot before the July freeze and Otis has 32 points for us.
>
> I need the change spec for his team in time for sprint planning, Thursday 10 am. Pick what goes in from his candidate list, stay inside the points, then spec it so they can build without coming back to us:
>
> - phone-width mockups of the cart and every checkout step you change, for a freight cart and a parcel cart where they differ
> - final on-screen copy, error messages included
> - every field we have now: keep, cut, optional, moved, or only shown when
> - rules and acceptance criteria
>
> One Word doc. Same format as your store pickup spec from March (attached), just bigger.
>
> Make the summary at the top something I can lift for my VP. What's in, what's waiting and why, and where you think this puts us against the 30% and the 46% cart-to-checkout number, with your assumptions showing. Keep that to a page.
>
> Don't lose anything freight, tax, credit or legal need. They've signed off on the requirements doc as it stands, so work from that. Mobile only, leave desktop alone. Skip the test plan, Pedro has it.
>
> Attached: current screens, May funnel, field data, exit survey, requirements doc, Otis's list with his platform notes and the error strings, and the March spec.
>
> Back in meetings til 4. Thanks!!
>
> Kathryn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHK-388\_showroom\_pickup\_spec\_2026-03-17.docx](inputs/CHK-388_showroom_pickup_spec_2026-03-17.docx) · Word document, 107 KB
- [WEB-DR-07\_checkout\_data\_requirements\_v3.2.docx](inputs/WEB-DR-07_checkout_data_requirements_v3.2.docx) · Word document, 41 KB
- [checkout\_funnel\_may2026.xlsx](inputs/checkout_funnel_may2026.xlsx) · Excel workbook, 16 KB
- [exit\_survey\_may2026.csv](inputs/exit_survey_may2026.csv) · CSV table, 10 KB
- [form\_fields\_mobile\_may2026.csv](inputs/form_fields_mobile_may2026.csv) · CSV table, 4 KB
- [mobile\_checkout\_screens\_2026-06-05.pdf](inputs/mobile_checkout_screens_2026-06-05.pdf) · PDF, 711 KB
- [sprint13\_checkout\_candidates.xlsx](inputs/sprint13_checkout_candidates.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHK-401\_mobile\_checkout\_spec\_2026-06-10.docx](output/CHK-401_mobile_checkout_spec_2026-06-10.docx) · Word document, 2.6 MB

CHK-401\_mobile\_checkout\_spec\_2026-06-10.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHK-401_mobile_checkout_spec_2026-06-10.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHK-401_mobile_checkout_spec_2026-06-10.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The mobile checkout spec is ready for Thursday. It is one Word doc in the March format, and page 1 is the summary to lift for your VP. I built it from the requirements doc as signed off.
>
> **What's in:** nine changes for 31 of Otis's 32 points.
> - guest checkout
> - shipping price in the cart
> - the field clean-up and the new freight questions
> - checkout button moved up, with the promo box folded away
> - billing same as shipping
> - clearer errors, number pad and autofill
>
> **Where it puts us in September**
>
> | | May | Expected | Range | Target |
> |---|---|---|---|---|
> | Mobile completion | 23.7% | about 31% | 29% to 35% | 30% |
> | Cart-to-checkout | 42.0% | about 44.5% | 42% to 47% | 46% |
>
> - **Completion:** 30% is reachable without much room. It needs about one in four of the people we lose at the account step to go on as guests.
> - **Cart-to-checkout:** I would not promise 46%. Showing freight prices early helps completion, but some price shoppers will now stop in the cart.
> - **The forecast shares are my judgment, not test results.** They are on page 1, with the working in section 9.
>
> **Worth knowing before you send it up**
> - **Order value:** the \$400 floor holds only if freight orders grow along with parcel. If freight stays flat, about 7% more parcel orders takes us under it.
> - **Marketing sign-ups will probably drop.** The box has to start unticked, and guests see it only on the confirmation page.
> - **Timing:** there are two working days between the end of the sprint and the freeze to fix anything.
>
> **Two things to check**
> 1. **Lauren:** is the free shipping banner all right on parcel carts under \$99? It now reads "FREE GROUND SHIPPING \$99+ IN THE LOWER 48", and Otis's notes don't list cart value as something the banner can switch on. I assumed yes because the limit is stated. If not, parcel carts can use the pickup banner too.
> 2. **Otis:** does the spare point cover asking for a business name when a signed-in customer adds a permit? AR needs it to match the permit, and guest-made accounts may not have one.
>
> Files are in output/:
> - CHK-401_mobile_checkout_spec_2026-06-10.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 3 |
| Without it | 45 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The spec is thorough, stays within the points and is close to ready to build. But two account rules would be built wrong as written: one reveals who has an account, the other can lock in a wrong business name.
  - Rewrite the create-account rule so an email already on file and a new one get the same response, then match the error text and add a check for it. (30 minutes)
  - Stop the delivery company name becoming the account's locked business name, or let customers correct it when they enter their tax permit, and update the field list to match. (15 minutes)
- **45 minutes** (counts). The spec is complete, within budget and nearly ready to build from. Two account rules would cause real trouble if built as written: one reveals who has an account, the other can lock in the wrong business name for tax checks.
  - Rewrite the create-account rule, message and checks so that an email already on file gets the same response as a new one, as Security asked. (30 minutes)
  - Stop the delivery company name becoming a locked account business name, so customers can enter the name on their tax permit. (15 minutes)
- **52 minutes**. The spec is thorough, keeps to the points and covers nearly everything the builders need. Two account rules would cause privacy and tax trouble if built as written, and the forecast for the VP leaves out one assumption.
  - Rewrite the create-account rule, message and checks so the form responds the same way whether or not an email already has an account, as Security asked. (25 minutes)
  - Stop the delivery company name becoming a locked business name on new accounts, so customers can enter the name that matches their tax permit. (12 minutes)
  - State in the summary that freight shoppers who stop in the cart are assumed not to have bought, and show completion falls to about 30.4% otherwise. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. On the create-account form, an email already on file with a wrong password gets a "do not match" error, while a new email simply creates an account. That reveals who has an account, which Security asked the team to prevent. Both cases need the same neutral outcome. *(reasoning or advice)*
2. An account made after ordering takes its business name from the delivery company field. The tax permit step then locks that name. If it differs from the permit, the customer cannot correct it at checkout, and the tax office checks the permit against the wrong name. *(reasoning or advice)*
3. The forecast removes 265 freight shoppers who now stop in the cart but assumes none would have bought, and never says so. If they bought at the usual rate, completion would be about 30.4%, not 31.0%, leaving a much thinner margin over the 30% target. *(reasoning or advice)*

Slips that would do no harm:

1. The header and summary say 31 of 32 points are used, with 1 left. A rule deep in section 6 gives that last point to saving a business name to the account, work the build lead has not sized. The summary should show it. *(fact or figure)*

The verdict: A thorough, buildable spec with a sound choice of changes, correct prices and nearly every sign-off requirement kept. Before building, fix the sign-up form that reveals existing accounts and the locked permit name, and state the hidden assumption that flatters the completion forecast.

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
| What it does best | It gives developers a near-complete build spec: every field decided, final copy, realistic phone mockups and 56 checkable criteria, within the 32 points. | It gives developers everything needed to build: mockups for both cart types, final copy, every field decided, rules, and 56 testable criteria with correct prices. | A complete, buildable spec: mockups for both cart types, final copy, every field decided, precise rules and 56 checkable acceptance criteria within the points. |
| What holds it back | The create-account path can reveal who has an account, and a wrong business name can get locked against a tax permit. | The create-account form can reveal who already has an account, and the forecast hides an assumption that thins the margin over 30%. | Two account rules need fixing before build: one reveals existing accounts, the other can lock a wrong business name onto tax permits. |
| Why this grade | It delivers everything requested, with a one-page summary that openly says one target will probably be missed. The account flaws and slightly generous forecast need fixing, but each is a small correction in unusually thorough work. | It covers everything requested, stays within budget, respects tax, freight and legal needs, and shows an honest forecast on one page. The account and permit-name gaps are real but fixable with a few changed rules. | It delivers everything asked, with a one-page summary that is candid about likely missing one target. The account-rule errors and slightly generous forecast are real, but quick to correct; most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The spec is complete and buildable, and its forecast is sensible. But developers would build two things as written: a sign-up response that reveals existing accounts, and a free shipping banner Legal has not cleared for small carts.
  - Rewrite the create-account rule so a registered email gets the same response as a new one, and add a matching acceptance test, because Security forbade revealing accounts. (20 minutes)
  - Get Legal's answer on showing the free shipping banner on carts under \$99, or switch those carts to the pickup banner, and update the rule and copy. (15 minutes)
- **40 minutes** (counts). The spec is complete, within the points and clear enough to build from. Two rules conflict with what Security and Legal asked for and would be built as written. The forecast and mockup slips change nothing important.
  - Rewrite what happens when someone creates an account with an already registered email, so the screen never reveals that the account exists, and add a matching test. (25 minutes)
  - Get Legal's yes on showing the free shipping banner to parcel carts under \$99, or switch those carts to the pickup banner throughout the spec. (15 minutes)
- **75 minutes**. The spec is thorough and nearly ready to build from. But it would have developers build a screen that reveals who has an account and a banner Legal may forbid, and the forecast hides one favourable assumption.
  - Rewrite the create-account rule, wording and test so the customer sees the same response whether or not the email is already registered, as Security required. (30 minutes)
  - Get Legal's answer on the free-shipping banner for carts under \$99, or switch those carts to the pickup banner, and update the wording, rule, tests and mockup. (25 minutes)
  - State on the summary page that freight shoppers who stop in the cart are assumed to be non-buyers, and correct the completion forecast and "one in four" claim. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If someone tries to create an account with an email already registered, the spec shows a "do not match" error. New emails never get it, so it reveals that an account exists, which Security forbade. The response should be the same for every email. *(reasoning or advice)*
2. The "free ground shipping \$99+" banner also shows on carts under \$99 that pay \$12.95 or more. Legal's rule bars free-shipping promises on such carts. The spec calls it final; only the cover message says Legal still has to confirm. *(reasoning or advice)*

Slips that would do no harm:

1. The forecast assumes none of the 265 freight shoppers who now stop in the cart would have bought, and never says so. Counting them proportionally gives about 30.4% completion, not 31.0%, and makes the "one in four" needed for 30% too low. *(missing)*
2. The mockup of the opened promo code box leaves out the "Have a promo code?" link. The copy table says the link always shows, and the acceptance test says the box opens beneath it. *(layout or craft)*
3. The create-account mockup leaves out the "Already have an account? Sign in" line. The copy table says that line shows whenever the sign-in form is closed, as it is here. *(layout or craft)*

The verdict: A thorough, nearly build-ready spec: sensible scope within the points, accurate prices, every field covered and a candid forecast. Fix two rules before building: one reveals whether an email has an account, and one shows a free-shipping banner on carts that pay for shipping.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Developers could build from it: every field, message, rule and screen state is covered, with 56 acceptance tests using checkable prices. | It gives developers a nearly complete build: every field decided, every error message rewritten, realistic phone mockups and 56 checkable acceptance tests. | Covers every screen, field, message and rule for freight and parcel carts, with 56 concrete acceptance tests a developer could build from. |
| What holds it back | The create-account rule reveals when an email is already registered, and the free-shipping banner still shows on parcel carts under \$99. | The create-account form can reveal that an email is already registered, and the free-shipping banner still appears on carts under \$99. | The create-account rule can reveal that an email is already registered, and the free-shipping banner shows on small carts Legal's rule excludes. |
| Why this grade | It delivers everything asked, within the points, with a one-page summary that is honest about the targets. Two rule breaches need quick fixes, one already flagged for Legal. Most professionals would leave more gaps in a job this size. | Developers could start building from it, and the one-page summary is honest about the targets. Two rule conflicts need short fixes, and one was flagged for Legal. Most professionals would leave more gaps in a job this size. | It delivers everything asked, stays within the points and gives an honest one-page forecast. Two rule breaches need fixing, but each is a small edit and one was flagged. Most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Points: the nine tickets add to 31 of 32, and each matches Otis's list. Dates and the two working days before the freeze are right.
- Forecast: rebuilt low, expected and high cases from the May funnel. Got 28.8 / 31.0 / 34.6% completion, 42.0 / 44.5 / 46.9% cart-to-checkout and about 2,600 / 2,960 / 3,490 orders, all as stated.
- Break-evens: about 25% guest take-up for 30% completion, about 14% for 46% cart-to-checkout, and the order value floor at about 1,915 parcel orders all hold.
- Summary facts: 3,789 and 55% account-step loss, 55% freight exit, 37% never saw the button, and 39 required entries down to 12 or 18 all check against the inputs.
- Field list: all 56 exported fields are present, and their treatment fits the requirements doc for freight, tax, credit and legal.
- Shipping prices, added charges, weights, subtotals, tax and totals in the mockups and acceptance criteria match the rate tables.
- Error text: every code is covered and every message is 90 characters or fewer. The banners and buttons I checked are within Otis's limits.
- Fixed legal wording: the inspection and Terms of Sale lines are word for word and correctly placed.
- Free shipping wording checked against requirements section 5: fails on parcel carts under \$99.
- Account privacy rule traced through guest, sign-in, create-account and confirmation: fails on the create-account form.
- All 31 mockups viewed: readable, with one mismatch to the copy and criteria (promo link).

Inspector 2:

- Sprint points: 8+8+3+2+1+2+2+3+2 = 31 of 32. Correct, and each ticket's reason for waiting matches Otis's list.
- Funnel figures (3,789 lost at account step, 55%, 55% freight stop, 37% never saw button, 14% phone errors, 39 to 12/18 required entries): all recalculated and correct.
- Forecast rebuilt in code for low, expected and high: 28.8 / 31.0 / 34.6% and 42.0 / 44.5 / 46.9% reproduce, but only if the freight starts that stop in the cart cost no orders.
- Average order value limits (15.2% freight share, about 1,915 parcel orders, about \$470): correct to rounding.
- Field table against the form export: all 56 fields are there, and the treatment matches WEB-DR-07.
- Shipping prices and acceptance criteria totals (\$129, \$209, \$299, \$194, \$289, \$279, \$399, \$34.95, \$2,434.10, \$2,762.76): correct against the rate tables and current screens.
- Error strings: all 21 codes covered and all 90 characters or fewer. Buttons are within 24 characters and the banner is 41 of 48.
- Fixed legal wording for the inspection box and the Terms of Sale line: exact, and placed correctly.
- Free-shipping wording checked against WEB-DR-07 section 5: it still shows on parcel carts under \$99.
- Account-existence rule checked against the platform notes: the guest path is fine, the create-account path is not.
- All 31 mockups viewed: readable, and they match the copy apart from the promo link.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Scope fits 32 points. Strongest set is 31: CHK-401 guest checkout (8), 402 shipping estimate in cart (8), 403 field clean-up (3), 404 billing same as shipping (2), 407 fold promo box (1), 408 move checkout button (2), 409A error messages (2), 410 freight questions (3), 413 keyboard and autofill (2). Small swaps among the minor items are defensible. 401, 402 and 403 are not: 401 addresses the 58.0% account step, 402 the 67.0% shipping method step (44.6% for freight carts), and 403 is needed to hide fields by cart type.
   - The work **agrees**
2. What waits and why: CHK-405 wallets need a processor contract addendum due late July and cost 13; 412 one-page checkout is 40 points and at least two sprints; 411 permit upload has no AR staff for its queue; 417 has no lender; 409B takes 5 more points on top of 409A and does not fit the 31-point set.
   - The work **agrees**
3. May baseline: 2,139 orders / 9,021 starts = 23.7% completion; 9,021 / 21,480 cart views = 42.0% cart-to-checkout. 30% on May starts is about 2,706 orders, 567 more. 46% is about 9,881 starts, 860 more; both targets together are about 2,964 orders.
   - The work **agrees**
4. Forecast must show its assumptions. Closing half the gap to desktop at account (58 to 66%), shipping method (67 to 74%) and payment (82 to 86.5%), others unchanged, gives about 31.4%. Account step alone reaching desktop's 74% gives about 30.3%. 46% cart-to-checkout is less certain: showing freight earlier may move some exits from the shipping method step to the cart. More small guest orders could push average order value (\$412) towards the \$400 floor.
   - The work **agrees**
5. Sample freight cart: 238 + 23 + 2x2 = 265 lb, Zone 1 for ZIP 98118, so the cart estimate is \$129, with a note that delivery charges may be added. With no dock or forklift, liftgate adds \$65 = \$194, matching the current screen. The \$99 free shipping banner must not show on this cart. The same pans without the refrigerator come to \$116.10 and ship ground free.
   - The work **agrees**
6. Fields: a new customer now meets 52 fields after the cart, 39 required (account 10/8, address 21/14, method 2/1, payment 17/14, review 2/2). A parcel guest needs about 11: email, first name, last name, address, city, state, ZIP, defaulted shipping method, card number, expiration, CVV. A freight guest at a business adds phone, company, address type, dock or forklift, limited access and the inspection tick box, about 17.
   - The work **agrees**
7. Cut for everyone: confirm password, account phone, how did you hear, ext., fax, requested delivery date, name on card, job name, billing phone. Freight only: address type, dock/liftgate, limited access, receiving hours (optional), separate delivery contact (optional), inspection statement. Phone is required for freight, optional or absent for parcel. Terms tick box is replaced by the fixed line beside Place Order.
   - The work **agrees**
8. Requirements kept: guests are always taxed, and permit holders are told before Payment to sign in or create an account; Net 30 shows only for approved accounts and needs a PO number; inspection wording is unchanged and starts unticked; marketing opt-in starts unticked; quote-only carts (Alaska, Hawaii, over 2,000 lb) get the quote form or showroom pickup; no message reveals that an email already has an account. All 21 error codes get new text of 90 characters or fewer, or are retired where their field is cut (E-102, E-402).
   - The work **differs, and the work is wrong**: Create-account form shows E-104 for an email on file, revealing the account. The other requirements are kept.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
