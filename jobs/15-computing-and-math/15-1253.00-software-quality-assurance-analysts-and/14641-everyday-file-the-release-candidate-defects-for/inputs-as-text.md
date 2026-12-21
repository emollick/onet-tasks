# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RD\_bugs\_export\_2026-02-13.csv

[Open the file](inputs/RD_bugs_export_2026-02-13.csv) · CSV table, 13 KB

| Key | Summary | Type | Status | Severity | Component | Affects Version | Fix Version | Reporter | Assignee | Created | Updated | Description | Last Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RD-3263 | Support: portal shows prices without tax note | Bug | Open | S4 | Portal | 7.3.2 |   | Support Desk | Floyd Harris | 2026-02-09 | 2026-02-12 | Tonawanda site wants plus tax next to the price. Support ticket 58260. |   |
| RD-3259 | Support: receipt reprint uses today's date | Bug | Open | S3 | Register | 7.3.2 |   | Support Desk | Melissa Larson | 2026-02-05 | 2026-02-12 | Reprint of an old sale shows today at the top. Support ticket 58237. |   |
| RD-3252 | Support: customer search misses names with an apostrophe | Bug | Open | S3 | Setup | 7.3.2 |   | Support Desk | Wei Richardson | 2026-02-03 | 2026-02-11 | O'Brien is found with OBrien only. Support ticket 58190. |   |
| RD-3247 | Support: bulk email sends to inactive customers | Bug | Open | S3 | Integrations | 7.3.2 |   | Support Desk | Carmen Fontenot | 2026-01-30 | 2026-02-07 | Support ticket 58114, Olean site. |   |
| RD-3240 | Contract deposit is not credited on the first invoice | Bug | Resolved | S2 | Billing | 7.4.0-rc1 | 7.4.0-rc2 | Austin Spencer | Melissa Larson | 2026-01-28 | 2026-02-09 | Deposit recorded on a seasonal contract does not come off the first invoice. Contract C-1162, \$400.00 deposit, invoice shows Deposit applied \$0.00. | Melissa Larson 2026-02-09: fixed in rc2, deposit is applied when the first invoice is generated. Ready for retest. |
| RD-3233 | rc1: age range not shown on program page | Bug | Closed | S4 | Registration | 7.4.0-rc1 | 7.4.0-rc2 | Winona Mendez | Floyd Harris | 2026-01-27 | 2026-02-08 |   |   |
| RD-3228 | rc1: policy text missing on the cancel page | Bug | Closed | S4 | Portal | 7.4.0-rc1 | 7.4.0-rc2 | Austin Spencer | Floyd Harris | 2026-01-26 | 2026-02-05 | Facility policy is set up in Setup, page shows an empty line. |   |
| RD-3223 | rc1: two-rink contract totals only the first rink | Bug | Closed | S2 | Contracts | 7.4.0-rc1 | 7.4.0-rc2 | Austin Spencer | Wei Richardson | 2026-01-22 | 2026-02-03 | Total hours leave out rink B. | Wei Richardson 2026-02-03: total adds all rinks. Verified. |
| RD-3219 | rc1: row menu on invoice list opens off screen | Bug | Closed | S4 | Billing | 7.4.0-rc1 | 7.4.0-rc2 | Winona Mendez | Melissa Larson | 2026-01-22 | 2026-02-06 | Last row on the page, menu is cut off at the bottom. |   |
| RD-3216 | rc1: lobby display shows yesterday's games after midnight | Bug | Closed | S3 | Displays | 7.4.0-rc1 | 7.4.0-rc2 | Austin Spencer | Carmen Fontenot | 2026-01-21 | 2026-02-05 | Date does not roll over until the page is opened again. | Carmen Fontenot 2026-02-05: list is rebuilt at midnight. |
| RD-3211 | rc1: lobby display font too small at 1080p | Bug | Closed | S4 | Displays | 7.4.0-rc1 | 7.4.0-rc2 | Austin Spencer | Carmen Fontenot | 2026-01-20 | 2026-02-10 | Cannot be read from the lobby bench. | Carmen Fontenot 2026-02-04: font is bigger. Looks good, Austin Spencer 2026-02-10. |
| RD-3202 | Contract PDF logo stretched | Bug | Open | S4 | Contracts | 7.3.2 |   | Austin Spencer | Wei Richardson | 2026-01-14 | 2026-01-23 | Square logos come out wide at the top of page 1. |   |
| RD-3195 | Class with no instructor crashes the instructor schedule | Bug | Closed | S3 | Registration | 7.3.2 | 7.4.0-rc1 | Winona Mendez | Floyd Harris | 2026-01-12 | 2026-01-16 |   |   |
| RD-3188 | Safari: dragged booking goes back to its old time | Bug | In Progress | S3 | Calendar | 7.3.2 |   | Winona Mendez | Wei Richardson | 2026-01-08 | 2026-01-27 | Day view in Safari on macOS. Drag a booking, let go, it returns to where it was. No error on screen. Chrome and Edge are fine. Editing the time in the form works. | Wei Richardson 2026-01-27: can reproduce on Safari 26.2. Aiming for 7.4.1. |
| RD-3181 | Year to date total wrong in the first week of January | Bug | Closed | S3 | Reports | 7.3.2 | 7.4.0-rc2 | Austin Spencer | Carmen Fontenot | 2026-01-07 | 2026-02-05 | Uses ISO year, so Jan 1 to Jan 4 count in 2025. | Carmen Fontenot 2026-02-05: uses calendar year now. Verified in rc2 smoke test. |
| RD-3174 | Saved card: expired card gives a blank page | Bug | Closed | S2 | Portal | 7.3.2 | 7.4.0-rc1 | Austin Spencer | Floyd Harris | 2026-01-06 | 2026-01-16 | Should say the card has expired and ask for another. |   |
| RD-3167 | Public skate count can go below zero | Bug | Closed | S3 | Register | 7.3.2 | 7.4.0-rc1 | Austin Spencer | Melissa Larson | 2026-01-05 | 2026-01-16 | Refund more tickets than sold today, count shows -2. |   |
| RD-3160 | Blackout dates not copied to the new year | Bug | Open | S3 | Setup | 7.3.2 |   | Austin Spencer | Wei Richardson | 2025-12-22 | 2025-12-23 | Holiday list has to be typed again each year. |   |
| RD-3153 | Low stock warning shows for services | Bug | Open | S4 | Register | 7.3.2 |   | Austin Spencer | Melissa Larson | 2025-12-18 | 2025-12-22 | Sharpening is a service and has no stock. |   |
| RD-3146 | Skate size report counts returns as rentals | Bug | Open | S3 | Reports | 7.3.2 |   | Austin Spencer | Carmen Fontenot | 2025-12-17 | 2025-12-27 |   |   |
| RD-3139 | E-signature link expires after one hour | Bug | Closed | S3 | Contracts | 7.3.2 | 7.4.0-rc1 | Winona Mendez | Wei Richardson | 2025-12-15 | 2026-01-17 | Customers open the email next day and cannot sign. Should be 14 days. |   |
| RD-3131 | Portal receipt shows booking time without AM/PM | Bug | Closed | S4 | Portal | 7.3.2 | 7.4.0-rc1 | Austin Spencer | Floyd Harris | 2025-12-11 | 2026-01-17 |   |   |
| RD-3124 | Void reason not saved from the invoice page | Bug | Closed | S3 | Billing | 7.3.2 | 7.4.0-rc1 | Austin Spencer | Melissa Larson | 2025-12-10 | 2026-01-20 | Reason typed by a manager on the invoice page is blank in the audit log. | Melissa Larson 2026-01-20: saved now. Verified in rc1. |
| RD-3117 | Booking history shows user ID in place of name | Bug | Closed | S4 | Calendar | 7.3.2 | 7.4.0-rc1 | Winona Mendez | Wei Richardson | 2025-12-08 | 2026-01-18 |   |   |
| RD-3109 | Instructor cannot see own classes on a tablet | Bug | Open | S3 | Registration | 7.3.2 |   | Austin Spencer | Floyd Harris | 2025-12-04 | 2025-12-05 | Menu is cut off on an 8 inch Android tablet. |   |
| RD-3102 | Accounting export: comma in customer name shifts the columns | Bug | Open | S3 | Integrations | 7.3.2 |   | Winona Mendez | Carmen Fontenot | 2025-12-03 | 2025-12-11 | Customer names with a comma are written without quotes, so the amount lands in the Memo column. Found with Clarence Youth Hockey, Inc. Workaround: take the comma out of the customer name. | Carmen Fontenot 2025-12-11: will move this file to the same writer the roster export uses. Not scheduled yet. |
| RD-3096 | Revenue report: date picker will not go before 2024 | Bug | Open | S4 | Reports | 7.3.2 |   | Winona Mendez | Carmen Fontenot | 2025-12-02 | 2025-12-13 |   |   |
| RD-3091 | Invoice email goes out without the PDF for long names | Bug | Closed | S2 | Integrations | 7.3.2 | 7.4.0-rc1 | Austin Spencer | Carmen Fontenot | 2025-12-01 | 2026-01-17 | File name over 100 characters, attachment dropped with no warning. |   |
| RD-3084 | Drawer count will not take more than 99 quarters | Bug | Closed | S4 | Register | 7.3.2 | 7.4.0-rc1 | Winona Mendez | Melissa Larson | 2025-11-25 | 2026-01-18 |   |   |
| RD-3077 | Class card shows the wrong rink after a move | Bug | Closed | S3 | Registration | 7.3.2 | 7.4.0-rc1 | Winona Mendez | Floyd Harris | 2025-11-24 | 2026-01-19 | Class moved from A to B, portal card still says A. |   |
| RD-3069 | Discount box accepts a minus number | Bug | Closed | S3 | Billing | 7.3.2 | 7.4.0-rc1 | Austin Spencer | Melissa Larson | 2025-11-20 | 2026-01-20 | -10% adds to the invoice. |   |
| RD-3062 | Contract list filter forgets the season | Bug | Open | S4 | Contracts | 7.3.2 |   | Austin Spencer | Wei Richardson | 2025-11-18 | 2025-11-28 | Filter goes back to All when you open a contract and come back. |   |
| RD-3055 | Credit card fee line not translated on French portal | Bug | Open | S4 | Portal | 7.3.1 |   | Austin Spencer | Floyd Harris | 2025-11-13 | 2025-11-20 | Reported by the Fort Erie site. |   |
| RD-3047 | Accounting export skips invoices dated on the last day | Bug | Closed | S2 | Integrations | 7.3.1 | 7.3.2 | Winona Mendez | Carmen Fontenot | 2025-11-11 | 2025-11-15 | Export Oct 1 to Oct 31 leaves out Oct 31. |   |
| RD-3040 | Password rules text does not match the rule | Bug | Open | S4 | Setup | 7.3.1 |   | Austin Spencer | Wei Richardson | 2025-11-06 | 2025-11-08 | Page says 8 characters, system wants 10. |   |
| RD-3033 | Zamboni blocks do not print on the day sheet | Bug | Open | S3 | Calendar | 7.3.1 |   | Austin Spencer | Wei Richardson | 2025-11-04 | 2025-11-15 | Grey blocks are on screen, not on the printed day sheet. |   |
| RD-3025 | Error when a customer email has a plus sign | Bug | Closed | S3 | Portal | 7.3.1 | 7.3.2 | Austin Spencer | Floyd Harris | 2025-10-30 | 2025-11-16 | name+rink@ is refused as not valid. |   |
| RD-3018 | Adult league registration asks for a guardian | Bug | Closed | S3 | Registration | 7.3.1 | 7.3.2 | Winona Mendez | Floyd Harris | 2025-10-28 | 2025-11-17 | Guardian name is required even when the skater is over 18. |   |
| RD-3011 | Tax summary report repeats exempt customers | Bug | Closed | S3 | Reports | 7.3.1 | 7.3.2 | Winona Mendez | Carmen Fontenot | 2025-10-23 | 2025-11-14 | Exempt customers are listed once for each invoice line. |   |
| RD-3004 | Sharpening ticket number resets at midnight | Bug | Open | S3 | Register | 7.3.1 |   | Austin Spencer | Melissa Larson | 2025-10-21 | 2025-10-28 | Two tickets with number 1 in the same shop. |   |
| RD-2996 | Contract renewal copies last year's dates | Bug | Closed | S2 | Contracts | 7.3.0 | 7.3.1 | Austin Spencer | Wei Richardson | 2025-10-16 | 2025-10-16 | Renew for 2026 keeps 2025 dates on the schedule. |   |
| RD-2988 | Portal calendar starts on Monday for US sites | Bug | Closed | S4 | Portal | 7.3.0 | 7.3.1 | Winona Mendez | Floyd Harris | 2025-10-14 | 2025-10-18 |   |   |
| RD-2981 | Invoice list slow with more than 5,000 invoices | Bug | Closed | S3 | Billing | 7.3.0 | 7.3.2 | Winona Mendez | Melissa Larson | 2025-10-08 | 2025-11-17 | Takes 12 to 15 seconds for the two largest sites. |   |
| RD-2975 | Statement total ignores credit notes | Bug | Closed | S2 | Billing | 7.3.0 | 7.3.1 | Austin Spencer | Melissa Larson | 2025-10-07 | 2025-10-18 | Customer statement shows the credit note but the total is not reduced. |   |
| RD-2968 | Class roster export has no header row | Bug | Closed | S3 | Registration | 7.3.0 | 7.3.1 | Austin Spencer | Floyd Harris | 2025-10-03 | 2025-10-17 |   |   |
| RD-2962 | Series edit changes past bookings too | Bug | Closed | S2 | Calendar | 7.3.0 | 7.3.1 | Austin Spencer | Wei Richardson | 2025-10-02 | 2025-10-19 | Edit series, this and future, also rewrites the weeks already played. |   |
| RD-2955 | Barcode scanner adds an Enter in the customer search | Bug | Open | S4 | Register | 7.2.1 |   | Austin Spencer | Melissa Larson | 2025-09-29 | 2025-10-11 | Search runs before the code is complete on the Zebra scanner. |   |
| RD-2948 | Locker room list sorts 10 before 2 | Bug | Closed | S4 | Displays | 7.2.1 | 7.3.0 | Austin Spencer | Carmen Fontenot | 2025-09-24 | 2025-09-29 | Rooms sort as text. |   |
| RD-2941 | Late fee runs twice if the job is started by hand | Bug | Closed | S2 | Billing | 7.2.1 | 7.3.0 | Winona Mendez | Melissa Larson | 2025-09-22 | 2025-09-26 | Nightly job and manual run on the same day both add a line. |   |
| RD-2933 | Cannot remove a saved card | Bug | Closed | S3 | Portal | 7.2.1 | 7.3.0 | Austin Spencer | Floyd Harris | 2025-09-17 | 2025-09-28 | Remove gives no response. Customer asked support to do it. |   |
| RD-2926 | Sales summary misses sales after 11 PM | Bug | Closed | S2 | Reports | 7.2.1 | 7.3.0 | Austin Spencer | Carmen Fontenot | 2025-09-15 | 2025-09-26 | Register sales from 11:00 PM to midnight are left off the day. |   |
| RD-2919 | Email template editor loses line breaks | Bug | Closed | S4 | Setup | 7.2.1 | 7.3.0 | Winona Mendez | Wei Richardson | 2025-09-10 | 2025-09-28 |   |   |
| RD-2911 | Portal shows closed surfaces as open | Bug | Closed | S2 | Portal | 7.2.1 | 7.3.0 | Austin Spencer | Floyd Harris | 2025-09-08 | 2025-09-26 | Rink closed in Setup still offers hours online. |   |
| RD-2904 | Contract cannot be saved with a half hour slot | Bug | Closed | S2 | Contracts | 7.2.1 | 7.3.0 | Winona Mendez | Wei Richardson | 2025-09-05 | 2025-09-26 | 0.5 h line gives Hours must be a whole number. |   |
| RD-2897 | Week view header overlaps at 125% zoom | Bug | Closed | S4 | Calendar | 7.2.1 | 7.3.0 | Austin Spencer | Wei Richardson | 2025-09-02 | 2025-09-28 | Windows laptops at 125% scaling. |   |
| RD-2890 | Waitlist count includes withdrawn children | Bug | Closed | S3 | Registration | 7.2.1 | 7.3.0 | Winona Mendez | Floyd Harris | 2025-08-28 | 2025-09-27 | Class page says 4 waiting, list has 2. |   |
| RD-2883 | Gift card balance shows cents as dollars | Bug | Closed | S2 | Register | 7.2.0 | 7.2.1 | Austin Spencer | Melissa Larson | 2025-08-25 | 2025-09-08 | \$25.00 card shows \$2,500.00 on the balance screen. Charges are right. |   |
| RD-2871 | Tax is worked out before the discount comes off | Bug | Closed | S2 | Billing | 7.2.0 | 7.2.1 | Austin Spencer | Melissa Larson | 2025-08-19 | 2025-09-02 | Invoice with a discount line taxes the full subtotal. 8 h at \$260.00 less 5%, tax shown on \$2,080.00. Reported by two rinks. | Melissa Larson 2025-09-02: taxable amount now uses subtotal less discount. Verified in 7.2.1 by Austin Spencer. |
| RD-2856 | Customer merge leaves the old contact on contracts | Bug | Closed | S3 | Contracts | 7.2.0 | 7.3.0 | Austin Spencer | Wei Richardson | 2025-08-15 | 2025-09-26 | After a merge the contract still shows the retired customer. |   |

… (6 more rows in the original file)

## RD\_import\_template.xlsx

[Open the file](inputs/RD_import_template.xlsx) · Excel workbook, 11 KB

**Sheet: New Issues**

| Import ID | Summary | Component | Assignee | Severity | Affects Version | Build | Environment | Test Data / Setup | Steps to Reproduce | Actual Result | Expected Result | Frequency | Workaround | Regression | Linked Issues |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Existing Issues**

| Key | Action | Test Cases | Comment | Evidence |
|---|---|---|---|---|

**Sheet: Run Sheet Fails**

| Case ID | Outcome | Import ID / Key | Reason (if not filed) |
|---|---|---|---|

**Sheet: Lists**

| Component | Lead | Severity | Action | Outcome |
|---|---|---|---|---|
| Calendar | Wei Richardson | S1 | Comment | New issue |
| Contracts | Wei Richardson | S2 | Reopen | Existing issue |
| Setup | Wei Richardson | S3 |   | Not filed |
| Billing | Melissa Larson | S4 |   |   |
| Register | Melissa Larson |   |   |   |
| Portal | Floyd Harris |   |   |   |
| Registration | Floyd Harris |   |   |   |
| Reports | Carmen Fontenot |   |   |   |
| Integrations | Carmen Fontenot |   |   |   |
| Displays | Carmen Fontenot |   |   |   |

## RinkDesk\_7.4.0\_release\_notes\_draft3.pdf

[Open the file](inputs/RinkDesk_7.4.0_release_notes_draft3.pdf) · PDF, 38 KB

```
RinkDesk 7.4.0 release notes
Draft 3, February 10, 2026   Ann Morris, Product   Planned release: Tuesday, February 24, 2026
New and changed
Calendar: cancelled bookings (RD-3205)
Cancelled bookings no longer show on the day and week views, so the ice reads as free at a glance. To see them, turn 
on View > Show cancelled. They stay in booking history and on reports.
Contracts: more than one surface (RD-3150)
A seasonal contract can now hold hours on two or more surfaces. One schedule, one deposit, one set of invoices.
Billing: row menu on the invoice list (RD-3161)
Each row on the invoice list has a menu with View, Email, Print and Void. The menu follows the same role rules as the 
invoice page. Void is for Manager and Admin only and asks for a reason.
Portal: cancellation policy (RD-3144)
Each facility sets its own cut-off and late fee in Setup > Portal > Cancellation. Hours are counted to the booking start in 
the facility's local time. At or before the cut-off the customer gets a full refund. The default is 48 hours and 50%.
Registration: age on the first day (RD-3158)
Age limits are checked as of the first class, not the day of registration. A child who will be old enough on the first day 
can register early. A child who will be too old cannot.
Displays: live lobby display (RD-3170)
Locker rooms and games update within 10 seconds of a change. The page can be left open all day and does not need 
to be reloaded.
Reports: scheduled reports (RD-3176)
Any report can be emailed as a PDF on a schedule. Run now sends one straight away.
Fixed
Issue
Fix
RD-3069
Discounts below zero are refused
RD-3077
Program cards show the right rink after a class is moved
RD-3091
Invoice emails with long names keep their PDF
RD-3124
Void reason typed on the invoice page is saved
RD-3139
E-signature links last 14 days
RD-3167
Public skate count stops at zero
RD-3174
Expired saved cards show a message
RD-3181
Year to date totals use the calendar year
RD-3195
Instructor schedule opens when a class has no instructor
RD-3240
Contract deposits are credited on the first invoice
Known issues
RD-3188. Dragging a booking in Safari. Planned for 7.4.1.
RD-3102. Commas in customer names in the accounting export. Not scheduled.
```

## RinkDesk\_defect\_filing\_guide\_v6.pdf

[Open the file](inputs/RinkDesk_defect_filing_guide_v6.pdf) · PDF, 51 KB

```
--- page 1 of 2 ---
RinkDesk defect filing guide
QA, Elmwood Facility Software, Inc.   Version 6, January 12, 2026   Owner: Teresa Khoury
Search first
What you find in the RD project
What you do
Open or In Progress issue for the same failure
Comment on it with the build, what you saw and anything new. 
No second issue.
Resolved issue whose fix version has not shipped yet, 
and it still fails
Reopen it, with a comment that says what works and what does 
not.
Closed issue, fix already shipped to customers, and the 
failure is back
New issue. Link the old one as "relates to".
Nothing
New issue.
One defect, one issue

Two cases that fail for the same reason go in one issue, with both case IDs.

Two separate problems on one screen go in two issues.

Problems found outside the run sheet are filed the same way. Put "exploratory" under Test Cases.
Fields
Field
What goes in
Import ID
N-01, N-02 and so on. The tracker swaps in the RD number.
Summary
What goes wrong and when, under 100 characters. No case IDs.
Component, Assignee
Where the fault shows. Assignee is the component lead (Lists tab).
Environment
Server, browser and version, user role if it matters.
Steps to Reproduce
Numbered, starting from login or a named screen, with the actual values. A developer who 
was not there should be able to follow them.
Actual, Expected
What you saw and what should happen, with figures. Expected says where it comes from: 
test case, release notes, or the version customers have now.
Frequency
Always, or how many times out of how many.
Workaround
One that was tried, or None found.
Regression
Yes, with the last good version. New in this release. Or Not checked.
Evidence
SS numbers and log lines: time and the reference in square brackets. Files are attached on 
import from the run folder.
Report what was seen. If the log points to a cause, quote the line. If you are guessing, say so. Priority is set at 
triage, so it is not on the template.

--- page 2 of 2 ---
Severity
Use when
Examples
S1
Customers' money or ice is committed wrongly and staff get no sign 
of it or no way to put it right in RinkDesk. Data is lost. A core job 
(schedule, contract, bill, take payment) cannot be done at all.
Ice sold twice, card charged twice, lost 
bookings, site down
S2
A core job gives a wrong result but staff can correct it in RinkDesk. 
Someone can do a thing their role does not allow.
Wrong invoice total, wrong time on a 
booking
S3
Something outside the core jobs fails, or a failure limited to one setup 
or browser, and there is a reasonable way round it.
A report that fails for some dates, a 
filter that does not stick
S4
Looks or wording only.
Typo, stretched logo
Cases that fail but are not defects
Every Fail on the run sheet ends up with an issue or a reason on the Run Sheet Fails tab. Usual reasons are a test 
environment fault that passed on rerun, or a case that is out of date with the release notes. Say which, so the 
case can be fixed.
```

## qa2\_app\_2026-02-12.log

[Open the file](inputs/qa2_app_2026-02-12.log) · log, 35 KB

```
2026-02-12T13:52:03.332Z INFO  [-       ] Host: RinkDesk.Web starting, version=7.4.0-rc2 build=2118 env=QA2
2026-02-12T13:52:05.971Z INFO  [-       ] Host: Database qa2-sql01/RinkDesk schema=740.18 ok
2026-02-12T13:52:06.155Z WARN  [-       ] Mail: Relay qa2-mail:1025 refused connection, will retry every 60s
2026-02-12T13:52:09.405Z INFO  [-       ] Host: Listening on :443
2026-02-12T14:00:01.050Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T14:04:11.667Z INFO  [-       ] Auth: Login ok user=aspencer role=Admin
2026-02-12T14:05:00.591Z INFO  [-       ] Jobs: Job HoldExpiry ok, released=3
2026-02-12T14:07:46.518Z INFO  [83a4e629] Http: GET /portal/availability?rink=A 200 66ms user=aspencer
2026-02-12T14:08:28.100Z INFO  [b64ce422] Http: POST /api/bookings 201 158ms user=aspencer
2026-02-12T14:12:09.578Z INFO  [9e7769b1] Http: PUT /api/bookings/77281 200 33ms user=aspencer
2026-02-12T14:13:58.808Z INFO  [15850a03] Http: GET /api/customers?q=hamb 200 44ms user=aspencer
2026-02-12T14:15:01.075Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T14:17:12.955Z INFO  [4e14d571] Http: GET /billing/invoices 200 178ms user=aspencer
2026-02-12T14:18:18.509Z INFO  [881ed162] Http: PUT /api/bookings/77281 200 192ms user=aspencer
2026-02-12T14:22:15.747Z INFO  [bd65680c] Http: GET /api/customers?q=hamb 200 77ms user=aspencer
2026-02-12T14:22:52.092Z INFO  [963892a7] Http: GET /api/customers?q=west 200 120ms user=aspencer
2026-02-12T14:22:55.125Z INFO  [56d2a68c] Http: GET /api/me 200 20ms user=aspencer
2026-02-12T14:24:32.796Z INFO  [7731af10] Http: POST /api/bookings 409 98ms user=aspencer
2026-02-12T14:29:42.946Z INFO  [5c90a958] Http: POST /api/blocks 201 134ms user=aspencer
2026-02-12T14:30:01.841Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T14:30:21.530Z INFO  [83239ef5] Http: GET /portal/programs 200 93ms user=aspencer
2026-02-12T14:30:53.463Z INFO  [a0b55864] Http: GET /portal/availability?rink=A 200 30ms user=aspencer
2026-02-12T14:31:01.307Z INFO  [3b996870] Http: GET /billing/invoices 200 179ms user=aspencer
2026-02-12T14:33:24.255Z INFO  [2e05319a] Http: POST /api/bookings/77281/cancel 200 221ms user=aspencer
2026-02-12T14:34:49.799Z INFO  [14f4733f] Http: GET /calendar/day?date=2026-02-12&rink=A 200 80ms user=aspencer
2026-02-12T14:35:51.072Z INFO  [1789819f] Http: GET /portal/availability?rink=A 200 155ms user=aspencer
2026-02-12T14:36:01.297Z INFO  [d1e4d0a3] Http: GET /api/me 200 37ms user=aspencer
2026-02-12T14:38:41.308Z INFO  [7ebff206] Http: POST /api/series 201 152ms user=aspencer
2026-02-12T14:39:45.245Z INFO  [430b91ed] Http: GET /calendar/week?date=2026-02-16 200 59ms user=aspencer
2026-02-12T14:41:03.334Z INFO  [87ddaeb7] Http: GET /reports 200 150ms user=aspencer
2026-02-12T14:43:33.874Z INFO  [e48e9e02] Http: GET /api/customers?q=west 200 186ms user=aspencer
2026-02-12T14:44:37.906Z INFO  [616499c9] Series: Expand series=4471 rule=WEEKLY tz=America/New_York offset=-05:00 occurrences=9 first=2026-02-18T02:15:00Z last=2026-04-15T02:15:00Z
2026-02-12T14:44:37.970Z INFO  [616499c9] Http: POST /api/series 201 77ms user=aspencer
2026-02-12T14:45:01.549Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T14:46:34.698Z INFO  [4387ee7b] Http: GET /api/customers?q=hamb 200 143ms user=aspencer
2026-02-12T14:49:12.155Z INFO  [153e7c2a] Series: Expand series=4472 rule=WEEKLY tz=America/New_York offset=-05:00 occurrences=9 first=2026-02-19T02:15:00Z last=2026-04-16T02:15:00Z
2026-02-12T14:49:12.219Z INFO  [153e7c2a] Http: POST /api/series 201 63ms user=aspencer
2026-02-12T14:52:40.238Z INFO  [26bb7dbd] Series: Expand series=4473 rule=WEEKLY tz=America/New_York offset=-04:00 occurrences=6 first=2026-03-11T01:15:00Z last=2026-04-15T01:15:00Z
2026-02-12T14:52:40.296Z INFO  [26bb7dbd] Http: POST /api/series 201 186ms user=aspencer
2026-02-12T14:54:20.239Z INFO  [7c26847f] Http: PUT /api/series/4471/occurrences/2026-03-10 200 21ms user=aspencer
2026-02-12T14:57:16.086Z INFO  [38efbaeb] Http: GET /portal/programs 200 237ms user=aspencer
2026-02-12T14:57:26.747Z INFO  [49b64a08] Http: POST /api/series 201 132ms user=aspencer
2026-02-12T14:58:53.733Z INFO  [6de2fb1f] Http: GET /portal/availability?rink=A 200 178ms user=aspencer
2026-02-12T15:00:01.097Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T15:02:43.075Z INFO  [830e07bc] Http: GET /calendar/month?date=2026-02&rink=all 200 48ms user=aspencer
2026-02-12T15:05:00.051Z INFO  [-       ] Jobs: Job HoldExpiry ok, released=1
2026-02-12T15:06:21.391Z INFO  [4767e1fa] Http: GET /calendar/week?date=2026-02-16 200 139ms user=aspencer
2026-02-12T15:09:58.758Z INFO  [a997f351] Http: GET /contracts 200 135ms user=aspencer
2026-02-12T15:10:38.151Z INFO  [a6caf4a3] Http: GET /contracts 200 83ms user=aspencer
2026-02-12T15:11:01.043Z INFO  [5c57532b] Http: GET /api/customers?q=west 200 181ms user=aspencer
2026-02-12T15:12:44.852Z WARN  [-       ] Mail: Relay qa2-mail:1025 refused connection, message queued template=BookingConfirmation booking=77284
2026-02-12T15:15:01.375Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T15:18:17.044Z INFO  [73c1cd2c] Http: GET /calendar/week?date=2026-02-16 200 147ms user=aspencer
2026-02-12T15:20:31.169Z INFO  [5790f82e] Http: POST /api/contracts 201 211ms user=aspencer
2026-02-12T15:22:44.604Z WARN  [-       ] Mail: Relay qa2-mail:1025 refused connection, queue=1
2026-02-12T15:23:22.823Z INFO  [09758340] Http: GET /calendar/day?date=2026-02-12&rink=A 200 82ms user=aspencer
2026-02-12T15:24:14.956Z INFO  [6bf46c69] Http: POST /api/contracts 201 143ms user=aspencer
2026-02-12T15:27:07.986Z INFO  [13deef86] Http: POST /api/contracts 201 189ms user=aspencer
2026-02-12T15:30:01.597Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T15:33:57.075Z INFO  [a26aa0ae] Http: GET /billing/invoices 200 22ms user=aspencer
2026-02-12T15:34:08.427Z INFO  [712ea6b3] Http: GET /calendar/week?date=2026-02-16 200 118ms user=aspencer
2026-02-12T15:35:10.005Z INFO  [254b0c4e] Invoices: FirstInvoice contract=1185 invoice=20404 surfaces=1 subtotal=855.00 depositApplied=500.00
2026-02-12T15:35:10.095Z INFO  [254b0c4e] Http: POST /api/contracts/1185/first-invoice 201 125ms user=aspencer
2026-02-12T15:36:02.548Z INFO  [5e8766ed] Invoices: FirstInvoice contract=1187 invoice=20405 surfaces=2 subtotal=1140.00 depositApplied=0.00
2026-02-12T15:36:02.638Z INFO  [5e8766ed] Http: POST /api/contracts/1187/first-invoice 201 174ms user=aspencer
2026-02-12T15:42:40.587Z INFO  [e01f5057] Http: POST /api/contracts/1187/copy 201 220ms user=aspencer
2026-02-12T15:43:31.580Z INFO  [519088f5] Invoices: FirstInvoice contract=1188 invoice=20406 surfaces=2 subtotal=1140.00 depositApplied=0.00
2026-02-12T15:43:31.670Z INFO  [519088f5] Http: POST /api/contracts/1188/first-invoice 201 50ms user=aspencer
2026-02-12T15:45:01.060Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T15:48:22.708Z INFO  [f341e07a] Http: GET /contracts/1186/pdf 200 1227ms user=aspencer
2026-02-12T15:49:31.298Z INFO  [76f4251e] Http: GET /portal/availability?rink=A 200 91ms user=aspencer
2026-02-12T15:50:18.047Z INFO  [28541424] Http: GET /api/me 200 65ms user=aspencer
2026-02-12T15:50:33.898Z INFO  [e48b9662] Http: GET /billing/invoices 200 161ms user=aspencer
2026-02-12T15:51:46.652Z INFO  [fd4bd030] Http: GET /api/customers?q=west 200 121ms user=aspencer
2026-02-12T15:52:22.633Z INFO  [74e69a5d] Http: GET /contracts/1185/pdf 200 755ms user=aspencer
2026-02-12T15:53:22.922Z INFO  [6472f1a3] Http: GET /contracts/1187/pdf 200 1272ms user=aspencer
2026-02-12T15:58:25.349Z INFO  [59a54a7b] Http: POST /api/contracts/1185/signature-request 202 195ms user=aspencer
2026-02-12T15:58:27.870Z INFO  [f22d2882] Http: GET /reports 200 227ms user=aspencer
2026-02-12T16:00:01.932Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T16:05:00.048Z INFO  [-       ] Jobs: Job HoldExpiry ok, released=1
2026-02-12T16:05:43.509Z INFO  [cc011cdd] Http: PUT /api/contracts/1185 200 166ms user=aspencer
2026-02-12T16:07:21.568Z INFO  [b401ba85] Http: GET /api/me 200 130ms user=aspencer
2026-02-12T16:09:53.133Z INFO  [a01d616f] Http: GET /calendar/day?date=2026-02-12&rink=A 200 36ms user=aspencer
2026-02-12T16:10:42.247Z INFO  [3672d6ae] Http: GET /setup/surfaces 200 36ms user=aspencer
2026-02-12T16:15:01.520Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T16:16:34.071Z INFO  [17f5e837] Http: POST /api/invoices 201 233ms user=aspencer
2026-02-12T16:17:22.486Z INFO  [aa05e11a] Http: POST /api/invoices 201 196ms user=aspencer
2026-02-12T16:19:33.408Z DEBUG [66237a04] Tax: invoice=20411 code=T8 rate=0.0800 subtotal=2850.00 discount=285.00 taxable=2850.00 tax=228.00
2026-02-12T16:19:33.448Z INFO  [66237a04] Http: POST /api/invoices 201 118ms user=aspencer
2026-02-12T16:23:02.928Z INFO  [c17a9262] Http: GET /api/customers?q=west 200 87ms user=aspencer
2026-02-12T16:26:08.107Z DEBUG [7b45145c] Tax: invoice=20412 code=T8 rate=0.0800 subtotal=2850.00 discount=100.00 taxable=2850.00 tax=228.00
2026-02-12T16:26:08.147Z INFO  [7b45145c] Http: POST /api/invoices 201 180ms user=aspencer
2026-02-12T16:30:01.220Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T16:31:09.063Z INFO  [b394fb36] Http: POST /api/invoices 201 205ms user=aspencer
2026-02-12T16:31:09.550Z INFO  [7e9ee51d] Http: GET /portal/availability?rink=A 200 164ms user=aspencer
2026-02-12T16:31:20.187Z INFO  [-       ] Mail: Relay qa2-mail:1025 connected, queue=2
2026-02-12T16:31:21.270Z INFO  [-       ] Mail: Queue flushed sent=2
2026-02-12T16:32:12.366Z INFO  [b8dee081] Http: GET /contracts 200 41ms user=aspencer
2026-02-12T16:34:00.270Z INFO  [f8fdd208] Http: GET /contracts 200 102ms user=aspencer
2026-02-12T16:36:24.663Z INFO  [fe3b890b] Http: POST /api/invoices/20404/payments 201 165ms user=aspencer
2026-02-12T16:42:18.289Z INFO  [-       ] Mail: Sent template=BookingConfirmation booking=77286 to=qa.customer1@rinkdesk.test
2026-02-12T16:45:01.039Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T16:46:30.411Z INFO  [-       ] Auth: Login ok user=mgr1 role=Manager
2026-02-12T16:47:15.064Z INFO  [113db17d] Http: POST /api/invoices/20407/void 200 66ms user=mgr1 role=Manager reason="test void"
2026-02-12T16:52:04.214Z INFO  [-       ] Auth: Login ok user=fdesk1 role=FrontDesk
2026-02-12T16:52:20.452Z INFO  [1c2442f9] Http: GET /billing/invoices/20411 200 59ms user=fdesk1
2026-02-12T16:58:48.842Z INFO  [48db40af] Http: POST /api/jobs/latefees/run 202 132ms user=aspencer
2026-02-12T17:00:01.089Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T17:04:12.349Z WARN  [-       ] Db: Slow query 8840ms Calendar.DayLoad wait=BACKUPIO
2026-02-12T17:05:00.297Z INFO  [-       ] Jobs: Job HoldExpiry ok, released=3
2026-02-12T17:05:40.616Z WARN  [-       ] Db: Slow query 11210ms Calendar.DayLoad wait=BACKUPIO
2026-02-12T17:06:30.105Z INFO  [000f49c8] Http: GET /reports/accounting-export.csv?from=2026-01-01&to=2026-01-31 200 612ms user=aspencer
2026-02-12T17:07:02.054Z WARN  [-       ] Db: Slow query 7395ms Calendar.DayLoad wait=BACKUPIO
2026-02-12T17:10:05.581Z INFO  [26b94c7f] Http: GET /reports/accounting-export.csv?from=2026-01-01&to=2026-01-31 200 598ms user=aspencer
2026-02-12T17:15:01.445Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T17:30:01.429Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T17:45:01.072Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T18:00:01.247Z DEBUG [-       ] Health: GET /healthz 200 3ms
2026-02-12T18:01:40.550Z INFO  [-       ] Auth: Login ok user=testadult1 role=Customer
2026-02-12T18:02:40.104Z INFO  [f2ee4e45] Checkout: Start customer=testadult1 rink=A slot=2026-02-15T19:00
2026-02-12T18:02:40.807Z INFO  [f2ee4e45] Payments: Captured 220.00 booking=77295 customer=testadult1
2026-02-12T18:02:40.842Z INFO  [f2ee4e45] Http: POST /portal/checkout 201 877ms user=testadult1 booking=B-77295
2026-02-12T18:05:00.148Z INFO  [-       ] Jobs: Job HoldExpiry ok, released=0

… (the rest is in the original file)
```

## rc2\_run\_sheet.xlsx

[Open the file](inputs/rc2_run_sheet.xlsx) · Excel workbook, 13 KB

**Sheet: Run**

| Case ID | Module | Title | Test data | Steps | Expected result | Result | Time (ET) | Browser | Tester comment |
|---|---|---|---|---|---|---|---|---|---|
| SCH-001 | Calendar | Create a single booking | Rink A, Hamburg Senior Hockey | 1. Calendar &gt; New booking<br>2. Pick customer, rink, date, 8:00-9:00 PM<br>3. Save | Booking shows on the day view at 8:00 PM | Pass | 09:08 | Chrome 144 |   |
| SCH-003 | Calendar | Edit booking time in the form | Booking from SCH-001 | 1. Open the booking<br>2. Change start to 8:30 PM<br>3. Save | Booking moves to 8:30 PM, length unchanged | Pass | 09:12 | Chrome 144 |   |
| SCH-005 | Calendar | Drag a booking to a new time | Booking from SCH-001 | 1. Day view<br>2. Drag the booking down one hour<br>3. Repeat in Safari | Booking stays at the new time in both browsers | Fail | 09:18 | Chrome 144 / Safari 26.2 | Chrome ok. Safari snaps back to old time |
| SCH-006 | Calendar | Overlap warning on the same rink | Booking from SCH-001 | 1. New booking on Rink A, 8:45 PM<br>2. Save | Overlap warning names the other booking, save is refused | Pass | 09:24 | Chrome 144 |   |
| SCH-008 | Calendar | Block ice for resurfacing | Rink B | 1. Calendar &gt; Block time<br>2. 15 min at 7:00 PM<br>3. Save | Block shows in grey, cannot be booked | Pass | 09:29 | Chrome 144 |   |
| SCH-009 | Calendar | Cancelled booking on the day view | Booking from SCH-001 | 1. Open the booking<br>2. Cancel booking, reason Weather<br>3. Go back to the day view | Booking stays on the day view struck through | Fail | 09:33 | Chrome 144 | Gone from day view after cancel |
| SCH-012 | Calendar | Weekly series, short | Rink A, Mondays 6:00 PM, Feb 16 - Mar 2 | 1. Calendar &gt; New series<br>2. Enter day, time, dates<br>3. Save | 3 bookings, all 6:00 PM | Pass | 09:38 | Chrome 144 |   |
| SCH-014 | Calendar | Weekly series across a clock change | Rink B, Tuesdays 9:15-10:30 PM, Feb 17 - Apr 14, Tuesday Night D League | 1. Calendar &gt; New series<br>2. Enter day, time, dates<br>3. Save<br>4. Open the series and read the list of dates | 9 bookings, all 9:15-10:30 PM local time | Fail | 09:44 | Chrome 144 | Mar 10 on is 10:15. See notes |
| SCH-015 | Calendar | Series skips blackout dates | Blackout Feb 23 | 1. New series, Mondays, Feb 16 - Mar 2<br>2. Tick Skip blackout dates<br>3. Save | 2 bookings, none on Feb 23 | Pass | 09:57 | Chrome 144 |   |
| SCH-018 | Calendar | Month view, three rinks | Seed data | 1. Calendar &gt; Month<br>2. All surfaces | All three rinks show, Rink C marked closed | Pass | 10:02 | Chrome 144 |   |
| INT-002 | Integrations | Booking confirmation email | Customer with a test mailbox | 1. Create booking<br>2. Tick Email confirmation<br>3. Open the test mailbox | Email arrives within 2 minutes | Fail | 10:12 | Chrome 144 | Nothing in mailbox after 10 min. Rerun 11:42 OK, see notes |
| CON-001 | Contracts | Seasonal contract, one rink | Southtowns Figure Skating Club, Rink A, \$500 deposit | 1. Contracts &gt; New<br>2. Customer, hours, rate \$285.00<br>3. Enter deposit<br>4. Save | Contract saved as Draft | Pass | 10:20 | Chrome 144 | C-1185 |
| CON-003 | Contracts | Seasonal contract, two rinks | Southtowns Figure Skating Club, Rinks A and B, \$500 deposit | 1. Contracts &gt; New<br>2. Add hours on Rink A<br>3. Add hours on Rink B<br>4. Enter deposit<br>5. Save | Contract saved with both rinks on the schedule | Pass | 10:27 | Chrome 144 | C-1187 |
| CON-004 | Contracts | Deposit carries to first invoice (retest RD-3240) | C-1185 and C-1187, \$500.00 deposit on each | 1. Record the deposit<br>2. Activate the contract<br>3. Billing &gt; Generate first invoice<br>4. Open the invoice | Deposit shows as a credit on the first invoice, balance is reduced by \$500.00 | Fail | 10:35 | Chrome 144 | 1185 ok. 1187 not applied, INV-20405 |
| CON-006 | Contracts | Contract PDF dates and times | C-1186, built from series S-4471 | 1. Open the contract<br>2. Print &gt; PDF<br>3. Compare Schedule A with the series as entered | Schedule A lists 9 dates, all 9:15-10:30 PM | Fail | 10:48 | Chrome 144 | 10:15 PM from Mar 10 |
| CON-007 | Contracts | Send contract for e-signature | C-1185 | 1. Open the contract<br>2. Send for signature<br>3. Open the link, sign | Status goes to Signed | Pass | 10:58 | Chrome 144 | Link copied from screen, mail was down |
| CON-009 | Contracts | Change hours on an active contract | C-1185 | 1. Open the contract<br>2. Add 1 hour<br>3. Save | Total updates, change is in the history | Pass | 11:05 | Chrome 144 |   |
| BIL-001 | Billing | Invoice from a booking | Hamburg Senior Hockey, 2 h at \$285.00, tax exempt | 1. Open the booking<br>2. Create invoice | Invoice for \$570.00, status Open | Pass | 11:16 | Chrome 144 | INV-20409 |
| BIL-004 | Billing | Percent discount with tax | West Seneca Skating Club, 10 h at \$285.00, discount 10%, tax code T8 | 1. Billing &gt; New invoice<br>2. Add 10 h ice rental<br>3. Add discount 10%<br>4. Save | Tax is worked out after the discount. Tax \$205.20, total \$2,770.20 | Fail | 11:19 | Chrome 144 | Tax 228.00, total 2,793.00. INV-20411 |
| BIL-005 | Billing | Fixed discount with tax | Same as BIL-004 but discount \$100.00 | 1. Billing &gt; New invoice<br>2. Add 10 h ice rental<br>3. Add discount \$100.00<br>4. Save | Tax is worked out after the discount. Tax \$220.00, total \$2,970.00 | Fail | 11:26 | Chrome 144 | Tax 228.00, total 2,978.00. INV-20412 |
| BIL-007 | Billing | Tax exempt customer | Southtowns Figure Skating Club | 1. New invoice, 1 h<br>2. Save | Tax \$0.00, shown as exempt | Pass | 11:31 | Chrome 144 | INV-20413 |
| BIL-009 | Billing | Partial payment | Invoice for C-1185 | 1. Record payment \$100.00 cash<br>2. Save | Balance drops by \$100.00, status Partly paid | Pass | 11:36 | Chrome 144 |   |
| BIL-011 | Billing | Void an invoice as Manager | User mgr1 | 1. Open an open invoice<br>2. Void, enter reason | Status Void, entry in the audit log | Pass | 11:47 | Chrome 144 | INV-20407 |
| BIL-012 | Billing | Front Desk cannot void an invoice | User fdesk1. Only Manager and Admin roles may void | 1. Log in as fdesk1<br>2. Open an open invoice | No Void button on the invoice | Pass | 11:52 | Chrome 144 | Button hidden |
| BIL-014 | Billing | Late fee | Invoice 31 days past due | 1. Run late fees<br>2. Open the invoice | 1.5% late fee line added | Pass | 11:58 | Chrome 144 |   |
| INT-005 | Integrations | Accounting export file | Export Jan 1 - Jan 31 | 1. Reports &gt; Accounting export<br>2. Download CSV<br>3. Open and check columns | Every row has 7 columns in the right order | Fail | 12:06 | Chrome 144 | Row for Amherst Youth Hockey, Inc. is shifted |
| INT-006 | Integrations | Accounting export totals | Same file | 1. Add up the Amount column<br>2. Compare with Revenue report | Totals match once columns line up | Pass | 12:12 | Chrome 144 |   |
| POR-001 | Portal | Guest books and pays | Test Adult1, Visa test card | 1. Portal &gt; Book ice<br>2. Pick an open hour<br>3. Check out | Booking confirmed, \$220.00 paid | Pass | 13:02 | Chrome 144 | B-77295 |
| POR-003 | Portal | Returning customer books | Test Adult1, Fri Feb 13 6:00 PM | 1. Log in<br>2. Pick an hour<br>3. Pay with the saved card | Booking confirmed, saved card used | Pass | 13:07 | Chrome 144 | B-77296 |
| POR-005 | Portal | Promo code | Code ICE10 | 1. Pick an hour<br>2. Enter ICE10<br>3. Check out | 10% off, \$198.00 paid | Pass | 13:11 | Chrome 144 | B-77297 |
| POR-010 | Portal | Cancel less than 48 h before start | B-77296, Fri Feb 13 6:00 PM | 1. My account &gt; Bookings<br>2. Cancel | 50% fee, \$110.00 refunded | Pass | 13:15 | Chrome 144 |   |
| POR-011 | Portal | Cancel more than 48 h before start | B-77298, Sat Feb 14 4:00 PM, \$220.00 paid | 1. My account &gt; Bookings<br>2. Cancel | No fee, \$220.00 refunded | Fail | 13:20 | Chrome 144 | Charged the 50% fee. 110.00 back |
| POR-013 | Portal | Two customers want the same hour | Test Adult1 in Chrome, Test Adult2 in Firefox, Rink A, Sat Feb 21 | 1. Both pick the same hour<br>2. Both go to checkout<br>3. Both press Pay together | First one in gets the hour. The other sees "no longer available" and is not charged | Fail | 13:34 | Chrome 144 / Firefox 147 | Both got it, both charged. Not every time, see notes |
| POR-014 | Portal | Book on a phone | iPhone 16, iOS 26.2 | 1. Repeat POR-001 on the phone | All buttons reachable, booking confirmed | Pass | 13:56 | Safari 26.2 (iOS) |   |
| DSP-001 | Displays | Lobby display shows today's locker rooms | Lobby PC | 1. Setup &gt; Displays &gt; Lobby<br>2. Open the link on the lobby PC | Today's teams and rooms are listed | Pass | 14:01 | Chrome 144 | Left open for DSP-004 |
| DSP-002 | Displays | Lobby display picks up a change | Display from DSP-001 | 1. Change a locker room<br>2. Watch the display | New room shows within 10 seconds | Pass | 14:03 | Chrome 144 |   |
| REG-001 | Registration | Register a child | Testkid One, DOB 02/01/2021, LTS-T26 | 1. Portal &gt; Programs<br>2. Pick LTS-T26<br>3. Enter child, pay | Child is on the roster | Pass | 14:06 | Chrome 144 |   |
| REG-003 | Registration | Age is checked as of the first class | LTS-T26, ages 4-6, first class Sat Mar 7, 2026. Child DOB 03/05/2022 | 1. Portal &gt; Programs<br>2. Pick LTS-T26<br>3. Enter the child | Child turns 4 before the first class, so registration goes through | Fail | 14:11 | Chrome 144 | Refused, says child is 3 |
| REG-004 | Registration | Full class goes to waitlist | LTS-B26, full | 1. Pick LTS-B26<br>2. Enter child | Child is put on the waitlist, no charge | Pass | 14:19 | Chrome 144 |   |
| REG-006 | Registration | Waitlist moves up | LTS-B26 with 2 waiting | 1. Withdraw one child from the roster<br>2. Open the waitlist | First on the waitlist gets the offer | Pass | 14:24 | Chrome 144 |   |
| REG-008 | Registration | Sibling discount | Two children, same family | 1. Register both<br>2. Check out | Second child is 15% off | Pass | 14:29 | Chrome 144 |   |
| POS-001 | Register | Skate rental, cash | 2 rentals at \$8.00, Register 2 | 1. Add 2 rentals<br>2. Pay cash | \$16.00 cash sale, drawer opens | Pass | 14:35 | Chrome 144 |   |
| POS-002 | Register | Skate rental, card | 2 rentals, Register 2 | 1. Add 2 rentals<br>2. Pay card | \$16.00 card sale approved | Pass | 14:38 | Chrome 144 |   |
| POS-004 | Register | Split payment | 6 rentals at \$8.00, \$20.00 cash and \$28.00 Visa, Register 1 | 1. Add 6 rentals<br>2. Take \$20.00 cash<br>3. Put the rest on card | Sale total \$48.00, both payments on the receipt | Pass | 14:42 | Chrome 144 | R-5583 |
| POS-006 | Register | Refund a split payment | R-5583 | 1. Open the sale<br>2. Refund, full amount | \$20.00 cash and \$28.00 to the Visa. Sale shows Refunded | Fail | 14:46 | Chrome 144 | Sent all 48 to the card. See notes |
| POS-008 | Register | Close the drawer | Register 2 | 1. Count drawer<br>2. Close | Expected and counted match | Pass | 14:58 | Chrome 144 |   |
| DSP-004 | Displays | Lobby display left running | Display from DSP-001, open more than an hour | 1. Leave the display open<br>2. Change a locker room<br>3. Watch the display | New room shows within 10 seconds with no reload | Fail | 15:12 | Chrome 144 | Still the old room. Reload fixes it |
| RPT-001 | Reports | Revenue by rink | Jan 2026 | 1. Reports &gt; Revenue<br>2. Run | Totals match the seed sheet | Pass | 15:22 | Chrome 144 |   |
| RPT-003 | Reports | Ice utilization, all rinks | Feb 1 - Feb 28, 2026, all surfaces | 1. Reports &gt; Ice utilization<br>2. Set dates, All surfaces<br>3. Run | A row for each rink and a total | Fail | 15:26 | Chrome 144 | Something went wrong, ref c41e7b90 |
| RPT-004 | Reports | Ice utilization, one rink | Feb 1 - Feb 28, 2026, Rink A | 1. Same as RPT-003 with Rink A only | One row | Pass | 15:31 | Chrome 144 |   |
| RPT-006 | Reports | Receivables aging | As of Feb 12 | 1. Reports &gt; Aging<br>2. Run | Buckets match the seed sheet | Pass | 15:36 | Chrome 144 |   |
| RPT-007 | Reports | Scheduled report by email | Ice utilization, this month, all surfaces | 1. Reports &gt; Schedules<br>2. Run now<br>3. Open the test mailbox | PDF arrives within 5 minutes | Fail | 15:41 | Chrome 144 | No email. Revenue on the same schedule arrived fine |
| RPT-009 | Reports | Year over year revenue | 2025 and 2026 | 1. Reports &gt; Revenue<br>2. Compare to last year | Both years show side by side | Not run |   |   | Ran out of time |
| ADM-001 | Setup | Change a user's role | User fdesk2 | 1. Setup &gt; Users<br>2. Change role to Manager<br>3. Log in as fdesk2 | Manager menus show | Pass | 15:49 | Chrome 144 | Put back after |
| ADM-002 | Setup | Audit log | Today | 1. Setup &gt; Audit log<br>2. Filter by user | Today's changes are listed | Pass | 15:54 | Chrome 144 |   |
| INT-008 | Integrations | Pair a card reader | Card reader | 1. Setup &gt; Payments &gt; Pair reader | Reader shows Connected | Blocked |   |   | No reader in the lab, Christian has it on order |

**Sheet: Run info**

| Run | R-0212-740rc2  Regression, 7.4.0-rc2 |
|---|---|
| Build | 7.4.0-rc2, build 2118 |
| Environment | QA2, https://qa2.rinkdesk.test |
| Compare environment | QA1, 7.3.2 (what customers have today) |
| Run date | Thu Feb 12, 2026 |
| Tester | Austin Spencer |
| Machine | Windows 11 24H2, Chrome 144, Firefox 147. MacBook, macOS 26.2, Safari 26.2 |
| Facility | Demo Ice Center, time zone America/New\_York |
| Surfaces | Rink A, Rink B, Rink C (closed Feb 1 - Feb 28, 2026) |
| Rates | Contract ice \$285.00/h. Portal ice \$220.00/h |
| Tax code | T8, 8.00% |
| Users | aspencer (Admin), mgr1 (Manager), fdesk1 and fdesk2 (Front Desk), testadult1 and testadult2 (portal customers) |
| Cards | Sandbox Visa 4242, sandbox Mastercard 4444 |
| Pass | 38 |
| Fail | 16 |
| Blocked | 1 |
| Not run | 1 |
| Total | 56 |

## rc2\_screenshots.docx

[Open the file](inputs/rc2_screenshots.docx) · Word document, 576 KB

#### rc2 screenshots, QA2, Thu Feb 12

**SS-01** 9:46 AM series S-4471, list of dates

(picture)

**SS-02** 10:37 AM INV-20405 from contract C-1187

(picture)

**SS-03** 10:50 AM C-1186 PDF, pages 1 and 2

(picture)

**SS-04** 11:20 AM INV-20411, 10% discount

(picture)

**SS-05** 1:20 PM B-77298 cancelled on the portal

(picture)

**SS-06** 1:39 PM day view after the third go, Sat Feb 21

(picture)

**SS-07** 2:11 PM LTS-T26, DOB 03/05/2022

(picture)

**SS-08** 2:47 PM R-5583 after the refund

(picture)

**SS-09** 3:12 PM lobby PC on the left, my screen on the right

(picture)

**SS-10** 3:26 PM utilization, February, all surfaces

(picture)

**SS-11** 4:07 PM invoice list as fdesk1. Audit log panel pasted in from my admin login

(picture)

## rc2\_session\_notes\_Austin.txt

[Open the file](inputs/rc2_session_notes_Austin.txt) · text, 6 KB

```
RinkDesk 7.4.0-rc2 (build 2118), QA2
Thu Feb 12 2026  -  Austin Spencer
Facility: Demo Ice Center. Admin login aspencer unless I say otherwise.
Server log is in UTC, so take 5 hours off. Times here are wall clock.
Screenshots are in the Word doc, SS-01 to SS-11.

------------------------------------------------------------
MORNING

9:18  SCH-005 drag
  Safari on the MacBook drops the booking back where it was the second you let go.
  No error. Same on the iPad (iPadOS 26.2). Chrome and Firefox fine.
  Pretty sure this one is in the tracker.

9:33  SCH-009
  Cancelled the 8:30 booking and it just disappears from the day view. Not struck
  through like the case says. Booking page itself says Cancelled, reason saved.
  Haven't looked at the release notes yet.

9:44  SCH-014 series over the clock change   SS-01
  S-4471. Entered 9:15-10:30 PM, Tuesdays, Feb 17 to Apr 14. First three are right,
  everything from Mar 10 on comes out 10:15-11:30. Clocks go ahead Sun Mar 8.
  - same in Firefox
  - Wednesday series (S-4472) does the same thing
  - series that STARTS Mar 10 (S-4473) is fine, all 9:15
  - opened the Mar 10 one by hand, put it back to 9:15, saved. It held. The rest
    stayed wrong. So you can fix them one at a time.
  - QA1 (7.3.2), same series: all nine at 9:15.

10:12 INT-002 email
  Nothing in the mailbox. Asked Christian, the mail catcher on QA2 hadn't come back
  up after last night's reboot. He started it 11:31. Reran 11:42, email there in
  a few seconds.

10:35 CON-004 deposit, RD-3240 retest   SS-02
  C-1185 (Rink A only): INV-20404, $855.00, deposit came off, balance $355.00. Good.
  C-1187 (A and B): INV-20405, $1,140.00, deposit applied 0.00, still owes the whole
  1,140.00. Should be 640.00. Deposit is there on the contract page, $500.00, received.
  Copied the contract (C-1188) and generated from that, INV-20406, same.
  So the fix works for one rink and not for two.

10:48 CON-006 contract PDF   SS-03
  C-1186 is the Tuesday D League contract off series S-4471. Schedule A has the same
  10:15 times from Mar 10. Hours and money right (11.25 h, $3,206.25).
  Also on that PDF, the footer. Says "Page 1 of {{totalPages}}", both pages. C-1185
  and C-1187 PDFs have it too. Invoice PDFs are ok.

11:19 BIL-004 / BIL-005 discount and tax   SS-04
  10 h x 285 = 2,850. 10% off = 2,565. T8 is 8%.
  Screen: tax 228.00, total 2,793.00. Should be 205.20 / 2,770.20.
  $100 off instead: tax 228.00, total 2,978.00. Should be 220.00 / 2,970.00.
  228 is 8% of the full 2,850 both times.
  Same invoice on QA1 (7.3.2): tax 205.20. I remember this being fixed ages ago.
  If you drop the hourly rate to 256.50 and skip the discount line, tax is right.

12:05 calendar was crawling for a few minutes. Christian was running a backup. Fine
  after lunch.

12:06 INT-005 accounting export
  Line 14 of the file:
    2026-01-14,INV-20177,Amherst Youth Hockey, Inc.,4010,Ice rental,1140.00,
  Comma in the name isn't quoted so everything after it moves over one and the amount
  lands under Memo. Took the comma out of the customer name, exported again, lines up.
  One other customer does it too: Lancaster Figure Skating, LLC (line 22).

------------------------------------------------------------
AFTERNOON

1:20  POR-011 cancel outside 48 h   SS-05
  B-77298, Rink A, Sat Feb 14 4:00 PM. Cancelled 1:20 PM today so a bit over 50 hours
  out. Took the 50% fee anyway, 110.00 back out of 220.00.
  Tried another, B-77299, Sat 8:00 PM, cancelled 1:26. Over 54 hours. Full refund,
  220.00. So it's not everybody.
  Front desk can give back the other 110 from the booking page (Refund > Other
  amount). Did that, went through.

1:34  POR-013 same hour twice   SS-06
  Adult1 on Chrome, Adult2 on Firefox, next to each other, Pay on both as close to
  together as I can. Ten goes, a different hour each time, Sat Feb 21 Rink A from
  6 AM. Go 1, go 4 and go 9 both came back confirmed and both cards were charged
  $220.00. The other seven, second one got "That time is no longer available" and
  no charge, which is right.
  Day view shows both bookings, no warning on them. Nobody at the rink would know
  unless they looked. Not tried on QA1.

2:11  REG-003 age   SS-07
  LTS-T26 is ages 4-6, first class Mar 7. DOB 03/05/2022, turns 4 two days before.
  Refused, "Testkid is 3".
  Other end is wrong too: DOB 03/01/2019 is 6 today and will be 7 by Mar 7, and it
  let her register.
  Front desk can add the first kid from the roster screen (Add skater > Override age).

2:46  POS-006 split refund   SS-08
  R-5583, 6 rentals, $48.00. Paid 20.00 cash + 28.00 Visa. Hit Refund, full.
  Screen says refund complete, $48.00 to the Visa. Drawer never opened.
  Looked in the card sandbox: no refund on that charge at all, still 28.00 captured.
  So the customer gets nothing and RinkDesk says they got 48.
  Refund button is dead after that because the sale is already Refunded. Couldn't
  find a way to do it over.
  Did it again with R-5584 (10.00 cash + 38.00 card), same.
  All-cash and all-card refunds are ok.

3:12  DSP-004 lobby display   SS-09
  Opened the display 2:01 and left it. Change at 2:03 showed up right away. Moved
  Kenmore Squirts from room 2 to room 5 at 3:10 and it never changed. The clock on
  it keeps going so it looks alive. F5 and it's right.
  Left it open again from 3:20. Moved Orchard Park at 4:24, same thing, stuck.

3:26  RPT-003 utilization   SS-10
  Feb, all surfaces: "Something went wrong", c41e7b90. Every time.
  - Rink A alone ok, Rink B alone ok, Rink C alone same error
  - January all surfaces ok
  - Rink C is set closed for all of February in the test data (chiller work)
  - QA1 (7.3.2) same report, same data: opens, C shows a dash, total is A and B
  If you tick just A and B it runs.

3:41  RPT-007 scheduled utilization report never came. Same report, same month.
  Schedule page says Failed.

4:05  Extra, not a case   SS-11
  Logged in as fdesk1 (Front Desk). On the invoice itself the Void button is hidden
  like BIL-012 says. But on the Invoices list there's the new ... menu at the end of
  each row and Void is in there. Clicked it on INV-20409 ($570.00, Hamburg Senior
  Hockey) and it voided. Didn't ask for a reason either. Audit log has fdesk1 on it.
  Tried fdesk2, same, INV-20408 ($427.50).

Not run: RPT-009, ran out of day. INT-008 blocked, no reader.

I'm off from tomorrow, back the 18th.   A.
```
