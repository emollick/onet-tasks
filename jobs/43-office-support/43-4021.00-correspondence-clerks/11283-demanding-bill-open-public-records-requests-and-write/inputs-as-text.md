# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT\_time\_records\_requests.xlsx

[Open the file](inputs/IT_time_records_requests.xlsx) · Excel workbook, 12 KB

**Sheet: Time entries**

| Date | Staff | Reference | Work | Hours |
|---|---|---|---|---|
| 2025-12-03 | S. Wallace | PRR-25-126 | Crop acreage by turnout: query and crosswalk for 2021-2022 | 3.5 |
| 2025-12-05 | S. Wallace | PRR-25-126 | Same, 2023-2025; fix duplicate turnout IDs | 4 |
| 2025-12-09 | S. Wallace | PRR-25-126 | Checks against roll totals; write out files | 2 |
| 2026-01-15 | S. Wallace | Scheduled | MBR-07 December run failed on null gate reading; repaired | 0.75 |
| 2026-01-22 | S. Wallace | Assessments | Statement print layout changes | 3 |
| 2026-02-03 | S. Wallace | PRR-26-014 | Clip pipe, valve and turnout layers to PS3 service area; attribute join | 2 |
| 2026-02-04 | S. Wallace | PRR-26-014 | Check geometry, write metadata, export shapefiles | 1 |
| 2026-02-05 | S. Wallace | PRR-26-014 | At front counter, helped her tech copy to their drive | 0.5 |
| 2026-02-19 | S. Wallace | PRR-26-017 | Re-ran MBR-07 for Jan-Dec 2025, sent output to CSV | 1.5 |
| 2026-02-20 | S. Wallace | PRR-26-017 | Checked totals to board packets, zipped | 0.5 |
| 2026-02-27 | S. Wallace | PRR-26-024 | Pulled camera footage from recorder to drive | 1.5 |
| 2026-03-02 | S. Wallace | PRR-25-118 | Script to pull 15-minute gate position and flow, Lateral 7, 2023-2025 | 3.5 |
| 2026-03-04 | S. Wallace | PRR-25-118 | Build single time series from two telemetry systems (changeover 5/2024) | 2.25 |
| 2026-03-06 | S. Wallace | PRR-25-118 | Validate against daily totals, fix clock offset | 1.5 |
| 2026-03-09 | S. Wallace | PRR-25-118 | Sat with Dana going through customer names to be blacked out | 1 |
| 2026-03-10 | S. Wallace | PRR-25-118 | Copied everything to USB, labeled, down to mailroom | 0.75 |
| 2026-03-12 | S. Wallace | PRR-26-024 | Pulled cameras 4 and 6, second drive | 2 |
| 2026-03-17 | S. Wallace | Operations | Gate controller firmware, Lateral 3 | 4 |
| 2026-03-25 | S. Wallace | PRR-26-027 | Scoping (see tab). Not started. |   |

**Sheet: Rates**

| IT Systems Analyst (S. Wallace), 2025-26 | Per hour |
|---|---|
| Wage | 43.26 |
| Benefits and payroll taxes | 15.14 |
| Cost per hour | 58.4 |
| Outside billing rate, Treasurer Procedure 4-2 (cost x 1.25) | 73 |

**Sheet: Scheduled jobs**

| Job | Name | What it produces | Runs | Goes to |
|---|---|---|---|---|
| MBR-02 | Pump hours | Run hours by pump station | Weekly | Operations |
| MBR-05 | Roll balance | Assessment roll to ledger tie | Monthly, 1st | Treasurer |
| MBR-07 | Lateral delivery totals | Acre-feet delivered by lateral, by month | Monthly, 1st business day | Operations; board packet (Manager's report) |
| MBR-11 | Meter exceptions | Meters with no read in 14 days | Daily in season | Ditchriders |

**Sheet: 26-027 scope**

| Task | Who | Hours | Hours if 2021-2025 only |
|---|---|---|---|
| Rebuild turnout ID crosswalk, 2016-2020 numbering | S. Wallace | 3 | 0 |
| Write and run join: deliveries x crop x soil unit | S. Wallace | 9 | 5.5 |
| Check against annual totals, fix mismatches | S. Wallace | 3.5 | 2 |
| Review output for exempt customer information | Records Officer | 2.5 | 1.5 |
| Set up billing, project admin | Treasurer's office | 1 | 1 |
| Total |   | 19 | 10 |
| Spatial join across three databases that do not share a key. Needs SQL and GIS. Nobody at the District has ever put these together and we have no use for it ourselves. The annual summaries on the website are by lateral, not turnout. S.W. 3/25 |   |   |   |

## Letterhead\_Public\_Records.docx

[Open the file](inputs/Letterhead_Public_Records.docx) · Word document, 37 KB

\[Date\]

\[Name\]  
\[Organization\]  
\[Address\]

Re: \[Request number and subject\]

Dear \[Name\]:

\[Body\]

Sincerely,

Dana Novak  
Public Records Officer

## PRR\_correspondence\_file.pdf

[Open the file](inputs/PRR_correspondence_file.pdf) · PDF, 38 KB

```
--- page 1 of 31 ---
Records request correspondence, open billings
Page 1
FILE PRR-25-118 / 1
NACHES AVENUE LAW GROUP PLLC
112 N Naches Ave, Suite 300, Yakima, WA 98901
November 3, 2025
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
Re: Public records request, Lateral 7 breach of August 9, 2025
Under chapter 42.56 RCW, we request the following for Lateral 7: (1) incident reports and shift logs
from June 1, 2025; (2) permits, maintenance work orders, and lining contract records; (3)
correspondence with the Board or insurers about the condition of the lateral; and (4) gate position, flow
and telemetry alarm data from January 1, 2023.
Electronic copies are preferred. Installments are fine. If a portion is too large to email, please mail it on
a drive.
Folake Huang
RECEIVED - RECORDS

--- page 2 of 31 ---
Records request correspondence, open billings
Page 2
FILE PRR-25-118 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
November 24, 2025
Folake Huang
Naches Avenue Law Group PLLC
112 N Naches Ave, Suite 300, Yakima, WA 98901
Re: PRR-25-118, first installment
The first installment went to you by email today: 18 files, incident reports, shift logs and day books.
We estimated the itemized charge for this installment before sending it: 381 pages scanned at $0.10,
$38.10; 18 files, $0.20; 1.0 GB, $0.10; total $38.40. The District has elected the flat fee of $2.00 for this
request in place of those charges. Please remit $2.00.
We expect to send a second installment in January and a third in March.
Records Clerk, for Dana Novak, Public Records Officer

--- page 3 of 31 ---
Records request correspondence, open billings
Page 3
FILE PRR-25-118 / 3
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
December 10, 2025
Folake Huang
Naches Avenue Law Group PLLC
112 N Naches Ave, Suite 300, Yakima, WA 98901
Re: PRR-25-118, notice of customized service charge
Item 4 of your request asks for gate position, flow and alarm data for Lateral 7. The District does not
keep this as a record it can copy. The readings sit in two telemetry systems, one of which was retired in
May 2024, and the District has no report or use of its own that brings them together at 15-minute
intervals.
Producing it needs a systems analyst who can write database queries against both systems, join the
results and check them. We estimate 11 hours at the District's cost of $58.40 per hour, or $642.40. This
is separate from any charge for copies.
You may change or narrow this item to avoid or reduce the charge. No work will start until we hear
from you.
Records Clerk, for Dana Novak, Public Records Officer

--- page 4 of 31 ---
Records request correspondence, open billings
Page 4
FILE PRR-25-118 / 4
From: Folake Huang <fhuang@nachesavelaw.com>
Sent: Monday, December 15, 2025 10:42 AM
To: records@cowichebench-id.org
Subject: RE: PRR-25-118 customized service charge
We will drop the telemetry alarms. Gate position and flow only, January 1, 2023 to September 30, 2025,
15-minute. Please proceed on that basis and send a revised figure.
Folake Huang
From: records@cowichebench-id.org
Sent: Tuesday, December 16, 2025 2:15 PM
To: fhuang@nachesavelaw.com
Subject: RE: PRR-25-118 customized service charge
Thank you. Without the alarms the estimate is 8.5 hours at $58.40, or $496.40. You will be charged for
the hours actually needed for the extract. It will come with the third installment.
Records Clerk

--- page 5 of 31 ---
Records request correspondence, open billings
Page 5
FILE PRR-25-118 / 5
From: records@cowichebench-id.org
Sent: Wednesday, January 14, 2026 3:30 PM
To: fhuang@nachesavelaw.com
Subject: PRR-25-118 second installment
The second installment was mailed today on a USB drive: 26 files, permits, work orders, lining contract
and breach response records. A statement will follow.
From: records@cowichebench-id.org
Sent: Wednesday, March 11, 2026 4:05 PM
To: fhuang@nachesavelaw.com
Subject: PRR-25-118 third and final installment
The third installment was mailed today on a USB drive: Board and insurance correspondence, the 2017
condition report, and the gate and flow extract. This completes your request. A statement will follow.

--- page 6 of 31 ---
Records request correspondence, open billings
Page 6
FILE PRR-25-126 / 1
From: Jerry Torres <jtorres@cascadeagdata.com>
Sent: Wednesday, November 19, 2025 8:20 AM
To: records@cowichebench-id.org
Subject: Records request - crop acreage
Please send irrigated crop acreage by turnout for 2021 through 2025. Electronic is best. If part of it is only
on paper, scans are fine.
Jerry Torres
Cascade AgData Services LLC
2915 River Rd, Suite 4, Yakima, WA 98902

--- page 7 of 31 ---
Records request correspondence, open billings
Page 7
FILE PRR-25-126 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
December 12, 2025
Jerry Torres
Cascade AgData Services LLC
2915 River Rd, Suite 4, Yakima, WA 98902
Re: PRR-25-126, crop acreage by turnout
Your records are ready and will be sent by cloud link on Monday. Because the acreage had to be
assembled by our IT analyst, a customized service charge applies. The time was 9.5 hours. An invoice
will follow from the Treasurer.
Records Clerk, for Dana Novak, Public Records Officer

--- page 8 of 31 ---
Records request correspondence, open billings
Page 8
FILE PRR-25-126 / 3
From: Jerry Torres <jtorres@cascadeagdata.com>
Sent: Tuesday, January 13, 2026 9:12 AM
To: records@cowichebench-id.org
Subject: Invoice INV-R-0447
I have an invoice for $751.06. Nobody told me there would be any charge beyond copies until your letter
of December 12, and by then the work was finished. If I had known I would have asked for two years, not
five. I am happy to pay for the copies. I am not paying this.
Jerry
From: records@cowichebench-id.org
Sent: Thursday, January 15, 2026 11:50 AM
To: jtorres@cascadeagdata.com
Subject: RE: Invoice INV-R-0447
I have passed this to the Treasurer and will come back to you.
Records Clerk

--- page 9 of 31 ---
Records request correspondence, open billings
Page 9
FILE PRR-25-131 / 1
Reggie Dean
1840 Summitview Ext
Yakima, Wash. 98908
Dec. 2, 2025
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
I would like copies of the delivery cards and any shutoff notices for my
turnout 7-114 for this past season. Paper. I will come in and pick them
up.
Reggie Dean
RECEIVED - RECORDS

--- page 10 of 31 ---
Records request correspondence, open billings
Page 10
FILE PRR-25-131 / 2
Reggie Dean
1840 Summitview Ext
Yakima, Wash. 98908
Dec. 26, 2025
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
My check for $16.25 is enclosed for the copies I picked up on the 8th.
That seems like a lot for 29 pages.
Reggie Dean
RECEIVED - RECORDS

--- page 11 of 31 ---
Records request correspondence, open billings
Page 11
FILE PRR-26-005 / 1
From: Title Plant <plant@valleyrimtitle.com>
Sent: Tuesday, January 6, 2026 1:31 PM
To: records@cowichebench-id.org
Subject: Assessment status 3 parcels
Please send assessment status for 181316-11002, 181316-11005 and 181316-14021. Closing is the
16th.
Valley Rim Title & Escrow
From: records@cowichebench-id.org
Sent: Friday, January 9, 2026 10:10 AM
To: plant@valleyrimtitle.com
Subject: RE: Assessment status 3 parcels
Attached, 5 files. The charge is our flat fee of $2.00, invoice INV-R-0452.
Records Clerk

--- page 12 of 31 ---
Records request correspondence, open billings
Page 12
FILE PRR-26-009 / 1
NACHES AVENUE LAW GROUP PLLC
112 N Naches Ave, Suite 300, Yakima, WA 98901
January 12, 2026
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
Re: Public records request, Lateral 7 easements
Please provide paper copies of the easement files for Lateral 7, the 1958 condemnation file,
encroachment letters, and one set of the right-of-way maps at full size. We need these in hard copy for
binders.
Folake Huang
RECEIVED - RECORDS

--- page 13 of 31 ---
Records request correspondence, open billings
Page 13
FILE PRR-26-009 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
January 15, 2026
Folake Huang
Naches Avenue Law Group PLLC
112 N Naches Ave, Suite 300, Yakima, WA 98901
Re: PRR-26-009
We estimate 500 pages at $0.15, $75.00; maps from an outside printer, $45.00; and shipping, $20.00; a
total of $140.00. Please send a deposit of $50.00, which will be credited to the final charge. We expect
to ship by February 6.
Records Clerk, for Dana Novak, Public Records Officer

--- page 14 of 31 ---
Records request correspondence, open billings
Page 14
FILE PRR-26-009 / 3
From: records@cowichebench-id.org
Sent: Friday, February 6, 2026 4:20 PM
To: fhuang@nachesavelaw.com
Subject: PRR-26-009 shipped
One carton went to you by FedEx Ground today: the easement, condemnation and encroachment files
and one set of nine maps. This completes the request. A statement will follow.

--- page 15 of 31 ---
Records request correspondence, open billings
Page 15
FILE PRR-26-012 / 1
From: Guadalupe Willis <guadalupe@willisorchards.com>
Sent: Thursday, January 15, 2026 6:48 AM
To: records@cowichebench-id.org
Subject: Records request, our turnouts
I am asking for the water delivery cards for turnouts 7-088 through 7-096 from 2016 to now, and the
Lateral 7 rotation schedules for the same years. On a drive please, our internet out here is poor. Before
you copy anything tell me what it is going to cost.
Guadalupe Willis
Willis Orchards, 6120 Lateral A Rd, Wapato
From: records@cowichebench-id.org
Sent: Tuesday, January 20, 2026 3:02 PM
To: guadalupe@willisorchards.com
Subject: RE: Records request, our turnouts
These are on paper. I expect about 300 pages to scan at $0.10, which is $30.00. The drive is $9.14, plus
a mailer and postage. Call it $45.00 for everything. Shall I go ahead?
Records Clerk
From: Guadalupe Willis <guadalupe@willisorchards.com>
Sent: Wednesday, January 21, 2026 6:30 AM
To: records@cowichebench-id.org
Subject: RE: RE: Records request, our turnouts
$45 is all right, go ahead. If it is going to run over that, call me before you copy the rest. I would cut it back
to 2022 forward.
G. Willis 509-555-0163

--- page 16 of 31 ---
Records request correspondence, open billings
Page 16
FILE PRR-26-012 / 2
From: records@cowichebench-id.org
Sent: Thursday, February 19, 2026 2:44 PM
To: guadalupe@willisorchards.com
Subject: PRR-26-012 mailed
Your drive went out today, 12 files. It came to more pages than I expected. A statement will follow.

--- page 17 of 31 ---
Records request correspondence, open billings
Page 17
FILE PRR-26-014 / 1
From: Diane Hussain <dhussain@summitviewcivil.com>
Sent: Tuesday, January 20, 2026 11:05 AM
To: records@cowichebench-id.org
Subject: Records request - Pump Station 3
Please provide the as-built drawings for Pump Station 3 (full size prints, one set), the submittals, and your
GIS pipe, valve and turnout layers for the PS3 service area with attributes. I will bring our own drive and
collect.
Diane Hussain, PE
Summitview Civil Engineers, 3702 Fruitvale Blvd, Yakima, WA 98902

--- page 18 of 31 ---
Records request correspondence, open billings
Page 18
FILE PRR-26-014 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
January 26, 2026
Diane Hussain, PE
Summitview Civil Engineers
3702 Fruitvale Blvd, Yakima, WA 98902
Re: PRR-26-014, notice of customized service charge
The drawings and submittals can be copied as they are. The GIS layers cannot. The District keeps them
as one system-wide set with attributes in a separate database, and has no use of its own for a PS3
extract.
Cutting the layers to the service area and joining the attributes needs our GIS analyst. We estimate 4
hours at the District's cost of $58.40 per hour, or $233.60. You will be charged for the hours actually
needed. This is separate from any charge for copies.
You may change or narrow this part of your request to avoid or reduce the charge. We will not start it
until we hear from you.
Records Clerk, for Dana Novak, Public Records Officer

--- page 19 of 31 ---
Records request correspondence, open billings
Page 19
FILE PRR-26-014 / 3
From: Diane Hussain <dhussain@summitviewcivil.com>
Sent: Tuesday, January 27, 2026 8:14 AM
To: records@cowichebench-id.org
Subject: RE: PRR-26-014
Understood and agreed. Please proceed with all three layers.
Diane Hussain, PE
From: records@cowichebench-id.org
Sent: Thursday, February 5, 2026 4:40 PM
To: dhussain@summitviewcivil.com
Subject: PRR-26-014 collected
Thank you for coming in today. You have one set of 14 drawings, and the submittals and GIS files are on
your drive. A statement for the GIS time will follow.

--- page 20 of 31 ---
Records request correspondence, open billings
Page 20
FILE PRR-26-017 / 1
From: Alice James <ajames@yvdispatch.com>
Sent: Monday, February 2, 2026 4:51 PM
To: records@cowichebench-id.org
Subject: PRA request: board and Lateral 7
Requesting under the Public Records Act:
1. Board packets and minutes for every 2025 meeting. If any of this is already on your website, just point
me to it.
2. Manager and operations email about Lateral 7, June through September 2025.
3. Acre-feet delivered by lateral for each month of 2025, as data if you have it.
4. To come in and look at the correspondence binders on the breach. I may want a few pages copied.
Alice James
Yakima Valley Dispatch, 27 S 2nd St, Yakima, WA 98901

--- page 21 of 31 ---
Records request correspondence, open billings
Page 21
FILE PRR-26-017 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
February 5, 2026
Alice James
Yakima Valley Dispatch
27 S 2nd St, Yakima, WA 98901
Re: PRR-26-017, notice of customized service charge
Item 3 of your request, deliveries by lateral by month, requires our IT analyst to run a database extract.
We estimate 2 hours at the District's cost of $58.40 per hour, or $116.80. This is separate from any
charge for copies.
You may change or narrow this item to avoid or reduce the charge. Please let us know whether to
proceed.
Records Clerk, for Dana Novak, Public Records Officer

--- page 22 of 31 ---
Records request correspondence, open billings
Page 22
FILE PRR-26-017 / 3
From: Alice James <ajames@yvdispatch.com>
Sent: Friday, February 6, 2026 9:20 AM
To: records@cowichebench-id.org
Subject: RE: PRR-26-017
If that is what it costs, go ahead.
Alice James
From: records@cowichebench-id.org
Sent: Tuesday, February 24, 2026 4:58 PM
To: ajames@yvdispatch.com
Subject: PRR-26-017 complete
Thank you for coming in today. The link below has the 2025 packets and minutes (24 files), the Lateral 7
email (310 files) and the delivery totals (12 files). I put the packets and minutes in with the rest so you
have everything in one place. A statement will follow.

--- page 23 of 31 ---
Records request correspondence, open billings
Page 23
FILE PRR-26-019 / 1
UPPER MOXEE GROWERS ASSOCIATION
PO Box 366, Moxee, WA 98936 | office@uppermoxeegrowers.org
January 28, 2026
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
We request electronic copies of: assessment roll ledgers for the Upper Moxee units, 2015 to 2025, with
annexation petitions; delivery contracts and amendments; and shutoff history for the same units. Please
send each part as it is ready.
Office Manager
RECEIVED - RECORDS

--- page 24 of 31 ---
Records request correspondence, open billings
Page 24
FILE PRR-26-019 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
February 12, 2026
Office Manager
Upper Moxee Growers Association
PO Box 366, Moxee, WA 98936
Re: PRR-26-019, first installment
The first installment, 22 files, went to you today by cloud link: assessment ledgers and petitions. The
charge is:
Item
Amount
870 pages scanned at $0.10
$87.00
22 files (5 sets of four at $0.05)
$0.25
3.14 GB at $0.10
$0.31
Total, invoice INV-R-0463
$87.56
Delivery contracts will be the second installment and shutoff history the third. The second will be
released once this installment is paid.
Records Clerk, for Dana Novak, Public Records Officer

--- page 25 of 31 ---
Records request correspondence, open billings
Page 25
FILE PRR-26-019 / 3
From: records@cowichebench-id.org
Sent: Monday, March 16, 2026 9:00 AM
To: office@uppermoxeegrowers.org
Subject: PRR-26-019 reminder
This is a reminder that $87.56 for the first installment is unpaid. The link shows the files were downloaded
on February 13.
Records Clerk

--- page 26 of 31 ---
Records request correspondence, open billings
Page 26
FILE PRR-26-022 / 1
Reggie Dean
1840 Summitview Ext
Yakima, Wash. 98908
Feb. 10, 2026
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
Please mail me printed copies of the Board minutes for 2023, 2024 and
2025. I know they are on your website. I do not have a computer and that
does me no good, so I am asking for them on paper. I will pay for the
copies and the postage.
Reggie Dean
RECEIVED - RECORDS

--- page 27 of 31 ---
Records request correspondence, open billings
Page 27
FILE PRR-26-022 / 2
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903 | 509-555-0140
March 5, 2026
Reggie Dean
1480 Summitview Ext
Yakima, WA 98908
Re: PRR-26-022
Enclosed are printed copies of the Board minutes for 2023, 2024 and 2025. A statement will follow.
Records Clerk, for Dana Novak, Public Records Officer

--- page 28 of 31 ---
Records request correspondence, open billings
Page 28
FILE PRR-26-024 / 1
COLUMBIA CREST MUTUAL INSURANCE
Property Claims Unit, PO Box 2280, Spokane, WA 99210 | propertyclaims@columbiacrestmutual.com
February 17, 2026
Public Records Officer
Cowiche Bench Irrigation District
2207 Ahtanum Ridge Road, Yakima, WA 98903
Claim CCM-25-30917, loss of August 9, 2025, Lateral 7
Please provide all photographs of the breach; footage from canal cameras 4 and 6 for August 9 through
14, 2025; and a printed copy of the incident report with attachments.
We cannot open outside cloud links. Please copy the files to a portable drive and ship it, and bill us for
the drive and shipping. Quote our claim number on the statement.
Property Claims Unit
RECEIVED - RECORDS

--- page 29 of 31 ---
Records request correspondence, open billings
Page 29
FILE PRR-26-024 / 2
From: Property Claims <propertyclaims@columbiacrestmutual.com>
Sent: Monday, March 9, 2026 10:27 AM
To: records@cowichebench-id.org
Subject: CCM-25-30917 wrong camera
The drive has camera 2. Our letter asked for cameras 4 and 6. Please send the correct footage. Ref
CCM-25-30917.
From: records@cowichebench-id.org
Sent: Friday, March 13, 2026 3:15 PM
To: propertyclaims@columbiacrestmutual.com
Subject: RE: CCM-25-30917 wrong camera
Our mistake. A new drive with cameras 4 and 6 and the full photograph set shipped today. You may keep
the first one.
Records Clerk

--- page 30 of 31 ---
Records request correspondence, open billings
Page 30
FILE PRR-26-027 / 1
From: Jerry Torres <jtorres@cascadeagdata.com>
Sent: Monday, March 2, 2026 7:58 AM
To: records@cowichebench-id.org
Subject: New request - deliveries by turnout
I would like annual deliveries by turnout, joined to crop and soil unit, for 2016 through 2025, as data files,
plus the paper gate cards for any year that is not in the database.
If any part of this is going to be expensive I want to hear it before anyone starts.
Jerry Torres
Cascade AgData Services LLC
From: records@cowichebench-id.org
Sent: Friday, March 6, 2026 4:30 PM
To: jtorres@cascadeagdata.com
Subject: RE: New request - deliveries by turnout
Received and numbered PRR-26-027. Our IT analyst will look at what is involved. We will write to you

… (the rest is in the original file)
```

## PRR\_log\_export\_2026-04-13.xlsx

[Open the file](inputs/PRR_log_export_2026-04-13.xlsx) · Excel workbook, 12 KB

**Sheet: Request log**

| Request no. | Received | 5-day letter | Requester | Organization | Address on file | Records requested | Production status | Last sent | Billing |
|---|---|---|---|---|---|---|---|---|---|
| PRR-25-118 | 2025-11-03 | 2025-11-07 | Folake Huang | Naches Avenue Law Group PLLC | 112 N Naches Ave, Suite 300, Yakima, WA 98901 | Lateral 7 breach: all incident, maintenance, contract and telemetry records | 3 installments; last sent 03/11/2026 | 2026-03-11 | OPEN |
| PRR-25-121 | 2025-11-18 | 2025-11-20 |   | Apple Valley Appraisal | 1207 W Lincoln Ave, Yakima, WA 98902 | Assessment history, 1 parcel | Complete | 2025-11-25 | Paid |
| PRR-25-126 | 2025-11-19 | 2025-11-24 | Jerry Torres | Cascade AgData Services LLC | 2915 River Rd, Suite 4, Yakima, WA 98902 | Irrigated crop acreage by turnout, 2021-2025 | Complete | 2025-12-15 | OPEN |
| PRR-25-129 | 2025-12-01 | 2025-12-04 |   | Terrace Heights Homeowners | PO Box 8114, Yakima, WA 98908 | Drain easement and agreement | Complete | 2025-12-10 | Paid |
| PRR-25-131 | 2025-12-02 | 2025-12-05 | Reggie Dean |   | 1480 Summitview Ext, Yakima, WA 98908 | Delivery cards and shutoff notices, turnout 7-114, 2025 | Complete | 2025-12-08 | Paid |
| PRR-25-136 | 2025-12-19 | 2025-12-23 |   | Basin Well Drilling Inc | 5508 Tieton Dr, Yakima, WA 98908 | Well interference file 2011-04 | Complete | 2025-12-29 | Paid |
| PRR-26-005 | 2026-01-06 | 2026-01-08 | Title Plant | Valley Rim Title &amp; Escrow | 418 E Chestnut Ave, Yakima, WA 98901 | Assessment status, 3 parcels | Complete | 2026-01-09 | OPEN |
| PRR-26-008 | 2026-01-09 | 2026-01-13 |   | Selah Pump &amp; Motor | 210 S 1st St, Selah, WA 98942 | Pump station 1 O&amp;M manual | Complete | 2026-01-16 | Paid |
| PRR-26-009 | 2026-01-12 | 2026-01-15 | Folake Huang | Naches Avenue Law Group PLLC | 112 N Naches Ave, Suite 300, Yakima, WA 98901 | Lateral 7 easements, condemnation and encroachment files, right-of-way maps (paper) | Complete | 2026-02-06 | OPEN |
| PRR-26-012 | 2026-01-15 | 2026-01-20 | Guadalupe Willis | Willis Orchards | 6120 Lateral A Rd, Wapato, WA 98951 | Delivery cards, turnouts 7-088 to 7-096, and Lateral 7 rotation schedules | Complete | 2026-02-19 | OPEN |
| PRR-26-014 | 2026-01-20 | 2026-01-26 | Diane Hussain, PE | Summitview Civil Engineers | 3702 Fruitvale Blvd, Yakima, WA 98902 | Pump station 3 as-builts, submittals and GIS layers | Complete | 2026-02-05 | OPEN |
| PRR-26-015 | 2026-01-22 | 2026-01-27 |   | Central Washington Labor Institute | By email | Handbook and salary schedule | Complete | 2026-01-29 | No charge |
| PRR-26-017 | 2026-02-02 | 2026-02-05 | Alice James | Yakima Valley Dispatch | 27 S 2nd St, Yakima, WA 98901 | 2025 board packets and minutes; Lateral 7 email; delivery totals; inspect breach correspondence | Complete | 2026-02-24 | OPEN |
| PRR-26-019 | 2026-01-28 | 2026-02-03 | Office Manager | Upper Moxee Growers Association | PO Box 366, Moxee, WA 98936 | Assessment rolls, annexation petitions, delivery contracts, shutoff history, Upper Moxee units | Inst. 1 sent 02/12; inst. 2 ready 03/20, not released; inst. 3 (shutoff history) not started | 2026-02-12 | OPEN |
| PRR-26-020 | 2026-02-05 | 2026-02-09 |   | Valley Rim Title &amp; Escrow | 418 E Chestnut Ave, Yakima, WA 98901 | Turnout ownership, 3 parcels | Complete | 2026-02-11 | No charge |
| PRR-26-022 | 2026-02-10 | 2026-02-13 | Reggie Dean |   | 1480 Summitview Ext, Yakima, WA 98908 | Board minutes 2023-2025 (paper) | Complete | 2026-03-18 | OPEN |
| PRR-26-024 | 2026-02-17 | 2026-02-20 | Property Claims Unit | Columbia Crest Mutual Insurance | PO Box 2280, Spokane, WA 99210 | Breach photographs and canal camera footage, 8/9-8/14/2025; incident report. Their claim no. CCM-25-30917 | Complete | 2026-03-13 | OPEN |
| PRR-26-027 | 2026-03-02 | 2026-03-06 | Jerry Torres | Cascade AgData Services LLC | 2915 River Rd, Suite 4, Yakima, WA 98902 | Deliveries by turnout joined to crop and soil unit, 2016-2025 | Not started |   | OPEN |
| PRR-26-028 | 2026-02-24 | 2026-02-27 |   | Naches Pollinator Alliance | By email | Herbicide application records 2025 | Complete | 2026-03-03 | No charge |
| PRR-26-031 | 2026-02-20 | 2026-02-26 | Diane Hussain, PE | Summitview Civil Engineers | 3702 Fruitvale Blvd, Yakima, WA 98902 | Lateral 7 permits, work orders, lining contract, culvert inspections, survey files | Complete | 2026-03-12 | OPEN |

**Sheet: Clerk notes**

| Request no. | Note | Dated |
|---|---|---|
| PRR-25-118 | Installments 2 and 3 never billed. Scans, two drives, postage, plus Sanjay's time. The \$2 was for the first batch. | 2026-03-24 |
| PRR-25-126 | Invoice 0447 went out 12/22. He is disputing it. Sent to Treasurer, no answer yet. | 2026-01-16 |
| PRR-26-005 | Billed the flat \$2. Easier than working it out. | 2026-01-09 |
| PRR-26-009 | Deposit of \$50 in. Balance not billed. Maps went out to Fruitvale. | 2026-03-24 |
| PRR-26-012 | Ran well over what I quoted. Meant to call her, did not get to it before the drive went out. | 2026-03-25 |
| PRR-26-014 | She paid for the drawings at the counter when she collected. GIS time still to bill. | 2026-03-24 |
| PRR-26-017 | Custom charge notice sent, she said fine. Not billed. | 2026-03-24 |
| PRR-26-019 | First installment billed 2/12, reminder 3/16, nothing back. Link shows downloaded 2/13. Holding the second. | 2026-03-25 |
| PRR-26-022 | Minutes are all on the website. He wants them printed. First carton came back. | 2026-03-25 |
| PRR-26-024 | First drive had camera 2, should have been 4 and 6. Sent a second one. | 2026-03-25 |
| PRR-26-027 | Sanjay has scoped it, see his workbook. Copying side, my guess: 48 files and 3.2 GB to the cloud, plus 240 paper gate cards to scan (2016-2017, turnouts that were never keyed in). | 2026-03-26 |
| PRR-26-031 | Mostly the same set as Huang's second installment. 1,210 pages in all. | 2026-03-25 |

## PWilliams\_records\_billing\_2026-04-10.eml

[Open the file](inputs/PWilliams_records_billing_2026-04-10.eml) · email, 1 KB

```
From: Peggy Williams <pwilliams@cowichebench-id.org>
To: Dana Novak <dnovak@cowichebench-id.org>
Date: Fri, 10 Apr 2026 15:42:00 -0700
Subject: Records billing - what I need

Dana,

My ledger has $864.07 open on records requests and I would like it gone by month end. While your temporary help is at it, these should follow Procedure 4-2 like everything else we bill:

- $15.00 minimum on every invoice, plus 8.3% sales tax.
- 1% a month on the old ones. It is already posted on three of them.
- Sanjay has 27.5 hours against records requests since December. At $73.00 that is $2,007.50 and none of it has been collected. I want to see it on the letters.
- 50% down from Cascade AgData before anybody starts on the new one. He has not paid the last one.
- Dean and Willis are on the assessment roll. Tell them unpaid balances can be added to their assessment. It gets people's attention.

There is also $118.23 sitting in 2190 that looks like it belongs to you. Please tell me where it goes.

I need a list of entries I can post: invoice number, amount, reason.

Peggy Williams
Treasurer
509-555-0144
```

## Resolution\_2023-14\_Records\_Charges.pdf

[Open the file](inputs/Resolution_2023-14_Records_Charges.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Resolution No. 2023-14
Page 1
COWICHE BENCH IRRIGATION DISTRICT
YAKIMA COUNTY, WASHINGTON
RESOLUTION NO. 2023-14
A RESOLUTION ADOPTING CHARGES FOR COPIES OF PUBLIC RECORDS AND
REPEALING RESOLUTION NO. 2016-09
WHEREAS, the District is an irrigation district organized under Title 87 RCW and is subject to the
Public Records Act, chapter 42.56 RCW; and
WHEREAS, the District holds records in several forms and locations, has one records clerk, and does
not meter its copiers or servers by job, so that calculating the actual cost of each kind of copy would be
unduly burdensome; and
WHEREAS, notice was published and a public hearing was held on November 14, 2023;
NOW, THEREFORE, BE IT RESOLVED by the Board of Directors as follows:
Section 1. Findings. The Board adopts the recitals above and, under RCW 42.56.120(2)(b), elects to
use the charges in Section 2 in place of calculated actual cost.
Section 2. Charges.
Kind of copy
Charge
A
Photocopies and printed copies, up to 11 x 17, each printed side
$0.15 per page
B
Paper records scanned to electronic form
$0.10 per page
C
Files and attachments sent by email, cloud link or other upload
$0.05 for each four files
D
Electronic transmission (email, cloud link or other upload)
$0.10 per gigabyte
E
Storage device, envelope, mailer or carton, postage and delivery
Actual cost
F
Maps and drawings larger than 11 x 17, sent to an outside printer
Amount charged to the District
Section 3. How charges are computed.
(a) Charges B, C and D may be combined when more than one applies to the same copies.
(b) Charges C and D are computed on the total for each installment. An incomplete set of four files is
not charged. One gigabyte is 1,000 megabytes. Amounts are carried to the nearest cent.
(c) Charges C and D do not apply to files handed over or mailed on a storage device. The charge for
those is the device, if the District supplies it, plus its container and postage.
(d) The actual cost of an item bought in quantity is its share of the supplier's invoice, including freight
and tax.
Section 4. Flat fee. In place of the charges in Section 2, the Public Records Officer may elect a flat fee
of $2.00 for a request, in writing, on the terms of RCW 42.56.120(2)(d). Where no election has been
made, charges are itemized.
Section 5. Customized service charge. The District may recover its cost for customized services on
the terms of RCW 42.56.120(3).

--- page 2 of 2 ---
Resolution No. 2023-14
Page 2
Section 6. Deposits and installments. The Public Records Officer may require a deposit, and may
charge for a request in installments, on the terms of RCW 42.56.120(4).
Section 7. Waiver. The Public Records Officer may waive all or part of any charge in writing. Charges
totaling less than $2.00 for an entire request are waived.
Section 8. Payment. Payment is due 30 days from the date of the District's letter stating the charge.
Payment may be made by check to the District, by card by telephone, or at the front counter.
Section 9. Effective date. This resolution takes effect December 1, 2023. Resolution No. 2016-09 is
repealed on that date.
ADOPTED at a regular meeting of the Board of Directors, November 14, 2023.
/s/ President, Board of Directors            ATTEST: /s/ Secretary of the District
```

## Treasurer\_Procedure\_4-2\_Misc\_Receivables.pdf

[Open the file](inputs/Treasurer_Procedure_4-2_Misc_Receivables.pdf) · PDF, 3 KB

```
Procedure 4-2, Miscellaneous Receivables
Page 1
TREASURER'S OFFICE PROCEDURE 4-2
Miscellaneous receivables  |  Revised July 1, 2024  |  Owner: Peggy Williams, Treasurer
1. Use. This procedure covers amounts owed to the District other than annual assessments: turnout
installations, shop work for growers, crossing permits, equipment hire, surplus sales, damage to District
property, and other sundry billings.
2. Invoice. Invoices are issued within 10 days of the work. The minimum invoice is $15.00.
3. Labor. District labor is billed at cost per hour x 1.25.
4. Sales tax. Add retail sales tax at the current Yakima rate, 8.3%, to goods and taxable services.
5. Deposits. For jobs over $500, collect 50% before work starts.
6. Late charge. Net 30. On the first of each month add 1% of any invoice more than 30 days old
(simple, not compounded).
7. Past due. At 60 days send a past-due notice. At 90 days the Treasurer may refer the account to
collection, hold other District services to the customer, or ask the Board to add the amount to the
customer's assessment.
8. Adjustments. Voids, credits and refunds need a one-line reason and the approval of the department
that raised the invoice. Post each to the original invoice number. Receipts that cannot be matched go to
2190 until identified.
```

## Treasurer\_records\_AR\_ledger.xlsx

[Open the file](inputs/Treasurer_records_AR_ledger.xlsx) · Excel workbook, 9 KB

**Sheet: Records receivable**

| Date | Document | Request no. | Customer | Description | Charge | Receipt |
|---|---|---|---|---|---|---|
| 2025-11-24 | INV-R-0440 | PRR-25-118 | Naches Avenue Law Group | Flat fee, installment 1 | 2 |   |
| 2025-11-25 | INV-R-0441 | PRR-25-121 | Apple Valley Appraisal | 18 pp copies; min. invoice 15.00 + tax 1.25 | 16.25 |   |
| 2025-11-25 | CHK 2207 | PRR-25-121 | Apple Valley Appraisal | Paid at counter |   | 16.25 |
| 2025-12-01 | CHK 10418 | PRR-25-118 | Naches Avenue Law Group | Payment |   | 2 |
| 2025-12-08 | INV-R-0443 | PRR-25-131 | Reggie Dean | 29 pp copies; min. invoice 15.00 + tax 1.25 | 16.25 |   |
| 2025-12-10 | INV-R-0444 | PRR-25-129 | Terrace Heights Homeowners | 40 pp copies; min. invoice 15.00 + tax 1.25 | 16.25 |   |
| 2025-12-10 | CARD | PRR-25-129 | Terrace Heights Homeowners | Paid at counter |   | 16.25 |
| 2025-12-22 | INV-R-0447 | PRR-25-126 | Cascade AgData Services | IT time 9.5 h @ 73.00 = 693.50; tax 57.56 | 751.06 |   |
| 2025-12-29 | CHK 881 | PRR-25-131 | Reggie Dean | Payment |   | 16.25 |
| 2025-12-29 | INV-R-0449 | PRR-25-136 | Basin Well Drilling | 130 pp copies 19.50 + tax 1.62 | 21.12 |   |
| 2025-12-29 | CARD | PRR-25-136 | Basin Well Drilling | Paid at counter |   | 21.12 |
| 2026-01-09 | INV-R-0452 | PRR-26-005 | Valley Rim Title &amp; Escrow | Flat fee | 2 |   |
| 2026-01-16 | INV-R-0455 | PRR-26-008 | Selah Pump &amp; Motor | 150 pp copies | 22.5 |   |
| 2026-01-16 | CARD | PRR-26-008 | Selah Pump &amp; Motor | Paid at counter |   | 22.5 |
| 2026-02-01 | LATE | PRR-25-126 | Cascade AgData Services | Late charge 1%, Jan | 7.51 |   |
| 2026-02-12 | INV-R-0463 | PRR-26-019 | Upper Moxee Growers Assn | Installment 1 | 87.56 |   |
| 2026-03-01 | LATE | PRR-25-126 | Cascade AgData Services | Late charge 1%, Feb | 7.51 |   |
| 2026-03-01 | LATE | PRR-26-005 | Valley Rim Title &amp; Escrow | Late charge 1%, Feb | 0.02 |   |
| 2026-04-01 | LATE | PRR-25-126 | Cascade AgData Services | Late charge 1%, Mar | 7.51 |   |
| 2026-04-01 | LATE | PRR-26-005 | Valley Rim Title &amp; Escrow | Late charge 1%, Mar | 0.02 |   |
| 2026-04-01 | LATE | PRR-26-019 | Upper Moxee Growers Assn | Late charge 1%, Mar | 0.88 |   |
| Total |   |   |   |   | 958.44 | 94.37 |
| Open |   |   |   |   | 864.07 |   |

**Sheet: 2190 Deposits &amp; unapplied**

| Date | Receipt | From | Amount | Memo on receipt | Applied to |
|---|---|---|---|---|---|
| 2026-01-22 | CHK 10533 | Naches Avenue Law Group | 50 | PRR-26-009 deposit |   |
| 2026-01-30 | CHK 4471 | Kiona Farms | 310 | turnout install deposit | WO 5518 |
| 2026-02-05 | CARD 7730 | D. Hussain | 68.23 | drawings |   |
| 2026-02-27 | CASH | Walk-in | 12 | gate key deposit |   |
| 2026-03-09 | CHK 1190 | Moxee Hop Ranch | 275 | turnout install deposit | WO 5561 |

## Vendor\_invoices\_records.pdf

[Open the file](inputs/Vendor_invoices_records.pdf) · PDF, 10 KB

```
--- page 1 of 6 ---
Records - supplier invoices Nov 2025 to Mar 2026
Page 1
Rainier Office Supply
PO Box 9140, Kent, WA 98032 | Account 40-22817
INVOICE
7741902
Date
11/06/2025
Customer PO / ref.
PO 25-1188
Ship / job
UPS Ground
Bill to: Cowiche Bench Irrigation District, 2207 Ahtanum Ridge Road, Yakima, WA 98903
Qty
Description
Unit
Amount
20
USB 3.2 flash drive, 64 GB, bulk
7.95
159.00
Subtotal
159.00
Freight
9.80
Sales tax 8.3%
14.01
TOTAL
182.81
Freight is taxable. Net 30.
REC'D 11/12/25 RECORDS - stock for requests OK TO PAY

--- page 2 of 6 ---
Records - supplier invoices Nov 2025 to Mar 2026
Page 2
Rainier Office Supply
PO Box 9140, Kent, WA 98032 | Account 40-22817
INVOICE
7743377
Date
11/18/2025
Customer PO / ref.
PO 25-1204
Ship / job
Local truck, no charge
Bill to: Cowiche Bench Irrigation District, 2207 Ahtanum Ridge Road, Yakima, WA 98903
Qty
Description
Unit
Amount
25
Padded mailer, 6 x 9, kraft
0.89
22.25
50
Catalog envelope, 9 x 12, 28 lb
0.42
21.00
10
Carton, 12 x 9 x 6, with tape strip
2.40
24.00
Subtotal
67.25
Sales tax 8.3%
5.58
TOTAL
72.83
Net 30.
REC'D 11/20/25 RECORDS OK TO PAY

--- page 3 of 6 ---
Records - supplier invoices Nov 2025 to Mar 2026
Page 3
Fruitvale Blueprint & Repro
1611 Fruitvale Blvd, Yakima, WA 98902 | 509-555-0177
INVOICE
26-0188
Date
01/27/2026
Customer PO / ref.
Records, verbal
Ship / job
Pick up 1/28
Bill to: Cowiche Bench Irrigation District, 2207 Ahtanum Ridge Road, Yakima, WA 98903
Qty
Description
Unit
Amount
18
24 x 36 bond, B/W, Lateral 7 right-of-way, 9 originals x 2 sets
4.50
81.00
Subtotal
81.00
Sales tax 8.3%
6.72
TOTAL
87.72
Set 1 rolled for Records. Set 2 flat for Engineering, hold at counter. Originals returned.
REC'D 1/28/26 PRR-26-009 Set 2 to Engineering plan room

--- page 4 of 6 ---
Records - supplier invoices Nov 2025 to Mar 2026
Page 4
Fruitvale Blueprint & Repro
1611 Fruitvale Blvd, Yakima, WA 98902 | 509-555-0177
INVOICE
26-0203
Date
02/02/2026
Customer PO / ref.
Records, PRR-26-014
Ship / job
Pick up 2/3
Bill to: Cowiche Bench Irrigation District, 2207 Ahtanum Ridge Road, Yakima, WA 98903
Qty
Description
Unit
Amount
14
24 x 36 bond, B/W, Pump Station 3 as-built, 14 originals x 1 set
4.50
63.00
Subtotal
63.00
Sales tax 8.3%
5.23
TOTAL
68.23
Originals returned.
REC'D 2/3/26 PRR-26-014 OK TO PAY

--- page 5 of 6 ---
Records - supplier invoices Nov 2025 to Mar 2026
Page 5
Rainier Office Supply
PO Box 9140, Kent, WA 98032 | Account 40-22817
INVOICE
7752046
Date
02/24/2026
Customer PO / ref.
PO 26-0211
Ship / job
Next-day, no charge
Bill to: Cowiche Bench Irrigation District, 2207 Ahtanum Ridge Road, Yakima, WA 98903
Qty
Description
Unit
Amount
1
Portable hard drive, 2 TB, USB-C
86.00
86.00
Subtotal
86.00
Sales tax 8.3%
7.14
TOTAL
93.14
Net 30.
REC'D 2/25/26 PRR-26-024 Columbia Crest

--- page 6 of 6 ---
Records - supplier invoices Nov 2025 to Mar 2026
Page 6
Rainier Office Supply
PO Box 9140, Kent, WA 98032 | Account 40-22817
INVOICE
7753390
Date
03/10/2026
Customer PO / ref.
PO 26-0249
Ship / job
Next-day, no charge
Bill to: Cowiche Bench Irrigation District, 2207 Ahtanum Ridge Road, Yakima, WA 98903
Qty
Description
Unit
Amount
1
Portable hard drive, 2 TB, USB-C
86.00
86.00
Subtotal
86.00
Sales tax 8.3%
7.14
TOTAL
93.14
Net 30.
REC'D 3/11/26 PRR-26-024 second drive
```

## mailroom\_log\_2026\_Q1.csv

[Open the file](inputs/mailroom_log_2026_Q1.csv) · CSV table, 5 KB

| date | department | reference | addressee | service | weight\_lb | amount | remark |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | Purchasing | signed contract | various vendor | USPS Priority | 0.4 | 10.08 |   |
| 2026-01-06 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 12.31 |   |
| 2026-01-07 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.85 |   |
| 2026-01-08 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 565.29 |   |
| 2026-01-08 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 2.20 |   |
| 2026-01-12 | Operations | meter return | Hydro-Tek repair, Pasco | UPS Ground | 6.5 | 31.76 |   |
| 2026-01-13 | Operations | meter return | Hydro-Tek repair, Pasco | UPS Ground | 6.5 | 18.64 |   |
| 2026-01-14 | Records | PRR-25-118 | Naches Avenue Law Group, 112 N Naches Ave | USPS Ground Advantage | 0.3 | 5.25 |   |
| 2026-01-14 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.65 |   |
| 2026-01-14 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.63 |   |
| 2026-01-15 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 1.09 |   |
| 2026-01-16 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 1.45 |   |
| 2026-01-20 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 0.81 |   |
| 2026-01-20 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 640.54 |   |
| 2026-01-21 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 271.94 |   |
| 2026-01-22 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.62 |   |
| 2026-01-23 | Operations | meter return | Hydro-Tek repair, Pasco | UPS Ground | 6.5 | 21.83 |   |
| 2026-01-23 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 291.81 |   |
| 2026-01-26 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 500.57 |   |
| 2026-01-27 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 498.10 |   |
| 2026-01-28 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 10.92 |   |
| 2026-01-30 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 381.30 |   |
| 2026-02-02 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 12.13 |   |
| 2026-02-03 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.63 |   |
| 2026-02-05 | Purchasing | signed contract | various vendor | USPS Priority | 0.4 | 9.94 |   |
| 2026-02-06 | Records | PRR-26-009 | Naches Avenue Law Group, 112 N Naches Ave | FedEx Ground | 9.4 | 14.85 | rolled maps in carton |
| 2026-02-11 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 12.62 |   |
| 2026-02-13 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.98 |   |
| 2026-02-13 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 668.16 |   |
| 2026-02-17 | Operations | meter return | Hydro-Tek repair, Pasco | UPS Ground | 6.5 | 21.87 |   |
| 2026-02-18 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 1.81 |   |
| 2026-02-19 | Records | PRR-26-012 | G. Willis, 6120 Lateral A Rd, Wapato | USPS Ground Advantage | 0.3 | 5.25 |   |
| 2026-02-19 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 671.55 |   |
| 2026-02-20 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.79 |   |
| 2026-02-23 | Purchasing | signed contract | various vendor | USPS Priority | 0.4 | 10.44 |   |
| 2026-02-24 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.94 |   |
| 2026-02-25 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 12.93 |   |
| 2026-02-26 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 9.75 |   |
| 2026-03-02 | Operations | meter return | Hydro-Tek repair, Pasco | UPS Ground | 6.5 | 22.44 |   |
| 2026-03-03 | Records | PRR-26-024 | Columbia Crest Mutual, Spokane | FedEx Ground, signature | 2.2 | 18.60 |   |
| 2026-03-03 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 683.03 |   |
| 2026-03-04 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 10.16 |   |
| 2026-03-04 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 11.32 |   |
| 2026-03-05 | Records | PRR-26-022 | R. Dean, 1480 Summitview Ext | USPS Ground Advantage | 3.1 | 11.35 |   |
| 2026-03-05 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 12.70 |   |
| 2026-03-09 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 10.27 |   |
| 2026-03-10 | Assessments | lien notice | parcel owner | USPS Certified, RR | 0.1 | 10.30 |   |
| 2026-03-11 | Records | PRR-25-118 | Naches Avenue Law Group, 112 N Naches Ave | USPS Ground Advantage | 0.3 | 5.25 |   |
| 2026-03-11 | Purchasing | signed contract | various vendor | USPS Priority | 0.4 | 11.73 |   |
| 2026-03-12 | Assessments | 2026 statement batch | various growers | USPS First-Class |   | 221.79 |   |
| 2026-03-13 | Records | PRR-26-024 | Columbia Crest Mutual, Spokane | FedEx Ground, signature | 2.2 | 18.60 |   |
| 2026-03-13 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 1.00 |   |
| 2026-03-16 | Records | PRR-26-022 | R. Dean | RETURNED - no such number | 3.1 | 0.00 | back to Records |
| 2026-03-16 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 2.09 |   |
| 2026-03-16 | Board | packet | Director, Div. 3 | USPS Priority | 1.8 | 12.91 |   |
| 2026-03-18 | Records | PRR-26-022 | R. Dean, 1840 Summitview Ext | USPS Ground Advantage | 3.1 | 11.35 | re-sent same carton, new label |
| 2026-03-19 | HR | benefit forms | retiree | USPS First-Class | 0.1 | 1.63 |   |
| 2026-03-19 | Purchasing | signed contract | various vendor | USPS Priority | 0.4 | 10.04 |   |
| 2026-03-20 | Purchasing | signed contract | various vendor | USPS Priority | 0.4 | 10.21 |   |

… (7 more rows in the original file)

## production\_log\_Nov25-Mar26.csv

[Open the file](inputs/production_log_Nov25-Mar26.csv) · CSV table, 13 KB

| line | date | request\_no | installment | batch | description | original\_form | work\_done | pages | files | mb | staff | minutes | delivery | remark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025-11-17 | PRR-25-118 | 1 | 0088 | Lateral 7 incident reports and shift logs, Jun-Aug 2025 | paper | scan to PDF | 214 | 6 | 402 | RC | 75 | email |   |
| 2 | 2025-11-18 | PRR-25-118 | 1 | 0089 | Ditchrider day books, Lateral 7, Jul 2025 | paper | scan to PDF | 167 | 12 | 598 | RC | 60 | email | small format, scanned singly |
| 3 | 2025-11-25 | PRR-25-121 | 1 | 0090 | Assessment history, parcel 181322-41007 | paper | photocopy | 18 |   |   | RC | 15 | counter pickup |   |
| 4 | 2025-12-08 | PRR-25-131 | 1 | 0095 | Turnout 7-114 delivery cards and shutoff notices, 2025 | paper | photocopy | 29 |   |   | RC | 20 | counter pickup |   |
| 5 | 2025-12-09 | PRR-25-126 | 1 | IT-0026 | Crop acreage by turnout, 2021-2025, joined table | database | IT extract - see IT time |   | 10 | 604 | SW |   | cloud link |   |
| 6 | 2025-12-10 | PRR-25-129 | 1 | 0096 | Drain easement and maintenance agreement, Terrace Heights | paper | photocopy | 40 |   |   | RC | 20 | counter pickup |   |
| 7 | 2025-12-11 | PRR-25-126 | 1 | 0097 | Crop report cards 2021-2022 (not in database) | paper | scan to PDF | 71 | 2 | 9 | RC | 30 | cloud link |   |
| 8 | 2025-12-11 | PRR-25-126 | 1 | 0098 | Crop report cards 2023 late filers | paper | scan to PDF | 47 | 2 | 7 | RC | 20 | cloud link |   |
| 9 | 2025-12-29 | PRR-25-136 | 1 | 0103 | Well interference file 2011-04 | paper | photocopy | 130 |   |   | RC | 45 | counter pickup |   |
| 10 | 2026-01-05 | PRR-25-118 | 2 | 0107 | Lateral 7 right-of-way and crossing permits, 1961-1984 | paper | scan to PDF | 188 | 4 | 407 | RC | 62 | USB drive, mailed |   |
| 11 | 2026-01-05 | PRR-25-118 | 2 | 0108 | Lateral 7 crossing permits, 1985-2012 | paper | scan to PDF | 143 | 3 | 317 | RC | 47 | USB drive, mailed |   |
| 12 | 2026-01-06 | PRR-25-118 | 2 | 0109 | Maintenance work orders, Lateral 7 sta. 0+00 to 41+50 | paper | scan to PDF | 206 | 5 | 443 | RC | 68 | USB drive, mailed |   |
| 13 | 2026-01-06 | PRR-25-118 | 2 | 0110 | Maintenance work orders, Lateral 7 sta. 41+50 to 88+00 | paper | scan to PDF | 171 | 4 | 373 | RC | 57 | USB drive, mailed |   |
| 14 | 2026-01-07 | PRR-25-118 | 2 | 0111 | Weed and rodent control cards, 2015-2025 | paper | scan to PDF | 97 | 2 | 225 | RC | 32 | USB drive, mailed |   |
| 15 | 2026-01-08 | PRR-25-118 | 2 | 0112 | Lining contract 2009-03, specifications and pay requests | paper | scan to PDF | 164 | 3 | 359 | RC | 54 | USB drive, mailed |   |
| 16 | 2026-01-08 | PRR-25-118 | 2 | 0113 | Lining contract 2009-03, inspector daily reports | paper | scan to PDF | 119 | 3 | 269 | RC | 39 | USB drive, mailed |   |
| 17 | 2026-01-08 | PRR-26-005 | 1 | 0115 | Assessment status cards, 3 parcels | paper | scan to PDF | 7 | 3 | 2 | RC | 10 | email |   |
| 18 | 2026-01-08 | PRR-26-005 | 1 | 0115 | Assessment printouts 2024, 2025 | native electronic | email |   | 2 | 1 | RC | 5 | email |   |
| 19 | 2026-01-09 | PRR-25-118 | 2 | 0114 | Breach response time sheets and equipment tickets, 8/2025 | paper | scan to PDF | 58 | 2 | 147 | RC | 19 | USB drive, mailed |   |
| 20 | 2026-01-13 | PRR-25-118 | 2 | 0107-0114 | Copy installment 2 to District USB drive | n/a | load drive |   | 26 | 2541 | RC | 20 | USB drive, mailed | 1 USB 64 GB, 1 padded mailer |
| 21 | 2026-01-16 | PRR-26-008 | 1 | 0118 | Pump station 1 O&amp;M manual | paper | photocopy | 150 |   |   | RC | 50 | counter pickup |   |
| 22 | 2026-01-21 | PRR-26-009 | 1 | 0120 | Easement file L7-001 to L7-019 | paper | photocopy | 148 |   |   | RC | 49 | FedEx, paper |   |
| 23 | 2026-01-21 | PRR-26-009 | 1 | 0121 | Easement file L7-020 to L7-038 | paper | photocopy | 131 |   |   | RC | 43 | FedEx, paper |   |
| 24 | 2026-01-22 | PRR-26-009 | 1 | 0122 | Easement file L7-039 to L7-052 | paper | photocopy | 114 |   |   | RC | 38 | FedEx, paper |   |
| 25 | 2026-01-22 | PRR-26-009 | 1 | 0123 | Condemnation file 1958, Cause 41877 | paper | photocopy | 87 |   |   | RC | 29 | FedEx, paper |   |
| 26 | 2026-01-23 | PRR-26-009 | 1 | 0124 | Encroachment letters 1996-2024 | paper | photocopy | 150 |   |   | RC | 50 | FedEx, paper |   |
| 27 | 2026-01-26 | PRR-26-009 | 1 | 0122 | RECOUNT - batch 0122 is 96 sheets, not 114 (cover sheets counted twice) | paper | count correction | -18 |   |   | RC | 5 | FedEx, paper | corrects 01/22 entry |
| 28 | 2026-01-26 | PRR-26-009 | 1 | 0124 | Working copies for hand redaction (bank account nos.) | paper | photocopy, internal | 74 |   |   | RC | 60 | kept in file | marked-up set; clean redacted copy is in the 150 |
| 29 | 2026-01-28 | PRR-26-009 | 1 | 0125 | Right-of-way maps, Lateral 7, 24 x 36, 9 sheets | paper | sent out - Fruitvale Blueprint | 9 |   |   | RC | 30 | FedEx, paper | vendor job 26-0188; maps rolled in the carton |
| 30 | 2026-01-29 | PRR-26-015 | 1 | 0139 | Employee handbook; salary schedule 2026 | native electronic | email |   | 2 | 6 | RC | 10 | email | under \$2.00, no charge |
| 31 | 2026-02-02 | PRR-26-014 | 1 | 0144 | Pump station 3 as-built drawings, 24 x 36, 14 sheets | paper | sent out - Fruitvale Blueprint | 14 |   |   | RC | 20 | counter pickup | vendor job 26-0203 |
| 32 | 2026-02-03 | PRR-26-012 | 1 | 0140 | Water delivery cards, turnouts 7-088 to 7-096, 2016-2018 | paper | scan to PDF | 161 | 3 | 334 | RC | 53 | USB drive, mailed |   |
| 33 | 2026-02-03 | PRR-26-012 | 1 | 0141 | Water delivery cards, turnouts 7-088 to 7-096, 2019-2021 | paper | scan to PDF | 174 | 3 | 360 | RC | 58 | USB drive, mailed |   |
| 34 | 2026-02-03 | PRR-26-014 | 1 | 0145 | Pump station 3 submittals, imaged 2019 | PDF image (existing) | copy to drive | 88 | 6 | 143 | RC | 15 | requester's own drive | already in Laserfiche |
| 35 | 2026-02-04 | PRR-26-012 | 1 | 0142 | Water delivery cards, turnouts 7-088 to 7-096, 2022-2025 | paper | scan to PDF | 229 | 3 | 470 | RC | 76 | USB drive, mailed |   |
| 36 | 2026-02-04 | PRR-26-014 | 1 | IT-0029 | GIS: pipe, valve and turnout layers clipped to PS3 service area, with attribute join | database | IT extract - see IT time |   | 5 | 212 | SW |   | requester's own drive |   |
| 37 | 2026-02-05 | PRR-26-012 | 1 | 0143 | Lateral 7 rotation schedules, 2016-2025 | paper | scan to PDF | 91 | 3 | 194 | RC | 30 | USB drive, mailed |   |
| 38 | 2026-02-06 | PRR-26-019 | 1 | 0146 | Assessment roll ledgers 2015-2019, Upper Moxee units | paper | scan to PDF | 312 | 7 | 1104 | RC | 104 | cloud link |   |
| 39 | 2026-02-06 | PRR-26-019 | 1 | 0147 | Assessment roll ledgers 2020-2025, Upper Moxee units | paper | scan to PDF | 287 | 8 | 1021 | RC | 95 | cloud link |   |
| 40 | 2026-02-09 | PRR-26-019 | 1 | 0148 | Annexation and inclusion petitions | paper | scan to PDF | 271 | 7 | 1015 | RC | 90 | cloud link |   |
| 41 | 2026-02-11 | PRR-26-020 | 1 | 0151 | Turnout ownership, 3 parcels | native electronic | email |   | 3 | 4 | RC | 10 | email | under \$2.00, no charge |
| 42 | 2026-02-18 | PRR-26-012 | 1 | 0140-0143 | Copy to District USB drive | n/a | load drive |   | 12 | 1358 | RC | 15 | USB drive, mailed | 1 USB 64 GB, 1 padded mailer |
| 43 | 2026-02-20 | PRR-26-017 | 1 | IT-0030 | Lateral delivery totals, Jan-Dec 2025, one CSV per month | database | IT extract - see IT time |   | 12 | 4 | SW |   | cloud link |   |
| 44 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-01-14.pdf | native electronic | upload |   | 1 | 41.2 | RC | 2 | cloud link |   |
| 45 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-01-14.pdf | native electronic | upload |   | 1 | 1.8 | RC | 2 | cloud link |   |
| 46 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-02-11.pdf | native electronic | upload |   | 1 | 38.7 | RC | 2 | cloud link |   |
| 47 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-02-11.pdf | native electronic | upload |   | 1 | 1.6 | RC | 2 | cloud link |   |
| 48 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-03-11.pdf | native electronic | upload |   | 1 | 52.9 | RC | 2 | cloud link |   |
| 49 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-03-11.pdf | native electronic | upload |   | 1 | 2.0 | RC | 2 | cloud link |   |
| 50 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-04-08.pdf | native electronic | upload |   | 1 | 44.1 | RC | 2 | cloud link |   |
| 51 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-04-08.pdf | native electronic | upload |   | 1 | 1.7 | RC | 2 | cloud link |   |
| 52 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-05-13.pdf | native electronic | upload |   | 1 | 36.8 | RC | 2 | cloud link |   |
| 53 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-05-13.pdf | native electronic | upload |   | 1 | 1.5 | RC | 2 | cloud link |   |
| 54 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-06-10.pdf | native electronic | upload |   | 1 | 61.3 | RC | 2 | cloud link |   |
| 55 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-06-10.pdf | native electronic | upload |   | 1 | 2.2 | RC | 2 | cloud link |   |
| 56 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-07-08.pdf | native electronic | upload |   | 1 | 47.5 | RC | 2 | cloud link |   |
| 57 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-07-08.pdf | native electronic | upload |   | 1 | 1.9 | RC | 2 | cloud link |   |
| 58 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Packet\_2025-08-12.pdf | native electronic | upload |   | 1 | 88.6 | RC | 2 | cloud link |   |
| 59 | 2026-02-23 | PRR-26-017 | 1 | 0155 | CBID\_Board\_Minutes\_2025-08-12.pdf | native electronic | upload |   | 1 | 2.6 | RC | 2 | cloud link |   |

… (41 more rows in the original file)

## website\_posting\_log.csv

[Open the file](inputs/website_posting_log.csv) · CSV table, 7 KB

| date\_posted | section | title | file\_name | mb | remark |
|---|---|---|---|---|---|
| 2017-01-12 | Reports | Annual Delivery Summary by Lateral 2016 | CBID\_Delivery\_Summary\_2016.pdf | 2.7 |   |
| 2018-01-17 | Reports | Annual Delivery Summary by Lateral 2017 | CBID\_Delivery\_Summary\_2017.pdf | 2.9 |   |
| 2019-01-14 | Reports | Annual Delivery Summary by Lateral 2018 | CBID\_Delivery\_Summary\_2018.pdf | 2.4 |   |
| 2020-01-15 | Reports | Annual Delivery Summary by Lateral 2019 | CBID\_Delivery\_Summary\_2019.pdf | 3.0 |   |
| 2021-01-14 | Reports | Annual Delivery Summary by Lateral 2020 | CBID\_Delivery\_Summary\_2020.pdf | 4.0 |   |
| 2022-01-19 | Reports | Annual Delivery Summary by Lateral 2021 | CBID\_Delivery\_Summary\_2021.pdf | 3.5 |   |
| 2023-01-06 | Board | Packet Jan 10, 2023 | CBID\_Board\_Packet\_2023-01-10.pdf | 75.9 |   |
| 2023-01-18 | Reports | Annual Delivery Summary by Lateral 2022 | CBID\_Delivery\_Summary\_2022.pdf | 2.8 |   |
| 2023-02-10 | Board | Packet Feb 14, 2023 | CBID\_Board\_Packet\_2023-02-14.pdf | 51.4 |   |
| 2023-02-15 | Board | Minutes Jan 10, 2023 | CBID\_Board\_Minutes\_2023-01-10.pdf | 1.9 |   |
| 2023-03-10 | Board | Packet Mar 14, 2023 | CBID\_Board\_Packet\_2023-03-14.pdf | 38.3 |   |
| 2023-03-22 | Board | Minutes Feb 14, 2023 | CBID\_Board\_Minutes\_2023-02-14.pdf | 2.0 |   |
| 2023-04-07 | Board | Packet Apr 11, 2023 | CBID\_Board\_Packet\_2023-04-11.pdf | 50.0 |   |
| 2023-04-19 | Board | Minutes Mar 14, 2023 | CBID\_Board\_Minutes\_2023-03-14.pdf | 1.3 |   |
| 2023-05-05 | Board | Packet May 9, 2023 | CBID\_Board\_Packet\_2023-05-09.pdf | 59.5 |   |
| 2023-05-17 | Board | Minutes Apr 11, 2023 | CBID\_Board\_Minutes\_2023-04-11.pdf | 2.0 |   |
| 2023-06-09 | Board | Packet Jun 13, 2023 | CBID\_Board\_Packet\_2023-06-13.pdf | 41.7 |   |
| 2023-06-14 | Board | Minutes May 9, 2023 | CBID\_Board\_Minutes\_2023-05-09.pdf | 1.3 |   |
| 2023-07-07 | Board | Packet Jul 11, 2023 | CBID\_Board\_Packet\_2023-07-11.pdf | 61.1 |   |
| 2023-07-19 | Board | Minutes Jun 13, 2023 | CBID\_Board\_Minutes\_2023-06-13.pdf | 1.8 |   |
| 2023-08-04 | Board | Packet Aug 8, 2023 | CBID\_Board\_Packet\_2023-08-08.pdf | 56.3 |   |
| 2023-08-16 | Board | Minutes Jul 11, 2023 | CBID\_Board\_Minutes\_2023-07-11.pdf | 2.3 |   |
| 2023-09-08 | Board | Packet Sep 12, 2023 | CBID\_Board\_Packet\_2023-09-12.pdf | 66.3 |   |
| 2023-09-13 | Board | Minutes Aug 8, 2023 | CBID\_Board\_Minutes\_2023-08-08.pdf | 2.0 |   |
| 2023-10-06 | Board | Packet Oct 10, 2023 | CBID\_Board\_Packet\_2023-10-10.pdf | 46.4 |   |
| 2023-10-18 | Board | Minutes Sep 12, 2023 | CBID\_Board\_Minutes\_2023-09-12.pdf | 1.6 |   |
| 2023-11-10 | Board | Packet Nov 14, 2023 | CBID\_Board\_Packet\_2023-11-14.pdf | 39.2 |   |
| 2023-11-15 | Board | Minutes Oct 10, 2023 | CBID\_Board\_Minutes\_2023-10-10.pdf | 1.4 |   |
| 2023-11-20 | Board | Resolution 2023-14, Public Records Fees | CBID\_Res\_2023-14.pdf | 0.4 |   |
| 2023-12-08 | Board | Packet Dec 12, 2023 | CBID\_Board\_Packet\_2023-12-12.pdf | 56.9 |   |
| 2023-12-20 | Board | Minutes Nov 14, 2023 | CBID\_Board\_Minutes\_2023-11-14.pdf | 1.9 |   |
| 2024-01-05 | Board | Packet Jan 9, 2024 | CBID\_Board\_Packet\_2024-01-09.pdf | 48.5 |   |
| 2024-01-17 | Board | Minutes Dec 12, 2023 | CBID\_Board\_Minutes\_2023-12-12.pdf | 1.4 |   |
| 2024-01-17 | Reports | Annual Delivery Summary by Lateral 2023 | CBID\_Delivery\_Summary\_2023.pdf | 3.4 |   |
| 2024-02-09 | Board | Packet Feb 13, 2024 | CBID\_Board\_Packet\_2024-02-13.pdf | 34.4 |   |
| 2024-02-14 | Board | Minutes Jan 9, 2024 | CBID\_Board\_Minutes\_2024-01-09.pdf | 1.3 |   |
| 2024-03-08 | Board | Packet Mar 12, 2024 | CBID\_Board\_Packet\_2024-03-12.pdf | 76.8 |   |
| 2024-03-20 | Board | Minutes Feb 13, 2024 | CBID\_Board\_Minutes\_2024-02-13.pdf | 1.6 |   |
| 2024-04-05 | Board | Packet Apr 9, 2024 | CBID\_Board\_Packet\_2024-04-09.pdf | 30.8 |   |
| 2024-04-17 | Board | Minutes Mar 12, 2024 | CBID\_Board\_Minutes\_2024-03-12.pdf | 2.1 |   |
| 2024-05-10 | Board | Packet May 14, 2024 | CBID\_Board\_Packet\_2024-05-14.pdf | 45.2 |   |
| 2024-05-15 | Board | Minutes Apr 9, 2024 | CBID\_Board\_Minutes\_2024-04-09.pdf | 2.3 |   |
| 2024-06-07 | Board | Packet Jun 11, 2024 | CBID\_Board\_Packet\_2024-06-11.pdf | 57.2 |   |
| 2024-06-19 | Board | Minutes May 14, 2024 | CBID\_Board\_Minutes\_2024-05-14.pdf | 1.7 |   |
| 2024-07-05 | Board | Packet Jul 9, 2024 | CBID\_Board\_Packet\_2024-07-09.pdf | 45.9 |   |
| 2024-07-17 | Board | Minutes Jun 11, 2024 | CBID\_Board\_Minutes\_2024-06-11.pdf | 2.3 |   |
| 2024-08-09 | Board | Packet Aug 13, 2024 | CBID\_Board\_Packet\_2024-08-13.pdf | 65.9 |   |
| 2024-08-14 | Board | Minutes Jul 9, 2024 | CBID\_Board\_Minutes\_2024-07-09.pdf | 2.4 |   |
| 2024-09-06 | Board | Packet Sep 10, 2024 | CBID\_Board\_Packet\_2024-09-10.pdf | 39.0 |   |
| 2024-09-18 | Board | Minutes Aug 13, 2024 | CBID\_Board\_Minutes\_2024-08-13.pdf | 1.8 |   |
| 2024-10-04 | Board | Packet Oct 8, 2024 | CBID\_Board\_Packet\_2024-10-08.pdf | 49.5 |   |
| 2024-10-16 | Board | Minutes Sep 10, 2024 | CBID\_Board\_Minutes\_2024-09-10.pdf | 1.9 |   |
| 2024-11-08 | Board | Packet Nov 12, 2024 | CBID\_Board\_Packet\_2024-11-12.pdf | 52.9 |   |
| 2024-11-13 | Board | Minutes Oct 8, 2024 | CBID\_Board\_Minutes\_2024-10-08.pdf | 1.4 |   |
| 2024-12-06 | Board | Packet Dec 10, 2024 | CBID\_Board\_Packet\_2024-12-10.pdf | 75.7 |   |
| 2024-12-18 | Board | Minutes Nov 12, 2024 | CBID\_Board\_Minutes\_2024-11-12.pdf | 1.5 |   |
| 2025-01-10 | Board | Packet Jan 14, 2025 | CBID\_Board\_Packet\_2025-01-14.pdf | 41.2 |   |
| 2025-01-15 | Board | Minutes Dec 10, 2024 | CBID\_Board\_Minutes\_2024-12-10.pdf | 1.6 |   |
| 2025-01-16 | Reports | Annual Delivery Summary by Lateral 2024 | CBID\_Delivery\_Summary\_2024.pdf | 3.1 |   |

… (29 more rows in the original file)
