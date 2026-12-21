# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## D.pkl

[Open the file](inputs/D.pkl) · PKL file, 38 KB

PKL file (38 KB).

## MVNP\_OPS-114\_Courier\_Reporting\_RevB.docx

[Open the file](inputs/MVNP_OPS-114_Courier_Reporting_RevB.docx) · Word document, 42 KB

**Courier Performance Reporting Requirements**

Owner: Priya Goldberg, Director of Operations. Applies to: Causeway Medical Courier.

#### 1. Why we are changing this

The single on-time percentage we get each month does not tell us whether patients got their doses when they should have, or whose problem it was when they did not. From April we want a report built on our definitions, with enough detail behind it that we can check any figure.

#### 2. What we want and when

One Excel workbook per calendar month, covering every delivery on runs A to F. It is due on the third working day of the following month and is final when issued. The first report, for April 2026, is due Friday 15 May 2026.

#### 3. Definitions

**3.1 Delivery.** One site stop on one run, as listed on the dose manifest. A site served on two runs in a day has two deliveries that day.

**3.2 Delivered.** The time the last package for that stop is in that site's hot lab. A handheld scan made there is the normal evidence. If a scan is missing or cannot be right, work out the time from the best other evidence you have. Mark it Corrected if you have adjusted a recorded time and Estimated if you have had to derive one. Where nothing better exists, use the van's arrival at the site plus the walk-in allowance on your run sheet.

**3.3 Need-by.** The time in Appendix A. A delivery at or before need-by is on time. There is no grace period. A delivery that was never completed is late.

**3.4 Check-in allowance.** Minutes a site needs between delivery and injection for package checks and assay. See Appendix A.

**3.5 Dose ready.** The time a dose's own package was delivered, plus the check-in allowance. A dose is ready on time if that is at or before its scheduled administration time. Every dose on the manifest counts, whether or not it was later given.

**3.6 Delay event.** Work through each run segment by segment: dock, each drive, each stop. Compare the minutes each took with the minutes your run sheet plans. A segment that ran over by 5 minutes or more is a delay event.

#### 4. Who owns a delay

**4.1** A delay belongs to where it entered the run, not to where it was noticed.

| **Owner** | **Covers**                                                                                                                                                                                                                      |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pharmacy  | Packages not staged on the dock by the planned time.                                                                                                                                                                            |
| Courier   | Vans, drivers, handhelds, loading, routing, handing the wrong package over, and anything on the road or at a site that the courier knew of, or could have found out, in time to plan around it. Regular congestion is included. |
| Site      | The site could not take the delivery, or kept the van waiting.                                                                                                                                                                  |
| External  | Events nobody could reasonably have known about beforehand.                                                                                                                                                                     |

**4.2** If two causes overlap, the one that cleared first is charged for its minutes up to that point, and the other only with the extra minutes it added after it.

**4.3** Each late delivery has one owner: the party whose events, up to the moment of hand-over, add up to the most minutes. A late delivery that cannot be shown to belong to someone else is the courier's.

**4.4** Courier minutes on a delivery are the minutes of all courier-owned events up to hand-over, whoever owns the delivery.

Reason codes keyed by drivers are a starting point. We do not accept them as evidence on their own.

#### 5. Measures

| **Ref** | **Measure**                          | **How it is counted**                                                                                                                                                                                                                                         |
|---------|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| K1      | On-time deliveries, all causes       | On-time deliveries divided by all deliveries. Overall and for each site.                                                                                                                                                                                      |
| K2      | On-time deliveries, courier          | As K1, but late deliveries owned by others are left out of the count altogether. Overall and for each site.                                                                                                                                                   |
| K3      | Doses ready on time                  | \(a\) Doses ready on time divided by all doses. (b) Number of doses that would have been ready on time but for courier minutes. Overall and for each site.                                                                                                    |
| K4      | Activity lost to courier delay (mCi) | The drop in activity at injection that would not have happened but for courier minutes. If courier minutes meant a dose could not be given at all, count all the activity it would have had at its scheduled time. Total and by nuclide. Set out your method. |
| K5      | Delay events                         | Every event, with date, run, where it entered, minutes, owner and a line on the evidence. Minutes totalled by owner, each event once.                                                                                                                         |
| K6      | Radiation                            | Total transport index on the van at departure, highest and average for the month, and number of packages in each label category.                                                                                                                              |
| K7      | Quality of the times                 | Number of deliveries timed by Scan, Corrected and Estimated.                                                                                                                                                                                                  |

#### 6. The workbook

Tabs: Summary (one printed page), Sites, Deliveries (one row each), Delay events, Dose exceptions (every dose not ready on time, with owner of the delivery, courier minutes, minutes slipped and mCi lost to courier delay), Radiation, Method. Figures on Summary and Sites should calculate from the detail tabs. We forward the workbook as it stands to the imaging managers at all the sites, so it has to make sense without a covering explanation.

#### 7. Service level from 1 June 2026

From 1 June the courier will achieve K1 of 98.0% or better at each site in each calendar month. For each site below 98.0% in a month the courier will credit \$350 against that month's invoice. Please confirm acceptance, or return marked changes, by Friday 22 May 2026.

#### Appendix A. Sites, need-by times and check-in allowances

| **Run** | **Stop** | **Code** | **Site**                          | **Town**      | **Need-by** | **Check-in (min)** |
|---------|----------|----------|-----------------------------------|---------------|-------------|--------------------|
| A       | 1        | BRK      | Breakheart Cardiology Associates  | Saugus        | 04:45       | 20                 |
| A       | 2        | LYS      | Lynn Shore Medical Center         | Lynn          | 05:10       | 30                 |
| A       | 3        | DWI      | Derby Wharf Imaging               | Salem         | 05:35       | 20                 |
| A       | 4        | BRH      | Bass River Hospital               | Beverly       | 06:00       | 30                 |
| A       | 5        | CAH      | Cape Ann Heart & Vascular         | Gloucester    | 06:30       | 20                 |
| B       | 1        | RAI      | Rutherford Avenue Imaging         | Charlestown   | 04:25       | 20                 |
| B       | 2        | SHG      | Shawmut General Hospital          | Boston        | 04:45       | 30                 |
| B       | 3        | LXP      | Longwood Crossing PET Center      | Boston        | 05:15       | 30                 |
| B       | 4        | JPM      | Jamaica Pond Medical Center       | Jamaica Plain | 05:35       | 30                 |
| B       | 5        | NVC      | Neponset Valley Cardiology        | Milton        | 06:05       | 20                 |
| C       | 1        | WHC      | Wollaston Heart Center            | Quincy        | 04:45       | 20                 |
| C       | 2        | FRH      | Fore River Hospital               | Weymouth      | 05:10       | 30                 |
| C       | 3        | BPM      | Brockton Plains Medical Center    | Brockton      | 05:45       | 30                 |
| C       | 4        | PHH      | Plymouth Bay Hospital             | Plymouth      | 06:30       | 30                 |
| C       | 5        | CCI      | Cape & Canal Imaging              | Bourne        | 06:40       | 30                 |
| D       | 1        | PRC      | Prospect Hill Cardiology          | Waltham       | 04:50       | 20                 |
| D       | 2        | CBH      | Charles Bend Hospital             | Newton        | 05:15       | 30                 |
| D       | 3        | FCM      | Framingham Common Medical Center  | Framingham    | 05:50       | 30                 |
| D       | 4        | ASI      | Assabet Imaging                   | Marlborough   | 06:20       | 30                 |
| D       | 5        | QMC      | Quinsigamond Medical Center       | Worcester     | 07:00       | 30                 |
| E       | 1        | VBP      | Vine Brook PET/CT                 | Burlington    | 10:30       | 20                 |
| E       | 2        | CBH      | Charles Bend Hospital             | Newton        | 11:10       | 30                 |
| E       | 3        | CCM      | Coolidge Corner Molecular Imaging | Brookline     | 11:40       | 20                 |
| E       | 4        | LXP      | Longwood Crossing PET Center      | Boston        | 12:05       | 30                 |
| E       | 5        | SHG      | Shawmut General Hospital          | Boston        | 12:35       | 30                 |
| F       | 1        | PFM      | Pawtucket Falls Medical Center    | Lowell        | 04:55       | 30                 |
| F       | 2        | EMH      | Essex Mills Hospital              | Lawrence      | 05:25       | 30                 |
| F       | 3        | BFC      | Bradford Cardiology               | Haverhill     | 05:50       | 20                 |
| F       | 4        | PII      | Plum Island Imaging               | Newburyport   | 06:20       | 20                 |

#### Appendix B. Data we send you each month

| **File**            | **What it is**                                                                                           | **When**      |
|---------------------|----------------------------------------------------------------------------------------------------------|---------------|
| Dose manifest       | Every dose and package by run and stop. Package readings are ours, taken at the dock.                    | Working day 2 |
| Dock release log    | Planned staging, QC sign-off and staging times by run.                                                   | Working day 2 |
| Dose administration | What each site recorded for each dose. We chase it, but the last sites usually come in on working day 6. | Working day 6 |

## O.pkl

[Open the file](inputs/O.pkl) · PKL file, 5 KB

PKL file (5 KB).

## dispatch\_channel\_april.txt

[Open the file](inputs/dispatch_channel_april.txt) · text, 8 KB

```
Causeway Medical Courier
#dispatch channel, Floyd Dunn. Posts 1-30 April 2026 (export)

[2026-04-01 03:29] floyd: Nadia at Woburn, nothing on the shelf for B yet. hot lab redoing something on the FDG
[2026-04-01 04:00] floyd: B staged 0359 finally. Nadia loading now
[2026-04-01 04:09] floyd: B out of Woburn
[2026-04-01 05:20] floyd: B still down about 24 all the way round. Nadia keyed traffic, whatever, its on there
[2026-04-01 06:40] floyd: dental lab bag for Tremont St picked up, goes w Elijah on way home
[2026-04-01 13:05] floyd: E back, all fine
[2026-04-02 04:12] floyd: all five out
[2026-04-02 05:31] floyd: Elijah running behind into Salem, says traffic on 1A
[2026-04-02 05:33] floyd: 1A looks green on my map at 5am but ok
[2026-04-02 06:34] floyd: Gloucester done
[2026-04-02 14:20] floyd: V1 washer fluid + left rear tire low, Elijah topped off
[2026-04-03 04:49] floyd: Gary at Wollaston, door he always uses is fenced off. knocking
[2026-04-03 04:53] floyd: in at Wollaston, someone came round and walked him to another door. 26 min gone
[2026-04-03 05:40] floyd: C running behind rest of the way, told Plymouth and Bourne
[2026-04-03 09:10] floyd: good friday, phones quiet
[2026-04-03 11:15] floyd: blood bank run for the eye clinic, Jose took it
[2026-04-06 04:12] floyd: D late off the dock, label printer. 8 min or so
[2026-04-06 04:30] floyd: Gary says he got into Wollaston ok today, a nurse was on the new side door having a smoke
[2026-04-06 07:01] floyd: D made it all back?? no. still inside need-bys though
[2026-04-06 15:45] floyd: Kwame wants the 24th off, told him who covers then. he's working it
[2026-04-07 04:29] floyd: Gary at Wollaston, no answer at the door. ringing the hot lab line
[2026-04-07 04:50] floyd: no answer still. he's at the Hancock St side
[2026-04-07 04:55] floyd: found him. it's the Beach St door since last week. coded site not ready
[2026-04-07 04:56] floyd: note to self stick that on the run sheet
[2026-04-07 06:20] floyd: C late all the way down again
[2026-04-08 04:54] floyd: Fore River took the cans fine
[2026-04-08 05:20] floyd: Gary STILL at Fore River, they asked him to wait for last week's empties and couldn't find the cart. out 0521
[2026-04-08 06:58] floyd: Plymouth late bc of that, Bourne same
[2026-04-08 07:15] floyd: missing scan at Lowell, Kwame swears he did it
[2026-04-08 16:10] floyd: 04 is dead as a doornail. Jose swapping the battery
[2026-04-08 16:25] floyd: 04 back up, it lost the date and time so Jose set it by hand off the kitchen clock
[2026-04-09 04:31] floyd: Elijah missed the exit for Lynn, 10 min
[2026-04-09 05:15] floyd: he's ok for need-by
[2026-04-09 06:50] floyd: D all good per Jose, Worcester in early even
[2026-04-09 12:30] floyd: Assabet front desk called re new hours next week, said they mailed the pharmacy
[2026-04-10 03:44] floyd: B a few min late off the dock, hot lab short a tech
[2026-04-10 04:24] floyd: Nadia left her site badges at the yard. going back for them from Charlestown
[2026-04-10 04:47] floyd: back on her way
[2026-04-10 05:33] floyd: Longwood asking where B is
[2026-04-10 06:10] floyd: Kwame's handheld wouldnt sync til Newburyport, he did them all there
[2026-04-10 06:45] floyd: JP and Milton done
[2026-04-10 14:00] floyd: payroll stuff to Ingrid
[2026-04-13 04:15] floyd: all out on time. monday!
[2026-04-13 06:45] floyd: Assabet says could we be a bit earlier, tech was tapping foot
[2026-04-13 09:41] floyd: Kwame at Woburn for E
[2026-04-13 10:08] floyd: E still at the dock, hot lab says 5 more min. Kwame's been there since twenty of
[2026-04-13 10:18] floyd: cans just came out. loading
[2026-04-13 10:28] floyd: E gone. 27 down
[2026-04-13 12:50] floyd: E all late but all in
[2026-04-14 05:14] floyd: Jose: Pike WB stopped dead past Newton, state police just closed it, tanker rolled
[2026-04-14 05:31] floyd: one lane open, crawling
[2026-04-14 05:58] floyd: Framingham done, D is 21 down
[2026-04-14 07:04] floyd: Worcester in. nothing he could have done
[2026-04-14 10:40] floyd: dental lab bag again
[2026-04-15 09:50] floyd: hot lab says E staging late, synth started late
[2026-04-15 10:12] floyd: E is staged, wheres Kwame
[2026-04-15 10:21] floyd: Kwame just pulled in. was at the dentist lol
[2026-04-15 10:31] floyd: E out
[2026-04-15 12:58] floyd: E done. keyed late release
[2026-04-16 04:02] floyd: Kwame not at Woburn. phone going to voicemail
[2026-04-16 04:19] floyd: he's up. he's there. slept thru
[2026-04-16 04:31] floyd: F out. 25 down
[2026-04-16 06:40] floyd: F in. he did the scans at the end again, told him to quit that
[2026-04-17 04:05] floyd: A a touch late from hot lab, 9 min, no harm
[2026-04-17 06:59] floyd: D fine
[2026-04-17 15:30] floyd: the 04 times looked funny to me on the screen so I did a resync, its back on network time now
[2026-04-20 04:02] floyd: all out. half the city's off today
[2026-04-20 05:56] floyd: Nadia at Neponset Valley, dark, sign on the door says closed today back tues
[2026-04-20 05:59] floyd: nobody told us. pharmacy says they had an order in so they filled it. she's bringing the can back to Woburn
[2026-04-20 10:49] floyd: Kwame: Comm Ave barricaded in Newton, cops turning everybody round
[2026-04-20 11:16] floyd: in at Charles Bend. 18 down
[2026-04-20 11:40] floyd: Beacon's shut the whole way too. he's going round by 9 and the back of the reservoir
[2026-04-20 12:15] floyd: Coolidge Corner done. bad. they had a gallium waiting
[2026-04-20 12:31] floyd: Longwood on the phone, R.T. (dob 3/14/58) is cannulated and sitting there
[2026-04-20 12:50] floyd: Longwood done
[2026-04-20 13:25] floyd: Shawmut done, near an hour down. coded road closure, not much we can do about that
[2026-04-21 05:24] floyd: A fine thru Salem
[2026-04-21 05:52] floyd: Beverly hot lab says that PET can isn't theirs, its Derby Wharf's. so Derby Wharf has Beverly's
[2026-04-21 06:03] floyd: Elijah going back to Salem to swap
[2026-04-21 06:27] floyd: Derby Wharf has the right one now. their can was never opened they said
[2026-04-21 06:53] floyd: Beverly sorted
[2026-04-21 07:38] floyd: Gloucester done. long morning
[2026-04-21 08:10] floyd: told the pharmacy on the phone abt the swap
[2026-04-22 04:25] floyd: Nadia at Shawmut, hot lab locked, security has no key on shift
[2026-04-22 04:40] floyd: still outside. she scanned it when she pulled up so the clock's good
[2026-04-22 04:55] floyd: let in, cans in the hot lab 0455
[2026-04-22 05:35] floyd: B about 23 down after that
[2026-04-22 06:20] floyd: Elijah: pole down across 127 before Gloucester, police detour thru Essex
[2026-04-22 06:44] floyd: Gloucester in
[2026-04-22 12:40] floyd: E good
[2026-04-23 06:12] floyd: Kwame again w the scans all in one go. ugh
[2026-04-23 06:15] floyd: F was on time every stop tho
[2026-04-23 13:30] floyd: V3 due inspection before the 30th
[2026-04-24 05:25] floyd: Gary at Brockton, nobody in the hot lab, tech running late
[2026-04-24 05:30] floyd: he's already scanned so we're ok on paper
[2026-04-24 05:51] floyd: tech's in. delivered 0550
[2026-04-24 06:37] floyd: Plymouth late off that. Bourne will be too
[2026-04-24 10:11] floyd: E waiting on a QC repeat
[2026-04-24 10:20] floyd: E out 19 down
[2026-04-24 12:02] floyd: Kwame stopped for a sandwich in Brookline village, says 10 min
[2026-04-24 12:24] floyd: Longwood in, not happy
[2026-04-24 12:54] floyd: Shawmut in
[2026-04-27 05:07] floyd: 495 NB down to one lane by the Lowell connector, emergency bridge joint repair they said. nothing on it last night
[2026-04-27 05:31] floyd: Kwame at Essex Mills 22 down. signs say nights thru friday
[2026-04-27 06:02] floyd: Bradford done
[2026-04-28 04:50] floyd: Kwame went 110 instead of 495, lost 2 min
[2026-04-28 04:52] floyd: Nadia flat tire by the Fens. no jack in the van
[2026-04-28 05:32] floyd: tire's on. Ingrid brought a jack
[2026-04-28 05:52] floyd: Longwood in. they've got M.K. (dob 11/2/49) and another on the table
[2026-04-28 06:16] floyd: JP in
[2026-04-28 10:00] floyd: buy jacks
[2026-04-29 04:58] floyd: Kwame took 495 again
[2026-04-29 05:26] floyd: 23 down. one lane
[2026-04-29 06:33] floyd: Newburyport in. coded road closure
[2026-04-30 04:00] floyd: all out
[2026-04-30 04:57] floyd: Fore River says they only got one can
[2026-04-30 05:05] floyd: hot lab looked, its still on the C shelf. it was staged w the rest
[2026-04-30 06:05] floyd: Ingrid driving it down herself on the spare handheld
[2026-04-30 07:07] floyd: Fore River has it
[2026-04-30 12:26] floyd: Storrow backed up like it is every thursday lunchtime. Kwame 19 down to Shawmut
[2026-04-30 12:43] floyd: Shawmut in
[2026-04-30 16:00] floyd: april done. beers
```

## dose\_administration\_2026-04.csv

[Open the file](inputs/dose_administration_2026-04.csv) · CSV table, 116 KB

| service\_date | site\_code | rx\_no | pt | scheduled\_admin\_time | given\_time | outcome | site\_note |
|---|---|---|---|---|---|---|---|
| 2026-04-01 | ASI | RX604251 | LP | 07:15 | 07:19 | Given |   |
| 2026-04-01 | ASI | RX604252 | GC | 08:45 | 08:49 | Given |   |
| 2026-04-01 | BFC | RX604278 | NT | 07:15 | 07:18 | Given |   |
| 2026-04-01 | BFC | RX604279 | HF | 08:30 | 08:30 | Given |   |
| 2026-04-01 | BFC | RX604281 | SL | 10:00 | 10:06 | Given |   |
| 2026-04-01 | BFC | RX604284 | DJ | 10:30 | 10:32 | Given |   |
| 2026-04-01 | BFC | RX604285 | HH | 11:15 | 11:14 | Given |   |
| 2026-04-01 | BPM | RX604200 | HB | 07:15 | 07:15 | Given |   |
| 2026-04-01 | BPM | RX604201 | NH | 08:15 | 08:48 | Given | pt late |
| 2026-04-01 | BPM | RX604204 | GW | 09:00 | 08:59 | Given |   |
| 2026-04-01 | BPM | RX604205 | AP | 09:45 | 09:48 | Given |   |
| 2026-04-01 | BPM | RX604207 | VF | 10:45 | 10:48 | Given |   |
| 2026-04-01 | BRH | RX604136 | AP | 07:30 | 07:36 | Given |   |
| 2026-04-01 | BRH | RX604139 | GA | 08:30 | 08:30 | Given |   |
| 2026-04-01 | BRH | RX604141 | NS | 07:00 | 07:01 | Given |   |
| 2026-04-01 | BRH | RX604143 | BC | 07:45 |   | Not given | pt not fasted, rebooked |
| 2026-04-01 | BRH | RX604144 | FB | 08:30 | 08:28 | Given |   |
| 2026-04-01 | BRK | RX604119 | KC | 07:00 | 07:04 | Given |   |
| 2026-04-01 | BRK | RX604120 | FF | 07:30 | 07:31 | Given |   |
| 2026-04-01 | BRK | RX604123 | NM | 08:15 | 08:16 | Given |   |
| 2026-04-01 | BRK | RX604125 | LP | 09:45 | 09:47 | Given |   |
| 2026-04-01 | BRK | RX604128 | CG | 11:00 | 10:58 | Given |   |
| 2026-04-01 | CAH | RX604147 | JF | 07:30 | 07:30 | Given |   |
| 2026-04-01 | CAH | RX604148 | KH | 08:15 | 08:17 | Given |   |
| 2026-04-01 | CAH | RX604149 | PC | 10:00 | 10:06 | Given |   |
| 2026-04-01 | CAH | RX604151 | CC | 10:45 | 10:43 | Given |   |
| 2026-04-01 | CBH | RX604236 | EH | 07:00 | 07:07 | Given |   |
| 2026-04-01 | CBH | RX604238 | SN | 08:00 | 08:00 | Given |   |
| 2026-04-01 | CBH | RX604241 | RH | 08:45 | 08:47 | Given |   |
| 2026-04-01 | CBH | RX604308 | HP | 11:50 | 11:54 | Given |   |
| 2026-04-01 | CBH | RX604309 | WB | 13:20 | 13:23 | Given |   |
| 2026-04-01 | CCI | RX604220 | JL | 08:30 | 08:30 | Given |   |
| 2026-04-01 | CCI | RX604221 | KH | 09:15 | 09:16 | Given |   |
| 2026-04-01 | CCI | RX604224 | DA | 10:00 | 10:05 | Given |   |
| 2026-04-01 | CCM | RX604310 | MC | 12:10 | 12:12 | Given |   |
| 2026-04-01 | CCM | RX604311 | SH | 12:50 | 12:55 | Given |   |
| 2026-04-01 | CCM | RX604312 | VJ | 13:30 | 13:34 | Given |   |
| 2026-04-01 | DWI | RX604132 | KR | 07:00 | 07:03 | Given |   |
| 2026-04-01 | DWI | RX604133 | KC | 08:15 | 08:17 | Given |   |
| 2026-04-01 | DWI | RX604135 | VH | 09:30 | 09:30 | Given |   |
| 2026-04-01 | EMH | RX604274 | JC | 07:15 | 07:19 | Given |   |
| 2026-04-01 | EMH | RX604275 | EB | 08:30 | 08:32 | Given |   |
| 2026-04-01 | EMH | RX604276 | LP | 07:30 | 07:32 | Given |   |
| 2026-04-01 | EMH | RX604277 | CB | 08:15 | 08:17 | Given |   |
| 2026-04-01 | FCM | RX604244 | SM | 07:15 | 07:22 | Given |   |
| 2026-04-01 | FCM | RX604245 | TD | 08:15 | 08:17 | Given |   |
| 2026-04-01 | FCM | RX604246 | GE | 09:00 | 09:00 | Given |   |
| 2026-04-01 | FCM | RX604248 | DW | 10:30 | 10:30 | Given |   |
| 2026-04-01 | FRH | RX604194 | FE | 07:45 | 07:51 | Given |   |
| 2026-04-01 | FRH | RX604195 | BH | 08:45 | 08:51 | Given |   |
| 2026-04-01 | FRH | RX604198 | SG | 10:00 | 10:03 | Given |   |
| 2026-04-01 | FRH | RX604199 | MH | 07:00 | 07:05 | Given |   |
| 2026-04-01 | JPM | RX604175 | FW | 07:00 | 07:03 | Given |   |
| 2026-04-01 | JPM | RX604176 | TM | 08:00 | 08:01 | Given |   |
| 2026-04-01 | JPM | RX604177 | WE | 08:45 |   | Not given | pt no show |
| 2026-04-01 | JPM | RX604178 | KW | 09:30 | 09:55 | Given | IV access |
| 2026-04-01 | LXP | RX604169 | LA | 06:00 |   | Not given | pt cancelled |
| 2026-04-01 | LXP | RX604170 | RC | 06:15 | 06:20 | Given |   |
| 2026-04-01 | LXP | RX604171 | DT | 07:45 | 07:49 | Given |   |

… (2,444 more rows in the original file)

## dose\_manifest\_2026-04.csv

[Open the file](inputs/dose_manifest_2026-04.csv) · CSV table, 258 KB

| service\_date | run | stop | site\_code | package\_id | rx\_no | product | nuclide | calibrated\_mCi | calibration\_time | scheduled\_admin\_time | acceptable\_range\_mCi | pkg\_surface\_mrem\_hr | pkg\_TI | pkg\_label |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-01 | A | 1 | BRK | MV31871 | RX604119 | Tc-99m sestamibi, rest | Tc-99m | 8.2 | 08:00 | 07:00 | 6.9-11.0 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | A | 1 | BRK | MV31871 | RX604120 | Tc-99m sestamibi, rest | Tc-99m | 10.3 | 08:00 | 07:30 | 8.2-13.1 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | A | 1 | BRK | MV31871 | RX604123 | Tc-99m sestamibi, rest | Tc-99m | 10.7 | 08:00 | 08:15 | 7.8-12.5 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | A | 1 | BRK | MV31871 | RX604125 | Tc-99m sestamibi, stress | Tc-99m | 31.0 | 08:00 | 09:45 | 19.0-30.4 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | A | 1 | BRK | MV31871 | RX604128 | Tc-99m sestamibi, stress | Tc-99m | 26.3 | 08:00 | 11:00 | 14.0-22.3 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | A | 2 | LYS | MV31872 | RX604129 | Tc-99m medronate | Tc-99m | 25.4 | 07:00 | 07:00 | 19.0-30.5 | 14 | 0.3 | Yellow-II |
| 2026-04-01 | A | 2 | LYS | MV31872 | RX604130 | Tc-99m mertiatide | Tc-99m | 9.8 | 07:00 | 10:30 | 4.9-7.9 | 14 | 0.3 | Yellow-II |
| 2026-04-01 | A | 3 | DWI | MV31874 | RX604132 | Tc-99m medronate | Tc-99m | 22.0 | 07:00 | 07:00 | 16.5-26.4 | 6 | 0.3 | Yellow-II |
| 2026-04-01 | A | 3 | DWI | MV31874 | RX604133 | Tc-99m mebrofenin | Tc-99m | 5.4 | 08:15 | 08:15 | 4.1-6.5 | 6 | 0.3 | Yellow-II |
| 2026-04-01 | A | 3 | DWI | MV31874 | RX604135 | Tc-99m medronate | Tc-99m | 26.0 | 09:30 | 09:30 | 19.5-31.2 | 6 | 0.3 | Yellow-II |
| 2026-04-01 | A | 4 | BRH | MV31875 | RX604136 | Tc-99m medronate | Tc-99m | 23.0 | 07:30 | 07:30 | 17.2-27.6 | 9 | 0.1 | Yellow-II |
| 2026-04-01 | A | 4 | BRH | MV31875 | RX604139 | Tc-99m MAA | Tc-99m | 4.7 | 08:30 | 08:30 | 3.5-5.6 | 9 | 0.1 | Yellow-II |
| 2026-04-01 | A | 4 | BRH | MV31876 | RX604141 | Fludeoxyglucose F-18 | F-18 | 12.4 | 07:00 | 07:00 | 9.3-14.9 | 34 | 0.4 | Yellow-II |
| 2026-04-01 | A | 4 | BRH | MV31876 | RX604143 | Fludeoxyglucose F-18 | F-18 | 11.5 | 07:45 | 07:45 | 8.6-13.8 | 34 | 0.4 | Yellow-II |
| 2026-04-01 | A | 4 | BRH | MV31876 | RX604144 | Fludeoxyglucose F-18 | F-18 | 12.9 | 08:30 | 08:30 | 9.7-15.5 | 34 | 0.4 | Yellow-II |
| 2026-04-01 | A | 5 | CAH | MV31878 | RX604147 | Tc-99m sestamibi, rest | Tc-99m | 9.8 | 08:00 | 07:30 | 7.8-12.5 | 13 | 0.3 | Yellow-II |
| 2026-04-01 | A | 5 | CAH | MV31878 | RX604148 | Tc-99m sestamibi, rest | Tc-99m | 9.0 | 08:00 | 08:15 | 6.6-10.5 | 13 | 0.3 | Yellow-II |
| 2026-04-01 | A | 5 | CAH | MV31878 | RX604149 | Tc-99m sestamibi, stress | Tc-99m | 31.2 | 08:00 | 10:00 | 18.6-29.7 | 13 | 0.3 | Yellow-II |
| 2026-04-01 | A | 5 | CAH | MV31878 | RX604151 | Tc-99m sestamibi, stress | Tc-99m | 27.9 | 08:00 | 10:45 | 15.2-24.4 | 13 | 0.3 | Yellow-II |
| 2026-04-01 | B | 1 | RAI | MV31880 | RX604152 | Tc-99m medronate | Tc-99m | 23.6 | 07:00 | 07:00 | 17.7-28.3 | 19 | 0.1 | Yellow-II |
| 2026-04-01 | B | 1 | RAI | MV31880 | RX604153 | Tc-99m mebrofenin | Tc-99m | 5.3 | 08:00 | 08:00 | 4.0-6.4 | 19 | 0.1 | Yellow-II |
| 2026-04-01 | B | 1 | RAI | MV31880 | RX604155 | Tc-99m MAA | Tc-99m | 4.3 | 08:45 | 08:45 | 3.2-5.2 | 19 | 0.1 | Yellow-II |
| 2026-04-01 | B | 1 | RAI | MV31880 | RX604156 | Tc-99m medronate | Tc-99m | 23.1 | 09:30 | 09:30 | 17.3-27.7 | 19 | 0.1 | Yellow-II |
| 2026-04-01 | B | 1 | RAI | MV31880 | RX604158 | Tc-99m mertiatide | Tc-99m | 8.3 | 10:30 | 10:30 | 6.2-10.0 | 19 | 0.1 | Yellow-II |
| 2026-04-01 | B | 2 | SHG | MV31881 | RX604161 | Tc-99m medronate | Tc-99m | 25.3 | 06:45 | 06:45 | 19.0-30.4 | 5 | 0.3 | Yellow-II |
| 2026-04-01 | B | 2 | SHG | MV31881 | RX604162 | Tc-99m mebrofenin | Tc-99m | 6.1 | 07:45 | 07:45 | 4.6-7.3 | 5 | 0.3 | Yellow-II |
| 2026-04-01 | B | 2 | SHG | MV31881 | RX604164 | Tc-99m medronate | Tc-99m | 24.3 | 09:15 | 09:15 | 18.2-29.2 | 5 | 0.3 | Yellow-II |
| 2026-04-01 | B | 2 | SHG | MV31881 | RX604166 | Tc-99m mertiatide | Tc-99m | 8.4 | 10:15 | 10:15 | 6.3-10.1 | 5 | 0.3 | Yellow-II |
| 2026-04-01 | B | 3 | LXP | MV31883 | RX604169 | Fludeoxyglucose F-18 | F-18 | 13.4 | 06:00 | 06:00 | 10.1-16.1 | 30 | 0.8 | Yellow-II |
| 2026-04-01 | B | 3 | LXP | MV31883 | RX604170 | Fludeoxyglucose F-18 | F-18 | 11.4 | 06:15 | 06:15 | 8.6-13.7 | 30 | 0.8 | Yellow-II |
| 2026-04-01 | B | 3 | LXP | MV31883 | RX604171 | Piflufolastat F-18 | F-18 | 9.3 | 07:45 | 07:45 | 7.0-11.2 | 30 | 0.8 | Yellow-II |
| 2026-04-01 | B | 3 | LXP | MV31883 | RX604173 | Fludeoxyglucose F-18 | F-18 | 13.2 | 08:30 | 08:30 | 9.9-15.8 | 30 | 0.8 | Yellow-II |
| 2026-04-01 | B | 4 | JPM | MV31884 | RX604175 | Tc-99m medronate | Tc-99m | 26.2 | 07:00 | 07:00 | 19.6-31.4 | 15 | 0.2 | Yellow-II |
| 2026-04-01 | B | 4 | JPM | MV31884 | RX604176 | Tc-99m mebrofenin | Tc-99m | 6.2 | 08:00 | 08:00 | 4.7-7.4 | 15 | 0.2 | Yellow-II |
| 2026-04-01 | B | 4 | JPM | MV31884 | RX604177 | Tc-99m MAA | Tc-99m | 4.0 | 08:45 | 08:45 | 3.0-4.8 | 15 | 0.2 | Yellow-II |
| 2026-04-01 | B | 4 | JPM | MV31884 | RX604178 | Tc-99m medronate | Tc-99m | 24.7 | 09:30 | 09:30 | 18.5-29.6 | 15 | 0.2 | Yellow-II |
| 2026-04-01 | B | 5 | NVC | MV31885 | RX604181 | Tc-99m sestamibi, rest | Tc-99m | 10.1 | 08:00 | 07:30 | 8.0-12.8 | 19 | 0.4 | Yellow-II |
| 2026-04-01 | B | 5 | NVC | MV31885 | RX604183 | Tc-99m sestamibi, rest | Tc-99m | 8.3 | 08:00 | 08:45 | 5.7-9.1 | 19 | 0.4 | Yellow-II |
| 2026-04-01 | B | 5 | NVC | MV31885 | RX604184 | Tc-99m sestamibi, stress | Tc-99m | 26.5 | 08:00 | 11:30 | 13.3-21.2 | 19 | 0.4 | Yellow-II |
| 2026-04-01 | C | 1 | WHC | MV31886 | RX604186 | Tc-99m sestamibi, rest | Tc-99m | 9.7 | 08:00 | 07:00 | 8.2-13.1 | 19 | 0.3 | Yellow-II |
| 2026-04-01 | C | 1 | WHC | MV31886 | RX604187 | Tc-99m sestamibi, rest | Tc-99m | 8.0 | 08:00 | 08:15 | 5.8-9.3 | 19 | 0.3 | Yellow-II |
| 2026-04-01 | C | 1 | WHC | MV31886 | RX604190 | Tc-99m sestamibi, stress | Tc-99m | 28.1 | 08:00 | 09:45 | 17.2-27.6 | 19 | 0.3 | Yellow-II |
| 2026-04-01 | C | 1 | WHC | MV31886 | RX604191 | Tc-99m sestamibi, stress | Tc-99m | 28.4 | 08:00 | 10:15 | 16.4-26.3 | 19 | 0.3 | Yellow-II |
| 2026-04-01 | C | 1 | WHC | MV31886 | RX604193 | Tc-99m sestamibi, stress | Tc-99m | 28.2 | 08:00 | 11:00 | 15.0-23.9 | 19 | 0.3 | Yellow-II |
| 2026-04-01 | C | 2 | FRH | MV31887 | RX604194 | Tc-99m mebrofenin | Tc-99m | 5.0 | 07:45 | 07:45 | 3.8-6.0 | 5 | 0.5 | Yellow-II |
| 2026-04-01 | C | 2 | FRH | MV31887 | RX604195 | Tc-99m MAA | Tc-99m | 4.3 | 08:45 | 08:45 | 3.2-5.2 | 5 | 0.5 | Yellow-II |
| 2026-04-01 | C | 2 | FRH | MV31887 | RX604198 | Tc-99m medronate | Tc-99m | 25.1 | 10:00 | 10:00 | 18.8-30.1 | 5 | 0.5 | Yellow-II |
| 2026-04-01 | C | 2 | FRH | MV31888 | RX604199 | Tc-99m medronate | Tc-99m | 22.7 | 07:00 | 07:00 | 17.0-27.2 | 17 | 0.4 | Yellow-II |
| 2026-04-01 | C | 3 | BPM | MV31890 | RX604200 | Tc-99m medronate | Tc-99m | 25.7 | 07:15 | 07:15 | 19.3-30.8 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | C | 3 | BPM | MV31890 | RX604201 | Tc-99m mebrofenin | Tc-99m | 5.3 | 08:15 | 08:15 | 4.0-6.4 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | C | 3 | BPM | MV31890 | RX604204 | Tc-99m MAA | Tc-99m | 4.1 | 09:00 | 09:00 | 3.1-4.9 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | C | 3 | BPM | MV31890 | RX604205 | Tc-99m medronate | Tc-99m | 24.9 | 09:45 | 09:45 | 18.7-29.9 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | C | 3 | BPM | MV31890 | RX604207 | Tc-99m mertiatide | Tc-99m | 8.3 | 10:45 | 10:45 | 6.2-10.0 | 7 | 0.4 | Yellow-II |
| 2026-04-01 | C | 4 | PHH | MV31891 | RX604209 | Tc-99m medronate | Tc-99m | 26.6 | 07:45 | 07:45 | 20.0-31.9 | 6 | 0.4 | Yellow-II |
| 2026-04-01 | C | 4 | PHH | MV31891 | RX604211 | Tc-99m mebrofenin | Tc-99m | 5.3 | 09:45 | 09:45 | 4.0-6.4 | 6 | 0.4 | Yellow-II |
| 2026-04-01 | C | 4 | PHH | MV31892 | RX604214 | Fludeoxyglucose F-18 | F-18 | 11.4 | 08:15 | 08:15 | 8.6-13.7 | 15 | 0.6 | Yellow-II |
| 2026-04-01 | C | 4 | PHH | MV31892 | RX604217 | Fludeoxyglucose F-18 | F-18 | 10.1 | 09:00 | 09:00 | 7.6-12.1 | 15 | 0.6 | Yellow-II |
| 2026-04-01 | C | 5 | CCI | MV31893 | RX604220 | Fludeoxyglucose F-18 | F-18 | 11.9 | 08:30 | 08:30 | 8.9-14.3 | 26 | 0.6 | Yellow-II |
| 2026-04-01 | C | 5 | CCI | MV31893 | RX604221 | Fludeoxyglucose F-18 | F-18 | 10.1 | 09:15 | 09:15 | 7.6-12.1 | 26 | 0.6 | Yellow-II |

… (2,444 more rows in the original file)

## emails\_printed.pdf

[Open the file](inputs/emails_printed.pdf) · PDF, 5 KB

```
--- page 1 of 3 ---
Courier reporting, Rev B
From: Priya Goldberg <pgoldberg@mysticvalleynp.com>
To: Ingrid Ray <ingrid@causewaymedcourier.com>
Date: Tue, 24 Mar 2026 4:12 PM
Hi Ingrid,
Rev B attached. It asks for more than you send us now, I know. The short version: I am tired of seeing
98-point-something and then hearing from Brookline that a patient sat for an hour. I want to know what it did
to the doses.
Three need-by times in Appendix A are different from your run sheet: Lynn Shore, Jamaica Pond and Cape
& Canal.
Section 7 is our opening position. If you want it changed, show me numbers and I will take it to our board. "It
is hard" will not get me there.
Priya
Re: Courier reporting, Rev B
From: Priya Goldberg <pgoldberg@mysticvalleynp.com>
To: Ingrid Ray <ingrid@causewaymedcourier.com>
Date: Thu, 26 Mar 2026 9:40 AM
Ingrid, you asked about Bourne. Cape & Canal wanted 6:40 because they were going to start scanning at
7:30. That plan is on hold and they are still starting at 8:30, but nobody has told me to change it back, so
6:40 stands for now.
Priya
Door change from today
From: John Friedman <jfriedman@wollastonheart.com>
To: dispatch@causewaymedcourier.com
Date: Fri, 3 Apr 2026 8:12 AM
Good morning,
Sorry about this morning. The Hancock Street entrance is closed for construction until July and I should
have warned you before your driver turned up. From today please use the Beach Street door. There is a bell
on the right and the hot lab is staffed from 4:15.
John Friedman, Practice Manager, Wollaston Heart Center

--- page 2 of 3 ---
Re: Door change from today
From: dispatch@causewaymedcourier.com
To: John Friedman <jfriedman@wollastonheart.com>
Date: Fri, 3 Apr 2026 8:40 AM
got it thanks John, will pass on to Gary
Floyd
Assabet Imaging, new start time
From: Assabet Imaging front desk <scheduling@assabetimaging.com>
To: orders@mysticvalleynp.com; cc dispatch@causewaymedcourier.com
Date: Thu, 9 Apr 2026 11:55 AM
Hello,
From Monday April 13 our first PET patient will be at 6:30 instead of 7:15. Please calibrate the first FDG
dose for 6:30.
Thank you, Scheduling
Re: Assabet Imaging, new start time
From: orders@mysticvalleynp.com
To: Assabet Imaging front desk <scheduling@assabetimaging.com>; cc dispatch@causewaymedcourier.com
Date: Thu, 9 Apr 2026 2:20 PM
Done. Standing order changed from 4/13, first dose calibrated for 0630.
MVNP order desk
April files
From: Priya Goldberg <pgoldberg@mysticvalleynp.com>
To: Ingrid Ray <ingrid@causewaymedcourier.com>
Date: Fri, 8 May 2026 3:31 PM
Hi Ingrid,
Here are the manifest, the release log and the administration file for April. Lowell and Plymouth were the
last to send theirs, this morning as usual.
I have eleven site managers asking when they will see the new report, so please do not let Friday slip.
Priya

--- page 3 of 3 ---
Re: April files
From: Ingrid Ray <ingrid@causewaymedcourier.com>
To: Priya Goldberg <pgoldberg@mysticvalleynp.com>
Date: Fri, 8 May 2026 4:05 PM
Got them, thank you. You will have it Friday. April invoice (CMC-2604, $43,710) went out this morning too.
Ingrid
```

## handheld\_scans\_2026-04.csv

[Open the file](inputs/handheld_scans_2026-04.csv) · CSV table, 84 KB

| scan\_no | handheld | driver | event | package\_id | location | local\_time | reason\_code |
|---|---|---|---|---|---|---|---|
| 88214 | HH-03 | GC | PICKUP | MV31886 | MVNP | 04/01/2026 03:39:16 |   |
| 88215 | HH-03 | GC | PICKUP | MV31887 | MVNP | 04/01/2026 03:40:43 |   |
| 88216 | HH-03 | GC | PICKUP | MV31888 | MVNP | 04/01/2026 03:42:10 |   |
| 88217 | HH-03 | GC | PICKUP | MV31890 | MVNP | 04/01/2026 03:43:37 |   |
| 88218 | HH-03 | GC | PICKUP | MV31891 | MVNP | 04/01/2026 03:45:03 |   |
| 88219 | HH-03 | GC | PICKUP | MV31892 | MVNP | 04/01/2026 03:46:30 |   |
| 88220 | HH-03 | GC | PICKUP | MV31893 | MVNP | 04/01/2026 03:47:57 |   |
| 88221 | HH-01 | EG | PICKUP | MV31871 | MVNP | 04/01/2026 03:48:42 |   |
| 88222 | HH-01 | EG | PICKUP | MV31872 | MVNP | 04/01/2026 03:50:54 |   |
| 88223 | HH-01 | EG | PICKUP | MV31874 | MVNP | 04/01/2026 03:53:06 |   |
| 88224 | HH-01 | EG | PICKUP | MV31875 | MVNP | 04/01/2026 03:55:18 |   |
| 88225 | HH-05 | KS | PICKUP | MV31902 | MVNP | 04/01/2026 03:56:52 |   |
| 88226 | HH-01 | EG | PICKUP | MV31876 | MVNP | 04/01/2026 03:57:30 |   |
| 88227 | HH-04 | JK | PICKUP | MV31894 | MVNP | 04/01/2026 03:57:36 |   |
| 88228 | HH-05 | KS | PICKUP | MV31903 | MVNP | 04/01/2026 03:58:19 |   |
| 88229 | HH-04 | JK | PICKUP | MV31896 | MVNP | 04/01/2026 03:59:26 |   |
| 88230 | HH-01 | EG | PICKUP | MV31878 | MVNP | 04/01/2026 03:59:42 |   |
| 88231 | HH-05 | KS | PICKUP | MV31905 | MVNP | 04/01/2026 03:59:46 |   |
| 88232 | HH-02 | NR | PICKUP | MV31880 | MVNP | 04/01/2026 04:01:04 |   |
| 88233 | HH-05 | KS | PICKUP | MV31906 | MVNP | 04/01/2026 04:01:13 |   |
| 88234 | HH-04 | JK | PICKUP | MV31897 | MVNP | 04/01/2026 04:01:15 |   |
| 88235 | HH-02 | NR | PICKUP | MV31881 | MVNP | 04/01/2026 04:02:32 |   |
| 88236 | HH-05 | KS | PICKUP | MV31907 | MVNP | 04/01/2026 04:02:40 |   |
| 88237 | HH-04 | JK | PICKUP | MV31898 | MVNP | 04/01/2026 04:03:05 |   |
| 88238 | HH-02 | NR | PICKUP | MV31883 | MVNP | 04/01/2026 04:04:00 |   |
| 88239 | HH-04 | JK | PICKUP | MV31899 | MVNP | 04/01/2026 04:04:54 |   |
| 88240 | HH-02 | NR | PICKUP | MV31884 | MVNP | 04/01/2026 04:05:28 |   |
| 88241 | HH-04 | JK | PICKUP | MV31900 | MVNP | 04/01/2026 04:06:44 |   |
| 88242 | HH-02 | NR | PICKUP | MV31885 | MVNP | 04/01/2026 04:06:56 |   |
| 88243 | HH-04 | JK | PICKUP | MV31901 | MVNP | 04/01/2026 04:08:33 |   |
| 88244 | HH-01 | EG | DELIVER | MV31871 | BRK | 04/01/2026 04:26:43 |   |
| 88245 | HH-03 | GC | DELIVER | MV31886 | WHC | 04/01/2026 04:27:43 |   |
| 88246 | HH-02 | NR | DELIVER | MV31880 | RAI | 04/01/2026 04:34:55 | TRAFFIC |
| 88247 | HH-04 | JK | DELIVER | MV31894 | PRC | 04/01/2026 04:35:15 |   |
| 88248 | HH-05 | KS | DELIVER | MV31902 | PFM | 04/01/2026 04:39:32 |   |
| 88249 | HH-03 | GC | DELIVER | MV31887 | FRH | 04/01/2026 04:51:44 |   |
| 88250 | HH-03 | GC | DELIVER | MV31888 | FRH | 04/01/2026 04:51:53 |   |
| 88251 | HH-01 | EG | DELIVER | MV31872 | LYS | 04/01/2026 04:54:18 |   |
| 88252 | HH-02 | NR | DELIVER | MV31881 | SHG | 04/01/2026 04:55:53 | TRAFFIC |
| 88253 | HH-04 | JK | DELIVER | MV31896 | CBH | 04/01/2026 04:58:41 |   |
| 88254 | HH-05 | KS | DELIVER | MV31903 | EMH | 04/01/2026 05:09:10 |   |
| 88255 | HH-05 | KS | DELIVER | MV31905 | EMH | 04/01/2026 05:09:19 |   |
| 88256 | HH-01 | EG | DELIVER | MV31874 | DWI | 04/01/2026 05:17:45 |   |
| 88257 | HH-02 | NR | DELIVER | MV31883 | LXP | 04/01/2026 05:23:39 | TRAFFIC |
| 88258 | HH-03 | GC | DELIVER | MV31890 | BPM | 04/01/2026 05:27:30 |   |
| 88259 | HH-04 | JK | DELIVER | MV31897 | FCM | 04/01/2026 05:36:12 |   |
| 88260 | HH-04 | JK | DELIVER | MV31898 | FCM | 04/01/2026 05:36:21 |   |
| 88261 | HH-05 | KS | DELIVER | MV31906 | BFC | 04/01/2026 05:36:22 |   |
| 88262 | HH-01 | EG | DELIVER | MV31875 | BRH | 04/01/2026 05:43:52 |   |
| 88263 | HH-01 | EG | DELIVER | MV31876 | BRH | 04/01/2026 05:44:01 |   |
| 88264 | HH-02 | NR | DELIVER | MV31884 | JPM | 04/01/2026 05:45:49 | TRAFFIC |
| 88265 | HH-04 | JK | DELIVER | MV31899 | ASI | 04/01/2026 06:06:55 |   |
| 88266 | HH-05 | KS | DELIVER | MV31907 | PII | 04/01/2026 06:08:48 |   |
| 88267 | HH-02 | NR | DELIVER | MV31885 | NVC | 04/01/2026 06:15:14 | TRAFFIC |
| 88268 | HH-01 | EG | DELIVER | MV31878 | CAH | 04/01/2026 06:17:40 |   |
| 88269 | HH-03 | GC | DELIVER | MV31891 | PHH | 04/01/2026 06:19:09 |   |
| 88270 | HH-03 | GC | DELIVER | MV31892 | PHH | 04/01/2026 06:19:18 |   |
| 88271 | HH-04 | JK | DELIVER | MV31900 | QMC | 04/01/2026 06:43:56 |   |
| 88272 | HH-04 | JK | DELIVER | MV31901 | QMC | 04/01/2026 06:44:05 |   |

… (1,430 more rows in the original file)

## march\_service\_report.xlsx

[Open the file](inputs/march_service_report.xlsx) · Excel workbook, 7 KB

**Sheet: March 2026**

| Causeway Medical Courier |   |   |   |
|---|---|---|---|
| Monthly service report - Mystic Valley Nuclear Pharmacy |   |   |   |
| March 2026 |   |   |   |
| Deliveries | 604 |   |   |
| Late | 8 |   |   |
| On time | 0.9868 |   |   |
| How counted: late if the driver keyed a reason code of OURS on the handheld. Reason codes for traffic, late release, site not ready and road closure are not counted. |   |   |   |
| Month | Deliveries | Late | On time |
| Dec 2025 | 611 | 6 | 0.9902 |
| Jan 2026 | 589 | 9 | 0.9847 |
| Feb 2026 | 548 | 7 | 0.9872 |
| Mar 2026 | 604 | 8 | 0.9868 |

## pharmacy\_release\_log\_2026-04.xlsx

[Open the file](inputs/pharmacy_release_log_2026-04.xlsx) · Excel workbook, 10 KB

**Sheet: April 2026**

| MVNP dock release log - April 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Run | Planned staged | Last batch QC signed | Staged on dock | Cans | By | Remarks |
| 2026-04-01 | A | 03:50 | 03:33 | 03:46 | 6 | RB |   |
| 2026-04-01 | B | 03:35 | 03:53 | 03:59 | 5 | TM | FDG batch 2 pH repeat |
| 2026-04-01 | C | 03:40 | 03:31 | 03:37 | 7 | TM |   |
| 2026-04-01 | D | 04:00 | 03:47 | 03:55 | 7 | TM |   |
| 2026-04-01 | F | 03:55 | 03:45 | 03:55 | 5 | RB |   |
| 2026-04-01 | E | 09:50 | 09:37 | 09:48 | 5 | RB |   |
| 2026-04-02 | A | 03:50 | 03:39 | 03:50 | 6 | TM |   |
| 2026-04-02 | B | 03:35 | 03:23 | 03:35 | 5 | QC2 |   |
| 2026-04-02 | C | 03:40 | 03:24 | 03:35 | 7 | RB |   |
| 2026-04-02 | D | 04:00 | 03:45 | 03:56 | 6 | QC2 |   |
| 2026-04-02 | F | 03:55 | 03:38 | 03:50 | 5 | TM |   |
| 2026-04-02 | E | 09:50 | 09:38 | 09:50 | 5 | QC2 |   |
| 2026-04-03 | A | 03:50 | 03:40 | 03:47 | 5 | TM |   |
| 2026-04-03 | B | 03:35 | 03:22 | 03:34 | 5 | QC2 |   |
| 2026-04-03 | C | 03:40 | 03:27 | 03:36 | 7 | RB |   |
| 2026-04-03 | D | 04:00 | 03:50 | 04:00 | 6 | RB |   |
| 2026-04-03 | F | 03:55 | 03:40 | 03:51 | 5 | RB |   |
| 2026-04-03 | E | 09:50 | 09:37 | 09:46 | 5 | TM |   |
| 2026-04-06 | A | 03:50 | 03:39 | 03:47 | 6 | QC2 |   |
| 2026-04-06 | B | 03:35 | 03:23 | 03:33 | 5 | TM |   |
| 2026-04-06 | C | 03:40 | 03:27 | 03:38 | 7 | TM |   |
| 2026-04-06 | D | 04:00 | 03:59 | 04:08 | 6 | TM | label printer |
| 2026-04-06 | F | 03:55 | 03:43 | 03:51 | 4 | RB |   |
| 2026-04-06 | E | 09:50 | 09:39 | 09:47 | 5 | RB |   |
| 2026-04-07 | A | 03:50 | 03:35 | 03:47 | 6 | TM |   |
| 2026-04-07 | B | 03:35 | 03:21 | 03:32 | 5 | TM |   |
| 2026-04-07 | C | 03:40 | 03:28 | 03:39 | 7 | RB |   |
| 2026-04-07 | D | 04:00 | 03:42 | 03:56 | 6 | TM |   |
| 2026-04-07 | F | 03:55 | 03:37 | 03:51 | 5 | RB |   |
| 2026-04-07 | E | 09:50 | 09:41 | 09:49 | 5 | RB |   |
| 2026-04-08 | A | 03:50 | 03:41 | 03:49 | 6 | QC2 |   |
| 2026-04-08 | B | 03:35 | 03:19 | 03:32 | 5 | RB |   |
| 2026-04-08 | C | 03:40 | 03:24 | 03:36 | 7 | QC2 |   |
| 2026-04-08 | D | 04:00 | 03:50 | 03:59 | 7 | RB |   |
| 2026-04-08 | F | 03:55 | 03:38 | 03:50 | 5 | QC2 |   |
| 2026-04-08 | E | 09:50 | 09:34 | 09:48 | 5 | TM |   |
| 2026-04-09 | A | 03:50 | 03:40 | 03:48 | 6 | QC2 |   |
| 2026-04-09 | B | 03:35 | 03:23 | 03:32 | 5 | TM |   |
| 2026-04-09 | C | 03:40 | 03:27 | 03:39 | 7 | QC2 |   |
| 2026-04-09 | D | 04:00 | 03:47 | 03:56 | 6 | RB |   |
| 2026-04-09 | F | 03:55 | 03:38 | 03:52 | 5 | TM |   |
| 2026-04-09 | E | 09:50 | 09:34 | 09:47 | 5 | QC2 |   |
| 2026-04-10 | A | 03:50 | 03:38 | 03:48 | 5 | TM |   |
| 2026-04-10 | B | 03:35 | 03:38 | 03:45 | 5 | QC2 | short one tech |
| 2026-04-10 | C | 03:40 | 03:33 | 03:40 | 7 | TM |   |
| 2026-04-10 | D | 04:00 | 03:49 | 03:56 | 6 | RB |   |
| 2026-04-10 | F | 03:55 | 03:44 | 03:53 | 5 | QC2 |   |
| 2026-04-10 | E | 09:50 | 09:39 | 09:49 | 5 | TM |   |
| 2026-04-13 | A | 03:50 | 03:39 | 03:49 | 6 | RB |   |
| 2026-04-13 | B | 03:35 | 03:21 | 03:34 | 5 | TM |   |
| 2026-04-13 | C | 03:40 | 03:30 | 03:40 | 7 | TM |   |
| 2026-04-13 | D | 04:00 | 03:48 | 03:57 | 6 | TM |   |
| 2026-04-13 | F | 03:55 | 03:42 | 03:55 | 4 | TM |   |
| 2026-04-13 | E | 09:50 | 10:14 | 09:50 | 5 | QC2 |   |
| 2026-04-14 | A | 03:50 | 03:38 | 03:47 | 6 | TM |   |
| 2026-04-14 | B | 03:35 | 03:21 | 03:33 | 5 | QC2 |   |
| 2026-04-14 | C | 03:40 | 03:22 | 03:35 | 7 | TM |   |
| 2026-04-14 | D | 04:00 | 03:50 | 03:59 | 6 | TM |   |

… (74 more rows in the original file)

## run\_sheet\_mystic\_valley.xlsx

[Open the file](inputs/run_sheet_mystic_valley.xlsx) · Excel workbook, 9 KB

**Sheet: Run sheet**

| Causeway Medical Courier - Mystic Valley run sheet |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| In force from 5 Jan 2026. All times local. Van to be at Woburn 20 min before departure, cans staged on the dock 10 min before departure. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Stop | Site code | Site | Town | Days | Planned arrive | Walk-in allowance (min) | Planned time on site (min) | Planned leave | Need-by (as of Jan) | Drive from previous (min) |
| A | 0 | MVNP | Mystic Valley Nuclear Pharmacy dock | Woburn | Mon-Fri |   |   |   | 04:00 |   |   |
| A | 1 | BRK | Breakheart Cardiology Associates | Saugus | Mon-Fri | 04:22 | 5 | 12 | 04:34 | 04:45 | 22 |
| A | 2 | LYS | Lynn Shore Medical Center | Lynn | Mon-Fri | 04:48 | 6 | 14 | 05:02 | 05:15 | 14 |
| A | 3 | DWI | Derby Wharf Imaging | Salem | Mon-Fri | 05:14 | 5 | 12 | 05:26 | 05:35 | 12 |
| A | 4 | BRH | Bass River Hospital | Beverly | Mon-Fri | 05:36 | 7 | 14 | 05:50 | 06:00 | 10 |
| A | 5 | CAH | Cape Ann Heart &amp; Vascular | Gloucester | Mon-Thu | 06:12 | 5 | 12 | 06:24 | 06:30 | 22 |
| B | 0 | MVNP | Mystic Valley Nuclear Pharmacy dock | Woburn | Mon-Fri |   |   |   | 03:45 |   |   |
| B | 1 | RAI | Rutherford Avenue Imaging | Charlestown | Mon-Fri | 04:05 | 5 | 11 | 04:16 | 04:25 | 20 |
| B | 2 | SHG | Shawmut General Hospital | Boston | Mon-Fri | 04:24 | 8 | 17 | 04:41 | 04:45 | 8 |
| B | 3 | LXP | Longwood Crossing PET Center | Boston | Mon-Fri | 04:52 | 7 | 15 | 05:07 | 05:15 | 11 |
| B | 4 | JPM | Jamaica Pond Medical Center | Jamaica Plain | Mon-Fri | 05:17 | 6 | 13 | 05:30 | 05:40 | 10 |
| B | 5 | NVC | Neponset Valley Cardiology | Milton | Mon Wed Fri | 05:46 | 5 | 12 | 05:58 | 06:05 | 16 |
| C | 0 | MVNP | Mystic Valley Nuclear Pharmacy dock | Woburn | Mon-Fri |   |   |   | 03:50 |   |   |
| C | 1 | WHC | Wollaston Heart Center | Quincy | Mon-Fri | 04:22 | 5 | 11 | 04:33 | 04:45 | 32 |
| C | 2 | FRH | Fore River Hospital | Weymouth | Mon-Fri | 04:46 | 7 | 14 | 05:00 | 05:10 | 13 |
| C | 3 | BPM | Brockton Plains Medical Center | Brockton | Mon-Fri | 05:22 | 6 | 13 | 05:35 | 05:45 | 22 |
| C | 4 | PHH | Plymouth Bay Hospital | Plymouth | Mon-Fri | 06:12 | 6 | 12 | 06:24 | 06:30 | 37 |
| C | 5 | CCI | Cape &amp; Canal Imaging | Bourne | Mon-Fri | 06:46 | 5 | 12 | 06:58 | 07:05 | 22 |
| D | 0 | MVNP | Mystic Valley Nuclear Pharmacy dock | Woburn | Mon-Fri |   |   |   | 04:10 |   |   |
| D | 1 | PRC | Prospect Hill Cardiology | Waltham | Mon-Fri | 04:30 | 5 | 11 | 04:41 | 04:50 | 20 |
| D | 2 | CBH | Charles Bend Hospital | Newton | Mon-Fri | 04:52 | 7 | 15 | 05:07 | 05:15 | 11 |
| D | 3 | FCM | Framingham Common Medical Center | Framingham | Mon-Fri | 05:30 | 6 | 14 | 05:44 | 05:50 | 23 |
| D | 4 | ASI | Assabet Imaging | Marlborough | Mon-Fri | 06:02 | 5 | 11 | 06:13 | 06:20 | 18 |
| D | 5 | QMC | Quinsigamond Medical Center | Worcester | Mon-Fri | 06:38 | 7 | 14 | 06:52 | 07:00 | 25 |
| E | 0 | MVNP | Mystic Valley Nuclear Pharmacy dock | Woburn | Mon-Fri |   |   |   | 10:00 |   |   |
| E | 1 | VBP | Vine Brook PET/CT | Burlington | Mon-Fri | 10:12 | 5 | 11 | 10:23 | 10:30 | 12 |
| E | 2 | CBH | Charles Bend Hospital | Newton | Mon-Fri | 10:50 | 7 | 14 | 11:04 | 11:10 | 27 |
| E | 3 | CCM | Coolidge Corner Molecular Imaging | Brookline | Mon-Fri | 11:22 | 5 | 12 | 11:34 | 11:40 | 18 |
| E | 4 | LXP | Longwood Crossing PET Center | Boston | Mon-Fri | 11:45 | 7 | 14 | 11:59 | 12:05 | 11 |
| E | 5 | SHG | Shawmut General Hospital | Boston | Mon-Fri | 12:14 | 8 | 16 | 12:30 | 12:35 | 15 |
| F | 0 | MVNP | Mystic Valley Nuclear Pharmacy dock | Woburn | Mon-Fri |   |   |   | 04:05 |   |   |
| F | 1 | PFM | Pawtucket Falls Medical Center | Lowell | Mon-Fri | 04:32 | 6 | 14 | 04:46 | 04:55 | 27 |
| F | 2 | EMH | Essex Mills Hospital | Lawrence | Mon-Fri | 05:02 | 6 | 14 | 05:16 | 05:25 | 16 |
| F | 3 | BFC | Bradford Cardiology | Haverhill | Mon-Fri | 05:31 | 5 | 11 | 05:42 | 05:50 | 15 |
| F | 4 | PII | Plum Island Imaging | Newburyport | Tue-Fri | 06:03 | 5 | 12 | 06:15 | 06:20 | 21 |

**Sheet: Drivers and vans**

| Driver | Initials | Runs | Handheld | Van | Vehicle | Licence class | Hazmat training (Class 7) done | Film badge |
|---|---|---|---|---|---|---|---|---|
| Elijah Gomez | EG | A | HH-01 | V1 | 2021 Ford Transit Connect | MA Class D | 2024-09-12 | Yes |
| Nadia Reyes | NR | B | HH-02 | V2 | 2022 Ford Transit Connect | MA Class D | 2025-02-04 | Yes |
| Gary Carr | GC | C | HH-03 | V3 | 2020 Ram ProMaster City | MA Class D | 2024-06-20 | Yes |
| Jose Kennedy | JK | D | HH-04 | V4 | 2023 Ford Transit 150 | MA Class D | 2025-02-04 | Yes |
| Kwame Singh | KS | F, E | HH-05 | V5 | 2022 Ford Transit 150 | MA Class D | 2025-10-07 | Yes |
| Ingrid Ray (cover) | IR | as needed | HH-06 | own car |   | MA Class D | 2025-02-04 | Yes |
| We carry White-I and Yellow-II only. Vans are not set up with placards. |   |   |   |   |   |   |   |   |

## van\_telematics\_2026-04.csv

[Open the file](inputs/van_telematics_2026-04.csv) · CSV table, 123 KB

| event\_utc | vehicle | event\_type | place | lat | lon | stop\_minutes |
|---|---|---|---|---|---|---|
| 2026-04-01T07:02:13Z | V2 | GEOFENCE\_EXIT | Causeway yard (Everett) |   |   |   |
| 2026-04-01T07:09:31Z | V3 | GEOFENCE\_EXIT | Causeway yard (Everett) |   |   |   |
| 2026-04-01T07:17:22Z | V1 | GEOFENCE\_EXIT | Causeway yard (Everett) |   |   |   |
| 2026-04-01T07:23:14Z | V5 | GEOFENCE\_EXIT | Causeway yard (Everett) |   |   |   |
| 2026-04-01T07:24:13Z | V2 | GEOFENCE\_ENTER | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T07:28:58Z | V4 | GEOFENCE\_EXIT | Causeway yard (Everett) |   |   |   |
| 2026-04-01T07:31:31Z | V3 | GEOFENCE\_ENTER | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T07:39:22Z | V1 | GEOFENCE\_ENTER | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T07:45:14Z | V5 | GEOFENCE\_ENTER | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T07:49:21Z | V3 | GEOFENCE\_EXIT | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T07:50:58Z | V4 | GEOFENCE\_ENTER | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T08:01:06Z | V1 | GEOFENCE\_EXIT | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T08:04:04Z | V5 | GEOFENCE\_EXIT | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T08:08:20Z | V2 | GEOFENCE\_EXIT | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T08:09:57Z | V4 | GEOFENCE\_EXIT | MVNP dock (Woburn) |   |   |   |
| 2026-04-01T08:12:57Z | V4 | IDLE\_STOP | unrecognised location | 42.4886 | -70.9434 | 2 |
| 2026-04-01T08:22:06Z | V1 | GEOFENCE\_ENTER | BRK Breakheart Cardiology Associates |   |   |   |
| 2026-04-01T08:22:19Z | V3 | GEOFENCE\_ENTER | WHC Wollaston Heart Center |   |   |   |
| 2026-04-01T08:29:46Z | V4 | GEOFENCE\_ENTER | PRC Prospect Hill Cardiology |   |   |   |
| 2026-04-01T08:30:15Z | V2 | GEOFENCE\_ENTER | RAI Rutherford Avenue Imaging |   |   |   |
| 2026-04-01T08:31:51Z | V3 | GEOFENCE\_EXIT | WHC Wollaston Heart Center |   |   |   |
| 2026-04-01T08:33:01Z | V1 | GEOFENCE\_EXIT | BRK Breakheart Cardiology Associates |   |   |   |
| 2026-04-01T08:33:09Z | V5 | GEOFENCE\_ENTER | PFM Pawtucket Falls Medical Center |   |   |   |
| 2026-04-01T08:40:58Z | V2 | GEOFENCE\_EXIT | RAI Rutherford Avenue Imaging |   |   |   |
| 2026-04-01T08:41:44Z | V4 | GEOFENCE\_EXIT | PRC Prospect Hill Cardiology |   |   |   |
| 2026-04-01T08:44:38Z | V3 | GEOFENCE\_ENTER | FRH Fore River Hospital |   |   |   |
| 2026-04-01T08:45:10Z | V5 | GEOFENCE\_EXIT | PFM Pawtucket Falls Medical Center |   |   |   |
| 2026-04-01T08:47:56Z | V1 | GEOFENCE\_ENTER | LYS Lynn Shore Medical Center |   |   |   |
| 2026-04-01T08:48:17Z | V2 | GEOFENCE\_ENTER | SHG Shawmut General Hospital |   |   |   |
| 2026-04-01T08:52:04Z | V4 | GEOFENCE\_ENTER | CBH Charles Bend Hospital |   |   |   |
| 2026-04-01T09:00:45Z | V3 | GEOFENCE\_EXIT | FRH Fore River Hospital |   |   |   |
| 2026-04-01T09:02:06Z | V1 | GEOFENCE\_EXIT | LYS Lynn Shore Medical Center |   |   |   |
| 2026-04-01T09:03:22Z | V5 | GEOFENCE\_ENTER | EMH Essex Mills Hospital |   |   |   |
| 2026-04-01T09:03:45Z | V3 | IDLE\_STOP | unrecognised location | 42.2796 | -71.202 | 2 |
| 2026-04-01T09:04:36Z | V2 | GEOFENCE\_EXIT | SHG Shawmut General Hospital |   |   |   |
| 2026-04-01T09:07:47Z | V4 | GEOFENCE\_EXIT | CBH Charles Bend Hospital |   |   |   |
| 2026-04-01T09:13:11Z | V1 | GEOFENCE\_ENTER | DWI Derby Wharf Imaging |   |   |   |
| 2026-04-01T09:16:13Z | V2 | GEOFENCE\_ENTER | LXP Longwood Crossing PET Center |   |   |   |
| 2026-04-01T09:17:06Z | V5 | GEOFENCE\_EXIT | EMH Essex Mills Hospital |   |   |   |
| 2026-04-01T09:21:18Z | V3 | GEOFENCE\_ENTER | BPM Brockton Plains Medical Center |   |   |   |
| 2026-04-01T09:26:41Z | V1 | GEOFENCE\_EXIT | DWI Derby Wharf Imaging |   |   |   |
| 2026-04-01T09:30:33Z | V4 | GEOFENCE\_ENTER | FCM Framingham Common Medical Center |   |   |   |
| 2026-04-01T09:30:38Z | V2 | GEOFENCE\_EXIT | LXP Longwood Crossing PET Center |   |   |   |
| 2026-04-01T09:31:36Z | V5 | GEOFENCE\_ENTER | BFC Bradford Cardiology |   |   |   |
| 2026-04-01T09:35:57Z | V3 | GEOFENCE\_EXIT | BPM Brockton Plains Medical Center |   |   |   |
| 2026-04-01T09:36:32Z | V1 | GEOFENCE\_ENTER | BRH Bass River Hospital |   |   |   |
| 2026-04-01T09:40:06Z | V2 | GEOFENCE\_ENTER | JPM Jamaica Pond Medical Center |   |   |   |
| 2026-04-01T09:41:52Z | V5 | GEOFENCE\_EXIT | BFC Bradford Cardiology |   |   |   |
| 2026-04-01T09:43:16Z | V4 | GEOFENCE\_EXIT | FCM Framingham Common Medical Center |   |   |   |
| 2026-04-01T09:51:06Z | V1 | GEOFENCE\_EXIT | BRH Bass River Hospital |   |   |   |
| 2026-04-01T09:54:05Z | V2 | GEOFENCE\_EXIT | JPM Jamaica Pond Medical Center |   |   |   |
| 2026-04-01T10:01:57Z | V4 | GEOFENCE\_ENTER | ASI Assabet Imaging |   |   |   |
| 2026-04-01T10:03:25Z | V5 | GEOFENCE\_ENTER | PII Plum Island Imaging |   |   |   |
| 2026-04-01T10:10:14Z | V2 | GEOFENCE\_ENTER | NVC Neponset Valley Cardiology |   |   |   |
| 2026-04-01T10:12:14Z | V1 | GEOFENCE\_ENTER | CAH Cape Ann Heart &amp; Vascular |   |   |   |
| 2026-04-01T10:12:39Z | V3 | GEOFENCE\_ENTER | PHH Plymouth Bay Hospital |   |   |   |
| 2026-04-01T10:12:56Z | V4 | GEOFENCE\_EXIT | ASI Assabet Imaging |   |   |   |
| 2026-04-01T10:14:02Z | V5 | GEOFENCE\_EXIT | PII Plum Island Imaging |   |   |   |
| 2026-04-01T10:23:03Z | V2 | GEOFENCE\_EXIT | NVC Neponset Valley Cardiology |   |   |   |

… (1,754 more rows in the original file)
