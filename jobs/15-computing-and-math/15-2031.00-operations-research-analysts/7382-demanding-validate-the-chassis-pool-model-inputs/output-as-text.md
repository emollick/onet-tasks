# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chassis\_pool\_inputs\_memo.docx

[Open the file](output/Chassis_pool_inputs_memo.docx) · Word document, 82 KB

**To:** Astrid Schultz and Adam Carr, Leeward Star Line

**From:** Susan Santiago, Operations Analysis, Mokauea Equipment Services

**Date:** January 30, 2026

**Subject:** Numbers for the chassis pool model

Adam can load our figures for requests, days on the street, shop share and days unavailable. Every one with a precision target meets it. Two inputs are not ready: the starting units need a fresh count on Monday morning, and we have **no figure at all for days to get extra units**.

On your two questions: a 40 is out **8.1 days** on average, not 17.5 and not 5.4. And I am not good with using December. The per diem increase shows no effect so far.

[TABLE]

#### Which is right, the street audit or the gate system?

Both sets of records are right, and they agree: all 159 of Brandon's chassis are in our gate files with matching dates. They answer different questions. A one-day walk mostly finds chassis that stay out a long time. One that is out 40 days is ten times as likely to be seen as one out four. So 17.5 is the average for chassis on the street that day. Adam's model draws a stay for each trip, and it needs the average trip.

With trips averaging 8.1 days, a one-day walk should find an average of about 17. Going the other way, correcting Brandon's list for the long stays it favors gives 8.1. Our yard count, which uses no return dates, gives 7.9. **Adam should load 8.1 for 40s and 4.6 for 20s.**

Our own gate averages were wrong too. The system closes a move at day 30 and bills it long term, so it never records the real return. It also lost 78 returns in the fall when 40s came back under new numbers. Both are fixed in the workbook, and Brandon's receipts helped.

#### Is the per diem increase working?

Not that we can see. Ronald's 5.4 days counts only the December 40s that were already back: 552 of 726. The slower 174 were still out at New Year's. Any month looks like that on its last day.

**40s: average days out by month of outgate**

(picture)

Counting every chassis, November and December ran 0.2 day shorter than September and October over the first 30 days, with a margin of 0.5 day either way. That is no measurable change. It rules out a drop from seven days to five and a half. A change under about 10% could be hiding. By early May, January to March outgates will have had 30 days to come back, and we can test again.

#### What changed last fall

Requests did not go up. Stays did. Before Labor Day 40s averaged 6.1 days. Since then they average 8.1, and all of the increase is in one block of work, about 30% of 40s, which went from 6.2 days to 12.6. The timing and Brandon's audit both point to the new drop-and-hook work at the Kapolei DC. Everything else, and all the 20s, stayed where it was. That is why the 40GN figure uses only outgates from September 2.

**Astrid, the 8.1 holds only if that work continues through January 2027.** If it ends, 40s go back to about 6.1. That table is in the workbook too. Please tell Adam which to plan on.

#### What Adam can rely on

- **The records.** On 98% of count days since April, outgates and returns match Ethan's yard count once the few long stays with uncertain dates are allowed for.

- **The inputs as a set.** I ran last fall through a rough copy of the model's steps, with the fleet we really had. We filled 75% of 40GN requests the same day. The new inputs give 72%, with runs from 54% to 87%. The v0.3 inputs give almost 100%, which means no shortage. This tested the inputs; I did not look at pool size.

#### What Adam should change in the model

- **Use four day types.** The rush is the day after a ship arrives, not the day it arrives: 45 forties against 25 on an ordinary weekday. Mondays (30) and Saturdays (10) differ too. Poisson is too narrow for 40s on weekdays.

- **Count each request once.** The 1,559 refusal lines are 839 requests, and 600 of those went out later. Adding the lines to outgates counts them twice.

- **Load the tables for days on the street and days unavailable.** The street tables already allow for the next-open-day rule.

- **Count days unavailable from the gate, not from the work order.** The 1.7 was shop time, averaged with 263 annual inspections that take under two hours. A bad order chassis waits about four days before the shop starts and spends about two in it.

- **Let about a quarter of refused requests drop out.** In 2025, 26% never went out. If they all wait, a short pool looks far worse than it was: 30% filled the same day last fall, not 75%.

- **Start from 202 forties and 73 twenties.** The register also lists 14 forties at Kahului, scrapped units and old numbers.

#### What we cannot give you, and what it would take

| **Missing**                        | **What to collect**                                                                                        | **How much, how long**                                                                                                                   |
|------------------------------------|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **Days to get extra units**        | Order, ship, harbor arrival and in-service dates for past chassis orders, plus current builder quotes      | At least 5 past deliveries and 2 or 3 quotes. A file search, with no waiting. Until then, run with ordering switched off; do not load 90 |
| **Starting units on February 2**   | 05:30 yard count, open interchange list and long-term desk list, all from that morning                     | One morning. The workbook has December 31: 40s were 186 out, 13 bad order, 3 ready; 20s were 34, 2 and 37                                |
| **Return dates after day 30**      | The long-term desk's actual return dates                                                                   | 162 moves from 2025, then monthly. We used the latest possible date. It moves the average by less than 0.1 day                           |
| **Stays at the Kapolei DC itself** | Destination on each 40GN outgate. The gate does not record it, so we followed the work through its trucker | About 175 outgates: roughly 5 weeks, plus 30 days for returns                                                                            |
| **2026 ship schedule**             | Planned arrivals for both weekly services                                                                  | The run calendar assumes Mondays and Thursdays, as in 2025                                                                               |

One limit on the records: pool rules bar us from showing one line another user's name, code or release numbers. The 11,540 moves have no line, carrier or release columns. Both this memo and the workbook can go to all three lines.

## Chassis\_pool\_model\_inputs.xlsx

[Open the file](output/Chassis_pool_model_inputs.xlsx) · Excel workbook, 1.1 MB

**Sheet: Read me**

| Honolulu Neutral Chassis Pool: inputs for the fleet model |   |
|---|---|
| Mokauea Equipment Services, for Leeward Star Line. Data to 31 December 2025. Whole pool, all contributing lines, Oahu only. |   |
| Tab | What is in it |
| Values to load | Start here. One row per input per size, with low and high ends, source, and settings to change |
| Distributions | Tables of values and probabilities for days on the street and days unavailable |
| Data needed | The list of data the model needs: what each item is, where it comes from, how good it has to be, what we have |
| Checks and tests | Every check and test, the result, and what it changes |
| Check detail | Tables behind the checks, including the monthly stays, the audit comparison and the replay of 2025 |
| Run calendar | Open days and day type for every date from 2 February 2026 to 31 January 2027 |
| Start position | Ready, street and bad order at 31 December, with days out for every unit. Retake on 2 February |
| Daily 2025 | One row per day: requests, outgates, refusals, sign time, yard count |
| Moves 2025 | Cleaned movement records, one row per move, 11,540 rows |
| Shop returns | The 881 bad order returns behind days unavailable |
| Record fixes | The 37 duplicates removed and 78 returns rejoined |
| From raw files to 11,540 moves |   |
| Rows in the two closed files and the open file | 11655 |
| Less duplicate rows | -37 |
| Less unmatched ingates joined to their outgate | -78 |
| Moves | 11540 |
| Rows on the Moves 2025 tab | 11540 |
| Good to know |   |
| Confidentiality. The Operating Rules (8.2, 8.3) bar us from giving one line anything that names another line, a motor carrier or another line's release numbers. Those columns are gone from the moves. Nothing in this workbook names a line or carrier as the user of a chassis, so it can go to all … |   |
| Moves 2025, estimated returns. 150 long stays have no return date in our files. The date shown is the latest it could have been; the column beside it gives the earliest. Filter on "How the return is known" to leave them out. |   |
| Moves 2025, averages. Do not average the days column straight down. 220 rows are units still out, and their days are only "so far". Filter for a period that has had at least 30 days to return, or use the tables. |   |
| Units that left in 2024 and came back in 2025 are not in the gate files supplied, so they are not in the moves. |   |
| Where a figure is a formula it recalculates from the tabs here. Averages that allow for units still out, the distribution tables and the ranges were worked out separately and are entered as values. |   |

**Sheet: Values to load**

| Values to load |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per input per size. Green rows are ready to load. Yellow rows need a refresh on 2 February. Red rows have no value we can support. |   |   |   |   |   |   |   |   |   |   |
| Input | Size | Value | Spread or distribution | Low end (95%) | High end (95%) | Half-width, % of value | You need (%) | Good enough? | Where it came from | v0.3 had |
| Requests per open day, 40GN |   |   |   |   |   |   |   |   |   |   |
| Day after a ship | 40GN | 45.1081 | Negative binomial, variance 170, size k = 16.3 | 42.087 | 48.1292 | 0.067 |   | see average | 74 open days. Requests counted once each, on the day first asked for: outgates plus refused requests that never went out | 33.5 Poisson, every day |
| Monday | 40GN | 29.925 | Negative binomial, variance 99, size k = 12.9 | 26.7364 | 33.1136 | 0.1066 |   | see average | 40 open days. Requests counted once each, on the day first asked for: outgates plus refused requests that never went out | 33.5 Poisson, every day |
| Other weekday | 40GN | 24.8391 | Negative binomial, variance 62, size k = 16.6 | 23.1603 | 26.5178 | 0.0676 |   | see average | 87 open days. Requests counted once each, on the day first asked for: outgates plus refused requests that never went out | 33.5 Poisson, every day |
| Saturday | 40GN | 10.0732 | Poisson (variance 13.5) | 8.9126 | 11.2337 | 0.1152 |   | see average | 41 open days. Requests counted once each, on the day first asked for: outgates plus refused requests that never went out | 33.5 Poisson, every day |
| Average open day (check only, do not load) | 40GN | 29.4687 | The four day types in their 2025 mix. Run-year mix gives nearly the same | 28.2467 | 30.6907 | 0.0415 | 0.07 | Yes | 17 March to 31 December, when refusals were being logged (242 open days) | 33.5 |
| Requests per open day, 20SL |   |   |   |   |   |   |   |   |   |   |
| Day after a ship | 20SL | 13.2316 | Negative binomial, variance 25, size k = 14.9 | 12.2133 | 14.2499 | 0.077 |   | see average | 95 open days. Outgates; no 20SL was ever refused | 9.4 Poisson, every day |
| Monday | 20SL | 9.52 | Poisson (variance 9.6) | 8.6412 | 10.3988 | 0.0923 |   | see average | 50 open days. Outgates; no 20SL was ever refused | 9.4 Poisson, every day |
| Other weekday | 20SL | 8.8426 | Negative binomial, variance 11, size k = 31.2 | 8.2 | 9.4852 | 0.0727 |   | see average | 108 open days. Outgates; no 20SL was ever refused | 9.4 Poisson, every day |
| Saturday | 20SL | 3.6538 | Poisson (variance 3.8) | 3.1084 | 4.1993 | 0.1493 |   | see average | 52 open days. Outgates; no 20SL was ever refused | 9.4 Poisson, every day |
| Average open day (check only, do not load) | 20SL | 9.4361 | The four day types in their 2025 mix. Run-year mix gives nearly the same | 9.0158 | 9.8563 | 0.0445 | 0.07 | Yes | All 305 open days of 2025 | 9.4 |
| Days on the street (calendar days, outgate to return) |   |   |   |   |   |   |   |   |   |   |
| Days on the street | 40GN | 8.1 | Load the table, Distributions columns A to C. Median 5.1, nine in ten back by day 17, 2.7% still out after day 30. Not exponential | 7.7857 | 8.3876 | 0.0388 | 0.1 | Yes | 2,794 outgates from 2 September on. Units still out are kept in as "at least this long". Returns after day 30 from audit receipts or latest possible date | 5.4 exponential |
| Days on the street | 20SL | 4.58 | Load the table, Distributions columns E to G. Median 3.0, nine in ten back by day 8, 0.8% still out after day 30. Not exponential | 4.3825 | 4.7952 | 0.047 | 0.1 | Yes | All 2,878 outgates of 2025. No change after Labor Day, so the whole year is used | 3.6 exponential |
| Returns needing the shop |   |   |   |   |   |   |   |   |   |   |
| Share of returns needing the shop | 40GN | 0.0867 | One yes/no draw per return (735 of 8,476 returns) | 0.0809 | 0.0929 | 0.0713 |   | no need stated | Returns marked bad order at the gate, plus 16 long stays that went to repair on return. Annual inspections left out: 263 in the year, under two hours each, done on units standing in the yard | 10% |
| Share of returns needing the shop | 20SL | 0.057 | One yes/no draw per return (162 of 2,844 returns) | 0.049 | 0.0661 | 0.1603 |   | no need stated | Returns marked bad order at the gate. Annual inspections left out: 263 in the year, under two hours each, done on units standing in the yard | 10% |
| Days unavailable (gate-in to ready) |   |   |   |   |   |   |   |   |   |   |
| Days unavailable | 40GN | 6.09 | Load the table, Distributions columns I to K. Of this, about 3.9 days waiting for the shop, 2.1 in it | 5.86 | 6.3 | 0.0378 | 0.15 | Yes | 719 bad order returns matched one for one to repair work orders. Those still in the shop at New Year's are kept in as "at least this long" | 1.7 |
| Days unavailable | 20SL | 6.51 | Load the table, Distributions columns M to O. Of this, about 4.4 days waiting for the shop, 2.1 in it | 6.07 | 6.96 | 0.0691 | 0.15 | Yes | 162 bad order returns matched one for one to repair work orders. Those still in the shop at New Year's are kept in as "at least this long" | 1.7 |
| Starting units (as of close of business 31 December 2025) |   |   |   |   |   |   |   |   |   |   |
| On the street | 40GN | 186 | Unit list with days out so far on the Start position tab |   |   |   |   | Refresh 2 Feb | Open interchange file, work orders, fleet register, tied to the yard count |   |
| Bad order | 40GN | 13 | Unit list with days out so far on the Start position tab |   |   |   |   | Refresh 2 Feb | Open interchange file, work orders, fleet register, tied to the yard count |   |
| Ready | 40GN | 3 | Count |   |   |   |   | Refresh 2 Feb | Open interchange file, work orders, fleet register, tied to the yard count |   |
| On the street | 20SL | 34 | Unit list with days out so far on the Start position tab |   |   |   |   | Refresh 2 Feb | Open interchange file, work orders, fleet register, tied to the yard count |   |
| Bad order | 20SL | 2 | Unit list with days out so far on the Start position tab |   |   |   |   | Refresh 2 Feb | Open interchange file, work orders, fleet register, tied to the yard count |   |
| Ready | 20SL | 37 | Count |   |   |   |   | Refresh 2 Feb | Open interchange file, work orders, fleet register, tied to the yard count |   |
| Days to get extra units |   |   |   |   |   |   |   |   |   |   |
| Days to get extra units | 40GN | NO VALUE | None |   |   |   |   | No | Nothing in our files gives an order date. Run with ordering (step 6) switched off until this is collected. See Data needed, item 9 | 90, source unknown |
| Days to get extra units | 20SL | NO VALUE | None |   |   |   |   | No | Nothing in our files gives an order date. Run with ordering (step 6) switched off until this is collected. See Data needed, item 9 | 90, source unknown |
| Settings to change in the model |   |   |   |   |   |   |   |   |   |   |
| 1. Use all four day types. The rush is the day AFTER a ship arrives, not the day it arrives. The Run calendar tab has the type for every day. |   |   |   |   |   |   |   |   |   |   |
| 2. Refused requests: the model keeps every one until it is filled. In 2025, of 735 forty-foot requests refused by 15 December, 26% never went out. Near a 97% pool this hardly matters. In a short pool the waiting line grows without limit and the model will look far worse than the yard did. Let about … |   |   |   |   |   |   |   |   |   |   |
| 3. Test the model on last fall before using it: 203 forties, 2 September to 31 December 2025, starting with 47 ready, 12 in bad order and 144 on the street, with a quarter of refused requests dropping out. It should land somewhere near 75% of 40GN requests filled the same day, which is what … |   |   |   |   |   |   |   |   |   |   |
| 4. If the new work that started after Labor Day ends during the run year, 40GN days on the street goes back to 6.1 (95% range 5.9 to 6.3). The table is in Distributions columns Q to S. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Distributions**

| Distributions: tables of values and probabilities to load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Whole calendar days. Each table sums to 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HOW TO USE THE STREET TABLES. Draw D once when the chassis leaves. If outgate day + D is an open day it comes back that day; if the gate is closed it comes back the next open day. The tables are built for exactly that rule, so their own averages (8.0 and 4.4) are a little under the real ones (8.1 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HOW TO USE THE UNAVAILABLE TABLES. A bad order chassis that comes in on day t is ready on day t + D. No closed-day adjustment is needed; closed days are already in these figures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LOAD: 40GN days on the street |   |   | LOAD: 20SL days on the street |   |   | LOAD: 40GN days unavailable |   |   | LOAD: 20SL days unavailable |   |   | DO NOT LOAD unless the new work ends: 40GN street |   |   |
| outgates 2 Sep to 31 Dec 2025 |   |   | outgates all 2025 |   |   | all 2025 |   |   | all 2025 |   |   | outgates 2 Jan to 1 Sep 2025 |   |   |
| Average | 7.9784 |   | Average | 4.4397 |   | Average | 6.1094 |   | Average | 6.5299 |   | Average | 5.9769 |   |
| Total | 1 |   | Total | 1 |   | Total | 1 |   | Total | 1 |   | Total | 1 |   |
| Days | Probability | Cumulative | Days | Probability | Cumulative | Days | Probability | Cumulative | Days | Probability | Cumulative | Days | Probability | Cumulative |
| 0 | 0.0007 | 0.0007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0009 | 0.0009 |
| 1 | 0.0778 | 0.0785 | 1 | 0.1418 | 0.1418 | 1 | 0.0098 | 0.0098 | 1 | 0 | 0 | 1 | 0.1001 | 0.1009 |
| 2 | 0.1399 | 0.2184 | 2 | 0.2616 | 0.4034 | 2 | 0.0421 | 0.0519 | 2 | 0.0311 | 0.0311 | 2 | 0.1938 | 0.2947 |
| 3 | 0.1363 | 0.3547 | 3 | 0.1939 | 0.5973 | 3 | 0.1159 | 0.1677 | 3 | 0.0807 | 0.1118 | 3 | 0.184 | 0.4787 |
| 4 | 0.0981 | 0.4528 | 4 | 0.1203 | 0.7176 | 4 | 0.1484 | 0.3161 | 4 | 0.1925 | 0.3043 | 4 | 0.1238 | 0.6026 |
| 5 | 0.0787 | 0.5315 | 5 | 0.0818 | 0.7994 | 5 | 0.1653 | 0.4814 | 5 | 0.0994 | 0.4037 | 5 | 0.0934 | 0.696 |
| 6 | 0.0619 | 0.5934 | 6 | 0.0552 | 0.8546 | 6 | 0.1148 | 0.5962 | 6 | 0.1444 | 0.5481 | 6 | 0.0629 | 0.7588 |
| 7 | 0.06 | 0.6534 | 7 | 0.0336 | 0.8881 | 7 | 0.1587 | 0.7549 | 7 | 0.1695 | 0.7176 | 7 | 0.0495 | 0.8083 |
| 8 | 0.0435 | 0.6969 | 8 | 0.0212 | 0.9094 | 8 | 0.0898 | 0.8447 | 8 | 0.0628 | 0.7803 | 8 | 0.0305 | 0.8389 |
| 9 | 0.0421 | 0.7391 | 9 | 0.0112 | 0.9205 | 9 | 0.0499 | 0.8945 | 9 | 0.0439 | 0.8243 | 9 | 0.0214 | 0.8603 |
| 10 | 0.0336 | 0.7727 | 10 | 0.0117 | 0.9322 | 10 | 0.0371 | 0.9316 | 10 | 0.0628 | 0.887 | 10 | 0.0186 | 0.8788 |
| 11 | 0.0237 | 0.7964 | 11 | 0.011 | 0.9433 | 11 | 0.0228 | 0.9544 | 11 | 0.0439 | 0.931 | 11 | 0.0129 | 0.8918 |
| 12 | 0.026 | 0.8224 | 12 | 0.0057 | 0.9489 | 12 | 0.0171 | 0.9715 | 12 | 0.0314 | 0.9623 | 12 | 0.0137 | 0.9055 |
| 13 | 0.0186 | 0.841 | 13 | 0.0053 | 0.9542 | 13 | 0.0071 | 0.9786 | 13 | 0.0188 | 0.9812 | 13 | 0.0096 | 0.9151 |
| 14 | 0.0215 | 0.8624 | 14 | 0.0048 | 0.9591 | 14 | 0.0086 | 0.9872 | 14 | 0.0063 | 0.9874 | 14 | 0.0087 | 0.9238 |
| 15 | 0.0121 | 0.8746 | 15 | 0.0042 | 0.9633 | 15 | 0.0014 | 0.9886 | 15 | 0.0126 | 1 | 15 | 0.0068 | 0.9306 |
| 16 | 0.0165 | 0.891 | 16 | 0.0059 | 0.9692 | 16 | 0.0029 | 0.9915 |   |   |   | 16 | 0.0066 | 0.9372 |
| 17 | 0.0129 | 0.904 | 17 | 0.0053 | 0.9745 | 17 | 0.0014 | 0.9929 |   |   |   | 17 | 0.0059 | 0.943 |
| 18 | 0.0097 | 0.9136 | 18 | 0.0007 | 0.9752 | 18 | 0.0014 | 0.9943 |   |   |   | 18 | 0.0065 | 0.9495 |
| 19 | 0.0074 | 0.921 | 19 | 0.0032 | 0.9784 | 19 | 0.0029 | 0.9971 |   |   |   | 19 | 0.004 | 0.9535 |
| 20 | 0.0118 | 0.9328 | 20 | 0.0011 | 0.9794 | 20 | 0 | 0.9971 |   |   |   | 20 | 0.0016 | 0.9551 |
| 21 | 0.005 | 0.9377 | 21 | 0.0011 | 0.9805 | 21 | 0.0014 | 0.9986 |   |   |   | 21 | 0.0031 | 0.9583 |
| 22 | 0.0065 | 0.9443 | 22 | 0.0027 | 0.9832 | 22 | 0 | 0.9986 |   |   |   | 22 | 0.0031 | 0.9614 |
| 23 | 0.003 | 0.9473 | 23 | 0.0008 | 0.9841 | 23 | 0 | 0.9986 |   |   |   | 23 | 0.0033 | 0.9647 |
| 24 | 0.0055 | 0.9528 | 24 | 0.0021 | 0.9862 | 24 | 0 | 0.9986 |   |   |   | 24 | 0.003 | 0.9677 |
| 25 | 0.0047 | 0.9575 | 25 | 0.0006 | 0.9868 | 25 | 0 | 0.9986 |   |   |   | 25 | 0.0021 | 0.9698 |
| 26 | 0.0028 | 0.9603 | 26 | 0.0018 | 0.9887 | 26 | 0 | 0.9986 |   |   |   | 26 | 0.003 | 0.9728 |
| 27 | 0.0062 | 0.9665 | 27 | 0.0008 | 0.9894 | 27 | 0 | 0.9986 |   |   |   | 27 | 0.0047 | 0.9775 |
| 28 | 0 | 0.9665 | 28 | 0.001 | 0.9905 | 28 | 0 | 0.9986 |   |   |   | 28 | 0.0017 | 0.9792 |
| 29 | 0.0039 | 0.9703 | 29 | 0.0012 | 0.9916 | 29 | 0.0014 | 1 |   |   |   | 29 | 0.0009 | 0.9801 |
| 30 | 0.0027 | 0.973 | 30 | 0.0004 | 0.992 |   |   |   |   |   |   | 30 | 0.0018 | 0.9819 |
| 31 | 0.0007 | 0.9737 | 31 | 0 | 0.992 |   |   |   |   |   |   | 31 | 0.0004 | 0.9823 |
| 32 | 0.0018 | 0.9755 | 32 | 0 | 0.992 |   |   |   |   |   |   | 32 | 0.0007 | 0.983 |
| 33 | 0.0019 | 0.9774 | 33 | 0 | 0.992 |   |   |   |   |   |   | 33 | 0.0021 | 0.9852 |
| 34 | 0.0016 | 0.979 | 34 | 0.0012 | 0.9932 |   |   |   |   |   |   | 34 | 0.0013 | 0.9865 |
| 35 | 0.0005 | 0.9795 | 35 | 0.0004 | 0.9936 |   |   |   |   |   |   | 35 | 0.0009 | 0.9874 |
| 36 | 0.001 | 0.9806 | 36 | 0 | 0.9936 |   |   |   |   |   |   | 36 | 0.0011 | 0.9885 |
| 37 | 0.001 | 0.9816 | 37 | 0 | 0.9936 |   |   |   |   |   |   | 37 | 0.0004 | 0.989 |
| 38 | 0.0007 | 0.9823 | 38 | 0.0012 | 0.9948 |   |   |   |   |   |   | 38 | 0.0004 | 0.9894 |
| 39 | 0.0016 | 0.984 | 39 | 0.0008 | 0.9956 |   |   |   |   |   |   | 39 | 0.0008 | 0.9901 |
| 40 | 0.0031 | 0.987 | 40 | 0 | 0.9956 |   |   |   |   |   |   | 40 | 0.0003 | 0.9904 |
| 41 | 0 | 0.987 | 41 | 0.0004 | 0.996 |   |   |   |   |   |   | 41 | 0.0003 | 0.9906 |
| 42 | 0.0022 | 0.9892 | 42 | 0 | 0.996 |   |   |   |   |   |   | 42 | 0.0003 | 0.991 |
| 43 | 0.0011 | 0.9903 | 43 | 0 | 0.996 |   |   |   |   |   |   | 43 | 0.0007 | 0.9917 |
| 44 | 0 | 0.9903 | 44 | 0.0012 | 0.9972 |   |   |   |   |   |   | 44 | 0.0005 | 0.9921 |
| 45 | 0 | 0.9903 | 45 | 0 | 0.9972 |   |   |   |   |   |   | 45 | 0.0002 | 0.9923 |
| 46 | 0 | 0.9903 | 46 | 0.0004 | 0.9976 |   |   |   |   |   |   | 46 | 0 | 0.9923 |
| 47 | 0.0006 | 0.9909 | 47 | 0.0002 | 0.9978 |   |   |   |   |   |   | 47 | 0.0004 | 0.9928 |
| 48 | 0.0013 | 0.9922 | 48 | 0.0002 | 0.998 |   |   |   |   |   |   | 48 | 0.0005 | 0.9932 |
| 49 | 0 | 0.9922 | 49 | 0 | 0.998 |   |   |   |   |   |   | 49 | 0.0009 | 0.9941 |
| 50 | 0 | 0.9922 | 50 | 0.0004 | 0.9984 |   |   |   |   |   |   | 50 | 0.0008 | 0.9949 |

… (93 more rows in the original file)

**Sheet: Data needed**

| Data the model needs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| What each item is, where it comes from, how good it has to be and how good it is. |   |   |   |   |   |   |   |   |
| No. | Item | Exactly what it is | Model step | Where it comes from | How good it has to be | How much data that takes | What we have | Status |
| 1 | Requests per open day, 40GN | Number of separate release numbers first presented on an open day. A release refused and presented again is one request, dated the first time. Includes requests never filled. All lines. | 3 | Gate outgates; dispatch refusal log (started 17 March); ship arrivals; gate hours in the rules | Average within 7% at 95% confidence, per day type in the right mix | About 85 open days at the 2025 spread | 242 open days, 7,109 requests. Average good to 4.1% | Ready |
| 2 | Requests per open day, 20SL | Same definition. | 3 | Gate outgates. The log has no 20SL refusals and the yard count never fell below 13 ready, so outgates are requests | Same | About 125 open days | 305 open days, 2,878 requests. Good to 4.5% | Ready |
| 3 | Days on the street, 40GN | Calendar days from exit kiosk to entry kiosk, per outgate, for the pool as it works now: outgates from 2 September 2025. Long-term billing is a billing event, not a return. | 4 | Gate files; renumbering list; street audit receipts and next movement for returns after day 30; long-term desk (not supplied) | Average within 10% at 95% confidence. Whole shape matters, so load the table | About 460 outgates, each followed until back or at least 30 days | 2,794 outgates. Good to 3.9%. 186 still out, handled as "at least this long" | Ready |
| 4 | Days on the street, 20SL | Same definition, all 2025 outgates. | 4 | Same | Same | About 545 outgates | 2,878 outgates. Good to 4.7% | Ready |
| 5 | Share of returns needing the shop | Returns marked bad order at the entry kiosk, divided by all returns. Not work orders: those include annual inspections. | 5 | Condition code at ingate; repair work orders for returns after day 30 | Not stated. One percentage point moves the average bad order count by about 1.4 units for 40s | About 3,100 returns for one point at 40GN | 40GN 8,476 returns, good to 0.6 point. 20SL 2,844, good to 0.9 point | Ready |
| 6 | Days unavailable | Calendar days from the bad order ingate to the close of the repair work order. Includes the wait before the work order is opened. | 5 | Gate ingate time joined to repair work orders by chassis number, old and new | Average within 15% at 95% confidence | About 40 bad order returns per size | 719 and 162 returns. Good to 3.8% and 6.9% | Ready |
| 7 | Units on island | Units owned by the pool and stationed on Oahu, one per physical chassis. | 2 | Fleet register: active, less Kahului, less scrapped, old numbers dropped | Exact | One count | 202 and 73. Ties to the yard count | Ready. Confirm on 2 Feb |
| 8 | Starting split | Units ready, on the street and in bad order before the gate opens on 2 February, with days out so far for each unit on the street. | 2 | 05:30 yard count; open interchange file; long-term desk list | Exact | One morning | Position at 31 December | Refresh 2 Feb |
| 9 | Days to get extra units | Calendar days from purchase order to the unit on line at Sand Island, per delivery: order, factory ship date, harbor arrival, inspection and plating, in service. | 6 | Purchasing files and builder quotes. Not in anything supplied | Not stated. Run the model at two or three values first to see whether it matters | At least 5 past deliveries. With 5, there is a 2 in 3 chance the next one falls between the fastest and slowest; with 10, about 4 in 5. Plus 2 or 3 written quotes | Nothing. The register shows 36 new 40s in service on 7 April 2025 but no order date | Not available |
| 10 | Returns after day 30 | Actual return date of each chassis that went to long-term billing. | 4 | Long-term desk | Within a day or two each | All 162 from 2025 without a receipt, then monthly | 23 have audit receipts, 150 have a latest possible date, 12 are still out. Effect on the average is under 0.1 day | Usable. Desk list would close it |
| 11 | Where a 40GN goes | Consignee or yard on each 40GN outgate. Lets us follow the new work directly, not through the trucker that hauls it. | 4 | Not recorded at the gate. Add a field at the exit kiosk | Average stay at the new site within 10% | About 175 outgates to the site, each followed 30 days. The trucker that hauls it takes about 8 forties an open day, so about 5 weeks plus 30 days | Nothing recorded | Not available |
| 12 | Day type for each run date | Open or closed; first open day after a ship arrival, other Monday, other weekday, Saturday. | 3 | Rules section 3; ship arrivals 2025; 2026 ship schedule (not supplied) | Right on most days | 2026 schedule from the two ship operators | 2025 arrivals. 2026 calendar assumes the same Monday and Thursday pattern | Usable. Replace with the 2026 schedule |

**Sheet: Checks and tests**

| Checks and tests |   |   |   |   |
|---|---|---|---|---|
| What was asked, what was done, what came out and what it changes. Tables behind the starred rows are on the Check detail tab. |   |   |   |   |
| No. | Question | How it was checked | Result | What it means for the model |
| Records |   |   |   |   |
| 1 | Are there duplicate gate rows? | Same chassis and release number more than once | 37 pairs, keyed one to three minutes apart (30 of 40GN, 7 of 20SL) | One row of each pair removed. Listed on Record fixes |
| 2 | What are the 78 unmatched ingates? | Looked up the chassis number in the renumbering list and found the outgate under the old number | All 78 match an outgate that the gate system then held open to day 30. Same trucker on both records in all 78. Actual stay averages 12.4 days | Rejoined. Left alone, they would be 78 false long stays, or 78 lost moves |
| 3 | What happened to moves closed at day 30? | Took out the 78 above, then searched for the next sign of each chassis: audit receipt, next outgate, next work order | 185 real long stays (165 of 40GN, 20 of 20SL). 23 have a receipt, 150 have a latest possible date, 12 were still out at 31 December | Day 30 is not the return. The raw files stop the clock there |
| 4 | How far off is the latest possible date? | Compared it with the real return where the audit has a receipt; also with the yard count | Half the time within an hour, 0.6 day late on average (23 units). Against the count it overstates time past day 30 by about 9% for 40s. Moves the 40GN average by 0.01 to 0.03 day | No practical effect |
| 5 | Do all the records describe the same pool? \* | On street by count = units on island less ready less bad order. Compared with outgates less returns on 222 count days from 1 April | The two agree, to within the long stays whose return date is uncertain, on 98% of days for 40s and 99% for 20s. The rest are out by one unit | The cleaned moves, the register and Ethan's yard count support each other |
| 6 | Are the moves clean otherwise? | Overlapping moves on one chassis, returns before outgates, moves when the gate was closed, wrong size, numbers not in the register | None found | No further changes |
| Requests |   |   |   |   |
| 7 | Are refusals counted twice in v0.3? | Put the release numbers in one format and counted each once | 1,559 log lines are 839 requests. 600 of them went out later and are already in the outgates. Only 239 are extra | 33.5 a day becomes 29.5 |
| 8 | Is the log complete? | Compared log days with days Ethan recorded the NO 40s sign | From 17 March every day with a sign has log lines and every day with log lines has a sign. Before that, 13 sign days have no log | 40GN requests use 17 March on. January to mid March is left out |
| 9 | When is the ship rush? \* | Average requests on the arrival day, the next open day and other days | Arrival days look like any other weekday. The next open day averages 45 forties against 25 on an ordinary weekday, and 13 twenties against 9 | Day type is "day after a ship", not "ship day" |
| 10 | Is one more weekday type worth having? | Mondays against Tuesday to Friday, ship rush days left out | 40GN 29.9 against 24.8 (p = 0.002). 20SL 9.5 against 8.8 (p = 0.23) | Monday gets its own type. It matters for 40s only |
| 11 | Is Poisson right? | Variance against average, by day type | Too narrow for 40s on every weekday type: variance is 2.5 to 3.8 times the average. Saturdays pass. 20s fail after a ship and slightly on other weekdays | Use the negative binomial where the Values tab says so |
| 12 | Did requests change during the year? | Before and after Labor Day, by day type; month by month | No. After a ship 45.2 then 45.0; other weekdays with Mondays 26.2 then 26.8; Saturdays 9.6 then 10.8. Months together p = 0.42 | Fall trouble was not more requests. All logged days can be used |
| 13 | Could some refused requests be padding? | Took out all 239 that never went out | Average falls from 29.5 to 28.5 | Still inside the 95% range |
| Days on the street |   |   |   |   |
| 14 | Did stays change during the year? \* | Average stay by outgate month, following every unit as far as the records go | 40GN: 6.1 days before Labor Day, 8.1 after. 20SL: 4.6 then 4.5, no change | 40GN uses outgates from 2 September. A full-year figure (6.8) describes a pool that no longer exists |
| 15 | What caused it? | Split 40GN by motor carrier (identity withheld) | One block of work went from 6.2 to 12.6 days, starting Labor Day weekend. It is 30% of 40GN outgates before and after. All other 40GN work: 6.1 then 6.2. Every chassis the audit saw at the Kapolei DC belongs to this block | If that work ends, 40GN goes back to about 6.1 |
| 16 | Is the November per diem change working? \* | 40GN outgates of 2 Sep to 31 Oct against 1 Nov to 31 Dec, units still out kept in (log-rank test) | No difference (p = 0.55; p = 0.86 allowing for the block of work). Over the first 30 days the average is 7.8 then 7.6 days: a change of -0.2, 95% range -0.7 to +0.3. 20SL p = 0.58 | Do not use December. A fall from 7 to 5.5 is ruled out. A change under about 10% could not be seen yet |
| 17 | Why does December look short? \* | Took the same picture at the end of each month: that month's outgates already back | September showed 5.5 days at 30 September, October 5.6, November 5.5, December 5.4. Once followed up, all four are about 7.6 to 7.9 over 30 days | Any month looks short on its last day, because only the quick ones are back |
| 18 | Is the audit wrong? \* | Found all 159 audited chassis in the gate files; compared dates; worked out what a one-day street walk should show | Every date agrees to the minute where both have one. The 186 forties our records show out at 10:00 that morning had stays averaging 18.2 days. Given our 8.1, a walk should show about 17 | Both records are right. They measure different things |
| 19 | Can the audit be turned into a per-trip average? | Weighted each audited stay by 1 / its length, which undoes the over-count of long stays | 40GN 8.1 (95% range 6.9 to 9.6). 20SL 4.1 (3.0 to 6.1) | Agrees with the pool figures, 8.1 and 4.6 |
| 20 | Does the yard count give the same average? | Average units on the street divided by outgates per day, 2 September to 31 December | 40GN 7.9. 20SL 4.5. No return dates used | Independent support |
| 21 | Is exponential good enough? | Compared shapes | No. An exponential with average 8.1 sends 12% of 40s back within a day; 3% do. Median would be 5.6; it is 5.1 | Load the table |
| 22 | Does the next-open-day rule distort it? | Ran the table through the 2025 calendar | Real stays already end on open days. Loading them as they are gives 8.3. The table on Distributions is adjusted and gives 8.1 | Use the table as supplied |
| Shop |   |   |   |   |
| 23 | Why not work orders over returns? | Split work orders by type | 1,169 work orders = 906 repairs + 263 annuals. None of the annuals was on a bad order unit and they average 1.7 hours | Share is 8.7% and 5.7%, not 10% |
| 24 | Why is 1.7 days wrong? | Matched each bad order return to its work order | Every closed or open case has exactly one; 9 of the last week had none yet. Work orders open about 4 days after the unit comes in. The 1.7 also averages in the annuals | 6.1 and 6.5 days. Most of it is waiting |
| 25 | Did the shop change after Labor Day? | Days unavailable before and after | 40GN 6.2 then 5.8 (p = 0.07). 20SL 6.4 then 6.6 (p = 0.62) | No clear change. Full year used |
| All together |   |   |   |   |
| 26 | Do the inputs reproduce 2025? \* | A rough copy of the model steps, 400 runs, with the fleet that was really there. Not a pool size run | Fall 40GN: 75% were filled the same day. New inputs with drop-outs give 72% (95% of runs 54% to 87%). The v0.3 inputs give nearly 100% | The new inputs describe the pool. The v0.3 inputs would have said there was no shortage last fall |

**Sheet: Check detail**

| Check detail |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tables behind the starred checks. |   |   |   |   |   |   |   |   |
| A. 40GN outgates by month: what you see at month end and what you see later |   |   |   |   |   |   |   |   |
| Outgate month | Outgates | Back by month end | Average of those, days | Returned through gate by 31 Dec, average | Average over first 30 days, everyone counted | Back within 7 days | Back within 14 days |   |
| January | 728 | 576 | 4.3536 | 5.3527 | 5.7925 | 0.7871 | 0.9217 |   |
| February | 713 | 557 | 4.2234 | 5.2257 | 5.5731 | 0.7826 | 0.9313 |   |
| March | 684 | 582 | 4.3621 | 5.3107 | 5.7799 | 0.7997 | 0.9152 |   |
| April | 678 | 533 | 4.5925 | 5.506 | 6.2646 | 0.7566 | 0.9012 |   |
| May | 807 | 663 | 4.2932 | 5.3321 | 5.7905 | 0.7931 | 0.9195 |   |
| June | 797 | 666 | 4.1398 | 5.0561 | 5.3065 | 0.8156 | 0.936 |   |
| July | 775 | 652 | 4.6784 | 5.3411 | 5.9775 | 0.7703 | 0.9174 |   |
| August | 686 | 555 | 4.5142 | 5.5114 | 5.8136 | 0.7828 | 0.9155 |   |
| September | 717 | 552 | 5.5326 | 6.8061 | 7.6106 | 0.6318 | 0.8466 |   |
| October | 704 | 516 | 5.5885 | 6.8677 | 7.9323 | 0.6151 | 0.8409 |   |
| November | 647 | 472 | 5.4738 | 6.9804 | 7.6243 | 0.6028 | 0.8547 |   |
| December | 726 | 552 | 5.4248 | 5.4248 | 7.558 | 0.6578 | 0.8538 |   |
| December's 5.4 covers 552 of 726 outgates. The other 174 were still out on 31 December. |   |   |   |   |   |   |   |   |
| B. Days on the street, every unit followed |   |   |   |   |   |   |   |   |
| Group | Period of outgate | Outgates | Average | Low 95% | High 95% | Median | Still out at 31 Dec | Over 30 days |
| 40GN, all | 2 Jan to 1 Sep | 5868 | 6.1142 | 5.915 | 6.3124 | 3.9035 | 0 | 108 |
| 40GN, all | 2 Sep to 31 Dec  (LOADED) | 2794 | 8.0986 | 7.7857 | 8.3876 | 5.0896 | 186 | 57 |
| 40GN, all | Full year | 8662 | 6.7622 | 6.5342 | 6.976 | 4.0299 | 186 | 165 |
| 40GN, new block of work | 2 Jan to 1 Sep | 1719 | 6.1575 | 5.8003 | 6.5289 | 3.9014 | 0 | 40 |
| 40GN, new block of work | 2 Sep to 31 Dec | 840 | 12.5695 | 11.9313 | 13.1431 | 10.2229 | 90 | 23 |
| 40GN, everything else | 2 Sep to 31 Dec | 1954 | 6.1843 | 5.7846 | 6.5467 | 3.8819 | 96 | 34 |
| 20SL, all | 2 Jan to 1 Sep | 1910 | 4.6306 | 4.4035 | 4.8963 | 3.0674 | 0 | 15 |
| 20SL, all | 2 Sep to 31 Dec | 968 | 4.5033 | 4.1225 | 4.9042 | 2.9507 | 34 | 5 |
| 20SL, all | Full year  (LOADED) | 2878 | 4.5847 | 4.3825 | 4.7952 | 3.0229 | 34 | 20 |
| Averages are Kaplan-Meier means, which count a unit still out as "at least this long". Ranges come from 600 resamples of whole outgate days. |   |   |   |   |   |   |   |   |
| C. Requests by weekday and ship arrival |   |   |   |   |   |   |   |   |
| Day | Case | Open days, 40GN | 40GN average | Open days, 20SL | 20SL average |   |   |   |
| Monday | Ship arrived that day | 34 | 29.2353 | 40 | 9.6 |   |   |   |
| Monday | Neither | 6 | 33.8333 | 10 | 9.2 |   |   |   |
| Tuesday | First open day after a ship | 36 | 44.25 | 42 | 12.7381 |   |   |   |
| Tuesday | Ship arrived that day | 4 | 26.5 | 6 | 8.1667 |   |   |   |
| Tuesday | Neither | 2 | 23 | 4 | 10.25 |   |   |   |
| Wednesday | First open day after a ship | 4 | 40 | 6 | 13.8333 |   |   |   |
| Wednesday | Ship arrived that day | 1 | 36 | 3 | 10.6667 |   |   |   |
| Wednesday | Neither | 35 | 22.7429 | 41 | 8.7805 |   |   |   |
| Thursday | First open day after a ship | 1 | 39 | 4 | 9.5 |   |   |   |
| Thursday | Ship arrived that day | 31 | 25.2903 | 38 | 8.3158 |   |   |   |
| Thursday | Neither | 7 | 28.5714 | 8 | 10.875 |   |   |   |
| Friday | First open day after a ship | 33 | 46.8485 | 43 | 13.9767 |   |   |   |
| Friday | Ship arrived that day | 3 | 30.6667 | 3 | 7.6667 |   |   |   |
| Friday | Neither | 4 | 25.25 | 5 | 9.4 |   |   |   |
| Saturday | First open day after a ship | 4 | 8.5 | 4 | 3.25 |   |   |   |
| Saturday | Ship arrived that day | 1 | 7 | 1 | 4 |   |   |   |
| Saturday | Neither | 36 | 10.3333 | 47 | 3.6809 |   |   |   |
| 40GN from 17 March (refusals logged). 20SL all year. |   |   |   |   |   |   |   |   |
| D. Street audit against gate records, 5 November |   |   |   |   |   |   |   |   |
| Measure | How | 40GN | 20SL |   |   |   |   |   |
| Chassis seen by the audit | Audit | 134 | 25 |   |   |   |   |   |
| Out at 10:00 that day | Cleaned moves | 186 | 39 |   |   |   |   |   |
| Average full stay of audited units | Audit | 17.5 | 10.5 |   |   |   |   |   |
| Average full stay of everything out at 10:00 | Cleaned moves | 18.2167 | 12.7931 |   |   |   |   |   |
| What a one-day walk should show | Sum of stays squared / sum of stays, from loaded period | 17 | 12 |   |   |   |   |   |
| Audit corrected to a per-trip average | 1 / average of (1 / stay) | 8.0805 | 4.1395 |   |   |   |   |   |
| Pool average per trip | Values to load | 8.0986 | 4.5847 |   |   |   |   |   |
| E. Replay of 2025 with the fleet that existed (a test of the inputs, not a pool size result) |   |   |   |   |   |   |   |   |
| Period | Case | Units | Filled same day | Low, 95% of runs | High, 95% of runs | Ready at open | On street | Bad order |

… (25 more rows in the original file)

**Sheet: Run calendar**

| Run calendar: 2 February 2026 to 31 January 2027 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Expected day types. Open days follow Operating Rules section 3. Ships are assumed to keep the 2025 pattern: one due every Monday, one every Thursday. |   |   |   |   |   |   |   |   |
| Date | Day | Gate open (1 = yes) | Day type | Note | Day type | Run year, every ship on time | 2025 actual | How to pick it |
| 2026-02-02 | Mon | 1 | Monday |   | Day after a ship | 102 | 95 | First open day after a ship arrives. If that is a Saturday, use Saturday |
| 2026-02-03 | Tue | 1 | Day after a ship |   | Monday | 50 | 50 | Any other open Monday |
| 2026-02-04 | Wed | 1 | Other weekday |   | Other weekday | 101 | 108 | Any other open Tuesday to Friday |
| 2026-02-05 | Thu | 1 | Other weekday |   | Saturday | 51 | 52 | Every open Saturday |
| 2026-02-06 | Fri | 1 | Day after a ship |   | Open days | 304 | 305 |   |
| 2026-02-07 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-02-08 | Sun | 0 | Closed |   | To let ships slip: in 2025, 5 of 105 sailings were blank (no ship, so no rush) and 13 of the 100 that came were late (9 by one day, 4 by two). |   |   |   |
| 2026-02-09 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-02-10 | Tue | 1 | Day after a ship |   | The rush follows the actual arrival, so move it with the ship. |   |   |   |
| 2026-02-11 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-02-12 | Thu | 1 | Other weekday |   | 2026 holidays use the calendar date in the rules. The rules do not say what happens when a holiday lands on a weekend (4 July 2026 is a Saturday); assumed closed that day only. |   |   |   |
| 2026-02-13 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-02-14 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-02-15 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-02-16 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-02-17 | Tue | 1 | Day after a ship |   |   |   |   |   |
| 2026-02-18 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-02-19 | Thu | 1 | Other weekday |   |   |   |   |   |
| 2026-02-20 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-02-21 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-02-22 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-02-23 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-02-24 | Tue | 1 | Day after a ship |   |   |   |   |   |
| 2026-02-25 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-02-26 | Thu | 1 | Other weekday |   |   |   |   |   |
| 2026-02-27 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-02-28 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-03-01 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-03-02 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-03-03 | Tue | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-04 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-03-05 | Thu | 1 | Other weekday |   |   |   |   |   |
| 2026-03-06 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-07 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-03-08 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-03-09 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-03-10 | Tue | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-11 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-03-12 | Thu | 1 | Other weekday |   |   |   |   |   |
| 2026-03-13 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-14 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-03-15 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-03-16 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-03-17 | Tue | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-18 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-03-19 | Thu | 1 | Other weekday |   |   |   |   |   |
| 2026-03-20 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-21 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-03-22 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-03-23 | Mon | 1 | Monday |   |   |   |   |   |
| 2026-03-24 | Tue | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-25 | Wed | 1 | Other weekday |   |   |   |   |   |
| 2026-03-26 | Thu | 0 | Closed | Prince Kuhio Day |   |   |   |   |
| 2026-03-27 | Fri | 1 | Day after a ship |   |   |   |   |   |
| 2026-03-28 | Sat | 1 | Saturday |   |   |   |   |   |
| 2026-03-29 | Sun | 0 | Closed |   |   |   |   |   |
| 2026-03-30 | Mon | 1 | Monday |   |   |   |   |   |

… (307 more rows in the original file)

**Sheet: Start position**

| Start position at close of business 31 December 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Retake on the morning of Monday 2 February before the first run. These figures are a month older than your start date. |   |   |   |   |   |
| Where the units are | 40GN | 20SL | Source |   |   |
| On island (owned, on Oahu) | 202 | 73 | Fleet register |   |   |
| On the street, gate record open | 174 | 34 | Open interchange file |   |   |
| On the street, long-term desk | 12 | 0 | Matched to yard count |   |   |
| On the street, total | 186 | 34 |   |   |   |
| Bad order | 13 | 2 | Gate and work orders |   |   |
| Ready | 3 | 37 | What is left |   |   |
| On island leaves out 14 forty-footers sent to the Kahului yard in June (on the pool books, not available on Oahu), 5 scrapped units, and the 96 old numbers that were replaced in the fall. Counting register rows gives 316 forties; the island has 202. |   |   |   |   |   |
| For a unit already on the street at the start, draw D from the street table again until D is more than the days it has already been out. A fresh draw would send the long stays home too early. |   |   |   |   |   |
| Check: rolling the 05:30 count of 31 December forward through that day's gate moves and shop closings gives the same 186 / 13 / 3 for 40s. |   |   |   |   |   |
| Every unit that was not ready, with days out or days in bad order so far |   |   |   |   |   |
| Chassis no. | Size | State | Since | Days so far (to midnight 31 Dec) | Note |
| MOKZ 220111 | 20SL | Street | 2025-12-04 15:31 | 27.4 |   |
| MOKZ 220071 | 20SL | Street | 2025-12-05 14:14 | 26.4 |   |
| MOKZ 220098 | 20SL | Street | 2025-12-06 09:20 | 25.6 |   |
| MOKZ 220012 | 20SL | Street | 2025-12-19 11:13 | 12.5 |   |
| MOKZ 220033 | 20SL | Street | 2025-12-20 10:09 | 11.6 |   |
| MOKZ 220100 | 20SL | Street | 2025-12-22 11:50 | 9.5 |   |
| MOKZ 220041 | 20SL | Street | 2025-12-23 06:47 | 8.7 |   |
| MOKZ 220014 | 20SL | Street | 2025-12-24 08:05 | 7.7 |   |
| MOKZ 220114 | 20SL | Street | 2025-12-26 13:35 | 5.4 |   |
| MOKZ 220028 | 20SL | Street | 2025-12-29 09:02 | 2.6 |   |
| MOKZ 220082 | 20SL | Street | 2025-12-29 11:52 | 2.5 |   |
| MOKZ 220016 | 20SL | Street | 2025-12-29 12:15 | 2.5 |   |
| MOKZ 220070 | 20SL | Street | 2025-12-29 14:34 | 2.4 |   |
| MOKZ 220105 | 20SL | Street | 2025-12-29 15:30 | 2.4 |   |
| MOKZ 220038 | 20SL | Street | 2025-12-30 06:37 | 1.7 |   |
| MOKZ 220064 | 20SL | Street | 2025-12-30 07:00 | 1.7 |   |
| MOKZ 220055 | 20SL | Street | 2025-12-30 08:05 | 1.7 |   |
| MOKZ 220078 | 20SL | Street | 2025-12-30 08:33 | 1.6 |   |
| MOKZ 220073 | 20SL | Street | 2025-12-30 09:24 | 1.6 |   |
| MOKZ 220099 | 20SL | Street | 2025-12-30 09:45 | 1.6 |   |
| MOKZ 220011 | 20SL | Street | 2025-12-30 11:47 | 1.5 |   |
| MOKZ 220076 | 20SL | Street | 2025-12-30 12:12 | 1.5 |   |
| MOKZ 220112 | 20SL | Street | 2025-12-30 12:26 | 1.5 |   |
| MOKZ 220081 | 20SL | Street | 2025-12-30 12:41 | 1.5 |   |
| MOKZ 220110 | 20SL | Street | 2025-12-30 12:50 | 1.5 |   |
| MOKZ 220019 | 20SL | Street | 2025-12-30 12:52 | 1.5 |   |
| MOKZ 220032 | 20SL | Street | 2025-12-30 13:34 | 1.4 |   |
| MOKZ 220108 | 20SL | Street | 2025-12-30 13:35 | 1.4 |   |
| MOKZ 220022 | 20SL | Street | 2025-12-30 15:23 | 1.4 |   |
| MOKZ 220086 | 20SL | Street | 2025-12-31 06:33 | 0.7 |   |
| MOKZ 220060 | 20SL | Street | 2025-12-31 07:09 | 0.7 |   |
| MOKZ 220083 | 20SL | Street | 2025-12-31 08:45 | 0.6 |   |
| MOKZ 220043 | 20SL | Street | 2025-12-31 09:40 | 0.6 |   |
| MOKZ 220045 | 20SL | Street | 2025-12-31 12:04 | 0.5 |   |
| MOKZ 460173 | 40GN | Street, long-term | 2025-10-07 10:55 | 85.5 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 460162 | 40GN | Street, long-term | 2025-10-22 09:32 | 70.6 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 451233 | 40GN | Street, long-term | 2025-11-08 06:24 | 53.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 440330 | 40GN | Street, long-term | 2025-11-10 08:08 | 51.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 440201 | 40GN | Street, long-term | 2025-11-15 08:06 | 46.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 440325 | 40GN | Street, long-term | 2025-11-15 11:10 | 46.5 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 460111 | 40GN | Street, long-term | 2025-11-18 07:49 | 43.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 440335 | 40GN | Street, long-term | 2025-11-24 08:15 | 37.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 451221 | 40GN | Street, long-term | 2025-11-28 06:32 | 33.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 440163 | 40GN | Street, long-term | 2025-11-28 07:16 | 33.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 440396 | 40GN | Street, long-term | 2025-11-28 08:05 | 33.7 | Past day 30. Return goes to the long-term desk, not the gate file |
| MOKZ 451234 | 40GN | Street, long-term | 2025-11-28 11:47 | 33.5 | Past day 30. Return goes to the long-term desk, not the gate file |

… (189 more rows in the original file)

**Sheet: Daily 2025**

| Daily 2025: open days, requests, gate moves and yard count |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per calendar day. A request is counted once, on the day it was first asked for. Refused-request lines are every line in the log, repeats included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Gate open (1 = yes) | Day type | Ship arrived (1 = yes) | 40GN refusals logged that period (1 = yes) | 40GN requests | 20SL requests | 40GN outgates | 20SL outgates | 40GN refusal lines in log | 40GN requests first refused that day | NO 40s sign up at | 40GN on island | 40GN ready 05:30 | 40GN bad order 05:30 |
| 2025-01-01 | Wed | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-01-02 | Thu | 1 | Day after a ship | 1 | 0 | 37 | 7 | 37 | 7 | 0 | 0 |   | 184 | 1 | 16 |
| 2025-01-03 | Fri | 1 | Day after a ship | 0 | 0 | 37 | 12 | 37 | 12 | 0 | 0 |   | 184 | 20 | 10 |
| 2025-01-04 | Sat | 1 | Saturday | 0 | 0 | 8 | 4 | 8 | 4 | 0 | 0 |   | 184 | 11 | 7 |
| 2025-01-05 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-01-06 | Mon | 1 | Monday | 1 | 0 | 22 | 12 | 22 | 12 | 0 | 0 |   | 184 | 28 | 5 |
| 2025-01-07 | Tue | 1 | Day after a ship | 0 | 0 | 37 | 13 | 37 | 13 | 0 | 0 |   | 184 | 54 | 9 |
| 2025-01-08 | Wed | 1 | Other weekday | 0 | 0 | 19 | 11 | 19 | 11 | 0 | 0 |   | 184 | 39 | 11 |
| 2025-01-09 | Thu | 1 | Other weekday | 1 | 0 | 24 | 7 | 24 | 7 | 0 | 0 |   | 184 | 41 | 11 |
| 2025-01-10 | Fri | 1 | Day after a ship | 0 | 0 | 39 | 12 | 39 | 12 | 0 | 0 |   | 184 | 34 | 11 |
| 2025-01-11 | Sat | 1 | Saturday | 0 | 0 | 11 | 2 | 11 | 2 | 0 | 0 |   | 184 | 20 | 10 |
| 2025-01-12 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-01-13 | Mon | 1 | Monday | 1 | 0 | 20 | 7 | 20 | 7 | 0 | 0 |   | 184 | 28 | 10 |
| 2025-01-14 | Tue | 1 | Day after a ship | 0 | 0 | 59 | 5 | 59 | 5 | 0 | 0 |   | 184 | 51 | 10 |
| 2025-01-15 | Wed | 1 | Other weekday | 0 | 0 | 15 | 4 | 15 | 4 | 0 | 0 |   | 184 | 25 | 10 |
| 2025-01-16 | Thu | 1 | Other weekday | 1 | 0 | 37 | 10 | 37 | 10 | 0 | 0 |   | 184 | 32 | 11 |
| 2025-01-17 | Fri | 1 | Day after a ship | 0 | 0 | 34 | 19 | 34 | 19 | 0 | 0 |   | 184 | 11 | 10 |
| 2025-01-18 | Sat | 1 | Saturday | 0 | 0 | 12 | 1 | 12 | 1 | 0 | 0 |   | 184 | 1 | 9 |
| 2025-01-19 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-01-20 | Mon | 1 | Monday | 0 | 0 | 28 | 7 | 28 | 7 | 0 | 0 |   | 184 | 24 | 11 |
| 2025-01-21 | Tue | 1 | Other weekday | 0 | 0 | 24 | 11 | 24 | 11 | 0 | 0 |   | 184 | 37 | 12 |
| 2025-01-22 | Wed | 1 | Other weekday | 1 | 0 | 20 | 14 | 20 | 14 | 0 | 0 |   | 184 | 32 | 11 |
| 2025-01-23 | Thu | 1 | Day after a ship | 1 | 0 | 40 | 13 | 40 | 13 | 0 | 0 |   | 184 | 36 | 12 |
| 2025-01-24 | Fri | 1 | Day after a ship | 0 | 0 | 41 | 23 | 41 | 23 | 0 | 0 |   | 184 | 20 | 15 |
| 2025-01-25 | Sat | 1 | Saturday | 0 | 0 | 6 | 5 | 6 | 5 | 0 | 0 | 06:34 | 184 | 1 | 15 |
| 2025-01-26 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-01-27 | Mon | 1 | Monday | 1 | 0 | 24 | 11 | 24 | 11 | 0 | 0 |   | 184 | 23 | 13 |
| 2025-01-28 | Tue | 1 | Day after a ship | 0 | 0 | 36 | 14 | 36 | 14 | 0 | 0 |   | 184 | 52 | 13 |
| 2025-01-29 | Wed | 1 | Other weekday | 0 | 0 | 17 | 2 | 17 | 2 | 0 | 0 |   | 184 | 41 | 9 |
| 2025-01-30 | Thu | 1 | Other weekday | 1 | 0 | 51 | 10 | 51 | 10 | 0 | 0 |   | 184 | 46 | 8 |
| 2025-01-31 | Fri | 1 | Day after a ship | 0 | 0 | 30 | 20 | 30 | 20 | 0 | 0 |   | 184 | 13 | 5 |
| 2025-02-01 | Sat | 1 | Saturday | 0 | 0 | 19 | 1 | 19 | 1 | 0 | 0 |   | 184 | 18 | 6 |
| 2025-02-02 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-02-03 | Mon | 1 | Monday | 0 | 0 | 25 | 4 | 25 | 4 | 0 | 0 |   | 184 | 20 | 12 |
| 2025-02-04 | Tue | 1 | Other weekday | 1 | 0 | 47 | 6 | 47 | 6 | 0 | 0 |   | 184 | 49 | 11 |
| 2025-02-05 | Wed | 1 | Day after a ship | 0 | 0 | 47 | 11 | 47 | 11 | 0 | 0 | 15:45 | 184 | 27 | 10 |
| 2025-02-06 | Thu | 1 | Other weekday | 1 | 0 | 24 | 10 | 24 | 10 | 0 | 0 | 06:01 | 184 | 0 | 9 |
| 2025-02-07 | Fri | 1 | Day after a ship | 0 | 0 | 32 | 25 | 32 | 25 | 0 | 0 | 06:00 | 184 | 0 | 6 |
| 2025-02-08 | Sat | 1 | Saturday | 0 | 0 | 20 | 9 | 20 | 9 | 0 | 0 | 06:11 | 184 | 1 | 9 |
| 2025-02-09 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-02-10 | Mon | 1 | Monday | 1 | 0 | 43 | 9 | 43 | 9 | 0 | 0 |   | 184 | 1 | 11 |
| 2025-02-11 | Tue | 1 | Day after a ship | 0 | 0 | 39 | 7 | 39 | 7 | 0 | 0 | 11:03 | 184 | 15 | 15 |
| 2025-02-12 | Wed | 1 | Other weekday | 0 | 0 | 19 | 7 | 19 | 7 | 0 | 0 | 06:22 | 183 | 0 | 17 |
| 2025-02-13 | Thu | 1 | Other weekday | 1 | 0 | 24 | 8 | 24 | 8 | 0 | 0 | 06:07 | 183 | 0 | 15 |
| 2025-02-14 | Fri | 1 | Day after a ship | 0 | 0 | 44 | 10 | 44 | 10 | 0 | 0 | 06:47 | 183 | 2 | 15 |
| 2025-02-15 | Sat | 1 | Saturday | 0 | 0 | 23 | 1 | 23 | 1 | 0 | 0 | 06:00 | 183 | 0 | 19 |
| 2025-02-16 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-02-17 | Mon | 1 | Monday | 0 | 0 | 20 | 15 | 20 | 15 | 0 | 0 |   | 183 | 6 | 18 |
| 2025-02-18 | Tue | 1 | Other weekday | 0 | 0 | 19 | 5 | 19 | 5 | 0 | 0 |   | 183 | 39 | 18 |
| 2025-02-19 | Wed | 1 | Other weekday | 1 | 0 | 19 | 10 | 19 | 10 | 0 | 0 |   | 183 | 40 | 22 |
| 2025-02-20 | Thu | 1 | Day after a ship | 1 | 0 | 34 | 11 | 34 | 11 | 0 | 0 |   | 183 | 40 | 23 |
| 2025-02-21 | Fri | 1 | Day after a ship | 0 | 0 | 37 | 16 | 37 | 16 | 0 | 0 |   | 183 | 27 | 18 |
| 2025-02-22 | Sat | 1 | Saturday | 0 | 0 | 13 | 2 | 13 | 2 | 0 | 0 |   | 183 | 21 | 16 |
| 2025-02-23 | Sun | 0 | Closed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-02-24 | Mon | 1 | Monday | 1 | 0 | 30 | 12 | 30 | 12 | 0 | 0 |   | 183 | 25 | 13 |
| 2025-02-25 | Tue | 1 | Day after a ship | 0 | 0 | 49 | 15 | 49 | 15 | 0 | 0 |   | 183 | 49 | 13 |
| 2025-02-26 | Wed | 1 | Other weekday | 0 | 0 | 25 | 5 | 25 | 5 | 0 | 0 |   | 183 | 22 | 14 |

… (308 more rows and more columns in the original file)

**Sheet: Moves 2025**

| Moves 2025: one row per chassis move, all lines, both sizes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every outgate from 2 January to 31 December 2025. Line, motor carrier and release number have been removed (Operating Rules 8.2 and 8.3). Times are Honolulu time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Move no. | Gate record ID | Chassis no. (current) | Chassis no. keyed at outgate | Size | Outgate | Returned | How the return is known | Known back? (1 = yes) | Days on street (or days out so far) | Return no earlier than | Condition at return | Outgate day type | Outgate on or after 2 Sep (1 = yes) | First asked for | Times refused before release |
| 1 | 118205 | MOKZ 460150 | MOKZ 440239 | 40GN | 2025-01-02 06:10 | 2025-01-08 09:04 | Gate record | 1 | 6.121 |   | OK | Day after a ship | 0 | 2025-01-02 06:10 | 0 |
| 2 | 118206 | MOKZ 220013 | MOKZ 220013 | 20SL | 2025-01-02 06:41 | 2025-01-06 06:21 | Gate record | 1 | 3.986 |   | OK | Day after a ship | 0 | 2025-01-02 06:41 | 0 |
| 3 | 118207 | MOKZ 440375 | MOKZ 440375 | 40GN | 2025-01-02 06:44 | 2025-01-07 07:51 | Gate record | 1 | 5.047 |   | OK | Day after a ship | 0 | 2025-01-02 06:44 | 0 |
| 4 | 118208 | MOKZ 440118 | MOKZ 440118 | 40GN | 2025-01-02 06:49 | 2025-01-07 15:50 | Gate record | 1 | 5.376 |   | OK | Day after a ship | 0 | 2025-01-02 06:49 | 0 |
| 5 | 118209 | MOKZ 440396 | MOKZ 440396 | 40GN | 2025-01-02 07:08 | 2025-01-06 08:49 | Gate record | 1 | 4.07 |   | OK | Day after a ship | 0 | 2025-01-02 07:08 | 0 |
| 6 | 118210 | MOKZ 440416 | MOKZ 440416 | 40GN | 2025-01-02 07:08 | 2025-01-10 10:10 | Gate record | 1 | 8.126 |   | OK | Day after a ship | 0 | 2025-01-02 07:08 | 0 |
| 7 | 118211 | MOKZ 460190 | MOKZ 440314 | 40GN | 2025-01-02 07:09 | 2025-01-06 07:22 | Gate record | 1 | 4.009 |   | OK | Day after a ship | 0 | 2025-01-02 07:09 | 0 |
| 8 | 118212 | MOKZ 440349 | MOKZ 440349 | 40GN | 2025-01-02 07:14 | 2025-01-06 10:09 | Gate record | 1 | 4.122 |   | OK | Day after a ship | 0 | 2025-01-02 07:14 | 0 |
| 9 | 118213 | MOKZ 440390 | MOKZ 440390 | 40GN | 2025-01-02 07:37 | 2025-01-04 08:25 | Gate record | 1 | 2.033 |   | OK | Day after a ship | 0 | 2025-01-02 07:37 | 0 |
| 10 | 118214 | MOKZ 460129 | MOKZ 440167 | 40GN | 2025-01-02 07:39 | 2025-01-06 08:03 | Gate record | 1 | 4.017 |   | OK | Day after a ship | 0 | 2025-01-02 07:39 | 0 |
| 11 | 118215 | MOKZ 460179 | MOKZ 440295 | 40GN | 2025-01-02 08:18 | 2025-01-03 15:57 | Gate record | 1 | 1.319 |   | OK | Day after a ship | 0 | 2025-01-02 08:18 | 0 |
| 12 | 118216 | MOKZ 220076 | MOKZ 220076 | 20SL | 2025-01-02 08:18 | 2025-01-08 07:49 | Gate record | 1 | 5.98 |   | OK | Day after a ship | 0 | 2025-01-02 08:18 | 0 |
| 13 | 118217 | MOKZ 440405 | MOKZ 440405 | 40GN | 2025-01-02 08:38 | 2025-01-06 10:58 | Gate record | 1 | 4.097 |   | OK | Day after a ship | 0 | 2025-01-02 08:38 | 0 |
| 14 | 118219 | MOKZ 460108 | MOKZ 440117 | 40GN | 2025-01-02 08:44 | 2025-01-06 09:40 | Gate record | 1 | 4.039 |   | OK | Day after a ship | 0 | 2025-01-02 08:44 | 0 |
| 15 | 118218 | MOKZ 440201 | MOKZ 440201 | 40GN | 2025-01-02 08:44 | 2025-01-06 06:50 | Gate record | 1 | 3.921 |   | BO | Day after a ship | 0 | 2025-01-02 08:44 | 0 |
| 16 | 118220 | MOKZ 440374 | MOKZ 440374 | 40GN | 2025-01-02 08:55 | 2025-01-06 06:21 | Gate record | 1 | 3.893 |   | OK | Day after a ship | 0 | 2025-01-02 08:55 | 0 |
| 17 | 118221 | MOKZ 440393 | MOKZ 440393 | 40GN | 2025-01-02 09:01 | 2025-01-04 06:19 | Gate record | 1 | 1.887 |   | OK | Day after a ship | 0 | 2025-01-02 09:01 | 0 |
| 18 | 118222 | MOKZ 440367 | MOKZ 440367 | 40GN | 2025-01-02 09:18 | 2025-01-10 10:05 | Gate record | 1 | 8.033 |   | OK | Day after a ship | 0 | 2025-01-02 09:18 | 0 |
| 19 | 118223 | MOKZ 440121 | MOKZ 440121 | 40GN | 2025-01-02 09:47 | 2025-01-08 08:39 | Gate record | 1 | 5.953 |   | OK | Day after a ship | 0 | 2025-01-02 09:47 | 0 |
| 20 | 118224 | MOKZ 220012 | MOKZ 220012 | 20SL | 2025-01-02 09:49 | 2025-01-04 06:01 | Gate record | 1 | 1.842 |   | BO | Day after a ship | 0 | 2025-01-02 09:49 | 0 |
| 21 | 118225 | MOKZ 460141 | MOKZ 440197 | 40GN | 2025-01-02 09:50 | 2025-01-06 09:52 | Gate record | 1 | 4.001 |   | BO | Day after a ship | 0 | 2025-01-02 09:50 | 0 |
| 22 | 118226 | MOKZ 460194 | MOKZ 440318 | 40GN | 2025-01-02 10:26 | 2025-01-04 08:26 | Gate record | 1 | 1.917 |   | OK | Day after a ship | 0 | 2025-01-02 10:26 | 0 |
| 23 | 118227 | MOKZ 460183 | MOKZ 440301 | 40GN | 2025-01-02 10:29 | 2025-01-07 07:13 | Gate record | 1 | 4.864 |   | OK | Day after a ship | 0 | 2025-01-02 10:29 | 0 |
| 24 | 118228 | MOKZ 460169 | MOKZ 440267 | 40GN | 2025-01-02 10:50 | 2025-01-10 06:17 | Gate record | 1 | 7.81 |   | OK | Day after a ship | 0 | 2025-01-02 10:50 | 0 |
| 25 | 118229 | MOKZ 440415 | MOKZ 440415 | 40GN | 2025-01-02 11:04 | 2025-01-08 06:20 | Gate record | 1 | 5.803 |   | OK | Day after a ship | 0 | 2025-01-02 11:04 | 0 |
| 26 | 118230 | MOKZ 460115 | MOKZ 440138 | 40GN | 2025-01-02 11:08 | 2025-01-06 09:10 | Gate record | 1 | 3.918 |   | BO | Day after a ship | 0 | 2025-01-02 11:08 | 0 |
| 27 | 118231 | MOKZ 460170 | MOKZ 440271 | 40GN | 2025-01-02 11:17 | 2025-01-09 06:14 | Gate record | 1 | 6.79 |   | OK | Day after a ship | 0 | 2025-01-02 11:17 | 0 |
| 28 | 118232 | MOKZ 460133 | MOKZ 440174 | 40GN | 2025-01-02 11:30 | 2025-01-04 08:22 | Gate record | 1 | 1.869 |   | OK | Day after a ship | 0 | 2025-01-02 11:30 | 0 |
| 29 | 118233 | MOKZ 440411 | MOKZ 440411 | 40GN | 2025-01-02 11:35 | 2025-01-23 08:57 | Gate record | 1 | 20.89 |   | OK | Day after a ship | 0 | 2025-01-02 11:35 | 0 |
| 30 | 118234 | MOKZ 460174 | MOKZ 440287 | 40GN | 2025-01-02 11:46 | 2025-01-06 07:41 | Gate record | 1 | 3.83 |   | OK | Day after a ship | 0 | 2025-01-02 11:46 | 0 |
| 31 | 118235 | MOKZ 220042 | MOKZ 220042 | 20SL | 2025-01-02 12:12 | 2025-01-07 06:58 | Gate record | 1 | 4.782 |   | OK | Day after a ship | 0 | 2025-01-02 12:12 | 0 |
| 32 | 118236 | MOKZ 440164 | MOKZ 440164 | 40GN | 2025-01-02 12:20 | 2025-01-06 09:39 | Gate record | 1 | 3.888 |   | OK | Day after a ship | 0 | 2025-01-02 12:20 | 0 |
| 33 | 118237 | MOKZ 220049 | MOKZ 220049 | 20SL | 2025-01-02 12:51 | 2025-01-10 11:25 | Gate record | 1 | 7.94 |   | OK | Day after a ship | 0 | 2025-01-02 12:51 | 0 |
| 34 | 118238 | MOKZ 440362 | MOKZ 440362 | 40GN | 2025-01-02 12:53 | 2025-01-06 10:38 | Gate record | 1 | 3.906 |   | OK | Day after a ship | 0 | 2025-01-02 12:53 | 0 |
| 35 | 118239 | MOKZ 440406 | MOKZ 440406 | 40GN | 2025-01-02 13:02 | 2025-01-04 08:44 | Gate record | 1 | 1.821 |   | OK | Day after a ship | 0 | 2025-01-02 13:02 | 0 |
| 36 | 118240 | MOKZ 460144 | MOKZ 440210 | 40GN | 2025-01-02 13:22 | 2025-01-10 11:58 | Gate record | 1 | 7.942 |   | OK | Day after a ship | 0 | 2025-01-02 13:22 | 0 |
| 37 | 118241 | MOKZ 220089 | MOKZ 220089 | 20SL | 2025-01-02 13:42 | 2025-01-15 07:29 | Gate record | 1 | 12.741 |   | OK | Day after a ship | 0 | 2025-01-02 13:42 | 0 |
| 38 | 118242 | MOKZ 460172 | MOKZ 440277 | 40GN | 2025-01-02 14:18 | 2025-01-13 10:05 | Gate record | 1 | 10.824 |   | OK | Day after a ship | 0 | 2025-01-02 14:18 | 0 |
| 39 | 118243 | MOKZ 220067 | MOKZ 220067 | 20SL | 2025-01-02 14:27 | 2025-01-04 06:40 | Gate record | 1 | 1.676 |   | OK | Day after a ship | 0 | 2025-01-02 14:27 | 0 |
| 40 | 118244 | MOKZ 440395 | MOKZ 440395 | 40GN | 2025-01-02 14:34 | 2025-01-04 07:40 | Gate record | 1 | 1.712 |   | OK | Day after a ship | 0 | 2025-01-02 14:34 | 0 |
| 41 | 118245 | MOKZ 460149 | MOKZ 440222 | 40GN | 2025-01-02 14:39 | 2025-01-06 15:34 | Gate record | 1 | 4.038 |   | OK | Day after a ship | 0 | 2025-01-02 14:39 | 0 |
| 42 | 118246 | MOKZ 460192 | MOKZ 440316 | 40GN | 2025-01-02 15:11 | 2025-01-11 08:55 | Gate record | 1 | 8.739 |   | OK | Day after a ship | 0 | 2025-01-02 15:11 | 0 |
| 43 | 118247 | MOKZ 460157 | MOKZ 440252 | 40GN | 2025-01-02 15:48 | 2025-01-07 12:34 | Gate record | 1 | 4.865 |   | OK | Day after a ship | 0 | 2025-01-02 15:48 | 0 |
| 44 | 118248 | MOKZ 440339 | MOKZ 440339 | 40GN | 2025-01-02 15:50 | 2025-01-03 13:58 | Gate record | 1 | 0.922 |   | OK | Day after a ship | 0 | 2025-01-02 15:50 | 0 |
| 45 | 118249 | MOKZ 440169 | MOKZ 440169 | 40GN | 2025-01-03 06:02 | 2025-01-06 06:41 | Gate record | 1 | 3.027 |   | OK | Day after a ship | 0 | 2025-01-03 06:02 | 0 |
| 46 | 118250 | MOKZ 220112 | MOKZ 220112 | 20SL | 2025-01-03 06:05 | 2025-01-08 08:18 | Gate record | 1 | 5.092 |   | OK | Day after a ship | 0 | 2025-01-03 06:05 | 0 |
| 47 | 118251 | MOKZ 220069 | MOKZ 220069 | 20SL | 2025-01-03 06:10 | 2025-01-08 06:27 | Gate record | 1 | 5.012 |   | OK | Day after a ship | 0 | 2025-01-03 06:10 | 0 |
| 48 | 118252 | MOKZ 440381 | MOKZ 440381 | 40GN | 2025-01-03 06:11 | 2025-01-04 07:03 | Gate record | 1 | 1.036 |   | OK | Day after a ship | 0 | 2025-01-03 06:11 | 0 |
| 49 | 118253 | MOKZ 220041 | MOKZ 220041 | 20SL | 2025-01-03 06:12 | 2025-01-11 08:05 | Gate record | 1 | 8.078 |   | OK | Day after a ship | 0 | 2025-01-03 06:12 | 0 |
| 50 | 118254 | MOKZ 440402 | MOKZ 440402 | 40GN | 2025-01-03 06:21 | 2025-01-06 09:42 | Gate record | 1 | 3.14 |   | OK | Day after a ship | 0 | 2025-01-03 06:21 | 0 |
| 51 | 118255 | MOKZ 460159 | MOKZ 440254 | 40GN | 2025-01-03 06:34 | 2025-01-04 09:38 | Gate record | 1 | 1.128 |   | OK | Day after a ship | 0 | 2025-01-03 06:34 | 0 |
| 52 | 118257 | MOKZ 220033 | MOKZ 220033 | 20SL | 2025-01-03 06:43 | 2025-01-06 15:04 | Gate record | 1 | 3.348 |   | OK | Day after a ship | 0 | 2025-01-03 06:43 | 0 |
| 53 | 118256 | MOKZ 460188 | MOKZ 440310 | 40GN | 2025-01-03 06:43 | 2025-01-06 06:45 | Gate record | 1 | 3.001 |   | OK | Day after a ship | 0 | 2025-01-03 06:43 | 0 |
| 54 | 118258 | MOKZ 460176 | MOKZ 440290 | 40GN | 2025-01-03 07:02 | 2025-01-06 15:38 | Gate record | 1 | 3.358 |   | OK | Day after a ship | 0 | 2025-01-03 07:02 | 0 |
| 55 | 118259 | MOKZ 220011 | MOKZ 220011 | 20SL | 2025-01-03 07:09 | 2025-01-06 12:45 | Gate record | 1 | 3.233 |   | OK | Day after a ship | 0 | 2025-01-03 07:09 | 0 |
| 56 | 118260 | MOKZ 440205 | MOKZ 440205 | 40GN | 2025-01-03 07:25 | 2025-01-06 06:26 | Gate record | 1 | 2.959 |   | OK | Day after a ship | 0 | 2025-01-03 07:25 | 0 |
| 57 | 118261 | MOKZ 440128 | MOKZ 440128 | 40GN | 2025-01-03 07:36 | 2025-01-08 08:05 | Gate record | 1 | 5.02 |   | OK | Day after a ship | 0 | 2025-01-03 07:36 | 0 |

… (11,483 more rows and more columns in the original file)

**Sheet: Shop returns**

| Shop returns: every 2025 gate return marked bad order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per return. Days unavailable runs from the gate-in to the close of the repair work order. Annual inspections are not in here. |   |   |   |   |   |   |   |   |   |
| No. | Chassis no. (current) | Size | In the gate | Repair work order opened | Ready again | Ready by 31 Dec? (1 = yes) | Days unavailable (or so far) | Days waiting for the shop | Days in the shop |
| 1 | MOKZ 220012 | 20SL | 2025-01-04 06:01 | 2025-01-08 07:25 | 2025-01-11 15:42 | 1 | 7.403 | 4.058 | 3.345 |
| 2 | MOKZ 220071 | 20SL | 2025-01-04 11:25 | 2025-01-09 07:36 | 2025-01-11 07:49 | 1 | 6.85 | 4.841 | 2.009 |
| 3 | MOKZ 440201 | 40GN | 2025-01-06 06:50 | 2025-01-14 07:40 | 2025-01-15 15:46 | 1 | 9.372 | 8.035 | 1.337 |
| 4 | MOKZ 460165 | 40GN | 2025-01-06 08:11 | 2025-01-11 07:28 | 2025-01-13 07:01 | 1 | 6.951 | 4.97 | 1.981 |
| 5 | MOKZ 460115 | 40GN | 2025-01-06 09:10 | 2025-01-08 14:08 | 2025-01-10 07:56 | 1 | 3.949 | 2.207 | 1.742 |
| 6 | MOKZ 460141 | 40GN | 2025-01-06 09:52 | 2025-01-10 07:07 | 2025-01-11 15:00 | 1 | 5.214 | 3.885 | 1.328 |
| 7 | MOKZ 460127 | 40GN | 2025-01-07 11:09 | 2025-01-09 14:28 | 2025-01-10 07:16 | 1 | 2.838 | 2.138 | 0.7 |
| 8 | MOKZ 460106 | 40GN | 2025-01-08 10:21 | 2025-01-11 10:01 | 2025-01-13 07:50 | 1 | 4.895 | 2.986 | 1.909 |
| 9 | MOKZ 460194 | 40GN | 2025-01-08 10:27 | 2025-01-13 07:19 | 2025-01-13 10:23 | 1 | 4.997 | 4.869 | 0.128 |
| 10 | MOKZ 460188 | 40GN | 2025-01-09 06:16 | 2025-01-16 08:35 | 2025-01-20 10:17 | 1 | 11.167 | 7.097 | 4.071 |
| 11 | MOKZ 220100 | 20SL | 2025-01-09 09:58 | 2025-01-13 07:52 | 2025-01-14 13:06 | 1 | 5.131 | 3.913 | 1.218 |
| 12 | MOKZ 440121 | 40GN | 2025-01-10 12:13 | 2025-01-13 10:09 | 2025-01-14 08:52 | 1 | 3.86 | 2.914 | 0.947 |
| 13 | MOKZ 440130 | 40GN | 2025-01-11 07:06 | 2025-01-13 07:05 | 2025-01-14 07:35 | 1 | 3.02 | 1.999 | 1.021 |
| 14 | MOKZ 460114 | 40GN | 2025-01-11 09:21 | 2025-01-14 07:58 | 2025-01-17 07:26 | 1 | 5.92 | 2.942 | 2.978 |
| 15 | MOKZ 460124 | 40GN | 2025-01-13 07:49 | 2025-01-20 08:58 | 2025-01-21 07:47 | 1 | 7.999 | 7.048 | 0.951 |
| 16 | MOKZ 460149 | 40GN | 2025-01-13 08:17 | 2025-01-16 10:59 | 2025-01-17 07:11 | 1 | 3.954 | 3.112 | 0.842 |
| 17 | MOKZ 220013 | 20SL | 2025-01-13 08:58 | 2025-01-18 07:28 | 2025-01-20 07:17 | 1 | 6.93 | 4.938 | 1.992 |
| 18 | MOKZ 440399 | 40GN | 2025-01-13 10:12 | 2025-01-16 07:26 | 2025-01-16 14:12 | 1 | 3.167 | 2.885 | 0.282 |
| 19 | MOKZ 440128 | 40GN | 2025-01-14 10:28 | 2025-01-20 07:14 | 2025-01-22 09:49 | 1 | 7.973 | 5.865 | 2.108 |
| 20 | MOKZ 460123 | 40GN | 2025-01-14 12:57 | 2025-01-20 07:25 | 2025-01-22 07:34 | 1 | 7.776 | 5.769 | 2.006 |
| 21 | MOKZ 460170 | 40GN | 2025-01-15 06:08 | 2025-01-21 07:52 | 2025-01-24 07:23 | 1 | 9.052 | 6.072 | 2.98 |
| 22 | MOKZ 460119 | 40GN | 2025-01-15 09:18 | 2025-01-18 13:21 | 2025-01-20 07:20 | 1 | 4.918 | 3.169 | 1.749 |
| 23 | MOKZ 220090 | 20SL | 2025-01-16 08:34 | 2025-01-17 13:26 | 2025-01-20 07:01 | 1 | 3.935 | 1.203 | 2.733 |
| 24 | MOKZ 460156 | 40GN | 2025-01-17 10:57 | 2025-01-21 07:52 | 2025-01-23 07:57 | 1 | 5.875 | 3.872 | 2.003 |
| 25 | MOKZ 440418 | 40GN | 2025-01-18 06:25 | 2025-01-20 07:23 | 2025-01-25 07:00 | 1 | 7.024 | 2.04 | 4.984 |
| 26 | MOKZ 440374 | 40GN | 2025-01-18 07:45 | 2025-01-27 07:25 | 2025-02-03 07:39 | 1 | 15.996 | 8.986 | 7.01 |
| 27 | MOKZ 220089 | 20SL | 2025-01-18 08:23 | 2025-01-24 07:08 | 2025-01-25 07:15 | 1 | 6.953 | 5.948 | 1.005 |
| 28 | MOKZ 440396 | 40GN | 2025-01-20 06:04 | 2025-01-23 07:57 | 2025-01-27 07:40 | 1 | 7.067 | 3.078 | 3.988 |
| 29 | MOKZ 460150 | 40GN | 2025-01-20 06:35 | 2025-01-24 10:19 | 2025-01-25 07:31 | 1 | 5.039 | 4.156 | 0.883 |
| 30 | MOKZ 460107 | 40GN | 2025-01-20 06:40 | 2025-01-22 07:09 | 2025-01-25 09:06 | 1 | 5.101 | 2.02 | 3.081 |
| 31 | MOKZ 220106 | 20SL | 2025-01-20 07:43 | 2025-01-23 07:25 | 2025-01-24 07:15 | 1 | 3.981 | 2.987 | 0.993 |
| 32 | MOKZ 220045 | 20SL | 2025-01-20 08:27 | 2025-01-21 14:30 | 2025-01-24 07:45 | 1 | 3.971 | 1.252 | 2.719 |
| 33 | MOKZ 220059 | 20SL | 2025-01-20 09:46 | 2025-01-23 07:59 | 2025-01-24 07:35 | 1 | 3.909 | 2.926 | 0.983 |
| 34 | MOKZ 440416 | 40GN | 2025-01-20 10:01 | 2025-01-22 07:06 | 2025-01-27 09:27 | 1 | 6.976 | 1.878 | 5.098 |
| 35 | MOKZ 440389 | 40GN | 2025-01-20 11:13 | 2025-01-24 12:38 | 2025-01-29 10:09 | 1 | 8.956 | 4.059 | 4.897 |
| 36 | MOKZ 460166 | 40GN | 2025-01-22 06:42 | 2025-01-29 09:46 | 2025-01-30 15:13 | 1 | 8.355 | 7.128 | 1.227 |
| 37 | MOKZ 220041 | 20SL | 2025-01-22 08:32 | 2025-02-01 07:23 | 2025-02-03 07:34 | 1 | 11.96 | 9.952 | 2.008 |
| 38 | MOKZ 460119 | 40GN | 2025-01-22 10:42 | 2025-01-25 07:33 | 2025-01-27 12:33 | 1 | 5.077 | 2.869 | 2.208 |
| 39 | MOKZ 460104 | 40GN | 2025-01-23 10:32 | 2025-01-27 07:10 | 2025-01-28 07:24 | 1 | 4.869 | 3.86 | 1.01 |
| 40 | MOKZ 460142 | 40GN | 2025-01-23 10:36 | 2025-01-28 07:06 | 2025-01-28 11:49 | 1 | 5.051 | 4.854 | 0.197 |
| 41 | MOKZ 460108 | 40GN | 2025-01-23 11:54 | 2025-01-28 07:31 | 2025-01-29 07:24 | 1 | 5.812 | 4.817 | 0.995 |
| 42 | MOKZ 460147 | 40GN | 2025-01-23 12:13 | 2025-01-27 07:45 | 2025-01-28 10:29 | 1 | 4.928 | 3.814 | 1.114 |
| 43 | MOKZ 440412 | 40GN | 2025-01-24 06:36 | 2025-01-27 07:45 | 2025-01-30 07:06 | 1 | 6.021 | 3.048 | 2.973 |
| 44 | MOKZ 220114 | 20SL | 2025-01-24 10:24 | 2025-01-29 07:06 | 2025-01-30 14:18 | 1 | 6.162 | 4.862 | 1.3 |
| 45 | MOKZ 220077 | 20SL | 2025-01-24 10:29 | 2025-01-27 07:10 | 2025-01-30 07:51 | 1 | 5.89 | 2.862 | 3.028 |
| 46 | MOKZ 440397 | 40GN | 2025-01-25 07:20 | 2025-01-27 07:07 | 2025-01-27 10:49 | 1 | 2.145 | 1.991 | 0.154 |
| 47 | MOKZ 460120 | 40GN | 2025-01-27 08:20 | 2025-01-30 07:34 | 2025-01-31 10:45 | 1 | 4.101 | 2.968 | 1.133 |
| 48 | MOKZ 440351 | 40GN | 2025-01-27 08:30 | 2025-02-01 07:31 | 2025-02-04 07:21 | 1 | 7.952 | 4.959 | 2.993 |
| 49 | MOKZ 440304 | 40GN | 2025-01-27 09:14 | 2025-01-30 07:56 | 2025-02-03 07:48 | 1 | 6.94 | 2.946 | 3.994 |
| 50 | MOKZ 220090 | 20SL | 2025-01-27 09:55 | 2025-02-01 07:23 | 2025-02-03 07:38 | 1 | 6.905 | 4.894 | 2.01 |
| 51 | MOKZ 440359 | 40GN | 2025-01-27 10:35 | 2025-01-29 07:44 | 2025-01-30 07:08 | 1 | 2.856 | 1.881 | 0.975 |
| 52 | MOKZ 220016 | 20SL | 2025-01-28 06:40 | 2025-02-01 07:49 | 2025-02-03 07:57 | 1 | 6.053 | 4.048 | 2.006 |
| 53 | MOKZ 460180 | 40GN | 2025-01-29 07:35 | 2025-02-05 07:03 | 2025-02-06 07:40 | 1 | 8.003 | 6.978 | 1.026 |
| 54 | MOKZ 220115 | 20SL | 2025-01-31 07:52 | 2025-02-01 10:28 | 2025-02-03 07:13 | 1 | 2.973 | 1.108 | 1.865 |
| 55 | MOKZ 440168 | 40GN | 2025-01-31 11:14 | 2025-02-03 07:38 | 2025-02-04 07:34 | 1 | 3.847 | 2.85 | 0.997 |
| 56 | MOKZ 460155 | 40GN | 2025-01-31 13:22 | 2025-02-06 07:45 | 2025-02-07 07:18 | 1 | 6.747 | 5.766 | 0.981 |
| 57 | MOKZ 220013 | 20SL | 2025-01-31 15:46 | 2025-02-03 07:51 | 2025-02-05 13:04 | 1 | 4.888 | 2.67 | 2.217 |

… (824 more rows in the original file)

**Sheet: Record fixes**

| Record fixes: what was changed in the raw gate files |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 115 raw rows were removed or rejoined. Nothing else in the gate files was altered. |   |   |   |   |   |   |   |   |
| A. Duplicate rows removed (37): same chassis and same release keyed twice, one to three minutes apart. The later row is kept. |   |   |   |   |   |   |   |   |
| Row | Gate record removed | Chassis no. keyed | Size | Outgate on removed row | Return |   |   |   |
| 1 | 118733 | MOKZ 440130 | 40GN | 2025-01-18 08:02 | 2025-01-20 10:01 |   |   |   |
| 2 | 119203 | MOKZ 440294 | 40GN | 2025-02-01 09:12 | 2025-02-04 13:26 |   |   |   |
| 3 | 119215 | MOKZ 440150 | 40GN | 2025-02-03 06:39 | 2025-02-05 14:13 |   |   |   |
| 4 | 119330 | MOKZ 440305 | 40GN | 2025-02-05 12:17 | 2025-02-07 09:12 |   |   |   |
| 5 | 120099 | MOKZ 440317 | 40GN | 2025-02-28 09:04 | 2025-03-01 10:55 |   |   |   |
| 6 | 120429 | MOKZ 220098 | 20SL | 2025-03-12 10:22 | 2025-03-17 09:46 |   |   |   |
| 7 | 120525 | MOKZ 440316 | 40GN | 2025-03-14 10:29 | 2025-03-17 09:49 |   |   |   |
| 8 | 120551 | MOKZ 440172 | 40GN | 2025-03-14 12:59 | 2025-03-17 07:20 |   |   |   |
| 9 | 120591 | MOKZ 440172 | 40GN | 2025-03-17 07:28 | 2025-03-18 08:37 |   |   |   |
| 10 | 120807 | MOKZ 440151 | 40GN | 2025-03-24 09:28 | 2025-03-28 09:02 |   |   |   |
| 11 | 121565 | MOKZ 440133 | 40GN | 2025-04-18 09:45 | 2025-04-19 10:04 |   |   |   |
| 12 | 121802 | MOKZ 220087 | 20SL | 2025-04-26 10:32 | 2025-04-30 07:04 |   |   |   |
| 13 | 122199 | MOKZ 451201 | 40GN | 2025-05-08 11:18 | 2025-05-13 10:59 |   |   |   |
| 14 | 122842 | MOKZ 440105 | 40GN | 2025-05-24 09:34 | 2025-05-27 06:12 |   |   |   |
| 15 | 123180 | MOKZ 440249 | 40GN | 2025-06-04 15:11 | 2025-06-06 10:49 |   |   |   |
| 16 | 123215 | MOKZ 440224 | 40GN | 2025-06-05 15:50 | 2025-06-07 06:58 |   |   |   |
| 17 | 123397 | MOKZ 440146 | 40GN | 2025-06-12 09:14 | 2025-06-27 12:54 |   |   |   |
| 18 | 123452 | MOKZ 440138 | 40GN | 2025-06-13 08:40 | 2025-06-21 08:01 |   |   |   |
| 19 | 123837 | MOKZ 440342 | 40GN | 2025-06-24 12:58 | 2025-06-25 09:51 |   |   |   |
| 20 | 2500674 | MOKZ 451211 | 40GN | 2025-07-19 07:57 | 2025-07-31 13:14 |   |   |   |
| 21 | 2501070 | MOKZ 440360 | 40GN | 2025-08-01 12:15 | 2025-08-11 09:07 |   |   |   |
| 22 | 2501291 | MOKZ 451234 | 40GN | 2025-08-08 13:49 | 2025-08-14 08:29 |   |   |   |
| 23 | 2501567 | MOKZ 440156 | 40GN | 2025-08-19 07:46 | 2025-08-21 10:23 |   |   |   |
| 24 | 2501716 | MOKZ 440295 | 40GN | 2025-08-22 14:44 | 2025-08-26 08:01 |   |   |   |
| 25 | 2501836 | MOKZ 440246 | 40GN | 2025-08-27 11:42 | 2025-09-02 10:57 |   |   |   |
| 26 | 2502294 | MOKZ 440256 | 40GN | 2025-09-11 08:03 | 2025-09-23 06:02 |   |   |   |
| 27 | 2502617 | MOKZ 451204 | 40GN | 2025-09-19 15:46 | 2025-10-03 08:09 |   |   |   |
| 28 | 2502971 | MOKZ 220035 | 20SL | 2025-10-01 07:13 | 2025-10-02 14:22 |   |   |   |
| 29 | 2503011 | MOKZ 460124 | 40GN | 2025-10-01 15:45 | 2025-10-08 06:40 |   |   |   |
| 30 | 2503124 | MOKZ 220078 | 20SL | 2025-10-06 15:19 | 2025-10-09 10:15 |   |   |   |
| 31 | 2503784 | MOKZ 440288 | 40GN | 2025-10-27 13:08 | 2025-10-29 06:02 |   |   |   |
| 32 | 2504334 | MOKZ 220069 | 20SL | 2025-11-13 14:33 | 2025-11-17 06:09 |   |   |   |
| 33 | 2504674 | MOKZ 460136 | 40GN | 2025-11-24 09:41 | 2025-12-11 09:00 |   |   |   |
| 34 | 2504712 | MOKZ 220045 | 20SL | 2025-11-25 07:33 | 2025-11-28 09:09 |   |   |   |
| 35 | 2504787 | MOKZ 460103 | 40GN | 2025-11-28 07:22 | 2025-12-01 12:07 |   |   |   |
| 36 | 2504961 | MOKZ 220028 | 20SL | 2025-12-03 10:47 | 2025-12-08 10:20 |   |   |   |
| 37 | 2505314 | MOKZ 440390 | 40GN | 2025-12-16 10:17 | 2025-12-26 10:44 |   |   |   |
| B. Returns rejoined to their outgate (78): the chassis left under its old number and came back under its new one. The gate could not match them, so it left the |   |   |   |   |   |   |   |   |
| outgate open until day 30 and logged the return as an unmatched ingate. Matched here through the fleet register renumbering list. |   |   |   |   |   |   |   |   |
| Row | Outgate record | Chassis no. out (old) | Chassis no. in (new) | Outgate | Actual return | Unmatched ingate record | Gate system closed it at | Actual days on street |
| 1 | 2501937 | MOKZ 440104 | MOKZ 460102 | 2025-08-29 10:35 | 2025-09-15 07:46 | 2502404 | 2025-09-28 23:59 | 16.88 |
| 2 | 2501972 | MOKZ 440107 | MOKZ 460105 | 2025-09-02 07:50 | 2025-09-15 07:27 | 2502398 | 2025-10-02 23:59 | 12.98 |
| 3 | 2502004 | MOKZ 440101 | MOKZ 460101 | 2025-09-02 13:20 | 2025-09-16 06:06 | 2502447 | 2025-10-02 23:59 | 13.7 |
| 4 | 2502042 | MOKZ 440143 | MOKZ 460116 | 2025-09-03 12:19 | 2025-10-03 10:36 | 2503045 | 2025-10-03 23:59 | 29.93 |
| 5 | 2502127 | MOKZ 440113 | MOKZ 460107 | 2025-09-05 10:38 | 2025-09-17 07:27 | 2502493 | 2025-10-05 23:59 | 11.87 |
| 6 | 2502150 | MOKZ 440126 | MOKZ 460110 | 2025-09-05 15:33 | 2025-09-15 07:40 | 2502401 | 2025-10-05 23:59 | 9.67 |
| 7 | 2502229 | MOKZ 440125 | MOKZ 460109 | 2025-09-09 10:35 | 2025-09-29 08:45 | 2502898 | 2025-10-09 23:59 | 19.92 |
| 8 | 2502244 | MOKZ 440129 | MOKZ 460111 | 2025-09-09 13:30 | 2025-09-18 13:38 | 2502546 | 2025-10-09 23:59 | 9.01 |
| 9 | 2502274 | MOKZ 440105 | MOKZ 460103 | 2025-09-10 11:56 | 2025-09-15 08:52 | 2502415 | 2025-10-10 23:59 | 4.87 |
| 10 | 2502332 | MOKZ 440149 | MOKZ 460121 | 2025-09-12 06:22 | 2025-09-23 07:53 | 2502695 | 2025-10-12 23:59 | 11.06 |
| 11 | 2502386 | MOKZ 440132 | MOKZ 460112 | 2025-09-13 10:23 | 2025-09-22 07:47 | 2502650 | 2025-10-13 23:59 | 8.89 |
| 12 | 2502392 | MOKZ 440138 | MOKZ 460115 | 2025-09-15 06:07 | 2025-10-09 07:03 | 2503212 | 2025-10-15 23:59 | 24.04 |
| 13 | 2502474 | MOKZ 440170 | MOKZ 460130 | 2025-09-16 12:19 | 2025-09-29 10:04 | 2502904 | 2025-10-16 23:59 | 12.91 |
| 14 | 2502511 | MOKZ 440133 | MOKZ 460113 | 2025-09-17 13:40 | 2025-10-09 10:46 | 2503228 | 2025-10-17 23:59 | 21.88 |
| 15 | 2502559 | MOKZ 440145 | MOKZ 460117 | 2025-09-19 06:17 | 2025-09-22 08:16 | 2502655 | 2025-10-19 23:59 | 3.08 |
| 16 | 2502560 | MOKZ 440165 | MOKZ 460128 | 2025-09-19 06:21 | 2025-10-06 08:24 | 2503080 | 2025-10-19 23:59 | 17.09 |

… (62 more rows in the original file)
