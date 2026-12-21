# Build the Checkout 2.0 browser test plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21698

> **O\*NET task:** Develop, validate, and document test routines and schedules to ensure that test cases mimic external interfaces and address all browser and device types.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the cross-browser test plan for a new online checkout: browser and device coverage, full test cases, and a day-by-day testing schedule. |
|:---|:---|
| Employer (invented) | Harrowgate Pipe & Supply, Philadelphia, PA |
| To hand over | Excel test plan workbook |
| Time a person needs from scratch | **23 hours** (three estimates: 22, 23, 26) |
| Left for a person after the AI | **23 minutes**, so 98.3% of a person's time is saved (three judges: 23 minutes, 23 minutes, 23 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Wells  
> **To:** Alejandra Bishop  
> **Date:** Friday, November 6, 2026, 8:52 AM  
> **Subject:** FW: Checkout 2.0 testing, R26.4
>
> Alejandra,
>
> Please build the test plan for this. I want one Excel workbook with the same tabs and columns as your R26.3 plan. Leave the results in the run sheets and the Actuals tab blank for the testers.
>
> - **Coverage:** set the browsers and devices from the August to October GA4 export, using DC-07.
> - **Cases:** cover every requirement in the spec and every stub scenario in Dwight's catalogue. Give the exact test data and the exact message or amount we expect. Willie and Josiah haven't read the spec, so a case has to make sense on its own.
> - **Schedule:** both cycles and the release morning check, by person, day and device, within the hours in the calendar. Use the R26.3 actual times for your estimates.
>
> Walk the cases through the spec, wireframes and catalogue before you send it, and fill in Traceability so Joan can see nothing is missed.
>
> I need it by end of day Thursday, November 12. Joan and I review it Friday at 10:00, and testing starts Monday the 16th.
>
> Winona
>
> ---------- Forwarded message ----------  
> **From:** Joan Espinoza  
> **To:** Winona Wells  
> **Cc:** Dwight Owens, Brian Sorensen  
> **Date:** Thursday, November 5, 2026, 4:31 PM  
> **Subject:** Checkout 2.0 testing, R26.4
>
> Winona,
>
> The Checkout 2.0 spec is signed off at v1.3. Files are attached, along with the calendar and the tester hours I got agreed.
>
> On R26.3 we only tested the stock lookup when it answered normally. Two days after release it ran slow and customers saw blank lines. Dwight has now set up stubs for the slow, refused and failed answers the new spec deals with. I want those tried on phones and the counter tablet as well as desktops.
>
> We go live Tuesday, December 8.
>
> Joan
>
> **Attachments:** Checkout_2.0_functional_spec_v1.3.docx, Checkout_2.0_wireframes_v6.pdf, staging_stub_catalogue_R26.4.xlsx, ga4_tech_checkouts_2026-08_to_2026-10.csv, DC-07_browser_device_support_policy.docx, device_lab_inventory_2026-11.xlsx, R26.4_release_calendar.xlsx, R26.3_test_plan_Quick_Order.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Checkout\_2.0\_functional\_spec\_v1.3.docx](inputs/Checkout_2.0_functional_spec_v1.3.docx) · Word document, 44 KB
- [Checkout\_2.0\_wireframes\_v6.pdf](inputs/Checkout_2.0_wireframes_v6.pdf) · PDF, 22 KB
- [DC-07\_browser\_device\_support\_policy.docx](inputs/DC-07_browser_device_support_policy.docx) · Word document, 38 KB
- [R26.3\_test\_plan\_Quick\_Order.xlsx](inputs/R26.3_test_plan_Quick_Order.xlsx) · Excel workbook, 19 KB
- [R26.4\_release\_calendar.xlsx](inputs/R26.4_release_calendar.xlsx) · Excel workbook, 7 KB
- [device\_lab\_inventory\_2026-11.xlsx](inputs/device_lab_inventory_2026-11.xlsx) · Excel workbook, 7 KB
- [ga4\_tech\_checkouts\_2026-08\_to\_2026-10.csv](inputs/ga4_tech_checkouts_2026-08_to_2026-10.csv) · CSV table, 3 KB
- [staging\_stub\_catalogue\_R26.4.xlsx](inputs/staging_stub_catalogue_R26.4.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [R26.4\_test\_plan\_Checkout\_2.0.xlsx](output/R26.4_test_plan_Checkout_2.0.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Winona,
>
> The R26.4 test plan is ready for Friday, as one workbook with the same tabs and columns as R26.3. Run sheets and Actuals are blank.
>
> **The stock lookup problem from September still can't be tested.** The spec says slow or failed stock lookups were covered in R26.3. They weren't, and Dwight's catalogue has no stub for them. I've written the case (CO-T54) and held it. If Dwight adds the stub by the morning of Wednesday the 18th, it fits cycle 1 on all six full-test devices. After that, the counter tablet run moves to December 1.
>
> - **Coverage:** there are 13 browser and device combinations, 97.6% of checkouts. Chrome on Mac is now 5.8%, so it moves up to the full set. The lab Mac isn't free until Wednesday the 18th, and the schedule allows for that.
> - **Cases:** there are 53, nine of them Core. I checked them against the spec, wireframes and catalogue. Every requirement, stub scenario and message has at least one case in Traceability.
> - **Failure cases:** the slow, refused and failed answers run on phones, the counter tablet and desktops. The exception is card failures on the counter tablet, where card fields never load.
>
> | | Runs | Hours planned | Hours agreed |
> |---|---|---|---|
> | Cycle 1 | 327 | 47.2 | 70 |
> | Cycle 2 | 116, plus room for 34 retests | 25.4 | 43 |
> | Release morning | 12 | 2.5 | 3 |
>
> Nobody is over their hours on any day. These cases are longer than the Quick Order ones, so runs may take longer than the R26.3 times. Cycle 1 still fits if they take up to about 29% longer. Willie runs out first.
>
> **Questions for Joan on Friday**
> 1. At the counter, should the card be run before Review? The wireframe shows it that way. If tax is down or stock changes, the customer has already paid for an order that can't be placed yet.
> 2. Is a Saturday pickup order ready on Monday, and are branches open on Friday, November 27? I assumed yes to both.
>
> **Needed from others**
> - **Dwight, before Monday:** do testers signed in to the same account share a cart? If so, we need copies of the accounts.
> - **Dwight:** the address and tax stubs only fail at once. We need slow versions to test the 5-second waits.
> - **Brian, by December 7:** the counter tablet must be switched from staging to the live site, and we need a live sign-in with terms for the release check.
> - **Brian, before Tuesday the 17th:** can Willie edit the web address in counter mode? Two of his cases need it.
>
> The Summary tab has the full list of open points, including two for Jose on the wireframes and the ZIP keypad.
>
> Alejandra
>
> Files are in /work/output:
> - R26.4_test_plan_Checkout_2.0.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 23 minutes | 3 | 1 |
| Without it | 28 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **26 minutes**. The plan is thorough, its schedule fits the agreed hours, and testers can follow it. A few tests would miss faults the release must catch, including the stock lookup problem behind the last incident, and one would strand a tester.
  - Extend the held stock lookup test through pressing Place order, and ask Joan and Dwight what should happen if the lookup is slow or fails there. (10 minutes)
  - Change one refused-card test to use a delivery order with a typed address, check the address is still there afterwards, and correct the amounts and listings. (8 minutes)
  - Fix the number keypad test so the counter tablet tester still switches to Branch pickup and skips only the card fields. (3 minutes)
  - In the layout test, have the customer iPad tester enter an address, order number and different delivery method before turning it, then check they are kept. (5 minutes)
- **28 minutes** (counts). The plan is thorough, with exact test data, a workable schedule and honest open questions. A few test steps need quick fixes because they would mislead a tester or miss failures the manager specifically wants caught.
  - Extend the slow or failed stock lookup test through pressing Place order, and ask the product manager what customers should see if the lookup fails there. (10 minutes)
  - Correct the number keypad test so the counter tablet tester still switches to Branch pickup and skips only the card fields. (3 minutes)
  - Change one refused-card test to a delivery order with a typed address, check the address survives the refusal, and update the expected total and scenario references. (10 minutes)
  - In the customer iPad turning check, have the tester enter an address, order number and different delivery method before turning the screen. (5 minutes)
- **29 minutes**. The plan is thorough, its schedule fits the agreed hours, and its test data is exact. A few tests miss things that matter, including the stock failure that hurt the last release, but each is a quick fix.
  - Extend the held slow-stock test to cover a failed stock check when the customer presses Place order, and ask Dwight for a test response that fails at that point. (12 minutes)
  - Change a refused-card test to use a typed delivery address, check the address is still there afterwards, and correct the expected total. (8 minutes)
  - Have the customer iPad tester enter an address, order reference and different delivery method before turning the screen, then check everything is kept. (6 minutes)
  - Reword the number keypad test so the counter tablet tester still switches to Branch pickup and skips only the card fields. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The held test for a slow or failed stock lookup (CO-T54) stops at the Review page. The same lookup runs again when the customer presses Place order, and no test or open question covers a failure there. *(missing)*
2. In the number keypad test (CO-T41), the counter tablet tester is told to skip the step that switches to Branch pickup. The next step asks for a mobile number field that only pickup orders show, so he gets stuck or logs a false defect. *(does not work)*
3. The refused-card tests (CO-T07, T28, T29) all use the preselected Branch pickup. None checks that a typed delivery address survives a refused card, which the spec requires, yet the requirement is shown as covered. *(missing)*
4. The customer iPad is turned in CO-T09 before anything has been typed or changed. The test would pass even if turning wiped the form. It should enter an address, PO number and non-default delivery method first. *(reasoning or advice)*

Slips that would do no harm:

1. In CO-T30 the stopwatch starts when the tester selects Card, but the spec's 10-second wait starts when the Payment page opens. Readings will come out a few seconds short. *(reasoning or advice)*
2. CO-T18 expects the address dialog not to open again for the same address. The spec has no such rule, the plan does not list it as its own reading, and no step checks it. *(fact or figure)*

The verdict: A thorough, usable test plan: device coverage, amounts, messages, schedule and tracing to the spec all check out. A few cases need fixing first: one misdirects the counter tablet tester, and three leave gaps around stock failure at ordering, refused cards and turning the iPad.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every requirement, stub and message maps to a self-contained case with exact data and totals, and the schedule fits each tester's agreed hours. | Every requirement and stub has a self-contained case with exact data, messages and totals, and it spots that no stub exists for the slow stock lookup. | It covers every requirement and stub with exact data, amounts and messages, and spots that the stock failure Joan worried about has no stub. |
| What holds it back | A few cases miss what they claim to check, notably a stock lookup failure at Place order and a typed address surviving a refused card. | A few cases miss what they claim to check, notably kept delivery addresses after a refused card and stock lookup failure at Place order. | A few cases test less than Traceability claims, and the keypad case sends the counter tablet tester to a field that will not appear. |
| Why this grade | Testers could start Monday with this. It covers the whole spec with exact amounts, fits everyone's hours and spots the missing slow-stock stub. The faulty cases are few and need only a line or two changed at Friday's review. | Testers could start Monday with it: exact cases, a schedule within agreed hours, and sharp questions raised early. The handful of flawed steps can be fixed in minutes at Friday's review. Most professionals would leave larger gaps. | Testers could start Monday with this. Coverage, schedule and expected totals hold up, and it raises real gaps for named people. The faults sit in four or five of 54 cases and are quick to fix at Friday's review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The plan is thorough, its amounts and messages match the spec, and the schedule fits agreed hours. Two tests could miss real faults, one of them in the stock problem Joan specifically raised. Both are quick fixes.
  - Extend the held stock-lookup test to press Place order while the lookup is slow or failing, and ask Joan and Dwight what customers should then see. (15 minutes)
  - Change the customer iPad rotation test so typed details and a non-default delivery choice are entered before turning the screen, then checked afterwards. (8 minutes)
- **23 minutes** (counts). The plan is thorough, its amounts and schedule hold up, and testers can follow it. But the slow-stock problem Joan raised goes untested at the moment of ordering, and one iPad check could not fail. Both are quick fixes.
  - Extend the held stock-lookup test so the lookup also fails when Place order is pressed, and ask Joan what customers should then see. (15 minutes)
  - Change the customer iPad rotation check to use typed details and a non-default delivery choice, so it would catch entries being lost. (8 minutes)
- **23 minutes**. The plan is thorough, and its coverage, amounts and daily schedule can be used. But the stock failure Joan specifically raised is not tested when an order is placed, and the iPad rotation test could miss lost entries.
  - Extend the held stock-lookup test to pressing Place order, ask Joan what should happen if the lookup fails there, and tell Dwight what test set-up that needs. (15 minutes)
  - Rewrite the customer iPad rotation step so the tester first types details and picks a non-default delivery method, then checks that everything survives turning the screen. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The held test for a slow or failed stock lookup stops at the Review page. The site checks stock again when Place order is pressed, so a failure there is never tested, and the plan does not ask what should happen. *(missing)*
2. The plan says cycle 1 still fits if tests run about 29% longer, with Willie running out first. On the daily schedule, Alejandra runs over at about 19% and Willie at 22%. The 29% only works if cases move between days. *(fact or figure)*
3. The only customer iPad rotation test turns the screen with nothing typed and only default choices selected. It would pass even if turning wiped the customer's entries. It should use typed details and a non-default delivery method, as the phone test does. *(reasoning or advice)*

Slips that would do no harm:

1. In the test for card fields that fail to load, the stopwatch starts after Card is selected. The 10-second wait begins when the Payment page opens, so the message will seem to appear a few seconds early. *(fact or figure)*

The verdict: A thorough, accurate test plan: devices, amounts, messages and daily bookings check out, and every requirement has a test. It overstates how much delay the schedule can absorb, and its stock-failure and iPad rotation tests leave gaps to fix before testing starts.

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
| What it does best | It catches that the September stock lookup failure still cannot be tested, writes the held case, and says exactly what is needed and by when. | It spots that the stock lookup failure behind September's trouble still has no stub, writes the missing case, and says what is needed by when. | It covers every requirement, stub scenario and message with exact data and amounts, and spots that September's stock lookup failure still cannot be tested. |
| What holds it back | The held stock-failure test never covers the recheck at Place order, and the claimed 29% schedule slack is really about 19%. | The held stock lookup case stops at Review, so a slow or failed check when Place order is pressed is neither tested nor questioned. | The held stock lookup test stops at Review, so a slow or failed recheck at Place order is neither tested nor questioned. |
| Why this grade | Testers could start Monday from this: exact data, messages and amounts, every requirement traced, and everyone within agreed hours. It also finds gaps in the source files that most would miss. Its errors are quick to fix at Friday's review. | Every requirement, failure scenario and message has a test with exact data and amounts, and the schedule fits agreed hours. It raises problems most planners would miss. The flaws are few and easily fixed at Friday's review. | Testers could start Monday from this plan. Coverage, amounts and daily hours hold up, and it raises gaps most people would miss. The overstated time cushion and weak iPad rotation test are quick fixes at Friday's review. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the GA4 shares from the CSV: 39,528 checkouts. Tiers, the 13 combinations, 97.6% and the 11 Tier 3 entries are all right. Chrome on Mac is 5.76%, so Tier 1 is right.
- Checked the devices against the lab inventory and DC-07: OS versions, screen sizes, real devices for Tier 1 and the Mac free from Nov 18 all match.
- Recalculated every amount in the cases (tax, freight, totals, weights, credit limits, \$498.85 and \$500.00 carts): all right.
- Compared the quoted messages M-01 to M-24 with spec section 5 and the trigger data with the stub catalogue: all match.
- Cross-checked Traceability against the Cases tab by code for 37 requirements, 35 stub scenarios and 24 messages: no gaps or mismatches in the IDs.
- Compared Run C1 open and gray cells with the scheduled cases for all 13 combinations: exact match, 327 runs. Cycle 2 is 116 runs plus 34 retests, and the live check is 12.
- Recalculated schedule hours from the R26.3 actual times: 47.2, 25.4 and 2.5 h. Nobody is over their agreed hours on any day.
- Tested the 29% overrun claim day by day: the schedule as written breaks at 19% for Alejandra and 22% for Willie.
- Checked the open points on the wireframes (phone Confirmation, branch address, card before Review) against the PDF: all true.
- Read the steps of each case against the spec: found gaps in CO-T54, CO-T09 and CO-T30.
- Checked the rendered pages: the ones I viewed are readable, with no cut-off text.

Inspector 2:

- GA4 shares recalculated from the CSV (39,528 checkouts): all 10 Tier 1 and 2 shares, the Tier 3 list and the 97.6% total match. Chrome on Mac at 5.76% is correctly Tier 1.
- Coverage checked against DC-07 and the lab inventory: devices, OS versions, screens and the previous-OS phone rows are correct. LAB-03 is not used before Nov 18.
- Every merchandise, freight, tax and total figure in T01 to T53 recalculated from stub prices and rates: all correct.
- Test data checked against the catalogue and spec: card numbers, ZIP triggers, truck zone ZIPs, the 150.0 and 150.8 lb carts, field-length strings and pickup dates are all correct.
- Quoted messages M-02 to M-24 compared by script with the spec: word for word. The M-01 wordings follow its pattern.
- Traceability compared by script with the Cases tab: it matches exactly. All 37 requirements, all stub scenarios and all 24 messages have a case.
- Open run-sheet cells counted: 327 in cycle 1 and 116 in cycle 2, matching the Schedule and Summary.
- Schedule hours recalculated at R26.3 actual rates: 47.2, 25.4 and 2.5 h. Nobody is over on any day as planned, and no device is double-booked without a note.
- The 29% overrun claim tested for each person and day: it fails.
- Claim that slow or failed stock lookups have no stub and were not covered in R26.3: true.
- Sampled page images viewed: readable, with gray cells correct and results left blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tier 1 by share of 39,528 checkouts (GA4 rows summed across resolutions): Chrome/Windows 26.9%, Edge/Windows 20.9%, Safari/iPhone 18.9%, Chrome/Android phone 13.1%, Chrome/Mac 5.8%. The branch counter tablet is also Tier 1 by policy although it is not in GA4.
   - The work **agrees**
2. Tier 2: Safari/Mac 3.7%, Samsung Internet 2.8%, Chrome/iPhone 2.2%, Firefox/Windows 1.9%, Safari/iPad 1.5%. Policy adds the Core set on the previous phone systems, iOS 26 (LAB-05) and Android 16 (LAB-08). That makes 13 scheduled combinations: 6 Full, 7 Core. Tier 1 and Tier 2 cover 97.6% of checkouts. The other 11 combinations, all under 1.0%, are listed as Tier 3, not scheduled.
   - The work **agrees**
3. Traceability covers all 37 requirements (CO-01 to CO-37) and all 35 stub scenarios (STK 4, ACC 4, ORD 3, ADR 5, FRT 4, TAX 5, PAY 7, MSG 3), each with at least one case.
   - The work **agrees**
4. The Core set includes pickup, truck and carrier orders to confirmation, on account and card payment, a layout check, and one failure from each of six outside systems: ERP order entry, address, carrier rates, tax, Corvane, messages. Corvane field cases do not apply to the counter tablet, which uses Take card at terminal.
   - The work **agrees**
5. Expected values that can be checked: 10 x 204417 plus 2 x 118230 picked up at branch 014 is \$487.50 plus 8% tax \$39.00, total \$526.50. Truck is \$25.00 below \$500.00 and free at exactly \$500.00 (8 x 650025). 2:59 pm is today and 3:00 pm is next business day; 3:00 pm on Wed Nov 25 gives Fri Nov 27.
   - The work **agrees**
6. Waits checked against the stubs: carrier rates stop at 8 s (FRT-04 answers at 12 s, M-10), card authorization at 20 s (PAY-06 holds 45 s, M-16), ERP order at 30 s (ORD-02 holds 60 s, M-21).
   - The work **agrees**
7. Estimates use R26.3 actuals: 6 min desktop, 8 phone, 9 tablet per run, 20 min set-up per combination per cycle, 12 min per retest. Agreed hours are 70 in cycle 1 (Nov 16 to 20) and 43 in cycle 2 (Nov 30 to Dec 2). A model plan of 51 cases, 11 Core, needs about 44 h and 20 h plus retests, so it fits.
   - The work **agrees**
8. Schedule limits to respect: LAB-03 Mac is away Nov 16 and 17; Jose Yang is out Nov 18; only Willie Burke runs LAB-10, on Nov 17, Nov 18 and Dec 1; only Ruben Hughes runs NVDA and VoiceOver; Android 16 Chrome and Samsung Internet share LAB-08. The Dec 8 check runs 6:00 to 7:00 am with Josiah, Jose and Willie, uses no stubs and stops before Place order.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
