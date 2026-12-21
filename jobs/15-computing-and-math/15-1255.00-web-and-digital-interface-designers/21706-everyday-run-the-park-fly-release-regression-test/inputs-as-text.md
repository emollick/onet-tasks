# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Rate\_sheet\_RS-LAB-2026-11.pdf

[Open the file](inputs/Rate_sheet_RS-LAB-2026-11.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Airport parking rate sheet, LA Basin
RS-LAB-2026-11  |  In effect from November 17, 2026  |  Approved by Kimberly Riley, Revenue Management,
November 9, 2026
1. Daily rates and fees
Lot
Code
Airport
Self-park
Covered
Valet
EV
charger
Access fee,
per
reservation
City
parking
tax
LAX Century
LAX-CEN
LAX
$24.00
$31.00
$39.00
Yes
$4.25
10%
LAX Aviation
LAX-AVI
LAX
$19.00
-
$28.00
No
$4.25
10%
Burbank Hollywood
Way
BUR-HWY
BUR
$22.00
$27.00
-
Yes
$3.00
12%
Ontario Airport Drive
ONT-APD
ONT
$14.00
$19.00
-
No
None
None
Orange County
MacArthur
SNA-MAC
SNA
$18.00
-
$26.00
Yes
$2.00
None
2. Counting days
A parking day is 24 hours, counted from the drop-off time. The customer has up to 1 hour past the last full day at no
charge. Past that hour, another full day is charged. The minimum is 1 day. Online reservations can be up to 30 days and
must be made at least 2 hours before drop-off.
3. Free 7th day
Days 7, 14, 21 and 28 of a stay are free. No daily rate, holiday surcharge or oversize charge applies on a free day.
4. Surcharges
Surcharge
Amount
Applies to
Holiday
$6.00 per day
Every parking day that starts on November 24 through November 30, 2026, both
dates included. All lots, all parking types.
Oversize vehicle
$8.00 per day
Vehicles over 17 ft long or 6 ft 8 in tall. Every charged day, all lots, all parking
types.
5. Promo codes
Code
Discount
Rules
HOLIDAY10
10% off the daily rate charges
Stays of 3 days or more, drop-off November 17, 2026 through January
4, 2027. All lots.
CREW20
20% off the daily rate charges
LAX and BUR lots only. No minimum stay.
FALL15
Expired
Drop-off through October 31, 2026.
One code per reservation. Discounts come off the daily rate charges only. They do not reduce the holiday surcharge, the
oversize charge or the access fee.
6. City parking tax
Tax is charged on daily rate charges plus surcharges, less any promo discount. The access fee is not taxed. Round to
the nearest cent.

--- page 2 of 2 ---
7. Worked example
LAX Century, Valet, oversize vehicle, HOLIDAY10, December 2, 8:00 AM to December 6, 8:00 AM (4 days).
Line
Working
Amount
Daily rate charges
4 x $39.00
$156.00
Oversize
4 x $8.00
$32.00
HOLIDAY10
10% of $156.00
-$15.60
Access fee
$4.25
City parking tax
10% of $172.40
$17.24
Total
$193.89
```

## Regression\_run\_2026.11.2.xlsx

[Open the file](inputs/Regression_run_2026.11.2.xlsx) · Excel workbook, 24 KB

**Sheet: Setup**

| Park &amp; Fly regression run, release 2026.11.2 |   |
|---|---|
| Corvina Parking Group, Digital Experience |   |
| Run |   |
| Build | 2026.11.2, offline copy of staging in the build folder. Open index.html from disk. No server needed. |
| Staging clock | Fixed at Tuesday, November 17, 2026, 9:00 AM. The site treats this as "now" whatever the computer says. |
| Browser | Chrome, current version |
| Viewports | Desktop 1440 x 900, tablet 768 x 1024, mobile 390 x 844 (device toolbar) |
| Other browsers | Safari, Firefox and real phones are run by Bobby Choi in his own workbook. |
| Previous run | 2026.10.3, October 20, 2026, Danielle Edwards. Results are in the Last run column. |
| Script owner | Wanda Martinez, script version 14 |
| Results |   |
| Pass | Everything in Expected is true. |
| Fail | Any part of Expected is not true. Say what happened in Actual and give the issue number. |
| Blocked | Cannot be run because of another failure. Say which. |
| Not run | Left out of this run. Say why. |
| Severity |   |
| Sev 1 | A reservation cannot be made, or customer data is exposed. |
| Sev 2 | Customer is shown a wrong price or wrong terms, or a main function cannot be used at a supported viewport. |
| Sev 3 | WCAG 2.2 A or AA failure, or a layout or function problem the customer can work around. |
| Sev 4 | Cosmetic, search engine or wording problem with no effect on the booking. |
| Exit rule |   |
| Go | Every P1 and P2 case run, and no open Sev 1 or Sev 2. |
| Go with exceptions | No open Sev 1 or Sev 2. Open Sev 3 listed for Latoya Cook to accept. |
| No-go | Any open Sev 1 or Sev 2. |
| Issues |   |
| One issue per cause | If two cases fail for the same reason, log one issue and list both cases. |
| Old tickets | Known or reopened problems get a row too, with the old WEB number in the Ticket column. |
| Screenshots | PNG, named by case ID, such as SR-02.png. |

**Sheet: Test run**

| Test run |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fill in the shaded columns |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Suite | Priority | Page | Viewport | Steps | Expected | Last run (2026.10.3) | Result | Actual | Issue # | Tester | Date |
| GL-01 | Global | P1 | Home | 1440 x 900 | Open index.html with the browser console open. | Header, search form, lots, daily rates and footer all show. No errors in the console. | Pass |   |   |   |   |   |
| GL-02 | Global | P1 | All | 1440 x 900 | Use each item in the main menu from each of the three pages. | Items read Reserve, Lots, Rates, Help in that order. Each opens the right page or section. On Reserve and Help the current item is underlined. | New |   |   |   |   |   |
| GL-03 | Global | P1 | All | 768 x 1024 | Open each page and look for the main menu. | Either the full menu or the Menu button shows, and every menu item can be reached. | Pass |   |   |   |   |   |
| GL-04 | Global | P1 | All | 390 x 844 | Open and close the menu with the Menu button. Open it again and press Escape. Open it again and use Help. | Menu opens, closes both ways, and Help opens the Help page. | Pass |   |   |   |   |   |
| GL-05 | Global | P3 | All | 1440 x 900 | Read the footer on each page. | Phone is (888) 555-0142, copyright is 2026 Corvina Parking Group. | Pass |   |   |   |   |   |
| SR-01 | Search | P1 | Home | 1440 x 900 | Open the Airport list. | LAX, BUR, ONT, SNA, plus the 'Choose an airport' prompt. | Pass |   |   |   |   |   |
| SR-02 | Search | P1 | Home | 1440 x 900 | Search LAX, Dec 8 10:00 AM to Dec 11 10:00 AM. | Reserve page opens with the same airport, dates and times filled in and 2 lots for 3 days. | Pass |   |   |   |   |   |
| SR-03 | Search | P2 | Home | 1440 x 900 | Submit the form with nothing filled in. | Error under airport, drop-off date and pick-up date. Focus moves to Airport. Page does not change. | Pass |   |   |   |   |   |
| SR-04 | Search | P2 | Home | 1440 x 900 | Search BUR, Dec 10 to Dec 9. | Pick-up date error. Page does not change. | Pass |   |   |   |   |   |
| SR-05 | Search | P2 | Home | 1440 x 900 | Search BUR, Nov 16 to Nov 19. | Drop-off date error for a date in the past. | Pass |   |   |   |   |   |
| SR-06 | Search | P2 | Home | 1440 x 900 | Search BUR, Nov 17 10:30 AM to Nov 19 10:30 AM. | Drop-off date error for less than 2 hours' notice. | Pass |   |   |   |   |   |
| SR-07 | Search | P2 | Home | 1440 x 900 | Search ONT, Dec 1 12:00 PM to Jan 1 12:00 PM (31 days). | Pick-up date error with the 30-day limit and the phone number. | Pass |   |   |   |   |   |
| RS-01 | Results | P1 | Reserve step 1 | 1440 x 900 | Search each airport in turn. | Lots, parking types and daily rates match rate sheet RS-LAB-2026-11. | Pass |   |   |   |   |   |
| RS-02 | Results | P2 | Reserve step 1 | 1440 x 900 | Search LAX and tick Covered parking. Untick it. | Covered shows LAX Century only. Unticking brings back both lots. | Pass |   |   |   |   |   |
| RS-03 | Results | P3 | Reserve step 1 | 1440 x 900 | Search ONT and tick EV charging. | No lots listed, with a message saying to clear a filter. | Pass |   |   |   |   |   |
| BK-01 | Booking | P1 | Reserve step 2 | 1440 x 900 | Leave the driver and vehicle form empty and press Reserve. | Error under first name, last name, email, mobile and plate. Focus moves to First name. | Pass |   |   |   |   |   |
| BK-02 | Booking | P2 | Reserve step 2 | 1440 x 900 | Enter email as name@, then name@example, then name@example.com. | First two give an error, third is accepted. | Pass |   |   |   |   |   |
| BK-03 | Booking | P2 | Reserve step 2 | 1440 x 900 | Enter mobile as (213) 555-0148, 213-555-0148, 2135550148, then 555-0148. | First three accepted, the 7-digit number gives an error. | Pass |   |   |   |   |   |
| BK-04 | Booking | P2 | Reserve step 2 | 1440 x 900 | Tick and untick the oversize box. | Oversize line and total go up, then come back down. | New |   |   |   |   |   |
| BK-05 | Booking | P2 | Reserve step 2 | 1440 x 900 | Price BUR Self-park, Dec 8 to Dec 10 (2 days). Apply HOLIDAY10. | Message says the code needs 3 days or more. Price does not change. | New |   |   |   |   |   |
| BK-06 | Booking | P2 | Reserve step 2 | 1440 x 900 | Apply FALL15 to a December stay. | Message says the code has expired. Price does not change. | Pass |   |   |   |   |   |
| BK-07 | Booking | P2 | Reserve step 2 | 1440 x 900 | Apply CREW20 to an ONT stay. | Message says the code is not valid at this lot. Price does not change. | Pass |   |   |   |   |   |
| BK-08 | Booking | P3 | Reserve step 2 | 1440 x 900 | Apply a valid code, then use Remove promo code. | Discount line goes and the first total comes back. | Pass |   |   |   |   |   |
| BK-09 | Booking | P2 | Reserve step 2 | 1440 x 900 | Use Change dates or lot. | Back to step 1 with airport, dates and times still filled in. | Pass |   |   |   |   |   |
| BK-10 | Booking | P1 | Reserve steps 1-3 | 1440 x 900 | Book LAX Century Self-park, Dec 8 to Dec 11, start to finish. | Confirmation shows a number, name, lot and address, dates, plate and the same total as step 2. | Pass |   |   |   |   |   |
| BK-11 | Booking | P2 | Reserve step 2 | 1440 x 900 | Fill in the form and double-click Reserve. | One reservation only (one reservation\_complete event in dataLayer). | Pass |   |   |   |   |   |
| BK-12 | Booking | P3 | Reserve step 3 | 1440 x 900 | Use Print confirmation and look at the preview. | Confirmation prints on one page without the banner, site header or footer. | Fail (WEB-2207) |   |   |   |   |   |
| PR-01 | Price | P1 | Reserve step 2 | 1440 x 900 | Base rate. Price the stay listed for PR-01 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass |   |   |   |   |   |
| PR-02 | Price | P1 | Reserve step 2 | 1440 x 900 | Inside the one-hour grace period. Price the stay listed for PR-02 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass |   |   |   |   |   |
| PR-03 | Price | P1 | Reserve step 2 | 1440 x 900 | Past the one-hour grace period. Price the stay listed for PR-03 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass |   |   |   |   |   |
| PR-04 | Price | P1 | Reserve step 2 | 1440 x 900 | Free 7th day. Price the stay listed for PR-04 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass |   |   |   |   |   |
| PR-05 | Price | P1 | Reserve step 2 | 1440 x 900 | Holiday surcharge, start of window. Price the stay listed for PR-05 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| PR-06 | Price | P1 | Reserve step 2 | 1440 x 900 | Holiday surcharge, end of window. Price the stay listed for PR-06 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| PR-07 | Price | P1 | Reserve step 2 | 1440 x 900 | Holiday surcharge with a free 7th day. Price the stay listed for PR-07 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| PR-08 | Price | P1 | Reserve step 2 | 1440 x 900 | Oversize vehicle. Price the stay listed for PR-08 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| PR-09 | Price | P1 | Reserve step 2 | 1440 x 900 | HOLIDAY10 on a normal stay. Price the stay listed for PR-09 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| PR-10 | Price | P1 | Reserve step 2 | 1440 x 900 | HOLIDAY10 over Thanksgiving. Price the stay listed for PR-10 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| PR-11 | Price | P1 | Reserve step 2 | 1440 x 900 | CREW20. Price the stay listed for PR-11 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass |   |   |   |   |   |
| PR-12 | Price | P1 | Reserve step 2 | 1440 x 900 | Longest stay, oversize. Price the stay listed for PR-12 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New |   |   |   |   |   |
| CT-01 | Content | P2 | All | 1440 x 900 | Compare the banner with the release notes. | Same wording on all three pages. | New |   |   |   |   |   |
| CT-02 | Content | P1 | All | 1440 x 900 | Find every mention of the cancellation window: Home, Help, Reserve step 2, Reserve step 3. | Reads 12 hours everywhere. | New |   |   |   |   |   |
| CT-03 | Content | P2 | Home, Help | 1440 x 900 | Compare the daily rates table and the Help answers with the rate sheet. | Rates, surcharge dates and amount, oversize amount, free days and grace period all agree. | New |   |   |   |   |   |
| RW-01 | Responsive | P1 | Home, Help | 390 x 844 | Scroll each page top to bottom. | One column, nothing cut off, no sideways scrolling. | Pass |   |   |   |   |   |
| RW-02 | Responsive | P1 | Reserve steps 1 and 3 | 390 x 844 | Search LAX, then look at the results. After booking, look at the confirmation. | Nothing cut off or overlapping, no sideways scrolling. | Pass |   |   |   |   |   |
| RW-03 | Responsive | P1 | Reserve step 2 | 390 x 844 | Price LAX Century Self-park, Dec 8 to Dec 11, and scroll the page. | Form and price breakdown fit the screen, amounts can be read without sideways scrolling. | Pass |   |   |   |   |   |
| RW-04 | Responsive | P2 | Reserve steps 1-3 | 768 x 1024 | Book LAX Century Self-park, Dec 8 to Dec 11. | Booking can be finished. Nothing cut off or overlapping on the way. | Pass |   |   |   |   |   |
| RW-05 | Responsive | P2 | All | 390 x 844 | Measure buttons, menu items, text fields and lists (for checkboxes, the label row). | At least 44 px high. | Pass |   |   |   |   |   |
| AX-01 | Accessibility | P1 | Home, Reserve | 1440 x 900 | Book a stay with the keyboard only, starting from the Home page. | Skip link works, every control can be reached and used in a sensible order, focus is always visible, no traps. | Pass |   |   |   |   |   |
| AX-02 | Accessibility | P1 | Home, Reserve | 1440 x 900 | Check each form field's name in the accessibility pane. | Every field has a name that matches its visible label (WCAG 1.3.1, 4.1.2). | Pass |   |   |   |   |   |
| AX-03 | Accessibility | P1 | Reserve | 1440 x 900 | Trigger the form errors and inspect a field with an error. | Error is text, is tied to its field, and the field is marked invalid (WCAG 3.3.1). | Pass |   |   |   |   |   |
| AX-04 | Accessibility | P1 | All | 1440 x 900 | Measure text contrast: body, muted text, links, buttons, banner, header, footer and error messages. | 4.5:1 or better, 3:1 for large text (WCAG 1.4.3). | Pass |   |   |   |   |   |
| AX-05 | Accessibility | P2 | All | 1440 x 900 | Check page language, headings and the Home page picture. | lang is set, one h1 per page, no skipped heading levels, the picture has a text alternative. | Pass |   |   |   |   |   |
| AX-06 | Accessibility | P2 | Reserve step 2 | 1440 x 900 | Tick the oversize box and watch the live region. | New total is announced (WCAG 4.1.3). | Pass |   |   |   |   |   |
| SE-01 | Search engines | P3 | All | 1440 x 900 | Compare each page title and meta description with the release notes. | Match the table, and no two pages share a title. | Pass |   |   |   |   |   |
| SE-02 | Search engines | P3 | All | 1440 x 900 | Check canonical and robots tags. | Match the table in the release notes. | Pass |   |   |   |   |   |
| AN-01 | Analytics | P2 | Reserve | 1440 x 900 | Choose a lot and read dataLayer in the console. | One lot\_select event with lot\_code, parking\_type and days. | Pass |   |   |   |   |   |
| AN-02 | Analytics | P2 | Reserve | 1440 x 900 | Finish a booking with a promo code and read dataLayer. | reservation\_complete carries confirmation, lot\_code, value (same as the total shown), currency and promo\_code. | Pass |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Price checks**

| Price checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Work out each stay from rate sheet RS-LAB-2026-11, then compare with step 2 of the Reserve page. Dollars. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Lot | Parking type | Drop-off | Pick-up | Oversize vehicle | Promo code | Days charged (after free days) | Daily rate charges | Holiday surcharge | Oversize charge | Promo discount | Airport access fee | City parking tax | Expected total | Site total |
| PR-01 | LAX Century | Self-park | 2026-12-08 10:00 | 2026-12-11 10:00 | No |   |   |   |   |   |   |   |   |   |   |
| PR-02 | Burbank Hollywood Way | Covered | 2026-12-09 06:30 | 2026-12-11 07:15 | No |   |   |   |   |   |   |   |   |   |   |
| PR-03 | Ontario Airport Drive | Self-park | 2027-01-05 08:00 | 2027-01-08 10:30 | No |   |   |   |   |   |   |   |   |   |   |
| PR-04 | Orange County MacArthur | Valet | 2026-12-10 12:00 | 2026-12-17 12:00 | No |   |   |   |   |   |   |   |   |   |   |
| PR-05 | LAX Century | Valet | 2026-11-24 05:00 | 2026-11-27 22:00 | No |   |   |   |   |   |   |   |   |   |   |
| PR-06 | Burbank Hollywood Way | Self-park | 2026-11-28 09:00 | 2026-12-02 09:00 | No |   |   |   |   |   |   |   |   |   |   |
| PR-07 | LAX Aviation | Self-park | 2026-11-23 14:00 | 2026-12-02 14:00 | No |   |   |   |   |   |   |   |   |   |   |
| PR-08 | LAX Century | Covered | 2026-12-01 07:00 | 2026-12-04 07:00 | Yes |   |   |   |   |   |   |   |   |   |   |
| PR-09 | LAX Aviation | Self-park | 2026-12-14 11:00 | 2026-12-18 11:00 | No | HOLIDAY10 |   |   |   |   |   |   |   |   |   |
| PR-10 | LAX Aviation | Self-park | 2026-11-24 08:00 | 2026-11-27 08:00 | No | HOLIDAY10 |   |   |   |   |   |   |   |   |   |
| PR-11 | Burbank Hollywood Way | Covered | 2026-12-21 16:00 | 2026-12-26 16:00 | No | CREW20 |   |   |   |   |   |   |   |   |   |
| PR-12 | Ontario Airport Drive | Covered | 2026-12-01 12:00 | 2026-12-31 12:00 | Yes |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Issues**

| Issues |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per cause |   |   |   |   |   |   |   |   |   |   |   |
| Issue # | Case(s) | Severity | Status | Ticket | Page | Viewport | Problem | Steps to repeat | Expected | Actual | Screenshot |

**Sheet: Summary**

| Run summary |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts fill in from the other tabs |   |   |   |   |   |   |
| Suite | Cases | Pass | Fail | Blocked | Not run | No result yet |
| Global | 5 | 0 | 0 | 0 | 0 | 5 |
| Search | 7 | 0 | 0 | 0 | 0 | 7 |
| Results | 3 | 0 | 0 | 0 | 0 | 3 |
| Booking | 12 | 0 | 0 | 0 | 0 | 12 |
| Price | 12 | 0 | 0 | 0 | 0 | 12 |
| Content | 3 | 0 | 0 | 0 | 0 | 3 |
| Responsive | 5 | 0 | 0 | 0 | 0 | 5 |
| Accessibility | 6 | 0 | 0 | 0 | 0 | 6 |
| Search engines | 2 | 0 | 0 | 0 | 0 | 2 |
| Analytics | 2 | 0 | 0 | 0 | 0 | 2 |
| Retest | 3 | 0 | 0 | 0 | 0 | 3 |
| Total | 60 | 0 | 0 | 0 | 0 | 60 |
| Issues | Count |   |   |   |   |   |
| Sev 1 | 0 |   |   |   |   |   |
| Sev 2 | 0 |   |   |   |   |   |
| Sev 3 | 0 |   |   |   |   |   |
| Sev 4 | 0 |   |   |   |   |   |
| Recommendation |   |   |   |   |   |   |
| Reason |   |   |   |   |   |   |
| Sev 3 and 4 still open |   |   |   |   |   |   |
| Tester and date |   |   |   |   |   |   |

## Release\_notes\_2026.11.2.docx

[Open the file](inputs/Release_notes_2026.11.2.docx) · Word document, 38 KB

| **Item**     | **Detail**                                                      |
|--------------|-----------------------------------------------------------------|
| Prepared by  | Stephen Rahman, Web Development                                 |
| On staging   | Monday, November 16, 2026                                       |
| Go/no-go     | Wednesday, November 18, 2026, 10:00 AM, run by Natalie Goldberg |
| Planned push | Wednesday, November 18, 2026, 11:00 PM PT                       |
| Replaces     | 2026.10.3                                                       |

#### What changed

| **Ticket** | **Change**                                                                                                                  | **Pages**           |
|------------|-----------------------------------------------------------------------------------------------------------------------------|---------------------|
| WEB-2251   | Holiday surcharge added to pricing, per rate sheet RS-LAB-2026-11.                                                          | Reserve             |
| WEB-2252   | Promo code HOLIDAY10 added, per the same rate sheet. FALL15 stays in the system as expired.                                 | Reserve             |
| WEB-2253   | Oversize vehicle box and charge added to step 2.                                                                            | Reserve             |
| WEB-2256   | Header and main menu rebuilt. Menu is now Reserve, Lots, Rates, Help. Below tablet width it collapses behind a Menu button. | All                 |
| WEB-2258   | Free cancellation window changes from 24 hours to 12 hours before drop-off, everywhere it is mentioned.                     | Home, Reserve, Help |
| WEB-2259   | Thanksgiving banner added at the top of every page.                                                                         | All                 |
| WEB-2260   | Help page answers rewritten. Page gets its own title and description.                                                       | Help                |
| WEB-2262   | Form errors restyled in the new brand coral. Price breakdown restyled.                                                      | Home, Reserve       |

#### Fixed, ready to retest

| **Ticket** | **Problem**                                                              |
|------------|--------------------------------------------------------------------------|
| WEB-2188   | EV charging filter listed lots without chargers.                         |
| WEB-2231   | Promo codes typed in lower case were turned down.                        |
| WEB-2240   | Screen readers were not told whether the mobile menu was open or closed. |

#### Known, not in this release

| **Ticket** | **Problem**                                                                                   |
|------------|-----------------------------------------------------------------------------------------------|
| WEB-2207   | Printed confirmation includes the site header and footer. Rated Sev 4. Planned for 2026.12.1. |

#### Copy and tags

Banner: "Thanksgiving travel: a \$6 per day holiday surcharge applies to parking days that start November 24–30. Reserve early, lots fill up."

| **Page**     | **Title**                                                      | **Meta description**                                                                                                           | **Canonical**                                  | **Robots**      |
|--------------|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|-----------------|
| index.html   | Airport Parking at LAX, BUR, ONT and SNA \| Corvina Park & Fly | Reserve airport parking near LAX, Burbank, Ontario and Orange County. Free shuttle, every 7th day free, and free cancellation. | https://www.corvinaparkandfly.com/             | index, follow   |
| reserve.html | Reserve Airport Parking \| Corvina Park & Fly                  | Choose a lot, see your full price with taxes and fees, and reserve airport parking in about two minutes.                       | https://www.corvinaparkandfly.com/reserve.html | noindex, follow |
| help.html    | Help and Parking FAQ \| Corvina Park & Fly                     | Answers about cancellations, holiday rates, oversize vehicles, EV charging and how parking days are counted.                   | https://www.corvinaparkandfly.com/help.html    | index, follow   |

#### Staging copy

The staging clock is fixed at Tuesday, November 17, 2026, 9:00 AM. Bookings on staging are not sent to the lots and no email goes out. Analytics events collect in window.dataLayer and are not sent anywhere.

## build/help.html

[Open the file](inputs/build/help.html) · web page, 4 KB

```
Reserve Airport Parking | Corvina Park & Fly 

 Skip to main content 
 Thanksgiving travel: a $6 per day holiday surcharge applies to parking days that start November 24–30. Reserve early, lots fill up.

       Corvina Park & Fly 

      Menu

        Reserve 

        Lots 

        Rates 

        Help 

   Help

   Reservations and rates

     Can I cancel my reservation? 
     Yes. Cancel free up to 12 hours before your drop-off time. After that, the first day's rate is charged.

     What is the holiday surcharge? 
     Parking days that start November 24 through November 30, 2026 cost $6 more per day at every lot. Days before and after are at the normal rate.

     How is a parking day counted? 
     Each parking day is 24 hours from your drop-off time. You have one extra hour to pick up. After that, another day is charged.

     How does the free 7th day work? 
     Days 7, 14, 21 and 28 of your stay are free, including any surcharges for those days. The discount is taken off automatically.

     Is my vehicle oversize? 
     Vehicles over 17 feet long or 6 feet 8 inches tall are oversize and cost $8 more per day. Check the oversize box when you reserve.

     Which lots have EV charging? 
     LAX Century, Burbank Hollywood Way and Orange County MacArthur have Level 2 chargers. Use the EV charging filter when you search.

     How long can I park? 
     Online reservations can be up to 30 days. For longer stays, call (888) 555-0142.

     How late can I reserve? 
     Up to 2 hours before your drop-off time.

   Still need a hand?

   Call  (888) 555-0142  and have your confirmation number ready.

     Questions about a reservation? Call  (888) 555-0142 , 24 hours a day.

     © 2026 Corvina Parking Group, Los Angeles, CA. All rights reserved.
```

## build/index.html

[Open the file](inputs/build/index.html) · web page, 7 KB

```
Airport Parking at LAX, BUR, ONT and SNA | Corvina Park & Fly 

 Skip to main content 
 Thanksgiving travel: a $6 per day holiday surcharge applies to parking days that start November 24–30. Reserve early, lots fill up.

       Corvina Park & Fly 

      Menu

        Reserve 

        Lots 

        Rates 

        Help 

         Park near the airport. We'll get you to the terminal.

         Five lots across the LA Basin, with a free shuttle and every 7th day free.

           Airport 
           
             Choose an airport 
             Los Angeles (LAX) 
             Burbank (BUR) 
             Ontario (ONT) 
             Orange County (SNA) 

           Drop-off date 

           Drop-off time 

           Pick-up date 

           Pick-up time 

         Find parking 

     Our lots

         LAX

         LAX Century

         5790 W. Century Blvd., Los Angeles, CA 90045

         Self-park, covered and valet. EV charging. Shuttle every 10 minutes.

         LAX

         LAX Aviation

         9925 Aviation Blvd., Los Angeles, CA 90045

         Self-park and valet. Shuttle every 15 minutes.

         BUR

         Burbank Hollywood Way

         2940 N. Hollywood Way, Burbank, CA 91505

         Self-park and covered. EV charging. Five-minute walk to the terminal.

         ONT

         Ontario Airport Drive

         2155 E. Airport Dr., Ontario, CA 91761

         Self-park and covered. Shuttle every 15 minutes.

         SNA

         Orange County MacArthur

         18755 MacArthur Blvd., Irvine, CA 92612

         Self-park and valet. EV charging. Shuttle every 15 minutes.

     Daily rates

         Rates per 24-hour parking day, before taxes and fees 
           Lot  Self-park  Covered  Valet 

            LAX Century  $24  $31  $39 

            LAX Aviation  $19  –  $28 

            Burbank Hollywood Way  $22  $27  – 

            Ontario Airport Drive  $14  $19  – 

            Orange County MacArthur  $18  –  $26 

     Every 7th day is free. Oversize vehicles are $8 more per day. Cancel free up to 12 hours before drop-off.

     Questions about a reservation? Call  (888) 555-0142 , 24 hours a day.

     © 2026 Corvina Parking Group, Los Angeles, CA. All rights reserved.
```

## build/reserve.html

[Open the file](inputs/build/reserve.html) · web page, 7 KB

```
Reserve Airport Parking | Corvina Park & Fly 

 Skip to main content 
 Thanksgiving travel: a $6 per day holiday surcharge applies to parking days that start November 24–30. Reserve early, lots fill up.

       Corvina Park & Fly 

      Menu

        Reserve 

        Lots 

        Rates 

        Help 

   Reserve parking

     Step 1 of 3: Choose a lot

           Airport 
           
             Choose an airport 
             Los Angeles (LAX) 
             Burbank (BUR) 
             Ontario (ONT) 
             Orange County (SNA) 

           Drop-off date 

           Drop-off time 

           Pick-up date 

           Pick-up time 

         Update results 

           Covered parking 
           EV charging 

     Step 2 of 3: Your details

         Driver and vehicle

            First name  

            Last name  

          Email  

          Mobile phone  

            License plate  

            Plate state 
              CA  AZ  NV  OR  WA  Other  

           My vehicle is oversize (over 17 ft long or 6 ft 8 in tall) 
         Reserve now, pay at the lot 
         Free cancellation up to 24 hours before drop-off. Your card is not charged today.

         Your price

           Price breakdown 
            
             Total   

            Promo code  

           Apply 

         Remove promo code 
         Change dates or lot 

     Step 3 of 3: You're booked

       Confirmation number

       Plans change? Cancel free up to 12 hours before drop-off by calling (888) 555-0142.

       Print confirmation 

     Questions about a reservation? Call  (888) 555-0142 , 24 hours a day.

     © 2026 Corvina Parking Group, Los Angeles, CA. All rights reserved.
```

## build/site.css

[Open the file](inputs/build/site.css) · style sheet, 7 KB

```
/* Corvina Park & Fly - site.css - build 2026.11.2 */
:root {
  --navy: #12324a;
  --teal: #0b6f6a;
  --coral: #e2573b;
  --ink: #1d2730;
  --muted: #56616c;
  --line: #d5dce2;
  --field: #6b7785;
  --wash: #f3f6f8;
}
*, *::before, *::after { box-sizing: border-box; }
html { font-size: 100%; }
body { margin: 0; font: 1rem/1.5 "Segoe UI", "Helvetica Neue", Arial, sans-serif; color: var(--ink); background: var(--wash); }
h1, h2, h3 { line-height: 1.2; color: var(--navy); margin: 0 0 .6em; }
h1 { font-size: 2rem; }
h2 { font-size: 1.4rem; }
h3 { font-size: 1.1rem; }
p { margin: 0 0 1em; }
a { color: var(--teal); }
ul { margin: 0; padding: 0; list-style: none; }
main:focus, h2:focus { outline: none; }
a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible, summary:focus-visible { outline: 3px solid #b4531a; outline-offset: 2px; }
[hidden] { display: none !important; }
.wrap { max-width: 1160px; margin: 0 auto; padding: 0 16px; }
.muted { color: var(--muted); }
.small { font-size: .875rem; margin-top: 10px; }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.skip { position: absolute; left: 8px; top: -60px; background: #fff; padding: 10px 16px; z-index: 10; }
.skip:focus { top: 8px; }

/* banner, header and nav */
.banner { margin: 0; padding: 10px 16px; background: #fbe3bd; color: #3b2a08; text-align: center; font-size: .9375rem; }
.site-header { background: var(--navy); color: #fff; }
.header-row { display: flex; align-items: center; justify-content: space-between; min-height: 68px; padding-top: 12px; padding-bottom: 12px; flex-wrap: wrap; }
.logo { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; color: #fff; font-weight: 700; font-size: 1.15rem; text-decoration: none; }
.site-header a:focus-visible, .site-header button:focus-visible { outline-color: #f6b756; }
.menu-btn { display: none; align-items: center; gap: 8px; min-height: 44px; padding: 0 14px; border: 1px solid #fff; border-radius: 6px; background: transparent; color: #fff; font: inherit; cursor: pointer; }
.site-nav { display: none; }
.site-nav a { display: flex; align-items: center; min-height: 44px; padding: 0 16px; color: #fff; text-decoration: none; }
.site-nav a:hover, .site-nav a[aria-current] { text-decoration: underline; text-decoration-thickness: 3px; text-underline-offset: 8px; }

/* home */
.hero { background: linear-gradient(#cfe6ee, var(--wash)); padding: 32px 0; }
.hero-grid { display: grid; gap: 16px; align-items: center; margin-bottom: 20px; }
.hero-art { width: 100%; max-width: 420px; height: auto; border-radius: 12px; background: #7fb4c9; justify-self: end; }
.lede { font-size: 1.15rem; }
.block { padding-top: 28px; padding-bottom: 28px; }
.lot-grid { display: grid; gap: 16px; }
.lot-tile, .card { background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 16px; }
.lot-tile p { margin-bottom: .5em; }
.tag { display: inline-block; padding: 2px 10px; border-radius: 20px; background: var(--navy); color: #fff; font-size: .8125rem; font-weight: 700; }
.table-box { background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 8px 16px; margin-bottom: 12px; }
.rates { width: 100%; border-collapse: collapse; }
.rates caption { text-align: left; color: var(--muted); padding: 6px 0; }
.rates th, .rates td { text-align: left; padding: 10px 6px; border-top: 1px solid var(--line); }

/* forms */
.search { display: grid; gap: 14px; background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 16px; margin-bottom: 20px; }
.field { display: flex; flex-direction: column; min-width: 0; }
.field label { font-weight: 600; margin-bottom: 4px; }
input[type=text], input[type=email], input[type=tel], input[type=date], select { width: 100%; min-height: 48px; padding: 8px 10px; border: 1px solid var(--field); border-radius: 6px; background: #fff; color: var(--ink); font: inherit; }
[aria-invalid=true] { border: 2px solid var(--coral) !important; }
.error { margin: 4px 0 0; color: var(--coral); font-size: .875rem; }
.check { display: flex; align-items: center; gap: 10px; min-height: 44px; cursor: pointer; }
.check input { width: 22px; height: 22px; flex: none; }
.btn { min-height: 48px; padding: 10px 22px; border: 2px solid var(--teal); border-radius: 6px; background: var(--teal); color: #fff; font: inherit; font-weight: 700; cursor: pointer; }
.btn:hover { background: #085450; }
.btn.alt { background: #fff; color: var(--teal); }
.btn.text { display: block; border-color: transparent; background: none; color: var(--teal); padding-left: 0; text-decoration: underline; }

/* booking */
.booking, .help { padding-top: 28px; padding-bottom: 40px; }
.filters { display: flex; flex-wrap: wrap; gap: 4px 24px; }
.result-list { display: grid; gap: 14px; }
.result-list .opts { display: flex; flex-wrap: wrap; gap: 10px; }
.two-col { display: grid; gap: 20px; align-items: start; }
.two-col > * { min-width: 0; }
.two-col .field { margin-bottom: 14px; }
.two-col form .btn { margin-top: 10px; }
.pair { display: grid; grid-template-columns: 1fr 1fr; gap: 0 14px; }
.price-lines { width: 100%; min-width: 420px; border-collapse: collapse; margin-bottom: 16px; }
.price-lines th, .price-lines td { padding: 8px 0; border-top: 1px solid var(--line); font-weight: 400; text-align: left; }
.price-lines td { text-align: right; }
.price-lines tfoot th, .price-lines tfoot td { font-weight: 700; font-size: 1.2rem; border-top: 2px solid var(--navy); }
.promo { display: flex; align-items: flex-end; gap: 10px; }
.promo .field { flex: 1; margin-bottom: 0; }
.conf { font-size: 1.6rem; font-weight: 700; color: var(--navy); }
dl { display: grid; grid-template-columns: max-content 1fr; gap: 6px 18px; }
dt { color: var(--muted); }
dd { margin: 0; }
.faq { background: #fff; border: 1px solid var(--line); border-radius: 8px; margin-bottom: 10px; padding: 0 16px; }
.faq summary { padding: 12px 0; min-height: 44px; font-weight: 600; cursor: pointer; }
.help h2 { margin-top: 24px; }

.site-footer { background: var(--navy); color: #fff; padding: 24px 0 12px; }
.site-footer a { color: #fff; }

/* small screens */
@media (max-width: 767px) {
  h1 { font-size: 1.6rem; }
  .menu-btn { display: inline-flex; }
  .site-nav { width: 100%; }
  .site-nav.open { display: block; padding-bottom: 12px; }
  .hero-art { display: none; }
}
@media (min-width: 600px) {
  .lot-grid { grid-template-columns: 1fr 1fr; }
  .search { grid-template-columns: 1fr 1fr; align-items: start; }
  .search .btn { align-self: end; }
  .hero-grid { grid-template-columns: 1.2fr 1fr; }
}
/* desktop */
@media (min-width: 769px) {
  .site-nav { display: block; }
  .site-nav ul { display: flex; }
}
@media (min-width: 960px) {
  h1 { font-size: 2.4rem; }
  .lot-grid { grid-template-columns: repeat(3, 1fr); }
  .search { grid-template-columns: 1.5fr 1.2fr 1fr 1.2fr 1fr auto; }
  .search .btn { align-self: start; margin-top: 28px; }
  .two-col { grid-template-columns: 1.3fr 1fr; }
}
```

## build/site.js

[Open the file](inputs/build/site.js) · JavaScript code, 12 KB

```
/* Corvina Park & Fly - site.js - build 2026.11.2 */
(function () {
  'use strict';

  window.dataLayer = window.dataLayer || [];

  // Staging clock. Production build uses the server time.
  var NOW = Date.UTC(2026, 10, 17, 9, 0);

  var MIN = 60000, DAY = 1440;
  var MAX_DAYS = 30, NOTICE_MIN = 120, GRACE_MIN = 60;

  // amounts in cents
  var LOTS = [
    { code: 'LAX-CEN', airport: 'LAX', name: 'LAX Century', address: '5790 W. Century Blvd., Los Angeles, CA 90045', ev: true, rates: { self: 2400, covered: 3100, valet: 3900 }, fee: 425, tax: 10 },
    { code: 'LAX-AVI', airport: 'LAX', name: 'LAX Aviation', address: '9925 Aviation Blvd., Los Angeles, CA 90045', ev: false, rates: { self: 1900, valet: 2800 }, fee: 425, tax: 10 },
    { code: 'BUR-HWY', airport: 'BUR', name: 'Burbank Hollywood Way', address: '2940 N. Hollywood Way, Burbank, CA 91505', ev: true, rates: { self: 2200, covered: 2700 }, fee: 300, tax: 12 },
    { code: 'ONT-APD', airport: 'ONT', name: 'Ontario Airport Drive', address: '2155 E. Airport Dr., Ontario, CA 91761', ev: false, rates: { self: 1400, covered: 1900 }, fee: 0, tax: 0 },
    { code: 'SNA-MAC', airport: 'SNA', name: 'Orange County MacArthur', address: '18755 MacArthur Blvd., Irvine, CA 92612', ev: true, rates: { self: 1800, valet: 2600 }, fee: 200, tax: 0 }
  ];
  var TYPES = { self: 'Self-park', covered: 'Covered', valet: 'Valet' };
  var OVERSIZE = 800;
  var HOLIDAY = { perDay: 600, from: Date.UTC(2026, 10, 24), to: Date.UTC(2026, 10, 30) };
  var PROMOS = {
    HOLIDAY10: { pct: 10, minDays: 3, from: Date.UTC(2026, 10, 17), until: Date.UTC(2027, 0, 5) },
    CREW20: { pct: 20, airports: ['LAX', 'BUR'] },
    FALL15: { pct: 15, until: Date.UTC(2026, 10, 1) }
  };

  function $(id) { return document.getElementById(id); }
  function money(c) { return (c < 0 ? '−' : '') + '$' + (Math.abs(c) / 100).toFixed(2); }
  function stamp(d, t) {
    var a = d.split('-'), b = t.split(':');
    return Date.UTC(+a[0], a[1] - 1, +a[2], +b[0], +b[1]);
  }
  function showWhen(ts) {
    return new Date(ts).toLocaleString('en-US', { timeZone: 'UTC', weekday: 'short', month: 'short', day: 'numeric', year: 'numeric', hour: 'numeric', minute: '2-digit' });
  }

  /* ---------- menu ---------- */
  var menuBtn = $('menuBtn'), nav = $('siteNav');
  function setMenu(open) {
    nav.classList.toggle('open', open);
    nav.setAttribute('aria-expanded', String(open));
  }
  menuBtn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menuBtn.focus(); }
  });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });

  /* ---------- field errors ---------- */
  function setError(input, msg) {
    var id = input.id + 'Err', p = $(id);
    if (!msg) {
      if (p) p.remove();
      input.removeAttribute('aria-invalid');
      input.removeAttribute('aria-describedby');
      return;
    }
    if (!p) {
      p = document.createElement('p');
      p.id = id;
      p.className = 'error';
      input.insertAdjacentElement('afterend', p);
    }
    p.textContent = msg;
    input.setAttribute('aria-invalid', 'true');
    input.setAttribute('aria-describedby', id);
  }
  function applyErrors(inputs, errs) {
    var first = null;
    inputs.forEach(function (i) {
      setError(i, errs[i.id]);
      if (errs[i.id] && !first) first = i;
    });
    if (first) first.focus();
    return !first;
  }

  /* ---------- search ---------- */
  var form = $('searchForm');
  if (!form) return;
  document.querySelectorAll('select.times').forEach(function (s) {
    for (var m = 0; m < DAY; m += 15) {
      var h = Math.floor(m / 60), mm = ('0' + m % 60).slice(-2);
      s.add(new Option((h % 12 || 12) + ':' + mm + (h < 12 ? ' AM' : ' PM'), ('0' + h).slice(-2) + ':' + mm));
    }
    s.value = '12:00';
  });

  function countDays(tIn, tOut) {
    var mins = (tOut - tIn) / MIN;
    return Math.max(1, Math.floor(mins / DAY) + (mins % DAY > GRACE_MIN ? 1 : 0));
  }
  function checkSearch() {
    var errs = {};
    if (!form.airport.value) errs.airport = 'Choose an airport.';
    if (!form.inDate.value) errs.inDate = 'Enter a drop-off date.';
    if (!form.outDate.value) errs.outDate = 'Enter a pick-up date.';
    if (form.inDate.value && !errs.inDate) {
      var tIn = stamp(form.inDate.value, form.inTime.value);
      if (tIn < NOW) errs.inDate = 'Drop-off must be in the future.';
      else if (tIn - NOW < NOTICE_MIN * MIN) errs.inDate = 'Reserve at least 2 hours before drop-off.';
      if (form.outDate.value) {
        var tOut = stamp(form.outDate.value, form.outTime.value);
        if (tOut <= tIn) errs.outDate = 'Pick-up must be after drop-off.';
        else if (countDays(tIn, tOut) > MAX_DAYS) errs.outDate = 'Online stays can be up to 30 days. Call (888) 555-0142 for longer.';
      }
    }
    return applyErrors([form.airport, form.inDate, form.outDate], errs);
  }
  form.addEventListener('submit', function (e) { if (!checkSearch()) e.preventDefault(); });

  if (!$('step1')) return;

  /* ---------- booking ---------- */
  var stay = null, promo = null, sent = false;
  var q = new URLSearchParams(location.search);
  if (q.has('airport')) {
    ['airport', 'inDate', 'inTime', 'outDate', 'outTime'].forEach(function (k) { if (q.get(k)) form[k].value = q.get(k); });
    if (checkSearch()) showResults();
  }

  function showStep(n) {
    [1, 2, 3].forEach(function (i) { $('step' + i).hidden = i !== n; });
    $('step' + n + 'Title').focus();
    window.scrollTo(0, 0);
  }

  function showResults() {
    var tIn = stamp(form.inDate.value, form.inTime.value), tOut = stamp(form.outDate.value, form.outTime.value);
    stay = { tIn: tIn, tOut: tOut, days: countDays(tIn, tOut) };
    var found = LOTS.filter(function (l) {
      return l.airport === form.airport.value && (!$('fCovered').checked || l.rates.covered) && (!$('fEv').checked || l.ev);
    });
    $('resultCount').textContent = found.length
      ? found.length + (found.length === 1 ? ' lot' : ' lots') + ' for ' + stay.days + (stay.days === 1 ? ' day' : ' days')
      : 'No lots at this airport match your filters. Clear a filter to see more.';
    $('resultList').innerHTML = found.map(function (l) {
      return '<li class="card"><h3>' + l.name + '</h3><p>' + l.address + (l.ev ? '<br>EV charging' : '') + '</p><div class="opts">' +
        Object.keys(l.rates).map(function (t) {
          return '<button type="button" class="btn alt" data-lot="' + l.code + '" data-type="' + t + '" aria-label="' + l.name + ', ' + TYPES[t] + ', ' + money(l.rates[t]) + ' per day">' + TYPES[t] + ' ' + money(l.rates[t]) + '/day</button>';
        }).join('') + '</div></li>';
    }).join('');
    $('results').hidden = false;
  }
  $('fCovered').addEventListener('change', showResults);
  $('fEv').addEventListener('change', showResults);

  $('resultList').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-lot]');
    if (!b) return;
    stay.lot = LOTS.filter(function (l) { return l.code === b.dataset.lot; })[0];
    stay.type = b.dataset.type;
    clearPromo();
    $('staySummary').innerHTML = '<strong>' + stay.lot.name + ', ' + TYPES[stay.type] + '</strong><br>' + showWhen(stay.tIn) + ' to<br>' + showWhen(stay.tOut);
    window.dataLayer.push({ event: 'lot_select', lot_code: stay.lot.code, parking_type: stay.type, days: stay.days });
    showPrice();
    showStep(2);
  });

  function price() {
    var rate = stay.lot.rates[stay.type], p = { paid: 0, free: 0, holidayDays: 0 };
    for (var d = 0; d < stay.days; d++) {
      if ((d + 1) % 7 === 0) { p.free++; continue; }
      p.paid++;
      var start = stay.tIn + d * DAY * MIN;
      if (start >= HOLIDAY.from && start <= HOLIDAY.to) p.holidayDays++;
    }
    p.daily = p.paid * rate;
    p.holiday = p.holidayDays * HOLIDAY.perDay;
    p.discount = promo ? Math.round((p.daily + p.holiday) * PROMOS[promo].pct / 100) : 0;
    p.oversize = $('oversize').checked ? p.paid * OVERSIZE : 0;
    p.fee = stay.lot.fee;
    p.tax = Math.round((p.daily + p.holiday - p.discount + p.oversize) * stay.lot.tax / 100);
    p.total = p.daily + p.holiday - p.discount + p.oversize + p.fee + p.tax;
    return p;
  }

  function showPrice() {
    var p = price(), rows = [];
    function days(n) { return n + (n === 1 ? ' day' : ' days'); }
    rows.push([TYPES[stay.type] + ', ' + days(p.paid) + ' at ' + money(stay.lot.rates[stay.type]), money(p.daily)]);
    if (p.free) rows.push(['Free 7th day (' + days(p.free) + ')', money(0)]);
    if (p.holiday) rows.push(['Holiday surcharge, ' + days(p.holidayDays) + ' at ' + money(HOLIDAY.perDay), money(p.holiday)]);
    if (p.oversize) rows.push(['Oversize vehicle, ' + days(p.paid) + ' at ' + money(OVERSIZE), money(p.oversize)]);
    if (p.discount) rows.push(['Promo ' + promo, money(-p.discount)]);
    if (p.fee) rows.push(['Airport access fee', money(p.fee)]);
    if (p.tax) rows.push(['City parking tax (' + stay.lot.tax + '%)', money(p.tax)]);
    $('priceBody').innerHTML = rows.map(function (r) { return '<tr><th scope="row">' + r[0] + '</th><td>' + r[1] + '</td></tr>'; }).join('');
    $('total').textContent = money(p.total);
    $('priceLive').textContent = 'Total is now ' + money(p.total);
  }
  $('oversize').addEventListener('change', showPrice);

  /* ---------- promo ---------- */
  function clearPromo() {
    promo = null;
    $('promo').value = '';
    $('promoMsg').textContent = '';
    $('removePromo').hidden = true;
  }
  $('promoForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var code = $('promo').value.trim().toUpperCase(), r = PROMOS[code], msg = '';
    if (!code) msg = 'Enter a promo code.';
    else if (!r) msg = 'We don’t recognize that code.';
    else if (r.until && stay.tIn >= r.until) msg = 'Code ' + code + ' has expired.';
    else if (r.from && stay.tIn < r.from) msg = 'Code ' + code + ' is not active yet.';
    else if (r.airports && r.airports.indexOf(stay.lot.airport) < 0) msg = 'Code ' + code + ' is not valid at this lot.';
    else if (r.minDays && stay.days < r.minDays) msg = 'Code ' + code + ' needs a stay of ' + r.minDays + ' days or more.';
    promo = msg ? null : code;
    $('promoMsg').textContent = msg || 'Code ' + code + ' applied.';
    $('removePromo').hidden = !promo;
    showPrice();
  });
  $('removePromo').addEventListener('click', function () { clearPromo(); showPrice(); $('promo').focus(); });
  $('changeBtn').addEventListener('click', function () { showStep(1); });

  /* ---------- details and confirmation ---------- */
  $('detailsForm').addEventListener('submit', function (e) {
    e.preventDefault();
    if (sent) return;
    var ids = ['firstName', 'lastName', 'email', 'mobile', 'plate'], v = {}, errs = {};
    ids.forEach(function (i) { v[i] = $(i).value.trim(); });
    if (!v.firstName) errs.firstName = 'Enter a first name.';
    if (!v.lastName) errs.lastName = 'Enter a last name.';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email)) errs.email = v.email ? 'Enter a valid email, like name@example.com.' : 'Enter an email address.';
    if (!/^1?\d{10}$/.test(v.mobile.replace(/[\s().+-]/g, ''))) errs.mobile = v.mobile ? 'Enter a 10-digit phone number.' : 'Enter a mobile phone number.';
    if (!/^[A-Za-z0-9 -]{2,8}$/.test(v.plate)) errs.plate = v.plate ? 'Use 2 to 8 letters and numbers.' : 'Enter a license plate.';
    if (!applyErrors(ids.map($), errs)) return;
    sent = true;
    var p = price(), no = 'CPF-' + stay.lot.code.slice(0, 3) + '-' + String((stay.tIn / MIN + p.total) % 1000000).padStart(6, '0');
    $('confNo').textContent = no;
    var list = [['Driver', v.firstName + ' ' + v.lastName], ['Lot', stay.lot.name + ', ' + TYPES[stay.type]], ['Address', stay.lot.address],
      ['Drop-off', showWhen(stay.tIn)], ['Pick-up', showWhen(stay.tOut)], ['Vehicle', v.plate.toUpperCase() + ' (' + $('plateState').value + ')'], ['Total due at the lot', money(p.total)]];
    $('confList').textContent = '';
    list.forEach(function (r) {
      var dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = r[0]; dd.textContent = r[1];
      $('confList').append(dt, dd);
    });
    window.dataLayer.push({ event: 'reservation_complete', confirmation: no, lot_code: stay.lot.code, value: p.total / 100, currency: 'USD', promo_code: promo || '' });
    showStep(3);
  });
  $('printBtn').addEventListener('click', function () { window.print(); });
})();
```
