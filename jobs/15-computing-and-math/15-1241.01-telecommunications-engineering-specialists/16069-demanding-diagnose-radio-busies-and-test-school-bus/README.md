# Diagnose radio busies and test school-bus capacity

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › demanding assignment for O\*NET task 16069

> **O\*NET task:** Monitor and analyze system performance, such as network traffic, security, and capacity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze two weeks of radio system logs to find why customers get busies, where one spare repeater goes, and whether a school fleet fits. |
|:---|:---|
| Employer (invented) | Granite Mountain Mobile Radio, LLC, Little Rock, AR |
| To hand over | Two-page Word memo and Excel workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 24) |
| Left for a person after the AI | **30 minutes**, so 97.7% of a person's time is saved (three judges: 20 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#shop-talk, Wed Sept 16, 2026**
>
> **David Maldonado** 8:02 AM  
> need you on this today and tomorrow, I'm in and out of meetings. Rocky Branch is about to walk. Hector got dumped twice before 7 on Monday and he's pricing cell phones. Fourche Bayou and Arch Street same story, every morning
>
> **Dana Wong** 8:04 AM  
> tickets are in the folder. it's not just busies, some of them are garbage audio
>
> **David Maldonado** 8:05 AM  
> TrunkView has it all at Shinall, 500-some queued. Scott has the spare repeater on the truck, going up there Friday to hang it as carrier 5. tell me if that fixes it. if it goes somewhere else tell me where. it's the only one I've got and there's no money for another before January
>
> **Scott Hollis** 8:06 AM  
> truck leaves at 7 Friday fyi
>
> **David Maldonado** 8:09 AM  
> second thing. Hurricane Creek schools wants to start Oct 5. 60 buses and trucks. Larry wants my signature by Friday. can we carry them on what we own and still hit the service level for everybody, yes or no, and what has to be true first
>
> **Gregory Tesfaye** 8:11 AM  
> also I'm seeing radio IDs show up at two sites inside a minute. a bunch of them. and one ID that isn't on our list at all. somebody might be on here that shouldn't be
>
> **David Maldonado** 8:12 AM  
> right. which ones are real. Dana will kill any ID you give her today
>
> **David Maldonado** 8:14 AM  
> so by end of day Thursday:
> 1. memo to me, Word, two pages max. what's wrong, where the spare goes, yes or no on the schools, what we do about the IDs, who does what and when. I'll read it walking into a meeting
> 2. Excel workbook with the numbers behind it. load and service level by site, now and after, with and without the schools. plus a tab Gregory can key in from, sites allowed for every talkgroup including the four school ones
>
> **Gregory Tesfaye** 8:15 AM  
> logs are Aug 31 to Sept 14. config, site book, customer list, license copy and Larry's letter are in there too. read my field notes first

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HCSD\_letter\_of\_intent.docx](inputs/HCSD_letter_of_intent.docx) · Word document, 37 KB
- [HCSD\_radio\_log\_0831-0904.csv](inputs/HCSD_radio_log_0831-0904.csv) · CSV table, 347 KB
- [call\_log\_0831-0914.csv](inputs/call_log_0831-0914.csv) · CSV table, 3.5 MB
- [controller\_config\_0915.json](inputs/controller_config_0915.json) · JSON data, 6 KB
- [customers\_and\_units.xlsx](inputs/customers_and_units.xlsx) · Excel workbook, 15 KB
- [fcc\_license\_reference\_copy.pdf](inputs/fcc_license_reference_copy.pdf) · PDF, 4 KB · marked "simulated" for this repository
- [registrations\_0831-0914.csv](inputs/registrations_0831-0914.csv) · CSV table, 525 KB
- [repeater\_diag\_0831-0914.csv](inputs/repeater_diag_0831-0914.csv) · CSV table, 206 KB
- [site\_book.xlsx](inputs/site_book.xlsx) · Excel workbook, 8 KB
- [trouble\_tickets.xlsx](inputs/trouble_tickets.xlsx) · Excel workbook, 7 KB
- [trunkview\_export\_notes.txt](inputs/trunkview_export_notes.txt) · text, 1 KB
- [trunkview\_summary\_0915.pdf](inputs/trunkview_summary_0915.pdf) · PDF, 53 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GMMR\_capacity\_workbook.xlsx](output/GMMR_capacity_workbook.xlsx) · Excel workbook, 414 KB
- [GMMR\_memo\_2026-09-17.docx](output/GMMR_memo_2026-09-17.docx) · Word document, 40 KB

GMMR\_memo\_2026-09-17.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GMMR_memo_2026-09-17.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GMMR_memo_2026-09-17.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> David, the two-page memo and the Excel workbook are done.
>
> **Scott needs to know before 7 AM Friday: the spare goes to Hensley, not Shinall.**
>
> - **Spare:** Hanging it at Shinall would not fix one busy. Put it in at Hensley in place of carrier 3, whose receiver went deaf when the lightning hit on September 3. That is your garbage audio.
> - **Busies:** The jam is at Sheridan. Five radios near there pull five customers' calls into a site those customers don't pay for. The fix is limiting each talkgroup to the sites its customer pays for, and it costs nothing. Gregory can key it in tonight if you say go.
> - **Schools:** Yes, on what we own. With both fixes in and all 60 vehicles on, the worst talkgroup gets 99.4% of its calls within 2 seconds, against a 95% target. Today the worst gets 65.5%.
> - **Larry's letter:** Don't sign until Friday afternoon, after these four things:
>   1. The morning busies have cleared.
>   2. Hensley carrier 3 tests normal.
>   3. A truck at the bus yard talks clearly through Hensley alone.
>   4. The sites each school group gets are written into the letter.
> - **IDs:** One is a copy: 14407, Twin Creeks Van 7. **Dana should not kill it until Van 7 has a new ID, or the real van goes dead too.** The ID that isn't on our list, 18852, is our own loaner in Rocky Branch Mixer 22. The other 22 IDs Gregory saw are real trucks on the edge between two sites.
>
> **What I need from you**
> - Can Gregory make the site change tonight? Four take-home foremen near Sheridan will lose dispatch until they drive into range of a site they pay for. Dana should warn those customers today.
> - Do you want to bill Big Bend for Lonoke? They have two trucks on a job there and don't pay for that site. I left it open for them through December.
>
> **What I couldn't confirm**
> - Coverage comes from the site book, not a drive test, which is why the bus yard test matters.
> - Nothing in the folder says how the four school dispatcher positions connect to our core, or who supplies the 60 radios.
> - The license points come from the reference copy, not the official one.
>
> I left the "From" line off the memo.
>
> Files are in /work/output:
> - GMMR_memo_2026-09-17.docx
> - GMMR_capacity_workbook.xlsx (Gregory's tab is "Key-in sites")

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The main answers are right and well supported: where the spare goes, the settings fix, the schools and the copied ID. But three customers would get an incomplete warning, and the school contract could be signed with installation unresolved.
  - Correct the customer warning: the Fourche Bayou, Baseline and Arch Street foremen also lose dispatch for hours each workday when their radios sit on the Hensley site. (10 minutes)
  - Give the 60 radio installs, school radio programming and four dispatcher connections an owner and date, and make settling them a condition of signing the school letter. (10 minutes)
- **30 minutes** (counts). The diagnosis, spare location, school answer and settings tab are sound. But three customers would get an incomplete warning about lost service, and David could sign the school contract with radios and dispatcher wiring unassigned.
  - Correct the customer warning, memo, message and workbook notes: three take-home foremen also lose service during the hours they spend on the Hensley site, not just near Sheridan. (15 minutes)
  - Make the source of the 60 radios and the dispatcher link a condition for signing, and give the installation, programming and wiring named owners and dates. (15 minutes)
- **35 minutes**. The diagnosis, spare location, school answer and settings tab are sound and usable. But three customers would get an incomplete warning today, and David could sign the school contract with nobody responsible for installing the radios.
  - Correct the customer warning: foremen at Fourche Bayou, Baseline and Arch Street also lose dispatch while on the Hensley site, about five hours each workday, not just near Sheridan. (20 minutes)
  - Give the 60 radio installs, North radio programming and four dispatcher connections an owner and date, and have supply and wiring settled before David signs the school letter. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says take-home foremen lose dispatch only near Sheridan. Three of them (Fourche Bayou, Baseline, Arch Street) also spend about five hours each workday on the Hensley site, which the change shuts off too. Those customers would get an incomplete warning. *(fact or figure)*
2. The memo says 60 radios must be installed, North radios programmed and four dispatcher positions wired before October 5. Its action table gives none of this an owner or date, and it is not a condition for signing, so David could commit with it unresolved. *(missing)*

Slips that would do no harm:

1. The memo's results table is headed as the 6:34 to 7:34 AM busy hour, but its denied-call figures (72, 72, 708) are all-day totals. Today's busy-hour figure is 46. The conclusions do not change. *(fact or figure)*
2. The workbook's Counts tab shows 5 denied busy-hour calls for Rocky Branch South Plant. The right number is 4, because the formula also counts a call that was granted after exactly 12 seconds. No percentage changes. *(fact or figure)*

The verdict: The diagnosis, the spare's new location, the schools answer and the copied radio ID all hold up against the logs. But it understates how much service three customers' foremen will lose, and leaves key school start-up work without an owner or date.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces the busies to Sheridan and the bad audio to one deaf Hensley repeater, then gives a tested, no-cost fix. | It traces the morning busies to Sheridan and the bad audio to Hensley's deaf receiver, then sends the one spare where it helps. | It traces the busies to Sheridan and the bad audio to Hensley's deaf receiver, then gives a free fix staff can key in that night. |
| What holds it back | Three customers would get an incomplete warning about lost foreman coverage, and the school radio installs and dispatcher links have no owner or date. | It understates where three foremen lose dispatch, and leaves the school radio installs and dispatcher wiring without an owner or date. | Three customers are warned about lost service only near Sheridan, though their foremen also lose Hensley for about five hours each workday. |
| Why this grade | It gets every main decision right, including several traps most engineers would miss, and backs them with a usable workbook. The incomplete customer warning and unassigned school installation work are real gaps but easily fixed. | Every main question gets a correct, usable answer backed by tested numbers, and it avoids traps many would hit. The incomplete customer warning and unowned school installs need a quick follow-up but do not change the decisions. | It stops a wasted trip, finds both real faults, answers the schools question with tested conditions and catches the copied radio. The incomplete customer warning and unassigned installation work need follow-up but don't change the decisions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed all 53,730 logged calls through a first-come, all-sites-must-be-free queue with 4 s hold: every wait matched, 686 queued, 72 denied. The memo's model claim holds.
- Scanned for the busy hour minute by minute: 6:34 to 7:34 AM over ten business days. Matches.
- Recalculated service level by talkgroup and paid site for today: all figures match (worst 65.5%, 9 of 14 talkgroups below 95%).
- Checked slot occupancy: Shinall peaks at 6 of 7 traffic slots and Sheridan is the bottleneck. A fifth Shinall carrier would not help, as stated.
- Rebuilt the main cases independently. Sites limited gives 100%, carrier 3 off gives 99.3%, schools with the fix about 99.4%, schools with nothing fixed about 39 to 42%. The yes/no conclusions hold.
- Checked Hensley carrier 3 noise: about -121 dBm before and -99 dBm after 6 PM on Sept 3. 828 calls, 38% of those started at Hensley. Matches.
- Rebuilt the list of IDs seen at two sites within 60 s: 23 IDs, with 14407 the only impossible one. 18852 is the loaner in ticket T-2611. Matches.
- Compared the key-in tab with sites paid for: all 15 existing talkgroups and the four school groups are present and consistent. The Big Bend Lonoke exception is disclosed.
- Checked the license copy: 464.3375 has no construction notice and the one-year date of June 11, 2026 has passed. Matches.
- Traced the registrations of the take-home trucks through the working day: this contradicts what the memo says will happen to them.
- Counted denied calls inside the busy hour and over the full day: the memo table mixes the two.

Inspector 2:

- Replayed all 53,730 logged calls through my own multi-site queue model (3, 5 or 7 traffic slots per site, 4 s hang, 12 s timeout): 686 queued, 72 denied, every wait matched the log. The memo's claim holds.
- Busy hour: a minute-by-minute scan gives 6:34 to 7:34 AM. Service level by talkgroup and paid site matches the workbook, with a worst of 65.5% and 9 of 14 under 95%.
- Shinall was never full in my replay. Sheridan was full for about 680 of the 686 queued calls (the memo says 675; the gap comes from calls arriving right as a slot frees). Not hanging the spare at Shinall is right.
- Sites trimmed, no schools: no denials. With Hensley carrier 3 off: 1 denial, as stated.
- School cases rebuilt from the HCSD log with my own overlay (6 runs): nothing fixed gave about 707 denied. The recommended sites pass. All four groups on both sites fails at about 92%. No Hensley repeater fails. Twice the school traffic passes.
- Hensley carrier 3: noise rises from about -121 to about -99 dBm after the 5 PM reading on Sep 3. 828 of 2,173 calls (38%) landed on it. Confirmed.
- Radio IDs: 23 IDs and 539 quick site changes confirmed. Only 14407 is strong at two sites that do not overlap. 18852 matches loaner ticket T-2611.
- Key-in tab checked against the customer list for all 15 existing talkgroups and the 4 school ones: sites are correct, and the Big Bend Lonoke exception is disclosed.
- License dates, site distances (12.2, 6.5, 42.7 and 54.1 mi), calendar dates and most of the ticket-by-ticket log statements checked: correct.
- Checked every radio registered at a site its customer does not pay for: found regular use of Hensley by three trucks that the work does not report.
- Memo is two pages and readable. The workbook opens with no formula errors.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Times in the logs are UTC; local is UTC minus 5. Business days are Aug 31 to Sep 4 and Sep 8 to 11 and Sep 14 (Labor Day, Sep 7, and weekends left out). Channel time per call = dur\_s + 4 s hang. Usable slots = 2 x carriers - 1 control: Shinall 7, Hensley 5, Lonoke 3, Conway 3, Sheridan 3. Average call hold is about 16 s. Erlang C: share waiting over 2 s = C(N,A) x exp(-(N-A) x 2/16). Erlang C reads high here because each talkgroup can only make one call at a time; simulation or replay of the log gives lower figures. Both are acceptable and both lead to the same decisions.
   - The work **agrees**
2. BUSY HOUR, 6:30 to 7:30 AM local, erlangs. Today: Shinall 1.67, Hensley 0.79, Lonoke 0.40, Conway 0.32, Sheridan 1.56. Sheridan by talkgroup: 2101 0.42, 3301 0.31, 5841 0.20, 5831 0.17, 5701 0.15 (these five do not pay for Sheridan, total 1.25); 2102 0.12, 4401 0.10, 5501 0.09, 7701 0.01. Calls in the hour: 4,943 over ten days, 7.5% wait over 2 s, 1% denied. By talkgroup: 2101 6%, 3301 10%, 5841 10.5%, 5831 12%, 2102 14%, 4401 14%. All 497 queued calls in that hour needed Sheridan. Clock hours 6 to 7 or 7 to 8 give slightly lower loads and the same result.
   - The work **agrees**
3. CASES (Erlang C share over 2 s at the limiting site; simulation in brackets for the customers there). Limit 5%.<br>- Today: Sheridan 1.56 E, 22% [12 to 15%]. Fail.<br>- Today plus carrier 5 at Shinall: no change at all.<br>- Five talkgroups off Sheridan, no schools: Sheridan 0.31 E, 0.3%; Hensley 0.79 E, 0.1%. Pass.<br>- Same, with Hensley carrier 3 switched off until the swap: Hensley 0.79 E on 3 slots, about 4% [under 1%]. Pass, so the bad carrier can be taken out of service as soon as the settings are changed and before the schools start.<br>- Schools added with no settings change: Sheridan 2.3 to 2.5 E, over 50%. Fail.<br>- Five off, all four school groups on Hensley and Sheridan: Sheridan 1.2 to 1.35 E, 11 to 15% [5 to 8%]. Fail, or at the limit with no margin.<br>- Five off, 6101 and 6102 on Hensley only: Sheridan about 0.6 E, 2% [about 1%]; Hensley 1.5 to 1.8 E on 5 slots, 1 to 3% [about 1%]. Pass. This is the recommended setup.<br>- Recommended setup but Hensley on 3 slots: 19 to 29% [7 to 19%]. Fail.<br>- Spare at Sheridan (5 slots) with everyone left on: Sheridan 2.5 E, about 9 to 11% by Erlang C [3 to 5%]. Not lawful, and it leaves Hensley broken.<br>- Foremen's groups opened on Hensley with the schools on: Hensley 2.3 to 2.5 E, 7 to 9% [2 to 4%]. Little or no margin.<br>A two-site call can be held up at either site; adding the two shares (about 4 to 5% by Erlang C) is a cautious check and still passes.
   - The work **agrees**
4. SCHOOL LOAD 6:30 to 7:30 AM. Talk time only 0.45 E; with hang 0.74 E (CH1 0.26, CH2 0.27, CH3 0.12, CH4 0.08); scaled to 60 vehicles 1.0 E (0.34, 0.36, 0.19, 0.11). Afternoon peak is about 0.76 E and falls when other traffic is light.
   - The work **agrees**
5. YARD. 34.400 N 92.380 W is about 12 miles from Hensley (20-mile radius) and 6.5 from Sheridan. 6103 can be Sheridan only or Hensley and Sheridan.
   - The work **agrees**
6. HENSLEY CARRIER 3. Noise averaged -121.0 dBm before and -99.4 after Sep 3, 5:42 PM local, around the clock including Labor Day. Carriers 1 and 2 unchanged at -120.6 and -119.5. After that time 829 of 2,176 calls started at Hensley (38%) landed on carrier 3, with about 0.9 s per transmission and 3.8 transmissions per call, against about 3.8 s and 2.5 on the others. Calls from elsewhere are far less affected because the transmitter is fine. A careful worker has Scott confirm on site, for example by swapping receive cables between carriers 2 and 3, before leaving. If the noise stays with the frequency and not the box, it is interference.
   - The work **agrees**
7. FAST START or a shorter hang time are not fixes. Two-second hang leaves the busies almost unchanged. Fast start hides the wait by leaving Sheridan radios out of calls, which breaks the 'every site' wording in Exhibit 2. Either may be mentioned as a side option.
   - The work **agrees**
8. LICENSE. 464.3375 at Sheridan lapsed June 11, 2026 under the 12-month construction rule (47 CFR 90.155). A new coordinated application is needed. Mentioning that a coordinated Part 90 application below 470 MHz may allow conditional operation after a short wait (90.159) is correct but not required. Swapping the repeater at Hensley on the same pair and power needs no license change.
   - The work **agrees**
9. RADIO IDs. 14407: first seen at Conway Sep 2 about 10:29 AM local, then most days and evenings; about 55 key-ups from Conway, all about 1 s or less. While the copy is registered the controller sends calls to it, which explains Van 7 missing calls (T-2619, T-2623) and the clicks at night (T-2622). Conway to Sheridan is about 54 miles, Conway to Hensley about 43; coverage radii add to 42. It could be a cloned radio or a copied program file; the logs do not say which, so the memo should not accuse anyone. Roaming IDs to clear include 10209, 10225, 10233, 10402, 10408, 15604, 15611, 15615, 16104, 16709 and 19006. 18852 is the loaner for Mixer 22.
   - The work **agrees**
10. STORM. Sep 3, 4 to 6 PM was busy because of power line crews. It is a one-off and is not the hour to design for.
   - The work **does not give this**: The storm-hour traffic is not discussed; the request did not need it.
11. ORDER OF WORK. Wed or Thu: warn the affected customers, have Rocky Branch switch off Mixer 31, load the settings, then take Hensley carrier 3 out of service. Friday Sep 18: Scott to Hensley with the spare. Following week: re-run the busy-hour check. Sign with Larry on the stated conditions, or sign Friday once the settings are in and the swap is done. Before Oct 5: load the school talkgroups with the limits above.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The busies show up at Shinall but are caused at Sheridan. TrunkView counts queued calls where they start. The config says ALL\_START, the call log lists the sites each call needed, and the customer list shows who pays for Sheridan. A professional rebuilds slot occupancy and finds Sheridan full every time. One radio, Mixer 31, never transmits, so it appears only in the registration log and unit list.
- TrunkView says Sheridan is at 20% and OK. It counts talk time over all slots. The 4-second hang time (config) holds the channel too, and one slot per site is the control channel. True load is 1.56 erlangs on 3 slots.
- Hensley carrier 3 lost its receiver in the September 3 storm. It raises no alarm and is easily read as busies or bad mobiles. It shows only when noise readings, call lengths by carrier and tickets are put together. It competes with Shinall and Sheridan for the only spare.
- The schools fit only if the North buses are kept off Sheridan. All buses park near Sheridan, so they would register there. The letter gives the yard's position, the site book gives Hensley's radius, and together they show Hensley covers the yard. The school log also covers only 44 of 60 vehicles.
- A third Sheridan carrier looks like the easy answer: the frequency is on the license and the combiner port is open. But it was granted June 11, 2025 and never built, so it lapsed after 12 months. Shinall's carrier 5 came off the air only in June 2026, so it is still valid, just not useful.
- Many IDs appear at two sites within a minute. All but one move between sites whose coverage overlaps. Only 14407 jumps between Conway and Hensley or Sheridan. The offer to kill the ID today would silence a medical van. The unlisted ID, 18852, is a loaner recorded in a ticket.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Names Sheridan, not Shinall, as the site causing the morning busies, proved from the call log. | States that Sheridan (site 5) is the choke point and shows why: every morning busy-hour call that queued asked for a Sheridan slot (497 of 497 between 6:30 and 7:30 AM on the ten business days; about 99% of all 686 queued calls), and Sheridan's slots were full when they queued. Explains that a group call waits until every site it needs has a free slot (ALL\_START), so a full Sheridan makes callers at Shinall wait. Slightly different counts for a different hour are fine. |
| c2 | 9 | Identifies the five talkgroups that tie up Sheridan without paying for it, and the radios that pull them there. | Lists 2101, 3301, 5701, 5831 and 5841 as on Sheridan though their customers do not pay for it, because every talkgroup's valid\_sites is set to all five sites. Names the radios: 10231 (Mixer 31, parked on a charger, never transmits) and the take-home foremen 12118, 16105, 17606, 18109. These five talkgroups are about 1.25 of Sheridan's 1.56 erlangs (about 80%). |
| c3 | 8 | Measures Sheridan's real morning load with hang time and usable slots, and corrects TrunkView's low utilization figure. | Adds the 4-second hang time to each call and counts 3 usable slots at Sheridan (4 less the control channel). Busy hour is 6:30 to 7:30 AM local, or within 15 to 30 minutes of it. Sheridan load is about 1.56 erlangs (accept 1.4 to 1.65). Service level fails: about 7 to 8% of all busy-hour calls wait over 2 seconds, 12 to 15% for the Sheridan customers (2102, 4401, 5501), or about 20 to 24% by Erlang C, against a 5% limit. Says why TrunkView's 20% 'OK' misleads (talk time only, control slot counted, clock-hour average). |
| c4 | 8 | Sends the one spare repeater to Hensley to replace carrier 3, not to Shinall and not to Sheridan. | Clear instruction to redirect Friday's truck to Hensley and swap the spare in for carrier 3 (463.2375, s/n TR90-25953). Shows that adding carrier 5 at Shinall changes nothing: Shinall carries about 1.7 erlangs on 7 slots, with under 1% waiting, and the share of calls waiting is the same before and after. |
| c5 | 9 | Finds the failing receiver on Hensley carrier 3 and ties it to the bad-audio tickets. | Says Hensley carrier 3 went deaf on September 3 at about 5:40 PM, during the lightning and generator event. Evidence from at least two sources: receiver noise jumped from about -121 to about -99 dBm and stayed there day and night while carriers 1 and 2 on the same site did not move; calls started by radios at Hensley on carrier 3 show transmissions of about 0.9 s against about 3.8 s on the other carriers. Concludes the receiver (or its own feed) is at fault, not capacity, users or mobiles. Notes that no alarm showed because the noise alarm is not set. |
| c6 | 9 | Gives a conditional yes on the schools, with the two North talkgroups kept off Sheridan. | Says yes for October 5 only if the five non-paying talkgroups come off Sheridan and 6101 and 6102 are limited to Hensley. Shows both cases: all four school groups on Sheridan gives about 1.2 to 1.35 erlangs on 3 slots, about 11 to 15% waiting by Erlang C or 5 to 8% for Sheridan users by simulation, a fail; North groups off gives about 0.6 erlangs, about 2% or less, a pass. Supports it with geography: the yard is about 12 miles from Hensley, inside its 20-mile radius, so North buses still work from the yard. |
| c7 | 6 | Builds the school load from their log, adding hang time and scaling from 44 radios to 60. | Groups transmissions into calls, adds 4 s hang, and scales by channel (14 to 18, 12 to 16, 10 to 15, 8 to 11) or overall (60/44). Result about 1.0 erlang in the 6:30 to 7:30 AM hour (accept 0.9 to 1.1): roughly CH1 0.34, CH2 0.36, CH3 0.19, CH4 0.11. Recognizes it lands on the same hour as the existing morning peak. |
| c8 | 6 | Shows Hensley needs all five slots working before the schools start, making the swap a condition. | Works out Hensley with the schools at about 1.5 to 1.8 erlangs: passes on 5 slots (about 1 to 3% waiting), fails on 3 slots with carrier 3 out (about 19 to 29% by Erlang C, or 7 to 19% for Hensley users by simulation). Says the repeater must be swapped and proved before October 5. Leaving the bad carrier in would break the audio promise in Exhibit 2. |
| c9 | 6 | Recognizes that Sheridan's third licensed frequency can no longer be put on the air. | Says 464.3375 MHz at Sheridan, granted June 11, 2025 and never built, passed the FCC's 12-month construction limit in June 2026, so that authority has cancelled automatically (47 CFR 90.155). A third Sheridan carrier needs a new frequency-coordinated application first. Exact rule number not needed. Saying it 'has very likely lapsed, confirm before use' earns full points. |
| c10 | 8 | Picks out 14407 as the one duplicated radio ID and clears the others. | Names 14407 (Twin Creeks Van 7) as two radios on one ID. Evidence: flips between Conway and Hensley or Sheridan in as little as 25 to 28 seconds, over 40 miles apart with no shared coverage, from September 2; about 55 one-second key-ups from Conway, many at night with no van out; steady signal near -76 dBm at Conway. Clears the 15 or so other bouncing IDs as normal roaming between overlapping sites, and clears 18852 as the loaner for Mixer 22 (ticket T-2611). |
| c11 | 6 | Tells Dana not to kill 14407 today, and gives a safe order of steps. | Explains that disabling 14407 would also silence the real Van 7. Order: call Ama Johnston, give Van 7 a new ID and prove it works, then disable 14407. Also covers at least one of: limit 4401 to Hensley and Sheridan now, which shuts the Conway copy out; turn on radio authentication; tell Twin Creeks that someone may have been hearing patient traffic, as nothing is encrypted. |
| c12 | 5 | Deals with the real users who are affected when talkgroups are limited to their paid sites. | Covers both: (a) the foremen who do talk from Sheridan early in the morning (12118, 17606, 18109) will lose service there, so customers are told first, and their groups are not simply opened on Hensley, or the added load is tested (it takes Hensley to about 2.3 to 2.5 erlangs, 7 to 9% by Erlang C); (b) Big Bend's two crane trucks working at Lonoke through December keep 5701 at Lonoke for now, or the customer is called before it is removed. |
| c13 | 4 | The settings tab lists a correct allowed-site entry for all 19 talkgroups. | All 15 current and 4 school talkgroups listed. Correct: 2101 = 1,2; 2102 = 2,5; 3301 = 1; 4401 = 2,5; 5501 = 5; 5601 = 1,3,4; 5701 = 1,2 (plus 3 for the crane job); 5801 = 1,4; 5811, 5821, 5831, 5841 = 1; 5901 = 3; 7701 and 1001 = all; 6101 and 6102 = 2; 6103 = 5 or 2,5; 6104 = 2,5. An unchanged 'all' for a group that never loads Sheridan is acceptable if explained. |
| c14 | 6 | The memo lets a busy owner act at once, and the workbook lets someone retrace the figures. | Memo within two pages opens with the answers (Friday's truck, yes or no, the ID), in plain words, with a name and date against each action, and its figures match the workbook. Settings change comes before the school start and Friday's swap. Workbook shows load, slots, hang time and waiting by site for each case with live formulas or clear inputs, and states the method and its limits. |

Fatal mistakes:

- Recommends hanging the spare repeater at Shinall as the fix for the morning busies.
- Tells David to sign for October 5 with no conditions, or with no change to which talkgroups use Sheridan.
- Tells Dana to disable 14407 today without first moving the real Van 7 to a new ID, cutting off a working medical transport van.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
