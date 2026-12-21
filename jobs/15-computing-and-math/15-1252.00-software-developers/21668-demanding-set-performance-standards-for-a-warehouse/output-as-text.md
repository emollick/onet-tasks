# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-009\_revC\_calculations.xlsx

[Open the file](output/PS-009_revC_calculations.xlsx) · Excel workbook, 4.7 MB

**Sheet: Summary**

| PS-009 rev C: limits and where they come from |   |   |   |   |   |
|---|---|---|---|---|---|
| Limits and results are formulas. Change a yellow input cell and they follow. |   |   |   |   |   |
| Settings for Brodhead |   |   |   |   |   |
| Tag | Setting | Value | Unit |   |   |
| LN2\_SPD | Line speed preset | 440 | ft/min |   |   |
| LN2\_RTMR | Reply timer | 250 | ms |   |   |
|   | Does the chosen speed pass both tests? | Use | Line time, table 1 |   |   |
| Limits |   |   |   |   |   |
| ID | Requirement | Limit | Unit and conditions | Today | How we got to it |
| SW-1 | Divert reply inside the timer | 0.9995 | of requests each night, inside the reply timer, at the PLC port | 99.60% on 5 January: misses | Loop allowance less Brodhead's share, over the questions per tote |
| SW-1 | Late replies in any 4 minutes | 12 | requests at most | 81 on 5 January: misses | Half of the loop |
| SW-2 | Handheld confirm | 0.4 | s average each night, trigger to screen | 0.31 s at 85 pickers: meets | Wait allowed in a line / scans in a line |
| SW-3 | Wave 1 planning | 15 | min from start to handhelds, done by 20:55 | 11 min on 5 January; about 12.9 expected at peak: meets | 20:40 to 20:55 |
| SW-4 | Order acknowledgment, Switchback's step | 60 | s for 99% of orders each month | 35 s in January: meets | Customer limit less the longest other steps |
| SW-5 | Load held | 4400 | totes an hour, 4 questions each, with every window full | Asked for 3,500 today, 3 questions each | Speed / window length x 60 |
| SW-5 | Night volume | 15180 | totes | 12,940 is the most so far | Busiest night + Laurel Summit peak |
| SW-6 | Availability | 0.9985 | of all minutes each calendar month | 99.90% with the evening patch counted: meets | Contract / (EDI provider x ERP) |
| SW-7 | Recovery | 5 | min from first missed reply to Switchback answering | 9 to 22 min by hand: misses | Spare minutes less walk-down |
| Sheets |   |   |   |   |   |
| Inputs |   | Every assumption with its source. Yellow cells can be changed |   |   |   |
| Timer |   | Safe reply time at each tunnel, speed and item length |   |   |   |
| Line time |   | Which speed finishes the night; recovery limit; fill sensitivity |   |   |   |
| Replies |   | Allowance, and 5 January measured against each timer |   |   |   |
| Orders &amp; availability |   | Acknowledgment chain, wave 1, availability |   |   |   |
| Handhelds &amp; load |   | Confirm limit and the load from May |   |   |   |
| Proof |   | Pass marks for the acceptance tests |   |   |   |
| Checks |   | Where the files disagree (typed notes, not formulas) |   |   |   |
| Nights, Stops, Log |   | Source data with working columns |   |   |   |
| If you change the speed, the timer and recovery limit follow. Limits typed into the Word document do not: update them by hand. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs, here and on Timer, Line time, Replies and Proof. Column E is the name formulas use. |   |   |   |   |
| Chosen settings (sent to Brodhead) |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Line speed preset (LN2\_SPD) | 440 | ft/min | Recommendation. See Line time, table 1. Validated presets are 350, 400, 440, 480 only | Speed |
| Reply timer (LN2\_RTMR) | 250 | ms | Calculated: tightest tunnel at the chosen preset with the longest item, rounded down | Timer\_ms |
| Volume and the night |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Busiest night in the book, fresh totes | 12940 | totes | Calculated from line2\_nights\_nov-jan.xlsx (night of 5 January 2026) | Busiest |
| Laurel Summit peak night, items | 2240 | items | LD-2026-014 Schedule B, B3.1 | LS\_peak |
| of which cold-chain shippers | 900 | items | Schedule B, B3.1 | LS\_cold |
| Growth on top | 0 | % | Lewis 5 Feb: none, reissued every January | Growth |
| First tote at tunnel 1 | 21:00 | clock | Lewis 5 Feb | First\_tote |
| Last tote past tunnel 1 by | 01:10 | clock | Lewis 5 Feb (for the 01:30 trucks) | Last\_tote |
| Windows filled with fresh totes | 0.9 | share | Lewis 5 Feb. Already allows for loop totes and catch-up. Nights sheet shows 89.7% average | Fill |
| Jams, pull cords and drive faults | 12 | min/night | Lewis 5 Feb. Excludes anything Switchback causes | Mech\_stops |
| Round the loop, all causes | 5 | per 1,000 | Lewis 5 Feb, any night | Loop\_all |
| Conveyor |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Window length | 6 | ft | FS-01 4.2 | Window |
| Longest item allowed on Line 2 | 28 | in. | LS-28Q shipper, Schedule B, B4.1. Standard tote is 24 in.; the line can carry 32 in. | Item\_len |
| Standard tote length | 24 | in. | FS-01 3.1 | Tote\_len |
| Longest item the line can physically carry | 32 | in. | FS-01 3.2 | Max\_len |
| Tracking tolerance | 3 | in. | FS-01 6.2 and LN2\_TOL | Tol |
| PLC communications cycle | 20 | ms | FS-01 7.2. Counted twice: request waits for a cycle, answer waits for a cycle | Cycle |
| Tunnel 3 move on offer | 2 | ft | Fowler 9 Feb, \$31,400 | T3\_move |
| Scan tunnels from 4 May | 4 | tunnels | FS-01 2.1. Every tote asks at every tunnel | Tunnels |
| Scan tunnels today | 3 | tunnels | FS-01 1.3 | Tunnels\_now |
| Line speed today | 350 | ft/min | FS-01 4.1 | Speed\_now |
| No-reads, side-slips and full lanes, guaranteed | 3 | per 1,000 | FS-01 10.1 | Loop\_other |
| Loop capacity | 24 | items | FS-01 8.2. The 24th locks the merge and stops the line | Loop\_cap |
| Time round the loop | 4 | min | FS-01 8.1 | Loop\_min |
| Walk-down after a COMMS stop | 2.5 | min | FS-01 9.1 | Walk |
| Share of the loop Switchback may fill in one trip | 0.5 | share | Judgment: half for Switchback, half for everything else | Loop\_share |
| Handhelds |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Pickers on a peak night, May | 96 | pickers | Lewis 5 Feb | Pickers |
| Pickers on a peak night, today | 85 | pickers | Lewis 5 Feb | Pickers\_now |
| Labor standard | 8.6 | s/line | Lewis 5 Feb | Std\_line |
| of which waiting on Switchback | 1.2 | s/line | Lewis 5 Feb | Std\_wait |
| Scans in a line | 3 | scans | Lewis 5 Feb: bin, item, tote | Scans |
| Average confirm, January | 0.31 | s | Runbook, Handhelds | HH\_now |
| Orders and wave planning |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Order cut-off | 20:30 | clock | Schedule B, B1.3 | Cutoff |
| Acknowledge within | 10 | min | Schedule B, B1.2, for 99% of orders each month | Ack\_min |
| First wave on handhelds by | 20:55 | clock | Lewis 5 Feb | Wave\_due |
| Step 1: mailbox poll, longest wait | 300 | s | Runbook: every 5 min | St1 |
| Step 2: translate | 20 | s | Runbook: 20 s or less | St2 |
| Step 3: wait for the ERP batch, longest | 180 | s | Runbook: every 3 min | St3a |
| Step 3: ERP pass | 25 | s | Runbook: 25 s or less | St3b |
| Step 5: send the 855 | 15 | s | Runbook: 15 s or less | St5 |
| Step 4: Switchback, 99% of orders, January | 35 | s | Runbook | St4\_now |
| Wave 2 planning starts | 22:30 | clock | Runbook, Nightly jobs | W2 |
| Wave 3 planning starts | 00:00 | clock | Runbook, Nightly jobs | W3 |
| Planning run, longest | 5 | min | Runbook: 4 to 5 min | Plan\_min |
| Availability |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Ordering Service, each calendar month | 0.995 | share | Schedule B, B2.1. Suppliers' outages count (B2.3) | Av\_contract |
| EDI provider | 0.998 | share | Runbook, provider contract | Av\_EDI |

… (7 more rows in the original file)

**Sheet: Timer**

| Reply timer: how long each tunnel can wait |   |   |   |   |   |
|---|---|---|---|---|---|
| Time from the request leaving the PLC port to the last moment a reply can still fire the divert safely (ms) |   |   |   |   |   |
| 1  Stations and divert times |   |   |   |   |   |
| Tunnel | Photo-eye, ft | Divert, ft | Gap, ft | Divert set, ms | Source |
| T1 to D1 pusher | 14 | 23.25 | 9.25 | 380 | M101 rev 3; FS-01 5.2 |
| T2 to D2 pop-up | 61.4 | 68.05 | 6.65 | 250 | M101 rev 3; FS-01 5.2 |
| T3 to D3 pusher (new) | 104 | 111.5 | 7.5 | 380 | M101 rev 3; FS-01 5.2 |
| T4 to D4 / S01 swing arm | 171.25 | 179.25 | 8 | 420 | M101 rev 3; FS-01 5.2 |
| 2  Longest item allowed (28 in. shipper), tunnels as drawn: THE DESIGN CASE |   |   |   |   |   |
| Line speed, ft/min | 350 | 400 | 440 | 480 |   |
| T1 to D1 pusher | 722.857 | 580 | 489.091 | 413.333 |   |
| T2 to D2 pop-up | 407.143 | 320 | 264.546 | 218.333 |   |
| T3 to D3 pusher (new) | 422.857 | 317.5 | 250.454 | 194.583 |   |
| T4 to D4 / S01 swing arm | 468.571 | 352.5 | 278.636 | 217.083 |   |
| Tightest tunnel sets the timer | 407.143 | 317.5 | 250.454 | 194.583 |   |
| Which tunnel | T2 | T3 | T3 | T3 |   |
| Safe time = (gap - item length - tracking tolerance) / belt speed - divert set time - two PLC cycles. The request is built when the trailing edge clears the eye, so the front of the item is already one item length down the belt. |   |   |   |   |   |
| 3  Same item, Tunnel 3 moved upstream by the distance Brodhead offers |   |   |   |   |   |
| Line speed, ft/min | 350 | 400 | 440 | 480 |   |
| T1 to D1 pusher | 722.857 | 580 | 489.091 | 413.333 |   |
| T2 to D2 pop-up | 407.143 | 320 | 264.546 | 218.333 |   |
| T3 to D3 pusher (new) | 765.714 | 617.5 | 523.182 | 444.583 |   |
| T4 to D4 / S01 swing arm | 468.571 | 352.5 | 278.636 | 217.083 |   |
| Tightest tunnel sets the timer | 407.143 | 320 | 264.546 | 217.083 |   |
| Which tunnel | T2 | T2 | T2 | T4 |   |
| The timer is one value for the whole line (FS-01 7.5). Once T3 moves, T2 or T4 becomes the tightest, and they are welded in place. |   |   |   |   |   |
| 4  Standard 24 in. tote only: how Brodhead reached 236 ms |   |   |   |   |   |
| Line speed, ft/min | 350 | 400 | 440 | 480 |   |
| T1 to D1 pusher | 780 | 630 | 534.545 | 455 |   |
| T2 to D2 pop-up | 464.286 | 370 | 310 | 260 |   |
| T3 to D3 pusher (new) | 480 | 367.5 | 295.909 | 236.25 |   |
| T4 to D4 / S01 swing arm | 525.714 | 402.5 | 324.091 | 258.75 |   |
| Tightest tunnel sets the timer | 464.286 | 367.5 | 295.909 | 236.25 |   |
| Which tunnel | T2 | T3 | T3 | T3 |   |
| Correct arithmetic, but Laurel Summit's shipper is 28 in. and may not be repacked (Schedule B, B4.2). |   |   |   |   |   |
| 5  Longest item the line can physically carry (32 in.) |   |   |   |   |   |
| Line speed, ft/min | 350 | 400 | 440 | 480 |   |
| T1 to D1 pusher | 665.714 | 530 | 443.636 | 371.667 |   |
| T2 to D2 pop-up | 350 | 270 | 219.091 | 176.667 |   |
| T3 to D3 pusher (new) | 365.714 | 267.5 | 205 | 152.917 |   |
| T4 to D4 / S01 swing arm | 411.429 | 302.5 | 233.182 | 175.417 |   |
| Tightest tunnel sets the timer | 350 | 267.5 | 205 | 152.917 |   |
| Which tunnel | T2 | T3 | T3 | T3 |   |
| For information. The chosen timer is not safe for these, so they must stay off Line 2. |   |   |   |   |   |
| 6  What the \$31,400 buys |   |   |   |   |   |
| Line speed, ft/min | 350 | 400 | 440 | 480 |   |
| Extra time on the line timer, ms | 0 | 2.5 | 14.0909 | 22.5 |   |
| 7  If Tunnel 3 is hung short of the drawing |   |   |   |   |   |
| Timer lost per inch of T3 to D3 gap, at chosen speed, ms | 11.3636 |   |   |   |   |
| Margin left at the tightest tunnel after rounding, ms | 0.4545 |   |   |   |   |

**Sheet: Line time**

| Line speed: does the peak night finish, and does Switchback keep up? |   |   |   |   |   |
|---|---|---|---|---|---|
| Peak night = busiest night in the book + Laurel Summit peak, both on one Monday |   |   |   |   |   |
| Peak night, fresh totes | 15180 |   |   |   |   |
| Minutes from first tote to last | 250 |   |   |   |   |
| Minutes with belts moving, after mechanical stops | 238 |   |   |   |   |
| 1  The four validated presets |   |   |   |   |   |
| Line speed, ft/min | 350 | 400 | 440 | 480 | How |
| Windows a minute | 58.3333 | 66.6667 | 73.3333 | 80 | speed / window length |
| Fresh totes a minute at the planned fill | 52.5 | 60 | 66 | 72 | x windows filled |
| Running minutes needed | 289.143 | 253 | 230 | 210.833 | peak night / totes a minute |
| Spare minutes for anything Switchback causes | -51.1429 | -15 | 8 | 27.1667 | belts-moving minutes less minutes needed |
| Last tote past tunnel 1 (no Switchback stop) | 02:01 | 01:25 | 01:02 | 00:43 | first tote + running + mechanical stops |
| Peak night fits? | No | No | Yes | Yes | spare is zero or more |
| Safe reply timer, ms | 407 | 317 | 250 | 194 | Timer, table 2 |
| Late replies per 1,000 outside wave planning | 0 | 0.0522 | 0.0783 | 5.1184 | Replies, table 2: 5 January replies against this timer |
| Allowed per 1,000 | 0.5 | 0.5 | 0.5 | 0.5 | Replies, table 1 |
| Can Switchback keep up once planning is fixed? | Yes | Yes | Yes | No | late no more than allowed |
| Verdict | Too slow | Too slow | Use | Too fast | must pass both |
| 2  Recovery limit at the chosen speed |   |   |   |   |   |
| Spare minutes | 8 |   |   |   |   |
| Less walk-down after a COMMS stop | 2.5 |   |   |   |   |
| Longest outage the peak night can absorb | 5.5 |   |   |   |   |
| Recovery limit, whole minutes rounded down | 5 |   |   |   |   |
| Left over | 0.5 |   |   |   |   |
| Totes late for each minute past the spare | 66 |   |   |   |   |
| 3  The four 2025 failovers, replayed on the peak night at the chosen speed |   |   |   |   |   |
| When | Minutes to answer again | Belts stopped, min | Past 01:10 by, min | Totes late | Cause (runbook) |
| 11 Mar 2025, 22:52 | 14 | 16.5 | 8.5 | 561 | nisb-app1 power supply |
| 8 Jul 2025, 23:20 | 9 | 11.5 | 3.5 | 231 | Process ran out of memory |
| 24 Sep 2025, 21:47 | 22 | 24.5 | 16.5 | 1089 | Network switch restart |
| 2 Dec 2025, 00:11 | 11 | 13.5 | 5.5 | 363 | Process hung, killed by hand |
| Average | 14 |   |   |   |   |
| 4  How much the spare depends on fill, at the chosen speed |   |   |   |   |   |
| Windows filled | Spare, min | Recovery it allows, min |   |   |   |
| 0.86 | -2.6977 | 0 |   |   |   |
| 0.87 | 0.069 | 0 |   |   |   |
| 0.88 | 2.7727 | 0.2727 |   |   |   |
| 0.89 | 5.4157 | 2.9157 |   |   |   |
| 0.9 | 8 | 5.5 |   |   |   |
| 0.91 | 10.5275 | 8.0275 |   |   |   |
| 0.92 | 13 | 10.5 |   |   |   |
| Lowest fill at which the peak night still fits | 0.8697 |   |   |   |   |
| Fill on 5 January (Nights sheet) | 0.8909 |   |   |   |   |
| Spare at that fill, min | 5.6449 |   |   |   |   |

**Sheet: Replies**

| Divert replies: what is allowed and what happened on 5 January |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Both time stamps are from the PLC clock. The servers ran about 1.3 s ahead of it that night, so the two clocks are never subtracted. |   |   |   |   |   |   |
| 1  Allowance |   |   |   |   |   |   |
| Round the loop, all causes, per 1,000 totes | 5 |   |   |   |   |   |
| Less Brodhead's guaranteed share | 3 |   |   |   |   |   |
| Left for Switchback, per 1,000 totes | 2 |   |   |   |   |   |
| Questions asked about each tote | 4 |   |   |   |   |   |
| Late replies allowed, share of requests | 0.0005 |   |   |   |   |   |
| Replies that must arrive inside the timer, each night | 0.9995 |   |   |   |   |   |
| Wave 2 planning starts (day fraction) | 22:30 |   |   |   |   |   |
| Wave 3 planning starts | 1900-01-01 |   |   |   |   |   |
| 2  5 January replies against each candidate timer |   |   |   |   |   |   |
| Case | Timer, ms | Late, whole night | Late per 1,000 | Late outside planning | Late per 1,000 outside planning | Times the allowance, outside planning |
| Today's setting, 450 ms | 450 | 48 | 1.2323 | 0 | 0 | 0 |
| 350 ft/min | 407 | 56 | 1.4377 | 0 | 0 | 0 |
| 400 ft/min | 317 | 97 | 2.4904 | 2 | 0.0522 | 0.1045 |
| 440 ft/min | 250 | 155 | 3.9795 | 3 | 0.0783 | 0.1567 |
| 480 ft/min | 194 | 427 | 10.9628 | 196 | 5.1184 | 10.2369 |
| 480 ft/min with Tunnel 3 moved | 217 | 390 | 10.0128 | 196 | 5.1184 | 10.2369 |
| Brodhead's penciled 235 ms (24 in. totes only) | 235 | 259 | 6.6496 | 88 | 2.2981 | 4.5961 |
| 3  Where Switchback stands today against the chosen timer |   |   |   |   |   |   |
| Requests in the night | 38950 |   |   |   |   |   |
| of which outside wave planning | 38293 |   |   |   |   |   |
| Late or never answered, against the chosen timer | 155 |   |   |   |   |   |
| of which during wave planning | 152 |   |   |   |   |   |
| Inside the timer, whole night | 0.996 |   |   |   |   |   |
| Late allowed on that many requests | 19 |   |   |   |   |   |
| Most late in any one loop trip (4 min) | 81 |   |   |   |   |   |
| Limit for one loop trip | 12 |   |   |   |   |   |
| Ran out the 450 ms timer that night | 48 |   |   |   |   |   |
| Average reply at the PLC port, answered only, ms | 36.7308 |   |   |   |   |   |
| Worst reading on the ops board all night, ms | 65 |   |   |   |   |   |
| Slow replies (150 ms or more) outside planning | 196 |   |   |   |   |   |
| of those, between 226 and 250 ms | 193 |   |   |   |   |   |
| Seconds from wave 2 start to the 24th late reply (loop full) | 53.094 |   |   |   |   |   |
| Seconds from wave 3 start to the 24th late reply | 30.304 |   |   |   |   |   |
| Outside planning, most slow replies sit in one band about 200 ms above normal. The extra 200 ms falls on either leg and not inside Switchback. That is the pattern of a lost packet being sent again; the cause has not been confirmed on site. A 250 ms timer clears the band by a few ms. A 194 or 217 ms … |   |   |   |   |   |   |
| 4  By five minutes |   |   |   |   |   |   |
| From | Requests | Late against chosen timer | Ops board average, ms | Ops board worst, ms |   |   |
| 21:00 | 717 | 0 | 22.3166 | 33 |   |   |
| 21:05 | 771 | 1 | 22.1725 | 31 |   |   |
| 21:10 | 753 | 0 | 22.1607 | 36 |   |   |
| 21:15 | 799 | 0 | 22.3217 | 39 |   |   |
| 21:20 | 791 | 0 | 22.2933 | 37 |   |   |
| 21:25 | 752 | 0 | 22.3271 | 34 |   |   |
| 21:30 | 766 | 0 | 22.3551 | 36 |   |   |
| 21:35 | 796 | 0 | 22.3568 | 34 |   |   |
| 21:40 | 776 | 0 | 22.3505 | 35 |   |   |
| 21:45 | 528 | 0 | 22.303 | 33 |   |   |
| 21:50 | 568 | 0 | 22.2694 | 33 |   |   |
| 21:55 | 766 | 0 | 22.1684 | 36 |   |   |
| 22:00 | 789 | 0 | 22.2839 | 35 |   |   |
| 22:05 | 785 | 0 | 22.2828 | 32 |   |   |
| 22:10 | 774 | 0 | 22.332 | 34 |   |   |
| 22:15 | 757 | 0 | 22.2721 | 32 |   |   |
| 22:20 | 780 | 0 | 22.1962 | 32 |   |   |
| 22:25 | 795 | 0 | 22.4075 | 33 |   |   |
| 22:30 | 348 | 71 | 34.1207 | 56 |   |   |
| 22:35 | 777 | 0 | 22.3745 | 35 |   |   |
| 22:40 | 832 | 0 | 22.3017 | 32 |   |   |

… (33 more rows in the original file)

(1 chart on this sheet)

**Sheet: Orders &amp; availability**

| Order acknowledgment, wave planning and availability |   |   |   |
|---|---|---|---|
| 1  Longest an order can take before and after Switchback |   |   |   |
| Step | Longest, s |   | Why |
| 1 Mailbox poll | 300 |   | order lands just after a poll |
| 2 Translate | 20 |   |   |
| 3 Wait for the ERP batch | 180 |   | order lands just after a pass starts; the two schedules are not tied |
| 3 ERP pass | 25 |   |   |
| 5 Send the 855 | 15 |   |   |
| All steps except Switchback | 540 |   |   |
| Customer's limit | 600 |   |   |
| Left for Switchback (step 4), 99% of orders | 60 |   |   |
| Switchback in January, 99% of orders | 35 |   |   |
| Longest chain with Switchback at January speed, min | 9.5833 |   |   |
| 2  Wave 1 |   |   |   |
| Last cut-off order acknowledged by | 20:40 |   |   |
| First wave due on handhelds | 20:55 |   |   |
| Wave 1 planning limit, start to handhelds, min | 15 |   |   |
| 5 January, min | 11 |   |   |
| Same speed on the peak night, min | 12.9042 |   |   |
| Room left, min | 2.0958 |   |   |
| 3  Availability: three services in a row, no second path |   |   |   |
| Item | Share | Min a month | How |
| Ordering Service must be up | 0.995 | 216 | contract |
| EDI provider | 0.998 | 86.4 | provider contract |
| ERP | 0.9985 | 64.8 | 2025 record; assumes its planned work moves to 04:00 to 08:00 with notice |
| Switchback needs at least (exact) | 0.9985 | 65.1575 | contract / (EDI x ERP) |
| Switchback limit, rounded up to 0.01% | 0.9985 | 64.8 |   |
| Switchback 2025, unscheduled only | 0.9993 | 30.24 |   |
| Switchback with the evening patch counted | 0.999 | 42.24 | B2.2: only work from 04:00 to 08:00 with notice is excused |
| Whole chain, 2025 figures, evening patch counted | 0.9955 | 193.163 |   |
| Whole chain, 2025 figures, patch moved | 0.9958 | 181.205 |   |

**Sheet: Handhelds &amp; load**

| Handheld confirms, and the load to hold |   |   |   |
|---|---|---|---|
| 1  Handheld confirm |   |   |   |
| Wait on Switchback allowed in a line, s | 1.2 |   |   |
| Scans in a line | 3 |   |   |
| Average confirm, trigger to screen, s | 0.4 |   |   |
| January average, s | 0.31 |   |   |
| Room left, s | 0.09 |   |   |
| 2  Load from May against today |   |   |   |
| Load | From May | Today | How |
| Line speed, ft/min | 440 | 350 |   |
| Totes an hour with every window full | 4400 | 3500 | after any stop the queue fills every window (FS-01 4.3) |
| Divert requests a minute | 293.333 | 175 | one request per tote per tunnel |
| Divert requests a second | 4.8889 | 2.9167 |   |
| Increase in divert requests | 0.6762 |   |   |
| Handheld confirms a second | 33.4884 | 29.6512 | every picker at the labor standard |
| Totes in the night | 15180 | 12940 |   |
| Divert requests in the night | 60720 | 38820 | first trips only; loop totes add under 1% |

**Sheet: Proof**

| How many late replies a test may show |   |   |   |   |
|---|---|---|---|---|
| A test that just meets the limit proves little. These are the most failures that still give the wanted confidence. |   |   |   |   |
| Test | Trials | Failure rate allowed | Expected at the limit | Most failures to pass |
| Full peak night, divert requests | 60720 | 0.0005 | 30.36 | 21 |
| 500 test orders through step 4 | 500 | 0.01 | 5 | 1 |
| Failures in the November load test | 10548 | 0.0029 | 31 | left out of its "under 60 ms" figure |
| Chance of seeing this many failures or fewer if the true rate were exactly at the limit (Poisson). The pass mark is the largest count where that chance is below 1 - confidence. |   |   |   |   |
| Failures | Peak night | 500 orders |   |   |
| 0 | 0 | 0.0067 |   |   |
| 1 | 0 | 0.0404 |   |   |
| 2 | 0 | 0.1247 |   |   |
| 3 | 0 | 0.265 |   |   |
| 4 | 0 | 0.4405 |   |   |
| 5 | 0 | 0.616 |   |   |
| 6 | 0 | 0.7622 |   |   |
| 7 | 0 | 0.8666 |   |   |
| 8 | 0 | 0.9319 |   |   |
| 9 | 0 | 0.9682 |   |   |
| 10 | 0 | 0.9863 |   |   |
| 11 | 0.0001 | 0.9945 |   |   |
| 12 | 0.0001 | 0.998 |   |   |
| 13 | 0.0003 | 0.9993 |   |   |
| 14 | 0.0008 | 0.9998 |   |   |
| 15 | 0.0016 | 0.9999 |   |   |
| 16 | 0.0032 | 1 |   |   |
| 17 | 0.0061 | 1 |   |   |
| 18 | 0.011 | 1 |   |   |
| 19 | 0.0189 | 1 |   |   |
| 20 | 0.0307 | 1 |   |   |
| 21 | 0.0479 | 1 |   |   |
| 22 | 0.0716 | 1 |   |   |
| 23 | 0.1029 | 1 |   |   |
| 24 | 0.1425 | 1 |   |   |
| 25 | 0.1905 | 1 |   |   |
| 26 | 0.2466 | 1 |   |   |
| 27 | 0.3097 | 1 |   |   |
| 28 | 0.3781 | 1 |   |   |
| 29 | 0.4497 | 1 |   |   |
| 30 | 0.5222 | 1 |   |   |
| 31 | 0.5932 | 1 |   |   |
| 32 | 0.6605 | 1 |   |   |
| 33 | 0.7225 | 1 |   |   |
| 34 | 0.7778 | 1 |   |   |
| 35 | 0.8258 | 1 |   |   |
| 36 | 0.8663 | 1 |   |   |
| 37 | 0.8995 | 1 |   |   |
| 38 | 0.926 | 1 |   |   |
| 39 | 0.9467 | 1 |   |   |
| 40 | 0.9624 | 1 |   |   |
| 41 | 0.974 | 1 |   |   |
| 42 | 0.9824 | 1 |   |   |
| 43 | 0.9883 | 1 |   |   |
| 44 | 0.9924 | 1 |   |   |
| 45 | 0.9951 | 1 |   |   |
| 46 | 0.997 | 1 |   |   |
| 47 | 0.9981 | 1 |   |   |
| 48 | 0.9989 | 1 |   |   |
| 49 | 0.9993 | 1 |   |   |
| 50 | 0.9996 | 1 |   |   |
| 51 | 0.9998 | 1 |   |   |

… (9 more rows in the original file)

**Sheet: Checks**

| Where the files disagree, and what was done |   |   |   |
|---|---|---|---|
| Item | What the files say | What the numbers show | What PS-009 rev C does |
| Reply time on the ops board | Worst reading on 5 January: 65 ms | It times only the worker, not the queue ahead of it or the network. 48 requests timed out that night while it showed green | Measures at the PLC port |
| Night shift blames the 23:15 backup | Runbook, Nightly jobs | No reply over 250 ms between 23:15 and 23:35. All 16 LOOP FULL stops in 60 nights began 2 to 4 min after wave 2 or 3 planning started | Treats wave planning as the cause |
| November load test, "under 60 ms" | Lewis 5 Feb; loadtest\_summary | Run on the server itself with no network, planner off, three tunnels, no handheld or order load. 31 of 10,548 calls failed (0.29%) and were left out | Does not rely on it |
| Brodhead's 235 ms | Fowler 9 Feb | Right for a 24 in. tote at 480. The Laurel Summit shipper is 28 in., which cuts it to 194 ms | Uses 28 in. |
| Stop log has no COMMS stops | Runbook lists an 11 min outage at 00:11 on 2 Dec 2025 | Pedro's log shows no stop then, and the line passed 2,826 totes in that hour. With the outage, the walk-down and the logged stops it could have passed about 2,420 at most | Uses the runbook figures for recovery. Infrastructure and night shift should reconcile |
| Evening patch | Second Tuesday at 21:30, about 12 min | No matching stop on 11 Nov, 9 Dec or 13 Jan, and volumes were normal in that hour | Counts it as an outage anyway; moves it to 04:00 to 08:00 |
| Switchback 99.93% in 2025 | About 370 minutes a year | The four failovers listed add up to 56 minutes. The rest are not itemized | Uses 99.93% as given |
| Mechanical stops of 12 min | Lewis 5 Feb | Three nights in 60 went over; the worst was 12.8 min | Uses 12 as given |
| Fill of 90% | Lewis 5 Feb | 60-night average 89.7%; 5 January 89.1%. At 89.1% the spare at 440 falls from 8.0 to 5.6 min | Uses 90% and states the sensitivity |

**Sheet: Nights**

| Sixty nights, November to January |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to G, I, J and N to Q are from line2\_nights\_nov-jan.xlsx. The rest are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What the nights say |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average share of windows filled |   |   |   |   |   |   |   |   |   | 0.8971 |   |   |   |   |   |
| Most mechanical stop minutes in a night (Keoni's allowance is 12) |   |   |   |   |   |   |   |   |   | 12.8 |   |   |   |   |   |
| Nights over Keoni's loop limit, out of 60 |   |   |   |   |   |   |   |   |   | 6 |   |   |   |   |   |
| Worst loop rate, all causes, per 1,000 |   |   |   |   |   |   |   |   |   | 6.3369 |   |   |   |   |   |
| Worst loop rate without Switchback, per 1,000 |   |   |   |   |   |   |   |   |   | 2.987 |   |   |   |   |   |
| LOOP FULL stops, and how many began within 5 min of wave 2 or 3 planning |   |   |   |   |   |   |   |   |   | 16 | 16 |   |   |   |   |
| Wave 1 minutes at the peak night: in proportion to 5 January, and by trend of 60 nights |   |   |   |   |   |   |   |   |   | 12.9042 | 12.2994 |   |   |   |   |
| Night of | Day | 21:00 | 22:00 | 23:00 | 00:00 | 01:00 | Total | Last tote in | First wave on handhelds | All stops, min | Loop full, min | Mech. stops, min | No-read | Side-slip | Lane full |
| 2025-11-02 | Sun | 3058 | 2795 | 3052 | 2357 |   | 11262 | 1900-01-01 00:45 | 20:49 | 6.8 | 0 | 6.8 | 19 | 6 | 5 |
| 2025-11-03 | Mon | 2891 | 2880 | 3079 | 2617 |   | 11467 | 1900-01-01 00:49 | 20:49 | 8.2 | 2.6 | 5.6 | 17 | 6 | 5 |
| 2025-11-04 | Tue | 3073 | 3156 | 3157 | 1162 |   | 10548 | 1900-01-01 00:22 | 20:48 | 5.2 | 0 | 5.2 | 17 | 6 | 5 |
| 2025-11-05 | Wed | 2961 | 2992 | 3173 | 658 |   | 9784 | 1900-01-01 00:11 | 20:48 | 7.2 | 0 | 7.2 | 16 | 5 | 4 |
| 2025-11-06 | Thu | 3165 | 2803 | 2955 | 1238 |   | 10161 | 1900-01-01 00:23 | 20:48 | 11.6 | 0 | 11.6 | 13 | 4 | 4 |
| 2025-11-09 | Sun | 3073 | 3026 | 3095 | 1705 |   | 10899 | 1900-01-01 00:35 | 20:48 | 4.9 | 0 | 4.9 | 15 | 5 | 4 |
| 2025-11-10 | Mon | 3065 | 3115 | 2871 | 1670 |   | 10721 | 1900-01-01 00:32 | 20:49 | 5.1 | 0 | 5.1 | 16 | 5 | 5 |
| 2025-11-11 | Tue | 2759 | 3162 | 2898 | 834 |   | 9653 | 1900-01-01 00:16 | 20:47 | 12.8 | 0 | 12.8 | 17 | 5 | 5 |
| 2025-11-12 | Wed | 3190 | 3190 | 2843 | 891 |   | 10114 | 1900-01-01 00:16 | 20:48 | 6.6 | 0 | 6.6 | 17 | 5 | 5 |
| 2025-11-13 | Thu | 3003 | 3093 | 2928 | 350 |   | 9374 | 1900-01-01 00:06 | 20:47 | 10.7 | 0 | 10.7 | 17 | 6 | 5 |
| 2025-11-16 | Sun | 3173 | 3002 | 2728 | 2388 |   | 11291 | 1900-01-01 00:43 | 20:50 | 11.7 | 0 | 11.7 | 17 | 6 | 5 |
| 2025-11-17 | Mon | 2831 | 3194 | 2888 | 2366 |   | 11279 | 1900-01-01 00:45 | 20:49 | 11.4 | 0 | 11.4 | 19 | 6 | 5 |
| 2025-11-18 | Tue | 2952 | 3112 | 2882 | 1889 |   | 10835 | 1900-01-01 00:36 | 20:49 | 8.3 | 0 | 8.3 | 16 | 5 | 5 |
| 2025-11-19 | Wed | 3024 | 2688 | 2882 | 1828 |   | 10422 | 1900-01-01 00:34 | 20:48 | 11 | 0 | 11 | 16 | 5 | 4 |
| 2025-11-20 | Thu | 3049 | 2878 | 3029 | 1680 |   | 10636 | 1900-01-01 00:32 | 20:48 | 4.3 | 0 | 4.3 | 11 | 4 | 3 |
| 2025-11-23 | Sun | 3044 | 2903 | 3032 | 1470 |   | 10449 | 1900-01-01 00:27 | 20:49 | 3 | 0 | 3 | 16 | 5 | 5 |
| 2025-11-24 | Mon | 3030 | 2975 | 3187 | 2285 |   | 11477 | 1900-01-01 00:42 | 20:49 | 7.9 | 2.7 | 5.2 | 18 | 6 | 5 |
| 2025-11-25 | Tue | 3158 | 2795 | 3080 | 1348 |   | 10381 | 1900-01-01 00:25 | 20:49 | 11 | 0 | 11 | 12 | 4 | 3 |
| 2025-11-26 | Wed | 2938 | 3088 | 2866 | 1336 |   | 10228 | 1900-01-01 00:25 | 20:48 | 7 | 0 | 7 | 17 | 6 | 5 |
| 2025-11-30 | Sun | 3059 | 2997 | 2973 | 2089 |   | 11118 | 1900-01-01 00:40 | 20:49 | 3.7 | 0 | 3.7 | 17 | 5 | 5 |
| 2025-12-01 | Mon | 2857 | 2832 | 3116 | 2826 | 984 | 12615 | 1900-01-01 01:19 | 20:50 | 14.6 | 6.2 | 8.4 | 17 | 6 | 5 |
| 2025-12-02 | Tue | 2977 | 3098 | 3039 | 1616 |   | 10730 | 1900-01-01 00:32 | 20:49 | 3.5 | 0 | 3.5 | 15 | 5 | 4 |
| 2025-12-03 | Wed | 2665 | 2931 | 3085 | 414 |   | 9095 | 1900-01-01 00:08 | 20:48 | 10.3 | 0 | 10.3 | 14 | 4 | 4 |
| 2025-12-04 | Thu | 2984 | 3052 | 2805 | 1496 |   | 10337 | 1900-01-01 00:29 | 20:48 | 6.4 | 0 | 6.4 | 18 | 6 | 5 |
| 2025-12-07 | Sun | 3147 | 3181 | 3093 | 2604 |   | 12025 | 1900-01-01 00:53 | 20:49 | 7.3 | 3.3 | 4 | 19 | 6 | 6 |
| 2025-12-08 | Mon | 2996 | 2995 | 3164 | 2385 |   | 11540 | 1900-01-01 00:46 | 20:50 | 5.6 | 0 | 5.6 | 17 | 5 | 5 |
| 2025-12-09 | Tue | 2673 | 3070 | 2984 | 1952 |   | 10679 | 1900-01-01 00:36 | 20:48 | 11.2 | 0 | 11.2 | 17 | 5 | 5 |
| 2025-12-10 | Wed | 2930 | 3077 | 2732 | 731 |   | 9470 | 1900-01-01 00:14 | 20:47 | 9.5 | 0 | 9.5 | 12 | 4 | 4 |
| 2025-12-11 | Thu | 3063 | 2735 | 3069 | 1619 |   | 10486 | 1900-01-01 00:30 | 20:48 | 6.3 | 0 | 6.3 | 18 | 6 | 5 |
| 2025-12-14 | Sun | 2892 | 3210 | 3203 | 1774 |   | 11079 | 1900-01-01 00:33 | 20:48 | 5 | 0 | 5 | 16 | 5 | 5 |
| 2025-12-15 | Mon | 3062 | 3014 | 3089 | 2282 |   | 11447 | 1900-01-01 00:51 | 20:49 | 9.3 | 3.4 | 5.9 | 16 | 5 | 5 |
| 2025-12-16 | Tue | 3189 | 2532 | 3130 | 1009 |   | 9860 | 1900-01-01 00:18 | 20:48 | 12.5 | 0 | 12.5 | 16 | 5 | 5 |
| 2025-12-17 | Wed | 3133 | 3135 | 2695 | 1467 |   | 10430 | 1900-01-01 00:28 | 20:48 | 9.4 | 0 | 9.4 | 16 | 5 | 4 |
| 2025-12-18 | Thu | 3104 | 2823 | 3124 | 974 |   | 10025 | 1900-01-01 00:18 | 20:48 | 5.7 | 0 | 5.7 | 15 | 5 | 4 |
| 2025-12-21 | Sun | 3034 | 2611 | 3188 | 2613 |   | 11446 | 1900-01-01 00:52 | 20:49 | 16.2 | 5.9 | 10.3 | 16 | 5 | 5 |
| 2025-12-22 | Mon | 3107 | 2639 | 3102 | 2386 |   | 11234 | 1900-01-01 00:45 | 20:49 | 9.6 | 0 | 9.6 | 16 | 5 | 5 |
| 2025-12-23 | Tue | 3080 | 3107 | 3176 | 999 |   | 10362 | 1900-01-01 00:19 | 20:48 | 3.6 | 0 | 3.6 | 16 | 5 | 5 |
| 2025-12-28 | Sun | 3018 | 3032 | 2978 | 3037 | 111 | 12176 | 1900-01-01 01:02 | 20:50 | 11.5 | 5.6 | 5.9 | 20 | 6 | 6 |
| 2025-12-29 | Mon | 2951 | 3100 | 2929 | 2358 |   | 11338 | 1900-01-01 00:47 | 20:49 | 9.5 | 3.2 | 6.3 | 14 | 5 | 4 |
| 2025-12-30 | Tue | 3095 | 3099 | 2886 | 915 |   | 9995 | 1900-01-01 00:20 | 20:48 | 6 | 0 | 6 | 15 | 5 | 4 |
| 2026-01-04 | Sun | 3195 | 2833 | 3104 | 3018 | 136 | 12286 | 1900-01-01 01:03 | 20:50 | 10.5 | 6.1 | 4.4 | 21 | 7 | 6 |
| 2026-01-05 | Mon | 2936 | 2966 | 2874 | 2753 | 1411 | 12940 | 1900-01-01 01:27 | 20:51 | 18 | 6 | 12 | 21 | 7 | 6 |
| 2026-01-06 | Tue | 2802 | 3012 | 2972 | 728 |   | 9514 | 1900-01-01 00:13 | 20:48 | 8 | 0 | 8 | 13 | 4 | 4 |
| 2026-01-07 | Wed | 2640 | 3103 | 3091 | 2234 |   | 11068 | 1900-01-01 00:45 | 20:49 | 11.2 | 0 | 11.2 | 16 | 5 | 4 |
| 2026-01-08 | Thu | 2714 | 2905 | 3072 | 1912 |   | 10603 | 1900-01-01 00:37 | 20:49 | 10.4 | 0 | 10.4 | 14 | 5 | 4 |
| 2026-01-11 | Sun | 3123 | 2848 | 3160 | 1320 |   | 10451 | 1900-01-01 00:24 | 20:49 | 6.2 | 0 | 6.2 | 13 | 4 | 4 |
| 2026-01-12 | Mon | 3144 | 2966 | 2942 | 2779 |   | 11831 | 1900-01-01 00:55 | 20:49 | 7.6 | 0 | 7.6 | 18 | 6 | 5 |
| 2026-01-13 | Tue | 3168 | 2977 | 2930 | 1312 |   | 10387 | 1900-01-01 00:22 | 20:48 | 8.3 | 0 | 8.3 | 16 | 5 | 5 |
| 2026-01-14 | Wed | 3047 | 2871 | 2894 | 632 |   | 9444 | 1900-01-01 00:11 | 20:48 | 6.5 | 0 | 6.5 | 14 | 4 | 4 |

… (11 more rows and more columns in the original file)

**Sheet: Stops**

| Line 2 stops, from the night shift log |   |   |   |   |   |
|---|---|---|---|---|---|
| Columns A to E as received. F marks a LOOP FULL that began within the planning run time of a wave 2 or 3 start. |   |   |   |   |   |
| Night of | Stopped at | Minutes | Code | Note | Loop full in planning |
| 2025-11-02 | 22:16 | 2 | JAM | strap tail under belt | 0 |
| 2025-11-02 | 22:24 | 3.5 | JAM | strap tail under belt | 0 |
| 2025-11-02 | 23:52 | 1.3 | JAM | strap tail under belt | 0 |
| 2025-11-03 | 21:46 | 3.4 | ESTOP | pull cord, lane 6 | 0 |
| 2025-11-03 | 22:21 | 2.2 | JAM | strap tail under belt | 0 |
| 2025-11-03 | 22:33 | 2.6 | LOOP FULL | loop full, cleared by hand | 1 |
| 2025-11-04 | 21:27 | 2.4 | ESTOP | pull cord, bumped by cart | 0 |
| 2025-11-04 | 22:33 | 1.5 | JAM | label flag caught on guide | 0 |
| 2025-11-04 | 23:04 | 1.3 | DRIVE | VFD fault, reset | 0 |
| 2025-11-05 | 21:52 | 3.4 | JAM | lid open, D4 | 0 |
| 2025-11-05 | 22:59 | 3.8 | ESTOP | pull cord, lane 6 | 0 |
| 2025-11-06 | 22:04 | 3.8 | JAM | tote skewed at D2 | 0 |
| 2025-11-06 | 22:47 | 3.2 | JAM | lid open, D4 | 0 |
| 2025-11-06 | 23:37 | 1.1 | JAM | lid open, D4 | 0 |
| 2025-11-06 | 23:59 | 3.5 | ESTOP | pull cord, strapper side | 0 |
| 2025-11-09 | 22:33 | 1.2 | JAM | strap tail under belt | 0 |
| 2025-11-09 | 1900-01-01 00:19 | 3.7 | DRIVE | VFD fault, reset | 0 |
| 2025-11-10 | 23:19 | 1.2 | JAM | strap tail under belt | 0 |
| 2025-11-10 | 23:29 | 2.7 | JAM | label flag caught on guide | 0 |
| 2025-11-10 | 1900-01-01 00:19 | 1.2 | JAM | tote skewed at D2 | 0 |
| 2025-11-11 | 21:35 | 4.2 | JAM | strap tail under belt | 0 |
| 2025-11-11 | 21:55 | 3.5 | ESTOP | pull cord, lane 6 | 0 |
| 2025-11-11 | 23:24 | 3.7 | ESTOP | pull cord, bumped by cart | 0 |
| 2025-11-11 | 23:58 | 1.4 | JAM | strap tail under belt | 0 |
| 2025-11-12 | 23:21 | 3 | JAM | strap tail under belt | 0 |
| 2025-11-12 | 23:28 | 1.4 | JAM | tote on its side before T2 | 0 |
| 2025-11-12 | 23:40 | 2.2 | DRIVE | photo-eye blocked, cleaned | 0 |
| 2025-11-13 | 21:30 | 3.7 | JAM | strap tail under belt | 0 |
| 2025-11-13 | 22:02 | 1.7 | JAM | label flag caught on guide | 0 |
| 2025-11-13 | 23:02 | 2.8 | JAM | lid open, D4 | 0 |
| 2025-11-13 | 23:48 | 2.5 | DRIVE | photo-eye blocked, cleaned | 0 |
| 2025-11-16 | 22:42 | 3.1 | ESTOP | pull cord, lane 6 | 0 |
| 2025-11-16 | 23:08 | 2.9 | JAM | strap tail under belt | 0 |
| 2025-11-16 | 23:13 | 3.4 | JAM | tote on its side before T2 | 0 |
| 2025-11-16 | 23:25 | 2.3 | ESTOP | pull cord, lane 6 | 0 |
| 2025-11-17 | 21:14 | 3.3 | JAM | two totes bridged at merge | 0 |
| 2025-11-17 | 21:51 | 2.6 | JAM | lid open, D4 | 0 |
| 2025-11-17 | 23:42 | 4 | DRIVE | photo-eye blocked, cleaned | 0 |
| 2025-11-17 | 23:47 | 1.5 | JAM | lid open, D4 | 0 |
| 2025-11-18 | 21:28 | 2.7 | JAM | label flag caught on guide | 0 |
| 2025-11-18 | 23:48 | 1.3 | DRIVE | VFD fault, reset | 0 |
| 2025-11-18 | 23:49 | 3 | JAM | two totes bridged at merge | 0 |
| 2025-11-18 | 1900-01-01 00:16 | 1.3 | DRIVE | VFD fault, reset | 0 |
| 2025-11-19 | 22:28 | 2.2 | JAM | tote on its side before T2 | 0 |
| 2025-11-19 | 22:32 | 2.3 | DRIVE | photo-eye blocked, cleaned | 0 |
| 2025-11-19 | 22:38 | 3.4 | ESTOP | pull cord, lane 6 | 0 |
| 2025-11-19 | 23:32 | 3.1 | DRIVE | VFD fault, reset | 0 |
| 2025-11-20 | 22:23 | 3.3 | JAM | strap tail under belt | 0 |
| 2025-11-20 | 1900-01-01 00:05 | 1 | JAM | two totes bridged at merge | 0 |
| 2025-11-23 | 22:27 | 1 | DRIVE | VFD fault, reset | 0 |
| 2025-11-23 | 22:33 | 2 | JAM | two totes bridged at merge | 0 |
| 2025-11-24 | 21:19 | 3.9 | DRIVE | VFD fault, reset | 0 |
| 2025-11-24 | 22:33 | 2.7 | LOOP FULL | loop full - 2 men to clear | 1 |
| 2025-11-24 | 22:39 | 1.3 | JAM | tote on its side before T2 | 0 |
| 2025-11-25 | 22:07 | 3.5 | DRIVE | VFD fault, reset | 0 |
| 2025-11-25 | 22:16 | 3.4 | JAM | tote on its side before T2 | 0 |
| 2025-11-25 | 23:08 | 2 | JAM | tote skewed at D2 | 0 |

… (135 more rows in the original file)

**Sheet: Log**

| PLC exchange log, night of 5 January 2026 (divert\_exchange\_2026-01-05.csv). Columns A to H are as received; I to N are formulas. Times after midnight carry +1 day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| seq | tote | tunnel | plc\_tx | svc\_in | svc\_out | plc\_rx | exch | Reply at PLC port, ms (9999 = none before 450) | Ops board ms (svc\_out - svc\_in) | In planning? | Late against timer | Running count of late | Late in the loop time from here |
| 1 | LD4471008 | T1 | 20:59 | 21:00 | 21:00 | 20:59 | 0 | 32 | 22 | 0 | 0 | 0 | 0 |
| 2 | LD4471009 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 28 | 19 | 0 | 0 | 0 | 0 |
| 3 | LD4471010 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 35 | 23 | 0 | 0 | 0 | 0 |
| 4 | LD4471011 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 23 | 0 | 0 | 0 | 0 |
| 5 | LD4471013 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 23 | 0 | 0 | 0 | 0 |
| 6 | LD4471008 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 40 | 25 | 0 | 0 | 0 | 0 |
| 7 | LD4471014 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 30 | 19 | 0 | 0 | 0 | 0 |
| 8 | LD4471015 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 36 | 24 | 0 | 0 | 0 | 0 |
| 9 | LD4471009 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 38 | 25 | 0 | 0 | 0 | 0 |
| 10 | LD4471016 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 36 | 22 | 0 | 0 | 0 | 0 |
| 11 | LD4471010 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 37 | 25 | 0 | 0 | 0 | 0 |
| 12 | LD4471017 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 36 | 25 | 0 | 0 | 0 | 0 |
| 13 | LD4471011 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 34 | 21 | 0 | 0 | 0 | 0 |
| 14 | LD4471019 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 32 | 22 | 0 | 0 | 0 | 0 |
| 15 | LD4471020 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 28 | 19 | 0 | 0 | 0 | 0 |
| 16 | LD4471013 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 29 | 18 | 0 | 0 | 0 | 0 |
| 17 | LD4471021 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 26 | 16 | 0 | 0 | 0 | 0 |
| 18 | LD4471014 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 21 | 0 | 0 | 0 | 0 |
| 19 | LD4471022 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 34 | 21 | 0 | 0 | 0 | 0 |
| 20 | LD4471015 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 39 | 23 | 0 | 0 | 0 | 0 |
| 21 | LD4471016 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 31 | 20 | 0 | 0 | 0 | 0 |
| 22 | LD4471024 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 34 | 20 | 0 | 0 | 0 | 0 |
| 23 | LD4471025 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 36 | 26 | 0 | 0 | 0 | 0 |
| 24 | LD4471017 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 31 | 18 | 0 | 0 | 0 | 0 |
| 25 | LD4471026 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 22 | 0 | 0 | 0 | 0 |
| 26 | LD4471019 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 35 | 22 | 0 | 0 | 0 | 0 |
| 27 | LD4471027 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 35 | 22 | 0 | 0 | 0 | 0 |
| 28 | LD4471020 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 32 | 23 | 0 | 0 | 0 | 0 |
| 29 | LD4471030 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 21 | 0 | 0 | 0 | 0 |
| 30 | LD4471021 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 21 | 0 | 0 | 0 | 0 |
| 31 | LD4471031 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 30 | 18 | 0 | 0 | 0 | 0 |
| 32 | LD4471022 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 27 | 20 | 0 | 0 | 0 | 0 |
| 33 | LD4471034 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 37 | 23 | 0 | 0 | 0 | 0 |
| 34 | LD4471024 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 24 | 16 | 0 | 0 | 0 | 0 |
| 35 | LD4471037 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 34 | 24 | 0 | 0 | 0 | 0 |
| 36 | LD4471008 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 23 | 0 | 0 | 0 | 0 |
| 37 | LD4471025 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 32 | 20 | 0 | 0 | 0 | 0 |
| 38 | LD4471026 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 34 | 23 | 0 | 0 | 0 | 0 |
| 39 | LD4471009 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 32 | 21 | 0 | 0 | 0 | 0 |
| 40 | LD4471027 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 32 | 22 | 0 | 0 | 0 | 0 |
| 41 | LD4471040 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 41 | 25 | 0 | 0 | 0 | 0 |
| 42 | LD4471030 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 31 | 20 | 0 | 0 | 0 | 0 |
| 43 | LD4471010 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 32 | 20 | 0 | 0 | 0 | 0 |
| 44 | LD4471031 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 31 | 22 | 0 | 0 | 0 | 0 |
| 45 | LD4471043 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 43 | 31 | 0 | 0 | 0 | 0 |
| 46 | LD4471011 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 31 | 21 | 0 | 0 | 0 | 0 |
| 47 | LD4471034 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 27 | 16 | 0 | 0 | 0 | 0 |
| 48 | LD4471046 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 24 | 0 | 0 | 0 | 0 |
| 49 | LD4471048 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 42 | 29 | 0 | 0 | 0 | 0 |
| 50 | LD4471013 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 36 | 23 | 0 | 0 | 0 | 0 |
| 51 | LD4471037 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 35 | 22 | 0 | 0 | 0 | 0 |
| 52 | LD4471050 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 30 | 20 | 0 | 0 | 0 | 0 |
| 53 | LD4471014 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 33 | 22 | 0 | 0 | 0 | 0 |
| 54 | LD4471015 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 34 | 20 | 0 | 0 | 0 | 0 |
| 55 | LD4471053 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 40 | 24 | 0 | 0 | 0 | 0 |
| 56 | LD4471016 | T4 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 43 | 29 | 0 | 0 | 0 | 0 |
| 57 | LD4471040 | T2 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 39 | 27 | 0 | 0 | 0 | 0 |
| 58 | LD4471055 | T1 | 21:00 | 21:00 | 21:00 | 21:00 | 0 | 29 | 18 | 0 | 0 | 0 | 0 |

… (38,892 more rows in the original file)

## PS-009\_revC\_Switchback\_performance\_standard.docx

[Open the file](output/PS-009_revC_Switchback_performance_standard.docx) · Word document, 124 KB

| **Revision** | **C**                                                                                         |
|--------------|-----------------------------------------------------------------------------------------------|
| Issued       | Draft for approval, 10 February 2026. In force from 4 May 2026                                |
| System       | Switchback 4 (tote routing, pick confirm, wave planning, order acknowledgment)                |
| Written by   |                                                                                               |
| Approved by  | Pending: Christina Matthews, VP Information Technology; Keoni Lewis, Director of Distribution |

#### 1 What needs deciding

We recommend running Line 2 at **440 ft/min with a 250 ms reply timer**, and approving the limits in section 4. Switchback does not meet them today. It misses two of the seven, divert replies and recovery, and both need work before 4 May. Please decide all five items by **Thursday 26 February**. Brodhead freezes the PLC program on the 27th.

[TABLE]

#### 2 Purpose and reach

This standard sets the performance Switchback is held to in production at Neville Island. A release that does not meet it does not go live. An incident that breaks it is reviewed within five working days. It covers Line 2, the pick modules and order acknowledgment. It does not cover the ERP, the returns line or the customer portal.

It replaces rev B. The main change is where we measure. Rev B took divert replies as a monthly average on the ops board. On 5 January that average was 22 ms, well inside rev B's 100 ms, on a night when 48 requests got no answer, the loop filled twice and two trucks left short.

#### 3 Operating conditions

**Settings for Brodhead.** These close open items 14 and 15 in BCC-2417-FS-01 once this revision is approved.

| **Tag**  | **Setting**       | **Today**  | **From 4 May 2026** |
|----------|-------------------|------------|---------------------|
| LN2_SPD  | Line speed preset | 350 ft/min | **440 ft/min**      |
| LN2_RTMR | Reply timer       | 450 ms     | **250 ms**          |

Three conditions go with the timer. The PLC does not check position again when a reply arrives, so breaking any of them can drive a pusher into an item.

- **Nothing over 28 in. long on Line 2.** The line can carry 32 in., but a 32 in. carton needs a timer of 205 ms or less at 440.

- **Tunnel 3 eye to D3 no less than 7.50 ft.** They are drawn at that and not yet hung. Tape it on 11 April. Each inch short takes 11 ms, and only 0.5 ms is spare.

- **Load speed and timer together.** Until then, no Laurel Summit shippers on Line 2, trials included. At 350 ft/min a 28 in. item needs 407 ms or less at Tunnel 2, and today's timer is 450.

**The design night.** The limits in section 4 apply under these conditions unless the table says otherwise.

| **Condition**                  | **Value**                                                                  | **Source**                               |
|--------------------------------|----------------------------------------------------------------------------|------------------------------------------|
| Fresh totes in the night       | 15,180: 12,940 on 5 January plus 2,240 for Laurel Summit, no growth        | K. Lewis; nightly volumes; Schedule B3.1 |
| Night                          | First tote at tunnel 1 at 21:00, last past it by 01:10. Sunday to Thursday | K. Lewis                                 |
| Windows                        | 6 ft, 90% filled with fresh totes                                          | FS-01 4.2; K. Lewis                      |
| Jams, pull cords, drive faults | 12 minutes                                                                 | K. Lewis                                 |
| Scan tunnels                   | Four. Every tote asks one question at each                                 | FS-01 2.1                                |
| Pickers                        | 96, at 8.6 s a line and three scans a line                                 | K. Lewis                                 |
| Running at the same time       | Wave planning, database backup, handheld confirms and order acknowledgment | Runbook                                  |

**What we assumed**

| **Assumption**                                                                                                    | **If it is wrong**                                                                                                                                                  |
|-------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 90% of windows are filled. The 60-night average is 89.7%; 5 January was 89.1%                                     | Each point lost costs 2.6 minutes. At 89.1% the spare falls from 8.0 to 5.6 minutes and the recovery limit would be 3. Below 87% the peak night does not fit at 440 |
| SWB‑1182 stops planning from delaying replies. We infer this from timing and from the shared database connections | SW-1 fails at the April test and we do not go live. The stage test by 3 April is there to find out early                                                            |
| Outside planning, replies at 440 with four tunnels behave as they did on 5 January at 350 with three              | As above. See the 250 ms margin in 5.1                                                                                                                              |
| Switchback's order step stays under 60 s with Laurel Summit added. We have no order counts for either             | SW-4 fails at the stage test                                                                                                                                        |
| Planned ERP work is kept to 04:00 to 08:00 with notice. The ERP figure covers unscheduled outages only            | Every ERP minute outside that window comes off the availability we can allow Switchback                                                                             |
| Half the loop is kept free for no-reads, side-slips and full lanes (our judgment)                                 | The limit of 12 in SW-1 moves. The other limits do not                                                                                                              |

#### 4 Requirements

Red marks a limit Switchback misses today. Green marks one it meets on today's figures, still to be proved at May load.

[TABLE]

#### 5 Basis for each limit

The workbook PS-009_revC_calculations.xlsx holds every calculation here with live formulas.

##### 5.1 Divert reply time (SW-1) and line speed

**The time available.** The PLC sends its request when the back of the item clears the tunnel eye, and the divert must be set before the front reaches it. The time left for a reply is the gap, less the item, less 3 in. of tracking tolerance, at belt speed, less the divert's set time, less two 20 ms PLC cycles. At Tunnel 3 and 440 ft/min:

(90 - 28 - 3) in. / 88 in. per second = 670 ms. 670 - 380 - 40 = **250 ms**

Brodhead's 235 ms is right for a 24 in. tote at 480. It is about 40 ms too long for the 28 in. cold-chain shipper, which Laurel Summit's contract says we may not repack or hold for a separate run.

**The speed.** Only one preset passes both tests.

| **Line speed, ft/min**                                      | **350**  | **400**  | **440** | **480**  |
|-------------------------------------------------------------|----------|----------|---------|----------|
| Last tote past tunnel 1 (limit 01:10)                       | 02:01    | 01:25    | 01:02   | 00:43    |
| Minutes spare for Switchback stops                          | -51      | -15      | 8       | 27       |
| Longest safe reply timer                                    | 407 ms   | 317 ms   | 250 ms  | 194 ms   |
| Late per 1,000 outside wave planning, 5 January (limit 0.5) | 0.0      | 0.05     | 0.08    | 5.1      |
| Verdict                                                     | Too slow | Too slow | **Use** | Too fast |

**The share.** Keoni allows 5 totes in 1,000 round the loop. Brodhead guarantees its causes at 3, which leaves 2 for Switchback. Each tote asks four questions, so 0.5 late replies in 1,000 requests, or 99.95% on time. The loop holds 24 and takes four minutes to clear, so a whole night's allowance in one burst would stop the line. Hence the second limit of 12 in four minutes.

(picture: Scatter of every divert reply time on 5 January 2026. Late replies cluster at the wave 2 and wave 3 planning starts. A thin band sits near 235 ms all night, above 194 ms and below 250 ms.)

Every reply on the night of 5 January 2026, timed at the PLC port. Red is later than 250 ms.

**What slows replies.** Night shift blames the 23:15 backup, but no reply passed 250 ms while it ran. The late ones came in the first two and a half minutes of wave 2 and wave 3 planning, which share database connections with divert replies. Each time the loop filled and stopped the line, so a longer run would have shown more. All 16 loop-full stops in Pedro Sanders's 60 nights began two to four minutes after one of those starts. The ops board missed it, with a worst reading of 65 ms, because it leaves out time in the queue and on the network.

**Why 480 fails even with that fixed.** All night, about 5 replies in 1,000 arrive at 226 to 250 ms, some 200 ms slower than normal. The delay is outside Switchback and looks like lost packets being sent again. A 250 ms timer clears almost all of them, but only by about 5 ms. A 194 ms timer loses them all. So does 217 ms, the most that 480 allows with Tunnel 3 moved. Virginia Alexander and Infrastructure should find the cause before the April test.

##### 5.2 Handheld confirm (SW-2)

The labor standard gives 1.2 s a line for waiting on Switchback, and a line is three scans: 1.2 / 3 = 0.40 s. It is an average because pickers are paid on the average.

##### 5.3 Wave planning (SW-3)

Orders close at 20:30 and the last acknowledgment is due ten minutes later. Wave 1 starts then, at 20:40, and is due on handhelds by 20:55, which leaves 15 minutes. It took 11 for 12,940 totes. In proportion, 15,180 totes take 12.9.

##### 5.4 Order acknowledgment (SW-4)

Laurel Summit's contract gives ten minutes, or 600 s. An order that just misses the mailbox poll and the ERP batch spends 300 + 20 + 180 + 25 + 15 = 540 s in steps Switchback does not control. That leaves 60 s. At January's 35 s the longest chain is 9 minutes 35 seconds.

##### 5.5 Load (SW-5)

After any stop the release gate fills every window until the queue clears. So the load to hold is every window full, not the nightly average: 440 ft/min / 6 ft x 60 = 4,400 totes an hour. With four tunnels that is 293 requests a minute, 68% more than today. Handhelds add 96 pickers x 3 scans / 8.6 s = 33.5 confirms a second.

##### 5.6 Availability (SW-6)

The contract needs ordering up 99.5% of each month and counts our suppliers' outages. Orders pass through three services with no second path: 99.5% / (99.8% EDI provider x 99.85% ERP) = 99.85% for Switchback, or 65 minutes in a 30-day month. That is below rev B's 99.9%, but rev B did not say whether planned work counted. Here it does.

##### 5.7 Recovery (SW-7)

The peak night at 440 has 8.0 minutes to spare. After a communications stop the line must be walked, which takes 2.5. That leaves 5.5, set at 5. It covers one outage on a peak night and no loop-full stops. Each minute over sends about 66 totes past 01:10. Replayed on the peak night, the four 2025 failovers would have made 230 to 1,090 totes late. At 480 the spare would cover a failover by hand, but 480 fails on replies. The September outage was a network switch, so a second server alone will not cover every cause.

#### 6 How each requirement is proved

The November load test does not count as proof. It ran on the server itself with no network, with wave planning off, three tunnels and no handheld or order load. It also left 31 failed calls out of its "under 60 ms" result. At 0.29%, they alone are six times the failures SW-1 allows.

[TABLE]

Christina and Keoni make the go or no-go decision on **Monday 27 April**. SW-1 and SW-7 must both have passed. There is no fallback setting for a peak night if they fail, which is why the stage test comes three weeks earlier. First production night is 4 May, a Monday, so it may be a peak night.

**After go-live.** Virginia's PLC exchange history replaces the ops board as the record for SW-1, reported nightly. The PLC keeps it for 45 days, and Laurel Summit's contract wants records kept for two years, so export it monthly. Software and Infrastructure review all seven limits monthly, in time for the customer report due on the tenth business day. The standard is reissued each January with the new busiest night.

#### 7 Revision history

| **Rev** | **Date**           | **By**        | **Change**                                                                                                                             |
|---------|--------------------|---------------|----------------------------------------------------------------------------------------------------------------------------------------|
| A       | 3 Feb 2020         | Y. Vandenberg | First issue, Switchback 1                                                                                                              |
| B       | 14 Jun 2021        | Y. Vandenberg | Switchback 2; order acknowledgment added                                                                                               |
| C       | Draft, 10 Feb 2026 |               | Switchback 4; fourth tunnel, 440 ft/min, Laurel Summit. All limits reset from calculation; replies measured at the PLC; recovery added |
