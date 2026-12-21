# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SWT-RP-2026-07\_review\_analysis.xlsx

[Open the file](output/SWT-RP-2026-07_review_analysis.xlsx) · Excel workbook, 1,005 KB

**Sheet: Summary**

| Analysis behind the review memo: proposal SWT-RP-2026-07 issue 3 and BLSR letter draft 2 |   |   |   |   |   |
|---|---|---|---|---|---|
| The main figures in the memo, the live cell each comes from, and what the proposal said. The memo names the sheet for the rest. Values here are links; follow them to the named sheet to see the working. Yellow cells in the workbook are inputs you can change. Green cells are results used in the memo. … |   |   |   |   |   |
| # | Figure in the memo | Value | Proposal or letter | Sheet | How |
|   | Detection |   |   |   |   |
| 1 | Alarm rate, condemned wheelsets never used in training | 0.6687 | 93.9% | Detection | 107 alarms in 160 passes, eight wheelsets |
| 2 | Alarm rate, wheelsets heard in training | 0.9925 |   | Detection | 794 of 800 |
| 3 | New wheelsets mostly missed | 3 |   | Detection | Alarmed on fewer than half of 20 readings: W38638, W47072, W47806 |
| 4 | New wheelsets caught on ten-lap average | 8 |   | Detection | Of 8, average score at or above 0.35 |
|   | False stops |   |   |   |   |
| 5 | Per 100 trains, low | 90.7258 | 2 (limit 3) | False stops | Only bearings opened and found sound |
| 6 | Per 100 trains, high | 211.694 | 2 (limit 3) | False stops | All double alarms except the one condemned |
| 7 | Double alarms seen / predicted | 24 | 0.2 | False stops | Ten bearings account for all |
| 8 | False stops per day, low | 2.5344 |   | False stops | Per train x 2.79 trains a day |
| 9 | False stops per day, high | 5.9136 | 9 a year now | False stops | Willis email: nine hot-box stops last year |
|   | Schedule and proof |   |   |   |   |
| 10 | Both sites live | 2027-06-28 | 5 Apr 2027 | Schedule | 18-week masts, flagging from 1 Apr, one site at a time |
| 11 | Usable trial, weeks | 3.7143 | 21 | Schedule | Last pull that gets a report back in time, median |
| 12 | Wheelsets opened in that time | 5.129 |   | Schedule | Six a month |
| 13 | Bad bearings needed for 90/95, no misses | 29 | 29 | Proof | Different bearings |
| 14 | Months of ordinary wheel work to reach 29 | 36.6316 |   | Proof | 0.79 condemned bearings a month |
| 15 | Shop turnaround, median days | 48 | 14 | Teardown facts |   |
| 16 | Shop turnaround, 90th percentile | 67 |   | Teardown facts |   |
| 17 | Pedro's peak load | 1.8 | 100% available | Staffing | 18 Jan to 12 Mar |
|   | Processor |   |   |   |   |
| 18 | Longest train, worst bench run, minutes | 2.1504 | 5 allowed | Processor | 896 bearings x 144 ms |
| 19 | How far off the 0.08 ms is | 1419.35 |   | Processor | At run B, 110 ms |
|   | Money |   |   |   |   |
| 20 | Out of pocket if we sign draft 2 and fail | 352000 |   | Money | Own funds plus refund, before removing the sites |
| 21 | Stage 1, release now | 25200 | \$212,000 | Money | Loop test plus one third of engineering |
| 22 | Stage 2, after gate 1 | 32000 |   | Money | Rest of engineering |
| 23 | Held until gate 2 | 154800 |   | Money | Masts, arrays, installation |
|   | The watch list |   |   |   |   |
| 24 | July bearings over the cutoff | 12 |   | Watch list | Of 960 |
| 25 | Opened since / condemned | 5 / 2 |   | Watch list | Three others had damaged wheels |
| 26 | Ordinary wheelsets with a bad bearing | 0.0225 |   | Teardown facts | 13 of 578, one in 44 |
| 27 | Suspects fleet-wide on day one | 58.8 |   | Watch list | Against six extra pulls a month |
| 28 | Fresh condemned wheelsets on the rack | 17 |   | Rack | Of 50 |
| 29 | Wheelsets opened from lists by mid-June | 26.25 |   | Backed plan | 4.4 months at six a month |

**Sheet: Claims checked**

| Proposal, emails and letter: claim by claim |   |   |   |   |
|---|---|---|---|---|
| Verdicts: FINE = checked and correct. PARTLY = the number or idea is right but the conclusion drawn from it is not. NO = does not hold on the data in the folder. |   |   |   |   |
| Where | Claim | Verdict | What I found | Sheet |
| Proposal 4.4, Table 1 | 901 of 960, 69 of 11,904 and 2 of 2,880; 95% intervals | FINE | Counts and intervals reproduce exactly from the pilot file. Figure 2 AUC 0.998 also reproduces | Detection, False stops |
| Proposal 4.4 | 93.9% detection; interval lies above the 90% BLSR asks for | NO | 40 of the 48 held-out mountings used condemned wheelsets the classifier had already heard on training cars. New wheelsets: 66.9%. The interval treats 960 passes as 960 bearings; they come from 28 bearings, 8 of them new | Detection |
| Proposal 4.3 | Split by car; no car in both sets | PARTLY | True, and the right instinct. But moving wheelsets between cars carried the same bad bearings across the split | Detection |
| Proposal 4.2 | Revenue bearings with no hot-box alarm were labeled healthy | NO | At least two were bad: 2147 axle 4 left and 2043 axle 1 left were condemned within weeks | Watch list |
| Proposal 3.3 | Two-site vote gives 2 false stops per 100 trains | NO | 24 double alarms happened where that math predicts 0.2. They come from ten bearings. 91 to 212 per 100 trains | False stops |
| Proposal 3.3 | Confirmation does not cost detection | PARTLY | Small cost on new wheelsets: 62.5% at both trailers against 66.9% at one | Detection |
| Proposal 8 | Wheel flats may mask bearing tone; low; missed defects | NO | The effect is the opposite: flats, shelling and build-up set off false alarms | False stops |
| Proposal 3.4 | 0.08 ms per bearing; no computing risk | PARTLY | The time is wrong by more than a thousand. The conclusion survives: 2.2 minutes for the longest train on the hottest bench run, against 5 allowed | Processor |
| Burke email | 46 ms classifier, front end worse, off by more than a thousand | FINE | Bench report agrees | Processor |
| Burke email | Dead on the processor alone; needs a 275 W server card | NO | One 15 W fanless module meets the five-minute limit with room to spare. Trains are never closer than 3.5 hours | Processor |
| Proposal 5.2 | 29, 46 or 61 defective observations for 90/95 | FINE | Correct, if they are different bearings | Proof |
| Proposal 5.2 | 2.8 trains a day, 75 cars; about 1% of opened bearings bad | FINE | 2.79, 74.7 and 1.1% | Teardown facts |
| Proposal 5.2 | About 4,800 defective passes; heavily over-powered | NO | Passes are not bearings. Ordinary wheel work turns up about 2.6 unprompted bad bearings in 145 days | Proof |
| Proposal 5.3 | Every alert is checked, so detection can be reported | NO | Bearings that do not alert are never opened, so misses are never seen. Reported detection would be near 100% regardless | Proof |
| Work plan 2.1 | Masts in 9 weeks, as in 2024 | NO | Quote of 6 Oct says 18 and explains why 2024 cannot be repeated. The quote also lapses on 20 Nov, before the planned order | Schedule |
| Work plan 4.1, 4.2 | Install both sites in parallel, 22 Feb to 12 Mar | NO | No flagging until 1 Apr, then one site at a time | Schedule |
| Work plan 5.2 | Two weeks to close out teardowns | NO | Median 48 days, one in ten over 67 | Teardown facts |
| Work plan 3.1, 3.2 | Pedro 100% and 80% at once; Wayne on two sites | NO | Pedro 180% for eight weeks, Wayne 120% against 60% for three | Staffing |
| Work plan 5.3 | Report 29 Sep meets the letter | NO | State money needs an accepted report by 30 Sep. That leaves Debra one day | Schedule |
| Proposal Appendix A | \$212,000 total; masts \$61,800 | FINE | Adds up and matches the quote | Money |
| Proposal 7 | Two trailer arrays, in working order, no flagging or foundations | FINE | The most useful fact in the proposal. It makes the version I back possible | Backed plan |
| Proposal 2 | Quemahoning opens both bearings on every wheelset | FINE | Confirmed in the log. A real advantage over most projects | Teardown facts |
| Letter 4.1, proposal 4.5 | 90% shown at 25 to 40 mph | NO | Every known-bad wheelset was run at 9 to 26 mph; the loop stops at 25. Above that the only evidence is BLSR 2147 and 2043 in July | Data\_Loop |
| Letter 8, 9, 5.1 date | Exclusivity, amendment, 30 Sep 2027 | FINE | Reasonable as drafted. Do not count on 9.1 to fix things after signing: sections 4 to 7 bind on signature |   |

**Sheet: Detection**

| Does it find bad bearings? Held-out loop results by wheelset |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The proposal kept test cars separate from training cars, but the condemned wheelsets were moved between cars between sessions. A wheelset is "heard in training" if its serial number was mounted on a training car (LHLX 4401 to 4408) in any session. Joined from the mounting sheets on session + car + … |   |   |   |   |   |   |   |   |   |   |
| Threshold | Site alarm if score is at or above | 0.6 |   |   |   |   |   |   |   |   |
| A. The headline splits in two |   |   |   |   |   |   |   |   |   |   |
| Group | What | Wheelsets | Passes (x2 trailers) | Alarms | Alarm rate | Both trailers, same lap | Both rate |   |   |   |
| Heard | Condemned wheelsets also used in training cars | 20 | 800 | 794 | 0.9925 | 394 | 0.985 | Each heard wheelset appears in two held-out sessions, hence the divide by 2. |   |   |
| New | Condemned wheelsets never used in training | 8 | 160 | 107 | 0.6687 | 50 | 0.625 |   |   |   |
| All | As reported in proposal Table 1 (901 of 960) | 28 | 960 | 901 | 0.9385 | 444 | 0.925 |   |   |   |
| B. How sure can eight wheelsets make us? |   |   |   |   |   |   |   |   |   |   |
| Item |   | Value |   |   |   |   |   |   |   |   |
| Mean of the eight wheelset alarm rates |   | 0.6687 |   |   |   |   |   |   |   |   |
| Standard deviation between wheelsets |   | 0.4053 |   |   |   |   |   |   |   |   |
| 95% range for the mean, low (t, 7 df) |   | 0.3299 |   |   |   |   |   |   |   |   |
| 95% range for the mean, high (capped at 100%) |   | 1 |   |   |   |   |   |   |   |   |
| New wheelsets alarmed on fewer than half their passes |   | 3 |   |   |   |   |   |   |   |   |
| Chance of that many or more misses in 8 if true detection were 90% |   | 0.0381 |   |   |   |   |   |   |   |   |
| New wheelsets with at least one two-trailer alarm in ten laps (kindest reading) |   | 7 |   |   |   |   |   |   |   |   |
| New wheelsets with ten-lap average score at or above the watch-list cutoff |   | 8 |   |   |   |   |   |   |   |   |
| Highest ten-lap average of any sound bearing in the held-out loop cars (144 checked) |   | 0.233 |   |   |   |   |   |   |   |   |
| C. Every held-out mounting of a condemned wheelset (ten laps each) |   |   |   |   |   |   |   |   |   |   |
| Wheelset | Finding (rack list) | Heard in training? | Session | Car LHLX | Axle | Alarms of 20 | Laps both alarmed | Alarm rate | Mean mph | Average score |
| W30671 | roller spall, cage cracked | yes | 2 | 4412 | 3 | 20 | 10 | 1 | 17.81 | 0.8479 |
| W30671 | roller spall, cage cracked | yes | 3 | 4410 | 4 | 20 | 10 | 1 | 17.54 | 0.8072 |
| W31222 | cone spall, inboard, 0.4 sq in | yes | 4 | 4411 | 1 | 20 | 10 | 1 | 17.65 | 0.8449 |
| W31222 | cone spall, inboard, 0.4 sq in | yes | 5 | 4412 | 1 | 20 | 10 | 1 | 17.4 | 0.8519 |
| W34042 | roller spall, 1 roller, 0.4 sq in | yes | 5 | 4410 | 3 | 20 | 10 | 1 | 17.4 | 0.7893 |
| W34042 | roller spall, 1 roller, 0.4 sq in | yes | 6 | 4409 | 3 | 19 | 9 | 0.95 | 17.68 | 0.8042 |
| W39146 | cone spall, lubricant burnt | yes | 5 | 4409 | 3 | 20 | 10 | 1 | 17.4 | 0.8765 |
| W39146 | cone spall, lubricant burnt | yes | 6 | 4409 | 1 | 20 | 10 | 1 | 17.68 | 0.8561 |
| W41150 | roller spall, 1 roller, 0.5 sq in | yes | 2 | 4409 | 4 | 20 | 10 | 1 | 17.81 | 0.8804 |
| W41150 | roller spall, 1 roller, 0.5 sq in | yes | 6 | 4410 | 3 | 20 | 10 | 1 | 17.68 | 0.879 |
| W44941 | cup spall, 1.6 sq in | yes | 3 | 4411 | 2 | 20 | 10 | 1 | 17.54 | 0.825 |
| W44941 | cup spall, 1.6 sq in | yes | 5 | 4410 | 2 | 20 | 10 | 1 | 17.4 | 0.8159 |
| W46793 | water etch + spall, cup, 0.4 sq in | yes | 1 | 4409 | 4 | 20 | 10 | 1 | 17.33 | 0.8545 |
| W46793 | water etch + spall, cup, 0.4 sq in | yes | 4 | 4410 | 4 | 20 | 10 | 1 | 17.65 | 0.8576 |
| W49909 | cup spall, loaded zone, 1.6 sq in | yes | 2 | 4409 | 1 | 17 | 7 | 0.85 | 17.81 | 0.7748 |
| W49909 | cup spall, loaded zone, 1.6 sq in | yes | 3 | 4412 | 2 | 20 | 10 | 1 | 17.54 | 0.7896 |
| W51278 | cone spall, inboard, 1.1 sq in | yes | 1 | 4409 | 2 | 19 | 9 | 0.95 | 17.33 | 0.7988 |
| W51278 | cone spall, inboard, 1.1 sq in | yes | 6 | 4411 | 1 | 20 | 10 | 1 | 17.68 | 0.8113 |
| W53209 | roller spall, 1 roller, 0.4 sq in | yes | 1 | 4412 | 2 | 20 | 10 | 1 | 17.33 | 0.8292 |
| W53209 | roller spall, 1 roller, 0.4 sq in | yes | 6 | 4412 | 1 | 20 | 10 | 1 | 17.68 | 0.8359 |
| W53520 | cone spall, 0.3 sq in | yes | 1 | 4410 | 1 | 20 | 10 | 1 | 17.33 | 0.8115 |
| W53520 | cone spall, 0.3 sq in | yes | 3 | 4411 | 3 | 20 | 10 | 1 | 17.54 | 0.7793 |
| W53528 | cup spall, loaded zone, 0.8 sq in | yes | 3 | 4409 | 3 | 20 | 10 | 1 | 17.54 | 0.8613 |
| W53528 | cup spall, loaded zone, 0.8 sq in | yes | 4 | 4412 | 4 | 20 | 10 | 1 | 17.65 | 0.8542 |
| W53781 | cup spall, 1.6 sq in | yes | 1 | 4411 | 1 | 20 | 10 | 1 | 17.33 | 0.8928 |
| W53781 | cup spall, 1.6 sq in | yes | 4 | 4411 | 2 | 20 | 10 | 1 | 17.65 | 0.8977 |
| W55777 | cup spall, 0.3 sq in | yes | 2 | 4412 | 2 | 20 | 10 | 1 | 17.81 | 0.8758 |
| W55777 | cup spall, 0.3 sq in | yes | 5 | 4410 | 1 | 20 | 10 | 1 | 17.4 | 0.8705 |
| W56284 | cone spall, 0.8 sq in | yes | 4 | 4411 | 4 | 20 | 10 | 1 | 17.65 | 0.9228 |
| W56284 | cone spall, 0.8 sq in | yes | 6 | 4409 | 4 | 20 | 10 | 1 | 17.68 | 0.8735 |
| W56286 | cup spall, loaded zone, 0.3 sq in | yes | 1 | 4411 | 3 | 20 | 10 | 1 | 17.33 | 0.8257 |
| W56286 | cup spall, loaded zone, 0.3 sq in | yes | 2 | 4409 | 2 | 20 | 10 | 1 | 17.81 | 0.7879 |
| W56784 | cone spall, inboard, 0.4 sq in | yes | 4 | 4410 | 1 | 19 | 9 | 0.95 | 17.65 | 0.7981 |
| W56784 | cone spall, inboard, 0.4 sq in | yes | 5 | 4409 | 2 | 20 | 10 | 1 | 17.4 | 0.8473 |
| W61704 | water etch + spall, cup, 1.1 sq in | yes | 2 | 4411 | 2 | 20 | 10 | 1 | 17.81 | 0.9021 |
| W61704 | water etch + spall, cup, 1.1 sq in | yes | 3 | 4411 | 1 | 20 | 10 | 1 | 17.54 | 0.9028 |
| W62335 | cup spall, loaded zone, 0.8 sq in | yes | 1 | 4410 | 2 | 20 | 10 | 1 | 17.33 | 0.8123 |
| W62335 | cup spall, loaded zone, 0.8 sq in | yes | 4 | 4409 | 2 | 20 | 10 | 1 | 17.65 | 0.8333 |
| W69289 | water etch + spall, cup, 0.4 sq in | yes | 2 | 4410 | 1 | 20 | 10 | 1 | 17.81 | 0.8893 |

… (9 more rows in the original file)

**Sheet: False stops**

| How often would a healthy bearing stop a train? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| An alert needs both trailers to score at or above the threshold on the same trip (proposal 3.3). Counts run live on Data\_Revenue: 120 held-out BLSR hoppers, 6 to 24 July 2026. |   |   |   |   |   |   |
| A. Same bearing, both trailers |   |   |   |   |   |   |
| Item | Value | How |   |   |   |   |
| Bearing passes held out | 5952 | At each trailer |   |   |   |   |
| Alarms at T1 | 34 |   |   |   |   |   |
| Alarms at T2 | 35 |   |   |   |   |   |
| Single-trailer alarm rate | 0.0058 | Matches proposal Table 1 (69 of 11,904). FINE |   |   |   |   |
| Double alarms the proposal predicts | 0.2 | If the two trailers were independent: 0.58% x 0.58% |   |   |   |   |
| Double alarms that happened | 24 | Counted |   |   |   |   |
| If T1 alarmed, how often did T2 alarm too? | 0.7059 | Independence would give 0.58% |   |   |   |   |
| Bearings responsible for all double alarms | 10 | Of 960. It is the same few bearings every time, so a second site 13.6 miles on hears them again |   |   |   |   |
| B. Who they are, and what the shop found |   |   |   |   |   |   |
| Bearing | Passes | T1 alarms | T2 alarms | Both | Average score | Outcome |
| BLSR 2254 axle 3 left | 6 | 3 | 3 | 3 | 0.7103 | WHEEL: Bearing OK. Removed 30 Jul: shelling on both wheels |
| BLSR 2147 axle 4 left | 6 | 4 | 5 | 3 | 0.6512 | COND: Condemned. Removed 12 Aug for tread wear; cone spall, 2 rollers pitted. The system was right and the "healthy" label was wrong |
| BLSR 2081 axle 2 left | 6 | 3 | 4 | 3 | 0.6066 | WHEEL: Bearing OK. Removed 4 Aug: 2-1/4 in flats on both treads |
| BLSR 2545 axle 3 right | 7 | 3 | 3 | 3 | 0.5781 | WHEEL: Bearing OK. Removed 18 Aug: tread build-up about 3/16 in, brake rigging reported |
| BLSR 2200 axle 1 left | 6 | 4 | 3 | 3 | 0.6222 | OPEN: Not opened. Still running in late September (AEI). Proposed for the November pull |
| BLSR 2122 axle 4 left | 6 | 4 | 3 | 2 | 0.5909 | OPEN: Not opened. Still running in late September (AEI). Proposed for the November pull |
| BLSR 2224 axle 4 right | 7 | 4 | 4 | 2 | 0.5861 | OPEN: Not opened. Still running in late September (AEI). Proposed for the November pull |
| BLSR 2441 axle 3 right | 7 | 3 | 2 | 2 | 0.5699 | OPEN: Not opened. Still running in late September (AEI). Proposed for the November pull |
| BLSR 2498 axle 4 left | 6 | 2 | 3 | 2 | 0.4925 | OPEN: Not opened. Still running in late September (AEI). Proposed for the November pull |
| BLSR 2591 axle 1 left | 6 | 2 | 2 | 1 | 0.5405 | OPEN: Not opened. Still running in late September (AEI). Proposed for the November pull |
| Total | 63 | 32 | 32 | 24 |   | All double alarms are in these ten bearings |
| C. False stops per 100 trains (letter limit: 3) |   |   |   |   |   |   |
| Reading of the evidence | False double alarms | Rate per bearing pass | Per train | Per 100 trains | Times the limit | How |
| Letter limit |   |   |   | 3 |   | Letter 4.2 |
| Bearings per train |   |   | 600 |   |   | 75 cars x 8, as in proposal 3.3 |
| Proposal 3.3 |   | 0 | 0.0202 | 2.0159 | 0.672 | Multiplies two rates as if unrelated |
| Low: only the three bearings opened and found sound | 9 | 0.0015 | 0.9073 | 90.7258 | 30.2419 | Assumes all six unopened bearings turn out to be bad. Used in memo as the low end |
| High: all except the one found condemned | 21 | 0.0035 | 2.1169 | 211.694 | 70.5645 | Assumes the six unopened bearings are sound. Used in memo as the high end |
| File as labeled (all healthy) | 24 | 0.004 | 2.4194 | 241.935 | 80.6452 | What the pilot file says if every label is taken at face value |
| Direct count: double alarms seen per 100 pilot trains | 21 |   | 0.3889 | 38.8889 | 12.963 | 54 trains ran past the trailers with held-out cars. Only 120 cars were being scored, about 14 of the 75 in each train, and it is still over the limit |
| D. Kindest case: each bad actor stops one train once and is pulled at once |   |   |   |   |   |   |
| Item | Low (3 bearings) | High (9 bearings) | How |   |   |   |
| Share of bearings that falsely double-alarm | 0.0031 | 0.0094 | From B above |   |   |   |
| In the BLSR fleet | 14.7 | 44.1 | Scaled to the fleet |   |   |   |
| Trains in a 145-day trial | 405.054 | 405.054 | Proposal 5.2 |   |   |   |
| False stops per 100 trains | 3.6291 | 10.8874 | Still over 3. It would also need far more pulls than the six a month the shop can take, and ignores foreign cars |   |   |   |
| E. Can we fix it by raising the threshold? No |   |   |   |   |   |   |
| Both scores at or above | False stops per 100, low | False stops per 100, high | New bad wheelsets caught (both trailers) |   |   | How |
| 0.6 | 90.7258 | 211.694 | 0.625 |   |   |   |
| 0.65 | 60.4839 | 151.21 | 0.6 |   |   |   |
| 0.7 | 50.4032 | 120.968 | 0.525 |   |   |   |
| 0.75 | 40.3226 | 70.5645 | 0.475 |   |   |   |
| 0.8 | 40.3226 | 40.3226 | 0.4 |   |   |   |
| 0.85 | 30.2419 | 30.2419 | 0.2375 |   |   |   |
| 0.9 | 20.1613 | 20.1613 | 0.075 |   |   |   |
| 0.925 | 0 | 0 | 0.0375 |   |   | To get under 3 the threshold has to go so high that almost no bad bearings are caught |

**Sheet: Watch list**

| Would a ranked list find the right cars? July 2026 held-out bearings ranked on average score |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Average of both trailers over every July pass, one value per bearing (Data\_Bearings ranks all 960). Outcomes are what Quemahoning found when the wheelset was later opened. |   |   |   |   |   |   |   |   |
| Cutoff |   | 0.35 | Average score at or above this goes on the list. Chosen after seeing this data (there is a natural gap between 0.36 and 0.30), so it needs the November blind test before anyone relies on it. |   |   |   |   |   |
| Rank | Car BLSR | Axle | Side | Passes | Double alarms | Average score | On list? | What we know |
| 1 | 2254 | 3 | L | 6 | 3 | 0.7103 | yes | WHEEL: Bearing OK. Removed 30 Jul: shelling on both wheels |
| 2 | 2147 | 4 | L | 6 | 3 | 0.6512 | yes | COND: Condemned. Removed 12 Aug for tread wear; cone spall, 2 rollers pitted. The system was right and the "healthy" label was wrong |
| 3 | 2200 | 1 | L | 6 | 3 | 0.6222 | yes | OPEN: not opened. Proposed for the November pull |
| 4 | 2081 | 2 | L | 6 | 3 | 0.6066 | yes | WHEEL: Bearing OK. Removed 4 Aug: 2-1/4 in flats on both treads |
| 5 | 2122 | 4 | L | 6 | 2 | 0.5909 | yes | OPEN: not opened. Proposed for the November pull |
| 6 | 2224 | 4 | R | 7 | 2 | 0.5861 | yes | OPEN: not opened. Proposed for the November pull |
| 7 | 2545 | 3 | R | 7 | 3 | 0.5781 | yes | WHEEL: Bearing OK. Removed 18 Aug: tread build-up about 3/16 in, brake rigging reported |
| 8 | 2441 | 3 | R | 7 | 2 | 0.5699 | yes | OPEN: not opened. Proposed for the November pull |
| 9 | 2591 | 1 | L | 6 | 1 | 0.5405 | yes | OPEN: not opened. Proposed for the November pull |
| 10 | 2498 | 4 | L | 6 | 2 | 0.4925 | yes | OPEN: not opened. Proposed for the November pull |
| 11 | 2419 | 3 | R | 7 | 0 | 0.4267 | yes | OPEN: not opened. Next in line after the November six |
| 12 | 2043 | 1 | L | 6 | 0 | 0.3618 | yes | COND: Condemned. Removed 10 Aug for high flange; cup spall, loaded zone. Never alarmed at 0.60 in 12 readings, but its average stood out. The present alarm rule missed it; a list would not |
| 13 | 2312 | 2 | R | 5 | 0 | 0.3008 | no |   |
| 14 | 2063 | 1 | L | 6 | 0 | 0.2836 | no |   |
| 15 | 2553 | 4 | L | 5 | 0 | 0.2821 | no |   |
| 16 | 2356 | 3 | R | 6 | 0 | 0.2693 | no |   |
| 17 | 2401 | 3 | R | 8 | 0 | 0.2399 | no |   |
| 18 | 2363 | 4 | R | 5 | 0 | 0.234 | no |   |
| 19 | 2107 | 1 | R | 6 | 0 | 0.2312 | no |   |
| 20 | 2255 | 4 | R | 6 | 0 | 0.229 | no |   |
| What the ranking shows |   |   |   |   |   |   |   |   |
| Item |   |   |   |   | Value | How |   |   |
| Bearings on the list |   |   |   |   | 12 | Of 960 |   |   |
| Since opened by the shop |   |   |   |   | 5 | In ordinary wheel work, not because of us |   |   |
| with a condemned bearing |   |   |   |   | 2 | 2147 and 2043 |   |   |
| with a damaged wheel but sound bearing |   |   |   |   | 3 | 2081, 2254, 2545. Real wheel faults that needed pulling anyway |   |   |
| Yield so far |   |   |   |   | 0.4 | Two of five. Small numbers: the 95% range is in the next two rows |   |   |
| 95% range, low |   |   |   |   | 0.0527 | Exact binomial |   |   |
| 95% range, high |   |   |   |   | 0.8534 |   |   |   |
| Ordinary wheel work yield |   |   |   |   | 0.0225 | One wheelset in 44 |   |   |
| Condemned bearings in these 120 cars that we know of |   |   |   |   | 2 | Both ranked in the top 12 |   |   |
| List scaled to the whole fleet |   |   |   |   | 58.8 | Suspects on day one. At six extra pulls a month the order of the list matters |   |   |
| New condemned wheelsets on the loop at or above the cutoff |   |   |   |   | 8 | Of 8, on ten-lap averages |   |   |

**Sheet: Teardown facts**

| What two years of Quemahoning records say |   |   |
|---|---|---|
| BLSR wheelsets removed 1 Oct 2024 to 30 Sep 2026. Both bearings on every wheelset are opened. Counts run live on Data\_Teardown. |   |   |
| Item | Value | How |
| Wheelsets removed in 24 months | 611 | All rows |
| Wheelsets removed per month | 25.4583 | Normal wheel work, all causes |
| Wheelsets opened and reported | 585 | Result present |
| Wheelsets still in queue on 12 Oct 2026 | 26 | Removed late July to 30 Sept |
| Wheelsets with a condemned bearing | 19 | One per wheelset, never both |
| of which removed on a hot-box alarm | 6 | 7 hot-box removals, 6 with a bad bearing, 1 stuck brake |
| Hot-box removals opened | 7 |   |
| Condemned bearings found in ordinary wheel work | 13 | Not prompted by any detector, so an unbiased look at the fleet |
| Ordinary wheelsets opened | 578 |   |
| Share of ordinary wheelsets with a condemned bearing | 0.0225 | About 1 wheelset in 44. This is the yardstick for the watch list |
| Share of ordinary bearings condemned | 0.0112 | Proposal 5.2 says about 1 percent. FINE |
| Condemned bearings per month, ordinary work | 0.5417 |   |
| Condemned bearings per month, all causes | 0.7917 |   |
| Days from removal to report, median | 48 | Plan task 5.2 allows 2 weeks (14 days) |
| Days from removal to report, 90th percentile | 67 | One wheelset in ten takes longer than this |
| Days from removal to report, longest | 103 |   |
| Traffic past Windber (AEI, third quarter 2026) |   |   |
| Item | Value | How |
| Trains | 257 | 92 days |
| Trains per day | 2.7935 | Proposal says 2.8. FINE |
| Average cars per train | 74.677 | Proposal says 75. FINE |
| Longest train, cars | 112 |   |
| BLSR-owned share of cars | 0.8763 | The other 12 percent can stop a train but can never be opened (letter 7.2, Willis email) |
| Share of car passes at 25 to 40 mph | 0.9635 | Letter 4.1 speed range matches real traffic. FINE |
| Different BLSR hoppers seen | 588 | Distinct BLSR car numbers, locomotives excluded (counted from the AEI file) |
| BLSR bearings in that fleet | 4704 | 4 axles x 2 sides |
| Passes per BLSR hopper per week | 2.1761 | So about 4 to 5 reads in any two weeks |
| Shortest gap between trains, hours | 3.5456 | Last read of one train to first read of the next |
| Condemnable bearings likely running in the fleet today | 52.8997 | If ordinary wheel work is a fair sample. Rough |

**Sheet: Rack**

| Condemned rack: which wheelsets are still good for a fair test? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| A wheelset counts as fresh if it was not loaned to us for the Rosedale runs and has a genuine service defect. Rosa Wood clears the rack for scrap the week before Christmas (email 12 Oct 2026). |   |   |   |   |   |   |   |   |
| Rack ref | Wheelset | Source | Date to rack | Brg | Finding | Rack note | Fresh? | Why |
| R-101 | W31222 | C-114 | 2024-11-04 | L | cone spall, inboard, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-102 | W47072 | C-131 | 2024-12-03 | R | roller spall, 1 roller, 0.8 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-103 | W53781 | BLSR | 2024-12-16 | L | cup spall, 1.6 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-104 | W44941 | C-114 | 2024-12-27 | L | cup spall, 1.6 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-105 | W37696 | C-114 | 2025-01-21 | L | roller spall, 1 roller, 0.3 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-106 | W52969 | BLSR | 2025-02-03 | R | cup spall, 2.2 sq in, grease discolored | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-107 | W41150 | BLSR | 2025-02-03 | R | roller spall, 1 roller, 0.5 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-108 | W53520 | C-207 | 2025-02-17 | R | cone spall, 0.3 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-109 | W38638 | C-114 | 2025-03-16 | L | cone spall, inboard, 0.3 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-110 | W39146 | BLSR | 2025-04-10 | R | cone spall, lubricant burnt | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-111 | W53528 | C-207 | 2025-04-11 | R | cup spall, loaded zone, 0.8 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-112 | W41335 | BLSR | 2025-04-28 | L | cup spall, 0.8 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-113 | W68308 | C-131 | 2025-05-04 | L | cone spall, inboard, 1.6 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-114 | W51278 | C-114 | 2025-05-31 | R | cone spall, inboard, 1.1 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-115 | W55777 | BLSR | 2025-06-16 | R | cup spall, 0.3 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-116 | W42355 | C-131 | 2025-06-23 | R | water etch + spall, cup, 1.6 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-117 | W30671 | BLSR | 2025-07-07 | R | roller spall, cage cracked | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-118 | W61704 | C-131 | 2025-07-21 | R | water etch + spall, cup, 1.1 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-119 | W49909 | BLSR | 2025-07-25 | R | cup spall, loaded zone, 1.6 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-120 | W47806 | C-131 | 2025-08-13 | R | water etch + spall, cup, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: held-out only, score already known |
| R-121 | W63979 | BLSR | 2025-08-27 | L | cone spall, inboard, 1.1 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-122 | W58017 | C-131 | 2025-09-09 | R | roller spall, 1 roller, 1.6 sq in |   | yes | Never recorded |
| R-123 | W30267 | C-114 | 2025-09-12 | R | cup spall, 0.5 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-124 | W56286 | C-131 | 2025-10-06 | R | cup spall, loaded zone, 0.3 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-125 | W41401 | BLSR | 2025-10-23 | L | cone spall, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-126 | W69289 | C-131 | 2025-11-01 | L | water etch + spall, cup, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-127 | W53209 | C-207 | 2025-11-27 | L | roller spall, 1 roller, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-128 | W56284 | C-114 | 2025-12-21 | L | cone spall, 0.8 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-129 | W47924 | C-207 | 2025-12-25 | L | cone spall, 1.1 sq in |   | yes | Never recorded |
| R-130 | W62335 | BLSR | 2026-01-15 | L | cup spall, loaded zone, 0.8 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-131 | W56784 | C-114 | 2026-01-16 | L | cone spall, inboard, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-132 | W46793 | C-131 | 2026-02-11 | L | water etch + spall, cup, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-133 | W49510 | BLSR | 2026-02-24 | R | cup + cone spall |   | yes | Never recorded |
| R-134 | W34042 | C-131 | 2026-03-11 | R | roller spall, 1 roller, 0.4 sq in | loan SWT Mar-Jun, back 18-Jun | no | Used in Rosedale runs: heard in training |
| R-135 | W48577 | BLSR | 2026-03-13 | R | cup spall, 0.8 sq in |   | yes | Never recorded |
| R-136 | W54137 | C-131 | 2026-03-18 | R | cup spall, loaded zone, 1.6 sq in |   | yes | Never recorded |
| R-137 | W58822 | C-131 | 2026-04-12 | R | cone spall, inboard, 0.4 sq in |   | yes | Never recorded |
| R-138 | W37108 | BLSR | 2026-04-28 | R | water etch + spall, cup |   | yes | Never recorded |
| R-139 | W68333 | C-131 | 2026-05-07 | R | cup spall, loaded zone, 1.1 sq in |   | yes | Never recorded |
| R-140 | W32102 | BLSR | 2026-06-01 | R | water etch + spall, cup, 0.8 sq in |   | yes | Never recorded |
| R-141 | W68031 | C-114 | 2026-06-02 | R | cup cracked | dropped off forks in our shop. races clean, not a service defect | no | Not a service defect: dropped off forks in our shop. races clean, not a service defect |
| R-142 | W47270 | C-114 | 2026-06-27 | R | cone spall, inboard, 1.6 sq in |   | yes | Never recorded |
| R-143 | W53375 | C-114 | 2026-07-22 | L | cone spall, inboard, 1.1 sq in |   | yes | Never recorded |
| R-144 | W66657 | BLSR | 2026-08-11 | R | cone spall, 1.8 sq in |   | yes | Never recorded |
| R-145 | W31155 | C-207 | 2026-08-17 | L | cone spall, inboard, 0.5 sq in |   | yes | Never recorded |
| R-146 | W53453 | BLSR | 2026-08-20 | L | cup spall, 0.3 sq in |   | yes | Never recorded |
| R-147 | W41803 | C-207 | 2026-09-11 | L | seal leak | races clean, bearing held for seal claim only | no | Not a service defect: races clean, bearing held for seal claim only |
| R-148 | W42250 | BLSR | 2026-09-14 | L | cone spall, 2 rollers pitted |   | yes | Ran in the July pilot on BLSR 2147. Scored, never trained on |
| R-149 | W50663 | BLSR | 2026-09-21 | L | cup spall, loaded zone |   | yes | Ran in the July pilot on BLSR 2043. Scored, never trained on |
| R-150 | W62049 | C-207 | 2026-10-07 | L | cone spall, inboard, 1.1 sq in |   | yes | Never recorded |
| Count |   |   |   |   |   |   |   |   |
| Wheelsets on the rack |   |   |   |   | 50 |   |   |   |
| Loaned to us March to June |   |   |   |   | 31 |   |   |   |
| Not service defects |   |   |   |   | 2 |   |   |   |
| Fresh and usable |   |   |   |   | 17 |   |   |   |
| Plus loaned but never in a training car |   |   |   |   | 8 |   |   |   |
| Most we could ever count toward 90/95 from this rack |   |   |   |   | 25 |   |   |   |

… (1 more rows in the original file)

**Sheet: Proof**

| What would it take to prove 90 percent detection at 95 percent confidence? |   |   |   |   |
|---|---|---|---|---|
| Standard one-sided binomial test. "Observations" must be different bearings. The same bearing passing 100 times is one bearing, not 100. |   |   |   |   |
| A. Bearings needed |   |   |   |   |
| Allowed misses | Bearings needed | Chance of passing if true rate is only 90% | Chance of passing if true rate is 95% | How |
| 0 | 29 | 0.0471 | 0.2259 | Proposal 5.2 figures. FINE (must be at or under 5%). But even a 95%-good system would usually fail a test this small |
| 1 | 46 | 0.048 | 0.3232 |   |
| 2 | 61 | 0.0491 | 0.4061 |   |
| 11 | 179 | 0.0486 | 0.8129 | Size needed for a 95%-good system to pass four times in five |
| B. What the proposal counts, and what it can really count |   |   |   |   |
| Item | Value | How |   |   |
| Bearing passes in trial, proposal method | 483972 | Proposal rounds to 480,000. Arithmetic FINE |   |   |
| "Defective passes" at 1 percent | 4839.72 | Same few bearings counted again and again |   |   |
| Different condemnable bearings likely in the fleet | 52.8997 | The true ceiling, and we only learn of one when it is opened |   |   |
| Extra wheelsets the shop will open, per month | 6 | Wood and Willis emails |   |   |
| Trial months as planned | 4.7697 | 5 Apr to 27 Aug |   |   |
| Alerted wheelsets opened, planned dates | 28.6184 | Every one is there because we alerted, so it can show false stops but can never show a miss |   |   |
| Unprompted condemned bearings found in that time, ordinary work | 2.5836 | The only fair sample of misses |   |   |
| Same, including hot-box pulls | 3.776 |   |   |   |
| Months of wheel work to reach 29, all causes | 36.6316 | Assuming no misses at all |   |   |
| Alerted wheelsets opened, realistic dates | 5.129 | Usable weeks from the Schedule sheet |   |   |
| Why the trial as designed cannot fail, or prove anything: proposal 5.3 opens only the bearings that alerted and leaves the rest in service. A missed bearing is never opened, so it is never counted. Reported detection would come out close to 100 percent whatever the true figure. |   |   |   |   |
| C. Gate 1 blind test: 17 fresh wheelsets |   |   |   |   |
| True detection rate (ten-lap average score) | Chance of 14 or more of 17 | How |   |   |
| 0.6 | 0.0464 | 14 of 17 shows better than 60% detection at 95% confidence |   |   |
| 0.7 | 0.2019 |   |   |   |
| 0.8 | 0.5489 |   |   |   |
| 0.9 | 0.9174 |   |   |   |
| 0.95 | 0.9912 |   |   |   |
| Lower 95% bound if 14 of 17 are found | 0.6044 | Exact binomial, one-sided |   |   |
| Lower 95% bound if 17 of 17 are found | 0.8384 | So a perfect score would still not show 90 percent |   |   |
| D. Letter floor and mast gate: wheelsets from the list with a condemned bearing |   |   |   |   |
| True yield of the list | 3+ of 27 (letter: 1 in 10) | 7+ of 27 (my gate: 1 in 4) | 2+ of 6 (November pull) | How |
| 0.1 | 0.5154 | 0.0147 | 0.1143 | July evidence so far is 2 of 5 (40%), but with a very wide range |
| 0.15 | 0.7926 | 0.0986 | 0.2235 | 27 = about 4.5 months at six a month (Backed plan) |
| 0.2 | 0.9282 | 0.2866 | 0.3446 |   |
| 0.25 | 0.9793 | 0.5292 | 0.4661 |   |
| 0.3 | 0.9949 | 0.7437 | 0.5798 |   |
| 0.4 | 0.9998 | 0.9579 | 0.7667 |   |
| Lower 95% bound if 3 of 27 | 0.031 |   |   | Above the ordinary 2.2 percent, so even the letter floor shows the list beats normal wheel work |

**Sheet: Processor**

| Is the cabinet processor fast enough? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bench report BR-0412. Front end and classifier run one after the other, one window per bearing, one module for both sides. p95 times are added together, which slightly overstates the total. |   |   |   |   |   |   |
| Letter limit, seconds after last axle | 300 |   |   |   |   |   |
| Bearings, average train (75 cars) | 600 |   |   |   |   |   |
| Bearings, longest train in Q3 | 896 |   |   |   |   |   |
| Bearings, Wayne's 100-car train | 800 |   |   |   |   |   |
| Per bearing, milliseconds (p95) | Front end | Classifier | Both | Avg train, s | Longest train, s | Note |
| Run A: 25 W, 23 C, dev kit fan | 44 | 25 | 69 | 41.4 | 61.824 | Needs the fan kit, so not the cabinet |
| Run B: 15 W, 23 C, fanless, cabinet door shut | 64 | 46 | 110 | 66 | 98.56 | Cabinet setup, room temperature |
| Run C: 15 W, 55 C, fanless, cabinet door shut | 83 | 61 | 144 | 86.4 | 129.024 | Cabinet setup, hot day, throttled. Worst realistic case, used in the memo |
| Run D: 7 W, 23 C, fanless, cabinet door shut | 133 | 107 | 240 | 144 | 215.04 | Lowest power, for interest |
| Check | Value | How |   |   |   |   |
| Proposal 3.4 time per bearing, ms | 0.0775 | 3.1 billion operations / 40 trillion per second. That is a box rating for a format we have not built, and leaves out the front end |   |   |   |   |
| How far off, at run B | 1419.35 | Wayne is right: more than a thousand times |   |   |   |   |
| Wayne's 100-car train, worst case, s | 115.2 | Under two minutes |   |   |   |   |
| Longest train, worst case, minutes | 2.1504 | Letter allows 5 |   |   |   |   |
| Bearings the module could clear in 5 minutes, worst case | 2083.33 | Equal to a train of the length in the next row |   |   |   |   |
| cars | 260.417 |   |   |   |   |   |
| Shortest gap to the next train, minutes | 212.733 | No backlog can build |   |   |   |   |
| Module power, W | 15 | Spare in the cabinet: 60 W. No server card needed |   |   |   |   |
| Memory used / fitted, MB | 612 / 8,192 | FINE |   |   |   |   |
| Not tested: the smaller-format (INT8) build, batches, the link from cabinet to dispatcher. None is needed for the watch list, which has until Monday morning. |   |   |   |   |   |   |

**Sheet: Schedule**

| When could both sites be live, and how much trial is left? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dates are formulas. Finish = start + weeks x 7 - 1 (calendar days). Column C is the proposal. Column D keeps its design and order dates and applies the vendor quote, the flagging limits and the shop turnaround. E and F are the two kindest variations. |   |   |   |   |   |   |
| Step | Weeks | Proposal rev 3 | Real constraints | Order by quote expiry | Masts arrive as planned | Source or reason |
| Inputs |   |   |   |   |   |   |
| Flagging available from |   |   | 2027-04-01 | 2027-04-01 | 2027-04-01 | Willis email: none 1 Dec to 31 Mar |
| Quote expires |   |   | 2026-11-20 |   |   | Ligonier: valid 45 days from 6 Oct. Before the planned 18 Dec order |
| Report must start by |   | 2027-09-13 | 2027-09-13 | 2027-09-13 | 2027-09-13 | Work plan task 5.3, three weeks to 29 Sep |
| Build |   |   |   |   |   |   |
| Mast order placed |   | 2026-12-18 | 2026-12-18 | 2026-11-20 | 2026-12-18 | Column E would mean finishing drawings four weeks early |
| Fabrication, weeks |   | 9 | 18 | 18 | 9 | Quote: 18 weeks, "we cannot hold the 9 weeks we did on the 2024 masts" |
| Masts delivered |   | 2027-02-19 | 2027-04-23 | 2027-03-26 | 2027-02-19 | Anchor bolts ship with the mast, so foundations cannot go in first |
| Windber install starts | 3 | 2027-02-22 | 2027-04-26 | 2027-04-01 | 2027-04-01 | Proposal date is inside the no-flagging period |
| Windber install done |   | 2027-03-12 | 2027-05-16 | 2027-04-21 | 2027-04-21 |   |
| Hooversville install starts | 3 | 2027-02-22 | 2027-05-17 | 2027-04-22 | 2027-04-22 | Willis email: one crew, one site at a time |
| Hooversville install done |   | 2027-03-12 | 2027-06-06 | 2027-05-12 | 2027-05-12 |   |
| Commissioning done | 3 | 2027-04-02 | 2027-06-27 | 2027-06-02 | 2027-06-02 | Task 4.3 |
| Both sites live |   | 2027-04-05 | 2027-06-28 | 2027-06-03 | 2027-06-03 | First trial day |
| Days later than proposal |   |   | 84 | 59 | 59 |   |
| Trial that can still be counted |   |   |   |   |   |   |
| Shop turnaround, median days |   | 10 | 48 | 48 | 48 | Proposal allows 2 working weeks to close out |
| Shop turnaround, 90th percentile |   |   | 67 | 67 | 67 |   |
| Last wheelset pull with report back in time (median) |   | 2027-08-27 | 2027-07-24 | 2027-07-24 | 2027-07-24 | Report in hand by Friday 10 Sep |
| Same, for nine wheelsets in ten |   |   | 2027-07-05 | 2027-07-05 | 2027-07-05 |   |
| Usable trial, weeks (median) |   | 20.5714 | 3.7143 | 7.2857 | 7.2857 | Proposal: 21 weeks |
| Usable trial, weeks (nine in ten) |   |   | 1 | 4.5714 | 4.5714 |   |
| Wheelsets opened in that time |   |   | 5.129 | 10.0608 | 10.0608 | Six a month. 29 known-bad bearings needed for 90/95 |
| Days Debra Willis has to accept the report |   | 1 |   |   |   | State money must be drawn against an ACCEPTED report by 30 Sep. One day is not a plan |
| No column reaches a 21-week trial. The winter flagging ban and single crew alone (column F) put both sites live two months late, even with masts on time. |   |   |   |   |   |   |

**Sheet: Staffing**

| Who is overbooked in work plan rev 3? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Percent of time booked per week, from the Tasks sheet, against availability on the Staffing sheet. Red = over the person's availability. |   |   |   |   |   |   |   |   |   |
| Week of | Wallace | Foster | Burke | ID | Task | Owner | Start | Finish | Load |
| Available | 0.8 | 1 | 0.6 | 1.1 | Array and mast design | Wallace | 2026-11-02 | 2026-12-11 | 0.6 |
| 2026-11-02 | 0.6 | 0 | 0 | 1.2 | Drawing check, PO | Burke | 2026-12-14 | 2026-12-18 | 0.4 |
| 2026-11-09 | 0.6 | 0 | 0 | 2.2 | Build and test electronics | Burke | 2026-12-21 | 2027-02-19 | 0.3 |
| 2026-11-16 | 0.6 | 0 | 0 | 3.1 | Port front end to processor | Foster | 2027-01-04 | 2027-03-12 | 1 |
| 2026-11-23 | 0.6 | 0 | 0 | 3.2 | Retrain and quantize classifier | Foster | 2027-01-18 | 2027-03-12 | 0.8 |
| 2026-11-30 | 0.6 | 0 | 0 | 3.3 | Alert path to dispatch | Wallace | 2027-02-01 | 2027-03-12 | 0.3 |
| 2026-12-07 | 0.6 | 0 | 0 | 4.1 | Windber site | Burke | 2027-02-22 | 2027-03-12 | 0.6 |
| 2026-12-14 | 0 | 0 | 0.4 | 4.2 | Hooversville site | Burke | 2027-02-22 | 2027-03-12 | 0.6 |
| 2026-12-21 | 0 | 0 | 0.3 | 4.3 | Commission both | Foster | 2027-03-15 | 2027-04-02 | 0.5 |
| 2026-12-28 | 0 | 0 | 0.3 | 5.1 | Trial | Wallace | 2027-04-05 | 2027-08-27 | 0.4 |
| 2027-01-04 | 0 | 1 | 0.3 | 5.2 | Close out | Wallace | 2027-08-30 | 2027-09-10 | 0.2 |
| 2027-01-11 | 0 | 1 | 0.3 | 5.3 | Report | Wallace | 2027-09-13 | 2027-09-29 | 0.8 |
| 2027-01-18 | 0 | 1.8 | 0.3 |   |   |   |   |   |   |
| 2027-01-25 | 0 | 1.8 | 0.3 |   |   |   |   |   |   |
| 2027-02-01 | 0.3 | 1.8 | 0.3 |   | Foster, peak load | 1.8 |   |   |   |
| 2027-02-08 | 0.3 | 1.8 | 0.3 |   | Foster, weeks over 100% | 8 |   |   |   |
| 2027-02-15 | 0.3 | 1.8 | 0.3 |   | Foster, weeks of work in 3.1 and 3.2 | 16.4 |   |   |   |
| 2027-02-22 | 0.3 | 1.8 | 1.2 |   | Finish if done one person at 100% from 4 Jan | 2027-04-25 19:12 |   |   |   |
| 2027-03-01 | 0.3 | 1.8 | 1.2 |   | Burke, peak load (60% available) | 1.2 |   |   |   |
| 2027-03-08 | 0.3 | 1.8 | 1.2 |   |   |   |   |   |   |
| 2027-03-15 | 0 | 0.5 | 0 |   |   |   |   |   |   |
| 2027-03-22 | 0 | 0.5 | 0 |   | Only P. Foster knows the beamformer and classifier; contractor cost not priced (Staffing sheet, rev 3) |   |   |   |   |
| 2027-03-29 | 0 | 0.5 | 0 |   |   |   |   |   |   |
| 2027-04-05 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-04-12 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-04-19 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-04-26 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-05-03 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-05-10 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-05-17 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-05-24 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-05-31 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-06-07 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-06-14 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-06-21 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-06-28 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-07-05 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-07-12 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-07-19 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-07-26 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-08-02 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-08-09 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-08-16 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-08-23 | 0.4 | 0 | 0 |   |   |   |   |   |   |
| 2027-08-30 | 0.2 | 0 | 0 |   |   |   |   |   |   |
| 2027-09-06 | 0.2 | 0 | 0 |   |   |   |   |   |   |
| 2027-09-13 | 0.8 | 0 | 0 |   |   |   |   |   |   |
| 2027-09-20 | 0.8 | 0 | 0 |   |   |   |   |   |   |
| 2027-09-27 | 0.8 | 0 | 0 |   |   |   |   |   |   |

**Sheet: Money**

| What is at stake, as written and as I would stage it |   |   |   |   |
|---|---|---|---|---|
| Proposal Appendix A, letter sections 6.1 and 6.2, Ligonier quote 26-1187. |   |   |   |   |
| Proposal Appendix A | Amount | Release now (stage 1) | After gate 1 (stage 2) | Why |
| Two permanent masts (Ligonier) | 61800 | 0 | 0 | Matches quote 26-1187. 40% deposit is lost once tube is ordered |
| Arrays, modules and cabinets | 58400 | 0 | 0 | We already own two trailer arrays. No new hardware until gate 2 |
| Foundations and installation | 34600 | 0 | 0 | Goes with the masts |
| Rosedale loop and wheelset handling | 9200 | 9200 | 0 | November blind test. Scrap price of 17 wheelsets not quoted; assumed to fit here |
| Engineering time not covered by mobilization | 48000 | 16000 | 32000 | One third now is my allocation, not a quote |
| Total | 212000 | 25200 | 32000 | Adds to the \$212,000 asked for. FINE |
| Held for gate 2 (masts, hardware, installation) | 154800 |   |   | Decide after the demonstration, on a fresh quote |
| If we sign draft 2 |   |   |   |   |
| Item | Amount | Source |   |   |
| Paid to us on signature | 140000 | Letter 6.1 |   |   |
| Paid to us on acceptance | 310000 | Letter 6.1 |   |   |
| Total if accepted | 450000 | Proposal says \$450,000. FINE |   |   |
| Our own money | 212000 | Appendix A |   |   |
| Cost of the project if mobilization is spent too | 352000 | Assumes mobilization covers engineering, as Appendix A implies |   |   |
| Left over if accepted | 98000 | Before overhead |   |   |
| Out of pocket if not accepted by 30 Sep 2027 | 352000 | We have spent our funds and must refund the \$140,000 within 45 days (6.2) |   |   |
| plus removing both sites and restoring them | not priced | Letter 6.2 |   |   |
| Ligonier deposit, not refundable | 24720 | Quote terms |   |   |
| Under the letter I would sign |   |   |   |   |
| Item | Amount | Source |   |   |
| Our own money before any mast decision | 57200 | Stages 1 and 2 |   |   |
| Refund if report is delivered but misses the 1-in-10 mark | 0 | Proposed 6.2. We would not be paid the \$310,000 |   |   |
| Refund if we never deliver a report | 140000 | Proposed 6.2 |   |   |
| Lost if we stop at gate 1 and hand back the mobilization unspent | 25200 | So do not commit the \$140,000 before gate 1 |   |   |

… (8 more sheets in the original file: Backed plan, Assumptions, Data\_Loop, Data\_Mounts, Data\_Revenue, Data\_Bearings, Data\_Teardown, Data\_Trains)

## SWT-RP-2026-07\_review\_memo.docx

[Open the file](output/SWT-RP-2026-07_review_memo.docx) · Word document, 164 KB

**MEMO**

**To:** Virginia Brown, Director of Research **From:** Lori Yang **Date:** October 21, 2026

**Subject:** Acoustic bearing project: should we fund it and sign the Blacklick & Somerset letter?

#### Recommendation: not as written. Yes to a smaller version that starts now.

The idea is good. The microphones do hear bad bearings, and the work so far is worth building on. But this plan cannot do what the railroad’s letter promises by September 30, 2027. If we sign the letter as drafted and miss, we are out about **\$352,000** (our \$212,000 plus a \$140,000 refund) and must also remove the equipment at our own cost.

##### Why not as written

- **It would stop trains far too often.** The letter allows 3 false stops in every 100 trains. July’s recordings point to between 91 and 212, or roughly one or two on every train. Damaged wheels sound like bad bearings to the system, and a second listening site hears the same damaged wheel again.

- **It has not been shown to find 9 bad bearings in 10.** The 94 percent in the proposal comes mostly from bearings the system had already heard in training. On the eight it had never heard, it alarmed 67 percent of the time and largely missed three.

- **There is no time left to prove it.** The masts take 18 weeks, not 9. The railroad has no track-protection crew from December through March, then can cover one site at a time. Both sites would be running about June 28, not April 5. That leaves about four weeks of usable trial and about five bearings checked, where the proof needs at least 29 bad bearings.

The cabinet processor, which you will hear about in the room, is **not** a reason to say no. It is fast enough.

##### What I would back

**A Monday morning watch list instead of train stops.** Each week we tell the railroad which of its own cars most likely carry a bad bearing. It pulls the worst ones with its normal wheel work, and the wheel shop opens them and tells us if we were right. This is what Debra Willis says she is missing. We can do it with the two trailers we already own: no masts and no track crew. In July, the 12 highest-scoring bearings out of 960 included both of the ones the shop has since condemned.

##### What I ask the committee to decide on Thursday

| **Decision**                                                                                                                          | **Amount**     | **When**                     |
|---------------------------------------------------------------------------------------------------------------------------------------|----------------|------------------------------|
| Approve stage 1: a blind test on bad bearings the system has never heard, and trailers in place                                       | \$25,200       | Now, to January 29           |
| Approve stage 2, only if stage 1 passes: five months of live lists, then a report                                                     | \$32,000       | From February 1              |
| Do not order masts or new equipment yet                                                                                               | \$154,800 held | Decide next fall, on results |
| Authorize Svetlana to sign an **amended** letter only. If the railroad cannot agree to the changes by October 30, do not sign draft 2 | –              | By October 30                |

**What could still go wrong:** the watch list rests on one month of data. The stage 1 test is there to catch it early, while the most we can lose is \$25,200, as long as we do not spend the railroad’s \$140,000 first. One thing cannot wait: the bad bearings for that test go to scrap before Christmas, and the test track closes for winter on December 1.

*The rest is for Virginia, Josiah and Pedro. Every figure is in the workbook; sheet names are in brackets.*

#### 1. What is sound

Table 1 of the proposal reproduces exactly from the pilot file. The traffic figures (2.8 trains a day, 75 cars), the 1 percent defect rate, the sample-size arithmetic and the \$212,000 budget are all correct. Splitting the test by car was the right instinct. Quemahoning opening both bearings of every wheelset is a real advantage. The line in section 7 about the two trailers is the most useful one in the document, because it is what makes a version of this possible. \[Claims checked\]

#### 2. Detection: 67 percent on bearings it had not heard, not 94

No car is in both the training and test sets. The wheelsets are. They were moved between cars between sessions, so a bad bearing heard under LHLX 4401 to 4408 in one session came back as a “test” bearing under 4409 to 4412 in another. I joined the mounting sheets to the pilot file by serial number. Of the 28 bad wheelsets in the test set, 20 had been in training: 794 alarms in 800 readings (99 percent). Eight had not: **107 in 160 (66.9 percent)**. \[Detection\]

Eight wheelsets are too few to fix the true rate; the 95 percent range is about 33 to 100. But if the system really caught 90 percent, we would see three or more mostly missed only about 4 times in 100. Two points in its favor: seven of the eight alarmed at both trailers at least once in ten laps, and all eight had an average score well above any healthy bearing on the loop. All of this was at 9 to 26 mph. The letter asks for 25 to 40.

(picture)

Figure 1. Left: three of eight new bad wheelsets were mostly missed. Right: ranking July’s bearings by average score puts both known bad ones in the top 12.

#### 3. False stops: 91 to 212 per 100 trains, not 2

Section 3.3 multiplies 0.58 percent by itself, which is right only if the two sites make unrelated mistakes. They do not. In July that math predicts 0.2 double alarms; there were **24**, all from ten bearings. If the first trailer alarmed, the second did too 71 percent of the time. The proposal lists wheel flats as a risk of missed defects. The data show the opposite effect. At 2.8 trains a day that is roughly three to six false stops a day, against nine hot-box stops in all of last year. Even if each offender stopped one train once and was pulled at once, the rate would be 4 to 11 per 100. \[False stops\]

Quemahoning has since opened four of the ten. Three had sound bearings and damaged wheels: shelling (BLSR 2254), flats (2081) and tread build-up (2545). The fourth, **BLSR 2147 axle 4 left, was condemned. The system was right and our “healthy” label was wrong.** The low figure of 91 counts only the three known to be sound; 212 counts all but 2147. Raising the threshold does not help: getting under 3 per 100 needs a score near 0.92, where it catches about 4 percent of new bad bearings. BLSR 2043 axle 1 left was pulled 18 days after its last July reading and also condemned. It never alarmed in 12 readings, but its average stood out from the healthy ones. That is why I prefer an average over several trips to a single-trip alarm.

#### 4. The processor: Wayne is right about the number, not the conclusion

Section 3.4 is wrong. The bench report gives 110 ms a bearing at room temperature and 144 ms in a 55 °C cabinet, against 0.08 ms claimed. That is off by more than a thousand, as Wayne says. But the letter allows five minutes. At 144 ms, his 100-car train takes 1.9 minutes and the longest train last quarter (112 cars) takes 2.2. Trains are never closer than 3.5 hours, so nothing queues. One 15-watt module does it, inside the 60 watts to spare. No server card is needed, and a Monday list makes the question moot. \[Processor\]

#### 5. Schedule and proof

| **Item**                          | **Work plan rev 3**                         | **What the folder supports**                                                                                          |
|-----------------------------------|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
| **Mast delivery**                 | 9 weeks, February 19                        | 18 weeks, April 23. The quote also expires November 20, before the December 18 order                                  |
| **Installation**                  | Both sites at once, February 22 to March 12 | No flagging until April 1, then one site at a time: April 26 to June 6                                                |
| **Both sites live**               | April 5                                     | **June 28.** With masts on time, June 3                                                                               |
| **Shop turnaround**               | 2 weeks                                     | Median 48 days; one in ten takes more than 67                                                                         |
| **Usable trial**                  | 21 weeks                                    | **About 4 weeks, 5 wheelsets**; at best 7 weeks, 10 wheelsets                                                         |
| **Pedro, January 18 to March 12** | 100% and 80% on two tasks                   | 180 percent booked, with no backup. Wayne is at 120 percent of his time against 60 available, February 22 to March 12 |
| **Report**                        | September 29                                | State money needs an **accepted** report by September 30. That gives Debra one day                                    |

Even a full 21 weeks would not prove 90 percent. The “4,800 defective passes” are the same few bearings going by again and again, and the test counts bearings. Worse, section 5.3 opens only the bearings that alarm. A missed bearing stays in service and is never counted, so reported detection would come out near 100 percent whatever the truth. The fair sample is ordinary wheel work, which turns up about 0.8 bad bearings a month including hot-box pulls. Reaching 29 that way takes about three years. \[Schedule, Staffing, Proof\]

#### 6. The version I would back

[TABLE]

Why I think it can work: of the 12 bearings over the cutoff in July, the shop has opened five, and two were bad. In ordinary wheel work the figure is 1 wheelset in 44. Two of five is encouraging, not proof; the true figure could be anywhere from 5 to 85 percent. I also chose the cutoff after seeing the data, so the blind test matters. If the system truly finds 9 in 10, it passes the blind test 92 percent of the time. Dropping the cabinet software and dispatch alert clears Pedro’s overload and frees him to teach the model what a damaged wheel sounds like. \[Watch list, Backed plan\]

The letter’s pass mark of 1 in 10 is set low on purpose. If the true rate is only 1 in 5, we still meet it 93 percent of the time with 27 wheelsets opened, and it is still four times what wheel work finds now. One in 4 is our own bar for buying masts, and it belongs in our plan, not the contract. \[Proof\]

#### 7. What to change in the letter, and why

| **Clause**                                      | **Problem**                                                     | **Change**                                                                          | **Needed to sign?** |
|-------------------------------------------------|-----------------------------------------------------------------|-------------------------------------------------------------------------------------|---------------------|
| **2.1 Two permanent masts**                     | Cannot be running before late June                              | Trailers for the demonstration; masts later by written agreement                    | Yes                 |
| **2.2 Stop the train on an alert**              | One or two false stops on every train                           | Monday list; no train stops                                                         | Yes                 |
| **3.1 Title passes to the railroad**            | “System” could be read to cover our trailers and software       | Those stay ours                                                                     | Should have         |
| **4.1 90 percent at 95 percent confidence**     | Needs at least 29 known-bad bearings, and misses are never seen | At least 1 in 10 listed wheelsets has a bad bearing; blind test and misses reported | Yes                 |
| **4.2 Three false stops per 100**               | We would exceed it 30 to 70 times over                          | Drops out with train stops                                                          | Yes                 |
| **4.3 Alert in five minutes**                   | None. We can meet it                                            | Drops out                                                                           | No                  |
| **5.1 Report by September 30**                  | Debra’s state money lapses unless she has already accepted it   | Report by September 10, then 10 business days to accept                             | Should have         |
| **6.2 Full refund and removal if not accepted** | We carry every delay, including the crew’s and the shop’s       | Refund only if we deliver no report                                                 | Yes                 |
| **7.2 Only alerted wheelsets opened for us**    | We never learn what we missed                                   | Findings on every BLSR wheelset opened                                              | Should have         |
| **1, 6.1, 7.1, 8, 9**                           | Fine as drafted                                                 | None                                                                                | –                   |

Clause 9.1 allows later amendments, but sections 4 to 7 bind us on signature. Fix them first.

#### 8. Assumptions and open points

- **Price.** My wording leaves the \$450,000 alone, but by September Debra would have a list and a report, not masts. She may fairly ask for less. That is for you and Karen to decide before you send it.

- **Mobilization money.** Do not commit the \$140,000 before gate 1. If gate 1 fails we can return it and stop.

- **Backlog.** Scaled to 588 hoppers, the first list could hold about 59 suspects against six pulls a month, so order matters.

- **Costs I estimated.** Stage 1 is the \$9,200 loop budget plus \$16,000, my one-third share of the engineering line. Trailer moves and scrap value are not priced; I assume they fit.

- **To confirm this week:** loop and hopper availability in November (Josiah); trailer spots more than 25 feet from the track (Wayne); with counsel, what we owe the railroad once a list names a suspect bearing still in service (Karen). Full list in the workbook. \[Assumptions\]

#### 9. Wording for Debra Willis, ready to paste

Settle the price question in section 8 before sending.

> **Subject: Letter of intent draft 2: changes we need before the 30th**
>
> Debra,
>
> Before signing we went back through the July recordings and Rosa’s teardown log. Two things in draft 2 would not work for either of us. The alarms as written would stop your trains far more often than 3 times in 100, often for a damaged wheel and not a bearing. And 90 percent detection cannot be proven by September 30, 2027: with your flagging dates and the current mast quote, both sites would not be running until late June.
>
> You told Karen that what you don’t have is which of your own cars is carrying a bad bearing. We can start on that this winter with trailers we already have, no flagging and no stopped trains. Would you ask your counsel to make these changes?
>
> **2.1** Replace with: “The Supplier will operate one acoustic trailer near Windber, MP 4.2, and one near Hooversville, MP 17.8, clear of the track, for the demonstration. Permanent masts will be installed only by later written amendment.”
>
> **2.2** Replace with: “By 7:00 a.m. each Monday from February 1, 2027, the Supplier will send the Chief Mechanical Officer a ranked list of the Railroad-owned cars most likely to have a condemnable bearing, by car, axle and side. The System will not be used to stop trains.”
>
> **3.1** Add: “Title to the trailers, software, models and recordings stays with the Supplier.”
>
> **4** Replace the whole section with: “4.1 At least 1 in 10 of the listed wheelsets torn down in time for the report shall have a condemnable bearing. If fewer than 20 are torn down, the result will be reported without a pass mark. 4.2 The report will also state the result of a blind test at Rosedale on condemned wheelsets, and which condemnable bearings found in all Railroad wheel work were and were not on the list. These are reported, not pass or fail. 4.3 Condition is established only by teardown at Quemahoning Wheel & Bearing, Inc. This section is the accepted method of demonstration.”
>
> **5.1** Replace with: “The Supplier shall deliver the demonstration report by September 10, 2027. Within 10 business days the Railroad will accept it if it meets section 4, or say in writing what is missing.”
>
> **6.2** Replace with: “The Supplier will refund the mobilization payment only if it has not delivered the report by September 30, 2027. If the report is delivered but 4.1 is not met, the acceptance payment is not due and neither party owes the other anything further. No refund is due for delay caused by access, wheelset removal or the teardown shop.”
>
> **7.2** Replace with: “The Railroad will remove up to six listed wheelsets a month, in list order, and have Quemahoning tear down both bearings. Quemahoning will give the Supplier its findings on every Railroad wheelset it tears down, for any reason. Cars not owned by the Railroad are excluded.”
>
> The rest can stand. For context, normal wheel work finds a bad bearing in about 1 wheelset in 44, so 1 in 10 is a real improvement, and we are aiming higher.
>
> Two requests outside the letter. Could you pull these wheelsets in November: **BLSR 2200 axle 1, 2122 axle 4, 2224 axle 4, 2441 axle 3, 2498 axle 4 and 2591 axle 1**? They alarmed at both trailers in July and nobody has opened them. And could you confirm that the state will accept a report on this scope?
>
> Virginia
