# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OwnerView\_Import\_Guide.pdf

[Open the file](inputs/OwnerView_Import_Guide.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
OwnerView Import Guide, release 4.2, March 2026
Page 1
OwnerView Import Guide
Release 4.2. For accounts that load readings by file. Questions: Linh Bergstrom, Integrations.
1. How a file gets in
Drop a CSV in your account's SFTP /in folder. Files are picked up within five minutes and run one at a time in order
of arrival. A file of 5,000 rows or fewer normally finishes in under five minutes. Any number of files a day is fine. Files
larger than 5,000 rows are refused.
A file is taken row by row. Bad rows are written to /out/rejects_*.csv with a reason; good rows in the same file
still load.
2. Columns
Column
Content
point_id
OwnerView point, as in your points list. The read_date must fall within the point's active dates.
read_date
YYYY-MM-DD. The calendar day at the site, by the local time in force there.
measure
PROD_GAL, RUN_HR, CL2_MGL or TANK_FT. See section 3.
value
Number, no commas. Must be empty when quality is M, and only then.
unit
gal, hr, mg/L or ft, matching the measure.
quality
See section 4.
source
TEL telemetry, FLD field entry, CAL worked out from more than one source, MAN keyed or edited in the
portal. MAN is set by OwnerView and is refused in files.
event_utc
YYYY-MM-DDTHH:MM:SSZ. For PROD_GAL and RUN_HR, the instant the site's day ended. For CL2_MGL
and TANK_FT, the instant the sample or level was taken.
remark
Optional, 80 characters. Prints on the owner's daily report and shows to every portal user on that owner's
account.
3. Measures
Measure
Meaning
Key
Decimals
PROD_GAL
Water pumped from a SOURCE point in the day
point, date, measure
0
RUN_HR
Pump run time in the day
point, date, measure
2
CL2_MGL
Free chlorine, grab sample. One a day; where several were
taken, send the lowest.
point, date, measure
2
TANK_FT
Tank level at a moment
point, event_utc, measure
1
4. Quality codes
Code
Use
A
Actual. Taken from readings that cover the whole day.
P
Provisional. Part of the day is not in yet. The portal shows the figure in italics until it is replaced.
E
Estimated in whole or part. Prints with an asterisk.
M
Missing, no basis for a figure. Value left empty. Prints as a dash.

--- page 2 of 2 ---
OwnerView Import Guide, release 4.2, March 2026
Page 2
There should be one PROD_GAL and one RUN_HR row for every SOURCE point for every day it is active. Days
with no row show as "not received" on the owner's month page. CL2_MGL rows are sent only for days a sample was
taken.
5. Sending a row again
A row whose key already exists replaces the stored row completely: value, quality, source and remark. It does so
whatever the source of the stored row, MAN included. There is no merge and no warning. The last file in wins.
Each night at 00:05 we write /out/rows_last45.csv, every stored row for the last 45 days in the load layout with
two more columns, updated_by and updated_utc.
6. Month lock
A month locks at 17:00 on the 10th of the next month. After that its rows cannot be added, replaced or edited.
Corrections go through Support as a dated adjustment, which prints on the owner's next month page.
7. Daily report
Once a day OwnerView builds yesterday's report for every owner on the account and emails it. Allow 15 minutes
from the start time to the last email. The start time is one setting for the account, in quarter hours; separate times for
separate owners are not available, nor is a second build. The report shows what is stored when the build starts.
8. Clock and maintenance
The build time, the month lock, the nightly extract and the maintenance window are all in Arizona time, where our
servers sit. Maintenance is nightly from 22:00 to 23:45. Files dropped during maintenance wait in the queue.
```

## RE\_What\_do\_you\_want\_out\_of\_OwnerView.eml

[Open the file](inputs/RE_What_do_you_want_out_of_OwnerView.eml) · email, 2 KB

```
From: Cheryl King <cheryl@cinderhillswaterops.com>
To: Lauren Weber <lauren@cinderhillswaterops.com>
Cc: Floyd Warren <floyd@cinderhillswaterops.com>, Carol Banks <carol@cinderhillswaterops.com>, Luis Martinez <luis@cinderhillswaterops.com>, Ebony Moore <ebony@cinderhillswaterops.com>
Date: Fri, 05 Jun 2026 11:52:08 -0700
Subject: RE: What do you want out of OwnerView?

Lauren,

Fine by me if everyone gets what they asked for. Two things from my side. No new monthly charges before October, I have already told the bank what our overhead is. And if somebody can't have what they want, I want to be told in plain words, not find out.

Cheryl

-----Original Message-----
From: Carol Banks
Sent: Friday, June 5, 2026 9:20 AM
Subject: RE: What do you want out of OwnerView?

I get calls from owners about a number and I fix it. Today that is in my spreadsheet, so from now on I will just fix it on the screen in OwnerView. Once I've fixed one I need it to stay fixed, it goes on the invoice.

Also please send the field notes from RoundsBook through to the remark line. Owners are always asking what we did out there and it would save me typing it.

Carol

-----Original Message-----
From: Floyd Warren
Sent: Thursday, June 4, 2026 6:03 PM
Subject: RE: What do you want out of OwnerView?

1. Tank levels in OwnerView every 15 minutes, every site, so I can quit logging in to RidgeLink.
2. Once the tanks are in there, shut off the RidgeLink callouts. $38 a month and they wake me up. I can look at my phone.
3. Cameron. RidgeLink says about seven and a half times what the dial says. I went in on Tuesday and somebody left a 7.48 in the scaling. The register has that meter down as gallons, one pulse per unit, so it should be a 1. I haven't touched it. Divide May by 7.48 before it goes to Martha and have the new setup use a 1. The dial is the dial.

Floyd

-----Original Message-----
From: Lauren Weber
Sent: Thursday, June 4, 2026 2:15 PM
Subject: What do you want out of OwnerView?

All, RidgeLink and RoundsBook are going to feed OwnerView every night starting Monday June 15. What do you need from it? Short answers please.

Lauren
```

## RidgeLink\_Plan\_and\_Data\_Notes.pdf

[Open the file](inputs/RidgeLink_Plan_and_Data_Notes.pdf) · PDF, 3 KB

```
RidgeLink account CHW-118, Basic plan, plan sheet rev. 2026-01
Page 1
RidgeLink Basic: plan and data notes
Account CHW-118, Cinder Hills Water Operations. 14 loggers.
What the plan includes
Item
Basic
Plus
Monthly charge
$218
$383
Data calls
300 per day
2,000 per day
Callouts (text and voice)
$38 per month, on
Included
CSV export
Yes
Yes
History kept
36 months
Unlimited
The daily allowance resets at 00:00 UTC. Once it is used up, further calls are refused with error 429 until the reset.
Refused calls are not counted. Extra calls cannot be bought on Basic.
Data calls
One call returns one logger: all inputs, total, run hours, tank level and battery, for any stretch of up to 200 hourly
readings. Reading times in call results are in UTC. CSV exports use the time zone set for the account under
Account, Regional.
Results carry the logger's current label and current gallons per pulse. Changing either one does not rewrite totals
already stored. A total preset changes the running total from that moment on.
When readings arrive
Link
Logger takes a reading
Logger sends
Cellular
Every hour, on the hour
5 to 12 minutes after each reading
Satellite
Every hour, on the hour
At 00:20, 06:20, 12:20 and 18:20 UTC, everything since the last send.
The carrier assigns these slots and they cannot be moved.
A logger that misses a send keeps its readings and sends them with the next good one, up to 30 days. A logger
without power does not count pulses.
Callouts
Low tank, high tank, pump fail and power fail callouts are decided in the logger, not on our servers. The logger
checks its inputs every 30 seconds and opens a connection at once when a limit is crossed, on cellular and on
satellite, outside the sending times above. Typical time from limit to phone is under two minutes.
```

## owner\_reporting\_terms.docx

[Open the file](inputs/owner_reporting_terms.docx) · Word document, 37 KB

#### Reporting terms by owner

Pulled from the signed operating agreements, for the OwnerView move. Section numbers are from the agreement. Carol Banks, May 28, 2026.

##### Wording common to all agreements

7.1 Operator shall send Owner a daily report of water produced for the previous calendar day, pump hours, and any chlorine reading taken.

7.2 A day runs from midnight to midnight by the local time observed at the Site.

7.3 The daily report shall reach Owner no later than the time in Schedule C, local time at the Site.

7.4 A figure that is not final when the report is sent shall be marked so, and the final figure posted the same day.

7.5 Operator shall keep Site access codes and the affairs of residents confidential, including from other users of Owner's account.

7.6 Operator shall answer a low tank or pump failure within 60 minutes, day or night.

##### Schedule C, report time

| Owner                           | Report goes to                     | In hand by |
|---------------------------------|------------------------------------|------------|
| Kachina Pines Mobile Park       | Manager of record                  | 7:00 am    |
| Doney Flats Domestic Water Assn | Manager of record                  | 7:00 am    |
| Valle Airpark Owners Assn       | Manager of record                  | 7:00 am    |
| Cedar Gap Ranch Estates         | Manager of record                  | 7:00 am    |
| Winona Siding RV Park           | Manager of record                  | 7:00 am    |
| Mormon Lake Camp                | Manager of record                  | 7:00 am    |
| Marble Rim Lodge                | Manager of record                  | 7:00 am    |
| Little Colorado Trading Co      | Martha Jenkins, general manager    | 6:00 am    |
| Black Falls Community School    | Manager of record                  | 6:00 am    |
| Tonalea Store & Laundry         | Manager of record                  | 6:00 am    |
| Bitter Springs Station          | Manager of record                  | 6:00 am    |
| Moenkopi Enterprise Center      | Manager of record                  | 7:00 am    |
| Second Mesa Artisans Village    | Kathleen Robinson, village manager | 7:00 am    |

## ownerview\_load\_template.csv

[Open the file](inputs/ownerview_load_template.csv) · CSV table, 1 KB

| point\_id | read\_date | measure | value | unit | quality | source | event\_utc | remark |
|---|---|---|---|---|---|---|---|---|

## ownerview\_points.csv

[Open the file](inputs/ownerview_points.csv) · CSV table, 1 KB

| point\_id | owner\_acct | owner\_name | point\_name | kind | active\_from | active\_to |
|---|---|---|---|---|---|---|
| OV-1012 | A104 | Kachina Pines Mobile Park | Kachina Pines Well 1 | SOURCE | 2026-01-01 |   |
| OV-1013 | A104 | Kachina Pines Mobile Park | Kachina Pines Well 2 | SOURCE | 2026-01-01 |   |
| OV-1021 | A106 | Doney Flats Domestic Water Assn | Doney Flats Well 1 | SOURCE | 2026-01-01 |   |
| OV-1022 | A106 | Doney Flats Domestic Water Assn | Doney Flats Well 2 (shop) | SOURCE | 2026-01-01 |   |
| OV-1030 | A109 | Valle Airpark Owners Assn | Valle Airpark Well | SOURCE | 2026-01-01 |   |
| OV-1031 | A109 | Valle Airpark Owners Assn | Valle Hauled Water Fill | SOURCE | 2026-01-01 | 2026-03-31 |
| OV-1034 | A111 | Cedar Gap Ranch Estates | Cedar Gap Well | SOURCE | 2026-01-01 |   |
| OV-1040 | A112 | Winona Siding RV Park | Winona Siding Well 1 (capped) | SOURCE | 2026-01-01 | 2026-02-28 |
| OV-1041 | A112 | Winona Siding RV Park | Winona Siding Well 2 | SOURCE | 2026-01-01 |   |
| OV-1047 | A114 | Marble Rim Lodge | Marble Rim Lodge Well | SOURCE | 2026-01-01 |   |
| OV-1052 | A115 | Little Colorado Trading Co | LCTC Supply Well | SOURCE | 2026-01-01 |   |
| OV-1053 | A116 | Black Falls Community School | BFCS Campus Well | SOURCE | 2026-01-01 |   |
| OV-1055 | A117 | Tonalea Store &amp; Laundry | Tonalea Laundry Well | SOURCE | 2026-01-01 |   |
| OV-1056 | A118 | Bitter Springs Station | Bitter Springs Well | SOURCE | 2026-01-01 |   |
| OV-1058 | A119 | Moenkopi Enterprise Center | MEC Well | SOURCE | 2026-01-01 |   |
| OV-1059 | A120 | Second Mesa Artisans Village | Artisans Village Well | SOURCE | 2026-01-01 |   |
| OV-1066 | A121 | Mormon Lake Camp | Mormon Lake Camp Well | SOURCE | 2026-05-14 |   |

## ridgelink\_audit\_log.csv

[Open the file](inputs/ridgelink_audit_log.csv) · CSV table, 2 KB

| Time (UTC) | User | Device | Event |
|---|---|---|---|
| 2026-05-01 14:02 | lweber | (account) | Report recipient list edited |
| 2026-05-04 15:31 | fwarren | TL-2191 | Low tank callout changed 6.0 ft to 6.5 ft |
| 2026-05-05 21:12 | fwarren | TL-2234 | Callout acknowledged: low tank |
| 2026-05-07 03:48 | fwarren | TL-2239 | Callout acknowledged: pump fail to start |
| 2026-05-08 16:20 | lweber | TL-2188 | Contact added: L. Martinez |
| 2026-05-11 17:31 | lweber | TL-2391 | Device added. Label "Winona Siding RV". Input P1 10 gal per pulse |
| 2026-05-11 17:35 | lweber | TL-2391 | Input P1 total preset 0 to 6411200 |
| 2026-05-11 17:52 | lweber | TL-2217 | Label changed "Winona Siding RV" to "SPARE - bench" |
| 2026-05-12 20:40 | lweber | TL-2217 | Input P1 test mode: none. 500 pulses counted |
| 2026-05-14 18:09 | lweber | TL-2217 | Label changed "SPARE - bench" to "Mormon Lake Camp" |
| 2026-05-14 18:12 | lweber | TL-2217 | Input P1 gallons per pulse 10 to 100 |
| 2026-05-14 18:15 | lweber | TL-2217 | Input P1 total preset 6414940 to 3118400; run hours preset to 0 |
| 2026-05-15 15:05 | fwarren | TL-2217 | Low tank callout set 5.0 ft |
| 2026-05-18 04:22 | fwarren | TL-2195 | Callout acknowledged: pump run over 3 h |
| 2026-05-19 17:24 | fwarren | TL-2203 | Input P1 gallons per pulse 100 to 10 |
| 2026-05-19 17:25 | fwarren | TL-2203 | Input P1 total preset 50463100 to 190830 |
| 2026-05-20 13:15 | (system) | TL-2240 | Battery low 11.9 V |
| 2026-05-21 18:30 | (system) | TL-2240 | No contact since last upload |
| 2026-05-22 13:40 | lweber | TL-2226 | Contact removed: former lodge manager |
| 2026-05-26 17:20 | (system) | TL-2240 | Contact restored. Counter resumed from stored value |
| 2026-05-28 02:17 | fwarren | TL-2236 | Callout acknowledged: low tank |
| 2026-06-02 14:55 | fwarren | TL-2231 | Viewed input settings |
| 2026-06-05 22:41 | lweber | (account) | Hourly readings export requested |

## ridgelink\_devices.csv

[Open the file](inputs/ridgelink_devices.csv) · CSV table, 1 KB

| Device | Label | Input | Link | Gallons per pulse | Counter maximum | First seen | Callouts on |
|---|---|---|---|---|---|---|---|
| TL-2188 | Kachina Pines | P1 | Cellular | 10 | 99999990 | 2024-04-30 | Yes |
| TL-2188 | Kachina Pines | P2 | Cellular | 10 | 9999990 | 2024-04-30 | Yes |
| TL-2191 | Doney Flats 1 | P1 | Cellular | 100 | 99999990 | 2024-10-08 | Yes |
| TL-2192 | Doney Flats 2 | P1 | Cellular | 100 | 99999990 | 2023-11-02 | Yes |
| TL-2195 | Valle Airpark | P1 | Cellular | 10 | 99999990 | 2023-11-02 | Yes |
| TL-2203 | Cedar Gap | P1 | Cellular | 10 | 99999990 | 2024-10-08 | Yes |
| TL-2217 | Mormon Lake Camp | P1 | Cellular | 100 | 99999990 | 2024-03-19 | Yes |
| TL-2226 | Marble Rim | P1 | Satellite | 10 | 99999990 | 2024-10-08 | Yes |
| TL-2231 | Cameron | P1 | Cellular | 7.48052 | 99999990 | 2024-04-30 | Yes |
| TL-2234 | Black Falls School | P1 | Cellular | 10 | 99999990 | 2023-11-02 | Yes |
| TL-2236 | Tonalea Store | P1 | Cellular | 10 | 99999990 | 2024-02-21 | Yes |
| TL-2238 | Bitter Springs | P1 | Satellite | 10 | 99999990 | 2024-10-08 | Yes |
| TL-2239 | Moenkopi | P1 | Cellular | 10 | 99999990 | 2023-09-06 | Yes |
| TL-2240 | Second Mesa | P1 | Satellite | 10 | 99999990 | 2023-11-02 | Yes |
| TL-2391 | Winona Siding RV | P1 | Cellular | 10 | 99999990 | 2026-05-11 | Yes |

## ridgelink\_export\_20260430\_20260602.csv

[Open the file](inputs/ridgelink_export_20260430_20260602.csv) · CSV table, 799 KB

| RidgeLink hourly readings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Account | Cinder Hills Water Operations (CHW-118) |   |   |   |   |   |   |
| Time zone | (UTC-07:00) Mountain Time (US &amp; Canada) |   |   |   |   |   |   |
| Generated | 06/05/2026 16:42 | lweber |   |   |   |   |   |
| Device | Label | Input | Reading time | Total (gal) | Run hours | Tank (ft) | Battery (V) |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 00:00 | 41286430 | 9073.80 | 11.20 | 12.80 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 01:00 | 41286430 | 9073.80 | 11.81 | 12.79 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 02:00 | 41286430 | 9073.80 | 12.39 | 12.72 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 03:00 | 41286430 | 9073.80 | 12.90 | 12.75 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 04:00 | 41290090 | 9074.80 | 13.32 | 12.79 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 05:00 | 41293850 | 9075.80 | 13.62 | 12.77 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 06:00 | 41297550 | 9076.80 | 13.80 | 12.69 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 07:00 | 41301300 | 9077.80 | 13.86 | 12.88 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 08:00 | 41305050 | 9078.80 | 13.81 | 12.98 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 09:00 | 41308720 | 9079.80 | 13.68 | 13.05 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 10:00 | 41312440 | 9080.80 | 13.48 | 13.20 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 11:00 | 41316150 | 9081.80 | 13.24 | 13.18 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 12:00 | 41317680 | 9082.22 | 12.99 | 13.28 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 13:00 | 41321410 | 9083.22 | 12.77 | 13.28 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 14:00 | 41321410 | 9083.22 | 12.57 | 13.24 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 15:00 | 41321410 | 9083.22 | 12.43 | 13.15 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 16:00 | 41321410 | 9083.22 | 12.34 | 13.03 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 17:00 | 41321410 | 9083.22 | 12.30 | 12.84 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 18:00 | 41321410 | 9083.22 | 12.29 | 12.73 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 19:00 | 41321410 | 9083.22 | 12.29 | 12.78 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 20:00 | 41321410 | 9083.22 | 12.29 | 12.74 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 21:00 | 41325120 | 9084.22 | 12.25 | 12.71 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 22:00 | 41325120 | 9084.22 | 12.16 | 12.79 |
| TL-2188 | Kachina Pines | P1 | 04/30/2026 23:00 | 41327640 | 9084.89 | 11.99 | 12.79 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 00:00 | 41329980 | 9085.52 | 11.75 | 12.80 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 01:00 | 41329980 | 9085.52 | 11.41 | 12.81 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 02:00 | 41333700 | 9086.52 | 11.00 | 12.74 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 03:00 | 41333700 | 9086.52 | 10.52 | 12.78 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 04:00 | 41337390 | 9087.52 | 10.01 | 12.74 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 05:00 | 41337390 | 9087.52 | 9.49 | 12.71 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 06:00 | 41341100 | 9088.52 | 9.00 | 12.73 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 07:00 | 41344210 | 9089.35 | 8.57 | 12.83 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 08:00 | 41347890 | 9090.35 | 8.22 | 12.99 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 09:00 | 41347890 | 9090.35 | 8.00 | 13.13 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 10:00 | 41351600 | 9091.35 | 7.90 | 13.17 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 11:00 | 41355290 | 9092.35 | 7.95 | 13.29 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 12:00 | 41356410 | 9092.65 | 8.12 | 13.28 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 13:00 | 41360110 | 9093.65 | 8.42 | 13.18 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 14:00 | 41360110 | 9093.65 | 8.81 | 13.24 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 15:00 | 41360110 | 9093.65 | 9.27 | 13.16 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 16:00 | 41360110 | 9093.65 | 9.77 | 13.03 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 17:00 | 41360110 | 9093.65 | 10.27 | 12.87 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 18:00 | 41363810 | 9094.65 | 10.74 | 12.72 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 19:00 | 41367470 | 9095.65 | 11.15 | 12.79 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 20:00 | 41367470 | 9095.65 | 11.49 | 12.76 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 21:00 | 41367470 | 9095.65 | 11.75 | 12.75 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 22:00 | 41368810 | 9096.01 | 11.93 | 12.75 |
| TL-2188 | Kachina Pines | P1 | 05/01/2026 23:00 | 41372480 | 9097.01 | 12.04 | 12.74 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 00:00 | 41376150 | 9098.01 | 12.09 | 12.76 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 01:00 | 41376150 | 9098.01 | 12.11 | 12.75 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 02:00 | 41379830 | 9099.01 | 12.12 | 12.71 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 03:00 | 41379830 | 9099.01 | 12.14 | 12.70 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 04:00 | 41383560 | 9100.01 | 12.20 | 12.77 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 05:00 | 41387310 | 9101.01 | 12.30 | 12.80 |
| TL-2188 | Kachina Pines | P1 | 05/02/2026 06:00 | 41390980 | 9102.01 | 12.46 | 12.73 |

… (11,426 more rows in the original file)

## roundsbook\_visits\_may2026.csv

[Open the file](inputs/roundsbook_visits_may2026.csv) · CSV table, 17 KB

| Visit | Rev | Status | Captured | Synced (UTC) | Operator | Site | Meter dial | Free Cl2 (mg/L) | Tank gauge (ft) | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| V48214 | 1 | active | 5/1/2026 7:22 AM | 2026-05-01T14:27:26Z | Luis Martinez | Kachina #1 | 41347890 | 0.43 | 8.2 |   |
| V48217 | 1 | active | 5/1/2026 7:33 AM | 2026-05-01T14:35:17Z | Luis Martinez | Kachina #2 | 9699210 | 0.92 | 8.1 |   |
| V48220 | 1 | active | 5/1/2026 7:39 AM | 2026-05-01T14:43:40Z | Floyd Warren | Doney 1 | 87512300 | 0.79 | 9.3 |   |
| V48222 | 1 | active | 5/1/2026 7:49 AM | 2026-05-01T14:52:18Z | Floyd Warren | Doney 2 | 63189700 | 1.14 | 11.2 |   |
| V48226 | 1 | active | 5/1/2026 8:40 AM | 2026-05-01T14:41:34Z | Ebony Moore | Leupp school | 30919130 | 0.93 | 9.8 |   |
| V48227 | 1 | active | 5/1/2026 8:55 AM | 2026-05-01T15:56:43Z | Luis Martinez | Cedar Gap | 48210000 | 0.74 | 13.6 |   |
| V48231 | 1 | active | 5/1/2026 11:24 AM | 2026-05-01T18:02:55Z | Ebony Moore | 2nd Mesa | 14541560 | 0.72 | 13.4 |   |
| V48232 | 1 | active | 5/1/2026 12:13 PM | 2026-05-01T19:17:37Z | Luis Martinez | Cameron TP | 598132 | 1.10 | 9.6 |   |
| V48235 | 1 | active | 5/2/2026 8:32 AM | 2026-05-02T15:34:55Z | Floyd Warren | Winona | 6174290 | 0.69 | 10.9 |   |
| V48237 | 1 | active | 5/2/2026 10:23 AM | 2026-05-02T16:27:32Z | Ebony Moore | Moenkopi | 27852480 | 0.51 | 8.3 |   |
| V48241 | 1 | active | 5/2/2026 10:26 AM | 2026-05-02T17:31:52Z | Luis Martinez | Valle | 18291540 | 0.84 | 9.7 |   |
| V48243 | 1 | active | 5/2/2026 12:05 PM | 2026-05-02T18:08:49Z | Ebony Moore | Tonalea | 12476670 | 0.37 | 10.3 |   |
| V48247 | 1 | active | 5/4/2026 7:09 AM | 2026-05-04T14:14:50Z | Luis Martinez | Kachina #1 | 41488930 | 0.74 | 14.4 |   |
| V48249 | 1 | active | 5/4/2026 7:18 AM | 2026-05-04T14:23:19Z | Luis Martinez | Kachina #2 | 9816240 | 1.07 | 13.3 |   |
| V48250 | 1 | active | 5/4/2026 7:25 AM | 2026-05-04T14:47:22Z | Floyd Warren | Doney 1 | 87795300 | 0.55 | 11.5 |   |
| V48251 | 1 | active | 5/4/2026 7:30 AM | 2026-05-04T14:40:45Z | Floyd Warren | Doney 2 | 63418200 | 0.59 | 9.6 |   |
| V48253 | 1 | active | 5/4/2026 8:53 AM | 2026-05-04T14:58:13Z | Ebony Moore | Leupp school | 31041720 | 0.54 | 12.3 |   |
| V48257 | 1 | active | 5/4/2026 11:25 AM | 2026-05-04T19:48:35Z | Ebony Moore | 2nd Mesa | 14611610 | 0.49 | 10.3 |   |
| V48261 | 1 | active | 5/4/2026 3:14 PM | 2026-05-04T21:16:36Z | Ebony Moore | Cameron TP | 615453 | 0.60 | 13.4 |   |
| V48263 | 1 | active | 5/5/2026 8:45 AM | 2026-05-05T15:47:04Z | Floyd Warren | Winona | 6248780 | 0.70 | 11.3 |   |
| V48265 | 1 | active | 5/5/2026 9:06 AM | 2026-05-05T16:21:28Z | Luis Martinez | Cedar Gap | 48330700 | 0.96 | 12.4 |   |
| V48268 | 1 | active | 5/5/2026 10:10 AM | 2026-05-05T16:11:09Z | Ebony Moore | Moenkopi | 27995240 | 0.58 | 14.2 |   |
| V48272 | 1 | active | 5/5/2026 10:28 AM | 2026-05-05T17:32:40Z | Luis Martinez | Valle | 18353000 | 0.44 | 13.2 |   |
| V48276 | 1 | active | 5/5/2026 12:11 PM | 2026-05-05T18:13:17Z | Ebony Moore | Tonalea | 12569700 | 1.09 | 13.2 |   |
| V48280 | 1 | active | 5/6/2026 7:13 AM | 2026-05-06T14:15:51Z | Luis Martinez | Kachina #1 | 41582130 | 1.13 | 12.6 | gate 4471, pull it shut or it blows open |
| V48282 | 1 | active | 5/6/2026 7:24 AM | 2026-05-06T14:28:40Z | Luis Martinez | Kachina #2 | 9916680 | 0.79 | 11.6 |   |
| V48284 | 1 | active | 5/6/2026 9:03 AM | 2026-05-06T15:04:45Z | Ebony Moore | Leupp school | 31110180 | 1.13 | 13.0 |   |
| V48288 | 1 | active | 5/6/2026 10:03 AM | 2026-05-06T17:55:47Z | Ebony Moore | 2nd Mesa | 14658430 | 0.46 | 9.0 |   |
| V48290 | 1 | active | 5/6/2026 12:04 PM | 2026-05-06T19:06:12Z | Luis Martinez | Cameron TP | 625602 | 0.85 | 12.4 |   |
| V48294 | 1 | active | 5/7/2026 7:34 AM | 2026-05-07T14:35:30Z | Floyd Warren | Doney 1 | 88090000 | 0.41 | 13.0 |   |
| V48295 | 1 | active | 5/7/2026 7:43 AM | 2026-05-07T14:44:28Z | Floyd Warren | Doney 2 | 63640900 | 0.37 | 14.3 |   |
| V48299 | 1 | active | 5/7/2026 8:39 AM | 2026-05-07T15:40:13Z | Floyd Warren | Winona | 6306590 | 1.11 | 11.1 |   |
| V48301 | 1 | active | 5/7/2026 9:09 AM | 2026-05-07T16:13:36Z | Ebony Moore | Moenkopi | 28088950 | 0.95 | 12.6 |   |
| V48302 | 1 | active | 5/7/2026 9:33 AM | 2026-05-07T20:01:13Z | Luis Martinez | Bitter Spgs | 8241780 | 0.65 | 12.6 |   |
| V48303 | 1 | active | 5/7/2026 12:13 PM | 2026-05-07T18:15:05Z | Ebony Moore | Tonalea | 12636390 | 0.82 | 12.1 |   |
| V48307 | 1 | active | 5/7/2026 11:54 AM | 2026-05-07T22:42:06Z | Luis Martinez | Marble Rim | 23154580 | 1.04 | 8.1 |   |
| V48311 | 1 | active | 5/8/2026 7:17 AM | 2026-05-08T14:22:33Z | Luis Martinez | Kachina #1 | 41675340 | 1.13 | 13.8 |   |
| V48312 | 1 | active | 5/8/2026 7:25 AM | 2026-05-08T14:29:46Z | Luis Martinez | Kachina #2 | 10005680 | 0.48 | 12.2 |   |
| V48315 | 1 | active | 5/8/2026 8:50 AM | 2026-05-08T14:54:07Z | Ebony Moore | Leupp school | 31174350 | 0.93 | 10.9 |   |
| V48317 | 1 | active | 5/8/2026 8:42 AM | 2026-05-08T15:43:41Z | Luis Martinez | Cedar Gap | 48430500 | 0.79 | 9.7 |   |
| V48318 | 1 | active | 5/8/2026 11:03 AM | 2026-05-08T17:27:27Z | Ebony Moore | 2nd Mesa | 14705410 | 0.79 | 11.1 |   |
| V48319 | 1 | active | 5/8/2026 2:58 PM | 2026-05-08T21:25:21Z | Ebony Moore | Cameron TP | 637597 | 0.63 | 11.7 |   |
| V48320 | 1 | active | 5/9/2026 7:37 AM | 2026-05-09T14:42:48Z | Floyd Warren | Doney 1 | 88282400 | 0.74 | 12.1 |   |
| V48321 | 1 | active | 5/9/2026 7:48 AM | 2026-05-09T14:49:19Z | Floyd Warren | Doney 2 | 63802500 | 1.08 | 12.6 |   |
| V48322 | 1 | active | 5/9/2026 10:16 AM | 2026-05-09T16:21:46Z | Ebony Moore | Moenkopi | 28184150 | 0.43 | 14.0 |   |
| V48324 | 1 | active | 5/9/2026 10:56 AM | 2026-05-09T18:15:03Z | Luis Martinez | Valle | 18470350 | 0.90 | 12.0 | hangar gate code changed, now 2209# |
| V48328 | 1 | active | 5/9/2026 12:02 PM | 2026-05-09T18:37:36Z | Ebony Moore | Tonalea | 12698530 | 0.48 | 14.2 |   |
| V48330 | 1 | active | 5/11/2026 7:05 AM | 2026-05-11T14:10:25Z | Luis Martinez | Kachina #1 | 41815640 | 1.04 | 10.1 |   |
| V48332 | 1 | active | 5/11/2026 7:12 AM | 2026-05-11T14:14:50Z | Luis Martinez | Kachina #2 | 10134960 | 0.76 | 12.0 |   |
| V48334 | 1 | active | 5/11/2026 9:01 AM | 2026-05-11T15:06:31Z | Ebony Moore | Leupp school | 31290280 | 0.44 | 11.8 | alarm panel 0926 to disarm pump house, 60 sec |
| V48336 | 1 | active | 5/11/2026 9:44 AM | 2026-05-11T16:48:41Z | Floyd Warren | Winona | 6409770 | 0.44 | 9.7 |   |
| V48337 | 1 | active | 5/11/2026 10:03 AM | 2026-05-11T20:11:11Z | Ebony Moore | 2nd Mesa | 14780960 | 0.64 | 10.1 |   |
| V48341 | 1 | active | 5/11/2026 2:59 PM | 2026-05-11T21:03:18Z | Ebony Moore | Cameron TP | 655804 | 0.97 | 11.3 |   |
| V48345 | 1 | active | 5/12/2026 7:10 AM | 2026-05-12T14:15:28Z | Floyd Warren | Doney 1 | 88558400 | 0.89 | 9.9 |   |
| V48346 | 1 | active | 5/12/2026 7:21 AM | 2026-05-12T14:22:51Z | Floyd Warren | Doney 2 | 63962100 | 0.95 | 9.6 |   |
| V48350 | 1 | active | 5/12/2026 8:21 AM | 2026-05-12T15:24:07Z | Floyd Warren | Winona | 6436050 | 0.80 | 12.6 |   |
| V48353 | 1 | active | 5/12/2026 9:26 AM | 2026-05-12T16:28:02Z | Ebony Moore | Moenkopi | 28344850 | 0.80 | 10.1 | booster 2 noisy, told Floyd |
| V48357 | 1 | active | 5/12/2026 10:32 AM | 2026-05-12T17:37:43Z | Luis Martinez | Valle | 18547180 | 0.58 | 10.3 |   |
| V48359 | 1 | active | 5/12/2026 11:54 AM | 2026-05-12T17:57:04Z | Ebony Moore | Tonalea | 12807310 | 1.06 | 8.6 |   |

… (111 more rows in the original file)

## service\_log\_apr27\_jun5.docx

[Open the file](inputs/service_log_apr27_jun5.docx) · Word document, 37 KB

#### Service log, April 27 to June 5, 2026

Typed up from the truck books. Anything routine is in RoundsBook, not here.

| Date    | Site           | Who           | What was done                                                                                                                                                |
|---------|----------------|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4/27    | Doney Flats    | Floyd         | Well 1 check valve chattering. Flushed, quiet again. Watch it.                                                                                               |
| 4/29    | Tonalea        | Ebony         | Replaced hypo feed tubing, spare in truck 2.                                                                                                                 |
| 5/4     | Doney Flats    | Floyd         | Raised low tank callout to 6.5 ft after the weekend scare.                                                                                                   |
| 5/5     | Black Falls    | Ebony         | Low tank mid afternoon, sprinklers left on at ballfield. Tank recovered by evening.                                                                          |
| 5/6     | Cameron        | Luis          | Walked the line with Martha Jenkins. No leaks found. Dial moves when the pump runs and stops when it stops.                                                  |
| 5/7     | Moenkopi       | Floyd         | Pump fail callout 8:48 pm the night before. Tripped overload, reset, ran fine.                                                                               |
| 5/11    | Winona         | Floyd, Lauren | Pulled logger TL-2217 at 9:50, water in the case. Dial 6,409,940. Pump kept running. New logger TL-2391 on at 10:35, set to the dial, 6,411,200.             |
| 5/12    | Cedar Gap      | Luis          | Meter swap. Pump off 9:05. Old meter 4418207 out, final 48,555,200. New meter 23-90551 in, start 40. Same pulse lead, logger blinking. Pump back on at noon. |
| 5/12    | Shop           | Lauren        | TL-2217 dried out. Put 500 pulses through it on the bench in the afternoon, counted every one. Good as a spare.                                              |
| 5/13    | Mormon Lake    | Floyd         | Superchlorinated camp well and line, let stand overnight.                                                                                                    |
| 5/14    | Mormon Lake    | Floyd, Lauren | Logger TL-2217 on at 11:15. Camp dial 3,118,400, where it sat at close-up last October. Started flushing to waste at 1 pm.                                   |
| 5/15    | Mormon Lake    | Floyd         | Flushed again 8 to 2. Clear. Samples in to the lab.                                                                                                          |
| 5/16    | Mormon Lake    | Floyd         | Camp open.                                                                                                                                                   |
| 5/17-18 | Valle          | Luis          | 3 inch main let go at hangar row Sunday evening. Pump ran flat out all night. Isolated about 4:50 am Monday. Tank slow to recover, pump on till 9.           |
| 5/19    | Cedar Gap      | Floyd         | Cedar Gap has read silly since last week. Set the logger to 10 a pulse and put the total on the dial. Looks right now.                                       |
| 5/21    | Bitter Springs | Luis          | Gauge glass cracked, taped. Order one.                                                                                                                       |
| 5/26    | Second Mesa    | Ebony         | Battery dead in the logger. On site 9:50, new battery in and logger back up 10:20. Solar lead was chewed, fixed. Village had a full house all weekend.       |
| 5/28    | Kachina        | Luis          | Space 31 leak on their side of the meter, told the manager.                                                                                                  |
| 6/2     | Cameron        | Floyd         | Looked at scaling in the logger. Did not change it.                                                                                                          |
| 6/4     | Marble Rim     | Luis          | Bleach delivered, 4 cases.                                                                                                                                   |

## site\_meter\_register.xlsx

[Open the file](inputs/site_meter_register.xlsx) · Excel workbook, 9 KB

**Sheet: Sites**

| Site | Name | Location | Regulator | Contract | Serves |
|---|---|---|---|---|---|
| KPM | Kachina Pines Mobile Park | Mountainaire, AZ | ADEQ | CHW-C-004 | MHP, 88 spaces |
| DFW | Doney Flats Domestic Water Assn | Doney Park, AZ | ADEQ | CHW-C-006 | 161 connections |
| VAP | Valle Airpark Owners Assn | Valle, AZ | ADEQ | CHW-C-009 | 42 connections |
| CGR | Cedar Gap Ranch Estates | Parks, AZ | ADEQ | CHW-C-011 | 57 connections |
| WSR | Winona Siding RV Park | Winona, AZ | ADEQ | CHW-C-012 | 64 pads |
| MLC | Mormon Lake Camp | Mormon Lake, AZ | ADEQ | CHW-C-021 | Seasonal, opens mid-May |
| MRL | Marble Rim Lodge | Marble Canyon, AZ (west of the river) | ADEQ | CHW-C-014 | Lodge and cafe |
| LCT | Little Colorado Trading Co | Cameron, AZ | NNEPA | CHW-C-015 | Store, RV, 12 houses |
| BFS | Black Falls Community School | Leupp, AZ | NNEPA | CHW-C-016 | School and staff housing |
| TNS | Tonalea Store &amp; Laundry | Tonalea, AZ | NNEPA | CHW-C-017 | Store, laundry |
| BSS | Bitter Springs Station | Bitter Springs, AZ | NNEPA | CHW-C-018 | Fuel, 9 houses |
| MEC | Moenkopi Enterprise Center | Upper Moenkopi, AZ | USEPA Region 9 | CHW-C-019 | Shops, motel, 20 houses |
| SMA | Second Mesa Artisans Village | Second Mesa, AZ | USEPA Region 9 | CHW-C-020 | Studios, 26 houses |

**Sheet: Meters**

| Point | Meter serial | Size | Dial units | Dial reads in steps of | Pulse output | Installed | Removed | Remarks |
|---|---|---|---|---|---|---|---|---|
| KPM-W1 | 71329 | 2 in | gal | 10 | 1 per dial unit | 2019-05-08 |   |   |
| KPM-W2 | 73237 | 2 in | gal | 10 | 1 per dial unit | 2021-03-30 |   |   |
| DFW-W1 | 74337 | 3 in | gal | 100 | 1 per dial unit | 2017-09-12 |   |   |
| DFW-W2 | 75062 | 3 in | gal | 100 | 1 per dial unit | 2020-06-02 |   |   |
| VAP-W1 | 77148 | 2 in | gal | 10 | 1 per dial unit | 2018-10-24 |   |   |
| CGR-W1 | 4418207 | 2 in | gal | 100 | 1 per dial unit | 2012-06-20 | 2026-05-12 |   |
| CGR-W1 | 23-90551 | 1-1/2 in | gal | 10 | 1 per dial unit | 2026-05-12 |   | From stock |
| WSR-W1 | 79113 | 1-1/2 in | gal | 10 | 1 per dial unit | 2022-04-19 |   |   |
| MLC-W1 | 79535 | 2 in | gal | 100 | 1 per dial unit | 2020-05-06 |   |   |
| MRL-W1 | 79634 | 1-1/2 in | gal | 10 | 1 per dial unit | 2019-07-17 |   |   |
| LCT-W1 | 88-81706 | 2 in | gal | 1 | 1 per dial unit | 2021-08-11 |   | Came with the system |
| BFS-W1 | 83723 | 2 in | gal | 10 | 1 per dial unit | 2018-07-25 |   |   |
| TNS-W1 | 88-85898 | 2 in | gal | 10 | 1 per dial unit | 2022-02-09 |   |   |
| BSS-W1 | 87471 | 1-1/2 in | gal | 10 | 1 per dial unit | 2021-10-05 |   |   |
| MEC-W1 | 89369 | 2 in | gal | 10 | 1 per dial unit | 2019-04-03 |   |   |
| SMA-W1 | 89575 | 1-1/2 in | gal | 10 | 1 per dial unit | 2020-09-15 |   |   |

**Sheet: Pumps**

| Point | Motor (hp) | Delivers (gpm) | Last pump test | Set depth (ft) | How tested |
|---|---|---|---|---|---|
| KPM-W1 | 5 | 62 | 2025-09-22 | 348 | Strap-on ultrasonic |
| KPM-W2 | 5 | 55 | 2025-10-26 | 738 | Strap-on ultrasonic |
| DFW-W1 | 10 | 110 | 2025-09-11 | 1049 | Strap-on ultrasonic |
| DFW-W2 | 7.5 | 95 | 2025-10-08 | 555 | Strap-on ultrasonic |
| VAP-W1 | 5 | 40 | 2025-06-11 | 340 | Strap-on ultrasonic |
| CGR-W1 | 5 | 35 | 2025-10-18 | 1082 | Strap-on ultrasonic |
| WSR-W1 | 3 | 28 | 2025-10-14 | 451 | Strap-on ultrasonic |
| MLC-W1 | 5 | 45 | 2025-06-11 | 240 | Strap-on ultrasonic |
| MRL-W1 | 5 | 30 | 2025-09-11 | 945 | Strap-on ultrasonic |
| LCT-W1 | 7.5 | 48 | 2025-10-05 | 1063 | Strap-on ultrasonic |
| BFS-W1 | 5 | 52 | 2025-10-11 | 350 | Strap-on ultrasonic |
| TNS-W1 | 5 | 38 | 2025-10-08 | 1352 | Strap-on ultrasonic |
| BSS-W1 | 5 | 25 | 2025-09-19 | 700 | Bucket and stopwatch |
| MEC-W1 | 7.5 | 60 | 2025-10-19 | 736 | Strap-on ultrasonic |
| SMA-W1 | 5 | 22 | 2025-10-07 | 1322 | Bucket and stopwatch |
