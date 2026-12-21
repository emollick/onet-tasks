# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Test\_tool\_memo.docx

[Open the file](output/Test_tool_memo.docx) · Word document, 42 KB

**To:** Roger Tanaka **From:** Fatima Hudson **Copies:** Shirley Thibodeaux, Tariq Holmes **Date:** April 23, 2026

**We should use Corbel UITest to test TicketHouse and Playwright to test Grower Portal.** Corbel costs **\$8,216 in 2026**, which is \$6,816 for the year plus \$1,400 once for onboarding. After that it's **\$6,816 a year**, on a three-year term that ends in May 2029. Playwright is free. Both figures are inside Shirley's limits of \$12,000 and \$9,000.

By the August 14 freeze I'll have **116 tests** running every weeknight: the 60 from the pilot and 56 new ones. That covers every priority 1 and 2 case that can be automated, except 38 on the big settlement grid, which goes away in 2027.1.

**What I need from you:** sign by **Wednesday, May 13**, once checks 1 and 2 on page 3 have passed. The quote and our eval key both end on Friday, May 15.

#### Why this and not the others

|                                                     | **Larkwell** | **Corbel + Playwright** | **FlaUI + Playwright** |
|-----------------------------------------------------|--------------|-------------------------|------------------------|
| Planted bugs caught: ordinary TicketHouse forms (8) | 4            | 7                       | 7                      |
| Planted bugs caught: settlement grid (8)            | 4            | 8                       | 2                      |
| Planted bugs caught: Grower Portal (8)              | 6            | 8                       | 8                      |
| **All 24 planted bugs**                             | **14**       | **23**                  | **17**                 |
| Hours a week to keep the 60 pilot tests going\*     | 4.6          | 1.3                     | 3.9                    |
| Licenses, per year                                  | \$4,188      | \$6,816                 | \$0                    |

\*Leaves out the mornings lost to the locked screen, below. With them, Corbel + Playwright is 2.9.

These counts are lower than Josiah's for Larkwell (21) and FlaUI (22). He counted a bug as found if its test went red for any reason. I counted it only if the test failed at the step the bug breaks, and the tool still reported it red at the end.

**Larkwell** is cheaper and quicker to write in, but it hides bugs. When it can't find a button, it clicks the closest match and passes. With the Void button gone, it clicked Void Report and went green. On the settlement grid it compares pictures, so it passed a line showing 921.46 bushels where 912.46 was right. Even with its healing and retries switched off, I'd expect 20 of 24 at best, and it would still miss three wrong numbers in settlements, storage and contracts. Corbel costs \$2,628 a year more and saves me about three hours a week.

**FlaUI** needs a C# programmer. Logan is out from June 1 until after Labor Day, and Tariq can't help after May. **Playwright** covers the portal better than Corbel does because it can test Safari's engine. Safari is 49% of portal visits, and three of the planted bugs only showed up there.

**Corbel's bad Thursdays look like our doing.** On all three nights Josiah was working on the VMs at about 12:45, and the failures start within minutes. Closing a remote window leaves the desktop locked, and no tool can click on a locked desktop. FlaUI failed the same way on the same nights. Larkwell had already finished. Without those nights, 1.4% of Corbel's results were false alarms. Check 1 is there to prove this.

#### What to order (Shirley)

Corbel Tools quote **Q-26-0418**, Albert Richards, arichards@corbeltools.com. Three-year term, billed yearly in advance, net 30. Prices include sales tax.

| **Item**                                                          | **Quantity** | **Each, per year** | **Total**   |
|-------------------------------------------------------------------|--------------|--------------------|-------------|
| UITest Author, named user: Fatima Hudson                          | 1            | \$2,688            | \$2,688     |
| UITest Runtime, **floating**                                      | 2            | \$1,344            | \$2,688     |
| Extended Controls Pack (one for the Author, one for each Runtime) | 3            | \$480              | \$1,440     |
| **Yearly bill, May 2026, May 2027 and May 2028**                  |              |                    | **\$6,816** |
| Onboarding, once, May 2026                                        | 1            |                    | \$1,400     |
| **Total paid in 2026**                                            |              |                    | **\$8,216** |

Don't order the Web Module or any node-locked Runtimes. Two floating Runtimes can cover all six customer setups. Node-locked ones would need a license for every VM.

**What we're committed to:** \$20,448 in licenses plus the onboarding. We can add licenses at any time, but we can't drop any or get out before May 2029. Paying year by year would be \$8,520 the first year. At today's prices, even if we dropped the packs once 2027.1 removes the grid, that comes to \$1,512 more over three years, or \$3,312 more if 2027.1 slips past our renewal. Year by year only wins if we also drop a Runtime in 2027, by \$1,848. I'd take the fixed price.

#### What's automated by August 14, and what waits

| **Group**                                                 | **Cases** | **When**                                                     |
|-----------------------------------------------------------|-----------|--------------------------------------------------------------|
| Already scripted in the pilot (40 TicketHouse, 20 portal) | 60        | Scripts exist and carry over                                 |
| New, priority 1 (13 TicketHouse, 18 portal)               | 31        | By June 26                                                   |
| New, priority 2 (9 TicketHouse, 16 portal)                | 25        | By August 7                                                  |
| Priority 3, "nice to have"                                | 60        | After harvest                                                |
| Big settlement grid, not yet scripted (30 are priority 1) | 56        | By hand for 2026.2, then written as browser tests for 2027.1 |
| Needs a person, a device or paper                         | 52        | Always by hand                                               |

I have 168 hours: 86 go to writing tests, 32 to keeping them working, 31 to training, setup and the final pass, and about 19 are spare. If the new tests take longer than I expect, priority 2 portal tests slip first.

I'm not scripting the other 30 priority 1 grid cases. They'd take about 86 hours to write and only save 11 hours each time through, and the grid is due to go next spring. So one full pass by hand at the freeze is still about 39 hours on one setup, down from 60. **That time is outside my 12 hours a week.**

#### What runs where each night (Tariq)

[TABLE]

The second run stops for the backup, picks up at 3:00 and ends about 5:00, leaving an hour to spare. The two setups that run every night carry 52% of customers' tickets. Windows 11 at 150% carries 25% and wasn't in the pilot at all. The 45 tests are the priority 1 cases and the settlement tests.

- **VMs:** keep VM-A (Windows 10, 100%) and VM-B (Windows 11, 125%). Build Windows 11 at 150% and Server 2022 by **May 4** for the checks, and Windows 11 at 100% and Windows 10 at 125% by **May 22**. Only two are on at once.

- **Nobody remotes into a test VM between 10:30 pm and 6:00 am.** Use the host's console, and copy logs to the share.

- **Before the first test and again at 3:00,** check that the desktop is unlocked and TESTSQL answers. If not, stop and send one alert. No automatic retries.

#### What to check before you sign

| **Check**                                                                                                                                                                                    | **Who and when**         | **What counts as a pass**                                                                                                |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **1. The locked screen.** Remote into VM-B during a Corbel run and close the window. Run it again without doing that.                                                                        | Me and Tariq, May 4 to 8 | Red the first time, green the second. **If not, don't sign.** Albert gets the logs.                                      |
| **2. Windows 11 at 150%.** Run the 40 TicketHouse pilot tests there on the eval key.                                                                                                         | Me, May 4 to 8           | All green, or every red explained. **If not, don't sign.**                                                               |
| **3. Server 2022.** Same 40 tests.                                                                                                                                                           | Me, May 4 to 8           | Same. If it fails, sign anyway; I'll test that setup by hand (7% of tickets).                                            |
| **4. Questions for Albert, in writing.** Can the three packs be on a one-year term? Does the term end in May 2029 without renewing itself? Is anything else needed to run floating Runtimes? | Me, by May 8             | A yes on the packs would save about \$2,520, and I'd send Shirley a revised order. If it's a no, the order above stands. |
| **5. Windows licenses for the four new VMs.**                                                                                                                                                | Tariq, by May 8          | Any cost fits in the \$3,784 left in the 2026 budget.                                                                    |

If check 1 or 2 fails, I'll ask Albert to extend the quote and the key past May 15.

#### What I assumed

- I can pick up Corbel and Playwright as Josiah did. I allowed 25% more time per test than he took, plus time to work out expected values, which his Corbel and Playwright hours don't include.

- Friday night runs can go until 6:00 am Saturday, as they did in the pilot. I'll confirm that with Arthur.

- WebKit isn't a real iPhone, so I'll check the main portal pages on one before August 24. No tool caught the print preview bug, so print layout stays a check by hand.

- I'm the only one who'll know these tools. Onboarding takes up to four people, so I'd like Tariq to sit in (week of May 18).

The workbook, Test_tool_numbers.xlsx, has the sums, and a plan for each of the 284 cases.

## Test\_tool\_numbers.xlsx

[Open the file](output/Test_tool_numbers.xlsx) · Excel workbook, 564 KB

**Sheet: Start here**

| Test tool choice: the numbers behind the memo |   |   |
|---|---|---|
| Headrace Grain Systems. Goes with the memo of April 23, 2026. |   |   |
| The answer |   |   |
| Yearly bill, three-year term | 6816 | Corbel UITest for TicketHouse. Playwright for Grower Portal is free |
| Cash out in 2026 | 8216 | Includes \$1,400 onboarding. Shirley's limit is \$12,000 |
| Planted bugs caught, of 24, Corbel + Playwright | 23 | At the step the bug breaks, in the result reported |
| Planted bugs caught, of 24, Larkwell | 14 | Same rule |
| Tests automated by the August 14 freeze | 116 | 60 from the pilot and 56 new |
| Hours I have, May 4 to August 14 | 168 | 12 a week for 14 weeks |
| Hours not yet spoken for | 18.7047 | Spread through the plan; see Time plan |
| Minutes spare on each Runtime each night | 60.1517 | Of 390 |
| Customer tickets on setups we test nightly | 0.52 | All six setups get a run at least twice a week |
| What each sheet is for |   |   |
| Inputs | Prices, hours and assumptions. Change a yellow cell and the rest follows |   |
| Cost | For Shirley. The order, cash by year, the term, and the other ways to buy |   |
| Bugs caught | Each planted bug, by tool, and why Larkwell missed the ones it did |   |
| Why tests went red | Every reported result by cause, the locked screens, and the heals |   |
| Pilot hours | Where the hours went and the rates I took from them |   |
| Time plan | Week by week to the freeze, what waits, and what happens if I am slow |   |
| Cases | All 284 cases with the plan for each. Filter it |   |
| Nights | For Tariq. VMs, schedule, rules, and the sums that show it fits |   |
| Sites and browsers | What customers run and how much of it we cover |   |
| Run data, Hours data, Sites data | The source files the formulas read |   |
| Where my numbers differ from Josiah's and Larkwell's |   |   |
| Bugs caught. Their counts include any red while the bug was in the build. I count only a red at the step the bug breaks, in the result the tool reported. |   |   |
| Larkwell's 96.3% green leaves out March 5; Josiah's 93.0% includes it. A green run is only good news if there was no bug: see Bugs caught. |   |   |
| Larkwell's 68 hours saved is 273 heals at 15 minutes. Most are the same four UI changes healed again each night. Corbel's repairs for those four changes took 3.75 hours, all told. |   |   |

**Sheet: Inputs**

| Inputs you can change |   |   |
|---|---|---|
| Yellow cells are typed in. Everything else in the workbook follows from them and the pilot files. |   |   |
| Input | Value | Where it comes from |
| My hours a week | 12 | Roger's email, April 16 |
| Working weeks, May 4 to August 14 | 14 | 15 weeks less the week of July 6 |
| Hourly cost, me | 52 | Shirley's email, April 13 |
| Hourly cost, Tariq or Logan | 78 | Shirley's email, April 13 |
| Budget, 2026 | 12000 | Shirley's email. Licenses, training and equipment |
| Yearly limit, 2027 onward | 9000 | Shirley's email |
| UITest Author, per year | 3360 | Corbel quote |
| UITest Runtime, node-locked, per year | 1260 | Corbel quote |
| UITest Runtime, floating, per year | 1680 | Corbel quote |
| Extended Controls Pack, per license, per year | 600 | Corbel quote. Needed on each Author and each Runtime that touches the grid |
| Web Module, per year | 900 | Corbel quote. Edge, Chrome and Firefox; no Safari |
| Onboarding, once | 1400 | Corbel quote. Required for new customers |
| Three-year discount | 0.2 | Corbel quote. Off all yearly items for the whole term |
| Larkwell Team plan, per year | 4188 | Larkwell proposal. 2 users, 2 agents |
| Working out expected values, hours per new TicketHouse test | 0.5 | My assumption. Josiah did this once, in his Larkwell hours. His whole Larkwell time was 0.85 hours per ordinary-form test, so it can't be much more than half of that |
| Working out expected values, hours per new portal test | 0.25 | My assumption, same reasoning (0.45 hours per portal test in Larkwell) |
| Allowance for my pace against Josiah's | 1.25 | My assumption. He wrote scripts full time; I'll do it a day and a half a week |
| Pilot length in weeks | 5.8 | 29 nights, five a week |
| Minutes before the backup (10:30 pm to 2:00 am) | 210 | Tariq's email, April 10 |
| Minutes after the backup (3:00 to 6:00 am) | 180 | Tariq's email, April 10 |
| Seconds between tests | 3.5 | Run log, typical gap between one Corbel test and the next |
| Minutes to start a VM and run the two checks | 3 | My assumption |
| Assumptions behind the plan |   |   |
| 1. The eval scripts carry over (the quote says so), and the 60 pilot tests keep their expected values. |   |   |
| 2. I can work in Corbel and Playwright at the level Josiah reached. I allow 10 hours to learn Corbel and 5 to learn Playwright, the same as his log. |   |   |
| 3. Friday night runs finish by 6:00 am Saturday, as they did in the pilot. If Arthur needs the host sooner, the two smallest setups still get run twice a week and the next two drop from three nights to two. |   |   |
| 4. 2027.1 lands between April and July 2027. The 70 scriptable big-grid cases move to the browser with it. |   |   |
| 5. The Corbel term starts mid-May 2026 and is billed each May. |   |   |
| 6. Hand testing time is outside my 12 hours a week, as it is today. |   |   |

**Sheet: Cost**

| What to order and what it costs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Prices from Corbel quote Q-26-0418 and Larkwell LW-20931. Both include Minnesota sales tax. |   |   |   |   |   |   |   |   |   |
| The order: Corbel quote Q-26-0418, three-year term, billed yearly in advance |   |   |   |   |   |   |   |   |   |
| Item | Quantity | List price, year | Three-year price, year | Line total, year | Why this many |   |   |   |   |
| UITest Author | 1 | 3360 | 2688 | 2688 | Named to me. I'm the only one writing scripts |   |   |   |   |
| UITest Runtime, floating | 2 | 1680 | 1344 | 2688 | Two VMs run at once. Floating lets the two licenses cover six setups; node-locked would need one for each VM |   |   |   |   |
| Extended Controls Pack | 3 | 600 | 480 | 1440 | One for the Author and one for each Runtime. Needed for the 14 settlement-grid tests |   |   |   |   |
| Yearly bill |   |   |   | 6816 |   |   |   |   |   |
| Onboarding, once | 1 | 1400 | 1400 | 1400 | Two remote half days, up to four people. Not discounted |   |   |   |   |
| Web Module | 0 | 900 | 720 | 0 | Don't order. Playwright covers the portal for free and adds Safari |   |   |   |   |
| Cash by year |   |   |   |   |   |   |   |   |   |
|   | 2026 | 2027 | 2028 | Three years |   |   |   |   |   |
| Yearly bill (each May) | 6816 | 6816 | 6816 | 20448 |   |   |   |   |   |
| Onboarding | 1400 | 0 | 0 | 1400 |   |   |   |   |   |
| Playwright | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Total | 8216 | 6816 | 6816 | 21848 |   |   |   |   |   |
| Shirley's limit | 12000 | 9000 | 9000 |   |   |   |   |   |   |
| Left under the limit | 3784 | 2184 | 2184 |   |   |   |   |   |   |
| Committed through May 2029: three yearly bills. Licenses can be added any time but not dropped before then. What happens to the price after May 2029 is not in the quote. |   |   |   |   |   |   |   |   |   |
| Three-year term or one year at a time? License cost only |   |   |   |   |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Three years | Against the three-year term | What has to happen |   |   |   |
| Three-year term | 6816 | 6816 | 6816 | 20448 | 0 | Nothing. Price is fixed. Packs sit idle once the grid is gone |   |   |   |
| Yearly, drop the packs in May 2027 | 8520 | 6720 | 6720 | 21960 | 1512 | 2027.1 is live before the May 2027 renewal and prices hold |   |   |   |
| Yearly, 2027.1 slips a quarter | 8520 | 8520 | 6720 | 23760 | 3312 | Packs needed for a second year |   |   |   |
| Yearly, drop the packs and one Runtime in May 2027 | 8520 | 5040 | 5040 | 18600 | -1848 | 2027.1 on time, and we settle for one Runtime after that |   |   |   |
| Saved if Albert puts the packs on one year and we drop them in 2027 |   |   |   | 2520 | Three years of packs at 20% off, less one year at list. Question for Albert before signing |   |   |   |   |
| Yearly bill if the three packs came off the order |   |   |   | 5376 |   |   |   |   |   |
| Other ways to buy it |   |   |   |   |   |   |   |   |   |
| Option | Author | Node-locked | Floating | Packs | Web Module | Per year, one-year term | Per year, three-year term | Inside \$9,000? | What you get |
| The order | 1 | 0 | 2 | 3 | 0 | 8520 | 6816 | Yes | Six setups. The two largest every night, the other four two or three nights a week |
| One floating Runtime | 1 | 0 | 1 | 2 | 0 | 6240 | 4992 | Yes | Two setups a night fill the Runtime. Either the two largest only (52% of tickets), or every setup once in three nights |
| Two node-locked Runtimes | 1 | 2 | 0 | 3 | 0 | 7680 | 6144 | Yes | Two setups only. Moving a license takes 90 days |
| Four node-locked Runtimes | 1 | 4 | 0 | 5 | 0 | 11400 | 9120 | No | Four setups, 84% of tickets |
| Three floating Runtimes | 1 | 0 | 3 | 4 | 0 | 10800 | 8640 | Three-year only | More room than the tests need |
| Two floating, pack on one Runtime only | 1 | 0 | 2 | 2 | 0 | 7920 | 6336 | Yes | Saves \$480 a year. But the grid tests would have to move from VM to VM on one Runtime, and if it stops there are no settlement tests that night |
| Two floating, no packs | 1 | 0 | 2 | 0 | 0 | 6720 | 5376 | Yes | No settlement-grid tests in the release that fixes settlements |
| The order plus Corbel for the portal | 1 | 0 | 2 | 3 | 1 | 9420 | 7536 | Three-year only | Adds no browser we lack. Still no Safari |
| Against the others, per year |   |   |   |   |   |   |   |   |   |
|   | Licenses | Once | My upkeep, pilot rate | Licenses and upkeep | Note |   |   |   |   |
| Corbel + Playwright | 6816 | 1400 | 3496.55 | 10312.6 | Upkeep at 60 tests, without the locked-screen mornings |   |   |   |   |
| Larkwell | 4188 | 0 | 12471 | 16659 | Two agents. Includes reading the heal list, which has to be read |   |   |   |   |
| FlaUI + Playwright | 0 | 0 | 13753.1 | 13753.1 | Needs a C# programmer. Logan is out June 1 to Labor Day and Tariq can't after May. Missed 6 of the 8 settlement-grid bugs |   |   |   |   |
| Corbel + Playwright less Larkwell | 2628 | 1400 | -8974.48 | -6346.48 |   |   |   |   |   |

**Sheet: Bugs caught**

| Which tool caught which planted bug |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counted from the run log. "Caught" means the result the tool reported was red, at the step the bug breaks. |   |   |   |   |   |   |   |   |   |   |
| Bug | Test | Area | Severity | What was wrong | Larkwell | Corbel | FlaUI or Playwright | Corbel + Playwright | Larkwell, first try | Why Larkwell missed it |
| BG-01 | TH-03 | Ordinary form | High | Re-weigh tare is ignored, net still uses the stored tare | 8 | 8 | 8 | 8 | 8 |   |
| BG-02 | TH-27 | Settlement grid | High | Split ticket accepts percents that total 100.01 | 8 | 8 | 0 | 8 | 8 |   |
| BG-03 | GP-02 | Portal | High | Expired password reset link still works | 8 | 4 | 8 | 8 | 8 |   |
| BG-04 | TH-09 | Ordinary form | High | Moisture shrink applied to corn at 14.0% | 8 | 8 | 8 | 8 | 8 |   |
| BG-05 | TH-29 | Settlement grid | High | Net bushels on one settlement line have two digits swapped | 0 | 8 | 0 | 8 | 0 | Compared a picture of the grid; swapped digits scored above 0.80 |
| BG-06 | TH-12 | Ordinary form | High | Void button missing for the Scale Operator role | 0 | 8 | 8 | 8 | 0 | Healed to 'Void Report' and carried on |
| BG-07 | GP-05 | Portal | Medium | Ticket list date filter is off by one day | 6 | 4 | 7 | 7 | 6 |   |
| BG-08 | TH-14 | Ordinary form | High | Weight can be captured while the scale is still in motion. Comes and goes, depends on timing | 0 | 4 | 5 | 4 | 5 | Red on the first try 5 times; the retry passed every time |
| BG-09 | TH-31 | Settlement grid | High | Third and fourth landlord shares not shown in the grid | 8 | 7 | 0 | 7 | 8 |   |
| BG-10 | TH-17 | Ordinary form | Medium | Test weight discount picks the next bracket up at exact values | 8 | 7 | 8 | 7 | 8 |   |
| BG-11 | GP-08 | Portal | High | 2025 statement link missing from the statements page | 0 | 4 | 8 | 8 | 0 | Healed to '2024 Statement' and carried on |
| BG-12 | TH-33 | Settlement grid | Medium | Storage charge counts from ticket date, not end of free time | 0 | 7 | 0 | 7 | 0 | Compared a picture of the grid; wrong charge passed |
| BG-13 | TH-20 | Ordinary form | High | Bin transfer lowers the source bin but does not raise the destination | 8 | 8 | 8 | 8 | 8 |   |
| BG-14 | TH-35 | Settlement grid | High | 'Apply to Contract' button missing when contract is partly filled | 0 | 7 | 7 | 7 | 0 | Healed to 'New Contract' and carried on |
| BG-15 | TH-22 | Ordinary form | Low | Print preview drops the second line of remarks | 0 | 0 | 0 | 0 | 0 | Every tool missed it. Only shows on the rendered page |
| BG-16 | GP-11 | Portal | High | Safari only: sticky footer covers the Accept button | 4 | 0 | 4 | 4 | 4 |   |
| BG-17 | TH-36 | Settlement grid | High | Contract price cut to two decimals in the grid | 0 | 7 | 0 | 7 | 0 | Compared a picture of the grid; wrong price passed |
| BG-18 | TH-25 | Ordinary form | Medium | Hold checkbox missing, only Reject is shown | 0 | 8 | 8 | 8 | 0 | Healed to 'Reject' and carried on |
| BG-19 | GP-13 | Portal | Medium | Safari only: target price expiry date saves blank | 4 | 0 | 4 | 4 | 4 |   |
| BG-20 | TH-38 | Settlement grid | High | Voided settlement still counted in the footer total | 8 | 6 | 0 | 6 | 8 |   |
| BG-21 | GP-15 | Portal | High | Direct deposit form has no Save button, only Save Draft | 0 | 4 | 8 | 8 | 0 | Healed to 'Save Draft' and carried on |
| BG-22 | TH-40 | Settlement grid | High | Soybean checkoff line missing from deductions | 8 | 8 | 8 | 8 | 8 |   |
| BG-23 | GP-17 | Portal | High | Split view shows the full ticket to each party, not the share | 8 | 4 | 8 | 8 | 8 |   |
| BG-24 | GP-19 | Portal | Medium | Safari only: menu does not open at phone width | 4 | 0 | 4 | 4 | 4 |   |
| RB-01 | TH-06 | Ordinary form | Medium | Two scale operators can get the same ticket number | 6 | 5 | 6 | 5 | 6 |   |
| RB-02 | GP-09 | Portal | Low | Crop year 2024 listed twice in settlement list | 6 | 3 | 6 | 6 | 6 |   |
| Numbers are nights and setups where the bug was caught. Zero means never caught. RB-01 and RB-02 are the two real bugs the pilot turned up; they are not in the 24. |   |   |   |   |   |   |   |   |   |   |
| Planted bugs caught, of 24 |   |   |   |   |   |   |   |   |   |   |
| Area |   |   | Planted |   | Larkwell | Corbel | FlaUI or Playwright | Corbel + Playwright | Larkwell, first try |   |
| Ordinary form |   |   | 8 |   | 4 | 7 | 7 | 7 | 5 |   |
| Settlement grid |   |   | 8 |   | 4 | 8 | 2 | 8 | 4 |   |
| Portal |   |   | 8 |   | 6 | 5 | 8 | 8 | 6 |   |
| All 24 |   |   | 24 |   | 14 | 20 | 17 | 23 | 15 |   |
| Went red at least once, any reason (how Josiah counted) |   |   |   |   | 21 | 20 | 22 |   |   |   |
| Josiah's 21, 20 and 22, and Larkwell's own 21, count any red while the bug was in the build. Some of those reds were for another reason (SQL Server down, a picture that did not match) or turned green on a retry. |   |   |   |   |   |   |   |   |   |   |
| Larkwell at its best: with retries off it would also have reported BG-08, and with healing off it should have stopped on the five missing buttons, boxes and links. That makes 20 of 24. It would still have passed three wrong numbers on the settlement grid (BG-05, BG-12, BG-17), because it compares a … |   |   |   |   |   |   |   |   |   |   |

**Sheet: Why tests went red**

| Every reported result, sorted by cause |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One result per test, tool, setup and night. For Larkwell that is the last of up to three tries. |   |   |   |   |   |   |
| Cause of the reported result | Larkwell | Corbel | FlaUI | Playwright | Total | What it means |
| Caught bug | 110 | 137 | 74 | 57 | 378 | Red at the step a known bug breaks |
| Pass | 3155 | 2510 | 1934 | 1065 | 8664 | Green, no bug in that build for that test |
| Pass, bug in build | 80 | 13 | 52 | 0 | 145 | Green while the bug was in the build. A miss, or for BG-08 a night the bug did not show itself |
| Screen locked | 0 | 160 | 47 | 0 | 207 | VM desktop was locked. See below |
| SQL Server down | 120 | 0 | 35 | 17 | 172 | March 5, test SQL Server down until about 11:20 pm. Larkwell ran first and lost the night |
| Script behind UI change | 0 | 42 | 76 | 12 | 130 | A button or menu had changed on purpose and the script was not fixed yet |
| False alarm | 15 | 38 | 102 | 9 | 164 | Red with no bug, no outage and no UI change |
| All results | 3480 | 2900 | 2320 | 1160 | 9860 |   |
| Reported green | 0.9296 | 0.87 | 0.856 | 0.9181 | FlaUI and Playwright together are Josiah's 87.7% |   |
| False alarms, outages and locked screens left out | 0.0045 | 0.0139 | 0.0456 | 0.0079 | Share of the remaining results |   |
| False alarms on the first try | 0.0705 | 0.0139 | 0.0456 | 0.0079 | Before Larkwell retries |   |
| Corbel's bad Thursdays were a locked screen |   |   |   |   |   |   |
| Night and machine | Larkwell | Corbel | FlaUI | Corbel tests that ran | What Josiah's diary says happened |   |
| 2026-03-12  VM-B | 0 | 40 | 13 | 40 | Remoted in about 12:40 am, closed the window about 12:50 |   |
| 2026-03-19  VM-B | 0 | 40 | 12 | 40 | Pulled the heal log "same time as last week" |   |
| 2026-03-26  VM-A | 0 | 40 | 10 | 40 | Cleared disk space about 12:45 am |   |
| 2026-03-26  VM-B | 0 | 40 | 12 | 40 | Cleared disk space about 12:45 am |   |
| On all four machine-nights, the first locked-screen red starts between 12:52 and 12:56 am, just after Josiah was on the machine, and every later test on that VM fails with "Access is denied. No active window" (Corbel) or "screen capture is blank" (FlaUI). FlaUI was running when it happened and … |   |   |   |   |   |   |
| What Larkwell healed |   |   |   |   |   |   |
| Heal events | Count | What it means |   |   |   |   |
| Around an intended UI change | 206 | The same four changes healed again on later nights, because the scripts were never updated |   |   |   |   |
| Around a planted bug | 40 | Five bugs hidden, eight heals each. Confidence 0.82 to 0.96, the same range as the good heals, so a higher threshold would not weed them out |   |   |   |   |
| Other | 27 | Slow pages and loose object names |   |   |   |   |
| All heals | 273 | Larkwell values these at 68 hours saved. Corbel needed the repair hours on the Pilot hours sheet for the same four changes |   |   |   |   |

**Sheet: Pilot hours**

| Where the pilot hours went |   |   |   |   |
|---|---|---|---|---|
| Summed from the hours log (Hours data sheet). |   |   |   |   |
| Josiah's and Logan's hours | Larkwell | Corbel | FlaUI + Playwright | Note |
| Learning | 6 | 10 | 5 |   |
| Setup | 0 | 0 | 14 |   |
| Writing, ordinary forms (26 tests) | 22 | 30.25 | 42.5 | Larkwell's includes working out the expected values once for all three tools |
| Writing, settlement grid (14 tests) | 14 | 25 | 52.5 |   |
| Writing, portal (20 tests) | 9 | 16 | 14 |   |
| Checking results, TicketHouse | 21.75 | 12.25 | 7.75 |   |
| Checking results, portal | 3.25 | 1.5 | 1 |   |
| Fixing scripts, TicketHouse | 1.5 | 3 | 13.5 |   |
| Fixing scripts, portal | 0.25 | 0.75 | 0.5 |   |
| All hours logged to the tool | 77.75 | 98.75 | 150.75 | Matches Josiah's 77.8, 98.8 and 150.8 |
| Of which locked-screen mornings | 0 | 9.25 | 0 | March 13, 20 and 27: re-running Corbel by hand |
| Hours per test written, pilot |   |   |   |   |
|   | Larkwell | Corbel | FlaUI + Playwright |   |
| Ordinary form | 0.8462 | 1.1635 | 1.6346 |   |
| Settlement grid | 1 | 1.7857 | 3.75 |   |
| Portal | 0.45 | 0.8 | 0.7 |   |
| Hours a week to keep the same 60 tests going |   |   |   |   |
|   | Larkwell | Corbel + Playwright | FlaUI + Playwright | Note |
| Checking and fixing, as logged | 4.6121 | 2.8879 | 3.9224 | Corbel for TicketHouse, Playwright for the portal |
| Same, without the locked-screen mornings | 4.6121 | 1.2931 | 3.9224 | What I expect once nobody remotes into the VMs at night |
| My time saved a year against Larkwell |   | 8974.48 | At 60 tests. Time, not cash. Compare with the license difference on the Cost sheet |   |
| Same, if the locked-screen mornings kept happening |   | 4662.07 |   |   |
| Rates used in the time plan |   |   |   |   |
|   | TicketHouse | Portal | How |   |
| Hours to write one new test | 2.0793 | 1.1875 | (Pilot hours per test + expected values) x pace allowance |   |
| Hours to write one settlement-grid test | 2.8571 | Same method |   |   |
| Checking, hours per 100 results | 0.1389 | 0.0862 | Pilot hours over pilot results, locked-screen nights left out |   |
| Fixing, hours per script per week | 0.0129 | 0.0043 | Assumes UI changes keep coming at the pilot's pace |   |

**Sheet: Time plan**

| My hours from May 4 to the August 14 freeze |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 hours a week, 14 working weeks (out the week of July 6). Yellow columns are the plan; the rest is worked out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Hours | Fixed work | Fixed hours | New TH P1 | New portal P1 | New TH P2 | New portal P2 | Setups a night, TH | Browsers a night | Upkeep hours | Writing hours | Spare | TH scripts at end | Portal scripts at end |
| At the start |   |   |   |   |   |   |   |   |   |   |   |   | 40 | 20 |
| May 4 | 12 | Checks before signing (4), learn Playwright (5) | 9 | 0 | 1 | 0 | 0 | 2 | 2 | 1.3314 | 1.1875 | 0.4811 | 40 | 21 |
| May 11 | 12 | New VMs, nightly schedule, pre-run checks | 4 | 0 | 5 | 0 | 0 | 2 | 2 | 1.3443 | 5.9375 | 0.7182 | 40 | 26 |
| May 18 | 12 | Corbel onboarding (8), practice (2) | 10 | 0 | 0 | 0 | 0 | 2 | 2 | 1.409 | 0 | 0.591 | 40 | 26 |
| May 25 | 12 | Last two VMs into the schedule | 2 | 3 | 1 | 0 | 0 | 2 | 2 | 1.409 | 7.4255 | 1.1655 | 43 | 27 |
| June 1 | 12 |   | 0 | 3 | 2 | 0 | 0 | 3.45 | 3 | 2.0518 | 8.613 | 1.3353 | 46 | 29 |
| June 8 | 12 |   | 0 | 3 | 2 | 0 | 0 | 3.45 | 3 | 2.1969 | 8.613 | 1.1901 | 49 | 31 |
| June 15 | 12 |   | 0 | 3 | 2 | 0 | 0 | 3.45 | 3 | 2.3421 | 8.613 | 1.045 | 52 | 33 |
| June 22 | 12 |   | 0 | 1 | 5 | 0 | 0 | 3.45 | 3 | 2.4872 | 8.0168 | 1.496 | 53 | 38 |
| June 29 | 12 |   | 0 | 0 | 0 | 3 | 2 | 3.45 | 3 | 2.6103 | 8.613 | 0.7767 | 56 | 40 |
| July 6 | 0 | Out | 0 | 0 | 0 | 0 | 0 | 3.45 | 3 | 0 | 0 | 0 | 56 | 40 |
| July 13 | 12 | Catch up after the week out | 2 | 0 | 0 | 2 | 2 | 3.45 | 3 | 2.7555 | 6.5337 | 0.7109 | 58 | 42 |
| July 20 | 12 |   | 0 | 0 | 0 | 2 | 4 | 3.45 | 3 | 2.8637 | 8.9087 | 0.2276 | 60 | 46 |
| July 27 | 12 |   | 0 | 0 | 0 | 2 | 4 | 3.45 | 3 | 3.0065 | 8.9087 | 0.0849 | 62 | 50 |
| August 3 | 12 |   | 0 | 0 | 0 | 0 | 4 | 3.45 | 3 | 3.1492 | 4.75 | 4.1008 | 62 | 54 |
| August 10 | 12 | Full pass before the freeze, notes | 4 | 0 | 0 | 0 | 0 | 3.45 | 3 | 3.2182 | 0 | 4.7818 | 62 | 54 |
| Total | 168 |   | 31 | 13 | 18 | 9 | 16 |   |   | 32.1751 | 86.1202 | 18.7047 | 62 | 54 |
| Should be | 168 |   |   | 13 | 18 | 9 | 16 |   |   |   |   |   |   |   |
| What I have at the freeze and what waits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Tests |   | Minutes by hand, one pass |   |   |   | Note |   |   |   |   |   |   |   |
| Scripted in the pilot | 60 |   | 769 |   |   |   | Scripts exist and carry over |   |   |   |   |   |   |   |
| Write by August 14 | 56 |   | 487 |   |   |   | All priority 1 and 2 cases off the grid that can be automated |   |   |   |   |   |   |   |
| Waits until after harvest | 60 |   | 534 |   |   |   | Priority 3 (nice to have), half TicketHouse, half portal |   |   |   |   |   |   |   |
| By hand until 2027.1 | 56 |   | 1260 |   |   |   | Big-grid cases. The grid goes away in 2027.1, so these get written once, as browser tests |   |   |   |   |   |   |   |
| By hand always | 52 |   | 566 |   |   |   | Needs a person, a device, paper or judgment |   |   |   |   |   |   |   |
| All cases | 284 |   | 3616 |   |   |   |   |   |   |   |   |   |   |   |
| Automated at the freeze | 116 |   | 1256 |   |   |   |   |   |   |   |   |   |   |   |
| Hours by hand, one pass, at the freeze |   |   | 39.3333 |   |   |   |   |   |   |   |   |   |   |   |
| Hours by hand, one pass, today |   |   | 60.2667 |   |   |   |   |   |   |   |   |   |   |   |
| Priority 1 hours by hand at the freeze |   |   | 15.1833 |   |   |   |   |   |   |   |   |   |   |   |
| Why I am not writing the other priority 1 grid tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Priority 1 grid cases not scripted |   |   | 30 |   |   |   |   |   |   |   |   |   |   |   |
| Hours to write them |   |   | 85.7143 |   |   |   |   |   |   |   |   |   |   |   |
| Hours to run them by hand, one pass |   |   | 10.6667 |   |   |   |   |   |   |   |   |   |   |   |
| Passes needed to pay back |   |   | 8.0357 |   |   |   |   |   |   |   |   |   |   |   |
| One big release (2026.2) is tested before the grid goes away in April to July 2027. The scripts would be thrown out before they paid back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If I am wrong about the time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If working out expected values takes twice as long, extra hours |   |   | 24.375 |   |   |   |   |   |   |   |   |   |   |   |
| Priority 2 portal tests that would slip past the freeze |   |   | 5 |   |   |   |   |   |   |   |   |   |   |   |
| Upkeep a week once all are running, hours |   |   | 3.2182 |   |   |   |   |   |   |   |   |   |   |   |
| My time through the freeze, at cost |   |   | 8736 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cases**

| All 284 regression cases and what happens to each |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Case list as in regression\_cases\_2026.2.xlsx. Use the filter on the Plan column. |   |   |   |   |   |   |   |   |   |   |   |
| Case | Module | Title | Platform | On big grid | Priority | Manual minutes | Automate | Pilot test | Plan | Tool | Why not automated |
| RG-001 | Ticket entry | Inbound ticket, soybeans, weigh-out tare | Desktop | N | 1 | 8 | Y | TH-02 | Scripted in the pilot | Corbel |   |
| RG-002 | Ticket entry | Post inbound ticket to bin | Desktop | N | 1 | 15 | Y | TH-04 | Scripted in the pilot | Corbel |   |
| RG-003 | Ticket entry | Copy previous ticket with F6 | Desktop | N | 3 | 15 | Y |   | Waits until after harvest | Corbel |   |
| RG-004 | Ticket entry | Ticket number sequence across two scale operators | Desktop | N | 1 | 15 | Y | TH-06 | Scripted in the pilot | Corbel |   |
| RG-005 | Ticket entry | Inbound ticket, spring wheat, two-axle truck | Desktop | N | 2 | 12 | Y |   | Write by August 14 | Corbel |   |
| RG-006 | Ticket entry | Search by driver name, partial | Desktop | N | 3 | 15 | Y |   | Waits until after harvest | Corbel |   |
| RG-007 | Ticket entry | Ticket color flag by commodity | Desktop | N | 3 | 15 | Y |   | Waits until after harvest | Corbel |   |
| RG-008 | Ticket entry | Edit open ticket, change commodity before posting | Desktop | N | 1 | 12 | Y |   | Write by August 14 | Corbel |   |
| RG-009 | Ticket entry | Void posted ticket as Scale Operator | Desktop | N | 1 | 12 | Y | TH-12 | Scripted in the pilot | Corbel |   |
| RG-010 | Ticket entry | Ticket notes over 250 characters | Desktop | N | 3 | 15 | Y |   | Waits until after harvest | Corbel |   |
| RG-011 | Ticket entry | Ticket list column widths remembered | Desktop | N | 3 | 8 | Y |   | Waits until after harvest | Corbel |   |
| RG-012 | Ticket entry | Edit posted ticket asks for reason and keeps original | Desktop | N | 1 | 15 | Y |   | Write by August 14 | Corbel |   |
| RG-013 | Ticket entry | Exploratory session, new ticket form | Desktop | N | 1 | 12 | N |   | By hand always | None | Exploratory |
| RG-014 | Ticket entry | Look up ticket by truck ID | Desktop | N | 2 | 8 | Y | TH-13 | Scripted in the pilot | Corbel |   |
| RG-015 | Ticket entry | Outbound ticket, semi, weigh empty then full | Desktop | N | 1 | 10 | Y |   | Write by August 14 | Corbel |   |
| RG-016 | Ticket entry | Re-weigh replaces stored tare on open ticket | Desktop | N | 1 | 15 | Y | TH-03 | Scripted in the pilot | Corbel |   |
| RG-017 | Ticket entry | Inbound ticket, corn, stored tare | Desktop | N | 1 | 10 | Y | TH-01 | Scripted in the pilot | Corbel |   |
| RG-018 | Ticket entry | Post outbound ticket to railcar | Desktop | N | 1 | 15 | Y | TH-05 | Scripted in the pilot | Corbel |   |
| RG-019 | Ticket entry | Hold and Reject flags on inbound ticket | Desktop | N | 1 | 12 | Y | TH-25 | Scripted in the pilot | Corbel |   |
| RG-020 | Ticket entry | Duplicate truck ID warning | Desktop | N | 2 | 12 | Y |   | Write by August 14 | Corbel |   |
| RG-021 | Ticket entry | Post ticket with remarks, two lines | Desktop | N | 2 | 10 | Y | TH-07 | Scripted in the pilot | Corbel |   |
| RG-022 | Ticket entry | Open ticket survives TicketHouse restart | Desktop | N | 1 | 15 | Y |   | Write by August 14 | Corbel |   |
| RG-023 | Scale capture | Over-capacity weight 120,000 lb flagged | Desktop | N | 2 | 15 | Y |   | Write by August 14 | Corbel |   |
| RG-024 | Scale capture | Pull serial cable mid-capture | Desktop | N | 1 | 15 | N |   | By hand always | None | Needs a person |
| RG-025 | Scale capture | Indicator power loss and recovery | Desktop | N | 1 | 10 | N |   | By hand always | None | Needs a person |
| RG-026 | Scale capture | Fairbanks FB2550 over Ethernet | Desktop | N | 1 | 8 | N |   | By hand always | None | Needs the indicator on the bench |
| RG-027 | Scale capture | Rice Lake 720i on real serial cable | Desktop | N | 1 | 8 | N |   | By hand always | None | Needs the indicator on the bench |
| RG-028 | Scale capture | Axle scale sum of three | Desktop | N | 2 | 15 | N |   | By hand always | None | Needs the indicator on the bench |
| RG-029 | Scale capture | Indicator capture, Cardinal 225 emulator, stable weight | Desktop | N | 1 | 8 | Y |   | Write by August 14 | Corbel |   |
| RG-030 | Scale capture | USB serial adapter unplugged and moved to new port | Desktop | N | 2 | 12 | N |   | By hand always | None | Needs a person |
| RG-031 | Scale capture | Capture weight from indicator, truck rolling onto deck | Desktop | N | 1 | 12 | Y | TH-14 | Scripted in the pilot | Corbel |   |
| RG-032 | Scale capture | Remote display board shows weight outdoors | Desktop | N | 3 | 8 | N |   | By hand always | None | Needs the board |
| RG-033 | Scale capture | Switch between inbound and outbound scale | Desktop | N | 3 | 10 | Y |   | Waits until after harvest | Corbel |   |
| RG-034 | Scale capture | Remote display mirrors captured weight | Desktop | N | 3 | 10 | Y |   | Waits until after harvest | Corbel |   |
| RG-035 | Scale capture | Gross under tare is refused | Desktop | N | 1 | 12 | Y |   | Write by August 14 | Corbel |   |
| RG-036 | Scale capture | Two indicators, two COM ports | Desktop | N | 2 | 12 | N |   | By hand always | None | Needs both indicators |
| RG-037 | Scale capture | Indicator capture, Rice Lake 720i emulator, stable weight | Desktop | N | 1 | 10 | Y |   | Write by August 14 | Corbel |   |
| RG-038 | Scale capture | Indicator clock drift message | Desktop | N | 3 | 15 | N |   | By hand always | None | Needs the indicator on the bench |
| RG-039 | Scale capture | Indicator disconnect shows NO SIGNAL | Desktop | N | 1 | 8 | Y | TH-16 | Scripted in the pilot | Corbel |   |
| RG-040 | Scale capture | Manual weight entry needs reason code | Desktop | N | 1 | 15 | Y | TH-15 | Scripted in the pilot | Corbel |   |
| RG-041 | Scale capture | Cardinal 225 on real serial cable | Desktop | N | 1 | 15 | N |   | By hand always | None | Needs the indicator on the bench |
| RG-042 | Grading | Grade sheet easy to read at arm's length | Desktop | N | 3 | 15 | N |   | By hand always | None | Judgment |
| RG-043 | Grading | Moisture meter unplugged | Desktop | N | 2 | 10 | N |   | By hand always | None | Needs the meter |
| RG-044 | Grading | Barley, plump and thin entry | Desktop | N | 3 | 10 | Y |   | Waits until after harvest | Corbel |   |
| RG-045 | Grading | Moisture shrink, corn, 14.0 / 15.0 / 15.1 / 18.5% | Desktop | N | 1 | 12 | Y | TH-09 | Scripted in the pilot | Corbel |   |
| RG-046 | Grading | Sunflowers, oil content entry | Desktop | N | 3 | 15 | Y |   | Waits until after harvest | Corbel |   |
| RG-047 | Grading | Canola, dockage entry | Desktop | N | 3 | 10 | Y |   | Waits until after harvest | Corbel |   |
| RG-048 | Grading | Test weight discount table, corn 50 to 56 lb | Desktop | N | 1 | 8 | Y | TH-17 | Scripted in the pilot | Corbel |   |
| RG-049 | Grading | Oats, test weight discount | Desktop | N | 3 | 10 | Y |   | Waits until after harvest | Corbel |   |
| RG-050 | Grading | Post ticket, moisture 15.0% and under | Desktop | N | 1 | 15 | Y | TH-08 | Scripted in the pilot | Corbel |   |
| RG-051 | Grading | Protein premium scale, spring wheat 13.0 to 15.5 | Desktop | N | 1 | 10 | Y |   | Write by August 14 | Corbel |   |
| RG-052 | Grading | Moisture shrink, spring wheat, 13.5 / 14.5% | Desktop | N | 1 | 10 | Y |   | Write by August 14 | Corbel |   |
| RG-053 | Grading | Foreign material deduction, soybeans over 1.0% | Desktop | N | 1 | 15 | Y |   | Write by August 14 | Corbel |   |
| RG-054 | Grading | Post ticket with dockage, spring wheat | Desktop | N | 2 | 12 | Y | TH-10 | Scripted in the pilot | Corbel |   |
| RG-055 | Grading | Moisture meter reading over USB, GAC 2500 | Desktop | N | 1 | 8 | N |   | By hand always | None | Needs the meter |
| RG-056 | Grading | Damage discount, corn, total over 5.0% | Desktop | N | 2 | 15 | Y |   | Write by August 14 | Corbel |   |
| RG-057 | Grading | Change of discount table applies only from effective date | Desktop | N | 1 | 10 | Y |   | Write by August 14 | Corbel |   |

… (227 more rows in the original file)

**Sheet: Nights**

| What runs on which machine each night |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| For Tariq. Times are worked out from the pilot run times. |   |   |   |   |   |   |   |
| VMs to build |   |   |   |   |   |   |   |
| VM (name is a suggestion) | Windows | Scaling | Share of tickets | Runs | Runtime | Needed by | Note |
| TH-W11-125 (today's VM-B) | Windows 11 Pro | 125% | 0.27 | Every weeknight, first | Runtime 1 | Exists | Pilot machine |
| TH-W11-150 | Windows 11 Pro | 150% | 0.25 | Every weeknight, first | Runtime 2 | Mon May 4 | Never tested in the pilot. Needed for check 2 |
| TH-W11-100 | Windows 11 Pro | 100% | 0.19 | Mon, Wed, Fri, second | Runtime 1 | Fri May 22 |   |
| TH-W10-100 (today's VM-A) | Windows 10 Pro | 100% | 0.13 | Mon, Wed, Fri, second | Runtime 2 | Exists | Pilot machine |
| TH-W10-125 | Windows 10 Pro | 125% | 0.09 | Tue, Thu, second | Runtime 1 | Fri May 22 |   |
| TH-S22-100 | Server 2022 (remote desktop) | 100% | 0.07 | Tue, Thu, second | Runtime 2 | Mon May 4 | Sites use this over remote desktop; the nightly run uses the console. Needed for check 3 |
| All six |   |   | 1 |   |   |   | Six images on disk, two switched on at a time |
| WEB-1 (exists) | Portal |   |   | Every weeknight, 10:30 pm | None | Exists | All portal tests in WebKit (the Safari engine), Chrome and Edge. No license. Phone width included |
| Seconds per test, from the pilot (passing Corbel and Playwright runs, database restore included) |   |   |   |   |   |   |   |
| Ordinary form | 154.561 |   |   |   |   |   |   |
| Settlement grid | 244.504 |   |   |   |   |   |   |
| Portal, one browser | 22.0646 |   |   |   |   |   |   |
| Test sets at the freeze |   |   |   |   |   |   |   |
| Set | Ordinary form | Settlement grid | Tests | Minutes | Run on |   |   |
| Full set | 48 | 14 | 62 | 184.316 | First run |   |   |
| Short set: priority 1 and the settlement tests | 31 | 14 | 45 | 139.532 | Second run |   |   |
| Portal set |   |   | 54 | 69.0244 | WEB-1, three browsers |   |   |
| Does it fit? One Runtime, one night |   |   |   |   |   |   |   |
|   | Minutes | Clock time |   |   |   |   |   |
| Time available | 390 | 10:30 pm to 6:00 am less backup |   |   |   |   |   |
| First run ends | 187.316 | 1900-01-01 01:37 |   |   |   |   |   |
| Second run ends | 329.848 | 1900-01-01 04:59 |   |   |   |   |   |
| Left over | 60.1517 | Covers a retry by hand, slow nights, and the few minutes lost stopping for the backup |   |   |   |   |   |
| If the second run were the full set | 15.3679 | Too tight, so the 17 priority 2 tests run only on the two largest setups |   |   |   |   |   |
| The week |   |   |   |   |   |   |   |
| Start | Monday | Tuesday | Wednesday | Thursday | Friday | Test set | Notes |
| 10:30 pm, Runtime 1 | W11 125% | W11 125% | W11 125% | W11 125% | W11 125% | Full set | Order: priority 1, settlement tests, priority 2 |
| 10:30 pm, Runtime 2 | W11 150% | W11 150% | W11 150% | W11 150% | W11 150% | Full set | Same order |
| About 1:40 am, Runtime 1 | W11 100% | W10 125% | W11 100% | W10 125% | W11 100% | Short set | Starts when the first run ends, stops for the backup, goes on at 3:00 |
| About 1:40 am, Runtime 2 | W10 100% | Server 2022 | W10 100% | Server 2022 | W10 100% | Short set | Same |
| 10:30 pm, WEB-1 | Portal | Portal | Portal | Portal | Portal | Portal set | WebKit, then Chrome, then Edge. Done before midnight |
| Rules for the boxes |   |   |   |   |   |   |   |
| 1. Nobody remotes into a test VM between 10:30 pm and 6:00 am. Use the host's console. Copy results and logs to the share so there's no reason to log in. |   |   |   |   |   |   |   |
| 2. Start each VM fresh before its run, logged in at the console, with the screen lock and sleep switched off. |   |   |   |   |   |   |   |
| 3. Before the first test, and again at 3:00 am, check that the desktop is unlocked and that TESTSQL answers. If either fails, stop and send one alert instead of a night of reds. |   |   |   |   |   |   |   |
| 4. Start no test after 1:50 am or 5:50 am (the longest takes about six minutes). Start again at 3:00 am where it stopped. |   |   |   |   |   |   |   |
| 5. No automatic retries. A test that goes red and then green still gets looked at: BG-08 was only ever red now and then. |   |   |   |   |   |   |   |
| 6. Runtimes are floating, so either one can run on any VM. Each drives one VM at a time. |   |   |   |   |   |   |   |
| 7. Corbel and Playwright results both go out as JUnit XML, so one morning report can read both. Scripts live in Git under /pilot today. |   |   |   |   |   |   |   |

**Sheet: Sites and browsers**

| What customers run |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the April 2026 site list: 132 live sites. Share is by tickets, September to November 2025. |   |   |   |   |   |   |
| Setup | Sites | Share of sites | Tickets | Share of tickets | In the pilot? | In the plan |
| Windows 11 Pro 125% | 37 | 0.2803 | 112860 | 0.27 | Yes (VM-B) | Every weeknight |
| Windows 11 Pro 150% | 17 | 0.1288 | 104500 | 0.25 | No | Every weeknight |
| Windows 11 Pro 100% | 34 | 0.2576 | 79420 | 0.19 | No | Monday, Wednesday, Friday |
| Windows 10 Pro 100% | 24 | 0.1818 | 54340 | 0.13 | Yes (VM-A) | Monday, Wednesday, Friday |
| Windows 10 Pro 125% | 12 | 0.0909 | 37620 | 0.09 | No | Tuesday, Thursday |
| Server 2022 (remote desktop) 100% | 8 | 0.0606 | 29260 | 0.07 | No | Tuesday, Thursday |
| All | 132 | 1 | 418000 | 1 |   |   |
| The two pilot setups together |   |   |   | 0.4 |   |   |
| The two that run every night |   |   |   | 0.52 |   |   |
| Portal visits, January to March 2026 |   |   |   |   |   |   |
| Browser and device | Visits | Share |   |   | Tested in | Note |
| Safari, iPhone / iPad | 41870 | 0.4578 |   |   | WebKit | WebKit is the Safari engine, not a real iPhone. It caught all three Safari-only bugs |
| Chrome, Windows | 16410 | 0.1794 |   |   | Chrome |   |
| Chrome, Android | 15530 | 0.1698 |   |   | Chrome | Same engine as Windows Chrome, run at phone width as well |
| Edge, Windows | 11920 | 0.1303 |   |   | Edge |   |
| Safari, Mac | 3290 | 0.036 |   |   | WebKit |   |
| Firefox, Windows | 1460 | 0.016 |   |   | Not nightly |   |
| Samsung Internet, Android | 980 | 0.0107 |   |   | Not tested |   |
| All | 91460 | 1 |   |   |   |   |
| Safari, all devices | 45160 | 0.4938 |   |   |   |   |

**Sheet: Run data**

| Run log, one row per result |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From pilot\_run\_log.csv. Retries folded into one row. The Cause column is worked out by comparing the failed step and message with the bug register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run ID | Night of | Build | Tool | Machine | Setup | Test | Area | Tries | Seconds | Any red try | Cause, first try | Cause, reported result | Failed step | Message |
| 260001 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-01 | Ordinary form | 1 | 83.3 | 0 | Pass | Pass |   |   |
| 260002 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-02 | Ordinary form | 1 | 118.6 | 0 | Pass | Pass |   |   |
| 260003 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-03 | Ordinary form | 1 | 114 | 0 | Pass | Pass |   |   |
| 260004 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-04 | Ordinary form | 1 | 89.3 | 0 | Pass | Pass |   |   |
| 260005 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-05 | Ordinary form | 1 | 110.8 | 0 | Pass | Pass |   |   |
| 260006 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-06 | Ordinary form | 1 | 82.2 | 0 | Pass | Pass |   |   |
| 260007 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-07 | Ordinary form | 1 | 134.8 | 0 | Pass | Pass |   |   |
| 260008 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-08 | Ordinary form | 1 | 78.9 | 0 | Pass | Pass |   |   |
| 260009 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-09 | Ordinary form | 1 | 125.4 | 0 | Pass | Pass |   |   |
| 260010 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-10 | Ordinary form | 1 | 103 | 0 | Pass | Pass |   |   |
| 260011 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-11 | Ordinary form | 1 | 77.6 | 0 | Pass | Pass |   |   |
| 260012 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-12 | Ordinary form | 1 | 126.1 | 0 | Pass | Pass |   |   |
| 260013 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-13 | Ordinary form | 1 | 86.4 | 0 | Pass | Pass |   |   |
| 260014 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-14 | Ordinary form | 1 | 101.4 | 0 | Pass | Pass |   |   |
| 260015 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-15 | Ordinary form | 1 | 95.8 | 0 | Pass | Pass |   |   |
| 260016 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-16 | Ordinary form | 1 | 103.4 | 0 | Pass | Pass |   |   |
| 260017 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-17 | Ordinary form | 1 | 143.4 | 0 | Pass | Pass |   |   |
| 260018 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-18 | Ordinary form | 1 | 89.5 | 0 | Pass | Pass |   |   |
| 260019 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-19 | Ordinary form | 1 | 79 | 0 | Pass | Pass |   |   |
| 260020 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-20 | Ordinary form | 1 | 83 | 0 | Pass | Pass |   |   |
| 260021 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-21 | Ordinary form | 1 | 94.4 | 0 | Pass | Pass |   |   |
| 260022 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-22 | Ordinary form | 1 | 127.4 | 0 | Pass | Pass |   |   |
| 260023 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-23 | Ordinary form | 1 | 131.2 | 0 | Pass | Pass |   |   |
| 260024 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-24 | Ordinary form | 1 | 140 | 0 | Pass | Pass |   |   |
| 260025 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-25 | Ordinary form | 1 | 116.4 | 0 | Pass | Pass |   |   |
| 260026 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-26 | Ordinary form | 1 | 95.1 | 0 | Pass | Pass |   |   |
| 260027 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-27 | Settlement grid | 1 | 154.8 | 0 | Pass | Pass |   | visual check 0.98 (min 0.80) |
| 260028 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-28 | Settlement grid | 1 | 129 | 0 | Pass | Pass |   | visual check 0.96 (min 0.80) |
| 260029 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-29 | Settlement grid | 1 | 104.8 | 0 | Pass | Pass |   | visual check 0.98 (min 0.80) |
| 260030 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-30 | Settlement grid | 1 | 121.1 | 0 | Pass | Pass |   | visual check 0.95 (min 0.80) |
| 260031 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-31 | Settlement grid | 1 | 175.9 | 0 | Pass | Pass |   | visual check 0.94 (min 0.80) |
| 260032 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-32 | Settlement grid | 1 | 125.2 | 0 | Pass | Pass |   | visual check 0.97 (min 0.80) |
| 260033 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-33 | Settlement grid | 1 | 121.3 | 0 | Pass | Pass |   | visual check 0.99 (min 0.80) |
| 260034 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-34 | Settlement grid | 1 | 154.1 | 0 | Pass | Pass |   | visual check 0.95 (min 0.80) |
| 260035 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-35 | Settlement grid | 1 | 108.2 | 0 | Pass | Pass |   | visual check 0.96 (min 0.80) |
| 260036 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-36 | Settlement grid | 1 | 166.2 | 0 | Pass | Pass |   | visual check 0.95 (min 0.80) |
| 260037 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-37 | Settlement grid | 1 | 163.7 | 0 | Pass | Pass |   | visual check 0.95 (min 0.80) |
| 260038 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-38 | Settlement grid | 1 | 188 | 0 | Pass | Pass |   | visual check 0.94 (min 0.80) |
| 260039 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-39 | Settlement grid | 1 | 171.1 | 0 | Pass | Pass |   | visual check 0.94 (min 0.80) |
| 260040 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-40 | Settlement grid | 1 | 170.8 | 0 | Pass | Pass |   | visual check 0.97 (min 0.80) |
| 260041 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-01 | Ordinary form | 1 | 88.6 | 0 | Pass | Pass |   |   |
| 260042 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-02 | Ordinary form | 1 | 124.8 | 0 | Pass | Pass |   |   |
| 260043 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-03 | Ordinary form | 1 | 105.2 | 0 | Pass | Pass |   |   |
| 260044 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-04 | Ordinary form | 1 | 97.5 | 0 | Pass | Pass |   |   |
| 260045 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-05 | Ordinary form | 1 | 140 | 0 | Pass | Pass |   |   |
| 260046 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-06 | Ordinary form | 1 | 96.2 | 0 | Pass | Pass |   |   |
| 260047 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-07 | Ordinary form | 1 | 140.6 | 0 | Pass | Pass |   |   |
| 260048 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-08 | Ordinary form | 1 | 78.7 | 0 | Pass | Pass |   |   |
| 260049 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-09 | Ordinary form | 1 | 124 | 0 | Pass | Pass |   |   |
| 260050 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-10 | Ordinary form | 1 | 107.8 | 0 | Pass | Pass |   |   |
| 260051 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-11 | Ordinary form | 1 | 84 | 0 | Pass | Pass |   |   |
| 260052 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-12 | Ordinary form | 1 | 139.6 | 0 | Pass | Pass |   |   |
| 260053 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-13 | Ordinary form | 1 | 95.7 | 0 | Pass | Pass |   |   |
| 260054 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-14 | Ordinary form | 1 | 121.4 | 0 | Pass | Pass |   |   |
| 260055 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-15 | Ordinary form | 1 | 94.5 | 0 | Pass | Pass |   |   |
| 260056 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-16 | Ordinary form | 1 | 118.1 | 0 | Pass | Pass |   |   |
| 260057 | 2026-02-23 | 4411 | FlaUI | VM-A | Win10 100% | TH-17 | Ordinary form | 1 | 147.5 | 0 | Pass | Pass |   |   |

… (9,803 more rows in the original file)

**Sheet: Hours data**

| Pilot hours log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From pilot\_hours.xlsx. The last column marks the hours spent on the locked-screen mornings. |   |   |   |   |   |   |   |   |
| Date | Who | Tool | Activity | Area | Tests finished | Hours | Note | Locked screen |
| 2026-01-12 | Josiah | General | Setup | All |   | 7 | VM-A, VM-B, WEB-1, auto log-on, baseline DB |   |
| 2026-01-13 | Josiah | General | Setup | All |   | 3 | VM-A, VM-B, WEB-1, auto log-on, baseline DB |   |
| 2026-01-13 | Josiah | Larkwell | Learning | All |   | 4 | Bobby's walk-through, sample project |   |
| 2026-01-14 | Josiah | Larkwell | Learning | All |   | 2 | Bobby's walk-through, sample project |   |
| 2026-01-14 | Josiah | Larkwell | Authoring | Desktop-standard | 4 | 5 |   |   |
| 2026-01-15 | Josiah | Larkwell | Authoring | Desktop-standard | 6 | 7 |   |   |
| 2026-01-16 | Josiah | Larkwell | Authoring | Desktop-standard | 0 | 0.5 | Working out test data and expected values as I go |   |
| 2026-01-16 | Josiah | Larkwell | Authoring | Desktop-standard | 11 | 6.5 |   |   |
| 2026-01-20 | Josiah | Larkwell | Authoring | Desktop-standard | 5 | 3 |   |   |
| 2026-01-20 | Josiah | Larkwell | Authoring | Desktop-grid | 4 | 4 |   |   |
| 2026-01-21 | Josiah | Larkwell | Authoring | Desktop-grid | 7 | 7 |   |   |
| 2026-01-22 | Josiah | Larkwell | Authoring | Desktop-grid | 3 | 3 | Expected values sheet done, reused for the other tools |   |
| 2026-01-22 | Josiah | Larkwell | Authoring | Web | 9 | 4 |   |   |
| 2026-01-23 | Josiah | General | Setup | All |   | 2 | With Tariq, picked the bugs to plant |   |
| 2026-01-23 | Josiah | Larkwell | Authoring | Web | 11 | 5 |   |   |
| 2026-01-26 | Josiah | Corbel | Learning | All |   | 3 | Albert's two sessions |   |
| 2026-01-26 | Josiah | General | Setup | All |   | 4 | With Tariq, picked the bugs to plant |   |
| 2026-01-26 | Logan | FlaUI + Playwright | Setup | Desktop |   | 5 | FlaUI project, page objects, DB restore step |   |
| 2026-01-27 | Josiah | Corbel | Learning | All |   | 7 | Albert's two sessions |   |
| 2026-01-27 | Logan | FlaUI + Playwright | Setup | Desktop |   | 5 | FlaUI project, page objects, DB restore step |   |
| 2026-01-28 | Josiah | Corbel | Authoring | Desktop-standard | 4 | 7 |   |   |
| 2026-01-28 | Logan | FlaUI + Playwright | Setup | Desktop |   | 4 | FlaUI project, page objects, DB restore step |   |
| 2026-01-28 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 1 | 1 |   |   |
| 2026-01-29 | Josiah | Corbel | Authoring | Desktop-standard | 4 | 7 | Slow start, object names |   |
| 2026-01-29 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |   |
| 2026-01-30 | Josiah | Corbel | Authoring | Desktop-standard | 8 | 7 |   |   |
| 2026-01-30 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |   |
| 2026-02-02 | Josiah | Corbel | Authoring | Desktop-standard | 8 | 7 |   |   |
| 2026-02-02 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |   |
| 2026-02-03 | Josiah | Corbel | Authoring | Desktop-standard | 2 | 2.25 |   |   |
| 2026-02-03 | Josiah | Corbel | Authoring | Desktop-grid | 2 | 4.75 |   |   |
| 2026-02-03 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |   |
| 2026-02-04 | Josiah | Corbel | Authoring | Desktop-grid | 2 | 5.25 | First grids, learning the controls pack |   |
| 2026-02-04 | Josiah | Corbel | Authoring | Desktop-grid | 1 | 1.75 |   |   |
| 2026-02-04 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |   |
| 2026-02-05 | Josiah | Corbel | Authoring | Desktop-grid | 5 | 7 |   |   |
| 2026-02-05 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 3 | 5 |   |   |
| 2026-02-06 | Josiah | Corbel | Authoring | Desktop-grid | 4 | 6.25 |   |   |
| 2026-02-06 | Josiah | Corbel | Authoring | Web | 1 | 0.75 |   |   |
| 2026-02-06 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 0 | 2.5 |   |   |
| 2026-02-06 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 1 | 2.5 |   |   |
| 2026-02-09 | Josiah | Corbel | Authoring | Web | 4 | 4.75 |   |   |
| 2026-02-09 | Josiah | Corbel | Authoring | Web | 3 | 2.25 |   |   |
| 2026-02-09 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |   |
| 2026-02-10 | Josiah | Corbel | Authoring | Web | 10 | 7 |   |   |
| 2026-02-10 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |   |
| 2026-02-11 | Josiah | Corbel | Authoring | Web | 2 | 1.25 |   |   |
| 2026-02-11 | Josiah | FlaUI + Playwright | Learning | Web |   | 5 | Playwright, codegen, Logan showed me fixtures |   |
| 2026-02-11 | Josiah | FlaUI + Playwright | Authoring | Web | 1 | 0.75 |   |   |
| 2026-02-11 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |   |
| 2026-02-12 | Josiah | FlaUI + Playwright | Authoring | Web | 4 | 4.25 |   |   |
| 2026-02-12 | Josiah | FlaUI + Playwright | Authoring | Web | 5 | 2.75 |   |   |
| 2026-02-12 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |   |
| 2026-02-13 | Josiah | FlaUI + Playwright | Authoring | Web | 10 | 6.25 | Logan reviewed, few changes |   |
| 2026-02-13 | Josiah | FlaUI + Playwright | Authoring | Desktop-standard | 0 | 0.75 |   |   |
| 2026-02-13 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |   |
| 2026-02-16 | Josiah | FlaUI + Playwright | Authoring | Desktop-standard | 2 | 7 |   |   |

… (95 more rows in the original file)

… (1 more sheets in the original file: Sites data)
