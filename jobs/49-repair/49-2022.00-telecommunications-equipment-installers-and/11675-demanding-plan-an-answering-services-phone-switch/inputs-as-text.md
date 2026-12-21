# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CallBridge\_R8.1\_Upgrade\_Guide.pdf

[Open the file](inputs/CallBridge_R8.1_Upgrade_Guide.pdf) · PDF, 16 KB

```
--- page 1 of 6 ---
TS-300-8.1-IG issue 2   CallBridge 300 Release 8.1 Installation and Upgrade Guide
Page 1
CallBridge 300
Release 8.1
Installation and Upgrade Guide
Tolland Systems document TS-300-8.1-IG, issue 2, August 2026
For systems on Release 6.2 and later, single node and paired.
Chapter
Page subject
1
What Release 8.1 brings
2
Before you start
3
Choosing a method
4
Upgrading a node, with times
5
Desk sets and Operator Desk
6
TimeRoute 3
7
Emergency table
8
Going back
9
Known issues
A
TimeRoute 3 import files

--- page 2 of 6 ---
TS-300-8.1-IG issue 2   CallBridge 300 Release 8.1 Installation and Upgrade Guide
Page 2
1 What Release 8.1 brings
•
TimeRoute 3, a new time and date routing engine with named schedules, a time zone on each schedule,
calendars, and dated routes.
•
A Route Check tool that tells you where a call would go at any date and time.
•
Encrypted signaling to desk sets on current standards. Release 8.1 accepts TLS 1.2 and above only.
•
A new Emergency table (chapter 7).
•
Operator Desk 8 for operator PCs.
•
A new message store format, faster to search.
Accounts, operator desks, announcements, mailboxes, messages and operator logins are carried over.
TimeRoute 2 lines and holiday tables are not. They are removed when the node goes to Release 7.4.
TimeRoute 3 starts empty and is filled by import (appendix A) or by hand.
2 Before you start
2.1 Release path
From
Go to
Note
6.2.0 to 6.2.5
6.2.6
Needed before 7.4
6.2.6
7.4
Message store conversion, stage 1
7.4
8.1
Message store conversion, stage 2
Steps cannot be skipped. A node does not have to take calls on 7.4; carry straight on to 8.1.
2.2 Disk space
Before the 7.4 step, /data on the node must have free space of at least 2.5 times the size of the message store.
The installer checks and stops if there is less. The space is given back at the end of the 8.1 step.
2.3 License
Release 8.1 needs a new license certificate. A certificate names the Host ID of each node it covers. Release 6.2
licenses are not read. On a node whose Host ID is not on the certificate, Release 8.1 starts in unlicensed mode:
four simultaneous calls, no operator desks, no TimeRoute. Tolland reissues certificates for changed hardware at
no charge through your dealer.
2.4 Backup
Take a full backup and a configuration backup of each node before you start. Copy both off the node. A Release
6.2 backup can be restored only to a node running Release 6.2.
3 Choosing a method
3.1 In place
Stop call service. Upgrade the active node through chapter 4, load TimeRoute 3, return it to service, then
upgrade the other node and rejoin the pair. The system takes no calls from the time the active node is stopped
until it is back in service. There is one set of steps to follow and one night of work.

--- page 3 of 6 ---
TS-300-8.1-IG issue 2   CallBridge 300 Release 8.1 Installation and Upgrade Guide
Page 3
3.2 Split the pair
Drop the standby node from the pair and upgrade it while the active node goes on taking calls. Load and check
TimeRoute 3 on the upgraded node. Then swing the trunks, desk sets and operators to it. Upgrade the other
node afterwards and rejoin.
•
From the time the pair is split until it is rejoined, there is no standby.
•
Messages taken on the old node after the split are brought over with Export Messages Since and Import
Messages (about 10 minutes together). Do this after the last call on the old node and before operators log in
to the new one.
•
Allow 15 minutes for the swing. Calls in progress are dropped. New calls are not answered until the trunks
have registered and the first operators are logged in.
•
Leave the other node on its old release until the upgraded node has carried at least one full business day,
with a morning opening and an evening closing.
While nodes are on different releases they do not copy to each other. Configuration changes made on one are
not made on the other.
4 Upgrading a node, with times
Times are for one node on reference hardware.
Step
Work
Minutes
1
Drop the node from the pair
3
2a
Install 6.2.6 package
20
2b
Restart
10
3a
Install 7.4 package
30
3b
Message store conversion, stage 1
5 per GB of message store
3c
Restart
10
4a
Install 8.1 package
35
4b
Message store conversion, stage 2
3 per GB of message store
4c
Restart and service checks
15
5
Rejoin the pair and catch up (both nodes must be on 8.1)
40, more for a large store
Stage 1 and stage 2 cannot be paused. If either is interrupted, restore the node from its Release 6.2 backup and
begin again. A restore takes about as long as stage 1.
On rejoin the node that has been in service is the source. TimeRoute 3, the Emergency table and all other
settings are copied from it.

--- page 4 of 6 ---
TS-300-8.1-IG issue 2   CallBridge 300 Release 8.1 Installation and Upgrade Guide
Page 4
5 Desk sets and Operator Desk
Firmware 6.3 is the current desk set release and is recommended for use with Release 8.1.
Firmware
Runs on
Signaling security
Can be installed over
4.0 to 4.5
D110, D230, D250
TLS 1.0
-
4.6 to 4.9
D110, D230, D250
TLS 1.0
4.0 and later
5.8
D230, D250
TLS 1.0, 1.1 and 1.2
4.6 and later
6.3
D230, D250
TLS 1.2
5.8 and later
Release 6.2 offers desk sets TLS 1.0 and 1.1. Release 7.4 and 8.1 offer TLS 1.2. A set with no version in
common with the node does not register and shows "No service". 4.9 is the last firmware for the D110.
Unencrypted signaling to desk sets is not available in Release 8.1.
Loading firmware takes about 12 minutes a set for each release installed. The set is out of use while it loads.
Images are served from the active node.
Desk sets look for the pair at a shared address. The address follows the active node. Sets register within about
five minutes of a swing; a set that does not can be power cycled.
Operator Desk 8 is needed for Release 8.1. Operator Desk 6 cannot log in to it, and Operator Desk 8 cannot log
in to Release 6.2. The two can be installed on the same PC side by side. Installation takes about 10 minutes a
PC.
6 TimeRoute 3
6.1 The three parts
•
A schedule is a named set of weekly periods with a time zone. Any number of accounts can use the same
schedule.
•
A calendar is a named list of dates or date ranges.
•
A route belongs to one account. It names a schedule, may name a calendar, may have first and last dates,
and gives a destination.
6.2 How a call is decided
The routes for the account are read in ORDER, lowest first. The first route whose conditions are all met is
used and reading stops. A route's conditions are met when the moment of the call is inside its schedule, its date
is on the calendar if one is named, and its date is inside VALID_FROM and VALID_TO where those are given.
If no route is met the call gets system treatment: announcement 04, then hang up.
6.3 Periods
A schedule is on when any one of its periods is on. Date, day of the week, week and time are all taken at the
moment of the call, in the time zone of the schedule. The same date is used for the calendar and the valid dates
on the route.
•
A period is on from the start of START up to, and not including, STOP. 24:00 may be used as STOP.
•
STOP may be earlier than START. The period is then on from 00:00 to STOP and from START to 24:00 on
each of its DAYS.
•
WEEK limits a period to ODD or EVEN weeks. Weeks are numbered by ISO 8601. Leave it blank for every
week.

--- page 5 of 6 ---
TS-300-8.1-IG issue 2   CallBridge 300 Release 8.1 Installation and Upgrade Guide
Page 5
•
Time zones are IANA names, for example America/Chicago. Daylight saving time is followed where the zone
has it.
The built-in schedule ALWAYS is on at every moment, in the zone of the system. It does not count against the
license.
There is no equivalent of the Release 6 cycle box. Use WEEK, calendars or dated routes.
6.4 Limits
Item
Limit
Schedules
The number on your license certificate
Periods in one schedule
12
Routes for one account
24
Calendars; dates in a calendar
No limit
6.5 Route Check
Tools, Route Check. Enter an account, a date and a time (system zone) and it shows the route used and the
destination. Batch Check reads a CSV of ACCOUNT, DATE, TIME and writes the answers beside each. It works
on a node that is out of service. It shows the decision only. It does not place the call.
7 Emergency table
Emergency numbers have their own table in Release 8.1 (System, Numbering, Emergency). Each entry has:
Field
Meaning
PATTERN
Digits exactly as dialed on the set, with any access digit
TRUNK GROUP
Where the call is sent
CALLBACK
Caller ID sent with the call
LOCATION
Location text sent with the call. Can be set for the system, for a range of sets or for one set
NOTIFY
Sets that ring and show the caller's extension and location when the entry is used; email can be
added
Emergency entries in the Release 6.2 house dial plan are carried over as they stand. Entries can be added or
changed at any time without a restart.
8 Going back
While the other node of a split pair is still on Release 6.2, service can be swung back to it. Allow 15 minutes.
Desk sets and operators must have firmware and Operator Desk versions that Release 6.2 accepts. Messages
taken on Release 8.1 cannot be imported to 6.2. Print them or save them with Reports, Messages Since before
you swing back.
Once both nodes have been converted the only way back is to restore the Release 6.2 software and backup to a
node. Allow five hours or more. Everything since the backup is lost.

--- page 6 of 6 ---
TS-300-8.1-IG issue 2   CallBridge 300 Release 8.1 Installation and Upgrade Guide
Page 6
9 Known issues in 8.1
Number
Issue
KI-2207
Music on hold returns to the factory file after the 8.1 step. Load your own again.
KI-2219
The wallboard shows yesterday's total until the first midnight after upgrade.
KI-2231
The "from" address on message emails to clients returns to noreply@callbridge.local after the 8.1 step. Mail is
refused by many receiving systems until it is set again in System, Email.
KI-2238
Caller names longer than 24 characters are cut on D230 sets.
KI-2245
The nightly backup is switched off by the 8.1 step. Switch it on again in System, Backup.
KI-2252
Importing any TimeRoute 3 file replaces everything of that kind. Keep the master files.
KI-2260
Time zone lists on some Windows PCs show old names. The import file accepts IANA names only.
Appendix A TimeRoute 3 import files
Three plain CSV files with the header rows shown, imported in this order: schedules.csv, calendars.csv,
routes.csv. Dates are YYYY-MM-DD, times HH:MM on the 24-hour clock. If any row in a file is refused the whole
file is refused, and so is a schedules file with more schedules than the license allows.
schedules.csv
SCHEDULE,TZ,DAYS,START,STOP,WEEK
SHOP,America/Denver,MO TU WE TH FR,09:00,17:30,
SHOP,America/Denver,SA,10:00,14:00,
ALTERNATE-WED,America/Denver,WE,13:00,17:00,ODD
One row for each period. Rows with the same SCHEDULE name make up one schedule and must have the
same TZ. Names are up to 24 letters, digits and hyphens. DAYS uses MO TU WE TH FR SA SU with spaces
between.
calendars.csv
CALENDAR,FROM,TO,LABEL
STOCKTAKE,2026-09-21,2026-09-23,Annual count
STOCKTAKE,2027-03-15,2027-03-15,Spring count
One row for each date or range. FROM and TO are both included.
routes.csv
ACCOUNT,ORDER,SCHEDULE,CALENDAR,VALID_FROM,VALID_TO,DESTINATION
9001,10,ALWAYS,STOCKTAKE,,,ANN:31
9001,20,SHOP,,,,OFFICE
9001,30,ALWAYS,,,,QUEUE:55
SCHEDULE and DESTINATION must be filled in. The other condition columns may be blank. VALID_FROM and
VALID_TO are both included.
Destination
Goes to
Release 6 code
OFFICE
Client's office number on the account record
OFC
QUEUE:nn
Operator desk
Qnn
PATCH:+1nnnnnnnnnn
Outside number
P and ten digits
MBX:nnnn
Mailbox
Mnnnn
ANN:nn
Announcement, then hang up
Ann
```

## Client\_Accounts.xlsx

[Open the file](inputs/Client_Accounts.xlsx) · Excel workbook, 13 KB

**Sheet: Accounts**

| Client accounts - North Branch Message Exchange - printed 11/6/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Acct | Client | Type | City | State | Office hours (client's own clock) | After-hours desk | Holiday group | Published number | Status | Hours last confirmed | Notes |
| 2101 | Ashland Women's Health | Medical | Chicago | IL | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 872-555-0100 | Active | 2026-03-15 | Two on-call cells, a week each. Practice manager Stephanie Rogers |
| 2104 | Lakeview Pediatric Associates | Medical | Chicago | IL | Mon-Fri 8am-5pm; Sat 9am-12pm | Medical night desk | HOL1 | 872-555-0101 | Active | 2025-12-17 |   |
| 2107 | Ravenswood Internal Medicine | Medical | Chicago | IL | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 872-555-0102 | Active | 2026-04-21 | Two on-call cells, a week each |
| 2110 | Northwest Orthopaedic Group | Medical | Niles | IL | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 872-555-0103 | Active | 2025-10-25 | Three surgeons share call, a week each |
| 2113 | Pilsen Family Health | Medical | Chicago | IL | Mon-Fri 9am-6pm | Medical night desk | HOL2 | 872-555-0104 | Active | 2025-11-07 |   |
| 2116 | Edgewater Cardiology | Medical | Chicago | IL | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 872-555-0105 | Active | 2026-07-02 |   |
| 2118 | Humboldt Park Primary Care | Medical | Chicago | IL | Mon-Thu 8am-5pm; Fri 8am-12pm | Medical night desk | HOL1 | 872-555-0106 | Active | 2025-11-18 |   |
| 2121 | Beverly Eye Associates | Medical | Chicago | IL | Mon-Fri 8:30am-5pm | Medical night desk | HOL1 | 872-555-0107 | Active | 2026-04-06 |   |
| 2124 | Hyde Park Dermatology | Medical | Chicago | IL | Tue/Wed/Fri 9am-5pm; Thu 11am-7pm | Medical night desk | HOL1 | 872-555-0108 | Active | 2026-07-26 |   |
| 2127 | Jefferson Park Podiatry | Medical | Chicago | IL | Mon-Fri 9am-5pm | Medical night desk | HOL1 | 872-555-0109 | Active | 2025-10-30 |   |
| 2130 | Oak Lawn Gastroenterology | Medical | Oak Lawn | IL | Mon-Fri 8am-4:30pm | Medical night desk | HOL1 | 872-555-0110 | Active | 2026-06-17 |   |
| 2133 | Evanston Allergy &amp; Asthma | Medical | Evanston | IL | Mon-Thu 8am-5pm; Fri 8am-12pm | Medical night desk | HOL1 | 872-555-0111 | Active | 2026-01-18 |   |
| 2136 | Michiana Heart Consultants | Medical | South Bend | IN | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 574-555-0112 | Active | 2025-10-20 |   |
| 2139 | Speedway Pain &amp; Spine | Medical | Indianapolis | IN | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 317-555-0113 | Active | 2025-11-14 |   |
| 2142 | Silver Beach Urgent Care | Medical | St. Joseph | MI | Every day 9am-8pm | Medical night desk | none | 269-555-0114 | Active | 2026-05-11 |   |
| 2145 | Harbor Dunes Family Medicine | Medical | Michigan City | IN | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 219-555-0115 | Active | 2026-05-03 |   |
| 2148 | Copper Range Rehabilitation | Medical | Iron Mountain | MI | Mon-Fri 8am-4:30pm | Medical night desk | HOL1 | 906-555-0116 | Active | 2025-11-05 | Upper Peninsula |
| 2151 | Desert Ridge Spine Institute | Medical | Phoenix | AZ | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 602-555-0117 | Active | 2026-02-01 | Parent practice is Beverly Spine, Chicago |
| 2154 | Falls City Neurology | Medical | Louisville | KY | Mon-Fri 8:30am-5pm | Medical night desk | HOL1 | 502-555-0118 | Active | 2025-11-16 | Weeknight on-call cell from 7pm their time |
| 2157 | Broadway Pediatrics of Merrillville | Medical | Merrillville | IN | Mon-Fri 8am-5pm; Sat 9am-12pm | Medical night desk | HOL1 | 219-555-0119 | Active | 2026-07-10 |   |
| 2160 | Portage Park Immediate Care | Medical | Chicago | IL | Every day 9am-8pm | Medical night desk | none | 872-555-0120 | Active | 2026-05-06 |   |
| 2163 | Kenosha Women's Imaging | Medical | Kenosha | WI | Mon-Fri 7:30am-4:30pm | Medical night desk | HOL1 | 262-555-0121 | Active | 2025-10-31 |   |
| 2166 | Calumet Kidney Center | Medical | Calumet City | IL | Mon/Wed/Fri 6am-6pm; Tue/Thu/Sat 6am-2pm | Medical night desk | none | 872-555-0122 | Active | 2026-07-17 | Dialysis - patients call from 5am |
| 2169 | Uptown Behavioral Health | Medical | Chicago | IL | Mon-Fri 9am-5pm | Medical night desk | HOL2 | 872-555-0123 | Active | 2025-12-03 |   |
| 2172 | Dunes Sleep &amp; Breathing Center | Medical | Valparaiso | IN | See change sheet | Medical night desk | HOL1 | 219-555-0124 | New - starts 12/1/2026 | 2026-11-03 |   |
| 2199 | Wicker Park Chiropractic | Medical | Chicago | IL | Mon-Fri 9am-5pm | Medical night desk | HOL1 | 872-555-0125 | Closed 6/30/2026 | 2025-10-14 |   |
| 2201 | Damen Dental Studio | Dental | Chicago | IL | Mon-Thu 8am-5pm; Fri 8am-5pm | Medical night desk | HOL1 | 872-555-0126 | Active | 2025-11-18 |   |
| 2204 | Archer Heights Dental | Dental | Chicago | IL | Mon-Fri 9am-6pm | Medical night desk | HOL1 | 872-555-0127 | Active | 2026-07-26 |   |
| 2207 | Lincoln Square Orthodontics | Dental | Chicago | IL | Tue/Wed/Fri 9am-5pm; Thu 11am-7pm | Medical night desk | HOL1 | 872-555-0128 | Active | 2025-11-01 |   |
| 2210 | Oak Park Endodontics | Dental | Oak Park | IL | Mon-Fri 8am-5pm | Medical night desk | HOL1 | 872-555-0129 | Active | 2026-07-23 |   |
| 2213 | Norwood Park Family Dentistry | Dental | Chicago | IL | Mon-Fri 8:30am-5pm | Medical night desk | HOL1 | 872-555-0130 | Active | 2026-07-27 |   |
| 2301 | Logan Square Animal Hospital | Veterinary | Chicago | IL | Mon-Fri 8am-6pm; Sat 8am-2pm | Medical night desk | HOL1 | 872-555-0131 | Active | 2026-04-22 |   |
| 2304 | Portage Creek Veterinary | Veterinary | Kalamazoo | MI | Mon-Fri 8am-6pm; Sat 8am-2pm | Medical night desk | HOL1 | 269-555-0132 | Active | 2025-10-26 |   |
| 2307 | South Loop Cat Clinic | Veterinary | Chicago | IL | Mon-Fri 9am-6pm | Medical night desk | HOL3 | 872-555-0133 | Active | 2026-01-22 |   |
| 2401 | Winnemac Property Management | Property | Chicago | IL | Mon-Fri 9am-5pm | General desk | HOL1 | 872-555-0134 | Active | 2025-10-24 | Facilities director Sergio Holmes |
| 2404 | Sheridan Court Condominiums | Property | Chicago | IL | Mon-Fri 9am-5pm | General desk | HOL1 | 872-555-0135 | Active | 2026-07-13 |   |
| 2407 | Greystone Residential | Property | Chicago | IL | Mon-Fri 9am-6pm | General desk | HOL1 | 872-555-0136 | Active | 2025-12-08 |   |
| 2410 | Lathrop Row Apartments | Property | Chicago | IL | Mon-Fri 9am-6pm | General desk | HOL3 | 872-555-0137 | Active | 2026-02-26 |   |
| 2413 | Bronzeville Commons | Property | Chicago | IL | Mon-Fri 8am-5pm | General desk | HOL1 | 872-555-0138 | Active | 2026-05-03 |   |
| 2416 | Marina Crest Towers | Property | Chicago | IL | Mon-Fri 9am-6pm | General desk | HOL1 | 872-555-0139 | Active | 2025-12-13 |   |
| 2419 | Canalport Lofts | Property | Chicago | IL | Mon-Fri 9am-5pm | General desk | HOL1 | 872-555-0140 | Active | 2026-07-04 |   |
| 2422 | Foster Beach Apartments | Property | Chicago | IL | Mon-Fri 9am-6pm | General desk | HOL1 | 872-555-0141 | Closed 8/31/2026 | 2025-11-30 |   |
| 2501 | Kowalik Heating &amp; Cooling | Trades | Cicero | IL | Mon-Fri 7am-4pm | Trades dispatch | HOL1 | 872-555-0142 | Active | 2026-07-20 |   |
| 2504 | Blue Island Plumbing Supply | Trades | Blue Island | IL | Mon-Fri 7am-4pm | Trades dispatch | HOL1 | 872-555-0143 | Active | 2026-03-07 |   |
| 2507 | Halsted Elevator Service | Trades | Chicago | IL | Mon-Fri 8am-5pm | Trades dispatch | HOL3 | 872-555-0144 | Active | 2026-07-14 |   |
| 2510 | Cicero Avenue Door &amp; Dock | Trades | Cicero | IL | Mon-Fri 7am-4pm | Trades dispatch | HOL1 | 872-555-0145 | Active | 2026-01-01 |   |
| 2513 | Irving Park Locksmiths | Trades | Chicago | IL | Mon-Fri 8am-6pm; Sat 8am-2pm | Trades dispatch | none | 872-555-0146 | Active | 2025-11-22 |   |
| 2516 | Midway Refrigeration | Trades | Chicago | IL | Mon-Fri 7am-4pm | Trades dispatch | HOL1 | 872-555-0147 | Active | 2026-07-25 |   |
| 2519 | Grand Crossing Glass | Trades | Chicago | IL | Mon-Fri 7am-4pm | Trades dispatch | HOL1 | 872-555-0148 | Closed 3/31/2026 | 2025-12-02 |   |
| 2601 | Marquette Park Funeral Home | Funeral | Chicago | IL | Every day 9am-8pm | General desk | none | 872-555-0149 | Active | 2026-08-24 |   |
| 2604 | Stony Island Memorial Chapel | Funeral | Chicago | IL | Every day 9am-8pm | General desk | none | 872-555-0150 | Active | 2026-01-05 | Family asked for nights to go straight to the director |
| 2701 | Dearborn Injury Law | General | Chicago | IL | Mon-Fri 8:30am-5pm | General desk | HOL3 | 872-555-0151 | Active | 2026-04-09 |   |
| 2704 | Fullerton Court Reporting | General | Chicago | IL | Mon-Fri 9am-5pm | General desk | HOL1 | 872-555-0152 | Active | 2025-11-19 |   |
| 2707 | Clark Street Immigration Law | General | Chicago | IL | Mon-Fri 9am-5pm | General desk | HOL1 | 872-555-0153 | Active | 2026-07-08 |   |
| 2710 | Wabash Translation Bureau | General | Chicago | IL | Mon-Fri 9am-6pm | General desk | HOL2 | 872-555-0154 | Active | 2025-11-02 |   |
| 2713 | Cermak Freight Brokers | General | Chicago | IL | Mon-Sat 6am-6pm | General desk | HOL1 | 872-555-0155 | Active | 2026-07-16 |   |
| 2716 | St. Casimir Parish Office | General | Chicago | IL | Tue-Fri 9am-4pm; Sun 8am-1pm | General desk | none | 872-555-0156 | Active | 2025-10-31 | Rings the rectory |
| 2719 | Printers Row Tax &amp; Books | General | Chicago | IL | Mon-Fri 9am-5pm | General desk | HOL1 | 872-555-0157 | Active | 2026-08-13 | Open Saturdays in tax season |

… (1 more rows in the original file)

**Sheet: Holiday groups**

| Holiday groups as loaded in the switch for 2026 |   |   |   |   |
|---|---|---|---|---|
| 2026 date | Holiday | HOL1 | HOL2 | HOL3 |
| Thu 01/01/2026 | New Year's Day | x | x | x |
| Mon 01/19/2026 | Martin Luther King Jr. Day |   | x |   |
| Mon 02/16/2026 | Presidents' Day |   | x |   |
| Mon 05/25/2026 | Memorial Day | x | x | x |
| Fri 06/19/2026 | Juneteenth |   | x |   |
| Fri 07/03/2026 | Independence Day (day taken) | x | x | x |
| Sat 07/04/2026 | Independence Day | x | x | x |
| Mon 09/07/2026 | Labor Day | x | x | x |
| Mon 10/12/2026 | Columbus / Indigenous Peoples' Day |   | x |   |
| Wed 11/11/2026 | Veterans Day |   | x |   |
| Thu 11/26/2026 | Thanksgiving | x | x | x |
| Fri 11/27/2026 | Day after Thanksgiving |   |   | x |
| Thu 12/24/2026 | Christmas Eve |   |   | x |
| Fri 12/25/2026 | Christmas Day | x | x | x |
| 2027 has not been loaded. We have told clients their holidays are covered through the end of 2027, so 2027 goes in with the new release. |   |   |   |   |
| A holiday that lands on a Saturday is taken on the Friday before; one that lands on a Sunday is taken on the Monday after. We load the day itself and the day taken. |   |   |   |   |
| The day after Thanksgiving and Christmas Eve are not moved. |   |   |   |   |
| On a holiday the office hours line is off all day and callers get the after-hours desk. |   |   |   |   |

**Sheet: Desks and announcements**

| Code | Name | Used for |
|---|---|---|
| Q10 | Reception desk | Day cover, lunches |
| Q20 | Medical night desk | Medical, dental, veterinary after hours |
| Q30 | General desk | Property, legal, funeral, everything else |
| Q40 | Trades dispatch | Trades after hours |
| A04 | "The number you have dialed is not in service" | System |
| A06 | "We are closed. If this is an emergency hang up and dial 911..." | Urgent care overnight |
| A12 | "This office is no longer served at this number..." | Closed accounts |
| M7701 | Mailbox | Dearborn Injury Law |
| M7707 | Mailbox | Clark Street Immigration Law |
| M7713 | Mailbox | Cermak Freight Brokers |

## Client\_Changes\_Nov2026.xlsx

[Open the file](inputs/Client_Changes_Nov2026.xlsx) · Excel workbook, 7 KB

**Sheet: Changes**

| Client changes waiting on the new release - kept by Samir Wallace - as of 11/6/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | Received | Acct | Client | Asked for by | What they asked for (their words where we have them) | Starts | SW notes |
| C-311 | 10/27/2026 | 2104 | Lakeview Pediatric Associates | Front office | We're adding an evening clinic Mondays and Wednesdays. Please ring the office until 8pm those two nights. The other days stay as they are. | Mon 11/30/2026 | Permanent. Told them holidays still count as closed. |
| C-312 | 10/28/2026 | 2501 | Kowalik Heating &amp; Cooling | Owner | Heating season. From November 15 through March 31, any time the shop is closed - nights, weekends, holidays - skip your dispatchers and send callers straight to the on-call tech at 708-555-0187. Back to your dispatchers after that. | Sun 11/15/2026 | OK by me. He is very keen on the 15th. |
| C-313 | 10/29/2026 | 2213 | Norwood Park Family Dentistry | Office manager | We are closing at noon on Christmas Eve and New Year's Eve this year. After noon please take it like any other closed time. | This year only | Open normally those two mornings. |
| C-314 | 10/30/2026 | 2121, 2133, 2707 | Beverly Eye; Evanston Allergy; Clark Street Immigration | Three separate calls | Closed the Friday after Thanksgiving, this year and every year. | 11/27/2026 | None of the three closes early or takes Christmas Eve. |
| C-315 | 11/2/2026 | 2136 | Michiana Heart Consultants | Clinic director | New hours from December 7: Monday to Thursday 7:30 to 4:30, Friday 7:30 to noon. | Mon 12/7/2026 |   |
| C-316 | 11/2/2026 | 2301 | Logan Square Animal Hospital | Front desk | We are going to try Sunday hours, 10 to 4, starting in December. | Sun 12/6/2026 |   |
| C-317 | 11/3/2026 | 2401 | Winnemac Property Management | Sergio Holmes | We have hired a weekend man. From Friday 6pm right through to Monday 7am send everything to his phone, 773-555-0162. Weeknights stay with the 0161 phone, 6pm to 7am, same as now. | Fri 12/4/2026 | Daytimes Mon-Fri no change. |
| C-318 | 11/3/2026 | 2172 | Dunes Sleep &amp; Breathing Center | New client | Office is open Monday to Thursday 8 to 5 and Friday 8 to 3. Ring us when we are open; your medical desk the rest of the time. | Tue 12/1/2026 | New account, HOL1. Number ports to us 12/1. Nothing in the switch yet. |
| C-319 | 11/4/2026 | 2704 | Fullerton Court Reporting | Owner (retiring) | Keep answering for us through the end of the year. From January 1 play the "no longer served" message. | Fri 1/1/2027 | Number is released 3/31/2027. |
| C-320 | 11/4/2026 | 2701 | Dearborn Injury Law | Managing partner | Sunday through Thursday nights, 10pm to 6am, put callers into our mailbox, 7701. Friday and Saturday nights keep a live person on. | With the new release |   |
| C-321 | 11/5/2026 | 2101 | Ashland Women's Health | Stephanie Rogers | Our two doctors are trading over the holidays. The doctor with cell A (312-555-0141) takes the week from Friday 12/18 at 5pm, and the doctor with cell B (312-555-0142) takes the week from Friday 12/25 at 5pm. From New Year's Day at 5pm please go back to the regular rotation as if they had never … | Fri 12/18/2026 | Handover is always Friday 5pm. |
| C-322 | 11/6/2026 | 2301 | Logan Square Animal Hospital | Front desk | Please forget about Sundays. Instead we will stay open until 4 on Saturdays. | Sat 12/5/2026 | Replaces C-316. |

## Mason\_handover\_notes.txt

[Open the file](inputs/Mason_handover_notes.txt) · text, 2 KB

```
HANDOVER NOTES - Mason Willis - last day Fri 9/25/2026
For whoever gets the keys to the closet. Coffee is on me.

THE SWITCH
- Two CallBridge 300s, A and B. A does the work, B copies it. Closet key is
  on Duane's ring. Console cable is taped inside the door.
- In July B lost its main board. Midland swapped it under warranty 7/21. Came
  up fine. I put the new numbers on the inventory sheet.
- There are old install images on B in /data/old_images. Never needed them.
- Backups go to the NAS at 23:30 every night. I have restored one exactly once,
  in 2023, and it worked.

TIMEROUTE
- Everything in there runs on our clock, so for the out of town clients I
  worked out our time and typed that. The account list has their own clock.
- I flip Arizona by hand when the clocks change in spring and fall. The office
  line and the night line. Takes a minute.
- Some accounts have a nights line or a weekend line that only says what the
  base already says. From before I understood bases. Harmless.
- Some stops are 16:59 and some are 17:00, depends what mood I was in. Nobody
  has ever complained about a minute.
- For the property people the weeknight lines are meant to start Monday to
  Friday evening and run to morning. Sunday night belongs to our own desk
  because that is how they staff it.
- Rotations: the cycle box. Count from the anchor date. The doctors check the
  schedule on their fridge, not ours, so if it slips we hear about it at 3am.
- Samir can put in temporary cover himself now, I showed him in September.

THE SETS
- The D110s are the old beige ones. The night people like them because the
  buttons are big. Tolland quit making them.
- If you update a D230 or D250 that is still on 4.2 or 4.3 do it in two hops.
  I bricked one trying to save time.
- 12 minutes a hop, one set at a time, and you need to be standing there.
- It is 9 for an outside line. 9-911 in an emergency, there is a sticker on
  every set.

PEOPLE
- Hassan Schultz at Midland is good and picks up. He is used to bigger and
  newer boxes than ours.
- Peter Collins at Great Lakes is the one who can actually move our trunks.
```

## Patch\_log\_2026-03-15.txt

[Open the file](inputs/Patch_log_2026-03-15.txt) · text, 2 KB

```
PATCH LOG - CallBridge 300 - North Branch Message Exchange
Work:   6.2.2 to 6.2.4, node B then node A
Date:   Sunday 15 March 2026
By:     M. Willis (on site), H. Schultz (Midland Voice & Data, on phone)
"Book" is Tolland's time from the 6.2.4 notes. Store was 12.6 GB that night.

NODE B (standby)                                   start   end    took   book
  Drop B from pair                                 00:40   00:43    3      3
  Install 6.2.4 package                            00:43   01:05   22     20
  Re-index message store                           01:05   02:43   98     63   <- still going, called Hassan
  Restart, checks                                  02:43   02:53   10     10
  Rejoin, catch up from A                          02:53   03:54   61     40

NODE A (active)
  Swing calls to B                                 03:56   04:09   13     15   7 callers got fast busy
  Drop A from pair                                 04:09   04:12    3      3
  Install 6.2.4 package                            04:12   04:32   20     20
  Re-index message store                           04:32   06:10   98     63
  Restart, checks                                  06:10   06:21   11     10
  Rejoin, catch up from B                          06:21   07:24   63     40   <- operators in and busy by now
  Swing calls back to A                            skipped, too busy. Swung back Mon 02:10, 12 min.

NOTES
- Hassan says the book times for the store are from boxes with solid state
  drives. Ours has the original disks. Package installs run to book.
- 07:24 both nodes up, calls slow to answer for a few minutes, cleared.
- Positions 4 and 9 needed a power cycle to register after the swing.
- Next time start earlier or do it over two nights.
```

## R8.1\_Order\_and\_License.pdf

[Open the file](inputs/R8.1_Order_and_License.pdf) · PDF, 3 KB

```
Midland Voice & Data   Order 26-10417
Page 1
Midland Voice & Data
1900 Spring Road, Oak Brook, IL    Authorized Tolland Systems dealer
Order confirmation 26-10417
Sold to: North Branch Message Exchange, Inc., 2418 N Elston Ave, Chicago, IL 60647
Attention: Joyce Salazar
Order date: October 22, 2026    Terms: net 30    Dealer contact: Hassan Schultz
Qty
Part
Description
Price
1
TS-300-81-UPG
CallBridge 300 Release 8.1 upgrade, paired system
$3,850.00
1
TS-300-TR3-50
TimeRoute 3, 50 schedules
$640.00
15
TS-OD8
Operator Desk 8, per PC
Included
1
TS-300-SUP12
Software support, 12 months from 12/1/2026
$1,920.00
Total before tax
$6,410.00
More TimeRoute 3 schedules are sold in packs of 50 at $640.00. Allow ten business days.
License certificate (copy)
Field
Value
Certificate
TL-81-0093356
Licensee
North Branch Message Exchange, Inc.
Product
CallBridge 300 Release 8.1, paired
Host ID, node 1
00:1B:4C:70:2E:91
Host ID, node 2
00:1B:4C:70:2E:94
Simultaneous calls
60
Operator positions
15
TimeRoute 3 schedules
50
Issued
October 23, 2026
Source of Host IDs
Tolland registration record, June 2021
This certificate is valid only on the nodes named above.
```

## System\_Inventory.xlsx

[Open the file](inputs/System_Inventory.xlsx) · Excel workbook, 10 KB

**Sheet: Nodes**

| CallBridge nodes |   |   |
|---|---|---|
| Item | Node A | Node B |
| Model | CallBridge 300, rev C | CallBridge 300, rev C |
| Installed | June 2021 | June 2021 |
| Role | Active | Standby (mirrors A) |
| Release | 6.2.4 | 6.2.4 |
| Host ID | 00:1B:4C:70:2E:91 | 00:1B:4C:83:0A:5D |
| Memory | 16 GB | 16 GB |
| Disk | Spinning, mirrored pair | Spinning, mirrored pair |
| /data size | 120 GB | 80 GB |
| /data free (11/5) | 52.3 GB | 31.6 GB |
| Message store (in /data) | 14.2 GB | 14.2 GB |
| Other in /data | Nightly backups, 14 days | /data/old\_images 8.8 GB (6.0 and 6.1 install images) |
| Certified simultaneous calls, one node alone | 60 | 60 |
| Rack | Equipment closet, 2nd floor | Equipment closet, 2nd floor |

**Sheet: Sets**

| Desk sets and operator positions |   |   |   |   |   |
|---|---|---|---|---|---|
| Ext | Location | Floor | Model | Firmware | Used by / notes |
| 201 | Operator position 01 | 2 | D230 | 4.2 |   |
| 202 | Operator position 02 | 2 | D230 | 4.2 |   |
| 203 | Operator position 03 | 2 | D230 | 4.2 |   |
| 204 | Operator position 04 | 2 | D230 | 4.2 |   |
| 205 | Operator position 05 | 2 | D250 | 4.3 |   |
| 206 | Operator position 06 | 2 | D250 | 4.3 |   |
| 207 | Operator position 07 | 2 | D250 | 4.3 |   |
| 208 | Operator position 08 | 2 | D230 | 4.6 |   |
| 209 | Operator position 09 | 2 | D230 | 4.6 |   |
| 210 | Operator position 10 | 2 | D230 | 4.2 | Trades dispatch |
| 211 | Operator position 11 | 2 | D230 | 4.2 | Trades dispatch |
| 212 | Operator position 12 | 2 | D110 | 4.9 | Medical night desk, staffed all night |
| 213 | Operator position 13 | 2 | D230 | 4.2 | Medical night desk, staffed all night |
| 214 | Operator position 14 | 2 | D110 | 4.9 | Medical night desk, staffed all night |
| 220 | Night supervisor desk | 2 | D110 | 4.9 | Duane Mensah |
| 221 | Training room | 2 | D230 | 4.2 | Used a few times a month |
| 222 | Break room | 2 | D110 | 4.9 | House phone |
| 301 | Joyce Salazar | 3 | D250 | 4.7 |   |
| 302 | Diane Medina | 3 | D250 | 4.3 |   |
| 303 | Samir Wallace | 3 | D230 | 4.2 |   |
| 304 | Billing | 3 | D230 | 4.3 |   |
| 310 | 3rd floor reception | 3 | D230 | 4.6 | Staffed 8:30-5:00 weekdays |
| - | Spare, closet shelf | 2 | D230 | 4.2 | Boxed |
| - | Spare, closet shelf | 2 | D230 | 4.2 | Boxed |

**Sheet: Trunks and lines**

| Trunks and lines |   |   |   |   |
|---|---|---|---|---|
| Group | What | Carrier | Channels | Notes |
| TG1 | SIP trunks, all client numbers and main line 312-555-0100 | Great Lakes Fiber &amp; Voice | 48 | Registers to whichever node is active |
| Analog 1 | Fax 312-555-0103 | Great Lakes Fiber &amp; Voice | 1 | Direct from carrier, not through the switch |
| Analog 2 | Alarm panel | Great Lakes Fiber &amp; Voice | 1 | Direct from carrier, not through the switch |

**Sheet: House dial plan**

| House dial plan - desk sets and operator positions |   |   |   |   |
|---|---|---|---|---|
| Dialed | Goes to | Caller ID sent | Location sent | Notify |
| 2xx, 3xx | Extension | - | - | - |
| 0 | Night supervisor, 220 | - | - | - |
| 9 + 10 digits | TG1 | 312-555-0100 | - | - |
| 9 + 1 + 10 digits | TG1 | 312-555-0100 | - | - |
| 9911 | TG1 (emergency) | 312-555-0100 | 2418 N Elston Ave, Chicago 60647 | (blank) |
| \*7x | Features | - | - | - |
| Anything else | Fast busy | - | - | - |

**Sheet: Operator PCs**

| Operator PCs |   |   |   |   |
|---|---|---|---|---|
| PC | Position | Operator Desk version | Windows | Free disk |
| NBX-OP01 | Operator position 01 | 6.2.1 | 11 Pro | 187 GB |
| NBX-OP02 | Operator position 02 | 6.2.1 | 11 Pro | 169 GB |
| NBX-OP03 | Operator position 03 | 6.2.1 | 11 Pro | 140 GB |
| NBX-OP04 | Operator position 04 | 6.2.1 | 11 Pro | 179 GB |
| NBX-OP05 | Operator position 05 | 6.2.1 | 11 Pro | 176 GB |
| NBX-OP06 | Operator position 06 | 6.2.1 | 11 Pro | 152 GB |
| NBX-OP07 | Operator position 07 | 6.2.1 | 11 Pro | 136 GB |
| NBX-OP08 | Operator position 08 | 6.2.1 | 11 Pro | 123 GB |
| NBX-OP09 | Operator position 09 | 6.2.1 | 11 Pro | 106 GB |
| NBX-OP10 | Operator position 10 | 6.2.1 | 11 Pro | 122 GB |
| NBX-OP11 | Operator position 11 | 6.2.1 | 11 Pro | 80 GB |
| NBX-OP12 | Operator position 12 | 6.2.1 | 11 Pro | 136 GB |
| NBX-OP13 | Operator position 13 | 6.2.1 | 11 Pro | 186 GB |
| NBX-OP14 | Operator position 14 | 6.2.1 | 11 Pro | 147 GB |
| NBX-SUP1 | Night supervisor desk | 6.2.1 | 11 Pro | 141 GB |

## Thread\_dates\_and\_cover.eml

[Open the file](inputs/Thread_dates_and_cover.eml) · email, 3 KB

```
From: Diane Medina <diane.medina@nbmexchange.com>
To: Joyce Salazar <joyce.salazar@nbmexchange.com>
Cc: Duane Mensah <duane.mensah@nbmexchange.com>, Samir Wallace <samir.wallace@nbmexchange.com>
Date: Fri, 06 Nov 2026 15:48:20 -0600
Subject: Re: Re: New release - who is free when

Joyce,

Everyone has answered, so here it all is in one place.

Duane is away from Saturday 11/14 and back for his shift Wednesday night,
11/18 (he starts at 10pm). He works Wednesday, Thursday and Friday nights that
week. I would not want to do the changeover without him on the floor. I can be
there any night.

I also asked Cream City Message Bureau in Milwaukee. They took our overflow in
the August storm and they will do it again, any night, if we give them two
days. They answer "answering service", take a name and number and urgent or
not, and phone us anything urgent. They have 10 lines they can give us,
414-555-0190.

Diane

> From: Hassan Schultz <hassan.schultz@midlandvd.com>
> Date: Fri, 6 Nov 2026 11:20
>
> Hi Diane, happy to help with this one. I can be on the line with you
> overnight, 10pm to 6am, the nights of Tuesday 11/17, Wednesday 11/18 and
> Thursday 11/19. After that the next overnights I have are from Tuesday
> 12/1. Daytimes on weekdays I am around, just call.
>
> The order confirmation and the license certificate are attached to your
> order. If anything on the license needs changing it takes Tolland two
> business days.
>
> For a shop your size I would take the simple road: both boxes in place, one
> night, 1am to 5am. By the book it is just under four hours. If you would
> rather do the split, that works too.
>
> New D230 sets are on our shelf, $189 each, next-day.
>
> Hassan Schultz
> Midland Voice & Data, Oak Brook

> From: Peter Collins <peter.collins@glfiber.net>
> Date: Thu, 5 Nov 2026 16:02
>
> Diane - yes, we can point your whole trunk group at another ten digit
> number for a while and then put it back. It is a ticket each way and I need
> three full business days from when you ask to have it staged. Once it is
> staged our night desk flips it on or off within about five minutes of your
> call.
>
> One warning. We freeze all changes for the holiday from noon on Friday
> 11/20 until Monday 11/30 at 6am. That covers flips too, not only tickets.
>
> Peter Collins
> Great Lakes Fiber & Voice

> From: Joyce Salazar <joyce.salazar@nbmexchange.com>
> Date: Wed, 4 Nov 2026 09:15
>
> Diane, I would love to have the new release in before Thanksgiving week.
> Tolland stops supporting 6.2 on November 30 and the long weekend is when the
> doctors' offices lean on us hardest. Can you find out who is free when?
> Nobody who calls us at 3am should get dead air because we were busy with
> software.
>
> Joyce
```

## TimeRoute2\_Reference\_R6.pdf

[Open the file](inputs/TimeRoute2_Reference_R6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TS-300-6-TR issue 4   TimeRoute 2 administrator reference
Page 1
TimeRoute 2
Administrator reference for CallBridge 300, Release 6.x
Tolland Systems document TS-300-6-TR, issue 4, February 2021. Extract: chapters 2 to 5.
2 How a line works
TimeRoute 2 decides where a call to an account goes. Each account has one base and any number of lines. A
line says: on these days, between these times, send the call here. The base says where the call goes when no
line applies.
All times in TimeRoute 2 are times on the switch clock. There is one switch clock for the whole system. It follows
daylight saving time in the zone chosen when the system was installed.
2.1 The boxes on a line
Box
Meaning
ACCT
Account number.
LINE
Line number, 1 to 99. Line 0 is the base.
TYPE
B base. W weekly. C weekly with a cycle (chapter 4). H holiday table (chapter 3).
DAYS
For W and C: the days the line starts on, as digits. 1 is Sunday, 2 is Monday, through 7 for Saturday.
For H: the name of a holiday table.
START, STOP
24-hour clock. The line is on from the start of the START minute to the end of the STOP minute, so
08:00 to 16:59 covers everything up to five o'clock.
CYCLE
See chapter 4.
EFF, EXP
First and last date the line can start on. Both dates are included. Blank EFF means already in effect.
Blank EXP means no end.
DEST
Where the call goes (2.3).
ENTERED, BY,
REMARK
For people. The switch does not read them.
2.2 Lines that run past midnight
When STOP is earlier than START the line runs through midnight and ends the next morning. The whole run
belongs to the day it starts. A line with DAYS 6, START 18:00 and STOP 06:59 is on from Friday evening to
Saturday morning. It is not on in the early hours of Friday.
2.3 Destinations
Code
Goes to
OFC
The client's own office number, from the account record
Qnn
Operator desk (queue) nn
Pnnnnnnnnnn
Patch to an outside number, ten digits
Mnnnn
Mailbox
Ann
Recorded announcement, then hang up

--- page 2 of 2 ---
TS-300-6-TR issue 4   TimeRoute 2 administrator reference
Page 2
2.4 When more than one line applies
The switch reads every line for the account from the lowest number to the highest. The last line that applies is
used. Leave gaps in the numbering so that exceptions can be added above the everyday lines later.
3 Holiday tables
An H line is on all day on each date in its table, between its START and STOP, whatever the day of the week. It
takes its place in the line order like any other line. Dates are entered by year and are not carried to the next year.
4 Cycles
A cycle lets lines take turns by the week. The CYCLE box reads turn / weeks @ anchor date and time. For
example:
2/3@2021-02-01 08:00      second turn of a three-week cycle
Turn 1 begins at the anchor and lasts seven days. Turn 2 begins at the same time of day one week later, and so
on; after the last turn the cycle starts over with turn 1. The count runs on from the anchor for as long as the line is
there. DAYS, START and STOP apply as usual within the turn. The turn is worked out for the moment of the call,
not for the day the line started, so a night line can change hands part of the way through.
5 Export
System, Reports, TimeRoute, Export writes every line for every account to a CSV file, in line order, including
lines whose EXP date has passed. Lines past their EXP date stay in the table until someone deletes them.
Holiday table dates are not in the export.
```

## TimeRoute2\_export\_2026-11-06.csv

[Open the file](inputs/TimeRoute2_export_2026-11-06.csv) · CSV table, 14 KB

| # CALLBRIDGE 300  NODE A  REL 6.2.4  TIMEROUTE 2 LINE EXPORT |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # 2026-11-06 16:12:08  SWITCH CLOCK US/CENTRAL  ALL ACCOUNTS |   |   |   |   |   |   |   |   |   |   |   |   |
| ACCT | LINE | TYPE | DAYS | START | STOP | CYCLE | EFF | EXP | DEST | ENTERED | BY | REMARK |
| 2101 | 0 | B |   |   |   |   |   |   | Q20 | 2023-08-03 | MW | base |
| 2101 | 10 | W | 23456 | 08:00 | 16:59 |   |   |   | OFC | 2023-08-03 | MW | office |
| 2101 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2023-08-03 | MW | closed holidays |
| 2101 | 42 | C | 1234567 | 17:00 | 07:59 | 1/2@2026-09-04 17:00 |   |   | P3125550141 | 2026-08-28 | MW | on-call cell A nights |
| 2101 | 44 | C | 1234567 | 17:00 | 07:59 | 2/2@2026-09-04 17:00 |   |   | P3125550142 | 2026-08-28 | MW | on-call cell B nights |
| 2101 | 52 | C | 17 | 00:00 | 23:59 | 1/2@2026-09-04 17:00 |   |   | P3125550141 | 2026-08-28 | MW | on-call cell A wkend |
| 2101 | 54 | C | 17 | 00:00 | 23:59 | 2/2@2026-09-04 17:00 |   |   | P3125550142 | 2026-08-28 | MW | on-call cell B wkend |
| 2104 | 0 | B |   |   |   |   |   |   | Q20 | 2023-04-25 | MW | base |
| 2104 | 10 | W | 23456 | 08:00 | 16:59 |   |   |   | OFC | 2023-04-25 | MW | office |
| 2104 | 12 | W | 7 | 09:00 | 11:59 |   |   |   | OFC | 2023-04-25 | MW |   |
| 2104 | 16 | W | 23456 | 17:00 | 07:59 |   |   |   | Q20 | 2023-04-25 | MW | nights |
| 2104 | 20 | W | 23456 | 12:00 | 12:59 |   |   |   | Q10 | 2023-04-25 | MW | lunch |
| 2104 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2023-04-25 | MW | closed holidays |
| 2107 | 0 | B |   |   |   |   |   |   | Q20 | 2022-09-29 | MW | base |
| 2107 | 10 | W | 23456 | 08:00 | 16:59 |   |   |   | OFC | 2022-09-29 | MW | office |
| 2107 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2022-09-29 | MW | closed holidays |
| 2107 | 42 | C | 1234567 | 17:00 | 07:59 | 1/2@2026-08-31 08:00 |   |   | P7735550144 | 2026-08-28 | MW | on-call cell A nights |
| 2107 | 44 | C | 1234567 | 17:00 | 07:59 | 2/2@2026-08-31 08:00 |   |   | P7735550145 | 2026-08-28 | MW | on-call cell B nights |
| 2107 | 52 | C | 17 | 00:00 | 23:59 | 1/2@2026-08-31 08:00 |   |   | P7735550144 | 2026-08-28 | MW | on-call cell A wkend |
| 2107 | 54 | C | 17 | 00:00 | 23:59 | 2/2@2026-08-31 08:00 |   |   | P7735550145 | 2026-08-28 | MW | on-call cell B wkend |
| 2110 | 0 | B |   |   |   |   |   |   | Q20 | 2022-05-20 | MW | base |
| 2110 | 10 | W | 23456 | 08:00 | 16:59 |   |   |   | OFC | 2022-05-20 | MW | office |
| 2110 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2022-05-20 | MW | closed holidays |
| 2110 | 42 | C | 1234567 | 17:00 | 07:59 | 1/3@2026-09-14 08:00 |   |   | P8475550150 | 2026-09-10 | MW | on-call cell A nights |
| 2110 | 44 | C | 1234567 | 17:00 | 07:59 | 2/3@2026-09-14 08:00 |   |   | P8475550151 | 2026-09-10 | MW | on-call cell B nights |
| 2110 | 46 | C | 1234567 | 17:00 | 07:59 | 3/3@2026-09-14 08:00 |   |   | P8475550152 | 2026-09-10 | MW | on-call cell C nights |
| 2110 | 52 | C | 17 | 00:00 | 23:59 | 1/3@2026-09-14 08:00 |   |   | P8475550150 | 2026-09-10 | MW | on-call cell A wkend |
| 2110 | 54 | C | 17 | 00:00 | 23:59 | 2/3@2026-09-14 08:00 |   |   | P8475550151 | 2026-09-10 | MW | on-call cell B wkend |
| 2110 | 56 | C | 17 | 00:00 | 23:59 | 3/3@2026-09-14 08:00 |   |   | P8475550152 | 2026-09-10 | MW | on-call cell C wkend |
| 2113 | 0 | B |   |   |   |   |   |   | Q20 | 2023-08-12 | MW | base |
| 2113 | 10 | W | 23456 | 09:00 | 17:59 |   |   |   | OFC | 2023-08-12 | MW | office |
| 2113 | 20 | W | 23456 | 12:00 | 12:59 |   |   |   | Q10 | 2023-08-12 | MW | lunch |
| 2113 | 30 | H | HOL2 | 00:00 | 23:59 |   |   |   | Q20 | 2023-08-12 | MW | closed holidays |
| 2116 | 0 | B |   |   |   |   |   |   | Q20 | 2024-09-09 | MW | base |
| 2116 | 10 | W | 23456 | 08:00 | 17:00 |   |   |   | OFC | 2024-09-09 | MW | office |
| 2116 | 16 | W | 23456 | 17:01 | 07:59 |   |   |   | Q20 | 2024-09-09 | MW | nights |
| 2116 | 18 | W | 17 | 00:00 | 23:59 |   |   |   | Q20 | 2024-09-09 | MW | wkend |
| 2116 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2024-09-09 | MW | closed holidays |
| 2116 | 92 | W | 1234567 | 00:00 | 23:59 |   | 2026-02-14 | 2026-02-16 | P7735550196 | 2026-02-12 | MW | TEMP cover wkend |
| 2118 | 0 | B |   |   |   |   |   |   | Q20 | 2025-04-27 | MW | base |
| 2118 | 10 | W | 2345 | 08:00 | 16:59 |   |   |   | OFC | 2025-04-27 | MW | office |
| 2118 | 12 | W | 6 | 08:00 | 11:59 |   |   |   | OFC | 2025-04-27 | MW |   |
| 2118 | 20 | W | 2345 | 12:00 | 12:59 |   |   |   | Q10 | 2025-04-27 | MW | lunch |
| 2118 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2025-04-27 | MW | closed holidays |
| 2118 | 90 | W | 1234567 | 17:00 | 07:59 |   | 2026-10-12 |   | P7735550129 | 2026-10-09 | SW | TEMP thru 10/30 - covering dr cell while on-call is away |
| 2121 | 0 | B |   |   |   |   |   |   | Q20 | 2023-01-15 | MW | base |
| 2121 | 10 | W | 23456 | 08:30 | 17:00 |   |   |   | OFC | 2023-01-15 | MW | office |
| 2121 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2023-01-15 | MW | closed holidays |
| 2124 | 0 | B |   |   |   |   |   |   | Q20 | 2024-07-20 | MW | base |
| 2124 | 10 | W | 346 | 09:00 | 16:59 |   |   |   | OFC | 2024-07-20 | MW | office |
| 2124 | 12 | W | 5 | 11:00 | 18:59 |   |   |   | OFC | 2024-07-20 | MW |   |
| 2124 | 30 | H | HOL1 | 00:00 | 23:59 |   |   |   | Q20 | 2024-07-20 | MW | closed holidays |
| 2127 | 0 | B |   |   |   |   |   |   | Q20 | 2023-01-01 | MW | base |
| 2127 | 10 | W | 23456 | 09:00 | 16:59 |   |   |   | OFC | 2023-01-01 | MW | office |
| 2127 | 16 | W | 23456 | 17:00 | 08:59 |   |   |   | Q20 | 2023-01-01 | MW | nights |
| 2127 | 18 | W | 17 | 00:00 | 23:59 |   |   |   | Q20 | 2023-01-01 | MW | wkend |
| 2127 | 20 | W | 23456 | 12:00 | 12:59 |   |   |   | Q10 | 2023-01-01 | MW | lunch |

… (192 more rows in the original file)

## Traffic\_by\_hour\_2026-10-05\_to\_2026-11-01.csv

[Open the file](inputs/Traffic_by_hour_2026-10-05_to_2026-11-01.csv) · CSV table, 22 KB

| DATE | DAY | HOUR\_START | CALLS\_OFFERED | CALLS\_ANSWERED | PEAK\_SIMULTANEOUS | MEDICAL\_DESK\_CALLS |
|---|---|---|---|---|---|---|
| 2026-10-05 | Mon | 00:00 | 20 | 20 | 3 | 12 |
| 2026-10-05 | Mon | 01:00 | 11 | 11 | 2 | 7 |
| 2026-10-05 | Mon | 02:00 | 9 | 9 | 2 | 6 |
| 2026-10-05 | Mon | 03:00 | 8 | 8 | 3 | 5 |
| 2026-10-05 | Mon | 04:00 | 10 | 9 | 4 | 6 |
| 2026-10-05 | Mon | 05:00 | 29 | 28 | 4 | 17 |
| 2026-10-05 | Mon | 06:00 | 56 | 56 | 8 | 35 |
| 2026-10-05 | Mon | 07:00 | 107 | 105 | 16 | 29 |
| 2026-10-05 | Mon | 08:00 | 179 | 175 | 24 | 49 |
| 2026-10-05 | Mon | 09:00 | 219 | 213 | 30 | 60 |
| 2026-10-05 | Mon | 10:00 | 221 | 216 | 25 | 60 |
| 2026-10-05 | Mon | 11:00 | 211 | 206 | 25 | 58 |
| 2026-10-05 | Mon | 12:00 | 241 | 239 | 29 | 67 |
| 2026-10-05 | Mon | 13:00 | 203 | 196 | 24 | 55 |
| 2026-10-05 | Mon | 14:00 | 187 | 182 | 23 | 51 |
| 2026-10-05 | Mon | 15:00 | 192 | 186 | 23 | 52 |
| 2026-10-05 | Mon | 16:00 | 195 | 192 | 24 | 54 |
| 2026-10-05 | Mon | 17:00 | 241 | 238 | 29 | 67 |
| 2026-10-05 | Mon | 18:00 | 168 | 165 | 20 | 102 |
| 2026-10-05 | Mon | 19:00 | 122 | 119 | 20 | 74 |
| 2026-10-05 | Mon | 20:00 | 96 | 94 | 13 | 58 |
| 2026-10-05 | Mon | 21:00 | 67 | 66 | 13 | 41 |
| 2026-10-05 | Mon | 22:00 | 47 | 46 | 8 | 29 |
| 2026-10-05 | Mon | 23:00 | 30 | 30 | 5 | 19 |
| 2026-10-06 | Tue | 00:00 | 20 | 19 | 4 | 12 |
| 2026-10-06 | Tue | 01:00 | 8 | 7 | 3 | 4 |
| 2026-10-06 | Tue | 02:00 | 7 | 7 | 3 | 4 |
| 2026-10-06 | Tue | 03:00 | 5 | 5 | 2 | 3 |
| 2026-10-06 | Tue | 04:00 | 8 | 8 | 2 | 5 |
| 2026-10-06 | Tue | 05:00 | 21 | 21 | 4 | 13 |
| 2026-10-06 | Tue | 06:00 | 48 | 47 | 7 | 29 |
| 2026-10-06 | Tue | 07:00 | 87 | 86 | 13 | 24 |
| 2026-10-06 | Tue | 08:00 | 180 | 179 | 22 | 50 |
| 2026-10-06 | Tue | 09:00 | 200 | 196 | 27 | 55 |
| 2026-10-06 | Tue | 10:00 | 200 | 198 | 25 | 55 |
| 2026-10-06 | Tue | 11:00 | 193 | 188 | 24 | 53 |
| 2026-10-06 | Tue | 12:00 | 222 | 216 | 27 | 60 |
| 2026-10-06 | Tue | 13:00 | 183 | 176 | 25 | 49 |
| 2026-10-06 | Tue | 14:00 | 161 | 160 | 22 | 45 |
| 2026-10-06 | Tue | 15:00 | 168 | 167 | 22 | 47 |
| 2026-10-06 | Tue | 16:00 | 159 | 156 | 20 | 44 |
| 2026-10-06 | Tue | 17:00 | 219 | 215 | 29 | 60 |
| 2026-10-06 | Tue | 18:00 | 152 | 148 | 21 | 92 |
| 2026-10-06 | Tue | 19:00 | 120 | 119 | 17 | 74 |
| 2026-10-06 | Tue | 20:00 | 89 | 88 | 13 | 55 |
| 2026-10-06 | Tue | 21:00 | 73 | 72 | 13 | 45 |
| 2026-10-06 | Tue | 22:00 | 49 | 48 | 8 | 30 |
| 2026-10-06 | Tue | 23:00 | 25 | 24 | 5 | 15 |
| 2026-10-07 | Wed | 00:00 | 18 | 18 | 4 | 11 |
| 2026-10-07 | Wed | 01:00 | 10 | 9 | 3 | 6 |
| 2026-10-07 | Wed | 02:00 | 2 | 2 | 1 | 1 |
| 2026-10-07 | Wed | 03:00 | 8 | 8 | 2 | 5 |
| 2026-10-07 | Wed | 04:00 | 10 | 10 | 4 | 6 |
| 2026-10-07 | Wed | 05:00 | 19 | 18 | 4 | 11 |
| 2026-10-07 | Wed | 06:00 | 44 | 44 | 6 | 27 |
| 2026-10-07 | Wed | 07:00 | 105 | 104 | 15 | 29 |
| 2026-10-07 | Wed | 08:00 | 167 | 161 | 23 | 45 |
| 2026-10-07 | Wed | 09:00 | 178 | 176 | 25 | 49 |
| 2026-10-07 | Wed | 10:00 | 209 | 204 | 24 | 57 |

… (613 more rows in the original file)
