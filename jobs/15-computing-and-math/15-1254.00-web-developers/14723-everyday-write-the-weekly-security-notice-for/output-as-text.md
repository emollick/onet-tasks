# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRA-SEC-2026-05\_evidence.xlsx

[Open the file](output/PRA-SEC-2026-05_evidence.xlsx) · Excel workbook, 205 KB

**Sheet: Findings**

| PRA-SEC-2026-05  Findings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |   |   |   |   |   |   |   |
| Worst first. The last column says how to find the rows in the export. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Severity | Check | Finding | Start (Central) | Start (UTC) | End or last seen (Central) | End or last seen (UTC) | Counts | Known | Likely, not proved | Not known | Log file, IDs and how to find them |
| 1 | Sev 1 | 5 | Nine bidder accounts signed in to by someone else | 2026-05-06 03:00 | 2026-05-06 08:00 | 2026-05-07 14:29 | 2026-05-07 19:29 | 9 accounts<br>11 sign-ins: 9 from attack addresses, 2 from 203.0.113.199<br>3 email changes<br>1 password change<br>3 card page views<br>18 events in all | Nine addresses caught by check 4 each signed in to one account. The runbook has us treat each as accessed by someone else. 203.0.113.199 then signed in to two of the same nine. It had no failed sign-ins, so check 4 did not catch it.<br>B-11481 asked for a reset link from its usual address after its … | 203.0.113.199 is the same intruder: same network (AS64502), same browser string as the attack, and it got in to B-11481 after the password was changed.<br>The passwords came from a list stolen elsewhere: none of the nine had a failed try from these addresses first. | Whether bids were placed. Bids are not in these exports.<br>Whether the sessions are still live. The log has no logout for any of the 11.<br>Whether the intruder used the reset link sent for B-11481. No password change from it is in the log. | bidder\_auth, event IDs on the Accounts sheet.<br>Filter asn = AS64501 or AS64502 and event not login\_fail. That gives 18 rows. |
| 2 | Sev 2 | 1 and 10 | WAF not blocking (DetectionOnly) | 2026-05-08 02:31 | 2026-05-08 07:31 | 2026-05-10 23:55 | 2026-05-11 04:55 | 70 of 168 hourly samples not On<br>2 entries under /etc with no change log line<br>1,103 requests scoring 5 or more since then, all passed, 256 of them from the booked scan BLU-2605<br>0 blocks since then | Start is the time AIDE gives for the new modsecurity.conf (ctime). The last sample in On was Fri May 8 01:55 Central (06:55 UTC). The first in DetectionOnly was 02:55 Central (07:55 UTC). Still open at the last sample.<br>modsecurity.conf went from 10,388 to 8,806 bytes and … | The nightly package upgrade put the package default file over ours. The WAF module changed in the same second, and the file and the module carry the same build time (Apr 30 09:14:02 Central, 14:14:02 UTC).<br>The .dpkg-old file is our old one. Check its hash before using it. | What the new file says. AIDE records a change, not the text.<br>The exact minute blocking stopped, between 02:31:09 and 02:55 Central (07:31:09 and 07:55 UTC). | security\_health\_hourly, rows hour\_start\_ct 2026-05-08 02:00 to 2026-05-10 23:00, waf\_engine\_mode.<br>aide\_daily, report that starts 2026-05-08 04:00:02 -0500 (09:00:02 UTC).<br>waf\_events, filter anomaly\_score 5 or more and action = passed. That gives 1,103 rows, W606639 to W607823 (not every ID … |
| 3 | Sev 2 | 2 | SQL injection requests answered by the site | 2026-05-09 22:14 | 2026-05-10 03:14 | 2026-05-09 22:51 | 2026-05-10 03:51 | 186 requests from 1 address<br>163 answered 200<br>23 answered 500<br>Scores 10 to 20 | All went to /lots/search, rule 942100, from 203.0.113.26. The user agent names the tool: sqlmap/1.8.4.<br>The 200 replies were 6,118 to 6,196 bytes. The scanner’s /lots/search replies were 6,105 to 6,190. | Some input reached the app far enough to cause the 500 errors. | Whether any query ran in the database, or any data came out. Reply sizes show no bulk data, but a slow, blind extraction would not show there. The export has no reply times. | waf\_events W607104 to W607291, except W607165 and W607194, which are other sources.<br>Filter client\_ip = 203.0.113.26. That gives 186 rows. |
| 3 | Sev 2 | 2 | Script injection requests answered by the site | 2026-05-10 13:40 | 2026-05-10 18:40 | 2026-05-10 13:43 | 2026-05-10 18:43 | 11 requests from 1 address<br>11 answered 200<br>All scored 10 | All went to /lots/search, rule 941100, from 198.51.100.14. It is not a Bluestem scanner address and was outside the booked window. |   | Whether the page sent the script back in a form a browser would run. | waf\_events W607696 to W607707, except W607704, which is another source.<br>Filter client\_ip = 198.51.100.14. That gives 11 rows. |
| 4 | Sev 3 | 3 and 4 | Password attack from 63 addresses | 2026-05-06 01:12 | 2026-05-06 06:12 | 2026-05-07 05:38 | 2026-05-07 10:38 | 2,428 failed sign-ins from 63 addresses<br>41 addresses in AS64501, 22 in AS64502<br>37 to 39 different logins failed per address<br>2,061 failures on logins that are not bidder numbers<br>367 failures on 296 real bidder numbers<br>29 clock hours in a row over the check 3 limit | fail2ban banned none of the 63. None failed more than twice in any ten minutes, and the limit is 5.<br>Each login was tried once or twice.<br>Hour figures (check 3) count every source, not only these 63. | One operator: same browser string on every request, two networks, steady pace. | Who is behind it, and where the logins came from. | bidder\_auth, event IDs 881881 to 884757. Filter event = login\_fail and asn = AS64501 or AS64502. That gives 2,428 rows, all on the Login events sheet.<br>Hours on the Hours over limit sheet. |
| 5 | Sev 3 | 6 | Log lines dropped during the online close | 2026-05-07 19:00 | 2026-05-08 | 2026-05-07 21:00 | 2026-05-08 02:00 | 904 of 23,675 lines (3.8%) in the hour from 19:00 Central (00:00 UTC Fri)<br>1,474 of 24,006 lines (6.1%) in the hour from 20:00 Central (01:00 UTC Fri)<br>2,378 lines in all | The shipper queue peaked at 100% in both hours.<br>Four other hours dropped lines but stayed under 1.0%. The week’s total is 2,539 lines. |   | What the dropped lines were. Any export could be missing events from those two hours.<br>Event IDs run without a gap in waf\_events and bidder\_auth, but we don’t know if IDs are given before or after the shipper. | security\_health\_hourly, rows hour\_start\_ct 2026-05-07 19:00 and 2026-05-07 20:00. Percent is shipper\_lines\_dropped over shipper\_lines\_in. |

**Sheet: Source addresses**

| PRA-SEC-2026-05  Source addresses |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |   |   |   |   |   |   |   |
| 66 addresses reported. Addresses that are over a limit but known to us are in the second table and are not reported. |   |   |   |   |   |   |   |   |   |   |   |   |
| Address | Country | Network (ASN) | Finding | Failed sign-ins | Different logins failed | First seen (Central) | First seen (UTC) | Last seen (Central) | Last seen (UTC) | Good sign-ins | WAF requests that got through | Note |
| 198.51.100.27 | NL | AS64501 | 1 and 4 | 37 | 37 | 2026-05-06 01:37 | 2026-05-06 06:37 | 2026-05-07 04:34 | 2026-05-07 09:34 | 1 | 0 | Signed in to B-10502 |
| 198.51.100.48 | NL | AS64501 | 1 and 4 | 37 | 37 | 2026-05-06 01:25 | 2026-05-06 06:25 | 2026-05-07 05:07 | 2026-05-07 10:07 | 1 | 0 | Signed in to B-12636 |
| 198.51.100.92 | NL | AS64501 | 1 and 4 | 37 | 37 | 2026-05-06 01:43 | 2026-05-06 06:43 | 2026-05-07 04:57 | 2026-05-07 09:57 | 1 | 0 | Signed in to B-14436 |
| 198.51.100.114 | NL | AS64501 | 1 and 4 | 38 | 38 | 2026-05-06 01:45 | 2026-05-06 06:45 | 2026-05-07 05:30 | 2026-05-07 10:30 | 1 | 0 | Signed in to B-12341 |
| 198.51.100.127 | NL | AS64501 | 1 and 4 | 38 | 38 | 2026-05-06 01:14 | 2026-05-06 06:14 | 2026-05-07 05:37 | 2026-05-07 10:37 | 1 | 0 | Signed in to B-10985 |
| 198.51.100.191 | NL | AS64501 | 1 and 4 | 38 | 38 | 2026-05-06 01:58 | 2026-05-06 06:58 | 2026-05-07 05:25 | 2026-05-07 10:25 | 1 | 0 | Signed in to B-10597 |
| 203.0.113.94 | DE | AS64502 | 1 and 4 | 37 | 37 | 2026-05-06 01:50 | 2026-05-06 06:50 | 2026-05-07 04:49 | 2026-05-07 09:49 | 1 | 0 | Signed in to B-12943 |
| 203.0.113.151 | DE | AS64502 | 1 and 4 | 38 | 38 | 2026-05-06 01:45 | 2026-05-06 06:45 | 2026-05-07 05:11 | 2026-05-07 10:11 | 1 | 0 | Signed in to B-11481 |
| 203.0.113.165 | DE | AS64502 | 1 and 4 | 38 | 38 | 2026-05-06 01:22 | 2026-05-06 06:22 | 2026-05-07 05:36 | 2026-05-07 10:36 | 1 | 0 | Signed in to B-14329 |
| 203.0.113.199 | DE | AS64502 | 1 | 0 | 0 | 2026-05-07 14:20 | 2026-05-07 19:20 | 2026-05-07 14:29 | 2026-05-07 19:29 | 2 | 0 | Came back to B-11481 and B-14329. Likely the same intruder |
| 198.51.100.20 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:21 | 2026-05-06 06:21 | 2026-05-07 05:36 | 2026-05-07 10:36 | 0 | 0 |   |
| 198.51.100.26 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:19 | 2026-05-06 06:19 | 2026-05-07 04:36 | 2026-05-07 09:36 | 0 | 0 |   |
| 198.51.100.37 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:33 | 2026-05-06 06:33 | 2026-05-07 04:29 | 2026-05-07 09:29 | 0 | 0 |   |
| 198.51.100.38 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:26 | 2026-05-06 06:26 | 2026-05-07 04:28 | 2026-05-07 09:28 | 0 | 0 |   |
| 198.51.100.43 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:54 | 2026-05-06 06:54 | 2026-05-07 05:12 | 2026-05-07 10:12 | 0 | 0 |   |
| 198.51.100.47 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:34 | 2026-05-06 06:34 | 2026-05-07 04:32 | 2026-05-07 09:32 | 0 | 0 |   |
| 198.51.100.51 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:35 | 2026-05-06 06:35 | 2026-05-07 05:26 | 2026-05-07 10:26 | 0 | 0 |   |
| 198.51.100.55 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:37 | 2026-05-06 06:37 | 2026-05-07 05:38 | 2026-05-07 10:38 | 0 | 0 |   |
| 198.51.100.58 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:19 | 2026-05-06 06:19 | 2026-05-07 04:48 | 2026-05-07 09:48 | 0 | 0 |   |
| 198.51.100.65 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:27 | 2026-05-06 06:27 | 2026-05-07 05:28 | 2026-05-07 10:28 | 0 | 0 |   |
| 198.51.100.68 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:51 | 2026-05-06 06:51 | 2026-05-07 05:08 | 2026-05-07 10:08 | 0 | 0 |   |
| 198.51.100.73 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:49 | 2026-05-06 06:49 | 2026-05-07 05:06 | 2026-05-07 10:06 | 0 | 0 |   |
| 198.51.100.77 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:20 | 2026-05-06 06:20 | 2026-05-07 05:30 | 2026-05-07 10:30 | 0 | 0 |   |
| 198.51.100.81 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:52 | 2026-05-06 06:52 | 2026-05-07 05:19 | 2026-05-07 10:19 | 0 | 0 |   |
| 198.51.100.82 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:44 | 2026-05-06 06:44 | 2026-05-07 04:52 | 2026-05-07 09:52 | 0 | 0 |   |
| 198.51.100.83 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:42 | 2026-05-06 06:42 | 2026-05-07 05:20 | 2026-05-07 10:20 | 0 | 0 |   |
| 198.51.100.93 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:52 | 2026-05-06 06:52 | 2026-05-07 05:28 | 2026-05-07 10:28 | 0 | 0 |   |
| 198.51.100.94 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:32 | 2026-05-06 06:32 | 2026-05-07 04:59 | 2026-05-07 09:59 | 0 | 0 |   |
| 198.51.100.95 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:51 | 2026-05-06 06:51 | 2026-05-07 05:04 | 2026-05-07 10:04 | 0 | 0 |   |
| 198.51.100.105 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:44 | 2026-05-06 06:44 | 2026-05-07 05:38 | 2026-05-07 10:38 | 0 | 0 |   |
| 198.51.100.108 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:52 | 2026-05-06 06:52 | 2026-05-07 05:30 | 2026-05-07 10:30 | 0 | 0 |   |
| 198.51.100.118 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:44 | 2026-05-06 06:44 | 2026-05-07 05:09 | 2026-05-07 10:09 | 0 | 0 |   |
| 198.51.100.120 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:30 | 2026-05-06 06:30 | 2026-05-07 05:26 | 2026-05-07 10:26 | 0 | 0 |   |
| 198.51.100.124 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:41 | 2026-05-06 06:41 | 2026-05-07 05:32 | 2026-05-07 10:32 | 0 | 0 |   |
| 198.51.100.129 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:52 | 2026-05-06 06:52 | 2026-05-07 04:38 | 2026-05-07 09:38 | 0 | 0 |   |
| 198.51.100.136 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:47 | 2026-05-06 06:47 | 2026-05-07 05:37 | 2026-05-07 10:37 | 0 | 0 |   |
| 198.51.100.144 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:12 | 2026-05-06 06:12 | 2026-05-07 05:30 | 2026-05-07 10:30 | 0 | 0 |   |
| 198.51.100.149 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:43 | 2026-05-06 06:43 | 2026-05-07 05:09 | 2026-05-07 10:09 | 0 | 0 |   |
| 198.51.100.150 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:22 | 2026-05-06 06:22 | 2026-05-07 04:35 | 2026-05-07 09:35 | 0 | 0 |   |
| 198.51.100.151 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:25 | 2026-05-06 06:25 | 2026-05-07 05:21 | 2026-05-07 10:21 | 0 | 0 |   |
| 198.51.100.157 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:26 | 2026-05-06 06:26 | 2026-05-07 05:30 | 2026-05-07 10:30 | 0 | 0 |   |
| 198.51.100.162 | NL | AS64501 | 4 | 38 | 38 | 2026-05-06 01:24 | 2026-05-06 06:24 | 2026-05-07 04:48 | 2026-05-07 09:48 | 0 | 0 |   |
| 198.51.100.167 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:36 | 2026-05-06 06:36 | 2026-05-07 05:14 | 2026-05-07 10:14 | 0 | 0 |   |
| 198.51.100.186 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:42 | 2026-05-06 06:42 | 2026-05-07 05:33 | 2026-05-07 10:33 | 0 | 0 |   |
| 198.51.100.197 | NL | AS64501 | 4 | 39 | 39 | 2026-05-06 01:16 | 2026-05-06 06:16 | 2026-05-07 05:16 | 2026-05-07 10:16 | 0 | 0 |   |
| 203.0.113.61 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:21 | 2026-05-06 06:21 | 2026-05-07 05:35 | 2026-05-07 10:35 | 0 | 0 |   |
| 203.0.113.64 | DE | AS64502 | 4 | 38 | 38 | 2026-05-06 01:34 | 2026-05-06 06:34 | 2026-05-07 04:45 | 2026-05-07 09:45 | 0 | 0 |   |
| 203.0.113.67 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:46 | 2026-05-06 06:46 | 2026-05-07 05:22 | 2026-05-07 10:22 | 0 | 0 |   |
| 203.0.113.73 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:35 | 2026-05-06 06:35 | 2026-05-07 05:31 | 2026-05-07 10:31 | 0 | 0 |   |
| 203.0.113.77 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:41 | 2026-05-06 06:41 | 2026-05-07 05:13 | 2026-05-07 10:13 | 0 | 0 |   |
| 203.0.113.85 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:45 | 2026-05-06 06:45 | 2026-05-07 05:25 | 2026-05-07 10:25 | 0 | 0 |   |
| 203.0.113.106 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:43 | 2026-05-06 06:43 | 2026-05-07 05:29 | 2026-05-07 10:29 | 0 | 0 |   |
| 203.0.113.123 | DE | AS64502 | 4 | 38 | 38 | 2026-05-06 01:44 | 2026-05-06 06:44 | 2026-05-07 05:08 | 2026-05-07 10:08 | 0 | 0 |   |
| 203.0.113.126 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:31 | 2026-05-06 06:31 | 2026-05-07 05:31 | 2026-05-07 10:31 | 0 | 0 |   |
| 203.0.113.129 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:46 | 2026-05-06 06:46 | 2026-05-07 05:19 | 2026-05-07 10:19 | 0 | 0 |   |
| 203.0.113.137 | DE | AS64502 | 4 | 39 | 39 | 2026-05-06 01:16 | 2026-05-06 06:16 | 2026-05-07 05:24 | 2026-05-07 10:24 | 0 | 0 |   |

… (17 more rows in the original file)

**Sheet: Accounts**

| PRA-SEC-2026-05  Accounts |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |   |   |   |   |
| Bidder numbers only. The first table has one line per account. The second has every event on the nine accounts in the week. |   |   |   |   |   |   |   |   |   |
| Bidder | First intruder sign-in (Central) | First intruder sign-in (UTC) | Source | Event ID | Later intruder sign-in | Email changed | Password changed | Card page opened | Later use from another address, and what to watch |
| B-11481 | 2026-05-06 03:00 | 2026-05-06 08:00 | 203.0.113.151 | 882029 | 885159<br>Thu May 7 14:20:16 Central<br>Thu May 7 19:20:16 UTC | 882030<br>Wed May 6 03:01:22 Central<br>Wed May 6 08:01:22 UTC | 882034<br>Wed May 6 03:01:58 Central<br>Wed May 6 08:01:58 UTC | 885161<br>Thu May 7 14:20:51 Central<br>Thu May 7 19:20:51 UTC | Usual address failed to sign in 4 times, then asked for a reset link (886347). The link went to the changed email. The bidder is likely locked out. No good sign-in since. |
| B-10985 | 2026-05-06 05:56 | 2026-05-06 10:56 | 198.51.100.127 | 882303 |   |   |   |   | Good sign-in Thu May 7 19:22:00 Central (Fri May 8 00:22:00 UTC) from a US internet provider, likely the bidder. |
| B-12636 | 2026-05-06 09:19 | 2026-05-06 14:19 | 198.51.100.48 | 882656 |   |   |   | 882658<br>Wed May 6 09:19:43 Central<br>Wed May 6 14:19:43 UTC | No later use in the log. |
| B-12943 | 2026-05-06 11:49 | 2026-05-06 16:49 | 203.0.113.94 | 882945 |   |   |   |   | Good sign-in Thu May 7 17:55:47 Central (Thu May 7 22:55:47 UTC) from a US internet provider, likely the bidder. |
| B-14329 | 2026-05-06 14:08 | 2026-05-06 19:08 | 203.0.113.165 | 883212 | 885164<br>Thu May 7 14:27:48 Central<br>Thu May 7 19:27:48 UTC | 885168<br>Thu May 7 14:29:24 Central<br>Thu May 7 19:29:24 UTC |   | 885166<br>Thu May 7 14:28:17 Central<br>Thu May 7 19:28:17 UTC | Good sign-in Sat May 9 08:14:09 Central (13:14:09 UTC) from a US internet provider, likely the bidder. The changed email was still on the account at the end of the log. |
| B-10597 | 2026-05-06 17:39 | 2026-05-06 22:39 | 198.51.100.191 | 883601 |   |   |   |   | Good sign-in Thu May 7 20:09:18 Central (Fri May 8 01:09:18 UTC) from a US internet provider, likely the bidder. |
| B-12341 | 2026-05-06 20:50 | 2026-05-07 01:50 | 198.51.100.114 | 883954 |   | 883956<br>Wed May 6 20:50:55 Central<br>Thu May 7 01:50:55 UTC |   |   | No later use in the log. The changed email was still on the account at the end of the log. |
| B-14436 | 2026-05-07 00:16 | 2026-05-07 05:16 | 198.51.100.92 | 884286 |   |   |   |   | Good sign-in Sun May 10 15:37:46 Central (Sun May 10 20:37:46 UTC) from a US internet provider, likely the bidder. |
| B-10502 | 2026-05-07 03:40 | 2026-05-07 08:40 | 198.51.100.27 | 884565 |   |   |   |   | No later use in the log. |
| Every event on the nine accounts, May 4 to 10 |   |   |   |   |   |   |   |   |   |
| Bidder | Time (Central) | Time (UTC) | Source | Event ID | Event | Detail | Country, network, type | Who, going by address |   |
| B-11481 | 2026-05-04 19:12 | 2026-05-05 00:12 | 198.19.194.230 | 881464 | login\_ok |   | US, AS64497, isp | Likely the bidder |   |
| B-11481 | 2026-05-06 03:00 | 2026-05-06 08:00 | 203.0.113.151 | 882029 | login\_ok |   | DE, AS64502, hosting | Intruder |   |
| B-11481 | 2026-05-06 03:01 | 2026-05-06 08:01 | 203.0.113.151 | 882030 | email\_change |   | DE, AS64502, hosting | Intruder |   |
| B-11481 | 2026-05-06 03:01 | 2026-05-06 08:01 | 203.0.113.151 | 882034 | password\_change | in\_session | DE, AS64502, hosting | Intruder |   |
| B-11481 | 2026-05-07 14:20 | 2026-05-07 19:20 | 203.0.113.199 | 885159 | login\_ok |   | DE, AS64502, hosting | Intruder |   |
| B-11481 | 2026-05-07 14:20 | 2026-05-07 19:20 | 203.0.113.199 | 885161 | payment\_page\_view |   | DE, AS64502, hosting | Intruder |   |
| B-11481 | 2026-05-07 18:41 | 2026-05-07 23:41 | 198.19.194.230 | 885516 | login\_fail | bad\_password | US, AS64497, isp | Likely the bidder |   |
| B-11481 | 2026-05-07 18:41 | 2026-05-07 23:41 | 198.19.194.230 | 885517 | login\_fail | bad\_password | US, AS64497, isp | Likely the bidder |   |
| B-11481 | 2026-05-07 18:42 | 2026-05-07 23:42 | 198.19.194.230 | 885519 | login\_fail | bad\_password | US, AS64497, isp | Likely the bidder |   |
| B-11481 | 2026-05-08 07:26 | 2026-05-08 12:26 | 198.19.194.230 | 886346 | login\_fail | bad\_password | US, AS64497, isp | Likely the bidder |   |
| B-11481 | 2026-05-08 07:26 | 2026-05-08 12:26 | 198.19.194.230 | 886347 | password\_reset\_request |   | US, AS64497, isp | Likely the bidder |   |
| B-10985 | 2026-05-05 12:03 | 2026-05-05 17:03 | 198.19.221.250 | 881669 | login\_ok |   | US, AS64497, isp | Likely the bidder |   |
| B-10985 | 2026-05-06 05:56 | 2026-05-06 10:56 | 198.51.100.127 | 882303 | login\_ok |   | NL, AS64501, hosting | Intruder |   |
| B-10985 | 2026-05-07 19:22 | 2026-05-08 00:22 | 198.19.221.250 | 885670 | login\_ok |   | US, AS64497, isp | Likely the bidder |   |
| B-12636 | 2026-05-04 20:31 | 2026-05-05 01:31 | 198.18.197.120 | 881490 | login\_ok |   | US, AS64496, isp | Likely the bidder |   |
| B-12636 | 2026-05-06 09:19 | 2026-05-06 14:19 | 198.51.100.48 | 882656 | login\_ok |   | NL, AS64501, hosting | Intruder |   |
| B-12636 | 2026-05-06 09:19 | 2026-05-06 14:19 | 198.51.100.48 | 882658 | payment\_page\_view |   | NL, AS64501, hosting | Intruder |   |
| B-12943 | 2026-05-06 11:49 | 2026-05-06 16:49 | 203.0.113.94 | 882945 | login\_ok |   | DE, AS64502, hosting | Intruder |   |
| B-12943 | 2026-05-07 17:55 | 2026-05-07 22:55 | 198.18.148.212 | 885383 | login\_ok |   | US, AS64497, isp | Likely the bidder |   |
| B-14329 | 2026-05-06 14:08 | 2026-05-06 19:08 | 203.0.113.165 | 883212 | login\_ok |   | DE, AS64502, hosting | Intruder |   |
| B-14329 | 2026-05-07 14:27 | 2026-05-07 19:27 | 203.0.113.199 | 885164 | login\_ok |   | DE, AS64502, hosting | Intruder |   |
| B-14329 | 2026-05-07 14:28 | 2026-05-07 19:28 | 203.0.113.199 | 885166 | payment\_page\_view |   | DE, AS64502, hosting | Intruder |   |
| B-14329 | 2026-05-07 14:29 | 2026-05-07 19:29 | 203.0.113.199 | 885168 | email\_change |   | DE, AS64502, hosting | Intruder |   |
| B-14329 | 2026-05-09 08:14 | 2026-05-09 13:14 | 198.18.195.252 | 886892 | login\_ok |   | US, AS64496, isp | Likely the bidder |   |
| B-10597 | 2026-05-06 17:39 | 2026-05-06 22:39 | 198.51.100.191 | 883601 | login\_ok |   | NL, AS64501, hosting | Intruder |   |
| B-10597 | 2026-05-07 20:09 | 2026-05-08 01:09 | 198.18.222.89 | 885889 | login\_ok |   | US, AS64496, isp | Likely the bidder |   |
| B-12341 | 2026-05-06 20:50 | 2026-05-07 01:50 | 198.51.100.114 | 883954 | login\_ok |   | NL, AS64501, hosting | Intruder |   |
| B-12341 | 2026-05-06 20:50 | 2026-05-07 01:50 | 198.51.100.114 | 883956 | email\_change |   | NL, AS64501, hosting | Intruder |   |
| B-14436 | 2026-05-07 00:16 | 2026-05-07 05:16 | 198.51.100.92 | 884286 | login\_ok |   | NL, AS64501, hosting | Intruder |   |
| B-14436 | 2026-05-10 15:37 | 2026-05-10 20:37 | 198.19.156.151 | 887710 | login\_ok |   | US, AS64498, isp | Likely the bidder |   |
| B-10502 | 2026-05-07 03:40 | 2026-05-07 08:40 | 198.51.100.27 | 884565 | login\_ok |   | NL, AS64501, hosting | Intruder |   |

**Sheet: WAF got through**

| PRA-SEC-2026-05  WAF requests that got through (check 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule families 930, 932, 941 and 942, score 5 or more, not blocked, answered 2xx or 5xx. 237 rows: 197 reported and 40 from the booked scan BLU-2605, not reported. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event ID | Time (Central) | Time (UTC) | Source | Country | ASN | Method | Request | Rule | Rule message | Score | Action | Status | Reply bytes | User agent | Reported? |
| W607104 | 2026-05-09 22:14 | 2026-05-10 03:14 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D8231--%20x | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6163 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607105 | 2026-05-09 22:14 | 2026-05-10 03:14 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D9937--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6184 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607106 | 2026-05-09 22:14 | 2026-05-10 03:14 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D1781--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6196 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607107 | 2026-05-09 22:14 | 2026-05-10 03:14 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%205127%3D5127%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6173 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607108 | 2026-05-09 22:14 | 2026-05-10 03:14 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20ORDER%20BY%209--%20x | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6135 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607109 | 2026-05-09 22:15 | 2026-05-10 03:15 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%3BSELECT%20PG\_SLEEP%285%29--&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6140 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607110 | 2026-05-09 22:15 | 2026-05-10 03:15 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D9096--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6134 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607111 | 2026-05-09 22:15 | 2026-05-10 03:15 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%203704%3D%28SELECT%203704%20FROM%20PG\_SLEEP%285%29%29--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6139 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607112 | 2026-05-09 22:15 | 2026-05-10 03:15 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%3BSELECT%20PG\_SLEEP%285%29-- | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6160 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607113 | 2026-05-09 22:15 | 2026-05-10 03:15 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%204871%3D%28SELECT%204871%20FROM%20PG\_SLEEP%285%29%29--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6193 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607114 | 2026-05-09 22:16 | 2026-05-10 03:16 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%3BSELECT%20PG\_SLEEP%285%29--&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6186 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607115 | 2026-05-09 22:16 | 2026-05-10 03:16 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D2406--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6145 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607116 | 2026-05-09 22:16 | 2026-05-10 03:16 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%29%20AND%201356%3D1363%20AND%20%28%27x%27%3D%27x | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6158 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607117 | 2026-05-09 22:16 | 2026-05-10 03:16 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%206623%3D6623%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6172 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607118 | 2026-05-09 22:17 | 2026-05-10 03:17 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%203158%3D%28SELECT%203158%20FROM%20PG\_SLEEP%285%29%29--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6140 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607119 | 2026-05-09 22:17 | 2026-05-10 03:17 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%207301%3D7301%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6181 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607120 | 2026-05-09 22:17 | 2026-05-10 03:17 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20ORDER%20BY%202--%20x | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6129 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607121 | 2026-05-09 22:18 | 2026-05-10 03:18 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20UNION%20ALL%20SELECT%20NULL%2CNULL%2CNULL%2C2575--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6129 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607122 | 2026-05-09 22:19 | 2026-05-10 03:19 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20UNION%20ALL%20SELECT%20NULL%2CNULL%2CNULL%2C2554--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6132 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607123 | 2026-05-09 22:19 | 2026-05-10 03:19 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%208670%3D8677%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6179 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607124 | 2026-05-09 22:19 | 2026-05-10 03:19 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%29%20AND%208052%3D8059%20AND%20%28%27x%27%3D%27x | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6182 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607125 | 2026-05-09 22:19 | 2026-05-10 03:19 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%202548%3D%28SELECT%202548%20FROM%20PG\_SLEEP%285%29%29--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6127 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607126 | 2026-05-09 22:20 | 2026-05-10 03:20 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%204--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607127 | 2026-05-09 22:20 | 2026-05-10 03:20 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%208--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6195 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607128 | 2026-05-09 22:20 | 2026-05-10 03:20 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%3BSELECT%20PG\_SLEEP%285%29-- | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6122 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607129 | 2026-05-09 22:20 | 2026-05-10 03:20 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%201271%3D1271%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6134 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607130 | 2026-05-09 22:20 | 2026-05-10 03:20 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%204--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6124 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607131 | 2026-05-09 22:20 | 2026-05-10 03:20 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%204014%3D4014%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6146 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607132 | 2026-05-09 22:21 | 2026-05-10 03:21 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%29%20AND%202883%3D2890%20AND%20%28%27x%27%3D%27x | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6151 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607133 | 2026-05-09 22:21 | 2026-05-10 03:21 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%207--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6145 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607134 | 2026-05-09 22:21 | 2026-05-10 03:21 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%207--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6142 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607135 | 2026-05-09 22:21 | 2026-05-10 03:21 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D1463--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6140 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607136 | 2026-05-09 22:21 | 2026-05-10 03:21 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D4465--%20x | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6191 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607137 | 2026-05-09 22:22 | 2026-05-10 03:22 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%204--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6193 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607138 | 2026-05-09 22:22 | 2026-05-10 03:22 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D5337--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607139 | 2026-05-09 22:22 | 2026-05-10 03:22 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%3BSELECT%20PG\_SLEEP%285%29--&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607140 | 2026-05-09 22:22 | 2026-05-10 03:22 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20AND%206793%3D%28SELECT%206793%20FROM%20PG\_SLEEP%285%29%29--%20x | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6142 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607141 | 2026-05-09 22:23 | 2026-05-10 03:23 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20UNION%20ALL%20SELECT%20NULL%2CNULL%2CNULL%2C6562--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6136 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607142 | 2026-05-09 22:23 | 2026-05-10 03:23 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%204095%3D4095%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6131 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607143 | 2026-05-09 22:23 | 2026-05-10 03:23 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%2011--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6122 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607144 | 2026-05-09 22:23 | 2026-05-10 03:23 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D8697--%20x | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607145 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%206--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6122 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607146 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%204792%3D%28SELECT%204792%20FROM%20PG\_SLEEP%285%29%29--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607147 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%3BSELECT%20PG\_SLEEP%285%29--&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6125 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607148 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D9150--%20x | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607149 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%2014--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6179 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607150 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%20CAST%28%28CHR%28113%29%7C%7CCHR%28112%29%29%20AS%20NUMERIC%29%3D5058--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6133 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607151 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%3BSELECT%20PG\_SLEEP%285%29--&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6119 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607152 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%29%20AND%207247%3D7247%20AND%20%28%27x%27%3D%27x | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 500 | 1211 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607153 | 2026-05-09 22:24 | 2026-05-10 03:24 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%202499%3D2506%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6122 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607154 | 2026-05-09 22:25 | 2026-05-10 03:25 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%29%20AND%206332%3D6339%20AND%20%28%27x%27%3D%27x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6138 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607155 | 2026-05-09 22:25 | 2026-05-10 03:25 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20AND%207427%3D%28SELECT%207427%20FROM%20PG\_SLEEP%285%29%29--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6152 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607156 | 2026-05-09 22:25 | 2026-05-10 03:25 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow&amp;cat=tillage%27%20ORDER%20BY%204--%20x | 942100 | SQL Injection Attack Detected via libinjection | 10 | passed | 200 | 6142 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607157 | 2026-05-09 22:26 | 2026-05-10 03:26 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20UNION%20ALL%20SELECT%20NULL%2CNULL%2CNULL%2C4923--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6193 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607158 | 2026-05-09 22:26 | 2026-05-10 03:26 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20ORDER%20BY%2013--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 15 | passed | 200 | 6186 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |
| W607159 | 2026-05-09 22:26 | 2026-05-10 03:26 | 203.0.113.26 | RO | AS64505 | GET | /lots/search?q=plow%27%20UNION%20ALL%20SELECT%20NULL%2CNULL%2CNULL%2C8239--%20x&amp;cat=tillage | 942100 | SQL Injection Attack Detected via libinjection | 20 | passed | 200 | 6121 | sqlmap/1.8.4#stable (https://sqlmap.org) | Yes, finding 3 |

… (181 more rows in the original file)

**Sheet: Timeline**

| PRA-SEC-2026-05  Timeline |   |   |   |   |   |
|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |
| In time order. Hourly samples and shipper rows use the hour or sample time. |   |   |   |   |   |
| Time (Central) | Time (UTC) | What happened | Log file | Event ID or row | Finding |
| 2026-05-06 01:12 | 2026-05-06 06:12 | First failed sign-in of the password attack | bidder\_auth | 881881 | 4 |
| 2026-05-06 03:00 | 2026-05-06 08:00 | Intruder signed in to B-11481 from 203.0.113.151 | bidder\_auth | 882029 | 1 |
| 2026-05-06 03:01 | 2026-05-06 08:01 | Intruder changed the email on B-11481 | bidder\_auth | 882030 | 1 |
| 2026-05-06 03:01 | 2026-05-06 08:01 | Intruder changed the password on B-11481 | bidder\_auth | 882034 | 1 |
| 2026-05-06 05:56 | 2026-05-06 10:56 | Intruder signed in to B-10985 from 198.51.100.127 | bidder\_auth | 882303 | 1 |
| 2026-05-06 09:19 | 2026-05-06 14:19 | Intruder signed in to B-12636 from 198.51.100.48 | bidder\_auth | 882656 | 1 |
| 2026-05-06 09:19 | 2026-05-06 14:19 | Intruder opened the card page on B-12636 | bidder\_auth | 882658 | 1 |
| 2026-05-06 11:49 | 2026-05-06 16:49 | Intruder signed in to B-12943 from 203.0.113.94 | bidder\_auth | 882945 | 1 |
| 2026-05-06 14:08 | 2026-05-06 19:08 | Intruder signed in to B-14329 from 203.0.113.165 | bidder\_auth | 883212 | 1 |
| 2026-05-06 17:39 | 2026-05-06 22:39 | Intruder signed in to B-10597 from 198.51.100.191 | bidder\_auth | 883601 | 1 |
| 2026-05-06 20:50 | 2026-05-07 01:50 | Intruder signed in to B-12341 from 198.51.100.114 | bidder\_auth | 883954 | 1 |
| 2026-05-06 20:50 | 2026-05-07 01:50 | Intruder changed the email on B-12341 | bidder\_auth | 883956 | 1 |
| 2026-05-07 00:16 | 2026-05-07 05:16 | Intruder signed in to B-14436 from 198.51.100.92 | bidder\_auth | 884286 | 1 |
| 2026-05-07 03:40 | 2026-05-07 08:40 | Intruder signed in to B-10502 from 198.51.100.27 | bidder\_auth | 884565 | 1 |
| 2026-05-07 05:38 | 2026-05-07 10:38 | Last failed sign-in of the password attack | bidder\_auth | 884757 | 4 |
| 2026-05-07 14:20 | 2026-05-07 19:20 | Intruder signed in to B-11481 from 203.0.113.199 | bidder\_auth | 885159 | 1 |
| 2026-05-07 14:20 | 2026-05-07 19:20 | Intruder opened the card page on B-11481 | bidder\_auth | 885161 | 1 |
| 2026-05-07 14:27 | 2026-05-07 19:27 | Intruder signed in to B-14329 from 203.0.113.199 | bidder\_auth | 885164 | 1 |
| 2026-05-07 14:28 | 2026-05-07 19:28 | Intruder opened the card page on B-14329 | bidder\_auth | 885166 | 1 |
| 2026-05-07 14:29 | 2026-05-07 19:29 | Intruder changed the email on B-14329 | bidder\_auth | 885168 | 1 |
| 2026-05-07 17:00 | 2026-05-07 22:00 | Online close opens, Spring Equipment Sale, 612 lots | change\_log | SALE 26-11 |   |
| 2026-05-07 18:41 | 2026-05-07 23:41 | B-11481 fails to sign in from its usual address, 198.19.194.230. First of 4 failures | bidder\_auth | 885516 | 1 |
| 2026-05-07 19:00 | 2026-05-08 | Shipper drops 904 of 23,675 lines in this hour (3.8%) | security\_health\_hourly | 2026-05-07 19:00 | 5 |
| 2026-05-07 20:00 | 2026-05-08 01:00 | Shipper drops 1,474 of 24,006 lines in this hour (6.1%) | security\_health\_hourly | 2026-05-07 20:00 | 5 |
| 2026-05-08 00:27 | 2026-05-08 05:27 | Last request the WAF blocked | waf\_events | W606635 | 2 |
| 2026-05-08 01:55 | 2026-05-08 06:55 | Last hourly sample with the WAF On | security\_health\_hourly | 2026-05-08 01:00 | 2 |
| 2026-05-08 02:31 | 2026-05-08 07:31 | modsecurity.conf replaced. The WAF module changed in the same second | aide\_daily | Report of 2026-05-08 04:00:02 | 2 |
| 2026-05-08 02:55 | 2026-05-08 07:55 | First hourly sample with the WAF in DetectionOnly | security\_health\_hourly | 2026-05-08 02:00 | 2 |
| 2026-05-08 03:00 | 2026-05-08 08:00 | First request scoring 5 or more that the WAF let through | waf\_events | W606639 | 2 |
| 2026-05-08 04:00 | 2026-05-08 09:00 | AIDE reports modsecurity.conf changed and modsecurity.conf.dpkg-old added | aide\_daily | Report of 2026-05-08 04:00:02 | 2 |
| 2026-05-08 07:26 | 2026-05-08 12:26 | Fourth failed sign-in to B-11481 from its usual address | bidder\_auth | 886346 | 1 |
| 2026-05-08 07:26 | 2026-05-08 12:26 | B-11481 asks for a reset link. It goes to the changed email | bidder\_auth | 886347 | 1 |
| 2026-05-09 22:14 | 2026-05-10 03:14 | First SQL injection request from 203.0.113.26 | waf\_events | W607104 | 3 |
| 2026-05-09 22:51 | 2026-05-10 03:51 | Last SQL injection request from 203.0.113.26, number 186 | waf\_events | W607291 | 3 |
| 2026-05-10 03:00 | 2026-05-10 08:00 | Bluestem’s booked scan starts (BLU-2605). 256 logged requests, all passed | waf\_events | W607340 |   |
| 2026-05-10 04:05 | 2026-05-10 09:05 | Last logged request from the booked scan | waf\_events | W607603 |   |
| 2026-05-10 13:40 | 2026-05-10 18:40 | First script injection request from 198.51.100.14 | waf\_events | W607696 | 3 |
| 2026-05-10 13:43 | 2026-05-10 18:43 | Last script injection request from 198.51.100.14, number 11 | waf\_events | W607707 | 3 |
| 2026-05-10 23:55 | 2026-05-11 04:55 | Last hourly sample. WAF still in DetectionOnly | security\_health\_hourly | 2026-05-10 23:00 | 2 |
| 2026-05-11 06:00 | 2026-05-11 11:00 | Exports pulled. Nothing on the server touched since, no bidder contacted | Joan Rahman, May 11 |   |   |

**Sheet: Hours over limit**

| PRA-SEC-2026-05  Hours over a limit (checks 1, 3 and 6) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |   |   |
| One line per clock hour. Each hour runs from the time shown. Check 3 counts every source. |   |   |   |   |   |   |   |
| Hour from (Central) | Hour from (UTC) | Check | What | Count | Out of | Percent | Finding |
| 2026-05-06 01:00 | 2026-05-06 06:00 | 3 | Failed sign-ins over attempts | 67 | 69 | 0.971 | 4 |
| 2026-05-06 02:00 | 2026-05-06 07:00 | 3 | Failed sign-ins over attempts | 78 | 78 | 1 | 4 |
| 2026-05-06 03:00 | 2026-05-06 08:00 | 3 | Failed sign-ins over attempts | 96 | 97 | 0.9897 | 4 |
| 2026-05-06 04:00 | 2026-05-06 09:00 | 3 | Failed sign-ins over attempts | 72 | 72 | 1 | 4 |
| 2026-05-06 05:00 | 2026-05-06 10:00 | 3 | Failed sign-ins over attempts | 102 | 106 | 0.9623 | 4 |
| 2026-05-06 06:00 | 2026-05-06 11:00 | 3 | Failed sign-ins over attempts | 88 | 97 | 0.9072 | 4 |
| 2026-05-06 07:00 | 2026-05-06 12:00 | 3 | Failed sign-ins over attempts | 101 | 116 | 0.8707 | 4 |
| 2026-05-06 08:00 | 2026-05-06 13:00 | 3 | Failed sign-ins over attempts | 75 | 94 | 0.7979 | 4 |
| 2026-05-06 09:00 | 2026-05-06 14:00 | 3 | Failed sign-ins over attempts | 95 | 111 | 0.8559 | 4 |
| 2026-05-06 10:00 | 2026-05-06 15:00 | 3 | Failed sign-ins over attempts | 93 | 112 | 0.8304 | 4 |
| 2026-05-06 11:00 | 2026-05-06 16:00 | 3 | Failed sign-ins over attempts | 74 | 95 | 0.7789 | 4 |
| 2026-05-06 12:00 | 2026-05-06 17:00 | 3 | Failed sign-ins over attempts | 100 | 117 | 0.8547 | 4 |
| 2026-05-06 13:00 | 2026-05-06 18:00 | 3 | Failed sign-ins over attempts | 96 | 107 | 0.8972 | 4 |
| 2026-05-06 14:00 | 2026-05-06 19:00 | 3 | Failed sign-ins over attempts | 94 | 109 | 0.8624 | 4 |
| 2026-05-06 15:00 | 2026-05-06 20:00 | 3 | Failed sign-ins over attempts | 84 | 100 | 0.84 | 4 |
| 2026-05-06 16:00 | 2026-05-06 21:00 | 3 | Failed sign-ins over attempts | 84 | 96 | 0.875 | 4 |
| 2026-05-06 17:00 | 2026-05-06 22:00 | 3 | Failed sign-ins over attempts | 103 | 121 | 0.8512 | 4 |
| 2026-05-06 18:00 | 2026-05-06 23:00 | 3 | Failed sign-ins over attempts | 73 | 89 | 0.8202 | 4 |
| 2026-05-06 19:00 | 2026-05-07 | 3 | Failed sign-ins over attempts | 103 | 125 | 0.824 | 4 |
| 2026-05-06 20:00 | 2026-05-07 01:00 | 3 | Failed sign-ins over attempts | 79 | 96 | 0.8229 | 4 |
| 2026-05-06 21:00 | 2026-05-07 02:00 | 3 | Failed sign-ins over attempts | 71 | 87 | 0.8161 | 4 |
| 2026-05-06 22:00 | 2026-05-07 03:00 | 3 | Failed sign-ins over attempts | 79 | 93 | 0.8495 | 4 |
| 2026-05-06 23:00 | 2026-05-07 04:00 | 3 | Failed sign-ins over attempts | 76 | 83 | 0.9157 | 4 |
| 2026-05-07 | 2026-05-07 05:00 | 3 | Failed sign-ins over attempts | 93 | 95 | 0.9789 | 4 |
| 2026-05-07 01:00 | 2026-05-07 06:00 | 3 | Failed sign-ins over attempts | 89 | 91 | 0.978 | 4 |
| 2026-05-07 02:00 | 2026-05-07 07:00 | 3 | Failed sign-ins over attempts | 65 | 65 | 1 | 4 |
| 2026-05-07 03:00 | 2026-05-07 08:00 | 3 | Failed sign-ins over attempts | 83 | 86 | 0.9651 | 4 |
| 2026-05-07 04:00 | 2026-05-07 09:00 | 3 | Failed sign-ins over attempts | 92 | 97 | 0.9485 | 4 |
| 2026-05-07 05:00 | 2026-05-07 10:00 | 3 | Failed sign-ins over attempts | 61 | 72 | 0.8472 | 4 |
| 2026-05-07 19:00 | 2026-05-08 | 6 | Log lines dropped over lines in | 904 | 23675 | 0.0382 | 5 |
| 2026-05-07 20:00 | 2026-05-08 01:00 | 6 | Log lines dropped over lines in | 1474 | 24006 | 0.0614 | 5 |
| 2026-05-08 02:00 | 2026-05-08 07:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 03:00 | 2026-05-08 08:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 04:00 | 2026-05-08 09:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 05:00 | 2026-05-08 10:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 06:00 | 2026-05-08 11:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 07:00 | 2026-05-08 12:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 08:00 | 2026-05-08 13:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 09:00 | 2026-05-08 14:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 10:00 | 2026-05-08 15:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 11:00 | 2026-05-08 16:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 12:00 | 2026-05-08 17:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 13:00 | 2026-05-08 18:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 14:00 | 2026-05-08 19:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 15:00 | 2026-05-08 20:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 16:00 | 2026-05-08 21:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 17:00 | 2026-05-08 22:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 18:00 | 2026-05-08 23:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 19:00 | 2026-05-09 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 20:00 | 2026-05-09 01:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 21:00 | 2026-05-09 02:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 22:00 | 2026-05-09 03:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-08 23:00 | 2026-05-09 04:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-09 | 2026-05-09 05:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-09 01:00 | 2026-05-09 06:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |
| 2026-05-09 02:00 | 2026-05-09 07:00 | 1 | WAF mode DetectionOnly |   |   |   | 2 |

… (45 more rows in the original file)

**Sheet: All ten checks**

| PRA-SEC-2026-05  All ten runbook checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |
| No. | Check | Limit | Result for the week | Over limit? | What we did with it |
| 1 | WAF mode | Any hour not On | 70 of 168 hours in DetectionOnly, from the Fri May 8 02:55 Central (07:55 UTC) sample | Yes | Finding 2 |
| 2 | Attack requests getting through | Families 930, 932, 941, 942. Score 5 or more, not blocked, answered 2xx or 5xx | 237 requests: 186 from 203.0.113.26, 11 from 198.51.100.14, 40 from the booked scan | Yes | 197 in finding 3. The 40 are counted, not reported |
| 3 | Login failures | Over 30% of attempts in any clock hour with 40 or more attempts | 29 hours in a row, Wed May 6 01:00 to Thu May 7 06:00 Central (06:00 to 11:00 UTC). 77.9% to 100%. Whole week: 2,935 of 5,680 attempts, 51.7% | Yes | Finding 4 |
| 4 | One source, many accounts | A source fails on 5 or more different logins in the week | 65 sources: 63 attack addresses, the office (5 logins) and the barn (14 logins) | Yes | 63 in finding 4. Office and barn counted, not reported |
| 5 | Sign-in from a source caught by check 4 | Any | 9 accounts from 9 of the 63 attack addresses. 203.0.113.199 signed in to 2 of the same 9 but is not itself over check 4 | Yes | Finding 1 |
| 6 | Log shipper | Over 1.0% of lines dropped in any clock hour | 2 hours: 3.8% and 6.1%, Thu May 7 19:00 to 21:00 Central (Fri May 8 00:00 to 02:00 UTC) | Yes | Finding 5 |
| 7 | WAF added latency, p95 | Over 150 ms for 3 hours in a row | 2 hours in a row over 150 ms: 168 and 182 ms, Thu May 7 19:00 and 20:00 Central (Fri May 8 00:00 and 01:00 UTC). The hour after was 117 ms | No | Not reported |
| 8 | Agent heartbeat | Gap over 900 s | Longest gap 347 s, in the hour from Tue May 5 21:00 Central (Wed May 6 02:00 UTC). The logged reboot, CH-121, was in that hour | No | Not reported |
| 9 | Blocklist feed | Over 26 hours old | Oldest 23 hours | No | Not reported |
| 10 | AIDE | Entry under /etc or /srv/www with no change log line | 2 entries: modsecurity.conf changed and modsecurity.conf.dpkg-old added, report of Fri May 8 04:00:02 Central (09:00:02 UTC). The 12 entries of Wed May 6 match CH-120 and the certbot line. Others were under /usr | Yes | Finding 2 |

**Sheet: Login events**

| PRA-SEC-2026-05  Every bidder\_auth event from the attack networks |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Times are given twice, in Central and in UTC. Central is UTC minus 5 hours. Period: Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC). |   |   |   |   |   |   |   |   |   |   |
| All rows from AS64501 and AS64502, from 64 addresses. 2,446 rows: 2,428 failed sign-ins (finding 4) and 18 intruder events (finding 1). A login that is not a bidder number shows as unknown: and a short hash. |   |   |   |   |   |   |   |   |   |   |
| Event ID | Time (Central) | Time (UTC) | Finding | Event | Bidder or login | Source | Country | ASN | Detail | User agent |
| 881881 | 2026-05-06 01:12 | 2026-05-06 06:12 | 4 | login\_fail | unknown:ac9cf1d8 | 198.51.100.144 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881882 | 2026-05-06 01:13 | 2026-05-06 06:13 | 4 | login\_fail | unknown:0f8eabfc | 203.0.113.147 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881883 | 2026-05-06 01:14 | 2026-05-06 06:14 | 4 | login\_fail | unknown:8eac9d03 | 198.51.100.127 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881884 | 2026-05-06 01:14 | 2026-05-06 06:14 | 4 | login\_fail | unknown:03104771 | 203.0.113.177 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881885 | 2026-05-06 01:16 | 2026-05-06 06:16 | 4 | login\_fail | unknown:77873674 | 198.51.100.197 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881886 | 2026-05-06 01:16 | 2026-05-06 06:16 | 4 | login\_fail | unknown:ab2a1808 | 203.0.113.137 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881888 | 2026-05-06 01:19 | 2026-05-06 06:19 | 4 | login\_fail | unknown:54ceb912 | 198.51.100.58 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881889 | 2026-05-06 01:19 | 2026-05-06 06:19 | 4 | login\_fail | unknown:7d5e6660 | 198.51.100.26 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881890 | 2026-05-06 01:20 | 2026-05-06 06:20 | 4 | login\_fail | unknown:3e9459d6 | 198.51.100.77 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881891 | 2026-05-06 01:21 | 2026-05-06 06:21 | 4 | login\_fail | B-10765 | 198.51.100.20 | NL | AS64501 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881892 | 2026-05-06 01:21 | 2026-05-06 06:21 | 4 | login\_fail | unknown:5ca4045f | 203.0.113.61 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881893 | 2026-05-06 01:22 | 2026-05-06 06:22 | 4 | login\_fail | B-14599 | 203.0.113.165 | DE | AS64502 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881894 | 2026-05-06 01:22 | 2026-05-06 06:22 | 4 | login\_fail | unknown:e918c0b5 | 198.51.100.150 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881895 | 2026-05-06 01:24 | 2026-05-06 06:24 | 4 | login\_fail | unknown:0fa6bca2 | 198.51.100.162 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881896 | 2026-05-06 01:25 | 2026-05-06 06:25 | 4 | login\_fail | unknown:c28097ad | 198.51.100.48 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881897 | 2026-05-06 01:25 | 2026-05-06 06:25 | 4 | login\_fail | unknown:17cc4efa | 198.51.100.151 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881898 | 2026-05-06 01:26 | 2026-05-06 06:26 | 4 | login\_fail | unknown:5c8f5ac0 | 198.51.100.157 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881899 | 2026-05-06 01:26 | 2026-05-06 06:26 | 4 | login\_fail | unknown:1368d271 | 203.0.113.176 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881900 | 2026-05-06 01:26 | 2026-05-06 06:26 | 4 | login\_fail | B-14452 | 203.0.113.173 | DE | AS64502 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881901 | 2026-05-06 01:26 | 2026-05-06 06:26 | 4 | login\_fail | unknown:5f40d4ee | 198.51.100.38 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881902 | 2026-05-06 01:27 | 2026-05-06 06:27 | 4 | login\_fail | unknown:9f7f230b | 198.51.100.65 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881903 | 2026-05-06 01:30 | 2026-05-06 06:30 | 4 | login\_fail | unknown:aa4b27d5 | 198.51.100.120 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881904 | 2026-05-06 01:31 | 2026-05-06 06:31 | 4 | login\_fail | B-11095 | 203.0.113.126 | DE | AS64502 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881905 | 2026-05-06 01:32 | 2026-05-06 06:32 | 4 | login\_fail | unknown:827ac818 | 198.51.100.94 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881906 | 2026-05-06 01:33 | 2026-05-06 06:33 | 4 | login\_fail | unknown:f8c024c4 | 198.51.100.37 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881907 | 2026-05-06 01:34 | 2026-05-06 06:34 | 4 | login\_fail | unknown:737e60bc | 198.51.100.47 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881909 | 2026-05-06 01:34 | 2026-05-06 06:34 | 4 | login\_fail | unknown:4aa83fb5 | 203.0.113.64 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881910 | 2026-05-06 01:35 | 2026-05-06 06:35 | 4 | login\_fail | unknown:06349be7 | 203.0.113.73 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881911 | 2026-05-06 01:35 | 2026-05-06 06:35 | 4 | login\_fail | unknown:6a0129d5 | 198.51.100.51 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881912 | 2026-05-06 01:36 | 2026-05-06 06:36 | 4 | login\_fail | unknown:85fd66c7 | 198.51.100.167 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881913 | 2026-05-06 01:37 | 2026-05-06 06:37 | 4 | login\_fail | B-10977 | 198.51.100.55 | NL | AS64501 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881914 | 2026-05-06 01:37 | 2026-05-06 06:37 | 4 | login\_fail | unknown:f03ac204 | 198.51.100.27 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881915 | 2026-05-06 01:41 | 2026-05-06 06:41 | 4 | login\_fail | unknown:85d0662a | 203.0.113.77 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881916 | 2026-05-06 01:41 | 2026-05-06 06:41 | 4 | login\_fail | unknown:aee65577 | 198.51.100.124 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881917 | 2026-05-06 01:42 | 2026-05-06 06:42 | 4 | login\_fail | unknown:2613c671 | 198.51.100.186 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881918 | 2026-05-06 01:42 | 2026-05-06 06:42 | 4 | login\_fail | B-10143 | 198.51.100.83 | NL | AS64501 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881919 | 2026-05-06 01:42 | 2026-05-06 06:42 | 4 | login\_fail | unknown:7a955634 | 203.0.113.160 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881920 | 2026-05-06 01:43 | 2026-05-06 06:43 | 4 | login\_fail | unknown:51da62a4 | 198.51.100.149 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881921 | 2026-05-06 01:43 | 2026-05-06 06:43 | 4 | login\_fail | unknown:a8a2b30f | 198.51.100.92 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881922 | 2026-05-06 01:43 | 2026-05-06 06:43 | 4 | login\_fail | B-10219 | 203.0.113.106 | DE | AS64502 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881923 | 2026-05-06 01:44 | 2026-05-06 06:44 | 4 | login\_fail | unknown:07eb1cd7 | 203.0.113.123 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881924 | 2026-05-06 01:44 | 2026-05-06 06:44 | 4 | login\_fail | unknown:1106a1dd | 198.51.100.118 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881925 | 2026-05-06 01:44 | 2026-05-06 06:44 | 4 | login\_fail | unknown:859371c7 | 203.0.113.149 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881926 | 2026-05-06 01:44 | 2026-05-06 06:44 | 4 | login\_fail | unknown:5410535e | 198.51.100.82 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881927 | 2026-05-06 01:44 | 2026-05-06 06:44 | 4 | login\_fail | unknown:e22cd461 | 198.51.100.105 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881928 | 2026-05-06 01:45 | 2026-05-06 06:45 | 4 | login\_fail | unknown:4dd26050 | 203.0.113.85 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881929 | 2026-05-06 01:45 | 2026-05-06 06:45 | 4 | login\_fail | unknown:5bbd5046 | 203.0.113.151 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881930 | 2026-05-06 01:45 | 2026-05-06 06:45 | 4 | login\_fail | unknown:011c945f | 198.51.100.114 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881931 | 2026-05-06 01:46 | 2026-05-06 06:46 | 4 | login\_fail | unknown:d2578a84 | 203.0.113.67 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881932 | 2026-05-06 01:46 | 2026-05-06 06:46 | 4 | login\_fail | unknown:784ef005 | 203.0.113.129 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881933 | 2026-05-06 01:47 | 2026-05-06 06:47 | 4 | login\_fail | unknown:4088f87e | 198.51.100.136 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881934 | 2026-05-06 01:48 | 2026-05-06 06:48 | 4 | login\_fail | B-14654 | 203.0.113.162 | DE | AS64502 | bad\_password | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881935 | 2026-05-06 01:49 | 2026-05-06 06:49 | 4 | login\_fail | unknown:2978e0c3 | 198.51.100.73 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881936 | 2026-05-06 01:50 | 2026-05-06 06:50 | 4 | login\_fail | unknown:85cfa318 | 203.0.113.94 | DE | AS64502 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881937 | 2026-05-06 01:51 | 2026-05-06 06:51 | 4 | login\_fail | unknown:445cd2fd | 198.51.100.95 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |
| 881938 | 2026-05-06 01:51 | 2026-05-06 06:51 | 4 | login\_fail | unknown:8350495d | 198.51.100.68 | NL | AS64501 | unknown\_login | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/109.0.0.0 Safari/537.36 |

… (2,390 more rows in the original file)

## PRA-SEC-2026-05\_notice.docx

[Open the file](output/PRA-SEC-2026-05_notice.docx) · Word document, 41 KB

| **Severity** | **Sev 1** (highest found)                                                             | **Date**    | Monday, May 11, 2026                                                                                                 |
|--------------|---------------------------------------------------------------------------------------|-------------|----------------------------------------------------------------------------------------------------------------------|
| **Period**   | Mon May 4 00:00 to Sun May 10 23:59 Central (Mon May 4 05:00 to Mon May 11 04:59 UTC) | **Systems** | bid.pondriverauction.com: bid app sign-in, WAF, log shipper                                                          |
| **From**     | Joan Rahman, office manager, Pond River Auction Co., Elkton, Kentucky                 | **To**      | Bluestem Information Security: Agnieszka Morris, lead; Timothy Singh, on call (bluestem-oncall@pondriverauction.com) |

Every time is Central first, then UTC. Central is UTC minus 5 hours. The evidence is in PRA-SEC-2026-05_evidence.xlsx.

#### Summary

During a password attack on May 6 and 7, someone else signed in to **nine bidder accounts**. They changed the email on three, the password on one, and opened the saved card page on three. We have not locked any of them. Separately, **the WAF stopped blocking early on Friday, May 8**, and was still not blocking at the last sample on Sunday night. Attack requests have reached the site since then, including 186 from an SQL injection tool on Saturday night. We don’t know whether any of them worked. We need the nine accounts locked and WAF blocking back on today.

#### Findings

##### Finding 1. Sev 1. Nine bidder accounts signed in to by someone else (check 5)

**When:** Wed May 6 03:00:41 (08:00:41 UTC) to Thu May 7 14:29:24 (19:29:24 UTC), the last activity seen.

**Logs show:** Nine of the addresses in finding 4 each signed in to one account. On May 7 a further address, 203.0.113.199, which had no failures and so was not caught by check 4, signed in to two of the same accounts, B-11481 at 14:20:16 (19:20:16 UTC) and B-14329 at 14:27:48 (19:27:48 UTC). In all: 11 sign-ins, 3 email changes, 1 password change and 3 card page views. After that, B-11481’s usual address failed to sign in four times and asked for a reset link on Fri May 8 at 07:26:43 (12:26:43 UTC, event 886347). The link goes to the email on the account, which the intruder had changed.

**Known:** the runbook has us treat all nine as accessed by someone else. No bidder has been asked to confirm it. **Evidence:** bidder_auth, 18 events, IDs in the accounts table. Times for each are on the Accounts sheet.

**Likely:** 203.0.113.199 is the same intruder. It has the same network (AS64502) and browser string, and it got in to B-11481 after the password was changed. The passwords probably came from a list stolen elsewhere, because none of the nine had a failed try from these addresses first. **Not known:** whether bids were placed from these accounts, and whether the sessions are still live.

##### Finding 2. Sev 2. WAF not blocking since Friday (checks 1 and 10)

**When:** File replaced Fri May 8 02:31:09 (07:31:09 UTC). First sample not On, 02:55 (07:55 UTC). **Still open** at the last sample, Sun May 10 23:55 (Mon May 11 04:55 UTC).

**Logs show:** 70 hourly samples in a row read DetectionOnly. AIDE shows /etc/nginx/modsecurity.conf changed, from 10,388 to 8,806 bytes, and modsecurity.conf.dpkg-old added. Neither has a change log line. Since then the WAF has passed all 1,103 requests that scored 5 or more, 256 of them from your booked scan (BLU-2605). The last block was W606635, Fri May 8 00:27:16 (05:27:16 UTC).

**Evidence:** security_health_hourly, rows 2026-05-08 02:00 to 2026-05-10 23:00. aide_daily, report of May 8 04:00:02 (09:00:02 UTC).

**Likely:** the nightly package upgrade put the package’s default file over ours. The WAF module changed in the same second. **Not known:** what the new file says. AIDE records that a file changed, not its text.

##### Finding 3. Sev 2. Attack requests answered by the site (check 2)

**SQL injection:** Sat May 9 22:14:08 to 22:51:33 (Sun May 10 03:14:08 to 03:51:33 UTC). 186 requests to /lots/search from 203.0.113.26, scoring 10 to 20 and naming the tool sqlmap. The site answered 200 to 163 and 500 to 23. **Evidence:** waf_events W607104 to W607291, except W607165 and W607194.

**Script injection:** Sun May 10 13:40:22 to 13:43:37 (18:40:22 to 18:43:37 UTC). 11 requests to /lots/search from 198.51.100.14, all scoring 10 and all answered 200. **Evidence:** waf_events W607696 to W607707, except W607704.

**Not known:** whether any query ran or any data came out. The 200 replies to the SQL tool were all 6,118 to 6,196 bytes, so there is no sign of bulk data in them, but that does not rule out a slow, blind extraction. Your booked scan had 40 requests answered in the same way. They are not counted here.

##### Finding 4. Sev 3. Password attack from 63 addresses (checks 3 and 4)

**When:** Wed May 6 01:12:37 (06:12:37 UTC) to Thu May 7 05:38:20 (10:38:20 UTC).

**Logs show:** 2,428 failed sign-ins. Each address failed on 37 to 39 different logins. 2,061 failures were on logins that are not bidder numbers and 367 were on 296 real ones. Failures from all sources ran at 77.9% to 100% in 29 clock hours in a row, from May 6 01:00 to May 7 06:00 (06:00 to 11:00 UTC). fail2ban banned none of the 63, because none failed more than twice in ten minutes.

**Evidence:** bidder_auth, events 881881 to 884757 from the 63 addresses, listed on the Login events sheet.

##### Finding 5. Sev 3. Log lines dropped during Thursday’s online close (check 6)

**When:** Thu May 7 19:00 to 21:00 (Fri May 8 00:00 to 02:00 UTC). **Logs show:** 904 of 23,675 lines dropped in the first hour (3.8%) and 1,474 of 24,006 in the second (6.1%). **Evidence:** security_health_hourly, rows 2026-05-07 19:00 and 20:00. **Not known:** what the 2,378 lines were. Events in those two hours may be missing from every export, including anything more the intruder did.

#### Accounts and sources affected

| **Bidder** | **First sign-in, Central** | **UTC**        | **Source**     | **Sign-in events** | **Email changed** | **Password changed** | **Card page opened** |
|------------|----------------------------|----------------|----------------|--------------------|-------------------|----------------------|----------------------|
| B-11481    | Wed May 6 03:00:41         | May 6 08:00:41 | 203.0.113.151  | 882029, 885159     | 882030            | 882034               | 885161               |
| B-10985    | Wed May 6 05:56:53         | May 6 10:56:53 | 198.51.100.127 | 882303             |                   |                      |                      |
| B-12636    | Wed May 6 09:19:05         | May 6 14:19:05 | 198.51.100.48  | 882656             |                   |                      | 882658               |
| B-12943    | Wed May 6 11:49:59         | May 6 16:49:59 | 203.0.113.94   | 882945             |                   |                      |                      |
| B-14329    | Wed May 6 14:08:04         | May 6 19:08:04 | 203.0.113.165  | 883212, 885164     | 885168            |                      | 885166               |
| B-10597    | Wed May 6 17:39:29         | May 6 22:39:29 | 198.51.100.191 | 883601             |                   |                      |                      |
| B-12341    | Wed May 6 20:50:03         | May 7 01:50:03 | 198.51.100.114 | 883954             | 883956            |                      |                      |
| B-14436    | Thu May 7 00:16:09         | May 7 05:16:09 | 198.51.100.92  | 884286             |                   |                      |                      |
| B-10502    | Thu May 7 03:40:56         | May 7 08:40:56 | 198.51.100.27  | 884565             |                   |                      |                      |

The card page shows the card brand, last four digits and billing address, not the full number. **Sources:** the 63 attack addresses (41 in AS64501, 22 in AS64502), 203.0.113.199, 203.0.113.26 and 198.51.100.14. All 66 are on the Source addresses sheet.

#### State now, and what we have and have not done

The logs stop at Sun May 10 23:59 (Mon May 11 04:59 UTC), so we can’t speak to anything later. At that point the WAF was still in DetectionOnly, and the three emails and one password had not been changed back. Nothing on the server has been touched since the exports were pulled at Mon May 11 06:00 (11:00 UTC).

**Done:** all ten runbook checks. Checks 7, 8 and 9 were within limits. **Not done:** we have not locked an account, reset a password, ended a session, blocked an address or contacted a bidder. We have not looked at the app or database logs, or at bids on the nine accounts.

#### What we need from Bluestem, most urgent first

1.  **Lock the nine accounts and end their sessions now.** Cancel any unused reset links. The emails on **B-11481, B-12341 and B-14329** must be put back before anyone sends a reset link, or the link goes to the intruder. Tell Peggy Gilbert when she can call the nine bidders and reset the accounts.

2.  **Turn WAF blocking back on today.** Check that the .dpkg-old copy matches the last good hash (on the Findings sheet), restore it, and confirm that a test attack gets a 403. Then stop package upgrades from replacing the file, set an alert for any mode but On, and send us the change log line.

3.  **Block the 66 sources.** Block by address, not by /24: your own scanner is in 198.51.100.0/24. Whether to block AS64501 and AS64502 outright is your decision. Every sign-in event from either one this week was part of this attack.

4.  **Find out whether the SQL injection worked.** Tell us whether to preserve the server first, and which app and database logs you want. We will pull them, and check bids on the nine accounts, when you say so.

5.  **Tell us which log lines were lost on Thursday,** whether they can be recovered, and what will stop it at the next online close.

6.  **Agree with Dwight Friedman** what the nine bidders are told, before anyone calls them.

Please confirm you have this notice, and tell us when items 1 and 2 are done, with the time in Central and UTC.

## security\_review\_log\_2026.xlsx

[Open the file](output/security_review_log_2026.xlsx) · Excel workbook, 9 KB

**Sheet: 2026**

| Pond River Auction Co.  Weekly security review log, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per week. Column meanings are on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Week starting (Mon) | WAF events | WAF blocked % | Login attempts | Login failed % | Bans: bidder-login | Bans: sshd | Worst hour, lines dropped % | Worst hour, WAF p95 ms | AIDE entries unexplained | Notice no. | Ours to fix | Remarks |
| 2026-01-05 | 1688 | 88.1 | 1904 | 14.2 | 1 | 22 | 0 | 61 | 0 |   |   | Scan Sunday |
| 2026-01-12 | 1921 | 86.4 | 2077 | 15.1 | 0 | 27 | 0 | 64 | 0 |   |   |   |
| 2026-01-19 | 1754 | 89 | 2160 | 14.8 | 2 | 19 | 0 | 66 | 0 | PRA-SEC-2026-01 |   | Agent heartbeat lost 2 h 10 min on Wed. Sev 3. Bluestem restarted it |
| 2026-01-26 | 1610 | 88.7 | 1893 | 13.9 | 0 | 24 | 0 | 58 | 0 |   |   | Ice storm, site quiet |
| 2026-02-02 | 1987 | 87.2 | 2245 | 15.5 | 1 | 31 | 0 | 70 | 0 |   |   | Scan Sunday |
| 2026-02-09 | 1799 | 88.9 | 2498 | 16 | 2 | 26 | 0.1 | 83 | 1 | PRA-SEC-2026-02 |   | modsecurity.conf edited by Bluestem Wed, not logged. Sev 2, closed same day. Bluestem now sends us a line for the change log |
| 2026-02-16 | 1702 | 89.4 | 2311 | 14.6 | 1 | 20 | 0 | 72 | 0 |   |   |   |
| 2026-02-23 | 1845 | 88.3 | 2760 | 15.3 | 0 | 28 | 0.2 | 90 | 0 |   |   | Online close Thu |
| 2026-03-02 | 2204 | 87.5 | 2688 | 15 | 3 | 23 | 0.2 | 88 | 0 |   |   | Scan Sunday |
| 2026-03-09 | 1760 | 89.1 | 2402 | 14.4 | 1 | 34 | 0 | 74 | 0 |   |   |   |
| 2026-03-16 | 1833 | 88 | 2955 | 16.2 | 2 | 25 | 0.4 | 101 | 0 |   | Bidder locked out by own retries, Peggy reset her | Online close Thu |
| 2026-03-23 | 1692 | 88.8 | 2516 | 14.9 | 0 | 21 | 0.1 | 79 | 0 | PRA-SEC-2026-03 |   | One source failed on 11 bidder numbers Tue, no sign-ins. Sev 3 for information |
| 2026-03-30 | 1904 | 87.9 | 2871 | 15.7 | 1 | 29 | 0.5 | 108 | 0 |   |   | Online close Thu |
| 2026-04-06 | 2251 | 86.8 | 2934 | 15.2 | 2 | 27 | 0.6 | 112 | 0 |   |   | Online close Thu. Scan Sunday |
| 2026-04-13 | 1777 | 88.5 | 2610 | 14.7 | 1 | 24 | 0.2 | 86 | 0 |   |   |   |
| 2026-04-20 | 1869 | 88.2 | 3122 | 16.1 | 3 | 30 | 0.8 | 121 | 0 |   | Reply to office on 942430 listing blocks | Online close Thu |
| 2026-04-27 | 1940 | 87.6 | 3207 | 15.9 | 2 | 22 | 0.9 | 127 | 0 | PRA-SEC-2026-04 |   | Blocklist feed 31 h old on Fri. Sev 3. Feed key renewed |
| 2026-05-04 | 2406 | 44.8 | 5680 | 51.7 | 4 | 26 | 6.1 | 182 | 2 | PRA-SEC-2026-05 | Dwight’s question: fail2ban banned the whole barn Wi-Fi twice Sat May 9, 08:11 to 08:41 and 09:45 to 10:15 Central (13:11 to 13:41 and 14:45 to 15:15 UTC). Each time, 5 wrong passwords in 10 min from 2 bidders on the one shared address. Barn moved to 192.0.2.77 on Thu and our ignore list does not … | Sev 1. Password attack Wed to Thu from 63 addresses. 9 bidder accounts signed in to, emails changed on 3. WAF stopped blocking Fri 02:31 Central (07:31 UTC), likely the nightly upgrade, still off Sun night. SQL injection tool got through Sat night, result not known. Shipper dropped lines Thu. … |

**Sheet: Columns**

| Column | Meaning |
|---|---|
| Week | Monday 00:00 to Sunday 23:59 Central |
| WAF events | All rows in the week's WAF export |
| WAF blocked % | Rows with action blocked, over all rows |
| Login attempts | login\_ok plus login\_fail rows in the bidder auth export |
| Login failed % | login\_fail rows over login attempts |
| Bans | Ban lines in fail2ban.log, by jail. Unban lines are not counted |
| Lines dropped % | Highest single hour: shipper\_lines\_dropped over shipper\_lines\_in |
| WAF p95 | Highest single hour of added latency |
| AIDE entries unexplained | Added, changed or removed entries under /etc or /srv/www with no change log line |
| Notice no. | PRA-SEC-year-number, if one went to Bluestem |
| Ours to fix | Anything that is the web developer's or the office's job, not Bluestem's |
| Remarks | Short. What a person reading next year needs |
