# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0048213\_change\_procedure.docx

[Open the file](output/CHG0048213_change_procedure.docx) · Word document, 153 KB

Solomon Valley Freight Lines, Inc. Change procedure, WEB-STD-014

Customer portal and shipper API: move to Northgate

| **Change**         | CHG0048213, Normal / High                                                             |
|--------------------|---------------------------------------------------------------------------------------|
| **Window**         | Saturday 25 April 2026 22:00 to Sunday 26 April 2026 04:00 CDT                        |
| **Version**        | 0.1, for the Board meeting of Thursday 16 April 2026, 14:00. Becomes 1.0 on approval. |
| **Author**         | To be entered by the Change Manager                                                   |
| **Bridge lead**    | Frances Harper, 785-555-0112. Relief: Andrew Cooper, 785-555-0116                     |
| **Decision maker** | Harold Cole, 785-555-0101. Theresa Brooks, 785-555-0104, if he cannot be reached      |
| **Bridge**         | 785-555-0199, code 48213#                                                             |

#### 1. Summary

The customer portal (my) and the shipper API (api) move from the Salina servers to Northgate, and pgnew01 replaces pgsal01 as the live database.

| **Bookings closed**      | **Sunday 01:18 to 02:09, 51 minutes.** Limit 60. Customers are told 01:18 to 02:18.                                                                                                                                                |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Go / no-go**           | **02:03 to 02:08.** The decision must be made by 02:11. With no decision by then, the change is backed out.                                                                                                                        |
| **Back-out**             | 28 minutes. Available only until bookings open on Northgate at 02:08.                                                                                                                                                              |
| **What customers see**   | Tracking and sign-in stay up throughout. Pickups, BOLs, quotes and claims are closed for the 51 minutes. Afterwards everyone signs in to the portal again, and anything typed but not saved is lost. API customers change nothing. |
| **What stays in Salina** | The API address and the two edge servers. Seven API customers cannot reach Northgate directly, so the edge passes API traffic on to it.                                                                                            |

#### 2. Departures from the approved change request

The Board is asked to agree the six departures below. Each follows from evidence in the change folder, not from a change of purpose.

|     | **Approved**                                                               | **Proposed**                                                                                                                                                           | **Why**                                                                                                                                                                                                                                                                                                                                                                                                                                                      | **The Board agrees**                                                         |
|-----|----------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| 1   | **2.2** Point both my and api at Northgate.                                | Point my only. Leave api at 198.51.100.20. The Salina edge passes API traffic to Northgate.                                                                            | Seven of the 34 API customers would be cut off (section 7.3). Two have firewalls that allow only 198.51.100.20; one of them, Prairie Harvest, needs 15 business days to change. Northgate refuses connections older than TLS 1.2 or that do not name the host, and the edge log shows five customers connecting that way. All 34 use one name, so it cannot be moved for some only, and changing Northgate’s settings would not help the two with firewalls. | api moves later, once all seven are ready.                                   |
| 2   | **2.5** Power down edge01 and edge02; collection Mon 27 April (FAC-20877). | Keep both running. Postpone the collection.                                                                                                                            | Follows from 1. All API traffic passes through them. The rehearsal power-off test ran only our own checks, which use none of the older connections.                                                                                                                                                                                                                                                                                                          | Both stay until api moves. Target: before support ends on 30 September 2026. |
| 3   | **2.3** Redirects as in url_map.csv, all 301.                              | Same 62 redirects, all permanent. Four use 308 instead of 301.                                                                                                         | About 49,000 requests a month are forms posted from customers’ own sites (tracking, sign-in, quick quote, pickup). After a 301 a browser drops what was typed; after a 308 it sends it on.                                                                                                                                                                                                                                                                   | Four lines changed to 308 (section 4.3).                                     |
| 4   | **2.4** Changing portal-db moves the scheduled jobs.                       | Also change J01 and J05 beforehand so that they use portal-db.                                                                                                         | J01 (rates and fuel) connects to pgsal01 by name and J05 to its address, so neither would follow. J01 would be refused and lost for a week; J05 would be skipped without an alert.                                                                                                                                                                                                                                                                           | Two job settings changed before the window.                                  |
| 5   | **4** Return to Salina possible at any point in the window.                | Possible until bookings open at 02:08. After that we correct faults at Northgate.                                                                                      | Replication is cut before opening. Bookings taken on Northgate would not exist in Salina, and Dispatch requires that no confirmed pickup is lost.                                                                                                                                                                                                                                                                                                            | 02:08 is the point of no return. No decision by 02:11 means back-out.        |
| 6   | Not mentioned.                                                             | Three further settings, tested before the window: Northgate trusts the edge addresses; multiple tracking stays up while bookings are closed; the closed page displays. | Northgate allows 1,200 API requests a minute per address, and would see only the two edge addresses. Weekday peak is 3,140, about 1,570 each: requests would be refused from Monday 08:00. The other two are faults in the exported edge configuration (section 4.3).                                                                                                                                                                                        | Settings 1, 3 and 4 in section 4.3.                                          |

#### 3. Timing

##### 3.1 The night

(picture)

| **Time (CDT)**  | **What happens**                                                  | **State of the service**   |
|-----------------|-------------------------------------------------------------------|----------------------------|
| Sat 22:00–22:40 | Readiness. Redirects loaded. Checks 1–14 on Northgate in preview. | Salina live, bookings open |
| Sat 23:05–23:34 | Closed months compared.                                           | Salina live, bookings open |
| Sun 00:02–00:43 | Prairie Harvest batch runs as normal.                             | Salina live, bookings open |
| 01:00–01:05     | Decision to close bookings.                                       | Salina live, bookings open |
| **01:18**       | **Bookings close.** Database moved, compared and checked.         | Tracking only              |
| **02:03–02:08** | **Go / no-go.**                                                   | Tracking only              |
| **02:09**       | **Bookings open on Northgate.** portal-db changed by 02:10.       | Northgate live             |
| 02:15–03:05     | J01 loads rates and fuel into pgnew01.                            | Northgate live             |
| 02:14–03:50     | Outside checks, overnight batches confirmed, bridge closes.       | Northgate live             |

##### 3.2 Why bookings close at 01:18

The closure (51 minutes) and a back-out (28 minutes) must both avoid four fixed events and end inside the window. One start time does.

| **Close at**                     | **Open at** | **Result**                                                                                                                                                                                            |
|----------------------------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 23:00, at the western cut-off    | 23:51       | Rejected. A back-out called at 23:50 would end at 00:18. Prairie Harvest starts at 00:02, tries once more after two minutes, and is then rejected until Monday.                                       |
| 00:45, after Prairie Harvest     | 01:36       | Rejected. Cimarron Valley sends at 01:15. Their job does not retry and marks the file as sent, so about 20 BOLs would be lost without anyone knowing.                                                 |
| **01:18, after Cimarron Valley** | **02:09**   | **Chosen.** Opens before J01 at 02:15. A back-out also makes Salina writable before 02:15. The only batch that meets the closure is Salt Fork at 01:30, which retries every 10 minutes for six hours. |
| 03:06, after J01                 | 03:57       | Rejected. A back-out called at 03:56 would end at 04:24, outside the window.                                                                                                                          |

##### 3.3 How the durations were worked out

Durations are from the rehearsal capture of 11 April, rounded up to the minute. Only the database comparison depends on volume: production has 360 million rows against 240 million, a factor of 1.5 for both the closed months (285 ÷ 190) and the open part (75 ÷ 50).

| **Part of the closure**                   | **Rehearsal clock (UTC)**            | **Measured** | **For production**         | **Plan (min)** |
|-------------------------------------------|--------------------------------------|--------------|----------------------------|----------------|
| Edge to freeze; writes in progress finish | 14:41:00–14:43:30                    | 2:30         | Same                       | 3              |
| Salina read only; sessions recycled       | 14:43:42–14:44:59                    | 1:17         | Same                       | 2              |
| Replication to zero, stable for 120 s     | 14:46:00–14:51:17                    | 5:17         | Same                       | 6              |
| Compare April and unpartitioned tables    | 18:23:55–18:28:47                    | 4:52         | × 1.5 = 7:18               | 8              |
| Detach replication                        | 15:16:00–15:17:27                    | 1:27         | Same                       | 2              |
| Northgate to live                         | 15:18:00–15:26:45                    | 8:45         | Same: three rounds in both | 9              |
| Checks 15–26                              | 15:44:00–15:46:30, 16:00:00–16:12:21 | 14:51        | Same                       | 15             |
| Go / no-go call                           | —                                    | —            | Standard, section 5        | 5              |
| Edge to passthrough, confirmed            | 16:17:00–16:17:34                    | 0:34         | Same                       | 1              |
| **Bookings closed**                       |                                      |              |                            | **51**         |

| **Outside the closure**  | **Rehearsal clock (UTC)** | **Measured** | **For production**         | **Plan (min)** |
|--------------------------|---------------------------|--------------|----------------------------|----------------|
| Compare closed months    | 18:05:03–18:23:55         | 18:52        | × 1.5 = 28:18              | 29             |
| Checks 1–14 in preview   | 14:15:00–14:32:00         | 17:00        | Same                       | 17             |
| Publish portal-db        | 16:20:59–16:22:34         | 1:35         | Same                       | 2              |
| Publish my               | 16:17:54–16:20:51         | 2:57         | Same                       | 3              |
| Checks 1–14 from outside | 16:25:00–16:35:59         | 10:59        | Same                       | 11             |
| Back-out                 | 17:30:00–17:58:00         | 28:00        | Same: four servers in both | 28             |

Run in the rehearsed order, the closure would take 96 minutes in production: 36 for a full comparison and 32 for all 26 checks. Comparing the closed months beforehand saves 28, and passing checks 1–14 beforehand saves 17. Scheduled jobs and J01 were not rehearsed; their times come from the production reference workbook.

##### 3.4 Latest times

| **Limit**                       | **Time**  | **Set by**                                                                                                                                                                                            |
|---------------------------------|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Latest start of the closure     | **01:21** | 50 minutes to the decision at 02:11, 2 to publish portal-db, 1 for the old address to expire: 02:14, one minute before J01.                                                                           |
| Latest decision, go or back-out | **02:11** | J01 at 02:15 must find a writable database, whichever way the decision goes. A back-out called at 02:11 has Salina writable by 02:12 and bookings open by 02:39, 81 minutes after closing (limit 90). |

There are therefore three minutes in hand in the closure. Each step shows its own latest finish; Frances does not wait for the call if one is missed.

##### 3.5 The Board’s conditions

| **No.** | **Condition**                               | **How it is met**                                                                                                                                                                       |
|---------|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1      | All work inside the window                  | Bridge closes 03:50. The latest back-out ends 02:39.                                                                                                                                    |
| C2      | Closed 60 minutes at most, 90 if backed out | 51 minutes planned, 54 at the latest. Back-out: 78 minutes planned, 81 at the latest.                                                                                                   |
| C3      | Tracking throughout                         | Served by Salina until 02:08, then Northgate. Job J02 is held from 01:16 to 02:12, so scans may be about an hour old, which Dispatch accepts.                                           |
| C4      | Western cut-off and Prairie Harvest         | Cut-off is 23:00 CDT. Bookings stay open to 01:18, and do not close until the batch is seen to finish (step 14).                                                                        |
| C5      | J01 not missed                              | J01 follows portal-db, which is correct by 02:14 on either outcome. Steps 47 and 58 confirm it.                                                                                         |
| C6      | Full comparison before customers write      | Done in two parts. Months to March have been read only since 2 April and are compared at 23:05; everything else is compared at 01:29, after writes stop. Together they cover every row. |
| C7      | Every check passes before opening           | Checks 1–14 pass in preview at 22:20 and 15–26 on the live release at 01:48. Checks 1–14 run again from outside at 02:14.                                                               |
| C8      | Five days’ notice                           | Sent Monday 20 April by 16:00, more than five days before the window opens.                                                                                                             |

#### 4. Preparation

##### 4.1 What must be done, by whom, by when

| **No.** | **Due (2026)**   | **Owner**      | **Action**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---------|------------------|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **P1**  | Fri 17 Apr 12:00 | Theresa Brooks | Send Mainframe Services (785-555-0130) the written request: in profile SVFPORT1, change the database host from pgsal01.svf.internal:5432 to portal-db.svf.internal:5432. Ask them to confirm, by Wed 22 Apr 12:00, that (a) the profile is changed, (b) it looks the name up afresh at each run, and (c) the mainframe can open a connection to pgnew01.svf.internal:5432, and from which address (10.20.2.8, mf-gateway, is expected at step 47). They need 2 business days, so Wed 22 Apr is the last day a request could work. |
| **P2**  | Fri 17 Apr 12:00 | Theresa Brooks | Postpone Facilities ticket FAC-20877 (collection of edge01 and edge02 on Mon 27 Apr). Get written confirmation: both servers will still be carrying customers that morning.                                                                                                                                                                                                                                                                                                                                                       |
| **P3**  | Mon 20 Apr 16:00 | Diane Schmidt  | Send the customer notice to all portal users and API customers, once P5 has passed. If P5 fails, first take out the words about tracking boxes.                                                                                                                                                                                                                                                                                                                                                                                   |
| **P4**  | Tue 21 Apr 12:00 | Priya Kaplan   | With Andrew, test setting 1 (trusted addresses) and older API systems in the rehearsal space: section 4.2. Put the result on the change record.                                                                                                                                                                                                                                                                                                                                                                                   |
| **P5**  | Mon 20 Apr 14:00 | Priya Kaplan   | Test setting 2 (four redirects to 308) in the rehearsal space: section 4.2. Put the result on the change record.                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **P6**  | Tue 21 Apr 16:00 | Andrew Cooper  | Test settings 3 and 4 (edge) in the rehearsal space: section 4.2. Put the result on the change record.                                                                                                                                                                                                                                                                                                                                                                                                                            |
| **P7**  | Tue 21 Apr 16:00 | Sophia Gray    | Run steps 34 to 36 in the rehearsal space (pgsal-reh to pgnew-reh): section 4.2. Put the result on the change record.                                                                                                                                                                                                                                                                                                                                                                                                             |
| **P8**  | Tue 21 Apr 16:30 | Folake Alvarez | Enter both time-to-live changes for the 17:30 publish (section 4.3). Check them on Wed 22 Apr at 09:00. Wed and Thu are in reserve; there is no publish on Friday or at the weekend.                                                                                                                                                                                                                                                                                                                                              |
| **P9**  | Wed 22 Apr 17:00 | Priya Kaplan   | After P4 passes, apply setting 1 in production and record the new revision number. Section 4.3.                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| **P10** | Wed 22 Apr 17:00 | Priya Kaplan   | After P5 passes, put url_map_CHG0048213.csv in the working directory on ops2. Section 4.3.                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **P11** | Wed 22 Apr 21:00 | Andrew Cooper  | After P6 passes, put settings 3 and 4 on edge01 and edge02. Section 4.3.                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| **P12** | Wed 22 Apr 17:00 | Andrew Cooper  | Change J05 to follow portal-db (section 4.3). Confirm its 03:30 run on Thu 23 Apr.                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| **P13** | Thu 23 Apr 12:00 | Sophia Gray    | Confirm on the change record that pgnew01 has its own backup, with the first run after the move scheduled for Sun 26 Apr. The change folder does not mention one.                                                                                                                                                                                                                                                                                                                                                                 |
| **P14** | Thu 23 Apr 16:00 | Andrew Cooper  | Confirm that Priya can sign in to edge01, edge02, ops2 and sched01 and use laptop-lte, so that she can run Andrew’s steps if he relieves Frances.                                                                                                                                                                                                                                                                                                                                                                                 |
| **P15** | Fri 24 Apr 12:00 | Frances Harper | Agree with Janet Williamson: bookings close 01:18, open by 02:18; two people on the night desk with paper forms. Print the run sheet.                                                                                                                                                                                                                                                                                                                                                                                             |
| **P16** | Fri 24 Apr 12:00 | Theresa Brooks | Confirm that the results of P4 to P7 are on the change record. This is the WEB-STD-014 deadline. If one is missing or failed, the change does not go ahead on 25 April.                                                                                                                                                                                                                                                                                                                                                           |

##### 4.2 Tests in the rehearsal space

WEB-STD-014 section 4 requires these, with results on the change record by Friday 24 April, 12:00.

[TABLE]

##### 4.3 Production settings, exactly as they are to be

**P8. Time-to-live, on ops2.** Enter without --publish. api is not touched.

> dnsctl set my.solomonvalleyfreight.com CNAME edge-sal.solomonvalleyfreight.com --ttl 60
>
> dnsctl set portal-db.svf.internal CNAME pgsal01.svf.internal --ttl 60

**P9. Setting 1, Northgate trusts the edge, on ops2.** Export, change the one line shown under client_address, apply, and export again to confirm. To undo: ngctl --space svf-prod config rollback --to 41

> ngctl --space svf-prod config export \> svf-prod_CHG0048213.json
>
> "trusted_proxies": \["198.51.100.21", "198.51.100.22"\],
>
> ngctl --space svf-prod config apply svf-prod_CHG0048213.json

**P10. Setting 2, redirects, on ops2.** This command changes 301 to 308 on four lines (login.do, track.do, quote/quick.do, pickup/request.do) and nothing else. The import is step 9.

> sed -E 's#^(/webship/(login\|track\|quote/quick\|pickup/request)\\do,\[^,\]+),301,#\1,308,#' url_map.csv \> url_map_CHG0048213.csv
>
> grep -c ',308,' url_map_CHG0048213.csv (answer: 4)

**P11. Setting 3, multiple tracking, on edge01 and edge02.** In /etc/nginx/cutover/freeze.conf, add this line under the track.do line. Without it, tracking several shipments at once is refused while bookings are closed (C3).

> "POST:/webship/trackmulti.do" 0; \# multiple tracking stays up

**P11. Setting 4, closed page, on edge01 and edge02.** In /etc/nginx/nginx.conf, in the my server block only, replace the error_page line and the @frozen location with the lines below. As exported, nginx would send the words “/bookings-closed.html” instead of the page. The api block is correct and stays. Check that the page itself says: “Bookings are closed until 2:18 a.m. Central, 1:18 a.m. Mountain. Night desk: 785-555-0150.”

> location / {
>
> error_page 418 =503 /bookings-closed.html;
>
> ... (the rest is unchanged)
>
> }
>
> location = /bookings-closed.html {
>
> internal;
>
> root /etc/nginx/cutover/pages;
>
> add_header Retry-After 1800 always;
>
> }

Keep a copy of both files first. Test the files on each node, then reload both from edge01:

> nginx -t
>
> edgectl state normal --nodes all

**P12. J05, on sched01.**

> jobctl set J05 --db portal-db.svf.internal:5432

#### 5. Steps

##### 5.1 People

| **Name**         | **Phone**    | **Does**                                                         | **If absent**                                         |
|------------------|--------------|------------------------------------------------------------------|-------------------------------------------------------|
| Frances Harper   | 785-555-0112 | Runs the bridge, calls each step, keeps the run sheet            | Andrew Cooper leads; Priya Kaplan runs Andrew’s steps |
| Harold Cole      | 785-555-0101 | Decides at holds 2 and 6; calls back-out (by phone)              | Theresa Brooks decides                                |
| Theresa Brooks   | 785-555-0104 | Keeps the change record                                          | Frances Harper notes times; Theresa files later       |
| Andrew Cooper    | 785-555-0116 | Edge, Salina portal servers, sched01, checks. Relief bridge lead | Priya Kaplan                                          |
| Priya Kaplan     | 785-555-0119 | Northgate                                                        | None: no closure without her                          |
| Sophia Gray      | 785-555-0123 | pgsal01, pgnew01                                                 | None: no closure without her                          |
| Folake Alvarez   | 785-555-0127 | DNS, private link                                                | None: no closure without her                          |
| Diane Schmidt    | 785-555-0135 | API customers (on call by phone)                                 | Theresa Brooks phones the customer                    |
| Janet Williamson | 785-555-0139 | Dispatch (on call by phone). Night desk 785-555-0150             | Night desk                                            |

##### 5.2 How to run the steps

- Frances calls the step number. The owner runs it and reads back the result. Frances writes the times on the run sheet.

- Steps with the same start time are done together by different people. Otherwise go in number order.

- At a **HOLD** nobody goes on until Frances says so. Never close bookings before hold 3. After that, running early is welcome.

- “By” under a start time is the latest finish. In phase D, a step that misses it, or fails its “if not”, means back-out: Frances tells Harold and goes to section 6.

- **Taking over:** find the last step filled in on the run sheet. The line at the head of each phase says what is live, whether bookings are open, and how to stop. Hand over between steps, never during one.

- Commands are complete and for production. Copy them from the screen. All times are Central (CDT).

##### 5.3 What differs from the rehearsal, and why

| **Difference**                                                                  | **Why**                                                                                                                                                                                                                                                      |
|---------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Closed months compared before bookings close (step 12)                          | Saves 28 minutes of closure. Those months cannot change.                                                                                                                                                                                                     |
| Checks 1–14 passed in preview; only 15–26 run during the closure (steps 11, 37) | Saves 17 minutes. They only read, and preview reads the same database.                                                                                                                                                                                       |
| All eight number sequences set before the checks (steps 34–36)                  | Replication does not carry sequences. In rehearsal only the pickup one was found, because it collided. The rest restarted unseen: check 19 passed with PRO 300000001, a number already used on an archived bill. The PRO index would not refuse a duplicate. |
| portal-db published before my (steps 40, 42)                                    | J01 needs portal-db by 02:15. my can wait, because the edge already passes it on.                                                                                                                                                                            |
| Jobs held and released (steps 19, 44)                                           | The rehearsal space had no scheduler.                                                                                                                                                                                                                        |
| Northgate is not set to preview on the night                                    | Production has been in preview since it was loaded.                                                                                                                                                                                                          |

#### Phase A. Open the bridge and check readiness

**Saturday 25 April, 22:00 to 22:40.** Salina is live. Bookings open. Edge state normal. Northgate in preview (reads only). Nothing here affects customers. To stop: stand the change down; nothing needs undoing.

[TABLE]

#### Phase B. Compare the closed months; let Prairie Harvest through

**Saturday 25 April 23:05 to Sunday 26 April 00:50.** Salina is live. Bookings open. Nothing here affects customers. To stop: stand the change down; nothing needs undoing.

[TABLE]

#### Phase C. Make ready to close bookings

**Sunday 26 April, 01:00 to 01:18.** Salina is live. Bookings open. To stop: jobctl release J02 J03 J06 on sched01 if step 19 has been done, and stand the change down.

[TABLE]

#### Phase D. Bookings closed: move the database and prove Northgate

**Sunday 26 April, 01:18 to 02:08.** Customers can sign in and track on Salina but cannot book. To stop: section 6, back-out. The decision must be made by 02:11.

[TABLE]

#### Phase E. Open on Northgate

**Sunday 26 April, 02:08 to 03:50.** Northgate is live from step 39. Back-out is no longer available. For a serious fault use section 6.3, the holding position.

[TABLE]

#### 6. Back-out

##### 6.1 When and by whom

- **Who calls it:** Harold Cole, or Theresa Brooks if he cannot be reached. If neither has decided by 02:11, Frances starts it.

- **Usable as written** from step 21 until step 39 is run. The latest call is 02:11.

- **Called before step 24:** do only B8, B10 and B11. The database has not been touched.

- **Called at step 24 or later:** do every step. One that has nothing to undo does no harm.

- **After step 39:** do not use 6.2. Do not set pgsal01 to read/write. Go to 6.3.

##### 6.2 Back-out steps

Times are for a call at 02:08, as planned, and at 02:11, the latest. T is the moment back-out is called. It is the rehearsed sequence, 28 minutes, with the jobs, the night desk and clearing up added.

[TABLE]

If replication was detached (step 32), pgnew01 must be copied again before another attempt. The first copy took 9 h 10 min. A new date needs Board approval and a new notice.

##### 6.3 After the point of no return: the holding position

Correct faults at Northgate with customers on it wherever possible. If Northgate cannot safely take bookings, Harold may order the holding position. Customers can then sign in and track on Salina, as at 01:18, with bookings closed. Bookings already made stay safe in pgnew01. The commands are known ones, but this sequence has not been rehearsed.

[TABLE]

A full return to Salina after 02:08 would first need every booking since then copied back from pgnew01. That is a new change, not part of this one.

#### 7. After the change

##### 7.1 First days


… (the rest is in the original file)

## CHG0048213\_customer\_notice.docx

[Open the file](output/CHG0048213_customer_notice.docx) · Word document, 37 KB

**Solomon Valley Freight Lines, Inc.** Monday, April 20, 2026

Early Sunday, April 26: online bookings closed for up to one hour

We are moving our customer portal (my.solomonvalleyfreight.com) and shipper API (api.solomonvalleyfreight.com) to new servers. While we do, you will not be able to make bookings for up to one hour.

| **Sunday, April 26, 2026** | **Central**   | **Mountain**   |
|----------------------------|---------------|----------------|
| **Bookings close**         | **1:18 a.m.** | **12:18 a.m.** |
| **Bookings open again by** | **2:18 a.m.** | **1:18 a.m.**  |

If we have to put the move off that night, bookings will open again by 2:48 a.m. Central (1:48 a.m. Mountain).

- **Closed:** pickups, bills of lading, quotes and claims, and rate lookup in the portal.

- **Open throughout:** sign-in and shipment tracking.

- **Not affected:** the Saturday 10 p.m. Mountain cut-off for Sunday pickups.

- **To book while we are closed,** call our night desk at **785-555-0150**.

##### If you use the portal

- Finish and save your work before 1:18 a.m. Central. Anything typed but not saved will be lost.

- When bookings open again, sign in again with the same user name and password.

- Your saved quotes, templates and address books will be there. Your bookmarks, and tracking boxes on your own website, will still work.

##### If your system uses the shipper API

- **You do not need to change anything.** The address, keys, paths and message formats stay the same. No firewall change is needed.

- While bookings are closed, any request that creates or changes something will receive a 503 reply with “bookings_closed” and “Retry-After: 1800”. It has not been accepted. Send it again after 2:18 a.m. Central.

- If your system does not resend by itself, please send before 1:18 a.m. or after 2:18 a.m. Central.

- Requests that only read, such as tracking and rates, will continue to work.

##### Questions

Before or after the move, call Customer Integration at **785-555-0135**. During the closure, call the night desk at **785-555-0150**.

Thank you for your patience.

Customer Integration  
Solomon Valley Freight Lines, Inc.

## CHG0048213\_run\_sheet.xlsx

[Open the file](output/CHG0048213_run_sheet.xlsx) · Excel workbook, 19 KB

**Sheet: Run sheet**

| CHG0048213 run sheet: customer portal and shipper API to Northgate |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Saturday 25 April 22:00 to Sunday 26 April 2026 04:00, Central (CDT). Bridge 785-555-0199, code 48213#. Back-out: next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Date | Start | Finish | Min | Latest finish | Owner | Action (commands: procedure section 5) | Expected | Actual start | Actual finish | Result | Initials |
| Phase A. Open the bridge and check readiness. Salina is live. Bookings open. Edge state normal. Northgate in preview (reads only). Nothing here affects customers. To stop: stand the change down; nothing needs undoing. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2026-04-25 22:00 | 2026-04-25 22:00 | 2026-04-25 22:05 | 5 |   | Frances Harper | Open the bridge, take the roll | Five on bridge, Harold by phone |   |   |   |   |
| 2 | 2026-04-25 22:05 | 2026-04-25 22:05 | 2026-04-25 22:10 | 5 |   | Theresa Brooks | HOLD 1. Read out preparation P1 to P16 | All done and on the record |   |   |   |   |
| 3 | 2026-04-25 22:10 | 2026-04-25 22:10 | 2026-04-25 22:11 | 1 |   | Andrew Cooper | Show edge state | Both nodes normal |   |   |   |   |
| 4 | 2026-04-25 22:11 | 2026-04-25 22:11 | 2026-04-25 22:12 | 1 |   | Sophia Gray | Show replication status | 10 of 10 streaming, lag 0 |   |   |   |   |
| 5 | 2026-04-25 22:12 | 2026-04-25 22:12 | 2026-04-25 22:13 | 1 |   | Priya Kaplan | Show Northgate release | 2026.04.2 in preview |   |   |   |   |
| 6 | 2026-04-25 22:13 | 2026-04-25 22:13 | 2026-04-25 22:14 | 1 |   | Priya Kaplan | Show Northgate trusted addresses | .21 and .22 both listed |   |   |   |   |
| 7 | 2026-04-25 22:14 | 2026-04-25 22:14 | 2026-04-25 22:15 | 1 |   | Folake Alvarez | Show DNS records | my and portal-db at 60; api unchanged |   |   |   |   |
| 8 | 2026-04-25 22:15 | 2026-04-25 22:15 | 2026-04-25 22:16 | 1 |   | Andrew Cooper | Show scheduler jobs | None held; J05 on portal-db |   |   |   |   |
| 9 | 2026-04-25 22:16 | 2026-04-25 22:16 | 2026-04-25 22:17 | 1 |   | Priya Kaplan | Import redirects | 62 loaded: 301 x 58, 308 x 4 |   |   |   |   |
| 10 | 2026-04-25 22:17 | 2026-04-25 22:17 | 2026-04-25 22:18 | 1 |   | Priya Kaplan | Clear the Northgate cache | purged |   |   |   |   |
| 11 | 2026-04-25 22:20 | 2026-04-25 22:20 | 2026-04-25 22:37 | 17 |   | Andrew Cooper | Checks 1-14 on Northgate, in preview | 14 of 14 PASS |   |   |   |   |
| Phase B. Compare the closed months; let Prairie Harvest through. Salina is live. Bookings open. Nothing here affects customers. To stop: stand the change down; nothing needs undoing. |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | 2026-04-25 23:05 | 2026-04-25 23:05 | 2026-04-25 23:34 | 29 |   | Sophia Gray | Compare closed months (bookings stay open) | 8 tables, 285 million rows, 0 differences |   |   |   |   |
| 13 | 2026-04-26 00:05 | 2026-04-26 00:05 | 2026-04-26 00:06 | 1 |   | Andrew Cooper | Prairie Harvest batch has started | POSTs since 00:02, status 2xx |   |   |   |   |
| 14 | 2026-04-26 00:45 | 2026-04-26 00:45 | 2026-04-26 00:46 | 1 |   | Andrew Cooper | Prairie Harvest batch has finished | Nothing new for 2 minutes |   |   |   |   |
| 15 | 2026-04-26 00:46 | 2026-04-26 00:46 | 2026-04-26 00:47 | 1 |   | Andrew Cooper | BOL export J04 has finished | 00:30 run complete |   |   |   |   |
| 16 | 2026-04-26 00:47 | 2026-04-26 00:47 | 2026-04-26 00:48 | 1 |   | Sophia Gray | Show replication status | 10 of 10 streaming, lag 0 |   |   |   |   |
| Phase C. Make ready to close bookings. Salina is live. Bookings open. To stop: jobctl release J02 J03 J06 on sched01 if step 19 has been done, and stand the change down. |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 | 2026-04-26 01:00 | 2026-04-26 01:00 | 2026-04-26 01:05 | 5 |   | Harold Cole | HOLD 2. Decision to close bookings at 01:18 | Harold: close at 01:18 |   |   |   |   |
| 18 | 2026-04-26 01:10 | 2026-04-26 01:10 | 2026-04-26 01:12 | 2 |   | Frances Harper | Phone the night desk: bookings close 01:18 | Paper forms ready |   |   |   |   |
| 19 | 2026-04-26 01:16 | 2026-04-26 01:16 | 2026-04-26 01:17 | 1 |   | Andrew Cooper | Hold jobs J02, J03, J06 | Three jobs held |   |   |   |   |
| 20 | 2026-04-26 01:17 | 2026-04-26 01:17 | 2026-04-26 01:18 | 1 |   | Andrew Cooper | HOLD 3. Cimarron Valley batch has finished | Sent 01:15-01:16, none since |   |   |   |   |
| Phase D. Bookings closed: move the database and prove Northgate. Customers can sign in and track on Salina but cannot book. To stop: section 6, back-out. The decision must be made by 02:11. |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 | 2026-04-26 01:18 | 2026-04-26 01:18 | 2026-04-26 01:19 | 1 | 2026-04-26 01:22 | Andrew Cooper | CLOSE BOOKINGS: edge to freeze | Both nodes freeze |   |   |   |   |
| 22 | 2026-04-26 01:18 | 2026-04-26 01:18 | 2026-04-26 01:19 | 1 | 2026-04-26 01:22 | Andrew Cooper | API bookings refused | 503, Retry-After 1800 |   |   |   |   |
| 23 | 2026-04-26 01:19 | 2026-04-26 01:19 | 2026-04-26 01:21 | 2 | 2026-04-26 01:24 | Andrew Cooper | Wait for writes in progress to finish | All nodes 0 |   |   |   |   |
| 24 | 2026-04-26 01:21 | 2026-04-26 01:21 | 2026-04-26 01:22 | 1 | 2026-04-26 01:25 | Sophia Gray | Set the Salina database read only | ALTER SYSTEM, t |   |   |   |   |
| 25 | 2026-04-26 01:22 | 2026-04-26 01:22 | 2026-04-26 01:23 | 1 | 2026-04-26 01:26 | Sophia Gray | Recycle database sessions | 0 left writable |   |   |   |   |
| 26 | 2026-04-26 01:23 | 2026-04-26 01:23 | 2026-04-26 01:29 | 6 | 2026-04-26 01:32 | Sophia Gray | Wait for replication to reach zero | Lag 0 for 120 s |   |   |   |   |
| 27 | 2026-04-26 01:24 | 2026-04-26 01:24 | 2026-04-26 01:26 | 2 | 2026-04-26 01:32 | Andrew Cooper | Sign-in and tracking still up on Salina | 2 of 2 PASS |   |   |   |   |
| 28 | 2026-04-26 01:26 | 2026-04-26 01:26 | 2026-04-26 01:27 | 1 | 2026-04-26 01:32 | Andrew Cooper | Multiple tracking still up | Not 503 |   |   |   |   |
| 29 | 2026-04-26 01:27 | 2026-04-26 01:27 | 2026-04-26 01:28 | 1 | 2026-04-26 01:32 | Andrew Cooper | Closed page shows on the portal | Page with night desk number |   |   |   |   |
| 30 | 2026-04-26 01:29 | 2026-04-26 01:29 | 2026-04-26 01:37 | 8 | 2026-04-26 01:40 | Sophia Gray | Compare April and unpartitioned tables | 10 tables, 75 million rows, 0 differences |   |   |   |   |
| 31 | 2026-04-26 01:37 | 2026-04-26 01:37 | 2026-04-26 01:37 | 0 | 2026-04-26 01:40 | Frances Harper | HOLD 4. Both comparisons at 0 differences | Sophia reads both totals |   |   |   |   |
| 32 | 2026-04-26 01:37 | 2026-04-26 01:37 | 2026-04-26 01:39 | 2 | 2026-04-26 01:42 | Sophia Gray | Detach replication | Subscriber writable |   |   |   |   |
| 33 | 2026-04-26 01:39 | 2026-04-26 01:39 | 2026-04-26 01:48 | 9 | 2026-04-26 01:51 | Priya Kaplan | Northgate release to live | 12/12, read/write |   |   |   |   |
| 34 | 2026-04-26 01:39 | 2026-04-26 01:39 | 2026-04-26 01:40 | 1 | 2026-04-26 01:43 | Sophia Gray | Read the eight sequences on Salina | File written, 8 lines |   |   |   |   |
| 35 | 2026-04-26 01:40 | 2026-04-26 01:40 | 2026-04-26 01:41 | 1 | 2026-04-26 01:44 | Sophia Gray | Set the eight sequences on Northgate | 8 values, no ERROR |   |   |   |   |
| 36 | 2026-04-26 01:42 | 2026-04-26 01:42 | 2026-04-26 01:44 | 2 | 2026-04-26 01:51 | Sophia Gray | Confirm the eight sequences | 8 rows; PRO above 387,412,906 |   |   |   |   |
| 37 | 2026-04-26 01:48 | 2026-04-26 01:48 | 2026-04-26 02:03 | 15 | 2026-04-26 02:06 | Andrew Cooper | HOLD 5. Checks 15-26 on Northgate, live. Start only when 33 and 36 are done | 12 of 12 PASS; PRO above step 36 |   |   |   |   |
| 38 | 2026-04-26 02:03 | 2026-04-26 02:03 | 2026-04-26 02:08 | 5 | 2026-04-26 02:11 | Harold Cole | HOLD 6. GO / NO-GO | Harold: go |   |   |   |   |
| Phase E. Open on Northgate. Northgate is live from step 39. Back-out is no longer available. For a serious fault use section 6.3, the holding position. |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 | 2026-04-26 02:08 | 2026-04-26 02:08 | 2026-04-26 02:09 | 1 | 2026-04-26 02:12 | Andrew Cooper | POINT OF NO RETURN. OPEN BOOKINGS: edge to passthrough | Both nodes passthrough |   |   |   |   |
| 40 | 2026-04-26 02:08 | 2026-04-26 02:08 | 2026-04-26 02:10 | 2 | 2026-04-26 02:13 | Folake Alvarez | Point portal-db at pgnew01 (do not wait for 39) | Published to 3 servers |   |   |   |   |
| 41 | 2026-04-26 02:09 | 2026-04-26 02:09 | 2026-04-26 02:10 | 1 | 2026-04-26 02:13 | Andrew Cooper | Portal answers from Northgate | 200, svf-prod |   |   |   |   |
| 42 | 2026-04-26 02:10 | 2026-04-26 02:10 | 2026-04-26 02:13 | 3 |   | Folake Alvarez | Point my at Northgate | Published to 4 servers |   |   |   |   |
| 43 | 2026-04-26 02:11 | 2026-04-26 02:11 | 2026-04-26 02:12 | 1 | 2026-04-26 02:14 | Andrew Cooper | portal-db resolves to pgnew01 | 10.64.8.20 |   |   |   |   |
| 44 | 2026-04-26 02:12 | 2026-04-26 02:12 | 2026-04-26 02:13 | 1 |   | Andrew Cooper | Release jobs J02, J03, J06 | Three released |   |   |   |   |
| 45 | 2026-04-26 02:13 | 2026-04-26 02:13 | 2026-04-26 02:15 | 2 |   | Frances Harper | Phone the night desk: bookings are open | Desk keys paper bookings |   |   |   |   |
| 46 | 2026-04-26 02:14 | 2026-04-26 02:14 | 2026-04-26 02:25 | 11 |   | Andrew Cooper | Checks 1-14 from outside | 14 of 14 PASS |   |   |   |   |
| 47 | 2026-04-26 02:17 | 2026-04-26 02:17 | 2026-04-26 02:18 | 1 |   | Sophia Gray | Rate load J01 is connected to pgnew01 | One session since 02:15 |   |   |   |   |
| 48 | 2026-04-26 02:26 | 2026-04-26 02:26 | 2026-04-26 02:27 | 1 |   | Andrew Cooper | my resolves to Northgate from outside | 203.0.113.40 and .41 |   |   |   |   |
| 49 | 2026-04-26 02:27 | 2026-04-26 02:27 | 2026-04-26 02:28 | 1 |   | Priya Kaplan | API requests carry customers’ own addresses | No .21 or .22 |   |   |   |   |
| 50 | 2026-04-26 02:29 | 2026-04-26 02:29 | 2026-04-26 02:30 | 1 |   | Andrew Cooper | Older API systems can still connect | x-ng-space: svf-prod |   |   |   |   |
| 51 | 2026-04-26 02:31 | 2026-04-26 02:31 | 2026-04-26 02:32 | 1 |   | Andrew Cooper | Tracking boxes on customers’ sites redirect | 308 to /app/track |   |   |   |   |
| 52 | 2026-04-26 02:35 | 2026-04-26 02:35 | 2026-04-26 02:36 | 1 |   | Andrew Cooper | Jobs have run on pgnew01 | All three run, no error |   |   |   |   |

… (12 more rows in the original file)

**Sheet: Back-out**

| Back-out: return to Salina (procedure section 6) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Called by Harold Cole, or Theresa Brooks. No decision by 02:11: Frances starts it. NOT to be used after step 39. Called before step 24: do only B8, B10 and B11. |   |   |   |   |   |   |   |   |   |   |   |
| Back-out called at (time): |   |   |   |   |   |   |   |   |   |   |   |
| Called by: |   |   |   |   |   |   |   |   |   |   |   |
| Step | Minutes after call | Start if called 02:08 | Start if called 02:11 | Min | Owner | Action (commands: procedure section 6.2) | Expected | Actual start | Actual finish | Result | Initials |
| B1 | T + 0 | 2026-04-26 02:08 | 2026-04-26 02:11 | 1 | Priya Kaplan | Northgate back to preview (do not wait) | Started |   |   |   |   |
| B2 | T + 0 | 2026-04-26 02:08 | 2026-04-26 02:11 | 1 | Sophia Gray | Set the Salina database read/write (do not wait for B1) | ALTER SYSTEM, t |   |   |   |   |
| B3 | T + 1 | 2026-04-26 02:09 | 2026-04-26 02:12 | 1 | Folake Alvarez | portal-db still points at Salina | pgsal01 |   |   |   |   |
| B4 | T + 1 | 2026-04-26 02:09 | 2026-04-26 02:12 | 6 | Andrew Cooper | Restart portal01 | 20/20 read/write, healthy |   |   |   |   |
| B5 | T + 7 | 2026-04-26 02:15 | 2026-04-26 02:18 | 6 | Andrew Cooper | Restart portal02 | 20/20 read/write, healthy |   |   |   |   |
| B6 | T + 13 | 2026-04-26 02:21 | 2026-04-26 02:24 | 6 | Andrew Cooper | Restart portal03 | 20/20 read/write, healthy |   |   |   |   |
| B7 | T + 19 | 2026-04-26 02:27 | 2026-04-26 02:30 | 6 | Andrew Cooper | Restart portal04 | 20/20 read/write, healthy |   |   |   |   |
| B8 | T + 25 | 2026-04-26 02:33 | 2026-04-26 02:36 | 1 | Andrew Cooper | OPEN BOOKINGS on Salina: edge to normal | Both nodes normal |   |   |   |   |
| B9 | T + 26 | 2026-04-26 02:34 | 2026-04-26 02:37 | 2 | Andrew Cooper | Sign in, track, pickup, BOL on Salina | 4 of 4 PASS |   |   |   |   |
| B10 | T + 28 | 2026-04-26 02:36 | 2026-04-26 02:39 | 1 | Andrew Cooper | Release jobs J02, J03, J06 | Three released |   |   |   |   |
| B11 | T + 28 | 2026-04-26 02:36 | 2026-04-26 02:39 | 2 | Frances Harper | Phone the night desk: bookings are open | Desk keys paper bookings |   |   |   |   |
| B12 | T + 30 | 2026-04-26 02:38 | 2026-04-26 02:41 | 3 | Andrew Cooper | Void the test pickup and BOL from B9 | Both void |   |   |   |   |
| B13 | at | 2026-04-26 03:06 | 2026-04-26 03:06 | 1 | Sophia Gray | Rates loaded on Salina (J01) | About 180,000 rows |   |   |   |   |
| B14 | at | 2026-04-26 03:15 | 2026-04-26 03:15 | 1 | Theresa Brooks | Record the back-out, close the bridge | Recorded before 04:00 |   |   |   |   |

**Sheet: Preparation**

| Preparation: read out at hold 1 (step 2) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every line must be done and on the change record before bookings close. Full text: procedure section 4. |   |   |   |   |   |   |
| No. | Due | Owner | Item | Done (Y/N) | Note | Initials |
| P1 | Fri 17 Apr 12:00 | Theresa Brooks | Mainframe profile SVFPORT1 (J01) uses portal-db; connection to pgnew01 proved |   |   |   |
| P2 | Fri 17 Apr 12:00 | Theresa Brooks | Facilities collection FAC-20877 postponed, confirmed in writing |   |   |   |
| P3 | Mon 20 Apr 16:00 | Diane Schmidt | Customer notice sent |   |   |   |
| P4 | Tue 21 Apr 12:00 | Priya Kaplan | Rehearsal test passed: trusted addresses, older API systems |   |   |   |
| P5 | Mon 20 Apr 14:00 | Priya Kaplan | Rehearsal test passed: four redirects at 308 |   |   |   |
| P6 | Tue 21 Apr 16:00 | Andrew Cooper | Rehearsal test passed: multiple tracking and closed page |   |   |   |
| P7 | Tue 21 Apr 16:00 | Sophia Gray | Rehearsal test passed: eight sequences |   |   |   |
| P8 | Tue 21 Apr 16:30 | Folake Alvarez | my and portal-db time-to-live at 60 |   |   |   |
| P9 | Wed 22 Apr 17:00 | Priya Kaplan | Trusted addresses applied on Northgate. Revision number: |   |   |   |
| P10 | Wed 22 Apr 17:00 | Priya Kaplan | url\_map\_CHG0048213.csv on ops2 |   |   |   |
| P11 | Wed 22 Apr 21:00 | Andrew Cooper | Edge settings in place on edge01 and edge02 |   |   |   |
| P12 | Wed 22 Apr 17:00 | Andrew Cooper | J05 uses portal-db; 03:30 run on 23 April was good |   |   |   |
| P13 | Thu 23 Apr 12:00 | Sophia Gray | pgnew01 backup confirmed, first run scheduled |   |   |   |
| P14 | Thu 23 Apr 16:00 | Andrew Cooper | Priya can sign in to edge01, edge02, ops2, sched01 |   |   |   |
| P15 | Fri 24 Apr 12:00 | Frances Harper | Night desk agreed: closed 01:18 to 02:18, paper forms ready |   |   |   |
| P16 | Fri 24 Apr 12:00 | Theresa Brooks | All test results on the record by Friday 24 April 12:00 |   |   |   |

**Sheet: Key times and phones**

| Key times and phones |   |   |   |
|---|---|---|---|
| Type the actual closing time (hh:mm) in C6 and the limits beside it are worked out. On paper, use the planned column. |   |   |   |
| Key time | Planned | Actual / due | Meaning |
| Latest start of the closure | 2026-04-26 01:21 |   | After this, J01 cannot be met. Stand the change down. |
| Bookings closed (step 21) | 2026-04-26 01:18 |   | Enter the actual time in C6, for example 01:18 |
| Latest go or back-out decision | 2026-04-26 02:11 | 2026-04-26 02:11 | Fixed by J01 at 02:15. It does not move with the closing time |
| Bookings open on Northgate (step 39) | 2026-04-26 02:09 |   | Closing time + 51 minutes |
| Bookings must be open by (C2) | 2026-04-26 02:18 |   | Closing time + 60 minutes |
| If backed out, open by (C2) | 2026-04-26 02:48 |   | Closing time + 90 minutes |
| J01 rate load starts | 2026-04-26 02:15 | 2026-04-26 02:15 | Must find a writable database, in Northgate or Salina |
| End of window (C1) | 2026-04-26 04:00 | 2026-04-26 04:00 | Everything finished |
| Name | Phone | On bridge | Covers |
| Frances Harper | 785-555-0112 | 22:00-04:00 | Bridge lead |
| Andrew Cooper | 785-555-0116 | 22:00-04:00 | Relief bridge lead. Edge, Salina portal servers, sched01, checks |
| Harold Cole | 785-555-0101 | By phone | Go / no-go, back-out |
| Theresa Brooks | 785-555-0104 | 22:00-04:00 | Change record. Decides if Harold cannot be reached |
| Priya Kaplan | 785-555-0119 | 22:00-04:00 | Northgate. Runs Andrew’s steps if he leads |
| Sophia Gray | 785-555-0123 | 22:00-04:00 | pgsal01, pgnew01 |
| Folake Alvarez | 785-555-0127 | 22:00-04:00 | DNS, private link |
| Diane Schmidt | 785-555-0135 | On call | API customers |
| Janet Williamson | 785-555-0139 | On call | Dispatch |
| Night desk | 785-555-0150 | All night | Paper bookings, dispatcher’s screen |
| Mainframe Services / Pricing | 785-555-0130 | — | J01 |
