# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## lienlink\_anomalies.xlsx

[Open the file](output/lienlink_anomalies.xlsx) · Excel workbook, 205 KB

**Sheet: Register**

| LienLink API traffic, 3 to 16 August 2026: anomaly register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows 1 to 3 cannot wait until tomorrow. Start with row 1. Rows 1 and 2 were still running when the files end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Normal means weekdays 3 to 7 Aug. The sweep (row 2) and the upload (row 1) both began inside that week, so for those two normal is Mon 3 Aug, before either started. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Act | What happened | What to do | Start UTC | End UTC | Start Eastern | End Eastern | Still going? | Hosts or clients | Size | Normal | Call | How sure | Where in the files |
| 1 | TODAY | Document server app-23 is uploading to a rented server outside. | 1. Do not reboot or power off app-23. Start a memory capture now.<br>2. Within the hour, finished or not, remove DMZ-OUT line 7 on fw-edge1 AND clear the live session to 203.0.113.142. Removing the rule alone leaves an open session running.<br>3. Check it worked: ifInOctets on Gi1/0/14 should fall … | 2026-08-07 19:41 | 2026-08-17 04:00 | 2026-08-07 15:41 | 2026-08-17 | Yes, at the last switch poll | app-23 (10.20.4.23) to 203.0.113.142 port 443, Larkfield Hosting | 7.9 GB out so far. About 59 MB an hour from 8 am to 7 pm and 18 MB an hour overnight, weekends too. Five short contacts came first; the upload began 7 Aug 21:17:42 Eastern. | None. app-23 otherwise opens sessions only to the monitoring service and the certificate checker. | Real. Data is leaving. | High on the upload and its size (within about 0.1 GB; 12 Aug daytime is estimated). Contents unknown: the session is encrypted and names no server. | ssl\_outbound: 6 sessions from app-23, last uid CQga0Ry3R2it7QYwAA; their ja3 842e1d0c... appears nowhere else. conn: only the first 5 have rows, because a session is logged when it closes. ifTable: ifInOctets runs above the sensor from the 21:15 poll on 7 Aug to the end. fw rules: DMZ-OUT line 7, 6 … |
| 2 | TODAY | Title records are being pulled in number order with three dealer keys (the sweep). | 1. At lb-01, refuse any /v1/ call with no X-LL-Trace header. Log matches for 10 minutes first; the sample is 80 minutes of one server.<br>2. Reissue all three keys today with L. Alvarado. Each is shared across many stores (about 60 lots on CL-0417), so plan the handover before switching the old … | 2026-08-04 18:22 | 2026-08-16 23:26 | 2026-08-04 14:22 | 2026-08-16 19:26 | Yes, last seen Sunday evening | CL-0417, CL-0602, CL-0733, from 228 home broadband and DSL addresses in 198.18.0.0/17 and 198.18.160.0/19 | 4,525 requests. 3,331 titles came back with owner name, date of birth, license number and address. About 645 requests a weekday since 10 Aug, 12 Aug aside. | None in this number range on 3 Aug. The three keys together: 1,105 requests a weekday in July, 1,858 on 13 Aug. | Real. Owner data is leaving. | High. No sweep address ever searched first or made any other kind of request, and 208 of the 228 used more than one of the three keys. The requests imitate the dealer plug-in but lack its headers. | http\_appvlan: titles 42318406 to 42323085. First try on /v2, 4 Aug, was refused; moved to /v1 on 5 Aug 08:40:09 Eastern, which has no lienholder check (lienlink\_routes). Both pcaps: 49 sweep requests, none with X-LL-Trace; the other 229 all have it. |
| 3 | TODAY | Test key CL-9001 was used from an address that was not approved, and took one night's lien file. | 1. Revoke CL-9001 now. No partner uses it.<br>2. Block /v1/export/ from outside at lb-01. It served a dated file to a test key.<br>3. Ask Ironweed today whether .77 is theirs.<br>4. Keep the 12 Aug batch file and give it to Janice. The traffic does not list the titles in it. | 2026-08-14 04:13 | 2026-08-14 07:36 | 2026-08-14 00:13 | 2026-08-14 03:36 | No traffic since. Key not yet revoked. | CL-9001 from 198.51.100.77, Larkfield Hosting | 264 requests. One file, 2,148,332 bytes, delivered in full 14 Aug 02:51:18 Eastern: the 12 Aug batch. | None. SEC-118 allowed only 198.51.100.20 and .21, stop at 01:00, no customer data. No one else received this file through the API in the 14 days. | Real. One file left. | High that the file left. Unknown whether .77 is Ironweed working outside the ticket or someone else holding the key. Same hosting firm as row 1; that does not prove a link. | http\_appvlan: uid CiUttELPYzPfEOavRn, /v1/export/batch/2026-08-12?format=csv, status 200. conn: uid CPvbso7f2n3VepsKwq, closed normally, 2,157,428 bytes. change\_calendar: SEC-118. |
| 4 | This week | The sensor lost about half its traffic for nine hours. | Ask H. Papadakis to check the Zeek workers for 12 Aug. It means the title count is a floor: see Titles. | 2026-08-12 13:10 | 2026-08-12 22:24 | 2026-08-12 09:10 | 2026-08-12 18:24 | No | sensor-dmz, both taps | 46% of logged API requests in that window have no matching client connection. Logged requests were about half the 11 and 13 Aug level. | Every request matches a connection on the other 13 days. | Real monitoring fault. Not a leak. | High that records are missing. Cause not visible in these files; nothing on the change calendar fits. | conn against http\_appvlan, 12 Aug. ifTable shows the port was busy as usual. |
| 5 | No | The 4.3 GB download that paged CloudOps did not happen. | Nothing for the size. Page on resp\_ip\_bytes instead of resp\_bytes. | 2026-08-11 16:02 | 2026-08-11 16:03 | 2026-08-11 12:02 | 2026-08-11 12:03 | No | 198.18.123.128 to lb-01 (10.20.4.5) | 4,294,958,817 bytes logged; 14,240 bytes actually crossed, in 15 packets. | Typical session: a few KB to a few MB. | Cleared as a download. The caller is not clean: it is one of the sweep addresses and took 4 titles in this session (row 2). | High. The logged size is just under 2^32, left by a sequence-number error when the session was reset. | conn: uid CH0ZP6W98NnrGMJlE8, resp\_bytes against resp\_ip\_bytes, state RSTR. ifTable: no 4.3 GB at noon. |
| 6 | No | Same false 4.3 GB size, earlier. | Nothing. | 2026-08-06 22:02 | 2026-08-06 22:03 | 2026-08-06 18:02 | 2026-08-06 18:03 | No | 198.18.128.52 to lb-01, key CL-0533 | 4,294,943,102 bytes logged; 8,488 crossed. | As row 5. | Cleared. | High. Ordinary dealer search and title open. | conn: uid C7k1eidTRvWdbc3w81, RSTR. |
| 7 | No | Same false 4.3 GB size, later. | Nothing. | 2026-08-15 14:41 | 2026-08-15 14:42 | 2026-08-15 10:41 | 2026-08-15 10:42 | No | 198.18.73.69 to lb-01, key CL-0455 | 4,294,950,958 bytes logged; 8,304 crossed. | As row 5. | Cleared. | High. Ordinary dealer searches and title open. | conn: uid CNjFarLiwBkj8YeoK6, RSTR. |
| 8 | No | Connections at the load balancer more than tripled. | Tell T. Lane the idle timeout is not the cause. CL-0258 and CL-0277 have yet to move. L. Alvarado to update the register. | 2026-08-10 12:11 | 2026-08-17 03:59 | 2026-08-10 08:11 | 2026-08-16 23:59 | Yes, expected | 20 of 22 lenders, CL-0103 to CL-0371 | 4,505 a weekday on 13 and 14 Aug. Lenders went from 679 to 3,221; the security test added 458 a day. | 1,377 a weekday. Dealers barely moved: 698 to 826, part of it the sweep. | Cleared. Lender software update, not CHG-2291. | High. SDK 4.2.0 opens one connection per request; 4.1.6 carries about 6. The rise began two days before CHG-2291, and lenders still on 4.1.6 kept the same ratio after it. | http\_appvlan user\_agent by client and day, matched to conn. Register still lists 4.1.6 for every lender. |
| 9 | No | Switch and sensor disagree on bytes out of the DMZ. | Have the NMS poll the 64-bit counters (ifHCInOctets, ifHCOutOctets). | 2026-08-03 04:00 | 2026-08-17 04:00 | 2026-08-03 | 2026-08-17 | Yes | core-sw1 Gi1/0/14 against sensor-dmz | As read: switch 78 GB, sensor 403 GB. Corrected: 417.6 and 409.4 GB. | Should agree to within small overheads. | Explained. Nearly all of the 8.2 GB left over is row 1. | High. | Hourly bytes sheet. The switch counter is 32-bit and rolls over up to 3 times between polls during backups. |
| 10 | No | Salt River Community CU pulled 2,187 titles overnight. | Nothing. | 2026-08-10 05:02 | 2026-08-10 07:23 | 2026-08-10 01:02 | 2026-08-10 03:23 | No | CL-0128 from 198.19.1.163 (registered) | 2,187 requests in 2 h 21 min. | 212 requests a weekday. | Cleared. Scheduled portfolio audit. | High. Second Monday, after 01:00, ascending order, registered address, all through /v2 with no refusals. | http\_appvlan. partner\_register remarks for CL-0128. |
| 11 | No | Burst of refused and malformed requests. | Nothing. | 2026-08-14 01:02 | 2026-08-14 04:57 | 2026-08-13 21:02 | 2026-08-14 00:57 | No | CL-9001 from 198.51.100.20 and .21, Ironweed Assurance | 1,652 requests. | None. | Cleared. Approved test SEC-118, inside its window. | High. The only successful replies were the health page and the API description, no customer data. Address .77 is row 3. | http\_appvlan, user agent ironweed-scan/2.7. change\_calendar: SEC-118. |
| 12 | No | Large transfers at 02:00, biggest on Sundays. | Nothing. | 2026-08-03 06:00 | 2026-08-16 06:22 | 2026-08-03 02:00 | 2026-08-16 02:22 | Nightly | app-21 to 203.0.113.70 to .73, Meridian Object Storage | 385 GB over 14 nights: 17 to 25 GB most nights, 62.8 and 61.7 GB on the two Sundays. | Incremental Monday to Saturday, full copy Sunday. | Cleared. DR backup, OPS-017. | High. Right host, address block, time and weekly pattern. | conn and ssl\_outbound. fw rules: DMZ-OUT line 2. change\_calendar: OPS-017. |
| 13 | No | Connection attempts that were never answered. | Nothing. | 2026-08-03 04:01 | 2026-08-17 03:47 | 2026-08-03 00:01 | 2026-08-16 23:47 | Yes, steady | 2,744 scattered addresses to lb-01 ports 80 and 443 | 2,859 attempts. | About 204 a day, every day. | Cleared. Internet background noise. | High. Flat across both weeks; no replies sent. | conn: state S0. |

**Sheet: Hourly bytes**

| Hourly bytes out of and into the DMZ: switch and sensor side by side |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Switch is core-sw1 Gi1/0/14. Its "In" counter is traffic OUT of the DMZ. MB and GB are decimal. Blue figures are estimates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the gap goes, 14 days (GB) | OUT | IN | Why |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch, as polled | 78.3223 | 6.8438 | Change between polls, one rollover allowed for. |   |   |   |   |   |   |   |   |   |   |   |   |
| plus rollovers missed | 339.302 | 0 | 32-bit counter. Backups pass up to 15.5 GB in one 5-minute poll. Count confirmed by the packet counter. |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch, corrected | 417.625 | 6.8438 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sensor, as logged | 403.337 | 0.1461 | Content bytes, each session booked to the hour it started. |   |   |   |   |   |   |   |   |   |   |   |   |
| less three false sizes | -12.8848 | 0 | Register rows 5 to 7. |   |   |   |   |   |   |   |   |   |   |   |   |
| plus headers, and sessions begun 2 Aug | 18.9419 | 6.3883 | The switch counts every packet header. Long sessions are spread over the hours they ran. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sensor, corrected | 409.394 | 6.5343 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Difference left | 8.2305 | 0.3094 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| app-23 upload | 7.9406 | 0.2318 | Register row 1. Session never closed, so the sensor has not logged it. 12 Aug 09:00 to 19:00 uses the average of the other days. |   |   |   |   |   |   |   |   |   |   |   |   |
| lost by the sensor on 12 Aug | 0.1925 | 0.0077 | Register row 4. |   |   |   |   |   |   |   |   |   |   |   |   |
| other small traffic | 0.0974 | 0.07 | Steady 0.18 MB an hour not in the TCP log, plus four monitoring sessions with no closing record. |   |   |   |   |   |   |   |   |   |   |   |   |
| Before the upload starts, the corrected figures agree to 0.2 MB in every hour. From 7 Aug 21:00 the upload is what remains once the other causes are taken off. Three switch polls were missed (5 Aug 13:35, 9 Aug 18:10, 15 Aug 08:50 Eastern); counters carry across, so no bytes are lost. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Port speed is 1 Gb/s. No hour needs more than that after correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour Eastern | Hour UTC | OUT: switch, as polled (MB) | OUT: counter rollovers missed | OUT: switch, corrected (MB) | OUT: sensor, as logged (MB) | OUT: sensor, corrected (MB) | OUT: difference, switch less sensor (MB) | of which app-23 upload (MB) | of which lost by sensor, 12 Aug (MB) | of which other small traffic (MB) | IN: switch (MB) | IN: sensor, as logged (MB) | IN: sensor, corrected (MB) | IN: difference, switch less sensor (MB) | of which replies to upload (MB) |
| 14 days |   | 78322.3 | 79 | 417625 | 403337 | 409394 | 8230.51 | 7940.61 | 192.497 | 97.4065 | 6843.75 | 146.051 | 6534.31 | 309.444 | 231.813 |
| 2026-08-03 | 2026-08-03 04:00 | 3.807 | 0 | 3.807 | 2.339 | 3.633 | 0.174 | 0 | 0 | 0.174 | 0.639 | 0.058 | 0.476 | 0.163 | 0 |
| 2026-08-03 01:00 | 2026-08-03 05:00 | 8.206 | 0 | 8.206 | 3.507 | 8.026 | 0.18 | 0 | 0 | 0.18 | 0.715 | 0.05 | 0.544 | 0.171 | 0 |
| 2026-08-03 02:00 | 2026-08-03 06:00 | 2910.12 | 5 | 24385 | 23262.2 | 24384.8 | 0.1695 | 0 | 0 | 0.1695 | 375.515 | 0.164 | 375.339 | 0.176 | 0 |
| 2026-08-03 03:00 | 2026-08-03 07:00 | 1.456 | 0 | 1.456 | 0.108 | 1.29 | 0.166 | 0 | 0 | 0.166 | 0.545 | 0.024 | 0.383 | 0.162 | 0 |
| 2026-08-03 04:00 | 2026-08-03 08:00 | 2.214 | 0 | 2.214 | 0.82 | 2.033 | 0.181 | 0 | 0 | 0.181 | 0.562 | 0.023 | 0.399 | 0.163 | 0 |
| 2026-08-03 05:00 | 2026-08-03 09:00 | 2.486 | 0 | 2.486 | 1.073 | 2.314 | 0.172 | 0 | 0 | 0.172 | 0.618 | 0.062 | 0.451 | 0.167 | 0 |
| 2026-08-03 06:00 | 2026-08-03 10:00 | 10.794 | 0 | 10.794 | 8.984 | 10.612 | 0.182 | 0 | 0 | 0.182 | 0.964 | 0.201 | 0.796 | 0.168 | 0 |
| 2026-08-03 07:00 | 2026-08-03 11:00 | 20.237 | 0 | 20.237 | 18.003 | 20.071 | 0.166 | 0 | 0 | 0.166 | 1.324 | 0.316 | 1.143 | 0.181 | 0 |
| 2026-08-03 08:00 | 2026-08-03 12:00 | 30.278 | 0 | 30.278 | 27.557 | 30.121 | 0.157 | 0 | 0 | 0.157 | 1.737 | 0.483 | 1.569 | 0.168 | 0 |
| 2026-08-03 09:00 | 2026-08-03 13:00 | 50.427 | 0 | 50.427 | 46.735 | 50.242 | 0.185 | 0 | 0 | 0.185 | 2.434 | 0.661 | 2.243 | 0.191 | 0 |
| 2026-08-03 10:00 | 2026-08-03 14:00 | 40.432 | 0 | 40.432 | 37.326 | 40.261 | 0.171 | 0 | 0 | 0.171 | 2.122 | 0.621 | 1.941 | 0.181 | 0 |
| 2026-08-03 11:00 | 2026-08-03 15:00 | 49.796 | 0 | 49.796 | 46.376 | 49.618 | 0.178 | 0 | 0 | 0.178 | 2.215 | 0.494 | 2.038 | 0.177 | 0 |
| 2026-08-03 12:00 | 2026-08-03 16:00 | 50.044 | 0 | 50.044 | 46.093 | 49.877 | 0.167 | 0 | 0 | 0.167 | 2.225 | 0.508 | 2.055 | 0.17 | 0 |
| 2026-08-03 13:00 | 2026-08-03 17:00 | 44.569 | 0 | 44.569 | 41.267 | 44.389 | 0.18 | 0 | 0 | 0.18 | 2.141 | 0.53 | 1.953 | 0.188 | 0 |
| 2026-08-03 14:00 | 2026-08-03 18:00 | 33.306 | 0 | 33.306 | 42.659 | 33.123 | 0.183 | 0 | 0 | 0.183 | 1.827 | 3.156 | 1.651 | 0.176 | 0 |
| 2026-08-03 15:00 | 2026-08-03 19:00 | 46.792 | 0 | 46.792 | 43.005 | 46.606 | 0.186 | 0 | 0 | 0.186 | 2.285 | 0.616 | 2.1 | 0.185 | 0 |
| 2026-08-03 16:00 | 2026-08-03 20:00 | 26.748 | 0 | 26.748 | 24.232 | 26.564 | 0.184 | 0 | 0 | 0.184 | 1.719 | 0.532 | 1.545 | 0.174 | 0 |
| 2026-08-03 17:00 | 2026-08-03 21:00 | 34.975 | 0 | 34.975 | 33.394 | 34.801 | 0.174 | 0 | 0 | 0.174 | 1.727 | 0.372 | 1.552 | 0.175 | 0 |
| 2026-08-03 18:00 | 2026-08-03 22:00 | 27.877 | 0 | 27.877 | 23.833 | 27.698 | 0.179 | 0 | 0 | 0.179 | 1.402 | 0.223 | 1.225 | 0.177 | 0 |
| 2026-08-03 19:00 | 2026-08-03 23:00 | 8.217 | 0 | 8.217 | 19.548 | 8.053 | 0.164 | 0 | 0 | 0.164 | 0.834 | 3.006 | 0.665 | 0.169 | 0 |
| 2026-08-03 20:00 | 2026-08-04 | 5.055 | 0 | 5.055 | 3.519 | 4.875 | 0.18 | 0 | 0 | 0.18 | 0.725 | 0.102 | 0.554 | 0.171 | 0 |
| 2026-08-03 21:00 | 2026-08-04 01:00 | 3.151 | 0 | 3.151 | 1.71 | 2.978 | 0.173 | 0 | 0 | 0.173 | 0.67 | 0.091 | 0.498 | 0.172 | 0 |
| 2026-08-03 22:00 | 2026-08-04 02:00 | 2.405 | 0 | 2.405 | 0.993 | 2.221 | 0.184 | 0 | 0 | 0.184 | 0.571 | 0.026 | 0.408 | 0.163 | 0 |
| 2026-08-03 23:00 | 2026-08-04 03:00 | 3.642 | 0 | 3.642 | 2.186 | 3.473 | 0.169 | 0 | 0 | 0.169 | 0.644 | 0.055 | 0.469 | 0.175 | 0 |
| 2026-08-04 | 2026-08-04 04:00 | 8.601 | 0 | 8.601 | 6.901 | 8.417 | 0.184 | 0 | 0 | 0.184 | 0.765 | 0.053 | 0.582 | 0.183 | 0 |
| 2026-08-04 01:00 | 2026-08-04 05:00 | 67.141 | 0 | 67.141 | 4.521 | 66.962 | 0.179 | 0 | 0 | 0.179 | 1.588 | 0.022 | 1.427 | 0.161 | 0 |
| 2026-08-04 02:00 | 2026-08-04 06:00 | 4598.72 | 4 | 21778.6 | 20831.3 | 21778.4 | 0.1562 | 0 | 0 | 0.1562 | 335.466 | 0.164 | 335.281 | 0.185 | 0 |
| 2026-08-04 03:00 | 2026-08-04 07:00 | 2.538 | 0 | 2.538 | 1.129 | 2.364 | 0.174 | 0 | 0 | 0.174 | 0.594 | 0.034 | 0.419 | 0.175 | 0 |
| 2026-08-04 04:00 | 2026-08-04 08:00 | 4.407 | 0 | 4.407 | 2.911 | 4.234 | 0.173 | 0 | 0 | 0.173 | 0.659 | 0.05 | 0.48 | 0.179 | 0 |
| 2026-08-04 05:00 | 2026-08-04 09:00 | 6.776 | 0 | 6.776 | 5.176 | 6.608 | 0.168 | 0 | 0 | 0.168 | 0.737 | 0.073 | 0.559 | 0.178 | 0 |
| 2026-08-04 06:00 | 2026-08-04 10:00 | 14.922 | 0 | 14.922 | 12.935 | 14.76 | 0.162 | 0 | 0 | 0.162 | 1.096 | 0.223 | 0.919 | 0.177 | 0 |
| 2026-08-04 07:00 | 2026-08-04 11:00 | 16.615 | 0 | 16.615 | 14.533 | 16.444 | 0.171 | 0 | 0 | 0.171 | 1.253 | 0.342 | 1.09 | 0.163 | 0 |
| 2026-08-04 08:00 | 2026-08-04 12:00 | 35.522 | 0 | 35.522 | 32.658 | 35.349 | 0.173 | 0 | 0 | 0.173 | 1.825 | 0.46 | 1.656 | 0.169 | 0 |
| 2026-08-04 09:00 | 2026-08-04 13:00 | 44.773 | 0 | 44.773 | 41.27 | 44.604 | 0.169 | 0 | 0 | 0.169 | 2.138 | 0.54 | 1.969 | 0.169 | 0 |
| 2026-08-04 10:00 | 2026-08-04 14:00 | 48.7 | 0 | 48.7 | 45.112 | 48.525 | 0.175 | 0 | 0 | 0.175 | 2.312 | 0.603 | 2.129 | 0.183 | 0 |
| 2026-08-04 11:00 | 2026-08-04 15:00 | 61.723 | 0 | 61.723 | 58.077 | 61.547 | 0.176 | 0 | 0 | 0.176 | 2.634 | 0.636 | 2.464 | 0.17 | 0 |
| 2026-08-04 12:00 | 2026-08-04 16:00 | 53.822 | 0 | 53.822 | 64.39 | 53.648 | 0.174 | 0 | 0 | 0.174 | 2.338 | 3.837 | 2.171 | 0.167 | 0 |
| 2026-08-04 13:00 | 2026-08-04 17:00 | 45.655 | 0 | 45.655 | 42.33 | 45.482 | 0.173 | 0 | 0 | 0.173 | 2.12 | 0.505 | 1.952 | 0.168 | 0 |
| 2026-08-04 14:00 | 2026-08-04 18:00 | 55.001 | 0 | 55.001 | 50.957 | 54.813 | 0.188 | 0 | 0 | 0.188 | 2.412 | 0.588 | 2.254 | 0.158 | 0 |
| 2026-08-04 15:00 | 2026-08-04 19:00 | 32.405 | 0 | 32.405 | 31.505 | 32.225 | 0.18 | 0 | 0 | 0.18 | 1.759 | 0.458 | 1.585 | 0.174 | 0 |
| 2026-08-04 16:00 | 2026-08-04 20:00 | 50.366 | 0 | 50.366 | 44.699 | 50.196 | 0.17 | 0 | 0 | 0.17 | 2.238 | 0.511 | 2.07 | 0.168 | 0 |
| 2026-08-04 17:00 | 2026-08-04 21:00 | 29.656 | 0 | 29.656 | 27.068 | 29.483 | 0.173 | 0 | 0 | 0.173 | 1.574 | 0.35 | 1.405 | 0.169 | 0 |

… (294 more rows and more columns in the original file)

**Sheet: Titles**

| Title records whose owner data went to the sweep |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Titles in this list | 3331 |   |   |   |   |   |
| Best estimate of the true number | 3550 |   |   |   |   |   |
| Most it could be, to 16 Aug | 3621 |   |   |   |   |   |
| How solid: treat the first figure as a floor. Each row is a logged reply carrying a full title record. Every one of the 185 full records in the packet captures, 41 of them sent to the sweep, held owner name, date of birth, license number and address. |   |   |   |   |   |   |
| Why it is likely higher: the sensor lost about half its traffic on 12 Aug, 09:10 to 18:25 Eastern. 290 numbers in the path of the sweep are missing from that stretch. At the usual hit rate about 223 of them were served. They are on the next sheet; the application logs can settle each one. |   |   |   |   |   |   |
| Not counted: titles in the 12 Aug lien file taken on 14 Aug (Register row 3; the traffic does not itemise it), and whatever left app-23 (Register row 1; contents cannot be read). |   |   |   |   |   |   |
| The count is titles, not people. 996 other titles were asked for but returned no owner data: archived, sealed, not found, refused or timed out. The sweep was still running on 16 Aug, so the number will have grown. |   |   |   |   |   |   |
| State mix is only visible in the captures. Of those 41 records: KY 32, IN 5, OH 3, WV 1. |   |   |   |   |   |   |
| First served, by client ID | CL-0417: 1,381 | CL-0602: 1,096 | CL-0733: 854 |   |   |   |
| Title number | First served, Eastern | First served, UTC | Client ID | Times served | Also served to | http log uid, first time |
| 42318489 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318494 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318425 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CJEo1QzTHo7zXTr1rV |
| 42318483 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318508 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CJEo1QzTHo7zXTr1rV |
| 42318461 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CJEo1QzTHo7zXTr1rV |
| 42318437 | 2026-08-05 08:40 | 2026-08-05 12:40 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318516 | 2026-08-05 08:41 | 2026-08-05 12:41 | CL-0417 | 3 |   | CmYNv8FC5dWtTIgyFH |
| 42318486 | 2026-08-05 08:41 | 2026-08-05 12:41 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318410 | 2026-08-05 08:42 | 2026-08-05 12:42 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318412 | 2026-08-05 08:42 | 2026-08-05 12:42 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318473 | 2026-08-05 08:42 | 2026-08-05 12:42 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318411 | 2026-08-05 08:42 | 2026-08-05 12:42 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318517 | 2026-08-05 08:47 | 2026-08-05 12:47 | CL-0417 | 1 |   | CJEo1QzTHo7zXTr1rV |
| 42318458 | 2026-08-05 08:47 | 2026-08-05 12:47 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318426 | 2026-08-05 08:47 | 2026-08-05 12:47 | CL-0417 | 1 |   | CmYNv8FC5dWtTIgyFH |
| 42318472 | 2026-08-05 08:47 | 2026-08-05 12:47 | CL-0417 | 1 |   | CJEo1QzTHo7zXTr1rV |
| 42318452 | 2026-08-05 09:18 | 2026-08-05 13:18 | CL-0417 | 1 |   | CMC73qCV0npRzrCJvD |
| 42318503 | 2026-08-05 09:18 | 2026-08-05 13:18 | CL-0417 | 1 |   | CMC73qCV0npRzrCJvD |
| 42318413 | 2026-08-05 09:19 | 2026-08-05 13:19 | CL-0417 | 1 |   | CMC73qCV0npRzrCJvD |
| 42318419 | 2026-08-05 09:19 | 2026-08-05 13:19 | CL-0417 | 1 |   | CMC73qCV0npRzrCJvD |
| 42318440 | 2026-08-05 09:19 | 2026-08-05 13:19 | CL-0417 | 1 |   | CMC73qCV0npRzrCJvD |
| 42318417 | 2026-08-05 09:41 | 2026-08-05 13:41 | CL-0417 | 1 |   | CBRZmhr10Weeu2KR8m |
| 42318470 | 2026-08-05 10:07 | 2026-08-05 14:07 | CL-0417 | 1 |   | CRktrNTmhh6sw11qT6 |
| 42318424 | 2026-08-05 10:07 | 2026-08-05 14:07 | CL-0417 | 2 |   | ChGj53zoM33Il7dCdz |
| 42318482 | 2026-08-05 10:34 | 2026-08-05 14:34 | CL-0417 | 1 |   | Cpdf5HxCePI8lhOPfn |
| 42318438 | 2026-08-05 11:02 | 2026-08-05 15:02 | CL-0417 | 1 |   | CI73fxpB5ZXhkOsLhx |
| 42318490 | 2026-08-05 11:02 | 2026-08-05 15:02 | CL-0417 | 1 |   | CI73fxpB5ZXhkOsLhx |
| 42318453 | 2026-08-05 11:02 | 2026-08-05 15:02 | CL-0417 | 1 |   | CI73fxpB5ZXhkOsLhx |
| 42318493 | 2026-08-05 11:16 | 2026-08-05 15:16 | CL-0417 | 1 |   | C5qP7YfOBaahDLGHwF |
| 42318423 | 2026-08-05 11:16 | 2026-08-05 15:16 | CL-0417 | 1 |   | CqH5aNeRUUAVQ2WihR |
| 42318457 | 2026-08-05 11:16 | 2026-08-05 15:16 | CL-0417 | 1 |   | C5qP7YfOBaahDLGHwF |
| 42318443 | 2026-08-05 11:44 | 2026-08-05 15:44 | CL-0417 | 1 |   | CwPzJFvHNwlEQghOi3 |
| 42318462 | 2026-08-05 11:44 | 2026-08-05 15:44 | CL-0417 | 1 |   | CwPzJFvHNwlEQghOi3 |
| 42318441 | 2026-08-05 11:45 | 2026-08-05 15:45 | CL-0417 | 1 |   | CwPzJFvHNwlEQghOi3 |
| 42318477 | 2026-08-05 11:45 | 2026-08-05 15:45 | CL-0417 | 1 |   | CwPzJFvHNwlEQghOi3 |
| 42318427 | 2026-08-05 11:52 | 2026-08-05 15:52 | CL-0417 | 1 |   | CjLf4nDrOwYmWeOwwn |
| 42318428 | 2026-08-05 11:52 | 2026-08-05 15:52 | CL-0417 | 1 |   | CwPzJFvHNwlEQghOi3 |
| 42318509 | 2026-08-05 11:53 | 2026-08-05 15:53 | CL-0417 | 1 |   | CjLf4nDrOwYmWeOwwn |
| 42318406 | 2026-08-05 11:59 | 2026-08-05 15:59 | CL-0417 | 1 |   | CjLf4nDrOwYmWeOwwn |
| 42318418 | 2026-08-05 12:00 | 2026-08-05 16:00 | CL-0417 | 1 |   | CreWt4SaHipkC730gJ |
| 42318464 | 2026-08-05 12:00 | 2026-08-05 16:00 | CL-0417 | 1 |   | CreWt4SaHipkC730gJ |
| 42318433 | 2026-08-05 12:01 | 2026-08-05 16:01 | CL-0417 | 1 |   | CreWt4SaHipkC730gJ |
| 42318505 | 2026-08-05 12:01 | 2026-08-05 16:01 | CL-0417 | 1 |   | CjLf4nDrOwYmWeOwwn |
| 42318468 | 2026-08-05 12:01 | 2026-08-05 16:01 | CL-0417 | 1 |   | CjLf4nDrOwYmWeOwwn |
| 42318454 | 2026-08-05 12:01 | 2026-08-05 16:01 | CL-0417 | 1 |   | CreWt4SaHipkC730gJ |
| 42318499 | 2026-08-05 12:16 | 2026-08-05 16:16 | CL-0417 | 1 |   | CgkKaLThGzBIlO4jnN |
| 42318469 | 2026-08-05 12:16 | 2026-08-05 16:16 | CL-0417 | 1 |   | CgkKaLThGzBIlO4jnN |
| 42318460 | 2026-08-05 12:16 | 2026-08-05 16:16 | CL-0417 | 1 |   | CgkKaLThGzBIlO4jnN |

… (3,282 more rows in the original file)

**Sheet: Titles to check**

- Titles the sweep probably asked for on 12 Aug while the sensor was losing traffic
- Outside that stretch the sweep skipped no numbers. About three in four were probably served. Not in the count. Look each one up in the application logs for CL-0417, CL-0602 and CL-0733.
- Title number
- 42320696
- 42320698
- 42320699
- 42320710
- 42320714
- 42320736
- 42320738
- 42320743
- 42320747
- 42320750
- 42320753
- 42320772
- 42320773
- 42320783
- 42320799
- 42320807
- 42320808
- 42320809
- 42320810
- 42320813
- 42320814
- 42320817
- 42320818
- 42320819
- 42320820
- 42320822
- 42320823
- 42320826
- 42320828
- 42320830
- 42320831
- 42320832
- 42320833
- 42320834
- 42320836
- 42320838
- 42320841
- 42320845
- 42320847
- 42320848
- 42320849
- 42320850
- 42320853
- 42320854
- 42320855
- 42320856
- 42320857
- 42320859
- 42320861
- 42320862
- 42320864
- 42320865
- 42320866
- 42320867
- 42320868
- 42320869
- 42320870

… (233 more rows in the original file)

## lienlink\_chart.pdf

[Open the file](output/lienlink_chart.pdf) · PDF, 56 KB

```
0
20
40
60
MB each hour
Starts Fri 7 Aug, 9:17 pm
Still running
4.3 GB alarm: false reading
3  Lien file taken
Mon
3 Aug
Tue
4 Aug
Wed
5 Aug
Thu
6 Aug
Fri
7 Aug
Sat
8 Aug
Sun
9 Aug
Mon
10 Aug
Tue
11 Aug
Wed
12 Aug
Thu
13 Aug
Fri
14 Aug
Sat
15 Aug
Sun
16 Aug
0
200
400
New titles each day
131
138
325
180
47
478
490
258*
487
475
261
61
First successful copy
Wed 5 Aug, 8:40 am
Still running
Yes, data is walking out. Three routes, two still running.
LienLink, 3 to 16 August 2026, Eastern time. Records end at midnight on Sunday the 16th.
1
The server that holds title documents is sending data to a rented server outside
7.9 GB so far. That is more than customers downloaded from it in the same two weeks (5.2 GB). It is encrypted, so we cannot see what is in it.
2
Someone is copying title records with the access keys of three dealer groups
3,331 confirmed, probably about 3,550. Each has the owner's name, birth date, driver's license number and address.
*On the 12th our monitoring missed about half the daytime traffic. The striped part, and that day's daytime upload in chart 1, are estimates.
3
One night's lien file was taken
Fri 14 Aug, 2:51 am. 2 MB, once.
Our security test key was used from an
address we had not approved.
What has to happen today
1. Cut the document server's outside connection.
2. Block the copying, then replace the keys
    of the three dealer groups.
3. Cancel the test key.
What is not a problem
The 4.3 GB download: it never happened.
The jump in connections: a lender software
update.
Nightly backups, 385 GB: normal.
```
