# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Message\_to\_Larkmere.docx

[Open the file](output/1_Message_to_Larkmere.docx) · Word document, 39 KB

**To:** urgent@larkmerehosting.com

**Cc:** arthur.palmer@larkmerehosting.com; glenda@shoemakerislandauction.com

**Date:** Tuesday, August 11, 2026

**Subject:** Severity 1 - LMH-448213 - Do not delete vps-2217 tomorrow; fixes needed before our Thursday sale

**Attached:** 1a_Backup_for_Larkmere_LMH-448213.xlsx

**Phone that will be answered: 308-555-0142, Cheyenne Haddad, technical contact, account LM-20711.**

This is Severity 1 because customer data is about to be lost. vps-2217 is due to be destroyed at 00:00 UTC on August 13, which is 7:00 pm Central **tomorrow, Wednesday**. It holds bids from our customers that exist nowhere else. We also close a sale on Thursday at 7:00 pm Central, and the certificate on vps-4096 runs out at 5:41 pm that day.

Please do the six things below and reply with a time against each number. This covers ticket LMH-448213 and migration ticket LMH-447002.

[TABLE]

##### 1. Keep vps-2217

Under section 8.2 of our agreement, please keep vps-2217, its disks and its backups for 30 more days, to 00:00 UTC on September 12, 2026. Our DNS still has IPv6 (AAAA) records pointing to it, so some bidders never reached vps-4096. Since the July 14 move, vps-2217 has recorded 104 bids in four sales. 23 of them are in the sale that closes Thursday.

##### 2. Copy it, then stop its website and email

First, make a full dump of the database and a copy of the site files. Put them where I can download them by SFTP, outside the public web folder. **Do not import anything into vps-4096.** We will go through the bids ourselves.

Then stop the web server, PHP, the BidFlow scheduled jobs and outgoing mail on vps-2217. Ports 80 and 443 should refuse connections, so that phones holding the old address move on to vps-4096. Leave the database and my panel access running. If the old site is still up on Thursday it will take more bids and send “you won” emails to people who did not win, as it did on July 23 and August 1.

##### 3. Certificate

The certificate on vps-4096 expires August 13 at 22:41 UTC. All 53 renewal runs since July 15 have failed, because Let’s Encrypt follows our AAAA record to vps-2217 and gets a 404.

**Today:** vps-2217 passed its own Let’s Encrypt check on July 15 at 03:12 UTC, so it should hold a certificate good to about October 13. Please install that certificate and key on vps-4096 for both names, reload the web server, and send me the new expiry date. If it is not there, tell me by 2:00 pm today.

**After our DNS change:** Jack Rice at Midplains has been asked to remove the AAAA records today. I will email you when it is done. Then run the renewal on vps-4096 and confirm that it passes.

##### 4. Snapshot

Oscar found all 20 PHP workers busy and nothing in cron. The daily image snapshot does not appear in cron (section 3.1). It starts at 00:00 UTC, which is 7:00 pm Central, the minute our evening sales start to close. On all 27 nights since the move, disk wait on vps-4096 goes from about 2 ms to more than 150 ms at 00:00 UTC. On our two evening sales it passed 540 ms, the workers filled up waiting on the disk, and bidders got 504 pages.

The plan and the BidFlow 4.2 update do not explain it. On August 6 the server answered 6,498 requests in the five minutes before 7:00 pm with no 5xx errors. In the next five minutes, with 6,589 requests, 62% failed. On August 1, on the same plan and plugin, it took 8,538 in five minutes with none.

- **Move** vps-4096 to a snapshot group that starts at 08:00 UTC (3:00 am Central), at no charge under section 3.2. If there is no 08:00 group, any start from 05:00 to 08:00 UTC will do. You have today as the full business day section 3.2 calls for, so please have it in place before the 00:00 UTC run on August 13.

- **Skip** the snapshot due at 00:00 UTC on Friday, August 14, whether or not the move is finished. That is 7:00 pm Central on Thursday, during our sale.

- **Tell me** by noon Central on Wednesday whether snapshots of other servers in pool SFD-B can still slow our disk at 00:00 UTC. If they can, say what you will do to keep it clear on Thursday from 7:00 to 8:00 pm Central. I will be watching the readings on Wednesday at 7:00 pm.

##### 5. Credit for August 7

Please credit 10% of the August fee, \$13.90, under section 7. The period is 2026-08-07 00:00 to 00:50 UTC. More than half of the requests got a 5xx answer in each of those ten five-minute periods. That is 50 minutes, or 99.888% for August so far. The cause was your snapshot, not our plugin.

##### 6. IPv6, after the sale

Our site file on vps-4096 listens on IPv4 only. After Thursday, please add listen \[::\]:80; and listen \[::\]:443 ssl; to the matching server blocks and tell me when the site answers at 2001:db8:77:40::57. We will not publish an AAAA record again until then.

##### Email and the plan

Mail from vps-4096 is being refused because our SPF record does not list it. We are adding 203.0.113.57 and 2001:db8:77:40::57. We cannot use your include, because it would take us past the limit of 10 lookups. Please tell me before our mail is ever sent from any other address.

**Nothing in this message approves a plan change, a term or a charge.** Glenda Mendoza is our billing contact and will answer Arthur herself. Please keep LMH-448213 open until I confirm that Thursday’s sale has closed cleanly.

Cheyenne Haddad  
Web and digital design, Shoemaker Island Auction Company  
308-555-0142

## 1a\_Backup\_for\_Larkmere\_LMH-448213.xlsx

[Open the file](output/1a_Backup_for_Larkmere_LMH-448213.xlsx) · Excel workbook, 34 KB

**Sheet: Start here**

| Backup for ticket LMH-448213 |   |   |   |   |
|---|---|---|---|---|
| Account LM-20711, Shoemaker Island Auction Company. Goes with Cheyenne Haddad's message of August 11, 2026. The numbers match the requests in the message. Times are UTC unless a column says Central. Central daylight time is UTC less 5 hours, so 00:00 UTC is 7:00 pm Central the evening before. |   |   |   |   |
| Request | What we asked for | What the records show | Tab | Where it comes from |
| 1 | Keep vps-2217 past 00:00 UTC, August 13 | Bidders on IPv6 are still reaching vps-2217. From July 14 to August 9 it recorded 104 bids in four sales, 23 of them in the sale closing August 13 (Central). Nothing written there after July 14, 10:30 UTC was carried to vps-4096. | 1-2 Old server bids | vps-2217\_access.log; notice MN-2026-0388 |
| 2 | Copy its database, then stop its website and email | Same record. Each recorded bid is listed by time, sale and lot so it can be matched to the database copy. | 1-2 Old server bids | vps-2217\_access.log |
| 3 | A valid certificate on vps-4096 | Certificate expires 2026-08-13 22:41 UTC. All 53 renewal runs since July 15 failed, each because Let's Encrypt was answered by 2001:db8:51:22::17 (vps-2217). vps-2217 answered its own check correctly on July 15 at 03:12 UTC. | 3 Certificate | vps-4096\_letsencrypt.log; vps-2217\_access.log |
| 4 | Move the snapshot off 00:00 UTC | Disk wait rises at 00:00 UTC on all 27 nights on record, sale or no sale. | 4a Nightly disk wait | vps-4096\_metrics\_5min.csv |
| 4 |   | Both stalls start at 00:00 UTC and end when the disk wait ends. | 4b The two stalls | vps-4096\_requests\_by\_minute.csv; vps-4096\_metrics\_5min.csv |
| 4 |   | The same plan and BidFlow 4.2 carried a larger crowd on August 1, away from 00:00 UTC, without failing. | 4c Same plan, no stall | Same two files |
| 5 | Credit for August 7 | Ten five-minute periods count under section 7.2. That is 50 minutes, 99.888% for August, a 10% credit. | 5 August credit | vps-4096\_requests\_by\_minute.csv; Agreement section 7 |
| 6 | IPv6 on vps-4096, after the sale | The site file has "listen 80;" and "listen 443 ssl;" only. There is no "listen \[::\]:80" or "listen \[::\]:443 ssl". | (no tab) | vps-4096\_nginx\_site.conf |
| Email | Sending addresses | vps-4096 sends from 203.0.113.57 and 2001:db8:77:40::57. Neither is in our SPF record yet, so 246 of 382 messages were refused. | Email refusals | vps-4096\_mail.log |

**Sheet: 1-2 Old server bids**

| Bids recorded on vps-2217 after the move |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every bid vps-2217 answered with 200 (BidFlow: "Bid recorded"). vps-2217 was replaced by vps-4096 at 11:00 UTC on July 14. All 104 came in over IPv6. |   |   |   |   |   |   |   |
| Time (UTC) | Time (Central) | Sale | Lot | Sale | Closed (Central) | Bids recorded | Different lots |
| 2026-07-14 22:03 | 2026-07-14 17:03 | A26-19 | 61 | A26-18 | July 18 | 14 | 11 |
| 2026-07-15 16:27 | 2026-07-15 11:27 | A26-18 | 15 | A26-19 | July 23 | 29 | 19 |
| 2026-07-15 17:36 | 2026-07-15 12:36 | A26-19 | 34 | A26-20 | August 1 | 38 | 26 |
| 2026-07-16 01:52 | 2026-07-15 20:52 | A26-19 | 68 | A26-22 | Closes August 13 | 23 | 15 |
| 2026-07-16 02:44 | 2026-07-15 21:44 | A26-18 | 7 | Total |   | 104 | 71 |
| 2026-07-16 18:00 | 2026-07-16 13:00 | A26-19 | 113 |   |   |   |   |
| 2026-07-17 01:55 | 2026-07-16 20:55 | A26-18 | 39 | Lots in the sale closing August 13 (A26-22) with a bid on vps-2217: 6, 12, 23, 25, 31, 45, 51, 55, 77, 100, 118, 152, 155, 156, 165 |   |   |   |
| 2026-07-17 17:01 | 2026-07-17 12:01 | A26-18 | 86 |   |   |   |   |
| 2026-07-17 21:24 | 2026-07-17 16:24 | A26-19 | 129 |   |   |   |   |
| 2026-07-17 22:36 | 2026-07-17 17:36 | A26-20 | 90 |   |   |   |   |
| 2026-07-18 00:26 | 2026-07-17 19:26 | A26-18 | 86 | Also in the log: 607 "page not found" answers for sales A26-21 (477) and A26-23 (130), which were added to the site after the move and do not exist on vps-2217. |   |   |   |
| 2026-07-18 00:58 | 2026-07-17 19:58 | A26-19 | 148 |   |   |   |   |
| 2026-07-18 01:27 | 2026-07-17 20:27 | A26-20 | 6 |   |   |   |   |
| 2026-07-18 01:58 | 2026-07-17 20:58 | A26-19 | 148 |   |   |   |   |
| 2026-07-18 13:42 | 2026-07-18 08:42 | A26-20 | 97 |   |   |   |   |
| 2026-07-18 14:55 | 2026-07-18 09:55 | A26-18 | 13 |   |   |   |   |
| 2026-07-18 14:59 | 2026-07-18 09:59 | A26-18 | 22 |   |   |   |   |
| 2026-07-18 15:01 | 2026-07-18 10:01 | A26-18 | 31 |   |   |   |   |
| 2026-07-18 15:02 | 2026-07-18 10:02 | A26-18 | 39 |   |   |   |   |
| 2026-07-18 15:04 | 2026-07-18 10:04 | A26-18 | 44 |   |   |   |   |
| 2026-07-18 15:04 | 2026-07-18 10:04 | A26-18 | 31 |   |   |   |   |
| 2026-07-18 15:06 | 2026-07-18 10:06 | A26-18 | 41 |   |   |   |   |
| 2026-07-18 15:14 | 2026-07-18 10:14 | A26-18 | 87 |   |   |   |   |
| 2026-07-18 15:20 | 2026-07-18 10:20 | A26-18 | 90 |   |   |   |   |
| 2026-07-18 15:46 | 2026-07-18 10:46 | A26-22 | 77 |   |   |   |   |
| 2026-07-18 18:41 | 2026-07-18 13:41 | A26-19 | 161 |   |   |   |   |
| 2026-07-18 22:56 | 2026-07-18 17:56 | A26-19 | 54 |   |   |   |   |
| 2026-07-19 13:17 | 2026-07-19 08:17 | A26-19 | 61 |   |   |   |   |
| 2026-07-19 19:32 | 2026-07-19 14:32 | A26-22 | 156 |   |   |   |   |
| 2026-07-19 19:58 | 2026-07-19 14:58 | A26-19 | 20 |   |   |   |   |
| 2026-07-20 18:53 | 2026-07-20 13:53 | A26-20 | 92 |   |   |   |   |
| 2026-07-20 19:44 | 2026-07-20 14:44 | A26-20 | 11 |   |   |   |   |
| 2026-07-21 04:17 | 2026-07-20 23:17 | A26-22 | 152 |   |   |   |   |
| 2026-07-21 13:52 | 2026-07-21 08:52 | A26-19 | 129 |   |   |   |   |
| 2026-07-22 14:05 | 2026-07-22 09:05 | A26-19 | 19 |   |   |   |   |
| 2026-07-23 01:29 | 2026-07-22 20:29 | A26-20 | 43 |   |   |   |   |
| 2026-07-23 19:38 | 2026-07-23 14:38 | A26-20 | 165 |   |   |   |   |
| 2026-07-23 23:59 | 2026-07-23 18:59 | A26-19 | 20 |   |   |   |   |
| 2026-07-23 23:59 | 2026-07-23 18:59 | A26-19 | 20 |   |   |   |   |
| 2026-07-24 00:02 | 2026-07-23 19:02 | A26-19 | 14 |   |   |   |   |
| 2026-07-24 00:03 | 2026-07-23 19:03 | A26-19 | 35 |   |   |   |   |
| 2026-07-24 00:07 | 2026-07-23 19:07 | A26-19 | 61 |   |   |   |   |
| 2026-07-24 00:19 | 2026-07-23 19:19 | A26-19 | 88 |   |   |   |   |
| 2026-07-24 00:21 | 2026-07-23 19:21 | A26-19 | 113 |   |   |   |   |
| 2026-07-24 00:22 | 2026-07-23 19:22 | A26-19 | 132 |   |   |   |   |
| 2026-07-24 00:23 | 2026-07-23 19:23 | A26-19 | 108 |   |   |   |   |
| 2026-07-24 00:24 | 2026-07-23 19:24 | A26-19 | 134 |   |   |   |   |
| 2026-07-24 00:25 | 2026-07-23 19:25 | A26-19 | 124 |   |   |   |   |
| 2026-07-24 00:28 | 2026-07-23 19:28 | A26-19 | 135 |   |   |   |   |
| 2026-07-24 00:29 | 2026-07-23 19:29 | A26-19 | 132 |   |   |   |   |
| 2026-07-24 00:30 | 2026-07-23 19:30 | A26-19 | 150 |   |   |   |   |
| 2026-07-24 00:31 | 2026-07-23 19:31 | A26-19 | 148 |   |   |   |   |
| 2026-07-24 00:33 | 2026-07-23 19:33 | A26-19 | 148 |   |   |   |   |
| 2026-07-24 15:49 | 2026-07-24 10:49 | A26-20 | 47 |   |   |   |   |
| 2026-07-24 18:00 | 2026-07-24 13:00 | A26-22 | 155 |   |   |   |   |
| 2026-07-24 18:16 | 2026-07-24 13:16 | A26-20 | 75 |   |   |   |   |
| 2026-07-24 20:07 | 2026-07-24 15:07 | A26-22 | 6 |   |   |   |   |

… (47 more rows in the original file)

**Sheet: 3 Certificate**

| Certificate on vps-4096 |   |   |   |
|---|---|---|---|
| Let's Encrypt uses IPv6 first when a name has an AAAA record. Ours still points to vps-2217, so it asks the old server for a file that is on the new one and gets 404. |   |   |   |
| Names on certificate | shoemakerislandauction.com, www.shoemakerislandauction.com |   |   |
| Expires (UTC) | 2026-08-13 22:41:07 |   |   |
| Expires (Central) | Thursday, August 13, 5:41 pm. First lot closes at 7:00 pm. |   |   |
| Serial number | 5c1e07f3a29b4d86e1f20b9c7735da48e61 |   |   |
| Let's Encrypt check answered correctly by vps-2217 | 2026-07-15 03:12:42 to 03:12:44 UTC, both names, status 200. A certificate issued then would run to about October 13, 2026. Please check for it on vps-2217. |   |   |
| Failed renewal run | Time (UTC) | Server that answered | Result for both names |
| 1 | 2026-07-15 06:31 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 2 | 2026-07-15 18:33 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 3 | 2026-07-16 06:23 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 4 | 2026-07-16 18:49 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 5 | 2026-07-17 06:43 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 6 | 2026-07-17 18:25 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 7 | 2026-07-18 06:20 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 8 | 2026-07-18 18:12 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 9 | 2026-07-19 06:12 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 10 | 2026-07-19 18:06 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 11 | 2026-07-20 06:48 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 12 | 2026-07-20 18:29 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 13 | 2026-07-21 06:09 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 14 | 2026-07-21 18:54 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 15 | 2026-07-22 06:10 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 16 | 2026-07-22 18:29 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 17 | 2026-07-23 06:37 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 18 | 2026-07-23 18:12 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 19 | 2026-07-24 06:41 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 20 | 2026-07-24 18:46 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 21 | 2026-07-25 06:30 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 22 | 2026-07-25 18:02 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 23 | 2026-07-26 06:49 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 24 | 2026-07-26 18:15 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 25 | 2026-07-27 06:26 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 26 | 2026-07-27 18:40 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 27 | 2026-07-28 06:13 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 28 | 2026-07-28 18:09 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 29 | 2026-07-29 06:23 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 30 | 2026-07-29 18:35 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 31 | 2026-07-30 06:14 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 32 | 2026-07-30 18:34 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 33 | 2026-07-31 06:16 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 34 | 2026-07-31 18:06 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 35 | 2026-08-01 06:35 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 36 | 2026-08-01 18:15 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 37 | 2026-08-02 06:27 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 38 | 2026-08-02 18:41 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 39 | 2026-08-03 06:24 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 40 | 2026-08-03 18:33 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 41 | 2026-08-04 06:27 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 42 | 2026-08-04 18:23 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 43 | 2026-08-05 06:40 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 44 | 2026-08-05 18:35 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 45 | 2026-08-06 06:34 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 46 | 2026-08-06 18:51 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 47 | 2026-08-07 06:47 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 48 | 2026-08-07 18:55 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 49 | 2026-08-08 06:42 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 50 | 2026-08-08 18:46 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 51 | 2026-08-09 06:32 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |
| 52 | 2026-08-09 18:41 | 2001:db8:51:22::17 (vps-2217) | 404, unauthorized |

… (1 more rows in the original file)

**Sheet: 4a Nightly disk wait**

| Disk wait at 00:00 UTC, every night since the move |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Disk wait is disk\_await\_ms from the panel. "Hour before" is the average from 23:00 to 23:55 UTC. No other time of day shows a disk wait above 5 ms. |   |   |   |   |   |   |   |   |   |
| Night (UTC date) | Hour before, average ms | Peak ms, 00:00 to 00:55 | Times higher | Minutes above 20 ms | Peak I/O wait % of CPU | Peak PHP workers busy | Sale closing then | Time (UTC) | Average ms, 25 ordinary nights |
| 2026-07-15 | 1.8 | 172.8 | 96 | 30 | 56.4 | 4 |   | 22:00 | 1.9 |
| 2026-07-16 | 1.7 | 178.2 | 104.823 | 30 | 50 | 5 |   | 22:05 | 1.9 |
| 2026-07-17 | 1.9 | 194 | 102.105 | 35 | 54 | 5 |   | 22:10 | 1.9 |
| 2026-07-18 | 1.8 | 189.8 | 105.444 | 35 | 46.1 | 5 |   | 22:15 | 1.7 |
| 2026-07-19 | 1.8 | 174.8 | 97.1111 | 35 | 53.5 | 5 |   | 22:20 | 1.9 |
| 2026-07-20 | 1.9 | 154.5 | 81.3158 | 25 | 47.1 | 4 |   | 22:25 | 1.8 |
| 2026-07-21 | 1.9 | 181.7 | 95.6316 | 35 | 43 | 5 |   | 22:30 | 2 |
| 2026-07-22 | 1.7 | 185.5 | 109.118 | 30 | 47.8 | 5 |   | 22:35 | 1.6 |
| 2026-07-23 | 1.9 | 185.6 | 97.6842 | 35 | 48.7 | 5 |   | 22:40 | 1.9 |
| 2026-07-24 | 1.4 | 541 | 386.429 | 45 | 78.8 | 20 | A26-19 (July 23, 7:00 pm Central) | 22:45 | 1.8 |
| 2026-07-25 | 1.8 | 173.4 | 96.3333 | 35 | 46.9 | 5 |   | 22:50 | 2 |
| 2026-07-26 | 2 | 189.2 | 94.6 | 35 | 49.8 | 5 |   | 22:55 | 1.9 |
| 2026-07-27 | 1.6 | 152.3 | 95.1875 | 25 | 45.9 | 4 |   | 23:00 | 1.9 |
| 2026-07-28 | 2.1 | 168.6 | 80.2857 | 30 | 53.1 | 5 |   | 23:05 | 1.7 |
| 2026-07-29 | 1.8 | 176.2 | 97.8889 | 30 | 53.5 | 5 |   | 23:10 | 1.8 |
| 2026-07-30 | 1.9 | 156.3 | 82.2632 | 25 | 52.5 | 5 |   | 23:15 | 1.9 |
| 2026-07-31 | 1.8 | 193.5 | 107.5 | 30 | 43.7 | 5 |   | 23:20 | 1.8 |
| 2026-08-01 | 1.8 | 169.8 | 94.3333 | 25 | 47.1 | 5 |   | 23:25 | 1.9 |
| 2026-08-02 | 1.8 | 184.7 | 102.611 | 30 | 43.8 | 5 |   | 23:30 | 1.7 |
| 2026-08-03 | 1.8 | 172 | 95.5556 | 30 | 47.6 | 4 |   | 23:35 | 1.7 |
| 2026-08-04 | 1.7 | 173.2 | 101.882 | 30 | 48.4 | 5 |   | 23:40 | 1.7 |
| 2026-08-05 | 1.8 | 171.7 | 95.3889 | 35 | 48.6 | 6 |   | 23:45 | 2 |
| 2026-08-06 | 1.6 | 167.7 | 104.812 | 35 | 51.3 | 5 |   | 23:50 | 1.8 |
| 2026-08-07 | 1.8 | 578.2 | 321.222 | 55 | 77.5 | 20 | A26-21 (August 6, 7:00 pm Central) | 23:55 | 1.8 |
| 2026-08-08 | 1.8 | 199.8 | 111 | 35 | 44.3 | 5 |   | 00:00 | 157.4 |
| 2026-08-09 | 1.7 | 185.1 | 108.882 | 35 | 47.5 | 5 |   | 00:05 | 139 |
| 2026-08-10 | 1.8 | 167.3 | 92.9444 | 30 | 53.5 | 5 |   | 00:10 | 142.9 |
|   |   |   |   |   |   |   |   | 00:15 | 149.5 |
|   |   |   |   |   |   |   |   | 00:20 | 150.4 |
|   |   |   |   |   |   |   |   | 00:25 | 122.1 |
|   |   |   |   |   |   |   |   | 00:30 | 66.2 |
|   |   |   |   |   |   |   |   | 00:35 | 1.7 |
|   |   |   |   |   |   |   |   | 00:40 | 1.7 |
|   |   |   |   |   |   |   |   | 00:45 | 1.9 |
|   |   |   |   |   |   |   |   | 00:50 | 1.9 |
|   |   |   |   |   |   |   |   | 00:55 | 1.6 |
|   |   |   |   |   |   |   |   | 01:00 | 1.9 |
|   |   |   |   |   |   |   |   | 01:05 | 1.8 |
|   |   |   |   |   |   |   |   | 01:10 | 1.9 |
|   |   |   |   |   |   |   |   | 01:15 | 1.8 |
|   |   |   |   |   |   |   |   | 01:20 | 1.9 |
|   |   |   |   |   |   |   |   | 01:25 | 1.8 |
|   |   |   |   |   |   |   |   | 01:30 | 1.8 |
|   |   |   |   |   |   |   |   | 01:35 | 1.9 |
|   |   |   |   |   |   |   |   | 01:40 | 1.7 |
|   |   |   |   |   |   |   |   | 01:45 | 2 |
|   |   |   |   |   |   |   |   | 01:50 | 1.8 |
|   |   |   |   |   |   |   |   | 01:55 | 1.8 |
|   |   |   |   |   |   |   |   | 02:00 | 1.8 |

(1 chart on this sheet)

**Sheet: 4b The two stalls**

| Five-minute readings through both stalls |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Shaded rows are the five-minute periods in which half or more of the requests got a 5xx answer. |   |   |   |   |   |   |   |   |   |
| July 23 sale, A26-19 |   |   |   |   |   |   |   |   |   |
| Start (UTC) | Start (Central) | Requests | 5xx answers | 5xx share | Bids sent | Bids that got 5xx | Disk wait ms | I/O wait % | PHP workers busy (of 20) |
| 2026-07-23 23:40 | 2026-07-23 18:40 | 4008 | 0 | 0 | 60 | 0 | 1.8 | 0.6 | 7 |
| 2026-07-23 23:45 | 2026-07-23 18:45 | 4419 | 0 | 0 | 73 | 0 | 2 | 0.4 | 7 |
| 2026-07-23 23:50 | 2026-07-23 18:50 | 4970 | 0 | 0 | 83 | 0 | 1.5 | 1.1 | 8 |
| 2026-07-23 23:55 | 2026-07-23 18:55 | 5691 | 0 | 0 | 95 | 0 | 1.3 | 1.8 | 9 |
| 2026-07-24 | 2026-07-23 19:00 | 5936 | 2321 | 0.391 | 105 | 38 | 274.3 | 51.2 | 18 |
| 2026-07-24 00:05 | 2026-07-23 19:05 | 5741 | 3367 | 0.5865 | 109 | 62 | 455 | 71.1 | 20 |
| 2026-07-24 00:10 | 2026-07-23 19:10 | 5532 | 3632 | 0.6565 | 108 | 73 | 400 | 78.8 | 20 |
| 2026-07-24 00:15 | 2026-07-23 19:15 | 5068 | 3745 | 0.739 | 108 | 80 | 363.3 | 73.9 | 20 |
| 2026-07-24 00:20 | 2026-07-23 19:20 | 5080 | 3665 | 0.7215 | 109 | 76 | 500.6 | 68.7 | 20 |
| 2026-07-24 00:25 | 2026-07-23 19:25 | 4677 | 3153 | 0.6742 | 105 | 73 | 541 | 77.8 | 20 |
| 2026-07-24 00:30 | 2026-07-23 19:30 | 4578 | 2866 | 0.626 | 111 | 70 | 413.9 | 78.5 | 20 |
| 2026-07-24 00:35 | 2026-07-23 19:35 | 4126 | 2332 | 0.5652 | 107 | 62 | 482.5 | 71.1 | 20 |
| 2026-07-24 00:40 | 2026-07-23 19:40 | 3519 | 1035 | 0.2941 | 110 | 33 | 317.5 | 55.7 | 20 |
| 2026-07-24 00:45 | 2026-07-23 19:45 | 2076 | 0 | 0 | 44 | 0 | 1.5 | 0.6 | 5 |
| 2026-07-24 00:50 | 2026-07-23 19:50 | 1261 | 0 | 0 | 0 | 0 | 1.5 | 1.5 | 3 |
| 2026-07-24 00:55 | 2026-07-23 19:55 | 771 | 0 | 0 | 0 | 0 | 2.9 | 0.2 | 2 |
| August 6 sale, A26-21 |   |   |   |   |   |   |   |   |   |
| Start (UTC) | Start (Central) | Requests | 5xx answers | 5xx share | Bids sent | Bids that got 5xx | Disk wait ms | I/O wait % | PHP workers busy (of 20) |
| 2026-08-06 23:40 | 2026-08-06 18:40 | 4445 | 0 | 0 | 65 | 0 | 1 | 1.3 | 7 |
| 2026-08-06 23:45 | 2026-08-06 18:45 | 4957 | 0 | 0 | 78 | 0 | 1.9 | 0.3 | 7 |
| 2026-08-06 23:50 | 2026-08-06 18:50 | 5579 | 0 | 0 | 94 | 0 | 1.6 | 0.6 | 10 |
| 2026-08-06 23:55 | 2026-08-06 18:55 | 6498 | 0 | 0 | 106 | 0 | 2.2 | 0.3 | 11 |
| 2026-08-07 | 2026-08-06 19:00 | 6589 | 4067 | 0.6172 | 121 | 74 | 578.2 | 77.5 | 20 |
| 2026-08-07 00:05 | 2026-08-06 19:05 | 6454 | 4402 | 0.6821 | 123 | 85 | 523.7 | 62.3 | 20 |
| 2026-08-07 00:10 | 2026-08-06 19:10 | 6213 | 4883 | 0.7859 | 122 | 94 | 490.4 | 76.3 | 20 |
| 2026-08-07 00:15 | 2026-08-06 19:15 | 5947 | 4813 | 0.8093 | 120 | 99 | 446.6 | 69.2 | 20 |
| 2026-08-07 00:20 | 2026-08-06 19:20 | 5625 | 4292 | 0.763 | 120 | 91 | 463.1 | 76.3 | 20 |
| 2026-08-07 00:25 | 2026-08-06 19:25 | 5440 | 4250 | 0.7812 | 123 | 98 | 391.4 | 70.2 | 20 |
| 2026-08-07 00:30 | 2026-08-06 19:30 | 5199 | 3736 | 0.7186 | 123 | 87 | 476.8 | 74.2 | 20 |
| 2026-08-07 00:35 | 2026-08-06 19:35 | 4843 | 3217 | 0.6643 | 116 | 78 | 418.9 | 70.8 | 20 |
| 2026-08-07 00:40 | 2026-08-06 19:40 | 4719 | 2922 | 0.6192 | 117 | 74 | 461.1 | 74.3 | 20 |
| 2026-08-07 00:45 | 2026-08-06 19:45 | 4095 | 2335 | 0.5702 | 128 | 74 | 491.6 | 70.9 | 20 |
| 2026-08-07 00:50 | 2026-08-06 19:50 | 2462 | 582 | 0.2364 | 76 | 18 | 277.4 | 56.3 | 18 |
| 2026-08-07 00:55 | 2026-08-06 19:55 | 1521 | 0 | 0 | 0 | 0 | 2 | 0.3 | 3 |
| 2026-08-07 01:00 | 2026-08-06 20:00 | 912 | 0 | 0 | 0 | 0 | 1.2 | 1.6 | 3 |
| 2026-08-07 01:05 | 2026-08-06 20:05 | 525 | 0 | 0 | 0 | 0 | 1.9 | 1.5 | 2 |

(2 charts on this sheet)

**Sheet: 4c Same plan, no stall**

| The six days of request counts, same server and same plan |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| "Busiest five minutes" is taken before any failures start. BidFlow 4.2 was installed July 20. |   |   |   |   |   |   |   |
| Date (Central) | What closed | BidFlow | Requests, whole day | Busiest five minutes (Central) | Requests in those five minutes | 5xx in those five minutes | 5xx, whole day |
| 2026-07-18 | Sale A26-18, 10:00 am | before 4.2 | 54275 | 10:00 am | 2160 | 0 | 6 |
| 2026-07-23 | Sale A26-19, 7:00 pm | 4.2 | 138093 | 6:55 pm | 5691 | 0 | 26123 |
| 2026-07-30 | Nothing | 4.2 | 37205 | 3:20 pm | 283 | 0 | 10 |
| 2026-08-01 | Sale A26-20, 1:00 pm | 4.2 | 204002 | 1:00 pm | 8538 | 0 | 5 |
| 2026-08-06 | Sale A26-21, 7:00 pm | 4.2 | 156352 | 6:55 pm | 6498 | 0 | 39506 |
| 2026-08-09 | Nothing | 4.2 | 36926 | 2:25 pm | 265 | 0 | 8 |
| August 1 sale, first 30 minutes of the close, against the same stretch on August 6 |   |   |   |   |   |   |   |
| Minutes after first lot | Requests, August 1 (1:00 pm) | 5xx, August 1 | Disk wait ms, August 1 | PHP workers busy, August 1 | Requests, August 6 (7:00 pm) | 5xx, August 6 | Disk wait ms, August 6 |
| 0 to 5 | 8538 | 0 | 1.6 | 14 | 6589 | 4067 | 578.2 |
| 5 to 10 | 8078 | 0 | 1.9 | 15 | 6454 | 4402 | 523.7 |
| 10 to 15 | 7987 | 0 | 1.5 | 13 | 6213 | 4883 | 490.4 |
| 15 to 20 | 7715 | 0 | 2.3 | 13 | 5947 | 4813 | 446.6 |
| 20 to 25 | 7273 | 0 | 1.9 | 12 | 5625 | 4292 | 463.1 |
| 25 to 30 | 7225 | 0 | 1.6 | 12 | 5440 | 4250 | 391.4 |

**Sheet: 5 August credit**

| Service credit, August 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Section 7.2 counts whole five-minute periods in which half or more of the requests got a 5xx answer. July is shown for completeness. It stays above 99.9%, so no credit is asked for July. |   |   |   |   |   |
| Period start (UTC) | Period end (UTC) | Requests | 5xx answers | 5xx share | Minutes counted |
| 2026-07-24 | 2026-07-24 00:05 | 5936 | 2321 | 0.391 | 0 |
| 2026-07-24 00:05 | 2026-07-24 00:10 | 5741 | 3367 | 0.5865 | 5 |
| 2026-07-24 00:10 | 2026-07-24 00:15 | 5532 | 3632 | 0.6565 | 5 |
| 2026-07-24 00:15 | 2026-07-24 00:20 | 5068 | 3745 | 0.739 | 5 |
| 2026-07-24 00:20 | 2026-07-24 00:25 | 5080 | 3665 | 0.7215 | 5 |
| 2026-07-24 00:25 | 2026-07-24 00:30 | 4677 | 3153 | 0.6742 | 5 |
| 2026-07-24 00:30 | 2026-07-24 00:35 | 4578 | 2866 | 0.626 | 5 |
| 2026-07-24 00:35 | 2026-07-24 00:40 | 4126 | 2332 | 0.5652 | 5 |
| 2026-07-24 00:40 | 2026-07-24 00:45 | 3519 | 1035 | 0.2941 | 0 |
| 2026-08-07 | 2026-08-07 00:05 | 6589 | 4067 | 0.6172 | 5 |
| 2026-08-07 00:05 | 2026-08-07 00:10 | 6454 | 4402 | 0.6821 | 5 |
| 2026-08-07 00:10 | 2026-08-07 00:15 | 6213 | 4883 | 0.7859 | 5 |
| 2026-08-07 00:15 | 2026-08-07 00:20 | 5947 | 4813 | 0.8093 | 5 |
| 2026-08-07 00:20 | 2026-08-07 00:25 | 5625 | 4292 | 0.763 | 5 |
| 2026-08-07 00:25 | 2026-08-07 00:30 | 5440 | 4250 | 0.7812 | 5 |
| 2026-08-07 00:30 | 2026-08-07 00:35 | 5199 | 3736 | 0.7186 | 5 |
| 2026-08-07 00:35 | 2026-08-07 00:40 | 4843 | 3217 | 0.6643 | 5 |
| 2026-08-07 00:40 | 2026-08-07 00:45 | 4719 | 2922 | 0.6192 | 5 |
| 2026-08-07 00:45 | 2026-08-07 00:50 | 4095 | 2335 | 0.5702 | 5 |
| 2026-08-07 00:50 | 2026-08-07 00:55 | 2462 | 582 | 0.2364 | 0 |
|   | July 2026 | August 2026 |   |   |   |
| Minutes in month | 44640 | 44640 |   |   |   |
| Unavailable minutes | 35 | 50 |   |   |   |
| Availability | 0.9992 | 0.9989 |   |   |   |
| Credit share | 0 | 0.1 |   |   |   |
| Monthly plan fee | 139 | 139 |   |   |   |
| Credit | 0 | 13.9 |   |   |   |
| August is worked on the event of August 7 only. Request counts are to August 9 and the month is not over, so any further unavailable minutes would be added. |   |   |   |   |   |

**Sheet: Email refusals**

| Messages sent from vps-4096, August 6 12:03 to August 7 11:07 UTC |   |   |   |   |   |
|---|---|---|---|---|---|
| From bids@shoemakerislandauction.com. Every refusal names the sending address, which is not in our SPF record. "Accepted" means the other mail server took the message. It does not show whether it reached the inbox. |   |   |   |   |   |
| Sent to | Messages | Accepted | Refused | Refused share | Reason given |
| gmail.com | 202 | 0 | 202 | 1 | 5.7.26, SPF and DKIM did not pass for 2001:db8:77:40::57 |
| elmcreekgrain.com | 15 | 0 | 15 | 1 | 5.7.23, SPF: 203.0.113.57 not allowed to send for our domain |
| sandhillsirrigation-ord.com | 15 | 0 | 15 | 1 | 5.7.23, SPF: 203.0.113.57 not allowed to send for our domain |
| boelusfeedlot.com | 8 | 0 | 8 | 1 | 5.7.23, SPF: 203.0.113.57 not allowed to send for our domain |
| hruskafarms.net | 6 | 0 | 6 | 1 | 5.7.23, SPF: 203.0.113.57 not allowed to send for our domain |
| yahoo.com | 32 | 32 | 0 | 0 |   |
| hamilton.net | 31 | 31 | 0 | 0 |   |
| nctc.net | 29 | 29 | 0 | 0 |   |
| icloud.com | 27 | 27 | 0 | 0 |   |
| gpcom.net | 17 | 17 | 0 | 0 |   |
| Total | 382 | 136 | 246 | 0.644 |   |

## 2\_Message\_to\_Jack\_Rice.docx

[Open the file](output/2_Message_to_Jack_Rice.docx) · Word document, 38 KB

**To:** jrice@midplainsnetwork.com

**Cc:** glenda@shoemakerislandauction.com

**Date:** Tuesday, August 11, 2026

**Subject:** Emergency DNS change today: shoemakerislandauction.com, 3 records

Jack,

The A records moved to our new server on July 14, but two AAAA records still point to the old one, so some bidders, many of them on phones, are bidding on an out-of-date copy of the site. The SPF record still lists only the old server, so Gmail and others refuse our outbid emails.

Please make the three changes below today as an emergency change at your \$185 flat rate. Glenda is copied and has to approve the charge. Her written OK will come to you separately, so please start when you have it. It cannot wait for your Thursday 5 to 6 pm slot. The site’s certificate expires at 5:41 pm that day, a sale closes at 7:00 pm, and the old web records can stay cached for 24 hours after you remove them.

##### Changes to key

[TABLE]

New value for change 3 as one line, to copy and paste:

| v=spf1 ip4:203.0.113.57 ip6:2001:db8:77:40::57 include:spf.protection.outlook.com include:servers.mcsv.net include:\_spf.lotledgermail.com -all |
|-------------------------------------------------------------------------------------------------------------------------------------------------|

##### Please leave everything else alone

- Both A records stay at 203.0.113.57 with a TTL of 300.

- The other two TXT records at @ stay: google-site-verification and MS=ms58120746.

- There must be only one SPF record. Change the one that is there. Do not add a second.

- Larkmere’s move notice shows a record with include:\_spf.larkmerehosting.com. Do not use it. It costs three lookups, which would take us from 9 to 12 against the limit of 10. The two addresses in change 3 cost none, so we stay at 9, and Microsoft, Mailchimp and LotLedger all stay in.

- Do not point the AAAA records to the new server’s IPv6 address. Its web server does not answer on IPv6 yet. When it does, I will send you that as a regular change.

##### To check it

Run these against ns1 and again against ns2:

| **Command**                                                              | **Should show**                                                  |
|--------------------------------------------------------------------------|------------------------------------------------------------------|
| dig @ns1.midplainsnetwork.com shoemakerislandauction.com AAAA +short     | Nothing                                                          |
| dig @ns1.midplainsnetwork.com www.shoemakerislandauction.com AAAA +short | Nothing                                                          |
| dig @ns1.midplainsnetwork.com shoemakerislandauction.com TXT +short      | Three records, only one starting v=spf1, and it matches change 3 |

**When it is done, please reply to this email with the time.** Larkmere is waiting on it to renew the certificate.

Cheyenne Haddad  
Web and digital design, Shoemaker Island Auction Company  
308-555-0142

## 3\_One\_page\_for\_Glenda.docx

[Open the file](output/3_One_page_for_Glenda.docx) · Word document, 39 KB

**Bidding site: what happened and what I need from you**

To Glenda Mendoza, from Cheyenne Haddad. Tuesday, August 11, 2026

**Do not buy the bigger plan. It would not fix this.** Larkmere’s nightly backup starts at 7:00 pm, just as our evening lots start closing, and that is what stalls the site. Separately, since the July 14 move some bidders have been landing on our old server, and their bids never reached us. All of it can be fixed before Thursday if Jack and Larkmere act today and tomorrow. Please don’t promise the families yet. I will watch the site at 7:00 pm Wednesday and tell you by 8:00 whether it is ready. If it is not, we still have all day Thursday to decide what to do.

##### What I need from you

| **When**               | **Decision**                                                                 | **What to do**                                                                                                                                                                                            |
|------------------------|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| This morning           | Approve Jack’s \$185 emergency visit. His regular Thursday slot is too late. | Reply to my message to him: “Approved, \$185 emergency change. Glenda Mendoza.” Only you or Shirley can.                                                                                                  |
| Today                  | Have Kayla call bidder 1288 about lot 23 in Thursday’s sale.                 | His wife’s laptop shows the real sale. His \$9,000 is not in it, so he should bid again on the laptop. I will give Kayla the names behind the other 22 bids like his once I have them off the old server. |
| By Friday              | Turn down the \$289 plan.                                                    | Reply to Arthur: “No. We are staying on our current plan.”                                                                                                                                                |
| Before Friday’s payout | Hold the money on lots 57, 133 and 207 from the August 1 sale. Pay the rest. | Hold lot 60 from August 6 too (due August 20). The list may grow when I see the old server’s bids.                                                                                                        |
| This week              | You and Shirley decide what we tell the six bidders below.                   | Lots 41 and 88 are already paid out, so those are harder to undo.                                                                                                                                         |

##### What has been happening, and whose it is

- **Stalls on July 23 and August 6: Larkmere.** Their backup ties up the disk every night at 7:00. With a sale closing, pages time out. Support told us nothing was scheduled then, but the backup is not on the list they checked. August 1 was a bigger crowd and ran fine because it closed at 1:00 pm.

- **Missing bids, “page not found” and wrong “you won” emails: Jack’s records and us.** In the move, two of our four web address records were never changed. They still send many cell phones, and some home computers, to the old server. It kept taking bids and naming its own winners.

- **Missing outbid emails: Jack’s records and us.** The new server was never listed as allowed to send our mail. In the day around the August 6 sale, 246 of 382 emails were refused, including all 202 to Gmail.

- **Our part:** Larkmere’s June 30 notice asked for both changes. It named you and me, and I find nothing showing we passed those steps to Jack.

Two clocks are running. The old server, with those bids on it, is erased **Wednesday at 7:00 pm**. The site’s security certificate runs out **Thursday at 5:41 pm**, and browsers would then block the site. My message asks Larkmere to stop the first and fix the second today.

##### What it has done to our sales

**Stalls:** every lot in the July 23 (\$529,300) and August 6 (\$604,200) sales closed while the site was failing. 1,439 of 2,261 bid attempts got an error, counting repeat tries. **Old server:** it took 104 bids, 81 in three sales that have closed and 23 in Thursday’s, on 15 lots. On Kayla’s list of 28 calls, 10 were about the stalls, 11 the old server, 4 the emails and 3 were routine. Six of those callers had bid more than the lot sold for:

| **Lot**      | **41**  | **88**   | **57**   | **133**  | **207**  | **60**   | **Total** |
|--------------|---------|----------|----------|----------|----------|----------|-----------|
| Sale         | July 18 | July 23  | August 1 | August 1 | August 1 | August 6 |           |
| Sold for     | \$5,400 | \$12,500 | \$2,450  | \$38,000 | \$7,100  | \$19,250 | \$84,700  |
| Caller’s bid | \$6,200 | \$14,250 | \$2,900  | \$41,500 | \$7,750  | \$22,000 | \$94,600  |
| Difference   | \$800   | \$1,750  | \$450    | \$3,500  | \$650    | \$2,750  | \$9,900   |

The \$9,900 is only what we can see from Kayla’s list. The full loss can’t be worked out from what we have. Our agreement with Larkmere rules out claims for lost sales. My message asks for the credit it does allow, \$13.90.

##### Why not the bigger plan

It has the same nightly backup on the same kind of storage. It costs \$150 a month more (\$1,800 a year), locks us in for 12 months, and means another server move two days before a sale. Changing the backup time is free. On August 1, our busiest sale, we used about three-quarters of what our current plan can handle at once, so we should look again if crowds keep growing.
