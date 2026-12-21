# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carrel\_Known\_Defects.xlsx

[Open the file](output/Carrel_Known_Defects.xlsx) · Excel workbook, 47 KB

**Sheet: Read me**

| Carrel known defects |   |
|---|---|
| Thornapple Library Cooperative, Grand Rapids, Michigan |   |
| Current through: release 7.4.0. Last updated June 15, 2026 (DW). |   |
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
| KD-012 | Fund balance counts cancelled orders until the next morning | Acquisitions | 3 - Medium | Open - With vendor | 7.1 | 7.4.0 |   | CAR-16199 | After an order is cancelled, the fund screen still subtracts it from the balance. The figure corrects itself after the overnight job. | Check balances first thing in the morning, or subtract the cancelled order by hand. | 2 | Library | 2024-11-19 |   | Quillback 5/25/26: design review scheduled, no target release. |
| KD-013 | No transit slip when a returned item fills a hold at another library | Circulation | 2 - High | Open - New | 7.1 | 7.4.0 |   | CAR-16293 | Check-in shows the transit message but the slip does not print, so items sit at the desk unrouted. | Reprint the slip from the item record (Actions &gt; Reprint slip). | 4 | Library | 2024-12-05 |   | Came back in 7.4.0 (retest 6/3/26). Was fixed in 7.2 and closed 5/13/25. Libraries will not see it until the upgrade. CAR-16293 is the old case; nothing is open at Quillback yet. |
| KD-014 | Serial claim letters go out twice | Serials | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16352 | Second copy sent the following night. | Turn off auto claims; send by hand. | 1 | Library | 2024-12-17 | 2025-05-14 |   |
| KD-015 | Series search trips on a leading 'The' | Public Catalog | 4 - Low | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16481 | 'The Boxcar Children' finds fewer results than 'Boxcar Children'. | Leave off 'The'. | 1 | Library | 2025-01-09 | 2025-05-14 |   |
| KD-016 | Spine labels drift down the page after label 30 | Cataloging | 4 - Low | Open - With vendor | 7.1 | 7.4.0 |   | CAR-16556 | On the 6-across label sheet, labels after the 30th print about 1/8 inch lower each row. | Print 30 labels or fewer at a time. | 2 | Library | 2025-01-22 |   | On Quillback's known issues list for 7.4.0. No fix date given. |
| KD-017 | Deleting withdrawn items in bulk leaves their holds behind | Cataloging | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16594 | Holds stay on a title with no copies and never fill. | Clear holds before deleting. | 2 | Library | 2025-01-28 | 2025-05-15 |   |
| KD-018 | Overdue notices list items already returned in the book drop | Notices | 2 - High | Closed - Fixed | 7.1 | 7.3.2 | 7.4.0 | CAR-16645 | Items checked in with a backdated return date still go out on that morning's overdue notice. | Finish the book drop check-in before 6:00 am, when notices go out. Otherwise apologize and show the patron the return date on the account. | 5 | Library | 2025-02-11 | 2026-06-04 |   |
| KD-019 | Address changed in the catalog never reaches staff | Patron Records | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16721 | Change shows to the patron but the staff record keeps the old address. | Staff retype it at next visit. | 2 | Library | 2025-02-20 | 2025-05-15 |   |
| KD-020 | Staff-placed holds default to the first library in the list | Holds | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16785 | Pickup should default to the library where staff are signed in. | Check the pickup library before saving. | 3 | Library | 2025-03-04 | 2025-05-16 |   |
| KD-021 | Hold pickup texts are sent twice | Notices | 3 - Medium | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16820 | Any patron with both home and mobile numbers gets two texts. | Delete the home number from the text field. | 2 | Library | 2025-03-11 | 2025-05-16 |   |
| KD-022 | One bad barcode rejects the whole offline upload | Offline | 2 - High | Fixed - Awaiting retest | 7.1 | 7.3.2 | 7.4.0 | CAR-16834 | If any line in an offline file has an unreadable barcode, none of the file loads and there is no list of which line failed. | Send the file to the help desk. We remove the bad line and load the rest. | 4 | Library | 2025-03-18 |   | Quillback lists the fix in 7.4.0. Not tested: their 7.4 offline client is not out yet. The 7.3 offline client stays in use after the upgrade, so keep using the workaround. |
| KD-023 | Double text messages for patrons with two phones | Notices | 3 - Medium | Closed - Duplicate | 7.1 | 7.1 |   |   | Two texts for the same hold. | See KD-021. | 0 | Co-op testing | 2025-03-25 | 2025-04-08 | Same cause as KD-021. Merged 4/8/25. |
| KD-024 | Catalog renewals go past the renewal limit | Circulation | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-16975 | Patrons can renew from the catalog without limit. | None. | 2 | Library | 2025-04-10 | 2025-05-19 |   |
| KD-025 | Accents lost in MARC export | Cataloging | 2 - High | Closed - Fixed | 7.1 | 7.1 | 7.2 | CAR-17055 | Export writes ? for accented letters. Affects records sent to the state catalog. | Help desk runs the export from the server. | 0 | Co-op testing | 2025-04-24 | 2025-05-19 |   |
| KD-026 | Catalog login fails when the PIN starts with zero | Public Catalog | 1 - Critical | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17353 | PIN 0412 is read as 412 and refused. About 1 patron in 10 locked out. | Reset the PIN to one that does not start with zero. | 4 | Library | 2025-06-17 | 2025-11-04 |   |
| KD-027 | Renew All skips items when another copy has a hold | Circulation | 3 - Medium | Closed - Fixed | 7.2 | 7.3.2 | 7.4.0 | CAR-17359 | Renew All refuses any title with a hold in the system, even when a free copy can fill the hold. | Renew the skipped items one at a time. | 3 | Library | 2025-06-24 | 2026-06-03 |   |
| KD-028 | Text pickup notices are cut off at 160 characters | Notices | 3 - Medium | Open - With vendor | 7.2 | 7.4.0 |   | CAR-17463 | Long titles push the library name off the end of the text message, so patrons with holds at two libraries cannot tell where to go. | Put the library name first in the text template. | 5 | Library | 2025-07-08 |   | Quillback plans to fix it in 7.5, with a new messaging service. |
| KD-029 | Auto-renewal emails go to patrons who opted out | Notices | 2 - High | Open - With vendor | 7.2 | 7.4.0 |   | CAR-17501 | The auto-renewal notice job ignores the 'No email' choice on the patron record. | Remove the email address from the record and add a note. | 5 | Library | 2025-07-15 |   | Came back in 7.3.2 and still happens in 7.4.0. Was fixed in 7.3.1 and closed 1/21/26. Quillback reopened the case 5/20/26 and is investigating. |
| KD-030 | Self-check leaves the last patron signed in | Self-Check | 1 - Critical | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17524 | If a patron walks away, the next patron's items go on the first patron's card for up to 2 minutes. | Post 'Press Finish' sign; fix the accounts at the desk. | 3 | Library | 2025-07-22 | 2025-11-04 |   |
| KD-031 | Self-check gives no reason when a renewal is refused | Self-Check | 3 - Medium | Open - With vendor | 7.2 | 7.4.0 |   | CAR-17558 | The kiosk shows 'Unable to process' for every refused renewal. The reason (hold, limit, fines) never reaches the screen. | Look the item up at the desk; the reason shows there. | 3 | Library | 2025-07-29 |   | Quillback 5/25/26: under investigation. |
| KD-032 | Claims Returned items keep adding fines | Fines &amp; Fees | 2 - High | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17652 | Fines should stop on the claim date. | Waive at the desk. | 2 | Library | 2025-08-12 | 2025-11-05 |   |
| KD-033 | Order cannot be reopened after a partial receipt | Acquisitions | 3 - Medium | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17728 | Reopen is greyed out once any copy is received. | Create a second order for the balance. | 1 | Library | 2025-08-26 | 2025-11-05 |   |
| KD-034 | Patron search slow on common last names | Patron Records | 3 - Medium | Closed - Not a defect | 7.2 | 7.2 |   |   | Smith, Johnson, VanDyke take 20 seconds or more. | n/a | 3 | Library | 2025-09-09 | 2025-09-23 | Search index had not been rebuilt since the 7.2 upgrade. DT rebuilt it 9/21/25; now under 2 seconds. |
| KD-035 | Scheduled reports arrive with no attachment | Reports | 3 - Medium | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17840 | Email arrives but the file is missing when the report has over 5,000 rows. | Run the report by hand. | 2 | Library | 2025-09-16 | 2025-11-06 |   |
| KD-036 | Monthly reports set for the 31st do not run in shorter months | Reports | 3 - Medium | Open - With vendor | 7.2 | 7.4.0 |   | CAR-17919 | A report scheduled for day 31 is skipped in 30-day months and in February. No error is sent. | Schedule month-end reports for the 1st of the next month. | 2 | Library | 2025-10-02 |   | Quillback 4/27/26: accepted, no target release. |
| KD-037 | View-only staff can edit the closed days calendar | Admin | 3 - Medium | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-17936 | Permission is not checked on the calendar page. | Limit who has the Admin menu. | 0 | Co-op testing | 2025-10-07 | 2025-11-06 |   |
| KD-038 | Filter counts in the catalog do not change after choosing a library | Public Catalog | 4 - Low | Open - With vendor | 7.2 | 7.4.0 |   | CAR-17992 | After limiting to one library, the numbers beside Format and Audience still show system totals. | None needed; the result list itself is right. | 0 | Co-op testing | 2025-10-14 |   | Quillback 4/27/26: low priority, no target release. |
| KD-039 | MARC overlay drops every 856 link after the first | Cataloging | 2 - High | Closed - Fixed | 7.2 | 7.3.2 | 7.4.0 | CAR-18033 | Overlaying a record that has several 856 fields keeps only the first. E-book and table of contents links are lost. | Copy the extra 856 fields before overlaying and paste them back in. | 3 | Library | 2025-10-21 | 2026-06-08 |   |
| KD-040 | Catalog copy count includes withdrawn items | Public Catalog | 4 - Low | Closed - Fixed | 7.2 | 7.2 | 7.3.0 | CAR-18042 | Count reads 3 copies when 1 is withdrawn. | None needed. | 1 | Library | 2025-10-28 | 2025-11-07 |   |
| KD-041 | Outside catalog search times out on ISBNs with hyphens | Cataloging | 4 - Low | Closed - Fixed | 7.2 | 7.3.2 | 7.4.0 | CAR-18090 | Z39.50 searches on a 13-digit ISBN typed with hyphens run for 60 seconds and fail. | Type the ISBN without hyphens. | 1 | Co-op testing | 2025-11-04 | 2026-06-08 |   |
| KD-042 | Combined issues throw off predicted serial dates | Serials | 3 - Medium | Open - With vendor | 7.2 | 7.4.0 |   | CAR-18183 | After a combined issue (Jan/Feb) is received, every later expected date is a month early. | Open the pattern and reset the next expected date after each combined issue. | 3 | Library | 2025-11-18 |   | Quillback 5/28/26: under investigation. |
| KD-043 | Changing the pickup library moves a patron to the end of the hold queue | Holds | 2 - High | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18297 | Editing the pickup library resets the hold date to today, so the patron loses their place. | Do not edit the pickup library. Let the hold fill, then transfer the item. | 5 | Library | 2025-12-09 | 2026-06-05 |   |
| KD-044 | Checkout notes pop up twice | Circulation | 4 - Low | Closed - Fixed | 7.3.0 | 7.3.0 | 7.3.1 | CAR-18296 | Staff have to dismiss the same note two times. | Press Enter twice. | 2 | Library | 2025-12-10 | 2026-01-22 |   |
| KD-045 | Full patron name prints on transit slips with masking turned on | Holds | 2 - High | Open - Fix failed | 7.3.0 | 7.4.0 |   | CAR-18306 | With 'Mask patron name on slips' on, the transit slip for a hold still prints the patron's full first and last name. Hold shelf slips are masked in 7.4.0. Until the upgrade, they show the full name too. | Fold the slip so the name faces in, or black out the name. | 5 | Library | 2025-12-11 |   | Quillback lists this as fixed in 7.4.0. Retest 6/5/26: hold shelf slip fixed, transit slip not. Title was "Full patron name prints on hold slips with masking turned on." |
| KD-046 | Renewed due date counts from the old due date | Circulation | 2 - High | Closed - Fixed | 7.3.0 | 7.3.0 | 7.3.1 | CAR-18298 | Should count from today. Patrons who renew early lose days. | Set the due date by hand. | 3 | Library | 2025-12-12 | 2026-01-22 |   |
| KD-047 | Catalog search on names with an apostrophe finds nothing | Public Catalog | 3 - Medium | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18311 | Searching O'Brien or O'Connor returns no results. OBrien works. | Leave out the apostrophe. | 4 | Library | 2025-12-16 | 2026-06-03 |   |
| KD-048 | Waiver reason is lost when several fines are waived together | Fines &amp; Fees | 3 - Medium | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18319 | Waiving two or more fines in one step saves the amount but leaves the reason blank on all but the first. | Waive fines one at a time. | 1 | Library | 2025-12-18 | 2026-06-04 |   |
| KD-049 | Bulk item edit stops at 1,000 items with no warning | Cataloging | 2 - High | Open - Fix failed | 7.3.0 | 7.4.0 |   | CAR-18425 | A bulk edit on more than 1,000 items changes the first 1,000 and says 'Complete'. The rest are untouched and nothing warns you. Until the 7.4.0 upgrade, the limit is 500. | Split the list into groups of 500 or fewer and spot-check the last item. After the 7.4.0 upgrade, groups of up to 1,000 are fine. | 3 | Library | 2026-01-06 |   | Quillback lists this as fixed in 7.4.0. Retest 6/8/26: limit raised from 500 to 1,000, still no warning. Title was "Bulk item edit stops at 500 items with no warning." |
| KD-050 | Place Hold button missing on phones for magazines | Public Catalog | 3 - Medium | Closed - Fixed | 7.3.0 | 7.3.0 | 7.3.1 | CAR-18450 | Button shows on a computer but not on a phone. | Use the desktop view. | 1 | Library | 2026-01-07 | 2026-01-26 |   |
| KD-051 | Birthday job leaves the card expiration blank | Patron Records | 2 - High | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18454 | When the nightly job moves an 18-year-old from Juvenile to Adult, the expiration date is wiped. The card then never expires. | Run the 'Cards with no expiration' list weekly and enter the date by hand. | 2 | Library | 2026-01-08 | 2026-06-04 |   |
| KD-052 | Cover images block scrolling in My Account on phones | Public Catalog | 4 - Low | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18485 | On a phone, dragging a finger over a cover in the checkout list does not scroll the page. | Scroll from the edge of the screen. | 1 | Library | 2026-01-13 | 2026-06-03 |   |
| KD-053 | Keyboard users cannot close the Place Hold box | Public Catalog | 3 - Medium | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18487 | Esc does nothing and Tab moves behind the box, so keyboard and screen reader users get stuck. | Refresh the page. Staff can place the hold by phone. | 1 | Co-op testing | 2026-01-15 | 2026-06-09 |   |
| KD-054 | EDI invoice with a zero-quantity line stops the load | Acquisitions | 3 - Medium | Fixed - Awaiting retest | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18520 | If the book jobber sends a line with quantity 0 (cancelled title), the invoice load stops at that line. | Send the invoice file to the help desk. We take out the zero line and reload. | 1 | Library | 2026-01-20 |   | Quillback lists the fix in 7.4.0. Not tested: the jobber's EDI test account is down until July. Keep using the workaround until it has been retested. |
| KD-055 | Processing fee shows as \$4.999 in My Account | Fines &amp; Fees | 4 - Low | Closed - Fixed | 7.3.0 | 7.3.2 | 7.4.0 | CAR-18523 | The \$5.00 lost item processing fee shows three decimals in the catalog. Staff screens and receipts are right. | Tell the patron the fee is \$5.00. | 1 | Library | 2026-01-22 | 2026-06-04 |   |
| KD-056 | Damage note does not pop up in bulk check-in | Circulation | 3 - Medium | Open - With vendor | 7.3.0 | 7.3.2 |   | CAR-18562 | Items with a damage or missing-piece note give no alert when checked in through bulk mode. | Use regular check-in for kits, audiobooks and anything with pieces. | 2 | Library | 2026-01-27 |   | Passed on 7.4.0 on 6/3/26 (4 items, all gave the alert), but Quillback has not claimed a fix and has not been able to reproduce it. Left open. Check again next release. |
| KD-057 | Hold on one volume fills with a different volume of the set | Holds | 2 - High | Closed - Fixed | 7.3.0 | 7.3.1 | 7.3.2 | CAR-18558 | An item-level hold on volume 3 of a set can be filled by any volume checked in first. | Check the volume number on the slip before shelving; re-place the hold if it is wrong. | 2 | Library | 2026-01-29 | 2026-06-05 | Fix listed in 7.3.2 notes. No multi-volume set on the test server in March. Passed on 7.4.0 on 6/5/26. Quillback is waiting for us to confirm. |
| KD-058 | Item with a note stays In Transit after its home library checks it in | Circulation | 2 - High | Closed - Fixed | 7.3.1 | 7.3.2 | 7.4.0 | CAR-18635 | If the item record has any staff note, check-in at the owning library does not clear In Transit. The catalog shows it unavailable. | Check the item in a second time. | 6 | Library | 2026-02-12 | 2026-06-03 |   |
| KD-059 | Circulation statistics count catalog renewals twice | Reports | 2 - High | Open - Fix failed | 7.3.1 | 7.4.0 |   | CAR-18676 | Renewals made by patrons in the catalog are counted twice in the monthly circulation summary. Affects figures used for the annual report. The daily report is right in 7.4.0. Until the upgrade, it counts them twice too. | On the monthly summary, subtract the 'Renewals - catalog' line once from the total. Do the same on the daily report until the 7.4.0 upgrade, then stop. | 5 | Library | 2026-02-17 |   | Quillback lists this as fixed in 7.4.0. Retest 6/10/26: daily report fixed, monthly summary not. |

… (22 more rows in the original file)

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

… (146 more rows in the original file)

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

… (153 more rows in the original file)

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
