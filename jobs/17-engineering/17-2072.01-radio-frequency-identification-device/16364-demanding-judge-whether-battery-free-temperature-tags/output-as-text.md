# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kelvane\_T3\_workings.xlsx

[Open the file](output/Kelvane_T3_workings.xlsx) · Excel workbook, 301 KB

**Sheet: Start here**

| Kelvane T3 tags: workings behind the memo |   |   |   |
|---|---|---|---|
| Ticket ACT-1187, July 17, 2026. Each number in the memo is listed here, live from the sheet it comes from. |   |   |   |
| In the memo | Number | Sheet and cell | How it is worked out |
| Short answer |   |   |   |
| Q2 temperature credits | 43 | Q2 summary, B9 | Trips coded TEMP |
| Q2 temperature credits, dollars | 24255 | Q2 summary, B10 | Register, credit\_usd |
| Credits that tags in the totes would have prevented | 0 | Q2 summary, B20 | Caught at the door before the 30-minute limit passed |
| Cold trips | 19 | Q2 summary, C8 | Over 30 min below 2 °C |
| Bad trips | 46 | Q2 summary, B8 | Over 30 min outside 2 to 8 °C |
| Credits on cold trips | 14360 | Q2 summary, C10 |   |
| Share of credit dollars | 0.592 | Q2 summary, C11 |   |
| Decisions |   |   |   |
| Quote, year one | 14674 | Money, B21 |   |
| Quote, each year after | 4680 | Money, C21 | Cloud |
| Waits a week under the rule | 4.0769 | Q2 summary, B44 | 53 trips over 13 weeks |
| Average extra wait, minutes | 14.2264 | Q2 summary, B45 |   |
| Desk kit and one roll of 2P tags | 2705 | Money, B34 | \$1,180 + 250 x \$6.10 |
| Desk kit alone | 1180 | Inputs, B21 |   |
| Why not in the totes |   |   |   |
| Trips with a logger file | 1043 | Q2 summary, B7 | 1,052 less 9 |
| Trips with no logger file | 9 | (worked here) | Trips less trips with a file |
| Looked normal going out | 39 | Q2 summary, B17 |   |
| Already too cold going out | 7 | Q2 summary, B16 |   |
| shortest time below 2 °C by then (min) | 40 | Q2 summary, C18 |   |
| longest (min) | 87 | Q2 summary, C19 |   |
| Out of range coming back | 1043 | Q2 summary, B24 | Every trip with a file |
| Van readers, four vans | 9400 | Money, B22 |   |
| Bad trips van readers would have seen | 12 | Q2 summary, B22 | Still outside limits at delivery |
| of those, cold trips | 0 | Q2 summary, C22 |   |
| Longest time out on a trip that still went cold (min) | 30 | Q2 summary, B46 |   |
| Trips quicker than 45 minutes | 53 | Q2 summary, B43 |   |
| Chart: trip T26-03675 |   | Q2 bad trips | Row for that trip; worked example on the Assumptions sheet |
| Other problems with the quote |   |   |   |
| Kelvane's passes: tag heard, of 240 | 237 | Trial summary, E6 | Empty totes |
| Loaded, legal power: tag heard, of 120 | 88 | Trial summary, E11 |   |
| Loaded, legal power: usable temperature, of 120 | 29 | Trial summary, H11 |   |
| Loaded, legal power: our outside ID tag, of 120 | 119 | Trial summary, I11 |   |
| Tag colder than product, °C (loaded) | -1.1384 | Trial summary, E22 | Average tag minus probe |
| Door setting, watts | 9.3325 | Trial summary, F27 |   |
| Times over the 4 watt limit | 2.3442 | Trial summary, B33 |   |
| V totes, share of active fleet | 0.6094 | (worked here) | Fleet list: 390 of 640 active totes |
| Money |   |   |   |
| Kelvane: logger savings | 14367 | Money, B13 | 5,046 + 3,640 + 5,681 |
| Kelvane: credits avoided | 97020 | Money, B10 | 24,255 x 4 |
| Kelvane: total | 111387 | Money, B11 |   |
| Logger programme, our figure | 14767.5 | Money, C11 | Includes cloud storage |
| Payback if loggers could go, months | 11.924 | Money, C12 |   |
| Generous case, a year | 2735.67 | Money, C44 | Three E totes x 24% x 4 |
| Where it is useful |   |   |   |
| Packed at 30 min or less | 24 | Q2 summary, B38 |   |
| went cold | 19 | Q2 summary, C38 |   |
| Packed at more than 30 min (time on record) | 1006 | Q2 summary, B39 |   |
| went cold | 0 | Q2 summary, C39 |   |
| Bench readings that worked, of 168 | 161 | Bench test, C13 |   |
| Bench packs reading -3.5 °C or warmer at 45 min | 1 | Bench test, D18 | 100% means none were colder than the trial line |
| Busiest packing day, totes | 19 | Q2 summary, B60 |   |
| No freezer time recorded | 13 | Q2 summary, B36 | None went cold |
| Average cold credit | 755.789 | Q2 summary, C12 |   |
| Cold credits to pay for the bench kit | 3.579 | Money, B38 | \$2,705 / \$756 |
| What this will not fix |   |   |   |

… (4 more rows in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are typed in from the source named beside them. Every other sheet refers back to these. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Contract temperature limits |   |   |   |
| Lowest allowed | 2 | °C | Service Agreement Schedule C.1 |
| Highest allowed | 8 | °C | Service Agreement Schedule C.1 |
| Longest allowed outside limits | 30 | min | Schedule C.3: "more than 30 consecutive minutes" |
| Notice needed to change monitoring | 60 | days | Schedule C.7 |
| Kelvane quote KQ-2231 |   |   |   |
| Tags, T3-WM-1P | 660 | ea | Quote section 3 |
| Tag price, 1P (single-point) | 3.4 | \$ | Quote section 3 |
| Tag price, 2P (two-point) | 6.1 | \$ | Quote section 3, options |
| Door 2 portal kit | 4850 | \$ | Quote section 3 |
| Kelvane Cloud | 390 | \$/month | Quote section 3. Renews yearly at the same rate |
| Installation and training | 2900 | \$ | Quote section 3 |
| Driver sled (van reader) | 2350 | \$ each | Quote section 3, options |
| Vans | 4 |   | Quote section 3; Emeka, July 13 |
| Desk kit: KV-D6 antenna and KR-1 reader | 1180 | \$ | Quote section 3, options |
| Tags on a 2P roll | 250 | ea | Datasheet section 4 |
| Kelvane claim: logger replacement | 5046 | \$/yr | Quote section 4 (87 x \$58) |
| Kelvane claim: calibration | 3640 | \$/yr | Quote section 4 |
| Kelvane claim: download labor | 5681 | \$/yr | Quote section 4 |
| Kelvane claim: credits avoided | 97020 | \$/yr | Quote section 4 (\$24,255 x 4) |
| Our logger programme |   |   |   |
| Loggers in pool | 260 | ea | Jacqueline's cost sheet |
| Logger price | 58 | \$ | Jacqueline's cost sheet (last PO, Nov 2025) |
| Logger life | 3 | years | Jacqueline's cost sheet |
| Calibration | 14 | \$ each/yr | Jacqueline's cost sheet |
| Download and file | 3 | min/trip | Jacqueline's cost sheet |
| Labor rate | 27 | \$/hour | Jacqueline's cost sheet |
| Logger cloud storage | 35 | \$/month | Jacqueline's cost sheet |
| Gel packs and bench |   |   |   |
| Gel packs in pool | 3480 | ea | Jacqueline's cost sheet (May stock take) |
| Gel pack life | 2 | years | Jacqueline's cost sheet ("roughly, seams go") |
| Proposed minimum time out of freezer | 45 | min | Our recommendation. See Q2 summary, table 4 |
| Door 2 radio settings |   |   |   |
| Kelvane antenna gain | 9 | dBi | Trial notes |
| Cable loss | 0.8 | dB | Trial notes (measured by Kelvane's engineer) |
| Our own reader setting | 30 | dBm | Trial notes |
| Our own antenna gain | 6 | dBi | Trial notes |
| US limit on radiated power | 36 | dBm | FCC rule 47 CFR 15.247(b): 1 W into a 6 dBi antenna, less 1 dB for every dB of gain over 6. Equals 4 W |
| Desk reader setting in the bench test | 24 | dBm | Trial notes, June 23 |
| Lowest usable chip power code | 10 |   | Datasheet section 3 |
| Highest usable chip power code | 20 |   | Datasheet section 3 |

**Sheet: Money**

| The money |   |   |   |   |
|---|---|---|---|---|
| What Kelvane say the tags save, what our own records support, and what each option costs. |   |   |   |   |
| 1. Kelvane's savings against our records (per year) |   |   |   |   |
| Saving | Kelvane say | If loggers could go | What we would really save | Why |
| Logger replacement | 5046 | 5026.67 | 0 | Loggers have to stay: Schedule C.4 promises a calibrated record for every shipment. (260 / 3 x \$58. Kelvane rounded 86.7 up to 87) |
| Logger calibration | 3640 | 3640 | 0 | As above |
| Logger download labor | 5681 | 5680.8 | 0 | As above. 1,052 trips x 4 x 3 min x \$27 |
| Logger cloud storage | 0 | 420 | 0 | Kelvane left this out; it is in Jacqueline's sheet |
| Temperature credits avoided | 97020 | 0 | 0 | None of the bad trips would have been caught in time (Q2 summary, table 2) |
| Total | 111387 | 14767.5 | 0 |   |
| Months to pay back year one | 1.5809 | 11.924 | Never | Column C is a "what if" only. It ignores the contract and assumes the readings are good enough |
| Logger programme, share Kelvane claim | 14367 |   |   |   |
| 2. What the quote costs |   |   |   |   |
| Item | Year one | Each year after |   | Notes |
| Tags, 660 at \$3.40 | 2244 | 0 |   |   |
| Door 2 portal kit | 4850 | 0 |   |   |
| Kelvane Cloud | 4680 | 4680 |   | Our own Door 2 reader has no yearly charge |
| Installation | 2900 | 0 |   |   |
| Total as quoted | 14674 | 4680 |   | Agrees with the quote |
| Extra: van readers for four vans | 9400 | 0 |   | Option, not in the total. Would have seen 12 of the 46 bad trips, after the event |
| Extra: better 2P tags instead of 1P | 1782 | 0 |   | The trial used 2P tags. The quote is for 1P |
| Year one used for payback | 14674 | 14674 |   |   |
| 3. The freezer-to-lid problem and what it costs to fix |   |   |   |   |
| Item | Q2 | A year (x 4) |   | Notes |
| Credits on cold trips | 14360 | 57440 |   | Four times one quarter is a rough guide only. Jacqueline notes the credits jump around |
| Credits on warm trips | 9895 | 39580 |   | Not fixed by anything here |
| Option | Up front | Each year after | Two-year cost | Notes |
| A. 45-minute rule on the bench tablet | 0 | 0 | 0 | The tablet already records freezer time and pack close. Assumes a hold or a wall timer costs nothing |
| B. Bench trial on the loan kit and the 24 packs already tagged | 0 | 0 | 0 | If Kelvane leave the reader and desk antenna with us. If not, the desk kit alone is \$1,180 |
| C. Bench check for real: desk kit and one roll of 2P tags | 2705 | 762.5 | 3467.5 | One tagged pack per tote. New roll about every two years because gel packs wear out. List prices from the options in the quote |
| C plus Kelvane Cloud, if they insist on it | 7385 | 5442.5 | 12827.5 | We are asking them to confirm it runs without |
| D. Tag every gel pack (2P) | 22408 | 10614 | 33022 | Not needed: all the packs for a tote come out together, so one tells you about the set |
| Cold credits option C must prevent to pay for itself | 3.579 |   |   | These must be ones the 45-minute rule misses. Q2 has no such trip, which is why we trial before buying |
| 4. The generous case: count the seven totes already cold at Door 2 as saved |   |   |   |   |
| Item | Q2 | A year (x 4) |   | Notes |
| Credits on the seven, all totes | 5970 | 23880 |   | A perfect tag in every tote. All seven had already passed the 30-minute limit, so in truth the credit was probably owed anyway |
| the three in E totes only | 2830 | 11320 |   | A tag inside a V tote is not expected to read |
| times the usable-reading rate, loaded at legal power | 683.917 | 2735.67 |   | Still less than the \$4,680 a year for Kelvane Cloud. The 45-minute rule would have stopped all seven at the bench |

**Sheet: Q2 summary**

| What the tags would have done on the Q2 trips |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts come from the Q2 trips sheet. A bad trip is one over 30 minutes below 2 °C or above 8 °C between pack close and delivery (Schedule C.3). |   |   |   |   |   |
| 1. How many trips went wrong |   |   |   |   |   |
|   | All | Too cold | Too warm |   | Notes |
| Trips in Q2 | 1052 |   |   |   | Trip register |
| Trips with a logger file | 1043 |   |   |   | 9 loggers came back dead or with no file. None of those trips was credited |
| Bad trips | 46 | 19 | 27 |   |   |
| of which credited (code TEMP) | 43 | 19 | 24 |   | The other 3 are the ones Jacqueline says the account let go |
| credit dollars | 24255 | 14360 | 9895 |   | Agrees with the \$24,255 in the Kelvane quote |
| share of credit dollars | 1 | 0.592 | 0.408 |   |   |
| average credit | 564.07 | 755.789 | 412.292 |   |   |
| 2. What a tag would have shown at each point we could read it |   |   |   |   |   |
| Reading point | All | Too cold | Too warm | In V totes | Notes |
| Out through Door 2: already outside 2 to 8 °C | 7 | 7 | 0 | 4 | Uses the logger temperature, so this is the best a perfect tag could do |
| Out through Door 2: still looked normal | 39 | 12 | 27 |   |   |
| shortest time already below 2 °C at the door (min) |   | 40 |   |   | Over 30 in every case: the contract limit had already been passed before the tote reached the door |
| longest time already below 2 °C at the door (min) |   | 87 |   |   |   |
| caught at the door before the 30-minute limit was passed | 0 |   |   |   | So no Q2 credit would have been avoided |
| in E totes, times the 24% usable-reading rate at legal power | 0.725 |   |   |   | What we would really expect to have seen, if V totes cannot be read. Less than one a quarter |
| At delivery, with van readers: still outside limits | 12 | 0 | 12 | 3 | Already too late to prevent. All the cold ones had recovered by delivery and would have looked fine |
| credits on those trips | 4525 |   |   |   |   |
| Back through Door 2: outside limits | 1043 |   |   |   | Every trip with a logger file, good or bad: the customer has opened the tote |
| of which credited trips (Kelvane's "43 of 43") | 43 |   |   |   | True, but it is the return read of an empty tote, so it says nothing about the product |
| of which trips where nothing went wrong | 997 |   |   |   | False alarms |
| 3. Minutes from freezer to lid, against cold trips |   |   |   |   |   |
| Minutes the gel packs had been out | Trips | Too cold | Share too cold | Credit \$, cold trips | Notes |
| Up to 20 | 9 | 9 | 1 | 7570 |   |
| 21 to 30 | 15 | 10 | 0.6667 | 6790 |   |
| 31 to 44 | 29 | 0 | 0 | 0 |   |
| 45 to 60 | 194 | 0 | 0 | 0 |   |
| 61 to 90 | 524 | 0 | 0 | 0 |   |
| Over 90 | 259 | 0 | 0 | 0 |   |
| Time not recorded | 13 | 0 | 0 | 0 | 13 trips have no freezer time on the tablet |
| Total | 1043 | 19 | 0.0182 | 14360 | Trips with a logger file only |
| 30 minutes or less | 24 | 19 | 0.7917 | 14360 |   |
| More than 30 minutes | 1006 | 0 | 0 | 0 |   |
| 4. What a 45-minute rule would have cost us in waiting |   |   |   |   |   |
|   | Value |   |   |   | Notes |
| Trips closed sooner than the rule | 53 |   |   |   | All trips with a recorded time |
| a week, on average | 4.0769 |   |   |   | 13 weeks in the quarter |
| Average extra wait on those trips (min) | 14.2264 |   |   |   |   |
| Longest time out on a trip that still went cold (min) | 30 |   |   |   | 45 leaves a 15-minute margin over this |
| Middle trip (median) now (min) | 76 |   |   |   | Most trips already wait longer than 45 |
| 5. The warm trips, which the bench rule will not fix |   |   |   |   |   |
|   | E totes | V totes | Both |   | Notes |
| Trips with a logger file | 358 | 685 | 1043 |   |   |
| Too warm | 20 | 7 | 27 |   | 12 were still warm at delivery; 15 went warm overnight and came back down. The files do not say why |
| share of trips | 0.0559 | 0.0102 | 0.0259 |   |   |
| Trips of more than 22 hours, close to delivery | 178 | 303 | 481 |   |   |
| too warm on those trips | 20 | 7 | 27 |   | Every warm trip is here. None at 22 hours or less |
| share too warm | 0.1124 | 0.0231 | 0.0561 |   |   |
| 6. How many trips are out at once (for sizing a tagged-pack set) |   |   |   |   |   |
| Most totes out at the same moment in Q2 | 55 |   |   |   | Counted from packs out of freezer to back at Door 2. A roll of 250 gives one tagged pack for every tote out, with plenty refreezing |
| Most totes packed in one day | 19 |   |   |   |   |

**Sheet: Q2 bad trips**

| The 46 bad trips, one by one |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live from the Q2 trips sheet. "Min cold before door" is how long the tote had been below 2 °C when it went out through Door 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trip | Tote | Model | Account | Result | Min packs were out | Hours to delivery | Pack close | Spell began | Min outside limits | °C out Door 2 | °C at delivery | °C back Door 2 | Min cold before door | Credit \$ | Credited? |
| T26-03323 | AC-0292 | E-48 | Golden Hill Infusion | Cold | 21 | 17.27 | 2026-04-13 15:01 | 2026-04-13 16:09 | 360 | -1 | 5.6 | 23.3 | 87 | 845 | Yes |
| T26-03508 | AC-0566 | V-48 | Seaside Veterinary Supply | Cold | 20 | 19.1 | 2026-04-28 14:35 | 2026-04-28 16:23 | 315 | 3.6 | 5.1 | 22.2 |   | 1015 | Yes |
| T26-03529 | AC-0654 | V-24 | Stratford LTC Rx | Cold | 28 | 18.08 | 2026-04-29 15:49 | 2026-04-29 17:56 | 480 | 3.9 | 5.2 | 19.6 |   | 645 | Yes |
| T26-03559 | AC-0075 | V-24 | Golden Hill Infusion | Cold | 10 | 23.08 | 2026-05-01 14:12 | 2026-05-01 15:29 | 480 | 2.8 | 4.4 | 24.8 |   | 535 | Yes |
| T26-03560 | AC-0550 | V-24 | Elm City Reagents | Cold | 29 | 18.07 | 2026-05-01 14:25 | 2026-05-01 16:39 | 360 | 3.7 | 4.6 | 25.6 |   | 670 | Yes |
| T26-03587 | AC-0461 | V-24 | Golden Hill Infusion | Cold | 13 | 25.78 | 2026-05-05 14:34 | 2026-05-05 17:25 | 375 | 3.7 | 5.8 | 24.2 |   | 990 | Yes |
| T26-03611 | AC-0102 | E-24 | Elm City Reagents | Cold | 13 | 22.87 | 2026-05-06 15:34 | 2026-05-06 17:43 | 300 | 3.9 | 5.2 | 21.3 |   | 850 | Yes |
| T26-03675 | AC-0265 | V-48 | Golden Hill Infusion | Cold | 21 | 21.88 | 2026-05-12 16:37 | 2026-05-12 19:02 | 510 | 4.2 | 4.4 | 21.5 |   | 490 | Yes |
| T26-03685 | AC-0257 | V-24 | Golden Hill Infusion | Cold | 30 | 26.82 | 2026-05-13 14:17 | 2026-05-13 15:46 | 375 | 0.9 | 5.3 | 25 | 50 | 505 | Yes |
| T26-03703 | AC-0594 | V-24 | Stratford LTC Rx | Cold | 19 | 19.07 | 2026-05-14 15:35 | 2026-05-14 17:10 | 480 | 2.9 | 4.5 | 26.4 |   | 545 | Yes |
| T26-03722 | AC-0523 | V-24 | Elm City Reagents | Cold | 24 | 20.12 | 2026-05-15 14:53 | 2026-05-15 16:27 | 420 | 3.3 | 4.6 | 25.1 |   | 400 | Yes |
| T26-03761 | AC-0186 | V-48 | Park Avenue Specialty Pharmacy | Cold | 19 | 19.88 | 2026-05-19 16:39 | 2026-05-19 18:14 | 345 | 1.2 | 3.9 | 23 | 59 | 975 | Yes |
| T26-03792 | AC-0497 | V-48 | Park Avenue Specialty Pharmacy | Cold | 30 | 18.05 | 2026-05-21 16:44 | 2026-05-21 17:53 | 345 | 0.6 | 4.9 | 21.6 | 40 | 665 | Yes |
| T26-03796 | AC-0442 | V-48 | Golden Hill Infusion | Cold | 16 | 27.27 | 2026-05-22 12:57 | 2026-05-22 14:22 | 390 | -0.4 | 5.5 | 24 | 79 | 995 | Yes |
| T26-04086 | AC-0343 | E-24 | Stratford LTC Rx | Cold | 23 | 23.63 | 2026-06-17 14:22 | 2026-06-17 16:31 | 300 | 3.7 | 4.8 | 28.5 |   | 535 | Yes |
| T26-04090 | AC-0080 | E-48 | Stratford LTC Rx | Cold | 15 | 22.68 | 2026-06-17 15:47 | 2026-06-17 16:52 | 270 | 0.4 | 4.6 | 23.5 | 74 | 1050 | Yes |
| T26-04115 | AC-0059 | V-48 | Park Avenue Specialty Pharmacy | Cold | 30 | 23.18 | 2026-06-18 16:55 | 2026-06-18 19:11 | 345 | 4.7 | 5.5 | 25.8 |   | 1100 | Yes |
| T26-04157 | AC-0262 | E-24 | Park Avenue Specialty Pharmacy | Cold | 16 | 21.58 | 2026-06-24 13:57 | 2026-06-24 16:13 | 315 | 4.2 | 5.2 | 27.9 |   | 615 | Yes |
| T26-04197 | AC-0078 | E-24 | Golden Hill Infusion | Cold | 21 | 18.62 | 2026-06-26 15:43 | 2026-06-26 16:36 | 345 | 0.1 | 5.5 | 30.6 | 58 | 935 | Yes |
| T26-03271 | AC-0377 | E-48 | Park Avenue Specialty Pharmacy | Warm | 75 | 27.28 | 2026-04-08 13:44 | 2026-04-09 02:40 | 150 | 5.4 | 5.3 | 22.8 |   | 530 | Yes |
| T26-03284 | AC-0418 | E-24 | Park Avenue Specialty Pharmacy | Warm | 58 | 27.73 | 2026-04-09 12:51 | 2026-04-10 03:30 | 180 | 4.7 | 4.6 | 17.4 |   | 260 | Yes |
| T26-03325 | AC-0283 | E-24 | Golden Hill Infusion | Warm | 85 | 25.2 | 2026-04-13 15:10 | 2026-04-14 09:34 | 405 | 5.5 | 11.9 | 18.5 |   | 320 | Yes |
| T26-03340 | AC-0572 | E-48 | Seaside Veterinary Supply | Warm | 75 | 25.85 | 2026-04-14 14:54 | 2026-04-15 02:03 | 195 | 5.7 | 5.4 | 21.8 |   | 270 | Yes |
| T26-03354 | AC-0399 | E-24 | Golden Hill Infusion | Warm | 71 | 27.92 | 2026-04-15 13:15 | 2026-04-16 03:57 | 90 | 4.7 | 4.7 | 22.9 |   | 605 | Yes |
| T26-03383 | AC-0360 | E-48 | Seaside Veterinary Supply | Warm | 74 | 26.73 | 2026-04-17 12:56 | 2026-04-18 11:08 | 270 | 4 | 13.5 | 17.5 |   | 515 | Yes |
| T26-03402 | AC-0237 | V-48 | Housatonic Pediatrics Group | Warm | 75 | 26.95 | 2026-04-20 13:48 | 2026-04-21 03:21 | 150 | 4.8 | 5.5 | 20.9 |   | 610 | Yes |
| T26-03413 | AC-0428 | E-24 | Golden Hill Infusion | Warm | 53 | 22.92 | 2026-04-20 16:49 | 2026-04-21 02:26 | 165 | 4.2 | 4.9 | 18.7 |   | 0 | No, let go |
| T26-03417 | AC-0480 | E-24 | Golden Hill Infusion | Warm | 112 | 24.32 | 2026-04-21 13:41 | 2026-04-22 07:38 | 375 | 4.9 | 11.5 | 25 |   | 460 | Yes |
| T26-03486 | AC-0600 | V-24 | Stratford LTC Rx | Warm | 101 | 27.25 | 2026-04-27 13:31 | 2026-04-28 03:04 | 90 | 4.6 | 4 | 18.9 |   | 250 | Yes |
| T26-03490 | AC-0448 | E-48 | Stratford LTC Rx | Warm | 96 | 22.33 | 2026-04-27 15:07 | 2026-04-28 07:02 | 375 | 4.8 | 12.9 | 20.6 |   | 570 | Yes |
| T26-03501 | AC-0444 | V-24 | Housatonic Pediatrics Group | Warm | 45 | 25.27 | 2026-04-28 13:08 | 2026-04-29 09:52 | 270 | 4.9 | 11.2 | 20.3 |   | 0 | No, let go |
| T26-03537 | AC-0523 | V-24 | Seaside Veterinary Supply | Warm | 74 | 26.95 | 2026-04-30 13:10 | 2026-05-01 10:07 | 345 | 5.2 | 11 | 25 |   | 600 | Yes |
| T26-03581 | AC-0170 | E-24 | Park Avenue Specialty Pharmacy | Warm | 62 | 25.55 | 2026-05-05 12:41 | 2026-05-06 03:25 | 165 | 5.2 | 4.7 | 21.8 |   | 470 | Yes |
| T26-03609 | AC-0662 | E-24 | Naugatuck Valley Health District | Warm | 102 | 27.13 | 2026-05-06 13:58 | 2026-05-07 04:42 | 120 | 5.9 | 5.6 | 25.9 |   | 255 | Yes |
| T26-03632 | AC-0647 | E-24 | Stratford LTC Rx | Warm | 80 | 27 | 2026-05-08 13:27 | 2026-05-09 09:55 | 390 | 5 | 11.4 | 22.4 |   | 335 | Yes |
| T26-03688 | AC-0349 | V-48 | Stratford LTC Rx | Warm | 139 | 25.97 | 2026-05-13 14:51 | 2026-05-14 05:25 | 135 | 4.6 | 4 | 24.3 |   | 290 | Yes |
| T26-03771 | AC-0145 | E-24 | Golden Hill Infusion | Warm | 119 | 23.97 | 2026-05-20 15:43 | 2026-05-21 05:05 | 180 | 4.5 | 6 | 24.5 |   | 190 | Yes |
| T26-03779 | AC-0353 | E-24 | Elm City Reagents | Warm | 117 | 28.28 | 2026-05-21 12:44 | 2026-05-22 04:54 | 165 | 5 | 6.1 | 22.1 |   | 410 | Yes |
| T26-03834 | AC-0090 | V-48 | Park Avenue Specialty Pharmacy | Warm | 79 | 24.53 | 2026-05-27 13:22 | 2026-05-28 02:21 | 165 | 4.2 | 4.1 | 26.8 |   | 540 | Yes |
| T26-03865 | AC-0518 | E-24 | Elm City Reagents | Warm | 68 | 27.72 | 2026-05-29 13:03 | 2026-05-30 04:02 | 150 | 4.7 | 5.3 | 22.3 |   | 350 | Yes |
| T26-03904 | AC-0459 | E-48 | Park Avenue Specialty Pharmacy | Warm | 70 | 24.03 | 2026-06-02 14:32 | 2026-06-03 09:12 | 315 | 5 | 11.9 | 29.3 |   | 325 | Yes |
| T26-03919 | AC-0275 | E-48 | Stratford LTC Rx | Warm | 104 | 24.57 | 2026-06-03 14:06 | 2026-06-04 06:50 | 465 | 5 | 13.7 | 24.8 |   | 0 | No, let go |
| T26-03955 | AC-0509 | V-24 | Park Avenue Specialty Pharmacy | Warm | 67 | 24.98 | 2026-06-05 13:50 | 2026-06-06 08:13 | 390 | 4.7 | 13.4 | 23.9 |   | 355 | Yes |
| T26-03989 | AC-0245 | E-48 | Stratford LTC Rx | Warm | 92 | 26.57 | 2026-06-09 14:32 | 2026-06-10 11:18 | 345 | 4.2 | 12.6 | 25.5 |   | 455 | Yes |
| T26-04166 | AC-0173 | E-48 | Housatonic Pediatrics Group | Warm | 63 | 23.72 | 2026-06-24 16:17 | 2026-06-25 05:47 | 180 | 5.9 | 5.1 | 27.1 |   | 340 | Yes |
| T26-04190 | AC-0564 | E-24 | Park Avenue Specialty Pharmacy | Warm | 107 | 26.67 | 2026-06-26 13:08 | 2026-06-27 08:21 | 435 | 5.5 | 14 | 29.5 |   | 590 | Yes |
| Total |   |   |   | 46 |   |   |   |   |   |   |   |   |   | 24255 | 43 |

**Sheet: Trial summary**

| Door 2 trial, June 9 to 17 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One tote going through the door once is one "tote pass". Counts come from the Trial passes sheet. |   |   |   |   |   |   |   |   |   |
| 1. What the door read |   |   |   |   |   |   |   |   |   |
| Run | Power setting (dBm) | Load | Tote passes | Tag heard at all | Share heard | Usable temp, share | Usable temp, passes | Outside ID tag heard | ID tag, share |
| June 9-10, Kelvane's runs | 31.5 | dry | 240 | 237 | 0.9875 | 0.8667 | 208 | 240 | 1 |
| June 10 pm, loaded | 31.5 | packed | 60 | 50 | 0.8333 | 0.4833 | 29 | 60 | 1 |
| June 16, empty | 29.5 | dry | 60 | 59 | 0.9833 | 0.75 | 45 | 60 | 1 |
| June 16, loaded | 29.5 | packed | 60 | 48 | 0.8 | 0.35 | 21 | 60 | 1 |
| June 17, empty | 27.5 | dry | 60 | 55 | 0.9167 | 0.5833 | 35 | 60 | 1 |
| June 17, loaded, legal power | 27.5 | packed | 120 | 88 | 0.7333 | 0.2417 | 29 | 119 | 0.9917 |
| The last row is the one that matches real life: loaded totes at a power we are allowed to use. Kelvane's "237 of 240" is the first row, column E. It counts hearing the tag's ID, not getting a temperature, and the totes were empty. All 36 trial totes were E series. No V tote was tried. |   |   |   |   |   |   |   |   |   |
| 2. Tag against the probe (usable readings only) |   |   |   |   |   |   |   |   |   |
| Run | Power setting (dBm) | Load | Average difference, ignoring sign °C | Average tag minus probe °C |   |   |   |   |   |
| June 9-10, Kelvane's runs | 31.5 | dry | 0.1755 | -0.0395 |   |   |   |   |   |
| June 10 pm, loaded | 31.5 | packed | 1.1095 | -1.1063 |   |   |   |   |   |
| June 16, empty | 29.5 | dry | 0.1517 | -0.0473 |   |   |   |   |   |
| June 16, loaded | 29.5 | packed | 1.1662 | -1.1662 |   |   |   |   |   |
| June 17, empty | 27.5 | dry | 0.1891 | -0.0823 |   |   |   |   |   |
| June 17, loaded, legal power | 27.5 | packed | 1.1505 | -1.1505 |   |   |   |   |   |
| All loaded runs |   | packed | 1.1396 | -1.1384 |   |   |   |   |   |
| In an empty tote at room temperature everything is at the same temperature, so the tag and probe agree to 0.2 °C. In a loaded tote the tag is on the wall by the gel packs and reads about 1.1 to 1.2 °C colder than the product. These trial tags were the better 2P type. The quote is for 1P, rated ±1.5 … |   |   |   |   |   |   |   |   |   |
| 3. Power going out of the door antennas |   |   |   |   |   |   |   |   |   |
| Setup | Power setting (dBm) | Antenna gain (dBi) | Cable loss (dB) | Radiated (dBm) | Radiated (watts) | US limit (dBm) | Over by (dB) | Within limit? |   |
| Kelvane's trial setting, as quoted | 31.5 | 9 | 0.8 | 39.7 | 9.3325 | 36 | 3.7 | NO |   |
| June 16 setting | 29.5 | 9 | 0.8 | 37.7 | 5.8884 | 36 | 1.7 | NO |   |
| June 17 setting | 27.5 | 9 | 0.8 | 35.7 | 3.7154 | 36 | 0 | Yes |   |
| Our own Door 2 reader | 30 | 6 | 0.8 | 35.2 | 3.3113 | 36 | 0 | Yes |   |
| Desk reader, June 23 | 24 | 6 | 0 | 30 | 1 | 36 | 0 | Yes |   |
| Highest legal menu setting, Kelvane antennas | 27.8 |   |   |   |   |   |   |   |   |
| Trial setting, times over the limit | 2.3442 |   |   |   |   |   |   |   |   |
| The quote says the door would be "set up to the June 9 trial settings". That is over the US limit. Desk antenna gain is 6 dBi per the trial notes (the same figure as our own panels); desk cable loss is not recorded, so taken as zero, which is the cautious way round. |   |   |   |   |   |   |   |   |   |

**Sheet: Bench test**

| Gel pack test, June 23 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 24 tagged gel packs straight from the freezer, read every 15 minutes with the lid-off desk antenna. Full readings below the tables. |   |   |   |   |   |   |   |   |   |
| 1. Did it read, and how close was it? |   |   |   |   |   |   |   |   |   |
| Minutes out of freezer | Packs tried | Packs read | Probe, coldest °C | Probe, average °C | Probe, warmest °C | Tag minus probe, avg °C | Biggest miss °C | Lowest power code | Highest power code |
| 0 | 24 | 24 | -21.2 | -20.5917 | -20 | 0.1237 | 1.23 | 12 | 19 |
| 15 | 24 | 23 | -10.8 | -9.2917 | -7.5 | 0.0713 | 1.35 | 12 | 19 |
| 30 | 24 | 24 | -5.5 | -4.2667 | -2.8 | 0.0875 | 0.92 | 12 | 19 |
| 45 | 24 | 22 | -3.3 | -2.0375 | -1.2 | 0.1286 | 1.06 | 12 | 19 |
| 60 | 24 | 22 | -1.9 | -1.0458 | -0.6 | 0.2309 | 1.31 | 12 | 19 |
| 75 | 24 | 23 | -1.2 | -0.5917 | -0.1 | -0.0174 | 0.82 | 12 | 19 |
| 90 | 24 | 23 | -0.7 | -0.3333 | 0.1 | 0.1591 | 1.22 | 12 | 19 |
| Total | 168 | 161 | 0.9583 |   |   | 0.3532 | 1.35 | 12 | 19 |
| D13 is the share read. G13 is the average difference ignoring sign. Every reading had a usable power code (10 to 20). Seven tries got nothing and Tunde did not retry. The packs were still mostly ice at 90 minutes; nobody has tried a fully thawed pack, which is water and should be much harder to … |   |   |   |   |   |   |   |   |   |
| 2. What a "ready" line would let through |   |   |   |   |   |   |   |   |   |
| Pack is ready when tag reads at least (°C) | 15 min | 30 min | 45 min | 60 min | 75 min | 90 min |   |   |   |
| -3.5 | 0 | 0.25 | 1 | 1 | 1 | 1 |   |   |   |
| -3 | 0 | 0.0833 | 0.9545 | 1 | 1 | 1 |   |   |   |
| -2.5 | 0 | 0.0417 | 0.8182 | 1 | 1 | 1 |   |   |   |
| -1.5 | 0 | 0 | 0.3182 | 0.9545 | 0.9565 | 1 |   |   |   |
| For the trial, count a pack as "the clock missed it" if the tag still reads below -3.5 °C after 45 minutes. No pack in this test did (coldest probe reading at 45 minutes was -3.3), while three in four did at 30. A strict ready line of -1.5 °C would stop every 30-minute pack, but would also hold two … |   |   |   |   |   |   |   |   |   |
| 3. Which tag type |   |   |   |   |   |   |   |   |   |
| Type | Rated error, -25 to 0 °C | Price each | One roll | Tag every gel pack |   |   |   |   |   |
| 1P (as quoted) | 2.5 | 3.4 |   | 11832 |   |   |   |   |   |
| 2P | 1 | 6.1 | 1525 | 21228 |   |   |   |   |   |
| Gap, 30 to 45 min (°C) | 2.2292 |   |   |   |   |   |   |   |   |
| The average pack warms only about 2 °C between 30 minutes (too soon) and 45 minutes (safe on our Q2 trips). The 1P tag can be out by more than that, so it could pass a pack that is not ready. The bench would need the 2P tag. |   |   |   |   |   |   |   |   |   |
| 4. All 168 readings |   |   |   |   |   |   |   |   |   |
| Pack | Time | Minutes out | Probe °C | Power code | Tag °C | Reads in 5 s | Tag minus probe °C | Difference, ignoring sign |   |
| GP-B01 | 2026-06-23 09:00 | 0 | -20.3 | 15 | -20.61 | 15 | -0.31 | 0.31 |   |
| GP-B02 | 2026-06-23 09:02 | 0 | -21.2 | 18 | -21.34 | 16 | -0.14 | 0.14 |   |
| GP-B03 | 2026-06-23 09:04 | 0 | -20.8 | 13 | -20.42 | 22 | 0.38 | 0.38 |   |
| GP-B04 | 2026-06-23 09:06 | 0 | -20.3 | 14 | -20.55 | 10 | -0.25 | 0.25 |   |
| GP-B05 | 2026-06-23 09:08 | 0 | -20.6 | 15 | -20.38 | 10 | 0.22 | 0.22 |   |
| GP-B06 | 2026-06-23 09:10 | 0 | -20.4 | 12 | -20.57 | 18 | -0.17 | 0.17 |   |
| GP-B07 | 2026-06-23 09:12 | 0 | -20.6 | 19 | -20.81 | 15 | -0.21 | 0.21 |   |
| GP-B08 | 2026-06-23 09:14 | 0 | -20 | 19 | -19.5 | 15 | 0.5 | 0.5 |   |
| GP-B01 | 2026-06-23 09:15 | 15 | -9.3 | 14 | -7.95 | 24 | 1.35 | 1.35 |   |
| GP-B09 | 2026-06-23 09:16 | 0 | -20.7 | 12 | -21.06 | 11 | -0.36 | 0.36 |   |
| GP-B02 | 2026-06-23 09:17 | 15 | -10.1 | 15 | -9.89 | 25 | 0.21 | 0.21 |   |
| GP-B10 | 2026-06-23 09:18 | 0 | -20.7 | 12 | -20.64 | 10 | 0.06 | 0.06 |   |
| GP-B03 | 2026-06-23 09:19 | 15 | -8.6 |   |   | 0 |   |   |   |
| GP-B11 | 2026-06-23 09:20 | 0 | -20.6 | 17 | -19.37 | 13 | 1.23 | 1.23 |   |
| GP-B04 | 2026-06-23 09:21 | 15 | -8.6 | 18 | -7.97 | 26 | 0.63 | 0.63 |   |
| GP-B12 | 2026-06-23 09:22 | 0 | -21.1 | 15 | -21.3 | 11 | -0.2 | 0.2 |   |
| GP-B05 | 2026-06-23 09:23 | 15 | -8.3 | 19 | -8.32 | 20 | -0.02 | 0.02 |   |
| GP-B13 | 2026-06-23 09:24 | 0 | -20.8 | 13 | -20.35 | 20 | 0.45 | 0.45 |   |
| GP-B06 | 2026-06-23 09:25 | 15 | -7.5 | 15 | -7.67 | 15 | -0.17 | 0.17 |   |
| GP-B14 | 2026-06-23 09:26 | 0 | -20.7 | 15 | -20.09 | 17 | 0.61 | 0.61 |   |
| GP-B07 | 2026-06-23 09:27 | 15 | -9.8 | 12 | -9.83 | 23 | -0.03 | 0.03 |   |
| GP-B15 | 2026-06-23 09:28 | 0 | -20.6 | 12 | -20.16 | 13 | 0.44 | 0.44 |   |
| GP-B08 | 2026-06-23 09:29 | 15 | -9.3 | 14 | -9.4 | 17 | -0.1 | 0.1 |   |
| GP-B01 | 2026-06-23 09:30 | 30 | -4.6 | 18 | -3.92 | 29 | 0.68 | 0.68 |   |
| GP-B16 | 2026-06-23 09:30 | 0 | -20.8 | 16 | -20.3 | 26 | 0.5 | 0.5 |   |
| GP-B09 | 2026-06-23 09:31 | 15 | -7.8 | 17 | -7.46 | 13 | 0.34 | 0.34 |   |
| GP-B17 | 2026-06-23 09:32 | 0 | -20.4 | 17 | -20.24 | 30 | 0.16 | 0.16 |   |
| GP-B02 | 2026-06-23 09:32 | 30 | -5.3 | 19 | -5.76 | 22 | -0.46 | 0.46 |   |
| GP-B10 | 2026-06-23 09:33 | 15 | -9.7 | 13 | -9.97 | 12 | -0.27 | 0.27 |   |
| GP-B03 | 2026-06-23 09:34 | 30 | -3.3 | 16 | -3.12 | 25 | 0.18 | 0.18 |   |
| GP-B18 | 2026-06-23 09:34 | 0 | -20.5 | 17 | -20.41 | 15 | 0.09 | 0.09 |   |
| GP-B11 | 2026-06-23 09:35 | 15 | -9.9 | 15 | -9.31 | 13 | 0.59 | 0.59 |   |

… (136 more rows in the original file)

**Sheet: Q2 trips**

| Q2 trips (1,052) with logger results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register columns as supplied. Logger columns worked out from the logger files. Yellow headings are formulas. All times local. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trip | Tote | Model | Account | Route | Logger | Packs out of freezer | Pack close | Out Door 2 | Delivered | Back Door 2 | Credit \$ | Credit code | Min packs were out | Hours, close to delivery | Lowest °C |
| T26-03188 | AC-0188 | V-24 | Stratford LTC Rx | CT-1 | TL-2142 | 2026-04-01 11:17 | 2026-04-01 12:42 | 2026-04-01 14:27 | 2026-04-02 14:53 | 2026-04-06 15:37 |   |   | 85 | 26.18 | 4.8 |
| T26-03189 | AC-0477 | V-24 | Housatonic Pediatrics Group | CT-2 | TL-2004 | 2026-04-01 12:11 | 2026-04-01 13:27 | 2026-04-01 14:53 | 2026-04-02 11:30 | 2026-04-02 17:43 |   |   | 76 | 22.05 | 4 |
| T26-03190 | AC-0618 | E-48 | Housatonic Pediatrics Group | CT-2 | TL-2630 | 2026-04-01 13:12 | 2026-04-01 13:59 | 2026-04-01 14:38 | 2026-04-02 14:42 | 2026-04-03 12:10 |   |   | 47 | 24.72 | 4.6 |
| T26-03191 | AC-0472 | E-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2760 | 2026-04-01 12:57 | 2026-04-01 14:24 | 2026-04-01 16:56 | 2026-04-02 10:17 | 2026-04-06 10:30 |   |   | 87 | 19.88 | 4.5 |
| T26-03192 | AC-0087 | V-24 | Seaside Veterinary Supply | CT-1 | TL-2640 | 2026-04-01 13:28 | 2026-04-01 14:26 | 2026-04-01 16:21 | 2026-04-02 09:28 | 2026-04-03 09:31 |   |   | 58 | 19.03 | 4.5 |
| T26-03193 | AC-0528 | E-24 | Stratford LTC Rx | CT-1 | TL-2696 | 2026-04-01 13:36 | 2026-04-01 14:36 | 2026-04-01 15:37 | 2026-04-02 12:14 | 2026-04-02 17:20 |   |   | 60 | 21.63 | 4.8 |
| T26-03194 | AC-0175 | E-48 | Park Avenue Specialty Pharmacy | I95-N | TL-2550 | 2026-04-01 13:21 | 2026-04-01 14:36 | 2026-04-01 16:19 | 2026-04-02 16:10 | 2026-04-06 12:22 |   |   | 75 | 25.57 | 4.5 |
| T26-03195 | AC-0428 | E-24 | Housatonic Pediatrics Group | CT-2 | TL-2666 | 2026-04-01 14:00 | 2026-04-01 14:45 | 2026-04-01 17:19 | 2026-04-02 13:35 | 2026-04-03 10:09 |   |   | 45 | 22.83 | 4.8 |
| T26-03196 | AC-0286 | V-24 | Housatonic Pediatrics Group | CT-2 | TL-2010 | 2026-04-01 14:32 | 2026-04-01 15:49 | 2026-04-01 16:51 | 2026-04-02 11:54 | 2026-04-02 19:08 |   |   | 77 | 20.08 | 3.8 |
| T26-03197 | AC-0138 | V-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2330 | 2026-04-01 14:33 | 2026-04-01 16:00 | 2026-04-01 16:52 | 2026-04-02 16:06 | 2026-04-03 14:37 |   |   | 87 | 24.1 | 4.3 |
| T26-03198 | AC-0524 | V-24 | Golden Hill Infusion | I95-S | TL-2262 | 2026-04-01 15:03 | 2026-04-01 16:08 | 2026-04-01 16:52 | 2026-04-02 11:13 | 2026-04-02 18:58 |   |   | 65 | 19.08 | 4.7 |
| T26-03199 | AC-0167 | V-24 | Housatonic Pediatrics Group | CT-2 | TL-2514 | 2026-04-01 14:08 | 2026-04-01 16:10 | 2026-04-01 16:49 | 2026-04-02 09:17 | 2026-04-03 15:36 |   |   | 122 | 17.12 | 3.7 |
| T26-03200 | AC-0384 | V-24 | Seaside Veterinary Supply | CT-1 | TL-2562 | 2026-04-01 15:27 | 2026-04-01 16:26 | 2026-04-01 18:26 | 2026-04-02 12:28 | 2026-04-02 18:26 |   |   | 59 | 20.03 | 4.1 |
| T26-03201 | AC-0145 | E-24 | Stratford LTC Rx | CT-1 | TL-2706 | 2026-04-01 15:01 | 2026-04-01 16:36 | 2026-04-01 17:19 | 2026-04-02 17:03 | 2026-04-06 16:23 |   |   | 95 | 24.45 | 5 |
| T26-03202 | AC-0163 | V-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2694 | 2026-04-01 15:22 | 2026-04-01 16:38 | 2026-04-01 17:17 | 2026-04-02 11:34 | 2026-04-05 13:24 |   |   | 76 | 18.93 | 4.4 |
| T26-03203 | AC-0281 | V-24 | Housatonic Pediatrics Group | CT-2 | TL-2462 | 2026-04-01 16:11 | 2026-04-01 16:58 | 2026-04-01 18:35 | 2026-04-02 15:54 | 2026-04-04 14:25 |   |   | 47 | 22.93 | 4.6 |
| T26-03204 | AC-0347 | V-24 | Naugatuck Valley Health District | CT-2 | TL-2586 | 2026-04-01 15:39 | 2026-04-01 17:04 | 2026-04-01 19:12 | 2026-04-02 09:40 | 2026-04-02 18:27 |   |   | 85 | 16.6 | 5 |
| T26-03205 | AC-0041 | V-24 | Seaside Veterinary Supply | CT-1 | TL-2756 | 2026-04-02 11:48 | 2026-04-02 12:42 | 2026-04-02 15:01 | 2026-04-03 13:25 | 2026-04-03 19:30 |   |   | 54 | 24.72 | 4.2 |
| T26-03206 | AC-0015 | V-48 | Housatonic Pediatrics Group | CT-2 | TL-2336 | 2026-04-02 11:24 | 2026-04-02 12:56 | 2026-04-02 14:29 | 2026-04-03 17:05 | 2026-04-06 14:02 |   |   | 92 | 28.15 | 3.5 |
| T26-03207 | AC-0296 | V-24 | Golden Hill Infusion | I95-S | TL-2744 | 2026-04-02 12:01 | 2026-04-02 13:07 | 2026-04-02 15:13 | 2026-04-03 14:51 | 2026-04-04 15:26 |   |   | 66 | 25.73 | 4.1 |
| T26-03208 | AC-0328 | V-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2480 | 2026-04-02 11:07 | 2026-04-02 13:14 | 2026-04-02 13:50 | 2026-04-03 09:31 | 2026-04-07 11:37 |   |   | 127 | 20.28 | 4.5 |
| T26-03209 | AC-0340 | E-48 | Housatonic Pediatrics Group | CT-2 | TL-2220 | 2026-04-02 12:37 | 2026-04-02 13:49 | 2026-04-02 14:27 | 2026-04-03 10:22 | 2026-04-03 19:25 |   |   | 72 | 20.55 | 4.1 |
| T26-03210 | AC-0312 | V-48 | Seaside Veterinary Supply | CT-1 | TL-2582 | 2026-04-02 13:17 | 2026-04-02 14:03 | 2026-04-02 14:58 | 2026-04-03 10:24 | 2026-04-06 14:32 |   |   | 46 | 20.35 | 4.6 |
| T26-03211 | AC-0195 | V-24 | Stratford LTC Rx | CT-1 | TL-2034 | 2026-04-02 13:09 | 2026-04-02 14:28 | 2026-04-02 16:41 | 2026-04-03 15:12 | 2026-04-04 10:48 |   |   | 79 | 24.73 | 4.1 |
| T26-03212 | AC-0495 | V-24 | Golden Hill Infusion | I95-S | TL-2124 | 2026-04-02 12:51 | 2026-04-02 14:40 | 2026-04-02 15:08 | 2026-04-03 08:38 | 2026-04-07 12:43 |   |   | 109 | 17.97 | 4.4 |
| T26-03213 | AC-0168 | V-24 | Seaside Veterinary Supply | CT-1 | TL-2544 | 2026-04-02 13:20 | 2026-04-02 15:27 | 2026-04-02 17:44 | 2026-04-03 10:24 | 2026-04-07 13:32 |   |   | 127 | 18.95 | 3.9 |
| T26-03214 | AC-0421 | E-48 | Seaside Veterinary Supply | CT-1 | TL-2510 | 2026-04-02 14:10 | 2026-04-02 15:31 | 2026-04-02 16:25 | 2026-04-03 08:46 | 2026-04-04 16:53 |   |   | 81 | 17.25 | 4.8 |
| T26-03215 | AC-0066 | V-48 | Seaside Veterinary Supply | CT-1 | TL-2016 | 2026-04-02 14:17 | 2026-04-02 15:39 | 2026-04-02 16:22 | 2026-04-03 12:31 | 2026-04-04 16:58 |   |   | 82 | 20.87 | 4.8 |
| T26-03216 | AC-0018 | V-24 | Stratford LTC Rx | CT-1 | TL-2394 | 2026-04-02 15:34 | 2026-04-02 16:19 | 2026-04-02 18:58 | 2026-04-03 13:11 | 2026-04-05 13:36 |   |   | 45 | 20.87 | 5 |
| T26-03217 | AC-0542 | V-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2180 | 2026-04-02 15:26 | 2026-04-02 16:28 | 2026-04-02 18:22 | 2026-04-03 16:58 | 2026-04-04 13:25 |   |   | 62 | 24.5 | 3.6 |
| T26-03218 | AC-0407 | V-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2346 | 2026-04-02 15:18 | 2026-04-02 16:37 | 2026-04-02 18:15 | 2026-04-03 14:19 | 2026-04-04 11:00 |   |   | 79 | 21.7 | 5.1 |
| T26-03219 | AC-0645 | V-48 | Stratford LTC Rx | CT-1 | TL-2588 | 2026-04-02 15:53 | 2026-04-02 16:38 | 2026-04-02 18:43 | 2026-04-03 16:27 | 2026-04-06 14:40 |   |   | 45 | 23.82 | 3.4 |
| T26-03220 | AC-0183 | V-48 | Stratford LTC Rx | CT-1 | TL-2120 | 2026-04-02 15:06 | 2026-04-02 16:46 | 2026-04-02 18:19 | 2026-04-03 10:42 | 2026-04-05 13:12 |   |   | 100 | 17.93 | 4.3 |
| T26-03221 | AC-0327 | V-48 | Golden Hill Infusion | I95-S | TL-2310 | 2026-04-02 16:24 | 2026-04-02 17:09 | 2026-04-02 18:16 | 2026-04-03 13:24 | 2026-04-03 17:50 |   |   | 45 | 20.25 | 4.1 |
| T26-03222 | AC-0303 | E-24 | Seaside Veterinary Supply | CT-1 | TL-2642 | 2026-04-03 11:20 | 2026-04-03 13:03 | 2026-04-03 13:42 | 2026-04-04 16:45 | 2026-04-07 11:48 |   |   | 103 | 27.7 | 4.7 |
| T26-03223 | AC-0554 | V-48 | Elm City Reagents | I95-N | TL-2204 | 2026-04-03 11:39 | 2026-04-03 13:21 | 2026-04-03 14:12 | 2026-04-04 09:28 | 2026-04-06 14:32 |   |   | 102 | 20.12 | 4.8 |
| T26-03224 | AC-0037 | V-48 | Park Avenue Specialty Pharmacy | I95-N | TL-2256 | 2026-04-03 11:43 | 2026-04-03 13:29 | 2026-04-03 13:59 | 2026-04-04 14:32 | 2026-04-06 13:20 |   |   | 106 | 25.05 | 5.1 |
| T26-03225 | AC-0511 | V-48 | Park Avenue Specialty Pharmacy | I95-N | TL-2202 | 2026-04-03 12:47 | 2026-04-03 13:58 | 2026-04-03 15:28 | 2026-04-04 15:17 | 2026-04-05 12:07 |   |   | 71 | 25.32 | 4 |
| T26-03226 | AC-0053 | V-48 | Park Avenue Specialty Pharmacy | I95-N | TL-2684 | 2026-04-03 13:19 | 2026-04-03 14:04 | 2026-04-03 14:43 | 2026-04-04 11:53 | 2026-04-04 19:53 |   |   | 45 | 21.82 | 4.3 |
| T26-03227 | AC-0501 | V-24 | Housatonic Pediatrics Group | CT-2 | TL-2670 | 2026-04-03 12:44 | 2026-04-03 14:42 | 2026-04-03 16:27 | 2026-04-04 10:39 | 2026-04-04 18:25 |   |   | 118 | 19.95 | 4.8 |
| T26-03228 | AC-0552 | V-24 | Golden Hill Infusion | I95-S | TL-2052 | 2026-04-03 13:16 | 2026-04-03 14:57 | 2026-04-03 16:53 | 2026-04-04 14:47 | 2026-04-05 10:45 |   |   | 101 | 23.83 | 4.7 |
| T26-03229 | AC-0084 | V-48 | Seaside Veterinary Supply | CT-1 | TL-2198 | 2026-04-03 14:16 | 2026-04-03 15:36 | 2026-04-03 17:49 | 2026-04-04 09:27 | 2026-04-07 14:35 |   |   | 80 | 17.85 | 4.1 |
| T26-03230 | AC-0126 | V-24 | Naugatuck Valley Health District | CT-2 | TL-2114 | 2026-04-03 14:12 | 2026-04-03 15:50 | 2026-04-03 16:25 | 2026-04-04 10:40 | 2026-04-07 10:39 |   |   | 98 | 18.83 | 3.8 |
| T26-03231 | AC-0050 | V-48 | Seaside Veterinary Supply | CT-1 | TL-2192 | 2026-04-03 14:55 | 2026-04-03 16:14 | 2026-04-03 18:48 | 2026-04-04 15:01 | 2026-04-05 11:34 |   |   | 79 | 22.78 | 4.5 |
| T26-03232 | AC-0562 | V-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2690 | 2026-04-03 15:21 | 2026-04-03 16:15 | 2026-04-03 16:54 | 2026-04-04 13:52 | 2026-04-05 13:46 |   |   | 54 | 21.62 | 4.4 |
| T26-03233 | AC-0412 | V-48 | Seaside Veterinary Supply | CT-1 | TL-2766 | 2026-04-03 14:33 | 2026-04-03 16:21 | 2026-04-03 18:53 | 2026-04-04 09:53 | 2026-04-04 19:37 |   |   | 108 | 17.53 | 5 |
| T26-03234 | AC-0028 | V-24 | Golden Hill Infusion | I95-S | TL-2004 | 2026-04-03 15:55 | 2026-04-03 17:13 | 2026-04-03 19:21 | 2026-04-04 15:00 | 2026-04-07 10:40 |   |   | 78 | 21.78 | 4.1 |
| T26-03235 | AC-0323 | V-24 | Naugatuck Valley Health District | CT-2 | TL-2666 | 2026-04-06 11:55 | 2026-04-06 12:54 | 2026-04-06 14:25 | 2026-04-07 14:32 | 2026-04-08 12:06 |   |   | 59 | 25.63 | 4.7 |
| T26-03236 | AC-0376 | E-24 | Housatonic Pediatrics Group | CT-2 | TL-2342 | 2026-04-06 11:46 | 2026-04-06 13:19 | 2026-04-06 15:46 | 2026-04-07 12:29 | 2026-04-08 13:11 |   |   | 93 | 23.17 | 4 |
| T26-03237 | AC-0101 | E-24 | Elm City Reagents | I95-N | TL-2690 | 2026-04-06 11:22 | 2026-04-06 13:28 | 2026-04-06 15:38 | 2026-04-07 16:46 | 2026-04-11 15:31 |   |   | 126 | 27.3 | 4.4 |
| T26-03238 | AC-0196 | V-24 | Golden Hill Infusion | I95-S | TL-2702 | 2026-04-06 12:17 | 2026-04-06 13:43 | 2026-04-06 15:37 | 2026-04-07 14:23 | 2026-04-11 11:02 |   |   | 86 | 24.67 | 5.2 |
| T26-03239 | AC-0588 | E-48 | Park Avenue Specialty Pharmacy | I95-N | TL-2468 | 2026-04-06 12:31 | 2026-04-06 13:46 | 2026-04-06 14:17 | 2026-04-07 10:16 | 2026-04-11 14:26 |   |   | 75 | 20.5 | 3.9 |
| T26-03240 | AC-0296 | V-24 | Elm City Reagents | I95-N | TL-2144 | 2026-04-06 13:08 | 2026-04-06 14:10 | 2026-04-06 15:06 | 2026-04-07 13:37 | 2026-04-10 13:23 |   |   | 62 | 23.45 | 4.1 |
| T26-03241 | AC-0399 | E-24 | Housatonic Pediatrics Group | CT-2 | TL-2292 | 2026-04-06 13:22 | 2026-04-06 14:12 | 2026-04-06 14:58 | 2026-04-07 11:03 | 2026-04-11 08:56 |   |   | 50 | 20.85 | 5.1 |
| T26-03242 | AC-0302 | E-24 | Seaside Veterinary Supply | CT-1 | TL-2678 | 2026-04-06 13:20 | 2026-04-06 14:41 | 2026-04-06 15:30 | 2026-04-07 15:20 | 2026-04-10 09:39 |   |   | 81 | 24.65 | 4.7 |
| T26-03243 | AC-0211 | V-48 | Seaside Veterinary Supply | CT-1 | TL-2634 | 2026-04-06 14:01 | 2026-04-06 15:01 | 2026-04-06 17:34 | 2026-04-07 14:51 | 2026-04-08 14:55 |   |   | 60 | 23.83 | 4.9 |
| T26-03244 | AC-0271 | E-24 | Park Avenue Specialty Pharmacy | I95-N | TL-2552 | 2026-04-06 14:36 | 2026-04-06 15:38 | 2026-04-06 17:46 | 2026-04-07 09:42 | 2026-04-07 19:03 |   |   | 62 | 18.07 | 4 |

… (995 more rows and more columns in the original file)

**Sheet: Trial passes**

| Trial: 600 tote passes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per tote per pass, worked out from the reader export. Usable = chip power code 10 to 20 with a temperature (Kelvane datasheet, section 3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass | Power (dBm) | Load | Cart | Tote | Model | Tag heard (times) | Usable temps | Too weak (code 0-9) | Too strong (code 21+) | Outside ID tag heard (times) | Probe °C | Avg usable tag °C | Tag minus probe °C | Difference, ignoring sign |
| P001 | 31.5 | dry | C1 | AC-0117 | E-24 | 7 | 4 | 1 | 0 | 11 | 23.1 | 23.337 | 0.237 | 0.237 |
| P001 | 31.5 | dry | C1 | AC-0317 | E-24 | 3 | 0 | 3 | 0 | 8 | 21.9 |   |   |   |
| P001 | 31.5 | dry | C1 | AC-0631 | E-48 | 5 | 5 | 0 | 0 | 12 | 23.7 | 23.816 | 0.116 | 0.116 |
| P001 | 31.5 | dry | C1 | AC-0506 | E-24 | 5 | 1 | 4 | 0 | 12 | 22.4 | 22.47 | 0.07 | 0.07 |
| P001 | 31.5 | dry | C1 | AC-0526 | E-48 | 5 | 4 | 1 | 0 | 7 | 22.8 | 22.54 | -0.26 | 0.26 |
| P001 | 31.5 | dry | C1 | AC-0350 | E-48 | 6 | 0 | 6 | 0 | 10 | 22.3 |   |   |   |
| P002 | 31.5 | dry | C2 | AC-0145 | E-24 | 8 | 3 | 0 | 4 | 8 | 21.5 | 21.697 | 0.197 | 0.197 |
| P002 | 31.5 | dry | C2 | AC-0371 | E-24 | 4 | 0 | 4 | 0 | 9 | 22.7 |   |   |   |
| P002 | 31.5 | dry | C2 | AC-0378 | E-24 | 6 | 5 | 0 | 0 | 5 | 22.4 | 22.23 | -0.17 | 0.17 |
| P002 | 31.5 | dry | C2 | AC-0132 | E-48 | 6 | 3 | 2 | 0 | 9 | 23.6 | 23.503 | -0.097 | 0.097 |
| P002 | 31.5 | dry | C2 | AC-0009 | E-24 | 8 | 8 | 0 | 0 | 12 | 22.8 | 22.786 | -0.014 | 0.014 |
| P002 | 31.5 | dry | C2 | AC-0380 | E-48 | 7 | 7 | 0 | 0 | 12 | 21.9 | 21.663 | -0.237 | 0.237 |
| P003 | 31.5 | dry | C3 | AC-0027 | E-24 | 6 | 4 | 0 | 1 | 12 | 22 | 21.795 | -0.205 | 0.205 |
| P003 | 31.5 | dry | C3 | AC-0213 | E-24 | 8 | 3 | 0 | 4 | 6 | 22.4 | 22.37 | -0.03 | 0.03 |
| P003 | 31.5 | dry | C3 | AC-0292 | E-48 | 6 | 4 | 2 | 0 | 5 | 22.6 | 22.567 | -0.033 | 0.033 |
| P003 | 31.5 | dry | C3 | AC-0517 | E-24 | 6 | 0 | 6 | 0 | 6 | 23.3 |   |   |   |
| P003 | 31.5 | dry | C3 | AC-0021 | E-24 | 5 | 0 | 5 | 0 | 12 | 23.4 |   |   |   |
| P003 | 31.5 | dry | C3 | AC-0474 | E-48 | 7 | 6 | 0 | 0 | 8 | 21.8 | 21.845 | 0.045 | 0.045 |
| P004 | 31.5 | dry | C4 | AC-0063 | E-24 | 5 | 3 | 1 | 0 | 5 | 23.3 | 22.807 | -0.493 | 0.493 |
| P004 | 31.5 | dry | C4 | AC-0024 | E-24 | 6 | 4 | 0 | 2 | 6 | 22.5 | 22.405 | -0.095 | 0.095 |
| P004 | 31.5 | dry | C4 | AC-0433 | E-24 | 6 | 3 | 3 | 0 | 5 | 23.1 | 23.083 | -0.017 | 0.017 |
| P004 | 31.5 | dry | C4 | AC-0610 | E-24 | 4 | 4 | 0 | 0 | 5 | 21.7 | 21.8 | 0.1 | 0.1 |
| P004 | 31.5 | dry | C4 | AC-0519 | E-48 | 6 | 3 | 0 | 3 | 8 | 23.2 | 23.327 | 0.127 | 0.127 |
| P004 | 31.5 | dry | C4 | AC-0182 | E-48 | 5 | 1 | 3 | 0 | 11 | 22.7 | 22.57 | -0.13 | 0.13 |
| P005 | 31.5 | dry | C5 | AC-0116 | E-24 | 4 | 1 | 0 | 3 | 5 | 22.9 | 23.11 | 0.21 | 0.21 |
| P005 | 31.5 | dry | C5 | AC-0218 | E-48 | 5 | 3 | 0 | 2 | 12 | 23.4 | 23.523 | 0.123 | 0.123 |
| P005 | 31.5 | dry | C5 | AC-0528 | E-24 | 4 | 4 | 0 | 0 | 5 | 21.8 | 21.815 | 0.015 | 0.015 |
| P005 | 31.5 | dry | C5 | AC-0617 | E-48 | 7 | 5 | 0 | 0 | 9 | 21.4 | 21.166 | -0.234 | 0.234 |
| P005 | 31.5 | dry | C5 | AC-0635 | E-24 | 5 | 5 | 0 | 0 | 11 | 23.2 | 23.084 | -0.116 | 0.116 |
| P005 | 31.5 | dry | C5 | AC-0662 | E-24 | 0 | 0 | 0 | 0 | 7 | 22 |   |   |   |
| P006 | 31.5 | dry | C6 | AC-0085 | E-24 | 4 | 0 | 4 | 0 | 10 | 22.2 |   |   |   |
| P006 | 31.5 | dry | C6 | AC-0354 | E-24 | 5 | 5 | 0 | 0 | 5 | 22.4 | 22.486 | 0.086 | 0.086 |
| P006 | 31.5 | dry | C6 | AC-0581 | E-48 | 5 | 5 | 0 | 0 | 8 | 22.5 | 22.442 | -0.058 | 0.058 |
| P006 | 31.5 | dry | C6 | AC-0189 | E-24 | 6 | 4 | 0 | 2 | 11 | 21.9 | 21.695 | -0.205 | 0.205 |
| P006 | 31.5 | dry | C6 | AC-0458 | E-48 | 7 | 4 | 0 | 1 | 10 | 22.7 | 22.73 | 0.03 | 0.03 |
| P006 | 31.5 | dry | C6 | AC-0561 | E-24 | 8 | 1 | 7 | 0 | 11 | 23 | 23.22 | 0.22 | 0.22 |
| P007 | 31.5 | dry | C1 | AC-0117 | E-24 | 6 | 1 | 5 | 0 | 6 | 22.2 | 22.44 | 0.24 | 0.24 |
| P007 | 31.5 | dry | C1 | AC-0317 | E-24 | 5 | 4 | 0 | 1 | 6 | 22 | 21.83 | -0.17 | 0.17 |
| P007 | 31.5 | dry | C1 | AC-0631 | E-48 | 7 | 7 | 0 | 0 | 9 | 22.4 | 22.187 | -0.213 | 0.213 |
| P007 | 31.5 | dry | C1 | AC-0506 | E-24 | 4 | 1 | 3 | 0 | 10 | 21.7 | 21.88 | 0.18 | 0.18 |
| P007 | 31.5 | dry | C1 | AC-0526 | E-48 | 6 | 2 | 3 | 0 | 9 | 22.2 | 22.335 | 0.135 | 0.135 |
| P007 | 31.5 | dry | C1 | AC-0350 | E-48 | 6 | 0 | 6 | 0 | 11 | 22.9 |   |   |   |
| P008 | 31.5 | dry | C2 | AC-0145 | E-24 | 5 | 4 | 0 | 0 | 10 | 22.3 | 21.845 | -0.455 | 0.455 |
| P008 | 31.5 | dry | C2 | AC-0371 | E-24 | 2 | 0 | 2 | 0 | 8 | 22.2 |   |   |   |
| P008 | 31.5 | dry | C2 | AC-0378 | E-24 | 6 | 4 | 2 | 0 | 11 | 23 | 23.108 | 0.108 | 0.108 |
| P008 | 31.5 | dry | C2 | AC-0132 | E-48 | 8 | 5 | 3 | 0 | 7 | 23.7 | 23.964 | 0.264 | 0.264 |
| P008 | 31.5 | dry | C2 | AC-0009 | E-24 | 7 | 5 | 1 | 0 | 7 | 22.7 | 22.63 | -0.07 | 0.07 |
| P008 | 31.5 | dry | C2 | AC-0380 | E-48 | 4 | 0 | 4 | 0 | 12 | 23.3 |   |   |   |
| P009 | 31.5 | dry | C3 | AC-0027 | E-24 | 8 | 4 | 4 | 0 | 5 | 22.3 | 22.33 | 0.03 | 0.03 |
| P009 | 31.5 | dry | C3 | AC-0213 | E-24 | 4 | 4 | 0 | 0 | 11 | 22.3 | 22.665 | 0.365 | 0.365 |
| P009 | 31.5 | dry | C3 | AC-0292 | E-48 | 5 | 0 | 5 | 0 | 6 | 22.7 |   |   |   |
| P009 | 31.5 | dry | C3 | AC-0517 | E-24 | 4 | 4 | 0 | 0 | 12 | 22.5 | 23.005 | 0.505 | 0.505 |
| P009 | 31.5 | dry | C3 | AC-0021 | E-24 | 6 | 6 | 0 | 0 | 7 | 22.8 | 22.868 | 0.068 | 0.068 |
| P009 | 31.5 | dry | C3 | AC-0474 | E-48 | 5 | 5 | 0 | 0 | 9 | 22.6 | 22.406 | -0.194 | 0.194 |
| P010 | 31.5 | dry | C4 | AC-0063 | E-24 | 4 | 3 | 0 | 0 | 10 | 23.9 | 23.593 | -0.307 | 0.307 |
| P010 | 31.5 | dry | C4 | AC-0024 | E-24 | 6 | 6 | 0 | 0 | 7 | 21.9 | 21.79 | -0.11 | 0.11 |
| P010 | 31.5 | dry | C4 | AC-0433 | E-24 | 5 | 5 | 0 | 0 | 5 | 22.6 | 22.818 | 0.218 | 0.218 |

… (543 more rows in the original file)

**Sheet: Assumptions and checks**

| Assumptions, method and checks |   |   |
|---|---|---|
| Method |   |   |
| 1 | Logger times are in UTC. The register is local. Logger times were moved back 4 hours (Eastern daylight time). Each trip was matched to the file from its own logger that started within 12 hours of pack close. 1,043 of 1,052 matched, each to exactly one file. |   |
| 2 | Only readings between pack close and delivery count towards a bad trip (Schedule C.2). Warm readings after the customer opens the tote do not. |   |
| 3 | A spell is measured from the first to the last reading outside the limits. Loggers read every 15 minutes, so a spell could be up to 30 minutes longer than shown. It makes no difference: the shortest bad spell is 90 minutes, and the only other spells outside limits are single readings (21 trips), … |   |
| 4 | Temperature at a door or delivery is the last logger reading at or before that time. |   |
| 5 | Trial reads were matched to passes by the start and end times in the manifest, allowing the last second to finish. No trial tag was heard outside its own pass. Reads of other totes near the door were left out. |   |
| 6 | Worked example. Trip T26-03675, logger TL-2672, file started 2026-05-12T20:17:04Z, which is 4:17 PM local. Pack close 4:37 PM. The first reading below 2.0 °C is the 12th in the file (7:02 PM). The last is the 46th (3:32 AM). That is 34 gaps of 15 minutes, or 510 minutes. Coldest -0.7 °C. |   |
| Assumptions |   |   |
| 7 | The logger rides with the product, so its temperature stands for product temperature. |   |
| 8 | V totes: the fleet list says the liner is a six-sided vacuum panel, lid included. These panels normally have a metal film skin, which blocks radio. I have assumed a tag inside would not read with the lid on. Nobody has tested it. If it did read, the answer would not change, because the tag still … |   |
| 9 | 45 minutes is taken as the normal bench minimum because the register bunches there (42 trips at exactly 45, only 53 of 1,039 below). There is no written bench standard in the folder. Carmen should confirm. |   |
| 10 | Holding the bench to its own minimum is treated as enforcing what we already do, so no customer notice. If the account agreements are read more strictly, Schedule C.7 (60 days for a change to conditioning) would apply. Tagged packs going out to customers could count as a packaging change, so the … |   |
| 11 | The reader and desk antenna used on June 23, and the 24 tagged packs, are assumed to be still on site. The quote says the loan reader can stay until installation; it does not mention the desk antenna. |   |
| 12 | The power limit is my reading of the FCC rule for this band. Whether the Kelvane readers are certified for US use is not stated in their papers, so it is a question in the letter. |   |
| 13 | A year is four times Q2. Q2 has no mid-summer or winter in it. |   |
| Things in the files worth knowing |   |   |
| 14 | The bench notes do not say which tag type (1P or 2P) was on the gel packs. The readings look more like 2P. |   |
| 15 | The bench tags went on straight from the freezer. The datasheet says to apply at 10 °C or above on a clean, dry surface, and does not list gel packs as a mounting surface or give a freeze/thaw life. Tags for the trial should go on thawed, dry packs. |   |
| 16 | 9 Q2 trips have no logger file (6 dead loggers, 3 with no file). Schedule C.4 promises a record for every shipment, so those are small gaps of our own. |   |
| 17 | The 5 trips packed within 30 minutes that did not go cold are between 24 and 29 minutes. Every trip under 24 minutes went cold. |   |
| Checks |   |   |
|   | Credits coded TEMP add up to the \$24,255 in the quote | OK |
|   | Every TEMP credit is on a bad trip (43) | OK |
|   | Bad trips listed one by one = bad trips counted | OK |
|   | Freezer-time table covers every trip with a file | OK |
|   | Kelvane's 237 of 240 reproduced | OK |
|   | Trial rows = 600 | OK |
|   | Quote total = \$14,674 | OK |
|   | Savings claim = \$111,387 | OK |

## Memo\_Kelvane\_T3\_tags.docx

[Open the file](output/Memo_Kelvane_T3_tags.docx) · Word document, 139 KB

**Memo**

**To** Bernice Chavez

**From** RFID, ticket ACT-1187

**Copy** Carmen Porter, Jacqueline Nguyen

**Date** July 17, 2026

**Subject** Kelvane temperature tags: where they help us and where they don’t

#### The short answer

**Don’t sign the quote. Let it run out on the 31st, and keep the loggers.** Tags in the totes would not have prevented any of our 43 temperature credits last quarter, and our customer agreements need the record the loggers make.

**There is one place the tag does look useful: on a gel pack, at the pack bench, before the lid goes on.** That is where our most expensive problem starts. In Q2, 19 shipments got too cold because the gel packs went in too soon after the freezer. They cost \$14,360, which is 59% of all our temperature credits. We can stop most of that now, for free, with a 45-minute rule. The tag may make a good second check.

#### What I need you to decide

| **Decision**                      | **What I recommend**                                                                                                                           | **Cost**                                                       |
|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| 1\. The Kelvane quote             | **No.** The letter for Monday says so and keeps the door open.                                                                                 | Avoids \$14,674 in year one and \$4,680 a year after           |
| 2\. A 45-minute rule at the bench | **Yes, from Monday.** No lid goes on until the gel packs have been out of the freezer 45 minutes. The bench tablet already records both times. | \$0. About four totes a week would wait, 14 minutes on average |
| 3\. A six-week gel pack tag trial | **Yes, on the kit Kelvane lent us.** Buy only if it catches packs the clock misses.                                                            | \$0 if they leave the kit. About \$2,705 to buy it for real    |

#### Why tags in the totes don’t help

The tag has no battery and no memory. It only knows the temperature at the moment a reader a few feet away wakes it up. We have one reader, at Door 2. So each trip would give us two readings: one as the tote leaves, and one when it comes back empty. What happens in between is a blank. Here is one of the trips we paid a credit on, from its own logger.

(picture: Temperature in the tote on trip T26-03675. It left Door 2 at 4.2 C, fell below 2 C for eight and a half hours overnight, was back to 4.4 C at delivery, and read 21.5 C when the empty tote returned.)

*Trip T26-03675 to Golden Hill, \$490 credit. Orange dots are the only moments a tag could have been read.*

I checked all 1,043 Q2 trips that have a logger file. On 46 of them the tote was outside 2 to 8 °C for more than 30 minutes, the limit in our agreements. We credited 43, and the account let the other three go.

- **Going out,** 39 of the 46 still looked normal at Door 2. The other seven were already too cold, and had been for 40 to 87 minutes. The limit had passed before the tag could tell us.

- **Coming back,** all 1,043 were warm, because the customer had opened the tote. That is what Kelvane’s “43 of 43” is. It is true, but it is just as true of the trips where nothing went wrong. The alert would go off every time.

- **At the customer,** readers for the four vans (\$9,400 extra) would have shown 12 of the 46, all too warm, after the damage was done. None of the 19 cold ones would have shown, because they had recovered by then.

#### Other problems with what they’ve quoted

- **The good trial result was on empty totes.** Gel packs and product are mostly water, and water soaks up radio. With loaded totes, at a power we are allowed to use, Door 2 picked up the tag 88 times in 120 and got a usable temperature only 29 times.

- **We’d lose track of totes.** The quote drops the ID label we use now. In those same 120 passes the old label, on the outside, was read 119 times. The new tag missed about one tote in four.

- **The V totes were never tried.** They are 61% of the fleet. Their vacuum panels normally have a metal skin, which blocks radio, so I expect no reading at all with the lid on.

- **The door was set too strong for the US.** Their trial setting put out about 9 watts. The limit is 4. The quote would install that same setting. Our own reader is fine.

- **It measures the tote wall, not the product.** In loaded totes the tag read about 1.1 °C colder than the product. The tag in the quote is also a less accurate type than the one we tried.

- **The loggers have to stay.** We promise every account a calibrated temperature record for each shipment. Two spot readings are not that. (Nine Q2 trips came back with no logger file, so we have small gaps of our own to close.) Any change in monitoring also needs 60 days’ notice.

#### The money

| **Savings per year**        | **Kelvane say** | **I find** | **Why**                                    |
|-----------------------------|-----------------|------------|--------------------------------------------|
| Logger costs                | \$14,367        | \$0        | The loggers stay                           |
| Temperature credits avoided | \$97,020        | \$0        | None would have been caught in time        |
| **Total**                   | **\$111,387**   | **\$0**    | **Against a cost of \$14,674 in year one** |

Two fair challenges to that. If we really could drop the loggers, we would save \$14,767 a year, so the system would take about a year to pay back, not the 1.6 months they show. And if you count the seven already-cold totes as saved because we could have stopped them at the door, I get about \$2,700 a year once the missed readings are allowed for. That is less than Kelvane’s \$4,680 yearly fee.

#### Where the tag is useful

The gel packs come out of the freezer at -20 °C and need time to warm before they go in with the product. When the bench is rushed, they go in too cold and pull the product below 2 °C an hour or more later. Our Q2 records are very clear on it:

| **Time gel packs were out before the lid went on** | **Trips** | **Too cold** | **Credits** |
|----------------------------------------------------|-----------|--------------|-------------|
| 30 minutes or less                                 | 24        | 19           | \$14,360    |
| More than 30 minutes                               | 1,006     | 0            | \$0         |

**The rule.** The longest any pack had been out on a trip that still went cold was 30 minutes, so 45 gives us a margin. It also looks like what the bench normally does: only 53 trips in the quarter were quicker. It would have covered all 19 cold trips, including the seven above. (Another 13 trips have no freezer time recorded. None went cold.)

**The tag.** A clock tells you how long a pack has been out, not whether it is ready. A tag on the pack can tell you. It works here because the pack is still mostly ice, which lets radio through, there is no lid in the way, and the reader is two feet above it. In Tunde’s bench test it read 161 times out of 168.

**The trial.** One tagged pack comes out of the freezer with each tote’s set, gets checked, and goes back. Tunde already has 24 tagged, enough for our busiest day (19 totes). They stay in the building, so customers need no notice. After six weeks, if the tag has found packs still below -3.5 °C after 45 minutes (colder than any pack in Tunde’s test at that point), we buy the desk reader and one roll of 250 of their more accurate tags, about \$2,705. That pays for itself if it stops four cold shipments the clock would have missed. If it never disagrees with the clock, we don’t need it, and we’ve spent nothing.

#### What this won’t fix

- **The 27 warm shipments,** \$9,895 in credits. Every one was on a trip of more than 22 hours from packing to delivery, and 20 of the 27 were in E totes, which have the lighter insulation. The bench rule won’t touch these. I’d look next at keeping E totes off the long runs.

- **Pedro’s “more live” request.** This tag isn’t live. Please don’t let us tell Housatonic or Golden Hill that a chip in every tote tracks temperature. That would take a battery tracker that phones home, which is a different product. I haven’t priced one.

#### What I assumed

The logger temperature stands for the product’s. A year is four times Q2, which is rough because credits vary. The 45 minutes comes from the records, as I found no written bench standard, so Carmen should confirm it. I treated it as enforcing our normal practice, not as a change that needs customer notice. The loan reader, its desk antenna and Tunde’s 24 tagged packs are assumed to be still here. If Kelvane want the kit back, the desk reader alone is \$1,180. Nobody has tested a tag in a V tote. The workings are in the Excel file, and its first sheet traces each number here to its source.

## Reply\_to\_Kelvane\_KQ-2231.docx

[Open the file](output/Reply_to_Kelvane_KQ-2231.docx) · Word document, 37 KB

**Ash Creek Thermal Returnables LLC**

Bridgeport, Connecticut

July 20, 2026

Applications Engineering  
Kelvane Sensing Ltd  
Cambridge, UK

**Your proposal KQ-2231**

Hello all,

Thank you for the proposal, for the loan kit, and for sending your engineer over in June. You have been a pleasure to deal with.

We have been through it carefully against our own second-quarter trips, and we are not going to go ahead with KQ-2231. Please don’t hold tags or the August 17 installation week for us. The tag itself did well. It just doesn’t fit how our totes travel:

- Our totes pass one reader, on the way out and again when they come home empty. Our trouble happens in between, where nothing can read a tag. By the time a tote is back at Door 2 the customer has opened it, so it reads warm whether the trip went well or badly.

- Our customer agreements call for a calibrated record of the whole trip, so the loggers need to stay.

- In the later passes we ran ourselves, loaded totes read a good deal less well than the empty ones. We are happy to share those reads.

There is one place we would like to explore with you. In a bench test on June 23 your tags read very well on our gel packs as they warmed up from the freezer. A quick check that a pack is ready before it goes in a tote could be useful to us. Could you help with three things?

1.  Could we keep the loan reader and desktop antenna until the end of September, to run a proper trial at the bench?

2.  Could you send a separate price for the desk kit (KV-D6 and KR-1) with one roll of 250 T3-WM-2P tags?

3.  Can you confirm that the kit works without a Cloud subscription, that the reader is certified for use in the US, and that the tag will hold up to repeated freezing and thawing on a water gel pack?

One friendly heads-up. By our arithmetic, the June 9 door setting (31.5 dBm into the 9 dBi antennas) comes out at nearly 40 dBm, and the US limit is 36. It is worth a look before your next installation over here.

If the bench trial goes well, we would be glad to talk again. Thank you for all the work you put in.

Best wishes,

Bernice Chavez  
Owner, Ash Creek Thermal Returnables LLC
