# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PM-07\_Garment\_Loss\_process\_model.pdf

[Open the file](output/PM-07_Garment_Loss_process_model.pdf) · PDF, 77 KB

```
--- page 1 of 9 ---
PM-07 Garment Loss
Overview
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 1 of 9
Source
LND
STG
DW
MART
Out
RAS
STOP_SCHED
P713
Pull
LND
StopSchedule
P734
Clean
STG
StopSchedule
P770
Build
MART
RouteException
P780
Email
Route
exception
list
3 PDFs, 04:45
RAS
WEARER
GARMENT
TAG_XREF
P710
P711
P712
Pull
LND
Wearer
Garment
GarmentTag
P730
P731
P732
Clean
STG
Wearer
GarmentTag
Garment
P750
P751
Load
DW
DimWearer
DimGarment
TagTrack
RFID files,
one per plant
P717
Pick up
LND
RfidRead
P735
Clean
STG
GarmentScan
P754
Append
DW
FactGarmentScan
P755
Merge
DW
FactGarmentCycle
P701 wait
All 3 in?
cutoff 02:45
StopMate
stops, lines
P716
API pull
LND
Stop, StopLine
P733
Clean
STG
StopDelivery
P753
Append
DW
FactStopDelivery
Loss policy
sheet
P715
Pull
LND
LossPolicy
P752
Upsert
DW
RefLossPolicy
P756
Snapshot
DW
FactGarment
LossDaily
P758
Thursdays
DW
FactLossCharge
RAS
LR_IMPORT_LOG
P714
Pull
LND
LrImportLog
P757
Update
P771
Build
MART
LossBy
CustomerWeek
P782
Refresh
Garment Loss
dashboard
Power BI, 07:00
P990
existing
P781
Extract
Loss charge
file to RAS
Fridays 04:15
etl
RejectRow
P783
Email
Reject list
to data owners
Runs nightly, Monday to Friday. Planned 22:00 to 03:15 on the slowest night: list out at 02:50, charge file at 02:48, dashboard at 03:15.
Main flows only; lookups and gates are on the detail pages. P770 also reads FactStopDelivery for short stops. P781 and P758 run in Thursday's batch only.  Dashed outline: not ours. Dashed arrow: order only.

--- page 2 of 9 ---
PM-07 Garment Loss
Sourcing: RAS and the loss policy sheet
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 2 of 9
RAS: one pull at a time, in this order
Loss policy sheet: can be read at any time
P101 (PM-01)
RAS day-end finished?
PM-07 goes on at 01:45
P211 AR open items
(PM-02) finished
P211 is order only. Until it ends the existing batch is using all
four slots; after it, never more than three on any of the last 20
nights.
RAS.WEARER
21,406 rows
P710 SRC RAS WEARER
S1 full pull, 2 min
LND.Wearer
No change stamp and reps delete rows outright, so only a
full pull shows who has gone.
RAS.GARMENT
412,380 rows
P711 SRC RAS GARMENT
S2, watermark CHG_TS, 2 min
LND.Garment
About 3,900 a night. CHG_TS is good for wearer, status and
size. It does not move on a bulk retag: P712 covers that.
RAS.GARMENT_
TAG_XREF
P712 SRC RAS GARMENT TAG
S2, watermark XREF_ID, 1 min
LND.GarmentTag
About 210 a night. Every tag change lands here, bulk or
single.
RAS.STOP_SCHED
6,218 rows
P713 SRC RAS STOP SCHEDULE
S1 full pull, 1 min
LND.StopSchedule
Overwritten in place, so take it all. Says which customer is at
which stop on the next route day.
RAS.LR_
IMPORT_LOG
P714 SRC RAS LOSS IMPORT LOG
S2, watermark LOG_ID, 1 min
LND.LrImportLog
Rows appear after the Friday 04:15 import, so Friday night's
batch picks them up. Other nights it finds none.
Watermarks (etl.Watermark) move only when the pull succeeds. Landing for the batch is cleared first, so a rerun never doubles. LND is kept 30 days.
Customers and routes are not pulled again: PM-01 lands them (P110, P111) and loads DimCustomer (P150) and DimRoute (P151).
loss_policy.xlsx
\\hlu-fs02\textile
P715 SRC LOSS POLICY
S1 full pull, 1 min, at 22:00
LND.LossPolicy
Seven rows, changed a few times a year. If the sheet is open
or missing, the batch uses the policy already in
DW.RefLossPolicy.

--- page 3 of 9 ---
PM-07 Garment Loss
Sourcing: handheld stops and plant RFID files
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 3 of 9
StopMate handhelds: pulled first, at 22:00
TagTrack RFID files: the wait that sets the pace for the night
StopMate API
/stops
/stop-lines
P716 SRC STOPMATE STOPS
S4, watermark synced_at
3 min (stops, then lines)
started at 22:00
Answered?
last try 02:45
LND.Stop
LND.StopLine
yes
No: go on, unsynced stops count as delivered
Never between 00:00 and 00:30 (vendor maintenance). If StopMate is down,
try again at 22:05 and 22:10, at 23:50, then every quarter hour from 00:30.
Watermark is the time the stop reached StopMate (synced_at), not delivered_at, so a handheld that syncs late or a corrected stop is picked up the next night. Stops and lines
share one watermark and it moves only when both are in. 200 records a page, 30 calls a minute: about 7 calls for stops, then 44 for lines. Not side by side.
TagTrack
3 CSVs, each
with its .ok file
P701 wait
All three .ok files in?
Usually 01:00 to 01:47
cutoff 02:45
P717 SRC RFID FILES
S3, every file not yet in
etl.FileRegister
5 min
Row count
same as the
.ok file?
LND.RfidRead
about 66,000 a night
etl.FileRegister
file marked as loaded
yes, or
cutoff
yes
File is left alone
and stays unregistered.
Plant counts as missing.
no
Takes every file not yet registered, not just tonight's date. A file that missed its
night comes in by itself on the next one.
A plant is missing if any file due from it up to tonight is not in etl.FileRegister
once P717 has finished.
That one test drives the line across the route list, the note on the dashboard
and whether Thursday's charge file goes.
Cutoff: charge file due 04:15, less 30 min, less 60 min from P717 to P781 = 02:45.
Same cutoff every night, so there is one time to remember. The route list alone would allow 03:00.
Planned release is 01:48: Duluth's latest normal file, Jan 22, was complete at 01:47:12.
The night of Feb 3 is left out because Duluth was down.

--- page 4 of 9 ---
PM-07 Garment Loss
Transformation and load: garments, stops and reference tables (22:01 to 23:48)
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 4 of 9
LND.Wearer
P730 STG WEARER, T1
Customer key looked up
Not in the pull: flag deleted
Pull 5% short: flag nobody
STG.Wearer
P750 DIM WEARER, L1
Upsert, current state only
Deleted wearers are kept
with IsDeletedInRas = 1
DW.DimWearer
LND.GarmentTag
P731 STG GARMENT TAG, T1
Adds to the full tag list
Latest EFF_TS wins
Not cleared between nights
STG.GarmentTag
LND.Garment
P732 STG GARMENT, T1
Changed garments, plus any
retagged since last night
Current tag, wearer key
STG.Garment
P751 DIM GARMENT, L2
New version when wearer or
status changes. Tag and
size are overwritten
DW.DimGarment
tags
wearer keys
LND.Stop
LND.StopLine
P733 STG STOP DELIVERY, T1
Latest synced_at per stop_id
Route and customer keys
One row per stop line
STG.StopDelivery
P753 FACT STOP DELIVERY, L3
Delete this batch's rows and
any earlier version of these
stops, then insert
DW.FactStop
Delivery
LND.StopSchedule
P734 STG STOP SCHEDULE, T1
Whole week, all routes
Route and customer keys
STG.StopSchedule
LND.LossPolicy
P752 REF LOSS POLICY, L1
Key: class + in force from
Old policies are kept
DW.RefLossPolicy
DW.DimCustomer (P150)
DW.DimRoute (P151)
To P770, page 6. Last good
copy is kept if P713 fails.
Customer and route keys for P730, P733
and P734 come from PM-01.
P770
To P735, page 5: any tag a garment has ever had
still finds it, so reads buffered from before a retag
are not lost.
No staging step: seven rows, checked on the way in.
Lane rule: PM-07 uses one slot until the RFID files arrive, so nothing already running waits for it. Rows that fail a lookup go to etl.RejectRow and are tried again every night for 10 nights.

--- page 5 of 9 ---
PM-07 Garment Loss
Transformation and load: reads, trips and the daily count (01:53 to 02:39)
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 5 of 9
LND.RfidRead
P735 STG GARMENT SCAN, T1
Same tag and read point within
10 min is one read: keep the first
(drops about 23%). Checks reads
already loaded. Tag to garment,
then plant and route keys
STG.GarmentScan
P754 FACT GARMENT SCAN, L3
Delete this batch's rows,
then insert
Grain: one read
DW.FactGarment
Scan
etl.RejectRow
unknown tags
no match, 0.4%
try again
STG.GarmentTag
DW.DimGarment
P755 FACT GARMENT CYCLE, L4
Load-out opens a trip. The clock starts
on the route date
First soil-in after it closes the trip
Clean-out is filled in after that
Stop joined on route, date, stop no.
S or R: never left the truck, no clock
Not synced: assumed delivered
DW.FactGarment
Cycle
one row per trip
DW.FactStop
Delivery
P756 FACT GARMENT LOSS DAILY, L5
Tonight plus the 5 days before it:
20 min (10 + 5 x 2)
Open trips 14 or more days out
Missing: 21 days or more
Lost: days for the account class, policy
in force on the day being counted
Wearer on hold: counted and flagged
DW.FactGarment
LossDaily
one row, trip, day
DW.RefLossPolicy
DW.DimWearer
DW.DimCustomer (P150)
Why late data puts itself right
P755 works on every garment with a new read or stop tonight and lines its trips
up again by read time. A soil-in that turns up late closes the right trip, with the
right date.
P756 then deletes and rebuilds tonight and the 5 calendar days before it. Five
days is the longest lateness in the source profile (12 handheld stops in 79,412).
Buffered RFID reads run to 3.
Monday's run also fills in Saturday and Sunday, because the five days reach back
over the weekend.
A day already counted keeps the hold flag it had that day. Charges already sent
are not reopened.
If a garment is loaded out again with no soil-in between, only the newest trip
counts, so one garment is never missing twice.
This is the longest chain of the night. From P717 it is 60 minutes to the charge file and 62 to the route list, and nothing in it can overlap.
DaysOut is the snapshot date less OutDate. Rows start at 14 days so that Friday's batch can work out who reaches 21 by Monday.
Any of these can be rerun from its own start: P735 refills staging, P754 deletes its batch, P755 merges on garment and load-out time, P756 rebuilds whole days.

--- page 6 of 9 ---
PM-07 Garment Loss
Transformation and load: loss charges and marts (23:33, then 02:39 to 02:53)
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 6 of 9
Loss charges
Marts
LND.LrImportLog
P757 FACT LOSS IMPORT RESULT, L1
Marks each line already sent as
A accepted or R rejected, with reason
Nightly; rows on Fridays only
DW.FactLossCharge
DW.FactGarment
LossDaily
Thursday's batch,
all plants in, and wearers
refreshed tonight?
P758 FACT LOSS CHARGE, L3
L: lost tonight, class is charged,
not on hold, trip not already charged
(a rejected line can go again)
F: accepted charge, soil-in within
90 days of it, not already credited
Delete this batch's rows, then insert
yes
No file this week. All of it goes in next Thursday's file.
no
Reads P757's results first, so last week's rejects can go again. Loss protection
customers (class LP) are never charged but still show as lost on the dashboard.
DAYS_OUT is as of the Thursday.
DW.FactGarment
LossDaily
STG.StopSchedule
FactStopDelivery
P770 MART ROUTE EXCEPTION, L6
Stops on the next route day only
MG: 21+ days out on that route date, not on hold
SH: short at the customer's last stop
Wearer, item, days out, quantity short
Plants with no file
MART.RouteException
P771 MART LOSS BY CUSTOMER WEEK, L6
Last 53 weeks, Sunday to Saturday
Missing and lost as at the week's last day
Charged and found by file date
Held wearers and LP customers included
MART.LossByCustomerWeek
FactGarmentLossDaily
FactLossCharge
Friday's batch builds Monday's list: the next route day,
not the next calendar day.
Rebuilt whole every night, so reruns are safe.
All 53 weeks are rebuilt, so corrected days flow
through. On Thursdays it waits for P758.

--- page 7 of 9 ---
PM-07 Garment Loss
Extraction: what goes out, to whom, by when
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 7 of 9
Route exception list: every batch night, due 04:45
Loss charge file: Thursday's batch, due Friday 04:15
Garment Loss dashboard: every batch night, due 07:00
Reject list: only when something has failed for 10 nights
MART.
RouteException
P780 EXT ROUTE EXCEPTION
LIST, X2, 3 min
planned 02:47 to 02:50
Any plant
missing?
3 PDFs with a line across the top
naming the plant and the night it is missing
3 PDFs, one per depot
emailed to route supervisors
yes
no
Always sent. A
depot with
nothing to report
gets a PDF that
says so.
DW.FactLossCharge
P781 EXT LOSS CHARGE FILE
X1, 3 min
planned 02:45 to 02:48
LR_CHARGE_yyyymmdd.csv
to \\ras-app01\import\LR
File ID LR + year + ISO week
LRIMP
RAS import
Fri 04:15
Runs only if P758 ran. Not sent if
any plant is missing: LRIMP finds
no file and ends quietly.
Written under a temporary name,
then renamed, so RAS never reads
half a file. Never sent after 04:15.
MART.LossBy
CustomerWeek
P782 RFR GARMENT LOSS
DATASET, X3, 15 min
planned 03:00 to 03:15
Garment Loss dashboard
Power BI, for account reps and
textile inventory
P990 refresh finished
The gateway does one refresh at a time and P990 ends at 02:59:35
on the planning night, so this follows it and runs alongside and after
P999. Refreshes on a missing-plant night too, with the plant named.
Monday morning shows Friday night's batch.
etl.RejectRow
P783 EXT REJECT LIST
X2, 3 min
planned 02:50 to 02:53
PDF to the data owner
Nothing is sent if there are none
Tags RAS does not know: Albert Bennett. Stops: Vernon Morris.
Wearers and garments: Jason King. Most unknown tags are new
garments and clear in a day or two.

--- page 8 of 9 ---
PM-07 Garment Loss
The batch window on the planning night
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 8 of 9
Existing batch as it ran on Friday, January 30, 2026 (last finish of the last 20 nights, 03:00:42), with PM-07 fitted round it and Thursday's extra steps included. Nothing existing moves.
22:00
23:00
00:00
01:00
02:00
03:00
04:00
05:00
Existing
P101
P301
P111
P110
P210
P112
P211
P151
P150
P152
P251
P410
P230
P450
P250
P470
P270
P310
P330
P350
P370
P570
P380
P990
P999
PM-07
P701
P715
P716
P752
P710
P711
P712
P713
P714
P730
P750
P731
P732
P751
P734
P757
P733
P753
P717
P735
P754
P755
P756
P758
P770
P781
P771
P780
P783
P782
Slots
in use
limit: 4
02:45 P701 cutoff
04:15 charge file due
04:45 route list due
05:00 full backup starts
existing batch
PM-07
PM-07 longest chain to the route list
wait, uses no slot
Before midnight: PM-07 takes one slot, after P211. The first minutes after P101 are left alone because the existing batch fills all four.
After the files arrive: the list is out at 02:50 (1 h 55 min to spare), the charge file at 02:48 (1 h 27 min), the dashboard at 03:15 (1 h 45 min before the window closes, 3 h 45 min before 07:00).
P999 closes the batch at 03:00, as now. P782 finishes at 03:15, so P999 must not close or lock anything PM-07 still has to log. Moving P999 behind P782 would move an existing process later.

--- page 9 of 9 ---
PM-07 Garment Loss
When a plant goes quiet
Hiawatha Linen & Uniform, Data Warehouse. Rev A, Feb 17, 2026
Page 9 of 9
That night
What each reader gets
When the file turns up
P701 at 02:45
Still a plant with
no .ok file?
P717 takes the files
that are in
starts 02:45
P735 to P756
run as usual
done 03:36
Plant is named on
everything that goes out
yes
P780, list out at 03:47
58 minutes before 04:45
Route supervisors
Line across the top of all three PDFs:
"Duluth RFID file for Tue Feb 3 not received.
Garments back at Duluth may still show here."
P758 and P781 do not run
No file. LRIMP ends quietly
Jason, Thursday nights only
All of it waits for the next Thursday,
under that week's file ID.
Nobody is billed for a shirt in a cart.
P782, dashboard at 03:59
Patricia and Andrea
Dashboard refreshes with the plant named.
Counts for those days are high
until the file is in.
File and its .ok
put on sftp01 by hand,
usually mid-morning
P717, next batch night
Takes it with that
night's files
P755
Late soil-ins close
the right trips
P756, then P770, P771
Missing and lost counts for
the last 5 days are redone
Nobody reruns anything. If the file arrives after 02:45 the same night, leave it: the next batch takes it.
Friday night's file comes in with Monday night's batch, so Monday's list keeps the line across the top, and so does Monday's dashboard.
More than 5 days late: the trips are still right, but Sanjay has to run P756 with an earlier start date (2 minutes more for each extra day).
Charges already sent are not reopened. A garment that was charged and then turns up gets a credit line in the next weekly file.
A file that arrives but does not match its .ok row count is treated the same way: plant missing, file not loaded, Albert told.
```

## PM-07\_Garment\_Loss\_process\_workbook.xlsx

[Open the file](output/PM-07_Garment_Loss_process_workbook.xlsx) · Excel workbook, 28 KB

**Sheet: Processes**

| PM-07 Garment Loss: processes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev A, Feb 17, 2026 |   |   |   |   |   |   |   |   |   |
| Process | Name | Stage | What it does | Reads | Writes | Pattern | Key / watermark | Runs | Minutes |
| P701 | WAIT TAGTRACK FILES | Control | Looks for tonight's .ok file from Minneapolis, St. Cloud and Duluth every 2 minutes. Lets PM-07 go when all three are there, or at 02:45 with whatever has come. | sftp01:/tagtrack/out/\*.ok, DW.DimDate | - | Wait | Business date | Nightly | - |
| P710 | SRC RAS WEARER | Source | Pulls every wearer. There is no change stamp and reps delete rows outright, so a full pull is the only way to see who has gone. | RAS.WEARER | LND.Wearer | S1 | WEARER\_NO | Nightly | 2 |
| P711 | SRC RAS GARMENT | Source | Pulls garments changed since last time (wearer, status, size). A bulk retag does not move CHG\_TS; P712 covers that. | RAS.GARMENT | LND.Garment | S2 | CHG\_TS | Nightly | 2 |
| P712 | SRC RAS GARMENT TAG | Source | Pulls new tag assignments, bulk and single. | RAS.GARMENT\_TAG\_XREF | LND.GarmentTag | S2 | XREF\_ID | Nightly | 1 |
| P713 | SRC RAS STOP SCHEDULE | Source | Pulls the whole route schedule. It is overwritten in place, with no change stamp. | RAS.STOP\_SCHED | LND.StopSchedule | S1 | CUST\_NO, ROUTE\_NO, DAY\_OF\_WEEK | Nightly | 1 |
| P714 | SRC RAS LOSS IMPORT LOG | Source | Pulls the result of each charge file line. RAS writes it after the Friday 04:15 import, so Friday night's batch is the one that finds rows. | RAS.LR\_IMPORT\_LOG | LND.LrImportLog | S2 | LOG\_ID | Nightly | 1 |
| P715 | SRC LOSS POLICY | Source | Reads Andrea's sheet. If it is open or missing, stops quietly and the policy already in the warehouse stays in use. | \\\\hlu-fs02\\textile\\loss\_policy.xlsx | LND.LossPolicy | S1 | ACCT\_CLASS | Nightly | 1 |
| P716 | SRC STOPMATE STOPS | Source | Pulls /stops, then /stop-lines for the same synced\_after. Uses synced\_at, not delivered\_at, so late syncs and corrected stops come in. One watermark for both; it moves only when both are in. 200 records a page, 30 calls a minute, so never side by side. Never between 00:00 and 00:30. | StopMate /stops, /stop-lines | LND.Stop, LND.StopLine | S4 | synced\_at | Nightly | 3 |
| P717 | SRC RFID FILES | Source | Takes every plant file that has an .ok and is not yet in etl.FileRegister, whatever its date. If the rows do not match the .ok count, leaves the file unregistered and the plant counts as missing. 1:30 a file; the night after an outage has four and takes 6. | TagTrack RFID\_&lt;plant&gt;\_&lt;date&gt;.csv, .ok | LND.RfidRead, etl.FileRegister | S3 | File name | Nightly | 5 |
| P730 | STG WEARER | Stage | Looks up the customer. A wearer in DimWearer but not in tonight's pull is flagged as deleted. If the pull is more than 5% short of last night's, flags nobody and raises a warning. | LND.Wearer, DW.DimCustomer, DW.DimWearer | STG.Wearer | T1 | WEARER\_NO | Nightly | 5 |
| P731 | STG GARMENT TAG | Stage | Adds tonight's tags to the full list of every tag each garment has had. Latest EFF\_TS is the current tag. Not cleared between nights. | LND.GarmentTag | STG.GarmentTag | T1 | XREF\_ID | Nightly | 5 |
| P732 | STG GARMENT | Stage | Garments changed tonight, plus garments with a new tag tonight. Adds current tag and wearer key. | LND.Garment, STG.GarmentTag, DW.DimWearer, DW.DimGarment | STG.Garment | T1 | GARMENT\_ID | Nightly | 5 |
| P733 | STG STOP DELIVERY | Stage | Keeps the latest synced\_at for each stop\_id, joins its lines, looks up route and customer. | LND.Stop, LND.StopLine, DW.DimRoute, DW.DimCustomer | STG.StopDelivery | T1 | stop\_id, line\_no | Nightly | 5 |
| P734 | STG STOP SCHEDULE | Stage | All weekdays, with route and customer keys. Replaced only if P713 worked, so there is always a good copy. | LND.StopSchedule, DW.DimRoute, DW.DimCustomer | STG.StopSchedule | T1 | CUST\_NO, ROUTE\_NO, DAY\_OF\_WEEK | Nightly | 5 |
| P735 | STG GARMENT SCAN | Stage | Same tag, same read point, within 10 minutes of the read kept is one read; keeps the first (drops about 23%). Compares with reads already loaded too, because buffered reads arrive up to 3 days late. Finds the garment from any tag it has had, the garment version at the read time, then plant and … | LND.RfidRead, STG.GarmentTag, DW.DimGarment, DW.DimPlant, DW.DimRoute, DW.FactGarmentScan, etl.RejectRow | STG.GarmentScan, etl.RejectRow | T1 | TAG\_EPC, READ\_POINT, READ\_TS | Nightly | 5 |
| P750 | DIM WEARER | Load | Current state only. Wearers deleted in RAS are kept and flagged. | STG.Wearer | DW.DimWearer | L1 | WearerNo | Nightly | 4 |
| P751 | DIM GARMENT | Load | New version when wearer or status changes. Tag and size are overwritten. | STG.Garment, DW.DimWearer | DW.DimGarment | L2 | GarmentId | Nightly | 8 |
| P752 | REF LOSS POLICY | Load | Adds a row when a class gets a new in-force date; earlier policies stay, so an earlier day is counted on the policy it had. | LND.LossPolicy | DW.RefLossPolicy | L1 | AcctClass, InForceFrom | Nightly | 4 |
| P753 | FACT STOP DELIVERY | Load | Deletes this batch's rows and any earlier version of the stops in hand, then inserts. One row per stop line. | STG.StopDelivery | DW.FactStopDelivery | L3 | batch\_id, StopId | Nightly | 6 |
| P754 | FACT GARMENT SCAN | Load | Deletes this batch's rows if any, then inserts. One row per read. Closes the rejects that have now loaded. | STG.GarmentScan | DW.FactGarmentScan, etl.RejectRow | L3 | batch\_id | Nightly | 6 |
| P755 | FACT GARMENT CYCLE | Load | One row per trip. Load-out opens it, with the route date as clock start. The first soil-in after it closes it; clean-out is filled in after that. Stop is matched on route, route date and stop number: D or P runs the clock, S or R means it never left the truck, not yet synced counts as delivered. … | DW.FactGarmentScan, DW.FactStopDelivery, DW.DimGarment, DW.DimWearer | DW.FactGarmentCycle | L4 | GarmentId, LoadOutTs | Nightly | 15 |
| P756 | FACT GARMENT LOSS DAILY | Load | Deletes and rebuilds tonight and the 5 calendar days before it. Open trips 14 or more days out. Missing from 21 days; lost from the days for the account class, on the policy in force that day. Wearers on hold are counted and flagged; a day already counted keeps its hold flag. Monday's run also … | DW.FactGarmentCycle, DW.RefLossPolicy, DW.DimCustomer, DW.DimWearer | DW.FactGarmentLossDaily | L5 | SnapshotDateKey, CycleKey | Nightly | 20 |
| P757 | FACT LOSS IMPORT RESULT | Load | Sets A or R, with the reason, on lines already sent. Updates only. Log rows for files that are not ours are ignored. | LND.LrImportLog, DW.FactGarmentCycle | DW.FactLossCharge | L1 | FileId, RecType, GarmentId | Nightly | 4 |
| P758 | FACT LOSS CHARGE | Load | Runs only if no plant is missing and P750 worked tonight. L lines: lost tonight, class is charged, wearer not on hold, trip has no pending or accepted charge (a rejected one can go again). F lines: accepted charge, soil-in within 90 days, not already credited. Deletes this batch's rows, then … | DW.FactGarmentLossDaily, DW.FactGarmentCycle, DW.RefLossPolicy, DW.FactLossCharge, etl.FileRegister | DW.FactLossCharge | L3 | batch\_id | Thursday's batch | 6 |
| P770 | MART ROUTE EXCEPTION | Mart | Stops on the next route day only, so Friday's batch builds Monday. MG: garments 21 or more days out on that route date, wearer not on hold. SH: short at the customer's last stop. Notes plants with no file. | DW.FactGarmentLossDaily, DW.FactGarmentCycle, DW.FactStopDelivery, STG.StopSchedule, DW.DimWearer, DW.DimGarment, etl.FileRegister | MART.RouteException | L6 | RouteDate | Nightly | 8 |
| P771 | MART LOSS BY CUSTOMER WEEK | Mart | Rebuilds the last 53 weeks, Sunday to Saturday, by customer and wearer. Held wearers and loss protection customers are included. Notes plants with no file for days in that week. | DW.FactGarmentLossDaily, DW.FactLossCharge, DW.DimWearer, DW.DimCustomer, etl.FileRegister | MART.LossByCustomerWeek | L6 | WeekStartDate, CustNo, WearerNo | Nightly | 8 |
| P780 | EXT ROUTE EXCEPTION LIST | Extract | One PDF per depot, by route and stop, to the route supervisors. Always sent, even with nothing to report. If a plant is missing, a line across the top says which one and which night; it is taken from etl.FileRegister so it prints on an empty list too. | MART.RouteException, etl.FileRegister | Email, 3 PDFs | X2 | - | Nightly | 3 |
| P781 | EXT LOSS CHARGE FILE | Extract | LR\_CHARGE\_yyyymmdd.csv in the RAS layout with its trailer. File ID is LR + year + ISO week of the Thursday, not of the clock. Written under a temporary name, then renamed. No lines, no file. Will not write after 04:15. | DW.FactLossCharge, DW.FactGarmentCycle, DW.DimWearer, DW.DimCustomer | \\\\ras-app01\\import\\LR\\LR\_CHARGE\_yyyymmdd.csv | X1 | FileId | Thursday's batch | 3 |
| P782 | RFR GARMENT LOSS DATASET | Extract | Refreshes the Garment Loss dataset. Never at the same time as P990: the gateway does one at a time. | MART.LossByCustomerWeek | Power BI, Garment Loss | X3 | - | Nightly | 15 |
| P783 | EXT REJECT LIST | Extract | Rows that have failed a lookup for 10 nights, to the data owner: tags to Albert Bennett, stops to Vernon Morris, wearers and garments to Jason King. Nothing is sent if there are none. | etl.RejectRow | Email, PDF | X2 | - | Nightly | 3 |
| Assumed where the notes are silent. Build on these unless the person named says otherwise. |   |   |   |   |   |   |   |   |   |
| Who can confirm |   | Assumption |   |   |   |   |   |   |   |
| Yolanda Luna |   | Only a soil-in read stops the clock, as the notes say. A clean-out or load-out read with no soil-in before it does not. If a garment is loaded out again, only the newest trip counts. |   |   |   |   |   |   |   |
| Yolanda Luna |   | Garments stay on the route list until they come back, including ones already charged or retired in RAS. |   |   |   |   |   |   |   |
| Yolanda Luna |   | "Shorted" means the last stop delivered less than expected. A skipped stop counts; a refused one does not. |   |   |   |   |   |   |   |
| Yolanda Luna |   | Days out on the list are counted to the route date on the list, so they run one day ahead of the dashboard, and three ahead on a Monday. |   |   |   |   |   |   |   |
| Jason King |   | A plant also counts as missing on Thursday if an earlier night's file is still outstanding. Then no charge file goes. |   |   |   |   |   |   |   |
| Jason King |   | The 90 days for a found credit run from the Thursday of the file the garment was charged on. The date in the file name is that Thursday too. The trailer count leaves out the trailer. |   |   |   |   |   |   |   |
| Patricia Rodriguez |   | Missing and lost for a week are the position on the last day of that week. Charged and found are by the Thursday of the file; rejected lines are left out. |   |   |   |   |   |   |   |
| Sanjay Morrison, Elijah Ray |   | DW.DimCustomer holds the account class (P110 lands it, but its script was not in the folder). Blank, or a class not on the sheet, is treated as DF. |   |   |   |   |   |   |   |
| Sanjay Morrison, Elijah Ray |   | DimGarment needs a wearer on every row, so stock garments point at an "unknown" row in DimWearer. |   |   |   |   |   |   |   |
| Sanjay Morrison, Elijah Ray |   | DW.DimDate marks working days, so no file is expected on a holiday and the next route day is found correctly. |   |   |   |   |   |   |   |
| Sanjay Morrison |   | The first-time load also fills STG.GarmentTag (498,117 rows) and DW.FactLossCharge from the 8,846 lines in LR\_IMPORT\_LOG. Without the second, the first file could charge garments already charged. |   |   |   |   |   |   |   |

**Sheet: Dependencies**

| PM-07 Garment Loss: dependencies |   |   |   |
|---|---|---|---|
| "Order only" waits for the other process to end, whether or not it worked. Everything else needs it to have worked, except where the Late data tab says the batch goes on. |   |   |   |
| Process | Waits for | Kind | Why |
| P701 | - | Outside event | TagTrack .ok files from the three plants. Nothing in the batch comes before it. |
| P715, P716 | - | Inside PM-07 | Start when the batch opens at 22:00. Neither needs RAS. |
| P710 | P101 | Other subject area (PM-01) | RAS cannot be read during day-end close. |
| P710 | P211 | Order only (PM-02) | Until P211 ends the existing batch fills all four slots. After it, never more than three on any of the last 20 nights. |
| P711 | P101 | Other subject area (PM-01) | Same. |
| P711 | P710 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P712 | P101 | Other subject area (PM-01) | Same. |
| P712 | P711 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P713 | P101 | Other subject area (PM-01) | Same. |
| P713 | P712 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P714 | P101 | Other subject area (PM-01) | Same. |
| P714 | P713 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P717 | P701 | Outside event | All three plant files are in, or it is 02:45. |
| P730 | P710 | Inside PM-07 | Needs tonight's full wearer pull. |
| P730 | P150 | Other subject area (PM-01) | Looks up DimCustomer. Customers are not pulled twice. |
| P730 | P714 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P731 | P712 | Inside PM-07 | Needs tonight's tag changes. |
| P731 | P750 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P732 | P711 | Inside PM-07 | Needs changed garments. |
| P732 | P731 | Inside PM-07 | Adds the current tag, and picks up bulk retags. |
| P732 | P750 | Inside PM-07 | Looks up the wearer key, including wearers added tonight. |
| P733 | P716 | Inside PM-07 | Needs landed stops and lines. |
| P733 | P150 | Other subject area (PM-01) | Looks up DimCustomer. |
| P733 | P151 | Other subject area (PM-01) | Looks up DimRoute. |
| P733 | P757 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P734 | P713 | Inside PM-07 | Needs the landed schedule. If P713 failed, last good copy stays. |
| P734 | P150 | Other subject area (PM-01) | Looks up DimCustomer. |
| P734 | P151 | Other subject area (PM-01) | Looks up DimRoute. |
| P734 | P751 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P735 | P717 | Inside PM-07 | Needs landed reads. |
| P735 | P731 | Inside PM-07 | Tag to garment. |
| P735 | P751 | Inside PM-07 | Garment key, including garments keyed in today. |
| P735 | P151 | Other subject area (PM-01) | Route key on load-out reads. |
| P750 | P730 | Inside PM-07 | Needs keyed wearers. |
| P750 | P150 | Other subject area (PM-01) | CustomerKey must exist first. |
| P751 | P732 | Inside PM-07 | Needs keyed garments. |
| P751 | P750 | Inside PM-07 | WearerKey must exist first. |
| P752 | P715 | Inside PM-07 | Needs the sheet. If it could not be read, P752 is skipped. |
| P753 | P733 | Inside PM-07 | Needs keyed stop lines. |
| P754 | P735 | Inside PM-07 | Needs cleaned reads. |
| P755 | P754 | Inside PM-07 | Needs tonight's reads. |
| P755 | P753 | Inside PM-07 | Needs stop status: delivered, partial, skipped or refused. |
| P755 | P751 | Inside PM-07 | Garment version and wearer for new trips. |
| P756 | P755 | Inside PM-07 | Counts open trips after tonight's soil-ins have closed theirs. |
| P756 | P752 | Inside PM-07 | Days to lost by account class. |
| P756 | P750 | Inside PM-07 | Hold status. |
| P756 | P150 | Other subject area (PM-01) | Account class. |
| P757 | P714 | Inside PM-07 | Needs the import log. |
| P757 | P734 | Order only | Keeps PM-07 to one slot until the RFID files arrive. |
| P758 | P701 | Outside event | Will not run if a plant is missing. Checked on etl.FileRegister after P717. |
| P758 | P756 | Inside PM-07 | What is lost as of the Thursday. |
| P758 | P757 | Inside PM-07 | Last week's results first, so rejects can go again and accepted ones cannot. |
| P758 | P752 | Inside PM-07 | Which classes are charged. |
| P758 | P750 | Inside PM-07 | Must have worked tonight: nobody on hold is to be charged. |
| P770 | P756 | Inside PM-07 | Open trips and days out. |
| P770 | P753 | Inside PM-07 | Short stops. |
| P770 | P734 | Inside PM-07 | Who is on which route on the next route day. |

… (13 more rows in the original file)

**Sheet: Schedule**

| PM-07 Garment Loss: schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Planned on the night of Jan 30, 2026 (latest finish of the last 20, no failed step), with Duluth's latest normal file, Jan 22. Times are rounded up to the minute. |   |   |   |   |   |   |
| Process | Can start when | Planned start | Planned finish | Slots in use, with this one | Deadline | Margin (h:mm) |
| P701 | Batch opens. Cutoff 02:45 | 22:00 | 1900-01-01 01:48 | - |   |   |
| P715 | Batch opens | 22:00 | 22:01 | 2 |   |   |
| P716 | Batch opens | 22:00 | 22:03 | 2 |   |   |
| P752 | P715 done | 22:01 | 22:05 | 2 |   |   |
| P710 | P101 releases and P211 has ended | 22:54 | 22:56 | 4 |   |   |
| P711 | P710 has ended | 22:56 | 22:58 | 4 |   |   |
| P712 | P711 has ended | 22:58 | 22:59 | 3 |   |   |
| P713 | P712 has ended | 22:59 | 23:00 | 3 |   |   |
| P714 | P713 has ended | 23:00 | 23:01 | 4 |   |   |
| P730 | P710 and P150 done, P714 has ended | 23:01 | 23:06 | 4 |   |   |
| P750 | P730 done | 23:06 | 23:10 | 4 |   |   |
| P731 | P712 done, P750 has ended | 23:10 | 23:15 | 4 |   |   |
| P732 | P711, P731 and P750 done | 23:15 | 23:20 | 4 |   |   |
| P751 | P732 done | 23:20 | 23:28 | 3 |   |   |
| P734 | P713, P150 and P151 done, P751 has ended | 23:28 | 23:33 | 3 |   |   |
| P757 | P714 done, P734 has ended | 23:33 | 23:37 | 3 |   |   |
| P733 | P716, P150 and P151 done, P757 has ended | 23:37 | 23:42 | 3 |   |   |
| P753 | P733 done | 23:42 | 23:48 | 3 |   |   |
| P717 | P701 releases | 1900-01-01 01:48 | 1900-01-01 01:53 | 2 |   |   |
| P735 | P717, P731 and P751 done | 1900-01-01 01:53 | 1900-01-01 01:58 | 2 |   |   |
| P754 | P735 done | 1900-01-01 01:58 | 1900-01-01 02:04 | 2 |   |   |
| P755 | P754, P753 and P751 done | 1900-01-01 02:04 | 1900-01-01 02:19 | 2 |   |   |
| P756 | P755 and P752 done | 1900-01-01 02:19 | 1900-01-01 02:39 | 2 |   |   |
| P758 | Thursdays: P756 and P757 done, all plants in | 1900-01-01 02:39 | 1900-01-01 02:45 | 3 |   |   |
| P770 | P756, P753 and P734 done | 1900-01-01 02:39 | 1900-01-01 02:47 | 4 |   |   |
| P771 | P756 and P757 done; Thursdays P758 too | 1900-01-01 02:45 | 1900-01-01 02:53 | 4 |   |   |
| P781 | Thursdays: P758 done | 1900-01-01 02:45 | 1900-01-01 02:48 | 4 | 1900-01-01 04:15 | 01:27 |
| P780 | P770 done | 1900-01-01 02:47 | 1900-01-01 02:50 | 4 | 1900-01-01 04:45 | 01:55 |
| P783 | P780 has ended | 1900-01-01 02:50 | 1900-01-01 02:53 | 3 |   |   |
| P782 | P771 done and P990 has ended | 1900-01-01 03:00 | 1900-01-01 03:15 | 2 | 1900-01-01 07:00 | 03:45 |
| Start, finish and margin follow the minutes on the Processes tab. Slots are counted on the times shown here; count again if those change. |   |   |   |   |   |   |
| PM-07 stays in one slot until the RFID files arrive. On the other 19 nights of the run log the same rules also never need a fifth slot. |   |   |   |   |   |   |
| P782 is due at 07:00, but the window closes at 05:00 when the full backup starts. It finishes 1:45 before that. |   |   |   |   |   |   |
| P999 still closes the batch at about 03:00 and nothing already running moves. P782 finishes after it. |   |   |   |   |   |   |
| Existing batch and outside events this is planned round |   |   |   |   |   |   |
| Process | What | Finished | Used in plan | Night |   |   |
| - | Batch opens | 22:00 | 22:00 |   |   |   |
| P101 | WAIT RAS DAY-END | 22:41 | 22:42 | Jan 30 |   |   |
| P211 | SRC RAS AR OPEN ITEM | 22:53 | 22:54 | Jan 30 |   |   |
| P150 | DIM CUSTOMER | 22:55 | 22:56 | Jan 30 |   |   |
| P151 | DIM ROUTE | 22:50 | 22:51 | Jan 30 |   |   |
| P701 | Duluth .ok file, latest in the last 20 nights | 1900-01-01 01:47 | 1900-01-01 01:48 | Jan 22 |   |   |
| P990 | POWER BI REFRESH | 1900-01-01 02:59 | 1900-01-01 03:00 | Jan 30 |   |   |
| P999 | BATCH CLOSE | 1900-01-01 03:00 | 1900-01-01 03:01 | Jan 30 |   |   |
| A night when a plant file does not come and P701 goes on at its 02:45 cutoff. No P758 or P781. |   |   |   |   |   |   |
| Process | Can start when | Planned start | Planned finish | Slots in use, with this one | Deadline | Margin (h:mm) |
| P701 | Cutoff |   | 1900-01-01 02:45 | - |   |   |
| P717 | P701 lets go | 1900-01-01 02:45 | 1900-01-01 02:50 | 2 |   |   |
| P735 | P717, P731 and P751 done | 1900-01-01 02:50 | 1900-01-01 02:55 | 2 |   |   |
| P754 | P735 done | 1900-01-01 02:55 | 1900-01-01 03:01 | 2 |   |   |
| P755 | P754 done | 1900-01-01 03:01 | 1900-01-01 03:16 | 1 |   |   |
| P756 | P755 done | 1900-01-01 03:16 | 1900-01-01 03:36 | 1 |   |   |
| P770 | P756 done | 1900-01-01 03:36 | 1900-01-01 03:44 | 2 |   |   |
| P771 | P756 done | 1900-01-01 03:36 | 1900-01-01 03:44 | 2 |   |   |
| P780 | P770 done | 1900-01-01 03:44 | 1900-01-01 03:47 | 2 | 1900-01-01 04:45 | 00:58 |
| P782 | P771 done and P990 has ended | 1900-01-01 03:44 | 1900-01-01 03:59 | 2 | 1900-01-01 07:00 | 03:01 |
| P783 | P780 has ended | 1900-01-01 03:47 | 1900-01-01 03:50 | 2 |   |   |

**Sheet: Late data and restart**

| PM-07 Garment Loss: late data and restart |   |   |   |   |   |
|---|---|---|---|---|---|
| Cutoff: 04:15 less 30 min less 60 min (P717 to P781) = 02:45, set at 02:45. Same time every night. Workings are at the bottom. |   |   |   |   |   |
| On shift? Find your line in the first column, then read the last one. It starts with what you do. Most of the time that is nothing. |   |   |   |   |   |
| The route list matters most. If it will not be out by 04:45, email Yolanda Luna by 04:30 so the depots know not to wait. Wording is below the table. |   |   |   |   |   |
| A rerun never doubles anything: each process clears up after itself first. One exception: after 04:15 on a Friday leave P758 and P781 alone, because RAS may already have taken the file. |   |   |   |   |   |
| What happens | Process | Cutoff | What the batch does | Who is told | How it is put right |
| Something is late: the batch goes on by itself |   |   |   |   |   |
| A plant file has not come (Duluth is quiet) | P701 | 02:45 | Goes on at 02:45 with the plants that are in. Route list goes out about 03:47 with a line across the top naming the plant. Dashboard refreshes about 03:59 and names it too. On a Thursday night there is no charge file. | Albert Bennett. Thursday nights, Jason King as well. | You: send the email, then nothing. Do not hold the list or wait longer.<br>Albert gets the file and its .ok onto sftp01. The next batch takes it with that night's files and corrects the missing and lost counts for the days it covers. |
| The missing file turns up after 02:45 | P717 | - | Leaves it for the next batch. | Nobody | You: nothing. Do not rerun tonight.<br>Friday night's file comes in with Monday night's batch, so Monday's list still carries the line. |
| A plant file is there but the rows do not match its .ok | P717 | - | Does not load the file. Carries on as if the plant were missing, Thursday rule included. | Albert Bennett. Thursday nights, Jason King as well. | You: send the email, then nothing.<br>Albert puts up a good copy; the next batch takes it. |
| StopMate does not answer | P716 | 02:45 | Tries at 22:00, 22:05, 22:10 and 23:50, then every quarter hour from 00:30 (the vendor is down 00:00 to 00:30 every night). At 02:45 goes on and counts stops it has not seen as delivered. | Vernon Morris | You: nothing.<br>The watermark has not moved, so the next batch brings in everything missed. |
| RAS day-end has not finished | P101 (P710-P714) | 01:45 | At 01:45 PM-07 goes on with last night's garments, wearers and schedule. On a Thursday night there is no charge file, because holds may be out of date. | Jason King | You: nothing for PM-07. Follow PM-01 for P101 itself.<br>The next batch catches up. |
| A few handhelds sync late | P716 | - | Nothing. Those stops count as delivered until they come in, at most 5 days later so far. | Nobody | You: nothing. It corrects itself. |
| P999 has finished but PM-07 is still running | P782, others | - | Normal. P999 ends at about 03:00 and P782 comes after it. | Nobody | You: nothing. |
| What happens | Process | Cutoff | What the batch does | Who is told | How it is put right |
| Something has failed: a rerun is needed |   |   |   |   |   |
| A RAS pull fails | P710-P714 | Rerun by 01:45 | Tries twice more. Watermark is not moved. If it still fails, goes on with what the warehouse had last night. If P710 is the one, no charge file that Thursday. | Vernon Morris. Elijah Ray if RAS will not let us in. | You: rerun the one that failed, then whatever was skipped behind it, if it is before 01:45. After that, leave it: the next batch catches up.<br>Landing for the batch is cleared first. |
| The loss policy sheet cannot be read | P715 | - | Skips P752 and uses the policy already in the warehouse. | Andrea George | You: nothing. It is probably open on somebody's desk.<br>If it was changed today and it is a Thursday night, rerun P715 and P752 before 02:15. |
| A staging or load step fails before the files arrive | P730-P734, P750-P753, P757 | Rerun by 01:45 | Steps that need it hold. Nothing outside PM-07 stops. | Vernon Morris, Sanjay Morrison | You: rerun from the one that failed. There are usually two hours in hand before the plant files are in. If it is not fixed by 03:30 there is no list: email Yolanda. |
| RFID pickup fails part way | P717 | List: 03:30<br>File: 03:15 | PM-07 holds. A file is marked as loaded only when all of it is in. | Vernon Morris | You: rerun P717. It clears the part file and takes it again. If it is not fixed by 03:30 there is no list: email Yolanda. |
| A step fails in the long chain | P735, P754, P755, P756 | See the table below | Everything after it holds. | Vernon Morris, Sanjay Morrison | You: rerun from the one that failed, not from the beginning. Last start times for each are below the table; past those there is no list, so email Yolanda. |
| The route list is not built or not sent | P770, P780 | List: 04:30 | The charge file and dashboard are not affected. | Vernon Morris. Yolanda Luna if it will miss 04:45. | You: rerun P770, or just P780 if only the email failed. If some depots already have it, say so in the email; a second copy does no harm. |
| The charge file is not built or not written | P758, P781 | File: 04:00 | Nothing else stops for P781. If P758 failed, P771 and the dashboard hold. | Vernon Morris, Jason King | You: before 04:00, rerun P758 then P781, or P781 alone if only the file failed.<br>After 04:00: leave it. Do not copy a file in by hand. Sanjay clears this batch's rows from DW.FactLossCharge on Friday, and it all goes next Thursday. Then rerun P771 and P782. |
| The dashboard does not refresh | P771, P782 | 04:30 for P771, 04:45 for P782 | Nothing waits on it. It holds while P990 is still running. | Vernon Morris. Patricia Rodriguez if it will miss 07:00. | You: rerun P771, or P782 alone, once P990 has ended. After 04:45 leave it: the full backup starts at 05:00, and Sanjay refreshes it when the backup is done. |
| For the day team |   |   |   |   |   |
| RAS rejects some charge lines | P757 | - | Friday night's batch marks them R with the reason. They go again next Thursday if still lost. | Jason King | Nothing to run. If the same line keeps coming back, Jason fixes it in RAS. |
| RAS has no result for a file we sent | P757 | - | Lines stay P after Friday night's batch and are not sent again, so nobody is charged twice. | Jason King, Sanjay Morrison | Jason checks LRIMP. If RAS never took the file, Sanjay sets its lines to R and they go next Thursday under a new file ID. |
| A plant file is more than 5 days late | P756 | - | Trips are corrected. Daily counts are redone only 5 days back. | Sanjay Morrison | Sanjay runs P756 with an earlier start date (2 more minutes for each extra day), then P771 and P782. |
| A garment turns up after it was charged | P758 | - | Charges already sent are not reopened. If the soil-in is within 90 days, a credit goes in the next weekly file. | Nobody | Nothing to run. |
| Tags RAS does not know | P735, P783 | - | About 0.4% of reads. Tried again every night for 10 nights, then listed. | Albert Bennett, after 10 nights | Nothing to run. Most are new garments and clear once they are keyed in. |
| Last start that still makes it (rounded down to the quarter hour, nothing in reserve) |   |   |   |   |   |
| Rerun from | Route list | Charge file | What runs after it |   |   |
| P717 | 03:30 | 03:15 | P735, P754, P755, P756, then the outputs |   |   |
| P735 | 03:45 | 03:15 | P754, P755, P756, then the outputs |   |   |
| P754 | 03:45 | 03:15 | P755, P756, then the outputs |   |   |
| P755 | 03:45 | 03:30 | P756, then the outputs |   |   |
| P756 | 04:00 | 03:45 | The outputs |   |   |
| P770 | 04:30 | - | P780 |   |   |
| P780 | 04:30 | - | - |   |   |
| P758 | - | 04:00 | P781 and P771 |   |   |
| P781 | - | 04:00 | - |   |   |
| Emails to send (fill in the parts in brackets) |   |   |   |   |   |
| To | When |   | Wording |   |   |
| Albert Bennett | At 02:45, a plant file is missing |   | The RFID file for \[plant\], business date \[date\], was not on sftp01 by 02:45. The batch has gone on without it. Please put the CSV and its .ok there when you can. Tonight's batch will pick it up. Nothing else is needed. |   |   |
| Jason King | Thursday night, a plant file is missing or RAS is late |   | No loss charge file this week: \[plant file for (plant) did not arrive / RAS day-end was late\]. Everything goes in next Thursday's file. RAS will find no file at 04:15 and end quietly. |   |   |
| Yolanda Luna | By 04:30, the route list will not make 04:45 |   | The route exception list will not be out by 04:45 this morning. Please tell the depots not to wait for it. Trucks can load as normal. |   |   |
| How the cutoffs were worked out (deadline, less 30 minutes, less the longest path, rounded down to the quarter hour) |   |   |   |   |   |
| Wait and deadline | Deadline | Path minutes | Longest path | Works out at | Set at |
| P701, charge file | 1900-01-01 04:15 | 60 | P717, P735, P754, P755, P756, P758, P781 | 1900-01-01 02:45 | 02:45. The earliest, so it is the one that counts. |
| P701, route list | 1900-01-01 04:45 | 62 | P717, P735, P754, P755, P756, P770, P780 | 1900-01-01 03:13 | 03:00, not used. |
| P701, dashboard (window closes 05:00) | 1900-01-01 05:00 | 80 | P717, P735, P754, P755, P756, P758, P771, P782 | 1900-01-01 03:10 | 03:00, not used. |
| P716 last try, charge file | 1900-01-01 04:15 | 58 | P716, P733, P753, P755, P756, P758, P781 | 1900-01-01 02:47 | 02:45. |
| P101 as far as PM-07 goes, charge file | 1900-01-01 04:15 | 111 | 13 min for P211 to end, the one-slot run P710 to P753 (54 min), then P755, P756, P758, P781 | 1900-01-01 01:54 | 01:45. P101's own cutoff belongs to PM-01. |
