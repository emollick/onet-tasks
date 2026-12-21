# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DC-32\_reliability\_memo.docx

[Open the file](output/DC-32_reliability_memo.docx) · Word document, 38 KB

**To:** Karen Rogers, Operations

**From:** Samir Miller

**Date:** December 12, 2026

**Subject:** DC-32 reliability statement for Sabine: sign for 320,000 cycles, not 1,000,000

##### Answers

B10 life is the number of door cycles by which 1 cylinder in 10 has failed for a reason that is ours. Sabine wants a figure we are 90% sure the true B10 life will beat.

1.  **B10 life in the field.** Rev C: about 610,000 cycles, and 90% sure of at least 556,000. Rev D: too new for a firm figure. Our best estimate is between 475,000 and 640,000, and we are 90% sure of at least 320,000.

2.  **Has rev D fixed the rod seal wear?** We cannot say that yet. Having no seal returns is encouraging, but the cylinders have not run long enough to prove it.

3.  **Can Miguel sign for 1,000,000?** No. The highest figure he can sign for rev D is **320,000 cycles**. The earliest our field data could support 1,000,000 is **February 2029**, and only if rev D has no more failures of any kind.

4.  **Warranty failures back in 2027:** plan on **18**, 8 rev C and 10 rev D. The quarters are in the table below.

##### Why 320,000 and not 1,000,000

Five rev D cylinders have failed on buses, out of 178 we can track. None was the rod seal. All five were assembly faults: O-rings at the end cap, rear cap or cushion needle, and a loose piston nut. Sabine counts every failure that starts in the cylinder, so these five hold the figure down.

At rev C’s rate we would have expected one or two assembly failures by now. There is about a 4% chance that a gap this big is luck. Michael and Keoni should see the five teardowns, which are in the workbook.

The date depends on these failures stopping. At today’s rate rev D would have about 14 more by February 2029. In that case waiting does not help, because rev D’s true B10 life would itself be under 1,000,000.

**What the signature commits us to.** If life on the buses proves lower than the figure signed, we pay for replacement cylinders and the labor to fit them, for everything shipped under the agreement. We must also tell Sabine within 10 working days if new data would lower the figure. The margin is thin: one more rev D failure now would bring it to about 290,000. If Miguel wants room for that, he could sign for 290,000.

##### What we can tell Sabine about the rod seal

If rev D wore exactly like rev C, we would expect only one or two seal returns by now, and there is about a 1 in 4 chance we would have seen none. Michael’s bench test was run and worked out correctly, but the bench is clean and dusty routes are not. Rev C lasted about twice as long on the bench as it does on buses. Ten rev C cylinders would also have had a 1 in 3 chance of passing the same test clean.

I suggest this wording: “We have had no rod seal wear returns on rev D to date. It is too early to say the wear is fixed.” If there are still none by May 2027, we can say rev D is better than rev C.

##### Warranty returns to stock for in 2027

| **Received at our dock** | **Jan–Mar** | **Apr–Jun** | **Jul–Sep** | **Oct–Dec** | **2027** |
|--------------------------|-------------|-------------|-------------|-------------|----------|
| Rev C                    | 3           | 2           | 2           | 1           | **8**    |
| Rev D                    | 2           | 3           | 3           | 2           | **10**   |
| **Total**                | **5**       | **5**       | **5**       | **3**       | **18**   |

These are averages. For Debra to be 90% sure of not running short over the year, she should hold **24**. The rev D line assumes the new seal wears like the old one, because we have not shown otherwise. If it never wears, rev D drops to 5 and the total to 13. One or two more failures are likely to arrive this December. Returns that test good or were damaged are extra, about 5 a year at the past rate.

##### Mustang Draw University is not in these numbers

It has 92 of the cylinders, its doors are busy, and it has never sent one back. It has bought 70 seal kits from us since 2022, starting while its first buses were still under warranty. Its shop appears to be resealing cylinders itself, which also ends their coverage. Counting them as trouble-free would have raised the rev D figure to about 430,000, and that would be wrong.

##### What I need from you before Friday

- **The resubmission date.** I put December 17, 2027 on the form, in time for the 2028 agreement, and stated that 1,000,000 cannot be supported before February 2029. By December 2027 the figure should be about 640,000 if there are no more failures, or 410,000 if they continue at today’s rate. Change the date if you want another one.

- **Miguel’s last name and title, and my title and the date.** These are in brackets on the form.

- **A call to Mustang Draw’s shop.** If any of those kits went into rev D cylinders, that could be rod seal wear we have not heard about, and it could change answers 2 and 3.

## DC-32\_reliability\_workbook.xlsx

[Open the file](output/DC-32_reliability_workbook.xlsx) · Excel workbook, 679 KB

**Sheet: Answers**

| DC-32 field reliability: answers and where each number comes from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Field data through November 30, 2026. Every figure below is linked to the sheet named beside it. |   |   |   |   |   |   |
| Question | Answer | Figure | Where |   |   |   |
| 1. B10 life in the field |   |   |   |   |   |   |
| Rev C | Best estimate, cycles | 611873 | RevC\_life L11 |   |   |   |
|   | Lower 90% limit, cycles | 556247 | RevC\_life L13 |   |   |   |
|   | Cross-check: cycles at which 10% had actually failed | 634668 | RevC\_life L22 |   |   |   |
| Rev D | Best estimate if the new seal wears like rev C, cycles (soft) | 474687 | RevD\_life M38 |   |   |   |
|   | Best estimate if the new seal never wears, cycles (soft) | 639145 | RevD\_life M37 |   |   |   |
|   | Lower 90% limit, cycles | 324149 | RevD\_life M21 |   |   |   |
| 2. Is the rod seal wear fixed? |   |   |   |   |   |   |
| Not shown yet | Seal returns on rev D | 0 | RevD\_life M43 |   |   |   |
|   | Seal returns we would expect by now if nothing had improved | 1.4713 | RevD\_life M42 |   |   |   |
|   | Chance of seeing none anyway | 0.2296 | RevD\_life M44 |   |   |   |
|   | First date zero seal returns would show rev D is better than rev C | 2027-05-01 | RevD\_1M\_date P27 |   |   |   |
|   | Rev C field life as a share of its bench life | 0.4891 | Bench\_vs\_field C9 |   |   |   |
| 3. What can Miguel sign? |   |   |   |   |   |   |
| Not 1,000,000 | Highest figure he can sign for rev D, cycles | 320000 | RevD\_life M23 |   |   |   |
|   | Earliest date field data could support 1,000,000 (no more failures of any kind) | 2029-02-01 | RevD\_1M\_date P23 |   |   |   |
|   | Failures rev D would have by then at today's rate (5 so far) | 19.4785 | RevD\_1M\_date row 16 |   |   |   |
|   | Figure to expect in December 2027 if there are no more failures | 642198 | RevD\_1M\_date P30 |   |   |   |
|   | The same if assembly failures continue at today's rate | 409982 | RevD\_1M\_date P32 |   |   |   |
| 4. Valid warranty failures back in 2027 |   |   |   |   |   |   |
|   | Received at our dock | Jan to Mar | Apr to Jun | Jul to Sep | Oct to Dec | 2027 |
|   | Rev C, expected | 2.8312 | 2.6716 | 1.8726 | 0.6084 | 7.9838 |
|   | Rev D, expected (planning case) | 2.3548 | 2.5913 | 2.7198 | 2.5985 | 10.2644 |
|   | Total, expected | 5.186 | 5.2629 | 4.5924 | 3.2068 | 18.2482 |
|   | Rev D if the new seal never wears | 1.4084 | 1.3762 | 1.3025 | 1.1686 | 5.2557 |
|   | Whole cylinders: rev C | 3 | 2 | 2 | 1 | 8 |
|   | Whole cylinders: rev D | 2 | 3 | 3 | 2 | 10 |
|   | Whole cylinders: total | 5 | 5 | 5 | 3 | 18 |
|   | Hold this many to be 90% sure of not running short |   |   |   |   | 24 |

**Sheet: Method**

| Method, rules and assumptions |   |
|---|---|
| Rules applied to the data |   |
| Revision | Set by lot number, not serial or date. Lot 2442 and later is rev D, except lots 2444 and 2447, which ECN-0412 says were built with rev C seals. |
| Cycles | One door count = one open-and-close = one cycle. The count belongs to the door, so each cylinder gets the count when it came off less the count when it went on. Door controllers are taken to read zero on the in-service date; first readings agree with that. |
| Replaced controllers | 15 doors went back to zero. The missing month is filled at that door's own rate and later counts are added on (Counter\_resets). |
| Blank tags | 12 returns had no count written on the tag. Cycles were read between the monthly counts either side. On the 57 tags that have a count, that method agrees to within 1,500 cycles. |
| End of coverage | We only see failures for 36 months from the bus in-service date. Every clock stops there. Counting later cycles as trouble-free would overstate life. |
| Returns still on the way | Returns can take 90 days. Rev C clocks stop at Sept 1, 2026. Rev D cycles in Sept, Oct and Nov get part credit, based on how quickly returns have arrived (Return\_lag). All five rev D failures are counted, including two from September. |
| What is a failure | SCW-SQ-110 section 3: anything starting in the cylinder that takes it off the bus, wear or assembly. Tested good, impact and wrong mounting are not failures, even where we gave goodwill credit (R2142, R2224, R2279). |
| Scrapped unseen | R2167 and R2221, both rev C, were scrapped before teardown. Counted as failures and grouped with wear. Leaving them out moves rev C B10 by under 2% (RevC\_life L39). |
| Mustang Draw | 92 cylinders listed but not used in any life figure or forecast. Its shop reseals its own (Mustang\_Draw). |
| Calculations |   |
| Rev C B10 | Weibull curve, maximum likelihood, all chargeable failures together. Lower limit by likelihood ratio. A direct count with no curve gives a close answer. |
| Rev D limit | Two causes, rev D cylinders only. Assembly failures: constant rate per cycle, 5 seen. Rod seal wear: Weibull shape 3.16 from rev C field data, none seen. Each has the exact 90% chi-square limit (2r+2 degrees of freedom), the same approach as LT-261, and the two are combined into one distribution … |
| Why not a plain Weibull fit on rev D | All five failures came before 160,000 cycles. A curve through them says nothing about seal wear, which would come later. |
| Forecast | Each cylinder in coverage runs forward at its door's last-12-month rate, month by month, until coverage ends. Door use has been steady to within about 3% a year. Placed in the month received using past delays. |
| Assumptions to check |   |
| Returns are complete | The five operators other than Mustang Draw send back every cylinder that fails in coverage. |
| Rev D seal in the forecast | Planned as if it wears like rev C. It has not been shown to be better. The low case is also given. |
| New buses | The 1,000,000 date assumes new buses keep going out at the pace of the last 24 months. |
| Colour code | Blue = typed input or a value solved outside Excel (a live check sits beside it). Black = formula or source data. Yellow = key result. |
| Sheets |   |
| Cylinders | One row for each of 623 cylinders: revision, cycles and how it was counted. |
| RMA\_review | Each return, its classification and cycles. |
| Counter\_resets / Return\_lag | The two data repairs above. |
| RevC\_life / RevD\_life | Questions 1, 2 and 3. |
| RevD\_1M\_date | Question 3, the date. |
| Forecast\_2027 / Backtest | Question 4, and how the same rates match past years. |
| Mustang\_Draw / Bench\_vs\_field | Support for questions 1 and 2. |

**Sheet: Cylinders**

| Every DC-32 cylinder known to have been on a Sabine bus, through November 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 554 fitted by Sabine plus 69 fitted as warranty replacements = 623. One row each; a replacement sits directly under the cylinder it replaced. One door count = one open-and-close = one cycle. Rev C life uses column U; rev D life uses column T with part credit for recent months. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial no. | Lot (YYWW) | Rev (by lot) | Operator | Bus | Door | How it got on the bus | On bus from | Bus in service | Coverage ends | Off bus (returned) | RMA | Status | Cause | How I counted it | Why the clock stopped |
| 32-01188 | 2102 | C | Cross Timbers Dial-A-Ride | 3001 | FRONT | Fitted by Sabine | 2021-02-26 | 2021-02-26 | 2024-02-26 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01182 | 2053 | C | Cross Timbers Dial-A-Ride | 3002 | FRONT | Fitted by Sabine | 2021-03-02 | 2021-03-02 | 2024-03-02 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01181 | 2051 | C | Cross Timbers Dial-A-Ride | 3003 | FRONT | Fitted by Sabine | 2021-03-02 | 2021-03-02 | 2024-03-02 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01189 | 2102 | C | Cross Timbers Dial-A-Ride | 3004 | FRONT | Fitted by Sabine | 2021-03-04 | 2021-03-04 | 2024-03-04 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01183 | 2053 | C | Cross Timbers Dial-A-Ride | 3005 | FRONT | Fitted by Sabine | 2021-03-05 | 2021-03-05 | 2024-03-05 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01203 | 2109 | C | Mustang Draw University Shuttle | 3006 | FRONT | Fitted by Sabine | 2021-04-12 | 2021-04-12 | 2024-04-12 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01198 | 2109 | C | Mustang Draw University Shuttle | 3006 | REAR | Fitted by Sabine | 2021-04-12 | 2021-04-12 | 2024-04-12 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01190 | 2106 | C | Mustang Draw University Shuttle | 3007 | FRONT | Fitted by Sabine | 2021-04-16 | 2021-04-16 | 2024-04-16 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01192 | 2108 | C | Mustang Draw University Shuttle | 3007 | REAR | Fitted by Sabine | 2021-04-16 | 2021-04-16 | 2024-04-16 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01199 | 2109 | C | Mustang Draw University Shuttle | 3008 | FRONT | Fitted by Sabine | 2021-04-16 | 2021-04-16 | 2024-04-16 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01200 | 2109 | C | Mustang Draw University Shuttle | 3008 | REAR | Fitted by Sabine | 2021-04-16 | 2021-04-16 | 2024-04-16 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01196 | 2108 | C | Mustang Draw University Shuttle | 3009 | FRONT | Fitted by Sabine | 2021-04-18 | 2021-04-18 | 2024-04-18 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01195 | 2108 | C | Mustang Draw University Shuttle | 3009 | REAR | Fitted by Sabine | 2021-04-18 | 2021-04-18 | 2024-04-18 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01191 | 2108 | C | Mustang Draw University Shuttle | 3010 | FRONT | Fitted by Sabine | 2021-04-19 | 2021-04-19 | 2024-04-19 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01204 | 2109 | C | Mustang Draw University Shuttle | 3010 | REAR | Fitted by Sabine | 2021-04-19 | 2021-04-19 | 2024-04-19 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01197 | 2109 | C | Mustang Draw University Shuttle | 3011 | FRONT | Fitted by Sabine | 2021-04-19 | 2021-04-19 | 2024-04-19 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01213 | 2110 | C | Mustang Draw University Shuttle | 3011 | REAR | Fitted by Sabine | 2021-04-19 | 2021-04-19 | 2024-04-19 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01205 | 2110 | C | Mustang Draw University Shuttle | 3012 | FRONT | Fitted by Sabine | 2021-04-20 | 2021-04-20 | 2024-04-20 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01212 | 2111 | C | Mustang Draw University Shuttle | 3012 | REAR | Fitted by Sabine | 2021-04-20 | 2021-04-20 | 2024-04-20 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01211 | 2110 | C | Caddo Prairie Transit District | 3013 | FRONT | Fitted by Sabine | 2021-05-01 | 2021-05-01 | 2024-05-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01214 | 2111 | C | Caddo Prairie Transit District | 3013 | REAR | Fitted by Sabine | 2021-05-01 | 2021-05-01 | 2024-05-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01201 | 2109 | C | Caddo Prairie Transit District | 3014 | FRONT | Fitted by Sabine | 2021-05-04 | 2021-05-04 | 2024-05-04 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01217 | 2112 | C | Caddo Prairie Transit District | 3014 | REAR | Fitted by Sabine | 2021-05-04 | 2021-05-04 | 2024-05-04 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01215 | 2111 | C | Mustang Draw University Shuttle | 3015 | FRONT | Fitted by Sabine | 2021-05-11 | 2021-05-11 | 2024-05-11 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01202 | 2109 | C | Mustang Draw University Shuttle | 3015 | REAR | Fitted by Sabine | 2021-05-11 | 2021-05-11 | 2024-05-11 |   |   | In place, as far as we know |   | Not counted: operator reseals its own, failures not reported | Coverage ended (we do not see failures after this) |
| 32-01216 | 2112 | C | Post Oak Airport Parking | 3016 | FRONT | Fitted by Sabine | 2021-05-26 | 2021-05-26 | 2024-05-26 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01221 | 2114 | C | Post Oak Airport Parking | 3016 | REAR | Fitted by Sabine | 2021-05-26 | 2021-05-26 | 2024-05-26 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01220 | 2115 | C | Post Oak Airport Parking | 3017 | FRONT | Fitted by Sabine | 2021-05-30 | 2021-05-30 | 2024-05-30 | 2023-10-31 | R2153 | Returned | Rod seal wear | Failure | Removed: chargeable failure |
| 32-01506 | 2337 | C | Post Oak Airport Parking | 3017 | FRONT | Warranty replacement (R2153) | 2023-10-31 | 2021-05-30 | 2024-05-30 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01222 | 2117 | C | Post Oak Airport Parking | 3017 | REAR | Fitted by Sabine | 2021-05-30 | 2021-05-30 | 2024-05-30 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01219 | 2114 | C | Post Oak Airport Parking | 3018 | FRONT | Fitted by Sabine | 2021-06-01 | 2021-06-01 | 2024-06-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01218 | 2113 | C | Post Oak Airport Parking | 3018 | REAR | Fitted by Sabine | 2021-06-01 | 2021-06-01 | 2024-06-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01223 | 2118 | C | Kiamichi Resort Shuttle | 3019 | FRONT | Fitted by Sabine | 2021-06-16 | 2021-06-16 | 2024-06-16 | 2023-04-06 | R2118 | Returned | Rod seal wear | Failure | Removed: chargeable failure |
| 32-01440 | 2308 | C | Kiamichi Resort Shuttle | 3019 | FRONT | Warranty replacement (R2118) | 2023-04-06 | 2021-06-16 | 2024-06-16 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01232 | 2125 | C | Caddo Prairie Transit District | 3020 | FRONT | Fitted by Sabine | 2021-08-01 | 2021-08-01 | 2024-08-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01224 | 2122 | C | Caddo Prairie Transit District | 3020 | REAR | Fitted by Sabine | 2021-08-01 | 2021-08-01 | 2024-08-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01226 | 2122 | C | Caddo Prairie Transit District | 3021 | FRONT | Fitted by Sabine | 2021-08-03 | 2021-08-03 | 2024-08-03 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01227 | 2124 | C | Caddo Prairie Transit District | 3021 | REAR | Fitted by Sabine | 2021-08-03 | 2021-08-03 | 2024-08-03 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01234 | 2127 | C | Three Creeks Regional Transit | 3022 | FRONT | Fitted by Sabine | 2021-08-19 | 2021-08-19 | 2024-08-19 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01233 | 2126 | C | Three Creeks Regional Transit | 3022 | REAR | Fitted by Sabine | 2021-08-19 | 2021-08-19 | 2024-08-19 | 2023-06-12 | R2135 | Returned | No fault found | Good when removed | Removed: not a chargeable failure |
| 32-01453 | 2312 | C | Three Creeks Regional Transit | 3022 | REAR | Warranty replacement (R2135) | 2023-06-12 | 2021-08-19 | 2024-08-19 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01230 | 2125 | C | Three Creeks Regional Transit | 3023 | FRONT | Fitted by Sabine | 2021-08-19 | 2021-08-19 | 2024-08-19 | 2023-07-24 | R2142 | Returned | No fault found | Good when removed | Removed: not a chargeable failure |
| 32-01481 | 2319 | C | Three Creeks Regional Transit | 3023 | FRONT | Warranty replacement (R2142) | 2023-07-24 | 2021-08-19 | 2024-08-19 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01235 | 2127 | C | Three Creeks Regional Transit | 3023 | REAR | Fitted by Sabine | 2021-08-19 | 2021-08-19 | 2024-08-19 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01228 | 2125 | C | Three Creeks Regional Transit | 3024 | FRONT | Fitted by Sabine | 2021-08-20 | 2021-08-20 | 2024-08-20 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01231 | 2125 | C | Three Creeks Regional Transit | 3024 | REAR | Fitted by Sabine | 2021-08-20 | 2021-08-20 | 2024-08-20 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01239 | 2128 | C | Three Creeks Regional Transit | 3025 | FRONT | Fitted by Sabine | 2021-08-28 | 2021-08-28 | 2024-08-28 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01236 | 2128 | C | Three Creeks Regional Transit | 3025 | REAR | Fitted by Sabine | 2021-08-28 | 2021-08-28 | 2024-08-28 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01242 | 2128 | C | Three Creeks Regional Transit | 3026 | FRONT | Fitted by Sabine | 2021-08-29 | 2021-08-29 | 2024-08-29 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01229 | 2124 | C | Three Creeks Regional Transit | 3026 | REAR | Fitted by Sabine | 2021-08-29 | 2021-08-29 | 2024-08-29 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01237 | 2127 | C | Post Oak Airport Parking | 3027 | FRONT | Fitted by Sabine | 2021-09-01 | 2021-09-01 | 2024-09-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01247 | 2130 | C | Post Oak Airport Parking | 3027 | REAR | Fitted by Sabine | 2021-09-01 | 2021-09-01 | 2024-09-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01240 | 2128 | C | Post Oak Airport Parking | 3028 | FRONT | Fitted by Sabine | 2021-09-01 | 2021-09-01 | 2024-09-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01238 | 2127 | C | Post Oak Airport Parking | 3028 | REAR | Fitted by Sabine | 2021-09-01 | 2021-09-01 | 2024-09-01 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01246 | 2130 | C | Post Oak Airport Parking | 3029 | FRONT | Fitted by Sabine | 2021-09-09 | 2021-09-09 | 2024-09-09 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01241 | 2127 | C | Post Oak Airport Parking | 3029 | REAR | Fitted by Sabine | 2021-09-09 | 2021-09-09 | 2024-09-09 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |
| 32-01249 | 2130 | C | Post Oak Airport Parking | 3030 | FRONT | Fitted by Sabine | 2021-09-10 | 2021-09-10 | 2024-09-10 |   |   | In place, as far as we know |   | Good when clock stopped | Coverage ended (we do not see failures after this) |

… (567 more rows and more columns in the original file)

**Sheet: RMA\_review**

| All 69 warranty returns, read and classified against SCW-SQ-110 section 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Classified on the teardown finding, not on credit given. Goodwill credits are not failures. Returns scrapped before teardown are counted as failures because nothing shows otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RMA | Serial returned | Rev | Operator | Bus | Door | Complaint | Teardown findings (from log) | Removed from bus | Received | Days to dock | Our disposition | Count on tag (raw) | Chargeable? | Cause group | Door cycles at removal (resets repaired) |
| R2105 | 32-01334 | C | Three Creeks Regional Transit | 3066 | FRONT | DRIFT | Cushion needle O-ring rolled in its groove, leak at needle. Rod seal shows little wear. | 2022-05-27 | 2022-07-19 | 53 | Credit | 74769 | Chargeable | Assembly | 74769 |
| R2108 | 32-01274 | C | Post Oak Airport Parking | 3041 | FRONT | LEAK | Rod seal lip rounded over and glazed, grit in wiper. Leak 3.1 scfh. Tie rods at torque. | 2022-10-07 | 2022-12-02 | 56 | Credit | 398661 | Chargeable | Rod seal wear | 398661 |
| R2113 | 32-01298 | C | Cross Timbers Dial-A-Ride | 3044 | FRONT | SLOW | End cap O-ring left out of groove on one side, leak 2.4 scfh at cap. Rod seal good. | 2023-01-05 | 2023-01-27 | 22 | Credit |   | Chargeable | Assembly | 75717.6 |
| R2116 | 32-01268 | C | Post Oak Airport Parking | 3037 | FRONT | LEAK | Leaks past rod, 6.2 scfh. Seal lip worn through on one side, wiper gritty. Gland and end caps tight. | 2023-03-12 | 2023-04-11 | 30 | Credit | 716442 | Chargeable | Rod seal wear | 716442 |
| R2118 | 32-01223 | C | Kiamichi Resort Shuttle | 3019 | FRONT | SLOW | Gland end leak. Seal lip polished and thin all round, wiper packed with dust. O-ring OK. | 2023-04-06 | 2023-05-26 | 50 | Credit | 878110 | Chargeable | Rod seal wear | 878110 |
| R2121 | 32-01314 | C | Caddo Prairie Transit District | 3062 | FRONT | LEAK | Tie rod nuts #2 and #3 finger tight, leaks at tube to cap. Rod and piston seals good. | 2023-05-10 | 2023-06-02 | 23 | Credit | 274044 | Chargeable | Assembly | 274044 |
| R2124 | 32-01261 | C | Post Oak Airport Parking | 3036 | FRONT | LEAK | Rod seal worn to the backing, fine scratches along rod from dust. Everything else good. | 2023-03-16 | 2023-06-09 | 85 | Credit | 505640 | Chargeable | Rod seal wear | 505640 |
| R2125 | 32-01373 | C | Kiamichi Resort Shuttle | 3093 | FRONT | LEAK | 9.4 scfh at 100 psi, all past the rod. Lip worn, no cuts. Rod chrome dull on working stroke. | 2023-04-02 | 2023-06-09 | 68 | Credit | 372726 | Chargeable | Rod seal wear | 372726 |
| R2130 | 32-01444 | C | Post Oak Airport Parking | 3124 | FRONT | DRIFT | Gland O-ring pinched at assembly, cut about 1/8 in. Rod seal like new. Leak 8.1 scfh. | 2023-06-02 | 2023-07-03 | 31 | Credit | 31405 | Chargeable | Assembly | 31405 |
| R2134 | 32-01290 | C | Post Oak Airport Parking | 3042 | REAR | SLOW | Piston nut backed off, no threadlocker on threads. Piston loose on rod. Seals OK. | 2023-06-23 | 2023-07-12 | 19 | Credit | 566546 | Chargeable | Assembly | 566546 |
| R2135 | 32-01233 | C | Three Creeks Regional Transit | 3022 | REAR | SLOW | Runs fine on bench. 0.4 scfh. Suspect door valve or flow control on bus. | 2023-06-12 | 2023-07-13 | 31 | No credit | 252274 | Non-chargeable | No fault found | 252274 |
| R2136 | 32-01283 | C | Caddo Prairie Transit District | 3049 | REAR | NO CLOSE | Cap port cross-threaded and cracked, pipe fitting forced in at install. Cylinder itself good. | 2023-05-08 | 2023-08-02 | 86 | No credit | 211089 | Non-chargeable | Incorrect mounting | 211089 |
| R2137 | 32-01381 | C | Post Oak Airport Parking | 3041 | FRONT | DRIFT | Worn rod seal. Lip measures .031 in, new is .062. No other leak found. | 2023-07-07 | 2023-08-30 | 54 | Credit | 134521 | Chargeable | Rod seal wear | 732368 |
| R2138 | 32-01391 | C | Kiamichi Resort Shuttle | 3101 | FRONT | SLOW | Leak at rear cap. Nick in O-ring lines up with burr on tube end. Rod seal good. | 2023-06-21 | 2023-09-13 | 84 | Credit | 243689 | Chargeable | Assembly | 243689 |
| R2142 | 32-01230 | C | Three Creeks Regional Transit | 3023 | FRONT | SLOW | Tested twice, 0.1 scfh both times. Nothing wrong with cylinder. | 2023-07-24 | 2023-09-29 | 67 | Goodwill credit |   | Non-chargeable | No fault found | 504819 |
| R2145 | 32-01270 | C | Post Oak Airport Parking | 3042 | FRONT | SLOW | No fault found. 0.5 scfh, cushions adjust normally. | 2023-09-29 | 2023-10-26 | 27 | No credit | 868717 | Non-chargeable | No fault found | 868717 |
| R2146 | 32-01269 | C | Post Oak Airport Parking | 3039 | FRONT | SLOW | Rod seal lip worn flat, caliche dust packed behind wiper. Bore clean, O-rings good. Leak 5.2 scfh past rod. | 2023-09-28 | 2023-10-27 | 29 | Credit | 1029822 | Chargeable | Rod seal wear | 1029822 |
| R2149 | 32-01258 | C | Post Oak Airport Parking | 3038 | FRONT | SLOW | Rod seal lip gone about half way round. Caliche dust in gland. Piston seal still good. | 2023-10-11 | 2023-11-10 | 30 | Credit | 1079010 | Chargeable | Rod seal wear | 1079010 |
| R2153 | 32-01220 | C | Post Oak Airport Parking | 3017 | FRONT | LEAK | Rod seal lip worn flat, caliche dust packed behind wiper. Bore clean, O-rings good. Leak 4.6 scfh past rod. | 2023-10-31 | 2023-11-24 | 24 | Credit | 788533 | Chargeable | Rod seal wear | 788533 |
| R2157 | 32-01366 | C | Three Creeks Regional Transit | 3086 | FRONT | LEAK | Bench tested 0.3 scfh at 100 psi, full stroke, good speed. No fault found. | 2023-12-04 | 2024-01-12 | 39 | No credit | 352925 | Non-chargeable | No fault found | 352925 |
| R2162 | 32-01343 | C | Three Creeks Regional Transit | 3076 | FRONT | SLOW | No fault found. 0.4 scfh, cushions adjust normally. | 2023-10-31 | 2024-01-12 | 73 | No credit | 390656 | Non-chargeable | No fault found | 390656 |
| R2164 | 32-01375 | C | Kiamichi Resort Shuttle | 3090 | FRONT | DRIFT | Leaks past rod, 2.3 scfh. Seal lip worn through on one side, wiper gritty. Gland and end caps tight. | 2023-12-28 | 2024-02-09 | 43 | Credit | 634668 | Chargeable | Rod seal wear | 634668 |
| R2166 | 32-01378 | C | Kiamichi Resort Shuttle | 3094 | FRONT | SLOW | 2.0 scfh at 100 psi, all past the rod. Lip worn, no cuts. Rod chrome dull on working stroke. | 2023-12-30 | 2024-03-01 | 62 | Credit |   | Chargeable | Rod seal wear | 976070 |
| R2167 | 32-01251 | C | Three Creeks Regional Transit | 3034 | REAR | LEAK | Scrapped at the dock before teardown. | 2024-01-26 | 2024-03-13 | 47 | Credit | 306137 | Chargeable | Unknown (scrapped, no teardown) | 306137 |
| R2171 | 32-01365 | C | Three Creeks Regional Transit | 3086 | REAR | DRIFT | Rod seal lip rounded over and glazed, grit in wiper. Leak 5.0 scfh. Tie rods at torque. | 2024-06-24 | 2024-07-10 | 16 | Credit | 269505 | Chargeable | Rod seal wear | 269505 |
| R2172 | 32-01307 | C | Caddo Prairie Transit District | 3055 | FRONT | LEAK | Rod seal lip gone about half way round. Caliche dust in gland. Piston seal still good. | 2024-05-31 | 2024-07-12 | 42 | Credit | 587749 | Chargeable | Rod seal wear | 587749 |
| R2174 | 32-01272 | C | Caddo Prairie Transit District | 3050 | FRONT | LEAK | Rod seal worn to the backing, fine scratches along rod from dust. Everything else good. | 2024-04-27 | 2024-07-22 | 86 | Credit |   | Chargeable | Rod seal wear | 503663 |
| R2178 | 32-01348 | C | Post Oak Airport Parking | 3078 | FRONT | LEAK | Gland O-ring pinched at assembly, cut about 1/8 in. Rod seal like new. Leak 3.4 scfh. | 2024-06-23 | 2024-07-26 | 33 | Credit | 789785 | Chargeable | Assembly | 789785 |
| R2180 | 32-01252 | C | Three Creeks Regional Transit | 3035 | FRONT | DRIFT | Worn rod seal. Lip measures .028 in, new is .062. No other leak found. | 2024-06-13 | 2024-08-02 | 50 | Credit | 730917 | Chargeable | Rod seal wear | 730917 |
| R2181 | 32-01577 | C | Kiamichi Resort Shuttle | 3179 | FRONT | DAMAGE | Dent in tube stops piston at 4 in. Curb side impact. | 2024-07-13 | 2024-09-06 | 55 | No credit | 67410 | Non-chargeable | Impact | 67410 |
| R2183 | 32-01254 | C | Post Oak Airport Parking | 3037 | REAR | LEAK | Gland end leak. Seal lip polished and thin all round, wiper packed with road dust. O-ring OK. | 2024-08-12 | 2024-09-09 | 28 | Credit | 1392991 | Chargeable | Rod seal wear | 1392991 |
| R2184 | 32-01344 | C | Post Oak Airport Parking | 3082 | FRONT | LEAK | Rod seal lip gone about half way round. Caliche dust in gland. Piston seal still good. | 2024-09-05 | 2024-09-27 | 22 | Credit | 1078985 | Chargeable | Rod seal wear | 1078985 |
| R2188 | 32-01443 | C | Post Oak Airport Parking | 3123 | REAR | LEAK | Piston nut backed off, no threadlocker on threads. Piston loose on rod. Seals OK. | 2024-07-13 | 2024-10-07 | 86 | Credit | 458370 | Chargeable | Assembly | 458370 |
| R2190 | 32-01442 | C | Post Oak Airport Parking | 3121 | REAR | DRIFT | Rod seal lip rounded over and glazed, grit in wiper. Leak 5.3 scfh. Tie rods at torque. | 2024-09-28 | 2024-11-26 | 59 | Credit | 546053 | Chargeable | Rod seal wear | 546053 |
| R2192 | 32-01351 | C | Post Oak Airport Parking | 3078 | REAR | SLOW | Rod seal worn to the backing, fine scratches along rod from grit. Everything else good. | 2024-11-17 | 2024-12-24 | 37 | Credit | 866283 | Chargeable | Rod seal wear | 866283 |
| R2193 | 32-01301 | C | Caddo Prairie Transit District | 3059 | FRONT | SLOW | Worn rod seal. Lip measures .031 in, new is .062. No other leak found. | 2024-11-19 | 2024-12-31 | 42 | Credit |   | Chargeable | Rod seal wear | 590958 |
| R2195 | 32-01380 | C | Kiamichi Resort Shuttle | 3095 | FRONT | LEAK | Rod seal lip worn flat, caliche dust packed behind wiper. Bore clean, O-rings good. Leak 6.8 scfh past rod. | 2024-10-18 | 2025-01-10 | 84 | Credit | 862888 | Chargeable | Rod seal wear | 862888 |
| R2199 | 32-01437 | C | Kiamichi Resort Shuttle | 3093 | FRONT | LEAK | Leaks past rod, 2.6 scfh. Seal lip worn through on one side, wiper gritty. Gland and end caps tight. | 2024-12-11 | 2025-02-07 | 58 | Credit | 1319420 | Chargeable | Rod seal wear | 1319420 |
| R2201 | 32-01389 | C | Kiamichi Resort Shuttle | 3100 | FRONT | LEAK | Gland end leak. Seal lip polished and thin all round, wiper packed with grit. O-ring OK. | 2025-02-18 | 2025-04-04 | 45 | Credit | 1032843 | Chargeable | Rod seal wear | 1032843 |
| R2204 | 32-01640 | C | Kiamichi Resort Shuttle | 3219 | FRONT | DAMAGE | Rod eye torn out, door was pried open by fire dept per tag. Seals fine. | 2025-03-16 | 2025-04-16 | 31 | No credit | 262951 | Non-chargeable | Impact | 262951 |
| R2208 | 32-01358 | C | Post Oak Airport Parking | 3083 | FRONT | SLOW | 3.2 scfh at 100 psi, all past the rod. Lip worn, no cuts. Rod chrome dull on working stroke. | 2025-03-10 | 2025-04-25 | 46 | Credit | 614402 | Chargeable | Rod seal wear | 962839 |
| R2212 | 32-01374 | C | Kiamichi Resort Shuttle | 3089 | FRONT | LEAK | Gland end leak. Seal lip polished and thin all round, wiper packed with grit. O-ring OK. | 2025-04-24 | 2025-06-12 | 49 | Credit |   | Chargeable | Rod seal wear | 1,072,835.86 |
| R2215 | 32-01684 | D | Post Oak Airport Parking | 3231 | FRONT | SLOW | Cushion needle O-ring rolled in its groove, leak at needle. Rod seal shows little wear. | 2025-04-21 | 2025-06-16 | 56 | Credit | 159506 | Chargeable | Assembly | 159506 |
| R2219 | 32-01432 | C | Three Creeks Regional Transit | 3115 | FRONT | LEAK | Leaks past rod, 3.8 scfh. Seal lip worn through on one side, wiper gritty. Gland and end caps tight. | 2025-07-01 | 2025-08-19 | 49 | Credit | 590705 | Chargeable | Rod seal wear | 590705 |
| R2221 | 32-01392 | C | Kiamichi Resort Shuttle | 3103 | FRONT | LEAK | Scrapped at the dock before teardown. | 2025-07-29 | 2025-09-09 | 42 | Credit | 1391859 | Chargeable | Unknown (scrapped, no teardown) | 1391859 |
| R2224 | 32-01399 | C | Three Creeks Regional Transit | 3105 | FRONT | DAMAGE | Mounted with wrong bracket, rod side-loaded and bent. Not our bracket. Seal cut by the bend. | 2025-07-24 | 2025-09-12 | 50 | Goodwill credit | 523520 | Non-chargeable | Incorrect mounting | 523520 |
| R2225 | 32-01645 | C | Kiamichi Resort Shuttle | 3212 | FRONT | DRIFT | Tested twice, 0.5 scfh both times. Nothing wrong with cylinder. | 2025-07-28 | 2025-10-22 | 86 | No credit | 403358 | Non-chargeable | No fault found | 403358 |
| R2226 | 32-01470 | C | Kiamichi Resort Shuttle | 3101 | FRONT | LEAK | Rod seal worn to the backing, fine scratches along rod from grit. Everything else good. | 2025-08-10 | 2025-11-04 | 86 | Credit | 1100937 | Chargeable | Rod seal wear | 1100937 |
| R2229 | 32-01542 | C | Kiamichi Resort Shuttle | 3164 | FRONT | LEAK | Tie rod nuts #2 and #3 finger tight, leaks at tube to cap. Rod and piston seals good. | 2025-11-07 | 2025-12-10 | 33 | Credit | 713964 | Chargeable | Assembly | 713964 |
| R2234 | 32-01579 | C | Kiamichi Resort Shuttle | 3180 | FRONT | LEAK | 7.7 scfh at 100 psi, all past the rod. Lip worn, no cuts. Rod chrome dull on working stroke. | 2025-12-08 | 2026-01-02 | 25 | Credit | 838979 | Chargeable | Rod seal wear | 838979 |
| R2238 | 32-01806 | D | Cross Timbers Dial-A-Ride | 3275 | FRONT | LEAK | End cap O-ring left out of groove on one side, leak 7.4 scfh at cap. Rod seal good. | 2025-11-25 | 2026-01-06 | 42 | Credit |   | Chargeable | Assembly | 13067.8 |
| R2241 | 32-01633 | C | Post Oak Airport Parking | 3121 | REAR | LEAK | Tube crushed at midpoint, strike mark on outside. Seals fine. | 2025-12-10 | 2026-02-02 | 54 | No credit | 1005181 | Non-chargeable | Impact | 1005181 |
| R2242 | 32-01594 | C | Post Oak Airport Parking | 3188 | REAR | LEAK | Rod seal lip gone about half way round. Caliche dust in gland. Piston seal still good. | 2026-01-14 | 2026-02-16 | 33 | Credit | 559713 | Chargeable | Rod seal wear | 559713 |
| R2243 | 32-01609 | C | Kiamichi Resort Shuttle | 3203 | FRONT | SLOW | Rod seal lip rounded over and glazed, grit in wiper. Leak 2.8 scfh. Tie rods at torque. | 2026-02-16 | 2026-03-23 | 35 | Credit | 719004 | Chargeable | Rod seal wear | 719004 |
| R2244 | 32-01454 | C | Post Oak Airport Parking | 3123 | FRONT | LEAK | Rod seal lip worn flat, dust packed behind wiper. Bore clean, O-rings good. Leak 9.3 scfh past rod. | 2026-04-18 | 2026-05-08 | 20 | Credit | 1399441 | Chargeable | Rod seal wear | 1399441 |
| R2248 | 32-01846 | D | Post Oak Airport Parking | 3289 | FRONT | SLOW | Leak at rear cap. Nick in O-ring lines up with burr on tube end. Rod seal good. | 2026-04-25 | 2026-05-15 | 20 | Credit | 85799 | Chargeable | Assembly | 85799 |
| R2252 | 32-01608 | C | Post Oak Airport Parking | 3188 | FRONT | DRIFT | Worn rod seal. Lip measures .037 in, new is .062. No other leak found. | 2026-03-05 | 2026-05-29 | 85 | Credit | 587399 | Chargeable | Rod seal wear | 587399 |

… (12 more rows and more columns in the original file)

**Sheet: Counter\_resets**

| Door controllers that were replaced (count went back to zero) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 doors. The month of the change is filled in at that door's own daily rate (three readings either side). If the new count is already higher than that estimate, the new count is used. Later counts then have the add-back applied. |   |   |   |   |   |   |   |   |   |   |
| Bus | Door | Operator | Last reading before | Raw count | First reading after | Raw count after | Days between | Door's cycles per day | Cycles allowed for the gap | Add-back for all later counts |
| 3033 | FRONT | Three Creeks Regional Transit | 2026-01-31 | 745228 | 2026-02-28 | 1428 | 28 | 471.579 | 13204.2 | 757004 |
| 3041 | FRONT | Post Oak Airport Parking | 2023-02-27 | 576121 | 2023-03-31 | 17277 | 32 | 1218.86 | 39003.4 | 597847 |
| 3057 | FRONT | Cross Timbers Dial-A-Ride | 2023-03-31 | 80643 | 2023-04-30 | 1072 | 30 | 170.127 | 5103.81 | 84674.8 |
| 3059 | FRONT | Caddo Prairie Transit District | 2026-05-31 | 898131 | 2026-06-30 | 11696 | 30 | 554.533 | 16636 | 903071 |
| 3069 | FRONT | Caddo Prairie Transit District | 2024-08-31 | 455242 | 2024-09-30 | 444 | 30 | 490.848 | 14725.4 | 469523 |
| 3070 | FRONT | Caddo Prairie Transit District | 2026-06-29 | 925469 | 2026-07-30 | 5034 | 31 | 549.409 | 17031.7 | 937467 |
| 3073 | FRONT | Three Creeks Regional Transit | 2026-07-31 | 1019157 | 2026-08-29 | 8111 | 29 | 613.422 | 17789.2 | 1,028,835.24 |
| 3083 | FRONT | Post Oak Airport Parking | 2023-03-31 | 339797 | 2023-04-28 | 16770 | 28 | 907.5 | 25410 | 348437 |
| 3095 | FRONT | Kiamichi Resort Shuttle | 2025-06-30 | 1132083 | 2025-07-31 | 26032 | 31 | 1053.98 | 32673.5 | 1,138,724.47 |
| 3143 | FRONT | Three Creeks Regional Transit | 2025-02-28 | 293303 | 2025-03-31 | 17511 | 31 | 534.547 | 17511 | 293303 |
| 3167 | REAR | Caddo Prairie Transit District | 2024-12-30 | 101606 | 2025-01-31 | 11460 | 32 | 381.105 | 12195.4 | 102341 |
| 3168 | FRONT | Caddo Prairie Transit District | 2025-04-28 | 276576 | 2025-05-31 | 23814 | 33 | 702.38 | 23814 | 276576 |
| 3183 | REAR | Post Oak Airport Parking | 2026-03-31 | 508302 | 2026-04-30 | 9743 | 30 | 745.738 | 22372.1 | 520931 |
| 3243 | FRONT | Mustang Draw University Shuttle | 2025-07-31 | 191565 | 2025-08-31 | 35873 | 31 | 1320.48 | 40934.9 | 196627 |
| 3250 | REAR | Post Oak Airport Parking | 2025-10-31 | 113192 | 2025-11-30 | 20280 | 30 | 729.055 | 21871.7 | 114784 |

**Sheet: Return\_lag**

| How long returns take to reach our dock |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Days from removal to receipt for all 69 returns in the RMA log. The warranty allows 90 days; the longest so far is 86. A cylinder that failed after Sept 1, 2026 may still be on its way, so recent cycles get part credit. |   |   |   |   |   |   |   |   |
| RMA | Days to dock | Months (days / 30.42) | Whole months | Part month | Share of a month's removals received in: |   | Credit given to cycles run in: |   |
| R2105 | 53 | 1.7425 | 1 | 0.7425 | Same month | 0.0473 | September 2026 (61 to 90 days before) | 0.8749 |
| R2108 | 56 | 1.8411 | 1 | 0.8411 | Next month | 0.4754 | October 2026 (30 to 60 days before) | 0.5199 |
| R2113 | 22 | 0.7233 | 0 | 0.7233 | 2 months later | 0.3525 | November 2026 (1 to 29 days before) | 0.0465 |
| R2116 | 30 | 0.9863 | 0 | 0.9863 | 3 months later | 0.1248 | Read: 87% of failures in September would be in the log by now, so September cycles on a healthy-looking cylinder count 87%. |   |
| R2118 | 50 | 1.6438 | 1 | 0.6438 | Total | 1 |   |   |
| R2121 | 23 | 0.7562 | 0 | 0.7562 |   |   |   |   |
| R2124 | 85 | 2.7945 | 2 | 0.7945 |   |   |   |   |
| R2125 | 68 | 2.2356 | 2 | 0.2356 | Days before Nov 30 | Share of returns that take this long or less |   |   |
| R2130 | 31 | 1.0192 | 1 | 0.0192 | 1 | 0 |   |   |
| R2134 | 19 | 0.6247 | 0 | 0.6247 | 2 | 0 |   |   |
| R2135 | 31 | 1.0192 | 1 | 0.0192 | 3 | 0 |   |   |
| R2136 | 86 | 2.8274 | 2 | 0.8274 | 4 | 0 |   |   |
| R2137 | 54 | 1.7753 | 1 | 0.7753 | 5 | 0 |   |   |
| R2138 | 84 | 2.7616 | 2 | 0.7616 | 6 | 0 |   |   |
| R2142 | 67 | 2.2027 | 2 | 0.2027 | 7 | 0 |   |   |
| R2145 | 27 | 0.8877 | 0 | 0.8877 | 8 | 0 |   |   |
| R2146 | 29 | 0.9534 | 0 | 0.9534 | 9 | 0 |   |   |
| R2149 | 30 | 0.9863 | 0 | 0.9863 | 10 | 0 |   |   |
| R2153 | 24 | 0.789 | 0 | 0.789 | 11 | 0 |   |   |
| R2157 | 39 | 1.2822 | 1 | 0.2822 | 12 | 0 |   |   |
| R2162 | 73 | 2.4 | 2 | 0.4 | 13 | 0 |   |   |
| R2164 | 43 | 1.4137 | 1 | 0.4137 | 14 | 0 |   |   |
| R2166 | 62 | 2.0384 | 2 | 0.0384 | 15 | 0 |   |   |
| R2167 | 47 | 1.5452 | 1 | 0.5452 | 16 | 0.0145 |   |   |
| R2171 | 16 | 0.526 | 0 | 0.526 | 17 | 0.0145 |   |   |
| R2172 | 42 | 1.3808 | 1 | 0.3808 | 18 | 0.0145 |   |   |
| R2174 | 86 | 2.8274 | 2 | 0.8274 | 19 | 0.029 |   |   |
| R2178 | 33 | 1.0849 | 1 | 0.0849 | 20 | 0.058 |   |   |
| R2180 | 50 | 1.6438 | 1 | 0.6438 | 21 | 0.058 |   |   |
| R2181 | 55 | 1.8082 | 1 | 0.8082 | 22 | 0.1014 |   |   |
| R2183 | 28 | 0.9205 | 0 | 0.9205 | 23 | 0.1159 |   |   |
| R2184 | 22 | 0.7233 | 0 | 0.7233 | 24 | 0.1304 |   |   |
| R2188 | 86 | 2.8274 | 2 | 0.8274 | 25 | 0.1449 |   |   |
| R2190 | 59 | 1.9397 | 1 | 0.9397 | 26 | 0.1449 |   |   |
| R2192 | 37 | 1.2164 | 1 | 0.2164 | 27 | 0.1594 |   |   |
| R2193 | 42 | 1.3808 | 1 | 0.3808 | 28 | 0.1739 |   |   |
| R2195 | 84 | 2.7616 | 2 | 0.7616 | 29 | 0.1884 |   |   |
| R2199 | 58 | 1.9068 | 1 | 0.9068 | 30 | 0.2174 |   |   |
| R2201 | 45 | 1.4795 | 1 | 0.4795 | 31 | 0.2754 |   |   |
| R2204 | 31 | 1.0192 | 1 | 0.0192 | 32 | 0.2899 |   |   |
| R2208 | 46 | 1.5123 | 1 | 0.5123 | 33 | 0.3478 |   |   |
| R2212 | 49 | 1.611 | 1 | 0.611 | 34 | 0.3478 |   |   |
| R2215 | 56 | 1.8411 | 1 | 0.8411 | 35 | 0.3768 |   |   |
| R2219 | 49 | 1.611 | 1 | 0.611 | 36 | 0.3768 |   |   |
| R2221 | 42 | 1.3808 | 1 | 0.3808 | 37 | 0.3913 |   |   |
| R2224 | 50 | 1.6438 | 1 | 0.6438 | 38 | 0.3913 |   |   |
| R2225 | 86 | 2.8274 | 2 | 0.8274 | 39 | 0.4058 |   |   |
| R2226 | 86 | 2.8274 | 2 | 0.8274 | 40 | 0.4058 |   |   |
| R2229 | 33 | 1.0849 | 1 | 0.0849 | 41 | 0.4058 |   |   |
| R2234 | 25 | 0.8219 | 0 | 0.8219 | 42 | 0.4638 |   |   |
| R2238 | 42 | 1.3808 | 1 | 0.3808 | 43 | 0.4928 |   |   |
| R2241 | 54 | 1.7753 | 1 | 0.7753 | 44 | 0.4928 |   |   |
| R2242 | 33 | 1.0849 | 1 | 0.0849 | 45 | 0.5217 |   |   |
| R2243 | 35 | 1.1507 | 1 | 0.1507 | 46 | 0.5507 |   |   |
| R2244 | 20 | 0.6575 | 0 | 0.6575 | 47 | 0.5652 |   |   |
| R2248 | 20 | 0.6575 | 0 | 0.6575 | 48 | 0.5652 |   |   |
| R2252 | 85 | 2.7945 | 2 | 0.7945 | 49 | 0.5942 |   |   |

… (41 more rows in the original file)

**Sheet: RevC\_life**

| Rev C: B10 life in the field |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 353 cylinders at the five operators that return failures, cycles in coverage through Sept 1, 2026. Sorted by cycles. Weibull fitted by maximum likelihood; cylinders that had not failed count as still good at their last known cycles. |   |   |   |   |   |   |   |   |   |   |
| Serial no. | Cycles | Failed? (1 = yes) | Assembly? (1 = yes) | Wear or unknown? (1 = yes) | Cylinders still running at this point | Share failed by this point, counted directly | t (millions) | ln t | All chargeable failures together |   |
| 32-01670 | 5595 | 0 | 0 | 0 | 353 | 0 | 0.0056 | -5.1859 | Cylinders | 353 |
| 32-01675 | 8907.16 | 0 | 0 | 0 | 352 | 0 | 0.0089 | -4.7209 | Failures | 49 |
| 32-01444 | 31405 | 1 | 1 | 0 | 351 | 0.0028 | 0.0314 | -3.4608 | Total cycles, millions | 201.499 |
| 32-01577 | 67410 | 0 | 0 | 0 | 350 | 0.0028 | 0.0674 | -2.697 | Weibull shape (solved) | 2.4035 |
| 32-01334 | 74769 | 1 | 1 | 0 | 349 | 0.0057 | 0.0748 | -2.5934 | Check: should be zero | 0 |
| 32-01298 | 75717.6 | 1 | 1 | 0 | 348 | 0.0086 | 0.0757 | -2.5807 | Characteristic life, cycles | 1,560,579.65 |
| 32-01546 | 94252.3 | 0 | 0 | 0 | 347 | 0.0086 | 0.0943 | -2.3618 | B10 life, best estimate, cycles | 611873 |
| 32-01510 | 95429.6 | 0 | 0 | 0 | 346 | 0.0086 | 0.0954 | -2.3494 | Log likelihood at best fit | -94.8009 |
| 32-01606 | 108090 | 0 | 0 | 0 | 345 | 0.0086 | 0.1081 | -2.2248 | B10 life, lower 90% limit (solved) | 556247 |
| 32-01671 | 108723 | 0 | 0 | 0 | 344 | 0.0086 | 0.1087 | -2.219 | Shape at that limit (solved) | 2.2119 |
| 32-01583 | 110652 | 0 | 0 | 0 | 343 | 0.0086 | 0.1107 | -2.2014 | Characteristic life at that limit | 1,538,576.19 |
| 32-01544 | 112243 | 0 | 0 | 0 | 342 | 0.0086 | 0.1122 | -2.1871 | Log likelihood at that limit | -95.6221 |
| 32-01547 | 118778 | 0 | 0 | 0 | 341 | 0.0086 | 0.1188 | -2.1305 | Check: 2 x difference | 1.6423 |
| 32-01396 | 121971 | 0 | 0 | 0 | 340 | 0.0086 | 0.122 | -2.104 | Should equal (chi-square, one-sided 90%) | 1.6424 |
| 32-01189 | 160962 | 0 | 0 | 0 | 339 | 0.0086 | 0.161 | -1.8266 |   |   |
| 32-01628 | 161079 | 0 | 0 | 0 | 338 | 0.0086 | 0.1611 | -1.8259 |   |   |
| 32-01453 | 164668 | 0 | 0 | 0 | 337 | 0.0086 | 0.1647 | -1.8038 | Direct count, no curve fitted |   |
| 32-01379 | 165387 | 0 | 0 | 0 | 336 | 0.0086 | 0.1654 | -1.7995 | Cycles at which 10% had failed | 634668 |
| 32-01300 | 180496 | 0 | 0 | 0 | 335 | 0.0086 | 0.1805 | -1.712 | Cylinders still running there | 123 |
| 32-01490 | 182404 | 0 | 0 | 0 | 334 | 0.0086 | 0.1824 | -1.7015 |   |   |
| 32-01302 | 183004 | 0 | 0 | 0 | 333 | 0.0086 | 0.183 | -1.6982 | Split by cause (used for the forecast and for rev D) |   |
| 32-01282 | 187902 | 0 | 0 | 0 | 332 | 0.0086 | 0.1879 | -1.6718 | Rod seal wear, incl. 2 scrapped unseen | 39 |
| 32-01484 | 188028 | 0 | 0 | 0 | 331 | 0.0086 | 0.188 | -1.6712 | Wear shape (solved) | 3.1596 |
| 32-01506 | 192924 | 0 | 0 | 0 | 330 | 0.0086 | 0.1929 | -1.6455 | Check: should be zero | 0 |
| 32-01474 | 201901 | 0 | 0 | 0 | 329 | 0.0086 | 0.2019 | -1.6 | Wear characteristic life, cycles | 1,486,992.87 |
| 32-01439 | 209686 | 0 | 0 | 0 | 328 | 0.0086 | 0.2097 | -1.5621 | B10 on rod seal wear alone | 729447 |
| 32-01283 | 211089 | 0 | 0 | 0 | 327 | 0.0086 | 0.2111 | -1.5555 | Assembly failures | 10 |
| 32-01503 | 214387 | 0 | 0 | 0 | 326 | 0.0086 | 0.2144 | -1.54 | Assembly failures per million cycles | 0.0496 |
| 32-01585 | 216798 | 0 | 0 | 0 | 325 | 0.0086 | 0.2168 | -1.5288 | i.e. one per this many cycles | 20,149,883.73 |
| 32-01497 | 217946 | 0 | 0 | 0 | 324 | 0.0086 | 0.2179 | -1.5235 | B10 from the two causes combined (solved) | 649787 |
| 32-01280 | 218863 | 0 | 0 | 0 | 323 | 0.0086 | 0.2189 | -1.5193 | Check: should equal 0.10536 | 0.1054 |
| 32-01279 | 220502 | 0 | 0 | 0 | 322 | 0.0086 | 0.2205 | -1.5119 |   |   |
| 32-01631 | 223469 | 0 | 0 | 0 | 321 | 0.0086 | 0.2235 | -1.4985 | Blue figures were solved outside Excel and pasted. The check beside each one is live and proves it. |   |
| 32-01489 | 224015 | 0 | 0 | 0 | 320 | 0.0086 | 0.224 | -1.496 |   |   |
| 32-01182 | 224375 | 0 | 0 | 0 | 319 | 0.0086 | 0.2244 | -1.4944 | If the two scrapped returns were not failures, B10 would be (solved) | 621344 |
| 32-01438 | 225283 | 0 | 0 | 0 | 318 | 0.0086 | 0.2253 | -1.4904 |   |   |
| 32-01502 | 225428 | 0 | 0 | 0 | 317 | 0.0086 | 0.2254 | -1.4898 |   |   |
| 32-01419 | 226473 | 0 | 0 | 0 | 316 | 0.0086 | 0.2265 | -1.4851 |   |   |
| 32-01487 | 226781 | 0 | 0 | 0 | 315 | 0.0086 | 0.2268 | -1.4838 |   |   |
| 32-01499 | 227004 | 0 | 0 | 0 | 314 | 0.0086 | 0.227 | -1.4828 |   |   |
| 32-01619 | 229882 | 0 | 0 | 0 | 313 | 0.0086 | 0.2299 | -1.4702 |   |   |
| 32-01377 | 234368 | 0 | 0 | 0 | 312 | 0.0086 | 0.2344 | -1.4509 |   |   |
| 32-01600 | 235061 | 0 | 0 | 0 | 311 | 0.0086 | 0.2351 | -1.4479 |   |   |
| 32-01271 | 237711 | 0 | 0 | 0 | 310 | 0.0086 | 0.2377 | -1.4367 |   |   |
| 32-01598 | 238096 | 0 | 0 | 0 | 309 | 0.0086 | 0.2381 | -1.4351 |   |   |
| 32-01188 | 240773 | 0 | 0 | 0 | 308 | 0.0086 | 0.2408 | -1.4239 |   |   |
| 32-01391 | 243689 | 1 | 1 | 0 | 307 | 0.0118 | 0.2437 | -1.4119 |   |   |
| 32-01288 | 245369 | 0 | 0 | 0 | 306 | 0.0118 | 0.2454 | -1.405 |   |   |
| 32-01436 | 245849 | 0 | 0 | 0 | 305 | 0.0118 | 0.2458 | -1.403 |   |   |
| 32-01183 | 246227 | 0 | 0 | 0 | 304 | 0.0118 | 0.2462 | -1.4015 |   |   |
| 32-01552 | 247729 | 0 | 0 | 0 | 303 | 0.0118 | 0.2477 | -1.3954 |   |   |
| 32-01524 | 248444 | 0 | 0 | 0 | 302 | 0.0118 | 0.2484 | -1.3925 |   |   |
| 32-01514 | 249976 | 0 | 0 | 0 | 301 | 0.0118 | 0.25 | -1.3864 |   |   |
| 32-01568 | 250650 | 0 | 0 | 0 | 300 | 0.0118 | 0.2506 | -1.3837 |   |   |
| 32-01181 | 251736 | 0 | 0 | 0 | 299 | 0.0118 | 0.2517 | -1.3794 |   |   |
| 32-01233 | 252274 | 0 | 0 | 0 | 298 | 0.0118 | 0.2523 | -1.3772 |   |   |
| 32-01433 | 254174 | 0 | 0 | 0 | 297 | 0.0118 | 0.2542 | -1.3697 |   |   |

… (296 more rows in the original file)

**Sheet: RevD\_life**

| Rev D: what the field has demonstrated so far |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 178 cylinders at the five operators that return failures, cycles in coverage through Nov 30, 2026. Longest first. Sept to Nov cycles get part credit because returns are still arriving (sheet Return\_lag). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | How far the signable figure moves with other reasonable choices |   |   |
| Serial no. | Operator | Cycles by Sept 1 | By Oct 1 | By Nov 1 | By Nov 30 | Failed? (1 = yes) | Returned? (1 = yes) | Credited cycles, millions | Credited wear exposure, millions ^ shape | Credit for recent cycles |   | Grid for the check sums | Choice | Failures | Credited cycles, millions |
| 32-01698 | Post Oak Airport Parking | 892921 | 941604 | 988489 | 1032723 | 0 | 0 | 0.9619 | 0.8889 | September | 0.8749 | 0.001 | Used: all 5 failures, part credit for Sept to Nov | 5 | 30.3313 |
| 32-01689 | Post Oak Airport Parking | 837407 | 885140 | 932927 | 981307 | 0 | 0 | 0.9063 | 0.7368 | October | 0.5199 | 0.003 | Stop everything at Sept 1 (leaves out the 2 failures of Sept 4 and 9) | 3 | 26.4176 |
| 32-01677 | Kiamichi Resort Shuttle | 722135 | 763425 | 804617 | 841745 | 0 | 0 | 0.7814 | 0.4612 | November | 0.0465 | 0.005 | All 5 failures, no credit at all after Sept 1 | 5 | 26.4176 |
| 32-01685 | Post Oak Airport Parking | 705978 | 742152 | 780406 | 814008 | 0 | 0 | 0.7591 | 0.4205 |   |   | 0.007 | All 5 failures, full credit to Nov 30 | 5 | 34.6341 |
| 32-01704 | Post Oak Airport Parking | 700674 | 732914 | 766641 | 795499 | 0 | 0 | 0.7478 | 0.4007 | Rev D field record |   | 0.009 | Add bench test LT-261, cut down to field wear | 5 | 30.3313 |
| 32-01703 | Post Oak Airport Parking | 511985 | 537746 | 565825 | 592663 | 0 | 0 | 0.5504 | 0.1523 | Cylinders | 178 | 0.011 | Rev C and rev D assembly failures lumped together | 15 | 231.83 |
| 32-01683 | Post Oak Airport Parking | 513434 | 536217 | 560174 | 588233 | 0 | 0 | 0.5471 | 0.1493 | Total cycles, actual | 34,634,086.05 | 0.013 | If one more rev D failure came in now | 6 | 30.3313 |
| 32-01673 | Post Oak Airport Parking | 511427 | 536464 | 560424 | 585395 | 0 | 0 | 0.5469 | 0.1492 | Credited cycles, millions | 30.3313 | 0.015 |   |   |   |
| 32-01779 | Kiamichi Resort Shuttle | 471894 | 505146 | 540168 | 574446 | 0 | 0 | 0.5208 | 0.1284 | Chargeable failures (all assembly) | 5 | 0.017 | The lumped line (row 10) is not used. The spec asks for one revision only, and rev D is running more assembly failures than rev C did (M49), so borrowing rev C's record would flatter it. Even so it falls well short of 1,000,000. |   |   |
| 32-01687 | Post Oak Airport Parking | 474479 | 496738 | 520758 | 547613 | 0 | 0 | 0.5077 | 0.118 | Rod seal wear failures | 0 | 0.019 |   |   |   |
| 32-01757 | Post Oak Airport Parking | 457697 | 484014 | 512583 | 536926 | 0 | 0 | 0.4967 | 0.1103 | Not-chargeable returns | 3 | 0.021 |   |   |   |
| 32-01826 | Kiamichi Resort Shuttle | 390422 | 440456 | 489680 | 535728 | 0 | 0 | 0.4619 | 0.0891 | Highest cycles on one cylinder, in coverage | 1032723 | 0.023 |   |   |   |
| 32-01682 | Post Oak Airport Parking | 436809 | 460453 | 485098 | 507179 | 0 | 0 | 0.4713 | 0.0933 | Wear shape, from rev C field | 3.1596 | 0.025 |   |   |   |
| 32-01695 | Post Oak Airport Parking | 437448 | 460440 | 483706 | 505079 | 0 | 0 | 0.4707 | 0.0929 | Credited wear exposure | 5.1538 | 0.027 |   |   |   |
| 32-01778 | Kiamichi Resort Shuttle | 406028 | 437624 | 469514 | 496358 | 0 | 0 | 0.4515 | 0.0818 |   |   | 0.029 |   |   |   |
| 32-01699 | Post Oak Airport Parking | 426816 | 446933 | 468912 | 489835 | 0 | 0 | 0.4568 | 0.0845 | Figure Miguel can sign |   | 0.031 |   |   |   |
| 32-01781 | Kiamichi Resort Shuttle | 484594 | 484594 | 484594 | 484594 | 0 | 1 | 0.4846 | 0.1014 | Demonstrated B10, lower 90% (solved) | 324149 | 0.033 |   |   |   |
| 32-01803 | Kiamichi Resort Shuttle | 347401 | 387034 | 429006 | 460749 | 0 | 0 | 0.4054 | 0.0588 | Check: chance true B10 is lower (should be 10%) | 0.1 | 0.035 |   |   |   |
| 32-01747 | Post Oak Airport Parking | 362133 | 387115 | 414723 | 434304 | 0 | 0 | 0.3993 | 0.0554 | Rounded down to sign | 320000 | 0.037 |   |   |   |
| 32-01748 | Post Oak Airport Parking | 355134 | 378544 | 402551 | 425036 | 0 | 0 | 0.3891 | 0.0511 |   |   | 0.039 |   |   |   |
| 32-01732 | Caddo Prairie Transit District | 343979 | 364074 | 385752 | 403716 | 0 | 0 | 0.3737 | 0.0449 | Chance true B10 is below: |   | 0.041 |   |   |   |
| 32-01746 | Post Oak Airport Parking | 332128 | 354379 | 375263 | 395070 | 0 | 0 | 0.3634 | 0.0411 | 250000 | 0.0152 | 0.043 |   |   |   |
| 32-01761 | Three Creeks Regional Transit | 297659 | 318658 | 338082 | 358172 | 0 | 0 | 0.3271 | 0.0295 | 300000 | 0.0612 | 0.045 |   |   |   |
| 32-01725 | Caddo Prairie Transit District | 304225 | 323385 | 340478 | 354716 | 0 | 0 | 0.3305 | 0.0304 | 320000 | 0.0925 | 0.047 |   |   |   |
| 32-01858 | Kiamichi Resort Shuttle | 195628 | 248962 | 304835 | 353592 | 0 | 0 | 0.2736 | 0.0179 | 330000 | 0.1111 | 0.049 |   |   |   |
| 32-01827 | Kiamichi Resort Shuttle | 249110 | 282802 | 319594 | 352227 | 0 | 0 | 0.2992 | 0.0227 | 350000 | 0.154 | 0.051 |   |   |   |
| 32-01762 | Three Creeks Regional Transit | 284123 | 304336 | 327248 | 345133 | 0 | 0 | 0.3145 | 0.0261 | 400000 | 0.2887 | 0.053 |   |   |   |
| 32-01836 | Post Oak Airport Parking | 246726 | 275681 | 313665 | 342748 | 0 | 0 | 0.2932 | 0.0213 | 500000 | 0.5866 | 0.055 |   |   |   |
| 32-01717 | Caddo Prairie Transit District | 284699 | 301487 | 318380 | 334885 | 0 | 0 | 0.3089 | 0.0246 | 1000000 | 0.9892 | 0.057 |   |   |   |
| 32-01706 | Kiamichi Resort Shuttle | 334578 | 334578 | 334578 | 334578 | 0 | 0 | 0.3346 | 0.0314 | A figure can be signed only where this is 10% or less. |   | 0.059 |   |   |   |
| 32-01769 | Three Creeks Regional Transit | 274038 | 292232 | 313250 | 333767 | 0 | 0 | 0.3018 | 0.0229 |   |   | 0.061 |   |   |   |
| 32-01775 | Three Creeks Regional Transit | 267331 | 287165 | 306186 | 323778 | 0 | 0 | 0.2954 | 0.0214 | Best estimate of B10 (soft) |   | 0.063 |   |   |   |
| 32-01774 | Three Creeks Regional Transit | 267211 | 286424 | 305926 | 322950 | 0 | 0 | 0.2949 | 0.0213 | If the new seal never wears | 639145 | 0.065 |   |   |   |
| 32-01815 | Post Oak Airport Parking | 230557 | 258486 | 291693 | 321362 | 0 | 0 | 0.2736 | 0.0171 | If it wears like rev C (solved) | 474687 | 0.067 |   |   |   |
| 32-01843 | Post Oak Airport Parking | 223287 | 255551 | 289403 | 318202 | 0 | 0 | 0.2705 | 0.0165 | Check: should equal 0.10536 | 0.1054 | 0.069 |   |   |   |
| 32-01771 | Three Creeks Regional Transit | 261176 | 278107 | 297164 | 313257 | 0 | 0 | 0.2866 | 0.0194 |   |   | 0.071 |   |   |   |
| 32-01772 | Three Creeks Regional Transit | 250507 | 269753 | 288764 | 305222 | 0 | 0 | 0.278 | 0.0177 | Is the rod seal wear fixed? |   | 0.073 |   |   |   |
| 32-01759 | Three Creeks Regional Transit | 249818 | 266710 | 286393 | 302716 | 0 | 0 | 0.2756 | 0.0172 | Seal returns expected by now if rev D wore like rev C | 1.4713 | 0.075 |   |   |   |
| 32-01753 | Three Creeks Regional Transit | 246722 | 263908 | 280685 | 295699 | 0 | 0 | 0.2712 | 0.0163 | Seal returns seen | 0 | 0.077 |   |   |   |
| 32-01834 | Post Oak Airport Parking | 210056 | 237695 | 264574 | 294059 | 0 | 0 | 0.2496 | 0.0128 | Chance of seeing none even if nothing improved | 0.2296 | 0.079 |   |   |   |
| 32-01715 | Caddo Prairie Transit District | 248274 | 264160 | 278495 | 291333 | 0 | 0 | 0.2702 | 0.0161 |   |   | 0.081 |   |   |   |
| 32-01754 | Three Creeks Regional Transit | 232462 | 247706 | 262613 | 277467 | 0 | 0 | 0.2542 | 0.0133 | Are early assembly failures running higher than rev C? |   | 0.083 |   |   |   |
| 32-01845 | Post Oak Airport Parking | 177804 | 208047 | 236448 | 264982 | 0 | 0 | 0.2204 | 0.0087 | Assembly failures expected at rev C's rate | 1.5053 | 0.085 |   |   |   |
| 32-01784 | Caddo Prairie Transit District | 209015 | 226072 | 244014 | 259124 | 0 | 0 | 0.234 | 0.0103 | Assembly failures seen | 5 | 0.087 |   |   |   |
| 32-01766 | Caddo Prairie Transit District | 205029 | 220459 | 235176 | 248181 | 0 | 0 | 0.2268 | 0.0093 | Chance of 5 or more if the rates were the same | 0.037 | 0.089 |   |   |   |
| 32-01840 | Post Oak Airport Parking | 179541 | 202432 | 225655 | 248008 | 0 | 0 | 0.2127 | 0.0077 |   |   | 0.091 |   |   |   |
| 32-01861 | Kiamichi Resort Shuttle | 133676 | 173052 | 210650 | 246493 | 0 | 0 | 0.1893 | 0.0056 |   |   | 0.093 |   |   |   |
| 32-01776 | Three Creeks Regional Transit | 198301 | 212312 | 226246 | 239285 | 0 | 0 | 0.2184 | 0.0082 |   |   | 0.095 |   |   |   |
| 32-01752 | Three Creeks Regional Transit | 199394 | 212418 | 226476 | 238825 | 0 | 0 | 0.2187 | 0.0083 |   |   | 0.097 |   |   |   |
| 32-01756 | Three Creeks Regional Transit | 198290 | 209779 | 224280 | 238284 | 0 | 0 | 0.2165 | 0.008 |   |   | 0.099 |   |   |   |
| 32-01887 | Post Oak Airport Parking | 126983 | 164607 | 201791 | 236024 | 0 | 0 | 0.1808 | 0.0049 |   |   | 0.101 |   |   |   |
| 32-01847 | Post Oak Airport Parking | 162772 | 184198 | 209657 | 234063 | 0 | 0 | 0.1959 | 0.006 |   |   | 0.103 |   |   |   |
| 32-01733 | Caddo Prairie Transit District | 200932 | 211406 | 222072 | 233445 | 0 | 0 | 0.2162 | 0.0079 |   |   | 0.105 |   |   |   |
| 32-01786 | Caddo Prairie Transit District | 184278 | 197986 | 215938 | 230356 | 0 | 0 | 0.2063 | 0.0069 |   |   | 0.107 |   |   |   |
| 32-01856 | Post Oak Airport Parking | 135754 | 164199 | 196126 | 225253 | 0 | 0 | 0.1786 | 0.0046 |   |   | 0.109 |   |   |   |
| 32-01795 | Caddo Prairie Transit District | 181646 | 196224 | 211223 | 224985 | 0 | 0 | 0.2028 | 0.0065 |   |   | 0.111 |   |   |   |

… (444 more rows and more columns in the original file)

**Sheet: RevD\_1M\_date**

| When could field data support 1,000,000 cycles on rev D? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Runs the same calculation forward. Assumes no more chargeable failures of any kind, each door keeps its last-12-month rate, cylinders drop out at 36 months, and returns are only complete 90 days back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial no. | Operator | Coverage ends | Cycles by Nov 30 | Cycles per day | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 2027-09-01 | 2027-12-01 | 2028-03-01 | 2028-06-01 | 2028-09-01 | 2028-12-01 | 2029-01-01 |
| Days of new installs counted |   |   |   |   | 1 | 32 | 62 | 93 | 185 | 276 | 367 | 459 | 551 | 642 | 673 |
| Cycles, buses on road now (millions) |   |   |   |   | 34.7305 | 37.7208 | 40.6146 | 43.6049 | 52.2451 | 60.1748 | 67.4683 | 74.3022 | 80.3396 | 85.0017 | 86.3415 |
| Cycles, new installs (millions) |   |   |   |   | 0.0001 | 0.063 | 0.2366 | 0.5323 | 2.1062 | 4.688 | 8.2889 | 12.9656 | 18.684 | 25.3651 | 27.8738 |
| Total cycles (millions) |   |   |   |   | 34.7306 | 37.7838 | 40.8512 | 44.1371 | 54.3514 | 64.8628 | 75.7572 | 87.2678 | 99.0236 | 110.367 | 114.215 |
| Wear exposure, on road now |   |   |   |   | 6.6429 | 7.8414 | 9.159 | 10.698 | 16.2859 | 23.1618 | 30.7704 | 37.6963 | 43.3556 | 48.3243 | 49.7925 |
| Wear exposure, new installs |   |   |   |   | 0 | 0 | 0.0002 | 0.0009 | 0.0165 | 0.0874 | 0.2858 | 0.7248 | 1.5497 | 2.9267 | 3.5609 |
| Total wear exposure |   |   |   |   | 6.6429 | 7.8415 | 9.1592 | 10.699 | 16.3025 | 23.2492 | 31.0562 | 38.4211 | 44.9053 | 51.251 | 53.3535 |
| Failures counted |   |   |   |   | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Chance true B10 is below 1,000,000 |   |   |   |   | 0.9777 | 0.9654 | 0.949 | 0.9262 | 0.8203 | 0.6659 | 0.4924 | 0.3369 | 0.2196 | 0.1385 | 0.1176 |
| Supports 1,000,000? |   |   |   |   | No | No | No | No | No | No | No | No | No | No | No |
| Rev D cylinders past 1,000,000 (on road now) |   |   |   |   | 1 | 2 | 2 | 2 | 5 | 5 | 5 | 6 | 8 | 10 | 12 |
| Failures we would expect by then at today's rate |   |   |   |   | 5.7252 | 6.2285 | 6.7342 | 7.2758 | 8.9596 | 10.6924 | 12.4883 | 14.3857 | 16.3236 | 18.1935 | 18.8279 |
| Seal returns expected if rev D wore like rev C |   |   |   |   | 1.8964 | 2.2385 | 2.6147 | 3.0543 | 4.6539 | 6.6371 | 8.8658 | 10.9682 | 12.8193 | 14.6309 | 15.2311 |
| Chance of no seal returns if nothing improved |   |   |   |   | 0.1501 | 0.1066 | 0.0732 | 0.0472 | 0.0095 | 0.0013 | 0.0001 | 0 | 0 | 0 | 0 |
| Same test on the seal alone (chance below 1,000,000) |   |   |   |   | 0.4966 | 0.4377 | 0.381 | 0.3239 | 0.1795 | 0.0863 | 0.0379 | 0.0175 | 0.0088 | 0.0045 | 0.0036 |
| Buses on road now only (chance below 1,000,000) |   |   |   |   | 0.9777 | 0.9656 | 0.9499 | 0.9289 | 0.8373 | 0.7135 | 0.5804 | 0.4617 | 0.3692 | 0.3033 | 0.2857 |
| New rev D cylinders still to go on buses, at the pace of the last 24 months |   |   |   |   | Reading this sheet |   |   |   |   |   |   |   |   |   |   |
| Operator | Door | Doors in last 24 months | Doors per year | Cycles per day | Earliest date that supports 1,000,000 (first "Yes" in row 14): |   |   |   |   |   |   |   |   | 2029-02-01 |   |
| Caddo Prairie Transit District | FRONT | 29 | 14.5 | 546.341 | Needs no more chargeable failures of any kind. At today's rate we would expect the number in row 16. |   |   |   |   |   |   |   |   |   |   |
| Caddo Prairie Transit District | REAR | 29 | 14.5 | 335.294 | If assembly failures keep coming at today's rate, rev D's own best-estimate B10 is below 1,000,000 (RevD\_life M37), so no amount of waiting gets there. |   |   |   |   |   |   |   |   |   |   |
| Cross Timbers Dial-A-Ride | FRONT | 13 | 6.5 | 202.501 | Seal alone: row 19 falls to 10% or less at about this date, if no rod seal failure appears: |   |   |   |   |   |   |   |   | 2027-12-01 |   |
| Kiamichi Resort Shuttle | FRONT | 4 | 2 | 1260.02 | Rev D shown better than rev C on the seal: row 18 falls to 10% or less at: |   |   |   |   |   |   |   |   | 2027-05-01 |   |
| Post Oak Airport Parking | FRONT | 17 | 8.5 | 1118.06 | Buses on the road now cannot do it alone (row 20). All are out of coverage before enough of them pass 1,000,000. |   |   |   |   |   |   |   |   |   |   |
| Post Oak Airport Parking | REAR | 17 | 8.5 | 921.282 |   |   |   |   |   |   |   |   |   |   |   |
| Three Creeks Regional Transit | FRONT | 23 | 11.5 | 588.169 | Update due December 2027, if there are no more failures: figure (solved) |   |   |   |   |   |   |   |   | 642198 |   |
| Three Creeks Regional Transit | REAR | 23 | 11.5 | 368.479 | Check (should be 10%) |   |   |   |   |   |   |   |   | 0.1 |   |
|   |   |   |   |   | Same date, if assembly failures continue at today's rate (solved) |   |   |   |   |   |   |   |   | 409982 |   |
|   |   |   |   |   | Check (should be 10%) |   |   |   |   |   |   |   |   | 0.1 |   |
| Cycles each rev D cylinder now on a bus will have shown by each date (date in row 4, less 90 days) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32-01698 | Post Oak Airport Parking | 2028-01-12 | 1032723 | 1490.21 | 1,034,213.21 | 1,080,409.72 | 1,125,116.02 | 1,171,312.53 | 1,308,411.85 | 1,444,020.96 | 1,579,630.07 | 1,640,728.68 | 1,640,728.68 | 1,640,728.68 | 1,640,728.68 |
| 32-01689 | Post Oak Airport Parking | 2028-01-16 | 981307 | 1684.39 | 982991 | 1,035,207.48 | 1,085,739.18 | 1,137,955.27 | 1,292,919.15 | 1,446,198.64 | 1,599,478.13 | 1,675,275.68 | 1,675,275.68 | 1,675,275.68 | 1,675,275.68 |
| 32-01677 | Kiamichi Resort Shuttle | 2027-09-01 | 841745 | 1358.8 | 843104 | 885227 | 925991 | 968113 | 1093123 | 1215415 | 1215415 | 1215415 | 1215415 | 1215415 | 1215415 |
| 32-01685 | Post Oak Airport Parking | 2028-01-16 | 814008 | 1201.14 | 815209 | 852444 | 888479 | 925714 | 1,036,218.90 | 1,145,522.64 | 1,254,826.38 | 1,308,877.68 | 1,308,877.68 | 1,308,877.68 | 1,308,877.68 |
| 32-01704 | Post Oak Airport Parking | 2028-01-20 | 795499 | 1140.47 | 796639 | 831994 | 866208 | 901563 | 1,006,485.95 | 1,110,268.72 | 1,214,051.49 | 1,269,934.52 | 1,269,934.52 | 1,269,934.52 | 1,269,934.52 |
| 32-01703 | Post Oak Airport Parking | 2028-01-20 | 592663 | 879.15 | 593542 | 620796 | 647170 | 674424 | 755306 | 835308 | 915311 | 958389 | 958389 | 958389 | 958389 |
| 32-01683 | Post Oak Airport Parking | 2028-01-14 | 588233 | 850.38 | 589083 | 615445 | 640957 | 667318 | 745553 | 822938 | 900322 | 936889 | 936889 | 936889 | 936889 |
| 32-01673 | Post Oak Airport Parking | 2027-12-19 | 585395 | 808.18 | 586203 | 611257 | 635502 | 660556 | 734908 | 808453 | 881997 | 895736 | 895736 | 895736 | 895736 |
| 32-01779 | Kiamichi Resort Shuttle | 2027-08-28 | 574446 | 1178.89 | 575625 | 612170 | 647537 | 684083 | 792541 | 893925 | 893925 | 893925 | 893925 | 893925 | 893925 |
| 32-01687 | Post Oak Airport Parking | 2028-01-20 | 547613 | 810.12 | 548423 | 573537 | 597840 | 622954 | 697485 | 771206 | 844927 | 884623 | 884623 | 884623 | 884623 |
| 32-01757 | Post Oak Airport Parking | 2028-05-28 | 536926 | 960.75 | 537887 | 567670 | 596492 | 626276 | 714665 | 802093 | 889521 | 977910 | 1,060,534.75 | 1,060,534.75 | 1,060,534.75 |
| 32-01826 | Kiamichi Resort Shuttle | 2027-05-25 | 535728 | 1502.39 | 537230 | 583804 | 628876 | 675450 | 800149 | 800149 | 800149 | 800149 | 800149 | 800149 | 800149 |
| 32-01682 | Post Oak Airport Parking | 2028-01-14 | 507179 | 742.34 | 507921 | 530934 | 553204 | 576217 | 644512 | 712065 | 779618 | 811538 | 811538 | 811538 | 811538 |
| 32-01695 | Post Oak Airport Parking | 2028-01-16 | 505079 | 738.55 | 505818 | 528713 | 550869 | 573764 | 641711 | 708919 | 776127 | 809362 | 809362 | 809362 | 809362 |
| 32-01778 | Kiamichi Resort Shuttle | 2028-08-05 | 496358 | 1023.9 | 497382 | 529123 | 559840 | 591581 | 685780 | 778954 | 872129 | 966328 | 1,060,526.90 | 1,125,032.60 | 1,125,032.60 |
| 32-01699 | Post Oak Airport Parking | 2028-01-16 | 489835 | 701.29 | 490536 | 512276 | 533315 | 555055 | 619574 | 683391 | 747208 | 778766 | 778766 | 778766 | 778766 |
| 32-01803 | Kiamichi Resort Shuttle | 2027-03-12 | 460749 | 1193.94 | 461943 | 498955 | 534773 | 571785 | 582531 | 582531 | 582531 | 582531 | 582531 | 582531 | 582531 |
| 32-01747 | Post Oak Airport Parking | 2028-05-31 | 434304 | 777.77 | 435082 | 459193 | 482526 | 506637 | 578191 | 648969 | 719746 | 791300 | 860522 | 860522 | 860522 |
| 32-01748 | Post Oak Airport Parking | 2028-05-28 | 425036 | 776.2 | 425812 | 449874 | 473160 | 497223 | 568633 | 639267 | 709901 | 781312 | 848065 | 848065 | 848065 |
| 32-01732 | Caddo Prairie Transit District | 2028-03-10 | 403716 | 654.07 | 404370 | 424646 | 444268 | 464545 | 524719 | 584239 | 643760 | 703934 | 708513 | 708513 | 708513 |
| 32-01746 | Post Oak Airport Parking | 2028-05-31 | 395070 | 712.35 | 395782 | 417865 | 439235 | 461318 | 526854 | 591678 | 656502 | 722038 | 785437 | 785437 | 785437 |
| 32-01761 | Three Creeks Regional Transit | 2028-06-18 | 358172 | 670.88 | 358843 | 379640 | 399767 | 420564 | 482285 | 543335 | 604385 | 666106 | 727827 | 737890 | 737890 |
| 32-01725 | Caddo Prairie Transit District | 2028-03-10 | 354716 | 562.26 | 355278 | 372708 | 389576 | 407006 | 458734 | 509900 | 561065 | 612793 | 616729 | 616729 | 616729 |
| 32-01858 | Kiamichi Resort Shuttle | 2028-08-05 | 353592 | 1722.55 | 355315 | 408714 | 460390 | 513789 | 672264 | 829016 | 985768 | 1,144,242.45 | 1,302,717.05 | 1,411,237.70 | 1,411,237.70 |
| 32-01827 | Kiamichi Resort Shuttle | 2027-07-27 | 352227 | 1232.02 | 353459 | 391652 | 428612 | 466805 | 580151 | 646680 | 646680 | 646680 | 646680 | 646680 | 646680 |
| 32-01762 | Three Creeks Regional Transit | 2028-06-18 | 345133 | 652.2 | 345785 | 366003 | 385569 | 405788 | 465790 | 525140 | 584490 | 644493 | 704495 | 714278 | 714278 |
| 32-01836 | Post Oak Airport Parking | 2029-01-28 | 342748 | 1120.09 | 343868 | 378591 | 412194 | 446916 | 549965 | 651893 | 753821 | 856869 | 959918 | 1,061,845.78 | 1,096,568.57 |
| 32-01717 | Caddo Prairie Transit District | 2028-03-14 | 334885 | 551.87 | 335437 | 352545 | 369101 | 386209 | 436981 | 487201 | 537421 | 588193 | 594264 | 594264 | 594264 |

… (150 more rows and more columns in the original file)

**Sheet: Forecast\_2027**

| Valid warranty failures expected back in 2027, from cylinders already on buses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each cylinder still in coverage is run forward at its door's own rate. Its chance of failing in a month comes from the rev C and rev D failure rates. Counted in the quarter it reaches our dock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rates used | Rev C | Rev D |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assembly failures per million cycles | 0.0496 | 0.1648 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod seal wear shape | 3.1596 | 3.1596 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rod seal wear characteristic life, cycles | 1,486,992.87 | 1,486,992.87 | Rev D is planned on rev C's wear until rev D proves better. The low case drops seal wear altogether. |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected back on our dock |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan to Mar 2027 | Apr to Jun 2027 | Jul to Sep 2027 | Oct to Dec 2027 | 2027 total | Dec 2026 | 2028 (removed in 2027) |   |   |   |   |   |   |   |   |
| Rev C | 2.8312 | 2.6716 | 1.8726 | 0.6084 | 7.9838 | 0.9095 | 0.1928 |   |   |   |   |   |   |   |   |
| Rev D, planning case | 2.3548 | 2.5913 | 2.7198 | 2.5985 | 10.2644 | 0.7065 | 1.3955 |   |   |   |   |   |   |   |   |
| Total, planning case | 5.186 | 5.2629 | 4.5924 | 3.2068 | 18.2482 | 1.616 | 1.5883 |   |   |   |   |   |   |   |   |
| Rev D, low case: new seal never wears | 1.4084 | 1.3762 | 1.3025 | 1.1686 | 5.2557 | 0.4545 | 0.5972 |   |   |   |   |   |   |   |   |
| Whole cylinders to stock: rev C returns | 3 | 2 | 2 | 1 | 8 | Rounded by hand so each row adds to its rounded total. |   |   |   |   |   |   |   |   |   |
| Whole cylinders to stock: rev D returns | 2 | 3 | 3 | 2 | 10 | To be 90% sure of not running short over the year, hold: |   |   |   |   | 24 |   |   |   |   |
| Whole cylinders to stock: total | 5 | 5 | 5 | 3 | 18 | Range that covers 8 years in 10: |   |   |   |   | 13 to 24 |   |   |   |   |
| Mustang Draw, if it began sending returns (not in the number) | 2.3011 | 1.9259 | 1.9874 | 1.3881 | 7.6025 | 0.7372 | 0.6694 |   |   |   |   |   |   |   |   |
| Returns that test good or were damaged are extra. Over the log they ran at this many per valid failure: |   |   |   |   | 0.2778 |   |   |   |   |   |   |   |   |   |   |
| Expected failures by month of removal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 2027-07-01 | 2027-08-01 | 2027-09-01 | 2027-10-01 | 2027-11-01 |
| Rev C | 0.8418 | 0.9199 | 0.9138 | 0.9673 | 0.9667 | 0.8951 | 0.9467 | 0.8611 | 0.8305 | 0.7206 | 0.569 | 0.3383 | 0.1569 | 0.1597 | 0.1565 |
| Rev D, planning case | 0.6425 | 0.7261 | 0.6999 | 0.7966 | 0.8278 | 0.7756 | 0.8727 | 0.8688 | 0.9249 | 0.8992 | 0.9164 | 0.9033 | 0.8272 | 0.8764 | 0.8699 |
| Rev D, low case: new seal never wears | 0.4254 | 0.4769 | 0.4423 | 0.4865 | 0.4846 | 0.436 | 0.4716 | 0.4517 | 0.4635 | 0.4383 | 0.4286 | 0.4099 | 0.3799 | 0.391 | 0.377 |
| Rev C at Mustang Draw (not in the number) | 0.4671 | 0.5106 | 0.4842 | 0.5495 | 0.5657 | 0.2948 | 0.315 | 0.3176 | 0.3375 | 0.2902 | 0.3103 | 0.2918 | 0.0063 | 0 | 0 |
| Rev D at Mustang Draw (not in the number) | 0.2322 | 0.2496 | 0.2371 | 0.2758 | 0.2897 | 0.2738 | 0.3169 | 0.3205 | 0.3456 | 0.3484 | 0.3742 | 0.3885 | 0.3892 | 0.4155 | 0.4145 |
| Expected failures by month received (spread with the delays in Return\_lag) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 2027-07-01 | 2027-08-01 | 2027-09-01 | 2027-10-01 | 2027-11-01 |
| Rev C | 0.0398 | 0.4437 | 0.7773 | 0.9095 | 0.9425 | 0.9569 | 0.9318 | 0.927 | 0.8941 | 0.8506 | 0.7697 | 0.6441 | 0.4587 | 0.2724 | 0.1808 |
| Rev D, planning case | 0.0304 | 0.3398 | 0.6048 | 0.7065 | 0.7552 | 0.7984 | 0.8012 | 0.8327 | 0.8612 | 0.8974 | 0.9053 | 0.9108 | 0.9038 | 0.8675 | 0.8621 |
| Rev D, low case: new seal never wears | 0.0201 | 0.2248 | 0.3976 | 0.4545 | 0.4696 | 0.4777 | 0.4611 | 0.4597 | 0.4573 | 0.4592 | 0.4484 | 0.4355 | 0.4186 | 0.3971 | 0.3888 |
| Rev C at Mustang Draw (not in the number) | 0.0221 | 0.2462 | 0.4303 | 0.4945 | 0.5224 | 0.537 | 0.423 | 0.3393 | 0.3148 | 0.3254 | 0.3112 | 0.3057 | 0.2846 | 0.1446 | 0.0386 |
| Rev D at Mustang Draw (not in the number) | 0.011 | 0.1222 | 0.2117 | 0.2427 | 0.2596 | 0.2775 | 0.2817 | 0.2985 | 0.3146 | 0.3333 | 0.3451 | 0.3622 | 0.3785 | 0.3883 | 0.4028 |
| Months before December 2026 are shown for completeness. What was due by Nov 30 is either in the RMA log already or did not happen, so it is not in the forecast. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected failures count only months in coverage. New buses after Nov 30, 2026 and second failures of cylinders replaced in 2027 are not included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Working: one row per cylinder in coverage after Sept 1, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | Cycles on the cylinder at |   |   |   |
| Serial no. | Rev | Operator | Bus | Door | Group | Coverage ends | On bus from | Cycles per day |   |   |   | 2026-09-01 | 2026-09-30 | 2026-10-31 | 2026-11-30 |
| 32-01511 | C | Caddo Prairie Transit District | 3149 | FRONT | C | 2026-11-26 | 2023-11-26 | 810.58 |   |   |   | 790924 | 815702 | 843712 | 865126 |
| 32-01508 | C | Caddo Prairie Transit District | 3149 | REAR | C | 2026-11-26 | 2023-11-26 | 440.63 |   |   |   | 432693 | 446490 | 460602 | 471832 |
| 32-01513 | C | Caddo Prairie Transit District | 3150 | FRONT | C | 2026-12-24 | 2023-12-24 | 416.88 |   |   |   | 409932 | 421531 | 434270 | 445578 |
| 32-01514 | C | Caddo Prairie Transit District | 3150 | REAR | C | 2026-12-24 | 2023-12-24 | 254.15 |   |   |   | 249976 | 257215 | 264426 | 271978 |
| 32-01518 | C | Caddo Prairie Transit District | 3151 | FRONT | C | 2026-12-25 | 2023-12-25 | 538.37 |   |   |   | 525336 | 540612 | 555876 | 571246 |
| 32-01512 | C | Caddo Prairie Transit District | 3151 | REAR | C | 2026-12-25 | 2023-12-25 | 332.94 |   |   |   | 316844 | 326018 | 336273 | 345677 |
| 32-01517 | C | Caddo Prairie Transit District | 3152 | FRONT | C | 2026-12-25 | 2023-12-25 | 554.95 |   |   |   | 546712 | 564438 | 581575 | 597607 |
| 32-01521 | C | Caddo Prairie Transit District | 3152 | REAR | C | 2026-12-25 | 2023-12-25 | 379.9 |   |   |   | 368458 | 380364 | 391693 | 402899 |
| 32-01515 | C | Caddo Prairie Transit District | 3153 | FRONT | C | 2026-12-29 | 2023-12-29 | 499.65 |   |   |   | 501994 | 516637 | 531599 | 548048 |
| 32-01522 | C | Caddo Prairie Transit District | 3153 | REAR | C | 2026-12-29 | 2023-12-29 | 334.68 |   |   |   | 319981 | 330070 | 340392 | 349615 |
| 32-01519 | C | Caddo Prairie Transit District | 3154 | FRONT | C | 2027-01-03 | 2024-01-03 | 594.84 |   |   |   | 551589 | 569761 | 589194 | 604767 |
| 32-01516 | C | Caddo Prairie Transit District | 3154 | REAR | C | 2027-01-03 | 2024-01-03 | 309.38 |   |   |   | 310443 | 320071 | 329998 | 338567 |
| 32-01520 | C | Caddo Prairie Transit District | 3155 | FRONT | C | 2027-01-04 | 2024-01-04 | 425.59 |   |   |   | 420387 | 432398 | 446028 | 457727 |
| 32-01524 | C | Caddo Prairie Transit District | 3155 | REAR | C | 2027-01-04 | 2024-01-04 | 261.26 |   |   |   | 248444 | 256760 | 263950 | 271438 |
| 32-01543 | C | Kiamichi Resort Shuttle | 3162 | FRONT | C | 2027-03-03 | 2024-03-03 | 1158.58 |   |   |   | 1,073,795.50 | 1,105,229.70 | 1,140,833.20 | 1175581 |
| 32-01548 | C | Kiamichi Resort Shuttle | 3165 | FRONT | C | 2027-03-12 | 2024-03-12 | 1181.9 |   |   |   | 1,077,231.10 | 1,115,842.10 | 1,151,444.90 | 1187315 |
| 32-01549 | C | Caddo Prairie Transit District | 3166 | FRONT | C | 2027-03-29 | 2024-03-29 | 528.97 |   |   |   | 465686 | 480760 | 497597 | 512866 |
| 32-01554 | C | Caddo Prairie Transit District | 3166 | REAR | C | 2027-03-29 | 2024-03-29 | 333.92 |   |   |   | 291261 | 300238 | 310001 | 320291 |
| 32-01545 | C | Caddo Prairie Transit District | 3167 | FRONT | C | 2027-04-01 | 2024-04-01 | 554.37 |   |   |   | 494712 | 511897 | 529160 | 544104 |
| 32-01550 | C | Caddo Prairie Transit District | 3167 | REAR | C | 2027-04-01 | 2024-04-01 | 369.26 |   |   |   | 327735 | 339311 | 350434 | 360142 |
| 32-01562 | C | Caddo Prairie Transit District | 3168 | FRONT | C | 2027-04-01 | 2024-04-01 | 684.71 |   |   |   | 617507 | 637254 | 659074 | 677800 |
| 32-01564 | C | Caddo Prairie Transit District | 3168 | REAR | C | 2027-04-01 | 2024-04-01 | 431.23 |   |   |   | 373913 | 387096 | 401246 | 413768 |
| 32-01553 | C | Caddo Prairie Transit District | 3169 | FRONT | C | 2027-04-02 | 2024-04-02 | 686.46 |   |   |   | 596933 | 617844 | 640513 | 659786 |
| 32-01555 | C | Caddo Prairie Transit District | 3169 | REAR | C | 2027-04-02 | 2024-04-02 | 387.47 |   |   |   | 345688 | 358509 | 371411 | 381301 |

… (279 more rows and more columns in the original file)

**Sheet: Backtest**

| Does the forecast method match what has already happened? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Cycles each cylinder ran in coverage in each year, put through the same failure rates, against the chargeable failures removed that year (2026 to Sept 1). |   |   |   |   |   |   |   |   |   |   |
|   | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 to Sept 1 | Total |   |   |   |

… (the rest is in the original file)

## SCW-SQ-114\_DC-32\_RevD.docx

[Open the file](output/SCW-SQ-114_DC-32_RevD.docx) · Word document, 37 KB

#### Supplier Reliability Statement

Sabine Coach Works form SCW-SQ-114, Rev E. Complete one form for each part number and revision. Definitions are in SCW-SQ-110.

##### Part

| **Supplier**                | Red Bird Air Cylinder Co., Dallas, TX                           |
|-----------------------------|-----------------------------------------------------------------|
| **Supplier part number**    | DC32-650 (DC-32 door cylinder)                                  |
| **Design revision covered** | Rev D (ECN-0412): lot 2442 and later, except lots 2444 and 2447 |
| **SCW component type**      | Passenger door cylinder                                         |

##### Statement

| **Required demonstrated B10 (SCW-SQ-110, section 4)**               | 1,000,000 cycles                                                                                            |
|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Demonstrated B10, cycles, lower 90% confidence, revenue service** | 320,000 cycles                                                                                              |
| **Requirement met?**                                                | ☐ Yes ☒ No                                                                                                  |
| **If no, date supplier expects to submit again**                    | December 17, 2027, with an updated figure. Field data cannot support 1,000,000 cycles before February 2029. |

##### Basis

[TABLE]

##### Signature

| **Prepared by, title, date**   | Samir Miller, \[title\], \[date\] |
|--------------------------------|-----------------------------------|
| **Officer of supplier, title** | Miguel \[last name\], \[title\]   |
| **Signature and date**         |                                   |
