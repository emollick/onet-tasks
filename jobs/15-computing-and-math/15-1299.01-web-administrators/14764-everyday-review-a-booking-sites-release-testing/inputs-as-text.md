# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## guest\_devices\_jun-nov\_2026.csv

[Open the file](inputs/guest_devices_jun-nov_2026.csv) · CSV table, 1 KB

| Device | System | Browser | Guest sessions | Bookings completed online |
|---|---|---|---|---|
| Phone | iPhone | Safari | 48210 | 3015 |
| Phone | Android | Chrome | 21940 | 1284 |
| Computer | Windows | Chrome | 17380 | 2046 |
| Computer | Windows | Edge | 8120 | 902 |
| Computer | Mac | Safari | 6450 | 811 |
| Tablet | iPad | Safari | 4890 | 466 |
| Phone | Android | Samsung Internet | 2730 | 141 |
| Computer | Mac | Chrome | 2310 | 288 |
| Computer | Windows | Firefox | 1370 | 152 |

## release\_notes\_2026.pdf

[Open the file](inputs/release_notes_2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Release Notes for Parks, 2026
Boxelder Reservation Systems, LLC. Sent to all parks on the day of each release.
Release R26.1, January 13, 2026
•
Park home pages load faster.
•
New privacy page, linked from the footer of every park.
•
Sort by price now uses the total for the stay.
Release R26.2, February 10, 2026
•
Confirmation email has a new layout with your park's logo and arrival date at the top.
•
Pay by mailed check is gone from checkout. Staff can still record a check at the desk.
•
Gallery pictures are larger.
Release R26.3, March 10, 2026
•
New: group booking. Guests can book up to 10 units at once.
•
Discount codes rebuilt. You can now set start and end dates.
•
Groups page added to the main menu.
•
The Facebook Book Now tab has been withdrawn.
Release R26.4, April 14, 2026
•
New: ParkFinder. Parks that list there get a two-way feed of booked nights.
•
Site map redrawn with clearer pins.
•
Contact form moved to a new mail service.
Release R26.5, May 12, 2026
•
New: Apple Pay and Google Pay at checkout.
•
Deposit rules can now differ by type of unit.
•
Minimum stays are now set in a table by date range. Existing rules have been moved across.
Release R26.6, June 9, 2026
•
New: arrival text message, 24 hours before check-in.
•
New date picker on the booking page.
•
Export to CSV has three more columns.
Release R26.7, July 14, 2026
•
Cancellation fee is now a setting for each park.
•
Checkout has one page fewer. The hold on the site starts at guest details.
•
Gift card box moved to the payment page.
•
About page has a new layout. Calendar loads faster.

--- page 2 of 2 ---
Release R26.8, August 11, 2026
•
Card form replaced with the processor's new hosted form.
•
Daily payments report redesigned.
•
RV length added to the search filter.
•
New arrows in the gallery.
Release R26.9, September 15, 2026
•
Guests can change dates from their account page.
•
Long-stay tax rule is now a setting in the tax table.
•
Arrivals list shows vehicle and plate.
•
Footer regrouped.
Release R26.10, October 13, 2026
•
Password reset and sign-in emails come from a new address.
•
Phone booking screen redrawn for the front desk.
•
Accounting export uses the new file layout.
Release R26.11, November 10, 2026
•
New: guests can pay their balance online.
•
Checkout pages fit small screens better.
•
Calendar pop-up redrawn.
•
Rates page for managers loads faster. New social media icons.
No release in December.
Coming in R27.1, January 12, 2027
•
2027 rates and tax tables loaded for all parks that have sent them.
•
Season opening page rebuilt to handle more guests at once. Dates open at 8:00 a.m. Mountain
on the day you choose.
•
Update to the card form from the processor.
•
Fix: keyboard users can leave the calendar pop-up.
```

## release\_test\_cases\_v3.2.xlsx

[Open the file](inputs/release_test_cases_v3.2.xlsx) · Excel workbook, 12 KB

**Sheet: Cases**

| Release test cases, version 3.2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Boxelder Reservation Systems, LLC. Run on staging against the test park (TESTPK). Last full review February 2025. |   |   |   |   |   |   |   |   |   |
| Case ID | Area | Title | Priority | Test data | Steps | Expected result | Browser | Planned min | Last revised |
| TC-001 | Public pages | Home page loads | P1 | None | 1. Open the test park home page. | Page loads with logo, picture and Book button. | Chrome / Windows | 4 | Feb 2024 |
| TC-002 | Public pages | Main menu links | P2 | None | 1. Click each item in the main menu.<br>2. Use Back after each. | Each page opens. | Chrome / Windows | 7 | Feb 2024 |
| TC-003 | Public pages | Footer links | P2 | None | 1. Scroll to the footer.<br>2. Click each link. | Each page opens. | Chrome / Windows | 6 | Feb 2024 |
| TC-004 | Public pages | Logo returns to home page | P3 | None | 1. Open Park Rules.<br>2. Click the logo. | Home page opens. | Chrome / Windows | 3 | Feb 2024 |
| TC-005 | Public pages | About page displays | P3 | None | 1. Open About. | Text and picture display. | Chrome / Windows | 4 | Feb 2024 |
| TC-006 | Public pages | Gallery opens | P2 | None | 1. Open Gallery.<br>2. Click three pictures. | Each picture opens full size. | Chrome / Windows | 6 | Feb 2024 |
| TC-007 | Public pages | Gallery arrows | P3 | None | 1. Open the first picture.<br>2. Click next through to the end, then previous. | Pictures move forward and back. | Chrome / Windows | 5 | Feb 2024 |
| TC-008 | Public pages | Directions page map | P3 | None | 1. Open Directions. | Map shows the park. | Chrome / Windows | 4 | Feb 2024 |
| TC-009 | Public pages | Park Rules page displays | P3 | None | 1. Open Park Rules. | Text displays. | Chrome / Windows | 4 | Feb 2024 |
| TC-010 | Public pages | Contact form | P2 | Name: Test Guest. Email: guest1 test inbox | 1. Fill in the contact form.<br>2. Send.<br>3. Check the park test inbox. | Thank-you message shows. Message arrives. | Chrome / Windows | 7 | Feb 2024 |
| TC-011 | Public pages | Social media icons | P3 | None | 1. Click each icon in the footer. | Each opens in a new tab. | Chrome / Windows | 5 | Feb 2024 |
| TC-012 | Public pages | Facebook Book Now tab | P3 | Test park Facebook page | 1. Open the Facebook page.<br>2. Click Book Now. | Booking page opens inside Facebook. | Chrome / Windows | 7 | Feb 2024 |
| TC-014 | Public pages | http goes to https | P2 | None | 1. Type the address with http. | Address changes to https. Padlock shows. | Chrome / Windows | 3 | Feb 2024 |
| TC-020 | Search | Search for an RV site | P1 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. Open Book.<br>2. Enter dates and party.<br>3. Choose RV.<br>4. Search. | List of RV sites shows. | Chrome / Windows | 7 | Feb 2025 |
| TC-021 | Search | Search for a cabin | P1 | Arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. As TC-020, choose Cabin. | List of cabins shows. | Chrome / Windows | 7 | Feb 2025 |
| TC-022 | Search | Search for a tent site | P1 | Arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. As TC-020, choose Tent. | List of tent sites shows. | Chrome / Windows | 7 | Feb 2025 |
| TC-023 | Search | Search from the home page box | P2 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. Enter dates in the box on the home page.<br>2. Choose RV.<br>3. Search. | List of RV sites shows. | Chrome / Windows | 7 | Feb 2024 |
| TC-024 | Search | Calendar month view | P2 | RV-05 | 1. Open Availability.<br>2. Step forward three months. | Month name and days are right. Booked nights are grey. | Edge / Windows | 8 | Feb 2024 |
| TC-025 | Search | Site map opens | P2 | None | 1. Open Site Map.<br>2. Click RV-05. | Map shows all sites. Site card opens. | Chrome / Windows | 7 | Feb 2025 |
| TC-026 | Search | Filter by 50 amp | P2 | 2 nights in September | 1. Search for RV sites.<br>2. Tick 50 amp. | Only 50 amp sites show. | Chrome / Windows | 6 | Feb 2025 |
| TC-027 | Search | Sort by price | P3 | 2 nights in September | 1. Search for any unit.<br>2. Sort by price. | Lowest price is first. | Chrome / Windows | 5 | Feb 2024 |
| TC-028 | Search | Search with no dates | P3 | None | 1. Leave dates empty.<br>2. Search. | "Choose your dates" shows. | Chrome / Windows | 4 | Feb 2024 |
| TC-030 | Pricing | Nightly rate shows | P1 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. Search.<br>2. Open RV-05. | A nightly rate and a total show. | Chrome / Windows | 6 | Feb 2024 |
| TC-031 | Pricing | Weekly rate | P2 | RV-05, 7 nights in September | 1. Search.<br>2. Open RV-05. | Total is six nights, not seven. | Chrome / Windows | 7 | Feb 2024 |
| TC-032 | Pricing | Discount code | P2 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults. Code SAVE10 | 1. Open the booking summary.<br>2. Enter the code.<br>3. Apply. | Discount line shows 10% off the nightly charges. | Chrome / Windows | 7 | Feb 2024 |
| TC-033 | Pricing | Tax shows | P1 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. Open the booking summary. | A line shows for each tax. | Chrome / Windows | 6 | Feb 2024 |
| TC-034 | Pricing | Add firewood | P3 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults. 2 bundles | 1. Open the booking summary.<br>2. Add 2 bundles. | \$16.00 is added. | Chrome / Windows | 6 | Feb 2024 |
| TC-035 | Pricing | Deposit shows | P1 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. Open the booking summary.<br>2. Continue to payment. | Deposit is the first night plus tax. | Chrome / Windows | 6 | Feb 2024 |
| TC-040 | Checkout | Required fields | P2 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. Continue to guest details.<br>2. Leave all fields empty.<br>3. Continue. | Each required field is marked. Page does not move on. | Chrome / Windows | 6 | Feb 2024 |
| TC-041 | Checkout | Book an RV site, Visa | P1 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults. Test Visa | 1. Search, choose RV-05.<br>2. Fill in guest details.<br>3. Pay the deposit. | Payment approved. Confirmation page opens. | Chrome / Windows | 10 | Feb 2025 |
| TC-042 | Checkout | Book a cabin, Visa | P1 | C-2, 2 nights in September. Test Visa | 1. As TC-041, choose C-2. | Payment approved. Confirmation page opens. | Chrome / Windows | 10 | Feb 2025 |
| TC-043 | Checkout | Book a tent site, Mastercard | P1 | T-03, 2 nights in September. Test Mastercard | 1. As TC-041, choose T-03. | Payment approved. Confirmation page opens. | Chrome / Windows | 10 | Feb 2025 |
| TC-044 | Checkout | Book an RV site, Discover | P1 | RV-06, 2 nights in September. Test Discover | 1. As TC-041, choose RV-06. | Payment approved. Confirmation page opens. | Chrome / Windows | 10 | Feb 2025 |
| TC-045 | Checkout | Pay by mailed check | P2 | RV-05, arrive 2nd Tuesday of September, 2 nights, 2 adults | 1. As TC-041, choose Mail a Check. | Booking is held 10 days. Mailing address shows. | Chrome / Windows | 9 | Feb 2024 |
| TC-046 | Checkout | Confirmation page | P1 | Booking from TC-041 | 1. Read the confirmation page. | Booking number, site, dates and amounts show and match TC-041. | Chrome / Windows | 4 | Feb 2024 |
| TC-047 | Checkout | Confirmation email | P1 | Booking from TC-041, guest1 test inbox | 1. Open the test inbox. | Email has arrived. | Chrome / Windows | 5 | Feb 2024 |
| TC-048 | Checkout | Gift card, part payment | P2 | C-3, 2 nights in September. Gift card GC-TEST-50 | 1. Continue to payment.<br>2. Enter the gift card.<br>3. Pay the rest with test Visa. | \$50.00 comes off. Card is charged the rest. | Chrome / Windows | 10 | Feb 2025 |
| TC-050 | Guest account | Guest sign-in | P1 | guest1 | 1. Sign in.<br>2. Open My Bookings. | Bookings list opens. | Chrome / Windows | 5 | Feb 2024 |
| TC-051 | Guest account | Password reset | P1 | guest2 | 1. Click Forgot Password.<br>2. Open the email and click the link.<br>3. Set a new password and sign in. | New password works. | Chrome / Windows | 8 | Feb 2024 |
| TC-052 | Guest account | Find a booking | P2 | Booking from TC-041 | 1. Open Find My Booking.<br>2. Enter number and last name. | Booking opens. | Chrome / Windows | 5 | Feb 2024 |
| TC-053 | Guest account | Cancel a booking | P1 | Booking from TC-042 | 1. Open the booking.<br>2. Cancel and confirm. | Status shows Cancelled. | Chrome / Windows | 7 | Feb 2024 |
| TC-054 | Guest account | Change dates | P2 | Booking from TC-043 | 1. Open the booking.<br>2. Move it one night later. | New dates show. | Chrome / Windows | 8 | Feb 2024 |
| TC-060 | Park staff | Staff sign-in | P1 | manager1 | 1. Sign in at the staff address. | Staff home page opens. | Edge / Windows | 4 | Feb 2024 |
| TC-061 | Park staff | Arrivals list | P1 | manager1. One booking arriving today | 1. Open Arrivals. | Booking is listed. | Edge / Windows | 6 | Feb 2024 |
| TC-062 | Park staff | Block a site | P2 | manager1. RV-09, one night | 1. Block the site.<br>2. Search for that night as a guest.<br>3. Unblock. | RV-09 is not offered while blocked. | Chrome / Windows | 8 | Feb 2024 |
| TC-063 | Park staff | Phone booking | P1 | desk1. RV-10, 2 nights, pay on arrival | 1. Open New Booking.<br>2. Enter the guest and stay. Add a pet.<br>3. Save. | Booking is saved and on the calendar. | Edge / Windows | 10 | Feb 2025 |
| TC-064 | Park staff | Daily payments report | P2 | manager1 | 1. Open Reports, Daily Payments. | Report opens for today. | Chrome / Windows | 5 | Feb 2024 |
| TC-065 | Park staff | Export bookings | P3 | manager1 | 1. Export this month.<br>2. Open the file. | File opens. Column headings match the data. | Chrome / Windows | 5 | Feb 2025 |
| TC-066 | Park staff | Edit a rate | P2 | manager1. Tent, off-peak | 1. Change the rate to \$35.<br>2. Search for a tent site as a guest.<br>3. Change it back. | Guest sees \$35. | Chrome / Windows | 8 | Feb 2024 |
| TC-067 | Park staff | Edit page text | P3 | manager1. About page | 1. Add a word and save.<br>2. Open the page.<br>3. Take it out. | New word shows. | Chrome / Windows | 6 | Feb 2024 |
| TC-068 | Park staff | Accounting export | P2 | manager1 | 1. Export yesterday.<br>2. Open the file. | File has charge, tax and payment columns. | Chrome / Windows | 6 | Feb 2025 |

**Sheet: Test park setup**

| Test park setup (TESTPK) |   |   |
|---|---|---|
| Settings on staging, checked December 1, 2026. |   |   |
| Kind | Item | Setting |
| Season | Open nights, 2027 | May 1 to October 15 |
| Season | Peak nights | June 11 to September 6. All other open nights are off-peak |
| Rate | RV, full hookup | Off-peak \$62.00, peak \$84.00 per night |
| Rate | Tent | Off-peak \$34.00, peak \$44.00 per night |
| Rate | Cabin | Off-peak \$118.00, peak \$156.00 per night |
| Rate | Weekly | Every 7th night free |
| Minimum stay | Holiday weekends, all units | 3 nights for any stay that includes the Saturday of Memorial Day (May 29), July 4 (July 3) or Labor Day (September 4) weekend |
| Minimum stay | Cabins, peak | 2 nights |
| Minimum stay | All other | 1 night |
| Tax | State sales tax | 4.2% |
| Tax | Tourism tax | 1.5% |
| Tax | Long stay | No tax at 28 nights or more |
| Add-on | Firewood | \$8.00 per bundle |
| Add-on | Pet fee | \$10.00 per stay |
| Add-on | Extra vehicle | \$6.00 per night |
| Discount | SAVE10 | 10% off nightly charges. May 1 to October 15, 2027 stays |
| Discount | SPRING25 | 15% off nightly charges. Expired June 1, 2025 |
| Deposit | RV and tent | First night plus tax |
| Deposit | Cabin | 50% of total with tax |
| Cancellation | Fee, 14 or more days out | \$15.00 |
| Check-in | All units | 3:00 p.m. Mountain |
| Site | RV-01 to RV-04 | 30 ft maximum, 30 amp |
| Site | RV-05 to RV-08 | 40 ft maximum, 50 amp |
| Site | RV-09 to RV-12 | 60 ft maximum, 50 amp |
| Site | T-01 to T-06 | Tent |
| Site | C-1 to C-4 | Cabin, sleeps 4 |
| Card | Test Visa, approved | 4111 1111 1111 1111, any future date, any code |
| Card | Test Mastercard, approved | 5555 5555 5555 4444 |
| Card | Test Discover, approved | 6011 1111 1111 1117 |
| Card | Test Visa, declined | 4000 0000 0000 0002 |
| Card | Apple Pay, Google Pay | Test wallets are set up on the iPhone and the Samsung phone |
| Gift card | GC-TEST-50 | \$50.00, topped back up every night |
| Account | guest1, guest2 | Guest accounts with test inboxes. guest1 has agreed to texts; they go to the Samsung phone |
| Account | manager1 | Manager role |
| Account | desk1 | Front desk role |
| Tool | Staging date and time | Can be set forward or back under Admin, Test Tools. Affects the test park only |
| Tool | ParkFinder test listing | Connected to TESTPK since May 2026. Test bookings can be made from either side |
| Tool | Card processor test console | Lists every test payment and refund with its amount |

## release\_test\_log\_2026.xlsx

[Open the file](inputs/release_test_log_2026.xlsx) · Excel workbook, 29 KB

**Sheet: Sign-off**

| Release sign-off, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Monthly releases. No December release. Passed counts a case that passed on retest. |   |   |   |   |   |   |   |   |   |
| Release | Test date | Testers | Cases run | Cases passed | Passed | Skipped | N/A | Signed off by | Released |
| R26.1 | 2026-01-12 | Alice Nelson, Bradley Banks | 51 | 51 | 1 | 0 | 0 | Matthew Russell | 2026-01-13 |
| R26.2 | 2026-02-09 | Alice Nelson, Bradley Banks | 50 | 49 | 0.98 | 0 | 1 | Matthew Russell | 2026-02-10 |
| R26.3 | 2026-03-09 | Alice Nelson, Bradley Banks | 49 | 49 | 1 | 0 | 2 | Matthew Russell | 2026-03-10 |
| R26.4 | 2026-04-13 | Alice Nelson, Bradley Banks | 49 | 49 | 1 | 0 | 2 | Matthew Russell | 2026-04-14 |
| R26.5 | 2026-05-11 | Alice Nelson, Bradley Banks | 49 | 49 | 1 | 0 | 2 | Matthew Russell | 2026-05-12 |
| R26.6 | 2026-06-08 | Alice Nelson, Bradley Banks | 47 | 46 | 0.9787 | 2 | 2 | Matthew Russell | 2026-06-09 |
| R26.7 | 2026-07-13 | Alice Nelson, Bradley Banks | 46 | 45 | 0.9783 | 3 | 2 | Matthew Russell | 2026-07-14 |
| R26.8 | 2026-08-10 | Alice Nelson, Bradley Banks | 49 | 48 | 0.9796 | 0 | 2 | Matthew Russell | 2026-08-11 |
| R26.9 | 2026-09-14 | Alice Nelson, Bradley Banks | 49 | 49 | 1 | 0 | 2 | Matthew Russell | 2026-09-15 |
| R26.10 | 2026-10-12 | Bradley Banks | 35 | 35 | 1 | 14 | 2 | Matthew Russell | 2026-10-13 |
| R26.11 | 2026-11-09 | Alice Nelson, Bradley Banks | 49 | 48 | 0.9796 | 0 | 2 | Matthew Russell | 2026-11-10 |

**Sheet: Test log**

| Release test log, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per case per attempt. AN Alice Nelson, BB Bradley Banks. |   |   |   |   |   |   |   |   |   |
| Release | Test date | Case ID | Attempt | Tester | Browser | Result | Minutes | Ticket | Note |
| R26.1 | 2026-01-12 | TC-001 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-002 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-003 | 1 | AN | Chrome / Windows | Fail | 5 | BX-4116 |   |
| R26.1 | 2026-01-12 | TC-004 | 1 | AN | Chrome / Windows | Pass | 2 |   |   |
| R26.1 | 2026-01-12 | TC-005 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-006 | 1 | AN | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-007 | 1 | AN | Chrome / Windows | Pass | 5 |   |   |
| R26.1 | 2026-01-12 | TC-008 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-009 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-010 | 1 | AN | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-011 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-012 | 1 | AN | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-014 | 1 | AN | Chrome / Windows | Pass | 3 |   |   |
| R26.1 | 2026-01-12 | TC-020 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-021 | 1 | AN | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-022 | 1 | AN | Chrome / Windows | Pass | 8 |   |   |
| R26.1 | 2026-01-12 | TC-023 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-024 | 1 | AN | Edge / Windows | Pass | 8 |   |   |
| R26.1 | 2026-01-12 | TC-025 | 1 | AN | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-026 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-027 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-028 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-030 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-031 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-032 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-033 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-034 | 1 | AN | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-035 | 1 | BB | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-040 | 1 | BB | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-041 | 1 | BB | Chrome / Windows | Pass | 10 |   |   |
| R26.1 | 2026-01-12 | TC-042 | 1 | BB | Chrome / Windows | Pass | 8 |   |   |
| R26.1 | 2026-01-12 | TC-043 | 1 | BB | Chrome / Windows | Pass | 9 |   |   |
| R26.1 | 2026-01-12 | TC-044 | 1 | BB | Chrome / Windows | Pass | 9 |   |   |
| R26.1 | 2026-01-12 | TC-045 | 1 | BB | Chrome / Windows | Pass | 9 |   |   |
| R26.1 | 2026-01-12 | TC-046 | 1 | BB | Chrome / Windows | Pass | 5 |   |   |
| R26.1 | 2026-01-12 | TC-047 | 1 | BB | Chrome / Windows | Pass | 5 |   |   |
| R26.1 | 2026-01-12 | TC-048 | 1 | BB | Chrome / Windows | Pass | 10 |   |   |
| R26.1 | 2026-01-12 | TC-050 | 1 | BB | Chrome / Windows | Pass | 5 |   |   |
| R26.1 | 2026-01-12 | TC-051 | 1 | BB | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-052 | 1 | BB | Chrome / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-053 | 1 | BB | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-054 | 1 | BB | Chrome / Windows | Pass | 7 |   |   |
| R26.1 | 2026-01-12 | TC-060 | 1 | BB | Edge / Windows | Pass | 4 |   |   |
| R26.1 | 2026-01-12 | TC-061 | 1 | BB | Edge / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-062 | 1 | BB | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-063 | 1 | BB | Edge / Windows | Pass | 12 |   |   |
| R26.1 | 2026-01-12 | TC-064 | 1 | BB | Chrome / Windows | Pass | 5 |   |   |
| R26.1 | 2026-01-12 | TC-065 | 1 | BB | Chrome / Windows | Pass | 5 |   |   |
| R26.1 | 2026-01-12 | TC-066 | 1 | BB | Chrome / Windows | Pass | 9 |   |   |
| R26.1 | 2026-01-12 | TC-067 | 1 | BB | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-068 | 1 | BB | Chrome / Windows | Pass | 6 |   |   |
| R26.1 | 2026-01-12 | TC-003 | 2 | AN | Chrome / Windows | Pass | 5 | BX-4116 | After fix |
| R26.2 | 2026-02-09 | TC-001 | 1 | AN | Chrome / Windows | Pass | 3 |   |   |
| R26.2 | 2026-02-09 | TC-002 | 1 | AN | Chrome / Windows | Pass | 6 |   |   |
| R26.2 | 2026-02-09 | TC-003 | 1 | AN | Chrome / Windows | Pass | 5 |   |   |
| R26.2 | 2026-02-09 | TC-004 | 1 | AN | Chrome / Windows | Pass | 3 |   |   |
| R26.2 | 2026-02-09 | TC-005 | 1 | AN | Chrome / Windows | Pass | 4 |   |   |

… (516 more rows in the original file)

## release\_test\_procedure\_v3.2.docx

[Open the file](inputs/release_test_procedure_v3.2.docx) · Word document, 37 KB

Boxelder Reservation Systems, LLC, Rapid City, South Dakota  
Version 3.2, February 20, 2025. Owner: Matthew Russell

##### 1. Purpose

To find faults in a new release of the booking site before parks and guests do.

##### 2. When

Releases go live on the second Tuesday of the month at 6:00 a.m. If the Monday before is Labor Day, the release moves back one week.

Testing is on the Monday before, 1:00 to 4:30 p.m. The release is frozen at noon that day.

##### 3. Who

Two testers from the support desk, 3 hours 30 minutes each, 420 minutes in all. Of that, 40 minutes is held for running failed cases again. The planned minutes for all cases must come to 380 or less.

Cases are shared out and run in case number order.

##### 4. Where

Staging, which is a copy of the live site with the same settings, loaded with the test park (TESTPK). The card processor, email and text services are in test mode. Nothing on staging reaches a real guest.

##### 5. Browsers and devices

Each case names the browser to use. Testers use their own desk computers, which have Chrome, Edge and Firefox.

The support desk drawer also holds an iPhone, an iPad, a Samsung Android phone and a MacBook, kept for helping callers.

The site supports the current and previous versions of Safari, Chrome, Edge, Firefox and Samsung Internet.

##### 6. Running the cases

Follow the steps. Mark Pass if the expected result is seen, Fail if it is not, Skipped if there was no time, N/A if the function is no longer on the site.

For a Fail, open a ticket and tell Matthew Russell. When he has put in a fix, run the failed case again.

##### 7. Severity

| Severity | Meaning                                                                                  |
|----------|------------------------------------------------------------------------------------------|
| 1        | Guests cannot book or pay, are charged or asked to pay twice, or arrive and have no site |
| 2        | Wrong amount, wrong dates or a main function not working, with a way round it            |
| 3        | A function works poorly or fails for some users                                          |
| 4        | Appearance or wording                                                                    |

##### 8. Sign-off

The release goes ahead when at least 90 percent of the cases run have passed. Matthew Russell signs the log.

##### 9. After release

The support desk answers tickets as usual. Urgent faults are fixed and put live the same week.

##### 10. Keeping the cases current

All cases are reviewed each February by the procedure owner. The case list keeps its version number until the next review.

## site\_functions.xlsx

[Open the file](inputs/site_functions.xlsx) · Excel workbook, 9 KB

**Sheet: Functions**

| Booking site functions |   |   |   |   |   |
|---|---|---|---|---|---|
| Boxelder Reservation Systems, LLC. As of release R26.11, November 2026. Importance is set by the customer advisory group: High means lost bookings, wrong money or a guest without a site. |   |   |   |   |   |
| No. | Group | Function | Importance | In service since | How it works |
| F01 | Public pages | Home page and menus | Medium | before 2024 | Home page, main menu and footer links all resolve. |
| F02 | Public pages | Information pages | Low | before 2024 | About, Park Rules and Directions pages, edited by each park. |
| F03 | Public pages | Photo gallery | Low | before 2024 | Opens full size; next and previous arrows. |
| F04 | Public pages | Contact form | Low | before 2024 | Message goes to the park's inbox; sender gets a copy. |
| F05 | Public pages | Secure address | Medium | before 2024 | All http addresses redirect to https. |
| F06 | Public pages | Keyboard and screen reader use | Medium | before 2024 | Booking path usable without a mouse. Target is WCAG 2.1 level AA. |
| F07 | Public pages | Visit statistics tag and consent banner | Low | R24.6 | Tag fires only after the guest accepts. |
| F10 | Search | Search by dates, party size and unit type | High | before 2024 | Returns only units free for every night asked for. Dates are required. |
| F11 | Search | Availability calendar | High | before 2024 | Month view; booked and blocked nights greyed out. |
| F12 | Search | Site map | Medium | R24.2 | Guest picks a site from the park map. Pin opens the site card. |
| F13 | Search | Amperage and RV length filter | Medium | R24.9 (length R26.8) | 30/50 amp. Length: only sites with a maximum length equal to or greater than the RV are shown. |
| F14 | Search | Minimum stay | High | before 2024 | Set by date range in the park's table. A shorter stay is refused with the message "Minimum stay is n nights". |
| F15 | Search | Season opening | High | R24.11 | Nights in a new season cannot be booked before the opening date at 8:00 a.m. Mountain. Until then the page shows "Opens on" with the date. Staff can book early. |
| F16 | Search | Waitlist | Low | R25.4 | Guest leaves dates and email; notified when a unit frees up. |
| F20 | Pricing | Nightly rates | High | before 2024 | By unit type and season. Each night is charged at the rate for that night, so a stay can cross two seasons. |
| F21 | Pricing | Weekly rate | Medium | before 2024 | Every 7th night is free. |
| F22 | Pricing | Discount codes | Medium | before 2024 | Percentage off nightly charges only, not add-ons. Codes have start and end dates. |
| F23 | Pricing | Taxes | High | before 2024 | Rates in the park's tax table, on all charges after discount. Each tax rounded to the cent. No tax on stays of 28 nights or more. |
| F24 | Pricing | Add-ons | Medium | before 2024 | Firewood per bundle, pet fee per stay, extra vehicle per night. |
| F25 | Pricing | Deposit | High | before 2024 | RV and tent: first night plus tax. Cabin: 50% of the total with tax. Arrival within 7 days: full amount, all types. |
| F30 | Checkout | Hold on a site | High | before 2024 | Site is held 15 minutes from the guest details page, then released. No second guest can hold or book it meanwhile. |
| F31 | Checkout | Guest details form | Medium | before 2024 | Name, email, phone, party size, vehicle. Required fields marked. |
| F32 | Checkout | Card payment, approved | High | before 2024 | Visa, Mastercard, Discover, American Express through one hosted card form. |
| F33 | Checkout | Card payment, declined | High | before 2024 | Message shown, site stays on hold, guest can try another card. Nothing charged. |
| F34 | Checkout | Apple Pay and Google Pay | High | R26.5 | Button appears on devices that support it. Deposit rules as for cards. |
| F35 | Checkout | Gift cards | Medium | R24.7 | Pays all or part; remainder to card. Balance reduced at once. |
| F36 | Checkout | Confirmation page | High | before 2024 | Booking number, site, dates, amount paid, balance due. |
| F37 | Checkout | Confirmation email | High | before 2024 | Sent within 5 minutes. Same site, dates, amounts and number as the confirmation page. |
| F38 | Checkout | Group booking | Medium | R26.3 | Up to 10 units in one booking, each priced at its own rate. One deposit for the group. |
| F40 | Guest account | Sign-in and password reset | High | before 2024 | Reset link by email, good for 60 minutes, single use. |
| F41 | Guest account | Find a booking without an account | Medium | before 2024 | Booking number plus last name. |
| F42 | Guest account | Change dates | High | before 2024 | Stay is repriced for the new dates. Difference goes to the balance due, or back to the card. |
| F43 | Guest account | Cancel and refund | High | before 2024 | 14 or more days before arrival: deposit back less \$15. 3 to 13 days: first night with its tax kept, the rest of the deposit back. Under 3 days: nothing back. Refund goes to the card used. |
| F44 | Guest account | Pay balance online | High | R26.11 | Guest pays the balance due; balance goes to zero and a receipt is emailed. |
| F45 | Guest account | Arrival text message | Medium | R26.6 | Sent 24 hours before check-in time, Mountain time, if the guest agreed to texts. |
| F50 | Park staff | Staff sign-in and roles | High | before 2024 | Manager: everything. Front desk: bookings and arrivals, not rates or refunds. |
| F51 | Park staff | Arrivals list | High | before 2024 | Today's arrivals with site, balance due and vehicle. |
| F52 | Park staff | Block a site | Medium | before 2024 | Blocked nights disappear from guest search at once. |
| F53 | Park staff | Phone booking | High | before 2024 | Front desk books for a caller, with add-ons, card or pay on arrival. |
| F54 | Park staff | Edit rates | High | before 2024 | Manager only. New rate applies to bookings made after the change. |
| F55 | Park staff | Daily payments report | High | before 2024 | All payments and refunds for the day. Net total agrees to the card processor. |
| F56 | Park staff | Export bookings to CSV | Low | R24.3 | One row per booking. |
| F57 | Park staff | Accounting export | Medium | R24.10 | Daily file for the park's accounting package. Charges, each tax and payments in separate columns. |
| F58 | Park staff | Edit page text and pictures | Low | before 2024 | Manager only. Live on save. |
| F60 | Connections | ParkFinder listing feed | High | R26.4 | Two-way. A ParkFinder booking closes the site here within 15 minutes; a booking here closes it there. |

## ticket\_export\_2026.csv

[Open the file](inputs/ticket_export_2026.csv) · CSV table, 9 KB

| Ticket | Opened | Park | Raised by | Type | Severity | Area | Summary | Release it came in with | Test case that found it | Duplicate of | Closed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BX-4112 | 2026-01-08 | PNV | Park staff | Question |   | Park staff | How do I add a second front desk user |   |   |   | 2026-01-08 |
| BX-4116 | 2026-01-12 |   | Release test | Defect | 4 | Public pages | Privacy link in footer gives page not found | R26.1 | TC-003 |   | 2026-01-12 |
| BX-4120 | 2026-01-21 | SLP | Park staff | Question |   | Pricing | Where do I set the end date on a discount code |   |   |   | 2026-01-22 |
| BX-4122 | 2026-02-03 | CLB | Park staff | Change request |   | Public pages | Would like a snow report on the home page |   |   |   | 2026-02-12 |
| BX-4124 | 2026-02-09 |   | Release test | Defect | 4 | Public pages | Gallery captions overlap the new larger pictures | R26.2 | TC-006 |   | 2026-03-10 |
| BX-4128 | 2026-02-12 | HCR | Park staff | Defect | 2 | Checkout | Confirmation emails show arrival one day early. Confirmation page is right | R26.2 |   |   | 2026-02-14 |
| BX-4130 | 2026-02-13 | WHT | Park staff | Duplicate |   | Checkout | Emails giving guests the wrong arrival day |   |   | BX-4128 | 2026-02-14 |
| BX-4131 | 2026-02-19 | BFK | Park staff | Question |   | Park staff | Can the arrivals list be printed in large type |   |   |   | 2026-02-19 |
| BX-4135 | 2026-03-04 | HCR | Park staff | Outage |   | Hosting | All sites slow 9:10 to 9:50 a.m. Data center network fault |   |   |   | 2026-03-04 |
| BX-4138 | 2026-03-09 |   | Release test | Defect | 3 | Public pages | New Groups link in main menu opens a blank page | R26.3 | TC-002 |   | 2026-03-09 |
| BX-4140 | 2026-03-09 |   | Release test | Defect | 2 | Pricing | Discount code box returns "Something went wrong" for every code | R26.3 | TC-032 |   | 2026-03-09 |
| BX-4141 | 2026-03-13 | BFK | Park staff | Defect | 2 | Checkout | Group of 4: all units charged at the first unit's rate. Cabins billed at the tent price | R26.3 |   |   | 2026-03-18 |
| BX-4142 | 2026-03-18 | SLP | Park staff | Defect | 2 | Pricing | With a discount code, tax is worked out on the price before the discount | R26.3 |   |   | 2026-03-24 |
| BX-4146 | 2026-03-25 | WHT | Park staff | Question |   | Park staff | How to block a whole loop for tree work |   |   |   | 2026-03-25 |
| BX-4150 | 2026-04-07 | SLP | Park staff | Question |   | Checkout | Guest wants a receipt with the company name on it |   |   |   | 2026-04-08 |
| BX-4152 | 2026-04-13 |   | Release test | Defect | 3 | Public pages | Contact form message never arrives at the park inbox | R26.4 | TC-010 |   | 2026-04-13 |
| BX-4153 | 2026-04-18 | SLP | Park staff | Defect | 1 | Connections | ParkFinder booking did not close the site here. Two families arrived for RV-22 | R26.4 |   |   | 2026-04-19 |
| BX-4154 | 2026-04-20 | WHT | Guest | Defect | 3 | Search | iPhone: tapping a pin on the site map does nothing. Works on a computer | R26.4 |   |   | 2026-05-19 |
| BX-4155 | 2026-04-20 | CLB | Park staff | Duplicate |   | Connections | ParkFinder guest and our guest both on site 9 |   |   | BX-4153 | 2026-04-21 |
| BX-4156 | 2026-04-28 | PNV | Park staff | Change request |   | Pricing | Senior rate as its own unit price |   |   |   | 2026-05-12 |
| BX-4158 | 2026-05-06 | HCR | Park staff | Question |   | Search | When do October dates open |   |   |   | 2026-05-06 |
| BX-4160 | 2026-05-11 |   | Release test | Defect | 1 | Checkout | Card payments fail at the last step, any unit, any card. A booking with a gift card on it goes through | R26.5 | TC-041 TC-042 TC-043 TC-044 |   | 2026-05-11 |
| BX-4161 | 2026-05-13 | CLB | Guest | Defect | 2 | Checkout | No Apple Pay button on iPhone | R26.5 |   |   | 2026-05-16 |
| BX-4165 | 2026-05-15 | SLP | Park staff | Defect | 2 | Search | Memorial Day weekend taking 1-night stays. Our minimum is 3 | R26.5 |   |   | 2026-05-16 |
| BX-4168 | 2026-05-18 | SLP | Park staff | Duplicate |   | Search | Another 1-night booking for Memorial Day Saturday, made before the fix |   |   | BX-4165 | 2026-05-19 |
| BX-4172 | 2026-05-19 | HCR | Park staff | Defect | 2 | Pricing | Cabin deposits coming in as one night, should be 50%. RV deposits fine | R26.5 |   |   | 2026-05-22 |
| BX-4174 | 2026-05-20 | BFK | Guest | Question |   | Guest account | Cannot find booking, had the wrong last name |   |   |   | 2026-05-20 |
| BX-4176 | 2026-06-03 | WHT | Park staff | Question |   | Park staff | How to mark a guest as a no-show |   |   |   | 2026-06-03 |
| BX-4179 | 2026-06-08 |   | Release test | Defect | 4 | Park staff | CSV export headings shifted one column from the data | R26.6 | TC-065 |   | 2026-07-14 |
| BX-4183 | 2026-06-10 | SLP | Guest | Defect | 1 | Checkout | iPhone: date picker stays open on top of Continue, cannot go further. 3 callers this morning | R26.6 |   |   | 2026-06-11 |
| BX-4184 | 2026-06-10 | HCR | Guest | Duplicate |   | Checkout | Stuck on dates, iPhone 13 |   |   | BX-4183 | 2026-06-10 |
| BX-4185 | 2026-06-10 | BFK | Guest | Duplicate |   | Checkout | Calendar will not close on my phone |   |   | BX-4183 | 2026-06-10 |
| BX-4189 | 2026-06-13 | PNV | Guest | Defect | 3 | Guest account | Arrival text came an hour early and gives check-in as 4 p.m., ours is 3 p.m. | R26.6 |   |   | 2026-06-23 |
| BX-4192 | 2026-06-22 | SLP | Park staff | Question |   | Pricing | Extra vehicle fee: per night or per stay |   |   |   | 2026-06-22 |
| BX-4196 | 2026-06-29 | CLB | Guest | Question |   | Checkout | Bank blocked the card, guest asked if we were charged |   |   |   | 2026-06-30 |
| BX-4197 | 2026-07-02 | SLP | Park staff | Outage |   | Hosting | Text messages delayed two hours. Carrier fault |   |   |   | 2026-07-02 |
| BX-4200 | 2026-07-13 |   | Release test | Defect | 4 | Public pages | About page text cut off below the picture | R26.7 | TC-005 |   | 2026-08-11 |
| BX-4203 | 2026-07-13 |   | Release test | Defect | 3 | Search | Calendar opens on last month | R26.7 | TC-024 |   | 2026-07-13 |
| BX-4205 | 2026-07-16 | SLP | Park staff | Defect | 1 | Checkout | C-3 sold twice for the same nights, bookings 2 minutes apart, both paid on the website | R26.7 |   |   | 2026-07-18 |
| BX-4208 | 2026-07-20 | PNV | Park staff | Change request |   | Search | Show shade on the site card |   |   |   | 2026-08-10 |
| BX-4209 | 2026-07-23 | BFK | Park staff | Defect | 2 | Guest account | Cancellations more than 14 days out refunded in full, \$15 fee not kept | R26.7 |   |   | 2026-07-28 |
| BX-4210 | 2026-07-27 | CLB | Guest | Defect | 3 | Checkout | iPad: cannot type in the gift card box. Fine on a laptop | R26.7 |   |   | 2026-08-11 |
| BX-4211 | 2026-07-27 | WHT | Park staff | Duplicate |   | Guest account | Cancellation fee not being held back |   |   | BX-4209 | 2026-07-28 |
| BX-4215 | 2026-08-05 | HCR | Park staff | Question |   | Park staff | Moving a guest to another site after check-in |   |   |   | 2026-08-05 |
| BX-4216 | 2026-08-10 |   | Release test | Defect | 4 | Public pages | Gallery previous arrow does nothing on the last picture | R26.8 | TC-007 |   | 2026-09-15 |
| BX-4219 | 2026-08-12 | SLP | Guest | Defect | 1 | Checkout | Card declined, then a blank page. Guest tried three times with a second card and was charged twice | R26.8 |   |   | 2026-08-13 |
| BX-4223 | 2026-08-12 | PNV | Guest | Duplicate |   | Checkout | White screen after card refused |   |   | BX-4219 | 2026-08-12 |
| BX-4224 | 2026-08-17 | HCR | Park staff | Defect | 2 | Park staff | Daily payments report leaves out refunds, does not agree to the processor | R26.8 |   |   | 2026-08-25 |
| BX-4225 | 2026-08-21 | WHT | Guest | Defect | 3 | Search | Entered 38 ft in the new length filter and was offered a 30 ft site | R26.8 |   |   | 2026-09-15 |
| BX-4226 | 2026-08-24 | SLP | Park staff | Question |   | Park staff | Export for the county lodging return |   |   |   | 2026-08-25 |
| BX-4228 | 2026-09-02 | BFK | Park staff | Question |   | Pricing | Can two codes be used together |   |   |   | 2026-09-02 |
| BX-4230 | 2026-09-14 |   | Release test | Defect | 2 | Park staff | Arrivals list is empty for a manager sign-in | R26.9 | TC-061 |   | 2026-09-14 |
| BX-4231 | 2026-09-14 |   | Release test | Defect | 4 | Public pages | Footer Directions link opens About | R26.9 | TC-003 |   | 2026-09-14 |
| BX-4235 | 2026-09-17 | SLP | Park staff | Defect | 2 | Guest account | Guest moved an October stay up to this Saturday and kept the October price | R26.9 |   |   | 2026-09-22 |
| BX-4239 | 2026-09-22 | CLB | Park staff | Change request |   | Guest account | Let guests add a vehicle plate later |   |   |   | 2026-10-22 |
| BX-4243 | 2026-09-24 | PNV | Park staff | Defect | 3 | Pricing | 30-night stay charged tax | R26.9 |   |   | 2026-10-13 |
| BX-4247 | 2026-10-05 | WHT | Park staff | Question |   | Park staff | Closing the park for winter, what to switch off |   |   |   | 2026-10-06 |
| BX-4248 | 2026-10-14 | SLP | Guest | Defect | 2 | Guest account | Password reset link says expired as soon as it is opened | R26.10 |   |   | 2026-10-15 |
| BX-4250 | 2026-10-14 | HCR | Guest | Duplicate |   | Guest account | Reset password email does not work |   |   | BX-4248 | 2026-10-15 |

… (10 more rows in the original file)
