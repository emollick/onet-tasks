# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LPC\_intrusion\_findings.xlsx

[Open the file](output/LPC_intrusion_findings.xlsx) · Excel workbook, 48 KB

**Sheet: Who did it**

| Who was in the network, August 29 to September 8, 2026 |   |   |
|---|---|---|
| For Anthony Lopez, Janice Kim and the General Manager, Loup Prairie Cooperative. From Chidi Hart, Midlands Cooperative Data Services. Based on logs running through 9:00 AM Central on September 9, 2026. All times on this page are Central. |   |   |
| The logs point to Judith Henderson, the former Systems Administrator. Her last day was August 14, 2026.<br>All six break-ins came from one computer. That same computer had signed in to the co-op's remote access (VPN) as Judith three times in early August, from her home internet connection. The logs … |   |   |
| What happened |   |   |
| In short | It began Saturday night, August 29, a week before Labor Day weekend. The intruder got in six times through Monday night, September 7. They made an administrator account (helpdesk2), changed Tamika Lynch's password, opened 282 files, deleted 18 IT documents and cleared the Security log on the scale … |   |
| What ties Judith to it |   | Where it is in the logs |
| 1. The same computer | All six break-ins came from a desktop named DESKTOP-7QK4M1R. Its name, device ID and network card address match every time. Judith's account used that same desktop on August 6, 9 and 13, while she still worked here. No one else's account used it before the break-ins. Her exit checklist says she had … | VPN sessions sheet.<br>Firewall log, starting at lines 411, 593, 1012 (Judith) and 2103, 2573, 2693, 2791, 2824, 2888 (intruder). Exit checklist HR-14. |
| 2. The same home internet | The first break-in, on August 29, came from internet address 198.51.100.77. Seven of Judith's eight VPN sessions in August came from that address. It belongs to Loup Valley Fiber in Columbus, the company the co-op paid her home internet stipend for. | Firewall lines 2103-2119. Addresses sheet. Exit checklist HR-14. |
| 3. Her account was tried first | At 9:38 PM on August 29, someone at that address tried Judith's own account twice. It was refused because the account had been turned off. Four minutes later the same address got in with the scale vendor's account. | Firewall lines 2101, 2102, 2103. Domain controller lines 165-167. |
| 4. The passwords | The intruder used scalevendor and backupadm. The logs show no wrong-password tries on either one first. Your account list shows only Anthony and Judith knew the backupadm password. Neither password was changed when she left. | Domain controller lines 167, 168, 598, 600. Account list. Exit checklist HR-14. |
| 5. Others I checked | The scale vendor: all four of their visits match their tickets and came from their own laptop. Tamika: your list says her laptop stayed in her office all weekend, and the intruder changed her password the night before using her account. Anthony: he also knew the passwords, but all of his sessions … | VPN sessions sheet. Domain controller line 818. |
| How sure I am |   |   |
| Very sure | One computer made all six break-ins, and Judith's account used that computer before she left. |   |
| Fairly sure | The computer is her home desktop, and the August 29 break-in came from her home internet. Loup Valley Fiber can confirm or rule out the second point. |   |
| Likely, not proven | Judith was the person using it. The computer, the connection, her account and the passwords all point the same way, and I found nothing pointing to anyone else. |   |
| What the logs can't prove |   |   |
| Who was at the keyboard | Someone else in the home could have used the computer, or someone could have taken it over, bought it or copied its identity. The exit checklist does not record the home desktop's name or serial number. |   |
| Where the later visits came from | The other five break-ins came through HarborMask, a paid service that hides a customer's real address. Only the computer's identity ties those visits to the first one. The refused tries on September 8 recorded no computer at all. I tie them in because they used a HarborMask address and accounts … |   |
| What was kept or passed on | The logs show files being opened, not where they ended up. The three largest visits sent about 620, 192 and 84 million bytes to the intruder's computer. No one else's session topped 44 million, so copying is likely. |   |
| What we can't see | The scale server's Security log before 10:41 PM on September 7 is gone, so most of what was done on that server is unknown. Domain controller and file server logs start August 28. The logs do not show motive. |   |
| What I worked from | Filtered exports that Anthony pulled on September 9. All four log files match the hash values in his notes. I have not seen the full originals locked in Betty Mitchell's cabinet. |   |
| What would settle it |   |   |
| Records and the computer | Loup Valley Fiber's subscriber record for 198.51.100.77, HarborMask's customer records for the times on the Addresses sheet, and a forensic exam of the home desktop. |   |

**Sheet: VPN sessions**

| VPN sessions on scalevendor, helpdesk2, tlynch and jhenderson, August 1 to September 9, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 sessions: 6 intruder, 19 legitimate. Scalevendor had 8: 4 intruder and 4 by the vendor. Times are Central. "Legitimate" means the right person, on a known computer, with permission at the time. I did not review what they did while connected. The line numbers are in … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Account | Verdict | Start (Central) | End (Central) | Length | Outside address | Registered to | Computer | Data sent to computer (million bytes) | Why | Computer details (lines) | Start line | End line |
| 1 | scalevendor | INTRUDER | 2026-08-29 21:42 | 2026-08-29 22:05 | 0:23:14 | 198.51.100.77 | Loup Valley Fiber | DESKTOP-7QK4M1R | 8.8 | The desktop Judith's account used on Aug 6, 9 and 13, on the same home internet address. No vendor ticket. Started four minutes after two refused tries on jhenderson from this address. | 2105-2113 | 2115 | 2119 |
| 2 | scalevendor | INTRUDER | 2026-09-03 23:11 | 2026-09-03 23:49 | 0:38:42 | 203.0.113.41 | HarborMask Privacy Ltd | DESKTOP-7QK4M1R | 18.2 | Same desktop as Aug 29. No vendor ticket, 11 PM, and from a privacy service the vendor has never used. Went on to use backupadm. | 2575-2583 | 2585 | 2589 |
| 3 | scalevendor | INTRUDER | 2026-09-05 22:30 | 2026-09-06 01:52 | 3:21:33 | 203.0.113.41 | HarborMask Privacy Ltd | DESKTOP-7QK4M1R | 619.7 | Same desktop. No vendor ticket, late Saturday night, privacy service. Created helpdesk2 and opened 212 files during this session. | 2695-2703 | 2705 | 2718 |
| 4 | scalevendor | INTRUDER | 2026-09-07 22:14 | 2026-09-07 22:47 | 0:32:49 | 192.0.2.143 | HarborMask Privacy Ltd | DESKTOP-7QK4M1R | 10.8 | Same desktop. No vendor ticket, Labor Day night, privacy service. Deleted 18 files and cleared the scale server log during this session. | 2890-2898 | 2900 | 2904 |
| 5 | scalevendor | Legitimate | 2026-08-06 10:05 | 2026-08-06 10:52 | 0:47:28 | 203.0.113.194 | Hall County Scale &amp; Controls | HCSC-SUP02 | 33.4 | Vendor's own laptop (HCSC-SUP02). Matches ticket HC-26-3318 (10:00 AM). From the vendor's own office address in Grand Island. Connected only to the scale server. | 366-374 | 376 | 380 |
| 6 | scalevendor | Legitimate | 2026-08-19 13:21 | 2026-08-19 14:30 | 1:08:38 | 198.51.100.172 | Prairie Wireless | HCSC-SUP02 | 28.8 | Vendor's own laptop (HCSC-SUP02). Matches ticket HC-26-3377 (1:20 PM). Phone hotspot, as the ticket says: Arjun was on the road. Connected only to the scale server. | 1368-1376 | 1378 | 1382 |
| 7 | scalevendor | Legitimate | 2026-08-27 08:47 | 2026-08-27 09:16 | 0:29:36 | 203.0.113.194 | Hall County Scale &amp; Controls | HCSC-SUP02 | 19.7 | Vendor's own laptop (HCSC-SUP02). Matches ticket HC-26-3402 (8:45 AM). From the vendor's own office address in Grand Island. Connected only to the scale server. | 1914-1922 | 1924 | 1934 |
| 8 | scalevendor | Legitimate | 2026-09-02 09:16 | 2026-09-02 10:39 | 1:23:12 | 203.0.113.194 | Hall County Scale &amp; Controls | HCSC-SUP02 | 28.4 | Vendor's own laptop (HCSC-SUP02). Matches ticket HC-26-3421 (9:15 AM). From the vendor's own office address in Grand Island. Connected only to the scale server. | 2404-2412 | 2414 | 2418 |
| 9 | helpdesk2 | INTRUDER | 2026-09-06 23:05 | 2026-09-07 00:20 | 1:14:34 | 203.0.113.88 | HarborMask Privacy Ltd | DESKTOP-7QK4M1R | 192.2 | Same desktop. Nobody at the co-op made this account. The intruder created it during the visit the night before. | 2793-2801 | 2803 | 2809 |
| 10 | tlynch | INTRUDER | 2026-09-07 13:40 | 2026-09-07 14:31 | 0:51:32 | 203.0.113.88 | HarborMask Privacy Ltd | DESKTOP-7QK4M1R | 84.3 | Same desktop, not Tamika's laptop. Helpdesk2 had reset her password at 11:18 PM the night before. She was at the lake and her laptop was locked in her office. | 2826-2834 | 2836 | 2840 |
| 11 | tlynch | Legitimate | 2026-08-04 18:04 | 2026-08-04 18:55 | 0:50:40 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 19.7 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 245-253 | 255 | 259 |
| 12 | tlynch | Legitimate | 2026-08-11 18:58 | 2026-08-11 20:11 | 1:13:40 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 1.5 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 787-795 | 797 | 836 |
| 13 | tlynch | Legitimate | 2026-08-13 18:44 | 2026-08-13 19:54 | 1:10:51 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 13.9 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 997-1005 | 1007 | 1011 |
| 14 | tlynch | Legitimate | 2026-08-20 19:18 | 2026-08-20 19:47 | 0:28:48 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 11.6 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 1498-1506 | 1508 | 1512 |
| 15 | tlynch | Legitimate | 2026-08-27 19:06 | 2026-08-27 19:40 | 0:33:50 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 12.8 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 1947-1955 | 1957 | 1961 |
| 16 | tlynch | Legitimate | 2026-09-01 19:46 | 2026-09-01 20:50 | 1:03:45 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 9.8 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 2317-2325 | 2327 | 2347 |
| 17 | tlynch | Legitimate | 2026-09-03 18:19 | 2026-09-03 18:52 | 0:33:13 | 198.51.100.91 | Loup Valley Fiber | LPC-LT-031 | 4.6 | Tamika's issued laptop (LPC-LT-031), from her usual home internet address, in the evening. | 2510-2518 | 2520 | 2540 |
| 18 | jhenderson | Legitimate | 2026-08-03 19:14 | 2026-08-03 19:53 | 0:38:56 | 198.51.100.77 | Loup Valley Fiber | LPC-LT-009 | 15.2 | Judith still worked here. Her issued laptop (LPC-LT-009), from her home internet address. | 170-178 | 180 | 187 |
| 19 | jhenderson | Legitimate | 2026-08-05 20:02 | 2026-08-05 20:53 | 0:51:04 | 198.51.100.77 | Loup Valley Fiber | LPC-LT-009 | 16.5 | Judith still worked here. Her issued laptop (LPC-LT-009), from her home internet address. | 323-331 | 333 | 339 |
| 20 | jhenderson | Legitimate | 2026-08-06 21:20 | 2026-08-06 21:53 | 0:33:29 | 198.51.100.77 | Loup Valley Fiber | DESKTOP-7QK4M1R | 13.6 | Judith still worked here. Her home desktop was approved for VPN on 5/12/2025. This session links the desktop to her. | 413-421 | 423 | 431 |
| 21 | jhenderson | Legitimate | 2026-08-09 14:35 | 2026-08-09 15:50 | 1:14:44 | 198.51.100.77 | Loup Valley Fiber | DESKTOP-7QK4M1R | 16.6 | Judith still worked here. Her home desktop was approved for VPN on 5/12/2025. This session links the desktop to her. | 595-603 | 605 | 613 |
| 22 | jhenderson | Legitimate | 2026-08-10 12:11 | 2026-08-10 12:30 | 0:18:18 | 198.51.100.187 | Prairie Wireless | LPC-LT-009 | 11 | Judith still worked here. Her issued laptop (LPC-LT-009), on a mobile carrier address. | 689-697 | 699 | 715 |
| 23 | jhenderson | Legitimate | 2026-08-11 19:40 | 2026-08-11 20:07 | 0:27:20 | 198.51.100.77 | Loup Valley Fiber | LPC-LT-009 | 29.6 | Judith still worked here. Her issued laptop (LPC-LT-009), from her home internet address. | 802-810 | 812 | 833 |
| 24 | jhenderson | Legitimate | 2026-08-12 18:55 | 2026-08-12 19:39 | 0:44:19 | 198.51.100.77 | Loup Valley Fiber | LPC-LT-009 | 33.8 | Judith still worked here. Her issued laptop (LPC-LT-009), from her home internet address. | 908-916 | 918 | 924 |
| 25 | jhenderson | Legitimate | 2026-08-13 21:07 | 2026-08-13 22:09 | 1:02:07 | 198.51.100.77 | Loup Valley Fiber | DESKTOP-7QK4M1R | 23.7 | Judith still worked here. Her home desktop was approved for VPN on 5/12/2025. This session links the desktop to her. | 1014-1022 | 1024 | 1044 |
| Refused logins on these four accounts (not sessions, nobody got in) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Account | Verdict | Time (Central) | Reason in domain controller log |   | Outside address | Registered to | Why |   |   | Firewall log line |   |   |
| 1 | tlynch | Legitimate | 2026-08-11 18:21 | Before this log starts (8/28) |   | 198.51.100.91 | Loup Valley Fiber | Tamika's usual home internet address. She got in from there 37 minutes later. A typing mistake is the likely reason. |   |   | 784 |   |   |
| 2 | jhenderson | INTRUDER | 2026-08-29 21:38 | Account disabled |   | 198.51.100.77 | Loup Valley Fiber | Judith's home internet address, 15 days after her account was disabled. The intruder got in from here minutes later. |   |   | 2101 |   |   |
| 3 | jhenderson | INTRUDER | 2026-08-29 21:38 | Account disabled |   | 198.51.100.77 | Loup Valley Fiber | Judith's home internet address, 15 days after her account was disabled. The intruder got in from here minutes later. |   |   | 2102 |   |   |
| 4 | scalevendor | INTRUDER | 2026-09-08 22:03 | Account disabled |   | 203.0.113.41 | HarborMask Privacy Ltd | HarborMask address the intruder used on Sep 3 and 5. The account had been disabled that morning. |   |   | 2987 |   |   |
| 5 | scalevendor | INTRUDER | 2026-09-08 22:03 | Account disabled |   | 203.0.113.41 | HarborMask Privacy Ltd | HarborMask address the intruder used on Sep 3 and 5. The account had been disabled that morning. |   |   | 2988 |   |   |
| 6 | helpdesk2 | INTRUDER | 2026-09-08 22:05 | Account disabled |   | 203.0.113.41 | HarborMask Privacy Ltd | HarborMask address the intruder used on Sep 3 and 5. The account had been disabled that morning. |   |   | 2989 |   |   |
| 7 | tlynch | INTRUDER | 2026-09-08 22:06 | Wrong password |   | 203.0.113.41 | HarborMask Privacy Ltd | Same address, one minute after the last try. Her password had been reset that morning. |   |   | 2990 |   |   |
| The computers behind these accounts |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Computer |   |   | Make and model | Network card address | Device ID |   |   | Whose |   | Sessions |   |   |   |
| DESKTOP-7QK4M1R |   |   | Micro-Star International Co., Ltd. MS-7C56 | d8-bb-c1-4e-92-a6 | 5424F1B0021A7F023EDD2918F364E16B9FDF7B7C7411F4CA602E4BBAFAE94221 |   |   | Judith's account in August, then the intruder |   | jhenderson 3, scalevendor 4, helpdesk2 1, tlynch 1 |   |   |   |
| HCSC-SUP02 |   |   | LENOVO 21HD0063US | 6c-24-08-d3-7b-19 | 96F97F733AF6E17B12EA52814DB56BAB1D629A2BC8E4B7AA359D089F325F222C |   |   | Scale vendor, Hall County Scale &amp; Controls |   | scalevendor 4 |   |   |   |
| LPC-LT-031 |   |   | Dell Inc. Latitude 5450 | e4-54-e8-35-c1-5a | CF68E7251BFE259C0670DDD7C6551966D07C09F1DBAE7C438907E41ED4740F26 |   |   | Tamika Lynch, issued laptop |   | tlynch 7 |   |   |   |
| LPC-LT-009 |   |   | Dell Inc. Latitude 5440 | e4-54-e8-22-0d-48 | 64AE107EA76CF3ABAD75E998CAC8CF4BE86D9BA7E7A130876DF425C111E58F76 |   |   | Judith Henderson, issued laptop, returned 8/14 |   | jhenderson 5 |   |   |   |
| The firewall takes these details from the VPN software on each computer at login. They were identical in every session from the same computer. The VPN hands out inside addresses (10.20.50.x) again and again to different people, so I matched server log entries to sessions by time as well as address. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Timeline**

| What the intruder did, first try to last |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All times are Central. Line numbers count from the top of each file as delivered, and in the CSV files the header is line 1. Record numbers are the Windows event record IDs. The firewall log has no record numbers, and its own times are UTC (Central plus 5 hours). |   |   |   |   |   |   |   |   |   |
| # | Visit | Time (Central) | Until | Account used | Where | What the intruder did | Log file | Line | Record number |
| 1 | First tries | 2026-08-29 21:38 |   | jhenderson | VPN, from 198.51.100.77 | Tried to sign in to the VPN with Judith's account. Refused: the account was disabled. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2101 |   |
| 2 | First tries | 2026-08-29 21:38 |   | jhenderson | VPN, from 198.51.100.77 | Tried to sign in to the VPN with Judith's account. Refused again. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2102 |   |
| 3 | Visit 1 | 2026-08-29 21:42 |   | scalevendor | VPN, from 198.51.100.77 | Got in through the VPN with the scale vendor's account, from Judith's home internet address. Computer: DESKTOP-7QK4M1R. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2115 |   |
| 4 | Visit 1 | 2026-08-29 21:43 |   | scalevendor | LPSCALE01 (scale server) | Opened a remote desktop on the scale server. What was done there is unknown because that log was later cleared. | LPSCALE01\_Events.csv | 42 | 889 |
| 5 | Visit 1 | 2026-08-29 22:03 |   | scalevendor | LPSCALE01 (scale server) | Signed out of the scale server. | LPSCALE01\_Events.csv | 44 | 891 |
| 6 | Visit 1 | 2026-08-29 22:05 |   | scalevendor | VPN, from 198.51.100.77 | Disconnected from the VPN. 8.8 million bytes had been sent to the intruder's computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2119 |   |
| 7 | Visit 2 | 2026-09-03 23:11 |   | scalevendor | VPN, from 203.0.113.41 | Got in with the scale vendor's account, now through the HarborMask privacy service. Same computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2585 |   |
| 8 | Visit 2 | 2026-09-03 23:12 |   | scalevendor | LPSCALE01 (scale server) | Opened a remote desktop on the scale server. | LPSCALE01\_Events.csv | 52 | 899 |
| 9 | Visit 2 | 2026-09-03 23:15 |   | scalevendor | LPSCALE01 (scale server) | From the scale server, started a remote desktop connection to the domain controller. | LPSCALE01\_Events.csv | 81 | 2166 |
| 10 | Visit 2 | 2026-09-03 23:16 |   | backupadm | LPDC01 (domain controller) | Signed in to the domain controller with the backup job's account, which has full administrator rights. | LPDC01\_Security.csv | 600 | 88132790 |
| 11 | Visit 2 | 2026-09-03 23:21 |   | backupadm | LPFS01 (file server) | Connected to the file server from the domain controller. | LPFS01\_Security.csv | 1218 | 41102013 |
| 12 | Visit 2 | 2026-09-03 23:21 | 2026-09-03 23:27 | backupadm | LPFS01 (file server) | Looked through 9 folders in Merchandising (contracts, customer lists), Accounting (patronage) and IT (network documents). | LPFS01\_Security.csv | 1222-1230 | 41102077-41102322 |
| 13 | Visit 2 | 2026-09-03 23:28 |   | backupadm | LPFS01 (file server) | Opened IT\\Network Docs\\Server List.xlsx. | LPFS01\_Security.csv | 1231 | 41102349 |
| 14 | Visit 2 | 2026-09-03 23:30 |   | backupadm | LPFS01 (file server) | Opened IT\\Network Docs\\LPFS01 Shares and Permissions.xlsx. | LPFS01\_Security.csv | 1232 | 41102379 |
| 15 | Visit 2 | 2026-09-03 23:32 |   | backupadm | LPFS01 (file server) | Opened IT\\Network Docs\\VPN Setup - Staff and Vendors.docx. | LPFS01\_Security.csv | 1233 | 41102382 |
| 16 | Visit 2 | 2026-09-03 23:45 |   | backupadm | LPFS01 (file server) | Disconnected from the file server. | LPFS01\_Security.csv | 1234 | 41102413 |
| 17 | Visit 2 | 2026-09-03 23:46 |   | backupadm | LPDC01 (domain controller) | Signed out of the domain controller. | LPDC01\_Security.csv | 603 | 88132834 |
| 18 | Visit 2 | 2026-09-03 23:48 |   | scalevendor | LPSCALE01 (scale server) | Signed out of the scale server. | LPSCALE01\_Events.csv | 54 | 901 |
| 19 | Visit 2 | 2026-09-03 23:49 |   | scalevendor | VPN, from 203.0.113.41 | Disconnected from the VPN. 18.2 million bytes had been sent to the intruder's computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2589 |   |
| 20 | Visit 3 | 2026-09-05 22:30 |   | scalevendor | VPN, from 203.0.113.41 | Got in with the scale vendor's account. Same computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2705 |   |
| 21 | Visit 3 | 2026-09-05 22:31 |   | scalevendor | LPSCALE01 (scale server) | Opened a remote desktop on the scale server. | LPSCALE01\_Events.csv | 55 | 902 |
| 22 | Visit 3 | 2026-09-05 22:40 |   | scalevendor | LPSCALE01 (scale server) | From the scale server, started a remote desktop connection to the domain controller. | LPSCALE01\_Events.csv | 82 | 2167 |
| 23 | Visit 3 | 2026-09-05 22:41 |   | backupadm | LPDC01 (domain controller) | Signed in to the domain controller with the backup job's account. | LPDC01\_Security.csv | 738 | 88135554 |
| 24 | Visit 3 | 2026-09-05 22:49 |   | backupadm | LPDC01 (domain controller) | Created the account helpdesk2, display name "Help Desk". | LPDC01\_Security.csv | 740 | 88135607 |
| 25 | Visit 3 | 2026-09-05 22:49 |   | backupadm | LPDC01 (domain controller) | Set the password on helpdesk2. | LPDC01\_Security.csv | 741 | 88135618 |
| 26 | Visit 3 | 2026-09-05 22:49 |   | backupadm | LPDC01 (domain controller) | Turned helpdesk2 on. | LPDC01\_Security.csv | 742 | 88135645 |
| 27 | Visit 3 | 2026-09-05 22:50 |   | backupadm | LPDC01 (domain controller) | Added helpdesk2 to Domain Admins, giving it full control of the network. | LPDC01\_Security.csv | 743 | 88135666 |
| 28 | Visit 3 | 2026-09-05 22:51 |   | backupadm | LPDC01 (domain controller) | Added helpdesk2 to VPN Users, so it could connect from outside. | LPDC01\_Security.csv | 744 | 88135691 |
| 29 | Visit 3 | 2026-09-05 22:56 |   | backupadm | LPDC01 (domain controller) | Signed out of the domain controller. | LPDC01\_Security.csv | 745 | 88135698 |
| 30 | Visit 3 | 2026-09-05 22:58 |   | scalevendor | LPSCALE01 (scale server) | Signed out of the scale server. | LPSCALE01\_Events.csv | 57 | 904 |
| 31 | Visit 3 | 2026-09-05 23:07 |   | backupadm | LPFS01 (file server) | Connected to the file server with the backup job's account, straight from the intruder's computer over the VPN. | LPFS01\_Security.csv | 1465 | 41107354 |
| 32 | Visit 3 | 2026-09-05 23:08 |   | backupadm | LPFS01 (file server) | Opened the Merchandising customer lists folder. | LPFS01\_Security.csv | 1468 | 41107425 |
| 33 | Visit 3 | 2026-09-05 23:09 | 2026-09-05 23:12 | backupadm | LPFS01 (file server) | Opened 5 producer and customer lists listed on the Files sheet. | LPFS01\_Security.csv | 1469-1473 | 41107451-41107483 |
| 34 | Visit 3 | 2026-09-05 23:14 |   | backupadm | LPFS01 (file server) | Opened the 2026 grain contracts folder. | LPFS01\_Security.csv | 1474 | 41107499 |
| 35 | Visit 3 | 2026-09-05 23:15 | 2026-09-06 00:38 | backupadm | LPFS01 (file server) | Opened 129 grain contracts from 2026, one after another. | LPFS01\_Security.csv | 1475-1603 | 41107520-41109919 |
| 36 | Visit 3 | 2026-09-06 00:41 |   | backupadm | LPFS01 (file server) | Opened the 2025 grain contracts folder. | LPFS01\_Security.csv | 1604 | 41109926 |
| 37 | Visit 3 | 2026-09-06 00:42 | 2026-09-06 01:31 | backupadm | LPFS01 (file server) | Opened 78 grain contracts from 2025, one after another. The normal nightly backup also ran on backupadm at 1:00 AM. Its lines (1636-1643) fall inside this stretch and are not the intruder's. | LPFS01\_Security.csv | 1605-1690 | 41109958-41111752 |
| 38 | Visit 3 | 2026-09-06 01:48 |   | backupadm | LPFS01 (file server) | Disconnected from the file server. | LPFS01\_Security.csv | 1692 | 41111820 |
| 39 | Visit 3 | 2026-09-06 01:52 |   | scalevendor | VPN, from 203.0.113.41 | Disconnected from the VPN. 619.7 million bytes had been sent to the intruder's computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2718 |   |
| 40 | Visit 4 | 2026-09-06 23:05 |   | helpdesk2 | VPN, from 203.0.113.88 | Got in with helpdesk2, the account made the night before. Same computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2803 |   |
| 41 | Visit 4 | 2026-09-06 23:11 |   | helpdesk2 | LPDC01 (domain controller) | Opened a remote desktop on the domain controller, straight from the VPN. | LPDC01\_Security.csv | 816 | 88137003 |
| 42 | Visit 4 | 2026-09-06 23:18 |   | helpdesk2 | LPDC01 (domain controller) | Reset Tamika Lynch's password. | LPDC01\_Security.csv | 818 | 88137072 |
| 43 | Visit 4 | 2026-09-06 23:28 |   | helpdesk2 | LPDC01 (domain controller) | Signed out of the domain controller. | LPDC01\_Security.csv | 819 | 88137110 |
| 44 | Visit 4 | 2026-09-06 23:32 |   | helpdesk2 | LPFS01 (file server) | Connected to the file server with helpdesk2. | LPFS01\_Security.csv | 1734 | 41112674 |
| 45 | Visit 4 | 2026-09-06 23:33 | 2026-09-06 23:33 | helpdesk2 | LPFS01 (file server) | Opened the patronage folder and the 2025 tax form (1099-PATR) folder. | LPFS01\_Security.csv | 1736-1737 | 41112695-41112725 |
| 46 | Visit 4 | 2026-09-06 23:34 | 2026-09-07 00:02 | helpdesk2 | LPFS01 (file server) | Opened 36 batches of 2025 1099-PATR tax forms. | LPFS01\_Security.csv | 1738-1773 | 41112754-41113494 |
| 47 | Visit 4 | 2026-09-07 00:03 | 2026-09-07 00:05 | helpdesk2 | LPFS01 (file server) | Opened 5 member equity and payout spreadsheets, including Member Master with TIN (taxpayer ID numbers). | LPFS01\_Security.csv | 1774-1778 | 41113507-41113561 |
| 48 | Visit 4 | 2026-09-07 00:16 |   | helpdesk2 | LPFS01 (file server) | Disconnected from the file server. | LPFS01\_Security.csv | 1779 | 41113579 |
| 49 | Visit 4 | 2026-09-07 00:20 |   | helpdesk2 | VPN, from 203.0.113.88 | Disconnected from the VPN. 192.2 million bytes had been sent to the intruder's computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2809 |   |
| 50 | Visit 5 | 2026-09-07 13:40 |   | tlynch | VPN, from 203.0.113.88 | Got in as Tamika Lynch, with the password set the night before. Same computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2836 |   |
| 51 | Visit 5 | 2026-09-07 13:40 |   | tlynch | LPFS01 (file server) | Connected to the file server as Tamika. | LPFS01\_Security.csv | 1789 | 41113796 |
| 52 | Visit 5 | 2026-09-07 13:41 |   | tlynch | LPFS01 (file server) | Opened Tamika's personal folder. | LPFS01\_Security.csv | 1792 | 41113868 |
| 53 | Visit 5 | 2026-09-07 13:42 | 2026-09-07 13:45 | tlynch | LPFS01 (file server) | Opened 4 of Tamika's personal working files. | LPFS01\_Security.csv | 1793-1796 | 41113903-41113975 |
| 54 | Visit 5 | 2026-09-07 13:46 | 2026-09-07 14:08 | tlynch | LPFS01 (file server) | Opened 20 daily grain position reports, August 10 to September 4. | LPFS01\_Security.csv | 1797-1816 | 41113985-41114363 |
| 55 | Visit 5 | 2026-09-07 14:10 | 2026-09-07 14:11 | tlynch | LPFS01 (file server) | Opened 2 basis sheets (weeks 35 and 36). | LPFS01\_Security.csv | 1817-1818 | 41114376-41114411 |
| 56 | Visit 5 | 2026-09-07 14:30 |   | tlynch | LPFS01 (file server) | Disconnected from the file server. | LPFS01\_Security.csv | 1819 | 41114429 |
| 57 | Visit 5 | 2026-09-07 14:31 |   | tlynch | VPN, from 203.0.113.88 | Disconnected from the VPN. 84.3 million bytes had been sent to the intruder's computer. | LPC-FW01\_asa\_syslog\_20260801-20260909.log | 2840 |   |

… (20 more rows in the original file)

**Sheet: Files**

| Files the intruder opened or deleted on LPFS01 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 300 entries: 282 opened and 18 deleted, covering 297 different files (three were opened on September 3 and deleted on September 7). By visit: 3 opened on Sep 3, 212 on Sep 5-6, 41 on Sep 6-7, 26 on Sep 7, and 18 deleted on Sep 7. Times are Central. Line and record numbers are in … |   |   |   |   |   |   |   |   |   |   |   |
| # | Time (Central) | Action | Account used | Share | Folder | File | Visit | Came from (inside address) | Note | Line | Record number |
| 1 | 2026-09-03 23:28 | Opened | backupadm | IT | Network Docs | Server List.xlsx | 2 | 10.20.1.10 |   | 1231 | 41102349 |
| 2 | 2026-09-03 23:30 | Opened | backupadm | IT | Network Docs | LPFS01 Shares and Permissions.xlsx | 2 | 10.20.1.10 |   | 1232 | 41102379 |
| 3 | 2026-09-03 23:32 | Opened | backupadm | IT | Network Docs | VPN Setup - Staff and Vendors.docx | 2 | 10.20.1.10 |   | 1233 | 41102382 |
| 4 | 2026-09-05 23:09 | Opened | backupadm | Merchandising | Customer Lists | Producers by Location 2026.xlsx | 3 | 10.20.50.34 |   | 1469 | 41107451 |
| 5 | 2026-09-05 23:10 | Opened | backupadm | Merchandising | Customer Lists | Top 100 Producers.xlsx | 3 | 10.20.50.34 |   | 1470 | 41107457 |
| 6 | 2026-09-05 23:10 | Opened | backupadm | Merchandising | Customer Lists | Producer Contacts - Merch.xlsx | 3 | 10.20.50.34 |   | 1471 | 41107461 |
| 7 | 2026-09-05 23:11 | Opened | backupadm | Merchandising | Customer Lists | Storage and DP Balances.xlsx | 3 | 10.20.50.34 |   | 1472 | 41107479 |
| 8 | 2026-09-05 23:12 | Opened | backupadm | Merchandising | Customer Lists | Lapsed Producers.xlsx | 3 | 10.20.50.34 |   | 1473 | 41107483 |
| 9 | 2026-09-05 23:15 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0404 Soybeans.pdf | 3 | 10.20.50.34 |   | 1475 | 41107520 |
| 10 | 2026-09-05 23:15 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0407 Wheat.pdf | 3 | 10.20.50.34 |   | 1476 | 41107536 |
| 11 | 2026-09-05 23:16 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0409 Corn.pdf | 3 | 10.20.50.34 |   | 1477 | 41107560 |
| 12 | 2026-09-05 23:17 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0413 Corn.pdf | 3 | 10.20.50.34 |   | 1478 | 41107586 |
| 13 | 2026-09-05 23:18 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0417 Corn.pdf | 3 | 10.20.50.34 |   | 1479 | 41107591 |
| 14 | 2026-09-05 23:19 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0418 Corn.pdf | 3 | 10.20.50.34 |   | 1480 | 41107593 |
| 15 | 2026-09-05 23:20 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0422 Soybeans.pdf | 3 | 10.20.50.34 |   | 1481 | 41107613 |
| 16 | 2026-09-05 23:20 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0426 Milo.pdf | 3 | 10.20.50.34 |   | 1482 | 41107629 |
| 17 | 2026-09-05 23:21 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0428 Wheat.pdf | 3 | 10.20.50.34 |   | 1483 | 41107636 |
| 18 | 2026-09-05 23:21 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0429 Soybeans.pdf | 3 | 10.20.50.34 |   | 1484 | 41107666 |
| 19 | 2026-09-05 23:22 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0433 Corn.pdf | 3 | 10.20.50.34 |   | 1485 | 41107681 |
| 20 | 2026-09-05 23:23 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0435 Corn.pdf | 3 | 10.20.50.34 |   | 1486 | 41107690 |
| 21 | 2026-09-05 23:24 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0437 Soybeans.pdf | 3 | 10.20.50.34 |   | 1487 | 41107721 |
| 22 | 2026-09-05 23:24 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0440 Wheat.pdf | 3 | 10.20.50.34 |   | 1488 | 41107748 |
| 23 | 2026-09-05 23:25 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0442 Soybeans.pdf | 3 | 10.20.50.34 |   | 1489 | 41107767 |
| 24 | 2026-09-05 23:25 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0444 Corn.pdf | 3 | 10.20.50.34 |   | 1490 | 41107783 |
| 25 | 2026-09-05 23:26 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0445 Soybeans.pdf | 3 | 10.20.50.34 |   | 1491 | 41107810 |
| 26 | 2026-09-05 23:27 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0447 Corn.pdf | 3 | 10.20.50.34 |   | 1492 | 41107814 |
| 27 | 2026-09-05 23:28 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0449 Soybeans.pdf | 3 | 10.20.50.34 |   | 1493 | 41107835 |
| 28 | 2026-09-05 23:28 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0453 Soybeans.pdf | 3 | 10.20.50.34 |   | 1494 | 41107851 |
| 29 | 2026-09-05 23:29 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0455 Soybeans.pdf | 3 | 10.20.50.34 |   | 1495 | 41107888 |
| 30 | 2026-09-05 23:30 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0456 Corn.pdf | 3 | 10.20.50.34 |   | 1496 | 41107928 |
| 31 | 2026-09-05 23:30 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0460 Milo.pdf | 3 | 10.20.50.34 |   | 1497 | 41107934 |
| 32 | 2026-09-05 23:31 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0462 Soybeans.pdf | 3 | 10.20.50.34 |   | 1498 | 41107937 |
| 33 | 2026-09-05 23:32 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0466 Corn.pdf | 3 | 10.20.50.34 |   | 1499 | 41107962 |
| 34 | 2026-09-05 23:33 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0469 Soybeans.pdf | 3 | 10.20.50.34 |   | 1500 | 41107965 |
| 35 | 2026-09-05 23:34 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0470 Soybeans.pdf | 3 | 10.20.50.34 |   | 1501 | 41108005 |
| 36 | 2026-09-05 23:34 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0473 Soybeans.pdf | 3 | 10.20.50.34 |   | 1502 | 41108015 |
| 37 | 2026-09-05 23:35 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0477 Corn.pdf | 3 | 10.20.50.34 |   | 1503 | 41108025 |
| 38 | 2026-09-05 23:36 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0481 Corn.pdf | 3 | 10.20.50.34 |   | 1504 | 41108058 |
| 39 | 2026-09-05 23:37 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0482 Soybeans.pdf | 3 | 10.20.50.34 |   | 1505 | 41108062 |
| 40 | 2026-09-05 23:37 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0486 Corn.pdf | 3 | 10.20.50.34 |   | 1506 | 41108077 |
| 41 | 2026-09-05 23:38 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0489 Corn.pdf | 3 | 10.20.50.34 |   | 1507 | 41108085 |
| 42 | 2026-09-05 23:38 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0491 Soybeans.pdf | 3 | 10.20.50.34 |   | 1508 | 41108100 |
| 43 | 2026-09-05 23:39 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0492 Corn.pdf | 3 | 10.20.50.34 |   | 1509 | 41108111 |
| 44 | 2026-09-05 23:39 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0493 Corn.pdf | 3 | 10.20.50.34 |   | 1510 | 41108121 |
| 45 | 2026-09-05 23:40 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0496 Soybeans.pdf | 3 | 10.20.50.34 |   | 1511 | 41108151 |
| 46 | 2026-09-05 23:41 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0499 Soybeans.pdf | 3 | 10.20.50.34 |   | 1512 | 41108177 |
| 47 | 2026-09-05 23:42 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0502 Corn.pdf | 3 | 10.20.50.34 |   | 1513 | 41108185 |
| 48 | 2026-09-05 23:42 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0505 Milo.pdf | 3 | 10.20.50.34 |   | 1514 | 41108199 |
| 49 | 2026-09-05 23:43 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0509 Corn.pdf | 3 | 10.20.50.34 |   | 1515 | 41108231 |
| 50 | 2026-09-05 23:44 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0510 Soybeans.pdf | 3 | 10.20.50.34 |   | 1516 | 41108251 |
| 51 | 2026-09-05 23:44 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0512 Corn.pdf | 3 | 10.20.50.34 |   | 1517 | 41108267 |
| 52 | 2026-09-05 23:45 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0515 Corn.pdf | 3 | 10.20.50.34 |   | 1518 | 41108279 |
| 53 | 2026-09-05 23:46 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0517 Corn.pdf | 3 | 10.20.50.34 |   | 1519 | 41108304 |
| 54 | 2026-09-05 23:46 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0521 Soybeans.pdf | 3 | 10.20.50.34 |   | 1520 | 41108309 |
| 55 | 2026-09-05 23:47 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0524 Soybeans.pdf | 3 | 10.20.50.34 |   | 1521 | 41108323 |
| 56 | 2026-09-05 23:48 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0525 Corn.pdf | 3 | 10.20.50.34 |   | 1522 | 41108345 |
| 57 | 2026-09-05 23:49 | Opened | backupadm | Merchandising | Contracts\\2026 | C26-0526 Corn.pdf | 3 | 10.20.50.34 |   | 1523 | 41108347 |

… (248 more rows in the original file)

**Sheet: Addresses**

| Outside addresses the intruder used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| For Janice Kim. Start and end times are UTC. Central is 5 hours earlier, so some dates differ from the other sheets. 4 addresses, 2 providers, 8 uses. Registration is from Anthony's lookup on September 9, 2026. The line numbers are in LPC-FW01\_asa\_syslog\_20260801-20260909.log. |   |   |   |   |   |   |   |   |   |   |   |
| Use | Address | Registered to | Location on record | Type | Account | Result | Start (UTC) | End (UTC) | Length | Firewall log lines | Notes |
| 1 | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | Refused, 2 tries | 2026-08-30 02:38 | 2026-08-30 02:38 | 0:00:35 | 2101-2102 | Judith's disabled account. No computer name is recorded for a refused login. |
| 2 | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | scalevendor | Connected | 2026-08-30 02:42 | 2026-08-30 03:05 | 0:23:14 | 2115 and 2119 | Same computer Judith's account used in August, and same address. |
| 3 | 203.0.113.41 | HarborMask Privacy Ltd | Chicago, IL | Commercial VPN exit | scalevendor | Connected | 2026-09-04 04:11 | 2026-09-04 04:49 | 0:38:42 | 2585 and 2589 | Shared privacy service. Tied to use 2 by the computer. |
| 4 | 203.0.113.41 | HarborMask Privacy Ltd | Chicago, IL | Commercial VPN exit | scalevendor | Connected | 2026-09-06 03:30 | 2026-09-06 06:52 | 3:21:33 | 2705 and 2718 | Same computer. |
| 5 | 203.0.113.88 | HarborMask Privacy Ltd | Chicago, IL | Commercial VPN exit | helpdesk2 | Connected | 2026-09-07 04:05 | 2026-09-07 05:20 | 1:14:34 | 2803 and 2809 | Same computer. The account was created by the intruder. |
| 6 | 203.0.113.88 | HarborMask Privacy Ltd | Chicago, IL | Commercial VPN exit | tlynch | Connected | 2026-09-07 18:40 | 2026-09-07 19:31 | 0:51:32 | 2836 and 2840 | Same computer. Tamika's password had been reset by the intruder. |
| 7 | 192.0.2.143 | HarborMask Privacy Ltd | Denver, CO | Commercial VPN exit | scalevendor | Connected | 2026-09-08 03:14 | 2026-09-08 03:47 | 0:32:49 | 2900 and 2904 | Same computer, different city. |
| 8 | 203.0.113.41 | HarborMask Privacy Ltd | Chicago, IL | Commercial VPN exit | scalevendor, helpdesk2, tlynch | Refused, 4 tries | 2026-09-09 03:03 | 2026-09-09 03:06 | 0:03:22 | 2987-2990 | Tied in by the address and the three accounts. No computer name is recorded for a refused login. |
| Same address while Judith still worked here (not break-ins) |   |   |   |   |   |   |   |   |   |   |   |
| These are Judith's own permitted sessions from 198.51.100.77. If the provider's record shows one subscriber from the first of these through August 30, it ties the August 29 break-in to the same household. |   |   |   |   |   |   |   |   |   |   |   |
|   | Address | Registered to | Location on record | Type | Account | Computer | Start (UTC) | End (UTC) | Length | Firewall log lines | Notes |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | LPC-LT-009 | 2026-08-04 00:14 | 2026-08-04 00:53 | 0:38:56 | 180 and 187 | Her issued laptop. |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | LPC-LT-009 | 2026-08-06 01:02 | 2026-08-06 01:53 | 0:51:04 | 333 and 339 | Her issued laptop. |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | DESKTOP-7QK4M1R | 2026-08-07 02:20 | 2026-08-07 02:53 | 0:33:29 | 423 and 431 | The desktop used in the break-ins. |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | DESKTOP-7QK4M1R | 2026-08-09 19:35 | 2026-08-09 20:50 | 1:14:44 | 605 and 613 | The desktop used in the break-ins. |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | LPC-LT-009 | 2026-08-12 00:40 | 2026-08-12 01:07 | 0:27:20 | 812 and 833 | Her issued laptop. |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | LPC-LT-009 | 2026-08-12 23:55 | 2026-08-13 00:39 | 0:44:19 | 918 and 924 | Her issued laptop. |
|   | 198.51.100.77 | Loup Valley Fiber | Columbus, NE | Residential fiber | jhenderson | DESKTOP-7QK4M1R | 2026-08-14 02:07 | 2026-08-14 03:09 | 1:02:07 | 1024 and 1044 | The desktop used in the break-ins. |
| For the records requests |   |   |   |   |   |   |   |   |   |   |   |
| Loup Valley Fiber |   |   | Who was assigned 198.51.100.77 from 2026-08-04 00:14:24 to 2026-08-30 03:05:33 UTC, the service address, and any change of subscriber in that period. This is the only address that leads straight to a household. |   |   |   |   |   |   |   |   |
| HarborMask Privacy Ltd |   |   | The customer account connected through 203.0.113.41, 203.0.113.88 and 192.0.2.143 at the times above, the address each customer connected from, and billing details. Many customers can share one of these addresses at the same moment, so the exact times matter. Privacy services often keep few … |   |   |   |   |   |   |   |   |
| Still needed from Anthony |   |   | HarborMask may ask which address the customer connected to. That is the co-op firewall's public address, which is not in the files I was given. The log also does not record the sender's port numbers. |   |   |   |   |   |   |   |   |
| Timing |   |   | Providers delete these records on their own schedules, so a request to preserve them should not wait. |   |   |   |   |   |   |   |   |
| Clock accuracy |   |   | The firewall and servers use the same time source. Anthony checked them on September 9 and they were within 1 second of each other. He did not compare them to an outside clock, so a few minutes of margin on each side is sensible. |   |   |   |   |   |   |   |   |
| Left out on purpose |   |   | 14 hosting-company addresses made 1,899 random login guesses between August 1 and September 9. None got in, and none tried an account on your list. They look like ordinary internet noise. |   |   |   |   |   |   |   |   |
