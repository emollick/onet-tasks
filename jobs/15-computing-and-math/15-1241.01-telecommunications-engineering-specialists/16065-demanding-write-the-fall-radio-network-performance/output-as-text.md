# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Radio\_Network\_Data\_Sep-Nov\_2026.xlsx

[Open the file](output/Radio_Network_Data_Sep-Nov_2026.xlsx) · Excel workbook, 813 KB

**Sheet: ReadMe**

| Radio network report, fall 2026: the numbers behind it |   |
|---|---|
| The sheets |   |
| Summary | Headline figures, all linked |
| Inputs | Dates, agreement terms, targets, holidays, and the summer figures. Shaded cells are typed in |
| Activity | Calls and talk time by site and month |
| BusyHour | Busy hour, share of calls that waited, channel loading |
| DPT\_Capacity | Dames Point day by day, and the model of each fix |
| Outages | Every outage, with its cause, the clause and the minutes counted |
| Credits | Availability, credits, claim deadline, and what is left if CPRM disputes an item |
| CPRM\_Compare | CPRM outage list against ours, line by line |
| MW\_Levels | Signal strength on both links, by day |
| Talkgroups | Calls by talkgroup and site |
| Open\_Alarms | Alarms never cleared |
| Data\_SiteHour | SITE-HOUR export with the CHANNEL-HOUR voice-channel totals added beside it |
| Data\_SES | One-second error records, with the rule for unavailable time worked through |
| To do the winter report |   |
| 1 | Copy this workbook. On Inputs, set the quarter dates, the clock change (none in winter: type the quarter end date, set both offsets to -5 and extra hours to 0) and the previous quarter figures. Its busy-hour shares go in the "Summer 2026" block, along with the number of days. |
| 2 | Paste the new SITE-HOUR export over Data\_SiteHour columns A to H. From the CHANNEL-HOUR export take rows with role TCH only, total voice\_s and occ\_s for each site and hour, count the rows, and paste into I to K. Copy formulas L to P down to the last row. Clear any old rows left underneath, and … |
| 3 | Paste the one-second records into Data\_SES columns A to E, sorted by path, receiving site and start. Copy F to J down. Number the outages in column K: runs on one link that overlap in either direction get the same number. |
| 4 | On Outages, list the outage numbers, then decide the cause and clause for each. This is the judgment step. Check signal level on both ends (MW\_Levels), alarms at the same moment, the notice date, and the day and hour of the work. |
| 5 | On DPT\_Capacity, retype the list of weekdays. On Talkgroups, paste the three monthly sheets one under another. On Credits, set any failed repeater and its dates. Relabel the month names on Summary and BusyHour. |
| Things that will trip you up |   |
| Time zones | TrunkManager exports are in UTC. The PathView exports are in local time. The summer report printed UTC hours as if they were local; its percentages are right. |
| Clock change | On November 1 the PathView log shows 1:00 to 2:00 AM twice. A clear time earlier than its raise time that night is a real outage. The records carry no zone marker; the order of record numbers settles it. |
| Calls | Requests are counted at every site a call uses. The Calls column in the talkgroup export counts each call once. |
| Missing rows | CHANNEL-HOUR leaves out channels with no activity. Two Dames Point channels vanish after October 13, which is how the failed repeater shows up. The configuration export still says "enabled". |
| Acknowledged | An acknowledged alarm is not a cleared one. Look for CLEAR. |
| Assumptions |   |
| Repeater due date | Counted from the end of the second Business Day after the alarm, October 15. A stricter reading gives one more late day and the same credit, since the 10% maximum is passed either way. |
| Drayage share | The talkgroup export is monthly, so the drayage group is taken to have the same share of the Dames Point busy hour as of the month (November, occupied hours). |
| Holidays | Left in the weekday averages, to match summer. Taking them out raises the November Dames Point figure from 11.2% to 11.8% and changes no conclusion. |
| After November 30 | No exports cover December. Whether the repeater has since been fixed is not known from this data. |

**Sheet: Summary**

| Fall 2026 at a glance |   |   |   |   |
|---|---|---|---|---|
| September 1 to November 30, 2026. Every figure here is a formula pointing at the sheet that works it out. |   |   |   |   |
|   | Talleyrand | Dames Point | Blount Island | Total |
| Calls, counted at each site | 304727 | 586647 | 296361 | 1187735 |
| Change per day on summer | 0.012 | 0.0462 | -0.0024 | 0.0249 |
| Calls, each counted once |   |   |   | 907099 |
| Talk time, hours | 826.122 | 1572.41 | 777.537 | 3176.07 |
| Busy hour starts (local) | 10 | 14 | 8 |   |
| Share waiting in busy hour, September | 0.0064 | 0.0078 | 0.0072 |   |
| Share waiting in busy hour, October | 0.0071 | 0.068 | 0.0054 |   |
| Share waiting in busy hour, November | 0.0105 | 0.1118 | 0.0043 |   |
| Queueing target (2%) | Met | Missed 2 of 3 months | Met |   |
| Availability, agreement basis (99.95% required) |   | 0.9994 | 0.9984 |   |
| Counted downtime, minutes |   | 84.2167 | 211.35 |   |
| Cut off from Talleyrand, all causes, minutes |   | 195.767 | 322.9 |   |
| Availability credit |   | 2220 | 4440 | 6660 |
| Repeater credit |   | 4440 |   | 4440 |
| Total to claim |   |   |   | 11100 |
| Claim in writing by |   |   |   | 2026-12-15 |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Shaded cells are typed in. Change them for the next quarter; everything else follows. |   |   |   |   |
| Item | Value |   |   | Where it comes from |
| Quarter starts (local date) | 2026-09-01 |   |   | Agreement 2.1 |
| Quarter ends (local date) | 2026-11-30 |   |   | Agreement 2.1 |
| UTC offset at start of quarter, hours | -4 |   |   | Eastern Daylight Time |
| Clock change, as UTC date and time | 2026-11-01 06:00 |   |   | 2:00 AM EDT, Nov 1. For winter, type the quarter end date |
| UTC offset after the clock change, hours | -5 |   |   | Eastern Standard Time |
| Extra hours in quarter from clock change | 1 |   |   | +1 in fall, 0 in winter and summer, -1 in spring |
| Our queueing target, busy hour, any month | 0.02 |   |   | Summer report |
| Agreement availability level | 0.9995 |   |   | Agreement 4.1 |
| Monthly Fee | 14800 |   |   | Agreement 2.5 |
| Repeater restoration time, Business Days | 2 |   |   | Agreement 4.3 |
| Repeater credit per late Business Day | 0.01 |   |   | Agreement 6.2 |
| Repeater credit maximum | 0.1 |   |   | Agreement 6.2 |
| Maximum total credit per quarter | 0.4 |   |   | Agreement 6.3 |
| Days to claim after quarter end | 15 |   |   | Agreement 6.4 |
| Planned-work window closes, Sunday | 04:00 |   |   | Agreement 5.1(a) |
| MW01 commissioned receive level, dBm | -40 |   |   | Exhibit B-2 (both ends) |
| MW02 commissioned receive level, dBm | -38 |   |   | Exhibit B-2 (both ends) |
| Receiver threshold, dBm | -69 |   |   | Exhibit B-2 |
| Weather exclusion tolerance, dB | 3 |   |   | Agreement 5.1(b) |
| Credit scale, Agreement 6.1 |   |   |   |   |
| Availability at or above | Credit, share of Quarterly Fee |   |   |   |
| 0 | 0.2 |   |   |   |
| 0.998 | 0.1 |   |   |   |
| 0.999 | 0.05 |   |   |   |
| 0.9995 | 0 |   |   |   |
| Federal holidays (not Business Days) |   |   |   |   |
| 2026-09-07 | Labor Day |   |   |   |
| 2026-10-12 | Columbus Day |   |   |   |
| 2026-11-11 | Veterans Day |   |   |   |
| 2026-11-26 | Thanksgiving Day |   |   |   |
| 2026-12-25 | Christmas Day |   |   |   |
| 2027-01-01 | New Year's Day |   |   |   |
| 2027-01-18 | Martin Luther King Jr. Day |   |   |   |
| 2027-02-15 | Washington's Birthday |   |   |   |
| Summer 2026, from the June-August report |   |   |   |   |
| Measure | Talleyrand | Dames Point | Blount Island | Note |
| June calls | 102349 | 189268 | 99878 | Counted at each site |
| July calls | 101060 | 188044 | 100078 |   |
| August calls | 101018 | 189571 | 100378 |   |
| Airtime, hours | 824.1 | 1520.4 | 787.6 | Talk time, voice channels |
| June share waiting, busy hour | 0.007 | 0.008 | 0.008 | Published to one decimal |
| July share waiting, busy hour | 0.006 | 0.008 | 0.007 |   |
| August share waiting, busy hour | 0.008 | 0.009 | 0.01 |   |
| Busy hour as printed (these are UTC hours) | 14:00-15:00 | 18:00-19:00 | 12:00-13:00 | Local time is four hours earlier: 10 AM, 2 PM, 8 AM |
| Days in summer quarter | 92 |   |   |   |

**Sheet: Activity**

| How busy the system was |   |   |   |   |   |
|---|---|---|---|---|---|
| Calls are counted at each site they use, as in the summer report. One all-sites call counts three times here. |   |   |   |   |   |
|   | TAL | DPT | BIY |   |   |
| Measure | Talleyrand | Dames Point | Blount Island | Total | Note |
| June calls | 102349 | 189268 | 99878 | 391495 | Summer report |
| July calls | 101060 | 188044 | 100078 | 389182 |   |
| August calls | 101018 | 189571 | 100378 | 390967 |   |
| Summer calls | 304427 | 566883 | 300334 | 1171644 |   |
| 2026-09-01 | 100725 | 188498 | 97422 | 386645 | SITE-HOUR export, requests column |
| 2026-10-01 | 106171 | 203425 | 104125 | 413721 |   |
| 2026-11-01 | 97831 | 194724 | 94814 | 387369 |   |
| This quarter, calls | 304727 | 586647 | 296361 | 1187735 |   |
| Change on summer | 0.001 | 0.0349 | -0.0132 | 0.0137 |   |
| Calls per day, summer | 3308.99 | 6161.77 | 3264.5 | 12735.3 | 92 days |
| Calls per day, this quarter | 3348.65 | 6446.67 | 3256.71 | 13052 | 91 days |
| Change per day | 0.012 | 0.0462 | -0.0024 | 0.0249 | Fairer comparison: fall is a day shorter |
| Talk time, hours, summer | 824.1 | 1520.4 | 787.6 | 3132.1 | voice\_s, voice channels only |
| Talk time, hours, this quarter | 826.122 | 1572.41 | 777.537 | 3176.07 | CHANNEL-HOUR export |
| Change | 0.0025 | 0.0342 | -0.0128 | 0.014 |   |
| Channel time held, hours | 1164.71 | 2224.23 | 1106.82 | 4495.76 | occ\_s: talk time plus the 3-4 s hold after it |
| Each call counted once |   |   |   |   |   |
| Month | Calls |   |   |   | Note |
| 2026-09-01 | 294939 |   |   |   | Talkgroup export, Calls column |
| 2026-10-01 | 316034 |   |   |   |   |
| 2026-11-01 | 296126 |   |   |   |   |
| Quarter | 907099 |   |   |   | No summer figure was published on this basis |
| Check: site grants less SITE-HOUR requests | 0 |   |   |   | Should be 0 |

**Sheet: BusyHour**

| Busy hour and queueing |   |   |   |   |   |
|---|---|---|---|---|---|
| Busy hour: the local hour of the day with the most weekday requests over the quarter. Monday to Friday, holidays left in, as in summer. |   |   |   |   |   |
|   | TAL | DPT | BIY |   |   |
| Share of requests that waited, busy hour | Talleyrand | Dames Point | Blount Island |   |   |
| Busy hour starts (local) | 10 | 14 | 8 |   |   |
| June | 0.007 | 0.008 | 0.008 |   |   |
| July | 0.006 | 0.008 | 0.007 |   |   |
| August | 0.008 | 0.009 | 0.01 |   |   |
| 2026-09-01 | 0.0064 | 0.0078 | 0.0072 |   |   |
| 2026-10-01 | 0.0071 | 0.068 | 0.0054 |   |   |
| 2026-11-01 | 0.0105 | 0.1118 | 0.0043 |   |   |
| Months over target this quarter | 0 | 2 | 0 |   |   |
| Voice-channel loading in the busy hour (channel time held / channel time available) |   |   |   |   |   |
| Month | Talleyrand | Dames Point | Blount Island | DPT channels, average | DPT traffic, channels busy on average |
| 2026-09-01 | 0.2268 | 0.3179 | 0.2237 | 7 | 2.2252 |
| 2026-10-01 | 0.2352 | 0.4136 | 0.2313 | 5.7273 | 2.3688 |
| 2026-11-01 | 0.2324 | 0.4735 | 0.2156 | 5 | 2.3673 |
| August, from CPRM section 4 |   | 0.33 |   | 7 | 2.31 |
| CPRM is right that loading per channel rose from 33% to 47%. The traffic (last column) barely moved. The number of channels fell from 7 to 5. |   |   |   |   |   |
| The hour profile below is in local time. The exports are in UTC; the summer report printed the UTC hours without saying so. |   |   |   |   |   |
| Weekday requests by local hour, whole quarter |   |   |   |   |   |
| Local hour | Talleyrand | Dames Point | Blount Island | DPT waited, % |   |
| 0 | 3750 | 6199 | 3540 | 0 |   |
| 1 | 3348 | 5564 | 3129 | 0 |   |
| 2 | 3241 | 5261 | 3095 | 0 |   |
| 3 | 3303 | 5211 | 3250 | 0 |   |
| 4 | 4359 | 6997 | 4562 | 0.0003 |   |
| 5 | 7042 | 11468 | 7831 | 0.0002 |   |
| 6 | 13049 | 22394 | 14846 | 0.0075 |   |
| 7 | 17081 | 31225 | 17947 | 0.0261 |   |
| 8 | 18980 | 35494 | 19532 | 0.0411 |   |
| 9 | 19457 | 36407 | 18904 | 0.0484 |   |
| 10 | 19717 | 36960 | 18100 | 0.056 |   |
| 11 | 18776 | 35983 | 17134 | 0.0475 |   |
| 12 | 15124 | 29242 | 14102 | 0.0204 |   |
| 13 | 18237 | 36440 | 17045 | 0.0474 |   |
| 14 | 19294 | 39638 | 17755 | 0.0629 |   |
| 15 | 17284 | 35293 | 15924 | 0.0448 |   |
| 16 | 14076 | 28317 | 12544 | 0.0206 |   |
| 17 | 10840 | 21558 | 9233 | 0.0066 |   |
| 18 | 8861 | 17361 | 7635 | 0.0022 |   |
| 19 | 8625 | 17604 | 7301 | 0.0027 |   |
| 20 | 8354 | 17051 | 7105 | 0.0027 |   |
| 21 | 6906 | 13849 | 5890 | 0.0013 |   |
| 22 | 5429 | 9954 | 4841 | 0.0001 |   |
| 23 | 4472 | 7487 | 4041 | 0 |   |

**Sheet: DPT\_Capacity**

| Dames Point: busy hour by day, and what each fix would do |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Model: Erlang C, the standard formula for calls that wait in line. Each weekday busy hour is worked out separately, then weighted by requests. |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenarios |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | As it ran | Failed repeater fixed | Fixed, drayage group off | Not fixed, 2 new repeaters | Fixed, 2 new repeaters | Fixed: growth to reach 2% | Fixed, drayage off: growth to reach 2% |   |
| Voice channels |   |   |   |   | day by day | 7 | 7 | 9 | 11 | 7 | 7 |   |
| Drayage group taken off (1=yes) |   |   |   |   | 0 | 0 | 1 | 0 | 0 | 0 | 1 |   |
| Extra traffic |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0.069 | 0.159 |   |
| Load factor |   |   |   |   | 1 | 1 | 0.9222 | 1 | 1 | 1.069 | 1.0688 |   |
| November, modelled share waiting |   |   |   |   | 0.1222 | 0.0143 | 0.0095 | 0.0011 | 0.0001 | 0.02 | 0.02 |   |
| November, measured |   |   |   |   | 0.1118 |   |   |   |   |   |   |   |
| The model reads slightly high (compare F10 with F11), so the scenario figures err on the cautious side. The extra-traffic figures in K8 and L8 were found by trial: they bring row 10 to 2.0%. Change any shaded cell to test another case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Before and after the repeater failed |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Weekdays | Requests per busy hour | Share waited | Channels busy on average | Voice channels | Modelled share |   |   |   |   |   |   |
| Sep 1 - Oct 12 | 30 | 596.233 | 0.0084 | 2.2667 | 7 | 0.0106 |   |   |   |   |   |   |
| Oct 1 - Oct 12 | 8 | 626 | 0.0102 | 2.381 | 7 | 0.0122 |   |   |   |   |   |   |
| Oct 13 - Nov 30 | 35 | 621.457 | 0.1076 | 2.3651 | 5 | 0.1168 |   |   |   |   |   |   |
| Weekday | Requests | Waited | Voice channels working | Channels busy on average | As it ran | Failed repeater fixed | Fixed, drayage off | Not fixed, 2 new | Fixed, 2 new | Growth test | Growth test, drayage off | Measured share |
| 2026-09-01 | 611 | 2 | 7 | 2.1911 | 0.0078 | 0.0078 | 0.0051 | 0.0005 | 0 | 0.0111 | 0.0111 | 0.0033 |
| 2026-09-02 | 574 | 3 | 7 | 2.2414 | 0.0088 | 0.0088 | 0.0057 | 0.0006 | 0 | 0.0124 | 0.0124 | 0.0052 |
| 2026-09-03 | 603 | 2 | 7 | 2.3206 | 0.0106 | 0.0106 | 0.0069 | 0.0007 | 0 | 0.0148 | 0.0148 | 0.0033 |
| 2026-09-04 | 635 | 2 | 7 | 2.3594 | 0.0115 | 0.0115 | 0.0075 | 0.0008 | 0 | 0.0161 | 0.0161 | 0.0031 |
| 2026-09-07 | 208 | 0 | 7 | 0.7894 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-08 | 588 | 2 | 7 | 2.2706 | 0.0094 | 0.0094 | 0.0062 | 0.0006 | 0 | 0.0133 | 0.0133 | 0.0034 |
| 2026-09-09 | 628 | 8 | 7 | 2.4086 | 0.0128 | 0.0128 | 0.0084 | 0.0009 | 0 | 0.0179 | 0.0179 | 0.0127 |
| 2026-09-10 | 614 | 6 | 7 | 2.3908 | 0.0123 | 0.0123 | 0.0081 | 0.0009 | 0 | 0.0173 | 0.0172 | 0.0098 |
| 2026-09-11 | 571 | 5 | 7 | 2.2081 | 0.0081 | 0.0081 | 0.0053 | 0.0005 | 0 | 0.0115 | 0.0115 | 0.0088 |
| 2026-09-14 | 596 | 4 | 7 | 2.2381 | 0.0087 | 0.0087 | 0.0057 | 0.0006 | 0 | 0.0124 | 0.0123 | 0.0067 |
| 2026-09-15 | 593 | 3 | 7 | 2.2036 | 0.0081 | 0.0081 | 0.0052 | 0.0005 | 0 | 0.0114 | 0.0114 | 0.0051 |
| 2026-09-16 | 606 | 3 | 7 | 2.3419 | 0.0111 | 0.0111 | 0.0073 | 0.0008 | 0 | 0.0156 | 0.0155 | 0.005 |
| 2026-09-17 | 629 | 6 | 7 | 2.4331 | 0.0135 | 0.0135 | 0.0089 | 0.001 | 0 | 0.0188 | 0.0188 | 0.0095 |
| 2026-09-18 | 595 | 9 | 7 | 2.1489 | 0.0071 | 0.0071 | 0.0046 | 0.0004 | 0 | 0.01 | 0.01 | 0.0151 |
| 2026-09-21 | 535 | 1 | 7 | 2.145 | 0.007 | 0.007 | 0.0045 | 0.0004 | 0 | 0.0099 | 0.0099 | 0.0019 |
| 2026-09-22 | 623 | 7 | 7 | 2.3756 | 0.0119 | 0.0119 | 0.0078 | 0.0008 | 0 | 0.0167 | 0.0167 | 0.0112 |
| 2026-09-23 | 606 | 2 | 7 | 2.3044 | 0.0102 | 0.0102 | 0.0067 | 0.0007 | 0 | 0.0143 | 0.0143 | 0.0033 |
| 2026-09-24 | 625 | 0 | 7 | 2.3381 | 0.011 | 0.011 | 0.0072 | 0.0008 | 0 | 0.0154 | 0.0154 | 0 |
| 2026-09-25 | 608 | 11 | 7 | 2.3261 | 0.0107 | 0.0107 | 0.007 | 0.0007 | 0 | 0.015 | 0.015 | 0.0181 |
| 2026-09-28 | 616 | 11 | 7 | 2.2947 | 0.01 | 0.01 | 0.0065 | 0.0007 | 0 | 0.014 | 0.014 | 0.0179 |
| 2026-09-29 | 595 | 4 | 7 | 2.2328 | 0.0086 | 0.0086 | 0.0056 | 0.0005 | 0 | 0.0122 | 0.0122 | 0.0067 |
| 2026-09-30 | 620 | 9 | 7 | 2.3922 | 0.0123 | 0.0123 | 0.0081 | 0.0009 | 0 | 0.0173 | 0.0173 | 0.0145 |
| 2026-10-01 | 630 | 6 | 7 | 2.3911 | 0.0123 | 0.0123 | 0.0081 | 0.0009 | 0 | 0.0173 | 0.0173 | 0.0095 |
| 2026-10-02 | 614 | 18 | 7 | 2.4128 | 0.0129 | 0.0129 | 0.0085 | 0.0009 | 0 | 0.0181 | 0.0181 | 0.0293 |
| 2026-10-05 | 624 | 3 | 7 | 2.3317 | 0.0108 | 0.0108 | 0.0071 | 0.0007 | 0 | 0.0152 | 0.0152 | 0.0048 |
| 2026-10-06 | 595 | 0 | 7 | 2.3417 | 0.0111 | 0.0111 | 0.0072 | 0.0008 | 0 | 0.0155 | 0.0155 | 0 |
| 2026-10-07 | 677 | 4 | 7 | 2.5247 | 0.0162 | 0.0162 | 0.0107 | 0.0013 | 0.0001 | 0.0226 | 0.0226 | 0.0059 |
| 2026-10-08 | 622 | 2 | 7 | 2.3131 | 0.0104 | 0.0104 | 0.0068 | 0.0007 | 0 | 0.0146 | 0.0146 | 0.0032 |
| 2026-10-09 | 633 | 7 | 7 | 2.35 | 0.0113 | 0.0113 | 0.0074 | 0.0008 | 0 | 0.0158 | 0.0158 | 0.0111 |
| 2026-10-12 | 613 | 11 | 7 | 2.3828 | 0.0121 | 0.0121 | 0.0079 | 0.0009 | 0 | 0.017 | 0.017 | 0.0179 |
| 2026-10-13 | 644 | 58 | 5 | 2.3953 | 0.1127 | 0.0124 | 0.0082 | 0.0009 | 0 | 0.0174 | 0.0174 | 0.0901 |
| 2026-10-14 | 623 | 78 | 5 | 2.3336 | 0.1031 | 0.0109 | 0.0071 | 0.0007 | 0 | 0.0153 | 0.0153 | 0.1252 |
| 2026-10-15 | 607 | 63 | 5 | 2.2547 | 0.0915 | 0.0091 | 0.0059 | 0.0006 | 0 | 0.0128 | 0.0128 | 0.1038 |
| 2026-10-16 | 562 | 39 | 5 | 2.2281 | 0.0877 | 0.0085 | 0.0056 | 0.0005 | 0 | 0.0121 | 0.0121 | 0.0694 |
| 2026-10-19 | 631 | 93 | 5 | 2.5322 | 0.1361 | 0.0165 | 0.0109 | 0.0013 | 0.0001 | 0.0229 | 0.0229 | 0.1474 |
| 2026-10-20 | 609 | 60 | 5 | 2.2917 | 0.0968 | 0.0099 | 0.0065 | 0.0007 | 0 | 0.0139 | 0.0139 | 0.0985 |
| 2026-10-21 | 599 | 47 | 5 | 2.4667 | 0.1246 | 0.0144 | 0.0095 | 0.0011 | 0.0001 | 0.0202 | 0.0201 | 0.0785 |
| 2026-10-22 | 619 | 53 | 5 | 2.2914 | 0.0968 | 0.0099 | 0.0065 | 0.0007 | 0 | 0.0139 | 0.0139 | 0.0856 |
| 2026-10-23 | 597 | 46 | 5 | 2.2753 | 0.0944 | 0.0095 | 0.0062 | 0.0006 | 0 | 0.0134 | 0.0134 | 0.0771 |
| 2026-10-26 | 662 | 76 | 5 | 2.5306 | 0.1358 | 0.0164 | 0.0109 | 0.0013 | 0.0001 | 0.0229 | 0.0229 | 0.1148 |
| 2026-10-27 | 631 | 41 | 5 | 2.3678 | 0.1084 | 0.0117 | 0.0077 | 0.0008 | 0 | 0.0164 | 0.0164 | 0.065 |
| 2026-10-28 | 667 | 81 | 5 | 2.5028 | 0.1309 | 0.0155 | 0.0103 | 0.0012 | 0.0001 | 0.0217 | 0.0216 | 0.1214 |
| 2026-10-29 | 603 | 69 | 5 | 2.2989 | 0.0979 | 0.0101 | 0.0066 | 0.0007 | 0 | 0.0142 | 0.0141 | 0.1144 |

… (22 more rows in the original file)

**Sheet: Outages**

| Outage record from the one-second records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unavailable time per ITU-T G.826: starts with 10 severely errored seconds in a row, ends with 10 clean seconds in a row. Either direction down counts as down. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outage | Link | Start (local) | End | Seconds | Minutes | Cause | Evidence | CPRM ref | Clause that excludes it | Excluded seconds | Counted seconds | Hits Dames Point | Hits Blount Island | CPRM class |
| 01-01 | MW01 | 2026-09-03 15:55 | 2026-09-03 16:04 | 545 | 9.0833 | Rain | MW01 at normal strength before and after | O-01 | 5.1(b) | 545 | 0 | 1 | 1 | 5.1(b) |
| 01-02 | MW01 | 2026-09-09 17:22 | 2026-09-09 17:22 | 16 | 0.2667 | Rain, 16 seconds | Too short for the one-minute alarm poll | not listed | 5.1(b) | 16 | 0 | 1 | 1 | - |
| 01-03 | MW01 | 2026-09-14 16:36 | 2026-09-14 16:51 | 904 | 15.0667 | Rain | MW01 at normal strength before and after | O-02 | 5.1(b) | 904 | 0 | 1 | 1 | 5.1(b) |
| 01-04 | MW01 | 2026-09-14 17:04 | 2026-09-14 17:15 | 689 | 11.4833 | Rain, second cell | Same storm | O-03 | 5.1(b) | 689 | 0 | 1 | 1 | 5.1(b) |
| 01-05 | MW01 | 2026-09-22 15:06 | 2026-09-22 15:16 | 637 | 10.6167 | Rain | MW01 at normal strength before and after | O-04 | 5.1(b) | 637 | 0 | 1 | 1 | 5.1(b) |
| 01-06 | MW01 | 2026-09-27 03:04 | 2026-09-27 04:26 | 4964 | 82.7333 | Planned firmware upgrade, ran past the window | Notice CP-0916, Sep 16, 7 Business Days ahead. Only work before 4:00 AM Sunday is excluded | O-05 | 5.1(a) to 4:00 AM | 3350 | 1614 | 1 | 1 | 5.1(a) |
| 01-07 | MW01 | 2026-10-10 15:58 | 2026-10-10 16:07 | 552 | 9.2 | Rain, squall line | MW01 at normal strength before and after | O-06 | 5.1(b) | 552 | 0 | 1 | 1 | 5.1(b) |
| 01-08 | MW01 | 2026-10-13 10:12 | 2026-10-13 10:24 | 744 | 12.4 | UPS battery swap, Dames Point rack off | Notice CP-1012 sent 3:47 PM the day before (a federal holiday). Work done Tuesday 10 AM | O-07 | none | 0 | 744 | 1 | 1 | 5.1(a) |
| 01-09 | MW01 | 2026-10-28 13:11 | 2026-10-28 13:56 | 2695 | 44.9167 | Equipment fault, Dames Point outdoor unit | Only Talleyrand lost signal (-95 dBm). Dames Point kept receiving normally, as did MW02. Rain fades both directions. Cleared by remote reset | O-09 | none | 0 | 2695 | 1 | 1 | 5.1(b) |
| 02-01 | MW02 | 2026-10-13 10:12 | 2026-10-13 10:24 | 744 | 12.4 | UPS battery swap, Dames Point rack off | Same minutes as 01-08, so not added again for Blount Island | O-07 | none | 0 | 744 | 0 | 0 | 5.1(a) |
| 02-02 | MW02 | 2026-10-19 19:21 | 2026-10-19 19:22 | 65 | 1.0833 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-08 | none | 0 | 65 | 0 | 1 | 5.1(b) |
| 02-03 | MW02 | 2026-10-19 19:23 | 2026-10-19 19:40 | 1027 | 17.1167 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-08 | none | 0 | 1027 | 0 | 1 | 5.1(b) |
| 02-04 | MW02 | 2026-11-01 01:38 | 2026-11-01 02:21 | 2593 | 43.2167 | Blount Island site lost power | UPS OUTPUT OFF alarm, all three repeaters and MW02 down together. The log runs across the clock change: 1:38 AM EDT to 1:21 AM EST | O-10 | none | 0 | 2593 | 0 | 1 | no outage |
| 02-05 | MW02 | 2026-11-04 07:06 | 2026-11-04 07:07 | 26 | 0.4333 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-11 | none | 0 | 26 | 0 | 1 | 5.1(b) |
| 02-06 | MW02 | 2026-11-04 07:07 | 2026-11-04 07:24 | 1016 | 16.9333 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-11 | none | 0 | 1016 | 0 | 1 | 5.1(b) |
| 02-07 | MW02 | 2026-11-13 15:36 | 2026-11-13 15:52 | 944 | 15.7333 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-12 | none | 0 | 944 | 0 | 1 | 5.1(b) |
| 02-08 | MW02 | 2026-11-13 16:09 | 2026-11-13 16:11 | 131 | 2.1833 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-12 | none | 0 | 131 | 0 | 1 | 5.1(b) |
| 02-09 | MW02 | 2026-11-13 16:11 | 2026-11-13 16:20 | 527 | 8.7833 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-12 | none | 0 | 527 | 0 | 1 | 5.1(b) |
| 02-10 | MW02 | 2026-11-13 16:20 | 2026-11-13 16:24 | 207 | 3.45 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-12 | none | 0 | 207 | 0 | 1 | 5.1(b) |
| 02-11 | MW02 | 2026-11-21 02:53 | 2026-11-21 02:54 | 33 | 0.55 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-13 | none | 0 | 33 | 0 | 1 | 5.1(b) |
| 02-12 | MW02 | 2026-11-21 02:54 | 2026-11-21 03:08 | 847 | 14.1167 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-13 | none | 0 | 847 | 0 | 1 | 5.1(b) |
| 02-13 | MW02 | 2026-11-21 03:09 | 2026-11-21 03:12 | 212 | 3.5333 | Rain on a link already 15 dB weak | MW02 unfaded level about -53 dBm, commissioned -38 dBm. Outside the 3 dB condition | O-13 | none | 0 | 212 | 0 | 1 | 5.1(b) |
| Total |   |   |   |   |   |   |   |   |   |   |   | Dames Point | Blount Island |   |
| All time without wide-area service, minutes |   |   |   |   |   |   |   |   |   |   |   | 195.767 | 322.9 |   |
| Excluded, minutes |   |   |   |   |   |   |   |   |   |   |   | 111.55 | 111.55 |   |
| Counted downtime, minutes |   |   |   |   |   |   |   |   |   |   |   | 84.2167 | 211.35 |   |
| For 02-04 the End column shows elapsed time on the old clock: 2:21:27 AM EDT is 1:21:27 AM EST. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Credits**

| Availability against the agreement, and the credit due |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreement RMT-2024-118, Articles 4 to 6 |   |   |   |   |   |
| Availability | Dames Point | Blount Island |   |   |   |
| Total Time, minutes | 131100 | 131100 |   |   |   |
| Counted Downtime, minutes | 84.2167 | 211.35 |   |   |   |
| Allowed at 99.95%, minutes | 65.55 | 65.55 |   |   |   |
| Availability, agreement basis | 0.9994 | 0.9984 |   |   |   |
| CPRM summary says | 1 | 1 |   |   |   |
| All-causes availability (what users had) | 0.9985 | 0.9975 |   |   |   |
| Credit rate, 6.1 | 0.05 | 0.1 |   |   |   |
| Dames Point repeater R3 |   |   |   |   |   |
| Repeater credit, 6.2 | Value |   |   |   |   |
| Failed (NMS alarm, never cleared) | 2026-10-13 10:13 |   |   |   |   |
| Due back by the end of | 2026-10-15 |   |   |   |   |
| Out until (not back by quarter end) | 2026-11-30 |   |   |   |   |
| Business Days late in the quarter | 30 |   |   |   |   |
| Credit rate | 0.1 |   |   |   |   |
| Date the 10% maximum was reached | 2026-10-29 |   |   |   |   |
| If still out: next quarter reaches its own 10% maximum on | 2026-12-14 |   |   |   |   |
| Claim |   |   |   |   |   |
| Item | Rate | Amount |   |   |   |
| Quarterly Fee |   | 44400 |   |   |   |
| Dames Point availability | 0.05 | 2220 |   |   |   |
| Blount Island availability | 0.1 | 4440 |   |   |   |
| Dames Point repeater R3 | 0.1 | 4440 |   |   |   |
| Total to claim | 0.25 | 11100 |   |   |   |
| Last day to claim in writing (6.4) |   | 2026-12-15 |   |   |   |
| If CPRM disputes one item: what is left of the claim |   |   |   |   |   |
| CPRM wins on | DPT minutes | BIY minutes | DPT rate | BIY rate | Total claim, with R3 at 10% |
| Nothing (our reading) | 84.2167 | 211.35 | 0.05 | 0.1 | 11100 |
| Sep 27 upgrade overrun | 57.3167 | 184.45 | 0 | 0.1 | 8880 |
| Oct 13 battery swap | 71.8167 | 198.95 | 0.05 | 0.1 | 11100 |
| Oct 28 outdoor unit fault | 39.3 | 166.433 | 0 | 0.1 | 8880 |
| Nov 1 Blount Island power loss | 84.2167 | 168.133 | 0.05 | 0.1 | 11100 |
| All rain cut-offs on the weak MW02 link | 84.2167 | 127.433 | 0.05 | 0.05 | 8880 |
| Every availability item | 0 | 0 | 0 | 0 | 4440 |

**Sheet: CPRM\_Compare**

| CPRM outage record against ours |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| CPRM minutes are from alarms polled once a minute. Ours are from the one-second records the agreement requires. |   |   |   |   |   |   |   |   |
| Ref | Date | Where | CPRM minutes | CPRM class | Our outage nos. | Our minutes | Counted, minutes | Difference |
| O-01 | Sep 3 | MW01 | 9 | 5.1(b) | 01-01 | 9.0833 | 0 | Agreed |
| O-02 | Sep 14 | MW01 | 15 | 5.1(b) | 01-03 | 15.0667 | 0 | Agreed |
| O-03 | Sep 14 | MW01 | 11 | 5.1(b) | 01-04 | 11.4833 | 0 | Agreed |
| O-04 | Sep 22 | MW01 | 10 | 5.1(b) | 01-05 | 10.6167 | 0 | Agreed |
| O-05 | Sep 27 | MW01 | 82 | 5.1(a) | 01-06 | 82.7333 | 26.9 | The part after 4:00 AM is not excluded |
| O-06 | Oct 10 | MW01 | 9 | 5.1(b) | 01-07 | 9.2 | 0 | Agreed. The same squall weakened MW02; CPRM does not mention it |
| O-07 | Oct 13 | DPT, both links | 12 | 5.1(a) | 01-08 | 12.4 | 12.4 | Less than one day of notice, and not a Sunday. Also: repeater R3 did not come back, not mentioned |
| O-08 | Oct 19 | MW02 | 18 | 5.1(b) | 02-02, 02-03 | 18.2 | 18.2 | Link 15 dB below commissioned level |
| O-09 | Oct 28 | MW01 | 45 | 5.1(b) | 01-09 | 44.9167 | 44.9167 | One direction only, cleared by a reset. Not rain |
| O-10 | Nov 1 | MW02, BIY | 0 | n/a | 02-04 | 43.2167 | 43.2167 | A real outage. The clear time looks earlier because the clocks went back |
| O-11 | Nov 4 | MW02 | 17 | 5.1(b) | 02-05, 02-06 | 17.3667 | 17.3667 | Link 15 dB below commissioned level |
| O-12 | Nov 13 | MW02 | 31 | 5.1(b) | 02-07, 02-08, 02-09, 02-10 | 30.15 | 30.15 | Link 15 dB below commissioned level |
| O-13 | Nov 21 | MW02 | 17 | 5.1(b) | 02-11, 02-12, 02-13 | 18.2 | 18.2 | Link 15 dB below commissioned level |
| - | Sep 9 | MW01 | 0 | not listed | 01-02 | 0.2667 | 0 | 16 seconds of rain, excluded |
| Total |   |   | 276 |   |   | 322.9 | 211.35 |   |

**Sheet: MW\_Levels**

| Microwave receive level, daily median of the 15-minute averages |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| dBm. The daily median shows the clear-weather level. The 34,948-row source file is not copied here. |   |   |   |   |   |   |   |   |
| MW02 rain cut-offs: would the link have held at full strength? |   |   |   |   |   |   |   |   |
| Date | Lowest level, dBm | Clear level that day | Depth of fade, dB | Level had the link been at -38 | Above threshold? |   |   |   |
| 2026-09-14 | -67.6 | -38.5 | 29.1 | -67.1 | Yes |   |   |   |
| 2026-10-19 | -76.8 | -53.6 | 23.2 | -61.2 | Yes |   |   |   |
| 2026-11-04 | -74.9 | -53.6 | 21.3 | -59.3 | Yes |   |   |   |
| 2026-11-13 | -76.6 | -53.7 | 22.9 | -60.9 | Yes |   |   |   |
| 2026-11-21 | -74.2 | -53.65 | 20.55 | -58.55 | Yes |   |   |   |
| Dames Point receiver. The September 14 storm took more signal than any later one, and the link held because it still had its full 31 dB in hand. |   |   |   |   |   |   |   |   |
| Date | MW01 at TAL | MW01 at DPT | MW02 at DPT | MW02 at BIY | MW02 worst end, dB below commissioned | MW02 signal as share of commissioned | MW01 within 3 dB? | MW02 within 3 dB? |
| 2026-09-01 | -40.3 | -40 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-02 | -40.3 | -40 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-03 | -40.2 | -39.9 | -38.55 | -38.25 | 0.55 | 0.881 | Yes | Yes |
| 2026-09-04 | -40.2 | -39.9 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-05 | -40.2 | -39.9 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-06 | -40.2 | -39.9 | -38.7 | -38.4 | 0.7 | 0.8511 | Yes | Yes |
| 2026-09-07 | -40.5 | -40.2 | -38.35 | -38 | 0.35 | 0.9226 | Yes | Yes |
| 2026-09-08 | -40.6 | -40.3 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-09 | -40.7 | -40.4 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-10 | -40.4 | -40.1 | -38.3 | -38 | 0.3 | 0.9333 | Yes | Yes |
| 2026-09-11 | -40.3 | -40 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-12 | -40.2 | -39.9 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-13 | -40.4 | -40.1 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-14 | -40.2 | -39.9 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-15 | -40.6 | -40.3 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-09-16 | -40.3 | -40 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-17 | -40.3 | -40 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-09-18 | -40.3 | -40 | -38.5 | -38.15 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-19 | -40.5 | -40.2 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-20 | -40.5 | -40.2 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-21 | -40.55 | -40.25 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-09-22 | -40.3 | -40 | -38.3 | -38 | 0.3 | 0.9333 | Yes | Yes |
| 2026-09-23 | -40.5 | -40.2 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-24 | -40.5 | -40.2 | -38.7 | -38.4 | 0.7 | 0.8511 | Yes | Yes |
| 2026-09-25 | -40.35 | -40.05 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-09-26 | -40.4 | -40.1 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-27 | -40.6 | -40.2 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-09-28 | -40.3 | -40 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-09-29 | -40.4 | -40.1 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-09-30 | -40.4 | -40.1 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-10-01 | -40.5 | -40.2 | -38.35 | -38 | 0.35 | 0.9226 | Yes | Yes |
| 2026-10-02 | -40.2 | -39.9 | -38.45 | -38.1 | 0.45 | 0.9016 | Yes | Yes |
| 2026-10-03 | -40.4 | -40.1 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-10-04 | -40.5 | -40.3 | -38.2 | -37.95 | 0.2 | 0.955 | Yes | Yes |
| 2026-10-05 | -40.5 | -40.2 | -38.3 | -38 | 0.3 | 0.9333 | Yes | Yes |
| 2026-10-06 | -40.6 | -40.3 | -38.4 | -38.1 | 0.4 | 0.912 | Yes | Yes |
| 2026-10-07 | -40.4 | -40.1 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-10-08 | -40.5 | -40.2 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-10-09 | -40.6 | -40.3 | -38.5 | -38.2 | 0.5 | 0.8913 | Yes | Yes |
| 2026-10-10 | -40.5 | -40.2 | -38.6 | -38.3 | 0.6 | 0.871 | Yes | Yes |
| 2026-10-11 | -40.3 | -40 | -53.3 | -53 | 15.3 | 0.0295 | Yes | No |
| 2026-10-12 | -40.5 | -40.2 | -53.4 | -53.1 | 15.4 | 0.0288 | Yes | No |
| 2026-10-13 | -40.4 | -40.1 | -53.7 | -53.4 | 15.7 | 0.0269 | Yes | No |
| 2026-10-14 | -40.5 | -40.2 | -53.5 | -53.2 | 15.5 | 0.0282 | Yes | No |
| 2026-10-15 | -40.3 | -40 | -53.3 | -53 | 15.3 | 0.0295 | Yes | No |
| 2026-10-16 | -40.3 | -40 | -53.2 | -52.9 | 15.2 | 0.0302 | Yes | No |
| 2026-10-17 | -40.5 | -40.2 | -53.6 | -53.3 | 15.6 | 0.0275 | Yes | No |
| 2026-10-18 | -40.5 | -40.2 | -53.3 | -53 | 15.3 | 0.0295 | Yes | No |
| 2026-10-19 | -40.4 | -40.1 | -53.6 | -53.3 | 15.6 | 0.0275 | Yes | No |

… (42 more rows in the original file)

**Sheet: Talkgroups**

| Talkgroup summary, September to November |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the TrunkManager TALKGROUP-SUMMARY export, three months stacked. Grants are calls carried at that site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | TGID | Alias | Calls | TAL grants | TAL voice h | TAL occupied h | TAL radios (avg) | DPT grants | DPT voice h | DPT occupied h | DPT radios (avg) | BIY grants | BIY voice h | BIY occupied h | BIY radios (avg) |
| 2026-09-01 | 1101 | TAL-DOCK | 24605 | 24605 | 65.66 | 93 | 40.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1102 | TAL-YARD | 16736 | 16736 | 42.82 | 61.42 | 33.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1103 | TAL-GATE | 5989 | 5989 | 14.05 | 20.71 | 8.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1110 | TAL-DRAY | 15084 | 15084 | 42.97 | 59.73 | 17.6 | 15084 | 42.97 | 59.73 | 0 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1201 | DP-CRANE1 | 34111 | 0 | 0 | 0 | 0 | 34111 | 85.54 | 123.44 | 39.5 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1202 | DP-CRANE2 | 28853 | 0 | 0 | 0 | 0 | 28853 | 74.72 | 106.78 | 35.3 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1203 | DP-YARD1 | 31325 | 0 | 0 | 0 | 0 | 31325 | 85.09 | 119.9 | 42.5 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1204 | DP-YARD2 | 18988 | 0 | 0 | 0 | 0 | 18988 | 50.52 | 71.61 | 26.8 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1205 | DP-GATE | 10082 | 0 | 0 | 0 | 0 | 10082 | 23.05 | 34.25 | 10.2 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1206 | DP-REEFER | 11744 | 0 | 0 | 0 | 0 | 11744 | 35.32 | 48.37 | 11.6 | 0 | 0 | 0 | 0 |
| 2026-09-01 | 1301 | BI-RORO1 | 24617 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24617 | 60.82 | 88.17 | 34.3 |
| 2026-09-01 | 1302 | BI-RORO2 | 16447 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16447 | 41.34 | 59.62 | 26.1 |
| 2026-09-01 | 1303 | BI-YARD | 12916 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12916 | 34.79 | 49.15 | 23 |
| 2026-09-01 | 1304 | BI-GATE | 5131 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5131 | 12 | 17.7 | 6.7 |
| 2026-09-01 | 1901 | DISPATCH | 14823 | 14823 | 40.43 | 56.9 | 13.3 | 14823 | 40.43 | 56.9 | 16 | 14823 | 40.43 | 56.9 | 11.3 |
| 2026-09-01 | 1902 | MECH-ALL | 11087 | 11087 | 32.49 | 44.81 | 7.5 | 11087 | 32.49 | 44.81 | 12.4 | 11087 | 32.49 | 44.81 | 6.6 |
| 2026-09-01 | 1903 | SECURITY | 9233 | 9233 | 23.21 | 33.47 | 5.7 | 9233 | 23.21 | 33.47 | 7.1 | 9233 | 23.21 | 33.47 | 4.9 |
| 2026-09-01 | 1904 | SUPV | 3168 | 3168 | 10.74 | 14.26 | 9 | 3168 | 10.74 | 14.26 | 11.3 | 3168 | 10.74 | 14.26 | 6.9 |
| 2026-10-01 | 1101 | TAL-DOCK | 25697 | 25697 | 68.64 | 97.19 | 38.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1102 | TAL-YARD | 17811 | 17811 | 45.47 | 65.26 | 31.7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1103 | TAL-GATE | 6042 | 6042 | 14.08 | 20.79 | 8.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1110 | TAL-DRAY | 15523 | 15523 | 45.34 | 62.59 | 16.4 | 15515 | 45.32 | 62.56 | 0 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1201 | DP-CRANE1 | 37515 | 0 | 0 | 0 | 0 | 37515 | 94.64 | 136.32 | 36.1 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1202 | DP-CRANE2 | 31487 | 0 | 0 | 0 | 0 | 31487 | 81.01 | 116 | 35.4 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1203 | DP-YARD1 | 33942 | 0 | 0 | 0 | 0 | 33942 | 92.34 | 130.06 | 42.1 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1204 | DP-YARD2 | 20641 | 0 | 0 | 0 | 0 | 20641 | 55.22 | 78.15 | 26.6 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1205 | DP-GATE | 10631 | 0 | 0 | 0 | 0 | 10631 | 24.31 | 36.12 | 11 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1206 | DP-REEFER | 12620 | 0 | 0 | 0 | 0 | 12620 | 37.72 | 51.74 | 11.6 | 0 | 0 | 0 | 0 |
| 2026-10-01 | 1301 | BI-RORO1 | 26357 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 26357 | 64.82 | 94.11 | 36.6 |
| 2026-10-01 | 1302 | BI-RORO2 | 17511 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17511 | 43.89 | 63.35 | 27.7 |
| 2026-10-01 | 1303 | BI-YARD | 13683 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13683 | 36.58 | 51.78 | 21.3 |
| 2026-10-01 | 1304 | BI-GATE | 5476 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5476 | 12.46 | 18.54 | 7.2 |
| 2026-10-01 | 1901 | DISPATCH | 15747 | 15747 | 43.3 | 60.8 | 14.5 | 15734 | 43.28 | 60.76 | 16.7 | 15747 | 43.3 | 60.8 | 10.9 |
| 2026-10-01 | 1902 | MECH-ALL | 11545 | 11545 | 33.79 | 46.62 | 8.1 | 11539 | 33.76 | 46.58 | 12.5 | 11545 | 33.79 | 46.62 | 6.6 |
| 2026-10-01 | 1903 | SECURITY | 10266 | 10266 | 25.66 | 37.07 | 6.1 | 10262 | 25.65 | 37.05 | 6.7 | 10266 | 25.66 | 37.07 | 5.2 |
| 2026-10-01 | 1904 | SUPV | 3540 | 3540 | 11.96 | 15.89 | 8.4 | 3539 | 11.95 | 15.88 | 12.1 | 3540 | 11.96 | 15.89 | 7.3 |
| 2026-11-01 | 1101 | TAL-DOCK | 23487 | 23487 | 62.55 | 88.64 | 41.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1102 | TAL-YARD | 15916 | 15916 | 40.84 | 58.53 | 31.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1103 | TAL-GATE | 5645 | 5645 | 13.26 | 19.53 | 9.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1110 | TAL-DRAY | 14310 | 14310 | 41.62 | 57.52 | 16.6 | 14310 | 41.62 | 57.52 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1201 | DP-CRANE1 | 35975 | 0 | 0 | 0 | 0 | 35975 | 91.24 | 131.21 | 35.5 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1202 | DP-CRANE2 | 30648 | 0 | 0 | 0 | 0 | 30648 | 78.98 | 113.03 | 33.8 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1203 | DP-YARD1 | 32786 | 0 | 0 | 0 | 0 | 32786 | 90.16 | 126.59 | 45.7 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1204 | DP-YARD2 | 19818 | 0 | 0 | 0 | 0 | 19818 | 52.76 | 74.78 | 26.1 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1205 | DP-GATE | 10276 | 0 | 0 | 0 | 0 | 10276 | 23.72 | 35.14 | 11.4 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1206 | DP-REEFER | 12438 | 0 | 0 | 0 | 0 | 12438 | 37.4 | 51.22 | 12.1 | 0 | 0 | 0 | 0 |
| 2026-11-01 | 1301 | BI-RORO1 | 23379 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23379 | 57.56 | 83.53 | 34.2 |
| 2026-11-01 | 1302 | BI-RORO2 | 15857 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15857 | 40.04 | 57.66 | 26.7 |
| 2026-11-01 | 1303 | BI-YARD | 12274 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12274 | 33.24 | 46.88 | 22.8 |
| 2026-11-01 | 1304 | BI-GATE | 4844 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4844 | 11.21 | 16.59 | 6.5 |
| 2026-11-01 | 1901 | DISPATCH | 14697 | 14697 | 40.04 | 56.37 | 14.7 | 14697 | 40.04 | 56.37 | 15.4 | 14693 | 40.03 | 56.36 | 11.4 |
| 2026-11-01 | 1902 | MECH-ALL | 10911 | 10911 | 32.21 | 44.34 | 8 | 10911 | 32.21 | 44.34 | 12.6 | 10910 | 32.21 | 44.33 | 6.8 |
| 2026-11-01 | 1903 | SECURITY | 9573 | 9573 | 23.94 | 34.58 | 6.3 | 9573 | 23.94 | 34.58 | 6.9 | 9565 | 23.93 | 34.55 | 4.7 |
| 2026-11-01 | 1904 | SUPV | 3292 | 3292 | 11.04 | 14.7 | 8.9 | 3292 | 11.04 | 14.7 | 11.9 | 3292 | 11.04 | 14.7 | 7.2 |
| TAL-DRAY (1110): channel time used at Dames Point with no radios there |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month |   |   | Calls |   |   |   |   | DPT grants | Share of DPT grants | DPT occupied h | Share of DPT occupied h |   |   |   |   |
| 2026-09-01 | 1110 | TAL-DRAY | 15084 |   |   |   |   | 15084 | 0.08 | 59.73 | 0.0837 |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Open\_Alarms**

| Alarms raised in the quarter and never cleared |   |   |   |   |
|---|---|---|---|---|
| From the NMS alarm history. Check this list every week. |   |   |   |   |
| Raised | Element | Alarm | Acknowledged by | What it means |
| 2026-09-08 11:20 | TAL-SHELTER | DOOR CONTACT FAULT | noc@cprm | Shelter door switch at Talleyrand. Minor |
| 2026-10-13 10:13 | DPT-R3 | REPEATER KEEPALIVE LOST | hwallace@cprm, 10:32 AM | Repeater off since the battery swap. The cause of the Dames Point wait tone |
| 2026-10-30 09:44 | BIY-UPS | BATTERY REPLACE SOON | noc@cprm | Raised two days before Blount Island lost power |
| 2026-11-12 03:00 | TAL-NMS | BACKUP JOB SKIPPED | nobody | Monitoring server backup skipped once. Confirm later backups ran |

… (2 more sheets in the original file: Data\_SiteHour, Data\_SES)

## Radio\_Network\_Report\_Sep-Nov\_2026.docx

[Open the file](output/Radio_Network_Report_Sep-Nov_2026.docx) · Word document, 402 KB

**September – November 2026**

Ribault Marine Terminals, LLC · Terminal Systems

Prepared by Malia Wheeler for the operations committee meeting of December 17, 2026

#### Summary

The radio system was about as busy this fall as it was in summer, but it worked worse at two of our three sites. Two equipment faults in October are behind most of what the crews have noticed. Both were still there at the end of November. The quarterly summary from our maintenance contractor, Cedar Point Radio & Microwave (CPRM), mentions neither.

- **The wait tone at Dames Point comes from a dead repeater, not from too much traffic.** One of the four repeaters there went off during a battery change on October 13 and did not come back. In November, 11.2% of calls in the busiest hour had to wait. Our target is no more than 2%.

- **Blount Island loses Talleyrand in the rain because its microwave link is weak.** A squall on October 10 cut the signal to about 3% of normal, and it has stayed there.

- **Neither remote site met the service level in the CPRM agreement.** The agreement calls for 99.95% availability. Dames Point had 99.94% and Blount Island 99.84%. CPRM reported 100% for both.

- **CPRM owes us \$11,100 in credits.** The claim has to be made in writing by Tuesday, December 15, two days before this committee meets. After that we lose it.

- **We should not take the two extra repeaters now.** Fixing the one that failed brings Dames Point back under target.

- Talleyrand and Blount Island met our queueing target in all three months.

| **What we need from the committee:** agreement to tell CPRM “not now” on the extra repeaters, and to look at the question again in February, once we have figures from a repaired system. We see no new spending in what we recommend. Who pays for the antenna work and a battery at Blount Island still has to be confirmed with CPRM. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### How the system fits together

Repeaters are the fixed radios at each site that pass calls from one handset to the rest. With all four working, Dames Point can carry seven conversations at once. With three, it can carry five. When every channel is in use, the next caller hears the wait tone and the system holds a place in line. Microwave links join the sites, and Blount Island reaches Talleyrand by way of Dames Point. When a link drops, people at a site can still talk to each other but not to the other sites.

(picture: Sketch of the three sites. Talleyrand to Dames Point link at full strength; Dames Point has one of four repeaters off since October 13; Dames Point to Blount Island link weak since October 10.)

#### How busy was it?

Slightly busier than summer. The system carried 1,187,735 calls and 3,176 hours of talk, against 1,171,644 calls and 3,132 hours in summer. Fall was a day shorter, so the fairer comparison is calls per day, up 2.5%. Nearly all of the increase was at Dames Point, where cranes and yard crews make about 61% of the calls. October was the busiest month at every site.

Table 1. Calls, summer and fall

| **Site**      | **Summer calls** | **Fall calls** | **Summer, per day** | **Fall, per day** | **Change per day** | **Busiest weekday hour** |
|---------------|------------------|----------------|---------------------|-------------------|--------------------|--------------------------|
| Talleyrand    | 304,427          | 304,727        | 3,309               | 3,349             | +1.2%              | 10–11 AM                 |
| Dames Point   | 566,883          | 586,647        | 6,162               | 6,447             | +4.6%              | 2–3 PM                   |
| Blount Island | 300,334          | 296,361        | 3,265               | 3,257             | −0.2%              | 8–9 AM                   |
| **Total**     | **1,171,644**    | **1,187,735**  | **12,735**          | **13,052**        | **+2.5%**          |                          |

As in the summer report, a call that goes out at all three sites counts three times. Counting each call once, the fall total is 907,099. One correction to the summer report: it showed the busy hours in universal time (UTC), so Dames Point appeared to peak at 6 PM. The real peak was 2 PM, as it was this fall. That does not change its other figures.

#### How well did it work?

##### Waiting for a channel

We aim for no more than 2% of calls waiting in each site’s busiest weekday hour, in any month. Talleyrand and Blount Island met that all quarter. Dames Point met it in September and missed it badly in October and November.

Table 2. Share of calls that waited, busiest weekday hour (target: 2% or less)

| **Site**      | **June** | **July** | **August** | **September** | **October** | **November** |
|---------------|----------|----------|------------|---------------|-------------|--------------|
| Talleyrand    | 0.7%     | 0.6%     | 0.8%       | 0.6%          | 0.7%        | 1.0%         |
| Dames Point   | 0.8%     | 0.8%     | 0.9%       | 0.8%          | **6.8%**    | **11.2%**    |
| Blount Island | 0.8%     | 0.7%     | 1.0%       | 0.7%          | 0.5%        | 0.4%         |

The change came in one morning. CPRM switched off the Dames Point equipment at 10:12 AM on October 13 to change batteries. Three repeaters came back about 13 minutes later. The fourth, R3, did not. The technician acknowledged its alarm at 10:32 AM, but the alarm never cleared, and R3 had carried no calls up to the end of November.

Traffic was not the cause. From October 1 to 12, the busiest hour averaged 626 calls and 1.0% waited. From October 13 on, it averaged 621 calls and 10.8% waited. Figure 1 shows it day by day.

Figure 1. Dames Point: calls that waited between 2 and 3 PM, each weekday

(picture: Bar chart by weekday. Almost every day before October 13 is under the 2 percent target. Every working day after it is far over, mostly between 7 and 16 percent.)

##### Availability under the CPRM agreement

Availability is the share of the quarter in which a site was on the air and connected to Talleyrand. The agreement allows about 66 minutes of downtime a quarter. Some causes are excluded, such as rain on a healthy link. CPRM excluded everything. We checked each outage against the agreement, using the one-second link records it requires, and reached a different answer.

Table 3. Availability, September 1 to November 30

|                                                            | **Dames Point** | **Blount Island** |
|------------------------------------------------------------|-----------------|-------------------|
| Required                                                   | 99.95%          | 99.95%            |
| CPRM’s figure                                              | 100.00%         | 100.00%           |
| **Our figure**                                             | **99.94%**      | **99.84%**        |
| Downtime that counts                                       | 84 minutes      | 211 minutes       |
| All time cut off, including excluded rain and planned work | 196 minutes     | 323 minutes       |

Table 4. The downtime that counts, in minutes

| **What happened**                            | **Dames Point** | **Blount Island** | **Why it counts**                                                                                                    |
|----------------------------------------------|-----------------|-------------------|----------------------------------------------------------------------------------------------------------------------|
| Sep 27: link upgrade ran past 4 AM           | 27              | 27                | Planned work is excluded only up to 4 AM Sunday. It ended at 4:27.                                                   |
| Oct 13: battery change at Dames Point        | 12              | 12                | Less than a day’s notice, for a Tuesday morning. The agreement requires five business days and a Sunday before 4 AM. |
| Oct 28: link to Talleyrand down              | 45              | 45                | CPRM called it rain. But only one direction failed, and resetting the unit at Dames Point fixed it. That is a fault. |
| Oct 19, Nov 4, 13, 21: rain on the weak link | –               | 84                | Rain is excluded only if the link is at normal strength. It was not.                                                 |
| Nov 1: Blount Island lost power              | –               | 43                | CPRM recorded no outage because the clocks went back during it.                                                      |
| **Total**                                    | **84**          | **211**           |                                                                                                                      |

##### The credit we should claim

The agreement sets a credit for each site that misses its level, and a separate one for a repeater left out of service. R3 was due back by October 15. It was 30 business days late by the end of November, and the credit stops at ten.

Table 5. Credit due for the quarter

| **Item**                              | **Share of the \$44,400 quarterly fee** | **Amount**   |
|---------------------------------------|-----------------------------------------|--------------|
| Dames Point availability, 99.94%      | 5%                                      | \$2,220      |
| Blount Island availability, 99.84%    | 10%                                     | \$4,440      |
| Dames Point repeater R3, not restored | 10% (the maximum)                       | \$4,440      |
| **Total to claim**                    | **25%**                                 | **\$11,100** |

A new contract quarter began on December 1. If R3 is still out, it earns a further credit of \$444 per business day, up to another \$4,440, which it would reach on December 14.

#### What is behind the complaints

Andrea Andrews passed on three complaints from Dames Point and Blount Island. The crews were right about all three. The answers below are written so she can pass them on.

[TABLE]

[TABLE]

[TABLE]

On cost, which Andrea asked about: repairing the repeater is CPRM’s duty under the agreement, and so is keeping the sites connected. We have only an extract of the agreement, so David will find out before budget whether the antenna work or the battery carries a charge.

Figure 2. Signal on the Dames Point – Blount Island link, as a share of normal

(picture: Line chart. Signal steady near 100 percent until October 10, then about 3 percent through November 30. Rain cut-offs marked on October 19, November 4, 13 and 21.)

#### Should we add two repeaters at Dames Point?

**Not now.** CPRM’s figures are right: the load on each channel rose from 33% in August to 47% in November. Its conclusion, that traffic has outgrown the channels, does not follow. In the busiest hour, traffic kept 2.3 channels busy on average in August and 2.4 in November. The load per channel rose because that traffic now shares five channels instead of seven. CPRM’s summary does not mention that R3 is off.

Figure 3. What each option would do for Dames Point

(picture: Bar chart of calls waiting in November busy hour: 11.2 percent as it ran, 1.4 percent with the failed repeater repaired, 0.9 percent with the drayage group also removed, 0.1 percent with two new repeaters and no repair, under 0.1 percent with both.)

The top bar is measured. The others are estimates from a standard queueing formula, which matched the quarter’s measurements closely and reads slightly high.

There is a second, free improvement. A Talleyrand drayage group was added to Dames Point for a trial in March 2025. None of its radios was at Dames Point in any month this quarter, yet every call it makes still takes up a channel there, about 1 call in 13.

The case for more repeaters could still come. With R3 back, about 7% more traffic would bring Dames Point to the 2% limit. With the drayage group off as well, that becomes about 16%. Dames Point grew 4.6% from summer to fall, and spring volumes are ahead. So we suggest asking CPRM for its written price now, with no commitment, and deciding in February on January’s figures. The cost of waiting is that any new equipment would arrive in spring rather than in February. CPRM has not yet given a price.

#### What to do next

In order of urgency. Dates after December 17 are proposals.

|     | **Action**                                                                                                                                                                  | **Who**                                         | **By**                          |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|---------------------------------|
| 1   | Send CPRM the written claim for \$11,100, with Appendix A as the supporting figures.                                                                                        | David Thibodeaux                                | Mon, Dec 14. Last day is Dec 15 |
| 2   | Repair repeater R3 at Dames Point. Confirm from the call records the next day that it is carrying traffic.                                                                  | CPRM (Thomas Hoffman); Malia Wheeler to confirm | At once. It was due back Oct 15 |
| 3   | Inspect, re-aim or repair the Dames Point – Blount Island link. Accept the work only when signal at both ends is back to its installed level.                               | CPRM; Malia Wheeler to confirm                  | Dec 23                          |
| 4   | Replace the Blount Island backup battery, and explain in writing why the site shut down on Nov 1. Confirm who pays for this and for action 3.                               | CPRM; David Thibodeaux on cost                  | Dec 23, same trip               |
| 5   | Confirm with Talleyrand that the drayage trial is over, then take the group off Dames Point.                                                                                | Malia Wheeler                                   | Dec 18                          |
| 6   | Tell CPRM “not now” on the two repeaters, and ask for the written price.                                                                                                    | David Thibodeaux, after the committee           | Dec 31                          |
| 7   | Give gate guards and foremen a fallback for when a site is cut off: which phone, which number.                                                                              | Andrea Andrews                                  | Dec 23                          |
| 8   | Stop this recurring. No CPRM job is closed until its alarms clear. Open alarms are checked weekly. The low-signal alarm is reset so that a drop like October’s triggers it. | Malia Wheeler with CPRM                         | Jan 8                           |
| 9   | Report January’s waiting figures for Dames Point, with a firm recommendation on the repeaters.                                                                              | Malia Wheeler                                   | Feb 5                           |

#### Appendix A. Outage record and credit calculation

Agreement RMT-2024-118 · Contract Quarter September 1 to November 30, 2026. This appendix stands alone so that it can go to CPRM with the claim.

##### Basis

- Total Time (2.6) is 91 days plus the extra hour on November 1: 2,185 hours, or 131,100 minutes.

- A path is unavailable from the first of ten consecutive severely errored seconds until the first of ten consecutive seconds that are not severely errored, per ITU-T G.826 (4.2). Either direction counts. Times come from the PathView one-second records, not from alarms.

- Blount Island’s connection runs through Dames Point (2.4), so an outage on MW01 (Talleyrand – Dames Point) counts at both sites. MW02 is Dames Point – Blount Island.

Table A1. Every outage in the quarter (local time)

| **Date** | **Start – end**                 | **Path**  | **Min.** | **CPRM ref, class** | **Cause and evidence**                                                                                                          | **Counted** |
|----------|---------------------------------|-----------|----------|---------------------|---------------------------------------------------------------------------------------------------------------------------------|-------------|
| Sep 3    | 3:55:27 – 4:04:32 PM            | MW01      | 9.1      | O-01, 5.1(b)        | Rain, link at normal level                                                                                                      | 0           |
| Sep 9    | 5:22:15 – 5:22:31 PM            | MW01      | 0.3      | Not listed          | Rain, 16 seconds                                                                                                                | 0           |
| Sep 14   | 4:36:07 – 4:51:11 PM            | MW01      | 15.1     | O-02, 5.1(b)        | Rain, link at normal level                                                                                                      | 0           |
| Sep 14   | 5:04:12 – 5:15:41 PM            | MW01      | 11.5     | O-03, 5.1(b)        | Rain, link at normal level                                                                                                      | 0           |
| Sep 22   | 3:06:03 – 3:16:40 PM            | MW01      | 10.6     | O-04, 5.1(b)        | Rain, link at normal level                                                                                                      | 0           |
| Sep 27   | 3:04:10 – 4:26:54 AM            | MW01      | 82.7     | O-05, 5.1(a)        | Planned upgrade, notice CP-0916 in time. Excluded to 4:00:00 AM only                                                            | 26.9        |
| Oct 10   | 3:58:30 – 4:07:42 PM            | MW01      | 9.2      | O-06, 5.1(b)        | Rain, MW01 at normal level                                                                                                      | 0           |
| Oct 13   | 10:12:21 – 10:24:45 AM          | Both      | 12.4     | O-07, 5.1(a)        | UPS battery change. Notice CP-1012 sent Oct 12, 3:47 PM, for a Tuesday at 10 AM. Meets neither condition of 5.1(a)              | 12.4        |
| Oct 19   | 7:21:45 – 7:40:51 PM            | MW02      | 18.2     | O-08, 5.1(b)        | Rain, MW02 15 dB below commissioned level                                                                                       | 18.2        |
| Oct 28   | 1:11:08 – 1:56:03 PM            | MW01      | 44.9     | O-09, 5.1(b)        | DPT outdoor unit fault. TAL received −95 dBm. DPT received −40.5 dBm throughout and MW02 was steady. Cleared after remote reset | 44.9        |
| Nov 1    | 1:38:14 AM EDT – 1:21:27 AM EST | MW02, BIY | 43.2     | O-10, no outage     | UPS OUTPUT OFF at BIY. All three repeaters and the link down together. One unbroken run of 2,593 seconds in the link record     | 43.2        |
| Nov 4    | 7:06:42 – 7:24:27 AM            | MW02      | 17.4     | O-11, 5.1(b)        | Rain, MW02 15 dB below commissioned level                                                                                       | 17.4        |
| Nov 13   | 3:36:45 – 4:24:17 PM            | MW02      | 30.2     | O-12, 5.1(b)        | Rain, MW02 15 dB low. Four periods                                                                                              | 30.2        |
| Nov 21   | 2:53:48 – 3:12:54 AM            | MW02      | 18.2     | O-13, 5.1(b)        | Rain, MW02 15 dB low. Three periods                                                                                             | 18.2        |

Where a line covers several periods, the minutes leave out the gaps between them. Start and end times for each period are available on request.

**Why 5.1(b) does not cover the MW02 rain outages.** It applies only if the unfaded level was within 3 dB of the commissioned −38.0 dBm at both ends. Since October 10 the unfaded level has been about −53.5 dBm at Dames Point and −53.2 dBm at Blount Island, roughly 15 dB low. Under 5.2, time that meets no exclusion is counted.

**Why 5.1(c) does not cover November 1.** It applies only after the site batteries have carried the load for eight hours. The log shows no mains failure before the UPS output went off.

Table A2. Availability and credit

|                                            | **Dames Point**    | **Blount Island**    |
|--------------------------------------------|--------------------|----------------------|
| Total Time                                 | 131,100 min        | 131,100 min          |
| Counted: MW01 (Sep 27, Oct 13, Oct 28)     | 5,053 s            | 5,053 s              |
| Counted: Nov 1                             | –                  | 2,593 s              |
| Counted: MW02 rain (Oct 19, Nov 4, 13, 21) | –                  | 5,035 s              |
| Counted Downtime                           | 5,053 s = 84.2 min | 12,681 s = 211.4 min |
| Availability (4.1)                         | 99.936%            | 99.839%              |
| **Credit (6.1)**                           | **5% = \$2,220**   | **10% = \$4,440**    |

##### Repeater R3 at Dames Point

- NMS alarm DPT-R3 REPEATER KEEPALIVE LOST, raised October 13, 10:13:10 AM. Acknowledged 10:32 AM by the CPRM technician. No clear in the log to November 30. R1, R2 and R4 cleared by 10:26 AM.

- R3 carried 11,184 and 11,170 calls on its two channels from October 1 to 13, and none from then to the last record on November 30.

- Due back within two Business Days (4.3): October 15. Business Days late, October 16 to November 30, leaving out Veterans Day and Thanksgiving: 30.

- Credit (6.2): 1% per day to a maximum of 10%, reached October 29. 10% of \$44,400 is **\$4,440**.

**Total claim (6.3): 25% of the Quarterly Fee, \$11,100.** This is under the 40% maximum. Claims are due within 15 calendar days of quarter end (6.4): December 15, 2026.

#### Appendix B. How the other figures were worked out

| **Figure**        | **Source and method**                                                                                                                                                                                                                       |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Calls             | SITE-HOUR export, requests, three sites added together, as in summer. “Each call once” is the Calls column of the talkgroup export. Site grants in that export match SITE-HOUR requests exactly.                                            |
| Talk time         | CHANNEL-HOUR export, voice_s, voice channels only.                                                                                                                                                                                          |
| Busy hour         | The local hour with the most Monday-to-Friday requests over the quarter, for each site. Holidays are left in, as in summer. Taking them out moves the November Dames Point figure from 11.2% to 11.8%.                                      |
| Share that waited | Queued ÷ requests in the busy hour, all weekdays of the month pooled. Same as summer.                                                                                                                                                       |
| Channel load      | Time channels were held (occ_s) ÷ time available on working voice channels. This reproduces CPRM’s 47% for November.                                                                                                                        |
| Local time        | TrunkManager exports are in UTC and were shifted to Eastern, four hours to November 1 and five after. Reading November straight off in UTC would compare 1 PM with 2 PM and give 8.3% instead of 11.2%. PathView exports are already local. |
| R3 out of service | The channel export leaves out idle channels. Both R3 channels disappear after the 10 AM hour on October 13. The configuration export still lists R3 as enabled, so it does not show the fault.                                              |
| Availability      | From the one-second records (Appendix A). The summer report took its figure from CPRM’s summary. We have not rechecked summer, and the time to claim for it ended on September 15.                                                          |

##### Dames Point queueing model

The formula is Erlang C, the standard one for calls that wait in line. It takes the number of voice channels and the average number in use. Each weekday’s busy hour was worked out separately and weighted by its calls. For the quarter the model gives 1.1% before October 13 (measured 0.8%) and 11.7% after (measured 10.8%). Figure B1 shows it also follows the rest of the day.

Figure B1. Dames Point weekdays by hour: measured and modelled

(picture: Measured and modelled share of calls waiting by hour of day, before and after October 13. The model follows the measurements closely in both cases.)

Table B1. Options, November busy-hour traffic

| **Option**                                 | **Voice channels** | **Average in use** | **Calls that wait** |
|--------------------------------------------|--------------------|--------------------|---------------------|
| As it ran (measured 11.2%)                 | 5                  | 2.37               | 12.2%               |
| R3 repaired                                | 7                  | 2.37               | 1.4%                |
| R3 repaired, drayage group off             | 7                  | 2.18               | 0.9%                |
| R3 not repaired, two repeaters added       | 9                  | 2.37               | 0.1%                |
| R3 repaired, two repeaters added           | 11                 | 2.37               | under 0.1%          |
| R3 repaired, traffic up 6.9%               | 7                  | 2.53               | 2.0%                |
| R3 repaired, drayage off, traffic up 15.9% | 7                  | 2.53               | 2.0%                |

The drayage group (TAL-DRAY, 1110) is set to “static” at Dames Point, so a channel is assigned whether or not anyone is there. It took 7.8% of channel time in November. The export is monthly, so we assume the same share in the busy hour. R3 alone is enough to meet the target, so the recommendation does not rest on that assumption.

One more lever, if it is ever needed: channels are held for about 4 seconds after each transmission. Each second taken off that would free about 7% of channel time, at the cost of more calls being set up afresh in mid-conversation.

#### Appendix C. The weak link, and what we do not know

##### MW02 receive level

In decibels, signal strength works on a multiplying scale: 15 dB less means about one-thirtieth of the power. MW02 was installed with 31 dB to spare above the point where it stops working. It now has about 15.5.

Figure C1. Receive level on both microwave links, daily median

(picture: Line chart in dBm. MW01 steady near minus 40. MW02 steady near minus 38 until October 10, then near minus 53 at both ends.)

Both ends fell together by the same amount during the October 10 storm and have been steady since. That points to something both directions share, most likely an antenna moved by the wind. For a 2-foot dish at 18 GHz, about 2 degrees is enough. A damaged antenna or feed is possible too. Only a site visit can settle it. CPRM’s November 12 visit to Blount Island does not mention signal level, and no alarm has drawn attention to it, because the low-signal alarm does not trip at −53 dBm.

Table C1. Deepest fade in each storm, MW02 at Dames Point

| **Storm** | **Signal lost to rain** | **Lowest level** | **Level at full strength** | **Cut off?** |
|-----------|-------------------------|------------------|----------------------------|--------------|
| Sep 14    | 29 dB                   | −67.6 dBm        | as measured                | No           |
| Oct 19    | 23 dB                   | −76.8 dBm        | −61.2 dBm                  | Yes          |
| Nov 4     | 21 dB                   | −74.9 dBm        | −59.3 dBm                  | Yes          |
| Nov 13    | 23 dB                   | −76.6 dBm        | −60.9 dBm                  | Yes          |
| Nov 21    | 21 dB                   | −74.2 dBm        | −58.6 dBm                  | Yes          |

The receiver stops working at about −69 dBm. At full strength the link would have stayed above that in all four storms.

##### What we do not know

- **Anything after November 30.** The exports stop there. If R3 has been repaired in December, the claim stands but action 2 falls away.

- **Why R3 stayed off.** The log shows that it did, not why. It could be anything from a switch to a failed unit.

- **Why the Blount Island UPS shut off.** The battery warning makes the battery the first suspect. The log does not prove it. The site carried a one-minute mains failure that same afternoon.

- **Who pays for what.** We have only an extract of the agreement. It sets service levels and credits but does not say who pays for batteries or antenna work.

- **Spring traffic.** We have no forecast. That is the main reason to look again in February.

##### Rain on the Talleyrand – Dames Point link

This link is at full strength, and rain still took it down for 56 minutes in all on four days in September and one in October. The agreement excludes that time, so there is nothing to claim. It is not a fault, but crews at both remote sites feel it. If storms are a concern for operations, ask CPRM what a more weatherproof link would take.
