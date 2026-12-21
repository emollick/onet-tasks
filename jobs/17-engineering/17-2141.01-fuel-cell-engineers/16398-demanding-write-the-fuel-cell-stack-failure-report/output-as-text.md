# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ER-2026-041\_calculations.xlsx

[Open the file](output/ER-2026-041_calculations.xlsx) · Excel workbook, 671 KB

**Sheet: Read me**

| ER-2026-041 Calculations: fuel cell stack removals at DC7 |   |   |
|---|---|---|
| Draft, 12 December 2026. Goes with report ER-2026-041. Data to 30 November 2026. |   |   |
| Main results |   |   |
| Result | Value | Sheet |
| Stacks to order | 40 | Order |
| Parked trucks needing a new stack | 15 | Order |
| Running trucks expected to need one by 30 June 2027 | 23 | Forecast |
| Loss per start on firmware v4.1 (µV) | 1.1866 | Inputs, PM data |
| Loss per start on firmware v4.2 (µV) | 11.9976 | Inputs, PM data |
| Loss per running hour (µV) | 4.0261 | Inputs, PM data |
| Average June dip across the fleet (mV) | 30.0065 | June fuel |
| Hydrogen use, recommended timers, 118 trucks (kg/day) | 169.439 | Hydrogen |
| Sheets |   |   |
| Inputs | Settings, limits and fitted wear coefficients. Yellow cells can be changed. |   |
| Order | Replacement stack count, sensitivity, and trucks short by date |   |
| Forecast | Each running truck: voltage now, loss per day, date it reaches 0.585 V |   |
| 23 stacks | The removals, sorted into three groups |   |
| Start wear | The 15 worn stacks: share of loss from firmware and from timer |   |
| Loss rates | Loss per hour by zone, firmware and timer; design budget; batch check; back-test |   |
| June fuel | Hydrogen certificates, air-leak calculation, fleet dip, recovery of the four stacks |   |
| Ammonia | Incident 26-0811 check |   |
| Hydrogen | Daily hydrogen use for each timer setting |   |
| Teardown | KEL and Corvane laboratory values |   |
| Work orders | Work orders relied on |   |
| Stacks, PM data | Source readings and working columns for the fit |   |
| Conventions |   |   |
| Blue figures are typed in from a source or from a calculation done outside the workbook (labelled). Black figures are live formulas. |   |   |
| Cell voltage is the average cell at 1.0 A/cm² and 62 °C (144 °F), as the PM service tool reports it. |   |   |
| The wear fit: V = stack offset - b\_h x hours - b\_41 x starts on v4.1 - b\_42 x starts on v4.2. Readings from 15 to 27 June 2026 are left out because of the fuel. |   |   |
| Sources: DC7 fleet register 30-Nov-2026; DC7 work orders; KEL-26-118; RGA-26-0093; SB-0042; Manual 310-OSM rev F; lab certificates N25-3316 to N26-3140. |   |   |

**Sheet: Inputs**

| Inputs and settings |   |   |   |
|---|---|---|---|
| Blue = typed-in value, with its source. Black = calculated. Change the yellow cells to test another case; every sheet follows. |   |   |   |
| Item | Value | Unit | Source or note |
| Stack removal voltage, average cell at 1.0 A/cm² | 0.585 | V | Manual 310-OSM rev F, 9.1 and 9.2 |
| Date the firmware and timer changes are in place | 2026-12-31 |   | Report recommendations R2 and R3. Try 22-Jan-2027 to see the effect of waiting for the steering group |
| End of period to be covered | 2027-06-30 |   | Request: end of June |
| Register date | 2026-11-30 |   | Fleet register |
| June fuel period, first day | 2026-06-15 |   | Tri-Rivers, 22-Jul-2026: TT-118 on site |
| June fuel period, last day | 2026-06-27 |   | Tri-Rivers, 22-Jul-2026: TT-121 changed out |
| Stack replacement lead time | 16 | weeks | Equipment purchasing, from Corvane |
| Stacks per lot | 5 |   | Equipment purchasing, from Corvane |
| Stacks fit to go back in service | 4 |   | KEL-26-118 section 6, S7 to S10 |
| Average new-stack voltage | 0.665 | V | KEL-26-118 section 3, build record |
| Wear coefficients (fitted on sheet PM data by LINEST, stack by stack fixed offsets, June fuel period left out) |   |   |   |
| Coefficient | Value | Unit | Standard error (clustered by stack, calculated outside this workbook) |
| Loss per operating hour | 4.0261 | µV/h | 0.14 |
| Loss per start, v4.1 | 1.1866 | µV/start | 0.15 |
| Loss per start, v4.2 | 11.9976 | µV/start | 0.17 |
| Ratio, v4.2 start to v4.1 start | 10.111 |   |   |
| Settings after the change, by zone (used by Forecast) |   |   |   |
| Zone | Firmware after | Timer after (min) | Note |
| Freezer | v4.2 | 10 | v4.1 would freeze: see report section 5 |
| Cooler | v4.1 | 3 |   |
| Dock | v4.1 | 10 |   |
| Dry | v4.1 | 3 | 14 trucks go from 10 to 3 min |

**Sheet: Order**

| How many replacement stacks, and when trucks are short |   |   |   |   |   |
|---|---|---|---|---|---|
| The number to order is in B13. |   |   |   |   |   |
| Step | Stacks | How reached |   |   |   |
| Trucks parked without a stack, 30 November | 19 | Fleet register. DR-403 is written off and not counted |   |   |   |
| Less: good stacks to refit (S7 to S10) | -4 | KEL-26-118 section 6 |   |   |   |
| Parked trucks that need a new stack | 15 |   |   |   |   |
| Running trucks that reach 0.585 V by the end of June | 23 | Sheet Forecast, with the changes in place by the date on Inputs |   |   |   |
| Expected need | 38 |   |   |   |   |
| Margin | 2 | What is left after rounding up to full lots. Allows for the range in the table below |   |   |   |
| Lots of 5 | 8 |   |   |   |   |
| Stacks to order | 40 | One order, placed by 29 January 2027 |   |   |   |
| How the count moves (values from runs outside this workbook; reproduce by changing the yellow cells on Inputs) |   |   |   |   |   |
| Case | Running trucks needing a stack by 30 June | Total with the 15 | Full lots |   |   |
| Changes in place 31 December (the plan) | 23 | 38 | 40 |   |   |
| Same, trucks pulled 1.5 mV earlier, as the tags suggest | 25 | 40 | 40 |   |   |
| Changes wait for the steering group, in place 22 January | 26 | 41 | 45 |   |   |
| Changes in place 26 February | 28 | 43 | 45 |   |   |
| Cooler and dock to v4.1, freezer left on 3 min | 26 | 41 | 45 |   |   |
| Timers all to 10 min, v4.2 kept where it is (hydrogen over limit) | 28 | 43 | 45 |   |   |
| Nothing changed | 33 | 48 | 50 |   |   |
| Spread from stack-to-stack differences and reading scatter (20,000 trials, each truck with its own wear rates) |   |   |   |   |   |
| Case | 5 % of trials below | Middle | 95 % of trials below |   |   |
| Changes in place 31 December | 23 | 24 | 25 |   |   |
| Same, pulled 1.5 mV earlier | 24 | 25 | 26 |   |   |
| Changes in place 22 January | 25 | 26 | 27 |   |   |
| Trucks off the road for want of a stack |   |   |   |   |   |
| Date | Running trucks lost since 30 November, with changes | Still parked from before | Short, with changes | Short, no changes | Note |
| 2026-11-30 | 0 | 19 | 19 | 19 |   |
| 2026-12-31 | 6 | 19 | 25 | 25 |   |
| 2027-01-31 | 9 | 15 | 24 | 26 | Four good stacks refitted by 8 January |
| 2027-02-28 | 11 | 15 | 26 | 36 |   |
| 2027-03-28 | 13 | 15 | 28 | 42 | Easter Sunday. 12 rental trucks due back 31 March |
| 2027-05-04 | 17 | 15 | 32 | 43 | Delivery if ordered 12 January |
| 2027-05-21 | 21 | 15 | 36 | 45 | Delivery if ordered 29 January |
| 2027-06-30 | 23 | 15 | 38 | 48 |   |
| Order date and delivery (16 weeks) |   |   |   |   |   |
| 2026-12-21 | 2027-04-12 |   |   |   |   |
| 2027-01-12 | 2027-05-04 |   |   |   |   |
| 2027-01-29 | 2027-05-21 |   |   |   |   |
| Latest order date for delivery by Easter, 28 March 2027 | 2026-12-06 |   |   |   |   |
| Running trucks reaching 0.585 V between 1 July and 31 October 2027 | 7 |   |   |   |   |
| Running stacks past 10,000 h by the end of June | 44 |   |   |   |   |

**Sheet: Forecast**

| Running trucks: when each reaches 0.585 V |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start point is the fitted voltage at the last PM check. Loss per day = b\_h x hours/day + (b\_41 or b\_42) x starts/day, at today's settings until the change date on Inputs, then at the new settings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Zone | Stack S/N | Firmware now | Timer now (min) | Last PM check | Hours then | Starts then | PM reading (V) | Fitted V then | Hours/day, 10 min | Starts/day, 10 min | Hours/day, 3 min | Starts/day, 3 min | Firmware after | Timer after (min) |
| FZ-101 | Freezer | CV310-A-0155 | v4.2 | 3 | 2026-11-18 | 9195 | 5619 | 0.599 | 0.5968 | 9.6888 | 4.7296 | 8.5274 | 9.3881 | v4.2 | 10 |
| FZ-103 | Freezer | CV310-B-0248 | v4.2 | 3 | 2026-11-18 | 6732 | 5592 | 0.594 | 0.5967 | 9.3819 | 4.6583 | 8.2537 | 14.3682 | v4.2 | 10 |
| FZ-104 | Freezer | CV310-B-0286 | v4.2 | 3 | 2026-11-19 | 2710 | 2869 | 0.623 | 0.6213 | 9.7558 | 4.2209 | 8.5882 | 11.4657 | v4.2 | 10 |
| FZ-106 | Freezer | CV310-B-0265 | v4.2 | 3 | 2026-11-20 | 6719 | 7123 | 0.59 | 0.5893 | 9.5515 | 7.3093 | 8.402 | 15.3873 | v4.2 | 10 |
| FZ-107 | Freezer | CV310-B-0266 | v4.2 | 3 | 2026-11-17 | 6659 | 4641 | 0.602 | 0.6046 | 9.4897 | 4.2371 | 8.345 | 11.445 | v4.2 | 10 |
| FZ-109 | Freezer | CV310-B-0241 | v4.2 | 3 | 2026-11-16 | 6219 | 5034 | 0.599 | 0.602 | 9.0758 | 4.4747 | 7.9851 | 13.099 | v4.2 | 10 |
| FZ-110 | Freezer | CV310-B-0231 | v4.2 | 3 | 2026-11-16 | 6482 | 5176 | 0.608 | 0.6068 | 9.285 | 4.99 | 8.1709 | 12.2613 | v4.2 | 10 |
| FZ-111 | Freezer | CV310-B-0242 | v4.2 | 3 | 2026-11-20 | 6667 | 4676 | 0.603 | 0.6042 | 9.4523 | 4.407 | 8.3155 | 10.9757 | v4.2 | 10 |
| FZ-112 | Freezer | CV310-B-0235 | v4.2 | 3 | 2026-11-19 | 6448 | 5948 | 0.591 | 0.5929 | 9.0863 | 5.3198 | 7.9951 | 14.5922 | v4.2 | 10 |
| FZ-113 | Freezer | CV310-B-0217 | v4.2 | 3 | 2026-11-18 | 6897 | 4753 | 0.601 | 0.6003 | 10 | 4.3198 | 8.802 | 11.9059 | v4.2 | 10 |
| FZ-116 | Freezer | CV310-B-0233 | v4.2 | 3 | 2026-11-20 | 6152 | 5515 | 0.604 | 0.6021 | 9 | 5.3147 | 7.9179 | 13.2271 | v4.2 | 10 |
| FZ-117 | Freezer | CV310-B-0289 | v4.2 | 3 | 2026-11-16 | 2530 | 3165 | 0.618 | 0.6187 | 10.1235 | 6.3333 | 8.9015 | 12.8916 | v4.2 | 10 |
| FZ-119 | Freezer | CV310-B-0284 | v4.2 | 3 | 2026-11-16 | 2774 | 2709 | 0.621 | 0.6229 | 9.6061 | 5.2242 | 8.4483 | 10.1281 | v4.2 | 10 |
| FZ-120 | Freezer | CV310-B-0281 | v4.2 | 3 | 2026-11-17 | 2688 | 3033 | 0.619 | 0.6185 | 9.372 | 4.872 | 8.2475 | 11.7871 | v4.2 | 10 |
| FZ-123 | Freezer | CV310-B-0261 | v4.2 | 3 | 2026-11-20 | 6967 | 5931 | 0.602 | 0.5972 | 9.7385 | 5.559 | 8.5714 | 13.7291 | v4.2 | 10 |
| FZ-124 | Freezer | CV310-B-0208 | v4.2 | 3 | 2026-11-19 | 6653 | 7315 | 0.587 | 0.5885 | 9.6633 | 7.4133 | 8.5 | 16.6127 | v4.2 | 10 |
| FZ-125 | Freezer | CV310-A-0146 | v4.2 | 3 | 2026-11-20 | 9436 | 5905 | 0.592 | 0.5928 | 9.8731 | 4.6497 | 8.6892 | 10.7432 | v4.2 | 10 |
| FZ-126 | Freezer | CV310-B-0256 | v4.2 | 3 | 2026-11-19 | 6301 | 6686 | 0.588 | 0.5897 | 9.2396 | 5.9115 | 8.133 | 17.3793 | v4.2 | 10 |
| FZ-127 | Freezer | CV310-B-0262 | v4.2 | 3 | 2026-11-18 | 7167 | 5430 | 0.603 | 0.6016 | 10.241 | 4.8615 | 9.0099 | 13.6108 | v4.2 | 10 |
| FZ-128 | Freezer | CV310-B-0224 | v4.2 | 3 | 2026-11-18 | 6979 | 4857 | 0.606 | 0.6052 | 9.7358 | 4.7409 | 8.5659 | 10.8634 | v4.2 | 10 |
| FZ-130 | Freezer | CV310-B-0220 | v4.2 | 3 | 2026-11-19 | 6984 | 6181 | 0.596 | 0.5953 | 10.2642 | 6.4197 | 9.0296 | 13.8867 | v4.2 | 10 |
| FZ-131 | Freezer | CV310-B-0257 | v4.2 | 3 | 2026-11-18 | 6928 | 4769 | 0.606 | 0.6062 | 9.759 | 4.5179 | 8.5902 | 11.1024 | v4.2 | 10 |
| FZ-133 | Freezer | CV310-B-0216 | v4.2 | 3 | 2026-11-20 | 6879 | 5038 | 0.603 | 0.6014 | 9.8782 | 4.8325 | 8.6897 | 11.8473 | v4.2 | 10 |
| FZ-134 | Freezer | CV310-B-0205 | v4.2 | 3 | 2026-11-20 | 6545 | 3983 | 0.617 | 0.6148 | 9.4643 | 4.3367 | 8.3284 | 8.2794 | v4.2 | 10 |
| CL-201 | Cooler | CV310-B-0264 | v4.1 | 3 | 2026-11-16 | 6645 | 5505 | 0.633 | 0.6314 | 9.5641 | 5.2051 | 8.4138 | 13.3103 | v4.1 | 3 |
| CL-202 | Cooler | CV310-B-0206 | v4.2 | 3 | 2026-11-18 | 6465 | 4882 | 0.599 | 0.6006 | 9.057 | 4.0518 | 7.9704 | 12.6847 | v4.1 | 3 |
| CL-204 | Cooler | CV310-B-0234 | v4.2 | 3 | 2026-11-18 | 6264 | 5748 | 0.604 | 0.6042 | 9.0783 | 5.2831 | 7.9901 | 14.33 | v4.1 | 3 |
| CL-205 | Cooler | CV310-B-0258 | v4.2 | 3 | 2026-11-18 | 6410 | 5375 | 0.601 | 0.6023 | 9.3869 | 5.603 | 8.2624 | 12.0347 | v4.1 | 3 |
| CL-206 | Cooler | CV310-B-0244 | v4.2 | 3 | 2026-11-16 | 7140 | 4353 | 0.606 | 0.6059 | 10.114 | 3.9585 | 8.8945 | 10.7286 | v4.1 | 3 |
| CL-207 | Cooler | CV310-A-0160 | v4.1 | 3 | 2026-11-18 | 9600 | 8436 | 0.618 | 0.6169 | 10.0402 | 6.8442 | 8.8358 | 14.7512 | v4.1 | 3 |
| CL-209 | Cooler | CV310-A-0142 | v4.1 | 3 | 2026-11-18 | 9130 | 7643 | 0.622 | 0.6207 | 9.8426 | 6.0203 | 8.6601 | 14.7291 | v4.1 | 3 |
| CL-210 | Cooler | CV310-B-0246 | v4.1 | 3 | 2026-11-16 | 6346 | 5195 | 0.629 | 0.6298 | 9.0408 | 5.2296 | 7.9552 | 11.6169 | v4.1 | 3 |
| CL-211 | Cooler | CV310-A-0135 | v4.1 | 3 | 2026-11-20 | 9403 | 10095 | 0.623 | 0.6216 | 10.0365 | 7.2917 | 8.8382 | 21.1961 | v4.1 | 3 |
| CL-212 | Cooler | CV310-B-0232 | v4.2 | 3 | 2026-11-20 | 7024 | 4534 | 0.609 | 0.6091 | 10.2552 | 4.2865 | 9.0244 | 11.0683 | v4.1 | 3 |
| CL-214 | Cooler | CV310-A-0144 | v4.1 | 3 | 2026-11-19 | 8549 | 7272 | 0.614 | 0.6146 | 9.15 | 5.16 | 8.0485 | 15.6845 | v4.1 | 3 |
| CL-215 | Cooler | CV310-B-0209 | v4.2 | 3 | 2026-11-16 | 6292 | 4836 | 0.598 | 0.6011 | 9.1726 | 4.8731 | 8.07 | 11.17 | v4.1 | 3 |
| CL-216 | Cooler | CV310-A-0127 | v4.1 | 3 | 2026-11-18 | 9162 | 8794 | 0.619 | 0.6181 | 9.801 | 7.4847 | 8.6238 | 14.8564 | v4.1 | 3 |
| CL-217 | Cooler | CV310-B-0213 | v4.2 | 3 | 2026-11-20 | 6661 | 6594 | 0.588 | 0.5917 | 9.5867 | 5.7347 | 8.4384 | 16.9704 | v4.1 | 3 |
| CL-218 | Cooler | CV310-B-0252 | v4.2 | 3 | 2026-11-16 | 7156 | 6151 | 0.594 | 0.5921 | 10.1897 | 5.2103 | 8.97 | 16.13 | v4.1 | 3 |
| CL-219 | Cooler | CV310-A-0159 | v4.1 | 3 | 2026-11-20 | 9465 | 7063 | 0.612 | 0.6149 | 10.1276 | 6.0204 | 8.9113 | 11.8177 | v4.1 | 3 |
| CL-220 | Cooler | CV310-A-0148 | v4.1 | 3 | 2026-11-20 | 9166 | 6788 | 0.625 | 0.624 | 9.8586 | 5.0808 | 8.6798 | 13.803 | v4.1 | 3 |
| CL-221 | Cooler | CV310-A-0163 | v4.1 | 3 | 2026-11-16 | 8562 | 5378 | 0.621 | 0.6229 | 9.1472 | 4.3198 | 8.0498 | 9.9602 | v4.1 | 3 |
| CL-222 | Cooler | CV310-A-0139 | v4.1 | 3 | 2026-11-20 | 8742 | 7905 | 0.625 | 0.6233 | 9.1979 | 6.1979 | 8.0976 | 14.5707 | v4.1 | 3 |
| CL-223 | Cooler | CV310-B-0251 | v4.2 | 3 | 2026-11-20 | 6627 | 6001 | 0.604 | 0.6002 | 9.5803 | 5.0777 | 8.4335 | 15.7882 | v4.1 | 3 |
| CL-224 | Cooler | CV310-B-0260 | v4.2 | 3 | 2026-11-18 | 6261 | 4214 | 0.609 | 0.6098 | 9.1134 | 4.4485 | 8.0199 | 9.2488 | v4.1 | 3 |
| CL-227 | Cooler | CV310-A-0122 | v4.1 | 3 | 2026-11-17 | 9590 | 5188 | 0.623 | 0.6229 | 10.2132 | 4.2538 | 8.9851 | 9.2488 | v4.1 | 3 |
| CL-230 | Cooler | CV310-B-0254 | v4.1 | 3 | 2026-11-20 | 6418 | 4991 | 0.626 | 0.6286 | 9.0051 | 4.5969 | 7.9268 | 11.8439 | v4.1 | 3 |
| DK-301 | Dock | CV310-A-0118 | v4.1 | 10 | 2026-11-19 | 9339 | 6885 | 0.619 | 0.6184 | 9.5 | 7.0047 | 8.3599 | 17.5238 | v4.1 | 10 |
| DK-302 | Dock | CV310-B-0237 | v4.1 | 10 | 2026-11-20 | 7242 | 3016 | 0.628 | 0.6298 | 9.8525 | 4.103 | 8.6701 | 10.2647 | v4.1 | 10 |
| DK-303 | Dock | CV310-A-0153 | v4.1 | 10 | 2026-11-20 | 8833 | 7114 | 0.621 | 0.6206 | 8.9227 | 7.185 | 7.8519 | 17.9749 | v4.1 | 10 |
| DK-304 | Dock | CV310-B-0238 | v4.2 | 10 | 2026-11-17 | 7258 | 3148 | 0.619 | 0.6205 | 9.9977 | 4.3364 | 8.7979 | 10.8486 | v4.1 | 10 |
| DK-305 | Dock | CV310-B-0214 | v4.2 | 10 | 2026-11-17 | 7299 | 3818 | 0.624 | 0.6224 | 10.0117 | 5.2383 | 8.8102 | 13.1048 | v4.1 | 10 |
| DK-306 | Dock | CV310-B-0226 | v4.2 | 10 | 2026-11-19 | 6371 | 5101 | 0.619 | 0.6179 | 8.9742 | 7.1831 | 7.8972 | 17.9701 | v4.1 | 10 |
| DK-307 | Dock | CV310-A-0128 | v4.1 | 10 | 2026-11-20 | 9240 | 4860 | 0.631 | 0.6303 | 9.4871 | 4.9906 | 8.3486 | 12.4852 | v4.1 | 10 |
| DK-308 | Dock | CV310-A-0161 | v4.1 | 10 | 2026-11-16 | 8789 | 6761 | 0.623 | 0.6234 | 9.0615 | 6.9693 | 7.974 | 17.4352 | v4.1 | 10 |
| DK-309 | Dock | CV310-B-0228 | v4.2 | 10 | 2026-11-16 | 6615 | 4933 | 0.621 | 0.619 | 9 | 6.7103 | 7.9199 | 16.7874 | v4.1 | 10 |
| DK-310 | Dock | CV310-B-0255 | v4.2 | 10 | 2026-11-18 | 7138 | 4750 | 0.624 | 0.6209 | 9.9694 | 6.6353 | 8.773 | 16.5997 | v4.1 | 10 |

… (47 more rows and more columns in the original file)

**Sheet: 23 stacks**

| The 23 removed stacks, by group |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the stack removal log, with firmware and timer from the fleet register. SR-010 (DR-403, accident) is the comparison stack, not one of the 23. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Date pulled | Unit | Zone | Stack S/N | Batch | Hours | Starts | Firmware at removal | Timer at removal (min) | Last good V at 1.0 A/cm² | Lowest cell V | Lowest cell no. | Group | Examined by | Voltage expected from its own trend (V) |
| SR-001 | 2025-12-29 | FZ-119 | Freezer | CV310-B-0240 | B | 3994 | 2172 | v4.1 | 10 | 0.641 | -0.14 | 60 | A Freezing | Corvane RGA-26-0093 | 0.6421 |
| SR-002 | 2025-12-29 | FZ-120 | Freezer | CV310-B-0247 | B | 3570 | 1857 | v4.1 | 10 | 0.649 | 0.02 | 1 | A Freezing | Not examined | 0.6498 |
| SR-003 | 2026-01-12 | FZ-104 | Freezer | CV310-B-0253 | B | 3883 | 1678 | v4.1 | 10 | 0.649 | 0.07 | 1 | A Freezing | Not examined | 0.6487 |
| SR-004 | 2026-02-06 | FZ-117 | Freezer | CV310-B-0243 | B | 4502 | 2820 | v4.1 | 10 | 0.643 | -0.11 | 60 | A Freezing | KEL S5 | 0.6429 |
| SR-005 | 2026-06-18 | DR-426 | Dry | CV310-A-0129 | A | 8097 | 5973 | v4.1 | 3 | 0.568 | 0.551 | 6 | B June fuel | KEL S7 (bench) | 0.6213 |
| SR-006 | 2026-06-19 | FZ-118 | Freezer | CV310-B-0229 | B | 5028 | 4674 | v4.2 | 3 | 0.582 | 0.565 | 34 | B June fuel | KEL S8 (bench) | 0.6223 |
| SR-007 | 2026-06-23 | DK-315 | Dock | CV310-A-0126 | A | 8251 | 6070 | v4.1 | 10 | 0.573 | 0.556 | 33 | B June fuel | KEL S9 (bench) | 0.6227 |
| SR-008 | 2026-06-25 | CL-203 | Cooler | CV310-A-0112 | A | 8144 | 6200 | v4.1 | 3 | 0.568 | 0.551 | 51 | B June fuel | KEL S10 (bench) | 0.6215 |
| SR-009 | 2026-08-27 | CL-208 | Cooler | CV310-A-0140 | A | 8463 | 8570 | v4.2 | 3 | 0.584 | 0.567 | 30 | C Start wear | KEL S1 | 0.5867 |
| SR-010 | 2026-10-06 | DR-403 | Dry | CV310-A-0138 | A | 9134 | 7487 | v4.1 | 3 | 0.624 | 0.609 | 33 | Comparison | KEL S6 | 0.6227 |
| SR-011 | 2026-10-16 | CL-226 | Cooler | CV310-B-0230 | B | 5842 | 7189 | v4.2 | 3 | 0.584 | 0.564 | 54 | C Start wear | KEL S4 | 0.5874 |
| SR-012 | 2026-10-20 | FZ-114 | Freezer | CV310-A-0117 | A | 8952 | 7079 | v4.2 | 3 | 0.584 | 0.569 | 24 | C Start wear | KEL S2 | 0.5847 |
| SR-013 | 2026-10-22 | FZ-132 | Freezer | CV310-B-0263 | B | 6602 | 7301 | v4.2 | 3 | 0.581 | 0.561 | 11 | C Start wear | KEL S3 | 0.5871 |
| SR-014 | 2026-10-26 | CL-225 | Cooler | CV310-B-0227 | B | 6545 | 8084 | v4.2 | 3 | 0.583 | 0.569 | 15 | C Start wear | Corvane RGA-26-0093 | 0.5833 |
| SR-015 | 2026-10-27 | FZ-108 | Freezer | CV310-B-0204 | B | 6348 | 8066 | v4.2 | 3 | 0.583 | 0.568 | 54 | C Start wear | Corvane RGA-26-0093 | 0.5809 |
| SR-016 | 2026-11-11 | FZ-115 | Freezer | CV310-B-0239 | B | 6289 | 6602 | v4.2 | 3 | 0.582 | 0.567 | 27 | C Start wear | Not examined | 0.5893 |
| SR-017 | 2026-11-16 | CL-213 | Cooler | CV310-A-0164 | A | 9328 | 7747 | v4.2 | 3 | 0.583 | 0.566 | 51 | C Start wear | Not examined | 0.5847 |
| SR-018 | 2026-11-16 | CL-228 | Cooler | CV310-B-0267 | B | 6461 | 7517 | v4.2 | 3 | 0.584 | 0.567 | 26 | C Start wear | Not examined | 0.5877 |
| SR-019 | 2026-11-16 | FZ-121 | Freezer | CV310-B-0236 | B | 6447 | 7770 | v4.2 | 3 | 0.583 | 0.568 | 27 | C Start wear | Not examined | 0.5819 |
| SR-020 | 2026-11-16 | FZ-122 | Freezer | CV310-B-0249 | B | 6404 | 7424 | v4.2 | 3 | 0.584 | 0.565 | 12 | C Start wear | Not examined | 0.5842 |
| SR-021 | 2026-11-16 | FZ-129 | Freezer | CV310-B-0207 | B | 6533 | 7405 | v4.2 | 3 | 0.584 | 0.565 | 18 | C Start wear | Not examined | 0.5844 |
| SR-022 | 2026-11-25 | FZ-105 | Freezer | CV310-A-0113 | A | 8661 | 8409 | v4.2 | 3 | 0.584 | 0.567 | 34 | C Start wear | Not examined | 0.5834 |
| SR-023 | 2026-11-27 | CL-229 | Cooler | CV310-B-0219 | B | 6393 | 7217 | v4.2 | 3 | 0.583 | 0.561 | 23 | C Start wear | Not examined | 0.5864 |
| SR-024 | 2026-11-30 | FZ-102 | Freezer | CV310-B-0211 | B | 6985 | 7601 | v4.2 | 3 | 0.583 | 0.567 | 42 | C Start wear | Not examined | 0.5809 |
| Count | Freezer | Cooler | Dock | Dry | Total | Batch A | Batch B |   |   |   |   |   |   |   |   |
| A Freezing | 4 | 0 | 0 | 0 | 4 | 0 | 4 |   |   |   |   |   |   |   |   |
| B June fuel | 1 | 1 | 1 | 1 | 4 | 3 | 1 |   |   |   |   |   |   |   |   |
| C Start wear | 9 | 6 | 0 | 0 | 15 | 4 | 11 |   |   |   |   |   |   |   |   |
| All 23 | 14 | 7 | 1 | 1 | 23 | 7 | 16 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Start wear**

| How much of the loss came from the firmware and how much from the timer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For each of the 15 worn stacks: cell voltage on the day it was pulled, as run, and as it would have been with the other combinations. Same truck, same days, its own start rate on the 10 min timer before April. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Unit | Zone | Batch | Hours | Starts | Days on v4.2 to removal | Fitted V when v4.2 loaded | Hours since v4.2 | Starts since v4.2 | Hours/day at 10 min | Starts/day at 10 min | As run: v4.2, 3 min (V) | v4.2, timer left at 10 (V) | v4.1, 3 min timer (V) | v4.1, timer left at 10 (V) |
| SR-009 | CL-208 | Cooler | A | 8463 | 8570 | 133 | 0.6267 | 1144.2 | 2952.2 | 9.7083 | 7.276 | 0.5867 | 0.6099 | 0.6186 | 0.6204 |
| SR-011 | CL-226 | Cooler | B | 5842 | 7189 | 190 | 0.6401 | 1507.3 | 3883.8 | 8.9482 | 6.6839 | 0.5874 | 0.618 | 0.6294 | 0.6318 |
| SR-012 | FZ-114 | Freezer | A | 8952 | 7079 | 225 | 0.63 | 1976.2 | 3117.3 | 9.768 | 5.5464 | 0.5847 | 0.6062 | 0.6184 | 0.6197 |
| SR-013 | FZ-132 | Freezer | B | 6602 | 7301 | 220 | 0.6412 | 1952.8 | 3849.7 | 9.9133 | 7.3571 | 0.5871 | 0.613 | 0.6288 | 0.6305 |
| SR-014 | CL-225 | Cooler | B | 6545 | 8084 | 199 | 0.6404 | 1661.7 | 4205.4 | 9.4359 | 7.359 | 0.5833 | 0.6153 | 0.6287 | 0.6311 |
| SR-015 | FZ-108 | Freezer | B | 6348 | 8066 | 225 | 0.6438 | 1849.6 | 4617 | 9.1777 | 7.0406 | 0.5809 | 0.6164 | 0.6308 | 0.6336 |
| SR-016 | FZ-115 | Freezer | B | 6289 | 6602 | 238 | 0.6403 | 1989.4 | 3578.2 | 9.3354 | 6.4634 | 0.5893 | 0.6129 | 0.628 | 0.6295 |
| SR-017 | CL-213 | Cooler | A | 9328 | 7747 | 217 | 0.6281 | 1862.6 | 2994.3 | 9.7047 | 6.114 | 0.5847 | 0.6037 | 0.6171 | 0.6181 |
| SR-018 | CL-228 | Cooler | B | 6461 | 7517 | 214 | 0.6383 | 1706.3 | 3645.9 | 9.0207 | 7.1865 | 0.5877 | 0.6121 | 0.6271 | 0.6287 |
| SR-019 | FZ-121 | Freezer | B | 6447 | 7770 | 245 | 0.6459 | 2032.1 | 4654.8 | 9.2769 | 6.5487 | 0.5819 | 0.6175 | 0.6322 | 0.6349 |
| SR-020 | FZ-122 | Freezer | B | 6404 | 7424 | 245 | 0.6409 | 1965.4 | 4067.5 | 8.9639 | 6.7784 | 0.5842 | 0.6121 | 0.6282 | 0.6301 |
| SR-021 | FZ-129 | Freezer | B | 6533 | 7405 | 245 | 0.6442 | 2005 | 4312.5 | 9.148 | 6.25 | 0.5844 | 0.6168 | 0.631 | 0.6334 |
| SR-022 | FZ-105 | Freezer | A | 8661 | 8409 | 259 | 0.6338 | 2076.2 | 3501.7 | 8.9485 | 6.6649 | 0.5834 | 0.6038 | 0.6213 | 0.6224 |
| SR-023 | CL-229 | Cooler | B | 6393 | 7217 | 235 | 0.6422 | 1912.8 | 4007.2 | 9.1875 | 6.4948 | 0.5864 | 0.6152 | 0.6297 | 0.6317 |
| SR-024 | FZ-102 | Freezer | B | 6985 | 7601 | 259 | 0.6458 | 2318 | 4632.5 | 10.0155 | 6.3731 | 0.5809 | 0.6155 | 0.631 | 0.6334 |
| Average |   |   |   | 7083.53 | 7598.73 | 223.267 | 0.6388 | 1863.97 | 3868 | 9.3702 | 6.6758 | 0.5849 | 0.6126 | 0.6267 | 0.6286 |
| Below 0.585 V on the pull date |   |   |   |   |   |   |   |   |   |   |   |   | 0 | 0 | 0 |
| Would reach 0.585 V before 10,000 h |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average loss after v4.2 was loaded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part of loss |   |   |   | mV | Note |   |   |   |   |   |   |   |   |   |   |
| As run |   |   |   | 53.9113 |   |   |   |   |   |   |   |   |   |   |   |
| Ordinary loss: v4.1 and 10 min timer |   |   |   | 10.1757 | Running hours plus normal start wear |   |   |   |   |   |   |   |   |   |   |
| Added by the timer change alone |   |   |   | 1.9187 | 3 min timer on v4.1 |   |   |   |   |   |   |   |   |   |   |
| Added by the firmware alone |   |   |   | 16.0401 | v4.2 with the timer left at 10 min |   |   |   |   |   |   |   |   |   |   |
| Added only because both were present |   |   |   | 25.7769 | Extra starts, each at the v4.2 rate |   |   |   |   |   |   |   |   |   |   |
| Extra loss above ordinary |   |   |   | 43.7357 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Loss rates**

| Voltage loss per operating hour by zone, firmware and timer, July to November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight from the PM checks, no model: first and last check on each stack after 1 July 2026. Group rate = total volts lost / total hours run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stack S/N | Unit | Zone | Batch | Firmware | Timer (min) | First check | Last check | Hours between | Starts between | Loss (mV) | Loss rate (µV/h) | Starts per hour | Group | Zone | Firmware |
| CV310-A-0113 | FZ-105 | Freezer | A | v4.2 | 3 | 2026-07-20 | 2026-11-20 | 969 | 1795 | 27 | 27.8638 | 1.8524 | Dock, v4.1, 10 min | Dock | v4.1 |
| CV310-A-0114 | DK-311 | Dock | A | v4.2 | 10 | 2026-07-23 | 2026-11-18 | 1078 | 688 | 14 | 12.987 | 0.6382 | Dry, v4.1, 10 min | Dry | v4.1 |
| CV310-A-0115 | DR-402 | Dry | A | v4.1 | 3 | 2026-07-21 | 2026-11-20 | 1050 | 1788 | 3 | 2.8571 | 1.7029 | Dry, v4.1, 3 min | Dry | v4.1 |
| CV310-A-0116 | DR-406 | Dry | A | v4.1 | 3 | 2026-07-21 | 2026-11-18 | 959 | 1533 | 7 | 7.2993 | 1.5985 | Cooler, v4.1, 3 min | Cooler | v4.1 |
| CV310-A-0117 | FZ-114 | Freezer | A | v4.2 | 3 | 2026-07-24 | 2026-09-17 | 473 | 849 | 15 | 31.7125 | 1.7949 | Dock, v4.2, 10 min | Dock | v4.2 |
| CV310-A-0118 | DK-301 | Dock | A | v4.1 | 10 | 2026-07-24 | 2026-11-19 | 1121 | 827 | 5 | 4.4603 | 0.7377 | Freezer, v4.2, 3 min | Freezer | v4.2 |
| CV310-A-0119 | DK-316 | Dock | A | v4.1 | 10 | 2026-07-24 | 2026-11-20 | 1085 | 480 | 8 | 7.3733 | 0.4424 | Cooler, v4.2, 3 min | Cooler | v4.2 |
| CV310-A-0120 | DR-421 | Dry | A | v4.1 | 3 | 2026-07-24 | 2026-10-22 | 806 | 1417 | 8 | 9.9256 | 1.7581 |   |   |   |
| CV310-A-0121 | DR-424 | Dry | A | v4.1 | 10 | 2026-07-21 | 2026-11-16 | 1123 | 792 | 7 | 6.2333 | 0.7053 | Corvane design budget (Manual 9.1): 10,000 h and 20,000 starts |   |   |
| CV310-A-0122 | CL-227 | Cooler | A | v4.1 | 3 | 2026-07-23 | 2026-11-17 | 1051 | 1082 | 7 | 6.6603 | 1.0295 | Voltage available, new to 0.585 V (mV) |   |   |
| CV310-A-0123 | DR-407 | Dry | A | v4.1 | 3 | 2026-07-22 | 2026-11-20 | 1004 | 1560 | 5 | 4.9801 | 1.5538 | Used by 10,000 h (mV) |   |   |
| CV310-A-0124 | DR-427 | Dry | A | v4.1 | 10 | 2026-07-23 | 2026-11-18 | 1074 | 635 | 5 | 4.6555 | 0.5912 | Used by 20,000 starts on v4.1 (mV) |   |   |
| CV310-A-0125 | DK-312 | Dock | A | v4.1 | 10 | 2026-07-24 | 2026-11-19 | 1057 | 693 | 5 | 4.7304 | 0.6556 | Used by 20,000 starts on v4.2 (mV) |   |   |
| CV310-A-0127 | CL-216 | Cooler | A | v4.1 | 3 | 2026-07-21 | 2026-11-18 | 1035 | 1783 | 4 | 3.8647 | 1.7227 | Total on v4.1 (mV) |   |   |
| CV310-A-0128 | DK-307 | Dock | A | v4.1 | 10 | 2026-07-21 | 2026-11-20 | 1157 | 609 | 5 | 4.3215 | 0.5264 | Total on v4.2 (mV) |   |   |
| CV310-A-0130 | DR-408 | Dry | A | v4.1 | 10 | 2026-07-20 | 2026-11-19 | 1251 | 874 | 5 | 3.9968 | 0.6986 |   |   |   |
| CV310-A-0131 | DR-414 | Dry | A | v4.1 | 3 | 2026-07-22 | 2026-11-18 | 1059 | 1558 | 7 | 6.61 | 1.4712 |   |   |   |
| CV310-A-0132 | DR-411 | Dry | A | v4.1 | 10 | 2026-07-21 | 2026-11-18 | 1134 | 629 | 7 | 6.1728 | 0.5547 | Batch check: loss per start on v4.2, fitted separately |   |   |
| CV310-A-0133 | DK-321 | Dock | A | v4.2 | 10 | 2026-07-21 | 2026-11-20 | 1168 | 558 | 11 | 9.4178 | 0.4777 | Batch A (µV/start, ± standard error; calculated outside this workbook) |   |   |
| CV310-A-0134 | DR-409 | Dry | A | v4.1 | 3 | 2026-07-20 | 2026-11-19 | 1092 | 1422 | 6 | 5.4945 | 1.3022 | Batch B (µV/start, ± standard error; calculated outside this workbook) |   |   |
| CV310-A-0135 | CL-211 | Cooler | A | v4.1 | 3 | 2026-07-21 | 2026-11-20 | 1078 | 2586 | 5 | 4.6382 | 2.3989 |   |   |   |
| CV310-A-0136 | DR-422 | Dry | A | v4.1 | 3 | 2026-07-22 | 2026-11-20 | 1023 | 2403 | 10 | 9.7752 | 2.349 | Fit diagnostics (calculated outside this workbook) |   |   |
| CV310-A-0137 | DR-429 | Dry | A | v4.1 | 10 | 2026-07-20 | 2026-11-18 | 1088 | 899 | 8 | 7.3529 | 0.8263 | Readings used |   |   |
| CV310-A-0138 | DR-403 | Dry | A | v4.1 | 3 | 2026-07-20 | 2026-09-17 | 525 | 824 | 4 | 7.619 | 1.5695 | Stacks |   |   |
| CV310-A-0139 | CL-222 | Cooler | A | v4.1 | 3 | 2026-07-20 | 2026-11-20 | 996 | 1792 | 3 | 3.012 | 1.7992 | Scatter of one reading about the fit (mV) |   |   |
| CV310-A-0140 | CL-208 | Cooler | A | v4.2 | 3 | 2026-07-22 | 2026-08-17 | 222 | 599 | 8 | 36.036 | 2.6982 | Lasting step in voltage after June fuel period (mV) |   |   |
| CV310-A-0141 | DR-417 | Dry | A | v4.1 | 10 | 2026-07-21 | 2026-11-17 | 1132 | 639 | 4 | 3.5336 | 0.5645 | Standard error of that step (mV) |   |   |
| CV310-A-0142 | CL-209 | Cooler | A | v4.1 | 3 | 2026-07-24 | 2026-11-18 | 1014 | 1723 | 5 | 4.931 | 1.6992 | Back-test: fit to 31-Jul-2026, forecast of pulls to 30-Nov-2026 |   |   |
| CV310-A-0143 | DR-428 | Dry | A | v4.1 | 10 | 2026-07-24 | 2026-11-16 | 1095 | 865 | 5 | 4.5662 | 0.79 | Back-test: actual pulls for wear in that time |   |   |
| CV310-A-0144 | CL-214 | Cooler | A | v4.1 | 3 | 2026-07-22 | 2026-11-19 | 966 | 1882 | 7 | 7.2464 | 1.9482 | Back-test: forecast but not pulled |   |   |
| CV310-A-0145 | DR-431 | Dry | A | v4.1 | 10 | 2026-07-21 | 2026-11-20 | 1191 | 912 | 6 | 5.0378 | 0.7657 |   |   |   |
| CV310-A-0146 | FZ-125 | Freezer | A | v4.2 | 3 | 2026-07-21 | 2026-11-20 | 1060 | 1311 | 24 | 22.6415 | 1.2368 |   |   |   |
| CV310-A-0147 | DR-430 | Dry | A | v4.1 | 3 | 2026-07-24 | 2026-11-18 | 988 | 2214 | 9 | 9.1093 | 2.2409 |   |   |   |
| CV310-A-0148 | CL-220 | Cooler | A | v4.1 | 3 | 2026-07-20 | 2026-11-20 | 1068 | 1698 | 7 | 6.5543 | 1.5899 |   |   |   |
| CV310-A-0149 | DR-423 | Dry | A | v4.1 | 10 | 2026-07-22 | 2026-11-16 | 1122 | 745 | 3 | 2.6738 | 0.664 |   |   |   |
| CV310-A-0150 | DR-420 | Dry | A | v4.1 | 3 | 2026-07-21 | 2026-11-18 | 1042 | 1688 | 5 | 4.7985 | 1.62 |   |   |   |
| CV310-A-0151 | DR-415 | Dry | A | v4.1 | 10 | 2026-07-24 | 2026-11-19 | 1182 | 529 | 5 | 4.2301 | 0.4475 |   |   |   |
| CV310-A-0152 | DR-404 | Dry | A | v4.1 | 3 | 2026-07-20 | 2026-11-18 | 982 | 1609 | 1 | 1.0183 | 1.6385 |   |   |   |
| CV310-A-0153 | DK-303 | Dock | A | v4.1 | 10 | 2026-07-24 | 2026-11-20 | 1062 | 855 | 4 | 3.7665 | 0.8051 |   |   |   |
| CV310-A-0154 | DR-405 | Dry | A | v4.1 | 10 | 2026-07-20 | 2026-11-19 | 1133 | 597 | 6 | 5.2957 | 0.5269 |   |   |   |
| CV310-A-0155 | FZ-101 | Freezer | A | v4.2 | 3 | 2026-07-22 | 2026-11-18 | 1015 | 1117 | 17 | 16.7488 | 1.1005 |   |   |   |
| CV310-A-0156 | DR-416 | Dry | A | v4.1 | 3 | 2026-07-24 | 2026-11-16 | 952 | 1435 | 7 | 7.3529 | 1.5074 |   |   |   |
| CV310-A-0157 | DR-401 | Dry | A | v4.1 | 10 | 2026-07-21 | 2026-11-16 | 1162 | 799 | 6 | 5.1635 | 0.6876 |   |   |   |
| CV310-A-0158 | DR-425 | Dry | A | v4.1 | 3 | 2026-07-20 | 2026-10-22 | 840 | 924 | 4 | 4.7619 | 1.1 |   |   |   |
| CV310-A-0159 | CL-219 | Cooler | A | v4.1 | 3 | 2026-07-20 | 2026-11-20 | 1096 | 1453 | 9 | 8.2117 | 1.3257 |   |   |   |
| CV310-A-0160 | CL-207 | Cooler | A | v4.1 | 3 | 2026-07-21 | 2026-11-18 | 1060 | 1770 | 5 | 4.717 | 1.6698 |   |   |   |
| CV310-A-0161 | DK-308 | Dock | A | v4.1 | 10 | 2026-07-20 | 2026-11-16 | 1078 | 829 | 7 | 6.4935 | 0.769 |   |   |   |
| CV310-A-0162 | DK-320 | Dock | A | v4.1 | 10 | 2026-07-24 | 2026-11-20 | 1122 | 653 | 3 | 2.6738 | 0.582 |   |   |   |
| CV310-A-0163 | CL-221 | Cooler | A | v4.1 | 3 | 2026-07-22 | 2026-11-16 | 942 | 1165 | 9 | 9.5541 | 1.2367 |   |   |   |
| CV310-A-0164 | CL-213 | Cooler | A | v4.2 | 3 | 2026-07-23 | 2026-10-21 | 769 | 1268 | 20 | 26.0078 | 1.6489 |   |   |   |
| CV310-A-0165 | DR-410 | Dry | A | v4.1 | 3 | 2026-07-23 | 2026-11-19 | 972 | 1717 | 5 | 5.144 | 1.7665 |   |   |   |
| CV310-B-0204 | FZ-108 | Freezer | B | v4.2 | 3 | 2026-07-24 | 2026-10-22 | 727 | 2026 | 27 | 37.1389 | 2.7868 |   |   |   |
| CV310-B-0205 | FZ-134 | Freezer | B | v4.2 | 3 | 2026-07-20 | 2026-11-20 | 1024 | 1018 | 15 | 14.6484 | 0.9941 |   |   |   |
| CV310-B-0206 | CL-202 | Cooler | B | v4.2 | 3 | 2026-07-23 | 2026-11-18 | 940 | 1497 | 21 | 22.3404 | 1.5926 |   |   |   |
| CV310-B-0207 | FZ-129 | Freezer | B | v4.2 | 3 | 2026-07-24 | 2026-10-22 | 725 | 1727 | 24 | 33.1034 | 2.3821 |   |   |   |
| CV310-B-0208 | FZ-124 | Freezer | B | v4.2 | 3 | 2026-07-23 | 2026-11-19 | 1011 | 1977 | 29 | 28.6845 | 1.9555 |   |   |   |
| CV310-B-0209 | CL-215 | Cooler | B | v4.2 | 3 | 2026-07-21 | 2026-11-16 | 952 | 1318 | 21 | 22.0588 | 1.3845 |   |   |   |

… (57 more rows and more columns in the original file)

**Sheet: June fuel**

| June hydrogen: what the sample shows and what the trucks felt |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Lab values from certificates N25-3316 to N26-3140. SAE J2719 limits are from the published standard, which is not in the case file: check against the current edition. |   |   |   |   |   |   |   |   |   |   |
| Constituent (µmol/mol) | N25-3316 23-Sep-25 | N26-0871 24-Mar-26 | N26-1904 18-Jun-26 | N26-2077 08-Jul-26 | N26-3140 14-Oct-26 | SAE J2719 limit | June sample / limit | Content of dry air | Air needed to explain June excess (% of sample) | June value if 0.15 % air got in |
| Nitrogen | 41 | 36 | 1209 | 39 | 44 | 300 | 4.03 | 780800 | 0.1497 | 1210.27 |
| Oxygen | &lt;1 | &lt;1 | 314 | &lt;1 | &lt;1 | 5 | 62.8 | 209500 | 0.1499 | 314 |
| Argon | &lt;1 | &lt;1 | 14 | &lt;1 | &lt;1 | 300 | 0.0467 | 9340 | 0.1499 | 13.9989 |
| Water | 1.2 | 1.4 | 11 | 1.3 | 1.1 | 5 | 2.2 |   |   |   |
| Carbon dioxide | &lt;0.1 | &lt;0.1 | 0.7 | &lt;0.1 | &lt;0.1 | 2 | 0.35 | 430 | 0.1628 | 0.6445 |
| Carbon monoxide | &lt;0.05 | &lt;0.05 | 0.92 | 0.06 | &lt;0.05 | 0.2 | 4.6 | 0.2 | 460 | 0.0003 |
| Ammonia | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | 0.1 |   |   |   |   |
| Total sulfur | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | 0.004 |   |   |   |   |
| CO the air would need to hold to give 0.92 µmol/mol in the sample (ppm) |   |   |   |   |   | 613.822 |   |   |   |   |
| Nitrogen, oxygen, argon and CO2 all call for the same 0.15 % of air. CO would call for hundreds of ppm CO in the room. The CO came with the hydrogen. |   |   |   |   |   |   |   |   |   |   |
| Dip in the PM round of 22 to 26 June, against a line drawn between the checks before and after (mV) |   |   |   |   |   |   |   |   |   |   |
| Group | Checks | Average | Smallest | Largest |   |   |   |   |   |   |
| All trucks checked | 112 | 30.0065 | 20.2654 | 42.7913 |   |   |   |   |   |   |
| Freezer | 32 | 29.6637 | 23.1688 | 42.7913 |   |   |   |   |   |   |
| Cooler | 29 | 29.7879 | 22.3903 | 38.7415 |   |   |   |   |   |   |
| Dock | 21 | 31.2079 | 20.2654 | 37.9459 |   |   |   |   |   |   |
| Dry | 30 | 29.7424 | 22.1094 | 37.679 |   |   |   |   |   |   |
| 2026-06-22 | 25 | 30.6505 |   |   |   |   |   |   |   |   |
| 2026-06-23 | 25 | 29.9197 |   |   |   |   |   |   |   |   |
| 2026-06-24 | 23 | 28.9539 |   |   |   |   |   |   |   |   |
| 2026-06-25 | 19 | 28.6762 |   |   |   |   |   |   |   |   |
| 2026-06-26 | 20 | 31.7842 |   |   |   |   |   |   |   |   |
| KEL bench: 1.0 ppm CO on S7, fall after 3 h (mV) |   | 33 |   |   |   |   |   |   |   |   |
| CO level that the fleet dip points to, in proportion (ppm) |   | 0.9093 |   |   |   |   |   |   |   |   |
| The four stacks pulled in June (V at 1.0 A/cm²) |   |   |   |   |   |   |   |   |   |   |
| Stack | Unit | Tag reading at removal | KEL as received | KEL after 6 h protocol | Expected from own trend | KEL after minus expected (mV) |   |   |   |   |
| CV310-A-0129 | DR-426 | 0.568 | 0.609 | 0.621 | 0.6213 | -0.3374 |   |   |   |   |
| CV310-B-0229 | FZ-118 | 0.582 | 0.612 | 0.621 | 0.6223 | -1.3055 |   |   |   |   |
| CV310-A-0126 | DK-315 | 0.573 | 0.611 | 0.623 | 0.6227 | 0.3046 |   |   |   |   |
| CV310-A-0112 | CL-203 | 0.568 | 0.608 | 0.621 | 0.6215 | -0.5411 |   |   |   |   |

**Sheet: Ammonia**

| Incident 26-0811: did the ammonia reach the fuel cells? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| v4.2 trucks in the freezer (exposed) and the cooler (not exposed). If ammonia had got into the membranes, HFR would rise and voltage would step down after 11 August. |   |   |   |   |   |   |
| Measure | Freezer, 20-24 Jul | Freezer, 17-21 Aug | Change | Cooler v4.2, 20-24 Jul | Cooler v4.2, 17-21 Aug | Change |
| Distance from the wear line (mV). 0 = exactly as hours and starts predict | 0.2375 | -0.1012 | -0.3387 | -0.4892 | 0.1238 | 0.6131 |
| HFR (mΩ·cm²) | 68.2606 | 68.6594 | 0.3988 | 68.36 | 68.58 | 0.22 |
| Step after 11 August, all checks July to November, fitted with hours and starts (mV; calculated outside this workbook) | -0.14 |   |   | -0.13 |   |   |
| Standard error (mV) | 0.29 |   |   | 0.46 |   |   |
| KEL-26-118: ammonium in membrane leachate |   |   |   |   |   |   |
| S2 (FZ-114) and S3 (FZ-132), both in the freezer fleet on 11 August | &lt;0.2 µg/cm² |   |   |   |   |   |
| S1 (CL-208), S4 (CL-226), S6 (DR-403), not exposed | &lt;0.2 µg/cm² |   |   |   |   |   |
| New cell | &lt;0.2 µg/cm² |   |   |   |   |   |
| Freezer stacks pulled before 11 August | 5 |   |   |   |   |   |
| Freezer stacks pulled after 11 August | 9 |   |   |   |   |   |
| All of those after 11 August are in group C, on the same wear line as cooler trucks that were never exposed. |   |   |   |   |   |   |

**Sheet: Hydrogen**

| Hydrogen budget for the timer settings |   |   |   |   |   |
|---|---|---|---|---|---|
| Daily use figures from DC7 maintenance, 9 December 2026. One truck is taken as much like another, as advised. |   |   |   |   |   |
| Item | Value | Unit | How reached |   |   |
| Use with every truck running, all on 10 min | 177 | kg/day | DC7 maintenance |   |   |
| Use with 82 trucks on 3 min | 167 | kg/day | DC7 maintenance |   |   |
| Compressor and storage limit | 170 | kg/day | DC7 maintenance |   |   |
| Trucks moved to 3 min in April | 82 |   | Fleet register |   |   |
| Trucks in the fleet then | 118 |   | Fleet register |   |   |
| Saving per truck, 10 to 3 min | 0.122 | kg/day | (177 - 167) / 82 |   |   |
| Use per truck on 3 min | 1.378 | kg/day |   |   |   |
| Use per truck on 10 min | 1.5 | kg/day |   |   |   |
| Setting, all trucks on the floor | On 3 min | On 10 min | Use, 118 trucks (kg/day) | Use, 117 trucks: DR-403 not replaced (kg/day) | Within 170? |
| Everyone back to 10 min | 0 | 118 | 177 | 175.5 | No |
| As now | 82 | 36 | 167 | 165.622 | Yes |
| Freezer to 10, nothing else changed | 48 | 70 | 171.146 | 169.768 | Only without DR-403 |
| Recommended: freezer 10, dock 10, cooler 3, all dry 3 | 62 | 56 | 169.439 | 168.061 | Yes |
| Reserve: recommended, and dock to 3 as well | 84 | 34 | 166.756 | 165.378 | Yes |
| Use today, 98 trucks running: 63 on 3 min, 35 on 10 min (kg/day) | 139.317 |   |   |   |   |
| Same, with the freezer trucks moved to 10 min | 142.244 |   |   |   |   |
| The limit does not bite until replacement stacks put the parked trucks back on the floor. |   |   |   |   |   |

**Sheet: Teardown**

| Laboratory findings used in the report |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KEL-26-118 sections 3 to 5 and RGA-26-0093. Firmware and timer added from the fleet register: KEL was not told them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stack | Unit | Group | Firmware | Timer (min) | Hours | Starts | V at 1.0 A/cm² | Cathode ECSA (m²/g) | Cathode layer, anode inlet (µm) | Cathode layer, middle (µm) | Cathode layer, anode outlet (µm) | Outlet thinning (%) | Kinetic loss (mV) | Ohmic loss (mV) | Oxygen transport loss (mV) |
| New |   |   |   |   |   |   | 0.665 | 61 | 11 | 11 | 11 | 0 |   |   |   |
| S1 | CL-208 | C | v4.2 | 3 | 8463 | 8570 | 0.583 | 23 | 8.8 | 7.1 | 4.5 | 59.0909 | 30 | 4 | 48 |
| S2 | FZ-114 | C | v4.2 | 3 | 8952 | 7079 | 0.584 | 24 | 9 | 7.4 | 4.8 | 56.3636 | 28 | 4 | 49 |
| S3 | FZ-132 | C | v4.2 | 3 | 6602 | 7301 | 0.582 | 22 | 8.7 | 7 | 4.3 | 60.9091 | 31 | 3 | 49 |
| S4 | CL-226 | C | v4.2 | 3 | 5842 | 7189 | 0.585 | 25 | 9.1 | 7.3 | 4.7 | 57.2727 | 27 | 2 | 51 |
| S6 | DR-403 | Comparison | v4.1 | 3 | 9134 | 7487 | 0.623 | 31 | 10.3 | 10.1 | 9.7 | 11.8182 | 21 | 4 | 17 |
| S5 cell 30 | FZ-117 | A | v4.1 | 10 | 4502 | 2820 |   | 41 | 10.5 | 10.4 | 10.3 | 6.3636 |   |   |   |
| S5 cell 60 | FZ-117 | A | v4.1 | 10 | 4502 | 2820 |   | 38 | 10.4 | 10.2 | 9.9 | 10 |   |   |   |
| 0227 (RGA) | CL-225 | C | v4.2 | 3 | 6545 | 8084 | 0.583 |   | 9 |   | 4 to 5 |   |   |   |   |
| 0204 (RGA) | FZ-108 | C | v4.2 | 3 | 6348 | 8066 | 0.582 |   | 9 |   | 4 to 5 |   |   |   |   |

… (more columns in the original file)

**Sheet: Work orders**

| Work orders used as evidence |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Extracted from the DC7 work order list, October 2025 to November 2026. |   |   |   |   |   |   |   |   |
| WO | Date | Unit | Zone | Fault code | Work done | Used for | Count |   |
| 731662 | 2025-11-18 | FZ-112 | Freezer | E-12 | E-12 cold start timeout, towed to vestibule, started after 2 h | No start in freezer | No start in freezer, all | 14 |
| 731764 | 2025-12-03 | FZ-127 | Freezer | E-12 | E-12, warmed in vestibule, OK | No start in freezer | of which after v4.2 (9 March 2026) | 0 |
| 731849 | 2025-12-11 | FZ-109 | Freezer | E-12 | E-12, warmed in vestibule, OK | No start in freezer | June low power, work orders | 41 |
| 731863 | 2025-12-16 | FZ-131 | Freezer | E-12 | E-12 x2, warmed, OK | No start in freezer | Freezer | 10 |
| 732014 | 2025-12-29 | FZ-110 | Freezer | E-12 | No start after shutdown, warmed 4 h, started, cells level | No start in freezer | Cooler | 12 |
| 732049 | 2025-12-29 | FZ-119 | Freezer | E-12 | Left in FZ-2 over Christmas shutdown 24-28 Dec. No start Mon 0500. Tried 6 restarts, E-12 then E-31 cell 60. Stack pulled | No start in freezer | Dock | 10 |
| 732064 | 2025-12-29 | FZ-120 | Freezer | E-12 | Left in FZ-2 over Christmas shutdown with FZ-119. No start, 4 restarts, E-31 cell 1. Stack pulled | No start in freezer | Dry | 9 |
| 732172 | 2026-01-07 | FZ-103 | Freezer | E-12 | E-12, warmed in vestibule, OK | No start in freezer |   |   |
| 732263 | 2026-01-12 | FZ-104 | Freezer | E-31 | Parked FZ-1 Sat 1400 to Mon 0500, shut off. E-12 x3, then E-31 cells 1 and 2. Ice at anode drain. Stack pulled | No start in freezer |   |   |
| 732534 | 2026-01-20 | FZ-124 | Freezer | E-12 | E-12, drain heater checked OK, warmed, OK | No start in freezer |   |   |
| 732637 | 2026-01-26 | FZ-130 | Freezer | E-12 | E-12 x2, warmed, OK | No start in freezer |   |   |
| 732782 | 2026-02-06 | FZ-117 | Freezer | E-31 | Left in aisle overnight, shut off, approx 9 h. Restarted after 5 tries, ran 10 min, E-31 cell 60. Stack pulled | No start in freezer |   |   |
| 732940 | 2026-02-12 | FZ-133 | Freezer | E-12 | E-12, warmed in vestibule, OK | No start in freezer |   |   |
| 733128 | 2026-02-23 | FZ-111 | Freezer | E-12 | E-12, warmed, OK | No start in freezer |   |   |
| 735518 | 2026-06-17 | CL-225 | Cooler | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735531 | 2026-06-17 | DK-316 | Dock | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735555 | 2026-06-17 | DR-416 | Dry | E-44 | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735570 | 2026-06-17 | FZ-104 | Freezer | - | Low voltage warning on display, cleared | June low power |   |   |
| 735615 | 2026-06-17 | FZ-114 | Freezer | E-44 | Low voltage warning on display, cleared | June low power |   |   |
| 735667 | 2026-06-18 | DK-311 | Dock | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735683 | 2026-06-18 | DR-406 | Dry | - | Slow travel with load, checked, put back in service | June low power |   |   |
| 735710 | 2026-06-18 | DR-426 | Dry | E-44 | Low power, E-44 repeat. Stack pulled for test | June low power |   |   |
| 735717 | 2026-06-18 | SITE | Site | - | H2 sample taken at dispenser 2 for lab. Regulator adapter O-ring nicked, taped, replaced after | Site event |   |   |
| 735732 | 2026-06-19 | DR-423 | Dry | E-44 | Operator reports weak lift, no fault found | June low power |   |   |
| 735763 | 2026-06-19 | FZ-118 | Freezer | E-44 | Low power, E-44 repeat. Stack pulled for test | June low power |   |   |
| 735768 | 2026-06-19 | FZ-133 | Freezer | E-44 | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735772 | 2026-06-20 | CL-219 | Cooler | E-44 | Low power on lift. Swapped operator to spare. OK following week | June low power |   |   |
| 735808 | 2026-06-20 | CL-222 | Cooler | E-44 | Low voltage warning on display, cleared | June low power |   |   |
| 735811 | 2026-06-20 | DK-305 | Dock | E-44 | Low voltage warning on display, cleared | June low power |   |   |
| 735835 | 2026-06-22 | CL-213 | Cooler | E-44 | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735843 | 2026-06-22 | CL-216 | Cooler | - | Slow travel with load, checked, put back in service | June low power |   |   |
| 735858 | 2026-06-22 | CL-221 | Cooler | - | Operator reports weak lift, no fault found | June low power |   |   |
| 735896 | 2026-06-22 | CL-224 | Cooler | - | Low voltage warning on display, cleared | June low power |   |   |
| 735911 | 2026-06-22 | CL-229 | Cooler | - | Slow travel with load, checked, put back in service | June low power |   |   |
| 735922 | 2026-06-22 | DK-310 | Dock | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735949 | 2026-06-22 | DK-317 | Dock | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 735969 | 2026-06-22 | DR-420 | Dry | - | Low power on lift. Swapped operator to spare. OK following week | June low power |   |   |
| 735994 | 2026-06-22 | FZ-129 | Freezer | E-44 | Operator reports weak lift, no fault found | June low power |   |   |
| 736006 | 2026-06-23 | DK-315 | Dock | E-44 | Low power, E-44 repeat. Stack pulled for test | June low power |   |   |
| 736042 | 2026-06-23 | DR-415 | Dry | - | Operator reports weak lift, no fault found | June low power |   |   |
| 736068 | 2026-06-23 | DR-431 | Dry | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 736073 | 2026-06-23 | FZ-119 | Freezer | E-44 | Low power on lift. Swapped operator to spare. OK following week | June low power |   |   |
| 736096 | 2026-06-24 | CL-210 | Cooler | E-44 | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 736110 | 2026-06-24 | CL-211 | Cooler | E-44 | Operator reports weak lift, no fault found | June low power |   |   |
| 736137 | 2026-06-24 | DK-304 | Dock | - | Operator reports weak lift, no fault found | June low power |   |   |
| 736175 | 2026-06-24 | DK-314 | Dock | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 736208 | 2026-06-24 | DR-410 | Dry | E-44 | Slow travel with load, checked, put back in service | June low power |   |   |
| 736238 | 2026-06-24 | FZ-109 | Freezer | E-44 | Low voltage warning on display, cleared | June low power |   |   |
| 736245 | 2026-06-24 | FZ-117 | Freezer | E-44 | Low power on lift. Swapped operator to spare. OK following week | June low power |   |   |
| 736249 | 2026-06-24 | FZ-130 | Freezer | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 736285 | 2026-06-25 | CL-201 | Cooler | - | Sluggish. Air filter OK, coolant OK | June low power |   |   |
| 736312 | 2026-06-25 | CL-203 | Cooler | E-44 | Low power, E-44 repeat. Stack pulled for test | June low power |   |   |
| 736330 | 2026-06-25 | DK-320 | Dock | - | Operator reports weak lift, no fault found | June low power |   |   |
| 736361 | 2026-06-25 | DR-427 | Dry | - | Operator reports weak lift, no fault found | June low power |   |   |
| 736401 | 2026-06-25 | FZ-131 | Freezer | - | Slow travel with load, checked, put back in service | June low power |   |   |
| 736433 | 2026-06-26 | DK-318 | Dock | E-44 | Low power on lift. Swapped operator to spare. OK following week | June low power |   |   |
| 736900 | 2026-08-11 | SITE | Site | - | Ammonia alarm FZ-2 valve station, peak 14 ppm, freezer trucks moved out 0910 to 1225. Valve packing replaced by refrigeration. See incident 26-0811 | Site event |   |   |

… (16 more rows in the original file)

… (2 more sheets in the original file: Stacks, PM data)

## ER-2026-041\_investigation\_report.docx

[Open the file](output/ER-2026-041_investigation_report.docx) · Word document, 790 KB

| Report       | ER-2026-041, Draft A                                                                                          | Site                       | DC7 Perishables, Allentown, PA |
|--------------|---------------------------------------------------------------------------------------------------------------|----------------------------|--------------------------------|
| Date         | 12 December 2026                                                                                              | Data to                    | 30 November 2026               |
| Distribution | J. Andrews and steering group; S. Salazar; R. White, Corvane Power Systems; L. Mason, Tri-Rivers Gas Products | Author, reviewer, approval | See page 3, open for signature |

Table 1. What to do with the trucks, zone by zone

Summary

We removed 23 fuel cell stacks from DC7 trucks between 29 December 2025 and 30 November 2026. There was no single cause. They fall into three groups, and four of the 23 are not damaged.

- **Fifteen wore out early (August to November).** In March and April we loaded Corvane’s firmware v4.2, on Corvane’s recommendation. It leaves air in the stack at shutdown, and each start then does about ten times the damage it did on v4.1. Our own change of the idle timer from 10 to 3 minutes more than doubled the number of starts. On v4.1 that change does little harm. On v4.2 it doubled the rate of wear.

- **Four froze (December to February).** We left these trucks shut off in the freezer for between 9 and 111 hours. Corvane’s limit for the firmware then in use was 30 minutes.

- **Four were never damaged (June).** Tri-Rivers supplied hydrogen from an alternate fill point from 15 to 27 June. Our sample of 18 June had carbon monoxide at 4.6 times the limit. It weakened trucks across the building, and they recovered on clean hydrogen. The laboratory restored all four stacks, and they can go back into trucks.

The ammonia leak of 11 August did not harm the fuel cells. The build records show no manufacturing fault, and nothing else we found points to one.

**Running trucks.** Put the cooler and dock trucks back on v4.1 now. Keep the freezer trucks on v4.2, because v4.1 would freeze, and set their timers back to 10 minutes. Leave the dry trucks on v4.1. These changes should be in place by 31 December, before the steering group meets.

**Order 40 replacement stacks, in one order, by 29 January.** Fifteen are for trucks already parked and 23 for running trucks that we expect to reach the end of stack life by 30 June, with two spare. If the firmware and timer changes wait until after 12 January, order 45. If nothing changes, the need is about 48.

**The full fleet cannot be back by Easter (28 March).** Stacks take 16 weeks. Ordered on 12 January, they arrive on 4 May. We expect about 28 trucks to be without a stack at Easter, against 12 rental trucks on hire.

Decisions and actions at a glance

The steering group is asked to approve three things on 12 January: the stack order, cover for the trucks that will be short until it arrives, and the approach to Corvane and Tri-Rivers. Three other actions cannot wait for that meeting. Table 1 gives the answer for each zone and Table 2 the part each party had. Section 9 has every action with its owner and date.

| **Zone**                        | **Running now**            | **Firmware**               | **Idle timer**                         | **Why**                                                                                                                         |
|---------------------------------|----------------------------|----------------------------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| **Freezer, -23 °C (-10 °F)**    | 24, all on v4.2            | Stay on v4.2               | Back to 10 min by 23 December          | v4.1 freezes if shut off for more than 30 min here. Fewer starts is the only lever we have until Corvane offers better firmware |
| **Cooler, 1 °C (34 °F)**        | 23: 10 on v4.2, 13 on v4.1 | All to v4.1 by 31 December | Stay at 3 min                          | No freezing risk. On v4.1 the 3 min timer does little harm                                                                      |
| **Dock, 7 °C (45 °F) or above** | 21: 12 on v4.2, 9 on v4.1  | All to v4.1 by 31 December | Stay at 10 min                         | No freezing risk. Dock v4.2 trucks are wearing at more than twice the v4.1 rate                                                 |
| **Dry, 16 °C (60 °F)**          | 30, all on v4.1            | Stay on v4.1               | 14 trucks from 10 to 3 min by 30 April | Frees the hydrogen that the freezer trucks need at 10 min once the full fleet is back                                           |

Table 2. What part each party had, as far as the engineering shows

| **Group**                           | **Corvane**                                                                                         | **Tri-Rivers**                                                                   | **Stonemill**                                                                                                  |
|-------------------------------------|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| **15 worn by starts**               | **Main cause.** None would have reached the limit on v4.1, with either timer setting                | No part. The June hydrogen left no measurable lasting loss                       | **Contributed.** The 3 min timer is within Corvane’s range, but it multiplied starts that v4.2 had made costly |
| **4 frozen**                        | **Background.** v4.1 leaves water in the stack. Corvane’s bulletin said so after the fourth failure | No part                                                                          | **Main cause.** Parked beyond the limit, then restarted repeatedly                                             |
| **4 weakened in June, not damaged** | No part                                                                                             | **Cause.** Carbon monoxide above the limit in at least the first of two trailers | **Minor.** A damaged seal let air into our sample. The four good stacks were sidelined                         |

Table 3. Evidence used

**Before 12 January.** S. Salazar is asked to release these on receipt of this draft:

- Move the freezer trucks out of the freezer for the Christmas shutdown. They would stand shut off for 87 hours, and the v4.2 limit is 72 hours (recommendation R1).

- Set the freezer timers back to 10 minutes (R2).

- Put the cooler and dock trucks back on v4.1, about three working days for 22 trucks (R3).

Document control

| **Role** | **Name** | **Signature** | **Date** |
|----------|----------|---------------|----------|
| Author   |          |               |          |
| Reviewer |          |               |          |
| Approved |          |               |          |

Table 4. The three groups

| **Revision** | **Date**         | **Note**                                       |
|--------------|------------------|------------------------------------------------|
| Draft A      | 12 December 2026 | First complete draft, for review by S. Salazar |

Table 5. The four frozen stacks

Contents

[1 Background 4](#background)

[2 What was examined 4](#what-was-examined)

[3 Findings: three groups 5](#findings-three-groups)

> [3.1 Winter: four stacks froze 5](#winter-four-stacks-froze)
>
> [3.2 June: carbon monoxide, and no lasting damage 6](#june-carbon-monoxide-and-no-lasting-damage)
>
> [3.3 August to November: fifteen stacks worn out by starts 7](#august-to-november-fifteen-stacks-worn-out-by-starts)
>
> [3.4 Causes we ruled out 10](#causes-we-ruled-out)

[4 What part each party had 10](#what-part-each-party-had)

> [4.1 Corvane 10](#corvane)
>
> [4.2 Tri-Rivers 11](#tri-rivers)
>
> [4.3 Stonemill 11](#stonemill)
>
> [4.4 Points raised by Corvane and Tri-Rivers 11](#points-raised-by-corvane-and-tri-rivers)

[5 The trucks still running 11](#the-trucks-still-running)

> [5.1 Two limits on what we can do 12](#two-limits-on-what-we-can-do)
>
> [5.2 Options compared 12](#options-compared)
>
> [5.3 Zone by zone 12](#zone-by-zone)

[6 Replacement stacks 13](#replacement-stacks)

[7 How sure we are, and what is not settled 14](#how-sure-we-are-and-what-is-not-settled)

[8 Conclusions 15](#conclusions)

[9 Recommendations 15](#recommendations)

[10 References 16](#references)

[Appendix A. The 23 stacks 17](#appendix-a.-the-23-stacks)

[Appendix B. How the wear rates were found 17](#appendix-b.-how-the-wear-rates-were-found)

[Appendix C. Running trucks on v4.2 18](#appendix-c.-running-trucks-on-v4.2)

[Appendix D. Hydrogen certificates 19](#appendix-d.-hydrogen-certificates)

Calculations are in the workbook ER-2026-041_calculations.xlsx. Sheet names are given in the text in quotation marks.

#### Background

DC7 runs fuel cell trucks in four zones. Each has a Corvane FCM-310 power unit, which contains a CV310 stack of 60 cells. The fleet was 118 trucks until DR-403 was written off in October. It works three shifts, six days a week. The stacks came in two batches: A, commissioned March to April 2024, and B, commissioned November to December 2024.

A stack loses voltage slowly as it works. Corvane sets the end of stack life at an average cell voltage of 0.585 V at 1.0 A/cm² and 62 °C (144 °F). The design life is 10,000 operating hours and 20,000 starts (Manual 310-OSM rev F, section 9.1). A new stack gives about 0.665 V, so it has 80 mV to lose.

Three things changed in 2026, close together:

- **Firmware v4.2.** Corvane issued SB-0042 on 16 February, category “Recommended”, with priority for units working or parked below 0 °C (32 °F). We loaded v4.2 in all 34 freezer trucks from 9 to 19 March, in 16 of the 30 cooler trucks from 6 to 16 April, and in 12 of the 22 dock trucks from 4 to 8 May. No dry truck has it.

- **Idle timer.** From 13 to 15 April we cut the idle shutdown timer from 10 to 3 minutes on 82 trucks: freezer, cooler and 18 dry trucks. We did it to save hydrogen. The dock and 14 dry trucks stayed at 10 minutes.

- **Hydrogen.** From 15 to 27 June, Tri-Rivers supplied two trailers from an alternate fill point while its main plant was down.

#### What was examined

Table 3 lists the evidence. Laboratories examined 12 of the 23 stacks, plus the stack from DR-403 as a comparison. DR-403 was scrapped after a rack collision and its stack was working normally, so it is not one of the 23.

| **Source**                                                                   | **What it gives**                                                                                                   |
|------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| DC7 fleet register, 30 November 2026                                         | 118 trucks, 122 stacks, 24 removal tags, and 1,811 four-weekly voltage checks from September 2025                   |
| DC7 work orders, October 2025 to November 2026                               | 345 jobs with fault codes                                                                                           |
| KEL-26-118, 25 November 2026                                                 | Ten stacks: S1 to S6 tested and sectioned, S7 to S10 bench tested. Reports condition only, with no opinion on cause |
| RGA-26-0093, 20 November 2026                                                | Corvane’s analysis of three returned stacks, including build records                                                |
| SB-0042 and Manual 310-OSM rev F                                             | Shutdown and start sequences, parking limits, timer range, design life                                              |
| Certificates N25-3316, N26-0871, N26-1904, N26-2077, N26-3140                | Five hydrogen samples, September 2025 to October 2026                                                               |
| SW-2023-1187 Schedule C                                                      | Stack warranty terms                                                                                                |
| Tri-Rivers, 22 July 2026; DC7 Maintenance, 9 December 2026; incident 26-0811 | Trailer dates and supplier’s position; hydrogen, parking and shutdown facts; ammonia event                          |

Table 6. Average voltage lost by the 15 stacks between the v4.2 load and removal

The voltage checks carry most of the weight. Every truck is checked about every four weeks at the same load and temperature, and the service tool corrects the result to reference conditions. That lets us compare trucks that share a zone, a timer setting and a hydrogen supply but differ in firmware. Appendix B gives the method.

#### Findings: three groups

Figure 1 shows the removals by month. The three groups differ in date, fault code and cell voltage pattern, and in what the laboratories found inside. Table 4 summarises them, and Appendix A lists each stack.

(picture: Stacked columns of stacks removed per month: four frozen December to February, four in June, fifteen worn from August to November, nine of them in November)

Figure 1. Stacks removed by month and group. DR-403 is not included

|                         | **Frozen**                                   | **June hydrogen**                        | **Worn by starts**                             |
|-------------------------|----------------------------------------------|------------------------------------------|------------------------------------------------|
| **Stacks**              | 4                                            | 4                                        | 15                                             |
| **Dates**               | 29 December to 6 February                    | 18 to 25 June                            | 27 August to 30 November                       |
| **Zones**               | Freezer 4                                    | One in each zone                         | Freezer 9, cooler 6                            |
| **Firmware at removal** | v4.1                                         | v4.1 on three, v4.2 on one               | v4.2 on all 15                                 |
| **Fault**               | E-12, E-31: will not start                   | E-44: low power                          | E-44: low power                                |
| **Cells**               | One or two end cells failed, the rest normal | All cells low together                   | All cells low together                         |
| **Voltage before**      | Normal, 0.641 to 0.649 V                     | Normal, 0.623 to 0.625 V in late May     | Falling fast since spring, to 0.581 to 0.584 V |
| **Stack condition**     | Holes in the end cells. Scrap                | Good, 0.621 to 0.623 V on clean hydrogen | Cathode worn away. End of life                 |

Table 7. Points raised, and what the evidence shows

##### Winter: four stacks froze

All four came from freezer trucks on firmware v4.1 that had been parked and shut off in the freezer. Manual section 5.4 says not to leave the unit shut down below 0 °C (32 °F) for more than 30 minutes. It also says to warm a unit that has been left longer for at least 4 hours before starting it, and not to make repeated start attempts. Table 5 shows what happened.

| **Removed** | **Truck** | **Time shut off in the freezer** | **Restarts tried** | **Cells lost**                  | **Source**               |
|-------------|-----------|----------------------------------|--------------------|---------------------------------|--------------------------|
| 29 December | FZ-119    | 111 h, Christmas shutdown        | 6                  | 59 and 60                       | WO 732049, RGA-26-0093   |
| 29 December | FZ-120    | 111 h, Christmas shutdown        | 4                  | 1                               | WO 732064                |
| 12 January  | FZ-104    | 39 h, weekend                    | 3                  | 1 and 2. Ice at the anode drain | WO 732263                |
| 6 February  | FZ-117    | About 9 h, overnight             | 5                  | 59 and 60                       | WO 732782, KEL-26-118 S5 |

Table 8. Options for the running fleet. Hydrogen is for a full fleet of 118 trucks

The voltage history of all four was normal until the day they failed, so this was sudden damage and not wear. Corvane and KEL each opened one stack and found the same thing. The end cells had lost anode catalyst and had pinholes near the anode outlet, while the other 58 cells were sound. In KEL’s stack S5, the anode of cell 60 was down to 1.5 µm from 4.0 µm, and hydrogen crossover was 26 mA/cm² against 1.5 mA/cm² in a sound cell.

Ice blocks the anode outlet of the coldest cells. On restart those cells get no hydrogen, the other cells force current through them, and they destroy their own anode. Each further restart repeats this. We agree with Corvane’s finding on this group.

There were warnings. Between 18 November and 23 February, ten other freezer trucks would not start from cold and recovered after warming. Since v4.2 went in, from 9 March, there has been no freezing fault at all. The firmware did what Corvane released it to do.

##### June: carbon monoxide, and no lasting damage

From 17 to 26 June there were 41 work orders for weak or sluggish trucks, one on each of 41 trucks. They were spread across all four zones, both batches and both firmware versions. In the routine checks of 22 to 26 June, all 112 trucks tested were below their own trend, by 30 mV on average (Figure 2, left). By the next round, 20 to 24 July, they were back on trend.

(picture: Left: every one of 112 trucks read 20 to 43 millivolts low from 22 to 26 June. Right: four stacks recover from about 0.57 to about 0.62 volts)

Figure 2. June. Left, drop in cell voltage against each truck’s own trend. Right, the four stacks removed, before and after clean hydrogen at KEL

The lab certificate for 18 June (N26-1904) shows carbon monoxide at 0.92 µmol/mol. The SAE J2719 limit is 0.2. Carbon monoxide sticks to the anode catalyst and blocks it, and it comes off again on clean hydrogen. KEL showed both halves of this on stack S7. With 1.0 ppm added, the stack lost 33 mV in 3 hours. On clean hydrogen it was back within 1 mV in 2 hours.

**The sample did contain air, but the carbon monoxide did not come from it.** The sampling adapter had a nicked O-ring (WO 735717). Nitrogen, oxygen, argon and carbon dioxide on the certificate all fit one explanation: about 0.15 % of room air in the cylinder (sheet “June fuel”). Tri-Rivers is right about that. Corvane’s remark that oxygen was more than sixty times the limit therefore describes the sample and not the fuel. For the carbon monoxide to have come in with the air, the air would have had to hold about 600 ppm of it, which is far above what people could work in. Ordinary air at that leak rate would add 0.0003 µmol/mol. The fleet also agrees with the certificate: by KEL’s bench result, a 30 mV drop points to about 0.9 ppm.

Tri-Rivers’ own certificate reports carbon monoxide “below 1 ppm”. That does not show the hydrogen met a limit of 0.2.

**The four stacks removed in June are sound.** At KEL they came back to 0.621 to 0.623 V. That is within about 1 mV of what their own history predicts for their age.

**The June hydrogen did not start the later failures.** If it had, trucks on v4.1 would have lost voltage faster afterwards too. They did not. Fitted across the whole fleet, the lasting step in voltage after June is 0.02 mV, with a standard error of 0.16 mV. The stack from DR-403 ran on the same hydrogen for the same two weeks and was still at 0.623 V after 9,134 hours.

##### August to November: fifteen stacks worn out by starts

On v4.1, even with the 3 minute timer, we would expect these 15 stacks to last 12,000 to 15,000 hours. They reached 0.585 V at between 5,842 and 9,328 hours. Every one was on v4.2 with a 3 minute timer. No stack on v4.1 has been removed for wear, with either timer setting.

The cooler shows it most clearly, because half the cooler trucks got v4.2 and half did not. All 30 work in the same zone, had the same timer change in the same week and burned the same hydrogen. Until April the two sets aged in step. After April the v4.2 trucks fell away (Figure 3).

(picture: Line chart of cooler truck voltages. Trucks on v4.1 continue their slow decline after April. Trucks moved to v4.2 decline about four times faster and reach the limit)

Figure 3. Cell voltage of every cooler truck. Thin lines are single trucks, thick lines are averages. The orange average stops in October because trucks were being removed

Figure 4 compares all the combinations in the fleet. Changing only the timer (dry trucks, v4.1) took the loss from 4.7 to 6.0 µV/h. Changing only the firmware (dock trucks, 10 minutes) took it from 4.8 to 11.4 µV/h. With both changes it is 24 to 26 µV/h.

(picture: Bar chart. v4.1 groups lose 4.7 to 6.2 microvolts per hour, dock on v4.2 loses 11.4, freezer and cooler on v4.2 with 3 minute timer lose 23.7 and 25.7)

Figure 4. Voltage lost per operating hour, by zone, firmware and timer. From the voltage checks of July to November (sheet “Loss rates”)

The reason is in the cost of each start. Once normal running loss is taken out, what remains follows the number of starts on two separate lines (Figure 5). A start on v4.1 costs 1.2 µV. A start on v4.2 costs 12.0 µV, ten times as much. The cost is the same in the freezer, cooler and dock, so cold is not a factor.

(picture: Scatter chart. v4.2 trucks fall along a line of 12 microvolts per start, v4.1 trucks along a line of 1.2 microvolts per start)

Figure 5. Voltage loss against number of starts, one point per truck. The lines are the fitted cost per start (Appendix B)

**Why v4.2 starts cost more.** The start sequence itself did not change, as Corvane says. The shutdown did (SB-0042, section 2). On v4.1 the stack is put to sleep with hydrogen sealed on the anode, topped up for up to 12 hours, and a resistor draws the voltage down. On v4.2 the hydrogen is vented and air is blown through both sides. That dries the stack, which is why it no longer freezes, but it leaves air on the anode. At the next start, hydrogen pushes that air out over about 8 seconds (Figure 6). While both are present in the same cell, the part with hydrogen drives the part with air to a high voltage, and the carbon that supports the cathode catalyst burns away. The same thing can happen as air sweeps the hydrogen out at shutdown. This effect is well known in fuel cells (Reiser and others, 2005). A v4.1 stack can meet it too after a weekend, when the 12 hours of top-up have run out, but that is about one start in a hundred.

(picture: Diagram comparing v4.1, where hydrogen stays on the anode while parked, with v4.2, where air is on the anode and a hydrogen-air boundary forms at each start)

Figure 6. What is on the hydrogen side (top) and air side (bottom) of a cell at each stage. Simplified

The damage is worst where the air stays longest, at the hydrogen outlet. KEL and Corvane both found exactly that. In S1 to S4 the cathode layer had thinned from 11.0 µm to about 9 µm at the hydrogen inlet and to 4.3 to 4.8 µm at the outlet (Figure 7). Corvane measured the same pattern in its two worn stacks. The comparison stack S6, on v4.1 with the same 3 minute timer, had more hours and a similar number of starts, and was still at 9.7 µm at the outlet.

(picture: Line chart. Four stacks on v4.2 thin from about 9 micrometres at the inlet to about 4.5 at the outlet. The v4.1 comparison stack stays near 10)

Figure 7. Cathode thickness along the hydrogen flow path (KEL-26-118, section 4). Firmware and timer added from the fleet register

**How much was the firmware and how much was the timer.** For each of the 15 trucks we worked out what its voltage would have been on the day it was pulled, with each combination of firmware and timer (sheet “Start wear”). Table 6 gives the averages.

| **Part of the loss** | **mV**   | **Meaning**                                                  |
|----------------------|----------|--------------------------------------------------------------|
| Ordinary loss        | 10.2     | What they would have lost on v4.1 with a 10 min timer        |
| Timer alone          | 1.9      | Added by 3 min instead of 10 min, if they had stayed on v4.1 |
| Firmware alone       | 16.0     | Added by v4.2, if the timer had stayed at 10 min             |
| Both together        | 25.8     | Added only because the extra starts were v4.2 starts         |
| **Total**            | **53.9** | **Of which 43.7 is above ordinary loss**                     |

Table 9. Stacks needed to 30 June 2027

Without v4.2, 41.8 of the 43.7 mV would not have been lost. Without the timer change, 27.7 of it would not have been lost. The two figures overlap because 25.8 mV needed both. Put another way:

- On v4.1, none of the 15 would have reached 0.585 V before 10,000 hours, with the timer at 3 or at 10 minutes.

- On v4.2 with the timer left at 10 minutes, none would have failed when it did, but 11 of the 15 would still have reached 0.585 V before 10,000 hours.

##### Causes we ruled out

**Batch B.** Sixteen of the 23 stacks are batch B, but most batch B trucks had the controller that takes v4.2, so most of them got it. When firmware is matched, batch makes no difference. The cost per start on v4.2 is 12.0 µV for both A and B. Four of the six batch A stacks in freezer and cooler trucks on v4.2 have worn out. None of the ten batch B stacks on v4.1 has. Both batches use the same cell part number, and Corvane’s build records are within limits (RGA-26-0093, section 4).

**Ammonia, incident 26-0811.** The leak at the FZ-2 valve station on 11 August peaked at 14 ppm, and the trucks were driven out to the dock during the alarm. It did not hurt the fuel cells. The evidence is:

- Ammonia would stay in the cell membranes as ammonium. KEL found none (below 0.2 µg/cm²) in S2 and S3, both freezer trucks in service that day. The cooler stacks and a new cell gave the same result.

- Ammonia would raise the cells’ electrical resistance. Freezer trucks read 68.3 mΩ·cm² in July and 68.7 in the week after the leak. Cooler trucks, which were not exposed, read 68.4 and 68.6.

- It would show as a drop in voltage. After allowing for hours and starts, the step after 11 August is -0.1 mV in the freezer and -0.1 mV in the cooler, both smaller than the uncertainty (sheet “Ammonia”).

- Five of the 14 freezer stacks were removed before the leak. The other nine wore at the same cost per start as the cooler trucks.

**Oxygen in the hydrogen.** The oxygen on the June certificate was air that leaked into the sample (section 3.2). The other four certificates show less than 1 µmol/mol.

#### What part each party had

This section sets out what the engineering shows. It does not decide warranty or who pays. Schedule C.4 of SW-2023-1187 leaves the split to engineering evidence where more than one cause is present, and Table 6 is offered for that purpose.

##### Corvane

- **Worn stacks: main cause.** The v4.2 shutdown made each start about ten times as costly. With v4.1, Corvane’s design life of 10,000 hours and 20,000 starts uses 64 of the 80 mV available. With v4.2 it would use 280 mV. The 15 stacks had 6,602 to 8,570 starts, less than half the design number.

- SB-0042 says the idle timer is unchanged with its range as in the Manual. It does not warn that starts on v4.2 cost more, and it recommends v4.2 for all rev C units, not only those in the cold.

- **Frozen stacks: background.** The v4.1 shutdown leaves water in the stack. SB-0042 names this as the cause of failed restarts in freezers. The bulletin came ten days after the last of the four. The 30 minute limit was already in the Manual.

- **Manufacture: no fault found.** Corvane’s build records are within limits, and the wear pattern does not point to one.

##### Tri-Rivers

- **June weakness: cause.** The hydrogen sampled on 18 June was over the limit for carbon monoxide, and trucks stayed weak until the second trailer was changed out. This cost us work orders, lost power and four needless stack removals.

- **No part in the other 19 stacks.** The samples before June and from 8 July on are within the limit for carbon monoxide, and the June loads left no lasting loss that we can measure.

##### Stonemill

- **Frozen stacks: main cause.** Our parking practice was outside the Manual limit, and the restart attempts made the damage worse.

- **Worn stacks: contributed.** Cutting the timer to 3 minutes took starts from about 6 to about 14 a day. The setting is within the Manual’s range of 2 to 30 minutes (and Schedule C.6). With v4.1 it would have cost about 2 mV. With v4.2 it brought the failures forward.

- **June.** Our sample was taken through a damaged seal, which left the certificate open to challenge. The four stacks then stayed out of use until KEL reported in November.

##### Points raised by Corvane and Tri-Rivers

Table 7 takes the points in RGA-26-0093 and in Tri-Rivers’ reply of 22 July in turn.

| **Point**                                                           | **What the evidence shows**                                                                                                                                             |
|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Corvane: no manufacturing fault                                     | **Agreed.**                                                                                                                                                             |
| Corvane: the wear follows from our idle timer setting               | **Partly.** Starts did rise 2.4 times. But 32 trucks on v4.1 had the same timer change, and none has worn out. The comparison stack S6 was one of them                  |
| Corvane: v4.2 did not change the start sequence                     | **Correct, but it misses the cause.** v4.2 changed what is on the anode when the start begins                                                                           |
| Corvane: v4.2 has improved freezer starting                         | **Agreed.** No freezing faults since March                                                                                                                              |
| Corvane: the June fuel by itself takes the units outside Schedule C | Schedule C.3 excludes loss “to the extent it is caused by” the fuel. The lasting loss from June is not distinguishable from zero. The oxygen figure was a sampling leak |
| Tri-Rivers: air got into the sample                                 | **Agreed.** About 0.15 %                                                                                                                                                |
| Tri-Rivers: so the carbon monoxide result cannot be relied on       | **Not supported.** Air cannot carry that much. The fleet and the KEL bench test both point to about 0.9 ppm                                                             |
| Tri-Rivers: its certificate shows below 1 ppm, in specification     | **Not shown.** The limit is 0.2 µmol/mol                                                                                                                                |
| Tri-Rivers: hydrogen from 27 June is as before                      | **Agreed.** 0.06 µmol/mol on 8 July and below 0.05 on 14 October                                                                                                        |

Table 10. How the number moves

Other Schedule C facts: all 15 worn stacks were under 10,000 hours and 48 months. Their last readings at DC7 were 0.581 to 0.584 V. Laboratory readings on six of them were 0.582 to 0.585 V, with S4 exactly at the 0.585 V limit. We have no record of any of the 15 being parked beyond the v4.2 limit of 72 hours, but parking times are not logged.

#### The trucks still running

On 30 November, 98 trucks were running, 19 were parked without a stack and one had been written off. Of the 98, 46 are on v4.2 and wearing at the faster rate now: 24 in the freezer, 10 in the cooler and 12 on the dock. At today’s settings 33 of the 98 will reach 0.585 V by 30 June. Appendix C gives the expected date for each truck on v4.2.

##### Two limits on what we can do

**Freezing.** v4.1 cannot go back into the freezer. The vestibule holds 10 trucks and the rest live in the freezer between shifts. On v4.1 they would be outside the 30 minute limit every day. On v4.2 the limit is 72 hours.

**Hydrogen.** The compressor and storage can supply 170 kg a day. With every truck running on 10 minutes we used 177 kg. With 82 trucks on 3 minutes we used 167 kg. Each truck moved between the two settings is therefore worth about 0.12 kg a day, and we cannot put every truck back to 10 minutes when the fleet is whole. Use today is lower, about 139 kg a day by the same arithmetic, because trucks are parked.

##### Options compared

Table 8 sets out the choices we looked at.

| **Option**                                                                                 | **Hydrogen, kg/day** | **Running trucks lost by 30 June**               | **Verdict**                                                                    |
|--------------------------------------------------------------------------------------------|----------------------|--------------------------------------------------|--------------------------------------------------------------------------------|
| Leave everything as it is                                                                  | 167                  | 33                                               | No. Wear goes on at the fast rate                                              |
| All timers to 10 min, v4.2 stays                                                           | 177                  | 28                                               | No. Over the 170 kg limit, and v4.2 stays where it is not needed               |
| v4.1 in every truck                                                                        | 167                  | Not estimated                                    | No. Brings back last winter’s freezing                                         |
| Cooler and dock to v4.1, freezer left at 3 min                                             | 167                  | 26                                               | Better, but the freezer gets no relief                                         |
| **Recommended: cooler and dock to v4.1, freezer timer to 10 min, all dry trucks to 3 min** | **169.4**            | **23**                                           | **Yes.** Uses starts where they are cheap and saves them where they are costly |
| Ten freezer trucks on v4.1, always parked in the vestibule                                 | Not estimated        | Not estimated                                    | Not now. One truck left out for an hour could cost a stack                     |
| Freezer timer at 20 or 30 min                                                              | Over 170             | About 2 fewer, if the Manual’s start counts hold | Trial only, while trucks are parked and hydrogen is spare (R13)                |

Table 11. Trucks without a stack, with the changes made by 31 December

The recommended setting leaves 0.6 kg a day of headroom with 118 trucks, or 1.9 kg if DR-403 is not replaced. If that proves too tight, moving the dock to 3 minutes once it is on v4.1 would free another 2.7 kg at little cost in wear.

##### Zone by zone

**Freezer (24 running).** Keep v4.2. Set the timer to 10 minutes. Wear should drop from about 24 to 11 µV/h. This slows the problem but does not cure it: at that rate a new stack lasts about 7,100 hours, still short of 10,000. A cure needs firmware that dries the stack without leaving it exposed to air at the next start. Corvane says v4.3 has further shutdown changes and plans it for the third quarter of 2027. We need to know sooner what it does.

**Any freezer shutdown longer than 72 hours needs the trucks moved.** DC7 closes from 14:00 on Thursday 24 December to 05:00 on Monday 28 December, which is 87 hours. Ten trucks can go in the vestibule and the other 14 on the heated dock, if S. Butler confirms the space. If any are left behind, they must be warmed above 4 °C (40 °F) for 4 hours before anyone tries to start them.

**Cooler (23 running).** Return the 10 trucks on v4.2 to v4.1 (SB-0042, section 5). Corvane supports v4.1 until 31 December 2027. Leave the timer at 3 minutes. The cooler is held at 1 °C (34 °F), and no cooler truck had a freezing fault last winter on v4.1. A truck on v4.1 must not be parked in the freezer. The six parked cooler trucks on v4.2 should also go back to v4.1 before they get new stacks.

**Dock (21 running).** Return the 12 trucks on v4.2 to v4.1. Leave the timer at 10 minutes, which is what the operators want.

**Dry (30 running).** Stay on v4.1 and do not load v4.2. Move the 14 trucks still on 10 minutes to 3 minutes before the parked trucks come back. This costs about 1 µV/h.

The change also tests our main finding. If we are right, the ten cooler trucks should go from about 25 µV/h to about 6 after they return to v4.1. Over 12 weeks that is a loss of about 4 mV and not 17 mV, which the routine checks will show clearly.

#### Replacement stacks

**Order 40.** Table 9 shows how the number is made up (sheets “Forecast” and “Order”).

| **Step**                                                                  | **Stacks** |
|---------------------------------------------------------------------------|------------|
| Trucks parked without a stack on 30 November (DR-403 not counted)         | 19         |
| Less the four good stacks from June, refitted                             | -4         |
| Running trucks expected to reach 0.585 V by 30 June: 19 freezer, 4 cooler | 23         |
| **Expected need**                                                         | **38**     |
| Spare after rounding up to lots of five                                   | 2          |
| **Order**                                                                 | **40**     |

Table 12. Conclusions and confidence

The forecast takes each truck’s present voltage, its own hours and starts per day, and the fitted cost of each, with the recommended changes in place by 31 December. Tested on last summer’s data, the same method picked 13 of the 15 stacks that were later removed and named none wrongly, so it runs slightly low. The two spares allow for that. Most of the 23 are too far worn to save: they have already lost the voltage, and the changes only slow the rest.

| **Case**                                                         | **Running trucks** | **With the 15** | **Order** |
|------------------------------------------------------------------|--------------------|-----------------|-----------|

… (the rest is in the original file)
