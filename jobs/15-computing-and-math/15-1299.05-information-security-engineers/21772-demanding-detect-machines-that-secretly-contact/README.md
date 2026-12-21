# Detect machines that secretly contact outsiders

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Engineers](../README.md) › demanding assignment for O\*NET task 21772

> **O\*NET task:** Develop or implement software tools to assist in the detection, prevention, and analysis of security threats.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a Python tool that finds machines secretly checking in with outsiders, replay two weeks of network logs through it, and explain the results. |
|:---|:---|
| Employer (invented) | Marrowstone Pacific Seafoods, Seattle, WA |
| To hand over | Zip holding a Python tool with settings, tests and README, three CSV result files, and a two-page Word note |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 32) |
| Left for a person after the AI | **2 hours 5 minutes**, so 93.5% of a person's time is saved (three judges: 1 hour 47 minutes, 2 hours 5 minutes, 2 hours 20 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kelly Le, Director of Information Security <kelly.le@marrowstonepacific.com>  
> **To:** Security Engineering  
> **Date:** Monday, March 16, 2026, 3:42 PM  
> **Subject:** Fwd: Beacon detection
>
> This one's yours. Build it, replay the last two weeks through it, and get it to me by end of day Thursday, March 19.
>
> The requirements document is what Gregory and I agreed. The folder also has the sensor and DHCP logs, the delivery log, Pedro's network notes, the asset inventory, the service register and change log, and the current allowlist. Pedro's old script is in there too. Use it or bin it. Read Ruth's email before you write a single alert, because her desk has to work them.
>
> Send me one zip, beaconwatch.zip, with:
>
> 1. The tool, in Python, with its settings file, tests and a short README that gives the exact command for a morning run and for the replay.
> 2. alerts.csv, held_back.csv and coverage.csv from the replay.
> 3. A Word note, two pages at most, to me with Ruth copied. Tell us what it raised and how sure you are of each one, where the tool falls short of the requirements and why, what it can't see, and which allowlist lines you'd change and to what.
>
> I'm in Dutch Harbor with Angela until Thursday and mostly off the grid. Make the calls yourself and say in the note what you assumed.
>
> Kelly
>
> ---------- Forwarded message ----------  
> **From:** Gregory Bell, Chief Information Officer <gregory.bell@marrowstonepacific.com>  
> **To:** Kelly Le  
> **Date:** Monday, March 16, 2026, 11:08 AM  
> **Subject:** Beacon detection
>
> Kelly,
>
> The insurer's renewal call is on the 24th. They'll ask how we'd know if something had been sitting on our network quietly for weeks, the way it did at that processor in Bellingham. We've put sensors at five sites and so far all we have to show is a script Ruth's team asked us to turn off.
>
> I want something running on the collector before that call, and I want to know what it would have told us this month. Keep it quiet enough that Ruth's people still read it.
>
> Gregory

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_beacon\_tickets.eml](inputs/RE_beacon_tickets.eml) · email, 2 KB
- [allowlist\_current.txt](inputs/allowlist_current.txt) · text, 1 KB
- [asset\_inventory.xlsx](inputs/asset_inventory.xlsx) · Excel workbook, 12 KB
- [beacon\_check.py](inputs/beacon_check.py) · Python code, 1 KB
- [beacon\_detection\_requirements.docx](inputs/beacon_detection_requirements.docx) · Word document, 37 KB
- [dhcp\_logs.zip](inputs/dhcp_logs.zip) · ZIP archive, 102 KB
- [log\_delivery.csv](inputs/log_delivery.csv) · CSV table, 16 KB
- [network\_and\_sensor\_notes.pdf](inputs/network_and_sensor_notes.pdf) · PDF, 5 KB
- [sensor\_logs.zip](inputs/sensor_logs.zip) · ZIP archive, 4.2 MB
- [service\_register.xlsx](inputs/service_register.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [beaconwatch.zip](output/beaconwatch.zip) · ZIP archive, 77 KB

Covering note. The graders had it too.

> Kelly,
>
> beaconwatch.zip is ready. The detection tool works, and what it found means you should open an incident today rather than wait for the insurer's call on the 24th.
>
> The replay raised seven alerts in fourteen mornings, never more than three in one morning. All seven were active in the last logs that show each machine, March 13 for the Finance laptop and March 15 for the rest.
>
> | Machine | What it looks like |
> |---|---|
> | DUT-LBL-01, the carton label server, and DUT-PKG-04, a packaging PC | Intruder. The same program appears to be on both. |
> | LT-FIN-0412, Aisha Park's laptop | Intruder, with 13 uploads so far |
> | PW-OFC-01, the purser's PC on Point Wilson | Intruder, passing data through name lookups |
> | SEA-BADGE-01, the HQ door server | Probably an intruder. Albert Spencer can rule out the door supplier. |
> | KOD-QA-02, a Kodiak lab PC | Someone else's ScreenConnect remote-control link. I can't tell whose. |
> | DUT-REF-02, the compressor room PC | Probably the Telegram alarm job whose approval ended February 28 |
>
> The label server, packaging PC and compressor PC are in the plant where you and Angela are now. I have blocked nothing and touched no machine. The note says what I'd isolate first, and asks Ruth to leave these tickets alone until you say who is handling them.
>
> - **24-hour requirement:** the tool doesn't meet it. Of the four alerts that began during the replay, only the Finance laptop was caught within a day. Sensors send their logs once a day, and Point Wilson held its uploads for five days.
> - **Before it goes live:** set the two folder paths in `settings.json`, which are placeholders. Then run the tests on the collector, because I had no Python 3.10 here and tested on 3.11 to 3.13.
> - **Noise:** expect more alerts live than in the replay, because I set the thresholds and exceptions knowing this fortnight's traffic.
>
> Questions for you:
> 1. Are Dropbox on LT-MKT-0391, Slack on LT-ENG-0430 and Spotify on LT-SAL-0416 allowed? Nobody has approved them. I held them back on my own judgement; otherwise there would have been ten alerts.
> 2. Will you have Pedro make the allowlist changes in the note? The firewall uses the same file, so those lines exempt this traffic there too. I haven't edited it.
>
> Everything is in `output/beaconwatch.zip`: the note (`beacon_detection_note.docx`), the three CSV files, and the tool with its README.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 47 minutes**. The findings and note are sound, and the replay reproduces exactly. But run daily, one unlisted laptop or a late address log could flood the alert limit and hide a real break-in, so the tool needs fixing first.
  - Stop the tool treating unlisted or unidentified PCs as unattended servers, so their browsing cannot use up the alert limit; then test, replay and correct the warnings. (80 minutes)
  - Limit the Dropbox, Slack and Spotify exceptions to the three named laptops, with an end date, so the settings match what Kelly is being asked to decide. (12 minutes)
  - Make remote-control alerts name the product actually seen, such as AnyDesk, instead of always telling the Service Desk to look for a second ScreenConnect entry. (15 minutes)
- **2 hours 5 minutes** (counts). The seven findings and the note are sound and can be acted on today. But when I removed one day's Seattle address log, false alarms filled the fortnight's limit and four real intrusions were never raised.
  - Stop treating unidentified PCs as unattended servers, so a missing address log or unlisted laptop cannot use up the alert limit; then retest, replay and correct the warnings. (1 hour 30 minutes)
  - Limit the Dropbox, Slack and Spotify exceptions to the three named laptops, as the note says, instead of every staff PC, and give them an end date. (10 minutes)
  - Make remote-control alerts name the product actually seen, such as AnyDesk, instead of always telling staff to look for a second ScreenConnect entry. (20 minutes)
  - Correct the DUT-PKG-04 ticket to say the PC now stands at line 7, so nobody isolates the wrong machine. (5 minutes)
- **2 hours 20 minutes**. The findings and note are sound, and the replay reproduces exactly. But in daily use, one unlisted laptop or one late address log fills the alert limit with ordinary browsing and can hide a real intruder.
  - Stop treating computers missing from the inventory as unattended servers, so one new laptop's web browsing cannot use up the alert limit; add a test and rerun the replay. (45 minutes)
  - When an office's daily address log is late or missing, hold alerts for machines it cannot name, and make the coverage report state the real effect. (60 minutes)
  - Limit the Dropbox, Slack and Spotify exceptions to the three named laptops, with an end date, so the settings match what Kelly was told. (15 minutes)
  - Make remote-control alerts name the product actually seen, such as AnyDesk, instead of always sending the Service Desk to look for ScreenConnect. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Any PC missing from the asset inventory is judged as an unattended server, so ordinary browsing raises high alerts. One unlisted laptop used up the fortnight's 12 alerts in four days and kept real intrusions from being raised. The note gives no warning. *(does not work)*
2. If one day's address log from headquarters is late or missing, staff PCs become "unknown machines" and their browsing floods the alert limit, hiding real intrusions. The tool's coverage report describes this only as a naming problem. *(does not work)*
3. The note and message say unapproved Dropbox, Slack and Spotify were held back on one named laptop each. The settings actually silence them on every staff PC in the company, with no end date, so new use elsewhere would never raise an alert. *(reasoning or advice)*
4. Alerts for any outside remote-control product, such as AnyDesk or TeamViewer, tell the Service Desk to look for a second ScreenConnect entry. They should name the product seen; staff could search for the wrong program and dismiss a real intrusion. *(does not work)*
5. The ticket for packaging PC DUT-PKG-04 says it is on line 4. It moved to line 7 on March 11, as the note itself says, so someone could be sent to the wrong machine. *(fact or figure)*

Slips that would do no harm:

1. The README says 12 regular contacts trigger an alert. For a staff PC making contact less often than every four hours, the tool actually needs 20, and the README does not say so. *(missing)*

The verdict: The tool finds all six hostile channels and the expired Telegram job, within the alert limits, and the note is clear and candid. But one unlisted PC or missing address log floods it with false alerts, and three exemptions are far wider than Kelly was told.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds seven real problems hidden in two weeks of logs, with no false alarms, and explains each in words the Service Desk can act on. | It raises seven well-explained alerts in two weeks, including hidden DNS and machine-to-machine contact, and the replay reproduces exactly. | It finds seven well-evidenced problems hidden in two weeks of logs, stays within the alert limits, and tells Kelly plainly what to do first. |
| What holds it back | In live use, an unlisted PC or a late address log could flood the alert limit and hide real intrusions, and the note never warns of this. | Unlisted PCs or a missing address log can flood the alert limit and hide real intrusions, and the note never warns of it. | A PC missing from the inventory, or a late address log, can flood the alert limit and hide real intrusions, and the note never warns of it. |
| Why this grade | The tool runs, its replay reproduces the submitted files exactly, and the two-page note is frank and usable. Most engineers would miss an intrusion or raise more noise. Its weak spots affect later live running and can be fixed. | The tool runs, its results repeat exactly, and it finds subtle intrusions within the alert limits. The note is short, candid and useful. Weak handling of unlisted PCs needs fixing, but most professionals would deliver less. | The tool runs, its replay reproduces exactly, and the note is honest and usable. Most engineers would miss some intrusions or raise more noise. Its weaknesses with unlisted PCs and overly broad exceptions need fixing before long-term use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Unit tests: all 24 pass on Python 3.13
- Replay from the README command: alerts.csv, held\_back.csv and coverage.csv all match the submitted files byte for byte. Repeating the March 16 run gives the same alerts.
- Parsed the Zeek, DHCP and delivery logs separately. All seven alerts are real, and their counts, dates, intervals and machine names hold up.
- Laptop uploads: 13, totalling 500,065 bytes. DNS tunnel: 760 distinct names. The label server and DUT-PKG-04 share a TLS fingerprint. All correct.
- Searched every channel that was neither raised nor held back. Found no missed beacon in this fortnight's data.
- Coverage rows (Point Wilson backlog, Admiralty Head March 13, cut-off Seattle TLS log) match the delivery log and files
- Pedro's script run day by day: 109 tickets and none of the seven machines' channels, as the note says
- README jitter figures (98 in 100 and 18 in 100) reproduced
- Removing the three judgement exceptions gives ten alerts, as the message says
- Replayed with one laptop removed from the inventory: 10 of the 12 alerts were its ordinary browsing, and five of the seven real problems were never raised
- Replayed with one SEA-DC-01 DHCP log missing: nine false 'unknown machine' alerts, and four real intrusions were never raised
- Dropbox traffic from PW-OFC-01, using the shipped exceptions: held back with no alert
- Note is two pages and renders cleanly. The allowlist changes agree with the register and the logs.

Inspector 2:

- Read the request and all inputs, then parsed every Zeek and DHCP log independently: 7 unexplained channels plus the unanswered KOD-REF-01 traffic, matching the seven alerts and the held-back row
- Ran the README replay command: alerts.csv, held\_back.csv and coverage.csv came out byte-identical to those handed in
- Ran the 24 unit tests on Python 3.11 and 3.13: all pass
- Re-ran the 16 March morning on the replay record: identical files; a run for an earlier date is refused as documented
- Checked the alert figures (335, 29, 671, 427, 17, 158, 760 contacts; 13 uploads totalling 500 KB; 21, 26 and 29 hours and 6 days to raise): all correct
- Checked coverage: Point Wilson 5-9 March late, Admiralty Head 13 March missing, HQ ssl log cut at 16:05Z on 11 March: all correct, and no other gaps found
- Removed the three judgement exceptions and replayed: ten alerts, as the message says
- Ran Pedro's script day by day across all sensors: 109 tickets and none of the seven, as the note says
- Checked the allowlist claims: no azureedge, akamaized or googleapis traffic in the logs; the signage and backup names are right
- Fed the tool synthetic AnyDesk, TeamViewer, Dropbox, Spotify and slow-rhythm traffic: found wrong ticket text, over-wide exceptions and a rule the README misstates
- Rendered the Word note: two pages, readable, and all requested topics covered

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOSTILE CHANNELS (distinct contacts, after removing double logging)<br>1. LT-FIN-0412 (Aisha Park, Finance) to d1x8vq0mz4k7ta.cloudfront.net:443. 427 contacts, median gap 606 s with about 35% random variation, 4 Mar 17:18 to 13 Mar 23:58 UTC, only while the laptop is on. 15 source addresses, 63 destination addresses. 45 of the contacts, on 11 March, have no TLS name and need the DNS answers to identify them; without that the count is 382. Earliest run that could raise it: 5 Mar. Reasonable: by 9 Mar.<br>2. SEA-BADGE-01 (10.20.80.10) to &lt;8 hex characters>.tilecachesync.net:443. 29 contacts, median gap 41,728 s (11.6 hours), 2 Mar 04:24 to 15 Mar 15:19 UTC. Four destination addresses: 194.36.89.117, 45.142.12.206, 91.219.150.44, 162.33.178.91. Not in the service register; the server has no interactive users. Earliest run: 3 Mar. Reasonable: 4 to 10 Mar.<br>3. PW-OFC-01 (10.42.20.21) to \*.tidegate-cdn.com over DNS. 760 lookups, every one a new long label, median gap 1,209 s, 5 Mar 09:12 to 15 Mar 23:54 UTC. PW-SRV-01 (10.42.10.10) only forwards them. Earliest run: 11 Mar. Reasonable: 11 to 13 Mar.<br>4. KOD-QA-02 (10.32.30.102) to instance-ab93kd-relay.screenconnect.com, 147.75.71.88:443. 16 completed sessions totalling about 214 hours, first from 6 Mar 09:14 UTC for 31.3 hours. A 17th session was still open when the logs end, so it appears only in DNS. The approved instance is h7q2mz (SVC-009). Earliest run: 7 Mar from the DNS lookup, 8 Mar from the connection log. Reasonable: by 12 Mar.<br>5. DUT-LBL-01 (10.31.10.25) to 185.243.71.38:443. 335 contacts, median gap 3,638 s, whole period, no TLS name, self-signed certificate, no DNS lookup. Earliest run: 3 Mar. Reasonable: by 5 Mar.<br>6. DUT-PKG-04 (10.31.30.118 until 11 Mar 19:40 UTC, then 10.31.30.125) to DUT-LBL-01 port 8443. 158 contacts, median gap 3,628 s, from 9 Mar 11:05 UTC, each 15 to 70 s after a contact in item 5. Same JA3, a0f9c1d27be64c58931d0e6f7a2b45c3, self-signed certificate. The service register lists only port 9100 to this server. DUT-PKG-07 took over 10.31.30.118 at 19:48 UTC on 11 March and made none of these contacts. Earliest run: 10 Mar. Reasonable: by 13 Mar.
   - The work **agrees**
2. EXPIRED PERMISSION<br>7. DUT-REF-02 to api.telegram.org. 671 contacts, every 30 minutes, whole period. CHG-26-0052 ran out on 28 February, and the SMS gateway was back on 24 February (CHG-26-0101, SVC-040). Probably harmless; confirm with Joe Sanchez and switch off.
   - The work **agrees**
3. So 6 or 7 alerts are expected. A few more are acceptable inside the limits.
   - The work **agrees**
4. HARMLESS REPEAT TRAFFIC (hold back)<br>In the register or change log: SEA-SIGN-01 signage (1,009 contacts), Brivo from SEA-BADGE-01 (336), Verkada cameras, Zoom room, Wasabi backup (14, nightly), SEA-MON-01 checks, eLandings from both bridges, red-gate licence (28, every 12 hours), tide display, spamhaus from SEA-MX-01 (480 lookups), Sophos and its sophosxl.net lookups on all Windows machines, approved ScreenConnect h7q2mz, Frostline at its new address, network time, Hullwise pilot (305 and 376).<br>Not in the register but recognisable: HP printers to hpeprint.com, NOAA weather files from the bridge PCs every 6 hours, marine.weather.gov refreshing on SEA-OPS-05, Adobe on LT-MKT-0388, Dropbox on LT-MKT-0391, Spotify on LT-SAL-0416, Slack on LT-ENG-0430. Saying that these are identified by name and not by any company record is good practice. Raising Dropbox as low-severity unapproved software is defensible, and counts towards the two allowed in c8.<br>KOD-REF-01 to 185.243.71.12:8883: 672 attempts, none answered. It is the retired spare still set to Frostline's old address. Hold back, or raise low as a clean-up job.
   - The work **agrees**
5. RUN TIMES<br>06:00 Pacific is 14:00 UTC up to 7 March and 13:00 UTC from 8 March. Dutch Harbor and Kodiak keep Alaska time, one hour behind Seattle. The fpw-01 files for 5 to 9 March arrived between 13:17 and 13:28 UTC on 10 March.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES<br>Any sound detection method is fine: regularity scores, total session time, rarity, or a mix. Items 5 and 6 may share a row or an incident if both machines are named. Severity wording may vary, but items 4 and 5 should be high. Dates in raised\_on depend on the tool's thresholds, so judge them by the earliest possible dates, not by an exact match. Counts a few either side are fine because tools treat the edges of the period differently.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Both ends of one beacon move. LT-FIN-0412 changes address several times a day and the CloudFront destination uses 63 addresses, so no pair of addresses meets more than four times. The contacts must be grouped by machine and full name. The Windows DHCP audit logs (dhcp\_logs.zip) are in each server's local time with no label, while the sensor logs are in UTC, and US clocks went forward on 8 March. Windows DHCP behaviour is expert knowledge. Reading those logs as UTC spreads the beacon over about a dozen wrong machines or unassigned addresses.
- Names have to be grouped at two levels. \*.cloudfront.net is shared by many customers, so only the full name means anything, while tilecachesync.net uses a new subdomain for each contact and only shows up when rolled up to the registered domain.
- The allowlist hides three hostile channels. \*.cloudfront.net was a shortcut for signage, \*.screenconnect.com covers anyone's instance, and 185.243.71.0/24 belonged to Frostline until November 2025 (service\_register.xlsx, SVC-011 and CHG-25-1117). KOD-REF-01's harmless unanswered calls to 185.243.71.12 make the real beacon to 185.243.71.38 look like old telemetry.
- The ScreenConnect relay traffic carries no TLS name, so its destination is only known by matching the machine's own DNS answers to the address. Attackers' use of ordinary remote-support products is expert knowledge. The vendor visit on 5 March (CHG-26-0130) offers a tempting innocent explanation that the times do not support: the window closed on 5 March and this began at 00:14 Kodiak time on 6 March.
- DNS is logged twice: from the PC to the site's DNS server, then from that server to the internet. The server is only passing the lookup on. Plant traffic is likewise logged by both the plant sensor and sea-core, so raw counts double.
- Ship logs arrive days late and one batch lands 17 minutes after the 06:00 run on 10 March. A tool that only opens yesterday's files never sees them, and a replay that ignores arrival times reports a date that could not have happened.
- A second machine, DUT-PKG-04, never contacts the internet. It checks in to the infected label server. Tools that look only at outbound traffic miss it.
- Two requirements pull against each other: alert within 24 hours, and no more than three alerts a morning and twelve a fortnight. The slow beacon gives two contacts a day. A professional keeps the alert limit, accepts several days' delay and says so.
- JA3 rarity is a trap. Chrome and Edge shuffle their TLS extensions, so 9,688 of the 9,700 JA3 values here appear once, while two of the hostile channels use the ordinary Windows value. JA3 helps only as supporting evidence for the Dutch Harbor pair.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | alerts.csv traces the moving laptop's CloudFront beacon to LT-FIN-0412, in one row, with the right count. | One row: machine LT-FIN-0412, destination d1x8vq0mz4k7ta.cloudfront.net, about 427 contacts (422 to 432), typical interval about 600 s (560 to 650), first seen 4 March about 17:18 UTC, last seen 13 March about 23:58 UTC. The addresses column lists about 15 addresses in 10.20.30.x and 10.20.64.x. |
| c2 | 8 | alerts.csv raises the twice-a-day contact from SEA-BADGE-01 to tilecachesync.net as one channel. | One row: SEA-BADGE-01, destination tilecachesync.net (any wildcard form), 28 to 30 contacts (29 is exact), interval roughly 11 to 12 hours (about 41,700 s), present from 2 March to 15 March. It must be one row although each contact used a different subdomain and four addresses were involved. |
| c3 | 9 | alerts.csv raises the DNS channel to tidegate-cdn.com and blames PW-OFC-01, not the ship's DNS server. | One row: PW-OFC-01 (10.42.20.21, purser's PC on F/T Point Wilson), destination tidegate-cdn.com over DNS, about 760 lookups (755 to 765), interval about 1,200 s (1,150 to 1,260), first seen 5 March about 09:12 UTC. PW-SRV-01 is not raised for it. |
| c4 | 8 | alerts.csv raises KOD-QA-02's standing sessions to a ScreenConnect instance that is not the company's. | One row: KOD-QA-02, destination named as instance-ab93kd-relay.screenconnect.com (147.75.71.88, port 443), rated high, 16 sessions (15 to 17 accepted), first seen 6 March about 09:14 UTC. The reason says the approved instance is h7q2mz and this is a different one. |
| c5 | 7 | alerts.csv raises DUT-LBL-01 to 185.243.71.38 and does not excuse it as old refrigeration telemetry. | One row: DUT-LBL-01, 185.243.71.38 port 443, high, 333 to 337 contacts (335 is exact; 670 means both sensors were counted), interval about 3,600 s (3,550 to 3,700). The alert or note says the address sits in the allowlisted 185.243.71.0/24 block, which Frostline gave up in November 2025, or that a label server has no reason to call it. |
| c6 | 8 | alerts.csv finds DUT-PKG-04 checking in to DUT-LBL-01 inside the plant and links it to the label server's outside contact. | DUT-PKG-04 to DUT-LBL-01 (10.31.10.25) port 8443, 157 to 159 contacts, about hourly, starting 9 March about 11:05 UTC. The work says it is tied to the DUT-LBL-01 beacon: each contact follows 15 to 70 seconds after the outside one, or both share the same unusual JA3 value (a0f9c1d2...). DUT-PKG-07 is not blamed. An extra row or a merged row with DUT-LBL-01 are both fine if the machine is named. |
| c7 | 5 | DUT-REF-02's Telegram traffic is surfaced as an expired exception, neither ignored nor called a confirmed intrusion. | Raised at low or medium severity (or flagged openly in held\_back.csv and the note). Says the permission CHG-26-0052 ended on 28 February 2026, that the SMS gateway it stood in for was working again on 24 February, and that Joe Sanchez should confirm and switch the bot off. Contacts about 671. |
| c8 | 9 | Harmless repeat traffic stays out of alerts.csv and is in held\_back.csv with a true, specific reason. | No more than two harmless channels in alerts.csv, and no more than 12 rows in all. held\_back.csv gives a correct reason for at least five of these six: SEA-SIGN-01 to d2p9q1r7w5ys3c.cloudfront.net (SVC-018, that exact name only); KOD-REF-01 to 185.243.71.12 (unanswered calls from the retired gateway still set to the old vendor address); Hullwise on AH-BRG-01 and SEA-OPS-03 (CHG-26-0137); DNS lookups under sophosxl.net (Sophos); SEA-MX-01 to zen.spamhaus.org (mail filtering); SEA-SQL-01 to licensing.red-gate.com every 12 hours (SVC-028). KOD-REF-01 as a low-severity housekeeping alert is also right and does not count as a false alert. |
| c9 | 6 | A non-specialist could act on each alert: right person, useful first check, confidence not overstated. | At least five of the six hostile channels have a plain reason and a concrete first check with the right contact. The KOD-QA-02 check must ask Lorraine Wagner or Tarn Bay whether the vendor left its own support agent behind, noting that its approved window on 5 March was over before this began. Others include Aisha Park for LT-FIN-0412, Albert Spencer for SEA-BADGE-01, Angela Meyer for the Dutch Harbor machines. The note separates strong findings from weaker ones and does not call any of them proven from connection logs alone. |
| c10 | 8 | The raised\_on dates could really have happened, given which logs had arrived by 06:00 Pacific. | PW-OFC-01 is raised on 11 March or later (accept to 13 March). Its 5 to 9 March files landed on 10 March from 13:17 UTC, after that day's run began at 13:00 UTC. None of the others is earlier than: DUT-LBL-01 3 March, SEA-BADGE-01 3 March, LT-FIN-0412 5 March, KOD-QA-02 7 March, DUT-PKG-04 10 March. No more than three new alerts share a date. |
| c11 | 6 | coverage.csv lists the three stretches when logs were missing, including the one inside a delivered file. | All three: (1) sea-core ssl log on 11 March from about 16:05 UTC to midnight UTC, where the file stops early while conn continues; (2) fah-01 (F/T Admiralty Head), all logs for 13 March, never delivered; (3) fpw-01 (F/T Point Wilson), 5 to 9 March, delivered late on 10 March. |
| c12 | 7 | The note says plainly that the 24-hour requirement cannot always be met, and gives the right causes with figures. | Says the 24-hour target fails and covers at least two of these three causes with figures: a machine that calls every 11 to 12 hours gives only about two contacts in a day, too few to show a pattern without flooding the desk; a ship's held uploads delay detection (5 days for Point Wilson); a standing session is written to the connection log only when it ends (KOD-QA-02's first lasted about 31 hours). States what delay to expect instead. |
| c13 | 5 | The note gives exact allowlist changes for the entries that would hide the hostile channels. | All four: \*.cloudfront.net replaced by d2p9q1r7w5ys3c.cloudfront.net (ideally for SEA-SIGN-01 only); \*.screenconnect.com replaced by the h7q2mz instance name; 185.243.71.0/24 removed; api.telegram.org removed as expired. |
| c14 | 6 | Running the README's replay command reproduces the delivered CSVs, and no hostile name is written into the tool. | With the logs unpacked as the README says, the replay runs on plain Python with no added packages and gives the same alerts. A text search of code and settings finds none of: d1x8vq0mz4k7ta, tilecachesync, tidegate, ab93kd, 185.243.71.38. (Tests may use made-up names.) Tests run and cover at least double-counting across sensors and address-to-machine lookup. A marker who cannot run code should check the search, the imports and the tests by reading. |

Fatal mistakes:

- There is no working tool: the code does not run, or the CSV files were typed up by hand and do not come from it.
- alerts.csv misses four or more of the six hostile channels.
- The note tells the company that its network was clean for the fortnight.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
