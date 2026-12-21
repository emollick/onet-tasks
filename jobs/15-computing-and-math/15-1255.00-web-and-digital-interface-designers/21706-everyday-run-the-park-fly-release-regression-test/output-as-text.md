# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Regression\_run\_2026.11.2.xlsx

[Open the file](output/Regression_run_2026.11.2.xlsx) · Excel workbook, 29 KB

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
| GL-01 | Global | P1 | Home | 1440 x 900 | Open index.html with the browser console open. | Header, search form, lots, daily rates and footer all show. No errors in the console. | Pass | Pass | Header, search form, 5 lots, rates table and footer all show. Console is clean, also on Reserve and Help. |   | Danielle Edwards | 2026-11-17 |
| GL-02 | Global | P1 | All | 1440 x 900 | Use each item in the main menu from each of the three pages. | Items read Reserve, Lots, Rates, Help in that order. Each opens the right page or section. On Reserve and Help the current item is underlined. | New | Pass | Reserve, Lots, Rates, Help in that order. All 12 links (4 items from 3 pages) open the right page or section. Reserve and Help are underlined when current. |   | Danielle Edwards | 2026-11-17 |
| GL-03 | Global | P1 | All | 768 x 1024 | Open each page and look for the main menu. | Either the full menu or the Menu button shows, and every menu item can be reached. | Pass | Fail | Fail on all three pages. At 768 px the header shows only the logo: no menu and no Menu button. 767 px shows the button and 769 px shows the full menu. Help cannot be reached from any page at this width. | 4 | Danielle Edwards | 2026-11-17 |
| GL-04 | Global | P1 | All | 390 x 844 | Open and close the menu with the Menu button. Open it again and press Escape. Open it again and use Help. | Menu opens, closes both ways, and Help opens the Help page. | Pass | Pass | On all three pages the menu opens, closes with the button, closes with Escape, and Help opens the Help page. |   | Danielle Edwards | 2026-11-17 |
| GL-05 | Global | P3 | All | 1440 x 900 | Read the footer on each page. | Phone is (888) 555-0142, copyright is 2026 Corvina Parking Group. | Pass | Pass | Phone (888) 555-0142 and 2026 Corvina Parking Group on all three pages. |   | Danielle Edwards | 2026-11-17 |
| SR-01 | Search | P1 | Home | 1440 x 900 | Open the Airport list. | LAX, BUR, ONT, SNA, plus the 'Choose an airport' prompt. | Pass | Pass | 'Choose an airport', then Los Angeles (LAX), Burbank (BUR), Ontario (ONT), Orange County (SNA). |   | Danielle Edwards | 2026-11-17 |
| SR-02 | Search | P1 | Home | 1440 x 900 | Search LAX, Dec 8 10:00 AM to Dec 11 10:00 AM. | Reserve page opens with the same airport, dates and times filled in and 2 lots for 3 days. | Pass | Pass | Reserve opens with LAX, 12/08/2026 10:00 AM and 12/11/2026 10:00 AM filled in, and '2 lots for 3 days'. |   | Danielle Edwards | 2026-11-17 |
| SR-03 | Search | P2 | Home | 1440 x 900 | Submit the form with nothing filled in. | Error under airport, drop-off date and pick-up date. Focus moves to Airport. Page does not change. | Pass | Pass | All three errors show. Focus is on Airport. Still on Home. |   | Danielle Edwards | 2026-11-17 |
| SR-04 | Search | P2 | Home | 1440 x 900 | Search BUR, Dec 10 to Dec 9. | Pick-up date error. Page does not change. | Pass | Pass | 'Pick-up must be after drop-off.' Still on Home. |   | Danielle Edwards | 2026-11-17 |
| SR-05 | Search | P2 | Home | 1440 x 900 | Search BUR, Nov 16 to Nov 19. | Drop-off date error for a date in the past. | Pass | Pass | 'Drop-off must be in the future.' Still on Home. |   | Danielle Edwards | 2026-11-17 |
| SR-06 | Search | P2 | Home | 1440 x 900 | Search BUR, Nov 17 10:30 AM to Nov 19 10:30 AM. | Drop-off date error for less than 2 hours' notice. | Pass | Pass | 'Reserve at least 2 hours before drop-off.' Still on Home. 11:00 AM, exactly 2 hours, is accepted. |   | Danielle Edwards | 2026-11-17 |
| SR-07 | Search | P2 | Home | 1440 x 900 | Search ONT, Dec 1 12:00 PM to Jan 1 12:00 PM (31 days). | Pick-up date error with the 30-day limit and the phone number. | Pass | Pass | 'Online stays can be up to 30 days. Call (888) 555-0142 for longer.' Still on Home. |   | Danielle Edwards | 2026-11-17 |
| RS-01 | Results | P1 | Reserve step 1 | 1440 x 900 | Search each airport in turn. | Lots, parking types and daily rates match rate sheet RS-LAB-2026-11. | Pass | Pass | All 5 lots, their parking types and all daily rates match the rate sheet. EV charging is listed on the right 3 lots. |   | Danielle Edwards | 2026-11-17 |
| RS-02 | Results | P2 | Reserve step 1 | 1440 x 900 | Search LAX and tick Covered parking. Untick it. | Covered shows LAX Century only. Unticking brings back both lots. | Pass | Pass | Ticked: LAX Century only. Unticked: both lots. See issue 8 for a problem with the filters found outside this case. |   | Danielle Edwards | 2026-11-17 |
| RS-03 | Results | P3 | Reserve step 1 | 1440 x 900 | Search ONT and tick EV charging. | No lots listed, with a message saying to clear a filter. | Pass | Pass | No lots listed. 'No lots at this airport match your filters. Clear a filter to see more.' |   | Danielle Edwards | 2026-11-17 |
| BK-01 | Booking | P1 | Reserve step 2 | 1440 x 900 | Leave the driver and vehicle form empty and press Reserve. | Error under first name, last name, email, mobile and plate. Focus moves to First name. | Pass | Pass | Errors under all five fields. Focus is on First name. |   | Danielle Edwards | 2026-11-17 |
| BK-02 | Booking | P2 | Reserve step 2 | 1440 x 900 | Enter email as name@, then name@example, then name@example.com. | First two give an error, third is accepted. | Pass | Pass | name@ and name@example give 'Enter a valid email, like name@example.com.' name@example.com is accepted. |   | Danielle Edwards | 2026-11-17 |
| BK-03 | Booking | P2 | Reserve step 2 | 1440 x 900 | Enter mobile as (213) 555-0148, 213-555-0148, 2135550148, then 555-0148. | First three accepted, the 7-digit number gives an error. | Pass | Pass | First three accepted. 555-0148 gives 'Enter a 10-digit phone number.' |   | Danielle Edwards | 2026-11-17 |
| BK-04 | Booking | P2 | Reserve step 2 | 1440 x 900 | Tick and untick the oversize box. | Oversize line and total go up, then come back down. | New | Pass | LAX Century Self-park, Dec 8 to Dec 11: \$83.45, up to \$109.85 with a \$24.00 oversize line, back to \$83.45. |   | Danielle Edwards | 2026-11-17 |
| BK-05 | Booking | P2 | Reserve step 2 | 1440 x 900 | Price BUR Self-park, Dec 8 to Dec 10 (2 days). Apply HOLIDAY10. | Message says the code needs 3 days or more. Price does not change. | New | Pass | 'Code HOLIDAY10 needs a stay of 3 days or more.' Total stays \$52.28. |   | Danielle Edwards | 2026-11-17 |
| BK-06 | Booking | P2 | Reserve step 2 | 1440 x 900 | Apply FALL15 to a December stay. | Message says the code has expired. Price does not change. | Pass | Pass | 'Code FALL15 has expired.' Total stays \$83.45 (LAX Century Self-park, Dec 8 to Dec 11). |   | Danielle Edwards | 2026-11-17 |
| BK-07 | Booking | P2 | Reserve step 2 | 1440 x 900 | Apply CREW20 to an ONT stay. | Message says the code is not valid at this lot. Price does not change. | Pass | Pass | 'Code CREW20 is not valid at this lot.' Total stays \$42.00 (ONT Self-park, Dec 8 to Dec 11). |   | Danielle Edwards | 2026-11-17 |
| BK-08 | Booking | P3 | Reserve step 2 | 1440 x 900 | Apply a valid code, then use Remove promo code. | Discount line goes and the first total comes back. | Pass | Pass | HOLIDAY10 takes \$83.45 to \$75.53. Remove promo code clears the line and the total goes back to \$83.45. |   | Danielle Edwards | 2026-11-17 |
| BK-09 | Booking | P2 | Reserve step 2 | 1440 x 900 | Use Change dates or lot. | Back to step 1 with airport, dates and times still filled in. | Pass | Pass | Back to step 1 with LAX, both dates and both times still filled in. |   | Danielle Edwards | 2026-11-17 |
| BK-10 | Booking | P1 | Reserve steps 1-3 | 1440 x 900 | Book LAX Century Self-park, Dec 8 to Dec 11, start to finish. | Confirmation shows a number, name, lot and address, dates, plate and the same total as step 2. | Pass | Pass | CPF-LAX-953745. Name, lot, address, dates and plate are right. Total is \$83.45 on steps 2 and 3. |   | Danielle Edwards | 2026-11-17 |
| BK-11 | Booking | P2 | Reserve step 2 | 1440 x 900 | Fill in the form and double-click Reserve. | One reservation only (one reservation\_complete event in dataLayer). | Pass | Pass | One reservation\_complete event after a double-click. |   | Danielle Edwards | 2026-11-17 |
| BK-12 | Booking | P3 | Reserve step 3 | 1440 x 900 | Use Print confirmation and look at the preview. | Confirmation prints on one page without the banner, site header or footer. | Fail (WEB-2207) | Fail | Prints on one page, but the site header and footer still print (WEB-2207, known). The new banner and the Print confirmation button print too. | 10 | Danielle Edwards | 2026-11-17 |
| PR-01 | Price | P1 | Reserve step 2 | 1440 x 900 | Base rate. Price the stay listed for PR-01 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass | Pass | Every line matches. Total \$83.45. |   | Danielle Edwards | 2026-11-17 |
| PR-02 | Price | P1 | Reserve step 2 | 1440 x 900 | Inside the one-hour grace period. Price the stay listed for PR-02 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass | Pass | Every line matches. Total \$63.48. |   | Danielle Edwards | 2026-11-17 |
| PR-03 | Price | P1 | Reserve step 2 | 1440 x 900 | Past the one-hour grace period. Price the stay listed for PR-03 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass | Pass | Every line matches. Total \$56.00. |   | Danielle Edwards | 2026-11-17 |
| PR-04 | Price | P1 | Reserve step 2 | 1440 x 900 | Free 7th day. Price the stay listed for PR-04 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass | Pass | Every line matches. Total \$158.00. |   | Danielle Edwards | 2026-11-17 |
| PR-05 | Price | P1 | Reserve step 2 | 1440 x 900 | Holiday surcharge, start of window. Price the stay listed for PR-05 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Pass | Every line matches. Total \$202.25. |   | Danielle Edwards | 2026-11-17 |
| PR-06 | Price | P1 | Reserve step 2 | 1440 x 900 | Holiday surcharge, end of window. Price the stay listed for PR-06 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Fail | Holiday surcharge is 2 days, \$12.00. It should be 3 days, \$18.00 (Nov 28, 29, 30). Tax \$12.00, should be \$12.72. Total \$115.00, should be \$121.72. | 1 | Danielle Edwards | 2026-11-17 |
| PR-07 | Price | P1 | Reserve step 2 | 1440 x 900 | Holiday surcharge with a free 7th day. Price the stay listed for PR-07 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Fail | Holiday surcharge is 5 days, \$30.00. It should be 6 days, \$36.00 (Nov 24 to 28 and Nov 30). Tax \$18.20, should be \$18.80. Total \$204.45, should be \$211.05. The free 7th day, Nov 29, is handled correctly. | 1 | Danielle Edwards | 2026-11-17 |
| PR-08 | Price | P1 | Reserve step 2 | 1440 x 900 | Oversize vehicle. Price the stay listed for PR-08 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Pass | Every line matches. Total \$132.95. |   | Danielle Edwards | 2026-11-17 |
| PR-09 | Price | P1 | Reserve step 2 | 1440 x 900 | HOLIDAY10 on a normal stay. Price the stay listed for PR-09 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Pass | Every line matches. Total \$79.49. |   | Danielle Edwards | 2026-11-17 |
| PR-10 | Price | P1 | Reserve step 2 | 1440 x 900 | HOLIDAY10 over Thanksgiving. Price the stay listed for PR-10 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Fail | HOLIDAY10 takes off \$7.50. It should be \$5.70, 10% of the daily rate only. Tax \$6.75, should be \$6.93. Total \$78.50, should be \$80.48. | 2 | Danielle Edwards | 2026-11-17 |
| PR-11 | Price | P1 | Reserve step 2 | 1440 x 900 | CREW20. Price the stay listed for PR-11 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | Pass | Pass | Every line matches. Total \$123.96. |   | Danielle Edwards | 2026-11-17 |
| PR-12 | Price | P1 | Reserve step 2 | 1440 x 900 | Longest stay, oversize. Price the stay listed for PR-12 on the Price checks tab. | Every line and the total match the total worked out from rate sheet RS-LAB-2026-11. | New | Pass | Every line matches. Total \$702.00. |   | Danielle Edwards | 2026-11-17 |
| CT-01 | Content | P2 | All | 1440 x 900 | Compare the banner with the release notes. | Same wording on all three pages. | New | Pass | Word for word the same as the release notes on Home, Reserve and Help. |   | Danielle Edwards | 2026-11-17 |
| CT-02 | Content | P1 | All | 1440 x 900 | Find every mention of the cancellation window: Home, Help, Reserve step 2, Reserve step 3. | Reads 12 hours everywhere. | New | Fail | Reserve step 2 still says 24 hours: 'Free cancellation up to 24 hours before drop-off.' Home, Help and step 3 say 12 hours. | 3 | Danielle Edwards | 2026-11-17 |
| CT-03 | Content | P2 | Home, Help | 1440 x 900 | Compare the daily rates table and the Help answers with the rate sheet. | Rates, surcharge dates and amount, oversize amount, free days and grace period all agree. | New | Pass | All agree with the rate sheet. Not checked: Help says a late cancellation is charged the first day's rate, which is not in the rate sheet or the release notes. |   | Danielle Edwards | 2026-11-17 |
| RW-01 | Responsive | P1 | Home, Help | 390 x 844 | Scroll each page top to bottom. | One column, nothing cut off, no sideways scrolling. | Pass | Pass | One column on both pages, nothing cut off, no sideways scrolling, with all the Help answers open. |   | Danielle Edwards | 2026-11-17 |
| RW-02 | Responsive | P1 | Reserve steps 1 and 3 | 390 x 844 | Search LAX, then look at the results. After booking, look at the confirmation. | Nothing cut off or overlapping, no sideways scrolling. | Pass | Pass | Results and confirmation both fit 390 px. No overlap, no sideways scrolling. |   | Danielle Edwards | 2026-11-17 |
| RW-03 | Responsive | P1 | Reserve step 2 | 390 x 844 | Price LAX Century Self-park, Dec 8 to Dec 11, and scroll the page. | Form and price breakdown fit the screen, amounts can be read without sideways scrolling. | Pass | Fail | The form fits, but the price breakdown is wider than the screen. The page is 453 px wide on a 390 px screen, and every amount, including the total, is off the right edge until you scroll sideways. | 5 | Danielle Edwards | 2026-11-17 |
| RW-04 | Responsive | P2 | Reserve steps 1-3 | 768 x 1024 | Book LAX Century Self-park, Dec 8 to Dec 11. | Booking can be finished. Nothing cut off or overlapping on the way. | Pass | Pass | Booked start to finish. Nothing cut off or overlapping. The missing menu at this width is logged under GL-03. |   | Danielle Edwards | 2026-11-17 |
| RW-05 | Responsive | P2 | All | 390 x 844 | Measure buttons, menu items, text fields and lists (for checkboxes, the label row). | At least 44 px high. | Pass | Pass | Menu button, logo, menu items and filter rows are 44 px. Text fields, lists, buttons and Help questions are 48 px. |   | Danielle Edwards | 2026-11-17 |
| AX-01 | Accessibility | P1 | Home, Reserve | 1440 x 900 | Book a stay with the keyboard only, starting from the Home page. | Skip link works, every control can be reached and used in a sensible order, focus is always visible, no traps. | Pass | Pass | Home to confirmation without the mouse. Skip link works, order is sensible, focus shows on every control, no traps. |   | Danielle Edwards | 2026-11-17 |
| AX-02 | Accessibility | P1 | Home, Reserve | 1440 x 900 | Check each form field's name in the accessibility pane. | Every field has a name that matches its visible label (WCAG 1.3.1, 4.1.2). | Pass | Pass | All 20 fields on the two pages have a name that matches the label. |   | Danielle Edwards | 2026-11-17 |
| AX-03 | Accessibility | P1 | Reserve | 1440 x 900 | Trigger the form errors and inspect a field with an error. | Error is text, is tied to its field, and the field is marked invalid (WCAG 3.3.1). | Pass | Pass | Errors are text, set as the field's description, and the field is marked invalid. Checked on both step 1 and step 2 forms. |   | Danielle Edwards | 2026-11-17 |
| AX-04 | Accessibility | P1 | All | 1440 x 900 | Measure text contrast: body, muted text, links, buttons, banner, header, footer and error messages. | 4.5:1 or better, 3:1 for large text (WCAG 1.4.3). | Pass | Fail | Error messages fail: coral #E2573B on white is 3.71:1 at 14 px. Everything else passes. The next lowest is the Help page phone link at 5.53:1. | 6 | Danielle Edwards | 2026-11-17 |
| AX-05 | Accessibility | P2 | All | 1440 x 900 | Check page language, headings and the Home page picture. | lang is set, one h1 per page, no skipped heading levels, the picture has a text alternative. | Pass | Pass | lang is en-US, one h1 per page, no skipped levels. Picture is described as a shuttle van leaving a lot as a plane takes off. |   | Danielle Edwards | 2026-11-17 |
| AX-06 | Accessibility | P2 | Reserve step 2 | 1440 x 900 | Tick the oversize box and watch the live region. | New total is announced (WCAG 4.1.3). | Pass | Pass | The live region changes to 'Total is now \$109.85', and to 'Total is now \$83.45' when unticked. Checked in Chrome, not with a screen reader. |   | Danielle Edwards | 2026-11-17 |
| SE-01 | Search engines | P3 | All | 1440 x 900 | Compare each page title and meta description with the release notes. | Match the table, and no two pages share a title. | Pass | Fail | Help has the Reserve page's title, 'Reserve Airport Parking \| Corvina Park &amp; Fly'. Home and Reserve titles and all three descriptions match. | 9 | Danielle Edwards | 2026-11-17 |
| SE-02 | Search engines | P3 | All | 1440 x 900 | Check canonical and robots tags. | Match the table in the release notes. | Pass | Pass | Canonical and robots tags match on all three pages. |   | Danielle Edwards | 2026-11-17 |
| AN-01 | Analytics | P2 | Reserve | 1440 x 900 | Choose a lot and read dataLayer in the console. | One lot\_select event with lot\_code, parking\_type and days. | Pass | Pass | One lot\_select: lot\_code LAX-CEN, parking\_type self, days 3. |   | Danielle Edwards | 2026-11-17 |
| AN-02 | Analytics | P2 | Reserve | 1440 x 900 | Finish a booking with a promo code and read dataLayer. | reservation\_complete carries confirmation, lot\_code, value (same as the total shown), currency and promo\_code. | Pass | Pass | LAX Century with HOLIDAY10. value is 75.53, the same as the total shown. confirmation, lot\_code, currency USD and promo\_code HOLIDAY10 are all there. |   | Danielle Edwards | 2026-11-17 |

… (3 more rows in the original file)

**Sheet: Price checks**

| Price checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Work out each stay from rate sheet RS-LAB-2026-11, then compare with step 2 of the Reserve page. Dollars. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Lot | Parking type | Drop-off | Pick-up | Oversize vehicle | Promo code | Days charged (after free days) | Daily rate charges | Holiday surcharge | Oversize charge | Promo discount | Airport access fee | City parking tax | Expected total | Site total |
| PR-01 | LAX Century | Self-park | 2026-12-08 10:00 | 2026-12-11 10:00 | No |   | 3 | 72 | 0 | 0 | 0 | 4.25 | 7.2 | 83.45 | 83.45 |
| PR-02 | Burbank Hollywood Way | Covered | 2026-12-09 06:30 | 2026-12-11 07:15 | No |   | 2 | 54 | 0 | 0 | 0 | 3 | 6.48 | 63.48 | 63.48 |
| PR-03 | Ontario Airport Drive | Self-park | 2027-01-05 08:00 | 2027-01-08 10:30 | No |   | 4 | 56 | 0 | 0 | 0 | 0 | 0 | 56 | 56 |
| PR-04 | Orange County MacArthur | Valet | 2026-12-10 12:00 | 2026-12-17 12:00 | No |   | 6 | 156 | 0 | 0 | 0 | 2 | 0 | 158 | 158 |
| PR-05 | LAX Century | Valet | 2026-11-24 05:00 | 2026-11-27 22:00 | No |   | 4 | 156 | 24 | 0 | 0 | 4.25 | 18 | 202.25 | 202.25 |
| PR-06 | Burbank Hollywood Way | Self-park | 2026-11-28 09:00 | 2026-12-02 09:00 | No |   | 4 | 88 | 18 | 0 | 0 | 3 | 12.72 | 121.72 | 115 |
| PR-07 | LAX Aviation | Self-park | 2026-11-23 14:00 | 2026-12-02 14:00 | No |   | 8 | 152 | 36 | 0 | 0 | 4.25 | 18.8 | 211.05 | 204.45 |
| PR-08 | LAX Century | Covered | 2026-12-01 07:00 | 2026-12-04 07:00 | Yes |   | 3 | 93 | 0 | 24 | 0 | 4.25 | 11.7 | 132.95 | 132.95 |
| PR-09 | LAX Aviation | Self-park | 2026-12-14 11:00 | 2026-12-18 11:00 | No | HOLIDAY10 | 4 | 76 | 0 | 0 | -7.6 | 4.25 | 6.84 | 79.49 | 79.49 |
| PR-10 | LAX Aviation | Self-park | 2026-11-24 08:00 | 2026-11-27 08:00 | No | HOLIDAY10 | 3 | 57 | 18 | 0 | -5.7 | 4.25 | 6.93 | 80.48 | 78.5 |
| PR-11 | Burbank Hollywood Way | Covered | 2026-12-21 16:00 | 2026-12-26 16:00 | No | CREW20 | 5 | 135 | 0 | 0 | -27 | 3 | 12.96 | 123.96 | 123.96 |
| PR-12 | Ontario Airport Drive | Covered | 2026-12-01 12:00 | 2026-12-31 12:00 | Yes |   | 26 | 494 | 0 | 208 | 0 | 0 | 0 | 702 | 702 |

… (more columns in the original file)

**Sheet: Issues**

| Issues |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per cause |   |   |   |   |   |   |   |   |   |   |   |
| Issue # | Case(s) | Severity | Status | Ticket | Page | Viewport | Problem | Steps to repeat | Expected | Actual | Screenshot |
| 1 | PR-06, PR-07 | Sev 2 | New |   | Reserve step 2 | 1440 x 900 | Holiday surcharge is not charged on parking days that start November 30. The customer sees a price that is too low. Part of WEB-2251. | 1. Open index.html at 1440 x 900.<br>2. Search BUR, 11/28/2026 9:00 AM to 12/02/2026 9:00 AM.<br>3. Choose Burbank Hollywood Way, Self-park.<br>4. Read the Holiday surcharge line and the total.<br>Shortest repeat: BUR Self-park, 11/30 9:00 AM to 12/01 9:00 AM. No surcharge line at all. | Every parking day that starts November 24 through November 30, both dates included, is charged \$6.00 (rate sheet section 4; the banner and Help say the same).<br>PR-06: 3 days, \$18.00. Tax \$12.72. Total \$121.72.<br>PR-07: 6 days, \$36.00. Tax \$18.80. Total \$211.05. | PR-06: 2 days, \$12.00. Tax \$12.00. Total \$115.00, \$6.72 too low.<br>PR-07: 5 days, \$30.00. Tax \$18.20. Total \$204.45, \$6.60 too low.<br>November 30 is charged only when drop-off is exactly 12:00 AM. 12:15 AM and later is missed. November 24 to 29 are charged correctly. | PR-06.png<br>PR-07.png |
| 2 | PR-10 | Sev 2 | New |   | Reserve step 2 | 1440 x 900 | Promo codes take their discount off the holiday surcharge as well as the daily rate. The customer sees a price that is too low. Touches WEB-2251 and WEB-2252. | 1. Open index.html at 1440 x 900.<br>2. Search LAX, 11/24/2026 8:00 AM to 11/27/2026 8:00 AM.<br>3. Choose LAX Aviation, Self-park.<br>4. Enter HOLIDAY10 and press Apply.<br>5. Read the Promo line and the total.<br>CREW20 does the same on this stay. | Discount comes off the daily rate charges only (rate sheet section 5).<br>HOLIDAY10: 10% of \$57.00 = -\$5.70. Tax \$6.93. Total \$80.48.<br>CREW20: 20% of \$57.00 = -\$11.40. Tax \$6.36. Total \$74.21. | HOLIDAY10: -\$7.50, which is 10% of \$75.00. Tax \$6.75. Total \$78.50, \$1.98 too low.<br>CREW20: -\$15.00. Tax \$6.00. Total \$70.25, \$3.96 too low.<br>Stays with no surcharge days are right (PR-09, PR-11), and so is a stay with the oversize charge (the worked example in the rate sheet gives \$193.89). | PR-10.png |
| 3 | CT-02 | Sev 2 | New |   | Reserve step 2 | 1440 x 900 | Step 2 still gives the old 24-hour cancellation window, right under the Reserve button. Part of WEB-2258. | 1. Open index.html at 1440 x 900.<br>2. Search LAX, 12/08/2026 10:00 AM to 12/11/2026 10:00 AM.<br>3. Choose LAX Century, Self-park.<br>4. Read the small text under "Reserve now, pay at the lot". | Free cancellation up to 12 hours before drop-off, as on Home, Help and step 3. | "Free cancellation up to 24 hours before drop-off. Your card is not charged today."<br>Step 3 of the same booking then says 12 hours. | CT-02.png |
| 4 | GL-03 | Sev 2 | New |   | Home, Reserve, Help | 768 x 1024 | No main menu and no Menu button at tablet width. Help cannot be reached from any page, because the menu is the only link to it. Part of WEB-2256. | 1. Open index.html with the device toolbar at 768 x 1024.<br>2. Look at the header.<br>3. Repeat on reserve.html and help.html.<br>4. Change the width to 767, then 769, to see the menu come back. | Full menu shows. The release notes say it collapses behind the Menu button only below tablet width. Every menu item can be reached. | Only the logo shows, on all three pages. It happens at exactly 768 px. 767 px shows the Menu button and 769 px shows the full menu.<br>A booking can still be made from the Home search form. | GL-03.png |
| 5 | RW-03 | Sev 3 | New |   | Reserve step 2 | 390 x 844 | Price breakdown is wider than a phone screen, so the amounts and the total are out of view. Also a WCAG 2.2 AA failure (1.4.10 Reflow). Part of WEB-2262. | 1. Open index.html with the device toolbar at 390 x 844.<br>2. Search LAX, 12/08/2026 10:00 AM to 12/11/2026 10:00 AM.<br>3. Choose LAX Century, Self-park.<br>4. Scroll down to Your price.<br>5. Scroll sideways to see the amounts. | Price breakdown fits the screen and the amounts can be read without sideways scrolling. | The price table is 420 px wide in a card with 324 px of room. The page becomes 453 px wide. All the amounts, including the total, start past the 390 px edge. They can be read after scrolling 63 px sideways. | RW-03.png |
| 6 | AX-04 | Sev 3 | New |   | Home, Reserve steps 1 and 2 | 1440 x 900 | Error messages in the new coral are too pale to read easily. WCAG 2.2 AA failure (1.4.3 Contrast). Part of WEB-2262. | 1. Open index.html at 1440 x 900.<br>2. Press Find parking with nothing filled in.<br>3. Inspect an error message and read its contrast.<br>4. Same on Reserve step 2: press "Reserve now, pay at the lot" with the form empty. | At least 4.5:1 for text this size. | 3.71:1. Text is #E2573B on #FFFFFF, 14 px, regular weight. All the field error messages are affected. | AX-04.png |
| 7 | RT-03 | Sev 3 | Reopened | WEB-2240 | Home, Reserve, Help | 390 x 844 | Screen readers are still told the mobile menu is closed when it is open. WCAG 2.2 A failure (4.1.2 Name, Role, Value). | 1. Open index.html with the device toolbar at 390 x 844.<br>2. In DevTools, select the Menu button (#menuBtn) and open the Accessibility pane.<br>3. Press Menu to open the menu. Read Expanded.<br>4. Press Menu again to close it. Read Expanded.<br>5. Repeat on reserve.html and help.html. | Menu button reports Expanded: true when the menu is open and false when it is closed. | Expanded stays false the whole time. aria-expanded changes on the nav element (#siteNav) instead of on the button. | RT-03.png |
| 8 | None. Found while running RS-02 | Sev 3 | New |   | Reserve step 1 | 1440 x 900 | Ticking a filter skips the date checks. A stay with the pick-up before the drop-off can be priced and booked. | 1. Open index.html at 1440 x 900.<br>2. Search LAX, 12/08/2026 10:00 AM to 12/11/2026 10:00 AM.<br>3. On Reserve, change the pick-up date to 12/05/2026. Do not press Update results.<br>4. Tick Covered parking.<br>5. Choose LAX Century, Covered, fill in the form and press Reserve. | Pick-up date error, the same as pressing Update results gives. No booking for dates that fail the checks. | No error. "1 lot for 1 day", then a confirmation for Dec 8 to Dec 5 at \$38.35.<br>The past-date and 30-day checks are skipped the same way: a Nov 16 drop-off and a 43-day stay both get results.<br>Pressing Update results does catch the dates. | OFF-01.png |
| 9 | SE-01 | Sev 4 | New |   | Help | 1440 x 900 | Help page has the same title as the Reserve page. Part of WEB-2260. | 1. Open help.html.<br>2. Read the browser tab, or &lt;title&gt; in the page source.<br>3. Compare with reserve.html. | Help and Parking FAQ \| Corvina Park &amp; Fly | Reserve Airport Parking \| Corvina Park &amp; Fly<br>The Help description is correct. | SE-01.png |
| 10 | BK-12 | Sev 4 | Known | WEB-2207 | Reserve step 3 | 1440 x 900 | Printed confirmation includes the site header and footer. New in this release: the Thanksgiving banner prints too. Planned for 2026.12.1. | 1. Open index.html at 1440 x 900.<br>2. Search LAX, 12/08/2026 10:00 AM to 12/11/2026 10:00 AM.<br>3. Choose LAX Century, Self-park, fill in the form and press Reserve.<br>4. Press Print confirmation and look at the preview. | One page without the banner, site header or footer. | One page, but with the banner, the logo, the word Menu, the Print confirmation button and the footer on it. | BK-12.png |

**Sheet: Summary**

| Run summary |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts fill in from the other tabs |   |   |   |   |   |   |
| Suite | Cases | Pass | Fail | Blocked | Not run | No result yet |
| Global | 5 | 4 | 1 | 0 | 0 | 0 |
| Search | 7 | 7 | 0 | 0 | 0 | 0 |
| Results | 3 | 3 | 0 | 0 | 0 | 0 |
| Booking | 12 | 11 | 1 | 0 | 0 | 0 |
| Price | 12 | 9 | 3 | 0 | 0 | 0 |
| Content | 3 | 2 | 1 | 0 | 0 | 0 |
| Responsive | 5 | 4 | 1 | 0 | 0 | 0 |
| Accessibility | 6 | 5 | 1 | 0 | 0 | 0 |
| Search engines | 2 | 1 | 1 | 0 | 0 | 0 |
| Analytics | 2 | 2 | 0 | 0 | 0 | 0 |
| Retest | 3 | 2 | 1 | 0 | 0 | 0 |
| Total | 60 | 50 | 10 | 0 | 0 | 0 |
| Issues | Count |   |   |   |   |   |
| Sev 1 | 0 |   |   |   |   |   |
| Sev 2 | 4 |   |   |   |   |   |
| Sev 3 | 4 |   |   |   |   |   |
| Sev 4 | 2 |   |   |   |   |   |
| Recommendation | No-go |   |   |   |   |   |
| Reason | 4 Sev 2 issues are open. The exit rule is no-go with any open Sev 1 or Sev 2.<br>1. Holiday surcharge is missed on days that start November 30 (PR-06, PR-07).<br>2. Promo codes also discount the holiday surcharge (PR-10).<br>3. Step 2 promises free cancellation up to 24 hours, not 12 (CT-02).<br>4. … |   |   |   |   |   |
| Sev 3 and 4 still open | Sev 3<br>5. Price amounts are off the screen on a phone (RW-03).<br>6. Error messages are too pale (AX-04).<br>7. Screen readers are not told the menu is open, WEB-2240 reopened (RT-03).<br>8. Filters skip the date checks (found outside the script).<br>Sev 4<br>9. Help page has the Reserve page … |   |   |   |   |   |
| Tester and date | Danielle Edwards, November 17, 2026. Chrome 158. |   |   |   |   |   |

## Screenshots\_2026.11.2.zip

[Open the file](output/Screenshots_2026.11.2.zip) · ZIP archive, 1.4 MB

```
AX-04.png  (170,029 bytes)
BK-12.png  (73,472 bytes)
CT-02.png  (118,173 bytes)
GL-03.png  (124,198 bytes)
OFF-01.png  (157,777 bytes)
PR-06.png  (135,296 bytes)
PR-07.png  (135,826 bytes)
PR-10.png  (137,516 bytes)
RT-03.png  (199,839 bytes)
RW-03.png  (87,329 bytes)
SE-01.png  (164,186 bytes)
```
