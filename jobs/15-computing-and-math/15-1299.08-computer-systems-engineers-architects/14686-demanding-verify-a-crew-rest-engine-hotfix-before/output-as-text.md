# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HF3\_findings.xlsx

[Open the file](output/HF3_findings.xlsx) · Excel workbook, 76 KB

**Sheet: Start here**

| CHG-26-1147: HF3 against the specification |   |   |
|---|---|---|
| Real duty feed, 25 October to midnight 23 November 2026, 5,547 tours, 256 employees. The specification is FS-CREW-014 rev F. |   |   |
| The numbers |   |   |
| November starts before rest was up, today's engine | 134 | Sheet "November early starts" |
| Employees | 77 | Sheet "By employee" |
| Short by 15 minutes or less | 16 |   |
| Short by an hour or more | 73 |   |
| Worst, minutes | 1329 | E210763, tour T26419531: seventh day, given 48 hours and not 72 |
| Tours HF3 still publishes too early, our settings | 41 | 2 to 23 November, all caught by the desk rules |
| Cases the desk would have worked by hand | 45 | Same 22 days |
| Busiest day for the desk | 5 | Evelyn's limit is five |
| Employees whose month total is short in the live file | 136 | 12 others are an hour over |
| On pace to reach 276 hours before 1 December | 6 | The live file would point to one of them, E208070 |
| The sheets |   |   |
| Tickets |   | The seven tickets: fixed or not, and how I know |
| HF3 defects |   | Fourteen things HF3 gets wrong, each with a case |
| Feed rows for Kestner |   | The rows to reproduce them. These two sheets are the ones to send Andrew; the rest is ours |
| November early starts |   | Earl's list: employee, tour, minutes short |
| By employee |   | The same, one line each |
| Settings compared |   | Today's engine, HF3 as shipped, our settings, and each switch turned off in turn |
| Desk rules on November |   | What the desk would have had to work by hand |
| Month counters |   | Live totals against the specification, and the corrected file |
| How it was checked |   |   |
| Method |   | I wrote the specification's rules out separately and compared them with both engines on every tour. Where HF3 and my answer differ, I traced each one to a cause on the defects sheet. None is left over. |
| October |   | The feed starts on 25 October. A run of days begun before that is counted from the 25th. No November line depends on it. Another 39 early starts fall on 25 to 31 October and are not on the list. |
| First batch, rehearsed |   | HF3 on the ticket config and ticket counters, from 24 Nov 00:00, gives every month total the specification gives. 7.4.2 put back on the same counters file leaves nobody at STOP. |

**Sheet: Tickets**

| Is each ticket really fixed? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Checked against FS-CREW-014 rev F. "Counts" are tours released 1 to 23 November, replayed through HF3 with the resent segments taken out. "Our settings" means HF3\_CONSEC7 at N, the other six at Y, avail\_snap\_min at 1. |   |   |   |   |   |   |   |
| Ticket | What was wrong | Fixed? | On the ticket's own tour | On the whole November feed | What is still wrong | Why UAT passed it | What we do Wednesday |
| CMS-4466 | One bad record stops the whole batch | Partly | T26422650 (E204825): the batch now finishes. The tour is dropped without a word and the board goes back to showing his 22 Nov time, 13:40, from the tour before. | All 3 bad records since 1 Nov let the batch finish. All 3 tours vanish from the results: two resends (T26419302, T26420838) and one overlap (T26422650). | 9.1: a resend should be ignored and the tour worked out. HF3 loses the tour (D5).<br>9.2: an overlap should put the employee on HOLD with no time showing. HF3 leaves the old time up and names nobody in the log (D6).<br>Dropped tours never reach the month counters. | TC-26 and TC-27 looked for "batch completes, no ERROR line". The run log shows the loss: 1,872 tours read, 1,871 written. TC-29 read 1,872 and wrote 1,870. | Leave at Y. It ends the paper outages. Desk rule 4 covers the employee; Crew Systems watches read against written in the log. |
| CMS-4471 | Hours wrong over the clock change and across the time line | Yes, except one hour a year | T26418552: time on duty 10:52, was 9:52. Right.<br>T26420344: 12:16 and EXCESS, was 11:16. Right. | 1,675 tours crossed a time line or the clock change and had hours wrong on wall time. HF3 gets the hours right on every one outside the repeated hour. | The repeated hour, 01:00 to 01:59 on the first Sunday of November. HF3 ignores the D/S indicator, so 17 tours on 1 Nov come out an hour wrong (D9). Not again until 7 November 2027. | TC-01, TC-02 and TC-05 cross the change but none starts or ends inside the repeated hour. | Leave at Y. Nothing to do by hand. Needs fixing before November 2027. |
| CMS-4388 | Interim release counted as off duty when it should not be | Partly | T26417839: time on duty 12:20, was 8:45. Right. | 462 tours have an interim that must count. 452 right, 10 wrong. | 5.2 also needs 4 hours clear of any carrier contact. HF3 never looks at contacts during an interim (D8). Time on duty is short by the whole interim on all 10, and 8 of them are published too early, by up to 2:42. | TC-06 to TC-09 test length and terminal. None has a call in the interim. | Leave at Y. Desk rule 3. |
| CMS-4402 | No extra rest after a long tour with a van ride | Yes | T26417250: rest 12:56, available 07:32. Was 10:00 and 04:36. Right. | 755 tours have limbo time and go over 12 hours in total. Rest is right on 746. The other 9 are wrong for reasons on other tickets (6 repeated hour, 2 seventh day, 1 broken interim). | Nothing on its own. It does not carry over into CMS-4415: see that line. | Passed correctly. TC-10 to TC-13 are good tests. | Leave at Y. |
| CMS-4415 | Calls to crews on rest are not picked up | Partly | T26417208: available 05:00, was 22:24. Right, because his rest is exactly 10 hours. | 116 tours had a carrier call before rest was complete. With a 10-hour rest, 91 of 92 right. With a longer rest, 0 of 24 right. | 7.3: the employee needs ALL the rest again, extra included. HF3 restarts 10 hours only, and only looks for calls in the first 10 hours (D7). Early by up to 12:11.<br>Overlapping calls can also be missed (D12). | TC-14 to TC-18 were run with HF3\_LIMBO\_REST at N, so no test had a rest longer than 10 hours. | Leave at Y. Desk rule 2. |
| CMS-4430 | Seventh day gets 48 hours, not 72 | No | T26419053 (E210763) as it ships: day 2, rest 10:00, available 4 Nov 13:00. Should be day 7, 72:00, 7 Nov 02:53. Today's engine gives 48:00, so HF3 as shipped is worse on this ticket's own tour. | As it ships, 9 of 10 seventh-day tours do not get 72 hours, and 32 of 153 sixth-day tours that are right today do not get 48. 82 tours get 48 or 72 that is not due. | With HF3\_UTC on, the day changes at midnight UTC, which is 18:00 Central and 19:00 Eastern. Evening starts land on the wrong day (D1). The 72 works only with HF3\_UTC off, and then hours across the time line are wrong again. | TC-22 to TC-25 all start at 08:00 and were run with HF3\_UTC at N. The fault needs both switches on. | Set to N. Day count and the 48 hours are then right on every tour. All seventh days get 48, so desk rule 1 gives the 72. |
| CMS-4459 | Month-end tour all lands in the old month | No, the line is in the wrong place | T26418507 (E204825): all 558 minutes go to November. Should be 253 in October, 305 in November. | Replaying 31 October: 111 employees have up to 5:00 of October time put in November. Nobody is short because of the split. | With HF3\_UTC on, the month changes at midnight UTC: 18:00 Central, 19:00 Eastern on 30 November (D10). | TC-19 to TC-21 were run with HF3\_UTC at N. | Leave at Y. It errs toward stopping an employee early, never late. At N, December would start short for everyone who works over midnight. Correct the December counters in the 9 December window. |

**Sheet: HF3 defects**

| What HF3 gets wrong |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For Andrew Foster at Kestner. D1 to D3 are the ones that stop HF3 going in as it ships. Feed rows for each case are on the next sheet, ready to paste into a feed file. "Shipped" is no switches section and no avail\_snap\_min. "Ours" is HF3\_CONSEC7 N, the rest Y, avail\_snap\_min 1. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Ticket or area | Weight | Spec | What HF3 does | Where in the code | Example | Settings | HF3 gives | Should be | In the November feed | How we cover it |
| D1 | CMS-4430 with CMS-4471 | Serious | 3.4, 7.4 | Counts consecutive days by UTC date once HF3\_UTC and HF3\_CONSEC7 are both Y. A start after 18:00 Central (19:00 Eastern) counts as the next day. Streaks break or run on by mistake. The release notes say the switches do not depend on each other. | day\_number(): d = tour.start.date() | D1a: E211783, T26422591, seventh day, released Toledo 23 Nov 04:21.<br>D1b: E216156, T26419198, fifth day, released Blue Island 4 Nov 20:55. | Shipped | D1a: day 2, rest 10:00, available 23 Nov 14:15.<br>D1b: day 7, rest 72:00, available 7 Nov 21:00. | D1a: day 7, rest 72:00, available 26 Nov 04:21.<br>D1b: day 5, rest 10:00, available 5 Nov 06:55. | 41 tours short of their 48 or 72 hours, by up to 62 hours. 82 given 48 or 72 that was not due. | HF3\_CONSEC7 = N. Then D1a still gets 48 hours, not 72: desk rule 1. |
| D2 | Not in the notes | Serious | 3.3 | Rounds availability to the nearest 15 minutes unless the config has avail\_snap\_min. Our production config does not have it, the UAT one does. Neither the setting nor the rounding is in the release notes. | snap(): cfg.get("avail\_snap\_min", 15) | Yard tour at BLU, 07:00 to 15:07. | Shipped | Available 01:00 | Available 01:07 | 1,885 tours released 1 minute to 7 minutes early; about as many late. | avail\_snap\_min = 1 in the production config. |
| D3 | Back-out | Serious | 2 | Rewrites the counters file in minutes (mtd\_min). 7.4.2 reads the third column as hours whatever the heading says, so every total is 60 times too big. The notes say there is nothing to convert and back-out is only a file name. | save\_counters(), load\_counters() | Run HF3 once, then 7.4.2 on the counters file it leaves. | Any | All 256 employees at STOP, available 1 Dec 00:00 | Nobody at STOP | All 256 | Back-out steps in the memo: restore the saved file in hours, first run from 24 Nov 00:00. |
| D4 | Month counters | Serious | 8.1 | Takes the 7.4.2 month totals as they stand. Those were built with the faults HF3 corrects, so the 276-hour stop would come days late. The notes say "nothing to convert". | load\_counters() | E205927, month to 23 Nov. | Any | 166:35 | 228:33 | 136 of 256 employees short, by up to 61:58. 12 are an hour over. | Corrected counters file goes in with the change. See "Month counters". |
| D5 | CMS-4466 | Serious | 9.1 | A segment sent twice is treated as an overlap and the whole tour is dropped: no result, nothing in the month, and the day count restarts. | run(): except HOSDataError, continue. No check for repeats. | E217650, T26419302, segment 2 sent twice. | Ours | No row for the tour. Board shows 4 Nov 21:21 from the tour before. Month short by 13:36. | Tour worked out: time on duty 11:12, limbo 2:24, rest 11:36 | 2 resends: T26419302 and T26420838 | Take second copies out of the feed, as now. Desk rule 4 until that is done. |
| D6 | CMS-4466 | Serious | 9.2 | An overlapping tour is skipped and the employee is not put on HOLD. The time from the earlier tour stays on the board, and later tours are published as normal. Logged at debug level, which the batch does not print. | run(): log.debug("record set aside") | E204825, T26422650. TRN ends 08:54, WTG starts 08:16. | Ours | Board shows available 22 Nov 13:40, from T26422404 | HOLD, no availability | 1, not yet settled | Desk rule 4, and the manual hold on E204825 stays. |
| D7 | CMS-4415 with CMS-4402 | Serious | 7.3 | After a carrier call HF3 gives back 10 hours, not the full rest with the extra under 7.2. It also only looks for calls in the first 10 hours, so a call in hour 11 of a 12-hour rest is missed. | rest\_restart() and evaluate(): REST\_BASE used where the required rest should be | D7a: E204567, T26421345, rest 13:32, called 16 Nov 23:16 to 23:19.<br>D7b: E209434, T26419682, rest 10:47, two calls. | Ours | D7a: available 17 Nov 00:40, call missed.<br>D7b: available 8 Nov 06:53. | D7a: 17 Nov 12:51.<br>D7b: 8 Nov 07:40. | 24 of 24 tours with a long rest and a call. Early by up to 12:11. | Desk rule 2. |
| D8 | CMS-4388 with CMS-4415 | Serious | 5.2 | Does not look for carrier contact during an interim. An interim of 4 hours or more at a designated terminal is left out even when a call leaves no clear 4 hours. | duty\_minutes(): the INT branch | E219524, T26421478. | Ours | Time on duty 9:15, rest 10:00, available 17 Nov 12:09 | Time on duty 14:09, EXCESS, rest 12:09, available 17 Nov 14:18 | 10 tours with hours wrong, 8 of them published early, by up to 2:42. | Desk rule 3. |
| D9 | CMS-4471 | Not now | 3.1 | Ignores start\_ind and end\_ind. Times in the repeated hour on the November change are always taken as daylight time. A segment such as 01:50 D to 01:10 S looks backwards and the tour is dropped. | Clock.to\_line(): no fold set from the indicator | E207714, T26418490, released Galesburg 1 Nov 01:20 S. | Ours | Time on duty 7:46, available 10:20 | Time on duty 8:46, available 11:20 | 17 tours, all on 1 Nov. 13 early, 2 late, 2 with hours wrong only. | Cannot happen again until 7 Nov 2027. Those rests are long over. |
| D10 | CMS-4459 with CMS-4471 | Medium | 3.4, 8.2 | Splits the month at midnight UTC, not midnight at the reporting terminal. | post\_month(): first\_of\_next\_month(a) on the UTC line | D10a: E204825, T26418507, over 31 Oct.<br>D10b: yard at BLU, 30 Nov 15:00 to 23:00. | Ours | D10a: Oct 0, Nov 558 min.<br>D10b: Nov 180, Dec 300. | D10a: Oct 253, Nov 305.<br>D10b: Nov 480, Dec 0. | 111 employees over for November by up to 5:00. On 30 Nov it will be up to 6:00. | Errs to the safe side. Correct December counters in the 9 Dec window. |
| D11 | Rest | Medium | 7.5 | Works out each tour alone. Rules class or paperwork during a 48 or 72 ends it: the board shows 10 hours after the class. Today's engine does the same. | evaluate(): no carry-over from the tour before | Six day shifts at BLU, then a rules class 09:00 to 11:00 on the next day. | Ours | Available 15 Nov 21:00 | Available 16 Nov 16:00 | None yet | Do not call anyone to rules class during a 48 or 72. My reading of 7.5; Earl to confirm. |
| D12 | CMS-4415 | Low | 7.3 | Skips a call that starts before the last one ended, even if it ends later. | rest\_restart(): begin &lt;= c.start | Calls 19:00 to 19:10 and 19:05 to 19:20. | Ours | Available 05:10 | Available 05:20 | None | Nothing. Minutes at most. |
| D13 | CMS-4466 | Low | 9 | A row with a terminal that is not in the config stops the whole batch with a Python error, HF3\_TOLERANT or not. 7.4.2 did not mind. | Clock.to\_line(): KeyError | Second tour ends at "ZZZ". | Ours | Batch stops, KeyError | Other employees still published | None. All 14 terminals are in the config. | Add a terminal to the config before it is used. |
| D14 | Month | Low | 3.4, 8.3 | Lifts STOP at midnight at the release terminal. By 3.4 the month ends by the clock where the tour reported. Today's engine does the same. | evaluate(): clock.to\_line(..., tour.release\_term) | At 270:00, then TRN BLU 30 Nov 04:00 to TOL 13:00. | Ours | Available 1 Dec 00:00 at Toledo | Available 1 Dec 01:00 at Toledo (midnight at Blue Island) | None | Only for an employee at STOP who ends the month across the time line. My reading; Earl to confirm. |
| One question for Kestner and Miguel: --since is compared with the release time on the wall at the release terminal, not a fixed moment. An Eastern tour released at 10:05 (09:05 Central) is later than "09:15", so it could be counted again by the next few batches. Both builds work this way. The live … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Feed rows for Kestner**

| Feed rows for each case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Real rows from our feed, or small made-up cases (employee E900001). One case is one feed file: filter on Case, copy the fourteen feed columns, save as CSV. Leave --since off. The roster needs one line with the home terminal shown. D14 starts with 270:00 in the November counter. D3 and D4 need no … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Settings | Home | rec\_id | emp\_id | tour\_id | seq | act | start\_local | start\_ind | start\_term | end\_local | end\_ind | end\_term | job\_symbol | init\_by |
| D1a | As shipped | TOL | 88231101 | E211783 | T26421339 | 1 | TRN | 2026-11-16 00:50 | S | BLU | 2026-11-16 11:01 | S | TOL | M370 |   |
| D1a | As shipped | TOL | 88231961 | E211783 | T26421552 | 1 | DHT | 2026-11-17 06:50 | S | TOL | 2026-11-17 07:57 | S | TOL | Q289 |   |
| D1a | As shipped | TOL | 88231962 | E211783 | T26421552 | 2 | TRN | 2026-11-17 07:57 | S | TOL | 2026-11-17 14:05 | S | BLU | Q289 |   |
| D1a | As shipped | TOL | 88232625 | E211783 | T26421729 | 1 | TRN | 2026-11-18 03:52 | S | BLU | 2026-11-18 13:57 | S | TOL | M380 |   |
| D1a | As shipped | TOL | 88233727 | E211783 | T26421991 | 1 | TRN | 2026-11-19 10:23 | S | TOL | 2026-11-19 21:53 | S | BLU | Q198 |   |
| D1a | As shipped | TOL | 88234435 | E211783 | T26422166 | 1 | TRN | 2026-11-20 14:45 | S | BLU | 2026-11-20 22:26 | S | TOL | M189 |   |
| D1a | As shipped | TOL | 88235422 | E211783 | T26422413 | 1 | TRN | 2026-11-21 21:56 | S | TOL | 2026-11-22 05:56 | S | BLU | Q342 |   |
| D1a | As shipped | TOL | 88236089 | E211783 | T26422591 | 1 | TRN | 2026-11-22 20:18 | S | BLU | 2026-11-23 04:21 | S | TOL | M302 |   |
| D1b | As shipped | BLU | 88217456 | E216156 | T26417941 | 1 | TRN | 2026-10-28 22:48 | D | FTW | 2026-10-29 06:06 | D | BLU | Q208 |   |
| D1b | As shipped | BLU | 88218236 | E216156 | T26418131 | 1 | TRN | 2026-10-29 19:39 | D | BLU | 2026-10-30 07:05 | D | FTW | K179 |   |
| D1b | As shipped | BLU | 88219397 | E216156 | T26418409 | 1 | TRN | 2026-10-31 03:44 | D | FTW | 2026-10-31 14:10 | D | GSH | Q386 |   |
| D1b | As shipped | BLU | 88219399 | E216156 | T26418409 | 2 | WTG | 2026-10-31 14:10 | D | GSH | 2026-10-31 14:49 | D | GSH | Q386 |   |
| D1b | As shipped | BLU | 88219400 | E216156 | T26418409 | 3 | DHR | 2026-10-31 14:49 | D | GSH | 2026-10-31 15:18 | D | BLU | Q386 |   |
| D1b | As shipped | BLU | 88220188 | E216156 | T26418607 | 1 | TRN | 2026-11-01 05:53 | S | BLU | 2026-11-01 17:18 | S | FTW | K339 |   |
| D1b | As shipped | BLU | 88220868 | E216156 | T26418794 | 1 | TRN | 2026-11-02 06:03 | S | FTW | 2026-11-02 16:42 | S | GSH | Q312 |   |
| D1b | As shipped | BLU | 88220869 | E216156 | T26418794 | 2 | WTG | 2026-11-02 16:42 | S | GSH | 2026-11-02 17:46 | S | GSH | Q312 |   |
| D1b | As shipped | BLU | 88220876 | E216156 | T26418794 | 3 | DHR | 2026-11-02 17:46 | S | GSH | 2026-11-02 18:03 | S | BLU | Q312 |   |
| D1b | As shipped | BLU | 88221713 | E216156 | T26419007 | 1 | TRN | 2026-11-03 09:25 | S | BLU | 2026-11-03 21:00 | S | FTW | K312 |   |
| D1b | As shipped | BLU | 88222462 | E216156 | T26419198 | 1 | TRN | 2026-11-04 12:19 | S | FTW | 2026-11-04 20:55 | S | BLU | Q300 |   |
| D2 | As shipped | BLU | 90000001 | E900001 | T90000001 | 1 | YRD | 2026-11-10 07:00 | S | BLU | 2026-11-10 15:07 | S | BLU | TEST |   |
| D5 | Recommended | BLU | 88222043 | E217650 | T26419087 | 1 | TRN | 2026-11-03 16:23 | S | TOL | 2026-11-04 02:36 | S | PTG | Q379 |   |
| D5 | Recommended | BLU | 88222044 | E217650 | T26419087 | 2 | WTG | 2026-11-04 02:36 | S | PTG | 2026-11-04 04:38 | S | PTG | Q379 |   |
| D5 | Recommended | BLU | 88222045 | E217650 | T26419087 | 3 | DHR | 2026-11-04 04:38 | S | PTG | 2026-11-04 07:22 | S | BLU | Q379 |   |
| D5 | Recommended | BLU | 88222857 | E217650 | T26419302 | 1 | DHT | 2026-11-04 20:48 | S | BLU | 2026-11-04 21:40 | S | BLU | M209 |   |
| D5 | Recommended | BLU | 88222864 | E217650 | T26419302 | 2 | TRN | 2026-11-04 21:40 | S | BLU | 2026-11-05 09:00 | S | GSH | M209 |   |
| D5 | Recommended | BLU | 88222865 | E217650 | T26419302 | 3 | WTG | 2026-11-05 09:00 | S | GSH | 2026-11-05 09:54 | S | GSH | M209 |   |
| D5 | Recommended | BLU | 88222867 | E217650 | T26419302 | 4 | DHR | 2026-11-05 09:54 | S | GSH | 2026-11-05 11:24 | S | TOL | M209 |   |
| D5 | Recommended | BLU | 88222903 | E217650 | T26419302 | 2 | TRN | 2026-11-04 21:40 | S | BLU | 2026-11-05 09:00 | S | GSH | M209 |   |
| D6 | Recommended | GAL | 88235402 | E204825 | T26422404 | 1 | TRN | 2026-11-21 19:39 | S | GAL | 2026-11-22 03:40 | S | BLU | Q234 |   |
| D6 | Recommended | GAL | 88236275 | E204825 | T26422650 | 1 | TRN | 2026-11-22 22:36 | S | BLU | 2026-11-23 08:54 | S | KEW | G357 |   |
| D6 | Recommended | GAL | 88236278 | E204825 | T26422650 | 2 | WTG | 2026-11-23 08:16 | S | KEW | 2026-11-23 10:38 | S | KEW | G357 |   |
| D6 | Recommended | GAL | 88236279 | E204825 | T26422650 | 3 | DHR | 2026-11-23 10:38 | S | KEW | 2026-11-23 12:54 | S | GAL | G357 |   |
| D7a | Recommended | BLU | 88231110 | E204567 | T26421345 | 1 | DHT | 2026-11-15 20:36 | S | TOL | 2026-11-15 21:50 | S | TOL | Q308 |   |
| D7a | Recommended | BLU | 88231111 | E204567 | T26421345 | 2 | TRN | 2026-11-15 21:50 | S | TOL | 2026-11-16 08:32 | S | GSH | Q308 |   |
| D7a | Recommended | BLU | 88231112 | E204567 | T26421345 | 3 | WTG | 2026-11-16 08:32 | S | GSH | 2026-11-16 10:11 | S | GSH | Q308 |   |
| D7a | Recommended | BLU | 88231113 | E204567 | T26421345 | 4 | DHR | 2026-11-16 10:11 | S | GSH | 2026-11-16 11:08 | S | BLU | Q308 |   |
| D7a | Recommended | BLU | 88231495 | E204567 |   |   | CNT | 2026-11-16 22:17 | S | BLU | 2026-11-16 22:19 | S | BLU |   | C |
| D7a | Recommended | BLU | 88231568 | E204567 |   |   | CNT | 2026-11-16 23:16 | S | BLU | 2026-11-16 23:19 | S | BLU |   | C |
| D7b | Recommended | TOL | 88224489 | E209434 | T26419682 | 1 | TRN | 2026-11-07 00:17 | S | BUF | 2026-11-07 10:00 | S | ERI | M124 |   |
| D7b | Recommended | TOL | 88224496 | E209434 | T26419682 | 2 | WTG | 2026-11-07 10:00 | S | ERI | 2026-11-07 10:50 | S | ERI | M124 |   |
| D7b | Recommended | TOL | 88224498 | E209434 | T26419682 | 3 | DHR | 2026-11-07 10:50 | S | ERI | 2026-11-07 13:04 | S | TOL | M124 |   |
| D7b | Recommended | TOL | 88224777 | E209434 |   |   | CNT | 2026-11-07 19:25 | S | TOL | 2026-11-07 19:33 | S | TOL |   | C |
| D7b | Recommended | TOL | 88224833 | E209434 |   |   | CNT | 2026-11-07 20:49 | S | TOL | 2026-11-07 20:53 | S | TOL |   | C |
| D8 | Recommended | GAL | 88231490 | E219524 |   |   | CNT | 2026-11-16 20:22 | S | CHM | 2026-11-16 20:28 | S | CHM |   | C |
| D8 | Recommended | GAL | 88231689 | E219524 | T26421478 | 1 | TRN | 2026-11-16 12:00 | S | GAL | 2026-11-16 16:45 | S | CHM | L-553 |   |
| D8 | Recommended | GAL | 88231690 | E219524 | T26421478 | 2 | INT | 2026-11-16 16:45 | S | CHM | 2026-11-16 21:39 | S | CHM | L-553 |   |
| D8 | Recommended | GAL | 88231691 | E219524 | T26421478 | 3 | TRN | 2026-11-16 21:39 | S | CHM | 2026-11-17 02:09 | S | GAL | L-553 |   |
| D9 | Recommended | GAL | 88219734 | E207714 | T26418490 | 1 | TRN | 2026-10-31 12:12 | D | GAL | 2026-10-31 16:22 | D | CHM | L-551 |   |
| D9 | Recommended | GAL | 88219736 | E207714 | T26418490 | 2 | INT | 2026-10-31 16:22 | D | CHM | 2026-10-31 21:44 | D | CHM | L-551 |   |
| D9 | Recommended | GAL | 88219737 | E207714 | T26418490 | 3 | TRN | 2026-10-31 21:44 | D | CHM | 2026-11-01 01:20 | S | GAL | L-551 |   |
| D10a | Recommended | GAL | 88219796 | E204825 | T26418507 | 1 | TRN | 2026-10-31 19:47 | D | GAL | 2026-11-01 04:05 | S | BLU | Q371 |   |
| D10b | Recommended | BLU | 90000001 | E900001 | T90000001 | 1 | YRD | 2026-11-30 15:00 | S | BLU | 2026-11-30 23:00 | S | BLU | TEST |   |
| D11 | Recommended | BLU | 90000001 | E900001 | T90000001 | 1 | YRD | 2026-11-09 08:00 | S | BLU | 2026-11-09 16:00 | S | BLU | TEST |   |
| D11 | Recommended | BLU | 90000002 | E900001 | T90000002 | 1 | YRD | 2026-11-10 08:00 | S | BLU | 2026-11-10 16:00 | S | BLU | TEST |   |
| D11 | Recommended | BLU | 90000003 | E900001 | T90000003 | 1 | YRD | 2026-11-11 08:00 | S | BLU | 2026-11-11 16:00 | S | BLU | TEST |   |
| D11 | Recommended | BLU | 90000004 | E900001 | T90000004 | 1 | YRD | 2026-11-12 08:00 | S | BLU | 2026-11-12 16:00 | S | BLU | TEST |   |
| D11 | Recommended | BLU | 90000005 | E900001 | T90000005 | 1 | YRD | 2026-11-13 08:00 | S | BLU | 2026-11-13 16:00 | S | BLU | TEST |   |

… (8 more rows and more columns in the original file)

**Sheet: November early starts**

| On duty in November before rest was up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For Earl Woods. Every tour that reported 1 to 23 November less than the required rest after the tour before it, where today's engine (7.4.2) had already shown the employee as available. All times are wall time at the terminal. In none of the 134 was anyone called before the engine's own time, so … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Employee | Tour started early | Reported | At | Rest was up | Minutes short | Short (h:mm) | Engine said available | Tour before it | Released | Rest needed (h:mm) | Main reason | Also | Craft | Pool | Home |
| E210987 | T26418566 | 2026-11-01 03:04 | BLU | 2026-11-01 07:09 | 245 | 4:05:00 | 2026-11-01 01:01 | T26418406 | 2026-10-31 15:01 | 10:00:00 | Our call during rest not seen |   | CON | BT | BLU |
| E207067 | T26418672 | 2026-11-01 14:26 | BLU | 2026-11-01 14:41 | 15 | 0:15:00 | 2026-11-01 11:35 | T26418494 | 2026-11-01 01:35 | 13:06:00 | Waiting and van time left out of the rest | Clock change or time line | CON | BT | BLU |
| E213369 | T26418671 | 2026-11-01 15:53 | GAL | 2026-11-01 16:25 | 32 | 0:32:00 | 2026-11-01 11:52 | T26418498 | 2026-11-01 01:52 | 14:33:00 | Waiting and van time left out of the rest | Clock change or time line | CON | GB | GAL |
| E206253 | T26418734 | 2026-11-01 21:30 | BLU | 2026-11-02 01:16 | 226 | 3:46:00 | 2026-11-01 21:23 | T26418560 | 2026-11-01 11:23 | 13:53:00 | Waiting and van time left out of the rest | Clock change or time line | CON | GB | GAL |
| E204776 | T26418800 | 2026-11-02 05:30 | TOL | 2026-11-02 06:00 | 30 | 0:30:00 | 2026-11-02 04:15 | T26418619 | 2026-11-01 18:15 | 11:45:00 | Short or undesignated interim treated as off duty | Waiting and van time left out of the rest | CON | L-WAU | TOL |
| E209862 | T26418817 | 2026-11-02 10:07 | BLU | 2026-11-02 11:22 | 75 | 1:15:00 | 2026-11-02 01:28 | T26418599 | 2026-11-01 15:28 | 10:00:00 | Our call during rest not seen |   | CON | BT | BLU |
| E204776 | T26418998 | 2026-11-03 05:34 | TOL | 2026-11-03 07:18 | 104 | 1:44:00 | 2026-11-03 05:24 | T26418800 | 2026-11-02 19:24 | 11:54:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-WAU | TOL |
| E218786 | T26418977 | 2026-11-03 06:00 | TOL | 2026-11-03 08:07 | 127 | 2:07:00 | 2026-11-03 01:03 | T26418759 | 2026-11-02 15:03 | 10:00:00 | Our call during rest not seen |   | ENG | L-WAU | TOL |
| E214537 | T26418996 | 2026-11-03 06:00 | BLU | 2026-11-03 06:40 | 40 | 0:40:00 | 2026-11-03 05:05 | T26418806 | 2026-11-02 19:05 | 11:35:00 | Short or undesignated interim treated as off duty | Waiting and van time left out of the rest | CON | L-KEW | BLU |
| E204776 | T26419143 | 2026-11-04 05:30 | TOL | 2026-11-04 06:14 | 44 | 0:44:00 | 2026-11-04 04:54 | T26418998 | 2026-11-03 18:54 | 11:20:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-WAU | TOL |
| E207402 | T26419178 | 2026-11-04 09:23 | TOL | 2026-11-04 10:37 | 74 | 1:14:00 | 2026-11-04 07:35 | T26419012 | 2026-11-03 21:35 | 13:02:00 | Waiting and van time left out of the rest |   | ENG | TU | TOL |
| E207425 | T26419241 | 2026-11-04 11:30 | GAL | 2026-11-04 16:22 | 292 | 4:52:00 | 2026-11-04 08:10 | T26419019 | 2026-11-03 22:10 | 10:00:00 | Our call during rest not seen |   | CON | L-CHM | GAL |
| E217650 | T26419302 | 2026-11-04 20:48 | BLU | 2026-11-04 21:21 | 33 | 0:33:00 | 2026-11-04 17:22 | T26419087 | 2026-11-04 07:22 | 13:59:00 | Waiting and van time left out of the rest | Clock change or time line | ENG | BT | BLU |
| E214228 | T26419331 | 2026-11-05 00:13 | TOL | 2026-11-05 01:45 | 92 | 1:32:00 | 2026-11-04 23:46 | T26419119 | 2026-11-04 13:46 | 11:59:00 | Waiting and van time left out of the rest |   | ENG | TU | TOL |
| E217572 | T26419319 | 2026-11-05 03:47 | BLU | 2026-11-05 09:59 | 372 | 6:12:00 | 2026-11-05 01:42 | T26419147 | 2026-11-04 15:42 | 10:00:00 | Our call during rest not seen |   | CON | BF | BLU |
| E209175 | T26419377 | 2026-11-05 05:30 | BLU | 2026-11-05 05:34 | 4 | 0:04:00 | 2026-11-05 04:32 | T26419179 | 2026-11-04 18:32 | 11:02:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E213377 | T26419371 | 2026-11-05 05:45 | BLU | 2026-11-05 06:34 | 49 | 0:49:00 | 2026-11-05 02:18 | T26419157 | 2026-11-04 16:18 | 10:00:00 | Our call during rest not seen |   | CON | L-KEW | BLU |
| E215629 | T26419335 | 2026-11-05 06:00 | BLU | 2026-11-05 07:30 | 90 | 1:30:00 | 2026-11-05 05:30 | T26419190 | 2026-11-04 19:30 | 12:00:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E204102 | T26419513 | 2026-11-06 01:08 | TOL | 2026-11-06 03:48 | 160 | 2:40:00 | 2026-11-05 17:47 | T26419275 | 2026-11-05 07:47 | 11:26:00 | Our call during rest not seen | Waiting and van time left out of the rest | CON | BT | BLU |
| E210763 | T26419531 | 2026-11-06 04:44 | TOL | 2026-11-07 02:53 | 1329 | 22:09:00 | 2026-11-06 02:53 | T26419053 | 2026-11-04 02:53 | 3 days, 0:00:00 | Seventh day given 48 hours, not 72 |   | CON | TU | TOL |
| E214228 | T26419532 | 2026-11-06 05:03 | BUF | 2026-11-06 05:07 | 4 | 0:04:00 | 2026-11-06 01:40 | T26419331 | 2026-11-05 15:40 | 13:27:00 | Waiting and van time left out of the rest |   | ENG | TU | TOL |
| E205927 | T26419533 | 2026-11-06 05:30 | TOL | 2026-11-06 06:18 | 48 | 0:48:00 | 2026-11-06 04:54 | T26419362 | 2026-11-05 18:54 | 11:24:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-WAU | TOL |
| E218786 | T26419516 | 2026-11-06 06:09 | TOL | 2026-11-06 08:08 | 119 | 1:59:00 | 2026-11-06 06:04 | T26419374 | 2026-11-05 20:04 | 12:04:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-WAU | TOL |
| E206787 | T26419554 | 2026-11-06 05:30 | BLU | 2026-11-06 07:28 | 118 | 1:58:00 | 2026-11-06 05:29 | T26419376 | 2026-11-05 19:29 | 11:59:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-KEW | BLU |
| E213377 | T26419553 | 2026-11-06 05:30 | BLU | 2026-11-06 05:47 | 17 | 0:17:00 | 2026-11-06 04:46 | T26419371 | 2026-11-05 18:46 | 11:01:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-KEW | BLU |
| E209175 | T26419564 | 2026-11-06 05:51 | BLU | 2026-11-06 07:56 | 125 | 2:05:00 | 2026-11-06 05:43 | T26419377 | 2026-11-05 19:43 | 12:13:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E210969 | T26419581 | 2026-11-06 11:48 | GAL | 2026-11-06 13:50 | 122 | 2:02:00 | 2026-11-06 11:40 | T26419428 | 2026-11-06 01:40 | 12:10:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-CHM | GAL |
| E219737 | T26419671 | 2026-11-06 21:47 | BLU | 2026-11-06 23:59 | 132 | 2:12:00 | 2026-11-06 21:45 | T26419500 | 2026-11-06 11:45 | 12:14:00 | Waiting and van time left out of the rest | Clock change or time line | CON | BF | BLU |
| E214837 | T26419681 | 2026-11-06 22:59 | BLU | 2026-11-06 23:02 | 3 | 0:03:00 | 2026-11-06 22:55 | T26419506 | 2026-11-06 12:55 | 10:07:00 | Waiting and van time left out of the rest | Clock change or time line | ENG | BT | BLU |
| E211461 | T26419693 | 2026-11-07 05:51 | TOL | 2026-11-07 07:56 | 125 | 2:05:00 | 2026-11-07 05:43 | T26419552 | 2026-11-06 19:43 | 12:13:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-WAU | TOL |
| E209862 | T26419718 | 2026-11-07 05:14 | BLU | 2026-11-07 06:44 | 90 | 1:30:00 | 2026-11-07 05:03 | T26419556 | 2026-11-06 19:03 | 11:41:00 | Waiting and van time left out of the rest | Clock change or time line | CON | BT | BLU |
| E206787 | T26419740 | 2026-11-07 05:30 | BLU | 2026-11-07 06:22 | 52 | 0:52:00 | 2026-11-07 04:56 | T26419554 | 2026-11-06 18:56 | 11:26:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-KEW | BLU |
| E213377 | T26419747 | 2026-11-07 05:45 | BLU | 2026-11-07 05:56 | 11 | 0:11:00 | 2026-11-07 04:43 | T26419553 | 2026-11-06 18:43 | 11:13:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-KEW | BLU |
| E209175 | T26419730 | 2026-11-07 06:11 | BLU | 2026-11-07 08:29 | 138 | 2:18:00 | 2026-11-07 06:10 | T26419564 | 2026-11-06 20:10 | 12:19:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E212339 | T26419737 | 2026-11-07 09:42 | BLU | 2026-11-07 11:59 | 137 | 2:17:00 | 2026-11-07 05:27 | T26419558 | 2026-11-06 19:27 | 11:31:00 | Our call during rest not seen | Waiting and van time left out of the rest; Clock change or time line | CON | BT | BLU |
| E214753 | T26419787 | 2026-11-07 15:10 | TOL | 2026-11-07 15:24 | 14 | 0:14:00 | 2026-11-07 13:21 | T26419623 | 2026-11-07 03:21 | 12:03:00 | Waiting and van time left out of the rest |   | CON | BT | BLU |
| E207067 | T26419820 | 2026-11-07 20:42 | BLU | 2026-11-08 04:41 | 479 | 7:59:00 | 2026-11-07 04:41 | T26419258 | 2026-11-05 04:41 | 3 days, 0:00:00 | Seventh day given 48 hours, not 72 |   | CON | BT | BLU |
| E209434 | T26419869 | 2026-11-08 01:41 | TOL | 2026-11-08 07:40 | 359 | 5:59:00 | 2026-11-07 23:04 | T26419682 | 2026-11-07 13:04 | 10:47:00 | Our call during rest not seen | Waiting and van time left out of the rest | CON | TU | TOL |
| E213377 | T26419911 | 2026-11-08 05:39 | BLU | 2026-11-08 07:17 | 98 | 1:38:00 | 2026-11-08 05:31 | T26419747 | 2026-11-07 19:31 | 11:46:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | CON | L-KEW | BLU |
| E207591 | T26419929 | 2026-11-08 06:22 | BLU | 2026-11-08 08:25 | 123 | 2:03:00 | 2026-11-07 23:14 | T26419690 | 2026-11-07 13:14 | 11:17:00 | Our call during rest not seen | Waiting and van time left out of the rest; Clock change or time line | ENG | BF | BLU |
| E209189 | T26419940 | 2026-11-08 11:32 | GAL | 2026-11-09 06:50 | 1158 | 19:18:00 | 2026-11-08 06:50 | T26419459 | 2026-11-06 06:50 | 3 days, 0:00:00 | Seventh day given 48 hours, not 72 |   | CON | GB | GAL |
| E213444 | T26420051 | 2026-11-09 00:48 | TOL | 2026-11-09 01:24 | 36 | 0:36:00 | 2026-11-08 22:18 | T26419866 | 2026-11-08 12:01 | 13:23:00 | Waiting and van time left out of the rest |   | CON | TU | TOL |
| E219110 | T26420085 | 2026-11-09 05:28 | TOL | 2026-11-09 09:19 | 231 | 3:51:00 | 2026-11-09 01:58 | T26419897 | 2026-11-08 15:58 | 10:00:00 | Our call during rest not seen |   | ENG | BT | BLU |
| E205615 | T26420075 | 2026-11-09 06:00 | BLU | 2026-11-09 06:40 | 40 | 0:40:00 | 2026-11-09 05:05 | T26419926 | 2026-11-08 19:05 | 11:35:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E209212 | T26420109 | 2026-11-09 06:00 | BLU | 2026-11-09 06:40 | 40 | 0:40:00 | 2026-11-09 05:05 | T26419927 | 2026-11-08 19:05 | 11:35:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E209457 | T26420106 | 2026-11-09 08:29 | TOL | 2026-11-10 04:25 | 1196 | 19:56:00 | 2026-11-09 04:25 | T26419626 | 2026-11-07 04:25 | 3 days, 0:00:00 | Seventh day given 48 hours, not 72 |   | ENG | TU | TOL |
| E207714 | T26420147 | 2026-11-09 11:30 | GAL | 2026-11-09 11:34 | 4 | 0:04:00 | 2026-11-09 10:32 | T26419972 | 2026-11-09 00:32 | 11:02:00 | Short or undesignated interim treated as off duty |   | ENG | L-CHM | GAL |
| E208330 | T26420120 | 2026-11-09 12:01 | BLU | 2026-11-09 12:27 | 26 | 0:26:00 | 2026-11-09 11:40 | T26419981 | 2026-11-09 01:40 | 10:47:00 | Waiting and van time left out of the rest | Clock change or time line | CON | BT | BLU |
| E206157 | T26420164 | 2026-11-09 16:48 | BLU | 2026-11-09 21:58 | 310 | 5:10:00 | 2026-11-09 13:12 | T26419989 | 2026-11-09 03:12 | 10:00:00 | Our call during rest not seen |   | CON | GB | GAL |
| E219766 | T26420174 | 2026-11-09 17:18 | GAL | 2026-11-09 17:42 | 24 | 0:24:00 | 2026-11-09 17:11 | T26420021 | 2026-11-09 07:11 | 10:31:00 | Waiting and van time left out of the rest |   | CON | GB | GAL |
| E205975 | T26420162 | 2026-11-09 18:37 | BUF | 2026-11-09 20:16 | 99 | 1:39:00 | 2026-11-09 16:29 | T26420002 | 2026-11-09 06:29 | 13:47:00 | Waiting and van time left out of the rest |   | ENG | TU | TOL |
| E204776 | T26420268 | 2026-11-10 06:00 | TOL | 2026-11-10 06:05 | 5 | 0:05:00 | 2026-11-10 03:33 | T26420089 | 2026-11-09 17:33 | 10:00:00 | Our call during rest not seen |   | CON | L-WAU | TOL |
| E217567 | T26420285 | 2026-11-10 05:30 | BLU | 2026-11-10 06:00 | 30 | 0:30:00 | 2026-11-10 05:00 | T26420104 | 2026-11-09 19:00 | 11:00:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E209212 | T26420277 | 2026-11-10 05:49 | BLU | 2026-11-10 07:36 | 107 | 1:47:00 | 2026-11-10 05:48 | T26420109 | 2026-11-09 19:48 | 11:48:00 | Waiting and van time left out of the rest | Short or undesignated interim treated as off duty | ENG | L-KEW | BLU |
| E219548 | T26420301 | 2026-11-10 08:13 | BLU | 2026-11-10 10:13 | 120 | 2:00:00 | 2026-11-10 01:00 | T26420072 | 2026-11-09 15:00 | 12:12:00 | Our call during rest not seen | Waiting and van time left out of the rest | CON | GB | GAL |
| E219524 | T26420353 | 2026-11-10 11:30 | GAL | 2026-11-10 19:10 | 460 | 7:40:00 | 2026-11-10 09:52 | T26420143 | 2026-11-09 23:52 | 10:00:00 | Our call during rest not seen |   | ENG | L-CHM | GAL |
| E216210 | T26420423 | 2026-11-11 02:54 | BLU | 2026-11-11 08:17 | 323 | 5:23:00 | 2026-11-10 21:12 | T26420226 | 2026-11-10 11:12 | 12:58:00 | Our call during rest not seen | Waiting and van time left out of the rest; Clock change or time line | CON | BT | BLU |

… (77 more rows in the original file)

**Sheet: By employee**

| The same list, one line per employee |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counts and minutes are taken from the sheet before. |   |   |   |   |   |   |   |
| Employee | Early starts | Minutes short, total | Worst, minutes | Tours started early | Craft | Pool | Home |
| E204776 | 9 | 436 | 135 | T26418800, T26418998, T26419143, T26420268, T26421028, T26421775, T26421958, T26422328, T26422493 | CON | L-WAU | TOL |
| E213377 | 9 | 452 | 135 | T26419371, T26419553, T26419747, T26419911, T26420853, T26421039, T26421221, T26422338, T26422514 | CON | L-KEW | BLU |
| E205927 | 8 | 550 | 116 | T26419533, T26420471, T26420664, T26420852, T26421019, T26422138, T26422519, T26422710 | ENG | L-WAU | TOL |
| E207067 | 5 | 745 | 479 | T26418672, T26419820, T26421249, T26421420, T26421840 | CON | BT | BLU |
| E209175 | 5 | 383 | 138 | T26419377, T26419564, T26419730, T26420841, T26421599 | ENG | L-KEW | BLU |
| E217567 | 4 | 236 | 97 | T26420285, T26421416, T26421774, T26422691 | ENG | L-KEW | BLU |
| E207591 | 3 | 199 | 123 | T26419929, T26421341, T26422497 | ENG | BF | BLU |
| E209212 | 3 | 187 | 107 | T26420109, T26420277, T26422145 | ENG | L-KEW | BLU |
| E209862 | 3 | 187 | 90 | T26418817, T26419718, T26422557 | CON | BT | BLU |
| E214537 | 3 | 213 | 111 | T26418996, T26421214, T26422699 | CON | L-KEW | BLU |
| E204102 | 2 | 259 | 160 | T26419513, T26421905 | CON | BT | BLU |
| E205055 | 2 | 1504 | 1306 | T26420665, T26421984 | CON | GB | GAL |
| E205975 | 2 | 382 | 283 | T26420162, T26421772 | ENG | TU | TOL |
| E206787 | 2 | 170 | 118 | T26419554, T26419740 | CON | L-KEW | BLU |
| E207714 | 2 | 25 | 21 | T26420147, T26421465 | ENG | L-CHM | GAL |
| E209434 | 2 | 419 | 359 | T26419869, T26420708 | CON | TU | TOL |
| E211985 | 2 | 15 | 14 | T26420599, T26420769 | CON | GB | GAL |
| E213369 | 2 | 493 | 461 | T26418671, T26420716 | CON | GB | GAL |
| E213444 | 2 | 38 | 36 | T26420051, T26420461 | CON | TU | TOL |
| E214228 | 2 | 96 | 92 | T26419331, T26419532 | ENG | TU | TOL |
| E214837 | 2 | 134 | 131 | T26419681, T26422507 | ENG | BT | BLU |
| E215629 | 2 | 178 | 90 | T26419335, T26421944 | ENG | L-KEW | BLU |
| E217650 | 2 | 137 | 104 | T26419302, T26421537 | ENG | BT | BLU |
| E218786 | 2 | 246 | 127 | T26418977, T26419516 | ENG | L-WAU | TOL |
| E219524 | 2 | 585 | 460 | T26420353, T26421657 | ENG | L-CHM | GAL |
| E204246 | 1 | 57 | 57 | T26420676 | ENG | TB | TOL |
| E204324 | 1 | 23 | 23 | T26420960 | ENG | GB | GAL |
| E205615 | 1 | 40 | 40 | T26420075 | ENG | L-KEW | BLU |
| E205789 | 1 | 61 | 61 | T26420734 | ENG | TB | TOL |
| E206003 | 1 | 53 | 53 | T26422696 | ENG | BT | BLU |
| E206157 | 1 | 310 | 310 | T26420164 | CON | GB | GAL |
| E206253 | 1 | 226 | 226 | T26418734 | CON | GB | GAL |
| E207402 | 1 | 74 | 74 | T26419178 | ENG | TU | TOL |
| E207425 | 1 | 292 | 292 | T26419241 | CON | L-CHM | GAL |
| E207600 | 1 | 16 | 16 | T26422518 | ENG | GB | GAL |
| E208182 | 1 | 51 | 51 | T26422169 | ENG | BT | BLU |
| E208330 | 1 | 26 | 26 | T26420120 | CON | BT | BLU |
| E208455 | 1 | 74 | 74 | T26422621 | CON | GB | GAL |
| E209171 | 1 | 36 | 36 | T26422045 | ENG | GB | GAL |
| E209189 | 1 | 1158 | 1158 | T26419940 | CON | GB | GAL |
| E209294 | 1 | 514 | 514 | T26422580 | ENG | TB | TOL |
| E209457 | 1 | 1196 | 1196 | T26420106 | ENG | TU | TOL |
| E209503 | 1 | 16 | 16 | T26420623 | CON | TB | TOL |
| E210204 | 1 | 377 | 377 | T26421410 | CON | BF | BLU |
| E210517 | 1 | 8 | 8 | T26420698 | ENG | TB | TOL |
| E210763 | 1 | 1329 | 1329 | T26419531 | CON | TU | TOL |
| E210969 | 1 | 122 | 122 | T26419581 | CON | L-CHM | GAL |
| E210987 | 1 | 245 | 245 | T26418566 | CON | BT | BLU |
| E211461 | 1 | 125 | 125 | T26419693 | CON | L-WAU | TOL |
| E212339 | 1 | 137 | 137 | T26419737 | CON | BT | BLU |
| E212342 | 1 | 56 | 56 | T26420779 | ENG | TB | TOL |
| E213175 | 1 | 337 | 337 | T26422577 | ENG | GB | GAL |
| E213198 | 1 | 12 | 12 | T26420917 | ENG | BT | BLU |
| E214191 | 1 | 26 | 26 | T26420842 | ENG | BT | BLU |
| E214194 | 1 | 20 | 20 | T26422290 | CON | GB | GAL |
| E214293 | 1 | 80 | 80 | T26420653 | ENG | BF | BLU |
| E214753 | 1 | 14 | 14 | T26419787 | CON | BT | BLU |

… (21 more rows in the original file)

**Sheet: Settings compared**

| What each way of running it would have done |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tours released 2 to 23 November: 4,087, not counting E204825's tour on hold. 1 November is left out because of the repeated hour. "Too early" is against the specification and before any desk check. |   |   |   |   |   |   |   |   |
| Way of running it | Tours | Published too early | of which 1 to 7 minutes | of which more than 7 minutes | Worst, hours early | Published more than 7 minutes late | Tours dropped | What it means |
| Today: 7.4.2 | 4087 | 803 | 31 | 772 | 24 | 58 | 0 | Cannot be covered by hand: about 36 a day. |
| HF3 as it ships: all seven on, 15-minute rounding | 4087 | 1857 | 1790 | 67 | 62.1 | 98 | 2 | Misses 48 and 72 hour rests. Clears people up to 62 hours early. |
| All seven on, rounding off | 4087 | 70 | 3 | 67 | 62 | 98 | 0 | Rounding gone. The day count fault stays. |
| RECOMMENDED: HF3\_CONSEC7 off, rounding off | 4087 | 41 | 3 | 38 | 24 | 0 | 0 | All 41 are caught by desk rules 1 to 3. Nothing is late. |
| Recommended, but HF3\_UTC also off | 4087 | 229 | 12 | 217 | 24 | 295 | 0 | Hours wrong on every tour across the time line. |
| Recommended, but HF3\_INTERIM also off | 4087 | 119 | 7 | 112 | 24 | 0 | 0 | Short and undesignated interims missed again. |
| Recommended, but HF3\_LIMBO\_REST also off | 4087 | 707 | 31 | 676 | 24 | 0 | 0 | No extra rest after van time again. |
| Recommended, but HF3\_CONTACT also off | 4087 | 123 | 1 | 122 | 24 | 0 | 0 | Carrier calls missed again. |
| HF3\_UTC off, the other six on, rounding off | 4087 | 219 | 12 | 207 | 13.1833 | 295 | 0 | 72 hours is right this way, but hours across the time line are not. |
| Recommended, 15-minute rounding left in | 4087 | 1890 | 1851 | 39 | 24.1 | 0 | 0 | Right rules, up to 7 minutes early on nearly half the tours. |
| HF3\_MONTH\_SPLIT does not change availability below 276 hours, so it is not in the table. On the 31 October boundary, Y puts up to 5:00 too much in the new month for 111 employees. N leaves up to 14 hours out of the new month for the 85 tours that crossed midnight. Y is the safer error. |   |   |   |   |   |   |   |   |
| HF3\_TOLERANT at N: the batch stops on the feed as it stands tonight, because of T26422650, and on every resend after that. |   |   |   |   |   |   |   |   |

**Sheet: Desk rules on November**

| The desk rules, tried on 2 to 23 November |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| For Evelyn Padilla. Every tour where a rule would have sent a caller to the paper, with HF3 on our settings. After the rules, all 4,087 tours come out at the specification's time. E206566 and E204825 are the two bad records under rule 4; E217650 on 5 November was a resend as well and is counted … |   |   |   |   |   |   |   |   |   |   |
| Released | At | Employee | Tour | Rule | HF3 board time | Right time | Minutes HF3 is early | Why | Day | By hand |
| 2026-11-03 11:47 | BLU | E208455 | T26418925 | 2 | 2026-11-04 04:26 | 2026-11-04 05:55 | 89 | Called during a rest longer than 10 hours | 2026-11-02 | 0 |
| 2026-11-04 01:53 | BLU | E218646 | T26419054 | 2 | 2026-11-04 12:45 | 2026-11-04 23:32 | 647 | Called during a rest longer than 10 hours | 2026-11-03 | 1 |
| 2026-11-04 02:53 | TOL | E210763 | T26419053 | 1 | 2026-11-06 02:53 | 2026-11-07 02:53 | 1440 | Seventh day, released home: 72 hours | 2026-11-04 | 3 |
| 2026-11-04 22:27 | GAL | E210969 | T26419214 | 3 | 2026-11-05 08:27 | 2026-11-05 08:27 | 0 | Call left no clear 4 hours in a long interim | 2026-11-05 | 5 |
| 2026-11-05 00:32 | GAL | E207425 | T26419241 | 3 | 2026-11-05 10:32 | 2026-11-05 11:34 | 62 | Call left no clear 4 hours in a long interim | 2026-11-06 | 5 |
| 2026-11-05 04:41 | BLU | E207067 | T26419258 | 1 | 2026-11-07 04:41 | 2026-11-08 04:41 | 1440 | Seventh day, released home: 72 hours | 2026-11-07 | 5 |
| 2026-11-05 07:47 | TOL | E204102 | T26419275 | 2 | 2026-11-06 02:22 | 2026-11-06 03:48 | 86 | Called during a rest longer than 10 hours | 2026-11-08 | 0 |
| 2026-11-05 11:24 | TOL | E217650 | T26419302 | 2 | 2026-11-06 00:48 | 2026-11-06 02:24 | 96 | Called during a rest longer than 10 hours | 2026-11-09 | 3 |
| 2026-11-05 13:36 | TOL | E204246 | T26419311 | 2 | 2026-11-06 07:38 | 2026-11-06 08:15 | 37 | Called during a rest longer than 10 hours | 2026-11-10 | 2 |
| 2026-11-06 06:50 | GAL | E209189 | T26419459 | 1 | 2026-11-08 06:50 | 2026-11-09 06:50 | 1440 | Seventh day, released home: 72 hours | 2026-11-11 | 0 |
| 2026-11-06 15:38 | GAL | E213131 | T26419530 | 2 | 2026-11-07 06:28 | 2026-11-07 07:01 | 33 | Called during a rest longer than 10 hours | 2026-11-12 | 1 |
| 2026-11-06 19:27 | BLU | E212339 | T26419558 | 2 | 2026-11-07 10:28 | 2026-11-07 11:59 | 91 | Called during a rest longer than 10 hours | 2026-11-13 | 1 |
| 2026-11-06 20:10 | BLU | E213371 | T26419565 | 2 | 2026-11-07 12:23 | 2026-11-07 14:21 | 118 | Called during a rest longer than 10 hours | 2026-11-14 | 2 |
| 2026-11-06 22:47 | GAL | E210969 | T26419581 | 3 | 2026-11-07 08:47 | 2026-11-07 08:47 | 0 | Call left no clear 4 hours in a long interim | 2026-11-15 | 2 |
| 2026-11-07 04:25 | TOL | E209457 | T26419626 | 1 | 2026-11-09 04:25 | 2026-11-10 04:25 | 1440 | Seventh day, released home: 72 hours | 2026-11-16 | 1 |
| 2026-11-07 13:04 | TOL | E209434 | T26419682 | 2 | 2026-11-08 06:53 | 2026-11-08 07:40 | 47 | Called during a rest longer than 10 hours | 2026-11-17 | 3 |
| 2026-11-07 13:14 | BLU | E207591 | T26419690 | 2 | 2026-11-08 07:08 | 2026-11-08 08:25 | 77 | Called during a rest longer than 10 hours | 2026-11-18 | 4 |
| 2026-11-07 13:49 | TOL | E212342 | T26419688 | 2 | 2026-11-08 05:40 | 2026-11-08 06:48 | 68 | Called during a rest longer than 10 hours | 2026-11-19 | 1 |
| 2026-11-07 21:59 | GAL | E207600 | T26419763 | 2 | 2026-11-08 10:46 | 2026-11-08 11:59 | 73 | Called during a rest longer than 10 hours | 2026-11-20 | 1 |
| 2026-11-09 00:32 | GAL | E207714 | T26419972 | 3 | 2026-11-09 10:32 | 2026-11-09 11:34 | 62 | Call left no clear 4 hours in a long interim | 2026-11-21 | 1 |
| 2026-11-09 12:39 | TOL | E204281 | T26420050 | 2 | 2026-11-10 06:47 | 2026-11-10 06:51 | 4 | Called during a rest longer than 10 hours | 2026-11-22 | 0 |
| 2026-11-09 15:00 | BLU | E219548 | T26420072 | 2 | 2026-11-10 08:01 | 2026-11-10 10:13 | 132 | Called during a rest longer than 10 hours | 2026-11-23 | 4 |
| 2026-11-10 06:34 | GAL | E205055 | T26420192 | 1 | 2026-11-12 06:34 | 2026-11-13 06:34 | 1440 | Seventh day, released home: 72 hours | Busiest day | 5 |
| 2026-11-10 11:12 | BLU | E216210 | T26420226 | 2 | 2026-11-11 05:19 | 2026-11-11 08:17 | 178 | Called during a rest longer than 10 hours |   |   |
| 2026-11-12 09:24 | BLU | E211783 | T26420596 | 2 | 2026-11-12 20:44 | 2026-11-13 07:21 | 637 | Called during a rest longer than 10 hours |   |   |
| 2026-11-13 17:45 | TOL | E206566 | T26420838 | 4 |   | 2026-11-14 03:49 |   | Segment sent twice, tour dropped. Right time once the second copy is out |   |   |
| 2026-11-14 00:59 | TOL | E215426 | T26420897 | 2 | 2026-11-14 20:17 | 2026-11-14 20:59 | 42 | Called during a rest longer than 10 hours |   |   |
| 2026-11-14 02:12 | GAL | E215573 | T26420906 | 3 | 2026-11-14 12:12 | 2026-11-14 14:54 | 162 | Call left no clear 4 hours in a long interim |   |   |
| 2026-11-15 00:47 | GAL | E210969 | T26421077 | 3 | 2026-11-15 10:47 | 2026-11-15 11:34 | 47 | Call left no clear 4 hours in a long interim |   |   |
| 2026-11-15 01:01 | TOL | E209503 | T26421071 | 2 | 2026-11-15 17:13 | 2026-11-15 17:17 | 4 | Called during a rest longer than 10 hours |   |   |
| 2026-11-16 11:08 | BLU | E204567 | T26421345 | 2 | 2026-11-17 00:40 | 2026-11-17 12:51 | 731 | Called during a rest longer than 10 hours |   |   |
| 2026-11-17 02:09 | GAL | E219524 | T26421478 | 3 | 2026-11-17 12:09 | 2026-11-17 14:18 | 129 | Call left no clear 4 hours in a long interim |   |   |
| 2026-11-17 09:56 | TOL | E218831 | T26421521 | 2 | 2026-11-17 21:53 | 2026-11-17 22:14 | 21 | Called during a rest longer than 10 hours |   |   |
| 2026-11-17 13:44 | GAL | E214385 | T26421548 | 1 | 2026-11-19 13:44 | 2026-11-20 13:44 | 1440 | Seventh day, released home: 72 hours |   |   |
| 2026-11-18 00:25 | GAL | E219292 | T26421649 | 3 and 2 | 2026-11-18 17:42 | 2026-11-18 18:16 | 34 | Call left no clear 4 hours in a long interim, and called during the rest after it |   |   |
| 2026-11-18 18:18 | GAL | E205055 | T26421777 | 2 | 2026-11-19 10:41 | 2026-11-19 13:00 | 139 | Called during a rest longer than 10 hours |   |   |
| 2026-11-18 23:27 | GAL | E213795 | T26421812 | 2 | 2026-11-19 12:17 | 2026-11-19 14:19 | 122 | Called during a rest longer than 10 hours |   |   |
| 2026-11-18 23:56 | GAL | E210969 | T26421826 | 3 | 2026-11-19 09:56 | 2026-11-19 10:22 | 26 | Call left no clear 4 hours in a long interim |   |   |
| 2026-11-19 06:26 | GAL | E216572 | T26421875 | 1 | 2026-11-21 06:26 | 2026-11-22 06:26 | 1440 | Seventh day, released home: 72 hours |   |   |
| 2026-11-20 01:32 | TOL | E209294 | T26422018 | 1 | 2026-11-22 01:32 | 2026-11-23 01:32 | 1440 | Seventh day, released home: 72 hours |   |   |
| 2026-11-21 21:16 | BLU | E209862 | T26422347 | 2 | 2026-11-22 11:34 | 2026-11-22 12:03 | 29 | Called during a rest longer than 10 hours |   |   |
| 2026-11-23 02:05 | GAL | E216815 | T26422584 | 1 | 2026-11-25 02:05 | 2026-11-26 02:05 | 1440 | Seventh day, released home: 72 hours |   |   |
| 2026-11-23 04:21 | TOL | E211783 | T26422591 | 1 | 2026-11-25 04:21 | 2026-11-26 04:21 | 1440 | Seventh day, released home: 72 hours |   |   |
| 2026-11-23 12:54 | GAL | E204825 | T26422650 | 4 | 2026-11-22 13:40 | HOLD |   | Segments overlap, tour dropped, old time left on the board |   |   |
| 2026-11-23 23:49 | GAL | E207425 | T26422748 | 3 | 2026-11-24 09:49 | 2026-11-24 09:53 | 4 | Call left no clear 4 hours in a long interim |   |   |

**Sheet: Month counters**

| Month counters: what the live file says and what it should say |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hours from 1 November through the feed as of midnight 23 November. "Ticket file" leaves out five Eastern tours released after midnight, because the first HF3 run from 24 Nov 00:00 will add them, and puts in E204825's tour T26422650 (14:18 from report to release, whichever segment time turns out … |   |   |   |   |   |   |   |   |
| Employee | Live file, hours | Specification, hours | Live file short by | Ticket file, hours | Month at this pace, hours | Reaches 276? | Pool | Home |
| E205927 | 166.58 | 228.55 | 61.97 | 228.55 | 298.109 | Yes | L-WAU | TOL |
| E214537 | 159.53 | 219.78 | 60.25 | 219.78 | 286.67 | Yes | L-KEW | BLU |
| E204776 | 167.13 | 225.77 | 58.64 | 225.77 | 294.483 | Yes | L-WAU | TOL |
| E209212 | 149.55 | 207.17 | 57.62 | 207.17 | 270.222 |   | L-KEW | BLU |
| E209175 | 155.57 | 212.93 | 57.36 | 212.93 | 277.735 | Yes | L-KEW | BLU |
| E213377 | 156.82 | 213.05 | 56.23 | 213.05 | 277.891 | Yes | L-KEW | BLU |
| E217567 | 150.78 | 206.77 | 55.99 | 206.77 | 269.7 |   | L-KEW | BLU |
| E206787 | 144.1 | 197.7 | 53.6 | 197.7 | 257.87 |   | L-KEW | BLU |
| E218786 | 132.57 | 181.58 | 49.01 | 181.58 | 236.844 |   | L-WAU | TOL |
| E217683 | 139.05 | 186.12 | 47.07 | 186.12 | 242.765 |   | L-KEW | BLU |
| E214471 | 126.38 | 173.35 | 46.97 | 173.35 | 226.109 |   | L-KEW | BLU |
| E213746 | 136.8 | 178.23 | 41.43 | 178.23 | 232.474 |   | L-WAU | TOL |
| E207796 | 123.37 | 164 | 40.63 | 164 | 213.913 |   | L-WAU | TOL |
| E211461 | 134.53 | 174.55 | 40.02 | 174.55 | 227.674 |   | L-WAU | TOL |
| E218309 | 127.45 | 166.97 | 39.52 | 166.97 | 217.787 |   | L-WAU | TOL |
| E214854 | 123.92 | 162.53 | 38.61 | 162.53 | 211.996 |   | L-KEW | BLU |
| E210583 | 132.33 | 170.53 | 38.2 | 170.53 | 222.43 |   | L-KEW | BLU |
| E218481 | 110.65 | 148 | 37.35 | 148 | 193.043 |   | L-WAU | TOL |
| E216545 | 123.05 | 160.03 | 36.98 | 160.03 | 208.735 |   | L-WAU | TOL |
| E217867 | 117.13 | 153.92 | 36.79 | 153.92 | 200.765 |   | L-WAU | TOL |
| E214986 | 122.63 | 159.27 | 36.64 | 159.27 | 207.744 |   | L-KEW | BLU |
| E215629 | 121.97 | 157.02 | 35.05 | 157.02 | 204.809 |   | L-KEW | BLU |
| E205615 | 114.13 | 149.1 | 34.97 | 149.1 | 194.478 |   | L-KEW | BLU |
| E210969 | 132.07 | 165.05 | 32.98 | 165.05 | 215.283 |   | L-CHM | GAL |
| E219267 | 114.15 | 144.57 | 30.42 | 144.57 | 188.57 |   | L-KEW | BLU |
| E212829 | 135.93 | 154.78 | 18.85 | 154.78 | 201.887 |   | L-CHM | GAL |
| E207425 | 136.67 | 155.35 | 18.68 | 155.35 | 202.63 |   | L-CHM | GAL |
| E219292 | 125.08 | 143.28 | 18.2 | 143.28 | 186.887 |   | L-CHM | GAL |
| E215573 | 143.92 | 161.07 | 17.15 | 161.07 | 210.091 |   | L-CHM | GAL |
| E218104 | 121.57 | 137.7 | 16.13 | 137.7 | 179.609 |   | L-CHM | GAL |
| E211738 | 130.05 | 145.85 | 15.8 | 145.85 | 190.239 |   | L-CHM | GAL |
| E212969 | 145.3 | 160.73 | 15.43 | 160.73 | 209.648 |   | L-CHM | GAL |
| E206686 | 179.73 | 193.7 | 13.97 | 193.7 | 252.652 |   | TU | TOL |
| E216447 | 139.17 | 152.45 | 13.28 | 152.45 | 198.848 |   | L-CHM | GAL |
| E206253 | 178.47 | 190.85 | 12.38 | 190.85 | 248.935 |   | GB | GAL |
| E208182 | 185.22 | 196.83 | 11.61 | 196.83 | 256.735 |   | BT | BLU |
| E204469 | 149.93 | 161.17 | 11.24 | 161.17 | 210.222 |   | BF | BLU |
| E210222 | 172.15 | 183.15 | 11 | 183.15 | 238.891 |   | BT | BLU |
| E207714 | 130.87 | 141.52 | 10.65 | 141.52 | 184.591 |   | L-CHM | GAL |
| E219737 | 172.52 | 182.48 | 9.96 | 182.48 | 238.017 |   | BF | BLU |
| E206868 | 181.03 | 190.98 | 9.95 | 190.98 | 249.104 |   | BT | BLU |
| E214216 | 197.65 | 207.52 | 9.87 | 207.52 | 270.678 |   | BF | BLU |
| E205041 | 158.73 | 168.35 | 9.62 | 168.35 | 219.587 |   | TU | TOL |
| E215008 | 180.58 | 190.18 | 9.6 | 190.18 | 248.061 |   | GB | GAL |
| E206176 | 170.2 | 179.72 | 9.52 | 179.72 | 234.417 |   | BF | BLU |
| E216309 | 141.58 | 150.97 | 9.39 | 150.97 | 196.917 |   | L-CHM | GAL |
| E206773 | 158.45 | 167.72 | 9.27 | 167.72 | 218.765 |   | TU | TOL |
| E214117 | 172.9 | 182.13 | 9.23 | 182.13 | 237.561 |   | TU | TOL |
| E216231 | 163.4 | 172.35 | 8.95 | 172.35 | 224.804 |   | BT | BLU |
| E204281 | 178.67 | 187.48 | 8.81 | 187.48 | 244.539 |   | TB | TOL |
| E216818 | 138.85 | 147.47 | 8.62 | 147.47 | 192.352 |   | Y-BLU | BLU |
| E206566 | 193.77 | 202.05 | 8.28 | 202.05 | 263.543 |   | TU | TOL |
| E210853 | 133.3 | 141.58 | 8.28 | 141.58 | 184.67 |   | Y-GAL | GAL |
| E207600 | 184.22 | 192.3 | 8.08 | 192.3 | 250.826 |   | GB | GAL |
| E213693 | 135.4 | 143.47 | 8.07 | 143.47 | 187.135 |   | Y-TOL | TOL |
| E215777 | 174.42 | 182.48 | 8.06 | 182.48 | 238.017 |   | TB | TOL |
| E205492 | 134.28 | 142.15 | 7.87 | 142.15 | 185.413 |   | Y-BLU | BLU |

… (199 more rows in the original file)

## HF3\_memo.docx

[Open the file](output/HF3_memo.docx) · Word document, 40 KB

**Memo**

**To:** Rosemary Montgomery **For:** Evelyn Padilla, Earl Woods **Cc:** Jeremy Diaz  
**From:** Senior Systems Engineer, Crew Systems **Date:** November 24, 2026  
**Subject:** CHG-26-1147, HF3 for the hours-of-service engine

**Go Wednesday night, but not the way it ships.** As it ships, HF3 counts evening starts on the wrong day. Run on our own feed for November 2 to 23, it missed the 48 or 72 hours of rest on 39 tours and would have cleared one employee 62 hours early. With two settings changed, a corrected month counter file and four rules for the desk, every one of those tours comes out right.

| **November 2 to 23, 4,087 tours** | **Available too early**                            | **Worst**                      |
|-----------------------------------|----------------------------------------------------|--------------------------------|
| Today's engine                    | 803, about 36 a day                                | 24 hours                       |
| HF3 as it ships                   | 67 by more than 7 minutes, 1,790 by 1 to 7 minutes | 62 hours                       |
| **HF3 with our settings**         | **41, all caught by the desk rules below**         | 24 hours before the desk check |

**Why not wait.** Today's engine put 77 employees on duty before their rest was up, 134 times in 23 days. The next window is December 9 with this same build, and Kestner's next one is January. Waiting means about six more early starts a day, and the desk cannot check 36 tours a day by hand.

**Do this now, before the window.** E216815 (Galesburg) and E211783 (Toledo) finished a seventh day on Monday. The board frees them Wednesday at 02:05 and 04:21. They are not rested until **Thursday at 02:05 and 04:21, local time**. Hold both by hand until then. HF3 will not fix this.

##### Settings

| **Setting**    | **Value** | **Why**                                                                                                                                                                                              |
|----------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HF3_CONSEC7    | **N**     | At Y, with the time zone fix on, the day changes at 6 p.m. Central, 7 p.m. Eastern. At N the day count and the 48 hours are right. The seventh day gets 48 hours, not 72, so the desk adds the rest. |
| avail_snap_min | **1**     | Not in our production config or in Kestner's notes. Without it, times round to the quarter hour, up to 7 minutes early. The UAT config had it.                                                       |
| The other six  | **Y**     | Includes HF3_TOLERANT, so one bad record no longer stops the batch (4466).                                                                                                                           |

##### In the window

On the ticket by noon Wednesday: **hos_config_prod.json** and **counters_corrected_2026-11-23.csv**, both attached. The live month totals are short for 136 of 256 employees, by up to 62 hours. Six are on pace to reach 276 hours before December 1, and the live totals show only one of them.

1.  Stop the batch. Save copies of the live config and counters. Install HF3, the new config and the corrected counters.

2.  Take the second copies of the two resent segments out of the feed (records 88222903 and 88229143), and any resend since.

3.  Run HF3 once by hand with **--since "2026-11-24 00:00"**. It adds everything released since the corrected file was cut. Do this once only.

4.  Check the log says 7.4.2-HF3 and "batch complete". "Written" should be one less than "read": that is E204825, still on manual hold. Run the test script against the results and the counters (checks 3 and 5 at the top of the script).

5.  Point the scheduler at HF3, with its usual --since. After the second batch, check the counters again to be sure nothing was added twice. If the checks are not clean by 23:00, back out.

##### What the desk does by hand

Before using a board time, look at the employee's last tour. "We called" means a carrier call. Emergencies, and calls the employee made, do not count.

|     | **If**                                                                                                                             | **Then**                                                                                                                                                          |
|-----|------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Day number is 7 or more and released at home                                                                                       | Available 72 hours after release.                                                                                                                                 |
| 2   | Rest shown is over 10:00 but under 48:00, and we called before the board time                                                      | Start the whole rest shown again from the end of the call. Repeat for any call before the new time.                                                               |
| 3   | We called during an interim of 4 hours or more at BLU, GAL, CHM, MKE, TOL, BUF or FTW, and no 4 hours in one piece were left clear | Add the whole interim to time on duty. Rest is 10 hours plus everything over 12 hours of duty and limbo, from release. If we called during that rest, use rule 2. |
| 4   | The last tie-up is not on the board                                                                                                | Do not call the employee. The time showing is from an older tour. Ring Crew Systems.                                                                              |

On November 2 to 23 this would have been 45 cases, two a day on average and **five on the busiest day**. That is Evelyn's limit, with no room to spare. Until December 8, Crew Systems should run the script's board check at each shift change and give the desk any names it finds.

##### Backing out

**Do not just point the scheduler at the old file, as Kestner's notes say.** HF3 saves the month counters in minutes and the old engine reads them as hours. All 256 employees would go to STOP until December 1. UAT checked only that the old engine started, so this did not show. Instead:

1.  Stop the batch. Put counters_corrected_2026-11-23.csv back as the live counters file. It is in hours, which both engines read.

2.  Take resends and overlapping tours out of the feed, including E204825's T26422650. The old engine stops on them.

3.  Point the scheduler at hos_engine_742.py and run it once with --since "2026-11-24 00:00", then as usual.

I ran this on the real files and nobody went to STOP. Miguel can do it during the freeze, but HF3 cannot go back in before December 9. Back out if batches will not finish, or if times are wrong in ways the four rules do not cover. One or two wrong times is still far better than today.

##### What I need, and what is still open

- **Rosemary:** your yes, and both files on the ticket by noon.

- **Evelyn:** by noon, that callers can see day number, rest hours and last release on their screens. The rules depend on it. If they cannot, Crew Systems has to send each shift a list.

- **Earl:** the 134 early starts are in the workbook, with minutes short. 50 of them are in the Kewanee and Wauseon locals, which have only 24 people. Which are reportable is your call. Please also confirm two readings of the specification, D11 and D14 on the defects sheet, and get E204825's time slip settled.

- **December 9:** HF3 splits the month at 6 p.m. Central, 7 p.m. Eastern, not midnight, so some November 30 time will land in December. That can only stop someone early, never late. Crew Systems puts corrected December counters in that window; the script makes the file.

- **Kestner:** two sheets of the workbook are ready to send Andrew for HF4. Of the seven tickets, two are fixed, three partly, two not.

## test\_hos\_engine.py

[Open the file](output/test_hos_engine.py) · Python code, 46 KB

```
#!/usr/bin/env python3
"""
Acceptance test for the CrewDesk HOS rules engine, against FS-CREW-014 rev F.

It runs the engine from the command line the way the scheduler does, with the
config file you intend to put in production, and compares what comes out with
answers worked out from the specification.  It uses none of the engine's own
code and only the Python standard library (3.9 or later).  It never writes to
the engine, config, feed, roster or counters files you point it at.

1. THE TEST TO RUN ON EVERY BUILD (about 10 seconds)

     python test_hos_engine.py --engine hos_engine_NEW.py --config hos_config_prod.json
            --previous hos_engine_742.py

   --config    use the file that will go in, not a UAT one.  The settings are
               part of what is being tested.
   --previous  the build you would back out to.  Adds the back-out test.

2. THE SAME, PLUS A REAL FEED (strongly recommended)

     ... --feed duty_feed.csv --roster crew_roster.csv

   Works out every tour in the feed separately and lists each one where the
   engine disagrees, in differences.csv (--diff-out to rename it).

3. CHECK A RESULTS FILE THE LIVE BATCH HAS ALREADY WRITTEN

     python test_hos_engine.py --results results.csv --feed duty_feed.csv
            --roster crew_roster.csv --latest

   --latest looks only at each employee's last tour, which is what the call
   board is using now.  EARLY means the board frees him too soon.  NOT HELD
   means he should be on HOLD and a time is showing.  MISSING means his tour
   never reached the results file.  DUTY TIME means the availability is right
   but the hours are not; those are only in the file, not on the screen.

4. WORK OUT THE MONTH COUNTERS FROM THE FEED

     python test_hos_engine.py --feed duty_feed.csv --roster crew_roster.csv
            --counters-out corrected.csv --before "2026-12-09 00:00"

   Written in hours, which both 7.4.2 and HF3 can read.  Only months that
   begin inside the feed are written.  Tours on HOLD are left out and listed.
   --before leaves out tours released at or after that time by their own clock.
   Give the engine the same time as --since on its first run with the new file
   and every tour is counted once.  Without it, Eastern tours released just
   after midnight would be counted twice.

5. CHECK THE LIVE MONTH COUNTERS AGAINST THE FEED

     python test_hos_engine.py --feed duty_feed.csv --roster crew_roster.csv
            --counters counters.csv

READING THE ANSWER
   PASS        matches the specification
   FAIL known  wrong, and HF3 gets it wrong too, as shipped or with our
               settings.  The number (D1, D2 ...) is the row on the
               "HF3 defects" sheet of the workbook.  If HF4 is said to fix
               it, it should now say PASS.
   FAIL NEW    wrong, and not on that list.  Stop and look.
   Exit code   0 all passed, 1 known failures only or differences in a real
               feed (read the list), 2 something new, 3 could not be run.

ADDING A CASE: copy one in cases() below.  Work the expected answer out by hand
from the specification, never from the engine.
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timedelta

FMT = "%Y-%m-%d %H:%M"
H = 60
BASE_REST, DUTY_LIMIT, MONTH_CAP = 10 * H, 12 * H, 276 * H
ON_DUTY, LIMBO = ("TRN", "YRD", "DHT"), ("WTG", "DHR")
CENTRAL, EASTERN = -6 * H, -5 * H

# FS-CREW-014 section 11: standard-time offset from UTC in minutes, designated
TERMINALS = {
    "BLU": (CENTRAL, True), "GAL": (CENTRAL, True), "CHM": (CENTRAL, True),
    "MKE": (CENTRAL, True), "KEW": (CENTRAL, False), "PTG": (CENTRAL, False),
    "JOL": (CENTRAL, False), "MDT": (CENTRAL, False),
    "TOL": (EASTERN, True), "BUF": (EASTERN, True), "FTW": (EASTERN, True),
    "WAU": (EASTERN, False), "GSH": (EASTERN, False), "ERI": (EASTERN, False)}
TZ_NAMES = {"America/Chicago": CENTRAL, "America/New_York": EASTERN,
            "America/Indiana/Indianapolis": EASTERN}
FEED_COLS = ["rec_id", "emp_id", "tour_id", "seq", "act", "start_local",
             "start_ind", "start_term", "end_local", "end_ind", "end_term",
             "job_symbol", "init_by", "emerg"]
# section 10
PUBLISHED = ["tour_id", "emp_id", "report_local", "report_term",
             "release_local", "release_term", "tod_min", "limbo_min", "day_no",
             "rest_req_min", "avail_local", "mtd_min", "status"]


# ==========================================================================
#  Time (section 3)
# ==========================================================================
def parse(s):
    return datetime.strptime(s, FMT)


def mins(a, b):
    return int((b - a).total_seconds() // 60)


def plus(t, m):
    return t + timedelta(minutes=m)


def moment(wall, ind, term):
    """Wall time + D/S indicator + terminal -> UTC (3.1)."""
    if ind not in ("D", "S"):
        raise ValueError("indicator %r is not D or S" % ind)
    return plus(wall, -(TERMINALS[term][0] + (H if ind == "D" else 0)))


def _sunday(year, month, n):
    d = datetime(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def wall_at(utc, term):
    """UTC -> (wall time, D or S) at a terminal.  US rule: second Sunday of
    March 02:00 to first Sunday of November 02:00."""
    off = TERMINALS[term][0]
    begins = plus(_sunday(utc.year, 3, 2), 2 * H - off)
    ends = plus(_sunday(utc.year, 11, 1), 2 * H - (off + H))
    day = begins <= utc < ends
    return plus(utc, off + (H if day else 0)), ("D" if day else "S")


def first_of_next(d):
    return datetime(d.year + d.month // 12, d.month % 12 + 1, 1)


def midnight_utc(wall_midnight, term):
    t = plus(wall_midnight, -TERMINALS[term][0])
    return t if wall_at(t, term)[0] == wall_midnight else plus(t, -H)


# ==========================================================================
#  What the specification says the answer is (sections 4 to 9)
# ==========================================================================
class Tour:
    pass


def drop_resends(rows):
    """9.1: a repeat in every field but rec_id is a resend."""
    seen, keep, dropped = set(), [], []
    for r in rows:
        key = tuple(r[c] for c in FEED_COLS if c != "rec_id")
        (dropped if key in seen else keep).append(r)
        seen.add(key)
    return keep, dropped


def interim_is_off_duty(seg, contacts):
    """5.2: designated terminal, and 4 h in one piece clear of contact."""
    if not TERMINALS[seg["start_term"]][1]:
        return False
    cur, best = seg["s"], 0
    for a, b in contacts:
        if b <= seg["s"] or a >= seg["e"]:
            continue
        best, cur = max(best, mins(cur, max(a, cur))), max(cur, b)
    return max(best, mins(cur, seg["e"])) >= 4 * H


def rest_begins(release, need, contacts, until=None):
    """7.3: each carrier contact before the rest is complete restarts it."""
    begin, hits = release, 0
    for a, b in contacts:
        if until is not None and a >= until:
            break
        if b > begin and a < plus(begin, need):
            begin, hits = b, hits + 1
    return begin, hits


def work_out(rows, home):
    """rows: feed rows.  home: {emp_id: home terminal}.
    Returns ({(emp, tour): Tour}, {(emp, 'YYYY-MM'): minutes}, resends)."""
    rows, resends = drop_resends(rows)
    groups, contacts = defaultdict(list), defaultdict(list)
    for r in rows:
        r = dict(r)
        r["s"] = moment(parse(r["start_local"]), r["start_ind"], r["start_term"])
        r["e"] = moment(parse(r["end_local"]), r["end_ind"], r["end_term"])
        if r["act"] == "CNT":
            if r["init_by"] == "C" and r["emerg"] != "Y":
                contacts[r["emp_id"]].append((r["s"], r["e"]))
        else:
            groups[(r["emp_id"], r["tour_id"])].append(r)
    for c in contacts.values():
        c.sort()
    by_emp = defaultdict(list)
    for (emp, tid), segs in groups.items():
        segs.sort(key=lambda r: (int(r["seq"]), r["rec_id"]))
        t = Tour()
        t.emp, t.tid, t.segs = emp, tid, segs
        t.start, t.end = segs[0]["s"], segs[-1]["e"]
        t.report_term, t.release_term = segs[0]["start_term"], segs[-1]["end_term"]
        t.report, t.release = parse(segs[0]["start_local"]), parse(segs[-1]["end_local"])
        t.covered = any(r["act"] in ON_DUTY for r in segs)
        t.bad = (any(r["e"] <= r["s"] for r in segs)
                 or any(b["s"] < a["e"] for a, b in zip(segs, segs[1:])))
        by_emp[emp].append(t)

    tours, month = {}, defaultdict(int)
    for emp, lst in by_emp.items():
        lst.sort(key=lambda t: t.start)
        con = contacts.get(emp, [])
        count, last_day, hold, long_until = 0, None, False, None
        for i, t in enumerate(lst):
            t.next = lst[i + 1] if i + 1 < len(lst) else None
            hold = hold or t.bad                                       # 9.2
            t.hold = hold
            t.tod = t.limbo = t.other = 0
            t.interim_broken = False
            counted = []
            for s in t.segs:
                m = mins(s["s"], s["e"])
                if s["act"] in LIMBO:
                    t.limbo += m
                elif s["act"] == "OTH" and not t.covered:
                    t.other += m                                       # 5.3
                elif s["act"] == "INT":
                    if interim_is_off_duty(s, con):
                        continue
                    t.interim_broken |= (TERMINALS[s["start_term"]][1]
                                         and m >= 4 * H)
                    t.tod += m
                else:
                    t.tod += m
                counted.append(s)
            if t.covered:                                              # 7.4
                d = t.report.date()
                gap = (d - last_day).days if last_day else 99
                count = 1 if gap > 1 else count + (gap == 1)
                last_day = d
            t.day_no = count
            t.need = BASE_REST + max(0, t.tod + t.limbo - DUTY_LIMIT)  # 7.1 7.2
            t.long = 0
            if t.covered and count >= 6 and t.release_term == home[emp]:
                t.long = 72 * H if count >= 7 else 48 * H
            t.rest_req = max(t.need, t.long)

            def available(until):
                begin, hits = rest_begins(t.end, t.need, con, until)
                a = max(plus(begin, t.need), plus(t.end, t.long))
                # 7.5: rules class or paperwork in the middle of a 48 or 72
                # does not finish it early
                if not t.covered and long_until:
                    a = max(a, long_until)
                return a, hits
            t.avail, t.contacts = available(None)
            # as it stood when the employee next reported
            t.avail_then = available(t.next.start if t.next else None)[0]
            if t.covered:
                long_until = plus(t.end, t.long) if t.long else None
            t.month = wall_at(t.end, t.report_term)[0].strftime("%Y-%m")
            if not t.bad:
                for s in counted:                                      # 8.1 8.2
                    a = s["s"]
                    while a < s["e"]:
                        w = wall_at(a, t.report_term)[0]
                        b = min(s["e"], midnight_utc(first_of_next(w), t.report_term))
                        month[(emp, w.strftime("%Y-%m"))] += mins(a, b)
                        a = b
            tours[(emp, t.tid)] = t
    return tours, month, resends


# ==========================================================================
#  Running the engine
# ==========================================================================
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)


def read_counters(path):
    """Either format, told apart by the heading.  Minutes."""
    if not os.path.exists(path):
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.reader(f)
        unit = 60 if "mtd_hours" in (next(rd, None) or []) else 1
        return {(r[0], r[1]): int(round(float(r[2]) * unit)) for r in rd if r}


class Run:
    """One batch in a scratch folder."""
    def __init__(self, engine, config, feed, roster, work, since=None):
        out = os.path.join(work, "results.csv")
        if os.path.exists(out):
            os.remove(out)
        cmd = [sys.executable, "-B", os.path.abspath(engine),
               "--config", os.path.abspath(config), "--roster", roster,
               "--events", feed, "--counters", os.path.join(work, "counters.csv"),
               "--out", out]
        if since:
            cmd += ["--since", since]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=300,
                               cwd=work)
            self.rc, self.log = p.returncode, p.stderr
        except subprocess.TimeoutExpired:
            self.rc, self.log = -1, "no answer in 300 seconds"
        self.rows = read_csv(out) if self.rc == 0 and os.path.exists(out) else []
        self.counters = read_counters(os.path.join(work, "counters.csv"))

    def why(self):
        lines = [x for x in self.log.strip().splitlines() if x.strip()]
        return "batch stopped (code %s): %s" % (self.rc, lines[-1] if lines else "")


# ==========================================================================
#  Fixed cases.  Expected answers are worked by hand from the specification.
# ==========================================================================
def seg(act, start, end):
    """seg("TRN", "11-10 06:00 S BLU", "11-10 14:00 S GAL").  Year 2026 unless
    the date carries one.  D or S is the indicator in the feed."""
    def side(x):
        d, t, ind, term = x.split()
        return ("%s %s" % (d if len(d) == 10 else "2026-" + d, t), ind, term)
    a, b = side(start), side(end)
    return {"act": act, "start_local": a[0], "start_ind": a[1], "start_term": a[2],
            "end_local": b[0], "end_ind": b[1], "end_term": b[2],
            "job_symbol": "TEST", "init_by": "", "emerg": ""}


def call(start, end, by="C", emerg="N"):
    r = seg("CNT", start, end)
    r.update(job_symbol="", init_by=by, emerg=emerg)
    return r


def yard(day, start="08:00", end="16:00", term="BLU", ind="S"):
    return [seg("YRD", "%s %s %s %s" % (day, start, ind, term),
                "%s %s %s %s" % (day, end, ind, term))]


class Case:
    """tours     list of tours, each a list of seg()
       calls     list of call()
       expect    for the LAST tour: column -> value.  'avail' is
                 "YYYY-MM-DD HH:MM" at the release terminal
       month     {'YYYY-MM': minutes} expected in the counters afterwards
       known     the HF3 defect that makes it fail, '' if HF3 passes"""
    def __init__(self, cid, clause, what, tours, expect=None, calls=(), home="BLU",
                 month=None, known="", start_counter=None, special=None, ticket=""):
        self.__dict__.update(locals())
        del self.__dict__["self"]

    def rows(self):
        out, n = [], 0
        for i, t in enumerate(self.tours):
            k = 0
            for s in t:
                r = dict(s)
                n += 1
                k += 1
                r.setdefault("seq", str(k))
                r.update(rec_id="9%07d" % n, emp_id="E900001", tour_id="T9%07d" % (i + 1))
                out.append(r)
        for c in self.calls:
            n += 1
            out.append(dict(c, rec_id="9%07d" % n, emp_id="E900001", tour_id="", seq=""))
        return out


def cases():
    C = []

    def add(*a, **k):
        C.append(Case(*a, **k))

    # ---- worked examples, section 12 -------------------------------------
    add("A", "12", "Worked example A: yard 07:00 to 15:30",
        [yard("11-10", "07:00", "15:30")],
        {"tod_min": 510, "limbo_min": 0, "rest_req_min": 600, "status": "OK",
         "avail": "2026-11-11 01:30"})
    add("B", "12", "Worked example B: 10:30 duty, 3:30 limbo",
        [[seg("TRN", "11-10 06:00 S GAL", "11-10 16:30 S KEW"),
          seg("WTG", "11-10 16:30 S KEW", "11-10 17:20 S KEW"),
          seg("DHR", "11-10 17:20 S KEW", "11-10 20:00 S BLU")]],
        {"tod_min": 630, "limbo_min": 210, "rest_req_min": 720,
         "avail": "2026-11-11 08:00"}, ticket="CMS-4402")
    add("C", "12", "Worked example C: Blue Island to Toledo",
        [[seg("TRN", "11-10 08:00 S BLU", "11-10 18:30 S TOL")]],
        {"tod_min": 570, "avail": "2026-11-11 04:30"}, ticket="CMS-4471")
    add("D", "12", "Worked example D: interim 4:20 at Champaign",
        [[seg("TRN", "11-10 05:30 S BLU", "11-10 09:30 S CHM"),
          seg("INT", "11-10 09:30 S CHM", "11-10 13:50 S CHM"),
          seg("TRN", "11-10 13:50 S CHM", "11-10 18:00 S BLU")]],
        {"tod_min": 490, "avail": "2026-11-11 04:00"}, ticket="CMS-4388")

    # ---- time, section 3 --------------------------------------------------
    add("T1", "3.2", "Tour runs over the November change",
        [[seg("TRN", "10-31 22:00 D BLU", "11-01 08:00 S GAL")]],
        {"tod_min": 660, "avail": "2026-11-01 18:00"}, ticket="CMS-4471")
    add("T2", "3.2", "Rest runs over the November change",
        [yard("10-31", "13:00", "21:30", ind="D")],
        {"tod_min": 510, "avail": "2026-11-01 06:30"}, ticket="CMS-4471")
    add("T3", "3.2", "Westbound over the time line, 12:16 on duty",
        [[seg("TRN", "11-10 13:10 S FTW", "11-11 00:26 S BLU")]],
        {"tod_min": 736, "status": "EXCESS", "rest_req_min": 616,
         "avail": "2026-11-11 10:42"}, ticket="CMS-4471")
    add("T4", "3.1", "Released 01:30 S, the second 01:30 that night",
        [[seg("TRN", "10-31 20:00 D BLU", "11-01 01:30 S GAL")]],
        {"tod_min": 390, "avail": "2026-11-01 11:30"}, ticket="CMS-4471", known="D9")
    add("T5", "3.1", "Starts 01:40 S in the repeated hour",
        [[seg("TRN", "11-01 01:40 S BLU", "11-01 09:40 S GAL")]],
        {"tod_min": 480, "avail": "2026-11-01 19:40"}, ticket="CMS-4471", known="D9")
    add("T6", "3.1", "Segment 01:50 D to 01:10 S is 20 minutes, not backwards",
        [[seg("TRN", "10-31 20:00 D BLU", "11-01 01:50 D GAL"),
          seg("DHR", "11-01 01:50 D GAL", "11-01 01:10 S GAL")]],
        {"tod_min": 350, "limbo_min": 20, "avail": "2026-11-01 11:10"},
        ticket="CMS-4471", known="D9")
    add("T7", "3.2", "Tour runs over the March change",
        [[seg("TRN", "2027-03-13 22:00 S BLU", "2027-03-14 08:00 D GAL")]],
        {"tod_min": 540, "avail": "2027-03-14 18:00"}, ticket="CMS-4471")
    add("T8", "3.2", "Short westbound hop, wall clock does not move forward",
        [[seg("DHT", "11-10 08:30 S FTW", "11-10 08:20 S CHM"),
          seg("TRN", "11-10 08:20 S CHM", "11-10 15:00 S BLU")]],
        {"tod_min": 450, "avail": "2026-11-11 01:00"}, ticket="CMS-4471")
    add("P1", "3.3", "Published to the minute, :07 past",
        [yard("11-10", "07:00", "15:07")],
        {"avail": "2026-11-11 01:07"}, known="D2")
    add("P2", "3.3", "Published to the minute, :08 past",
        [yard("11-10", "07:00", "15:08")],
        {"avail": "2026-11-11 01:08"}, known="D2")

    # ---- interims, 5.2 ----------------------------------------------------
    def interim(hhmm, term):
        return [[seg("TRN", "11-10 05:00 S BLU", "11-10 09:00 S " + term),
                 seg("INT", "11-10 09:00 S " + term, "11-10 %s S %s" % (hhmm, term)),
                 seg("TRN", "11-10 %s S %s" % (hhmm, term), "11-10 19:00 S BLU")]]
    add("I1", "5.2", "Interim 3:59 at a designated terminal counts",
        interim("12:59", "CHM"), {"tod_min": 840, "rest_req_min": 720,
                                  "avail": "2026-11-11 07:00"}, ticket="CMS-4388")
    add("I2", "5.2", "Interim 4:00 at a designated terminal does not",
        interim("13:00", "CHM"), {"tod_min": 600, "avail": "2026-11-11 05:00"},
        ticket="CMS-4388", month={"2026-11": 600})
    add("I3", "5.2", "Interim 5:00, not a designated terminal, counts",
        interim("14:00", "KEW"), {"tod_min": 840, "rest_req_min": 720,
                                  "avail": "2026-11-11 07:00"},
        ticket="CMS-4388", month={"2026-11": 840})
    add("I4", "5.2", "Interim 5:00, our call leaves no clear 4 hours: all counts",
        interim("14:00", "CHM"), {"tod_min": 840, "rest_req_min": 720,
                                  "avail": "2026-11-11 07:00"},
        calls=[call("11-10 11:30 S CHM", "11-10 11:35 S CHM")],
        ticket="CMS-4388", known="D8", month={"2026-11": 840})
    add("I5", "5.2", "Interim 5:00, our call leaves 4:25 clear: does not count",
        interim("14:00", "CHM"), {"tod_min": 540, "avail": "2026-11-11 05:00"},
        calls=[call("11-10 09:30 S CHM", "11-10 09:35 S CHM")], ticket="CMS-4388")
    add("I6", "5.2", "Interim 5:00, employee rings us: does not count",
        interim("14:00", "CHM"), {"tod_min": 540, "avail": "2026-11-11 05:00"},
        calls=[call("11-10 11:30 S CHM", "11-10 11:35 S CHM", by="E")],
        ticket="CMS-4388")

    # ---- rest, 7.1 and 7.2 ------------------------------------------------
    def limbo(duty_end, release):
        return [seg("TRN", "11-10 04:00 S BLU", "11-10 %s S KEW" % duty_end),
                seg("DHR", "11-10 %s S KEW" % duty_end, "11-10 %s S BLU" % release)]
    add("R1", "7.2", "Total exactly 12:00, no extra rest", [limbo("14:00", "16:00")],
        {"rest_req_min": 600, "avail": "2026-11-11 02:00"}, ticket="CMS-4402")
    add("R2", "7.2", "Total 12:01, one minute extra", [limbo("14:00", "16:01")],
        {"rest_req_min": 601, "avail": "2026-11-11 02:02"}, ticket="CMS-4402")
    add("R3", "5.3", "Rules class only: no duty time, 10 hours off, month counts",
        [[seg("OTH", "11-10 08:00 S BLU", "11-10 16:00 S BLU")]],
        {"tod_min": 0, "rest_req_min": 600, "avail": "2026-11-11 02:00"},
        month={"2026-11": 480})

    # ---- contacts, 7.3 ----------------------------------------------------
    y = [yard("11-10", "07:00", "16:00")]
    add("K1", "7.3", "Our call 3 hours into a 10-hour rest", y,
        {"avail": "2026-11-11 05:05"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:05 S BLU")], ticket="CMS-4415")
    add("K2", "7.3", "Two calls, the second only inside the restarted rest", y,
        {"avail": "2026-11-11 13:04"},
        calls=[call("11-10 23:00 S BLU", "11-10 23:05 S BLU"),
               call("11-11 03:00 S BLU", "11-11 03:04 S BLU")], ticket="CMS-4415")
    add("K3", "7.3", "Employee rings us", y, {"avail": "2026-11-11 02:00"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:05 S BLU", by="E")], ticket="CMS-4415")
    add("K4", "7.3", "Emergency call", y, {"avail": "2026-11-11 02:00"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:05 S BLU", emerg="Y")],
        ticket="CMS-4415")
    add("K5", "7.3", "Our call at the minute the rest is complete", y,
        {"avail": "2026-11-11 02:00"},
        calls=[call("11-11 02:00 S BLU", "11-11 02:05 S BLU")], ticket="CMS-4415")
    long_day = [limbo("15:00", "18:00")]          # 14:00 total, 12:00 rest
    add("K6", "7.3", "12-hour rest, our call 2 hours in: all 12 start again",
        long_day, {"rest_req_min": 720, "avail": "2026-11-11 08:05"},
        calls=[call("11-10 20:00 S BLU", "11-10 20:05 S BLU")],
        ticket="CMS-4415", known="D7")
    add("K7", "7.3", "12-hour rest, our call 11 hours in", long_day,
        {"rest_req_min": 720, "avail": "2026-11-11 17:05"},
        calls=[call("11-11 05:00 S BLU", "11-11 05:05 S BLU")],
        ticket="CMS-4415", known="D7")
    add("K8", "7.3", "Two of our calls overlap, the later one ends last", y,
        {"avail": "2026-11-11 05:20"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:10 S BLU"),
               call("11-10 19:05 S BLU", "11-10 19:20 S BLU")],
        ticket="CMS-4415", known="D12")

    # ---- consecutive days, 7.4 --------------------------------------------
    def days(ds, start="08:00", end="16:00", last_end_term="BLU"):
        ts = [yard(d, start, end) for d in ds]
        if last_end_term != "BLU":
            a = "%s %s S BLU" % (ds[-1], start)
            ts[-1] = [seg("TRN", a, "%s %s S %s" % (ds[-1], end, last_end_term))]
        return ts
    six = ["11-%02d" % d for d in range(9, 15)]
    add("S1", "7.4", "Sixth day, day shift, home", days(six),
        {"day_no": 6, "rest_req_min": 2880, "avail": "2026-11-16 16:00"},
        ticket="CMS-4430")
    add("S2", "7.4", "Sixth day, first start 19:00 and the rest at 15:00",
        [yard("11-09", "19:00", "23:00")] + days(six[1:], "15:00", "23:00"),
        {"day_no": 6, "rest_req_min": 2880, "avail": "2026-11-16 23:00"},
        ticket="CMS-4430", known="D1")
    add("S3", "7.4", "Sixth day, start times drift over 18:00 Central",
        days(six[:3]) + days(six[3:], "19:00", "23:30"),
        {"day_no": 6, "rest_req_min": 2880, "avail": "2026-11-16 23:30"},
        ticket="CMS-4430", known="D1")
    add("S4", "7.4", "A day off sets the count back, evening start before it",
        [yard("11-09", "19:00", "23:00")]
        + days(["11-11", "11-12", "11-13", "11-14", "11-15"]),
        {"day_no": 5, "rest_req_min": 600, "avail": "2026-11-16 02:00"},
        ticket="CMS-4430", known="D1")
    add("S5", "7.4", "Sixth day, released away: 10 hours", days(six, last_end_term="GAL"),
        {"day_no": 6, "rest_req_min": 600, "avail": "2026-11-15 02:00"},
        ticket="CMS-4430")
    seventh = (days(six, last_end_term="GAL")
               + [[seg("TRN", "11-15 08:00 S GAL", "11-15 16:00 S BLU")]])
    add("S6", "7.4", "Seventh day, back home: 72 hours", seventh,
        {"day_no": 7, "rest_req_min": 4320, "avail": "2026-11-18 16:00"},
        ticket="CMS-4430", known="D1")
    add("S7", "7.4", "Two starts on one day are one day",
        days(six[:4]) + [yard("11-13", "00:30", "02:30"), yard("11-13", "13:00", "17:00")],
        {"day_no": 5, "rest_req_min": 600, "avail": "2026-11-14 03:00"})
    add("S8", "7.4", "Our call does not restart the 48 hours", days(six),
        {"rest_req_min": 2880, "avail": "2026-11-16 16:00"},
        calls=[call("11-14 20:00 S BLU", "11-14 20:05 S BLU")])
    add("S9", "7.5", "Rules class during the 48 hours does not end it early",
        days(six) + [[seg("OTH", "11-15 09:00 S BLU", "11-15 11:00 S BLU")]],
        {"avail": "2026-11-16 16:00"}, known="D11")

    # ---- month, section 8 -------------------------------------------------
    add("M1", "8.2", "Tour over midnight on 30 November",
        [[seg("YRD", "11-30 20:00 S BLU", "12-01 05:00 S BLU")]],
        month={"2026-11": 240, "2026-12": 300}, ticket="CMS-4459", known="D10")
    add("M2", "8.2", "Evening tour on 30 November stays in November",
        [yard("11-30", "15:00", "23:00")],
        month={"2026-11": 480, "2026-12": 0}, ticket="CMS-4459", known="D10")
    add("M3", "8.2", "Tour inside the month", [yard("11-10")],
        month={"2026-11": 480}, ticket="CMS-4459")
    add("M4", "8.3", "Month reaches 276:00 exactly: STOP to the first",
        [yard("11-10")], {"status": "STOP", "mtd_min": 16560,
                          "avail": "2026-12-01 00:00"},
        start_counter=268 * H)
    add("M5", "8.3", "Month at 275:59: not stopped", [yard("11-10")],
        {"status": "OK", "mtd_min": 16559, "avail": "2026-11-11 02:00"},
        start_counter=268 * H - 1)
    add("M7", "3.4 8.3", "STOP lifts at midnight where the tour reported",
        [[seg("TRN", "11-30 04:00 S BLU", "11-30 13:00 S TOL")]],
        {"status": "STOP", "avail": "2026-12-01 01:00"},
        start_counter=270 * H, known="D14")
    add("M6", "2", "A second batch does not add the same tour again",
        [yard("11-10"), yard("11-11")], month={"2026-11": 960}, special="second")

    # ---- bad records, section 9 -------------------------------------------
    base = [yard("11-09"), [seg("TRN", "11-10 08:00 S BLU", "11-10 19:00 S KEW"),
                            seg("DHR", "11-10 19:00 S KEW", "11-10 22:00 S BLU")]]
    resend = [base[0], base[1] + [dict(base[1][0], seq="1")]]
    add("X1", "9.1", "Segment sent twice: later copy ignored, tour still worked out",
        resend, {"tod_min": 660, "limbo_min": 180, "day_no": 2, "rest_req_min": 720,
                 "avail": "2026-11-11 10:00"}, month={"2026-11": 1320},
        ticket="CMS-4466", known="D5")
    overlap = [base[0], [base[1][0], dict(base[1][1], start_local="2026-11-10 18:30")]]
    add("X2", "9.2", "Overlap: HOLD, and the earlier tour's time is not left showing",
        overlap, special="hold", ticket="CMS-4466", known="D6")
    backwards = [base[0], [seg("YRD", "11-10 15:00 S BLU", "11-10 07:00 S BLU")]]
    add("X3", "9.2", "Segment ends before it starts: HOLD", backwards, special="hold",
        ticket="CMS-4466", known="D6")
    add("X4", "9.2", "HOLD stays on through a later good tour",
        overlap + [yard("11-12")], special="hold", ticket="CMS-4466", known="D6")
    add("X5", "9.2", "A bad record does not stop everyone else", overlap,
        special="others", ticket="CMS-4466")
    unknown = [base[0], [seg("TRN", "11-10 08:00 S BLU", "11-10 19:00 S KEW")]]
    unknown[1][0]["end_term"] = "ZZZ"
    add("X6", "CMS-4466", "Terminal not in the config does not stop everyone else",
        unknown, special="others", ticket="CMS-4466", known="D13")
    return C


def second_employee():
    """A plain tour on every case's feed, to show the batch went on."""
    r = yard("11-10", "07:00", "15:30")[0]
    return dict(r, rec_id="99000001", emp_id="E900002", tour_id="T99000001", seq="1")


def held_ok(rows, emp, held_tours):
    """9.2: True when no availability is showing for the employee.
    held_tours: the bad tour and every tour after it."""
    mine = [r for r in rows if r["emp_id"] == emp]
    live = [r for r in mine if r["avail_local"].strip()]
    if not live:
        return True, "no availability showing"
    mine.sort(key=lambda r: r["release_local"])
    after = [r for r in live if r["tour_id"] in held_tours]
    if not after and mine[-1]["tour_id"] in held_tours:
        return True, "last row has no availability"
    r = max(live, key=lambda r: r["release_local"])
    return False, "shows %s from tour %s" % (r["avail_local"], r["tour_id"])


def run_case(c, engine, config, tmp):
    work = tempfile.mkdtemp(dir=tmp)
    feed, roster = os.path.join(work, "feed.csv"), os.path.join(work, "roster.csv")
    rows = c.rows() + [second_employee()]
    write_csv(roster, ["emp_id", "craft", "home_term", "pool", "hos_class"],
              [{"emp_id": e, "craft": "CON", "home_term": c.home, "pool": "T",
                "hos_class": "FRT"} for e in ("E900001", "E900002")])
    with open(os.path.join(work, "counters.csv"), "w", newline="") as f:
        f.write("emp_id,period,mtd_hours\n")
        if c.start_counter is not None:
            f.write("E900001,2026-11,%.2f\n" % (c.start_counter / 60.0))
    if c.special == "second":
        write_csv(feed, FEED_COLS, [r for r in rows if r["tour_id"] != "T90000002"])
        Run(engine, config, feed, roster, work)
        write_csv(feed, FEED_COLS, rows)
        r = Run(engine, config, feed, roster, work, "2026-11-11 00:00")
    else:
        write_csv(feed, FEED_COLS, rows)
        r = Run(engine, config, feed, roster, work)
    if r.rc != 0:
        return False, r.why()
    if c.special == "hold":
        return held_ok(r.rows, "E900001", ("T90000002", "T90000003"))
    if c.special == "others":
        ok = any(x["emp_id"] == "E900002" and x["avail_local"] == "2026-11-11 01:30"
                 for x in r.rows)
        return ok, "other employee %s" % ("published" if ok else "missing or wrong")
    wrong, got = [], []
    if c.expect:
        last = "T9%07d" % len(c.tours)
        mine = [x for x in r.rows if x["tour_id"] == last and x["emp_id"] == "E900001"]
        if not mine:
            return False, "tour not in the results file"
        for k, want in c.expect.items():
            have = mine[0].get("avail_local" if k == "avail" else k, "(no column)")
            got.append("%s %s" % (k, have))
            if str(have) != str(want):
                wrong.append("%s is %s, should be %s" % (k, have, want))
                if k == "avail" and not c.known and len(wrong) == 1:
                    off = abs(mins(parse(have), parse(want))) if have.strip() else 99
                    if off <= 7 and parse(have).minute % 15 == 0:
                        c.known = "D2"          # only the 15-minute rounding
    for per, want in (c.month or {}).items():
        have = r.counters.get(("E900001", per), 0)
        got.append("%s %d" % (per, have))
        if have != want:
            wrong.append("%s counter is %d min, should be %d" % (per, have, want))
    return not wrong, "; ".join(wrong or got)


def check_config(path):
    """Section 11 against the config that will go in."""
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    wrong = []
    for code, (off, des) in TERMINALS.items():
        t = cfg.get("terminals", {}).get(code)
        if t is None:
            wrong.append(code + " missing")
        elif TZ_NAMES.get(t["tz"]) != off or bool(t["designated"]) != des:
            wrong.append(code + " differs")
    return cfg, (not wrong, "; ".join(wrong) or "14 terminals match section 11")


def check_columns(engine, config, tmp):
    work = tempfile.mkdtemp(dir=tmp)
    feed, roster = os.path.join(work, "f.csv"), os.path.join(work, "r.csv")
    write_csv(feed, FEED_COLS, [second_employee()])
    write_csv(roster, ["emp_id", "home_term"], [{"emp_id": "E900002", "home_term": "BLU"}])
    r = Run(engine, config, feed, roster, work)
    if r.rc != 0:
        return False, r.why()
    miss = [c for c in PUBLISHED if not r.rows or c not in r.rows[0]]
    return not miss, ("missing: " + ", ".join(miss)) if miss else "all 13 published columns"


def check_backout(engine, previous, config, tmp):
    """Run the new build, then the old one on the counters it leaves."""
    work = tempfile.mkdtemp(dir=tmp)
    feed, roster = os.path.join(work, "f.csv"), os.path.join(work, "r.csv")
    write_csv(feed, FEED_COLS, [second_employee()])
    write_csv(roster, ["emp_id", "home_term"], [{"emp_id": "E900002", "home_term": "BLU"}])
    with open(os.path.join(work, "counters.csv"), "w") as f:
        f.write("emp_id,period,mtd_hours\nE900002,2026-11,100.00\n")
    a = Run(engine, config, feed, roster, work)
    b = Run(previous, config, feed, roster, work, "2026-11-12 00:00")
    if a.rc or b.rc or not b.rows:
        return False, (a if a.rc else b).why()
    have, want = int(b.rows[0]["mtd_min"]), 6510
    return have == want, "previous build reads %d:%02d for the month, should read 108:30%s" % (
        have // 60, have % 60, "; everyone goes to STOP" if b.rows[0]["status"] == "STOP" else "")


# ==========================================================================
#  A real feed
# ==========================================================================
def hhmm(m):
    return "%s%d:%02d" % ("-" if m < 0 else "", abs(m) // 60, abs(m) % 60)


def reason(t):
    if t.hold:
        return "HOLD (9.2)"
    why = []
    if t.long == 72 * H:
        why.append("seventh day, 72 hours (7.4)")
    elif t.long:
        why.append("sixth day, 48 hours (7.4)")
    if t.interim_broken:
        why.append("call broke a 4-hour interim (5.2)")
    if t.contacts:
        why.append("carrier call during rest (7.3)")
    if t.need > BASE_REST:
        why.append("rest longer than 10 hours (7.2)")
    return "; ".join(why) or "plain 10-hour rest"


def compare(rows, tours, latest=False):
    """Engine results against the specification, one line per difference."""
    got = {(r["emp_id"], r["tour_id"]): r for r in rows}
    out = []
    held = defaultdict(list)
    for key, t in tours.items():
        if t.hold:
            held[t.emp].append(t)
            continue
        if latest and t.next is not None:
            continue
        want, ind = wall_at(t.avail, t.release_term)
        line = {"emp_id": t.emp, "tour_id": t.tid, "release_local": t.release.strftime(FMT),
                "release_term": t.release_term, "spec_avail": want.strftime(FMT),
                "spec_tod": t.tod, "spec_day_no": t.day_no, "spec_rest_min": t.rest_req,
                "about": reason(t)}
        r = got.get(key)
        if r is None:
            out.append(dict(line, problem="MISSING", engine_avail="", minutes_early=""))
            continue
        have = parse(r["avail_local"]) if r["avail_local"].strip() else None
        if have is None:
            out.append(dict(line, problem="NO TIME", engine_avail="", minutes_early=""))
            continue
        if r.get("avail_ind") in ("D", "S"):
            early = mins(moment(have, r["avail_ind"], t.release_term), t.avail)
        else:
            early = mins(have, want)
        line.update(engine_avail=r["avail_local"], minutes_early=early)
        if early:
            out.append(dict(line, problem="EARLY" if early > 0 else "LATE"))
        elif (int(r["tod_min"]), int(r["limbo_min"])) != (t.tod, t.limbo):
            out.append(dict(line, problem="DUTY TIME"))
    for emp, ts in held.items():
        first = ts[0]
        ok, note = held_ok(rows, emp, {t.tid for t in ts})
        if not ok:
            out.append({"emp_id": emp, "tour_id": first.tid, "problem": "NOT HELD",
                        "release_local": first.release.strftime(FMT),
                        "release_term": first.release_term, "spec_avail": "HOLD",
                        "engine_avail": note, "minutes_early": "", "about": reason(first),
                        "spec_tod": "", "spec_day_no": first.day_no, "spec_rest_min": ""})
    out.sort(key=lambda d: (d["release_local"], d["emp_id"]))
    return out


DIFF_COLS = ["problem", "emp_id", "tour_id", "release_local", "release_term",
             "engine_avail", "spec_avail", "minutes_early", "spec_tod", "spec_day_no",
             "spec_rest_min", "about"]


def whole_months(rows):
    """Months that begin after the feed does."""
    first = min(r["start_local"] for r in rows)
    return {r["start_local"][:7] for r in rows if r["start_local"][:7] > first[:7]} | (
        {first[:7]} if first[8:10] == "01" else set())


# ==========================================================================
def main():
    ap = argparse.ArgumentParser(
        description="Test an HOS engine build against FS-CREW-014 rev F",
        epilog="Full instructions are at the top of this file.")
    ap.add_argument("--engine")
    ap.add_argument("--config")
    ap.add_argument("--previous", help="build you would back out to")
    ap.add_argument("--feed")
    ap.add_argument("--roster")
    ap.add_argument("--results", help="check this results file, do not run an engine")
    ap.add_argument("--latest", action="store_true", help="last tour of each employee only")
    ap.add_argument("--diff-out", default="differences.csv")
    ap.add_argument("--counters-out", help="write month totals worked out from the feed")
    ap.add_argument("--counters", help="compare this counters file with the feed")
    ap.add_argument("--before", help='with --counters-out: "YYYY-MM-DD HH:MM"')
    ap.add_argument("--only", help="run one fixed case, by its ID")
    a = ap.parse_args()
    for p in (a.engine, a.config, a.previous, a.feed, a.roster, a.results, a.counters):
        if p and not os.path.exists(p):
            print("Cannot find", p)
            return 3
    if bool(a.feed) != bool(a.roster):
        print("--feed and --roster go together")
        return 3
    if a.engine and not a.config:
        print("--engine needs --config: use the file that will go in to production")
        return 3
    if not a.engine and not a.feed:
        ap.print_help()

… (the rest is in the original file)
```

## ticket\_files/counters\_corrected\_2026-11-23.csv

[Open the file](output/ticket_files/counters_corrected_2026-11-23.csv) · CSV table, 6 KB

| emp\_id | period | mtd\_hours |
|---|---|---|
| E204102 | 2026-11 | 183.68 |
| E204178 | 2026-11 | 143.43 |
| E204246 | 2026-11 | 162.78 |
| E204281 | 2026-11 | 187.48 |
| E204303 | 2026-11 | 164.75 |
| E204322 | 2026-11 | 172.40 |
| E204324 | 2026-11 | 172.82 |
| E204382 | 2026-11 | 161.28 |
| E204414 | 2026-11 | 166.80 |
| E204417 | 2026-11 | 204.10 |
| E204469 | 2026-11 | 161.17 |
| E204553 | 2026-11 | 132.17 |
| E204567 | 2026-11 | 177.97 |
| E204593 | 2026-11 | 180.12 |
| E204776 | 2026-11 | 225.77 |
| E204813 | 2026-11 | 152.17 |
| E204825 | 2026-11 | 176.48 |
| E204946 | 2026-11 | 147.57 |
| E205031 | 2026-11 | 180.27 |
| E205041 | 2026-11 | 168.35 |
| E205055 | 2026-11 | 202.03 |
| E205229 | 2026-11 | 191.20 |
| E205457 | 2026-11 | 143.43 |
| E205492 | 2026-11 | 142.15 |
| E205501 | 2026-11 | 141.30 |
| E205615 | 2026-11 | 149.10 |
| E205723 | 2026-11 | 176.67 |
| E205786 | 2026-11 | 141.33 |
| E205789 | 2026-11 | 189.00 |
| E205927 | 2026-11 | 228.55 |
| E205975 | 2026-11 | 161.77 |
| E206003 | 2026-11 | 202.83 |
| E206018 | 2026-11 | 139.78 |
| E206157 | 2026-11 | 180.80 |
| E206159 | 2026-11 | 177.87 |
| E206176 | 2026-11 | 179.72 |
| E206179 | 2026-11 | 148.07 |
| E206185 | 2026-11 | 160.28 |
| E206253 | 2026-11 | 190.85 |
| E206566 | 2026-11 | 202.05 |
| E206686 | 2026-11 | 193.70 |
| E206704 | 2026-11 | 182.48 |
| E206773 | 2026-11 | 167.72 |
| E206787 | 2026-11 | 197.70 |
| E206801 | 2026-11 | 144.37 |
| E206868 | 2026-11 | 190.98 |
| E206900 | 2026-11 | 143.90 |
| E206904 | 2026-11 | 144.22 |
| E206967 | 2026-11 | 167.98 |
| E206976 | 2026-11 | 179.20 |
| E207050 | 2026-11 | 124.40 |
| E207067 | 2026-11 | 182.98 |
| E207200 | 2026-11 | 169.18 |
| E207402 | 2026-11 | 181.08 |
| E207425 | 2026-11 | 155.35 |
| E207480 | 2026-11 | 202.28 |
| E207538 | 2026-11 | 175.83 |
| E207560 | 2026-11 | 153.67 |
| E207591 | 2026-11 | 169.23 |

… (197 more rows in the original file)

## ticket\_files/hos\_config\_prod.json

[Open the file](output/ticket_files/hos_config_prod.json) · JSON data, 2 KB

```
{
 "site": "GLMR-PROD",
 "updated": "2026-11-25",
 "terminals": {
  "BLU": {
   "name": "Blue Island, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "GAL": {
   "name": "Galesburg, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "CHM": {
   "name": "Champaign, IL",
   "tz": "America/Chicago",
   "designated": true
  },
  "MKE": {
   "name": "Milwaukee, WI",
   "tz": "America/Chicago",
   "designated": true
  },
  "KEW": {
   "name": "Kewanee, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "PTG": {
   "name": "Portage, IN",
   "tz": "America/Chicago",
   "designated": false
  },
  "JOL": {
   "name": "Joliet, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "MDT": {
   "name": "Mendota, IL",
   "tz": "America/Chicago",
   "designated": false
  },
  "TOL": {
   "name": "Toledo, OH",
   "tz": "America/New_York",
   "designated": true
  },
  "BUF": {
   "name": "Buffalo, NY",
   "tz": "America/New_York",
   "designated": true
  },
  "FTW": {
   "name": "Fort Wayne, IN",
   "tz": "America/Indiana/Indianapolis",
   "designated": true
  },
  "WAU": {
   "name": "Wauseon, OH",
   "tz": "America/New_York",
   "designated": false
  },
  "GSH": {
   "name": "Goshen, IN",
   "tz": "America/Indiana/Indianapolis",
   "designated": false
  },
  "ERI": {
   "name": "Erie, PA",
   "tz": "America/New_York",
   "designated": false
  }
 },
 "call_board": {
  "host": "crewcall-p1",
  "drop_dir": "/crewdesk/out",
  "poll_sec": 60
 },
 "avail_snap_min": 1,
 "switches": {
  "HF3_UTC": "Y",
  "HF3_INTERIM": "Y",
  "HF3_LIMBO_REST": "Y",
  "HF3_CONTACT": "Y",
  "HF3_MONTH_SPLIT": "Y",
  "HF3_CONSEC7": "N",
  "HF3_TOLERANT": "Y"
 }
}
```
