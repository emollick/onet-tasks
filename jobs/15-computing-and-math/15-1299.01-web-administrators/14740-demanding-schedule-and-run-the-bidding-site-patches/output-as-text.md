# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Letter\_to\_Comal\_Ridge\_2026-03-10.docx

[Open the file](output/Letter_to_Comal_Ridge_2026-03-10.docx) · Word document, 40 KB

**Salado Creek Auction Company**

San Antonio, Texas

Tuesday, March 10, 2026

Evelyn Webb, Vice President, Vendor Oversight  
Comal Ridge Equipment Finance, LLC  
By email: ewebb@comalridgefinance.com

**Security corrections on bid.saladocreekauction.com: status, deferral request (C-7) and notice of planned Interruption (C-6)**  
Master Consignment Agreement MCA-2024-0317, Exhibit C. All times are Central.

Ms. Webb,

One of the eight corrections is closed and none is late today. Six will be finished by 5:00 a.m. on Wednesday, March 11, inside every Exhibit C deadline. The eighth, BidFrame, cannot meet its March 13 deadline without breaching the notice term. This letter therefore asks you to defer it to **Sunday, March 15**, and gives notice of one planned Interruption that night: **17 minutes, starting at 1:30 a.m.**

#### 1. Where each of the eight stands

| **Correction (score)** | **Deadline** | **Today**                      | **Finished by**  | **What bidders will notice**                                          |
|------------------------|--------------|--------------------------------|------------------|-----------------------------------------------------------------------|
| nginx (7.5)            | Mar 5        | **Closed** February 22         | Done             | Nothing                                                               |
| PostgreSQL (8.8)       | Mar 12       | Open on 3 servers              | Wed., Mar 11     | Bids held twice for about 40 seconds, then accepted                   |
| OpenSSL (9.1)          | Mar 12       | Open: 1 of 14 servers done     | Wed., Mar 11     | Nothing beyond the other breaks in this column                        |
| BidFrame (9.8)         | Mar 13       | Open. Temporary block in force | **Sun., Mar 15** | Holding page and no bidding for 17 minutes                            |
| Linux kernel (7.8)     | Mar 17       | Open on 14 servers             | Wed., Mar 11     | Nothing beyond the other breaks in this column                        |
| HAProxy (8.2)          | Mar 18       | Open on 2 servers              | Wed., Mar 11     | Two breaks of about 15 seconds                                        |
| Node.js (7.5)          | Mar 20       | Open on 2 servers              | Wed., Mar 11     | Two breaks of about 15 seconds, each for half of the live connections |
| Redis (6.5)            | Apr 1        | Open on 3 servers              | Wed., Mar 11     | Up to 10 seconds (our estimate). No one is signed out                 |

**Wednesday.** The work runs from midnight to 5:00 a.m. Bidders will see seven short breaks, about two and a half minutes in all. None should pass 60 seconds, so none is an Interruption under C-1. If one does, I will report it to you the same day.

**nginx 1.20.1.** The number you read is accurate, but it does not show the correction. Our operating system supplier adds security corrections to 1.20.1 without changing that number. Its corrected build (1.20.1-24.el9_7.1) has been in service on all four web servers since February 22, eleven days before the deadline. I find no record that we confirmed this to you within one Business Day, as C-8 requires. Please take this letter as that confirmation.

**OpenSSL.** The corrected file was installed on 13 of the 14 servers on March 6, but on 12 of them the running programs still use the old copy until they are restarted. The last server, a standby, does not have the file yet. Under C-3(b) that is not complete, so I am not reporting it as closed. Node.js carries its own copy of OpenSSL, and I am holding that to the March 12 deadline as well (C-3(c)).

**Quiet periods.** Your lots 211 to 236 close in our March 12 sale, so your first quiet period starts before the one for March 17 and 18. We will change nothing from 10:00 a.m. Wednesday, March 11, until the last lot closes on March 12, or from 10:00 a.m. Monday, March 16, until the last lot closes on March 18.

#### 2. Deferral request under C-7: BidFrame 7.4.3

| Correction              | BidFrame 7.4.3, advisory AR-26-041, Critical. Original completion date: March 13, 2026.                                                                                                                                                                                                                                                                 |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Reason                  | The upgrade stops bidding for more than 60 seconds, so it needs notice. With notice received today, three full Business Days (March 11, 12 and 13) make Saturday, March 14, the first permitted night. Our hosting company is replacing storage from midnight to 5:00 a.m. that night and has asked customers not to upgrade. Sunday is the next night. |
| Temporary protection    | Since today, March 10, 2026, our load balancers have refused public requests to the lot export route, which is where the flaw is.                                                                                                                                                                                                                       |
| What it changes for you | Your hourly lot feed continues. We still admit it, but only from the network addresses registered for it, so those addresses can still reach the uncorrected route until the upgrade. Anyone at Comal Ridge who opens the export from another address will be refused.                                                                                  |
| New completion date     | **Sunday, March 15, 2026**, by 5:00 a.m. If we have to use the fallback date below, Friday, March 20. Both are within the ten days C-7 allows, which end March 23.                                                                                                                                                                                      |

Under C-7(c) this request is accepted unless you object within two Business Days, by 5:00 p.m. on Thursday, March 12.

#### 3. Notice of planned Interruption under C-6

| Date and time         | Sunday, March 15, 2026. Start 1:30 a.m., end 1:47 a.m. No lot will be closing. If another sale runs late, we will start when its last lot has closed, and no later than 2:15 a.m.    |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| What bidders will see | A holding page in place of the site. They cannot bid or see the closing clock. They stay signed in. About 400 bidders are usually connected at that hour, and we take about 26 bids. |
| Minutes expected      | 17\. We used 9 of March’s 30 minutes on March 3, so this brings the month to 26. We have 21 minutes available and have planned the work to stay inside them.                         |
| Fallback date         | Friday, March 20, 2026, 1:30 to 1:47 a.m., with the same effect.                                                                                                                     |

After the upgrade, please have your feed team check the 2:10 a.m. file on Sunday. From this version the CSV export leaves the reserve price blank for any lot marked “reserve private.”

Separately, our hosting company expects up to two disk pauses of no more than 45 seconds each between midnight and 5:00 a.m. on Saturday, March 14. Bidders may notice them.

#### 4. What you will receive next

**By 5:00 p.m. Thursday, March 12:** written confirmation of each correction finished Wednesday, and whether our logs show any attempt on the export route since March 6. If anything is unfinished, you will have a deferral request by then. **By 5:00 p.m. Monday, March 16:** written confirmation that BidFrame is complete, or that we are using March 20.

The attached patch schedule shows every server, correction, time and person.

Justin Castillo  
Salado Creek Auction Company  
jcastillo@saladocreekauction.com

Copy: Nicholas Murray. Attachment: Patch_Schedule_2026-03-10.xlsx

## Patch\_Schedule\_2026-03-10.xlsx

[Open the file](output/Patch_Schedule_2026-03-10.xlsx) · Excel workbook, 24 KB

**Sheet: At a glance**

| Patch schedule: bid.saladocreekauction.com |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Salado Creek Auction Company, for Comal Ridge Equipment Finance, LLC. Agreement MCA-2024-0317, Exhibit C. All times are Central. |   |   |   |   |   |   |   |   |   |   |   |
| Status as of | 2026-03-10 17:00 |   | Change this date, and fill in "Completed" on the Schedule sheet, and every status below updates. |   |   |   |   |   |   |   |   |
| Correction | Advisory | Score | Published | Days allowed | Exhibit C deadline (11:59 p.m.) | Planned or actual finish | Days in hand | Places done | Places needed | Status | What bidders notice |
| nginx | AR-26-026 | 7.5 | 2026-02-19 | 14 | 2026-03-05 | 2026-02-22 00:06 | 11 | 4 | 4 | Closed | Nothing |
| PostgreSQL | AR-26-031 | 8.8 | 2026-02-26 | 14 | 2026-03-12 | 2026-03-11 01:34 | 1 | 0 | 3 | Open | Two holds of about 40 seconds. Bids go through when each ends. |
| OpenSSL | AR-26-039 | 9.1 | 2026-03-05 | 7 | 2026-03-12 | 2026-03-11 04:07 | 1 | 1 | 16 | Open | Only the short breaks listed for the other Wednesday work. |
| BidFrame | AR-26-041 | 9.8 | 2026-03-06 | 7 | 2026-03-13 | 2026-03-15 01:47 | -2 | 0 | 6 | Deferral requested | Holding page, no bidding: 17 minutes, 1:30 to 1:47 a.m. |
| Linux kernel | AR-26-035 | 7.8 | 2026-03-03 | 14 | 2026-03-17 | 2026-03-11 04:07 | 6 | 0 | 14 | Open | Only the short breaks listed for the other Wednesday work. |
| HAProxy | AR-26-037 | 8.2 | 2026-03-04 | 14 | 2026-03-18 | 2026-03-11 02:04 | 7 | 0 | 2 | Open | Two breaks of about 15 seconds. |
| Node.js | AR-26-040 | 7.5 | 2026-03-06 | 14 | 2026-03-20 | 2026-03-11 02:28 | 9 | 0 | 2 | Open | Two breaks of about 15 seconds, each for half of the live connections. |
| Redis | AR-26-034 | 6.5 | 2026-03-02 | 30 | 2026-04-01 | 2026-03-11 04:07 | 21 | 0 | 3 | Open | Up to 10 seconds (estimate). Nobody is signed out. |
| Totals |   |   |   |   |   |   |   | 5 | 50 |   | Closed 1, open 6, deferral requested 1, late 0 |
| nginx: the header shows 1.20.1 because the operating system supplier adds security corrections without changing that number. The build in service has held this correction since February 22. |   |   |   |   |   |   |   |   |   |   |   |
| OpenSSL: the two live bidding gateways carry a second copy inside Node.js, so 14 servers have 16 places to correct. Both copies are held to the 7-day deadline (C-3(c)). |   |   |   |   |   |   |   |   |   |   |   |
| BidFrame: planned two days past its March 13 deadline. Deferral to March 15 is requested under C-7 in the letter of March 10; a fallback of March 20 is also inside the ten-day limit of March 23. |   |   |   |   |   |   |   |   |   |   |   |
| Every production server against every correction |   |   |   |   |   |   |   |   |   |   |   |
| An open cell shows the planned finish. A dash means the server does not run that software. |   |   |   |   |   |   |   |   |   |   |   |
| Server | What it does |   |   | nginx | PostgreSQL | OpenSSL | BidFrame | Linux kernel | HAProxy | Node.js | Redis |
|   |   |   |   | AR-26-026 | AR-26-031 | AR-26-039 | AR-26-041 | AR-26-035 | AR-26-037 | AR-26-040 | AR-26-034 |
| lb1 | Load balancer (in service) |   |   | – | – | Open: Mar 11 | – | Open: Mar 11 | Open: Mar 11 | – | – |
| lb2 | Load balancer (standby) |   |   | – | – | Open: Mar 11 | – | Open: Mar 11 | Open: Mar 11 | – | – |
| web1 | Web server |   |   | Closed | – | Open: Mar 11 | Deferral: Mar 15 | Open: Mar 11 | – | – | – |
| web2 | Web server |   |   | Closed | – | Closed | Deferral: Mar 15 | Open: Mar 11 | – | – | – |
| web3 | Web server |   |   | Closed | – | Open: Mar 11 | Deferral: Mar 15 | Open: Mar 11 | – | – | – |
| web4 | Web server |   |   | Closed | – | Open: Mar 11 | Deferral: Mar 15 | Open: Mar 11 | – | – | – |
| rt1 | Live bidding gateway |   |   | – | – | Open: Mar 11 | – | Open: Mar 11 | – | Open: Mar 11 | – |
| rt2 | Live bidding gateway |   |   | – | – | Open: Mar 11 | – | Open: Mar 11 | – | Open: Mar 11 | – |
| redis1 | Sign-in sessions (main) |   |   | – | – | Open: Mar 11 | – | Open: Mar 11 | – | – | Open: Mar 11 |
| redis2 | Sign-in sessions (copy) |   |   | – | – | Open: Mar 11 | – | Open: Mar 11 | – | – | Open: Mar 11 |
| job1 | Lot closer and settlement |   |   | – | – | Open: Mar 11 | Deferral: Mar 15 | Open: Mar 11 | – | – | Open: Mar 11 |
| db1 | Database (main) |   |   | – | Open: Mar 11 | Open: Mar 11 | Deferral: Mar 15 | Open: Mar 11 | – | – | – |
| db2 | Database (standby) |   |   | – | Open: Mar 11 | Open: Mar 11 | – | Open: Mar 11 | – | – | – |
| db3 | Database (reporting copy) |   |   | – | Open: Mar 11 | Open: Mar 11 | – | Open: Mar 11 | – | – | – |

**Sheet: Schedule**

| Schedule: every server, every correction |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each server and correction. Start and finish cover the whole slot for that server; one restart puts several corrections in service together. |   |   |   |   |   |   |   |   |   |   |   |   |
| Server | What it does | Advisory | Correction | Exhibit C deadline | New date requested (C-7) | Start | Finish | Who does the work | Effect on bidders | Longest break (seconds) | Completed (fill in) | Status |
| web1 | Web server | AR-26-026 | nginx: supplier build 1.20.1-24.el9\_7.1 | 2026-03-05 23:59 |   | 2026-02-22 00:05 | 2026-02-22 00:06 | Automatic update | None | 0 | 2026-02-22 00:06 | Closed |
| web2 | Web server | AR-26-026 | nginx: supplier build 1.20.1-24.el9\_7.1 | 2026-03-05 23:59 |   | 2026-02-22 00:05 | 2026-02-22 00:06 | Automatic update | None | 0 | 2026-02-22 00:06 | Closed |
| web3 | Web server | AR-26-026 | nginx: supplier build 1.20.1-24.el9\_7.1 | 2026-03-05 23:59 |   | 2026-02-22 00:05 | 2026-02-22 00:06 | Automatic update | None | 0 | 2026-02-22 00:06 | Closed |
| web4 | Web server | AR-26-026 | nginx: supplier build 1.20.1-24.el9\_7.1 | 2026-03-05 23:59 |   | 2026-02-22 00:05 | 2026-02-22 00:06 | Automatic update | None | 0 | 2026-02-22 00:06 | Closed |
| db2 | Database (standby) | AR-26-031 | PostgreSQL 15.17 | 2026-03-12 23:59 |   | 2026-03-11 00:30 | 2026-03-11 00:46 | Pedro Simpson, Justin Castillo | None | 0 |   | Open |
| db3 | Database (reporting copy) | AR-26-031 | PostgreSQL 15.17 | 2026-03-12 23:59 |   | 2026-03-11 00:48 | 2026-03-11 01:04 | Pedro Simpson, Justin Castillo | None | 0 |   | Open |
| db1 | Database (main) | AR-26-031 | PostgreSQL 15.17 | 2026-03-12 23:59 |   | 2026-03-11 01:16 | 2026-03-11 01:34 | Pedro Simpson, Justin Castillo | Two holds of about 40 seconds, at 1:16 and 3:45 a.m. Bids sent during a hold go through when it ends. | 41 |   | Open |
| web1 | Web server | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 00:15 | 2026-03-11 00:27 | Patrick Dubois | None | 0 |   | Open |
| web2 | Web server | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-07 02:05 | 2026-03-07 02:13 | Abebe Ramirez | None | 0 | 2026-03-07 02:13 | Closed |
| web3 | Web server | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 00:42 | 2026-03-11 00:54 | Patrick Dubois | None | 0 |   | Open |
| web4 | Web server | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 00:54 | 2026-03-11 01:06 | Patrick Dubois | None | 0 |   | Open |
| db2 | Database (standby) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 00:30 | 2026-03-11 00:46 | Pedro Simpson, Justin Castillo | None | 0 |   | Open |
| db3 | Database (reporting copy) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 00:48 | 2026-03-11 01:04 | Pedro Simpson, Justin Castillo | None | 0 |   | Open |
| db1 | Database (main) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 01:16 | 2026-03-11 01:34 | Pedro Simpson, Justin Castillo | Two holds of about 40 seconds, at 1:16 and 3:45 a.m. Bids sent during a hold go through when it ends. | 41 |   | Open |
| lb2 | Load balancer (standby) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 01:38 | 2026-03-11 01:48 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| lb1 | Load balancer (in service) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 01:50 | 2026-03-11 02:04 | Justin Castillo, Patrick Dubois | Two breaks of about 15 seconds as traffic moves to the standby and back. Bidders reconnect by themselves. | 16 |   | Open |
| rt1 | Live bidding gateway | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 02:05 | 2026-03-11 02:16 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| rt1 | Live bidding gateway | AR-26-039 | OpenSSL 3.0.20, inside Node.js 22.22.1 | 2026-03-12 23:59 |   | 2026-03-11 02:05 | 2026-03-11 02:16 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| rt2 | Live bidding gateway | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 02:17 | 2026-03-11 02:28 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| rt2 | Live bidding gateway | AR-26-039 | OpenSSL 3.0.20, inside Node.js 22.22.1 | 2026-03-12 23:59 |   | 2026-03-11 02:17 | 2026-03-11 02:28 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| redis2 | Sign-in sessions (copy) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 02:30 | 2026-03-11 02:38 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| redis1 | Sign-in sessions (main) | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 02:39 | 2026-03-11 02:49 | Justin Castillo, Patrick Dubois | Up to 10 seconds (our estimate; not measured before). Bidders stay signed in. | 10 |   | Open |
| job1 | Lot closer and settlement | AR-26-039 | OpenSSL 3.5.1-7.el9\_7, in service | 2026-03-12 23:59 |   | 2026-03-11 03:57 | 2026-03-11 04:07 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| db1 | Database (main) | AR-26-041 | BidFrame 7.4.3 | 2026-03-13 23:59 | 2026-03-15 | 2026-03-15 01:30 | 2026-03-15 01:47 | Justin Castillo, Patrick Dubois, Pedro Simpson | Holding page and no bidding for 17 minutes. The same 17 minutes covers all six servers. | 1020 |   | Deferral requested |
| web1 | Web server | AR-26-041 | BidFrame 7.4.3 | 2026-03-13 23:59 | 2026-03-15 | 2026-03-15 01:30 | 2026-03-15 01:47 | Justin Castillo, Patrick Dubois, Pedro Simpson | Holding page and no bidding for 17 minutes. The same 17 minutes covers all six servers. | 1020 |   | Deferral requested |
| web2 | Web server | AR-26-041 | BidFrame 7.4.3 | 2026-03-13 23:59 | 2026-03-15 | 2026-03-15 01:30 | 2026-03-15 01:47 | Justin Castillo, Patrick Dubois, Pedro Simpson | Holding page and no bidding for 17 minutes. The same 17 minutes covers all six servers. | 1020 |   | Deferral requested |
| web3 | Web server | AR-26-041 | BidFrame 7.4.3 | 2026-03-13 23:59 | 2026-03-15 | 2026-03-15 01:30 | 2026-03-15 01:47 | Justin Castillo, Patrick Dubois, Pedro Simpson | Holding page and no bidding for 17 minutes. The same 17 minutes covers all six servers. | 1020 |   | Deferral requested |
| web4 | Web server | AR-26-041 | BidFrame 7.4.3 | 2026-03-13 23:59 | 2026-03-15 | 2026-03-15 01:30 | 2026-03-15 01:47 | Justin Castillo, Patrick Dubois, Pedro Simpson | Holding page and no bidding for 17 minutes. The same 17 minutes covers all six servers. | 1020 |   | Deferral requested |
| job1 | Lot closer and settlement | AR-26-041 | BidFrame 7.4.3 | 2026-03-13 23:59 | 2026-03-15 | 2026-03-15 01:30 | 2026-03-15 01:47 | Justin Castillo, Patrick Dubois, Pedro Simpson | Holding page and no bidding for 17 minutes. The same 17 minutes covers all six servers. | 1020 |   | Deferral requested |
| web1 | Web server | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 00:15 | 2026-03-11 00:27 | Patrick Dubois | None | 0 |   | Open |
| web2 | Web server | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 00:30 | 2026-03-11 00:42 | Patrick Dubois | None | 0 |   | Open |
| web3 | Web server | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 00:42 | 2026-03-11 00:54 | Patrick Dubois | None | 0 |   | Open |
| web4 | Web server | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 00:54 | 2026-03-11 01:06 | Patrick Dubois | None | 0 |   | Open |
| db2 | Database (standby) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 00:30 | 2026-03-11 00:46 | Pedro Simpson, Justin Castillo | None | 0 |   | Open |
| db3 | Database (reporting copy) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 00:48 | 2026-03-11 01:04 | Pedro Simpson, Justin Castillo | None | 0 |   | Open |
| db1 | Database (main) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 01:16 | 2026-03-11 01:34 | Pedro Simpson, Justin Castillo | Two holds of about 40 seconds, at 1:16 and 3:45 a.m. Bids sent during a hold go through when it ends. | 41 |   | Open |
| lb2 | Load balancer (standby) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 01:38 | 2026-03-11 01:48 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| lb1 | Load balancer (in service) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 01:50 | 2026-03-11 02:04 | Justin Castillo, Patrick Dubois | Two breaks of about 15 seconds as traffic moves to the standby and back. Bidders reconnect by themselves. | 16 |   | Open |
| rt1 | Live bidding gateway | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 02:05 | 2026-03-11 02:16 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| rt2 | Live bidding gateway | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 02:17 | 2026-03-11 02:28 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| redis2 | Sign-in sessions (copy) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 02:30 | 2026-03-11 02:38 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| redis1 | Sign-in sessions (main) | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 02:39 | 2026-03-11 02:49 | Justin Castillo, Patrick Dubois | Up to 10 seconds (our estimate; not measured before). Bidders stay signed in. | 10 |   | Open |
| job1 | Lot closer and settlement | AR-26-035 | Linux kernel 5.14.0-611.34.1 | 2026-03-17 23:59 |   | 2026-03-11 03:57 | 2026-03-11 04:07 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| lb2 | Load balancer (standby) | AR-26-037 | HAProxy 2.8.14-1.el9\_7.2 | 2026-03-18 23:59 |   | 2026-03-11 01:38 | 2026-03-11 01:48 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| lb1 | Load balancer (in service) | AR-26-037 | HAProxy 2.8.14-1.el9\_7.2 | 2026-03-18 23:59 |   | 2026-03-11 01:50 | 2026-03-11 02:04 | Justin Castillo, Patrick Dubois | Two breaks of about 15 seconds as traffic moves to the standby and back. Bidders reconnect by themselves. | 16 |   | Open |
| rt1 | Live bidding gateway | AR-26-040 | Node.js 22.22.1 | 2026-03-20 23:59 |   | 2026-03-11 02:05 | 2026-03-11 02:16 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| rt2 | Live bidding gateway | AR-26-040 | Node.js 22.22.1 | 2026-03-20 23:59 |   | 2026-03-11 02:17 | 2026-03-11 02:28 | Justin Castillo, Patrick Dubois | About 15 seconds for half of the live connections. They reconnect by themselves. | 16 |   | Open |
| redis2 | Sign-in sessions (copy) | AR-26-034 | Redis 7.2.13 | 2026-04-01 23:59 |   | 2026-03-11 02:30 | 2026-03-11 02:38 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |
| redis1 | Sign-in sessions (main) | AR-26-034 | Redis 7.2.13 | 2026-04-01 23:59 |   | 2026-03-11 02:39 | 2026-03-11 02:49 | Justin Castillo, Patrick Dubois | Up to 10 seconds (our estimate; not measured before). Bidders stay signed in. | 10 |   | Open |
| job1 | Lot closer and settlement | AR-26-034 | Redis 7.2.13 | 2026-04-01 23:59 |   | 2026-03-11 03:57 | 2026-03-11 04:07 | Justin Castillo, Patrick Dubois | None | 0 |   | Open |

**Sheet: Dates and minutes**

| Dates and minutes |   |   |   |
|---|---|---|---|
| All times are Central. Shaded rows are quiet periods under C-4, when nothing is changed. |   |   |   |
| Day | Hours | What happens | Effect on bidders |
| Tue Mar 10 | Afternoon | Temporary block on the BidFrame export route takes effect. Letter, deferral request and notice sent by 5:00 p.m. | None |
| Wed Mar 11 | 12:00 to 5:00 a.m. | Six corrections on all 14 servers: OpenSSL, PostgreSQL, Linux kernel, HAProxy, Node.js, Redis. Nothing runs between 2:50 and 3:40 a.m., while settlement runs. | Seven breaks, none over 60 seconds, about 2½ minutes in all. No planned Interruption. |
| Wed Mar 11 to Thu Mar 12 | 10:00 a.m. Wed until the last lot closes Thu | Quiet period. Comal Ridge lots 211 to 236 close in the March 12 San Antonio sale. | None |
| Thu Mar 12 | By 5:00 p.m. | Written confirmation of the corrections finished Wednesday (C-8). End of the two Business Days to object to the deferral (C-7(c)). | None |
| Thu Mar 12 | 10:00 to 11:59 p.m. | Reserve time, after the quiet period and before the 11:59 p.m. deadline. Used only if something other than the databases is left over from Wednesday. | None if unused. If used, the same short breaks as Wednesday. |
| Fri Mar 13 | 12:10 to 5:15 a.m. | Database preparation for BidFrame 7.4.3, done while the site runs (Pedro Simpson, Abebe Ramirez). This shortens the Sunday Interruption. | None |
| Sat Mar 14 | 12:00 to 5:00 a.m. | No work by us. Our hosting company replaces its storage controllers. | Up to two pauses of no more than 45 seconds each, per the hosting company. |
| Sun Mar 15 | 1:30 to 1:47 a.m. | Planned Interruption: BidFrame 7.4.3 goes into service. If another sale is still closing at 1:30, the start moves later, to 2:15 a.m. at the latest. | Holding page and no bidding for 17 minutes. Bidders stay signed in. |
| Mon Mar 16 | By 5:00 p.m. | Written confirmation that BidFrame is complete (C-8). | None |
| Mon Mar 16 to Wed Mar 18 | 10:00 a.m. Mon until the last lot closes Wed | Quiet period. Spring Repossession Sale, 1,120 lots. | None |
| Fri Mar 20 | 1:30 to 1:47 a.m. | Fallback date for BidFrame 7.4.3, used only if Sunday does not go ahead. | The same 17 minutes, in place of Sunday. |
| Planned Interruption minutes in March (C-5(b)) |   |   |   |
| Allowed in a calendar month |   |   | 30 |
| Used March 3, 2:10 to 2:19 a.m. (certificate change, notified February 25) |   |   | 9 |
| Planned March 15 |   |   | 17 |
| Left for the rest of March |   |   | 4 |
| How the deadlines are counted (C-3) |   |   |   |
| Critical, 9.0 to 10.0: 7 calendar days. High, 7.0 to 8.9: 14 days. Medium, 4.0 to 6.9: 30 days. The day after publication is day one and the last day ends at 11:59 p.m. |   |   |   |
| A correction is shown as closed only when the corrected software is the software running on that server, not when the file has been installed (C-3(b)). |   |   |   |
| Breaks of 60 seconds or less are not Interruptions under C-1 and do not count toward the 30 minutes. Expected lengths come from our maintenance log; the Redis figure is an estimate. |   |   |   |

## Run\_Sheet\_for\_N\_Murray\_2026-03-10.docx

[Open the file](output/Run_Sheet_for_N_Murray_2026-03-10.docx) · Word document, 59 KB

**Run sheet: bidding platform security patches, March 10 to 20, 2026**

To: Nicholas Murray, Director of Information Technology. From: Justin Castillo. Written Tuesday, March 10, 2026.

Internal. Not for Comal Ridge. All times are Central daylight time (UTC minus 5). Server clocks are UTC.

Seven of the eight fixes are still open. nginx is done. Six go in tonight (Wednesday, midnight to 5:00 a.m.) with one restart per server and no interruption over 60 seconds. BidFrame 7.4.3 goes in on Sunday, March 15, at 1:30 a.m. with 17 minutes of downtime, after online database work on Friday.

| **When**                                       | **What**                                                                   | **Who**                | **Bidders**                   | **Cannot run past**                                    |
|------------------------------------------------|----------------------------------------------------------------------------|------------------------|-------------------------------|--------------------------------------------------------|
| Tue Mar 10, 3:15 p.m.                          | Block the export route (section 2)                                         | Justin + second person | None                          | 4:45 p.m. The letter says it is in force               |
| **Wed Mar 11, 12:00 to 4:45 a.m.**             | OpenSSL, PostgreSQL, kernel, HAProxy, Node.js, Redis on all 14 (section 3) | Justin, Patrick, Pedro | Seven breaks, each under 60 s | 2:50 to 3:40: hands off. All changes stop at 9:30 a.m. |
| Wed 10:00 a.m. to Thu, last lot                | **QUIET. Comal Ridge lots 211 to 236 are in sale 26-032**                  | Nobody                 |                               |                                                        |
| Thu Mar 12, 5:00 p.m. to midnight              | Rehearsal on staging, then leftovers (section 5)                           | Justin, Abebe          | None                          | 11:59 p.m. (OpenSSL and PostgreSQL deadline)           |
| **Fri Mar 13, 12:05 to 5:15 a.m.**             | BidFrame database work, online (section 6)                                 | Pedro, Abebe           | None                          | 6:00 a.m.                                              |
| Sat Mar 14, 12:00 to 5:00 a.m.                 | Alamo Ridge storage work. No changes by us (section 7)                     | Patrick, Pedro watch   | Two pauses, up to 45 s each   |                                                        |
| **Sun Mar 15, 1:30 to 1:47 a.m.**              | BidFrame 7.4.3 (section 8)                                                 | Justin, Patrick, Pedro | **17 min down, limit 21**     | Latest start 2:15. Off the database by 2:50            |
| Mon Mar 16, 10:00 a.m. to Wed Mar 18, last lot | **QUIET. Sales 26-034A and B**                                             | Nobody                 |                               |                                                        |
| Fri Mar 20, 1:30 a.m.                          | Fallback for BidFrame only (section 9)                                     | Justin, Patrick, Pedro | 16 to 17 min                  | Deferral limit: March 23                               |

##### December’s steps will not work as they stand

| **What changed since December 14**                                         | **What would happen**                                                                                                                                             | **What this sheet does**                                                           |
|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| Redis saves nothing to disk, and Sentinel waits 60 s instead of 5 (Jan 22) | A 47-second reboot of redis1 comes back empty before Sentinel reacts, and redis2 copies the empty set. About 18,000 sessions are lost and everyone is signed out. | Patches the copy first, moves the sessions over, then reboots redis1 (W11, W12)    |
| Every bid waits for db2 to confirm it (Jan 20)                             | Rebooting db2 stops all bids for about 4 minutes.                                                                                                                 | Lets db3 confirm as well while we work. The board’s two-copy rule still holds (W3) |
| Clocks changed March 8. Settlement is set for 08:00 UTC                    | It now starts at **3:00 a.m.**, not 2:00, and ends about 3:35.                                                                                                    | Hands off from 2:50 to 3:40 (W13)                                                  |
| Automatic updates run at 06:00 to 07:00 UTC                                | Now 1:00 to 2:00 a.m., inside our window, and also inside the quiet periods.                                                                                      | Turns them off on all 14 until March 19 (W0)                                       |
| OpenSSL packages are locked on lb2                                         | The update skipped it, and the report still looked clean.                                                                                                         | Removes the lock (W8)                                                              |
| lb1 takes the address back as soon as it boots                             | An extra break before anyone has checked lb1.                                                                                                                     | Holds keepalived off until lb1 is checked (W9)                                     |

**OpenSSL is not finished.** The package is on 13 servers, but only web2 has restarted everything since. The other 12 still run the old library from memory (the DEL lines in Abebe’s collection). lb2 does not have the package. Node.js on rt1 and rt2 carries its own OpenSSL 3.0.17. I have told Ms. Webb it is open.

**BidFrame takes 17 minutes, not ten.** Signing the ledgers takes 0.25 seconds per open lot. Staging had 412 open lots. Early on Sunday we will have 2,400 (620 + 500 + 540 + 410 + 330). That is 10:00 instead of 1:43 and brings Abebe’s 7:55 to about 16:15. Run as supplied, the schema file would also rewrite 61.4 million bids and build an index, which adds about 45 minutes. Friday’s work removes that. We have 21 of March’s 30 minutes left, because March 3 used nine.

##### Your approval

| **Approved to start**                              | **Signature** | **Date and time** |
|----------------------------------------------------|---------------|-------------------|
| Wednesday, March 11 work (section 3)               |               |                   |
| Friday and Sunday BidFrame work (sections 6 and 8) |               |                   |

#### 1. Before the first command

##### People

| **Name**                   | **For**                                                                                  | **Phone**               |
|----------------------------|------------------------------------------------------------------------------------------|-------------------------|
| Justin Castillo            | Runs Wednesday and Sunday. Any question on this sheet                                    |                         |
| Pedro Simpson              | Anything on db1, db2, db3. In Denver from Sunday afternoon, not reachable until March 19 |                         |
| Patrick Dubois             | Load balancers                                                                           |                         |
| Abebe Ramirez              | Friday night, staging, state_collect.sh                                                  |                         |
| Nicholas Murray            | Any interruption over 60 seconds, any minute over 21, any sign of intrusion              |                         |
| Isabella Hall, Alamo Ridge | Change ARDC-CHG-20931, closing notice                                                    | 210-555-0148            |
| Stephanie Soto, Gavelworks | Engineer on the line for Sunday. **Book by noon Thursday, March 12**                     | upgrades@gavelworks.com |

Nicholas: please write in the mobile numbers before midnight. I do not have them in the folder.

##### Rules for every night

- Two people on anything that touches a load balancer or a database. Pedro is one of them for a database.

- One server at a time in each group. The next one starts only when the check on the last one has passed.

- Outside Sunday’s window, no break may pass 60 seconds. Over 60 seconds is an Interruption we gave no notice of.

- Write the real time in every “Done at” box. Keep \~/patch/evidence for 24 months (C-8).

- Nothing changes in a quiet period, not even a reload.

##### Set up once on ops1, as a user with ssh and sudo on all 14 servers

[TABLE]

Pedro puts the pgbadmin password in root’s .pgpass on the seven pgbouncer hosts (127.0.0.1:6432) before midnight. Open a tmux session, and start this in a second window. It is our record of every break:

[TABLE]

#### 2. Tuesday, March 10: temporary block

Attempts on this flaw have been seen elsewhere since March 7. The block covers the route itself and the old address /feeds/lots.csv, which the web servers rewrite to the same route. Comal Ridge’s feed addresses stay open.

[TABLE]

[TABLE]

**Side effect to pass on:** the old address is printed in the consignor handbook (KB-212). Other consignors who use it will be refused until Sunday. Mei Carter should tell them today.

**For you to decide:** the Gavelworks notes say the CSV export also prints reserve prices on lots marked “reserve private” (BF-8907). That export needed no sign-in, so private reserves may have been readable by anyone, and they may still be in Comal Ridge’s feed until Sunday. The letter says only that the column will be blank from Sunday.

#### 3. Wednesday, March 11: six fixes on 14 servers

**Decision points.** W6 must start by 2:20 a.m. or wait until 3:45. No step may be unfinished at 2:50; if it will not fit, start it at 3:40. Target finish is 4:45. The team is on until 8:00. At 9:30 everything stops, whatever is left.

##### 3.1 Going back on one server

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

#### 4. Wednesday 10:00 a.m. to Thursday, last lot closed: quiet

Comal Ridge has 26 lots in sale 26-032, so this is a Lender Sale. The last lot is scheduled for 12:40 p.m. on Thursday. Sales this size have run 29 to 38 minutes over, so expect 1:10 to 1:20 p.m. Take the actual close from the lot closer. Paperwork only:

- **Today if possible:** the other consignors need notice of Sunday’s 17 minutes too, as they had for March 3 (you and Mei Carter).

- **By noon Thursday:** book the Gavelworks engineer for Sunday, 1:00 to 4:00 a.m. Do it Wednesday.

- **By 5:00 p.m. Thursday:** written confirmation to Ms. Webb of what was finished, and what the log search (T2) found. If OpenSSL or PostgreSQL is unfinished on any server, a C-7 deferral request goes with it. After 5:00 p.m. it counts as Friday, which is too late.

- Once a day until March 19, read dnf updateinfo list security on one host of each kind, because automatic updates are off.

#### 5. Thursday, March 12, 5:00 p.m. to midnight: rehearsal and leftovers

**5:00 to 9:00 p.m., staging only (Justin, Abebe).** Put staging back on 7.4.2 first. Friday does not start unless all five pass:

- Run F1, F2 and F3 as written. schema:verify passes.

- bf upgrade:schema then skips sections 1 to 3 and runs only section 4. Note the seconds: \_\_\_\_\_\_

- Stop the staging standby, run S3 and S4, then use way back C. Note the minutes: \_\_\_\_\_\_

- Use way back A before ledger:resign, then upgrade again.

- Run settlement:run on 7.4.3, with the bank file pointed at a test folder. Sunday’s 3:00 a.m. run will be the first one on the new version.

**10:00 to 11:59 p.m., production leftovers (not databases, because Pedro is off).** Web servers, gateways, Redis and job1 from 10:00, using the same steps. Load balancers after 11:00, when there are fewer connections. If a database is left over, Pedro and Abebe patch it on Friday in place of section 6, and BidFrame moves to March 20.

#### 6. Friday, March 13, 12:05 to 5:15 a.m.: BidFrame database work, online

Pedro types, Abebe checks. BidFrame 7.4.2 keeps running normally with these additions in place (Gavelworks release notes). Never run bf upgrade:schema tonight, and never run the supplied SQL file: both lock the bids table for about 45 minutes. All work is on db1, directly, not through pgbouncer.

**Decision point.** Work stops for settlement from 2:50 to 3:40. At 6:00 stop for good. If what is left needs no more than 40 minutes, finish it on Saturday after 5:15 a.m. If it needs more, BidFrame moves to March 20 and Justin tells Ms. Webb on Friday.

[TABLE]

[TABLE]

[TABLE]

[TABLE]

#### 7. Saturday, March 14: hands off

- 12:00 to 5:00 a.m.: Alamo Ridge replaces both storage controllers. No reboots, upgrades or heavy database work. Portal consoles, snapshots and power controls are locked from 11:00 p.m. Friday until the change is closed.

- Patrick and Pedro watch watch.sh and replication. Two pauses of up to 45 seconds are expected. Sentinel (60 s) should not react.

- After the closing notice, run check on all 14 and look at replication. Only Friday’s leftovers may run, from 5:15 to 6:00 a.m.

- No closing notice by 12:30 a.m. on Sunday means no upgrade on Sunday, because we would have no console.

#### 8. Sunday, March 15: BidFrame 7.4.3

One notified interruption, 1:30 to 1:47 a.m. Every time below is on the stopwatch from the first “bf down”.

| **Stopwatch**  | **Step**                                            | **Length** |
|----------------|-----------------------------------------------------|------------|
| 0:00 to 1:05   | Holding page up, gateways and closer stopped (S2)   | 1:05       |
| 1:05 to 1:12   | Schema: sections 1 to 3 skipped, section 4 run (S3) | 0:07       |
| **2:00**       | **GO LINE: start signing, or go back (S4)**         |            |
| 1:12 to 11:12  | Sign 2,400 lots at 0.25 s each (S4)                 | 10:00      |
| 11:12 to 11:52 | Switch to 7.4.3, restart PHP (S5)                   | 0:40       |
| 11:52 to 14:12 | Warm the cache (S6)                                 | 2:20       |
| 14:12 to 16:12 | Start, check, open (S6)                             | 2:00       |
| **21:00**      | **All that is left of March’s 30 minutes**          | 4:48 spare |

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Ways back

**A. Before ledger:resign starts. 3 minutes.**

[TABLE]

If you leave at T+2:00, the site is up by T+5:00 and 16 minutes are left for March. March 20 needs about 15:40 (2,260 open lots). It would be a second interruption, so Nicholas has to agree to it.

**B. Signing is slow but moving. Keep going.** If the 800-lot line comes later than 4:40 after the start, the night will pass 21:00. Phone Nicholas at once. Do not go back for slowness alone, because going back takes about as long.

**C. Signing fails or stands still for 2 minutes.** The Gavelworks engineer has until T+13:00. Then go to db3, which still holds the database from before the upgrade. No bids are lost, because none were taken. Allow 8 minutes (an estimate until Thursday’s rehearsal).

[TABLE]

Bids are then on one server only, which breaks the board’s rule. Tell Nicholas. Pedro rebuilds db2 and db1 from db3 with pg_basebackup before he leaves on Sunday, then sets synchronous_standby_names on db3. It must be finished before 10:00 a.m. Monday. Leave the export block on.

[TABLE]

[TABLE]

[TABLE]

[TABLE]

#### 9. After Sunday

- **Monday, March 16, 5:00 p.m.:** confirmation to Ms. Webb. Quiet from 10:00 a.m. that day until sale 26-034B’s last lot closes on Wednesday. It is scheduled for 12:46 p.m., so expect about 1:15.

- **Friday, March 20, fallback:** use section 8 unchanged, starting at 1:30 a.m. Book Gavelworks again by noon on Thursday, March 19. About 2,260 lots will be open (540 + 410 + 520 + 330 + 460), so expect about 15:40. First work out the minutes left: 21 less whatever Sunday used.

- **Thursday, March 19:** turn automatic updates back on with systemctl enable --now dnf-automatic.timer on all 14, with your go-ahead. If we are using March 20, do it after that. They should run after settlement in future, and never in a quiet period.

- **Not covered here:** ops1 and the five staging servers were not in Abebe’s collection. They need the same OpenSSL and kernel fixes.

##### What I had to assume

- The key of the bids table is a bigint named id (checked in F1).

- ops1 has ssh and sudo to all 14, and state_collect.sh is in \~/patch.

- bf down and bf up are run on each web server, as on staging. If one server sets it for all, run it once.

- File paths for the load balancer logs and the 7.4.3 release files. Check them before you use them.

- The database and Redis steps were tried on small test copies (PostgreSQL 16, Redis 7.0), not on our versions or our data. Staging on Thursday is the first full test of the BidFrame steps.
