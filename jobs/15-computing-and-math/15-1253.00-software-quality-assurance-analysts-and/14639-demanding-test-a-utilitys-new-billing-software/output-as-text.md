# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBS\_26.2\_change\_board\_memo.docx

[Open the file](output/CBS_26.2_change_board_memo.docx) · Word document, 39 KB

**To:** Change board (Tyrone Papadakis, chair)  
**From:** Andre Castro, QA, Customer Systems  
**Cc:** Pamela Long  
**Date:** May 20, 2026, for the board on May 21  
**Subject:** CBS 26.2, the July 1 rates release

#### Recommendation: no-go as it stands

**Do not put CBS 26.2 in as it is.** Two faults would hurt customers and have to be fixed first. If the work starts this Friday, May 22, the fixed release can go in on June 20-21 and **we still make July 1**. The new time-of-use rate should stay switched off on that date and follow in July.

We checked 498 test bills, to the cent, against the prices filed with the Commission on May 1. 174 were right and 324 were wrong. Four faults explain every one of the 324. You may have seen an automated report showing only 43 failures. It used out-of-date prices and let small errors through, so please set it aside.

#### The two faults that must be fixed first

**The new prices start a day early.** June 30 is billed at the July prices. Every home and business on the three main rates has one bill that covers both days, so all 681,540 would be overcharged once, about \$280,000 in total. That is about 30 cents for a home, 50 cents for a small business and \$7 for a medium business. The Commission ordered the new prices for July 1, not before.

**Net energy credits are used in the wrong order.** Customers who send power to the grid earn credits that expire after 12 months. The oldest should be used first. 26.2 uses the newest first, so older credits expire unused. This could touch up to 14,860 customers and cost them about \$11 each at every summer month-end, or about \$160,000 a month. Expired credits cannot be put back. This was not part of the change request. It came in with a change made to speed up the nightly run.

We cannot catch these by hand: about 34,000 bills go out each day and the billing desk can correct 900.

#### Where the four parts of the change request sit

| **Part**                                               | **Status**                 | **What we found**                                                                                                                                                                                                  | **Customers and money**                                                                                     |
|--------------------------------------------------------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **1. New prices**                                      | Fix first                  | The prices are right and bills wholly after July 1 are right. The start date is a day early.                                                                                                                       | 681,540 customers, about \$280,000 overcharged, once                                                        |
| **2. Time-of-use rate**                                | Leave off for July 1       | Friday, July 3 is wrongly treated as a holiday. In November the clock does not go back, so peak hours are charged from 3 to 8 p.m. instead of 4 to 9 p.m.                                                          | 3,412 enrolled customers, undercharged about \$1 each in July (\$3,300) and \$2 each in November (\$6,900)  |
| **3. Minimum demand charge (Rate M, medium business)** | Not proven                 | Customers are to pay for at least 60% of their highest demand in the past 11 months. The 60% is loaded correctly, but no test account had dropped that low, so the rule never came into play. It needs more tests. | 874 customers in a typical July, 2,310 in a January. Very roughly \$170,000 to \$530,000 of billing a month |
| **4. Assistance credit**                               | Ready once part 1 is fixed | All 18 bills wholly after July 1 are right. The 22 that cover both June 30 and July 1 are off only because of the early start.                                                                                     | 41,700 customers, already counted in part 1                                                                 |

#### What has to happen, and by when

| **When**          | **What**                                                                                                   | **Who**                                          |
|-------------------|------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| May 22 to May 26  | Extra tests of the minimum demand charge, and of enrolled customers with the time-of-use rate switched off | QA                                               |
| By June 2         | Both faults fixed (7 working days) and the holiday list corrected                                          | Igor Garrett, Caleb Ivanova; Rates configuration |
| June 3 to June 12 | Full test of the fixed release                                                                             | QA                                               |
| **By June 17**    | Sign-offs in from Rates, Billing Operations and QA                                                         | Soo-ah Robinson, Judy Marshall, Pamela Long      |
| **June 20-21**    | Fixed release goes in, time-of-use rate off                                                                | Customer Systems                                 |
| June 3 to June 25 | Time-of-use clock fixed (by June 10), then its own full test (June 15 to 25)                               | Caleb Ivanova; QA                                |
| July 18-19        | Second release goes in, time-of-use rate on, with customers starting August 1                              | Customer Systems                                 |

#### Do we still make July 1?

Yes, but there is only one chance. June 20-21 is the last opening before the quarter-end freeze, which runs from June 24 to July 10. The plan has three working days to spare. If the extra tests find a fault in the minimum demand charge, fixing it uses all three. If the full test in June finds something new, there is no time for a second round.

If we miss it, the next opening is July 18-19. About \$1.6 million of new charges would go unbilled by then, and the Commission has said we cannot collect it later.

#### Why the time-of-use rate should wait

Fixing its clock as well would push the full test to June 23, past the June 17 sign-off date. We could switch the rate on for July 1 with only the holiday fixed, because the clock fault does not show until November. I advise against it. We would be going live with a known fault, and we have not tested the move from the old rate or the 286 enrolled customers who are on assistance.

The Commission allows until October 1, and September 12-13 is a fallback. The cost of waiting falls on the customers, who would each save about \$18 in July, judging by our test accounts. Our letters to them said "starting as early as July 1", so they need to be told.

#### What we need from the board on Thursday

1.  Turn down 26.2 as it stands, and approve the two fixes to start on Friday, May 22.

2.  Agree that the time-of-use rate stays off on July 1 and aims for August 1.

3.  Name someone to write to the 3,412 enrolled customers before July 1.

*Dollar figures are estimates from average use and our test accounts. One point for Rates to confirm: I have taken July 3 as an ordinary weekday, because the industry holiday list named in the tariff does not move a Saturday July 4 to the Friday. The bill-by-bill results are in CBS_26.2_test_results.xlsx.*

## CBS\_26.2\_test\_results.xlsx

[Open the file](output/CBS_26.2_test_results.xlsx) · Excel workbook, 626 KB

**Sheet: Summary**

| CBS 26.2 (build 26.2.0.118), July 1 rates: test results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run R0515C in QA3, May 15-16, 2026. 498 test bills checked against the May 1, 2026 tariff filing, to the cent. |   |   |   |   |   |   |   |
| NO-GO as it stands. Two faults must be fixed first. July 1 can still be met through the June 20-21 window, with Rate RTU switched off. |   |   |   |   |   |   |   |
| Results by rate and scenario |   |   |   |   |   |   |   |
| Scenario | Rate | Bills | Pass | Fail | Pass % | Net difference \$ | What it shows |
| PRICE-SPAN | A | 112 | 0 | 112 | 0 | 31.26 | June 30 billed at the new price (F1) |
| ASSIST-SPAN | A | 22 | 0 | 22 | 0 | 4.29 | Same date fault (F1). The credit itself is right. |
| NEB-SPAN | A | 16 | 0 | 16 | 0 | 1.49 | Date fault on all 16; credits also used in the wrong order on 13 (F1, F2) |
| PRICE-FULL | A | 42 | 42 | 0 | 1 | 0 | Right |
| ASSIST-FULL | A | 18 | 18 | 0 | 1 | 0 | Right |
| NEB-FULL | A | 16 | 2 | 14 | 0.125 | 0 | Amounts right. Credit balances wrong on 14 of 16 (F2) |
| LONG-SHORT | A | 4 | 4 | 0 | 1 | 0 | Right |
| PRICE-SPAN | S | 40 | 0 | 40 | 0 | 18.3 | Date fault (F1) |
| PRICE-FULL | S | 28 | 28 | 0 | 1 | 0 | Right |
| LONG-SHORT | S | 2 | 2 | 0 | 1 | 0 | Right |
| PRICE-SPAN | M | 21 | 0 | 21 | 0 | 167.27 | Date fault (F1) |
| RATCHET | M | 6 | 3 | 3 | 0.5 | 23.57 | Date fault on the 3 that span July 1. Floor never came into play. |
| PRICE-FULL | M | 17 | 17 | 0 | 1 | 0 | Right, but the floor never came into play |
| CONTROL | L | 10 | 10 | 0 | 1 | 0 | Right, no change |
| RTU-JUL | RTU | 48 | 0 | 48 | 0 | -46.4 | July 3 loaded as a holiday (F3) |
| RTU-NOV | RTU | 48 | 0 | 48 | 0 | -97.04 | Clock not set back on Nov 1 (F4) |
| RTU-JAN | RTU | 48 | 48 | 0 | 1 | 0 | Right |
| All |   | 498 | 174 | 324 | 0.3494 | 102.74 |   |
| Failures by cause |   |   |   |   |   |   |   |
| Cause | Test bills | Customers | Rough money \$ | What happens |   |   |   |
| F1  June 30 at new prices | 214 | 681540 | 280000 | Overcharged, once, on the July bill |   |   |   |
| F2  Newest credits used first | 27 | 14860 | 160000 | Credits lost to customers, at each summer month-end |   |   |   |
| F3  July 3 as a holiday | 48 | 3412 | 3300 | Undercharged, July 2026 |   |   |   |
| F4  Clock not set back | 48 | 3412 | 6900 | Undercharged, November 2026 |   |   |   |
| 13 bills have both F1 and F2, so the causes add to 337 against 324 failed bills. |   |   |   |   |   |   |   |
| The four parts of the change request |   |   |   |   |   |   |   |
| Part | Status |   | Where it sits |   |   |   |   |
| 1. Prices | Not ready |   | Prices loaded are right. Bills wholly after July 1 are right: 96 of 96 on Rates A, S and M, leaving aside assistance and credit accounts. Bills that span July 1 all get one day too many at the new prices. |   |   |   |   |
| 2. Time-of-use (Rate RTU) | Not ready |   | Two faults. Leave switched off on July 1. Must be open by October 1. |   |   |   |   |
| 3. Rate M billing demand | Not proven |   | Set to the right 60%, but no test account was low enough to trigger it. Extra cases needed. |   |   |   |   |
| 4. Assistance credit | Ready once part 1 is fixed |   | Right on all 18 bills wholly after July 1. The 22 that span July 1 are off only because of the date fault. Not tested with Rate RTU. |   |   |   |   |
| Outside the request: net energy billing | Not ready |   | 26.2 was meant to leave it alone. A speed change altered the order credits are used in. |   |   |   |   |
| Where to find things |   |   |   |   |   |   |   |
| Test bills | One line per test bill: expected, billed, pass or fail, reason |   |   |   |   |   |   |
| Look up a bill | Type a Test ID and see every charge worked out |   |   |   |   |   |   |
| Workings A S M L, Workings RTU, RTU daily | The calculations behind the expected amounts, with live formulas |   |   |   |   |   |   |
| RTU clock example | Fault F4 shown hour by hour |   |   |   |   |   |   |
| Credit bank | Net energy credits by month: what should be left, what 26.2 left |   |   |   |   |   |   |
| Prices | Tariff prices and rules, and a check of what was loaded in QA3 |   |   |   |   |   |   |
| Faults | Each fault with cause, fix, owner and effort |   |   |   |   |   |   |
| Customers and money | How the customer and dollar figures were reached |   |   |   |   |   |   |
| Auto-compare | Why its 43 failures are not our 324 |   |   |   |   |   |   |
| Gaps and assumptions | What was not tested, and what I had to assume |   |   |   |   |   |   |
| Dates | The route to July 1, day by day |   |   |   |   |   |   |

**Sheet: Test bills**

| Every test bill: what it should have come to, what 26.2 billed, and why it failed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter on Result or Cause. To see how one number was reached, type its Test ID on the "Look up a bill" tab. A bill fails if the amount is off by a cent or more, or if the customer's credit balance is wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Account | Rate | Scenario | Bill from | Bill to | Days | Should have come to \$ | 26.2 billed \$ | Difference \$ | Amount right? | Credit balance right? | Result | Cause | Reason | Auto-compare said |
| T0001 | 3015630490 | A | PRICE-SPAN | 2026-06-02 | 2026-07-01 | 30 | 88.54 | 88.82 | 0.28 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 2 days at the new prices, should be 1. Overcharged \$0.28. | PASS |
| T0002 | 3091045961 | A | PRICE-SPAN | 2026-06-03 | 2026-07-02 | 30 | 112.12 | 112.47 | 0.35 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 3 days at the new prices, should be 2. Overcharged \$0.35. | PASS |
| T0003 | 3020058254 | A | PRICE-SPAN | 2026-06-04 | 2026-07-06 | 33 | 77.88 | 78.1 | 0.22 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 7 days at the new prices, should be 6. Overcharged \$0.22. | PASS |
| T0004 | 3011254018 | A | PRICE-SPAN | 2026-06-05 | 2026-07-07 | 33 | 106.23 | 106.53 | 0.3 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 8 days at the new prices, should be 7. Overcharged \$0.30. | PASS |
| T0005 | 3061212550 | A | PRICE-SPAN | 2026-06-06 | 2026-07-08 | 33 | 60.81 | 60.98 | 0.17 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 9 days at the new prices, should be 8. Overcharged \$0.17. | PASS |
| T0006 | 3059179855 | A | PRICE-SPAN | 2026-06-09 | 2026-07-09 | 31 | 97.37 | 97.67 | 0.3 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 10 days at the new prices, should be 9. Overcharged \$0.30. | PASS |
| T0007 | 3057477920 | A | PRICE-SPAN | 2026-06-10 | 2026-07-10 | 31 | 54.17 | 54.33 | 0.16 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 11 days at the new prices, should be 10. Overcharged \$0.16. | PASS |
| T0008 | 3063988679 | A | PRICE-SPAN | 2026-06-11 | 2026-07-13 | 33 | 105.07 | 105.36 | 0.29 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 14 days at the new prices, should be 13. Overcharged \$0.29. | PASS |
| T0009 | 3027316143 | A | PRICE-SPAN | 2026-06-12 | 2026-07-14 | 33 | 87.19 | 87.42 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 15 days at the new prices, should be 14. Overcharged \$0.23. | PASS |
| T0010 | 3058893521 | A | PRICE-SPAN | 2026-06-13 | 2026-07-15 | 33 | 84.86 | 85.09 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 16 days at the new prices, should be 15. Overcharged \$0.23. | PASS |
| T0011 | 3027436561 | A | PRICE-SPAN | 2026-06-16 | 2026-07-16 | 31 | 69.46 | 69.66 | 0.2 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 17 days at the new prices, should be 16. Overcharged \$0.20. | PASS |
| T0012 | 3099158171 | A | PRICE-SPAN | 2026-06-17 | 2026-07-17 | 31 | 113.13 | 113.46 | 0.33 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 18 days at the new prices, should be 17. Overcharged \$0.33. | PASS |
| T0013 | 3048592545 | A | PRICE-SPAN | 2026-06-18 | 2026-07-20 | 33 | 59.87 | 60.05 | 0.18 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 21 days at the new prices, should be 20. Overcharged \$0.18. | PASS |
| T0014 | 3011074920 | A | PRICE-SPAN | 2026-06-19 | 2026-07-21 | 33 | 73.35 | 73.55 | 0.2 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 22 days at the new prices, should be 21. Overcharged \$0.20. | PASS |
| T0015 | 3048178438 | A | PRICE-SPAN | 2026-06-23 | 2026-07-22 | 30 | 150.23 | 150.67 | 0.44 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 23 days at the new prices, should be 22. Overcharged \$0.44. | PASS |
| T0016 | 3027509331 | A | PRICE-SPAN | 2026-06-24 | 2026-07-23 | 30 | 87.77 | 88.03 | 0.26 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 24 days at the new prices, should be 23. Overcharged \$0.26. | PASS |
| T0017 | 3022640471 | A | PRICE-SPAN | 2026-06-25 | 2026-07-24 | 30 | 174.37 | 174.88 | 0.51 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 25 days at the new prices, should be 24. Overcharged \$0.51. | PASS |
| T0018 | 3076093775 | A | PRICE-SPAN | 2026-06-26 | 2026-07-27 | 32 | 132.42 | 132.79 | 0.37 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 28 days at the new prices, should be 27. Overcharged \$0.37. | PASS |
| T0019 | 3048146814 | A | PRICE-SPAN | 2026-06-27 | 2026-07-28 | 32 | 113.77 | 114.07 | 0.3 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 29 days at the new prices, should be 28. Overcharged \$0.30. | PASS |
| T0020 | 3094603663 | A | PRICE-SPAN | 2026-06-30 | 2026-07-29 | 30 | 135.72 | 136.1 | 0.38 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 30 days at the new prices, should be 29. Overcharged \$0.38. | PASS |
| T0021 | 3095185562 | A | PRICE-SPAN | 2026-06-02 | 2026-07-01 | 30 | 65.67 | 65.88 | 0.21 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 2 days at the new prices, should be 1. Overcharged \$0.21. | PASS |
| T0022 | 3051134967 | A | PRICE-SPAN | 2026-06-03 | 2026-07-02 | 30 | 93.78 | 94.07 | 0.29 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 3 days at the new prices, should be 2. Overcharged \$0.29. | PASS |
| T0023 | 3064981803 | A | PRICE-SPAN | 2026-06-04 | 2026-07-06 | 33 | 76.5 | 76.71 | 0.21 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 7 days at the new prices, should be 6. Overcharged \$0.21. | PASS |
| T0024 | 3039296141 | A | PRICE-SPAN | 2026-06-05 | 2026-07-07 | 33 | 107.74 | 108.04 | 0.3 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 8 days at the new prices, should be 7. Overcharged \$0.30. | PASS |
| T0025 | 3020146506 | A | PRICE-SPAN | 2026-06-06 | 2026-07-08 | 33 | 67.36 | 67.55 | 0.19 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 9 days at the new prices, should be 8. Overcharged \$0.19. | PASS |
| T0026 | 3010450618 | A | PRICE-SPAN | 2026-06-09 | 2026-07-09 | 31 | 55 | 55.17 | 0.17 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 10 days at the new prices, should be 9. Overcharged \$0.17. | PASS |
| T0027 | 3096464847 | A | PRICE-SPAN | 2026-06-10 | 2026-07-10 | 31 | 106.04 | 106.36 | 0.32 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 11 days at the new prices, should be 10. Overcharged \$0.32. | PASS |
| T0028 | 3056960856 | A | PRICE-SPAN | 2026-06-11 | 2026-07-13 | 33 | 85.42 | 85.65 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 14 days at the new prices, should be 13. Overcharged \$0.23. | PASS |
| T0029 | 3059483260 | A | PRICE-SPAN | 2026-06-12 | 2026-07-14 | 33 | 93.07 | 93.32 | 0.25 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 15 days at the new prices, should be 14. Overcharged \$0.25. | PASS |
| T0030 | 3098927802 | A | PRICE-SPAN | 2026-06-13 | 2026-07-15 | 33 | 97.82 | 98.08 | 0.26 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 16 days at the new prices, should be 15. Overcharged \$0.26. | PASS |
| T0031 | 3071966630 | A | PRICE-SPAN | 2026-06-16 | 2026-07-16 | 31 | 117.2 | 117.53 | 0.33 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 17 days at the new prices, should be 16. Overcharged \$0.33. | PASS |
| T0032 | 3033574865 | A | PRICE-SPAN | 2026-06-17 | 2026-07-17 | 31 | 156.87 | 157.32 | 0.45 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 18 days at the new prices, should be 17. Overcharged \$0.45. | PASS |
| T0033 | 3033686701 | A | PRICE-SPAN | 2026-06-18 | 2026-07-20 | 33 | 132.82 | 133.18 | 0.36 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 21 days at the new prices, should be 20. Overcharged \$0.36. | PASS |
| T0034 | 3089231006 | A | PRICE-SPAN | 2026-06-19 | 2026-07-21 | 33 | 82.21 | 82.43 | 0.22 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 22 days at the new prices, should be 21. Overcharged \$0.22. | PASS |
| T0035 | 3070117345 | A | PRICE-SPAN | 2026-06-23 | 2026-07-22 | 30 | 70.3 | 70.51 | 0.21 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 23 days at the new prices, should be 22. Overcharged \$0.21. | PASS |
| T0036 | 3079496977 | A | PRICE-SPAN | 2026-06-24 | 2026-07-23 | 30 | 82.5 | 82.74 | 0.24 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 24 days at the new prices, should be 23. Overcharged \$0.24. | PASS |
| T0037 | 3021776958 | A | PRICE-SPAN | 2026-06-25 | 2026-07-24 | 30 | 78.52 | 78.75 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 25 days at the new prices, should be 24. Overcharged \$0.23. | PASS |
| T0038 | 3058072588 | A | PRICE-SPAN | 2026-06-26 | 2026-07-27 | 32 | 94.61 | 94.88 | 0.27 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 28 days at the new prices, should be 27. Overcharged \$0.27. | PASS |
| T0039 | 3028439743 | A | PRICE-SPAN | 2026-06-27 | 2026-07-28 | 32 | 56.41 | 56.56 | 0.15 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 29 days at the new prices, should be 28. Overcharged \$0.15. | PASS |
| T0040 | 3098213005 | A | PRICE-SPAN | 2026-06-30 | 2026-07-29 | 30 | 82.22 | 82.45 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 30 days at the new prices, should be 29. Overcharged \$0.23. | PASS |
| T0041 | 3082170756 | A | PRICE-SPAN | 2026-06-02 | 2026-07-01 | 30 | 74.45 | 74.69 | 0.24 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 2 days at the new prices, should be 1. Overcharged \$0.24. | PASS |
| T0042 | 3057966874 | A | PRICE-SPAN | 2026-06-03 | 2026-07-02 | 30 | 113.11 | 113.46 | 0.35 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 3 days at the new prices, should be 2. Overcharged \$0.35. | PASS |
| T0043 | 3045447062 | A | PRICE-SPAN | 2026-06-04 | 2026-07-06 | 33 | 147.53 | 147.93 | 0.4 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 7 days at the new prices, should be 6. Overcharged \$0.40. | PASS |
| T0044 | 3040194954 | A | PRICE-SPAN | 2026-06-05 | 2026-07-07 | 33 | 95.92 | 96.2 | 0.28 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 8 days at the new prices, should be 7. Overcharged \$0.28. | PASS |
| T0045 | 3049795497 | A | PRICE-SPAN | 2026-06-06 | 2026-07-08 | 33 | 104.13 | 104.41 | 0.28 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 9 days at the new prices, should be 8. Overcharged \$0.28. | PASS |
| T0046 | 3023240192 | A | PRICE-SPAN | 2026-06-09 | 2026-07-09 | 31 | 81.56 | 81.8 | 0.24 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 10 days at the new prices, should be 9. Overcharged \$0.24. | PASS |
| T0047 | 3043984011 | A | PRICE-SPAN | 2026-06-10 | 2026-07-10 | 31 | 85.12 | 85.36 | 0.24 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 11 days at the new prices, should be 10. Overcharged \$0.24. | PASS |
| T0048 | 3088471830 | A | PRICE-SPAN | 2026-06-11 | 2026-07-13 | 33 | 191.23 | 191.75 | 0.52 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 14 days at the new prices, should be 13. Overcharged \$0.52. | PASS |
| T0049 | 3054596706 | A | PRICE-SPAN | 2026-06-12 | 2026-07-14 | 33 | 83.09 | 83.31 | 0.22 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 15 days at the new prices, should be 14. Overcharged \$0.22. | PASS |
| T0050 | 3081028538 | A | PRICE-SPAN | 2026-06-13 | 2026-07-15 | 33 | 80.24 | 80.45 | 0.21 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 16 days at the new prices, should be 15. Overcharged \$0.21. | PASS |
| T0051 | 3075926633 | A | PRICE-SPAN | 2026-06-16 | 2026-07-16 | 31 | 81.2 | 81.43 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 17 days at the new prices, should be 16. Overcharged \$0.23. | PASS |
| T0052 | 3013303954 | A | PRICE-SPAN | 2026-06-17 | 2026-07-17 | 31 | 78.72 | 78.95 | 0.23 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 18 days at the new prices, should be 17. Overcharged \$0.23. | PASS |
| T0053 | 3020300821 | A | PRICE-SPAN | 2026-06-18 | 2026-07-20 | 33 | 144.01 | 144.4 | 0.39 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 21 days at the new prices, should be 20. Overcharged \$0.39. | PASS |
| T0054 | 3057306287 | A | PRICE-SPAN | 2026-06-19 | 2026-07-21 | 33 | 59.27 | 59.43 | 0.16 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 22 days at the new prices, should be 21. Overcharged \$0.16. | PASS |
| T0055 | 3055424564 | A | PRICE-SPAN | 2026-06-23 | 2026-07-22 | 30 | 79.62 | 79.86 | 0.24 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 23 days at the new prices, should be 22. Overcharged \$0.24. | PASS |
| T0056 | 3015977729 | A | PRICE-SPAN | 2026-06-24 | 2026-07-23 | 30 | 48.35 | 48.49 | 0.14 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 24 days at the new prices, should be 23. Overcharged \$0.14. | PASS |
| T0057 | 3011641130 | A | PRICE-SPAN | 2026-06-25 | 2026-07-24 | 30 | 96.37 | 96.65 | 0.28 | No | n/a | FAIL | F1 | June 30 was billed at the new prices: 25 days at the new prices, should be 24. Overcharged \$0.28. | PASS |

… (441 more rows and more columns in the original file)

**Sheet: Look up a bill**

| Look up a bill: how the number was reached |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| T0001 to T0498. The sheet pulls the quantities, prices and days for that bill. |   |   |   |   |   |   |   |   |   |
| Type a Test ID here: | T0113 |   |   |   |   |   |   | (row, A S M L) | 113 |
|   |   |   |   |   |   |   |   | (row, RTU) | 0 |
| Rate | A |   |   |   |   |   |   |   |   |
| Scenario | ASSIST-SPAN |   |   |   |   |   |   |   |   |
| Bill from | 2026-06-18 |   |   |   |   |   |   |   |   |
| Bill to | 2026-07-20 |   |   |   |   |   |   |   |   |
| Days in bill | 33 |   |   |   |   |   |   |   |   |
| Days through June 30 | 13 |   |   |   |   |   |   |   |   |
| Days from July 1 | 20 |   |   |   |   |   |   |   |   |
| Result | FAIL |   |   |   |   |   |   |   |   |
| Reason | June 30 was billed at the new prices: 21 days at the new prices, should be 20. Overcharged \$0.21. |   |   |   |   |   |   |   |   |
| Charge | Quantity through Jun 30 | Price through Jun 30 | Days | Quantity from Jul 1 | Price from Jul 1 | Days | Should have come to \$ | 26.2 billed \$ | Difference \$ |
| Customer charge (months) | 1 | 27.15 | 13 | 1 | 29.88 | 20 | 28.8 | 28.89 | 0.09 |
| Demand (kW) | 0 | - | 13 | 0 | - | 20 | 0 | 0 | 0 |
| Distribution (kWh) | 450 | 0.0718 | 13 | 450 | 0.0793 | 20 | 34.37 | 34.47 | 0.1 |
| Transmission (kWh) | 450 | 0.0431 | 13 | 450 | 0.0469 | 20 | 20.44 | 20.49 | 0.05 |
| Public policy (kWh) | 450 | 0.0082 | 13 | 450 | 0.0082 | 20 | 3.71 | 3.71 | 0 |
| On-peak (kWh) | 0 | - | 13 | 0 | - | 20 | 0 | 0 | 0 |
| Off-peak (kWh) | 0 | - | 13 | 0 | - | 20 | 0 | 0 | 0 |
| Super off-peak (kWh) | 0 | - | 13 | 0 | - | 20 | 0 | 0 | 0 |
| Lighting (fixtures) | 0 | - | 13 | 0 | \$11.42 / \$14.87 | 20 | 0 | 0 | 0 |
| Assistance credit | Tier 2 | 26 | 13 | 54.7808 | 0.3 | 20 | -26.68 | -26.71 | -0.03 |
| Total |   |   |   |   |   |   | 60.64 | 60.85 | 0.21 |
| How each charge is worked out: (quantity x old price x days through June 30 + quantity x new price x days from July 1) / days in bill, then rounded once to the cent. |   |   |   |   |   |   |   |   |   |
| Assistance credit: monthly amount x share of days through June 30, plus the tier percentage x the charges that fall from July 1 (shown unrounded in the "Quantity from Jul 1" column), then rounded once. |   |   |   |   |   |   |   |   |   |
| Rate M demand from July 1: the larger of measured kW and 60% of the highest kW in the 11 months before. Customer charge: one month if the bill is 26 to 35 days, otherwise days / 30. |   |   |   |   |   |   |   |   |   |
| Net energy billing: kWh shown are after credits. See the Credit bank tab for which credits were used. |   |   |   |   |   |   |   |   |   |

**Sheet: Workings A S M L**

| Workings: Rates A, S, M and lighting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = test deck or CBS output. Black = formula. Prices come from the Prices tab. Change "First day at the new prices" there to June 30 and every expected total on this tab turns into what 26.2 billed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Rate | Scenario | Previous read | Current read | Days in bill | Days through Jun 30 | Days from Jul 1 | Months of customer charge | Metered kWh | Credits used, kWh | Billed kWh | Measured kW | Highest kW, prior 11 months | Billing kW from Jul 1 | Assistance tier |
| T0001 | A | PRICE-SPAN | 2026-06-01 | 2026-07-01 | 30 | 29 | 1 | 1 | 496 | 0 | 496 |   |   |   |   |
| T0002 | A | PRICE-SPAN | 2026-06-02 | 2026-07-02 | 30 | 28 | 2 | 1 | 684 | 0 | 684 |   |   |   |   |
| T0003 | A | PRICE-SPAN | 2026-06-03 | 2026-07-06 | 33 | 27 | 6 | 1 | 401 | 0 | 401 |   |   |   |   |
| T0004 | A | PRICE-SPAN | 2026-06-04 | 2026-07-07 | 33 | 26 | 7 | 1 | 625 | 0 | 625 |   |   |   |   |
| T0005 | A | PRICE-SPAN | 2026-06-05 | 2026-07-08 | 33 | 25 | 8 | 1 | 262 | 0 | 262 |   |   |   |   |
| T0006 | A | PRICE-SPAN | 2026-06-08 | 2026-07-09 | 31 | 22 | 9 | 1 | 549 | 0 | 549 |   |   |   |   |
| T0007 | A | PRICE-SPAN | 2026-06-09 | 2026-07-10 | 31 | 21 | 10 | 1 | 206 | 0 | 206 |   |   |   |   |
| T0008 | A | PRICE-SPAN | 2026-06-10 | 2026-07-13 | 33 | 20 | 13 | 1 | 602 | 0 | 602 |   |   |   |   |
| T0009 | A | PRICE-SPAN | 2026-06-11 | 2026-07-14 | 33 | 19 | 14 | 1 | 460 | 0 | 460 |   |   |   |   |
| T0010 | A | PRICE-SPAN | 2026-06-12 | 2026-07-15 | 33 | 18 | 15 | 1 | 440 | 0 | 440 |   |   |   |   |
| T0011 | A | PRICE-SPAN | 2026-06-15 | 2026-07-16 | 31 | 15 | 16 | 1 | 317 | 0 | 317 |   |   |   |   |
| T0012 | A | PRICE-SPAN | 2026-06-16 | 2026-07-17 | 31 | 14 | 17 | 1 | 653 | 0 | 653 |   |   |   |   |
| T0013 | A | PRICE-SPAN | 2026-06-17 | 2026-07-20 | 33 | 13 | 20 | 1 | 239 | 0 | 239 |   |   |   |   |
| T0014 | A | PRICE-SPAN | 2026-06-18 | 2026-07-21 | 33 | 12 | 21 | 1 | 341 | 0 | 341 |   |   |   |   |
| T0015 | A | PRICE-SPAN | 2026-06-22 | 2026-07-22 | 30 | 8 | 22 | 1 | 921 | 0 | 921 |   |   |   |   |
| T0016 | A | PRICE-SPAN | 2026-06-23 | 2026-07-23 | 30 | 7 | 23 | 1 | 444 | 0 | 444 |   |   |   |   |
| T0017 | A | PRICE-SPAN | 2026-06-24 | 2026-07-24 | 30 | 6 | 24 | 1 | 1097 | 0 | 1097 |   |   |   |   |
| T0018 | A | PRICE-SPAN | 2026-06-25 | 2026-07-27 | 32 | 5 | 27 | 1 | 776 | 0 | 776 |   |   |   |   |
| T0019 | A | PRICE-SPAN | 2026-06-26 | 2026-07-28 | 32 | 4 | 28 | 1 | 633 | 0 | 633 |   |   |   |   |
| T0020 | A | PRICE-SPAN | 2026-06-29 | 2026-07-29 | 30 | 1 | 29 | 1 | 790 | 0 | 790 |   |   |   |   |
| T0021 | A | PRICE-SPAN | 2026-06-01 | 2026-07-01 | 30 | 29 | 1 | 1 | 311 | 0 | 311 |   |   |   |   |
| T0022 | A | PRICE-SPAN | 2026-06-02 | 2026-07-02 | 30 | 28 | 2 | 1 | 536 | 0 | 536 |   |   |   |   |
| T0023 | A | PRICE-SPAN | 2026-06-03 | 2026-07-06 | 33 | 27 | 6 | 1 | 390 | 0 | 390 |   |   |   |   |
| T0024 | A | PRICE-SPAN | 2026-06-04 | 2026-07-07 | 33 | 26 | 7 | 1 | 637 | 0 | 637 |   |   |   |   |
| T0025 | A | PRICE-SPAN | 2026-06-05 | 2026-07-08 | 33 | 25 | 8 | 1 | 314 | 0 | 314 |   |   |   |   |
| T0026 | A | PRICE-SPAN | 2026-06-08 | 2026-07-09 | 31 | 22 | 9 | 1 | 214 | 0 | 214 |   |   |   |   |
| T0027 | A | PRICE-SPAN | 2026-06-09 | 2026-07-10 | 31 | 21 | 10 | 1 | 615 | 0 | 615 |   |   |   |   |
| T0028 | A | PRICE-SPAN | 2026-06-10 | 2026-07-13 | 33 | 20 | 13 | 1 | 448 | 0 | 448 |   |   |   |   |
| T0029 | A | PRICE-SPAN | 2026-06-11 | 2026-07-14 | 33 | 19 | 14 | 1 | 506 | 0 | 506 |   |   |   |   |
| T0030 | A | PRICE-SPAN | 2026-06-12 | 2026-07-15 | 33 | 18 | 15 | 1 | 541 | 0 | 541 |   |   |   |   |
| T0031 | A | PRICE-SPAN | 2026-06-15 | 2026-07-16 | 31 | 15 | 16 | 1 | 687 | 0 | 687 |   |   |   |   |
| T0032 | A | PRICE-SPAN | 2026-06-16 | 2026-07-17 | 31 | 14 | 17 | 1 | 991 | 0 | 991 |   |   |   |   |
| T0033 | A | PRICE-SPAN | 2026-06-17 | 2026-07-20 | 33 | 13 | 20 | 1 | 800 | 0 | 800 |   |   |   |   |
| T0034 | A | PRICE-SPAN | 2026-06-18 | 2026-07-21 | 33 | 12 | 21 | 1 | 409 | 0 | 409 |   |   |   |   |
| T0035 | A | PRICE-SPAN | 2026-06-22 | 2026-07-22 | 30 | 8 | 22 | 1 | 313 | 0 | 313 |   |   |   |   |
| T0036 | A | PRICE-SPAN | 2026-06-23 | 2026-07-23 | 30 | 7 | 23 | 1 | 404 | 0 | 404 |   |   |   |   |
| T0037 | A | PRICE-SPAN | 2026-06-24 | 2026-07-24 | 30 | 6 | 24 | 1 | 372 | 0 | 372 |   |   |   |   |
| T0038 | A | PRICE-SPAN | 2026-06-25 | 2026-07-27 | 32 | 5 | 27 | 1 | 491 | 0 | 491 |   |   |   |   |
| T0039 | A | PRICE-SPAN | 2026-06-26 | 2026-07-28 | 32 | 4 | 28 | 1 | 202 | 0 | 202 |   |   |   |   |
| T0040 | A | PRICE-SPAN | 2026-06-29 | 2026-07-29 | 30 | 1 | 29 | 1 | 391 | 0 | 391 |   |   |   |   |
| T0041 | A | PRICE-SPAN | 2026-06-01 | 2026-07-01 | 30 | 29 | 1 | 1 | 382 | 0 | 382 |   |   |   |   |
| T0042 | A | PRICE-SPAN | 2026-06-02 | 2026-07-02 | 30 | 28 | 2 | 1 | 692 | 0 | 692 |   |   |   |   |
| T0043 | A | PRICE-SPAN | 2026-06-03 | 2026-07-06 | 33 | 27 | 6 | 1 | 957 | 0 | 957 |   |   |   |   |
| T0044 | A | PRICE-SPAN | 2026-06-04 | 2026-07-07 | 33 | 26 | 7 | 1 | 543 | 0 | 543 |   |   |   |   |
| T0045 | A | PRICE-SPAN | 2026-06-05 | 2026-07-08 | 33 | 25 | 8 | 1 | 606 | 0 | 606 |   |   |   |   |
| T0046 | A | PRICE-SPAN | 2026-06-08 | 2026-07-09 | 31 | 22 | 9 | 1 | 424 | 0 | 424 |   |   |   |   |
| T0047 | A | PRICE-SPAN | 2026-06-09 | 2026-07-10 | 31 | 21 | 10 | 1 | 450 | 0 | 450 |   |   |   |   |
| T0048 | A | PRICE-SPAN | 2026-06-10 | 2026-07-13 | 33 | 20 | 13 | 1 | 1277 | 0 | 1277 |   |   |   |   |
| T0049 | A | PRICE-SPAN | 2026-06-11 | 2026-07-14 | 33 | 19 | 14 | 1 | 428 | 0 | 428 |   |   |   |   |
| T0050 | A | PRICE-SPAN | 2026-06-12 | 2026-07-15 | 33 | 18 | 15 | 1 | 404 | 0 | 404 |   |   |   |   |
| T0051 | A | PRICE-SPAN | 2026-06-15 | 2026-07-16 | 31 | 15 | 16 | 1 | 408 | 0 | 408 |   |   |   |   |
| T0052 | A | PRICE-SPAN | 2026-06-16 | 2026-07-17 | 31 | 14 | 17 | 1 | 387 | 0 | 387 |   |   |   |   |
| T0053 | A | PRICE-SPAN | 2026-06-17 | 2026-07-20 | 33 | 13 | 20 | 1 | 886 | 0 | 886 |   |   |   |   |
| T0054 | A | PRICE-SPAN | 2026-06-18 | 2026-07-21 | 33 | 12 | 21 | 1 | 233 | 0 | 233 |   |   |   |   |
| T0055 | A | PRICE-SPAN | 2026-06-22 | 2026-07-22 | 30 | 8 | 22 | 1 | 384 | 0 | 384 |   |   |   |   |
| T0056 | A | PRICE-SPAN | 2026-06-23 | 2026-07-23 | 30 | 7 | 23 | 1 | 145 | 0 | 145 |   |   |   |   |
| T0057 | A | PRICE-SPAN | 2026-06-24 | 2026-07-24 | 30 | 6 | 24 | 1 | 507 | 0 | 507 |   |   |   |   |

… (297 more rows and more columns in the original file)

**Sheet: Workings RTU**

| Workings: Rate RTU (time-of-use) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours are added up from the RTU daily tab. Blue = CBS output. Add July 3, 2026 to the holiday list on the Prices tab and the July bills turn into what 26.2 billed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Service point | Scenario | First day | Last day | Hours in month | On-peak kWh | Off-peak kWh | Super off-peak kWh | All kWh | Customer \$ | On-peak \$ | Off-peak \$ | Super off-peak \$ | Public policy \$ | SHOULD COME TO \$ |
| T0355 | SP7041021 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 171.3 | 418.12 | 48.64 | 638.06 | 32.5 | 36.76 | 33.39 | 2 | 5.26 | 109.91 |
| T0356 | SP7041021 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 148.7 | 515.27 | 127.43 | 791.4 | 32.5 | 31.91 | 41.14 | 5.25 | 6.52 | 117.32 |
| T0357 | SP7041021 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 193.85 | 712.31 | 194.28 | 1100.44 | 32.5 | 41.6 | 56.88 | 8 | 9.07 | 148.05 |
| T0358 | SP7041038 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 193.03 | 446.01 | 344.45 | 983.49 | 32.5 | 41.42 | 35.61 | 14.19 | 8.1 | 131.82 |
| T0359 | SP7041038 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 132.45 | 377.95 | 312.34 | 822.74 | 32.5 | 28.42 | 30.18 | 12.87 | 6.78 | 110.75 |
| T0360 | SP7041038 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 134.72 | 413.87 | 353.27 | 901.86 | 32.5 | 28.91 | 33.05 | 14.55 | 7.43 | 116.44 |
| T0361 | SP7041088 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 214.18 | 504.17 | 72.79 | 791.14 | 32.5 | 45.96 | 40.26 | 3 | 6.52 | 128.24 |
| T0362 | SP7041088 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 186.18 | 568.39 | 124.94 | 879.51 | 32.5 | 39.95 | 45.39 | 5.15 | 7.25 | 130.24 |
| T0363 | SP7041088 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 208.92 | 701.69 | 178.72 | 1089.33 | 32.5 | 44.83 | 56.03 | 7.36 | 8.98 | 149.7 |
| T0364 | SP7041141 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 223.11 | 515.51 | 75.41 | 814.03 | 32.5 | 47.88 | 41.16 | 3.11 | 6.71 | 131.36 |
| T0365 | SP7041141 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 170 | 517.93 | 105.93 | 793.86 | 32.5 | 36.48 | 41.36 | 4.36 | 6.54 | 121.24 |
| T0366 | SP7041141 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 190.54 | 616.21 | 136.72 | 943.47 | 32.5 | 40.89 | 49.2 | 5.63 | 7.77 | 135.99 |
| T0367 | SP7041176 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 144.31 | 327.55 | 39.54 | 511.4 | 32.5 | 30.97 | 26.15 | 1.63 | 4.21 | 95.46 |
| T0368 | SP7041176 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 91.2 | 257.82 | 49.17 | 398.19 | 32.5 | 19.57 | 20.59 | 2.03 | 3.28 | 77.97 |
| T0369 | SP7041176 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 94.21 | 290.83 | 58.97 | 444.01 | 32.5 | 20.22 | 23.22 | 2.43 | 3.66 | 82.03 |
| T0370 | SP7041210 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 170.01 | 427.52 | 49.27 | 646.8 | 32.5 | 36.48 | 34.14 | 2.03 | 5.33 | 110.48 |
| T0371 | SP7041210 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 99.81 | 344 | 54.11 | 497.92 | 32.5 | 21.42 | 27.47 | 2.23 | 4.1 | 87.72 |
| T0372 | SP7041210 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 106.2 | 365.45 | 60.49 | 532.14 | 32.5 | 22.79 | 29.18 | 2.49 | 4.38 | 91.34 |
| T0373 | SP7041236 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 145.57 | 682.2 | 81.08 | 908.85 | 32.5 | 31.24 | 54.47 | 3.34 | 7.49 | 129.04 |
| T0374 | SP7041236 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 172.02 | 845.6 | 158.8 | 1176.42 | 32.5 | 36.92 | 67.52 | 6.54 | 9.69 | 153.17 |
| T0375 | SP7041236 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 216.45 | 1083.89 | 247.66 | 1548 | 32.5 | 46.45 | 86.55 | 10.2 | 12.76 | 188.46 |
| T0376 | SP7041283 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 142.97 | 316.17 | 405.49 | 864.63 | 32.5 | 30.68 | 25.25 | 16.71 | 7.12 | 112.26 |
| T0377 | SP7041283 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 123.18 | 415 | 493.1 | 1031.28 | 32.5 | 26.43 | 33.14 | 20.32 | 8.5 | 120.89 |
| T0378 | SP7041283 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 171.03 | 642.74 | 576.78 | 1390.55 | 32.5 | 36.7 | 51.32 | 23.76 | 11.46 | 155.74 |
| T0379 | SP7041314 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 102.81 | 227.62 | 296.08 | 626.51 | 32.5 | 22.06 | 18.18 | 12.2 | 5.16 | 90.1 |
| T0380 | SP7041314 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 117.5 | 393.79 | 393.39 | 904.68 | 32.5 | 25.22 | 31.44 | 16.21 | 7.45 | 112.82 |
| T0381 | SP7041314 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 166.5 | 614.29 | 473.32 | 1254.11 | 32.5 | 35.73 | 49.05 | 19.5 | 10.33 | 147.11 |
| T0382 | SP7041358 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 183.92 | 698.35 | 140.7 | 1022.97 | 32.5 | 39.47 | 55.76 | 5.8 | 8.43 | 141.96 |
| T0383 | SP7041358 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 112.23 | 572.53 | 147.73 | 832.49 | 32.5 | 24.08 | 45.72 | 6.09 | 6.86 | 115.25 |
| T0384 | SP7041358 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 118.58 | 642.36 | 178.79 | 939.73 | 32.5 | 25.45 | 51.29 | 7.37 | 7.74 | 124.35 |
| T0385 | SP7041389 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 214 | 688.71 | 133.56 | 1036.27 | 32.5 | 45.92 | 54.99 | 5.5 | 8.54 | 147.45 |
| T0386 | SP7041389 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 149.29 | 641.15 | 167.36 | 957.8 | 32.5 | 32.04 | 51.2 | 6.9 | 7.89 | 130.53 |
| T0387 | SP7041389 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 171.5 | 771.42 | 211.95 | 1154.87 | 32.5 | 36.8 | 61.6 | 8.73 | 9.52 | 149.15 |
| T0388 | SP7041430 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 126.01 | 312.79 | 34.52 | 473.32 | 32.5 | 27.04 | 24.98 | 1.42 | 3.9 | 89.84 |
| T0389 | SP7041430 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 70.8 | 236.58 | 34.63 | 342.01 | 32.5 | 15.19 | 18.89 | 1.43 | 2.82 | 70.83 |
| T0390 | SP7041430 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 72.97 | 243.75 | 38.47 | 355.19 | 32.5 | 15.66 | 19.46 | 1.58 | 2.93 | 72.13 |
| T0391 | SP7041455 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 131.59 | 306.15 | 171.6 | 609.34 | 32.5 | 28.24 | 24.45 | 7.07 | 5.02 | 97.28 |
| T0392 | SP7041455 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 132.22 | 447.06 | 260.18 | 839.46 | 32.5 | 28.37 | 35.7 | 10.72 | 6.92 | 114.21 |
| T0393 | SP7041455 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 193.84 | 704.44 | 350.94 | 1249.22 | 32.5 | 41.6 | 56.25 | 14.46 | 10.29 | 155.1 |
| T0394 | SP7041501 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 219.65 | 850.5 | 103.22 | 1173.37 | 32.5 | 47.14 | 67.91 | 4.25 | 9.67 | 161.47 |
| T0395 | SP7041501 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 154 | 767.04 | 99.03 | 1020.07 | 32.5 | 33.05 | 61.25 | 4.08 | 8.41 | 139.29 |
| T0396 | SP7041501 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 152.92 | 815.12 | 110.4 | 1078.44 | 32.5 | 32.82 | 65.09 | 4.55 | 8.89 | 143.85 |
| T0397 | SP7041545 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 162.8 | 370.18 | 45.84 | 578.82 | 32.5 | 34.94 | 29.56 | 1.89 | 4.77 | 103.66 |
| T0398 | SP7041545 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 141.36 | 442.29 | 116.52 | 700.17 | 32.5 | 30.34 | 35.32 | 4.8 | 5.77 | 108.73 |
| T0399 | SP7041545 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 178.24 | 635.22 | 183.76 | 997.22 | 32.5 | 38.25 | 50.72 | 7.57 | 8.22 | 137.26 |
| T0400 | SP7041558 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 194.78 | 440.26 | 431.8 | 1066.84 | 32.5 | 41.8 | 35.15 | 17.79 | 8.79 | 136.03 |
| T0401 | SP7041558 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 119.17 | 366.03 | 423.2 | 908.4 | 32.5 | 25.57 | 29.23 | 17.44 | 7.49 | 112.23 |
| T0402 | SP7041558 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 131.78 | 392.66 | 449.35 | 973.79 | 32.5 | 28.28 | 31.35 | 18.51 | 8.02 | 118.66 |
| T0403 | SP7041611 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 87.8 | 242.46 | 290.46 | 620.72 | 32.5 | 18.84 | 19.36 | 11.97 | 5.11 | 87.78 |
| T0404 | SP7041611 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 114.03 | 402.8 | 381.48 | 898.31 | 32.5 | 24.47 | 32.16 | 15.72 | 7.4 | 112.25 |
| T0405 | SP7041611 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 157.52 | 583.13 | 434.11 | 1174.76 | 32.5 | 33.8 | 46.56 | 17.89 | 9.68 | 140.43 |
| T0406 | SP7041652 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 162.24 | 358.95 | 40.09 | 561.28 | 32.5 | 34.82 | 28.66 | 1.65 | 4.62 | 102.25 |
| T0407 | SP7041652 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 125.19 | 405.92 | 113.96 | 645.07 | 32.5 | 26.87 | 32.41 | 4.7 | 5.32 | 101.8 |
| T0408 | SP7041652 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 172.75 | 614.39 | 185.49 | 972.63 | 32.5 | 37.07 | 49.06 | 7.64 | 8.01 | 134.28 |
| T0409 | SP7041668 | RTU-JUL | 2026-07-01 | 2026-07-31 | 744 | 184.92 | 435.34 | 58.86 | 679.12 | 32.5 | 39.68 | 34.76 | 2.43 | 5.6 | 114.97 |
| T0410 | SP7041668 | RTU-NOV | 2026-11-01 | 2026-11-30 | 721 | 132.48 | 375.13 | 68.07 | 575.68 | 32.5 | 28.43 | 29.95 | 2.8 | 4.74 | 98.42 |
| T0411 | SP7041668 | RTU-JAN | 2027-01-01 | 2027-01-31 | 744 | 135.42 | 414.83 | 77.84 | 628.09 | 32.5 | 29.06 | 33.12 | 3.21 | 5.18 | 103.07 |

… (87 more rows and more columns in the original file)

**Sheet: RTU daily**

| Rate RTU: meter data by day, in Eastern time |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From the hourly meter extract. The meter clock is Eastern Standard all year, so each hour was moved to Eastern prevailing time before being put in a day and a period. Nov 1 has 25 hours. |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Service point | Date | Weekday | Holiday? | Hours in day | Midnight to 6 a.m. kWh | 4 to 9 p.m. kWh | All other hours kWh | On-peak kWh | Off-peak kWh | Super off-peak kWh |
| T0355 | SP7041021 | 2026-07-01 | Wednesday | No | 24 | 1.54 | 7.89 | 11.01 | 7.89 | 11.01 | 1.54 |
| T0355 | SP7041021 | 2026-07-02 | Thursday | No | 24 | 1.52 | 7.2 | 9.81 | 7.2 | 9.81 | 1.52 |
| T0355 | SP7041021 | 2026-07-03 | Friday | No | 24 | 1.7 | 7.21 | 10.88 | 7.21 | 10.88 | 1.7 |
| T0355 | SP7041021 | 2026-07-04 | Saturday | No | 24 | 1.48 | 6.62 | 11.71 | 0 | 18.33 | 1.48 |
| T0355 | SP7041021 | 2026-07-05 | Sunday | No | 24 | 1.58 | 7.13 | 13.4 | 0 | 20.53 | 1.58 |
| T0355 | SP7041021 | 2026-07-06 | Monday | No | 24 | 1.39 | 7.5 | 11.79 | 7.5 | 11.79 | 1.39 |
| T0355 | SP7041021 | 2026-07-07 | Tuesday | No | 24 | 1.42 | 8 | 11.95 | 8 | 11.95 | 1.42 |
| T0355 | SP7041021 | 2026-07-08 | Wednesday | No | 24 | 1.64 | 7.83 | 11.72 | 7.83 | 11.72 | 1.64 |
| T0355 | SP7041021 | 2026-07-09 | Thursday | No | 24 | 1.57 | 8.81 | 11.19 | 8.81 | 11.19 | 1.57 |
| T0355 | SP7041021 | 2026-07-10 | Friday | No | 24 | 1.48 | 6.75 | 10.6 | 6.75 | 10.6 | 1.48 |
| T0355 | SP7041021 | 2026-07-11 | Saturday | No | 24 | 1.53 | 7.17 | 13.56 | 0 | 20.73 | 1.53 |
| T0355 | SP7041021 | 2026-07-12 | Sunday | No | 24 | 1.56 | 8.15 | 12.23 | 0 | 20.38 | 1.56 |
| T0355 | SP7041021 | 2026-07-13 | Monday | No | 24 | 1.56 | 8.34 | 11.33 | 8.34 | 11.33 | 1.56 |
| T0355 | SP7041021 | 2026-07-14 | Tuesday | No | 24 | 1.79 | 6.86 | 10.34 | 6.86 | 10.34 | 1.79 |
| T0355 | SP7041021 | 2026-07-15 | Wednesday | No | 24 | 1.46 | 7.51 | 10.42 | 7.51 | 10.42 | 1.46 |
| T0355 | SP7041021 | 2026-07-16 | Thursday | No | 24 | 1.49 | 6.52 | 12.24 | 6.52 | 12.24 | 1.49 |
| T0355 | SP7041021 | 2026-07-17 | Friday | No | 24 | 1.72 | 7.01 | 11.11 | 7.01 | 11.11 | 1.72 |
| T0355 | SP7041021 | 2026-07-18 | Saturday | No | 24 | 1.68 | 7.05 | 12.38 | 0 | 19.43 | 1.68 |
| T0355 | SP7041021 | 2026-07-19 | Sunday | No | 24 | 1.62 | 6.72 | 13.12 | 0 | 19.84 | 1.62 |
| T0355 | SP7041021 | 2026-07-20 | Monday | No | 24 | 1.64 | 7.98 | 9.48 | 7.98 | 9.48 | 1.64 |
| T0355 | SP7041021 | 2026-07-21 | Tuesday | No | 24 | 1.76 | 7.52 | 11.37 | 7.52 | 11.37 | 1.76 |
| T0355 | SP7041021 | 2026-07-22 | Wednesday | No | 24 | 1.68 | 7.61 | 11.85 | 7.61 | 11.85 | 1.68 |
| T0355 | SP7041021 | 2026-07-23 | Thursday | No | 24 | 1.45 | 7.53 | 11.63 | 7.53 | 11.63 | 1.45 |
| T0355 | SP7041021 | 2026-07-24 | Friday | No | 24 | 1.47 | 7.3 | 12 | 7.3 | 12 | 1.47 |
| T0355 | SP7041021 | 2026-07-25 | Saturday | No | 24 | 1.38 | 7.77 | 14.18 | 0 | 21.95 | 1.38 |
| T0355 | SP7041021 | 2026-07-26 | Sunday | No | 24 | 1.76 | 7.13 | 12.21 | 0 | 19.34 | 1.76 |
| T0355 | SP7041021 | 2026-07-27 | Monday | No | 24 | 1.56 | 7.8 | 10.84 | 7.8 | 10.84 | 1.56 |
| T0355 | SP7041021 | 2026-07-28 | Tuesday | No | 24 | 1.3 | 6.48 | 11.79 | 6.48 | 11.79 | 1.3 |
| T0355 | SP7041021 | 2026-07-29 | Wednesday | No | 24 | 1.56 | 7.53 | 12.35 | 7.53 | 12.35 | 1.56 |
| T0355 | SP7041021 | 2026-07-30 | Thursday | No | 24 | 1.67 | 6.11 | 10.72 | 6.11 | 10.72 | 1.67 |
| T0355 | SP7041021 | 2026-07-31 | Friday | No | 24 | 1.68 | 8.01 | 11.17 | 8.01 | 11.17 | 1.68 |
| T0356 | SP7041021 | 2026-11-01 | Sunday | No | 25 | 5.09 | 7.01 | 15.97 | 0 | 22.98 | 5.09 |
| T0356 | SP7041021 | 2026-11-02 | Monday | No | 24 | 4.4 | 7.42 | 13.83 | 7.42 | 13.83 | 4.4 |
| T0356 | SP7041021 | 2026-11-03 | Tuesday | No | 24 | 4.3 | 6.59 | 13.43 | 6.59 | 13.43 | 4.3 |
| T0356 | SP7041021 | 2026-11-04 | Wednesday | No | 24 | 5.1 | 7.24 | 13.25 | 7.24 | 13.25 | 5.1 |
| T0356 | SP7041021 | 2026-11-05 | Thursday | No | 24 | 4.43 | 7.5 | 15.53 | 7.5 | 15.53 | 4.43 |
| T0356 | SP7041021 | 2026-11-06 | Friday | No | 24 | 4.23 | 8.18 | 13.51 | 8.18 | 13.51 | 4.23 |
| T0356 | SP7041021 | 2026-11-07 | Saturday | No | 24 | 4.34 | 8.59 | 15.79 | 0 | 24.38 | 4.34 |
| T0356 | SP7041021 | 2026-11-08 | Sunday | No | 24 | 4.14 | 7.75 | 15.84 | 0 | 23.59 | 4.14 |
| T0356 | SP7041021 | 2026-11-09 | Monday | No | 24 | 4.55 | 8.21 | 14.2 | 8.21 | 14.2 | 4.55 |
| T0356 | SP7041021 | 2026-11-10 | Tuesday | No | 24 | 4.62 | 6.37 | 14.46 | 6.37 | 14.46 | 4.62 |
| T0356 | SP7041021 | 2026-11-11 | Wednesday | No | 24 | 3.71 | 7.85 | 12.91 | 7.85 | 12.91 | 3.71 |
| T0356 | SP7041021 | 2026-11-12 | Thursday | No | 24 | 3.83 | 7.41 | 13.58 | 7.41 | 13.58 | 3.83 |
| T0356 | SP7041021 | 2026-11-13 | Friday | No | 24 | 4.49 | 8.29 | 15.36 | 8.29 | 15.36 | 4.49 |
| T0356 | SP7041021 | 2026-11-14 | Saturday | No | 24 | 3.59 | 7.49 | 16.35 | 0 | 23.84 | 3.59 |
| T0356 | SP7041021 | 2026-11-15 | Sunday | No | 24 | 4.19 | 8.04 | 16.22 | 0 | 24.26 | 4.19 |
| T0356 | SP7041021 | 2026-11-16 | Monday | No | 24 | 4.39 | 7.74 | 14.08 | 7.74 | 14.08 | 4.39 |
| T0356 | SP7041021 | 2026-11-17 | Tuesday | No | 24 | 4.61 | 7.88 | 14.46 | 7.88 | 14.46 | 4.61 |
| T0356 | SP7041021 | 2026-11-18 | Wednesday | No | 24 | 3.85 | 6.35 | 14.18 | 6.35 | 14.18 | 3.85 |
| T0356 | SP7041021 | 2026-11-19 | Thursday | No | 24 | 3.8 | 7.26 | 12.43 | 7.26 | 12.43 | 3.8 |
| T0356 | SP7041021 | 2026-11-20 | Friday | No | 24 | 4.67 | 6.77 | 14.88 | 6.77 | 14.88 | 4.67 |
| T0356 | SP7041021 | 2026-11-21 | Saturday | No | 24 | 4.5 | 7.01 | 15.31 | 0 | 22.32 | 4.5 |
| T0356 | SP7041021 | 2026-11-22 | Sunday | No | 24 | 3.61 | 7.02 | 18.05 | 0 | 25.07 | 3.61 |
| T0356 | SP7041021 | 2026-11-23 | Monday | No | 24 | 3.84 | 7.22 | 13.44 | 7.22 | 13.44 | 3.84 |
| T0356 | SP7041021 | 2026-11-24 | Tuesday | No | 24 | 3.97 | 7.44 | 13.04 | 7.44 | 13.04 | 3.97 |
| T0356 | SP7041021 | 2026-11-25 | Wednesday | No | 24 | 4.24 | 7.27 | 14.13 | 7.27 | 14.13 | 4.24 |
| T0356 | SP7041021 | 2026-11-26 | Thursday | Yes | 24 | 3.9 | 7.57 | 15.26 | 0 | 22.83 | 3.9 |

… (4,359 more rows in the original file)

**Sheet: RTU clock example**

| The November clock fault, hour by hour |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account with the largest November error. One ordinary weekday, then the last hour of the month. |   |   |   |   |   |   |
| Test T0428, service point SP7041903. November bill undercharged by \$5.83. |   |   |   |   |   |   |
| Meter date (standard time) | Meter column (hour ending) | kWh | Real Eastern time starts | Period in the tariff | 26.2 read the hour as starting | Period 26.2 billed |
| 2026-11-10 | HE01 | 1.03 | Nov 10 12:00 AM | Super off-peak | Nov 10 1:00 AM | Super off-peak |
| 2026-11-10 | HE02 | 1.05 | Nov 10 1:00 AM | Super off-peak | Nov 10 2:00 AM | Super off-peak |
| 2026-11-10 | HE03 | 1.04 | Nov 10 2:00 AM | Super off-peak | Nov 10 3:00 AM | Super off-peak |
| 2026-11-10 | HE04 | 1.04 | Nov 10 3:00 AM | Super off-peak | Nov 10 4:00 AM | Super off-peak |
| 2026-11-10 | HE05 | 0.86 | Nov 10 4:00 AM | Super off-peak | Nov 10 5:00 AM | Super off-peak |
| 2026-11-10 | HE06 | 1.38 | Nov 10 5:00 AM | Super off-peak | Nov 10 6:00 AM | Off-peak |
| 2026-11-10 | HE07 | 1.62 | Nov 10 6:00 AM | Off-peak | Nov 10 7:00 AM | Off-peak |
| 2026-11-10 | HE08 | 1.63 | Nov 10 7:00 AM | Off-peak | Nov 10 8:00 AM | Off-peak |
| 2026-11-10 | HE09 | 1.23 | Nov 10 8:00 AM | Off-peak | Nov 10 9:00 AM | Off-peak |
| 2026-11-10 | HE10 | 1.3 | Nov 10 9:00 AM | Off-peak | Nov 10 10:00 AM | Off-peak |
| 2026-11-10 | HE11 | 1.53 | Nov 10 10:00 AM | Off-peak | Nov 10 11:00 AM | Off-peak |
| 2026-11-10 | HE12 | 1.53 | Nov 10 11:00 AM | Off-peak | Nov 10 12:00 PM | Off-peak |
| 2026-11-10 | HE13 | 1.14 | Nov 10 12:00 PM | Off-peak | Nov 10 1:00 PM | Off-peak |
| 2026-11-10 | HE14 | 1.38 | Nov 10 1:00 PM | Off-peak | Nov 10 2:00 PM | Off-peak |
| 2026-11-10 | HE15 | 1.79 | Nov 10 2:00 PM | Off-peak | Nov 10 3:00 PM | Off-peak |
| 2026-11-10 | HE16 | 1.29 | Nov 10 3:00 PM | Off-peak | Nov 10 4:00 PM | On-peak |
| 2026-11-10 | HE17 | 1.88 | Nov 10 4:00 PM | On-peak | Nov 10 5:00 PM | On-peak |
| 2026-11-10 | HE18 | 2.08 | Nov 10 5:00 PM | On-peak | Nov 10 6:00 PM | On-peak |
| 2026-11-10 | HE19 | 2.71 | Nov 10 6:00 PM | On-peak | Nov 10 7:00 PM | On-peak |
| 2026-11-10 | HE20 | 2.7 | Nov 10 7:00 PM | On-peak | Nov 10 8:00 PM | On-peak |
| 2026-11-10 | HE21 | 2.23 | Nov 10 8:00 PM | On-peak | Nov 10 9:00 PM | Off-peak |
| 2026-11-10 | HE22 | 2.07 | Nov 10 9:00 PM | Off-peak | Nov 10 10:00 PM | Off-peak |
| 2026-11-10 | HE23 | 8.97 | Nov 10 10:00 PM | Off-peak | Nov 10 11:00 PM | Off-peak |
| 2026-11-10 | HE24 | 7.96 | Nov 10 11:00 PM | Off-peak | Nov 11 12:00 AM | Super off-peak |
| 2026-11-30 | HE24 | 1.17 | Nov 30 11:00 PM | Off-peak | Dec 1 12:00 AM | Left off the bill (read as Dec 1) |
| Shaded = wrong period. On Nov 10 the real 3 p.m. hour is charged as on-peak, and the real 8 p.m. hour is charged as off-peak. The same happens every weekday from Nov 2. In July the same method gives the right answer, because the clock is on summer time all month. The run log shows it too: 720 hours … |   |   |   |   |   |   |

**Sheet: Credit bank**

| Net energy billing: which month's credits were used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tariff sheet 8.2: the oldest credits go first, and a credit expires at the end of the twelfth month after it was earned. Numbers are kWh. Bill amounts can be right while the bank is wrong. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ID | Scenario | Last day of bill | Metered kWh | Credits used | Opening Aug 25 | Opening Sep 25 | Opening Oct 25 | Opening Nov 25 | Opening Dec 25 | Opening Jan 26 | Opening Feb 26 | Opening Mar 26 | Opening Apr 26 | Opening May 26 | Opening Jun 26 |
| T0135 | NEB-SPAN | 2026-07-22 | 481 | 481 | 121 | 0 | 90 | 29 | 16 | 10 | 15 | 110 | 145 | 148 | 0 |
| T0136 | NEB-SPAN | 2026-07-23 | 379 | 379 | 93 | 178 | 65 | 24 | 16 | 0 | 22 | 76 | 202 | 126 | 185 |
| T0137 | NEB-SPAN | 2026-07-24 | 384 | 384 | 99 | 166 | 57 | 14 | 14 | 9 | 43 | 141 | 0 | 122 | 0 |
| T0138 | NEB-SPAN | 2026-07-27 | 261 | 118 | 0 | 0 | 5 | 4 | 2 | 2 | 3 | 14 | 16 | 23 | 49 |
| T0139 | NEB-SPAN | 2026-07-28 | 604 | 604 | 84 | 0 | 80 | 36 | 14 | 12 | 32 | 88 | 113 | 226 | 0 |
| T0140 | NEB-SPAN | 2026-07-29 | 462 | 462 | 75 | 0 | 73 | 18 | 6 | 7 | 27 | 95 | 98 | 269 | 155 |
| T0141 | NEB-SPAN | 2026-07-01 | 445 | 445 | 82 | 126 | 80 | 22 | 13 | 0 | 0 | 70 | 156 | 116 | 151 |
| T0142 | NEB-SPAN | 2026-07-02 | 321 | 321 | 92 | 174 | 63 | 18 | 10 | 13 | 37 | 104 | 181 | 264 | 131 |
| T0143 | NEB-SPAN | 2026-07-06 | 557 | 557 | 126 | 0 | 38 | 21 | 14 | 10 | 27 | 132 | 168 | 148 | 146 |
| T0144 | NEB-SPAN | 2026-07-07 | 527 | 527 | 0 | 150 | 79 | 26 | 14 | 21 | 15 | 114 | 78 | 162 | 0 |
| T0145 | NEB-SPAN | 2026-07-08 | 301 | 301 | 0 | 149 | 81 | 18 | 6 | 20 | 42 | 131 | 206 | 112 | 168 |
| T0146 | NEB-SPAN | 2026-07-09 | 550 | 550 | 90 | 0 | 0 | 0 | 17 | 13 | 23 | 76 | 142 | 240 | 288 |
| T0147 | NEB-SPAN | 2026-07-10 | 185 | 125 | 0 | 25 | 15 | 5 | 0 | 2 | 3 | 11 | 15 | 30 | 19 |
| T0148 | NEB-SPAN | 2026-07-13 | 625 | 533 | 98 | 128 | 66 | 37 | 0 | 11 | 0 | 50 | 0 | 143 | 0 |
| T0149 | NEB-SPAN | 2026-07-14 | 577 | 577 | 113 | 62 | 0 | 35 | 11 | 20 | 16 | 112 | 155 | 131 | 297 |
| T0150 | NEB-SPAN | 2026-07-15 | 372 | 372 | 68 | 160 | 66 | 34 | 0 | 19 | 29 | 68 | 70 | 0 | 113 |
| T0211 | NEB-FULL | 2026-08-03 | 500 | 500 | 109 | 132 | 48 | 16 | 11 | 17 | 38 | 0 | 197 | 165 | 261 |
| T0212 | NEB-FULL | 2026-08-12 | 398 | 398 | 128 | 85 | 43 | 23 | 13 | 16 | 31 | 57 | 177 | 0 | 0 |
| T0213 | NEB-FULL | 2026-08-21 | 495 | 495 | 126 | 155 | 57 | 35 | 16 | 19 | 18 | 0 | 198 | 103 | 292 |
| T0214 | NEB-FULL | 2026-08-04 | 376 | 148 | 7 | 26 | 11 | 3 | 1 | 2 | 6 | 15 | 14 | 31 | 32 |
| T0215 | NEB-FULL | 2026-08-13 | 353 | 353 | 66 | 148 | 0 | 19 | 6 | 7 | 17 | 114 | 113 | 278 | 184 |
| T0216 | NEB-FULL | 2026-08-24 | 398 | 398 | 102 | 118 | 78 | 14 | 14 | 7 | 39 | 66 | 103 | 135 | 141 |
| T0217 | NEB-FULL | 2026-08-05 | 674 | 674 | 80 | 129 | 73 | 30 | 7 | 15 | 15 | 131 | 135 | 282 | 206 |
| T0218 | NEB-FULL | 2026-08-14 | 523 | 523 | 0 | 151 | 83 | 24 | 14 | 7 | 39 | 111 | 111 | 220 | 264 |
| T0219 | NEB-FULL | 2026-08-25 | 366 | 366 | 98 | 62 | 44 | 18 | 14 | 0 | 43 | 139 | 120 | 128 | 193 |
| T0220 | NEB-FULL | 2026-08-06 | 252 | 252 | 64 | 126 | 96 | 15 | 7 | 21 | 36 | 135 | 174 | 222 | 184 |
| T0221 | NEB-FULL | 2026-08-17 | 485 | 485 | 67 | 74 | 79 | 22 | 17 | 13 | 0 | 121 | 179 | 211 | 266 |
| T0222 | NEB-FULL | 2026-08-26 | 513 | 123 | 10 | 15 | 8 | 0 | 2 | 2 | 4 | 0 | 28 | 20 | 34 |
| T0223 | NEB-FULL | 2026-08-07 | 408 | 408 | 91 | 136 | 52 | 36 | 15 | 22 | 40 | 103 | 154 | 187 | 293 |
| T0224 | NEB-FULL | 2026-08-18 | 350 | 350 | 125 | 141 | 52 | 0 | 12 | 8 | 30 | 85 | 93 | 120 | 0 |
| T0225 | NEB-FULL | 2026-08-27 | 614 | 614 | 129 | 73 | 85 | 32 | 7 | 21 | 0 | 135 | 144 | 277 | 0 |
| T0226 | NEB-FULL | 2026-08-10 | 428 | 428 | 107 | 152 | 68 | 32 | 8 | 14 | 22 | 139 | 71 | 270 | 240 |

… (more columns in the original file)

**Sheet: Prices**

| Prices and rules used for the expected amounts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: tariff compliance filing, May 1, 2026. The right-hand table checks what was loaded in QA3. |   |   |   |   |   |   |   |
| Charge | Through Jun 30, 2026 | From Jul 1, 2026 | Setting in QA3 | Loaded | Tariff filing | Result | Comment |
| Rate A |   |   | Rate A MONTHLY | 29.88 | 29.88 | Match |   |
| Customer, per month | 27.15 | 29.88 | Rate A DIST | 0.0793 | 0.0793 | Match |   |
| Distribution, per kWh | 0.0718 | 0.0793 | Rate A TRANS | 0.0469 | 0.0469 | Match |   |
| Transmission, per kWh | 0.0431 | 0.0469 | Rate A PPC | 0.0082 | 0.0082 | Match |   |
| Public policy, per kWh | 0.0082 | 0.0082 | Rate S MONTHLY | 34.75 | 34.75 | Match |   |
| Rate S |   |   | Rate S DIST | 0.0714 | 0.0714 | Match |   |
| Customer, per month | 31.9 | 34.75 | Rate S TRANS | 0.0432 | 0.0432 | Match |   |
| Distribution, per kWh | 0.0649 | 0.0714 | Rate S PPC | 0.0082 | 0.0082 | Match |   |
| Transmission, per kWh | 0.0398 | 0.0432 | Rate M MONTHLY | 52.35 | 52.35 | Match |   |
| Public policy, per kWh | 0.0082 | 0.0082 | Rate M DEMAND\_KW | 13.42 | 13.42 | Match |   |
| Rate M |   |   | Rate M DIST | 0.0201 | 0.0201 | Match |   |
| Customer, per month | 48.6 | 52.35 | Rate M TRANS | 0.0232 | 0.0232 | Match |   |
| Demand, per kW of billing demand | 11.96 | 13.42 | Rate M PPC | 0.0082 | 0.0082 | Match |   |
| Distribution, per kWh | 0.0184 | 0.0201 | Rate RTU MONTHLY | 32.5 | 32.5 | Match |   |
| Transmission, per kWh | 0.0216 | 0.0232 | Rate RTU ON | 0.2146 | 0.2146 | Match |   |
| Public policy, per kWh | 0.0082 | 0.0082 | Rate RTU OFF | 0.0799 | 0.0799 | Match |   |
| Rate RTU |   |   | Rate RTU SOP | 0.0412 | 0.0412 | Match |   |
| Customer, per month | new rate | 32.5 | Rate RTU PPC | 0.0082 | 0.0082 | Match |   |
| On-peak, per kWh | new rate | 0.2146 | Lighting 50 watt | 11.42 | 11.42 | Match |   |
| Off-peak, per kWh | new rate | 0.0799 | Lighting 100 watt | 14.87 | 14.87 | Match |   |
| Super off-peak, per kWh | new rate | 0.0412 | Assistance tier 1 | 0.15 | 0.15 | Match |   |
| Public policy, per kWh | new rate | 0.0082 | Assistance tier 2 | 0.3 | 0.3 | Match |   |
| Rate L, per fixture per month |   |   | Assistance tier 3 | 0.45 | 0.45 | Match |   |
| LED 50 watt | 11.42 | 11.42 | Rate M floor share | 0.6 | 0.6 | Match | The change request says 80%. The Commission cut it to 60%; CBS has the right one. |
| LED 100 watt | 14.87 | 14.87 | Rate M months looked back | 11 | 11 | Match |   |
| Assistance Program credit |   |   | On-peak hours | 16:00-21:00 | 16:00-21:00 | Match |   |
| Tier 1 | 12 | 0.15 | Super off-peak hours | 00:00-06:00 | 00:00-06:00 | Match |   |
| Tier 2 | 26 | 0.3 | Clock for billing | America/New\_York | America/New\_York | Match | Setting is right. The program does not follow it after the clocks change (fault F4). |
| Tier 3 | 41 | 0.45 | Credit bank, months kept | 12 | 12 | Match | Setting is right. The order credits are used in is wrong (fault F2). |
|   |   |   | Holiday Fri Jul 3, 2026 | 2026-07-03 | not a holiday | DIFFERENT | Wrong. Jul 4, 2026 is a Saturday; NERC does not move it (fault F3). |
| Rules |   |   | Holiday Mon Sep 7, 2026 | 2026-09-07 | 2026-09-07 | Match |   |
| First day at the new prices | 2026-07-01 |   | Holiday Thu Nov 26, 2026 | 2026-11-26 | 2026-11-26 | Match |   |
| Rate M floor: share of prior peak | 0.6 |   | Holiday Fri Dec 25, 2026 | 2026-12-25 | 2026-12-25 | Match |   |
| One month is at least (days) | 26 |   | Holiday Fri Jan 1, 2027 | 2027-01-01 | 2027-01-01 | Match |   |
| One month is at most (days) | 35 |   | Holiday Mon May 31, 2027 | 2027-05-31 | 2027-05-31 | Match |   |
| Otherwise days divided by | 30 |   | Holiday Mon Jul 5, 2027 | 2027-07-05 | 2027-07-05 | Match |   |
|   |   |   | Holiday Mon Sep 6, 2027 | 2027-09-06 | 2027-09-06 | Match |   |
| Holidays with no on-peak hours |   |   | Holiday Thu Nov 25, 2027 | 2027-11-25 | 2027-11-25 | Match |   |
| Labor Day | 2026-09-07 |   | Holiday Fri Dec 24, 2027 | 2027-12-24 | not a holiday | DIFFERENT | Wrong. Dec 25, 2027 is a Saturday (fault F3). |
| Thanksgiving | 2026-11-26 |   | Holiday Fri Dec 31, 2027 | 2027-12-31 | not a holiday | DIFFERENT | Wrong. Jan 1, 2028 is a Saturday (fault F3). |
| Christmas | 2026-12-25 |   |   |   |   |   |   |
| New Year's Day | 2027-01-01 |   |   |   |   |   |   |
| (spare: try Jul 3, 2026) |   |   |   |   |   |   |   |
| NERC off-peak holidays. July 4, 2026 is a Saturday, already free of on-peak hours, and NERC does not move a Saturday holiday to the Friday. So Friday July 3 is an ordinary weekday. |   |   |   |   |   |   |   |

**Sheet: Faults**

| Fault log: what is wrong in 26.2.0.118, ready to raise with Development |   |   |   |   |
|---|---|---|---|---|
|   | F1  June 30 at new prices | F2  Newest credits used first | F3  July 3 loaded as a holiday | F4  Clock not set back in November |
| What happens | Every bill that covers both June 30 and July 1 gets one day too many at the new prices. | Net energy billing credits are taken from the newest month back, not from the oldest. Older credits are left to expire. | On-peak use on Friday July 3, 2026 is billed at the off-peak price. | From Nov 1 every hour is read one hour late. On-peak is billed as 3 to 8 p.m., super off-peak as 11 p.m. to 5 a.m., and the last hour of Nov 30 is not billed. |
| What the tariff says | Sheet 2.1 item 1: service through June 30 is billed at the superseded prices. Order paragraph 3 says the same. | Sheet 8.2 item 3: the oldest credits are used first. Item 4: expired credits are not restored. Change request R5.1: no change to balances. | Sheet 2.1 item 7: NERC off-peak holidays only. July 4, 2026 is a Saturday, and NERC does not move it to Friday. | Sheet 2.1 item 6: hours are Eastern prevailing time. The meter clock is Eastern Standard all year. |
| Test bills that fail | 214 of 214 bills that span July 1 (T0001 to T0150, T0231 to T0270, T0301 to T0324) | 27 of 32. The other 5 used every credit they had, so the order did not matter. Bill amounts are right on this point; only the balances are wrong. | 48 of 48 July time-of-use bills | 48 of 48 November time-of-use bills. January is right: 48 of 48. |
| How sure we are | Charging June 30 at the new price recreates all 214 bills, every charge line, to the cent. | Using newest first recreates all 32 balances exactly. 26.1 had all 32 right. | Treating July 3 as a holiday recreates all 48 bills' on-peak, off-peak and super off-peak kWh exactly. | Holding the clock at summer time through Nov 30 recreates all 48 bills' kWh exactly. The run log shows 720 hours per meter; November has 721. |
| Likely cause | Build .114 stores the start date as midnight UTC, which is 8 p.m. on June 30 in Maine. Run log: "active from 2026-07-01T00:00:00Z". | The credit lookup was rewritten for speed in build .116 (PERF-2207), which is not in CR-48817. The notes say "No change to bills". | Holiday table was loaded from the corporate calendar. Dec 24 and Dec 31, 2027 are wrong for the same reason. | The clock offset appears to be picked once, at the start of the month, and held. March will go wrong too, when clocks go forward mid-month. |
| Who it touches | All Rate A, S and M customers, once, on the July bill: 681,540 | Up to 14,860 net energy billing customers, every month | 3,412 pre-enrolled time-of-use customers, in July 2026 | 3,412 pre-enrolled time-of-use customers, each November and March |
| Rough money | About \$280,000 overcharged in total. About 30 cents a home, 50 cents a small business, \$7 a Rate M customer. | About \$11 a customer for each month-end in summer, about \$160,000 a month if typical of all. Cannot be put back once expired. | About \$1 a customer undercharged, \$3,300 in total | About \$2 a customer undercharged, \$6,900 for November |
| Severity | Blocks release | Blocks release | Blocks Rate RTU only | Blocks Rate RTU only |
| Fix | Start the prices at the beginning of July 1 Eastern time (or go back to plain dates). | Use credits oldest month first, or take the rewrite out. If it is taken out, the nightly run goes back to about 4h 50m. | Load the NERC holidays. Remove July 3, 2026, Dec 24, 2027 and Dec 31, 2027. | Work out the clock offset hour by hour. |
| Module, days, who | RATE-DATE, 3 working days, Caleb Ivanova | NEB-BANK, 4 working days, Caleb Ivanova | Reference tables, 1 working day, Rates configuration. No build. | TIME-LIB, 6 working days, Caleb Ivanova. Shared with the meter data interface. |
| Can we work around it? | No. About 34,000 bills go out a day and the exceptions desk can fix 900. | No. Balances would have to be put right before each month-end job, which cannot be reversed. | Yes: leave Rate RTU switched off. | Yes: leave Rate RTU switched off. |
| Check after the fix | All 214 span bills match to the cent, including the assistance split. | All 32 balances match month by month, plus new cases with credits about to expire and the month-end job run. | All 48 July bills match. | All 48 November bills match at 721 hours, plus a March case at 743 hours. |

**Sheet: Customers and money**

| How many customers each fault touches, and roughly how much |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue = release calendar and customer counts file. Estimates, to be read to one or two figures. |   |   |   |   |   |   |   |   |
| 1. What one month at the new prices adds to an average bill |   |   |   |   |   |   |   |   |
|   | Rate A | Rate S | Rate M |   |   |   |   |   |
| Average kWh a month | 562 | 1180 | 27000 |   |   |   |   |   |
| Average kW | 0 | 0 | 84 |   |   |   |   |   |
| Added to an average monthly bill \$ | 9.0525 | 14.4907 | 215.895 |   |   |   |   |   |
| Before the assistance credit, net energy credits and the Rate M floor, which all move the figure a little. |   |   |   |   |   |   |   |   |
| 2. Fault F1 (June 30 at new prices) by read cycle, and what is lost if the new prices miss the June 20-21 window |   |   |   |   |   |   |   |   |
| Read cycle | June read | July read | Days in bill | Rate A customers | Rate S customers | Rate M customers | F1: one day too many \$ | If July 18-19: not billed \$ |
| 1 | 2026-06-01 | 2026-07-01 | 30 | 30508 | 3822 | 647 | 15708 | 15708 |
| 2 | 2026-06-02 | 2026-07-02 | 30 | 31557 | 3178 | 544 | 14972.3 | 29944.5 |
| 3 | 2026-06-03 | 2026-07-06 | 33 | 32029 | 3855 | 555 | 14109.9 | 84659.3 |
| 4 | 2026-06-04 | 2026-07-07 | 33 | 33329 | 3156 | 521 | 13937.1 | 97559.8 |
| 5 | 2026-06-05 | 2026-07-08 | 33 | 31541 | 3665 | 517 | 13644 | 109152 |
| 6 | 2026-06-08 | 2026-07-09 | 31 | 33151 | 3143 | 503 | 14652.9 | 131876 |
| 7 | 2026-06-09 | 2026-07-10 | 31 | 25266 | 3011 | 544 | 12574.2 | 125742 |
| 8 | 2026-06-10 | 2026-07-13 | 33 | 29120 | 3934 | 597 | 13621.3 | 177078 |
| 9 | 2026-06-11 | 2026-07-14 | 33 | 33337 | 3231 | 492 | 13782.5 | 192955 |
| 10 | 2026-06-12 | 2026-07-15 | 33 | 30738 | 3238 | 610 | 13844.6 | 207669 |
| 11 | 2026-06-15 | 2026-07-16 | 31 | 32962 | 4052 | 551 | 15356.9 | 245710 |
| 12 | 2026-06-16 | 2026-07-17 | 31 | 26009 | 3935 | 546 | 13237 | 225028 |
| 13 | 2026-06-17 | 2026-07-20 | 33 | 29150 | 3316 | 634 | 13600.3 | 0 |
| 14 | 2026-06-18 | 2026-07-21 | 33 | 27186 | 4030 | 575 | 12989 | 0 |
| 15 | 2026-06-22 | 2026-07-22 | 30 | 29809 | 3582 | 547 | 14661.5 | 0 |
| 16 | 2026-06-23 | 2026-07-23 | 30 | 30076 | 3729 | 575 | 15014.6 | 0 |
| 17 | 2026-06-24 | 2026-07-24 | 30 | 25125 | 3226 | 614 | 13558.4 | 0 |
| 18 | 2026-06-25 | 2026-07-27 | 32 | 26923 | 4008 | 502 | 12818.1 | 0 |
| 19 | 2026-06-26 | 2026-07-28 | 32 | 27477 | 3742 | 661 | 13927.1 | 0 |
| 20 | 2026-06-29 | 2026-07-29 | 30 | 33107 | 4047 | 505 | 15579.1 | 0 |
| All |   |   |   | 598400 | 71900 | 11240 | 281589 | 1,643,081.25 |
| All customers on A, S and M | 681540 |   |   |   |   |   |   |   |
| F1 per customer, average | Rate A | Rate S | Rate M | From the deck: A | From the deck: S | From the deck: M |   |   |
| \$ overcharged on the July bill | 0.2868 | 0.4593 | 6.8437 | 0.2791 | 0.4575 | 7.9652 |   |   |
| Last column above: 12 read cycles (July 1 to 17) would go out on 26.1 at the old prices. The Order (paragraph 5) does not let us recover that later. It leaves out anything saved by holding bills up to 5 working days. |   |   |   |   |   |   |   |   |
| 3. Fault F2 (credits used in the wrong order) |   |   |   |   |   |   |   |   |
| Net energy billing customers | 14860 |   |   |   |   |   |   |   |
| August 2025 credits wrongly left after an August bill, average kWh (16 NEB-FULL test bills) | 80.75 |   |   |   |   |   |   |   |
| Value of a kWh credit on Rate A \$ | 0.1345 |   |   |   |   |   |   |   |
| Lost per customer at one month-end \$ | 10.8579 |   |   |   |   |   |   |   |
| All net energy billing customers, one month-end \$ | 161348 |   |   |   |   |   |   |   |
| Assumes the 16 test accounts are typical. All of their August 2025 credits would have been used in time under the tariff. Winter months earn fewer credits, so losses then are smaller. With a June 20-21 install the first losses would come in the June 30 month-end job (cycles 15 to 20 only), then in … |   |   |   |   |   |   |   |   |
| 4. Faults F3 and F4 (Rate RTU) |   |   |   |   |   |   |   |   |
|   | Average error on a test bill \$ | Pre-enrolled customers | All customers \$ |   |   |   |   |   |
| F3: July 2026 bill | -0.9667 | 3412 | -3298.27 |   |   |   |   |   |
| F4: November 2026 bill | -2.0217 | 3412 | -6897.93 |   |   |   |   |   |
| Both are undercharges. The test accounts are a planned mix of electric vehicles, heat pumps and neither, so the real average may differ. |   |   |   |   |   |   |   |   |
| 5. What waiting a month costs Rate RTU customers |   |   |   |   |   |   |   |   |
|   | Average Rate RTU bill, correct \$ | Same use on Rate A, new prices \$ | Saved on RTU \$ | 3,412 customers \$ |   |   |   |   |
| July 2026 | 117.604 | 135.701 | 18.0966 | 61745.6 |   |   |   |   |
| All 48 test accounts would pay less on Rate RTU in July than on Rate A. |   |   |   |   |   |   |   |   |
| 6. Rate M floor: not a fault, but not proven. Customers it would touch |   |   |   |   |   |   |   |   |
| Share of prior 11-month peak | July 2025 | October 2025 | January 2026 | Middle of band | Added, as share of peak |   |   |   |
| under 40% | 212 | 388 | 871 | 0.3 | 0.3 |   |   |   |
| 40% to under 60% | 662 | 905 | 1439 | 0.5 | 0.1 |   |   |   |
| Customers under 60% | 874 | 1293 | 2310 |   |   |   |   |   |
| Prior peak assumed, kW | 97 | 97 | 97 |   |   |   |   |   |
| Added by the floor, \$ a month | 168966 | 269330 | 527465 |   |   |   |   |   |
| Very rough. 97 kW is the average 84 kW divided by the average share of peak in July 2025 (about 87%, taking the middle of each band). Seasonal customers may be smaller or larger than average. |   |   |   |   |   |   |   |   |

**Sheet: Auto-compare**

| Why these results differ from the auto-compare report |   |   |   |   |   |
|---|---|---|---|---|---|
| The auto-compare reported 455 pass and 43 fail. Checked against the final tariff, it is 174 pass and 324 fail. Its report cannot be used for sign-off. |   |   |   |   |   |
|   | It said PASS | It said FAIL | All |   |   |
| Correct against the tariff | 148 | 26 | 174 |   |   |
| Wrong against the tariff | 307 | 17 | 324 |   |   |
| All | 455 | 43 | 498 |   |   |
| Where the two part company |   |   |   |   |   |
| Test bills | Bills | It said PASS | It said FAIL | Really wrong | Why |
| Bills that span July 1, Rates A and S | 190 | 186 | 4 | 190 | It allowed 25 cents or half a percent. The one-day error is about a third of a percent, so it slipped under, 186 times out of 190. |
| Bills that span July 1, Rate M | 24 | 11 | 13 | 24 | Expected amounts used the proposed \$13.97 demand price, not the approved \$13.42. It failed many of these bills for the wrong reason, and the one-day error was hidden inside. |
| Rate M, wholly at new prices | 20 | 0 | 20 | 0 | False alarms. Same \$13.97 price. The calculator also has no floor in it at all, so it could not test the Rate M change. |
| Short and long bills | 6 | 0 | 6 | 0 | False alarms. It charged one full month on every bill. The tariff charges days / 30 outside 26 to 35 days, and 26.2 does that correctly. |
| Net energy billing, wholly at new prices | 16 | 16 | 0 | 14 | It looked only at the bill total. The balances carried forward were never compared. |
| Time-of-use, July and November | 96 | 96 | 0 | 96 | It took the on-peak and off-peak kWh from the CBS bill it was checking, then priced them. It could only confirm the multiplication. |
| The other bills (new-price bills on A and S, assistance, January time-of-use, lighting) agree in both checks. |   |   |   |   |   |
| How my expected amounts were checked: the same calculation, with the old prices for every day, gives exactly what 26.1 billed on all 354 Rate A, S, M and lighting bills, and all 32 credit balances. So the method matches a build we already trust, and the differences come from 26.2. |   |   |   |   |   |
| Before the next cycle the calculator needs: prices from the May 1 filing, the Rate M floor, the 26-to-35-day rule, its own on-peak and off-peak kWh from the meter data, a check on credit balances, and no tolerance. This workbook can stand in until then. |   |   |   |   |   |

… (2 more sheets in the original file: Gaps and assumptions, Dates)
