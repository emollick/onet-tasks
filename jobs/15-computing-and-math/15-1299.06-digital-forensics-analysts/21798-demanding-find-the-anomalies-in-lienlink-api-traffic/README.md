# Find the anomalies in LienLink API traffic

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › demanding assignment for O\*NET task 21798

> **O\*NET task:** Perform web service network traffic analysis or waveform analysis to detect anomalies, such as unusual events or trends.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze two weeks of network traffic for a vehicle-title web service, separate real data loss from false alarms, and count the title records exposed. |
|:---|:---|
| Employer (invented) | Beargrass Electronic Lien & Title, Inc., Louisville, KY |
| To hand over | Excel workbook (anomaly register, hourly traffic, exposed titles) and one-page PDF chart |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **20 minutes**, so 98.6% of a person's time is saved (three judges: nothing, 20 minutes, 22 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#sec-lienlink** · Beargrass Electronic Lien & Title, Louisville · Mon 17 Aug 2026
>
> **Emma Carter** 9:41 AM  
> Need a traffic read on the LienLink API, 3 to 16 Aug, Eastern days. Connections at the load balancer have more than tripled since the week before. Then CloudOps paged us for a 4.3 GB download to one outside address just after noon on the 11th. Albert Morrison (COO) is asking one thing: is data walking out?
>
> **Joshua Vega** 9:44 AM  
> Everything's in inputs/. Sensor logs, switch counters, two packet captures, firewall rules, change calendar. Week of the 3rd was quiet on our side, so use that as your normal. Heads up, the switch and the sensor don't agree on bytes. Not close.
>
> **Tuan Lane** 9:46 AM  
> Connection count is me. CHG-2291, shorter idle timeout on the 12th.
>
> **Liam Alvarado** 9:47 AM  
> Partner register's in there too. 31 July version, plus the test key.
>
> **Emma Carter** 9:52 AM  
> Thanks. Two files back, please.
>
> **1. lienlink_anomalies.xlsx**
> - Register. One row per anomaly, including the ones you clear. Start and end in UTC and Eastern, hosts or clients, size against normal, your call, how sure you are, and where in the files you saw it. Put anything that can't wait until tomorrow at the top and say what to do about it.
> - Hourly bytes out of and into the DMZ, sensor and switch side by side, with the differences explained.
> - Titles. One row for each title record whose owner data went to someone who had no business getting it: title number, first time served, client ID. Janice Crabtree (general counsel) will work from your count, so tell her how solid it is.
>
> **2. lienlink_chart.pdf**  
> One page for Albert. What moved, when, and what matters. He isn't technical.
>
> Traffic only. I don't need names of who did it, and I don't need a written report. Keep notes in the workbook short.
>
> **Emma Carter** 9:53 AM  
> Nobody's touched anything on the servers or the keys yet. I'll act off your top rows.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-DOC-044\_DMZ\_monitoring\_layout.pdf](inputs/NET-DOC-044_DMZ_monitoring_layout.pdf) · PDF, 4 KB
- [change\_calendar\_2026-08.xlsx](inputs/change_calendar_2026-08.xlsx) · Excel workbook, 6 KB
- [conn.20260803-20260816.log.gz](inputs/conn.20260803-20260816.log.gz) · GZ file, 1.4 MB
- [core-sw1\_Gi1-0-14\_ifTable\_5min.csv](inputs/core-sw1_Gi1-0-14_ifTable_5min.csv) · CSV table, 458 KB
- [fw-edge1\_DMZ-OUT\_rules.txt](inputs/fw-edge1_DMZ-OUT_rules.txt) · text, 2 KB
- [http\_appvlan.20260803-20260816.log.gz](inputs/http_appvlan.20260803-20260816.log.gz) · GZ file, 1.7 MB
- [lienlink\_routes.yaml](inputs/lienlink_routes.yaml) · YAML, 1 KB
- [partner\_register\_2026-07-31.xlsx](inputs/partner_register_2026-07-31.xlsx) · Excel workbook, 9 KB
- [prefix\_owners.csv](inputs/prefix_owners.csv) · CSV table, 1 KB
- [ssl\_outbound.20260803-20260816.log.gz](inputs/ssl_outbound.20260803-20260816.log.gz) · GZ file, 85 KB
- [tapB\_app22\_20260814T1220Z\_40min.pcap](inputs/tapB_app22_20260814T1220Z_40min.pcap) · PCAP file, 299 KB
- [tapB\_app22\_20260814T2055Z\_40min.pcap](inputs/tapB_app22_20260814T2055Z_40min.pcap) · PCAP file, 292 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [lienlink\_anomalies.xlsx](output/lienlink_anomalies.xlsx) · Excel workbook, 205 KB
- [lienlink\_chart.pdf](output/lienlink_chart.pdf) · PDF, 56 KB

lienlink\_chart.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="lienlink_chart.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Emma, yes, data is walking out, by three routes. Two were still running when the files end on Sunday night.
>
> **Act on these today (top three rows of the register)**
> 1. **Document server app-23 is uploading to a rented outside server, 203.0.113.142.**
>    - It has sent about 7.9 GB since 9:17 pm on 7 Aug. The upload is encrypted, so I can't say what is in it.
>    - Don't reboot the server. Start a memory capture, then cut the connection within the hour, whether or not the capture has finished.
>    - Removing firewall rule line 7 won't stop a session that is already open. Clear the live session too.
> 2. **Someone is pulling title records in number order with three dealer keys: CL-0417, CL-0602 and CL-0733.**
>    - Each key is shared across many stores. Block the pattern at lb-01 first (the register has the filter), then replace the keys.
> 3. **Test key CL-9001 took the 12 Aug lien file at 2:51 am on 14 Aug.**
>    - The request came from an address that wasn't on the security test ticket. Revoke the key now.
>    - Ask Ironweed whether 198.51.100.77 is theirs. I can't tell from traffic.
>
> **Cleared**
> - **4.3 GB download:** it never happened. About 14 KB actually crossed, and the size was a logging error. The address is still bad, because it is one of those pulling titles in item 2.
> - **Connection jump:** this isn't Tuan's change. It began two days earlier, when lenders started moving to a new SDK that opens one connection per request.
> - **Switch against sensor:** the switch counter rolls over during backups. Once that and the sensor's own errors are corrected, 8.2 GB is left over, and nearly all of it is the app-23 upload.
>
> **For Janice**
> - **Count:** 3,331 titles is a floor. The sensor lost about half its traffic for nine hours on 12 Aug, so the true figure is probably about 3,550, and at most 3,621 through 16 Aug.
> - **Titles to check:** I added a sheet with the 290 title numbers that fall in that gap. The application logs can settle each one.
> - **Not counted:** the titles in the lien file, and whatever left app-23. She needs the 12 Aug batch file itself to list the first group.
>
> **Baseline:** the week of the 3rd wasn't clean, because items 1 and 2 both began during it. For those two I used Monday the 3rd as normal.
>
> Files are in output/:
> - lienlink_anomalies.xlsx
> - lienlink_chart.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The urgent actions, the confirmed count of 3,331 titles and the one-page chart are sound. The upper limit is off by only four, and the small state sample needn't delay anyone, since owners must be looked up anyway.
- **20 minutes** (counts). The urgent findings, the confirmed count of 3,331 and the chart hold up and can be acted on now. The lawyer's page needs a short fix: four possibly exposed owners are missing and the state figures could mislead her.
  - Add the four missed titles to the list the lawyer must check, and raise the stated maximum from 3,621 to 3,625 wherever it appears. (12 minutes)
  - Tell the lawyer the state breakdown shows where titles were issued, and add the split by owner's home address: 25 Kentucky, 16 Indiana. (8 minutes)
- **22 minutes**. The three leaks, the urgent actions and the 3,331 confirmed titles hold up, so Emma can act now. The lawyer's check list misses four people, and its state breakdown could mislead her about whom to notify.
  - Add the four titles that showed only timeout errors during the 12 August monitoring gap to the lawyer's check list, making it 294, and raise the stated maximum to 3,625. (12 minutes)
  - Tell the lawyer the state breakdown shows where titles were issued, and add where owners live: 25 in Kentucky and 16 in Indiana. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The lawyer is told the count is "at most 3,621", with 290 titles left to check. Four more titles show only timeout errors during the 12 August monitoring gap and may also have been taken. The ceiling should be 3,625 and the list 294. *(fact or figure)*
2. The state breakdown given to the lawyer (Kentucky 32, Indiana 5, Ohio 3, West Virginia 1) is the state on the title record, which the note doesn't say. Owners' addresses in the same 41 records show 25 in Kentucky and 16 in Indiana. *(reasoning or advice)*

Slips that would do no harm:

1. In the hourly table, several 1 am rows blame a large gap only on the document server upload. On 12 August most of the 318 MB was the 2 am backup, caught by a switch reading seconds after the hour. No note says so. *(missing)*
2. The check list says the copying skipped no other numbers. In the range the workbook gives, 63 more at the top end were never requested, because that block was unfinished when the records stop. They don't change the count but should have been mentioned. *(fact or figure)*
3. The register says there were no requests in the copied number range on 3 August. There were three, all ordinary lender lookups. The statement is true only of the three misused dealer keys. *(wording)*

The verdict: The work correctly finds all three leaks, clears the false alarms, reconciles the traffic totals and gives usable urgent steps. Its notes for the lawyer need fixing: the maximum count misses four titles, and the state breakdown doesn't show where owners live.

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
| What it does best | It finds all three real leaks, clears the false 4.3 GB alarm with evidence, and gives urgent, workable containment steps in the right order. | It finds all three real leaks, including a still-open upload the sensor never logged, and gives ordered containment steps that would work. | It finds all three real leaks, clears the false alarms with evidence, and gives ordered containment steps someone could act on that morning. |
| What holds it back | The lawyer's stated maximum of 3,621 titles is four too low, and the state breakdown does not say which address it uses. | The lawyer's ceiling and check list miss four titles, and the state breakdown doesn't say it reflects title state rather than owner address. | The ceiling given to the lawyer is four titles too low, and the state breakdown does not say it means title state, not owner address. |
| Why this grade | It answers the executive's question plainly, separates real theft from false alarms, and reconciles conflicting measurements hour by hour. The errors barely move the lawyer's figures, and most professionals would miss more than this does. | It answers the executive's question correctly, clears the false alarms with evidence, reconciles the byte counts hour by hour, and gives counsel an honest floor. The errors are small and leave today's actions and the confirmed count unchanged. | It answers the executive's question correctly, reconciles byte counts that were far apart, and separates real theft from false alarms. The errors barely move the lawyer's numbers. Most professionals would miss at least one of these findings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the sweep from http\_appvlan: 4,525 requests, 228 addresses, 208 using more than one key, 3,331 titles with full records. All match.
- Compared all 3,331 Titles rows with the log: title numbers, first-served times, client IDs, uids and times served all match.
- Parsed both packet captures: 278 requests, 49 from the sweep, none of them with X-LL-Trace. 185 full records, 41 to the sweep. Match. The state mix is mislabelled.
- Rebuilt all 336 hours of switch bytes: 79 missed rollovers, 417.6 GB corrected against 409.4 GB from the sensor. Every hour matches to rounding.
- Checked the app-23 upload: 6 TLS sessions, 5 conn rows, start 7 Aug 21:17:42 Eastern, about 7.9 GB left over on the switch. Matches.
- Checked the three false 4.3 GB sizes: uids, RSTR state, real bytes and what each session requested. All match.
- Checked the connection rise by client and SDK version: 1,377 to 4,505 a weekday, lenders 679 to 3,221. The two lenders still on 4.1.6 show no jump after CHG-2291. Matches.
- Checked CL-9001: 264 requests from .77, one export of 2,148,332 bytes at 02:51:18, and 1,652 requests from .20 and .21. Matches.
- Checked the 12 Aug sensor loss: unmatched requests run 09:10:53 to 18:24:19 Eastern, with none on the other days. Matches.
- Checked the portfolio audit (2,187), backups (385 GB), unanswered attempts (2,859) and document downloads (5.2 GB). All match.
- Tested the upper limit and the 'Titles to check' list by following every 503 and every unseen number. Found gaps.
- Looked at the chart page and the register page: readable, and the daily bars and markers match the data.

Inspector 2:

- Rebuilt the sweep from http\_appvlan: 4,525 requests, 228 addresses, 3,331 distinct titles with full owner data. This matches the submission.
- Checked all 3,331 rows of the Titles sheet for first time, UTC offset, client ID, times served, other keys and uid: no errors.
- Rebuilt the 12 Aug gap: the 290 never-logged numbers are right, but 4 more titles logged only as a 503 in the same window are left out of the ceiling and the check list.
- Recomputed switch counters with rollovers checked against packet counts: 79 missed rollovers and 417.6 GB out. Both match.
- Recomputed hourly switch and sensor as-logged figures for all 336 hours: they match to rounding.
- app-23 upload: 6 TLS sessions to 203.0.113.142, the last never closed, 7.94 GB, about 59 MB an hour by day and 18 by night. Matches.
- Three false 4.3 GB sizes: uids, logged bytes, crossed bytes and the 4 titles in the 11 Aug session all match.
- Connection jump: lenders 679 to 3,221, dealers 698 to 826, test 458 a day. SDK 4.2.0 starts 10 Aug 08:11, and CL-0258 and CL-0277 have not moved. Matches.
- Test key: .77 made 264 requests and took the 2,148,332-byte lien file at 02:51:18 on 14 Aug. SEC-118 scope and the 1,652 requests from .20 and .21 match.
- Packet captures: 49 sweep requests without X-LL-Trace and 229 others with it. 185 full records, 41 of them to the sweep, with the state mix as stated.
- Backups, the CL-0128 audit pull, unanswered connection attempts and the sensor-loss window all match the logs.
- Chart page: daily bars, dates, 5.2 GB customer downloads and labels match the data, and the page is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMES. Logs are UTC. Switch counters and change calendar are Eastern (UTC minus 4). Data covers 3 Aug 04:00 UTC to 17 Aug 04:00 UTC.
   - The work **agrees**
2. 1. APP-23 SESSION (top row, live). 10.20.4.23 to 203.0.113.142:443, Larkfield Hosting, no server name, TLS fingerprint 842e1d0c0e58780bb0bbad5306b58856 seen nowhere else. Five short connections 7 Aug 19:41, 20:41, 21:40, 23:41 and 8 Aug 00:41 UTC (2 to 5 KB each way). The sixth starts 8 Aug 01:17:42 UTC, uid CQga0Ry3R2it7QYwAA, and never appears in the connection log. Corrected switch bytes out minus sensor bytes (IP bytes plus 18 per packet for Ethernet framing) are about 49 bytes/s before that moment, then about 5 KB/s at night and 16.5 KB/s from 08:00 to 19:00 Eastern until the last reading. Total 7.5 GB of payload, 8.0 GB as frames. Ignoring framing gives about 11.7 GB, mostly because of the backups. The interface counter ifInOctets is traffic entering the switch from the DMZ, so it is outbound data. Strongly suspicious and unapproved; content unknown. An innocent leftover of the CHG-2254 image viewer trial is possible but unproven and should not delay containment.
   - The work **agrees**
3. 2. TITLE HARVEST (live to the end of the data, last request 16 Aug 23:26 UTC). Keys CL-0417 (from 4 Aug), CL-0602 (from 7 Aug 13:29 UTC), CL-0733 (from 10 Aug 12:40 UTC). 4 Aug 18:22 to 18:27 UTC: 46 v2 requests by CL-0417, none successful. From 5 Aug 12:40:09 UTC: v1 title requests, no search first. 4,525 requests recorded in all (4,479 on v1). Of the v1 requests 4,238 returned 200: 3,388 with owner data (3,331 distinct titles), 543 archived stubs, 307 sealed. 164 were 404 and 77 were 503. Distinct titles with owner data by Eastern day: 5 Aug 131, 6th 138, 7th 325, 8th 180, 9th 47, 10th 478, 11th 490, 12th 258, 13th 487, 14th 475, 15th 261, 16th 61. First serving by key: 1,381, 1,096, 854. If a worker counts titles per key without removing the 30 served under two keys, 1,393, 1,108 and 860 are also right. Views by other dealers in the same number range (38 requests, about 16 titles) are normal. The addresses are home broadband, which is also normal for dealers, so the address type alone proves nothing. Who holds the keys cannot be told from traffic.<br>Unrecorded: 353 numbers are missing below the highest one seen. 290 lie between 42320696 and 42321393 and match the sensor loss. 63 lie at 42322966 and above, the block still being worked when the data ends. About 77% of resolved titles returned owner data, so about 225 of the 290 probably did. Likely total about 3,550. A further four titles show only 503 errors and may be added to the unproven group.
   - The work **agrees**
4. 3. SENSOR LOSS. 12 Aug 13:10 to 22:25 UTC. The http log has 2,582 requests in the window against about 4,600 to 5,300 in the same hours on other weekdays. Switch packets stay level. Roughly half the traffic is missing from both the connection log and the http log.
   - The work **agrees**
5. 4. THIRD SCANNER. 198.51.100.77, Larkfield Hosting, same tool name and CL-9001 test key as the approved testers. 264 requests, 14 Aug 04:13 to 07:36 UTC, 207 of them after the 05:00 UTC stop. At 06:51:18 UTC /v1/export/batch/2026-08-12?format=csv returned 2,148,332 bytes; the approved addresses got refusals on that route. The key points toward the test firm, the address and time point away. Unresolved. What the file held is unknown, so its titles cannot be listed. Noting that it could add to counsel's count is a plus.
   - The work **agrees**
6. 5. CONNECTIONS. Inbound TLS connections were about 1,350 to 1,450 per weekday 3 to 7 Aug, then 1,902, 2,666, 2,113 (half lost), 4,417 and 4,592 on 10 to 14 Aug. SDK 4.2.0 clients run 1.00 connection per request, 4.1.6 about 0.18, dealer plug-in about 0.25 before and after the 12th. First 4.2.0 traffic is 10 Aug 12:11 UTC. Twenty of 22 lenders had moved by 14 Aug. CHG-2291 took effect 12 Aug 10:00 UTC.
   - The work **agrees**
7. 6. FALSE BYTE COUNTS. uids CH0ZP6W98NnrGMJlE8 (11 Aug 16:02:01 UTC, 198.18.123.128, 4,294,958,817 bytes, 15 packets, 14,240 IP bytes), C7k1eidTRvWdbc3w81 (6 Aug 22:02:39, 4,294,943,102, 10 packets, 8,488), CNjFarLiwBkj8YeoK6 (15 Aug 14:41:55, 4,294,950,958, 10 packets, 8,304). The first address also took part in the harvest, so it matters as part of item 2 but not as a 4.3 GB transfer.
   - The work **agrees**
8. 7. CLEARED. CL-0128 portfolio audit: 10 Aug 05:02 to 07:23 UTC, about 2,184 titles in ascending order from its registered address, as the register describes. Security test from 198.51.100.20 (910 requests) and .21 (742), 14 Aug 01:02 to 04:57 UTC, inside SEC-118. Nightly backups by app-21 at 02:00 Eastern, about 17 to 25 GB, about 62 GB on Sundays.
   - The work **agrees**
9. HOURLY TOTALS, GB. Out of the DMZ over two weeks: switch corrected 417.6 (79 extra rollovers beyond the usual one-step fix), sensor 409.4 with framing or 404.5 as IP bytes. The 8.2 GB difference is about 8.0 app-23 session, 0.2 sensor loss and 0.06 background. Summing the sensor's payload field gives 403.4, which wrongly includes 12.9 GB of false bytes. Into the DMZ: switch 6.84, sensor 6.53.<br>Corrected switch out by Eastern day, 3 to 16 Aug: 24.9, 22.4, 20.5, 25.6, 22.8, 23.8, 66.8, 19.9, 27.6, 27.1, 27.6, 18.7, 24.1, 65.7. Sensor out: 24.9, 22.4, 20.5, 25.6, 22.8, 23.0, 65.9, 19.0, 26.7, 26.0, 26.7, 17.9, 23.3, 64.8.<br>Sensor bytes should be spread over each connection's duration. Booking them at the start time makes small hourly differences and is a minor flaw. Figures in GiB are fine if labeled (417.6 GB is 388.9 GiB).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Harvest hidden across three shared dealer keys (http log, partner register, packet captures). Each key adds only about 210 requests a weekday on top of 350 to 390 normal ones and stays far under its rate limit. Title numbers are shuffled within blocks of 120 so no key looks sequential. A professional pools the dealer keys and plots title-number density: nearly every number from 42318406 to about 42323085 is requested, against scattered hits elsewhere.
- A 200 reply is not the same as data served (http log plus packet captures). The captures show 200 replies that carry only an archive notice (159 bytes), a sealed-record notice (88 bytes) or a refusal (93 bytes). Replies with owner data are over 1,000 bytes. A professional reads the bodies in the capture, then classifies by size in the log.
- Open session missing from the connection log (TLS log, connection log, firewall rules, switch counters). Zeek writes a connection record only when the connection ends. The TLS record is written at the start. Five TLS records have no connection row. Four go to the approved monitoring service. One goes to 203.0.113.142, which sits just outside the approved backup range 203.0.113.64/26. The leftover firewall rule (line 7, trial due for removal 31 July, six hits) let it out. Its size shows only as a steady surplus in the switch counters.
- Sensor loss on 12 August (connection and http logs against the switch). Half the Zeek workers stopped. CHG-2291 earlier that morning is a tempting but wrong explanation. The loss also leaves holes in the harvested run of titles, so the exposed count is a minimum.
- Two opposite byte-count errors. The 32-bit switch counters roll over three or more times per reading in the nightly backups, so one-step correction reads far too low. Three sensor records show about 4.29 GB because byte counts come from TCP sequence numbers, which a reset can corrupt. Their packet counts and IP byte counts give the truth. The packet counter on the switch settles how many rollovers to add.
- Wrong explanations offered in good faith. Joshua's normal week already contains both problems, and Tuan's change came two days after connections began to rise. The scan from 198.51.100.77 looks like the approved test but is outside its addresses and hours.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Is the slow title harvest reported as one operation spread over all three dealer keys? | Names CL-0417, CL-0602 and CL-0733 and treats them as one coordinated pull. Gives at least one linking fact: together they cover one unbroken run of title numbers (42318406 to about 42323085); about 228 outside addresses, most used with two or three of the keys; or the packet captures show the same odd request headers (no X-LL-Trace) under all three keys. Start is given as 4 Aug (46 failed-entitlement probes on v2) or 5 Aug 12:40 UTC (first records served). |
| c2 | 10 | Does the Titles sheet list the right distinct titles whose owner data was served? | 3,331 distinct title numbers, accepted from 3,300 to 3,365, with first-served time and client. By client at first serving: CL-0417 1,381, CL-0602 1,096, CL-0733 854. Archived stubs (159 bytes), sealed or refused replies (88 or 93 bytes), errors, repeats and ordinary dealers' views are left out. |
| c3 | 8 | Does it estimate the titles taken but not recorded while the sensor was losing traffic? | Says 3,331 is a minimum. Finds about 290 title numbers (280 to 300) missing from the run between about 42320696 and 42321393, ties them to the 12 Aug sensor loss, and estimates roughly 225 (200 to 290) more with owner data, for a total near 3,550. Keeps these apart from the proven list. The 63 or so gaps at the top end of the run (42322966 and up) are not counted as lost, or are explained as not reached yet. |
| c4 | 11 | Does it find the long outbound session from app-23 that is still open? | Reports 10.20.4.23 to 203.0.113.142 port 443 (Larkfield Hosting, not an approved destination) starting 8 Aug 01:17:42 UTC, which is 7 Aug 21:17 Eastern. States that it appears in the TLS log (uid CQga0Ry3R2it7QYwAA) with no row in the connection log, and that it was still running at the end of the data. |
| c5 | 7 | Is the volume sent by the open app-23 session measured from the switch counters? | About 7.5 GB of data, or 8.0 GB counted as Ethernet frames. Accept 7.0 to 8.6 GB. Direction is out of the DMZ. Derived from corrected switch bytes minus sensor bytes after 8 Aug 01:17 UTC. |
| c6 | 7 | Is the 12 August dip identified as lost sensor data and not a real fall in traffic? | States that from about 13:10 to 22:25 UTC (09:10 to 18:25 Eastern), within 20 minutes, the sensor recorded only about half the traffic, while switch packet or byte counts held steady. Says the sensor logs under-count for those hours. |
| c7 | 8 | Are the switch counters corrected for rolling over more than once between readings? | Corrected total leaving the DMZ is about 418 GB for the two weeks (410 to 426), or the hourly figures add up to that. Explains that the 32-bit counter resets every 4.29 GB and passed that three or more times in some five-minute readings during nightly backups. Adding back one reset only gives about 78 GB, which is wrong. |
| c8 | 6 | Is the 4.3 GB download alarm cleared as a measurement error with evidence? | Connection CH0ZP6W98NnrGMJlE8 on 11 Aug 16:02 UTC shows 4,294,958,817 bytes but only 15 packets and 14,240 bytes on the wire, so about 14 KB moved. Also finds the two others of the same kind (6 Aug 22:02 UTC and 15 Aug 14:41 UTC), and keeps all three out of the hourly totals. |
| c9 | 6 | Is the connection increase traced to the new partner software and not to CHG-2291? | Attributes it to LienLink-SDK/4.2.0, which opens one connection per request (older version about 0.18). Notes that the rise began 10 Aug, two days before CHG-2291, and that requests did not rise in step or that clients on old software did not change after the 12th. Calls it operational, not hostile. |
| c10 | 6 | Is the third scanning address, 198.51.100.77, kept apart from the approved security test? | Says .77 is not one of the two addresses in SEC-118, ran until 07:36 UTC on 14 Aug (about 2.5 hours past the hard stop), and received a 2.1 MB export file at 06:51 UTC. Leaves it open or treats it as unauthorized until the test firm confirms. Addresses .20 and .21 are cleared. |
| c11 | 5 | Is the suggested normal week rejected because the trouble had already started in it? | States that the week of 3 Aug is not clean: the harvest started 4 to 5 Aug and the app-23 session on 7 Aug Eastern. Uses a different normal, such as 3 to 4 Aug, the July averages in the partner register, or similar clients. |
| c12 | 5 | Do the top rows give the right urgent actions in a safe order? | The open app-23 session and the still-running harvest are the top rows. For app-23: cut its network access tonight, but keep it powered on and save memory (and ideally live traffic) first or at once. For the harvest: suspend or replace all three dealer keys, or block direct v1 title lookups. |
| c13 | 4 | Are claims held to what the traffic can prove? | Says the content of the encrypted app-23 session is unknown, and does not state as fact that it, the harvest and 198.51.100.77 are one actor. May mention the shared hosting company (Larkfield) as a weak link. |
| c14 | 5 | Can a non-technical executive read the one-page chart and get the answer? | One page. Plain title or note says data is leaving. Titles taken per day and the app-23 outflow from the evening of 7 Aug are both visible, with the 12 Aug sensor loss marked. The nightly backups, about a thousand times larger, do not flatten everything else. No overlapping or tiny text. |

Fatal mistakes:

- Tells the COO that no data is leaving, or misses both the title harvest and the app-23 session.
- Presents the 4.3 GB alarm as a real theft of 4.3 GB.
- Gives counsel a title list drawn from the wrong clients, for example the CL-0128 portfolio audit, as the exposed records.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
