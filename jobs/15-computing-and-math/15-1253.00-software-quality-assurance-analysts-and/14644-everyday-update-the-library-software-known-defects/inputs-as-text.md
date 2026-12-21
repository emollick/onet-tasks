# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carrel\_7.4.0\_Release\_Notes.pdf

[Open the file](inputs/Carrel_7.4.0_Release_Notes.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Carrel 7.4.0 Release Notes
Page 1
Quillback Library Systems
Carrel 7.4.0 Release Notes
Released May 28, 2026. Replaces 7.3.2.
What's new
• Quick Checkout. A small panel for checking out one or two items without opening the full checkout screen. It is on
by default. To hide it at a location, go to Settings > Circulation > Quick Checkout.
• New catalog header. Search, account and language are now in one bar that adjusts to the size of the screen.
• Hold shelf colors. The Hold Shelf list can mark holds that expire today or tomorrow.
• Email layout. All email notices use a new layout that reads well on a phone.
• Report exports. Any report can be saved as CSV, Excel or PDF.
Resolved issues
Case
Module
Change
CAR-17489
Acquisitions
Vendor discount applied to multi-copy lines.
CAR-18520
Acquisitions
EDI invoice loader accepts zero-quantity lines.
CAR-17488
Admin
Audit log export includes the staff user name.
CAR-17277
Cataloging
Authority browse no longer skips headings beginning with a numeral.
CAR-17708
Cataloging
Corrected 008 date handling for continuing resources.
CAR-18033
Cataloging
Overlay profile retains repeated 856 fields.
CAR-18090
Cataloging
Z39.50 client strips punctuation from standard numbers.
CAR-18425
Cataloging
Bulk item edit processes larger sets.
CAR-17341
Circulation
Fast-add item form remembers last item type used.
CAR-17359
Circulation
Renew All no longer blocks a title when an available copy can satisfy the hold.
CAR-18102
Circulation
Bulk check-in tally no longer resets when the window is resized.
CAR-18635
Circulation
In Transit status clears at owning location regardless of item notes.
CAR-17312
Course Reserves
Instructor search no longer limited to 50 results.
CAR-18027
Course Reserves
Reserve lists copy forward between terms.
CAR-18167
Digital Archive
Thumbnails generated for multi-page TIFF files.
CAR-18319
Fines & Fees
Waiver reason is stored on every line of a multiple waiver.
CAR-18523
Fines & Fees
Currency rounding corrected in account display.
CAR-18711
Fines & Fees
Payment page rejects resubmission.
CAR-18297
Holds
Hold date is preserved when pickup location is edited.
CAR-18306
Holds
Patron name masking applied to hold slips.
CAR-18692
Holds
Suspended holds reactivate on the selected date (also reported as CAR-18785).
CAR-16645
Notices
Overdue notice job now honors backdated return dates.
CAR-16834
Offline
Offline upload skips unreadable lines and produces an exception list.

--- page 2 of 2 ---
Carrel 7.4.0 Release Notes
Page 2
Case
Module
Change
CAR-18454
Patron Records
Age-up job preserves card expiration.
CAR-18721
Patron Records
Reading history preference of the retained record is kept on merge.
CAR-19137
Patron Records
Online registration confirmation links encode special characters in email addresses.
CAR-17500
Public Catalog
Corrected Vietnamese interface translations.
CAR-17660
Public Catalog
List sharing link works for lists over 200 titles.
CAR-18311
Public Catalog
Apostrophes and typographic quotes normalized in author and keyword searches.
CAR-18485
Public Catalog
Touch scrolling fixed in account lists.
CAR-18487
Public Catalog
Place Hold dialog is keyboard accessible.
CAR-17309
Reports
PDF output prints landscape pages correctly.
CAR-18676
Reports
Catalog renewals counted once in circulation statistics.
CAR-17459
Serials
Routing slips print in list order.
Known issues in 7.4.0
Case
Module
Issue
CAR-19145
Holds
The reason list is empty when staff cancel a hold. The hold cancels normally. A
correction is planned for 7.4.1.
CAR-19154
Reports
Excel export stops with an error when a report has more than 50,000 rows. Choose
CSV instead and open the file in Excel.
CAR-19150
Public Catalog
At 200% browser zoom the header can cover the language menu. Planned for 7.4.1.
CAR-16556
Cataloging
On multi-row label stock, alignment drifts after the first 30 labels. Print in groups of 30.
CAR-19167
Course Reserves
Copying a term with more than 200 reserve items can time out. Copy by department.
CAR-19172
Digital Archive
Audio files over 500 MB do not show a progress bar while uploading.
Before you upgrade
• Upgrade directly from 7.3.0 or later. Sites on 7.2 must install 7.3.2 first.
• Allow about two hours for a database of 500,000 items. Staff and catalog screens are unavailable during that time.
• Update kiosks after the server. No change to SIP2 settings is needed.
• The 7.4 offline client will follow separately. The 7.3 offline client continues to work with 7.4.0.
Questions: open a case in the Quillback customer portal and give your release number.
```

## Carrel\_7.4.0\_test\_results.xlsx

[Open the file](inputs/Carrel_7.4.0_test_results.xlsx) · Excel workbook, 15 KB

**Sheet: Retest 7.4.0**

| No. | Date | Record | Check | Result | Notes |
|---|---|---|---|---|---|
| 1 | 2026-06-02 |   | Upgrade test server from 7.3.2 to 7.4.0 | Pass | Took 1 hr 50 min. |
| 2 | 2026-06-02 |   | Sign in: each staff role | Pass |   |
| 3 | 2026-06-02 |   | Check out and check in 25 items | Pass |   |
| 4 | 2026-06-02 |   | Quick Checkout panel (new) | See New findings |   |
| 5 | 2026-06-03 | HD-26542 | From ticket: Invalid date on slip | Fail | Staff-use loan with no due date. Slip says 'Invalid date'. |
| 6 | 2026-06-03 | KD-001 | Regression: Checkout freezes on very long titles | Pass | 300-character title. Fine. |
| 7 | 2026-06-03 | KD-013 | Regression: No transit slip when a returned item fills a hold at another library | Fail | This one is back. Transit message shows, no slip prints. Tried 5 items, 2 printers. Prints fine from Actions &gt; Reprint slip. |
| 8 | 2026-06-03 | KD-024 | Regression: Catalog renewals go past the renewal limit | Pass | Stopped at 2 renewals. |
| 9 | 2026-06-03 | KD-027 | Renew All skips items when another copy has a hold | Pass | Renewed 8 items, 2 with holds that a free copy could fill. All 8 renewed. |
| 10 | 2026-06-03 | KD-046 | Regression: Renewed due date counts from the old due date | Pass | Counts from today. |
| 11 | 2026-06-03 | KD-047 | Catalog search on names with an apostrophe finds nothing | Pass | O'Brien, O'Connor, D'Amato all find results, straight and curly apostrophe. |
| 12 | 2026-06-03 | KD-052 | Cover images block scrolling in My Account on phones | Pass | iPhone and Android, scrolls fine. |
| 13 | 2026-06-03 | KD-056 | Damage note does not pop up in bulk check-in | Pass | Alert came up for all 4 items in bulk mode. Not in the release notes, so I don't know what changed. |
| 14 | 2026-06-03 | KD-058 | Item with a note stays In Transit after its home library checks it in | Pass | 6 items with notes, each cleared on first check-in. |
| 15 | 2026-06-04 | HD-26329 | From ticket: Paid fine still showing | Fail | Two linked cards, paid child's \$3.50 from the parent's screen. Posted to parent as credit. |
| 16 | 2026-06-04 | HD-26464 | From ticket: Sign-up link error | Pass | Registered with name+library@ address. Link opened, account confirmed. |
| 17 | 2026-06-04 | KD-003 | Regression: No overdue notice when patron has two email addresses | Pass |   |
| 18 | 2026-06-04 | KD-018 | Overdue notices list items already returned in the book drop | Pass | Backdated 5 returns to the day before, ran notices. None of the 5 listed. |
| 19 | 2026-06-04 | KD-028 | Text pickup notices are cut off at 160 characters | Fail | Title of 110 characters. Library name cut off. |
| 20 | 2026-06-04 | KD-029 | Regression: Auto-renewal emails go to patrons who opted out | Fail | Same as Alder Creek and Rix are seeing. 2 of 2 opted-out cards got the email. |
| 21 | 2026-06-04 | KD-032 | Regression: Claims Returned items keep adding fines | Pass | Fines stop on claim date. |
| 22 | 2026-06-04 | KD-048 | Waiver reason is lost when several fines are waived together | Pass | Waived 3 together. Reason on all 3. |
| 23 | 2026-06-04 | KD-051 | Birthday job leaves the card expiration blank | Pass | Ran birthday job on 4 test cards. All moved to Adult with expiration dates. |
| 24 | 2026-06-04 | KD-055 | Processing fee shows as \$4.999 in My Account | Pass | Shows \$5.00. |
| 25 | 2026-06-04 | KD-061 | Overdue fine cap ignored on renewed items | Pass | Aged 2 renewed items 90 days. Both stop at \$10.00. |
| 26 | 2026-06-04 | KD-063 | Browser Back button charges an online fine payment twice | Pass | Chrome, Edge, Firefox, Safari. Back shows 'already paid', one charge in the test payment account. |
| 27 | 2026-06-04 | KD-064 | Merging two patron records turns reading history back on | Pass | Merged 3 pairs. Opt-out kept each time. |
| 28 | 2026-06-04 | KD-068 | Phone number search misses numbers stored with dots | Fail | Dots still not found with dashes. |
| 29 | 2026-06-05 |   | Notice templates after upgrade | See New findings |   |
| 30 | 2026-06-05 | HD-26372 | From ticket: Weird letters in Spanish notices | Fail | Spanish overdue and pickup templates. Accents and n-tilde garbled in email. |
| 31 | 2026-06-05 | HD-26521 | From ticket: Holds expired on Memorial Day | Fail | Set 6/4 closed in the calendar, hold with last day 6/4. Expired overnight on 6/4. |
| 32 | 2026-06-05 | KD-020 | Regression: Staff-placed holds default to the first library in the list | Pass | Defaults to signed-in library. |
| 33 | 2026-06-05 | KD-043 | Changing the pickup library moves a patron to the end of the hold queue | Pass | Changed pickup on a hold at no. 2 of 6. Still no. 2, original date kept. |
| 34 | 2026-06-05 | KD-045 | Full patron name prints on hold slips with masking turned on | Fail | Hold shelf slip is masked now. Transit slip for the same hold still prints full name. Tried at 2 libraries' settings, same. |
| 35 | 2026-06-05 | KD-057 | Hold on one volume fills with a different volume of the set | Pass | Loaded a 6-volume set. Hold on v.3 filled only by v.3. This is the one we couldn't test in March. |
| 36 | 2026-06-05 | KD-062 | Suspended holds start again a day early | Pass | Suspended to 6/5 from the desk. Active on 6/5, not before. |
| 37 | 2026-06-05 | KD-065 | Hold suspension dates set on a phone are one day short | Pass | Suspended to 6/5 from a phone. Active on 6/5. Same fix. |
| 38 | 2026-06-05 | KD-066 | Patrons cannot place a hold on a title they have checked out | Not run | Not run. Duane turned the setting on 5/6. |
| 39 | 2026-06-08 | HD-26428 | From ticket: Two records for one book | Fail | Added a barcode, then the same with a space after it. Second record saved, no duplicate warning. |
| 40 | 2026-06-08 | KD-012 | Fund balance counts cancelled orders until the next morning | Fail | Cancelled a \$210.00 order. Balance unchanged until next day. Same as before. |
| 41 | 2026-06-08 | KD-016 | Spine labels drift down the page after label 30 | Fail | 60 labels. Row 6 on is low. |
| 42 | 2026-06-08 | KD-017 | Regression: Deleting withdrawn items in bulk leaves their holds behind | Pass |   |
| 43 | 2026-06-08 | KD-025 | Regression: Accents lost in MARC export | Pass | Accents kept. |
| 44 | 2026-06-08 | KD-039 | MARC overlay drops every 856 link after the first | Pass | Overlaid 3 records with 2, 3 and 5 links. All links kept. |
| 45 | 2026-06-08 | KD-041 | Outside catalog search times out on ISBNs with hyphens | Pass | 5 ISBNs with hyphens, results in 2-3 seconds. |
| 46 | 2026-06-08 | KD-042 | Combined issues throw off predicted serial dates | Fail | Received a Jan/Feb issue. Next dates all a month early. |
| 47 | 2026-06-08 | KD-049 | Bulk item edit stops at 500 items with no warning | Fail | Limit is 1,000 now. Ran 1,240: first 1,000 changed, says 'Complete', no warning about the other 240. |
| 48 | 2026-06-08 | KD-060 | Regression: Received magazine issues do not show in the catalog | Pass | Shows right away. |
| 49 | 2026-06-09 |   | Cancel a hold from the desk and from the catalog | See New findings |   |
| 50 | 2026-06-09 | HD-26272 | From ticket: Kiosk checked out a reference book | Fail | Reference book and a microfilm reader kit both checked out at the kiosk. Desk refuses them. |
| 51 | 2026-06-09 | KD-022 | One bad barcode rejects the whole offline upload | Blocked | Could not run. Quillback has not released the 7.4 offline client yet. |
| 52 | 2026-06-09 | KD-026 | Regression: Catalog login fails when the PIN starts with zero | Pass | PIN 0412 works. |
| 53 | 2026-06-09 | KD-030 | Regression: Self-check leaves the last patron signed in | Pass | Signs out after 20 seconds. |
| 54 | 2026-06-09 | KD-031 | Self-check gives no reason when a renewal is refused | Fail | Tried a hold block and a limit block. Both 'Unable to process'. |
| 55 | 2026-06-09 | KD-038 | Filter counts in the catalog do not change after choosing a library | Fail | Counts unchanged after picking one library. |
| 56 | 2026-06-09 | KD-053 | Keyboard users cannot close the Place Hold box | Pass | Esc closes, Tab stays in the box. Checked with NVDA. |
| 57 | 2026-06-09 | KD-054 | EDI invoice with a zero-quantity line stops the load | Blocked | Could not run. Jobber's EDI test account is down until July. |
| 58 | 2026-06-09 | KD-067 | Self-check receipts show the wrong due date in the evening | Fail | Checked out at 8:20 pm server time. Receipt a day late, account right. |
| 59 | 2026-06-10 |   | Catalog at 100%, 150%, 200% zoom | See New findings |   |

… (6 more rows in the original file)

**Sheet: New findings**

| No. | Date | Area | Steps | Should happen | What happened | Way around it |
|---|---|---|---|---|---|---|
| 1 | 2026-06-02 | Quick Checkout | New Quick Checkout panel: scan a card that expired 5/1, then scan an item. | Stops with 'Card expired', same as the regular checkout screen. | Item checks out with no message. Tried 3 expired cards. Cards blocked for fines are stopped correctly. | Use the regular checkout screen. The panel can be hidden per library in Settings &gt; Circulation. |
| 2 | 2026-06-05 | Notice templates | Compare our notice templates before and after the upgrade. | Our own footer (library name, phone, hours) is kept on all templates. | All 14 email templates have Quillback's standard footer. Phone and hours are gone for every library. Body text is fine. | Paste our footers back in after the upgrade. I saved copies from 7.3.2. They stay put once saved. |
| 3 | 2026-06-09 | Cancel a hold | Open a hold, choose Cancel, open the Reason list. | List shows our 6 cancel reasons. | List is empty. Hold still cancels, but with no reason stored. | Type the reason in the hold note before cancelling. |
| 4 | 2026-06-10 | Catalog, zoomed in | Open the catalog home page and zoom the browser to 200%. | Header wraps and everything can be reached. | Language menu sits under the search box and can't be clicked. Fine at 150% and below. | Zoom out to 150%, pick the language, zoom back in. |

## Carrel\_Known\_Defects.xlsx

[Open the file](inputs/Carrel_Known_Defects.xlsx) · Excel workbook, 40 KB

**Sheet: Read me**

| Carrel known defects |   |
|---|---|
| Thornapple Library Cooperative, Grand Rapids, Michigan |   |
| Current through: release 7.3.2. Last updated April 14, 2026 (DW). |   |
| What this is |   |
| Every defect we know of in Carrel, whether a library hit it or we found it on the test server. The six libraries use it to see what is broken and what to do at the desk. We use it to avoid logging the same thing twice. |   |
| It is updated after each release has been tested, before the Circulation Users Group meets. Status always describes the newest release we have tested. Libraries stay on the old release until upgrade night, so leave the workaround in place when a record closes. |   |
| One record per defect |   |
| Same symptom, same cause, same record, however many libraries report it. New records take the next KD number in order of Date opened. Numbers are never reused and records are never deleted. |   |
| If a closed defect comes back, reopen its record. Set the status, clear Fixed in and Date closed, and say in Notes which release it came back in. |   |
| Defects the vendor lists as known issues get a record too, if we use that module (see Lists). Vendor fixes for things we never saw do not. |   |
| No patron names or card numbers anywhere in this file. |   |
| Defects sheet |   |
| Title | What goes wrong, in words a desk clerk would use. |
| Found in | Release where it was first seen. |
| Last confirmed in | Newest release where we have seen it happen ourselves. Blank if we never have. |
| Fixed in | Release the vendor says has the fix. Clear it if the fix fails our retest. |
| Vendor ref | Quillback's CAR number. |
| Symptom | What happens now. Rewrite it when a partial fix changes what people see. |
| Workaround | What desk staff can do until it is fixed. 'None' if there is nothing. |
| Reports | Counts itself from the Reports sheet. |
| Source | Library or Co-op testing, whichever saw it first. Vendor notes if neither has seen it. |
| Date opened | Date of the first ticket or the test that found it. For a vendor known issue we have not seen, the date of the release notes. |
| Date closed | Date of the retest that passed, or of the decision if it is a duplicate or not a defect. |
| Status |   |
| Open - New | Logged, no open case at Quillback yet. |
| Open - With vendor | Quillback has an open case or lists it as a known issue. |
| Open - Fix failed | Quillback says it is fixed, but it failed our retest in full or in part. |
| Fixed - Awaiting retest | Quillback says it is fixed and we have not been able to test it. |
| Closed - Fixed | In the release notes and passed our retest. |
| Closed - Duplicate | Same defect as another record. Name that record in Notes, and move this one's tickets to it on the Reports sheet. Keep the record whose case Quillback kept. |
| Closed - Not a defect | Works as designed, or a setting, and Duane agrees. Say why in Notes. |
| If something passes but Quillback has not claimed a fix, leave it open, note the date it passed, and check it again next release. |   |
| Severity |   |
| 1 - Critical | Service stops, or patrons lose money or privacy with nothing staff can do to prevent it. |
| 2 - High | Wrong charges, lost or wrong data, privacy exposure, or a daily task that fails. A workaround may exist but costs time. |
| 3 - Medium | A feature fails or misleads, with a reasonable workaround. |
| 4 - Low | Appearance or convenience. Work gets done. |
| Reports sheet |   |
| Every help desk ticket about Carrel gets a row, defect or not. New defect = the ticket that opened the record. Known defect = any ticket after that. Not a defect = settings, training, equipment, accounts, requests; leave KD ID blank and give the reason. |   |
| History sheet |   |
| One line for each new record and each change of status, severity, workaround or vendor ref. No line needed for Last confirmed in. Date is the day the change was entered. |   |

**Sheet: Defects**

| KD ID | Title | Module | Severity | Status | Found in | Last confirmed in | Fixed in | Vendor ref | Symptom | Workaround | Reports | Source | Date opened | Date closed | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KD-001 | Checkout freezes on very long titles | Circulation | 2 - High | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15052 | Titles over 255 characters lock the checkout screen. | Check out by item number in a new window. | 2 | Library | 2024-04-18 | 2024-10-15 |   |
| KD-002 | Holds pull list prints in no order | Holds | 3 - Medium | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15085 | List should sort by shelf location then call number. | Export and sort in Excel. | 3 | Library | 2024-04-23 | 2024-10-15 |   |
| KD-003 | No overdue notice when patron has two email addresses | Notices | 2 - High | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15129 | Notice job skips the patron and logs nothing. | Keep one address on the record. | 2 | Library | 2024-05-07 | 2024-10-16 |   |
| KD-004 | Payment receipt shows the wrong library name | Fines &amp; Fees | 4 - Low | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15197 | Prints the patron's home library, not the one taking payment. | Hand-correct if the patron asks. | 1 | Library | 2024-05-14 | 2024-10-16 |   |
| KD-005 | Offline checkouts load with the wrong time | Offline | 2 - High | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15235 | Times load 4 hours ahead, so evening loans get the next day's date. | Help desk corrects the file before loading. | 1 | Library | 2024-05-21 | 2024-10-17 |   |
| KD-006 | On-order titles show '0 available' with no explanation | Public Catalog | 4 - Low | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15324 | Should read 'On order'. | None needed. | 1 | Library | 2024-06-11 | 2024-10-17 |   |
| KD-007 | Item saves with no call number | Cataloging | 3 - Medium | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15408 | Required-field check does not run on copy &gt; save. | Run the blank call number list weekly. | 0 | Co-op testing | 2024-06-25 | 2024-10-18 |   |
| KD-008 | Expired cards get a general error at self-check | Self-Check | 3 - Medium | Closed - Not a defect | 7.0 | 7.0 |   |   | Kiosk says 'See staff' for an expired card. | n/a | 1 | Library | 2024-07-16 | 2024-08-06 | Message text is set on the kiosk, not in Carrel. DT changed it on all units 8/6/24. |
| KD-009 | Patron photo does not show in Firefox | Patron Records | 4 - Low | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15659 | Blank box in place of the photo. | Use Chrome or Edge. | 1 | Library | 2024-08-13 | 2024-10-18 |   |
| KD-010 | Hourly circulation report is one hour off in summer | Reports | 3 - Medium | Closed - Fixed | 7.0 | 7.0 | 7.1 | CAR-15819 | Report ignores daylight saving time. | Read each line as one hour later. | 1 | Library | 2024-09-10 | 2024-10-21 |   |
| KD-011 | Fiscal year rollover leaves old encumbrances on new funds | Acquisitions | 2 - High | Closed - Fixed | 7.0 | 7.1 | 7.2 | CAR-15954 | Cancelled prior-year orders come forward as encumbered. | Help desk clears them after rollover. | 2 | Library | 2024-10-03 | 2025-05-13 |   |
| KD-012 | Fund balance counts cancelled orders until the next morning | Acquisitions | 3 - Medium | Open - With vendor | 7.1 | 7.3.2 |   | CAR-16199 | After an order is cancelled, the fund screen still subtracts it from the balance. The figure corrects itself after the overnight job. | Check balances first thing in the morning, or subtract the cancelled order by hand. | 2 | Library | 2024-11-19 |   |   |
| KD-013 | No transit slip when a returned item fills a hold at another library | Circulation | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16293 | Check-in shows the transit message but the slip does not print, so items sit at the desk unrouted. | Reprint the slip from the item record (Actions &gt; Reprint slip). | 4 | Library | 2024-12-05 | 2025-05-13 |   |
| KD-014 | Serial claim letters go out twice | Serials | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16352 | Second copy sent the following night. | Turn off auto claims; send by hand. | 1 | Library | 2024-12-17 | 2025-05-14 |   |
| KD-015 | Series search trips on a leading 'The' | Public Catalog | 4 - Low | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16481 | 'The Boxcar Children' finds fewer results than 'Boxcar Children'. | Leave off 'The'. | 1 | Library | 2025-01-09 | 2025-05-14 |   |
| KD-016 | Spine labels drift down the page after label 30 | Cataloging | 4 - Low | Open - With vendor | 7.1 | 7.3.2 |   | CAR-16556 | On the 6-across label sheet, labels after the 30th print about 1/8 inch lower each row. | Print 30 labels or fewer at a time. | 2 | Library | 2025-01-22 |   |   |
| KD-017 | Deleting withdrawn items in bulk leaves their holds behind | Cataloging | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16594 | Holds stay on a title with no copies and never fill. | Clear holds before deleting. | 2 | Library | 2025-01-28 | 2025-05-15 |   |
| KD-018 | Overdue notices list items already returned in the book drop | Notices | 2 - High | Open - With vendor | 7.1 | 7.3.2 |   | CAR-16645 | Items checked in with a backdated return date still go out on that morning's overdue notice. | Finish the book drop check-in before 6:00 am, when notices go out. Otherwise apologize and show the patron the return date on the account. | 4 | Library | 2025-02-11 |   |   |
| KD-019 | Address changed in the catalog never reaches staff | Patron Records | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16721 | Change shows to the patron but the staff record keeps the old address. | Staff retype it at next visit. | 2 | Library | 2025-02-20 | 2025-05-15 |   |
| KD-020 | Staff-placed holds default to the first library in the list | Holds | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16785 | Pickup should default to the library where staff are signed in. | Check the pickup library before saving. | 3 | Library | 2025-03-04 | 2025-05-16 |   |
| KD-021 | Hold pickup texts are sent twice | Notices | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16820 | Any patron with both home and mobile numbers gets two texts. | Delete the home number from the text field. | 2 | Library | 2025-03-11 | 2025-05-16 |   |
| KD-022 | One bad barcode rejects the whole offline upload | Offline | 2 - High | Open - With vendor | 7.1 | 7.3.2 |   | CAR-16834 | If any line in an offline file has an unreadable barcode, none of the file loads and there is no list of which line failed. | Send the file to the help desk. We remove the bad line and load the rest. | 3 | Library | 2025-03-18 |   |   |
| KD-023 | Double text messages for patrons with two phones | Notices | 3 - Medium | Closed - Duplicate | 7.1 | 7.1 |   |   | Two texts for the same hold. | See KD-021. | 0 | Co-op testing | 2025-03-25 | 2025-04-08 | Same cause as KD-021. Merged 4/8/25. |
| KD-024 | Catalog renewals go past the renewal limit | Circulation | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16975 | Patrons can renew from the catalog without limit. | None. | 2 | Library | 2025-04-10 | 2025-05-19 |   |
| KD-025 | Accents lost in MARC export | Cataloging | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-17055 | Export writes ? for accented letters. Affects records sent to the state catalog. | Help desk runs the export from the server. | 0 | Co-op testing | 2025-04-24 | 2025-05-19 |   |
| KD-026 | Catalog login fails when the PIN starts with zero | Public Catalog | 1 - Critical | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17353 | PIN 0412 is read as 412 and refused. About 1 patron in 10 locked out. | Reset the PIN to one that does not start with zero. | 4 | Library | 2025-06-17 | 2025-11-04 |   |
| KD-027 | Renew All skips items when another copy has a hold | Circulation | 3 - Medium | Open - With vendor | 7.2 | 7.3.2 |   | CAR-17359 | Renew All refuses any title with a hold in the system, even when a free copy can fill the hold. | Renew the skipped items one at a time. | 3 | Library | 2025-06-24 |   |   |
| KD-028 | Text pickup notices are cut off at 160 characters | Notices | 3 - Medium | Open - With vendor | 7.2 | 7.3.2 |   | CAR-17463 | Long titles push the library name off the end of the text message, so patrons with holds at two libraries cannot tell where to go. | Put the library name first in the text template. | 3 | Library | 2025-07-08 |   |   |
| KD-029 | Auto-renewal emails go to patrons who opted out | Notices | 2 - High | Closed - Fixed | 7.2 | 7.3.0 | 7.3.1 | CAR-17501 | The auto-renewal notice job ignores the 'No email' choice on the patron record. | Remove the email address from the record and add a note. | 3 | Library | 2025-07-15 | 2026-01-21 |   |
| KD-030 | Self-check leaves the last patron signed in | Self-Check | 1 - Critical | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17524 | If a patron walks away, the next patron's items go on the first patron's card for up to 2 minutes. | Post 'Press Finish' sign; fix the accounts at the desk. | 3 | Library | 2025-07-22 | 2025-11-04 |   |
| KD-031 | Self-check gives no reason when a renewal is refused | Self-Check | 3 - Medium | Open - With vendor | 7.2 | 7.3.2 |   | CAR-17558 | The kiosk shows 'Unable to process' for every refused renewal. The reason (hold, limit, fines) never reaches the screen. | Look the item up at the desk; the reason shows there. | 2 | Library | 2025-07-29 |   |   |
| KD-032 | Claims Returned items keep adding fines | Fines &amp; Fees | 2 - High | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17652 | Fines should stop on the claim date. | Waive at the desk. | 2 | Library | 2025-08-12 | 2025-11-05 |   |
| KD-033 | Order cannot be reopened after a partial receipt | Acquisitions | 3 - Medium | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17728 | Reopen is greyed out once any copy is received. | Create a second order for the balance. | 1 | Library | 2025-08-26 | 2025-11-05 |   |
| KD-034 | Patron search slow on common last names | Patron Records | 3 - Medium | Closed - Not a defect | 7.2 | 7.2 |   |   | Smith, Johnson, VanDyke take 20 seconds or more. | n/a | 3 | Library | 2025-09-09 | 2025-09-23 | Search index had not been rebuilt since the 7.2 upgrade. DT rebuilt it 9/21/25; now under 2 seconds. |
| KD-035 | Scheduled reports arrive with no attachment | Reports | 3 - Medium | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17840 | Email arrives but the file is missing when the report has over 5,000 rows. | Run the report by hand. | 2 | Library | 2025-09-16 | 2025-11-06 |   |
| KD-036 | Monthly reports set for the 31st do not run in shorter months | Reports | 3 - Medium | Open - With vendor | 7.2 | 7.3.2 |   | CAR-17919 | A report scheduled for day 31 is skipped in 30-day months and in February. No error is sent. | Schedule month-end reports for the 1st of the next month. | 1 | Library | 2025-10-02 |   |   |
| KD-037 | View-only staff can edit the closed days calendar | Admin | 3 - Medium | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17936 | Permission is not checked on the calendar page. | Limit who has the Admin menu. | 0 | Co-op testing | 2025-10-07 | 2025-11-06 |   |
| KD-038 | Filter counts in the catalog do not change after choosing a library | Public Catalog | 4 - Low | Open - With vendor | 7.2 | 7.3.2 |   | CAR-17992 | After limiting to one library, the numbers beside Format and Audience still show system totals. | None needed; the result list itself is right. | 0 | Co-op testing | 2025-10-14 |   |   |
| KD-039 | MARC overlay drops every 856 link after the first | Cataloging | 2 - High | Open - With vendor | 7.2 | 7.3.2 |   | CAR-18033 | Overlaying a record that has several 856 fields keeps only the first. E-book and table of contents links are lost. | Copy the extra 856 fields before overlaying and paste them back in. | 2 | Library | 2025-10-21 |   |   |
| KD-040 | Catalog copy count includes withdrawn items | Public Catalog | 4 - Low | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-18042 | Count reads 3 copies when 1 is withdrawn. | None needed. | 1 | Library | 2025-10-28 | 2025-11-07 |   |
| KD-041 | Outside catalog search times out on ISBNs with hyphens | Cataloging | 4 - Low | Open - With vendor | 7.2 | 7.3.2 |   | CAR-18090 | Z39.50 searches on a 13-digit ISBN typed with hyphens run for 60 seconds and fail. | Type the ISBN without hyphens. | 1 | Co-op testing | 2025-11-04 |   |   |
| KD-042 | Combined issues throw off predicted serial dates | Serials | 3 - Medium | Open - With vendor | 7.2 | 7.3.2 |   | CAR-18183 | After a combined issue (Jan/Feb) is received, every later expected date is a month early. | Open the pattern and reset the next expected date after each combined issue. | 2 | Library | 2025-11-18 |   |   |
| KD-043 | Changing the pickup library moves a patron to the end of the hold queue | Holds | 2 - High | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18297 | Editing the pickup library resets the hold date to today, so the patron loses their place. | Do not edit the pickup library. Let the hold fill, then transfer the item. | 4 | Library | 2025-12-09 |   |   |
| KD-044 | Checkout notes pop up twice | Circulation | 4 - Low | Closed - Fixed | 7.3.0 | 7.3.0 | 7.3.1 | CAR-18296 | Staff have to dismiss the same note two times. | Press Enter twice. | 2 | Library | 2025-12-10 | 2026-01-22 |   |
| KD-045 | Full patron name prints on hold slips with masking turned on | Holds | 2 - High | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18306 | With 'Mask patron name on slips' on, hold slips still print the full last and first name. Public hold shelves make this a privacy problem. | Fold the slip so the name faces in, or black out the name. | 3 | Library | 2025-12-11 |   |   |
| KD-046 | Renewed due date counts from the old due date | Circulation | 2 - High | Closed - Fixed | 7.3.0 | 7.3.0 | 7.3.1 | CAR-18298 | Should count from today. Patrons who renew early lose days. | Set the due date by hand. | 3 | Library | 2025-12-12 | 2026-01-22 |   |
| KD-047 | Catalog search on names with an apostrophe finds nothing | Public Catalog | 3 - Medium | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18311 | Searching O'Brien or O'Connor returns no results. OBrien works. | Leave out the apostrophe. | 3 | Library | 2025-12-16 |   |   |
| KD-048 | Waiver reason is lost when several fines are waived together | Fines &amp; Fees | 3 - Medium | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18319 | Waiving two or more fines in one step saves the amount but leaves the reason blank on all but the first. | Waive fines one at a time. | 1 | Library | 2025-12-18 |   |   |
| KD-049 | Bulk item edit stops at 500 items with no warning | Cataloging | 2 - High | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18425 | A bulk edit on more than 500 items changes the first 500 and reports success. The rest are untouched. | Split the list into groups of 500 or fewer and spot-check the last item. | 2 | Library | 2026-01-06 |   |   |
| KD-050 | Place Hold button missing on phones for magazines | Public Catalog | 3 - Medium | Closed - Fixed | 7.3.0 | 7.3.0 | 7.3.1 | CAR-18450 | Button shows on a computer but not on a phone. | Use the desktop view. | 1 | Library | 2026-01-07 | 2026-01-26 |   |
| KD-051 | Birthday job leaves the card expiration blank | Patron Records | 2 - High | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18454 | When the nightly job moves an 18-year-old from Juvenile to Adult, the expiration date is wiped. The card then never expires. | Run the 'Cards with no expiration' list weekly and enter the date by hand. | 2 | Library | 2026-01-08 |   |   |
| KD-052 | Cover images block scrolling in My Account on phones | Public Catalog | 4 - Low | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18485 | On a phone, dragging a finger over a cover in the checkout list does not scroll the page. | Scroll from the edge of the screen. | 1 | Library | 2026-01-13 |   |   |
| KD-053 | Keyboard users cannot close the Place Hold box | Public Catalog | 3 - Medium | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18487 | Esc does nothing and Tab moves behind the box, so keyboard and screen reader users get stuck. | Refresh the page. Staff can place the hold by phone. | 1 | Co-op testing | 2026-01-15 |   |   |
| KD-054 | EDI invoice with a zero-quantity line stops the load | Acquisitions | 3 - Medium | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18520 | If the book jobber sends a line with quantity 0 (cancelled title), the invoice load stops at that line. | Send the invoice file to the help desk. We take out the zero line and reload. | 1 | Library | 2026-01-20 |   |   |
| KD-055 | Processing fee shows as \$4.999 in My Account | Fines &amp; Fees | 4 - Low | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18523 | The \$5.00 lost item processing fee shows three decimals in the catalog. Staff screens and receipts are right. | Tell the patron the fee is \$5.00. | 1 | Library | 2026-01-22 |   |   |
| KD-056 | Damage note does not pop up in bulk check-in | Circulation | 3 - Medium | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18562 | Items with a damage or missing-piece note give no alert when checked in through bulk mode. | Use regular check-in for kits, audiobooks and anything with pieces. | 2 | Library | 2026-01-27 |   |   |
| KD-057 | Hold on one volume fills with a different volume of the set | Holds | 2 - High | Fixed - Awaiting retest | 7.3.0 | 7.3.1 | 7.3.2 | CAR-18558 | An item-level hold on volume 3 of a set can be filled by any volume checked in first. | Check the volume number on the slip before shelving; re-place the hold if it is wrong. | 2 | Library | 2026-01-29 |   | Fix listed in 7.3.2 notes. No multi-volume set on the test server in March. Retest with 7.4. |
| KD-058 | Item with a note stays In Transit after its home library checks it in | Circulation | 2 - High | Open - With vendor | 7.3.1 | 7.3.2 |   | CAR-18635 | If the item record has any staff note, check-in at the owning library does not clear In Transit. The catalog shows it unavailable. | Check the item in a second time. | 4 | Library | 2026-02-12 |   |   |
| KD-059 | Circulation statistics count catalog renewals twice | Reports | 2 - High | Open - With vendor | 7.3.1 | 7.3.2 |   | CAR-18676 | Renewals made by patrons in the catalog are counted twice in the daily and monthly circulation reports. Affects figures used for the annual report. | Subtract the 'Renewals - catalog' line once from the total. | 3 | Library | 2026-02-17 |   |   |

… (9 more rows in the original file)

**Sheet: Reports**

| Ticket | Date | Library | Reported by | KD ID | Disposition | Reason if not a defect |
|---|---|---|---|---|---|---|
| HD-21068 | 2024-04-18 | ALC | Maria Maldonado | KD-001 | New defect |   |
| HD-21103 | 2024-04-23 | RIX | Ronald Fox | KD-002 | New defect |   |
| HD-21111 | 2024-04-24 | CBK | Frank Hoffman |   | Not a defect | Account request |
| HD-21203 | 2024-05-07 | MLC | Denise Morrison | KD-003 | New defect |   |
| HD-21253 | 2024-05-14 | RIX | Ronald Fox | KD-004 | New defect |   |
| HD-21260 | 2024-05-15 | ALC | Maria Maldonado |   | Not a defect | Training: renewal button moved in 7.0 |
| HD-21267 | 2024-05-16 | MLC | Denise Morrison | KD-002 | Known defect |   |
| HD-21274 | 2024-05-17 | ALC | Maria Maldonado | KD-002 | Known defect |   |
| HD-21302 | 2024-05-21 | CBK | Frank Hoffman | KD-005 | New defect |   |
| HD-21451 | 2024-06-11 | CBK | Frank Hoffman | KD-006 | New defect |   |
| HD-21458 | 2024-06-12 | PLC | Ashley Sorensen |   | Not a defect | Equipment: receipt printer offline |
| HD-21593 | 2024-07-01 | ALC | Maria Maldonado | KD-003 | Known defect |   |
| HD-21650 | 2024-07-09 | CBK | Frank Hoffman |   | Not a defect | Equipment: scanner battery |
| HD-21664 | 2024-07-11 | STL | Angela Carroll | KD-001 | Known defect |   |
| HD-21700 | 2024-07-16 | STL | Angela Carroll | KD-008 | New defect |   |
| HD-21771 | 2024-07-26 | RIX | Ronald Fox |   | Not a defect | Setting: holiday missing from calendar |
| HD-21899 | 2024-08-13 | ALC | Maria Maldonado | KD-009 | New defect |   |
| HD-21991 | 2024-08-26 | MLC | Denise Morrison |   | Not a defect | Training: how to place a staff hold |
| HD-22097 | 2024-09-10 | RIX | Ronald Fox | KD-010 | New defect |   |
| HD-22147 | 2024-09-17 | ALC | Maria Maldonado |   | Not a defect | Network: local outage |
| HD-22261 | 2024-10-03 | PLC | Ashley Sorensen | KD-011 | New defect |   |
| HD-22289 | 2024-10-07 | PLC | Ashley Sorensen |   | Not a defect | Request: larger print on slips |
| HD-22488 | 2024-11-04 | STL | Angela Carroll |   | Not a defect | Account request |
| HD-22594 | 2024-11-19 | STL | Angela Carroll | KD-012 | New defect |   |
| HD-22637 | 2024-11-25 | MLC | Denise Morrison |   | Not a defect | Patron email filter |
| HD-22708 | 2024-12-05 | CBK | Frank Hoffman | KD-013 | New defect |   |
| HD-22793 | 2024-12-17 | MLC | Denise Morrison | KD-014 | New defect |   |
| HD-22843 | 2024-12-24 | RIX | Ronald Fox |   | Not a defect | Setting: loan rule for new DVDs |
| HD-22957 | 2025-01-09 | ALC | Maria Maldonado | KD-013 | Known defect |   |
| HD-22958 | 2025-01-09 | ALC | Maria Maldonado | KD-015 | New defect |   |
| HD-22985 | 2025-01-13 | RIX | Ronald Fox |   | Not a defect | Training: how to read the holds list |
| HD-23049 | 2025-01-22 | MLC | Denise Morrison | KD-016 | New defect |   |
| HD-23084 | 2025-01-27 | STL | Angela Carroll | KD-011 | Known defect |   |
| HD-23091 | 2025-01-28 | CBK | Frank Hoffman | KD-017 | New defect |   |
| HD-23141 | 2025-02-04 | RIX | Ronald Fox | KD-013 | Known defect |   |
| HD-23184 | 2025-02-10 | PLC | Ashley Sorensen |   | Not a defect | Equipment: label printer driver |
| HD-23191 | 2025-02-11 | STL | Angela Carroll | KD-018 | New defect |   |
| HD-23255 | 2025-02-20 | PLC | Ashley Sorensen | KD-019 | New defect |   |
| HD-23290 | 2025-02-25 | PLC | Ashley Sorensen | KD-013 | Known defect |   |
| HD-23291 | 2025-02-25 | PLC | Ashley Sorensen | KD-018 | Known defect |   |
| HD-23297 | 2025-02-26 | ALC | Maria Maldonado |   | Not a defect | Request: app for patrons |
| HD-23340 | 2025-03-04 | RIX | Ronald Fox | KD-020 | New defect |   |
| HD-23361 | 2025-03-07 | ALC | Maria Maldonado | KD-012 | Known defect |   |
| HD-23390 | 2025-03-11 | MLC | Denise Morrison | KD-021 | New defect |   |
| HD-23439 | 2025-03-18 | PLC | Ashley Sorensen | KD-022 | New defect |   |
| HD-23461 | 2025-03-21 | RIX | Ronald Fox | KD-018 | Known defect |   |
| HD-23462 | 2025-03-21 | RIX | Ronald Fox |   | Not a defect | Setting: kiosk language |
| HD-23482 | 2025-03-24 | ALC | Maria Maldonado | KD-016 | Known defect |   |
| HD-23496 | 2025-03-26 | ALC | Maria Maldonado | KD-019 | Known defect |   |
| HD-23532 | 2025-03-31 | CBK | Frank Hoffman | KD-020 | Known defect |   |
| HD-23533 | 2025-03-31 | PLC | Ashley Sorensen | KD-020 | Known defect |   |
| HD-23581 | 2025-04-07 | CBK | Frank Hoffman | KD-018 | Known defect |   |
| HD-23603 | 2025-04-10 | PLC | Ashley Sorensen | KD-024 | New defect |   |
| HD-23638 | 2025-04-15 | MLC | Denise Morrison | KD-017 | Known defect |   |
| HD-23681 | 2025-04-21 | RIX | Ronald Fox |   | Not a defect | Account request |
| HD-23702 | 2025-04-24 | STL | Angela Carroll | KD-021 | Known defect |   |
| HD-23730 | 2025-04-28 | ALC | Maria Maldonado | KD-024 | Known defect |   |
| HD-23830 | 2025-05-12 | MLC | Denise Morrison |   | Not a defect | Training: item location vs. collection |
| HD-24029 | 2025-06-09 | ALC | Maria Maldonado |   | Not a defect | Network: server maintenance, announced |

… (95 more rows in the original file)

**Sheet: History**

| Date | KD ID | Change | From | To | By | Source |
|---|---|---|---|---|---|---|
| 2024-04-18 | KD-001 | New record |   | Open - New | DW | Library report |
| 2024-04-23 | KD-001 | Status | Open - New | Open - With vendor | DW | CAR-15052 |
| 2024-04-23 | KD-002 | New record |   | Open - New | LH | Library report |
| 2024-04-29 | KD-002 | Status | Open - New | Open - With vendor | LH | CAR-15085 |
| 2024-05-07 | KD-003 | New record |   | Open - New | LH | Library report |
| 2024-05-08 | KD-003 | Status | Open - New | Open - With vendor | LH | CAR-15129 |
| 2024-05-14 | KD-004 | New record |   | Open - New | DW | Library report |
| 2024-05-20 | KD-004 | Status | Open - New | Open - With vendor | DW | CAR-15197 |
| 2024-05-21 | KD-005 | New record |   | Open - New | DW | Library report |
| 2024-05-27 | KD-005 | Status | Open - New | Open - With vendor | DW | CAR-15235 |
| 2024-06-11 | KD-006 | New record |   | Open - New | DW | Library report |
| 2024-06-13 | KD-006 | Status | Open - New | Open - With vendor | DW | CAR-15324 |
| 2024-06-25 | KD-007 | New record |   | Open - New | DW | Co-op testing |
| 2024-06-28 | KD-007 | Status | Open - New | Open - With vendor | DW | CAR-15408 |
| 2024-07-16 | KD-008 | New record |   | Open - New | DW | Library report |
| 2024-08-06 | KD-008 | Status | Open - New | Closed - Not a defect | DW | Duane Torres |
| 2024-08-13 | KD-009 | New record |   | Open - New | LH | Library report |
| 2024-08-14 | KD-009 | Status | Open - New | Open - With vendor | LH | CAR-15659 |
| 2024-09-10 | KD-010 | New record |   | Open - New | LH | Library report |
| 2024-09-12 | KD-010 | Status | Open - New | Open - With vendor | LH | CAR-15819 |
| 2024-10-03 | KD-011 | New record |   | Open - New | LH | Library report |
| 2024-10-07 | KD-011 | Status | Open - New | Open - With vendor | LH | CAR-15954 |
| 2024-10-15 | KD-001 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-15 | KD-002 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-16 | KD-003 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-16 | KD-004 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-17 | KD-005 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-17 | KD-006 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-18 | KD-007 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-18 | KD-009 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-10-21 | KD-010 | Status | Open - With vendor | Closed - Fixed | LH | 7.1 retest |
| 2024-11-19 | KD-012 | New record |   | Open - New | DW | Library report |
| 2024-11-22 | KD-012 | Status | Open - New | Open - With vendor | DW | CAR-16199 |
| 2024-12-05 | KD-013 | New record |   | Open - New | LH | Library report |
| 2024-12-09 | KD-013 | Status | Open - New | Open - With vendor | LH | CAR-16293 |
| 2024-12-17 | KD-014 | New record |   | Open - New | DW | Library report |
| 2024-12-20 | KD-014 | Status | Open - New | Open - With vendor | DW | CAR-16352 |
| 2025-01-09 | KD-015 | New record |   | Open - New | DW | Library report |
| 2025-01-13 | KD-015 | Status | Open - New | Open - With vendor | DW | CAR-16481 |
| 2025-01-22 | KD-016 | New record |   | Open - New | LH | Library report |
| 2025-01-27 | KD-016 | Status | Open - New | Open - With vendor | LH | CAR-16556 |
| 2025-01-28 | KD-017 | New record |   | Open - New | DW | Library report |
| 2025-02-03 | KD-017 | Status | Open - New | Open - With vendor | DW | CAR-16594 |
| 2025-02-11 | KD-018 | New record |   | Open - New | DW | Library report |
| 2025-02-12 | KD-018 | Status | Open - New | Open - With vendor | DW | CAR-16645 |
| 2025-02-20 | KD-019 | New record |   | Open - New | DW | Library report |
| 2025-02-26 | KD-019 | Status | Open - New | Open - With vendor | DW | CAR-16721 |
| 2025-03-04 | KD-020 | New record |   | Open - New | DW | Library report |
| 2025-03-10 | KD-020 | Status | Open - New | Open - With vendor | DW | CAR-16785 |
| 2025-03-11 | KD-021 | New record |   | Open - New | DW | Library report |
| 2025-03-17 | KD-021 | Status | Open - New | Open - With vendor | DW | CAR-16820 |
| 2025-03-18 | KD-022 | New record |   | Open - New | DW | Library report |
| 2025-03-19 | KD-022 | Status | Open - New | Open - With vendor | DW | CAR-16834 |
| 2025-03-25 | KD-023 | New record |   | Open - New | LH | Co-op testing |
| 2025-04-08 | KD-023 | Status | Open - New | Closed - Duplicate | DW | Merged into KD-021 |
| 2025-04-10 | KD-024 | New record |   | Open - New | DW | Library report |
| 2025-04-14 | KD-024 | Status | Open - New | Open - With vendor | DW | CAR-16975 |
| 2025-04-24 | KD-025 | New record |   | Open - New | DW | Co-op testing |
| 2025-04-29 | KD-025 | Status | Open - New | Open - With vendor | DW | CAR-17055 |

… (110 more rows in the original file)

**Sheet: Lists**

| Module | We use it | Severity | Status | Library | Name | Contact | Release | On test server | Live in libraries | Disposition |
|---|---|---|---|---|---|---|---|---|---|---|
| Circulation | Yes | 1 - Critical | Open - New | ALC | Alder Creek District Library | Maria Maldonado | 7.0 | 2024-03-04 | 2024-04-14 | New defect |
| Holds | Yes | 2 - High | Open - With vendor | CBK | Coldbrook Public Library | Frank Hoffman | 7.1 | 2024-10-14 | 2024-11-10 | Known defect |
| Patron Records | Yes | 3 - Medium | Open - Fix failed | MLC | Mill Creek Community Library | Denise Morrison | 7.2 | 2025-05-12 | 2025-06-15 | Not a defect |
| Notices | Yes | 4 - Low | Fixed - Awaiting retest | PLC | Pine Lake Township Library | Ashley Sorensen | 7.3.0 | 2025-11-03 | 2025-12-07 |   |
| Fines &amp; Fees | Yes |   | Closed - Fixed | RIX | Rix Township Library | Ronald Fox | 7.3.1 | 2026-01-19 | 2026-02-08 |   |
| Cataloging | Yes |   | Closed - Duplicate | STL | Stony Lake Public Library | Angela Carroll | 7.3.2 | 2026-03-23 | 2026-04-12 |   |
| Acquisitions | Yes |   | Closed - Not a defect |   |   |   | 7.4.0 | 2026-06-01 | 2026-07-12 (planned) |   |
| Serials | Yes |   |   |   |   |   |   |   |   |   |
| Public Catalog | Yes |   |   |   |   |   |   |   |   |   |
| Self-Check | Yes |   |   |   |   |   |   |   |   |   |
| Offline | Yes |   |   |   |   |   |   |   |   |   |
| Reports | Yes |   |   |   |   |   |   |   |   |   |
| Admin | Yes |   |   |   |   |   |   |   |   |   |
| Course Reserves | No |   |   |   |   |   |   |   |   |   |
| Digital Archive | No |   |   |   |   |   |   |   |   |   |

## Quillback\_case\_list\_2026-06-12.csv

[Open the file](inputs/Quillback_case_list_2026-06-12.csv) · CSV table, 6 KB

| Case | Opened | Module | Title | Status | Last update | Quillback comment |
|---|---|---|---|---|---|---|
| CAR-16199 | 2024-11-22 | Acquisitions | Fund balance counts cancelled orders until the next morning | Open | 2026-05-25 | Design review scheduled. No target release. |
| CAR-16556 | 2025-01-27 | Cataloging | Spine labels drift down the page after label 30 | Open | 2026-05-20 | Carried as a known issue in 7.4. |
| CAR-16645 | 2025-02-12 | Notices | Overdue notices list items already returned in the book drop | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-16834 | 2025-03-19 | Offline | One bad barcode rejects the whole offline upload | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-17359 | 2025-06-25 | Circulation | Renew All skips items when another copy has a hold | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-17463 | 2025-07-14 | Notices | Text pickup notices are cut off at 160 characters | Open | 2026-05-25 | Planned for 7.5 with the new messaging service. |
| CAR-17501 | 2025-07-21 | Notices | Auto-renewal emails go to patrons who opted out | Open | 2026-05-20 | Reopened 5/20/2026 at customer request. Customer reports it returned in 7.3.2. Under investigation. |
| CAR-17558 | 2025-07-31 | Self-Check | Self-check gives no reason when a renewal is refused | Open | 2026-05-25 | Under investigation. |
| CAR-17919 | 2025-10-06 | Reports | Monthly reports set for the 31st do not run in shorter months | Open | 2026-04-27 | Accepted. No target release. |
| CAR-17992 | 2025-10-20 | Public Catalog | Filter counts in the catalog do not change after choosing a library | Open | 2026-04-27 | Low priority. No target release. |
| CAR-18033 | 2025-10-27 | Cataloging | MARC overlay drops every 856 link after the first | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18090 | 2025-11-07 | Cataloging | Outside catalog search times out on ISBNs with hyphens | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18183 | 2025-11-24 | Serials | Combined issues throw off predicted serial dates | Open | 2026-05-28 | Under investigation. |
| CAR-18297 | 2025-12-15 | Holds | Changing the pickup library moves a patron to the end of the hold queue | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18306 | 2025-12-17 | Holds | Full patron name prints on hold slips with masking turned on | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18311 | 2025-12-18 | Public Catalog | Catalog search on names with an apostrophe finds nothing | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18319 | 2025-12-19 | Fines &amp; Fees | Waiver reason is lost when several fines are waived together | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18425 | 2026-01-08 | Cataloging | Bulk item edit stops at 500 items with no warning | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18454 | 2026-01-13 | Patron Records | Birthday job leaves the card expiration blank | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18485 | 2026-01-19 | Public Catalog | Cover images block scrolling in My Account on phones | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18487 | 2026-01-19 | Public Catalog | Keyboard users cannot close the Place Hold box | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18520 | 2026-01-26 | Acquisitions | EDI invoice with a zero-quantity line stops the load | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18523 | 2026-01-26 | Fines &amp; Fees | Processing fee shows as \$4.999 in My Account | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18558 | 2026-02-02 | Holds | Hold on one volume fills with a different volume of the set | Resolved 7.3.2 | 2026-03-20 | Waiting for customer confirmation. |
| CAR-18562 | 2026-02-02 | Circulation | Damage note does not pop up in bulk check-in | Open | 2026-04-21 | Not yet reproduced by Quillback. Case left open. |
| CAR-18635 | 2026-02-16 | Circulation | Item with a note stays In Transit after its home library checks it in | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18676 | 2026-02-23 | Reports | Circulation statistics count catalog renewals twice | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18678 | 2026-02-24 | Fines &amp; Fees | Overdue fine cap ignored on renewed items | Resolved 7.3.2 | 2026-03-20 | Waiting for customer confirmation. |
| CAR-18692 | 2026-02-26 | Holds | Suspended holds start again a day early | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18711 | 2026-03-02 | Fines &amp; Fees | Browser Back button charges an online fine payment twice | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18721 | 2026-03-04 | Patron Records | Merging two patron records turns reading history back on | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-18785 | 2026-03-16 | Holds | Hold suspension dates set on a phone are one day short | Closed - duplicate | 2026-05-11 | Closed as duplicate of CAR-18692. Same date conversion in both screens. |
| CAR-18786 | 2026-03-16 | Holds | Patrons cannot place a hold on a title they have checked out | Closed - as designed | 2026-05-06 | Works as designed. Controlled by setting HOLD\_OWN\_CHECKOUT (default off). Customer (D. Torres) agreed and turned the setting on 5/6. |
| CAR-18952 | 2026-04-16 | Self-Check | Self-check receipts show the wrong due date in the evening | Open | 2026-04-28 | Confirmed. Receipt uses UTC. Planned for 7.4.1. |
| CAR-18994 | 2026-04-23 | Patron Records | Phone number search misses numbers stored with dots | Open | 2026-05-05 | Confirmed. Planned for 7.4.1. |
| CAR-19012 | 2026-04-27 | Self-Check | SIP2 checkout ignores Library Use Only status | Open | 2026-05-06 | Confirmed. Planned for 7.4.1. |
| CAR-19052 | 2026-05-04 | Fines &amp; Fees | Linked card payment posts to primary account | Open | 2026-05-13 | Under investigation. |
| CAR-19095 | 2026-05-12 | Notices | Non-English notice templates display incorrect characters | Open | 2026-05-21 | Confirmed. Character encoding on email body. Planned for 7.4.1. |
| CAR-19137 | 2026-05-20 | Patron Records | Registration confirmation link error with + in email address | Resolved 7.4.0 | 2026-05-28 | Released 5/28/2026. |
| CAR-19186 | 2026-05-29 | Holds | Hold shelf expiration does not skip calendar closures | Open | 2026-06-08 | Confirmed. No target release yet. |

## helpdesk\_carrel\_2026-04-15\_to\_2026-06-12.csv

[Open the file](inputs/helpdesk_carrel_2026-04-15_to_2026-06-12.csv) · CSV table, 12 KB

| Ticket | Opened | Library | Contact | Category | Release | Subject | Description | Help desk note |
|---|---|---|---|---|---|---|---|---|
| HD-26230 | 2026-04-15 | CBK | Frank Hoffman | Software | 7.3.2 | Self check slips a day off | Patron came in upset because his self check slip said 5/6 but his account says 5/5. He checked out about 8:15 last night. Two more like it in the basket, both after 8. | Seen on the test server in March. DW sending to Quillback. |
| HD-26237 | 2026-04-16 | MLC | Denise Morrison | Software | 7.3.2 | Items stuck in transit | Got 4 of our own books back in the tote, checked them all in, and the catalog still says In Transit. If I check in again it clears. All four have a staff note on the item. |   |
| HD-26244 | 2026-04-17 | PLC | Ashley Sorensen | Equipment | 7.3.2 | Label printer printing half labels | Spine label printer is cutting every label in half since we changed the roll. | Wrong roll loaded. Sent the part number. |
| HD-26265 | 2026-04-20 | ALC | Maria Maldonado | Software | 7.3.2 | Names still on hold slips | Just checking in on this one, we still have full names on the slips on the public hold shelf even though masking is on. |   |
| HD-26272 | 2026-04-21 | STL | Angela Carroll | Software | 7.3.2 | Kiosk checked out a reference book | A patron took one of our library-use-only plat books home. She used the self check and it let her. If I try it at the desk it stops me. I got it back but the next one I may not. | LH 4/23: reproduced on 7.3.2. Desk gives 'Library use only', kiosk does not. For now we can switch off self-check for the Reference item type at any library that asks. |
| HD-26279 | 2026-04-22 | RIX | Ronald Fox | Software | 7.3.2 | Can't find patron by phone | Lady swore she signed up online. Typed her phone number with dashes and nothing came up. Found her by name and the number is there but with periods between. |   |
| HD-26286 | 2026-04-23 | CBK | Frank Hoffman | Account | 7.3.2 | New clerk login | Need a login for our new evening clerk, starts Monday. | Login created. |
| HD-26315 | 2026-04-27 | ALC | Maria Maldonado | Software | 7.3.2 | April stats look high | April isn't even over and our renewals are nearly double March. Nobody here believes it. Online renewals look like the culprit. | Told ALC to take the catalog renewals line off once. |
| HD-26322 | 2026-04-28 | PLC | Ashley Sorensen | Setting | 7.3.2 | Kits going out for 3 weeks | Telescope kits are checking out for 21 days and should be 7. | Loan rule for Kit type was never entered for PLC. Fixed 4/28. |
| HD-26329 | 2026-04-29 | MLC | Denise Morrison | Software | 7.3.2 | Paid fine still showing | Mom paid \$4.25 on her daughter's card from her own screen (they're linked). Daughter's card still owes \$4.25 and now mom has a credit of \$4.25. | LH 5/1: reproduced on 7.3.2 with linked cards. Posts right if you open the child's card itself and pay there. MLC's payment moved by hand. |
| HD-26336 | 2026-04-30 | RIX | Ronald Fox | Software | 7.3.2 | Month end report didn't come | My monthly report usually comes on the last day. Nothing today. It did come in March. It's set for the 31st if that matters. |   |
| HD-26343 | 2026-05-01 | CBK | Frank Hoffman | Software | 7.3.2 | Overdue notice for returned books | Three calls this morning from people who got overdue notices for books that were in our drop. We checked them in at 9 and backdated to yesterday like always. |   |
| HD-26365 | 2026-05-04 | STL | Angela Carroll | Equipment | 7.3.2 | Scanner types but nothing happens | The new scanner at the desk puts the number in but I have to hit Enter each time. | Scanner needed the Enter suffix turned on. Sent the setup barcode. |
| HD-26372 | 2026-05-05 | CBK | Frank Hoffman | Software | 7.3.2 | Weird letters in Spanish notices | Our Spanish overdue emails have strange symbols where the accents should be. 'Biblioteca Pública' comes out 'Biblioteca PÃºblica'. Patron sent me a picture. | LH 5/8: reproduced on 7.3.2, all Spanish email templates. Printed notices are fine. Templates retyped without accents look right. |
| HD-26379 | 2026-05-06 | ALC | Maria Maldonado | Software | 7.3.2 | Text cut off | Patron has holds here and at Mill Creek and the text didn't say which library. The title was a mile long. |   |
| HD-26386 | 2026-05-07 | MLC | Denise Morrison | Software | 7.3.2 | Due date on kiosk receipt | Due date on the self check receipt does not match the account. Happened at 8:40 pm Tuesday. |   |
| HD-26393 | 2026-05-08 | PLC | Ashley Sorensen | Software | 7.3.2 | Patron lost her place in line | I changed the pickup for a patron from Alder Creek to us and she went from 3rd to 41st. Can you put her back? | DT put the hold date back by hand. |
| HD-26414 | 2026-05-11 | RIX | Ronald Fox | Network | 7.3.2 | Catalog down | Catalog won't load and neither will anything else. | Internet outage at RIX, back at 11:20. |
| HD-26421 | 2026-05-12 | STL | Angela Carroll | Software | 7.3.2 | In transit won't clear | Same two DVDs show in transit even though I'm holding them. Both have 'case cracked' in the note. |   |
| HD-26428 | 2026-05-13 | PLC | Ashley Sorensen | Software | 7.3.2 | Two records for one book | I have two item records with the same barcode on the same book. I thought that couldn't happen. One of them seems to have a space at the end of the number. Came from the laptop scanner we use in the back room. | LH 5/15: reproduced on 7.3.2. Barcode plus a trailing space saves as a new item. Back room scanner was adding the space; we turned that off. You can delete the extra record once nothing is checked out on it. |
| HD-26436 | 2026-05-14 | ALC | Maria Maldonado | Software | 7.3.2 | Auto renew emails after opt out | Two patrons who asked for no email are getting the auto renewal emails again. I thought this was fixed over the winter? | LH 5/18: you're right, it's back. Was fine on 7.3.1, happens on 7.3.2. |
| HD-26443 | 2026-05-15 | CBK | Frank Hoffman | Software | 7.3.2 | Links disappearing | Overlaid a batch of records and the e-book links are gone on the ones that had a table of contents link too. |   |
| HD-26464 | 2026-05-18 | MLC | Denise Morrison | Software | 7.3.2 | Sign-up link error | Patron registered online and the link in his email gives 'Invalid request'. His address is like firstname+library@ with a plus sign in it. Others signed up fine the same day. | LH 5/19: reproduced on 7.3.2, only with a plus sign. Staff can tick 'Email confirmed' on the patron record and the account works. |
| HD-26471 | 2026-05-19 | RIX | Ronald Fox | Software | 7.3.2 | Patron wants emails stopped | Patron marked No Email in January. He got an auto renewal email on Saturday and Sunday. |   |
| HD-26472 | 2026-05-19 | STL | Angela Carroll | Training | 7.3.2 | Can we sort the hold shelf list by name | Would love to have the hold shelf list sort by patron name rather than date. | Already there: click the Name heading. |
| HD-26478 | 2026-05-20 | ALC | Maria Maldonado | Software | 7.3.2 | Phone search | Phone search isn't finding people who registered online. Works if I only put in the last four. |   |
| HD-26479 | 2026-05-20 | CBK | Frank Hoffman | Patron email | 7.3.2 | Notices going to junk | Patron says all our notices go to his junk mail. | Patron's own mail filter. He has added us as a safe sender. |
| HD-26485 | 2026-05-21 | PLC | Ashley Sorensen | Software | 7.3.2 | Bulk edit didn't finish | Moved 730 picture books to the new Early Reader location for summer. It said complete but about 230 at the end of the list still say Easy. | Told PLC to run the last 230 as a second group. |
| HD-26486 | 2026-05-21 | MLC | Denise Morrison | Software | 7.3.2 | Local history book left on self check | Same thing Stony Lake told me about. One of our library-use-only local history books was checked out on the kiosk last night. |   |
| HD-26492 | 2026-05-22 | STL | Angela Carroll | Software | 7.3.2 | Kiosk won't renew and won't say why | Patron tried to renew at self check, it just says unable to process. There was a hold on the item. |   |
| HD-26521 | 2026-05-26 | ALC | Maria Maldonado | Software | 7.3.2 | Holds expired on Memorial Day | We were closed Saturday through Monday. Nine holds had Monday 5/25 as their last day and they all expired overnight, so the patrons never got their last day. Two of them came in this morning. | LH 5/28: reproduced on 7.3.2. The calendar has 5/25 as closed and the shelf expiration does not look at it. Staff can select the holds on the Hold Shelf list and use Extend before a closing. |
| HD-26522 | 2026-05-26 | RIX | Ronald Fox | Software | 7.3.2 | Magazine dates wrong | Got the May/June issue and now it's expecting July's in June. |   |
| HD-26528 | 2026-05-27 | CBK | Frank Hoffman | Software | 7.3.2 | Holds gone after the holiday | Hold shelf list was short this morning. Looks like everything that was due to be picked up by Monday dropped off, and we were closed Monday. |   |
| HD-26529 | 2026-05-27 | STL | Angela Carroll | Software | 7.3.2 | Spanish pickup emails | The pickup email in Spanish has garbage characters in it, anything with an accent or an ñ. |   |
| HD-26535 | 2026-05-28 | RIX | Ronald Fox | Software | 7.3.2 | Expired holds Monday | Four holds expired on the holiday when we weren't even open. Can they count only open days? |   |
| HD-26536 | 2026-05-28 | PLC | Ashley Sorensen | Request | 7.3.2 | Dark mode | A teen volunteer asks if the catalog could have a dark mode. | Passed to Quillback's suggestion page. |
| HD-26542 | 2026-05-29 | ALC | Maria Maldonado | Software | 7.3.2 | Invalid date on slip | When I check things out to our Display card with no due date, the slip says 'Due: Invalid date'. Not a big deal but patrons see it in the display case. | LH 6/1: reproduced on 7.3.2. Only when the loan has no due date. Choosing 'No slip' at checkout and writing the card by hand avoids it. |
| HD-26563 | 2026-06-01 | MLC | Denise Morrison | Software | 7.3.2 | Can't find O'Connor | Summer reading list has Barbara O'Connor on it and the catalog says no results. |   |
| HD-26564 | 2026-06-01 | PLC | Ashley Sorensen | Software | 7.3.2 | Family fines | Dad paid his son's lost book fee (\$14.99) from his own linked card. Son is still blocked, dad has a credit. | Moved by hand 6/1. |
| HD-26570 | 2026-06-02 | CBK | Frank Hoffman | Training | 7.3.2 | Can't override a block | I used to be able to override a fine block and the button is grey now. | Was signed in with the volunteer login. |
| HD-26571 | 2026-06-02 | RIX | Ronald Fox | Software | 7.3.2 | Offline file would not load | Power was out Saturday so we used offline. 63 checkouts and it won't take the file, just says rejected. | One bad barcode on line 41. DT took it out and loaded the other 62. |
| HD-26578 | 2026-06-03 | STL | Angela Carroll | Setting | 7.3.2 | Summer hours | Please change our closing time to 6 on Fridays for the summer. | Calendar updated. |
| HD-26585 | 2026-06-04 | PLC | Ashley Sorensen | Software | 7.3.2 | Summer reading numbers short | The checkouts by age group report comes to 1,288 for the week and the daily report says 1,346. Is it dropping somebody? We have a lot of school cards with no birthday on them. | LH 6/8: reproduced on 7.3.2. Cards with no birth date are left out of the total and nothing says so. The difference is the no-birthday count; Patron List filtered on blank birth date shows who they are. |
| HD-26586 | 2026-06-04 | MLC | Denise Morrison | Software | 7.3.2 | Names on slips again | Still seeing full names on the hold slips. A patron complained this time. |   |
| HD-26592 | 2026-06-05 | ALC | Maria Maldonado | Account | 7.3.2 | Password reset | Locked myself out again, sorry! | Reset. |
| HD-26613 | 2026-06-08 | CBK | Frank Hoffman | Software | 7.3.2 | Pickup text missing library | Text message for a hold stops in the middle of the title and never gives our name. |   |
| HD-26614 | 2026-06-08 | STL | Angela Carroll | Software | 7.3.2 | Late night receipts | We stay open till 9 on Thursdays now and all the self check slips after 8 have the wrong date on them. |   |
| HD-26620 | 2026-06-09 | RIX | Ronald Fox | Equipment | 7.3.2 | Catalog slow | Catalog slow on public computers all morning. | Windows updates running on all six PCs at once. |
| HD-26627 | 2026-06-10 | ALC | Maria Maldonado | Software | 7.3.2 | May circulation | May monthly summary is doing the renewal thing again. I took the line off once like you said and it matches the paper tally. |   |
| HD-26634 | 2026-06-11 | MLC | Denise Morrison | Software | 7.3.2 | Online card sign-up | Another one with the 'Invalid request' page from the confirmation email. Plus sign in the address again. |   |
| HD-26641 | 2026-06-12 | PLC | Ashley Sorensen | Equipment | 7.3.2 | Receipt printer blank | Desk 2 receipts are coming out blank. | Paper was in upside down. |
