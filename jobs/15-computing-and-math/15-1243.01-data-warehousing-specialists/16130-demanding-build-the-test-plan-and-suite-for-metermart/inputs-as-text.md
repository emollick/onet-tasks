# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MeterMart\_3.0\_Functional\_Spec\_v1.2.docx

[Open the file](inputs/MeterMart_3.0_Functional_Spec_v1.2.docx) · Word document, 40 KB

Weybosset Utility Advisors, Inc.

**MeterMart version 3.0**

Functional specification

| **Version** | **Date**   | **Author** | **Change**                                                    |
|-------------|------------|------------|---------------------------------------------------------------|
| **0.9**     | 2025-09-22 | O. Willis  | Draft for comment                                             |
| **1.0**     | 2025-10-20 | O. Willis  | Approved by W. Owens                                          |
| **1.1**     | 2025-11-06 | O. Willis  | Moved to QMS layout Rev F                                     |
| **1.2**     | 2025-11-24 | O. Willis  | Site-month table, billing demand and acceptance section added |

#### 1 Purpose and scope

MeterMart is the warehouse behind our monthly and quarterly client reports. Version 2.4 holds daily totals. Version 3.0 holds every interval reading, keeps a history of meter changes, and adds peak and billing demand for meters and sites. It serves 44 sites and 63 meters for seven municipal and school clients.

This document says what the load must do. Decisions marked Approved after the date of this version take precedence over the text here. They are kept in the decision log.

#### 2 Sources

| **File**          | **From**                        | **Content**                                                                                                                                                         |
|-------------------|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **interval.csv**  | Quonset Metering Services (QMS) | Interval readings for the business date, plus any corrections to earlier dates. Layout Rev F.                                                                       |
| **meter.csv**     | SiteBook                        | Every meter as it stands that night, one line each: meter_no, site_id, multiplier, rate_class, interval_min, status (A active, R retired), eff_date, change_reason. |
| **site.csv**      | SiteBook                        | Every site: site_id, site_name, client_code, town, gross_sqft.                                                                                                      |
| **manifest.json** | Nightly collector               | Batch number, sequence, business date, row count of each file and the sum of raw_usage in interval.csv.                                                             |

In meter.csv, eff_date is the date from which the line shown has applied. change_reason is NEW, CHG or CORR. On a CORR line, eff_date is the day the correction was keyed. rate_class is blank until the tariff is known.

#### 3 Batches

| **Rule** | **Requirement**                                                                                                                                                        |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R-01** | A batch is one folder holding the four files for one business date.                                                                                                    |
| **R-02** | The row counts and the raw usage total in the manifest must agree with the files. The total may differ by no more than 0.001. A batch that does not agree is rejected. |
| **R-03** | Every batch is recorded in etl_batch as LOADED or REJECTED, with the reason for a rejection.                                                                           |
| **R-04** | A batch goes in complete or not at all. After a rejected or failed batch, every dimension, fact and month table is as it was before. Only etl_batch shows the attempt. |
| **R-05** | A loaded batch may be run again at any time. Running the same batch twice gives the same warehouse as running it once.                                                 |
| **R-06** | After every batch, the day and month tables hold what a complete rebuild from fact_interval and dim_meter would give.                                                  |

#### 4 Dimensions

| **Rule** | **Requirement**                                                                                                                                                                                            |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R-07** | dim_site is overwritten in place.                                                                                                                                                                          |
| **R-08** | dim_meter holds one row for each version of a meter. The tracked attributes are site, multiplier, rate class, interval length and status.                                                                  |
| **R-09** | valid_from is the first day a version applies. valid_to is the first day it no longer applies, or 9999-12-31 for the version in force. Versions of a meter neither overlap nor leave a gap.                |
| **R-10** | A change to any tracked attribute closes the version in force and opens a new one from eff_date.                                                                                                           |
| **R-11** | If a second change arrives with the same eff_date as the version in force, that version is overwritten. If a change arrives dated earlier than the version in force, it is ignored and dealt with by hand. |
| **R-12** | A meter that is absent from meter.csv is closed on the business date.                                                                                                                                      |
| **R-13** | When a batch older than the latest one loaded is run again, its readings are loaded but its meter and site files are ignored.                                                                              |

#### 5 Interval readings

| **Rule** | **Requirement**                                                                                                                                                   |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R-14** | fact_interval holds one row for each meter, channel and interval. Intervals are identified by their start, in UTC.                                                |
| **R-15** | A reading belongs to the local calendar day (America/New_York) on which its interval starts.                                                                      |
| **R-16** | Where an interval is delivered more than once, the highest version is the one held, in whatever order the versions arrive.                                        |
| **R-17** | A negative raw_usage is not loaded. It goes to rej_interval with reason BAD_VALUE.                                                                                |
| **R-18** | A reading for a meter that is not known on that day goes to rej_interval with reason NO_METER. It is tried again with every later batch until the meter is known. |
| **R-19** | kWh is raw_usage times the multiplier in force on the local day of the reading.                                                                                   |
| **R-20** | kW is kWh times 60 divided by the interval length in minutes.                                                                                                     |
| **R-21** | A reading of quality M carries no usage. Its row is kept, with kWh and kW null. It is never treated as zero.                                                      |
| **R-22** | Channel 1 is energy delivered to the site. Channel 2 is energy received from it. Demand is always delivered demand.                                               |
| **R-23** | When a meter version starts in the past, readings already held from that date on are restated.                                                                    |
| **R-24** | kWh and kW are stored unrounded.                                                                                                                                  |

#### 6 Day and month tables

##### 6.1 fact_meter_day

| **Rule** | **Requirement**                                                                                              |
|----------|--------------------------------------------------------------------------------------------------------------|
| **R-25** | One row for each meter and local day with at least one row in fact_interval.                                 |
| **R-26** | kwh_delivered and kwh_received are the sums for channels 1 and 2. Either is 0 where there is nothing to add. |
| **R-27** | peak_kw is the highest kW in any interval of the day.                                                        |
| **R-28** | interval_count is the number of channel 1 readings of quality A or E.                                        |
| **R-29** | expected_count is 1,440 divided by the interval length in minutes.                                           |
| **R-30** | A meter-day is complete when interval_count is at least expected_count.                                      |

##### 6.2 agg_meter_month

| **Rule** | **Requirement**                                                                                                                                                                                         |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R-31** | kWh are the sums of the days. peak_kw is the highest daily peak.                                                                                                                                        |
| **R-32** | A meter-month is complete when every calendar day of the month is complete. The part-month in which a meter is installed is therefore incomplete, and so is the current month until its last day is in. |
| **R-33** | For a meter on rate class G-32, billing_kw is the greater of the month's peak and 75 percent of the highest peak in the preceding twelve months.                                                        |
| **R-34** | For every other rate class, billing_kw is the month's peak. The rate class is the one in force on the last day of the month.                                                                            |

##### 6.3 agg_site_month

| **Rule** | **Requirement**                                                                                                                              |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **R-35** | kWh are the sums of the site's meters. net_kwh is delivered less received.                                                                   |
| **R-36** | peak_kw is the highest demand of the whole site in any one interval, all meters taken together.                                              |
| **R-37** | A site-month is complete only when every meter active at the site on the last day of the month is complete.                                  |
| **R-38** | Client reports use complete site-months only. An incomplete month prints as "Data incomplete" and is left out of savings and demand charges. |

#### 7 Acceptance

Version 3.0 may go live when all of the following are true.

| **Rule** | **Requirement**                                                                                                                                                                                                                      |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A-1**  | Every rule in sections 3 to 6, as amended by the decision log, has at least one test. Rules that depend on more than one table or more than one batch are tested across the whole load.                                              |
| **A-2**  | Every Severity 1 incident since 1 January 2024 has a named regression test.                                                                                                                                                          |
| **A-3**  | No Severity 1 or Severity 2 defect is open. Severity 1: a wrong figure can reach a client with nothing to show it is wrong. Severity 2: a figure is wrong or missing and the fault is visible to us. Severity 3: inconvenience only. |
| **A-4**  | The full history, January 2024 to December 2025, has been reloaded on TESTWH with the build that will go live, and its totals agreed. Any later change to the load code means the reload is done again.                              |
| **A-5**  | After the history has been agreed, version 2.4 and version 3.0 have run side by side for five consecutive business nights and every difference has been explained.                                                                   |
| **A-6**  | The Release Board has signed.                                                                                                                                                                                                        |

#### 8 Retention and access

Interval readings are kept for seven years. Batch folders are kept for 90 days. Clients have no direct access. Account staff read the month tables through Excel.

## QMS-IF-014\_Rev\_F\_interval\_file\_layout.pdf

[Open the file](inputs/QMS-IF-014_Rev_F_interval_file_layout.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
QMS-IF-014 Rev F
Page 1
Quonset Metering Services, LLC
Interval data delivery: file layout
Document QMS-IF-014, Rev F. In effect from 3 November 2025.
Customer contact: Madison Armstrong, Data Services, m.armstrong@quonsetmetering.com
1. Delivery
One file is delivered each night by 01:00 Eastern for the business date just ended. It holds all readings for that
business date and any corrections to earlier dates that were made during the day. Corrections may reach back
up to 24 months.
Files are comma separated, UTF-8, with one header line. The order of the rows is not guaranteed.
2. Fields
Field
Type
Meaning
meter_no
text, 12
Meter number as registered with QMS
channel
integer
1 energy delivered to the premises, 2 energy received from the premises
interval_end
ISO 8601 date and time
with UTC offset
The moment at which the interval ends, in local prevailing time. The offset
is the one in force at that moment. The last interval of a day is stamped
00:00 on the following date.
interval_min
integer
Length of the interval in minutes: 15, 30 or 60
raw_usage
decimal, 3 places
Register units recorded in the interval. The customer applies the meter
multiplier.
quality
text, 1
See section 4
version
integer
Starts at 1 and goes up by 1 each time the interval is issued again. See
section 5
3. Example
meter_no,channel,interval_end,interval_min,raw_usage,quality,version
W20418,1,2025-11-04T23:45:00-05:00,15,1.204,A,1
W20418,1,2025-11-05T00:00:00-05:00,15,1.187,A,1
W20418,2,2025-11-05T00:00:00-05:00,15,0.000,A,1
All three rows above belong to 4 November. A file carries one row for each channel and each interval that
elapsed at the meter.
4. Quality codes
Code
Name
Meaning
A
Actual
Read from the meter
E
Estimated
Filled in by QMS from the meter's own recent history, where the gap is two hours or less
M
Missing
No valid reading. raw_usage is sent as 0.000 and must not be used

--- page 2 of 2 ---
QMS-IF-014 Rev F
Page 2
5. Corrections
When a reading changes after it has been delivered, the interval is sent again with the next version number. The
higher version replaces the lower. A version, once issued, is never issued again with different content.
Common cases are an estimated reading replaced by an actual one once communications return, and an actual
reading revised after a meter check. Where a check shows that a delivered reading was not valid and no better
value exists, the reading is withdrawn: the interval is sent again at the next version with quality M.
Corrections for several dates may arrive in one file, and a single correction may cover as little as one interval. If
a customer asks for an earlier file to be resent, it is sent as it stood on the day, with the version numbers of that
day.
6. Typical volume
Interval length
Rows for each channel on an ordinary day
15 minutes
96
30 minutes
48
60 minutes
24
7. Earlier revisions
Rev D and Rev F are being delivered side by side to customers who are changing over. Rev D will be withdrawn
after the delivery for business date Saturday 28 February 2026. No Rev D file will be issued after that. Historical
data back to January 2024 is available in Rev F on request.
8. Revision history
Rev
Date
Change
B
March 2019
Received channel added
C
January 2021
Quality code M added. Missing intervals were previously left out of the file
D
June 2022
30 and 60 minute meters. Time stamp is interval_start, local time without offset. No
version number: a later file replaces an earlier one
E
Not issued
Superseded in draft
F
3 November 2025
interval_start replaced by interval_end with UTC offset. Version number added
```

## RE\_Estimated\_readings\_and\_peak\_demand.eml

[Open the file](inputs/RE_Estimated_readings_and_peak_demand.eml) · email, 2 KB

```
From: Frank Gonzalez <f.gonzalez@weybossetutility.com>
To: Wanda Owens <w.owens@weybossetutility.com>, Benjamin Goldberg <b.goldberg@weybossetutility.com>
Cc: Olga Willis <o.willis@weybossetutility.com>, Opal Grant <o.grant@weybossetutility.com>
Date: Thu, 08 Jan 2026 16:27:51 -0500
Subject: RE: Estimated readings and peak demand

Understood. It is a small change and I will have it in before I cut RC1
tomorrow.

Frank


-----Original Message-----
From: Wanda Owens
Sent: Thursday, January 8, 2026 2:05 PM
To: Benjamin Goldberg; Frank Gonzalez
Cc: Olga Willis; Opal Grant
Subject: RE: Estimated readings and peak demand

Benjamin, Frank,

I agree with Benjamin. Please treat the following as approved. Olga will
enter it in the log as D-21 when she is back on Monday.

  D-21  Peak kW is taken from actual (A) readings only. For a site, only
        intervals in which every delivered reading we hold for the site is
        actual may set the peak. Estimated readings continue to count for
        kWh and for completeness, as in D-16.

This replaces the demand part of D-16 and nothing else.

Wanda Owens
Director of Data Operations


-----Original Message-----
From: Benjamin Goldberg
Sent: Wednesday, January 7, 2026 10:38 AM
To: Wanda Owens
Cc: Frank Gonzalez
Subject: Estimated readings and peak demand

Wanda,

Cranston came back to us on the November draft. The peak we show for the
Highway Garage is an estimated reading that QMS filled in after a
communications fault, and it is 60 kW above anything the building has ever
drawn. Cranston pays demand charges and will not accept a guess as its peak.
The utility does not bill demand on an estimate either.

The kWh are fine as they are. They only dispute the kW.

Could we stop estimates from setting the peak in version 3?

Benjamin Goldberg
Client Accounts
```

## WH3\_calendar\_Jan\_Feb\_2026.xlsx

[Open the file](inputs/WH3_calendar_Jan_Feb_2026.xlsx) · Excel workbook, 9 KB

**Sheet: People**

| date | day | Kai Tidwell | Frank Gonzalez | Olga Willis | Opal Grant | Wanda Owens | Latoya Stone |
|---|---|---|---|---|---|---|---|
| 2026-01-12 | Mon | In | In | In | In | In | In |
| 2026-01-13 | Tue | In | In | In | In | In | In |
| 2026-01-14 | Wed | In | In | In | In | In | In |
| 2026-01-15 | Thu | In | In | In | In | In | In |
| 2026-01-16 | Fri | In | In | In | In | In | In |
| 2026-01-19 | Mon | Closed | Closed | Closed | Closed | Closed | Closed |
| 2026-01-20 | Tue | In | Leave | In | In | In | In |
| 2026-01-21 | Wed | In | Leave | In | Leave | In | In |
| 2026-01-22 | Thu | In | Leave | In | In | In | In |
| 2026-01-23 | Fri | In | Leave | In | In | In | In |
| 2026-01-26 | Mon | In | In | In | In | In | In |
| 2026-01-27 | Tue | In | In | In | In | In | Travel |
| 2026-01-28 | Wed | In | In | In | In | In | Travel |
| 2026-01-29 | Thu | In | In | In | In | In | In |
| 2026-01-30 | Fri | In | In | In | In | In | In |
| 2026-02-02 | Mon | In | In | In | In | In | In |
| 2026-02-03 | Tue | In | In | In | In | In | In |
| 2026-02-04 | Wed | In | In | In | In | In | In |
| 2026-02-05 | Thu | In | In | In | In | In | In |
| 2026-02-06 | Fri | In | In | In | In | In | In |
| 2026-02-09 | Mon | In | In | In | In | In | In |
| 2026-02-10 | Tue | In | In | In | In | In | In |
| 2026-02-11 | Wed | In | In | In | In | In | In |
| 2026-02-12 | Thu | In | In | In | In | In | In |
| 2026-02-13 | Fri | In | In | In | In | In | In |
| 2026-02-16 | Mon | Closed | Closed | Closed | Closed | Closed | Closed |
| 2026-02-17 | Tue | In | In | In | In | In | In |
| 2026-02-18 | Wed | In | In | Leave | In | In | In |
| 2026-02-19 | Thu | In | In | Leave | In | In | In |
| 2026-02-20 | Fri | In | In | Leave | In | In | In |
| 2026-02-23 | Mon | In | In | In | In | In | In |
| 2026-02-24 | Tue | In | In | In | In | In | In |
| 2026-02-25 | Wed | In | In | In | In | In | In |
| 2026-02-26 | Thu | In | In | In | In | In | In |
| 2026-02-27 | Fri | In | In | In | In | In | In |

**Sheet: TESTWH**

| free from | free until | note |
|---|---|---|
|   |   | Weeknights, Monday to Thursday: 18:00 to 06:00. Report rehearsals use the server during the working day. |
| 2026-01-16 18:00 | 2026-01-20 06:00 | Holiday weekend |
| 2026-01-23 18:00 | 2026-01-24 07:00 |   |
| 2026-01-24 07:00 | 2026-01-25 19:00 | NOT AVAILABLE. Building power work, server off |
| 2026-01-25 19:00 | 2026-01-26 06:00 |   |
| 2026-01-30 18:00 | 2026-02-01 12:00 | Month-end jobs take the server from Sunday noon |
| 2026-02-06 18:00 | 2026-02-09 06:00 |   |
| 2026-02-13 18:00 | 2026-02-17 06:00 | Holiday weekend |
| 2026-02-20 18:00 | 2026-02-23 06:00 |   |

**Sheet: How long things take**

| item | time | note |
|---|---|---|
| Fixes to the load code | 4 working days | Frank Gonzalez, from the working day after he has the defect list to the end of the day he issues the next build. Nobody else maintains the load code. |
| Full history reload | 78 minutes per month of history | Measured on RC0. No restart point. If it is interrupted it starts again from January 2024. |
| Agreeing history totals | 1 working day | Opal Grant, once the reload has finished |
| Side-by-side run | One business night each | The business nights are Monday to Friday. Both versions load at 02:00 the next morning. TESTWH is kept free for it. |
| Explaining the differences | 1 working day | Opal Grant, the working day after the fifth night |

**Sheet: Fixed dates**

| what | when | note |
|---|---|---|
| Release Board | Thursdays, 10:00 | Latoya Stone, Wanda Owens. Papers by noon on the Tuesday before. |
| Release slot | Mondays, 06:00 | Only on a Monday when the office is open, and only after the Board has signed. |
| Office closed | 2026-01-19 | Martin Luther King Jr. Day |
| Office closed | 2026-02-16 | Presidents' Day |
| Announced go-live, 3.0 | 2026-02-02 | Told to the Board in November |
| First quarter client reports | 2026-04-09 | January to March data. Report job runs 2 April. |

## WH3\_decision\_log.xlsx

[Open the file](inputs/WH3_decision_log.xlsx) · Excel workbook, 7 KB

**Sheet: Decisions**

| no | date | applies to | decision | raised by | status | note |
|---|---|---|---|---|---|---|
| D-01 | 2025-09-08 | Platform | Stay on SQLite for 3.0. One file on the reporting server, read through ODBC. | Willis | Approved |   |
| D-02 | 2025-09-15 | R-14 | Store interval starts in UTC, keep the local date beside them. | Gonzalez | Approved |   |
| D-03 | 2025-09-22 | Scope | adj.csv, the manual adjustment file, is dropped. Corrections come through QMS or SiteBook. | Owens | Approved |   |
| D-04 | 2025-09-29 | Access | Account staff keep read-only access through Excel. No client logins. | Owens | Approved |   |
| D-05 | 2025-10-06 | R-18 | Keep NO\_METER rejects without a time limit. | Gonzalez | Approved |   |
| D-06 | 2025-10-13 | Scope | Meters are not moved between sites in 3.0. A meter that moves gets a new number in SiteBook. | Willis | Approved |   |
| D-07 | 2025-10-20 | R-24 | Report pack rounds to 1 decimal for kW and whole kWh. Warehouse does not round. | Goldberg | Approved |   |
| D-08 | 2025-10-27 | R-38 | Report pack keeps the wording "Data incomplete". | Goldberg | Approved |   |
| D-09 | 2025-11-10 | R-33 | Use twelve preceding months for the G-32 look-back. | Lucas | Superseded | Replaced by D-18 |
| D-10 | 2025-11-13 | R-36 | All meters at one site are read at the same interval length. SiteBook will enforce it. | Willis | Approved |   |
| D-11 | 2025-11-17 | R-25 | Table name fact\_meter\_day, not fact\_daily. | Gonzalez | Approved |   |
| D-12 | 2025-12-01 | R-10, R-23 | A SiteBook change with reason CORR means the value was wrong from the start of the version in force. Overwrite that version, do not open a new one, and restate the readings it covers. Reason CHG is a real change and follows R-10. | Owens | Approved |   |
| D-13 | 2025-12-02 | R-01 | Batch sequence numbers run on without a break at year end. | Gonzalez | Approved |   |
| D-14 | 2025-12-04 | Performance | Add an index on meter and local date. | Gonzalez | Approved |   |
| D-15 | 2025-12-08 | R-12 | A meter absent from meter.csv is left as it is. Only status R retires a meter. R-12 no longer applies. See INC-0108. | Owens | Approved |   |
| D-16 | 2025-12-11 | R-27, R-28 | Treat estimated (E) readings like actual readings for kWh, completeness and demand. | Goldberg | Approved |   |
| D-17 | 2025-12-15 | Reports | Retired meters stay in the month tables for the months in which they were read. | Goldberg | Approved |   |
| D-18 | 2025-12-17 | R-33 | The look-back for G-32 is the eleven months before the billing month, as in the tariff. D. Lucas checked it against four utility bills. | Lucas | Approved | Replaces D-09 |
| D-19 | 2025-12-19 | History | Reload from January 2024. QMS has reissued all 24 months in Rev F. | Owens | Approved |   |
| D-20 | 2025-12-22 | Performance | Nightly run may take up to 45 minutes. | Willis | Approved |   |

## metermart\_incidents\_2024\_2025.csv

[Open the file](inputs/metermart_incidents_2024_2025.csv) · CSV table, 3 KB

| incident | date | severity | area | what\_happened | cause | action |
|---|---|---|---|---|---|---|
| INC-0088 | 2024-01-16 | 3 | Report pack | Pawtucket PDF printed last year's degree days | Wrong lookup tab | Tab corrected |
| INC-0093 | 2024-02-21 | 1 | Load | QMS sent the 19 Feb file twice and every meter counted double. Two savings reports went out | No check for a repeated file | Same file now loads once |
| INC-0096 | 2024-03-05 | 4 | Load | Job finished 40 minutes late | Server patching | None needed |
| INC-0101 | 2024-04-18 | 3 | SiteBook extract | Rate class blank on 6 new meters | Tariff not yet assigned when meter was set up | Account team fills in when the utility confirms |
| INC-0104 | 2024-05-09 | 2 | Load | Text in the raw column stopped the load | QMS export fault | File resent |
| INC-0108 | 2024-06-13 | 1 | SiteBook extract | Extract was cut short and 38 meters were closed overnight. Report figures for four clients went to zero | Absent meters treated as removed | Meters reopened by hand. See D-15 for v3.0 |
| INC-0113 | 2024-07-30 | 3 | Report pack | kW printed to four decimals | Format | Fixed in template |
| INC-0117 | 2024-08-22 | 4 | Load | Log file filled the disk | No rotation | Rotation set to 30 days |
| INC-0121 | 2024-10-08 | 2 | Load | Multiplier on one Warwick meter keyed as 120 for 12 | Keying error in SiteBook | Corrected in SiteBook and month reloaded by hand |
| INC-0126 | 2024-11-19 | 3 | Report pack | Site names cut at 30 characters | Column width | Widened |
| INC-0130 | 2024-12-12 | 2 | Load | Load stopped on a blank multiplier | New meter saved half complete | SiteBook field made mandatory |
| INC-0134 | 2025-01-07 | 1 | Load | An older QMS file, resent on request, replaced readings that had since been corrected. Cranston December report reissued | Last file in wins | Operator checks dates before loading. Version number asked for from QMS |
| INC-0139 | 2025-01-28 | 1 | Load | Comms outage at two schools stored as zero use. Savings report overstated by 11,400 kWh | Missing readings loaded as zero | Report withdrawn. Rule changed for v3.0 |
| INC-0144 | 2025-02-25 | 3 | Report pack | Two sites in the wrong town | SiteBook data entry | Corrected |
| INC-0147 | 2025-03-10 | 4 | Load | 57 meters showed 92 readings for Sunday 9 March and were flagged short | QMS short file | Flags cleared by hand. No follow-up with QMS |
| INC-0152 | 2025-04-23 | 3 | Report pack | Chart axis started at 50 kW | Template | Fixed |
| INC-0155 | 2025-05-14 | 2 | Load | Night run missed, power cut at 01:50 | No UPS on server | UPS fitted 2 June |
| INC-0163 | 2025-07-17 | 1 | Load | Demand for hourly meters reported at four times the true figure. Three clients billed on it | kW worked out as kWh times 4 for every meter | Interval length now read from the file. RG-07 added |
| INC-0168 | 2025-08-26 | 4 | Access | Password reset for E. Providence read-only user | n/a | Done |
| INC-0171 | 2025-09-16 | 3 | Load | Daily totals table locked by an open Excel query | Long-running query | Query timeout set |
| INC-0176 | 2025-10-21 | 2 | Load | Report run before load had finished | No ready flag | Report job moved to 04:30 |
| INC-0180 | 2025-11-20 | 3 | SiteBook extract | Square footage with a comma loaded as text | Format | Extract fixed |
| INC-0184 | 2025-12-15 | 4 | Report pack | Logo missing on page 2 | Template | Fixed |

## sample\_batches.zip

[Open the file](inputs/sample_batches.zip) · ZIP archive, 104 KB

```
sample_batches/batch_20251202/interval.csv  (324,863 bytes)
sample_batches/batch_20251202/manifest.json  (308 bytes)
sample_batches/batch_20251202/meter.csv  (2,684 bytes)
sample_batches/batch_20251202/site.csv  (2,452 bytes)
sample_batches/batch_20251203/interval.csv  (324,863 bytes)
sample_batches/batch_20251203/manifest.json  (308 bytes)
sample_batches/batch_20251203/meter.csv  (2,684 bytes)
sample_batches/batch_20251203/site.csv  (2,452 bytes)
sample_batches/batch_20251204/interval.csv  (325,164 bytes)
sample_batches/batch_20251204/manifest.json  (308 bytes)
sample_batches/batch_20251204/meter.csv  (2,727 bytes)
sample_batches/batch_20251204/site.csv  (2,452 bytes)
```

## v24\_regression\_pack.xlsx

[Open the file](inputs/v24_regression_pack.xlsx) · Excel workbook, 13 KB

**Sheet: Notes**

- MeterMart v2.4 regression pack
- Kept by: Opal Grant
- Last run: 2025-10-14, all 15 as expected, against v2.4.3
- How it is laid out
- Cases: one line per case. Meters and Reads say what to feed in, Expected says what comes out.
- Meters: "file no" is the night on which that meter extract is delivered.
- Reads: runs of equal readings. "from" and "to" are the time stamps on the first and last record of the run as they stand in the QMS file (layout Rev D). "raw" is register units per interval, before the multiplier.
- Where a case has two files, load file 1 first and then file 2.
- kWh and kW are unrounded. "complete" is the short-day flag on the daily table.
- Change history
- 2024-03-11  RG-12 added after INC-0093
- 2024-06-28  RG-14 rerun for leap year, OK
- 2025-02-06  RG-04 text tidied, expected values unchanged
- 2025-07-22  RG-07 added after INC-0163

**Sheet: Cases**

| case | title | what it checks | files | v2.4 result 2025-10-14 |
|---|---|---|---|---|
| RG-01 | Flat load, one day | Daily kWh, demand, interval count | 1 | As expected |
| RG-02 | Evening step | Demand picked from a late interval | 1 | As expected |
| RG-03 | First interval after midnight | Usage lands on the right day | 1 | As expected |
| RG-04 | One hour missing | Day with missing reads | 1 | As expected |
| RG-05 | Estimated spike | Estimated reads are used | 1 | As expected |
| RG-06 | Two meters, different peak times | Site demand | 1 | As expected |
| RG-07 | Hourly meter | Demand for a 60 minute meter | 1 | As expected |
| RG-08 | Multiplier changed mid-month | Month total after a CT change on 16 May | 2 | As expected |
| RG-09 | Correction after month end | April total after a replacement file in May | 2 | As expected |
| RG-10 | Solar site | Net of delivered and received | 1 | As expected |
| RG-11 | Meter not on file | Reads are set aside | 1 | As expected |
| RG-12 | Same file twice | No double count | 2 | As expected |
| RG-13 | Manual adjustment file | adj.csv line of +500 kWh is added to the month | 1 | As expected |
| RG-14 | Leap-year February | Month complete at 29 days | 1 | As expected |
| RG-15 | G-32 billing demand | Ratchet from last year's peak | 2 | As expected |

**Sheet: Meters**

| case | file no | meter no | site | multiplier | rate class | interval min | in force from |
|---|---|---|---|---|---|---|---|
| RG-01 | 1 | W90001 | S9001 | 40 | G-02 | 15 | 2024-01-01 |
| RG-02 | 1 | W90002 | S9002 | 40 | G-02 | 15 | 2024-01-01 |
| RG-03 | 1 | W90003 | S9003 | 20 | C-06 | 15 | 2024-01-01 |
| RG-04 | 1 | W90004 | S9004 | 40 | G-02 | 15 | 2024-01-01 |
| RG-05 | 1 | W90005 | S9005 | 40 | G-02 | 15 | 2024-01-01 |
| RG-06 | 1 | W90061 | S9006 | 40 | G-02 | 15 | 2024-01-01 |
| RG-06 | 1 | W90062 | S9006 | 20 | G-02 | 15 | 2024-01-01 |
| RG-07 | 1 | W90007 | S9007 | 60 | G-02 | 60 | 2024-01-01 |
| RG-08 | 1 | W90008 | S9008 | 40 | G-02 | 15 | 2024-01-01 |
| RG-08 | 2 | W90008 | S9008 | 80 | G-02 | 15 | 2025-05-16 |
| RG-09 | 1 | W90009 | S9009 | 40 | G-02 | 15 | 2024-01-01 |
| RG-09 | 2 | W90009 | S9009 | 40 | G-02 | 15 | 2024-01-01 |
| RG-10 | 1 | W90010 | S9010 | 40 | G-02 | 15 | 2024-01-01 |
| RG-11 | 1 | W90011 | S9011 | 40 | G-02 | 15 | 2024-01-01 |
| RG-12 | 1 | W90012 | S9012 | 40 | G-02 | 15 | 2024-01-01 |
| RG-12 | 2 | W90012 | S9012 | 40 | G-02 | 15 | 2024-01-01 |
| RG-13 | 1 | W90013 | S9013 | 40 | G-02 | 15 | 2024-01-01 |
| RG-14 | 1 | W90014 | S9014 | 10 | C-06 | 15 | 2023-01-01 |
| RG-15 | 1 | W90015 | S9015 | 40 | G-32 | 15 | 2024-01-01 |
| RG-15 | 2 | W90015 | S9015 | 40 | G-32 | 15 | 2024-01-01 |

**Sheet: Reads**

| case | file no | meter no | channel | read date | from | to | raw | quality |
|---|---|---|---|---|---|---|---|---|
| RG-01 | 1 | W90001 | 1 | 2025-03-12 | 00:00 | 23:45 | 2.5 | A |
| RG-02 | 1 | W90002 | 1 | 2025-03-12 | 00:00 | 17:45 | 1 | A |
| RG-02 | 1 | W90002 | 1 | 2025-03-12 | 18:00 | 18:45 | 4.25 | A |
| RG-02 | 1 | W90002 | 1 | 2025-03-12 | 19:00 | 23:45 | 1 | A |
| RG-03 | 1 | W90003 | 1 | 2025-04-09 | 00:00 | 00:00 | 6 | A |
| RG-03 | 1 | W90003 | 1 | 2025-04-09 | 00:15 | 23:45 | 0 | A |
| RG-04 | 1 | W90004 | 1 | 2025-04-15 | 00:00 | 09:45 | 2 | A |
| RG-04 | 1 | W90004 | 1 | 2025-04-15 | 10:00 | 10:45 | 0 | M |
| RG-04 | 1 | W90004 | 1 | 2025-04-15 | 11:00 | 23:45 | 2 | A |
| RG-05 | 1 | W90005 | 1 | 2025-04-16 | 00:00 | 12:45 | 2 | A |
| RG-05 | 1 | W90005 | 1 | 2025-04-16 | 13:00 | 13:00 | 5 | E |
| RG-05 | 1 | W90005 | 1 | 2025-04-16 | 13:15 | 23:45 | 2 | A |
| RG-06 | 1 | W90061 | 1 | 2025-05-06 | 00:00 | 08:45 | 1 | A |
| RG-06 | 1 | W90061 | 1 | 2025-05-06 | 09:00 | 09:00 | 3 | A |
| RG-06 | 1 | W90061 | 1 | 2025-05-06 | 09:15 | 23:45 | 1 | A |
| RG-06 | 1 | W90062 | 1 | 2025-05-06 | 00:00 | 15:45 | 2 | A |
| RG-06 | 1 | W90062 | 1 | 2025-05-06 | 16:00 | 16:00 | 7 | A |
| RG-06 | 1 | W90062 | 1 | 2025-05-06 | 16:15 | 23:45 | 2 | A |
| RG-07 | 1 | W90007 | 1 | 2025-05-07 | 00:00 | 13:00 | 1 | A |
| RG-07 | 1 | W90007 | 1 | 2025-05-07 | 14:00 | 14:00 | 3 | A |
| RG-07 | 1 | W90007 | 1 | 2025-05-07 | 15:00 | 23:00 | 1 | A |
| RG-08 | 1 | W90008 | 1 | 2025-05-15 | 00:00 | 23:45 | 1 | A |
| RG-08 | 2 | W90008 | 1 | 2025-05-16 | 00:00 | 23:45 | 1 | A |
| RG-09 | 1 | W90009 | 1 | 2025-04-30 | 00:00 | 23:45 | 1 | A |
| RG-09 | 2 | W90009 | 1 | 2025-04-30 | 12:00 | 12:45 | 3 | A |
| RG-10 | 1 | W90010 | 1 | 2025-06-10 | 00:00 | 23:45 | 1 | A |
| RG-10 | 1 | W90010 | 2 | 2025-06-10 | 11:00 | 13:45 | 2 | A |
| RG-11 | 1 | W99999 | 1 | 2025-06-11 | 00:00 | 23:45 | 1 | A |
| RG-12 | 1 | W90012 | 1 | 2025-06-12 | 00:00 | 23:45 | 1 | A |
| RG-12 | 2 | W90012 | 1 | 2025-06-12 | 00:00 | 23:45 | 1 | A |
| RG-13 | 1 | W90013 | 1 | 2025-06-13 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-01 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-02 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-03 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-04 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-05 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-06 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-07 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-08 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-09 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-10 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-11 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-12 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-13 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-14 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-15 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-16 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-17 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-18 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-19 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-20 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-21 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-22 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-23 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-24 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-25 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-26 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-27 | 00:00 | 23:45 | 1 | A |
| RG-14 | 1 | W90014 | 1 | 2024-02-28 | 00:00 | 23:45 | 1 | A |

… (3 more rows in the original file)

**Sheet: Expected**

| case | table | key | measure | v2.4 expected |
|---|---|---|---|---|
| RG-01 | day | W90001 2025-03-12 | kWh delivered | 9600 |
| RG-01 | day | W90001 2025-03-12 | peak kW | 400 |
| RG-01 | day | W90001 2025-03-12 | interval count | 96 |
| RG-01 | day | W90001 2025-03-12 | complete | Y |
| RG-02 | day | W90002 2025-03-12 | kWh delivered | 4360 |
| RG-02 | day | W90002 2025-03-12 | peak kW | 680 |
| RG-03 | day | W90003 2025-04-09 | kWh delivered | 120 |
| RG-03 | day | W90003 2025-04-09 | peak kW | 480 |
| RG-03 | day | W90003 2025-04-08 | row present | N |
| RG-04 | day | W90004 2025-04-15 | kWh delivered | 7360 |
| RG-04 | day | W90004 2025-04-15 | interval count | 96 |
| RG-04 | day | W90004 2025-04-15 | complete | Y |
| RG-05 | day | W90005 2025-04-16 | kWh delivered | 7800 |
| RG-05 | day | W90005 2025-04-16 | peak kW | 800 |
| RG-05 | day | W90005 2025-04-16 | interval count | 96 |
| RG-05 | day | W90005 2025-04-16 | complete | Y |
| RG-06 | day | W90061 2025-05-06 | peak kW | 480 |
| RG-06 | day | W90062 2025-05-06 | peak kW | 560 |
| RG-06 | site month | S9006 2025-05 | peak kW | 1040 |
| RG-07 | day | W90007 2025-05-07 | kWh delivered | 1560 |
| RG-07 | day | W90007 2025-05-07 | peak kW | 180 |
| RG-07 | day | W90007 2025-05-07 | interval count | 24 |
| RG-07 | day | W90007 2025-05-07 | complete | Y |
| RG-08 | meter month | W90008 2025-05 | kWh delivered | 15360 |
| RG-09 | meter month | W90009 2025-04 | kWh delivered | 4160 |
| RG-09 | meter month | W90009 2025-04 | peak kW | 480 |
| RG-10 | site month | S9010 2025-06 | net kWh | 2880 |
| RG-11 | rejects | W99999 | rows | 96 |
| RG-11 | interval | W99999 | rows | 0 |
| RG-12 | interval | W90012 | rows | 96 |
| RG-12 | day | W90012 2025-06-12 | kWh delivered | 3840 |
| RG-13 | meter month | W90013 2025-06 | kWh delivered | 4340 |
| RG-14 | meter month | W90014 2024-02 | kWh delivered | 27840 |
| RG-14 | meter month | W90014 2024-02 | complete | Y |
| RG-15 | meter month | W90015 2025-05 | peak kW | 160 |
| RG-15 | meter month | W90015 2025-05 | billing kW | 300 |

## wh3\_rc1.zip

[Open the file](inputs/wh3_rc1.zip) · ZIP archive, 9 KB

```
wh3_rc1/RELEASE_NOTES.txt  (1,525 bytes)
wh3_rc1/config.json  (273 bytes)
wh3_rc1/run_load.py  (5,621 bytes)
wh3_rc1/sql/00_schema.sql  (4,009 bytes)
wh3_rc1/sql/10_dim_site.sql  (463 bytes)
wh3_rc1/sql/20_dim_meter.sql  (2,228 bytes)
wh3_rc1/sql/30_fact_interval.sql  (3,812 bytes)
wh3_rc1/sql/40_fact_meter_day.sql  (1,600 bytes)
wh3_rc1/sql/50_agg_month.sql  (4,286 bytes)
```
