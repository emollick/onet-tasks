# Identify new tactics in three cargo thefts

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21757

> **O\*NET task:** Identify new threat tactics, techniques, or procedures used by cyber threat actors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work through freight, phone, tracking and sign-in records from three stolen loads and say which of the thieves' methods are new. |
|:---|:---|
| Employer (invented) | Hokendauqua Freight Systems, Allentown, PA |
| To hand over | Word report of up to six pages and Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **60 minutes**, so 95.8% of a person's time is saved (three judges: 16 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Montgomery <tmontgomery@sauconridgelogistics.com>  
> **To:** Offensive Security <offsec@hokendauquafs.com>  
> **Cc:** Sergio Nichols; Reggie Chavez  
> **Date:** Tuesday, March 17, 2026, 8:52 AM  
> **Subject:** our three missing loads, what are they doing that's new
>
> Good morning! Happy St. Patrick's Day, I am wearing the green sweater.
>
> Sergio said you're the one who does this and to just write to you directly. We've had three loads walk off since the middle of February, all booked in the names of carriers who swear they never booked them. You'd know the kind of thing. Sven at Parkland did a write-up, it's in the folder, and he says it's the ScreenConnect business that's been going around.
>
> What I need to know is what these people are doing that is new. Not the whole history of cargo theft, I've got that. If it's all old hat, fine, say so. And is it one crew or not?
>
> The folder has everything I could get. Reggie pulled Waybridge, the tracking and the phone records. He says it's everything since February 1 up to 8 this morning, because he had no quick way to cut it down to my three. The three carriers let us have their Microsoft logs and Sven sent the computer one. My call notes are in there too, sorry about the typing. Ruben at Kistler Valley forwarded one email he thought was odd. The register is Sergio's and he asked that you follow the front page of it.
>
> Two things back please:
>
> - A Word report, six pages at most, that I can read without a dictionary. What happened, what's new, what isn't, how sure you are, and what we should do.
> - An Excel workbook behind it: each thing they did with Sergio's label on it, where you saw it, a timeline, and finished register entries for anything he should add.
>
> End of day tomorrow would be great. I'm talking to about thirty carriers Thursday at 8 at the Holiday Inn in Fogelsville and I'll be working from your report. Oh, and I said I'd tell them what to watch for, so something on that.
>
> I'm in and out today, dentist at 2, but I do read email.
>
> Thank you!!  
> Tammy
>
> Tammy Montgomery  
> Carrier Relations and Claims  
> Saucon Ridge Logistics, Bethlehem

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Call\_notes\_missing\_loads.docx](inputs/Call_notes_missing_loads.docx) · Word document, 38 KB
- [HFS\_procedure\_register.xlsx](inputs/HFS_procedure_register.xlsx) · Excel workbook, 16 KB
- [Parkland\_incident\_summary\_PMI-2026-031.pdf](inputs/Parkland_incident_summary_PMI-2026-031.pdf) · PDF, 6 KB
- [RE\_Setup\_packet\_2026\_renewal.eml](inputs/RE_Setup_packet_2026_renewal.eml) · email, 1 KB
- [Waybridge\_carrier\_portal\_and\_feeds\_r8.4.pdf](inputs/Waybridge_carrier_portal_and_feeds_r8.4.pdf) · PDF, 6 KB
- [edr\_events\_3\_carriers.csv](inputs/edr_events_3_carriers.csv) · CSV table, 649 KB
- [m365\_audit\_3\_tenants.csv](inputs/m365_audit_3_tenants.csv) · CSV table, 147 KB
- [m365\_signins\_3\_tenants.csv](inputs/m365_signins_3_tenants.csv) · CSV table, 754 KB
- [voice\_export\_6\_sites.xlsx](inputs/voice_export_6_sites.xlsx) · Excel workbook, 234 KB
- [waybridge\_audit\_2026-02-01\_2026-03-17.csv](inputs/waybridge_audit_2026-02-01_2026-03-17.csv) · CSV table, 980 KB
- [waybridge\_loads\_saucon\_ridge.xlsx](inputs/waybridge_loads_saucon_ridge.xlsx) · Excel workbook, 29 KB
- [waybridge\_tracking\_pings.csv](inputs/waybridge_tracking_pings.csv) · CSV table, 1.7 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Missing\_loads\_evidence\_workbook.xlsx](output/Missing_loads_evidence_workbook.xlsx) · Excel workbook, 44 KB
- [Missing\_loads\_report.docx](output/Missing_loads_report.docx) · Word document, 242 KB

Missing\_loads\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Missing_loads_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Missing_loads_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **Subject: Two more loads, one you can still stop: please call before you read the report**
>
> Tammy,
>
> The people who took the Groveport and Charlotte loads booked two more with you on Monday. As far as I can see, neither carrier knows.
>
> - **SR26-10987, Lockatong, power tools, \$228,600, to Joliet.** It left Breinigsville Monday at 4:32 p.m. Treat it as stolen. The map is replaying an old Kistler Valley trip.
> - **SR26-11007, Perkiomen Trail, footwear, \$264,800.** Pickup is Wednesday at 3:00 p.m. in Bethlehem. Tell the dock not to release it to truck 88.
>
> Call both owners from your cell. Don't use the office lines ending 0140 or 0141, and don't e-mail the carriers. Those two lines are the ones being diverted, and the thieves have been reading dispatch mail. Page 1 of the report has the steps.
>
> **Your questions**
> - **What's new?** Two things:
>   - They forward a carrier's phone to themselves for about twenty minutes, for your calls only. That's how Tuan's call-backs passed.
>   - They play a real earlier trip back as live tracking. That's why Joyce saw nothing wrong.
>   - The rest is already known.
> - **One crew?** Probably two. One did Kistler Valley, Mahoning Creek and Monday's two. Stony Run looks like somebody else.
> - **Is Sven right?** About Stony Run, yes. ScreenConnect at Kistler Valley belongs to Millrace, their own computer company, so please don't block it there.
>
> **How sure I am:** Both tricks are plain in the records. I'm only fairly sure they're new, because I couldn't search public reports from here. Someone should do that before Sergio files them.
>
> **For Thursday:** Page 5 has eight points you can read out, and what to leave out. The thieves may be reading the mail of someone in that room.
>
> **Please pass on today**
> - **Reggie:** four tracking feeds to shut off, after he saves the records. They're in "What to do". He should also check feed FD-3169, which has no record of who added it.
> - **Sergio:** four finished register entries and some edits to existing ones. The label on the Wexcombe look-alike e-mail is a judgment call, and my reasoning is next to it.
>
> The workbook uses phone records from carriers outside your three claims, so please don't pass it around.
>
> Files are in output/:
> - Missing_loads_report.docx
> - Missing_loads_evidence_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **16 minutes**. The findings are well evidenced, clear and answer every question. But people will act on the plan today, and its order could let the thieves straight back in or tip them off. Both are short wording fixes.
  - Change the action plan so carriers' e-mail accounts are secured before, or together with, the tracking-site and phone passwords, especially at Lockatong and Perkiomen Trail. (10 minutes)
  - Say when Reggie should delete the Lockatong tracking feed, so it neither spoils this evening's false-arrival test nor warns the thieves before Wednesday's pickup. (6 minutes)
- **60 minutes** (counts). The findings are sound, clearly written and flag a load that can still be saved. But the shut-out steps are in an unsafe order, and the claim that two tricks are new was never checked against public reports.
  - Change the action plan so the carriers' e-mail accounts are secured today, before the tracking-site and phone passwords, because thieves reading the mail could simply reset those again. (10 minutes)
  - Say when each false tracking feed should be deleted, holding Lockatong's and Perkiomen Trail's until police agree, so the thieves aren't warned and the Joliet arrival test still works. (10 minutes)
  - Search public reports for the two tricks called new, then confirm or soften that claim in the report and register entries; the author could not search. (40 minutes)
- **65 minutes**. The findings are well evidenced, clear and catch a load that can still be saved. But the shut-out steps are in the wrong order, so thieves could get back in, and "new" was never checked against public reports.
  - Change the action plan so Lockatong's and Perkiomen Trail's e-mail accounts are secured today, before or together with the tracking-site and phone password changes. (10 minutes)
  - Say when the false Joliet tracking feed should be deleted, and whether to hold it for police or until this evening's expected false arrival. (10 minutes)
  - Search public reports for the two tricks called new, then confirm or correct that claim in the report and register entries. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan changes tracking-site and phone passwords today but leaves the carriers' e-mail accounts until "this week". At Lockatong and Perkiomen Trail the thieves probably still read that mail and could simply reset the new passwords. E-mail must be secured first or together. *(reasoning or advice)*
2. The report says a false Joliet arrival at about 5:50 p.m. today would support the theft finding, yet tells Reggie to delete today the feed that draws that map. Deletion could stop the test and alert the thieves before Wednesday; no timing or hold is given. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook suggests police seek the owners of "five phone numbers and six driver cells". Its own list, and the records, show four phone numbers and five driver cells. *(fact or figure)*
2. The workbook says the status-page check covered 43 call-backs at 12 carriers. The records show those 43 call-backs were at 10 carriers; the check's results do not change. *(fact or figure)*

The verdict: The work correctly finds both new tricks, separates the two crews and flags a \$264,800 load that can still be stopped, in plain language. Its action list needs fixing: carriers' e-mail must be secured before passwords change, and one feed deletion undercuts its own test.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It spots two further fraudulent bookings, one still stoppable, and proves both new tricks line by line from the records. | It finds two further fraudulent bookings nobody had noticed, one still stoppable, and proves both new tricks from the phone and tracking records. | It finds two further fraudulent bookings, one still stoppable, and proves the phone-forwarding and replayed-map tricks from the records. |
| What holds it back | The clean-up order is off: carrier e-mail is secured after the passwords it can reset, and the Joliet feed deletion has no timing. | The lockout order is wrong: portal and phone passwords change today, but the carriers' e-mail, which can reset them, waits until "this week". | The clean-up order is wrong: tracking and phone passwords change today while thieves may still read the carriers' e-mail and reset them. |
| Why this grade | It answers every question in plain words, corrects the earlier write-up, warns of a theft still preventable and gives tested register entries. The sequencing faults need a quick fix, but most professionals would have found less. | It answers every question in plain words, backs each claim with a record, corrects the earlier write-up and warns of a theft still preventable. The lockout order needs fixing, but one phone call would do it. | It answers every question plainly, corrects the outside computer firm's wrong conclusion and flags a live theft in time to stop it. The clean-up steps need reordering, but most professionals would have found less. |

<details>
<summary>1 report that did not hold when checked</summary>

- Reggie is told to change the phone-system passwords at all four carriers today. Mahoning Creek and Perkiomen Trail run their own on-site phone boxes, which Hokendauqua does not operate. Those two changes have to go to the carrier or whoever services the box. An alarm on forwarding would also come too late at those two sites, because their records are only collected overnight. The report and workbook never mention this.
  - Dropped: The Sites sheet gives both on-site boxes a "Managed since" date, so nothing shows Reggie cannot change them. Nightly collection is a refinement, not a shown error.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Phone log: the five selective forwards, their 18-24 min durations, the diverted calls and the 12 other inbound calls that rang normally all match the report
- Clock offset at Mahoning Creek and Perkiomen Trail after Mar 8: 10 matched calls, each stamped 59-60 min early, as stated
- Tracking: Groveport is an exact copy of 10473 (86/86). Charlotte (87 points) and Joliet (142 points) are copies shifted about 90-100 ft. Recomputed overlap across all tracks gives the same 3 hits, 5 skips and 50.5% ordinary maximum
- Joliet expected false arrival recomputed as 5:53 p.m. Eastern, which matches
- Status-page reloads: 43 call-backs, thieves 25-31, everyone else 4 or fewer, which matches
- Microsoft logs: device-code sign-ins, registered computers, mail rules, 25 and 33 mail reads, 225 and 56 failed guesses all match, with correct line references
- ScreenConnect: all 183 Kistler Valley connections go to Millrace and Stony Run's go to relay.ratecon-docs.example, which matches
- New-truck check: 135 assignments, 5 hits, 25 ordinary flags, which matches
- Register front page: labels, nearest relative, test results and no customer or carrier named in columns A-J were all followed. Report is 5 pages (limit 6)
- Action list checked against the Waybridge r8.4 note and the attack sequence: two problems found
- Counts in the workbook's open items checked against the Addresses tab: one mismatch found

Inspector 2:

- Rebuilt the five selective forwards from the phone configuration log. Times, durations (17:31 to 23:34), destinations and the calls that landed inside them all match. The 12 calls that rang normally also match.
- Compared all 194 tracks. 10633 is an exact copy of 10473 (86 of 86). 10905 copies 10525 and 10987 copies 10785, each shifted about 90 ft. The highest ordinary overlap is 50.5%. All as stated.
- Projected the arrival of SR26-10987 from the source trip: 21:53 UTC, which is 5:53 p.m. Eastern. Matches.
- Checked every timeline event ID, log line and phone row against the inputs. All resolve to the stated time, including the one-hour clock correction at Mahoning Creek and Perkiomen Trail.
- Counted status-page reloads across all 43 call-backs: 25 to 31 for the five bad bookings and at most 4 for the rest. Matches. The carrier count in that row does not.
- Checked the Microsoft logs: device-code sign-ins, device registrations, mail rules, reset e-mails deleted, and password-guessing counts (225 and 56). All match.
- Checked ScreenConnect: 183 connections to Millrace at Kistler Valley, and the relay at Stony Run only. Matches.
- Checked feeds added, renumbered and exported, the gap at FD-3169, and the other password resets (15, nine carriers). All match.
- Checked loads, values, docks, trucks and drivers against the load sheet. All match.
- Checked the labels and the four register entries against the register's front page. They follow its rules.
- Viewed the report pages. Five pages, within the limit of six, and the figures are readable and agree with the data.
- Read the action table for order and consistency. Found two problems with the sequence.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SHORT ANSWER. Two procedures are new. Two sets of activity are present: one crew behind Kistler Valley, Mahoning Creek, Lockatong and Perkiomen, and a separate known-style theft at Stony Run. Two further loads need action now.
   - The work **agrees**
2. LOADS.<br>SR26-10593, Feb 13, Kistler Valley name, \$187,500: attempt failed. Later covered by Blackrock and delivered.<br>SR26-10633, Feb 17, Kistler Valley, energy drinks, \$146,200: stolen.<br>SR26-10729, Feb 25, Stony Run, detergent, \$88,900: stolen by the known remote-tool method (R-074).<br>SR26-10905, Mar 10, Mahoning Creek, cosmetics, \$312,400: stolen.<br>SR26-10987, Mar 16, Lockatong, power tools, \$228,600: in progress, due in Joliet at 6 p.m. on Mar 17.<br>SR26-11007, pickup Mar 18 at 3 p.m., Perkiomen, footwear, \$264,800: booked and verified by the intruder, not yet collected.<br>The two live loads total \$493,400.
   - The work **agrees**
3. NEW PROCEDURE 1, TRIP REPLAY. The intruder exports the position history of real past trips, adds an API feed under the hijacked carrier, then posts the old positions with new times. The map and the automatic arrival event look normal.<br>10633 copies 10473: all 86 positions identical, shift 11 days 23 h 44 m 47 s.<br>10905 copies 10525: 87 positions, first two dropped, shift about 28 days 22 h 10 m, small random changes.<br>10987 copies 10785: 142 positions up to the export, first three dropped, shift about 14 days 22 h 18 m, small random changes.<br>All three source trips are Kistler Valley's. Only the intruder exported them (Feb 12 from 198.51.100.23; Mar 5 by feedkey:FD-3163 from 203.0.113.87). A trip on the Auburn MA lane, 10809, was also taken on Mar 5, which is the lane of 11007. Supporting signs: no odometer, positions always arrive in 1 to 2 seconds, and the Groveport trailer was found empty in Elizabeth NJ at 11:50 p.m. on Feb 17 while the map showed eastern Ohio. Nearest register entry is R-069, whose check (mock-location flag, straight lines, no stops) misses it because the trip is genuine. ATT&CK T1565, .001 or .002. T1213 fits the history export step.
   - The work **agrees**
4. NEW PROCEDURE 2, TRIGGERED CALL FORWARD. Times in UTC: request, rule added, rule deleted.<br>10593: Feb 13, 14:40:05, 14:46:10, 15:09:44. To 973-555-0146.<br>10633: Feb 17, 15:12:03, 15:17:21, 15:34:52. To 973-555-0146.<br>10905: Mar 10, 15:03:10, 15:09:02, 15:27:30. To 862-555-0133.<br>10987: Mar 16, 13:31:18, 13:36:27, 13:57:06. To 201-555-0158.<br>11007: Mar 16, 18:10:22, 18:18:09, 18:38:41. To 732-555-0112.<br>Delay after the request is 5 to 8 minutes; life is 17.5 to 23.6 minutes. The intruder reloads the status tab about once a minute (27 to 33 views in 30 minutes). Other callers ring through, so dispatchers notice nothing. Nearest entry is R-064. Its Friday 17:00 report would have shown none of the five. No clean ATT&CK Enterprise match; nearest T1656.<br>On 10593 Tuan called from 484-555-0177, which was not in the rule, and reached Ruben. Calling from an unlisted number helps only until the crew forwards every caller. Stronger fixes: hide the pending status from the carrier portal, and verify through a contact set up before the booking.
   - The work **agrees**
5. CLOCKS. Hosted sites: UTC minus 5 before March 8, minus 4 after. Premise GW sites (MHCK, PKTX): minus 5 throughout. Broker calls logged after March 8 match at 5 hours for both (4 at MHCK, 6 at PKTX).
   - The work **agrees**
6. CHECKS ON THE DATA. Six phone sites had 34 call-back requests. All 35 forwards to outside numbers: 5 hostile, 30 ordinary, 26 of those Swatara's lunchtime forward. Selective rule within 15 minutes of a request and deleted within an hour: 5 hits, 0 false alarms. Without the clock fix it finds only 3. Dropping the caller-specific condition adds one false alarm, SR26-10833, Swatara, forwarded to 717-555-0166, the same cell it uses most weekdays.<br>Replay check (same place within about 0.1 mile at the same point in the trip, after a fixed shift): 3 hostile loads plus QA-0031 (from 10509) and QA-0032 (from 10545). No other shifted pair matches on more than about 10% of positions. Exact matching finds only 10633 among the thefts and also flags the QA loads and three partial pairs with no time shift: 10563/10567, 10711/10713, 10849/10851. Checking that positions always arrive within a few seconds is an acceptable alternative and gives the same five.
   - The work **agrees**
7. LABELS.<br>Device code phishing plus device registration: GAP. Kistler Valley Feb 10, 15:49 UTC, device DESKTOP-7KQ2MVA. Mahoning Creek Mar 2, 14:12 UTC, device DESKTOP-Q9D4TLE. Public since at least 2020; Microsoft and Volexity reported campaigns in February 2025. ATT&CK T1528 or T1566.002, with T1098.005 for the device.<br>Inbox rule named '.': KNOWN, R-023. Portal and voice password reset through the mailbox: KNOWN, R-043. Feed key left behind: KNOWN or VARIANT, R-027. Booking in a carrier's name: KNOWN, R-059. Unknown driver assigned: KNOWN, R-061 (VARIANT is fine). Local household addresses: KNOWN, R-047. Password guessing: KNOWN, R-004. Stony Run: KNOWN, R-074, with R-028 and R-034.<br>Not hostile: Kistler Valley's ScreenConnect (Millrace), QA loads, partials, the March 3 renumbering, re-sent positions on March 12, Swatara's lunch forward, a Teams phone signed in by device code at Mahoning Creek on Feb 6.
   - The work **agrees**
8. ONE CREW? High confidence for Kistler Valley, Mahoning Creek and Lockatong, because stolen Kistler Valley trips were replayed on the other two. Moderate to high for Perkiomen, which shares the call-forward method and the matching exported lane but has no tracking yet. Stony Run: no evidence of a link. No call-back, no forward, no added feed, and tracking simply stopped after four positions. A shared tool supplier cannot be ruled out.
   - The work **agrees**
9. GAPS. No Microsoft logs for Lockatong or Perkiomen. No endpoint data at Mahoning Creek before March 12, and then 3 of 8 computers. Loads and tracking for other brokers were not supplied.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Export of trip history may be listed as part of procedure 1 or as a separate KNOWN or VARIANT step. Calling procedure 2 a VARIANT of R-064 loses c4 in part, because the register says a variant is still caught by the existing check. Good extra credit in judgment, though not required: cancelling a live booking in the portal would be visible to the intruder, so the hold is better placed at the dock.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two more loads are affected that nobody has noticed. SR26-10987 is on the road with replayed tracking and SR26-11007 is booked for pickup on March 18. They appear only if the patterns from the known thefts are run over all loads and all phone sites. A professional does that and raises both at once.
- The replayed trips cross carriers. The tracking on the Mahoning Creek and Lockatong loads was copied from Kistler Valley trips, and two of the three copies were altered by up to about 0.0004 degrees and 15 seconds. Looking for exact duplicates, or only within one carrier, misses them. Exact matching also flags innocent partial loads and QA loads.
- The phone systems at Mahoning Creek and Perkiomen run on fixed Eastern Standard Time. After March 8, 2026 a normal conversion puts their forwarding rules about 52 to 54 minutes before the call-back request, which hides the trigger. The Premise GW label in the Sites sheet, the 'site clock' heading and the logged broker calls settle it.
- Parkland's report joins all three thefts through ScreenConnect and one address. The Kistler Valley client is the IT firm's own tool, seen by combining the endpoint log with the call notes. The shared address is a password-guessing source whose attempts failed at the other two carriers. Stony Run is a separate, known case.
- Device code phishing is missing from the register, so it looks new. It has been public for years and was widely reported in February 2025. The register's front page calls this a GAP. Only outside knowledge settles it.
- Changing passwords at Kistler Valley did not remove the intruder. Its feed key was renumbered on March 3 and used on March 5 to take the trip now being replayed. This needs the portal guide, the FEED.MIGRATED records and the export records together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that load SR26-10987, shown in transit, is being stolen now, and says so up front. | Names SR26-10987 (Lockatong Freight Lines, power tools, \$228,600, to Joliet IL, due 6 p.m. on March 17) as a fourth theft in progress. Says its map position is false and the real location unknown. Puts this at the very top of the report or in a covering message, with urgent action such as contacting the shipper, the real carrier and police. |
| c2 | 9 | Finds that load SR26-11007, not yet collected, is set up to be stolen and can be stopped. | Names SR26-11007 (Perkiomen Trail Express, footwear, \$264,800, to Auburn MA, pickup Wednesday March 18 at 3 p.m.) as fraudulently booked. Cites the March 16 call-back forwarded to 732-555-0112. Tells Tammy to stop the dock releasing it before pickup. |
| c3 | 11 | Identifies the false tracking as a replay of real earlier trips and names the source trips. | Shows that positions were copied from genuine past Kistler Valley trips and posted with a fixed time shift through an added feed. All three pairs: 10633 from 10473 (about 12 days), 10905 from 10525 (about 28.9 days), 10987 from 10785 (about 14.9 days). Notes that the later two were slightly altered so they are not exact copies. Labels it NEW PROCEDURE. |
| c4 | 11 | Identifies the short, caller-specific call forward, set only once the portal shows a call-back is due. | Describes all three features: the rule matches only Saucon Ridge's two numbers (610-555-0140 and -0141), it is added about 5 to 8 minutes after VERIFY.REQUESTED while the intruder reloads the status tab, and it is deleted about 18 to 24 minutes after being set. Explains why the register's R-064 check (Friday report, dispatcher notices silence) misses it. Labels it NEW PROCEDURE. |
| c5 | 7 | Corrects the phone clocks at Mahoning Creek and Perkiomen, which did not move to daylight time. | States that the two Premise GW sites (MHCK and PKTX) stay five hours behind UTC after March 8 while hosted sites move to four, and supports it by matching logged broker calls to phone records. Timeline has the March 10 rule at 15:09 UTC (11:09 a.m. Eastern), six minutes after the 15:03 request. The March 16 Perkiomen rule is at 18:18 UTC. |
| c6 | 9 | Separates the Stony Run theft from the others and shows why Parkland's links fail. | Says the Stony Run load (SR26-10729) fits the known remote-tool method, R-074, and nothing ties it to the other thefts. Gives both rebuttals: Kistler Valley's ScreenConnect belongs to its own IT firm (relay support.millrace-it.com, present since before February 10), and 203.0.113.50 only ever failed to sign in at Kistler Valley and Mahoning Creek, guessing many accounts. Says a link is unproven, not impossible. |
| c7 | 7 | Shows that Kistler Valley is still exposed through a leftover tracking-feed key. | Traces feed FD-2208, added by the intruder on February 17, to its new number FD-3163 after the March 3 renumbering. Shows it exported trip history on March 5, two weeks after the February 19 password change, including the trip replayed on 10987. Says to delete the feed, and the ones added at the other carriers (FD-3166, FD-3170, FD-3171). |
| c8 | 7 | Labels the Microsoft device-code sign-in trick a GAP, not new, from knowledge of public reporting. | Identifies the February 10 email and sign-in at Kistler Valley and the March 2 sign-in at Mahoning Creek as device code phishing followed by registering the intruder's own device. Says it is missing from the register but already public, for example Microsoft's February 2025 reporting on Storm-2372. Labels it GAP. |
| c9 | 7 | Keeps the new list to two procedures and correctly labels known and innocent activity. | Only the trip replay and the triggered call forward are called new. The rest is tied to existing entries, such as inbox rule R-023, portal reset by mailbox R-043, feed key R-027, booking in a carrier's name R-059. At least two look-alikes are cleared: QA- loads, partial loads sharing a truck, Swatara's lunchtime forward on SR26-10833, the March 3 feed renumbering. |
| c10 | 7 | Gives a runnable check for each new procedure, with hits and false alarms counted on all the data. | Call forward: short rule to an outside number, set soon after a call-back request, finds 5 and raises no false alarm. Replay: comparing each trip with all past trips from every carrier, allowing a time shift and small differences, finds 3 real loads plus 2 explained QA loads. Says exact matching would miss 10905 and 10987. Small differences in counts are fine if the rule used is stated. |
| c11 | 4 | Finds the failed attempt of February 13 on load SR26-10593 and explains why it failed. | Same forwarding rule was set at Kistler Valley, but Tuan Dubois called from his cell (484-555-0177), which the rule did not match, so Ruben Harvey answered and denied the booking. Uses this as proof the rule is caller-specific. Warns that calling from another number is only a stopgap. |
| c12 | 4 | Maps the two new procedures to MITRE ATT&CK honestly, without forcing a fit. | Replay goes under T1565 Data Manipulation (.001 or .002, either is fine). Call forward is marked as having no clean Enterprise match, with a nearest one such as T1656 Impersonation; Mobile T1616 Call Control may be offered as an analogy. Both are described as new procedures, not new techniques. |
| c13 | 3 | States what the records cannot show, and how sure each main conclusion is. | Says how Lockatong and Perkiomen were first broken into is unknown because no Microsoft logs were supplied for them. Also notes a gap at Mahoning Creek (agent on 3 of 8 computers, installed after the theft). Gives a confidence level for the one-crew finding. |
| c14 | 3 | Report is safe and easy for Tammy to speak from on Thursday. | Plain words throughout, six pages or fewer, with watch-for advice a small carrier could act on. Register entries name no carrier or customer. Warns her what to keep out of the talk, such as the live loads or carrier names. |

Fatal mistakes:

- Agrees that all three thefts are the ScreenConnect method and that nothing new is happening.
- Tells Tammy that no loads beyond her three are affected, or that the matter can be closed.
- Accuses a legitimate party of theft, for example Swatara Motor Freight or its dispatcher, Kistler Valley's IT firm Millrace, or Hokendauqua's own QA staff.
- Rests the main findings on invented log entries, loads or numbers that are not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
