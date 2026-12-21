# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## release\_recommendation\_4.8.0.docx

[Open the file](output/release_recommendation_4.8.0.docx) · Word document, 38 KB

#### Booking pages 4.8.0: release recommendation

**To:** Release board; Andre Patel, Product Owner, Donor Digital **From:** Gabriel Ross, Senior Web Designer **Date:** May 19, 2026  
**For decision:** Wednesday, May 20, 4:00 PM, Room 3B **Full results:** test_run_R-2026-05.xlsx

##### Recommendation

**Do not release 4.8.0 as built. Release it on Thursday, May 21, with the settings below, if every item under “Before the release” is done.** No other setting of the four switches should go out. That includes the fallback agreed on May 6, with only double red cells off.

| **Feature (switch)**                       | **Set to** | **Why**                                                                                                   |
|--------------------------------------------|------------|-----------------------------------------------------------------------------------------------------------|
| Double red cells online (doubleRed)        | **Off**    | A donor who corrects their last donation to double red cells can be booked weeks inside the 112-day wait. |
| “Book again” email links (quickRebook)     | **Off**    | With double red cells off, these links let a double red cell donor book after 56 days instead of 112.     |
| Compact summary on phones (compactSummary) | **On**     | With it off, phones show no Confirm button. Phones made 71% of April bookings.                            |
| Add to calendar (calendarFile)             | **Off**    | The calendar entry is four hours too early.                                                               |

Donors still get the new look, booking at 16 and the Back button fix. Double red cell donors call the donor line, as they do now.

##### Before the release

| **Who**          | **What**                                                                                                                                                                                                                                                                                   | **By**              |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Gabriel Ross     | Book the Device Lab for 23 checks. Wednesday morning is its only open time before the release.                                                                                                                                                                                             | Tue May 19, 5:00 PM |
| Stephen Matthews | Put the settings above on the test site, and set chosen times to be held for 15 minutes (it is now 5). Publish the same settings with the release.                                                                                                                                         | Wed May 20, 8:00 AM |
| Arthur James     | Run the checks at these settings on a real iPhone, an Android phone and the screen reader. We have no valid iPhone result for this build, and iPhones made 47% of April bookings.                                                                                                          | Wed May 20, noon    |
| Wanda Wallace    | Correct the schedule, **which the live site also uses**: Short Pump is closed May 25; the Mount Olivet drive on May 23 is cancelled; Oak Hollow on June 26 is 1 to 6 PM; Ashland on June 26 is whole blood only. Call any donors already booked. Confirm the Church Hill drive on June 20. | Wed May 20, noon    |
| Stephen Matthews | Give a fix date for the six faults below. The earliest new build is June 2.                                                                                                                                                                                                                | Wed May 20, 4:00 PM |
| Andre Patel      | Accept the six faults in writing. Hold the “Book again” emails, and leave the three features that are off out of any announcement. Ask front desks to make the two checks in items 5 and 6.                                                                                                | Wed May 20, 4:00 PM |
| Gabriel Ross     | Recheck the final settings and schedule, and confirm go or no-go to Christine Carter.                                                                                                                                                                                                      | Thu May 21, 5:00 PM |

##### What Andre is asked to accept until the next build

1.  **Red buttons and notices** are slightly too light for the accessibility standard (4.46 to 1; the standard is 4.5). Donors can call instead.

2.  **Android phones** cannot enlarge the page by pinching. Donors can turn on forced zoom in Chrome, or call.

3.  **Screen readers** do not announce how many times are open, or that a date is too soon. Donors can move down the page to hear it.

4.  **On very narrow screens,** the bottom bar can hide the button a keyboard user has reached. Scrolling shows it.

5.  **A corrected last donation can be lost.** If the donor then returns to the first page, the old date comes back and they could book too early. Front desk asks for the last donation date.

6.  **The parent form step can be skipped** by a donor who is about to turn 17 and uses the Back button. Front desk asks for form MA-16.

I rated items 5 and 6 Severity 2 because each needs an unusual series of steps. If the board rates either one Severity 1, the most serious level, no setting meets our rules and 4.8.0 cannot go on May 21.

##### If Wednesday’s checks do not pass

**Do not release on May 21.** The main risk is the iPhone: an earlier build hid part of the Confirm button, and the fix is unproven. If the lab only runs out of time, it can finish on Friday, May 22, for the May 28 release window. If the button fails again, no switch setting avoids it, and the board must decide before May 28 whether to make an exception or bring a new build forward. The current site cannot take bookings after May 31.

## test\_run\_R-2026-05.xlsx

[Open the file](output/test_run_R-2026-05.xlsx) · Excel workbook, 732 KB

**Sheet: Run sheet**

| Booking pages: post-release-candidate test run |   |   |
|---|---|---|
| Run | R-2026-05 |   |
| Product | Online booking pages, book.odbloodservices.org |   |
| Candidate | 4.8.0-rc.3+41fa7c2, built 2026-05-14 |   |
| In production | 4.7.2, released 2026-02-19 |   |
| Run opened | 2026-05-18 |   |
| Results due | 2026-05-19, close of business |   |
| Release board | 2026-05-20, 4:00 PM, Room 3B |   |
| Release window | 2026-05-21, 9:00 PM to 11:00 PM |   |
| Desk runs by | Gabriel Ross |   |
| Lab runs by | Arthur James, Device Lab |   |
| Environments |   |   |
| Name | What it is | Settings |
| Desk | Current desktop Chrome, run by the tester | Open build/index.html. Staging clock ?asOf=2026-05-18. Device time zone US Eastern, as our donors have. Widths 1280, 768, 390 and 320 px. |
| iPhone | iPhone 15, iOS 26.4, Safari | Device Lab. 47% of bookings in April. |
| Android | Pixel 9, Android 16, Chrome | Device Lab. 24% of bookings in April. |
| NVDA | Windows 11, Firefox with NVDA 2026.1 | Device Lab. |
| Severity |   |   |
| Level | Meaning |   |
| 1 | A donor can be booked inside the MA-114 interval or under the minimum age; or donor information is exposed; or a donor on a listed environment or width cannot complete a booking. |   |
| 2 | A donor is given a wrong date, time, place or instruction, or is refused a date they are entitled to; or a WCAG 2.2 A or AA failure that was not in 4.7.2. |   |
| 3 | Anything else. Includes failures already on the Known issues sheet. |   |
| Exit rules |   |   |
| Rule | Text |   |
| E1 | No Severity 1 defect is open in the build and switch setting to be released. |   |
| E2 | Each open Severity 2 defect has a workaround and a fix date, and the product owner has accepted it in writing. |   |
| E3 | Every Priority 1 case that applies has passed on the build and switch setting to be released, in every environment listed for the case. Results from an earlier build or a different switch setting do not count. |   |
| E4 | S cases apply to each switch that will be released off. Cases for a feature that is switched off do not apply. |   |
| E5 | Settings file and schedule feed changes may be made up to 5:00 PM on release day. Re-run the cases they touch. |   |
| Notes on this run |   |   |
|   | Desk runs: Chrome 158, driven by a script, US Eastern time zone, staging clock 2026-05-18. The build folder was not changed. Trial rows were run on copies and say so. |   |
|   | Lab results: rc.2 results and the desktop Chrome iPhone profile are not counted. Two lab results were changed after review: A-05 Android (Fail to Pass) and A-06 NVDA (Pass to Fail). Reasons are in the run record. |   |
|   | Recommended setting: doubleRed 0, quickRebook 0, compactSummary 1, calendarFile 0, with holdMinutes 15. |   |
|   | B-12 compares the May 17 feed with the May 15 calendar export, the latest in the folder. |   |
|   | Known issues to verify: KI-31 is fixed at the Desk and on Android; iPhone still to confirm. KI-33 is fixed only in part (R05-17). |   |

**Sheet: Cases**

| Case | Area | Priority | What is tested | Test data | Expected result | Environments | Ticket or standard |
|---|---|---|---|---|---|---|---|
| B-01 | Booking | 1 | First donation, whole blood, donor center, start to finish | Born 1985-04-02. First donation. West Broad Donor Center, 2026-05-28. | Confirmation page shows a reference and the same donation, place, date and time as Review. | Desk, iPhone, Android, NVDA |   |
| B-02 | Booking | 1 | Whole blood at a mobile drive, start to finish | Born 1985-04-02. First donation. Any drive in June. | Only the drive's own date is offered, inside its hours. Confirmation matches. | Desk, iPhone, Android |   |
| B-03 | Booking | 2 | City list narrows the places | Each city in the list. | Only places in that city show. 'All' brings back the full list. | Desk, Android |   |
| B-04 | Booking | 1 | Interval after the last donation is enforced when a date is chosen | Last donation: whole blood 2026-04-07; platelets 2026-05-14; double red cells 2026-02-17. Each against every type the donor can choose. Day before, day of and day after the first allowed date. | First allowed date shown matches MA-114. Day before refused. Day of and day after offer times. | Desk | ODB-1158 |
| B-05 | Booking | 1 | Last donation corrected on the Review page | Whole blood, last gave whole blood 2026-03-20, time chosen on 2026-05-28. Correct the last donation on Review, date and type. | The booking is checked again under MA-114. A date inside the interval cannot be confirmed. | Desk, iPhone | ODB-1158 |
| B-06 | Booking | 1 | Donation type changed from the Review page | Whole blood to platelets. | Donor goes back to About you. The time chosen earlier is dropped and must be chosen again. | Desk |   |
| B-07 | Booking | 1 | Browser Back and Forward between steps | Back from Review to Place and forward again. | Chosen place is kept. No step opens with missing information. | Desk, iPhone, Android | ODB-1197 |
| B-08 | Booking | 2 | Chosen time is held | Choose a time and wait. | Page says the time is held for 15 minutes. After 15 minutes the donor is told and asked to choose again. | Desk |   |
| B-09 | Booking | 1 | Confirm pressed twice | Two quick presses. | One booking, one reference. | Desk, iPhone, Android |   |
| B-10 | Booking | 2 | Calendar file | Book 2026-05-28. Open the file in a calendar set to US Eastern. | Entry shows the date, start time and place on the confirmation page. | Desk, iPhone | ODB-1169 |
| B-11 | Booking | 2 | Closed days | Every closure in the current drive calendar. | Closed centers offer no times on the closed date. | Desk |   |
| B-12 | Booking | 2 | Mobile drives match the drive calendar | Every drive in the current drive calendar. | All CONFIRMED drives show with the right place, date, hours and donation types. TENTATIVE and CANCELLED drives do not show. | Desk |   |
| B-13 | Booking | 1 | Minimum age, whole blood | Born 2009-08-20 (age 16). First donation. | Refused: 'You must be at least 17 on the day you give.' | Desk |   |
| B-14 | Booking | 2 | Minimum age, platelets, counted on the day of donation | Born 2009-06-10. 2026-06-09 and 2026-06-10. | June 9 refused. June 10 offers times. | Desk |   |
| B-15 | Booking | 1 | Book again link | Each staging test donor in data.js. | Link opens at Choose a time with the donor's details filled in. Dates inside the MA-114 interval are refused. | Desk, iPhone | ODB-1160 |
| B-16 | Booking | 2 | Book again link that has expired | ?again=TK-XX-0000 | Donor is told and can start a new booking. | Desk | ODB-1160 |
| B-17 | Booking | 2 | Phone number formats | 804-555-0142; (804) 555-0142; 804.555.0142; 804 555 0142; 1 804 555 0142; +1 804 555 0142; 555-0142 | All accepted except 555-0142. | Desk | ODB-1165 |
| B-18 | Booking | 2 | Required fields on Your details | Leave each blank in turn. | Message next to the field. Donor cannot go on. | Desk, NVDA |   |
| S-01 | Switch off | 1 | doubleRed off | New donor; donor who last gave double red cells. | Double red cells cannot be chosen. A donor who last gave double red cells is asked to call the donor line. | Desk, iPhone, Android | ODB-1158 |
| S-02 | Switch off | 1 | quickRebook off | Any Book again link. | Link opens a new, empty booking with a message. | Desk, iPhone | ODB-1160 |
| S-03 | Switch off | 1 | compactSummary off | Any booking, each width on the Run sheet. | The older side summary shows. Donor can review and confirm. | Desk, iPhone, Android | ODB-1163 |
| S-04 | Switch off | 1 | calendarFile off | Any booking. | No calendar button. Rest of the confirmation page unchanged. | Desk | ODB-1169 |
| L-01 | Layout | 1 | Widths | 1280, 768, 390 and 320 px. Every step. | No sideways scrolling. Nothing cut off or overlapping. | Desk, iPhone, Android |   |
| L-02 | Layout | 1 | Compact summary on phones | Review page, phone upright, page at top and scrolled. | Confirm booking is fully visible and can be pressed. It is clear of the browser's own toolbar. | Desk, iPhone, Android | ODB-1163 |
| L-03 | Layout | 2 | Phone on its side | Every step. | Every control can be reached. | iPhone, Android |   |
| A-01 | Accessibility | 1 | Keyboard only, start to finish | B-01 data. | Booking can be made. Focus order follows the page. No trap. | Desk | WCAG 2.1.1, 2.1.2, 2.4.3 |
| A-02 | Accessibility | 1 | Screen reader, start to finish | B-01 data. VoiceOver on iPhone, NVDA on Windows. | Every control has a name and role. Booking can be made. | iPhone, NVDA | WCAG 1.3.1, 4.1.2 |
| A-03 | Accessibility | 2 | Text contrast | All text, every step. | Meets WCAG 2.2 AA. | Desk | WCAG 1.4.3. ODB-1190 |
| A-04 | Accessibility | 2 | Zoom | Browser zoom 200% and 400%. Pinch zoom on phones. | Text can be enlarged to 200% with nothing lost. | Desk, iPhone, Android | WCAG 1.4.4, 1.4.10 |
| A-05 | Accessibility | 2 | Target size | All controls at 390 px. | Meets WCAG 2.2 AA. | Desk, Android | WCAG 2.5.8 |
| A-06 | Accessibility | 2 | Status messages | Choose a date; change the date; choose a date that is too soon. | The number of times available, or the reason there are none, is announced. | NVDA | WCAG 4.1.3 |
| A-07 | Accessibility | 2 | Focus | Tab through every step at 1280 and 320 px. | Focus can be seen and is not hidden. | Desk | WCAG 2.4.7, 2.4.11 |
| A-08 | Accessibility | 2 | Errors | Submit About you empty. | Errors are in text and focus moves to the first one. | Desk, NVDA | WCAG 3.3.1 |
| C-01 | Content | 2 | Page title, description and version |   | Title and description present. Version in the footer is the candidate's. | Desk |   |
| C-02 | Content | 2 | Text message wording |   | Matches the wording in ODB-1180 exactly. | Desk | ODB-1180 |

**Sheet: Run record**

| Case | Priority | Environment | Switch setting | Build tested | Result | What was seen | Evidence | Defect |
|---|---|---|---|---|---|---|---|---|
| B-01 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Whole blood, West Broad, Thu May 28, 7:30 AM. Confirmation gave one reference and the same donation, place, date and time as Review. | Reference OD260518-9948 |   |
| B-01 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed, but on rc.2, the build before this one. LS-2617 was rc.3 in desktop Chrome with an iPhone profile, not Safari on an iPhone. Phones are back Tuesday night. | LS-2611 (rc.2) and LS-2617 (Chrome profile), not counted |   |
| B-01 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| B-01 | 1 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. A booking was completed and the reference was read out. The log does not record the place, date and time being read on the confirmation page. The technician should listen for those in the May 20 re-run. | LS-2615, May 15. Device Lab results and speech log, 14:06 to 14:33 |   |
| B-02 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Ginter Park, Mon June 8. Only June 8 offered. Drive hours 1:00 to 6:00 PM; times offered 1:15 to 5:15 PM. Confirmation matched Review. | Reference OD260518-1979 |   |
| B-02 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed, but on rc.2, the build before this one. Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| B-02 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| B-03 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | 16 cities, 54 places. Each city showed only its own places and 'All' brought back all 54. Separately, the last city chosen is kept after the donation type is changed, as in closed issue KI-22. | Midlothian chosen for platelets, then changed to whole blood: list opens with 5 of 54 places | R05-18 |
| B-03 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| B-04 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | Whole blood 4/7 (first date June 2) and platelets 5/14 (first date May 21) are right for all three types. Double red cells 2/17: page says "You can give from Tuesday, June 9", then refuses June 9 as too soon. June 10 is the first date that works. Same for all three types. | Evidence E04 | R05-04 |
| B-05 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | Date changes are checked correctly: whole blood 4/2 kept May 28; 4/3 and 4/20 were refused. Changing the type to double red cells is not checked. Last donation corrected to double red cells 3/20 (next allowed July 10): May 28 was confirmed. A first-time donor corrected to double red cells 5/17 was … | Evidence E01 | R05-01, R05-15 |
| B-05 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed on rc.2 and LS-2617 in a desktop Chrome profile. Both tried a date change only; the case also asks for a type change. Phones are back Tuesday night. | LS-2611 (rc.2) and LS-2617 (Chrome profile), not counted |   |
| B-06 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Whole blood to platelets. Back at About you, place and time both dropped. Continue without a new time was stopped: "Choose a date and a time." |   |   |
| B-07 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Back from Review through Details, Time and Place to About you, then forward to Review. West Broad stayed chosen. No step opened empty. KI-31 is fixed. | Steps seen: 4 3 2 1 2 3 4 5 |   |
| B-07 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed, but on rc.2, the build before this one. Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| B-07 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| B-08 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | Page says the time is held for 5 minutes, not 15. Released after 5 minutes with a message and a return to Choose a time. holdMinutes is 5 in config.js. The release notes do not list this change. | Released at 5:00, real time | R05-06 |
| B-09 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Two quick presses gave one booking and one reference. | Reference OD260518-1844, unchanged by further presses |   |
| B-09 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed, but on rc.2, the build before this one. Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| B-09 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| B-10 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | 11:00 AM booking opens at 7:00 AM in a US Eastern calendar; 5:30 PM opens at 1:30 PM. Day and place are right, time is 4 hours early. | DTSTART:20260528T110000Z. The Z marks the time as UTC | R05-05 |
| B-10 | 2 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed on rc.2, but the note says only "right day"; the start time was not checked. The Desk run shows the time is wrong. Phones are back Tuesday night. | LS-2611 (rc.2), not counted | R05-05 |
| B-11 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | 14 of 15 closures honored. Short Pump, closed May 25 for Memorial Day (CL-033), offers 24 times that day. | Evidence E06 | R05-07 |
| B-12 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | 47 CONFIRMED drives all show; 45 match. Mount Olivet, May 23, is CANCELLED but shows. Oak Hollow, June 26, shows 10 AM to 3 PM; calendar says 1 to 6 PM. Ashland Depot, June 26, offers double red cells; calendar says whole blood only. No TENTATIVE drive shows. Church Hill Farmers Market, June 20 … | Entries OD-26-0404, 0452, 0454, 0472 | R05-08, R05-09, R05-10 |
| B-13 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Passed against MA-114 rev. 6, not against the wording of this case. The case expects age 16 to be refused; rev. 6 (May 1, 2026) and ODB-1172 allow it with form MA-16. Born 2009-08-20: booking allowed, and stopped until the form box was ticked. Age 15 refused until the 16th birthday. The case needs … | MA-114 rev. 6, sections 2 and 4. Evidence E08 | R05-16 |
| B-14 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Born 2009-06-10, platelets. June 9 refused: "You must be at least 17 on the day you give." June 10 offered 33 times. |   |   |
| B-15 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | All four staging donors opened at Choose a time with details filled in. First dates offered are right: Whitlow and Venkat from May 19; Sandoval June 15 (center open June 16); Oyelaran July 14, with July 13 refused. |   |   |
| B-15 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed on rc.2 with one of the four test donors (TK-WB-0420). Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| B-16 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | "That link has expired. Start a new booking below." About you opens empty. |   |   |
| B-17 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | +1 804 555 0142 is refused: "Enter a 10-digit phone number." The other five full formats are accepted and 555-0142 is refused, as expected. KI-33 is fixed only in part. | +18045550142 is refused as well | R05-17 |
| B-18 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | First name, last name, phone and email each left blank: message next to the field, focus on the field, donor kept on the step. |   |   |
| B-18 | 2 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. The log covers all fields blank at once, with the first message read out. The other three were not tried one by one with NVDA. | LS-2615, May 15. Device Lab results and speech log, 14:31:20 |   |
| S-01 | 1 | Desk | doubleRed 0, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | New donor: double red cells not offered, correct. Donor who enters double red cells as last donation: asked to call the donor line, correct. Donor who last gave double red cells and uses a Book again link is not asked to call. Link TK-DR-0324 (gave March 24, next allowed July 14) was booked for May … | Evidence E02 | R05-02 |
| S-01 | 1 | iPhone | doubleRed 0, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | Not in either iPhone session. The Desk run fails at this setting. |   | R05-02 |
| S-01 | 1 | Android | doubleRed 0, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | Not in session LS-2614. The Desk run fails at this setting. |   | R05-02 |
| S-02 | 1 | Desk | doubleRed 1, quickRebook 0, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | All four donor links and the expired link open an empty About you with "Start a new booking below." |   |   |
| S-02 | 1 | iPhone | doubleRed 1, quickRebook 0, compactSummary 1, calendarFile 1 | None | Not run | Not in either iPhone session. |   |   |
| S-03 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 0, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | 1280 and 768 px: side summary shows and booking completes. 390 and 320 px: no summary and no Confirm booking button. The booking cannot be completed. | Evidence E03 | R05-03 |
| S-03 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 0, calendarFile 1 | None | Not run | Not in either iPhone session. The Desk run fails at phone widths. |   | R05-03 |
| S-03 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 0, calendarFile 1 | None | Not run | Not in session LS-2614. The Desk run fails at phone widths. |   | R05-03 |
| S-04 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 0 | 4.8.0-rc.3+41fa7c2 | Pass | No calendar button. Reference, details and advice unchanged. |   |   |
| L-01 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Every step at 1280, 768, 390 and 320 px, with errors showing and the correction form open. No sideways scrolling, nothing cut off. | Page width equals window width at every step |   |
| L-01 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed, but on rc.2, the build before this one. LS-2617 was rc.3 in desktop Chrome with an iPhone profile, not Safari on an iPhone. Phones are back Tuesday night. | LS-2611 (rc.2) and LS-2617 (Chrome profile), not counted |   |
| L-01 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| L-02 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | 390 and 320 px: Confirm booking fully visible with the page at the top and scrolled to the end, and can be pressed. Desktop Chrome has no phone toolbar, so this says nothing about Safari. | 390 x 664: button 598 to 642 px. 320 x 568: 483 to 527 px |   |
| L-02 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 failed on rc.2: bottom of Confirm booking behind the Safari toolbar until scrolled. LS-2617 passed rc.3, but in desktop Chrome, which has no Safari toolbar, so it cannot show that the fix works. Phones are back Tuesday night. | LS-2611 (rc.2) and LS-2617 (Chrome profile), not counted | R05-20 |
| L-02 | 1 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| L-03 | 2 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed, but on rc.2, the build before this one. Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| L-03 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. | LS-2614, May 15. Device Lab results, Results sheet |   |
| A-01 | 1 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Whole booking made with Tab, Space, Enter and arrow keys. Focus order follows the page. No trap. |   |   |
| A-02 | 1 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 passed with VoiceOver (11 minutes), but on rc.2. Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| A-02 | 1 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Accepted from the Device Lab. Each control in the log has a name and a role, and a booking was completed. | LS-2615, May 15. Device Lab results and speech log |   |
| A-03 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | White on the new red #E1313C, and the red on white, is 4.46:1. The standard is 4.5:1. Fails on every red button and on the red notices (18 px bold). Headings pass; large text needs 3:1. KI-27 is still open: footer grey 3.45:1. | Was 7.9:1 with #9E1B32 in 4.7.2 | R05-11, KI-27 |
| A-04 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | Browser zoom on desktop: 200% and 400% lose nothing and a booking can be made. See the added row for the phone check. | Run at 640 x 450 and 320 x 225 px, the sizes 1280 x 900 gives at 200% and 400% |   |
| A-04 | 2 | iPhone | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | No valid iPhone result on this candidate. LS-2611 pinched to 300%, but on rc.2. Phones are back Tuesday night. | LS-2611 (rc.2), not counted |   |
| A-04 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | None | Not run | The lab ran out of time. The page tells the browser not to allow pinch zoom, so a fail is expected. See the added row. | LS-2614, May 15. Device Lab results, Results sheet | R05-12 |
| A-05 | 2 | Desk | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | At 390 px the time buttons are 80 x 22 px, under 24 px high, but their centers are 30 px apart vertically and 88 px across. WCAG 2.5.8 allows smaller targets when 24 px circles centered on them do not touch. All other controls are 24 px or more, or are links within a sentence. | 22 px + 8 px gap = 30 px |   |
| A-05 | 2 | Android | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Pass | The lab recorded Fail; I have changed it to Pass. The 22 px measurement is right, but the lab did not apply the spacing exception in WCAG 2.5.8. With an 8 px gap the buttons meet it. They were 44 px high in 4.7.2, so this is still a step back in comfort. | LS-2614, May 15. Device Lab results, Results sheet. See the Desk row |   |
| A-06 | 2 | NVDA | doubleRed 1, quickRebook 1, compactSummary 1, calendarFile 1 | 4.8.0-rc.3+41fa7c2 | Fail | The lab recorded Pass; I have changed it to Fail. In the log the count and the "too soon" message are heard only after the technician presses Down Arrow to read on. Nothing is announced when the date is chosen. In April, 4.7.2 announced it at once. The message line has no live region in the page … | LS-2615, May 15. Device Lab results and speech log, 14:21:43, 14:22:09 and 14:25:04 | R05-13 |

… (68 more rows in the original file)

**Sheet: Exit check**

| Exit rules at each switch setting, as of May 19 |   |   |   |   |
|---|---|---|---|---|
| Every setting with doubleRed on has R05-01. Every setting with doubleRed off and quickRebook on has R05-02. Every setting with compactSummary off has R05-03. |   |   |   |   |
| The recommended setting with calendarFile on would also pass E1, but would give donors a calendar time 4 hours early (R05-05). |   |   |   |   |
| Setting | E1: no Severity 1 | E2: Severity 2 accepted | E3: Priority 1 passed everywhere | Verdict |
| As built: all four on | Not met: R05-01 | Not met: 13 open | Not met: B-04 and B-05 fail at the Desk; no iPhone result counts | Do not release |
| Agreed May 6: doubleRed off, other three on | Not met: R05-02 | Not met | Not met: S-01 fails at the Desk | Do not release |
| Recommended: doubleRed 0, quickRebook 0, compactSummary 1, calendarFile 0 | Met. R05-15 and R05-16 are rated 2 on my judgment; if the board rates either one 1, not met. | Not yet. 10 open: 4 close with a settings or schedule change (R05-06 to 09). 6 need Andre Patel to accept in writing with a fix date (R05-11 to 16). | Not yet. Every Priority 1 Desk case passes. 19 Device Lab cases still to run at this setting. | Release May 21 if the lab cases pass and the open items close |

**Sheet: Defects**

| Defect | Case | Summary | Steps and data | Expected | Seen | Severity | Switch settings affected | New in 4.8.0? | Workaround | Refer to |
|---|---|---|---|---|---|---|---|---|---|---|
| R05-01 | B-05 | Last donation corrected to double red cells on Review is not checked. Donor can be booked inside the 112-day interval. | 1. Whole blood, last gave whole blood 2026-03-20, West Broad, 2026-05-28.<br>2. On Review, open Correct my last donation. Choose Double red cells, 2026-03-20. Update.<br>3. Confirm booking. | Next date July 10, 2026. May 28 refused. | "Your last donation has been updated." May 28 confirmed. Also with no last donation, corrected to double red cells 2026-05-17. Cause: REVIEW\_DAYS in app.js (line 397) has no DR entry, so the old interval is kept. | 1 | doubleRed on | Yes | None for the donor. Release with doubleRed off. | Stephen Matthews |
| R05-02 | S-01 | With double red cells off, a Book again link lets a donor who last gave double red cells book after 56 days, not 112. | 1. Set doubleRed=0, quickRebook=1.<br>2. Open ?again=TK-DR-0324 (gave double red cells 2026-03-24).<br>3. Choose 2026-05-20, continue, confirm. | Donor asked to call the donor line. Next date July 14, 2026. | Booked for May 20, day 57. Cause: intervalFor() returns 56 for a type that is switched off, and bookAgain() skips the call-us check. | 1 | doubleRed off with quickRebook on. This is the fallback agreed on May 6. | Yes | None for the donor. Switch quickRebook off whenever doubleRed is off. | Stephen Matthews |
| R05-03 | S-03 | With the compact summary off, phones show no Confirm booking button. | 1. Set compactSummary=0.<br>2. At 390 or 320 px, complete any booking to Review. | Older side summary shows. Donor can confirm. | No summary and no Confirm button at 480 px and below. Cause: styles.css hides .side at that width whatever the switch says. | 1 | compactSummary off | Yes | None upright on a phone. Keep compactSummary on. | Stephen Matthews |
| R05-04 | B-04 | First allowed date is refused when the interval crosses March 8, 2026, the start of daylight saving time. | 1. Last donation double red cells 2026-02-17, West Broad.<br>2. Choose 2026-06-09. | June 9 offers times. | Page says "You can give from Tuesday, June 9" and refuses June 9. June 10 works. Affects last double red cell donations from January 27 to March 8. Cause: daysBetween() divides by 24 hours and rounds down. | 2 | doubleRed on. With it off, no donor is affected until March 2027, when whole blood would be. | Yes. April run passed across the same date. | Book the next day. Not needed with doubleRed off. | Stephen Matthews |
| R05-05 | B-10 | Calendar entry is 4 hours early. | 1. Book 2026-05-28, 11:00 AM.<br>2. Add to calendar. Open in a US Eastern calendar. | 11:00 AM | 7:00 AM. The file marks local time as UTC (the Z in DTSTART and DTEND). | 2 | calendarFile on | Yes | Switch calendarFile off. | Stephen Matthews |
| R05-06 | B-08 | Chosen time is held for 5 minutes, not 15. | Choose any time and wait. | Page says 15 minutes. Released after 15. | Page says 5 minutes. Released after 5. Slower donors lose their time; the lab needed 11 minutes for a full booking with VoiceOver. | 2 | All | Yes. Not in the release notes. | Set holdMinutes to 15 in config.js. No new build needed. Tried on a copy and works. | Stephen Matthews |
| R05-07 | B-11 | Short Pump can be booked on Memorial Day, when it is closed. | Short Pump Donor Center, 2026-05-25. | No times offered (CL-033). | 24 times offered. The closure is missing from the schedule feed. | 2 | All | No. Same feed, so it should be on the live site (4.7.2) now. | Add the closure and republish the feed. Check for donors already booked. | Wanda Wallace, Donor Operations |
| R05-08 | B-12 | Cancelled drive can still be booked: Mount Olivet AME Church, Saturday, May 23. | Whole blood, OD-26-0404. | Not shown. Cancelled May 13. | Shown, with times. | 2 | All | No. Same feed, so it should be on the live site (4.7.2) now. | Remove the drive and republish the feed. Check for donors already booked. | Wanda Wallace, Donor Operations |
| R05-09 | B-12 | Oak Hollow High School drive on June 26 shows the old hours. | Whole blood, OD-26-0452. | 1:00 PM to 6:00 PM. Moved May 12. | 10:00 AM to 3:00 PM. Donors could arrive up to 3 hours early. | 2 | All | No. Same feed, so it should be on the live site (4.7.2) now. | Correct the hours and republish the feed. Check for donors already booked. | Wanda Wallace, Donor Operations |
| R05-10 | B-12 | Ashland Train Depot drive on June 26 offers double red cells. | Double red cells, OD-26-0454. | Whole blood only. Equipment reassigned May 11. | Listed for double red cells. | 2 | doubleRed on | Feed error is not new. It shows only where double red cells is offered. | Correct the types and republish the feed. Does not show with doubleRed off. | Wanda Wallace, Donor Operations |
| R05-11 | A-03 | Text on red buttons and red notices is below the contrast standard. | Any step. White on #E1313C (16 px bold); #E1313C on white (18 px bold). | 4.5:1 (WCAG 1.4.3) | 4.46:1. The color sheet's 4.5:1 is rounded up. Headings pass because they are large. | 2 | All | Yes. 7.9:1 in 4.7.2. | Book by phone on 804-555-0100. Fix needs a slightly darker red, for example #DF2F3A or darker. | Stephen Matthews |
| R05-12 | A-04 | Page blocks pinch zoom on Android. | Any step, Chrome on Android. Pinch outward. | Text enlarges to 200% (WCAG 1.4.4). | No change in size in Chrome's Android mode. Still to be confirmed on the Pixel. Cause: maximum-scale=1, user-scalable=no in index.html, added for ODB-1188. Safari ignores these limits. | 2 | All | Yes. 300% in April. | In Chrome on Android: Settings, Accessibility, turn on the option to force zoom. Or book by phone. Fields are already 16 px, so the limits can be removed without bringing back the iPhone zoom. | Stephen Matthews |
| R05-13 | A-06 | Number of times, or "too soon", is not announced to screen reader users. | NVDA. Choose a date; change it; choose a date that is too soon. | Announced when the date is chosen (WCAG 4.1.3). | Silent. Read only when the user moves down to it. Cause: #slotCount has no live region. | 2 | All | Yes. Announced in April. | Press Down Arrow after choosing a date. Or book by phone. | Stephen Matthews |
| R05-14 | A-07 | On narrow screens the bottom bar can fully cover the button that has keyboard focus. | 1. 320 x 640 px. Whole blood, Laburnum Square, 2026-05-28.<br>2. On Review, Tab to Change place. | Focused control not hidden (WCAG 2.4.11). | Change place is entirely behind the bar. With shorter names it is partly covered. Cause: bar grows to 145 to 164 px; styles.css allows 112 px (7rem). | 2 | compactSummary on | Yes | Scroll the page, or use a wider window. Not seen at 360 px and wider. | Stephen Matthews |
| R05-15 | B-05 | A last donation corrected on Review is lost if the donor goes back to About you. The earlier date returns and could lead to a booking that is too early. | 1. Whole blood, last gave whole blood 2026-03-20, time on 2026-05-28.<br>2. On Review correct the date to 2026-04-20. Refused, correctly. Choose 2026-06-16.<br>3. On Review press Change donation. Continue without changing anything.<br>4. Choose 2026-05-28. Confirm. | About you shows 2026-04-20. Next date June 15. | About you shows 2026-03-20 again and May 28 is confirmed, day 38 after April 20. Rated 2, not 1: the rule is applied to the date the donor last submitted, and that date is in view on About you and Review. This is a judgment; the board should know of it. | 2 | All | Not known. 4.7.2 was not in the folder. | Front desk to ask for the last donation date on arrival. Donor can check the Last donation line on Review. | Stephen Matthews |
| R05-16 | B-13 | A donor aged 16 can skip the parent or guardian form step by using browser Back. | 1. Born 2009-06-10, whole blood, 2026-06-11 (age 17). Go to Review.<br>2. Change date and time to 2026-06-09 (age 16).<br>3. Press browser Back, not Continue. Confirm. | Donor must confirm form MA-16 before Review. | Review opens and the booking is confirmed with no mention of the form. Only donors who turn 17 within the 60-day booking window. Rated 2, not 1: the donor is over the minimum age of 16, but is not told to bring the form. This is a judgment; the board should know of it. | 2 | All | Yes. Booking at 16 is new. | Front desk asks for form MA-16 on arrival. | Stephen Matthews |
| R05-17 | B-17 | Phone number with +1 is refused. | +1 804 555 0142 | Accepted (ODB-1165). | "Enter a 10-digit phone number." 1 804 555 0142 is accepted. Cause: cleanPhone() does not remove the plus sign. | 3 | All | No. Rest of KI-33. The release notes say KI-33 is fixed. | Type the number without the plus sign. | Stephen Matthews |
| R05-18 | B-03 | City list keeps the last city after the donation type is changed (KI-22 again). | 1. Platelets, city Midlothian.<br>2. Back to About you. Change to whole blood. Continue. | List opens on All. | List opens on Midlothian, 5 of 54 places. KI-22 was closed in 4.6.1. | 3 | All | Not known. April run passed B-03. | Choose All. | Stephen Matthews |
| R05-19 | C-01 | Page description offers double red cells when they cannot be booked. | Set doubleRed=0. Read the description in index.html. | No mention of double red cells. | "Book a whole blood, platelet or double red cell donation..." This text can appear in search results. | 3 | doubleRed off | Not known. 4.7.2 was not in the folder. | None needed. Page itself is correct. | Stephen Matthews |
| R05-20 | L-02 | Not confirmed on this candidate: Confirm booking may still sit behind the Safari toolbar. | iPhone 15, Safari. Review page, page at top and scrolled. | Fully visible, clear of the toolbar. | Failed on rc.2. Not tested on a real iPhone since. The change in rc.3 relies on env(safe-area-inset-bottom), which is normally 0 unless the viewport line has viewport-fit=cover, and it does not. The fix may have no effect. Priority 1 case, so a repeat would stop the release under rule E3. | 3 | compactSummary on | Yes | On rc.2, scrolling the page brought the button clear. | Stephen Matthews. Device Lab to test May 20 |

**Sheet: Lab request**

| Device Lab request: Wednesday, May 20, 8:00 AM to 12:00 PM |   |   |   |   |
|---|---|---|---|---|
| To Arthur James by email before 5:00 PM on Tuesday, May 19. 23 cases at 10 minutes is 230 of the 240 minutes open. Run in this order. |   |   |   |   |
| Build: 4.8.0-rc.3+41fa7c2. Check it in the footer. Use the real iPhone 15 and Pixel 9, not a desktop profile. |   |   |   |   |
| Address ending: ?asOf=2026-05-18&amp;doubleRed=0&amp;quickRebook=0&amp;compactSummary=1&amp;calendarFile=0. Stephen Matthews is asked to have holdMinutes at 15 on the test site by 8:00 AM. Record what the page says. |   |   |   |   |
| Exit rule E3 needs all 19 Priority 1 cases. If time runs short, drop from the bottom. Next bench time: Friday, May 22, 1:00 to 4:00 PM. |   |   |   |   |
| Order | Case | Priority | Device | What to look for |
| 1 | L-02 | 1 | iPhone | Review page upright, at top and scrolled. Is all of Confirm booking clear of the Safari toolbar both times? Take a photo. If it fails, call Gabriel Ross at once. |
| 2 | B-01 | 1 | iPhone | As written on the Cases sheet. |
| 3 | B-02 | 1 | iPhone | Any drive in June. |
| 4 | B-05 | 1 | iPhone | Try date and type. Whole blood 4/20 must be refused. Double red cells must give the call-us message. |
| 5 | B-07 | 1 | iPhone | As written on the Cases sheet. |
| 6 | B-09 | 1 | iPhone | As written on the Cases sheet. |
| 7 | S-01 | 1 | iPhone | New donor, and a donor who last gave double red cells. Also open ?again=TK-DR-0324 with the address ending above. |
| 8 | S-02 | 1 | iPhone | Add &amp;again=TK-WB-0420. An empty booking should open with a message. |
| 9 | L-01 | 1 | iPhone | As written on the Cases sheet. |
| 10 | A-02 | 1 | iPhone | VoiceOver, full booking. This took 11 minutes on rc.2. If the page still says 5 minutes, the time may be released partway; note it and choose again. |
| 11 | L-02 | 1 | Android | As written on the Cases sheet. |
| 12 | B-01 | 1 | Android | As written on the Cases sheet. |
| 13 | B-02 | 1 | Android | Any drive in June. |
| 14 | B-07 | 1 | Android | As written on the Cases sheet. |
| 15 | B-09 | 1 | Android | As written on the Cases sheet. |
| 16 | S-01 | 1 | Android | New donor, and a donor who last gave double red cells. |
| 17 | L-01 | 1 | Android | As written on the Cases sheet. |
| 18 | B-01 | 1 | NVDA | Born 1985-04-02, first donation, West Broad, May 28. Save the speech log. Have the whole confirmation page read out. |
| 19 | A-02 | 1 | NVDA | Full booking. Save the speech log. |
| 20 | A-04 | 2 | Android | Pinch to enlarge. Expected to fail (R05-12). Confirm on the Pixel. |
| 21 | A-04 | 2 | iPhone | Pinch to 200% or more. |
| 22 | L-03 | 2 | iPhone | As written on the Cases sheet. |
| 23 | L-03 | 2 | Android | As written on the Cases sheet. |

**Sheet: Known issues**

| No. | Case | Issue | First seen | Severity | Status | Fix |
|---|---|---|---|---|---|---|
| KI-22 | B-03 | City list keeps the last city chosen after the donation type is changed. | 2025-09-16 | 3 | Closed | 4.6.1 |
| KI-27 | A-03 | Version line in the footer is grey #8A8A8A on white, 3.45:1. Below 4.5:1. | 2025-11-18 | 3 | Open | Planned for 4.9 |
| KI-29 | B-01 | Phone keyboard covers the Email field on small phones until the page is scrolled. | 2026-01-20 | 3 | Closed | 4.7.1 |
| KI-31 | B-07 | Browser Back from Review loses the chosen place. | 2026-02-17 | 3 | To verify in this run | ODB-1197 |
| KI-33 | B-17 | Phone number typed with dots or with the country code is refused. | 2026-04-14 | 3 | To verify in this run | ODB-1165 |

**Sheet: Last run R-2026-04**

| Case | Environments | Result | Note |
|---|---|---|---|
| B-01 | Desk, iPhone, Android, NVDA | Pass |   |
| B-02 | Desk, iPhone, Android | Pass |   |
| B-03 | Desk, Android | Pass |   |
| B-04 | Desk | Pass | Whole blood and platelets only. Last whole blood 2026-02-24, first date April 21. Last platelets 2026-04-09, first date April 16. |
| B-05 | Desk, iPhone | Pass | Tried whole blood and platelets. Double red cells shows the call message. |
| B-06 | Desk | Pass |   |
| B-07 | Desk, iPhone, Android | Fail | KI-31. |
| B-08 | Desk | Pass | Page says 15 minutes. Released at 15:02. |
| B-09 | Desk, iPhone, Android | Pass |   |
| B-11 | Desk | Pass |   |
| B-12 | Desk | Pass | 41 drives checked. |
| B-13 | Desk | Pass | 16-year-old refused. |
| B-14 | Desk | Pass |   |
| B-17 | Desk | Fail | KI-33. 804.555.0142, 1 804 555 0142 and +1 804 555 0142 refused. |
| B-18 | Desk, NVDA | Pass |   |
| L-01 | Desk, iPhone, Android | Pass | Confirm booking sits under the summary at 390 and 320 px. |
| L-03 | iPhone, Android | Pass |   |
| A-01 | Desk | Pass |   |
| A-02 | iPhone, NVDA | Pass |   |
| A-03 | Desk | Fail | KI-27 only. Buttons white on #9E1B32, 7.9:1. |
| A-04 | Desk, iPhone, Android | Pass | Pinch to 300% on both phones. |
| A-05 | Desk, Android | Pass | Time buttons 44 px high. |
| A-06 | NVDA | Pass | NVDA says '31 times available' as soon as the date is chosen. |
| A-07 | Desk | Pass |   |
| A-08 | Desk, NVDA | Pass |   |
| C-01 | Desk | Pass | 4.7.2 |
| Run on 4.7.2 in production, 2026-04-13 to 2026-04-15. Desk: H. Gibson. Lab: A. James. |   |   |   |

**Sheet: Evidence**

- Screenshots from the Desk runs
- E01. R05-01. Last donation corrected to double red cells, March 20. May 28 is still confirmed; the next allowed date is July 10.
- E02. R05-02. Double red cells off, Book again on. Donor who gave double red cells on March 24 is booked for May 20; the next allowed date is July 14.
- E03. R05-03. Review page at 390 px, scrolled to the end. Left: compact summary off, no Confirm button. Right: compact summary on.
- E04. R05-04. The page names June 9 as the first date and refuses June 9.
- E05. R05-14. 320 px. Keyboard focus is on Change place, which is behind the bar.
- E06. R05-07. Short Pump offers times on Memorial Day, May 25.
- E07. R05-15. Left: correction to April 20 is refused for May 28. Right: About you later shows March 20 again.
- E08. R05-16. Donor born June 10, 2009, at Review for June 9, 2026 (age 16). The form has not been confirmed or mentioned.
