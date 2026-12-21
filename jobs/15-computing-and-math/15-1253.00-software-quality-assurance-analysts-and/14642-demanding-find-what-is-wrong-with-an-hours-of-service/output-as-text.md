# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Run\_4471\_Problem\_Report.docx

[Open the file](output/Run_4471_Problem_Report.docx) · Word document, 80 KB

To: Virginia Johnson, QA Manager \| From: Keith Ivanova \| June 18, 2026  
RoadLedger 6.4.2, May 31 to June 13, 2026, 52 drivers \| Goes with Run_4471_Violation_Workbook.xlsx

**Do not act on run 4471, and do not install 6.4.3 as described.** Nineteen of the 34 rows in the run are wrong, and it misses 13 real violations. 6.4.3 would leave most of that in place, accuse two more drivers by mistake and hide three real violations.

|                        | **Rows** | **Right** | **Real, wrong minutes** | **False** | **Real but missing** |
|------------------------|----------|-----------|-------------------------|-----------|----------------------|
| **Run 4471 (6.4.2)**   | 34       | 15        | 2                       | 17        | 13                   |
| **6.4.3 as described** | 31       | 13        | 2                       | 16        | 15                   |
| **Correct list**       | 30       | 30        | 0                       | 0         | 0                    |

**The twelve letters (section 2).** The violation holds up in eight, but only two can go as printed.

| **Send as printed (2)**     | 1093, 3316                                                             |
|-----------------------------|------------------------------------------------------------------------|
| **Correct and reissue (6)** | 1012, 1184, 1342, 1733, 2344, 3140                                     |
| **Withdraw (4)**            | 2155, 2409, 3108, and 1205 if Safety accepts his adverse driving claim |

**The twelve problems, in the order I would fix them (sections 5 and 6)**

|     | **Problem**                                                                     | **Effect**                         |
|-----|---------------------------------------------------------------------------------|------------------------------------|
| 1   | A break made of two entries, or one that crosses midnight, is not counted       | 8 false rows, 1 with wrong minutes |
| 2   | 34-hour restart is refused unless it covers two nights. The spec is out of date | 5 false rows                       |
| 3   | Adverse driving code extends the driving limit but not the 14-hour limit        | 3 false rows, 1 with wrong minutes |
| 4   | Joliet log day is cut at midnight Eastern                                       | 1 false row, 1 missed              |
| 5   | Rest and break times are rounded to the quarter hour                            | 7 missed                           |
| 6   | Office edits count before the driver accepts them                               | 3 missed                           |
| 7   | Split rest is accepted with no sleeper berth time                               | 2 missed                           |
| 8   | Letters: 11-hour and 14-hour citations are swapped                              | 4 of 12 letters                    |
| 9   | Letters: break rule is the wording from before September 2020                   | 4 of 12 letters                    |
| 10  | Letters: violation date is taken from UTC                                       | 2 of 12 letters                    |
| 11  | Dashboard leaves out the last day                                               | Shows 31, not 34                   |
| 12  | Day view shows hours and minutes as if they were decimal hours                  | Both day views I was given         |

**For Chidi.** Problems 1 to 7 need to go in together, with one rerun after all seven. Your Joliet change is right but must not go in without problem 1. The other two items in 6.4.3 should be dropped (section 4).

**For Kimberly.** Your seven questions are answered in section 1. Five adverse driving claims need your ruling; please look at 1578 first (section 3). Ten drivers who were not in the run belong on the list. Three of them, 1237, 1455 and 3071, each drove more than seven hours past the 14-hour limit.

**How sure this is.** I applied the rules to the log events minute by minute to get the correct list. Applying them again with problems 1 to 7 switched on gives run 4471 back exactly, all 34 rows (section 7). I did not have the source code or the text of Part 395, so Safety should confirm the citations before letters go out.

#### 1. Kimberly's seven questions

Times are home terminal time. Problem numbers refer to section 6.

##### 1. Driver 2155, June 2, break

**He is right. Withdraw the letter.**

He was off duty 09:40 to 10:00 and fueling, on duty, until 10:15. That is 35 minutes in a row without driving, and since September 2020 any mix of off duty, sleeper and on-duty time counts. He then drove 265 minutes, well under eight hours. The module tested the 20 and the 15 separately (problem 1). 6.4.3 would not clear this, because neither entry is 30 minutes on its own.

##### 2. Driver 1205, June 8, 14-hour

**The row comes off, as long as you accept his adverse driving claim.**

Since September 2020 the exception adds two hours to both limits: 11 becomes 13 and 14 becomes 16. He came on at 05:00, so his limit was 21:00. He stopped driving at 20:20. The module adds the two hours to driving only (problem 3). Chidi's answer, that the 14-hour row is a separate rule and right, describes the rule before that change.

##### 3. Driver 2409, June 8 and 9, 70-hour

**He is right. Both rows come off. Withdraw the letter.**

He was off from 01:15 Sunday to 12:05 Monday, 34 hours 50 minutes. That is a full restart. His total was 10.00 hours at the end of June 8 and 17.42 at the end of June 9, not 74.00 and 71.85.

Chidi is correct that the module follows spec section 4.6. The spec is what is wrong. It still asks for two periods from 1:00 to 5:00 a.m., a condition that took effect in July 2013, was suspended in December 2014 and is no longer in 395.3(c) (problem 2). The same fault put three rows on driver 1660.

##### 4. Driver 3108, June 8, 70-hour

**He is right. Withdraw the letter.**

On a log day that runs midnight to midnight Central, his eight-day total at the end of June 8 is 69.93 hours. The module cut his days at midnight Eastern and got 70.60 (problem 4). The day view you had open has the same fault: its grid is one hour late, although it is marked CDT.

##### 5. Driver 1752, June 10

**Nothing is missing. He had no violation.**

He used a valid sleeper berth split: 3 h 05 min off duty (09:20 to 12:25) and 7 h 10 min in the sleeper (16:15 to 23:25). Together that is 10 h 15 min, with at least seven in the berth. Neither period counts against the 14 hours. From 05:00 to 02:50 is 21 h 50 min. Less the 10 h 15 min of rest, that leaves 11 h 35 min. He drove 7 h 50 min around the first rest and 7 h 15 min around the second, both under 11. This has nothing to do with Joliet. He is a Carlisle driver.

##### 6. Driver 1450, June 9

**Nothing is missing. The 21 miles were personal conveyance.**

He went off duty at 18:15. At 20:10 he marked personal conveyance, "bobtail, terminal to residence", and cleared it at 20:48 in Mannsville, 21 miles away. Personal conveyance is off-duty time, so it is not driving past the 14 hours. He still had 10 h 35 min off before coming on at 04:50. No driving event is missing, so there is nothing to ask the tablet vendor. Whether that trip was a proper use of personal conveyance is your decision.

##### 7. Driver 2033, June 4

**Nothing is missing. He had no violation.**

He came on at 04:50, so his 14 hours ended at 18:50. He last drove at 17:05. From then until 20:15 he was on duty but not driving. The rule limits driving after the 14th hour, not work. He drove 10 h 10 min in all.

#### 2. What to do with each of the twelve letters

Only letters 2 and 12 can go as they are. If you need the six reissues before the letter fixes are in, type them by hand from this table and the correct list.

| **Letter** | **Driver** | **Row** | **Action**          | **What is wrong or must change**                                                                                                                                                                                               |
|------------|------------|---------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1          | 1012       | 001     | Correct and reissue | Date is June 3, not June 4. Cite 395.3(a)(2).                                                                                                                                                                                  |
| 2          | 1093       | 002     | Send as printed     | C70, June 7, 13:00, 1 hr 0 min. All correct.                                                                                                                                                                                   |
| 3          | 1184       | 003     | Correct and reissue | Cite 395.3(a)(3)(i). Date, time and minutes are right.                                                                                                                                                                         |
| 4          | 1205       | 004     | Withdraw            | If you disallow his adverse claim instead, the violation stands at 19:20 for 1 hr 0 min. The letter must then cite 395.3(a)(2).                                                                                                |
| 5          | 1342       | 007     | Correct and reissue | Replace the rule wording (problem 9). Date, time and minutes are right.                                                                                                                                                        |
| 6          | 1733       | 021     | Correct and reissue | Starts 16:13, not 13:28. Over by 12 min, not 2 hr 57 min. Replace the rule wording.                                                                                                                                            |
| 7          | 2155       | 023     | Withdraw            | His break was good.                                                                                                                                                                                                            |
| 8          | 2344       | 027     | Correct and reissue | Starts 20:40, not 19:30. Over by 25 min, not 1 hr 35 min. Cite 395.3(a)(2) and say the limit was 16 hours under 395.1(b)(1). If you disallow his adverse claim, 19:30 and 1 hr 35 min are right and only the citation changes. |
| 9          | 2409       | 028     | Withdraw            | He had a full restart. Row 029 comes off too.                                                                                                                                                                                  |
| 10         | 3108       | 031     | Withdraw            | His total never reached 70 hours.                                                                                                                                                                                              |
| 11         | 3140       | 032     | Correct and reissue | Replace the rule wording. Date, time and 7 min are right.                                                                                                                                                                      |
| 12         | 3316       | 034     | Send as printed     | C70, June 10, 12:35, 1 hr 20 min. All correct.                                                                                                                                                                                 |

- **Suspensions.** You said two of these drivers are one step from a suspension. The folder does not say which two. Please check them against this table before anything else.

- **Driver 1342** has a second violation on the correct list: W14 on June 11, 12 minutes. Letter 5 covers June 4 only.

- **Do not print more letters from run 4471.** Twelve of its 26 drivers come off the list completely: 1205, 1388, 1578, 1590, 1619, 1660, 2155, 2290, 2409, 3052, 3108 and 3227 (1205 and 1578 only if you accept their claims).

#### 3. Decisions that belong to Safety

These are not software problems. The correct list takes the position shown. The workbook sheet "Open decisions" gives the exact rows that change if you decide the other way.

**Adverse driving claims.** The module does not judge a claim (REQ-4.7). I treated all five as accepted.

| **Driver** | **Entered**   | **Driver's remark (shortened)**                          | **If you disallow it**                                               |
|------------|---------------|----------------------------------------------------------|----------------------------------------------------------------------|
| 1578       | June 5 17:10  | "Usual Friday backup Scranton", "knew it would be slow"  | W14 row 015 comes back (75 min) and a D11 row of 5 min is added      |
| 1205       | June 8 16:40  | Hail and flooding, road shut, "not forecast at dispatch" | W14 row 004 comes back (60 min)                                      |
| 1421       | June 11 14:05 | Dense fog, "not in forecast at dispatch"                 | D11 row 011 goes from 17 to 137 min. W14 row 012 comes back (12 min) |
| 2187       | June 11 13:20 | Crash on I-90, "not posted at dispatch"                  | A D11 row of 70 min is added (June 11, 16:45)                        |
| 2344       | June 4 15:55  | I-90 closed, hazmat rollover "after I was rolling"       | W14 row 027 goes from 25 back to 95 min                              |

Driver 1578 needs the closest look. The exception is for conditions the driver did not know about and could not reasonably have known about. This driver's own remark says it was expected.

- **Unaccepted office edits.** Five edits that change on-duty time to off duty are waiting for the driver (1237, 1318, 1533, 2126, 3011). If 1237 and 2126 accept theirs, their three rows come off. Please find out whether each driver was really relieved from duty before anyone presses for acceptance.

- **Small overages.** Rows 008 (12 min), 021 (12 min), 024 (9 min) and 032 (7 min) are violations and stay on the list. Whether one that small gets a letter or a conversation is up to you.

- **Two rows from one shift.** One short rest gave 1237, 1266, 1455 and 3071 both a W14 and a D11 row. Driver 1421 has a B30 and a D11 row from one shift. Whether that counts as one violation or two under the 90-day policy is up to you.

- **Newly listed drivers.** 1129, 1237, 1455, 1687, 1714, 2126, 2262, 3071, 3194 and 3285 were not in the run. Whether and when to write to them is up to you.

- **Personal conveyance.** Whether 1450's trips home and back on June 9 and 10 were proper use.

- **The restart rule in the spec.** Safety is the business owner of the spec, so please approve the change to REQ-4.6b (problem 2).

#### 4. Should 6.4.3 go in?

**No, not as Chidi describes it.** One of the three changes is right. It should be held and go in with problem 1.

| **Change in 6.4.3**                                             | **Verdict**              | **Why**                                                                                                                                                                                                                                                                                         |
|-----------------------------------------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Count on duty as a break when the entry is 30 minutes or longer | Drop. It changes nothing | 6.4.2 already does this. On June 9 driver 1507's 40-minute on-duty stop ended row 013 at 26 minutes; without it the row would be 71. The real fault is that entries in a row are not added together. 2155 and the other false B30 rows would stay, except 3227, which the Joliet change clears. |
| Cut the Joliet day at midnight Central                          | Keep, with problem 1     | It clears 3108 and 3227 and finds a real violation for 3194. But breaks that cross midnight Central would then be cut in two, as they are now at midnight Eastern. That puts false B30 rows on 3089 (27 min) and 3160 (53 min), both June 11.                                                   |
| Leave off anything less than 15 minutes over                    | Drop                     | The limits have no tolerance and REQ-4.1 says durations are not rounded. It would hide real violations for 1342 (W14, 12 min), 2218 (9 min) and 3140 (7 min), and 1733's once its minutes are corrected. The only false row it would remove is 1421's W14, and not for the right reason.        |

**What the list would look like.** 31 rows: the 34 in run 4471, less six, plus three. The sheet "6.4.3 forecast" in the workbook shows all 31.

| **Group**             | **Rows** | **Which**                                                                                             |
|-----------------------|----------|-------------------------------------------------------------------------------------------------------|
| Right                 | 13       | 001, 002, 003, 005, 006, 007, 010, 011, 013, 014, 022, 034, and new 3194 (C70, June 8, 23:44, 16 min) |
| Real, wrong minutes   | 2        | 021 (1733), 027 (2344)                                                                                |
| False                 | 16       | 004, 009, 015, 016, 017, 018, 019, 020, 023, 025, 026, 028, 029, 030, and new 3089 and 3160           |
| Dropped from run 4471 | 6        | False: 012, 031, 033. Real: 008, 024, 032                                                             |
| Real but missing      | 15       | 1129, 1237 (2 rows), 1455 (2), 1687, 1714, 2126, 2262, 3071 (2), 3285, and rows 008, 024, 032         |

Letters 4, 6, 7, 8 and 9 would come out of the rerun just as wrong as they are now. The letter faults (problems 8 to 10) are not in 6.4.3 at all.

This forecast takes Chidi's three items as written and changes nothing else. If his new break test also stops rounding, or reads the whole entry before it is cut at midnight, a few B30 rows move. I tried those versions. The list came to between 29 and 37 rows, with 16 to 22 of them wrong every time.

**Chidi's other answers.** 1205 and 2409 are covered in questions 2 and 3 above. The module is not missing 14-hour violations for 1752 or 2033, and 1450 has no missing event. The module does miss eight W14 and D11 rows, for other drivers and other reasons (problems 5, 6 and 7).

#### 5. The order I would fix things in

False rows come first, because they accuse drivers who did nothing wrong. Missed violations come next. I worked out the list after each step, and in this order no step adds a false row.

| **Step** | **Fix problem** | **Why here**                                                       | **Rows** | **Right** | **Wrong min.** | **False** | **Missing** |
|----------|-----------------|--------------------------------------------------------------------|----------|-----------|----------------|-----------|-------------|
|          | Today           |                                                                    | 34       | 15        | 2              | 17        | 13          |
| 1        | 1 Breaks        | Most false rows. Must come before 4 and 5                          | 26       | 16        | 1              | 9         | 13          |
| 2        | 2 Restart       | Needs the spec change first, so ask Safety now. Must come before 6 | 21       | 16        | 1              | 4         | 13          |
| 3        | 3 Adverse code  | Clears three more false rows                                       | 18       | 17        | 0              | 1         | 13          |
| 4        | 4 Joliet day    | Clears the last false row                                          | 18       | 18        | 0              | 0         | 12          |
| 5        | 5 Rounding      | Largest group of missed violations                                 | 25       | 25        | 0              | 0         | 5           |
| 6        | 6 Office edits  | Three more missed                                                  | 28       | 28        | 0              | 0         | 2           |
| 7        | 7 Split rest    | Last two missed                                                    | 30       | 30        | 0              | 0         | 0           |

**The order matters.** Three of these fixes do harm if they go in too early:

| **If this goes in** | **without this** | **the run gains these false rows**                              |
|---------------------|------------------|-----------------------------------------------------------------|
| 4 Joliet day        | 1 Breaks         | 3089 and 3160, B30, June 11                                     |
| 5 Rounding          | 1 Breaks         | 1619 (June 10), 3089 (June 4, 5 and 12), 3227 (June 9), all B30 |
| 6 Office edits      | 2 Restart        | 1318, C70, June 8, 105 min                                      |

- **Problems 1 to 7** belong in one release, with one rerun at the end. No list from a partial fix should reach Safety.

- **Problems 8, 9 and 10** are separate from the calculation and can be worked on at the same time. They must be in before RoadLedger prints another letter.

- **Problems 11 and 12** come last. They mislead, but they do not change the list or a letter.

- **The recap file** is also wrong, on 133 of 728 driver-days for 18 drivers (problems 2, 4, 5 and 6). Please do not use it for hours available until the rerun.

#### 6. The problems in detail

Every example uses events in hos_events_0523_0614.csv, so each one can be reproduced by auditing that driver and log day in 6.4.2. I did not have the source code. "Where to look" is my inference from the release notes. Row numbers are run 4471 rows; A-numbers are rows added on the correct list.

##### Problem 1. Non-driving time in a row is not added up for the break rule

| **What it does**      | The B30 check looks at one stored entry at a time. Two entries back to back are not added together. An entry that runs past midnight is cut in two, and neither piece is long enough.                                                                     |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it should do** | Count any 30 minutes in a row without driving, in any mix of off duty, sleeper berth and on duty, including across midnight. 395.3(a)(3)(ii), REQ-4.4.                                                                                                    |
| **What sets it off**  | A stop of 30 minutes or more, made up of two or more entries or crossing midnight, where no single piece is long enough, and driving that passes 8 hours if the stop is ignored. "Midnight" is Eastern for all terminals, so 23:00 at Joliet (problem 4). |
| **To reproduce**      | Driver 2155, June 2. Drive 255 min, off duty 20, on duty 15, drive 265. Expected: no row. Actual: B30 at 14:00, 40 min. For comparison, driver 1507 on June 9 shows that one on-duty entry of 40 minutes is accepted.                                     |
| **Where to look**     | RL-2203 in 6.4.0 stores duty status in separate rows by log day, and the B30 check reads that table.                                                                                                                                                      |
| **Affected**          | Rows 009, 016, 017, 023, 025, 026, 030 and 033 come off. Row 021 changes. Drivers 1388, 1590, 1619, 1733, 2155, 2290, 3052 and 3227.                                                                                                                      |

| **Row** | **Driver** | **Log entries in the stop**                    | **In a row** | **How the module saw it**       |
|---------|------------|------------------------------------------------|--------------|---------------------------------|
| 009     | 1388       | June 13 09:58, on duty 18 + off duty 14        | 32 min       | 18 and 14                       |
| 016     | 1590       | June 11 23:38 to 00:10, on duty                | 32 min       | 22 and 10, cut at midnight      |
| 017     | 1619       | June 4 09:37, off duty 12 + sleeper 20         | 32 min       | 12 and 20                       |
| 021     | 1733       | June 12 07:40, off duty 16 + on duty 17        | 33 min       | 16 and 17                       |
| 023     | 2155       | June 2 09:40, off duty 20 + on duty 15         | 35 min       | 20 and 15                       |
| 025     | 2290       | June 8 23:38 to 00:10, off duty                | 32 min       | 22 and 10, cut at midnight      |
| 026     | 2290       | June 9 23:45 to 00:20, off duty                | 35 min       | 15 and 20, cut at midnight      |
| 030     | 3052       | June 9 09:50 Central, on duty 17 + off duty 19 | 36 min       | 17 and 19                       |
| 033     | 3227       | June 3 22:48 to 23:22 Central, off duty        | 34 min       | 12 and 22, cut at 23:00 Central |

This is not the old break rule. If only off duty and sleeper time counted, this period would have about 120 B30 rows instead of 13.

##### Problem 2. The 34-hour restart needs two nights (spec fault)

| **What it does**      | Credits a restart only if the 34 hours include two periods from 1:00 to 5:00 a.m. The module does what REQ-4.6b says. The requirement is wrong.                                                 |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it should do** | Return the 70-hour total to zero after any 34 or more hours off duty in a row. 395.3(c). REQ-4.6b dates from spec version 2.1 in 2013. It was carried forward when the rule changed.            |
| **What sets it off**  | A rest of 34 hours or more that covers fewer than two full 1:00 to 5:00 periods. Typical cases: home after 1:00 a.m. Sunday and back Monday, or home Saturday and back before 5:00 a.m. Monday. |
| **To reproduce**      | Driver 2409, off June 7 01:15 to June 8 12:05 (34 h 50 min). Expected: restart credited June 8, total 10.00. Actual: restart_credited = N, total 74.00, C70 rows on June 8 and 9.               |
| **Where to look**     | Change REQ-4.6b first, then the module. Safety should approve the wording. Suggested: "A restart is credited when the driver has been off duty for 34 or more consecutive hours."               |
| **Affected**          | Rows 018, 019, 020 (1660) and 028, 029 (2409) come off. Recap totals are too high on 29 driver-days for 1318, 1619, 1660, 1805 and 2409.                                                        |

| **Driver** | **Off duty from** | **to**           | **Length**  | **Full 1 to 5 a.m. periods** | **Run: total that day** | **Correct** |
|------------|-------------------|------------------|-------------|------------------------------|-------------------------|-------------|
| 1660       | Sun June 7 01:30  | Mon June 8 13:40 | 36 h 10 min | 1                            | 78.75                   | 10.33       |
| 2409       | Sun June 7 01:15  | Mon June 8 12:05 | 34 h 50 min | 1                            | 74.00                   | 10.00       |
| 1318       | Sun June 7 01:05  | Mon June 8 12:20 | 35 h 15 min | 1                            | 69.50                   | 10.00       |
| 1619       | Sat May 30 15:09  | Mon June 1 04:44 | 37 h 35 min | 1                            | 57.08                   | 9.95        |
| 1619       | Sat June 6 15:24  | Mon June 8 04:48 | 37 h 24 min | 1                            | 64.32                   | 8.02        |
| 1805       | Sat June 6 15:41  | Mon June 8 04:54 | 37 h 13 min | 1                            | 64.63                   | 8.68        |

Driver 1805 shows the edge. The driver came back at 05:01 on June 1 and got the restart, and came back at 04:54 on June 8 and did not.

##### Problem 3. The adverse driving code does not extend the 14-hour limit

| **What it does**      | Raises the driving limit from 660 to 780 minutes, but still tests W14 against 840 minutes.                                                                                                              |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it should do** | Add two hours to both: 780 minutes of driving and 960 minutes of elapsed time. 395.1(b)(1) as amended September 29, 2020, REQ-4.7. The spec is right here and the module is not.                        |
| **What sets it off**  | An ADV annotation in the duty period, and driving after the 14th hour.                                                                                                                                  |
| **To reproduce**      | Driver 1205, June 8. On duty 05:00, ADV at 16:40, last driving ends 20:20. Expected: no row. Actual: W14 at 19:20, 60 min, limit_min 840.                                                               |
| **Where to look**     | RL-2244 in 6.4.1 raises "the driving limit to 780 minutes". It does not mention the 14 hours. The W14 letter text leaves out the extra two hours as well; the D11 text has them.                        |
| **Affected**          | Rows 004, 012 and 015 come off. Row 027 changes. All four depend on Safety accepting the claims (section 3). The fifth ADV claim, 2187, is handled correctly because the driving ended inside 14 hours. |

| **Row** | **Driver** | **On duty** | **Run: limit ends** | **Correct: limit ends** | **Last driving** | **Result**          |
|---------|------------|-------------|---------------------|-------------------------|------------------|---------------------|
| 004     | 1205       | 05:00       | 19:00               | 21:00                   | 20:20            | Comes off           |
| 012     | 1421       | 04:30       | 18:30               | 20:30                   | 18:42            | Comes off           |
| 015     | 1578       | 05:30       | 19:30               | 21:30                   | 20:45            | Comes off           |
| 027     | 2344       | 04:40       | 18:40               | 20:40                   | 21:05            | 25 min over, not 95 |

##### Problem 4. The Joliet log day is cut at midnight Eastern

| **What it does**      | Closes every driver's log day at midnight Eastern, which is 23:00 at Joliet. The 70-hour totals, the recap and the day view all use that day.                                                                                                        |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it should do** | Cut the day at midnight home terminal time, from home_tz on the roster. REQ-4.2, REQ-6.1.                                                                                                                                                            |
| **What sets it off**  | A Joliet driver with on-duty or driving time between 23:00 and midnight Central. That hour goes to the next log day. The Joliet day view in the folder is also drawn one hour late.                                                                  |
| **To reproduce**      | Driver 3108, June 8. Expected: total 69.93, no row. Actual: total 70.60, C70 at 22:24, 36 min. Then driver 3194, same day. Expected: C70 at 23:44, 16 min. Actual: total 69.27, no row.                                                              |
| **Where to look**     | RL-2210 in 6.4.0 moved Joliet into the Watertown job.                                                                                                                                                                                                |
| **Affected**          | Row 031 (3108) comes off. Row A12 (3194) is added. Row 033 (3227) is cut at the wrong midnight but comes off through problem 1. Recap hours are wrong on 59 driver-days for eight Joliet drivers: 3089, 3108, 3160, 3194, 3227, 3253, 3316 and 3342. |

| **On-duty minutes**         | **6/1** | **6/2** | **6/3** | **6/4** | **6/5** | **6/6** | **6/7** | **6/8** | **Eight days** | **Hours** |
|-----------------------------|---------|---------|---------|---------|---------|---------|---------|---------|----------------|-----------|
| 3108, Eastern day (run)     | 527     | 528     | 522     | 546     | 519     | 512     | 522     | 560     | 4,236          | 70.60     |
| 3108, Central day (correct) | 527     | 528     | 522     | 546     | 519     | 512     | 522     | 520     | 4,196          | 69.93     |
| 3194, Eastern day (run)     | 180     | 538     | 576     | 554     | 584     | 579     | 569     | 576     | 4,156          | 69.27     |
| 3194, Central day (correct) | 240     | 538     | 576     | 554     | 584     | 579     | 569     | 576     | 4,216          | 70.27     |

(picture: RoadLedger day view grid for driver 3108 on June 8, with every change of status drawn one hour later than the log)

*Day view for 3108, June 8, marked CDT. The grid shows off duty ending at 20:40 and driving from 21:00. His log says 19:40 and 20:00 Central.*

##### Problem 5. Rest and break times are rounded to the quarter hour

| **What it does**      | Rounds the length of each off-duty period and each break to the nearest 15 minutes, then compares it to the limit.                                                                                                                                       |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it should do** | Compare whole minutes, not rounded. REQ-4.1.                                                                                                                                                                                                             |
| **What sets it off**  | A rest of 9 h 53 min to 9 h 59 min (becomes 10:00), time off of 33 h 53 min to 33 h 59 min (becomes 34:00), or a break of 23 to 29 minutes (becomes 30). In these logs 9:53, 9:54, 33:54, 24 min and 27 min were all credited. 9:50 and 22 min were not. |
| **To reproduce**      | Driver 3071, off June 2 17:50 to June 3 03:43 Central (9 h 53 min). Expected: W14 at 03:58 and D11 at 04:58. Actual: rest_credit_h = 10.00, no rows. For comparison, driver 1266 rested 9 h 50 min on June 2 and was listed.                             |
| **Where to look**     | RL-2231 in 6.4.1 replaced the elapsed time routine with the one Driver Payroll uses. All 523 rest_credit_h values in the recap are exact quarter hours.                                                                                                  |
| **Affected**          | Seven rows are added: A01 (1129), A04 and A05 (1455), A07 (1714), A09 (2262), A10 and A11 (3071). The recap shows a false restart for 1714 on June 7.                                                                                                    |

| **Added row** | **Driver** | **Actual length**                | **Credited as** | **What it hid**               |
|---------------|------------|----------------------------------|-----------------|-------------------------------|
| A10, A11      | 3071       | Rest of 9 h 53 min, June 2 to 3  | 10 h            | W14, 440 min and D11, 380 min |
| A04, A05      | 1455       | Rest of 9 h 54 min, June 9 to 10 | 10 h            | W14, 465 min and D11, 395 min |
| A07           | 1714       | Off 33 h 54 min, June 5 to 7     | 34 h, restart   | C70, June 8, 170 min          |
| A01           | 1129       | On duty 27 min, June 12 09:47    | 30 min break    | B30, 35 min                   |
| A09           | 2262       | Off duty 24 min, June 10 09:58   | 30 min break    | B30, 27 min                   |

This fault can only hide violations. Rounding down never takes a good rest below a limit, because 10, 34 and 30 are themselves on the quarter hour.

##### Problem 6. Office edits count before the driver accepts them

| **What it does**      | Uses edits with record_status 3 (change requested) as if they were in force. They replace the driver's own entry at the same time.                                                                             |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **What it should do** | Use active events only (record_status 1). An office edit goes to the driver, who accepts or rejects it. Spec section 3.                                                                                        |
| **What sets it off**  | A type 1 event with record_status 3. Rejected edits (status 4) are correctly ignored, and accepted ones are correctly used.                                                                                    |
| **To reproduce**      | Driver 1237, June 10. The log has on duty at 18:00 and off duty at 18:50. A pending edit puts off duty at 18:00. Expected: rest of 9 h 40 min, W14 and D11 on June 11. Actual: rest_credit_h = 10.50, no rows. |
| **Where to look**     | RL-2236 in 6.4.1 made office edits show "right away".                                                                                                                                                          |
| **Affected**          | Three rows are added: A02 and A03 (1237), A08 (2126). Recap hours or totals are too low on 24 driver-days for 1237, 1318, 1533, 2126 and 3011.                                                                 |

| **Driver** | **Edit**                             | **On-duty time removed** | **Effect on the list**                                        |
|------------|--------------------------------------|--------------------------|---------------------------------------------------------------|
| 1237       | June 10 18:00, post-trip to off duty | 50 min                   | Hides W14 (445 min) and D11 (390 min)                         |
| 2126       | June 3 09:55, detention to off duty  | 145 min                  | Hides C70 on June 7 (100 min). Run total 69.50, correct 71.92 |
| 1318       | June 4 19:05, detention to off duty  | 150 min                  | None, because the June 8 restart covers it                    |
| 1533       | June 11 14:05, to off duty           | 33 min                   | None                                                          |
| 3011       | June 10 12:04 Central, to off duty   | 32 min                   | None                                                          |


… (the rest is in the original file)

## Run\_4471\_Violation\_Workbook.xlsx

[Open the file](output/Run_4471_Violation_Workbook.xlsx) · Excel workbook, 28 KB

**Sheet: Correct list**

| violation\_id | run\_id | driver\_id | terminal | log\_date | rule\_code | start\_utc | start\_local | over\_min | limit\_min |
|---|---|---|---|---|---|---|---|---|---|
| 4471-001 | 4471 | 1012 | WTN | 2026-06-03 | W14 | 2026-06-04T00:20Z | 2026-06-03 20:20 | 60 | 840 |
| 4471-002 | 4471 | 1093 | WTN | 2026-06-07 | C70 | 2026-06-07T17:00Z | 2026-06-07 13:00 | 60 | 4200 |
| 4471-A01 | 4471 | 1129 | WTN | 2026-06-12 | B30 | 2026-06-12T17:52Z | 2026-06-12 13:52 | 35 | 480 |
| 4471-003 | 4471 | 1184 | WTN | 2026-06-03 | D11 | 2026-06-03T21:10Z | 2026-06-03 17:10 | 22 | 660 |
| 4471-A02 | 4471 | 1237 | WTN | 2026-06-11 | W14 | 2026-06-11T08:45Z | 2026-06-11 04:45 | 445 | 840 |
| 4471-A03 | 4471 | 1237 | WTN | 2026-06-11 | D11 | 2026-06-11T09:40Z | 2026-06-11 05:40 | 390 | 660 |
| 4471-005 | 4471 | 1266 | WTN | 2026-06-03 | W14 | 2026-06-03T08:30Z | 2026-06-03 04:30 | 440 | 840 |
| 4471-006 | 4471 | 1266 | WTN | 2026-06-03 | D11 | 2026-06-03T09:30Z | 2026-06-03 05:30 | 380 | 660 |
| 4471-007 | 4471 | 1342 | CAR | 2026-06-04 | B30 | 2026-06-04T17:52Z | 2026-06-04 13:52 | 18 | 480 |
| 4471-008 | 4471 | 1342 | CAR | 2026-06-11 | W14 | 2026-06-11T23:05Z | 2026-06-11 19:05 | 12 | 840 |
| 4471-010 | 4471 | 1421 | WTN | 2026-06-11 | B30 | 2026-06-11T22:10Z | 2026-06-11 18:10 | 32 | 480 |
| 4471-011 | 4471 | 1421 | WTN | 2026-06-11 | D11 | 2026-06-11T22:25Z | 2026-06-11 18:25 | 17 | 780 |
| 4471-A04 | 4471 | 1455 | CAR | 2026-06-10 | W14 | 2026-06-10T08:36Z | 2026-06-10 04:36 | 465 | 840 |
| 4471-A05 | 4471 | 1455 | CAR | 2026-06-10 | D11 | 2026-06-10T09:46Z | 2026-06-10 05:46 | 395 | 660 |
| 4471-013 | 4471 | 1507 | CAR | 2026-06-09 | B30 | 2026-06-09T18:16Z | 2026-06-09 14:16 | 26 | 480 |
| 4471-014 | 4471 | 1533 | CAR | 2026-06-09 | W14 | 2026-06-09T23:00Z | 2026-06-09 19:00 | 30 | 840 |
| 4471-A06 | 4471 | 1687 | CAR | 2026-06-09 | W14 | 2026-06-10T02:00Z | 2026-06-09 22:00 | 95 | 840 |
| 4471-A07 | 4471 | 1714 | CAR | 2026-06-08 | C70 | 2026-06-08T12:00Z | 2026-06-08 08:00 | 170 | 4200 |
| 4471-021 | 4471 | 1733 | CAR | 2026-06-12 | B30 | 2026-06-12T20:13Z | 2026-06-12 16:13 | 12 | 480 |
| 4471-022 | 4471 | 2071 | SYR | 2026-06-13 | W14 | 2026-06-13T23:10Z | 2026-06-13 19:10 | 35 | 840 |
| 4471-A08 | 4471 | 2126 | SYR | 2026-06-07 | C70 | 2026-06-07T15:40Z | 2026-06-07 11:40 | 100 | 4200 |
| 4471-024 | 4471 | 2218 | SYR | 2026-06-10 | D11 | 2026-06-10T21:05Z | 2026-06-10 17:05 | 9 | 660 |
| 4471-A09 | 4471 | 2262 | SYR | 2026-06-10 | B30 | 2026-06-10T18:04Z | 2026-06-10 14:04 | 27 | 480 |
| 4471-027 | 4471 | 2344 | SYR | 2026-06-04 | W14 | 2026-06-05T00:40Z | 2026-06-04 20:40 | 25 | 960 |
| 4471-A10 | 4471 | 3071 | JOL | 2026-06-03 | W14 | 2026-06-03T08:58Z | 2026-06-03 03:58 | 440 | 840 |
| 4471-A11 | 4471 | 3071 | JOL | 2026-06-03 | D11 | 2026-06-03T09:58Z | 2026-06-03 04:58 | 380 | 660 |
| 4471-032 | 4471 | 3140 | JOL | 2026-06-13 | B30 | 2026-06-13T18:54Z | 2026-06-13 13:54 | 7 | 480 |
| 4471-A12 | 4471 | 3194 | JOL | 2026-06-08 | C70 | 2026-06-09T04:44Z | 2026-06-08 23:44 | 16 | 4200 |
| 4471-A13 | 4471 | 3285 | JOL | 2026-06-04 | W14 | 2026-06-05T01:55Z | 2026-06-04 20:55 | 110 | 840 |
| 4471-034 | 4471 | 3316 | JOL | 2026-06-10 | C70 | 2026-06-10T17:35Z | 2026-06-10 12:35 | 80 | 4200 |

**Sheet: Run 4471 row check**

| violation\_id | driver\_id | terminal | log\_date | rule\_code | Run: start\_local | Run: over\_min | Run: limit\_min | Result | Correct start\_local | Correct over\_min | Correct limit\_min | Why | Report problem | Letter |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4471-001 | 1012 | WTN | 2026-06-03 | W14 | 2026-06-03 20:20 | 60 | 840 | Stays | 2026-06-03 20:20 | 60 | 840 | On duty 06:20, so the 14 hours ended 20:20. Drove 20:20 to 21:20. The 7 h 20 min off duty in mid-shift was not in a sleeper berth and has no partner rest, so it does not stop the clock. |   | 1: Correct and reissue |
| 4471-002 | 1093 | WTN | 2026-06-07 | C70 | 2026-06-07 13:00 | 60 | 4200 | Stays | 2026-06-07 13:00 | 60 | 4200 | No 34-hour restart since May 31. Reached 70 hours at 13:00 and drove to 14:00 (total 71 h 20 min). The payroll edit at 10:20 was rejected by the driver and is rightly ignored. |   | 2: Send as printed |
| 4471-003 | 1184 | WTN | 2026-06-03 | D11 | 2026-06-03 17:10 | 22 | 660 | Stays | 2026-06-03 17:10 | 22 | 660 | Drove 280 + 250 + 152 = 682 minutes against 660. |   | 3: Correct and reissue |
| 4471-004 | 1205 | WTN | 2026-06-08 | W14 | 2026-06-08 19:20 | 60 | 840 | Comes off |   |   |   | Adverse code entered 16:40 in this duty period. Both limits go up two hours, so the 14-hour limit becomes 16 (21:00). Driving stopped at 20:20, 15 h 20 min after coming on. Driving was 10 h 55 min. Comes off as long as Safety accepts the claim. | 3 | 4: Withdraw if claim accepted |
| 4471-005 | 1266 | WTN | 2026-06-03 | W14 | 2026-06-03 04:30 | 440 | 840 | Stays | 2026-06-03 04:30 | 440 | 840 | Off duty 18:20 to 04:10 is 9 h 50 min, short of 10 hours. The June 2 duty period carries on, so all 440 minutes driven on June 3 are past the 14 hours. |   |   |
| 4471-006 | 1266 | WTN | 2026-06-03 | D11 | 2026-06-03 05:30 | 380 | 660 | Stays | 2026-06-03 05:30 | 380 | 660 | Same short rest as 4471-005. The driver had 600 minutes of driving on June 2, so the 660 limit was reached after one hour on June 3. |   |   |
| 4471-007 | 1342 | CAR | 2026-06-04 | B30 | 2026-06-04 13:52 | 18 | 480 | Stays | 2026-06-04 13:52 | 18 | 480 | Only stop was 12 minutes (10:05 to 10:17). Drove 265 + 233 = 498 minutes without a 30-minute interruption. |   | 5: Correct and reissue |
| 4471-008 | 1342 | CAR | 2026-06-11 | W14 | 2026-06-11 19:05 | 12 | 840 | Stays | 2026-06-11 19:05 | 12 | 840 | On duty 05:05, so the 14 hours ended 19:05. Drove to 19:17. Twelve minutes is small but it is over. |   |   |
| 4471-009 | 1388 | WTN | 2026-06-13 | B30 | 2026-06-13 14:22 | 36 | 480 | Comes off |   |   |   | On duty 18 min then off duty 14 min, 09:58 to 10:30, is 32 minutes in a row without driving. The break is good. Drove 268 minutes after it. | 1 |   |
| 4471-010 | 1421 | WTN | 2026-06-11 | B30 | 2026-06-11 18:10 | 32 | 480 | Stays | 2026-06-11 18:10 | 32 | 480 | Interruption ended 10:00. Drove 270 + 242 = 512 minutes after it; a 10-minute stop at 14:30 does not count. The adverse exception does not move the break rule. |   |   |
| 4471-011 | 1421 | WTN | 2026-06-11 | D11 | 2026-06-11 18:25 | 17 | 780 | Stays | 2026-06-11 18:25 | 17 | 780 | Adverse code entered, so the limit is 780. Drove 797 minutes. Still 17 over. |   |   |
| 4471-012 | 1421 | WTN | 2026-06-11 | W14 | 2026-06-11 18:30 | 12 | 840 | Comes off |   |   |   | Adverse code entered 14:05, so the 14-hour limit becomes 16 (20:30). Driving stopped at 18:42. Comes off as long as Safety accepts the claim. | 3 |   |
| 4471-013 | 1507 | CAR | 2026-06-09 | B30 | 2026-06-09 14:16 | 26 | 480 | Stays | 2026-06-09 14:16 | 26 | 480 | First stop was 21 minutes, too short. Passed 8 hours at 14:16 and drove to 14:42, when a 40-minute on-duty stop ended the violation. |   |   |
| 4471-014 | 1533 | CAR | 2026-06-09 | W14 | 2026-06-09 19:00 | 30 | 840 | Stays | 2026-06-09 19:00 | 30 | 840 | On duty 05:00, so the 14 hours ended 19:00. Drove 19:00 to 19:30. The 2 h 30 min off duty does not stop the clock. |   |   |
| 4471-015 | 1578 | CAR | 2026-06-05 | W14 | 2026-06-05 19:30 | 75 | 840 | Comes off |   |   |   | Adverse code entered 17:10. With the two extra hours the limit is 21:30 and driving stopped at 20:45. Comes off only if Safety accepts the claim. The remark says "usual Friday backup" and "knew it would be slow". If disallowed, this row stays and a D11 row of 5 minutes (20:40) is added. | 3 |   |
| 4471-016 | 1590 | CAR | 2026-06-12 | B30 | 2026-06-12 03:54 | 102 | 480 | Comes off |   |   |   | On duty 23:38 to 00:10 is 32 minutes without driving. The module cut it at midnight into 22 and 10. | 1 |   |
| 4471-017 | 1619 | CAR | 2026-06-04 | B30 | 2026-06-04 13:47 | 53 | 480 | Comes off |   |   |   | Off duty 12 min then sleeper 20 min, 09:37 to 10:09, is 32 minutes in a row. The break is good. | 1 |   |
| 4471-018 | 1660 | CAR | 2026-06-08 | C70 | 2026-06-08 15:15 | 430 | 4200 | Comes off |   |   |   | Off duty 36 h 10 min (Sun June 7 01:30 to Mon June 8 13:40) is a restart. The total at the end of June 8 is 10.33 hours, not 78.75. | 2 |   |
| 4471-019 | 1660 | CAR | 2026-06-09 | C70 | 2026-06-09 14:31 | 459 | 4200 | Comes off |   |   |   | Same restart as 4471-018. The total at the end of June 9 is 19.83 hours, not 78.82. | 2 |   |
| 4471-020 | 1660 | CAR | 2026-06-10 | C70 | 2026-06-10 16:07 | 193 | 4200 | Comes off |   |   |   | Same restart as 4471-018. The total at the end of June 10 is 26.50 hours, not 74.05. | 2 |   |
| 4471-021 | 1733 | CAR | 2026-06-12 | B30 | 2026-06-12 13:28 | 177 | 480 | Changes | 2026-06-12 16:13 | 12 | 480 | Off duty 16 min then on duty 17 min, 07:40 to 08:13, is 33 minutes in a row and counts. Then drove 492 minutes without another, so there is a real violation: it starts 16:13, not 13:28, and is 12 minutes, not 177. | 1 | 6: Correct and reissue |
| 4471-022 | 2071 | SYR | 2026-06-13 | W14 | 2026-06-13 19:10 | 35 | 840 | Stays | 2026-06-13 19:10 | 35 | 840 | On duty 05:10, so the 14 hours ended 19:10. Drove 19:10 to 19:45. No adverse code. |   |   |
| 4471-023 | 2155 | SYR | 2026-06-02 | B30 | 2026-06-02 14:00 | 40 | 480 | Comes off |   |   |   | Off duty 20 min then fueling 15 min, 09:40 to 10:15, is 35 minutes in a row. The break is good. Drove 265 minutes after it. | 1 | 7: Withdraw |
| 4471-024 | 2218 | SYR | 2026-06-10 | D11 | 2026-06-10 17:05 | 9 | 660 | Stays | 2026-06-10 17:05 | 9 | 660 | Drove 290 + 265 + 114 = 669 minutes against 660. Nine minutes is small but it is over. |   |   |
| 4471-025 | 2290 | SYR | 2026-06-09 | B30 | 2026-06-09 04:57 | 92 | 480 | Comes off |   |   |   | Off duty 23:38 to 00:10 is 32 minutes. The module cut it at midnight into 22 and 10. | 1 |   |
| 4471-026 | 2290 | SYR | 2026-06-10 | B30 | 2026-06-10 04:25 | 30 | 480 | Comes off |   |   |   | Off duty 23:45 to 00:20 is 35 minutes. The module cut it at midnight into 15 and 20. | 1 |   |
| 4471-027 | 2344 | SYR | 2026-06-04 | W14 | 2026-06-04 19:30 | 95 | 840 | Changes | 2026-06-04 20:40 | 25 | 960 | Adverse code entered 15:55, so the 14-hour limit becomes 16 hours (960), ending 20:40. Drove until 21:05. The violation starts 20:40 and is 25 minutes, not 95. If Safety disallows the claim, the row goes back to 19:30 and 95 minutes. | 3 | 8: Correct and reissue |
| 4471-028 | 2409 | SYR | 2026-06-08 | C70 | 2026-06-08 18:40 | 225 | 4200 | Comes off |   |   |   | Off duty 34 h 50 min (Sun June 7 01:15 to Mon June 8 12:05) is a restart. The total at the end of June 8 is 10.00 hours, not 74.00. | 2 | 9: Withdraw |
| 4471-029 | 2409 | SYR | 2026-06-09 | C70 | 2026-06-09 18:34 | 96 | 4200 | Comes off |   |   |   | Same restart as 4471-028. The total at the end of June 9 is 17.42 hours, not 71.85. | 2 |   |
| 4471-030 | 3052 | JOL | 2026-06-09 | B30 | 2026-06-09 13:56 | 42 | 480 | Comes off |   |   |   | On duty 17 min then off duty 19 min, 09:50 to 10:26 Central, is 36 minutes in a row. The break is good. | 1 |   |
| 4471-031 | 3108 | JOL | 2026-06-08 | C70 | 2026-06-08 22:24 | 36 | 4200 | Comes off |   |   |   | On a Central log day the total at the end of June 8 is 69.93 hours. It never reaches 70. The 70.60 in the run is for a day cut at midnight Eastern. | 4 | 10: Withdraw |
| 4471-032 | 3140 | JOL | 2026-06-13 | B30 | 2026-06-13 13:54 | 7 | 480 | Stays | 2026-06-13 13:54 | 7 | 480 | Only stop was 14 minutes. Drove 255 + 232 = 487 minutes. Seven minutes is small but it is over. |   | 11: Correct and reissue |
| 4471-033 | 3227 | JOL | 2026-06-04 | B30 | 2026-06-04 03:34 | 23 | 480 | Comes off |   |   |   | Off duty 22:48 to 23:22 Central is 34 minutes. The module cut it at 23:00 Central (midnight Eastern) into 12 and 22. | 1, 4 |   |
| 4471-034 | 3316 | JOL | 2026-06-10 | C70 | 2026-06-10 12:35 | 80 | 4200 | Stays | 2026-06-10 12:35 | 80 | 4200 | No restart since June 3. Reached 70 hours at 12:35 and drove to 13:55 (total 71.58). The payroll edit at 10:20 was rejected by the driver and is rightly ignored. |   | 12: Send as printed |

**Sheet: Rows added**

| violation\_id | driver\_id | terminal | log\_date | rule\_code | start\_local | over\_min | limit\_min | Why run 4471 missed it | Report problem |
|---|---|---|---|---|---|---|---|---|---|
| 4471-A01 | 1129 | WTN | 2026-06-12 | B30 | 2026-06-12 13:52 | 35 | 480 | The stop from 09:47 to 10:14 was 27 minutes on duty. The module rounded it to 30 and called it a break. Drove 262 + 253 = 515 minutes. | 5 |
| 4471-A02 | 1237 | WTN | 2026-06-11 | W14 | 2026-06-11 04:45 | 445 | 840 | An office edit the driver has not accepted turned 50 minutes of post-trip time into off duty and made the rest 10 h 30 min. The rest on the log is 9 h 40 min (18:50 to 04:30), so the June 10 duty period carries on. | 6 |
| 4471-A03 | 1237 | WTN | 2026-06-11 | D11 | 2026-06-11 05:40 | 390 | 660 | Same short rest. The driver had 605 minutes of driving on June 10, so 660 was reached 55 minutes into June 11. | 6 |
| 4471-A04 | 1455 | CAR | 2026-06-10 | W14 | 2026-06-10 04:36 | 465 | 840 | Rest was 9 h 54 min (18:22 to 04:16). The module rounded it to 10.00 hours. The June 9 duty period carries on. | 5 |
| 4471-A05 | 1455 | CAR | 2026-06-10 | D11 | 2026-06-10 05:46 | 395 | 660 | Same short rest. The driver had 590 minutes of driving on June 9. | 5 |
| 4471-A06 | 1687 | CAR | 2026-06-09 | W14 | 2026-06-09 22:00 | 95 | 840 | The module paired 7 h 25 min with 2 h 45 min as split rest. Neither was in a sleeper berth (day cab). On duty 05:40, so the 14 hours ended 19:40. Drove 22:00 to 23:35. | 7 |
| 4471-A07 | 1714 | CAR | 2026-06-08 | C70 | 2026-06-08 08:00 | 170 | 4200 | Off duty 33 h 54 min (Fri June 5 19:36 to Sun June 7 05:30). The module rounded it to 34.00 and credited a restart. Without it the driver reached 70 hours at 08:00 on June 8 and drove 170 minutes more. | 5 |
| 4471-A08 | 2126 | SYR | 2026-06-07 | C70 | 2026-06-07 11:40 | 100 | 4200 | A payroll edit the driver has not accepted took 145 minutes of on-duty time off June 3. With it back in the total reached 70 hours at 11:40 on June 7 and drove to 13:20 (total 71.92). | 6 |
| 4471-A09 | 2262 | SYR | 2026-06-10 | B30 | 2026-06-10 14:04 | 27 | 480 | The stop from 09:58 to 10:22 was 24 minutes. The module rounded it to 30. Drove 258 + 249 = 507 minutes. | 5 |
| 4471-A10 | 3071 | JOL | 2026-06-03 | W14 | 2026-06-03 03:58 | 440 | 840 | Rest was 9 h 53 min (17:50 to 03:43 Central). The module rounded it to 10.00 hours. The June 2 duty period carries on. | 5 |
| 4471-A11 | 3071 | JOL | 2026-06-03 | D11 | 2026-06-03 04:58 | 380 | 660 | Same short rest. The driver had 600 minutes of driving on June 2. | 5 |
| 4471-A12 | 3194 | JOL | 2026-06-08 | C70 | 2026-06-08 23:44 | 16 | 4200 | On a Central log day the driver reached 70 hours at 23:44 on June 8 and drove on past midnight. The module closed the day at 23:00 Central with 69.27 hours. | 4 |
| 4471-A13 | 3285 | JOL | 2026-06-04 | W14 | 2026-06-04 20:55 | 110 | 840 | The module paired 7 h 15 min with 2 h 50 min as split rest. Neither was in a sleeper berth (day cab). On duty 04:40, so the 14 hours ended 18:40. Drove 20:55 to 22:45 Central. | 7 |

**Sheet: Open decisions**

| driver\_id | Item | How the correct list treats it | What changes if it is decided the other way | What the record says / what to ask |
|---|---|---|---|---|
| 1205 | Adverse claim, June 8 16:40 | Accepted | 4471-004 comes back: W14, 19:20, 60 minutes, limit 840 | Hail and flooding, road shut, "not forecast at dispatch" |
| 1421 | Adverse claim, June 11 14:05 | Accepted | 4471-011 changes to 16:25, 137 minutes, limit 660. 4471-012 comes back: W14, 18:30, 12 minutes, limit 840 | Dense fog, "not in forecast at dispatch" |
| 1578 | Adverse claim, June 5 17:10 | Accepted (doubtful: look at this one first) | 4471-015 comes back: W14, 19:30, 75 minutes, limit 840. One row is added: D11, 20:40, 5 minutes, limit 660 | "Usual Friday backup Scranton", "knew it would be slow" |
| 2187 | Adverse claim, June 11 13:20 | Accepted | One row is added: D11, June 11, 16:45, 70 minutes, limit 660 | Crash on I-90, "not posted at dispatch". No row in the run or on the correct list |
| 2344 | Adverse claim, June 4 15:55 | Accepted | 4471-027 goes back to 19:30, 95 minutes, limit 840 | Hazmat rollover, I-90 closed "after I was rolling" |
| 1237 | Office edit, June 10 18:00: post-trip to off duty | Not accepted by driver, so ignored | If the driver accepts it, 4471-A02 and 4471-A03 come off (rest becomes 10 h 30 min) | Was the driver in fact released on arrival? |
| 2126 | Payroll edit, June 3 09:55: detention to off duty | Not accepted by driver, so ignored | If the driver accepts it, 4471-A08 comes off (total becomes 69.50 hours) | Was the driver relieved of all duty while at the consignee? |
| 1318 | Payroll edit, June 4 19:05: detention to off duty | Not accepted by driver, so ignored | No row changes | Same question as 2126 |
| 1533 | Payroll edit, June 11 14:05: to off duty | Not accepted by driver, so ignored | No row changes | No reason given with the edit |
| 3011 | Payroll edit, June 10 12:04 Central: to off duty | Not accepted by driver, so ignored | No row changes | No reason given with the edit |

**Sheet: 6.4.3 forecast**

| Run 4471 row | driver\_id | terminal | log\_date | rule\_code | start\_local | over\_min | limit\_min | Against the correct list | Note |
|---|---|---|---|---|---|---|---|---|---|
| 4471-001 | 1012 | WTN | 2026-06-03 | W14 | 2026-06-03 20:20 | 60 | 840 | Right |   |
| 4471-002 | 1093 | WTN | 2026-06-07 | C70 | 2026-06-07 13:00 | 60 | 4200 | Right |   |
| 4471-003 | 1184 | WTN | 2026-06-03 | D11 | 2026-06-03 17:10 | 22 | 660 | Right |   |
| 4471-004 | 1205 | WTN | 2026-06-08 | W14 | 2026-06-08 19:20 | 60 | 840 | False |   |
| 4471-005 | 1266 | WTN | 2026-06-03 | W14 | 2026-06-03 04:30 | 440 | 840 | Right |   |
| 4471-006 | 1266 | WTN | 2026-06-03 | D11 | 2026-06-03 05:30 | 380 | 660 | Right |   |
| 4471-007 | 1342 | CAR | 2026-06-04 | B30 | 2026-06-04 13:52 | 18 | 480 | Right |   |
| 4471-009 | 1388 | WTN | 2026-06-13 | B30 | 2026-06-13 14:22 | 36 | 480 | False |   |
| 4471-010 | 1421 | WTN | 2026-06-11 | B30 | 2026-06-11 18:10 | 32 | 480 | Right |   |
| 4471-011 | 1421 | WTN | 2026-06-11 | D11 | 2026-06-11 18:25 | 17 | 780 | Right |   |
| 4471-013 | 1507 | CAR | 2026-06-09 | B30 | 2026-06-09 14:16 | 26 | 480 | Right |   |
| 4471-014 | 1533 | CAR | 2026-06-09 | W14 | 2026-06-09 19:00 | 30 | 840 | Right |   |
| 4471-015 | 1578 | CAR | 2026-06-05 | W14 | 2026-06-05 19:30 | 75 | 840 | False | False only if Safety accepts the adverse claim. |
| 4471-016 | 1590 | CAR | 2026-06-12 | B30 | 2026-06-12 03:54 | 102 | 480 | False |   |
| 4471-017 | 1619 | CAR | 2026-06-04 | B30 | 2026-06-04 13:47 | 53 | 480 | False |   |
| 4471-018 | 1660 | CAR | 2026-06-08 | C70 | 2026-06-08 15:15 | 430 | 4200 | False |   |
| 4471-019 | 1660 | CAR | 2026-06-09 | C70 | 2026-06-09 14:31 | 459 | 4200 | False |   |
| 4471-020 | 1660 | CAR | 2026-06-10 | C70 | 2026-06-10 16:07 | 193 | 4200 | False |   |
| 4471-021 | 1733 | CAR | 2026-06-12 | B30 | 2026-06-12 13:28 | 177 | 480 | Wrong start and minutes | Should be 16:13, 12 minutes, limit 480. |
| 4471-022 | 2071 | SYR | 2026-06-13 | W14 | 2026-06-13 19:10 | 35 | 840 | Right |   |
| 4471-023 | 2155 | SYR | 2026-06-02 | B30 | 2026-06-02 14:00 | 40 | 480 | False |   |
| 4471-025 | 2290 | SYR | 2026-06-09 | B30 | 2026-06-09 04:57 | 92 | 480 | False |   |
| 4471-026 | 2290 | SYR | 2026-06-10 | B30 | 2026-06-10 04:25 | 30 | 480 | False |   |
| 4471-027 | 2344 | SYR | 2026-06-04 | W14 | 2026-06-04 19:30 | 95 | 840 | Wrong start and minutes | Should be 20:40, 25 minutes, limit 960. |
| 4471-028 | 2409 | SYR | 2026-06-08 | C70 | 2026-06-08 18:40 | 225 | 4200 | False |   |
| 4471-029 | 2409 | SYR | 2026-06-09 | C70 | 2026-06-09 18:34 | 96 | 4200 | False |   |
| 4471-030 | 3052 | JOL | 2026-06-09 | B30 | 2026-06-09 13:56 | 42 | 480 | False |   |
| new | 3089 | JOL | 2026-06-11 | B30 | 2026-06-11 04:11 | 27 | 480 | False | Off duty 23:41 to 00:16 Central (35 min) would be cut at midnight Central into 19 and 16. |
| new | 3160 | JOL | 2026-06-11 | B30 | 2026-06-11 04:28 | 53 | 480 | False | On duty 23:49 to 00:21 Central (32 min) would be cut at midnight Central into 11 and 21. |
| new | 3194 | JOL | 2026-06-08 | C70 | 2026-06-08 23:44 | 16 | 4200 | Right | True violation that run 4471 missed. The Joliet change finds it. |
| 4471-034 | 3316 | JOL | 2026-06-10 | C70 | 2026-06-10 12:35 | 80 | 4200 | Right |   |

**Sheet: Totals and notes**

| Correct list, May 31 to June 13, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Terminal | D11 | W14 | B30 | C70 | Total | Run 4471 file | Dashboard |
| CAR | 1 | 4 | 3 | 1 | 9 | 11 | 11 |
| JOL | 1 | 2 | 1 | 2 | 6 | 5 | 4 |
| SYR | 1 | 2 | 1 | 1 | 5 | 8 | 7 |
| WTN | 4 | 3 | 2 | 1 | 10 | 10 | 9 |
| All | 7 | 11 | 7 | 5 | 30 | 34 | 31 |
| Check: run 4471 to correct list |   |   |   |   |   |   |   |
| Rows in run 4471 |   |   |   |   | 34 |   |   |
| Stay |   |   |   |   | 15 |   |   |
| Change |   |   |   |   | 2 |   |   |
| Come off |   |   |   |   | 17 |   |   |
| Added |   |   |   |   | 13 |   |   |
| Correct list (stay + change + added) |   |   |   |   | 30 |   |   |
| Rows on the Correct list sheet |   |   |   |   | 30 |   |   |
| Notes |   |   |   |   |   |   |   |
| Rows kept from run 4471 keep their violation\_id, so letters still match. Rows 4471-A01 to 4471-A13 were not in the run. Those numbers were assigned here and do not exist in RoadLedger. |   |   |   |   |   |   |   |
| The correct list treats all five adverse driving claims as accepted and all five unaccepted office edits as not in effect. That is what spec REQ-4.7 and section 3 say. See "Open decisions" for what changes otherwise. |   |   |   |   |   |   |   |
| A restart is 34 hours or more off duty in a row. The "two periods from 1:00 to 5:00 a.m." condition in spec REQ-4.6b was not applied, because it is not in the current 395.3(c). See problem 2 in the report. |   |   |   |   |   |   |   |
| Times in start\_local are home terminal time: Eastern for CAR, SYR and WTN, Central for JOL. Minutes are exact, with no rounding and no tolerance. |   |   |   |   |   |   |   |
| "Report problem" numbers refer to the problem report. |   |   |   |   |   |   |   |
