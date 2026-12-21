# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Larkspur\_Defect\_Reports\_2026-02.docx

[Open the file](output/Larkspur_Defect_Reports_2026-02.docx) · Word document, 44 KB

**Painted Plateau Parks Association**

Defect reports for Larkspur Digital

For Patrick Bradley. February 24, 2026. Feedback cycle 2026-02, January 26 to February 22, 2026.

Visitors have reported six defects in the code on www.paintedplateauparks.org that are not yet fixed. All six date from R26.01, and reports or log entries for each continue after R26.01.1. One has a deadline: WEB-144 will open four more classes at the wrong hour on Monday, March 2.

##### The six reports, most urgent first

|     | **Issue** | **Title**                                                   | **Priority** | **Reports** | **People** |
|-----|-----------|-------------------------------------------------------------|--------------|-------------|------------|
| 1   | WEB-144   | Class registration opens and closes seven hours early       | P1           | 11          | 9          |
| 2   | WEB-139   | Member numbers beginning with 0 not accepted                | P1           | 16          | 14         |
| 3   | WEB-145   | Register button stays gray on older iPhones, iPads and Macs | P1           | 11          | 10         |
| 4   | WEB-109   | Map and booklet PDFs open Page Not Found (reopened)         | P2           | 9           | 8          |
| 5   | WEB-140   | Body text too pale to read                                  | P2           | 8           | 8          |
| 6   | WEB-148   | Main menu does not open by keyboard or on iPad              | P2           | 5           | 5          |

Order: by priority, then WEB-144 first for its deadline, then by number of people and reports.

##### Reading the reports

- Priority joins severity with the number of people. P1 is S1 from five or more people; P2 here is S2 from five or more. S1 stops a visitor finishing a purchase, registration, renewal or gift, or takes money they did not mean to pay. S2 lets them finish only by another route or with our help, gives them wrong information, or shuts out visitors with a disability.

- Reports counts every comment, email and call this cycle. People counts different visitors.

- Log lines come from our site events log, in Arizona time (UTC-7). Session references are removed, and digits of member numbers are shown as \#.

- The steps are drawn from visitors’ accounts, the log and the R26.01 release notes. We have not run them ourselves.

##### Other issues

WEB-122, WEB-127, WEB-131 and WEB-135 are already with you and are not repeated. WEB-141, duplicate orders from a second press of Place Order, is recorded as fixed by R26.01.1: the log shows no duplicate orders since.

#### WEB-144 Class registration opens and closes seven hours early

| **Priority**                      | P1 (S1: stops visitors registering)                                                                                                                    |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Next occurrence**               | Monday, March 2, 2026. Opening jobs for FI-2631, FI-2634, FI-2637 and FI-2640 are queued for 2:00 am Arizona time. The stated opening time is 9:00 am. |
| **Pages**                         | /classes/register/, /classes/spring-2026/ and the class pages under /classes/                                                                          |
| **Browsers and devices affected** | All. The job runs on the server. Visitors were refused in Chrome, Edge, Firefox and Safari alike.                                                      |
| **Known to work**                 | None. All seven jobs run since R26.01 went seven hours before the time entered.                                                                        |
| **Reports**                       | 11 reports from 9 people. First February 2, 2026, last February 12, 2026.                                                                              |

##### Steps to reproduce

1.  In a class record, set Opens to a time eight hours from now, Arizona time, and save.

2.  Read the queued job in the scheduler log. The run_at time shows the same clock time, marked Z (UTC).

3.  Wait one hour. The job runs, registration opens and the Notify Me messages go out, seven hours before the time entered.

4.  Repeat with Closes. Registration closes seven hours early.

##### What should happen

Registration opens and closes at the date and time entered, in Arizona time (UTC-7, no daylight saving). Notify Me messages go out at that same time.

##### What does happen

- Opens was set to February 2 at 9:00 am on six classes. All six opened at 2:00 am. The 257 Notify Me messages went out in the same minute.

- All 12 seats in FI-2617 and all 14 in FI-2614 were taken before 9:00 am. The log then shows 26 refusals as full, from 8:59 to 10:16 am.

- Closes was set to February 12 at 5:00 pm on FI-2611. It closed at 10:00 am with 4 seats left. Five visitors were refused before 5:00 pm.

##### Evidence

Visitors wrote:

- “The page says registration opens at 9 am today but it was already open when I got up at 6.”

- “It is 9:02 and Night Sky Photography is FULL. Registration opened at 9:00. How??”

- “Says registration open until Thursday 5 pm. It’s Thursday, 11:30 in the morning, and it says closed.”

From the log:

2026-01-28T10:14:11-07:00 INFO scheduler queued job=class_reg_open class=FI-2617 opens_field="2026-02-02 09:00" run_at=2026-02-02T09:00:00Z

2026-02-02T02:00:05-07:00 INFO scheduler done job=class_reg_open class=FI-2617 run_at=2026-02-02T09:00:00Z

2026-02-02T02:00:43-07:00 INFO mail template=class_open_notice via=primary class=FI-2617 sent=71

2026-02-02T07:23:56-07:00 INFO class_reg class=FI-2617 result=accepted seats_left=0 browser="Mobile Safari 17.6"

2026-02-02T09:01:22-07:00 INFO class_reg class=FI-2617 result=refused reason=full browser="Chrome 144"

2026-01-28T10:16:02-07:00 INFO scheduler queued job=class_reg_close class=FI-2611 closes_field="2026-02-12 17:00" run_at=2026-02-12T17:00:00Z

2026-02-12T10:00:04-07:00 INFO scheduler done job=class_reg_close class=FI-2611 run_at=2026-02-12T17:00:00Z

2026-02-12T11:31:09-07:00 INFO class_reg class=FI-2611 result=refused reason=closed browser="Edge 144"

2026-02-19T15:22:10-07:00 INFO scheduler queued job=class_reg_open class=FI-2631 opens_field="2026-03-02 09:00" run_at=2026-03-02T09:00:00Z

##### Source, as far as we can place it

The scheduler in ppa-field-registration 1.0, live with R26.01 on January 27 (release note 3.2). The time in the field is right. It is already wrong in run_at when the job is queued: the Arizona time has been taken as UTC with no conversion. The same happens for Opens and Closes.

#### WEB-139 Member numbers beginning with 0 not accepted

| **Priority**                      | P1 (S1: stops renewals, and members are charged the full price)                                                                                                                      |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pages**                         | /store/cart/, /store/checkout/, /classes/register/, /membership/renew/                                                                                                               |
| **Browsers and devices affected** | Reported in Chrome 144 (Windows and Mac), Edge 144 (Windows) and Firefox 147 (Windows). The lookup log does not record the browser. The failure follows the number, not the browser. |
| **Known to work**                 | No browser is known to accept a number beginning with 0. Numbers beginning with 1 work at checkout, class registration and renewal. The log has none from the cart.                  |
| **Reports**                       | 16 reports from 14 people. First January 28, 2026, last February 19, 2026.                                                                                                           |

##### Steps to reproduce

1.  Take an active test membership with a six-digit number beginning with 0. (Older cards have these.)

2.  Put an item in the cart and go to /store/checkout/.

3.  Type the number in the member number box and tab to the next box.

4.  The first 0 disappears from the box and the page says “Member not found”. No discount is applied.

5.  Repeat on the other three pages. On /membership/renew/ the renewal cannot go on.

6.  Repeat with an active number beginning with 1. It is accepted.

##### What should happen

The number is kept and looked up exactly as typed, all six digits, and an active member is found. The member discount, class price or renewal follows.

##### What does happen

- The first 0 is dropped and the shorter number is sent. The lookup answers not_found.

- At checkout and on class registration the member pays full price or gives up. Renewal stops.

##### Evidence

Visitors wrote:

- “It says my member number isn’t found. I have been a member since 2006! No 15% off.”

- “Every time I tab to the next box it knocks the first number off my membership \#”

- “My wife’s number works (she joined last year) and mine does not.”

Each \# stands for one digit. Since R26.01, all 48 lookups sent with four or five digits failed, in 40 sessions (checkout 26, renewal 12, class registration 8, cart 2). All 42 sent with six digits, every one beginning with 1, were found. Before R26.01 numbers beginning with 0 were sent whole and found.

2026-01-26T11:06:21-07:00 INFO member_lookup sid=\[removed\] page=/store/checkout/ member_no="0#####" result=active

2026-01-27T21:00:12-07:00 INFO deploy release=R26.01 status=live

2026-01-28T09:25:11-07:00 WARN member_lookup sid=\[removed\] page=/store/checkout/ member_no=##### result=not_found

2026-01-28T21:26:47-07:00 INFO member_lookup sid=\[removed\] page=/store/checkout/ member_no=1##### result=active

2026-02-12T10:25:07-07:00 WARN member_lookup sid=\[removed\] page=/membership/renew/ member_no=##### result=not_found

##### Source, as far as we can place it

member-lookup.js 1.2, live with R26.01 on January 27. Release note 2.1 says the field type is now number and the value is held and sent as an integer (it was text). An integer cannot keep a leading 0.

#### WEB-145 Register button stays gray on older iPhones, iPads and Macs

| **Priority**                      | P1 (S1: stops visitors registering on the device they are using)                                                                                                                                                           |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pages**                         | /classes/register/ (all classes)                                                                                                                                                                                           |
| **Browsers and devices affected** | Safari on iPhone and iPad 15.6.6, 16.1, 16.2 and 16.3. Safari on Mac 15.6.1 and 15.6.7. Chrome 121 on an iPhone with iOS 15.8. Visitors named an iPhone 7, an iPad Air 2 and a 2014 MacBook.                               |
| **Known to work**                 | Registrations accepted in the log: Safari on iPhone and iPad 16.6, 17.6, 18.6 and 26.2; Safari on Mac 17.6 and 18.6; Chrome 144 (computer and Android); Edge 144; Firefox 147. We have no sessions on Safari 16.4 or 16.5. |
| **Reports**                       | 11 reports from 10 people. First February 2, 2026, last February 18, 2026.                                                                                                                                                 |

##### Steps to reproduce

1.  On an iPhone or iPad with iOS 15.6 to 16.3, or a Mac with Safari 15.6, open a class with seats left and go to /classes/register/.

2.  Fill in name, phone, email and emergency contact with ordinary, valid entries.

3.  Look at the Register button. It stays gray and cannot be pressed.

4.  Open the browser console. It shows the error below, from class-registration.js line 212.

5.  Repeat in Safari 16.6 or later, or in Chrome on a computer. The button turns on.

##### What should happen

The Register button turns on once every field passes, in every supported browser. The R26.01 notes list Safari from version 15.6 as supported.

##### What does happen

- The button starts disabled and never turns on, whatever is typed.

- None of the 24 sessions with the error has a registration in the log.

##### Evidence

Visitors wrote:

- “Filled in everything twice and the Register button stays gray.”

- “Register button can’t be pressed. I use Chrome, same thing in Safari. iPhone.”

- “I’ve typed my details three times on my Mac. The button never turns on.”

The error appears in 24 sessions, February 2 to 18: iPhone and iPad Safari 15.6.6 (9), 16.1 (3), 16.2 (4), 16.3 (1); Mac Safari 15.6.1 (4), 15.6.7 (2); Chrome on iOS 15.8 (1). It never appears for a browser in the working list.

2026-02-02T09:27:35-07:00 ERROR client_error sid=\[removed\] page=/classes/register/ file=class-registration.js?v=2.3.0 line=212 msg="SyntaxError: Invalid regular expression: invalid group specifier name" browser="Mobile Safari 15.6.6"

2026-02-03T10:53:04-07:00 ERROR client_error sid=\[removed\] page=/classes/register/ file=class-registration.js?v=2.3.0 line=212 msg="SyntaxError: Invalid regular expression: invalid group specifier name" browser="Mobile Safari 16.3"

2026-02-04T13:33:32-07:00 ERROR client_error sid=\[removed\] page=/classes/register/ file=class-registration.js?v=2.3.0 line=212 msg="SyntaxError: Invalid regular expression: invalid group specifier name" browser="Chrome iOS 121 (iOS 15.8)"

2026-02-06T17:46:39-07:00 ERROR client_error sid=\[removed\] page=/classes/register/ file=class-registration.js?v=2.3.0 line=212 msg="SyntaxError: Invalid regular expression: invalid group specifier name" browser="Safari 15.6.1"

##### Source, as far as we can place it

class-registration.js 2.3.0, line 212, live with R26.01 on January 27 (release note 3.1, new patterns for name, phone and email). These browsers cannot read a regular expression on that line. We take it that the script stops there and never reaches the step that turns the button on. The error wording and the version range point to a lookbehind group, which Safari has read only since 16.4. We have not seen the script itself.

#### WEB-109 Map and booklet PDFs open Page Not Found (reopened)

| **Priority**                      | P2 (S2: visitors can get the files only with our help)                                                      |
|-----------------------------------|-------------------------------------------------------------------------------------------------------------|
| **Pages**                         | /plan/maps/ and /plan/junior-ranger/ (three PDFs on each)                                                   |
| **Browsers and devices affected** | All. Reported in Chrome 144 (Windows, Mac and Android) and Safari 26.2 on iPhone.                           |
| **Known to work**                 | None.                                                                                                       |
| **Reports**                       | 9 reports from 8 people this cycle (22 since October 2025). First January 28, 2026, last February 21, 2026. |

##### Steps to reproduce

1.  Open /plan/maps/ and choose the Cinder Basin, Red Mesa or Walnut Rim trail map.

2.  The page that opens is Page Not Found.

3.  Do the same with the three booklets on /plan/junior-ranger/.

##### What should happen

Each link opens its PDF, as it did from October 22, 2025, when the redirects went live, until R26.01.

##### What does happen

- All six links go to the old file address and return 404.

##### Evidence

Visitors wrote:

- “none of the pdf maps open from my phone, tried three”

- “We are in the parking lot trying to download the Walnut Rim map and the link is dead”

- “Junior ranger booklet won’t download, page not found. Kids were upset”

58 failed requests in 54 sessions, January 28 to February 22. The log starts on January 26 and has none before R26.01.

| **Old address requested**                                    | **404s** |
|--------------------------------------------------------------|----------|
| /wp-content/uploads/maps/cinder-basin-trail-map.pdf          | 11       |
| /wp-content/uploads/maps/red-mesa-trail-map.pdf              | 9        |
| /wp-content/uploads/maps/walnut-rim-trail-map.pdf            | 7        |
| /wp-content/uploads/education/junior-ranger-cinder-basin.pdf | 10       |
| /wp-content/uploads/education/junior-ranger-red-mesa.pdf     | 13       |
| /wp-content/uploads/education/junior-ranger-walnut-rim.pdf   | 8        |

2026-01-28T14:05:36-07:00 WARN http_404 sid=\[removed\] path=/wp-content/uploads/maps/cinder-basin-trail-map.pdf ref=/plan/maps/

2026-02-21T09:35:52-07:00 WARN http_404 sid=\[removed\] path=/wp-content/uploads/education/junior-ranger-cinder-basin.pdf ref=/plan/junior-ranger/

##### Source, as far as we can place it

The theme file legacy-redirects.php. The PDFs moved to a new folder on October 6, 2025. The download blocks on the two pages still hold the old addresses, and Larkspur’s redirects in that file sent visitors on to the new ones. Release note 4.1 lists legacy-redirects.php among the files removed with the ppa-2025 folder in R26.01 on January 27.

#### WEB-140 Body text too pale to read

| **Priority**                      | P2 (S2: shuts out visitors with low vision)                                                                                                                  |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pages**                         | All pages (theme color). Named by visitors: /classes/, /classes/reading-the-rocks/, /membership/, /membership/benefits/, /plan/, /store/books/               |
| **Browsers and devices affected** | All. Reported in Chrome 144, Edge 144 and Firefox 147 on Windows, Safari 18.6 on Mac and Safari 26.2 on iPhone. Also on paper, when a class page is printed. |
| **Known to work**                 | None. The color is the same everywhere.                                                                                                                      |
| **Reports**                       | 8 reports from 8 people. First January 29, 2026, last February 20, 2026.                                                                                     |

##### Steps to reproduce

1.  Open /classes/reading-the-rocks/ in any browser.

2.  Read the class details and the price at normal size, then at 200 percent.

3.  Measure the contrast between the text and the page background.

4.  Print the page and read it on paper.

##### What should happen

Body text, class details and prices can be read by all visitors, including those with low vision. WCAG AA asks for a contrast of at least 4.5 to 1 for text of this size (16 px).

##### What does happen

- Text \#9A8F7F on background \#F7F2E9 measures 2.8 to 1. The former text color, \#333333, measures 11.3 to 1 on the same background.

- Visitors highlight the text to read it, zoom in or telephone us. One visitor with low vision cannot read class descriptions or prices even at 200 percent.

##### Evidence

Visitors wrote:

- “Who picked pale gray letters on a cream page? I have good eyes and I can’t read the class details.”

- “the type is too faint, had to highlight it with the mouse to read the benefits”

- “Printed it and it was nearly invisible”

The events log does not record display problems, so there are no log lines. The contrast figures are worked out from the color values in release note 1.1.

##### Source, as far as we can place it

The body text color in the ppa-2026 theme, live with R26.01 on January 27. Release note 1.1 gives the change from \#333333 to \#9A8F7F.

#### WEB-148 Main menu does not open by keyboard or on iPad

| **Priority**                      | P2 (S2: shuts out visitors who use a keyboard or screen reader)                                                                                                                                                        |
|-----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Pages**                         | All pages, on screens 1024 px and wider. Panels under Visit, Classes and Store                                                                                                                                         |
| **Browsers and devices affected** | Keyboard, Firefox 147 on Windows with the NVDA screen reader. Keyboard, Edge 144 on Windows. JAWS screen reader, browser not given. Touch, iPad with Safari 18.6, page 1180 px wide. A second iPad, version not given. |
| **Known to work**                 | No reports from visitors using a mouse, or from screens under 1024 px, which have the slide-out menu. We have not tested either.                                                                                       |
| **Reports**                       | 5 reports from 5 people. First February 5, 2026, last February 16, 2026.                                                                                                                                               |

##### Steps to reproduce

1.  Keyboard: on a computer with the window at least 1024 px wide, open the home page.

2.  Press Tab to move through the main menu. Visit, Classes and Store each take one stop and no panel opens.

3.  Touch: on an iPad held sideways (1024 px or wider), touch Visit.

4.  The panel flashes open and the browser goes to /visit/ before anything in the panel can be chosen.

##### What should happen

Visitors can open each panel, and reach every item in it, with the keyboard, a screen reader or touch as well as a mouse. The earlier menu opened on a click.

##### What does happen

- By keyboard or screen reader only the six top items can be reached. The pages listed under them are out of reach from the menu; one visitor gets to them through search, “with effort”.

- By touch the first tap follows the link, so the panel cannot be used.

##### Evidence

Visitors wrote:

- “Tab goes straight past Visit, Classes and Store and none of the menus open, so I can only get to the six top pages.”

- “I can’t use a mouse. With the keyboard there’s no way to open the items under Classes. The old site let me.”

- “On my iPad the menu flashes open and then jumps to the page before I can choose anything”

The events log does not record menu use, so there are no log lines. The evidence is the five visitors’ own accounts, which agree.

##### Source, as far as we can place it

The main menu in the ppa-2026 theme: main-nav.js 3.0 with the CSS :hover rule, live with R26.01 on January 27. Release note 1.2 says the panels open when the pointer rests on the item, and the item itself links to its landing page. A keyboard has no pointer, and a touch follows the link. We treat the keyboard and iPad reports as one issue because both come from this change.

## Web\_Issue\_Register.xlsx

[Open the file](output/Web_Issue_Register.xlsx) · Excel workbook, 33 KB

**Sheet: Issues**

| Issue | Title | Pages | What visitors report | Source of the problem | Cause type | Severity | Priority | Owner | Status | First reported | Last reported | Reports this cycle | People this cycle | Reports to date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WEB-107 | Contact form rejects hyphenated last names | /about/contact/ | Form says name is not valid | Name check in contact-form.js allowed letters only | Code | S2 | P3 | Larkspur Digital (P. Bradley) | Closed | 2025-09-29 | 2025-10-09 | 0 | 0 | 4 | Fixed R25.10 |
| WEB-108 | Store hours missing for Red Mesa | /visit/red-mesa/ | No hours on the page | Hours block left empty when page was created | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-10-01 | 2025-10-06 | 0 | 0 | 2 |   |
| WEB-109 | Map and booklet PDFs open Page Not Found | /plan/maps/; /plan/junior-ranger/ | PDF links give Page Not Found | Theme file legacy-redirects.php, which sent the old file addresses to the new ones. Larkspur removed it with the rest of the ppa-2025 theme folder in R26.01 on 1/27/26 (release note 4.1). The download blocks on both pages still store the old addresses, so all six PDFs fail again | Code | S2 | P2 | Larkspur Digital (P. Bradley) | Reopened | 2025-10-07 | 2026-02-21 | 9 | 8 | 22 | Redirects live 10/22. Closed 12/1, no reports for a full cycle. Earlier source: files moved to a new folder 10/6/25; block kept the old addresses. Reopened 2/24/26, first new report 1/28. Log: 58 failed requests in 54 sessions, 1/28 to 2/22, all six files. None in the log before R26.01 |
| WEB-110 | Cart empties after sign-in | /store/cart/ | Items disappear when visitor signs in at checkout | Guest cart not merged with account cart | Code | S1 | P1 | Larkspur Digital (P. Bradley) | Closed | 2025-10-08 | 2025-10-19 | 0 | 0 | 9 | Fixed R25.10.2 |
| WEB-111 | Fall class list shows past classes | /classes/ | Old classes at top of list | List sorted by publish date | Configuration | S3 | P4 | Web Administrator (S. Mendoza) | Closed | 2025-10-10 | 2025-10-15 | 0 | 0 | 3 |   |
| WEB-112 | Wrong fee on entrance fee page | /plan/fees/ | Fee does not match the sign at the gate | Page not updated after October change | Content | S2 | P3 | Bonnie Sanders | Closed | 2025-10-13 | 2025-10-14 | 0 | 0 | 2 |   |
| WEB-113 | Sales tax added to memberships | /membership/join/ | Charged tax on membership | Tax class on membership product set to Standard | Configuration | S1 | P2 | Web Administrator (S. Mendoza) | Closed | 2025-10-16 | 2025-10-20 | 0 | 0 | 4 | Refunds done by Accounts |
| WEB-114 | Directions map does not load | /plan/directions/ | Grey box where the map should be | Map key expired | Configuration | S2 | P3 | Web Administrator (S. Mendoza) | Closed | 2025-10-20 | 2025-10-22 | 0 | 0 | 3 |   |
| WEB-115 | Kids' products missing from menu | /store/kids/ | Could not find the page | Menu item removed by mistake in page edit | Content | S3 | P4 | Stephen Crabtree | Closed | 2025-10-27 | 2025-10-27 | 0 | 0 | 1 |   |
| WEB-116 | Member receipts go to junk in Outlook | /membership/join/ | Receipt found in junk | DKIM record for primary mail sender had expired | Configuration | S2 | P3 | Systems (A. Contreras) | Closed | 2025-10-29 | 2025-11-06 | 0 | 0 | 4 | Record renewed 11/7 |
| WEB-117 | Image captions cover photos on phones | /news/ | Text on top of the pictures | Caption style in 2025 theme | Code | S3 | P4 | Larkspur Digital (P. Bradley) | Closed | 2025-11-03 | 2025-11-12 | 0 | 0 | 3 | Fixed R25.11 |
| WEB-118 | Holiday shipping dates out of date | /store/shipping/ | Cut-off dates from last year | Page not updated | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-11-10 | 2025-11-11 | 0 | 0 | 2 |   |
| WEB-119 | Gift membership has no field for recipient | /membership/gift/ | Nowhere to put the name of the person | Recipient field hidden by template change | Code | S1 | P2 | Larkspur Digital (P. Bradley) | Closed | 2025-11-12 | 2025-11-19 | 0 | 0 | 4 | Fixed R25.11 |
| WEB-120 | Coupon from catalog refused | /store/checkout/ | FALL10 not valid | Printed catalog gave the wrong code | External | S2 | P3 | Retail, printed catalog (S. Crabtree) | Closed | 2025-11-14 | 2025-11-18 | 0 | 0 | 4 | Second code set up to match |
| WEB-121 | Giving Tuesday banner hides menu | / | Could not close the banner | Banner set to full height on small screens | Design | S2 | P2 | Susan Daniels | Closed | 2025-12-01 | 2025-12-02 | 0 | 0 | 6 | Banner removed 12/2 |
| WEB-122 | Add to Calendar file has no location | /classes/ | Class opens in phone calendar without an address | Location field not written to the .ics file | Code | S3 | P4 | Larkspur Digital (P. Bradley) | Watch | 2025-11-20 | 2025-12-19 | 0 | 0 | 3 | Sent to Larkspur 12/8. Watch from 2/24/26, no reports in cycles 2026-01 and 2026-02. Still open with Larkspur (R26.01.1 notes) |
| WEB-123 | 2026 calendar shows out of stock | /store/calendars/ | Calendar sold out, but store has it | Stock count not entered for web location | Configuration | S1 | P2 | Web Administrator (S. Mendoza) | Closed | 2025-12-02 | 2025-12-03 | 0 | 0 | 3 |   |
| WEB-124 | Donation receipt missing tax ID | /give/ | No EIN on receipt | Receipt template | Content | S2 | P3 | Susan Daniels | Closed | 2025-12-03 | 2025-12-09 | 0 | 0 | 3 |   |
| WEB-125 | Order status email in wrong order | /account/ | Shipped email before receipt | Mail queue delay on 12/8 | Configuration | S3 | P4 | Systems (A. Contreras) | Closed | 2025-12-08 | 2025-12-09 | 0 | 0 | 2 |   |
| WEB-126 | Gift wrap box cannot be unticked | /store/cart/ | Charged for gift wrap | Cart script did not clear the option | Code | S1 | P2 | Larkspur Digital (P. Bradley) | Closed | 2025-12-10 | 2025-12-14 | 0 | 0 | 4 | Fixed 12/15 |
| WEB-127 | Password reset link already used on first click | /account/reset-password/ | Link says used or expired, often on work email | Mail filters that check links open the one-time link before the visitor does | Code | S2 | P3 | Larkspur Digital (P. Bradley) | With vendor | 2025-12-11 | 2026-02-18 | 3 | 3 | 8 | Sent to Larkspur 12/17. Still open with Larkspur (R26.01.1 notes, 2/11/26) |
| WEB-128 | Trail conditions page shows 2024 date | /plan/trail-conditions/ | Not sure if page is current | Date typed by hand in page | Content | S3 | P4 | Bonnie Sanders | Closed | 2025-12-15 | 2025-12-16 | 0 | 0 | 2 |   |
| WEB-129 | Renewal receipt shows wrong expiration year | /membership/renew/ | Receipt gives last year as expiration | Receipt read the old expiration date before renewal was saved | Code | S2 | P3 | Larkspur Digital (P. Bradley) | Closed | 2025-12-18 | 2026-01-06 | 0 | 0 | 4 | Fix live 1/8. Closed 2/24/26, no reports for a full cycle |
| WEB-130 | Closed for holidays notice missing | /visit/ | Drove to a closed store on 12/25 | Notice not posted | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-12-25 | 2025-12-26 | 0 | 0 | 2 |   |
| WEB-131 | Store search does not find ISBNs | /store/ | Search by ISBN gives no results | Store search index covers title, author and description only | Code | S2 | P3 | Larkspur Digital (P. Bradley) | With vendor | 2025-12-17 | 2026-02-20 | 4 | 4 | 10 | Sent to Larkspur 1/5. Still open with Larkspur (R26.01.1 notes, 2/11/26) |
| WEB-132 | Print button prints menu on every page | /plan/maps/ | Wasted paper | No print style in 2025 theme | Code | S3 | P4 | Larkspur Digital (P. Bradley) | Closed | 2025-12-19 | 2025-12-19 | 0 | 0 | 1 | Closed 1/26, new theme has print styles |
| WEB-133 | Contact form thank-you page blank | /about/contact/ | Blank page after Send | Thank-you page content deleted in page edit. Messages do arrive | Content | S3 | P4 | Bonnie Sanders | In hand | 2026-01-09 | 2026-01-14 | 0 | 0 | 2 | No reports in 2026-02. No fix recorded |
| WEB-134 | Duplicate of WEB-131 | /store/ |   |   |   |   |   |   | Closed | 2025-12-29 | 2025-12-29 | 0 | 0 | 0 | Number used in error |
| WEB-135 | Store picture pages slow to load | /store/prints-posters/; /store/apparel/; /store/books/ | Pages slow, pictures arrive one at a time | Full-size images sent to every screen | Code | S3 | P4 | Larkspur Digital (P. Bradley) | With vendor | 2025-12-12 | 2026-02-15 | 2 | 2 | 9 | Sent to Larkspur 1/5. Still open with Larkspur (R26.01.1 notes, 2/11/26) |
| WEB-136 | Walnut Rim phone number wrong | /visit/walnut-rim/ | Number reaches a private home | Two digits swapped | Content | S2 | P3 | Stephen Crabtree | Closed | 2025-12-22 | 2025-12-22 | 0 | 0 | 1 |   |
| WEB-137 | Year in page footer says 2025 | / | Footer out of date | Year typed by hand in footer | Content | S3 | P4 | Bonnie Sanders | Closed | 2026-01-02 | 2026-01-02 | 0 | 0 | 0 | Noted by staff, no visitor reports |
| WEB-138 | Gift card balance shows zero | /store/gift-cards/ | Balance page shows \$0.00 for a card with money on it | Not known yet. Cards sold at the store registers may not be reaching the website | Not determined | S2 | P3 | Web Administrator (S. Mendoza) | In hand | 2026-01-20 | 2026-01-22 | 0 | 0 | 2 | Asked register supplier 1/23. No reports in 2026-02. No fix recorded |
| WEB-139 | Member numbers beginning with 0 not accepted | /store/cart/; /store/checkout/; /classes/register/; /membership/renew/ | "Member not found" for a right number. No member discount or class price, and renewal cannot go on | member-lookup.js 1.2, live with R26.01 on 1/27/26 (release note 2.1). The field was changed from text to a number, so the first 0 is dropped and five digits or fewer are sent. Older cards begin with 0. Numbers beginning with 1 work | Code | S1 | P1 | Larkspur Digital (P. Bradley) | New | 2026-01-28 | 2026-02-19 | 16 | 14 | 16 | S1: renewal is stopped, and members pay full price. Log since R26.01: all 48 lookups with the first 0 missing failed (40 sessions); all 42 with six digits were found. FW-5183 paid full price with no refund recorded |
| WEB-140 | Body text too pale to read | All pages. Named: /classes/; /classes/reading-the-rocks/; /membership/; /membership/benefits/; /plan/; /store/books/ | Text is too light to read on the cream background, including class details and prices. Low vision visitors shut out | Color setting in the ppa-2026 theme, live with R26.01 on 1/27/26 (release note 1.1). Body text, class details and prices went from #333333 to #9A8F7F on #F7F2E9. Contrast is 2.8 to 1; the usual accessibility minimum (WCAG AA) is 4.5 to 1 | Code | S2 | P2 | Larkspur Digital (P. Bradley) | New | 2026-01-29 | 2026-02-20 | 8 | 8 | 8 | Coded as Code: nothing in the release notes says we asked for this color. If we did, it is Design. HD-2455 is open |
| WEB-141 | Charged twice when Place Order is pressed again | /store/checkout/ | Page seems to hang after Place Order, visitor presses again and gets two orders and two charges | New single-page checkout, live with R26.01 on 1/27/26 (release note 2.2). Payment was confirmed in the background with nothing on screen, and the button could still be pressed, so a second press made a second order | Code | S1 | P1 | Larkspur Digital (P. Bradley) | Fixed | 2026-01-30 | 2026-02-12 | 6 | 5 | 6 | Fixed 2/10/26, R26.01.1 (5.1). Log: 8 pairs before the fix, none in the 35 orders since. Still to check for a refund: 61257/61258 (FW-5197, reported), and three pairs nobody has reported: 61231/61232, 61250/61251, 61274/61275 |
| WEB-142 | Cinder Basin page shows the wrong closing time | /visit/cinder-basin/ | Page says open until 6:00 pm. Visitors arrive to find the store closed at 4:30 | Hours box typed by hand on the Cinder Basin page, last edited 5/22/25. Still shows 6:00 pm. Winter hours are 9:00 to 4:30, 11/1 to 3/31, so it has been wrong since 11/1/25. The hours table on /visit/ is right | Content | S2 | P2 | Stephen Crabtree | New | 2026-01-31 | 2026-02-16 | 6 | 5 | 6 | Wrong before the new site, not caused by it |
| WEB-143 | No shipping options outside the 48 states | /store/cart/; /store/checkout/ | "No shipping options were found" for Alaska, Hawaii and a military address. Order cannot be placed online | WooCommerce shipping zones (Settings &gt; Shipping), entered for R26.01 on 1/27/26 from Retail's rate sheet of 1/9 (release note 2.3). Only the 48 states with DC, and Canada, have a zone. The earlier zones were removed, so AK, HI, PR and military addresses match none | Configuration | S1 | P2 | Web Administrator (S. Mendoza) | New | 2026-02-01 | 2026-02-17 | 5 | 4 | 5 | S1: no way to order online. Log: 10 sessions refused (AK 4, HI 3, PR 1, AE 1, AP 1). Retail confirms we ship to AK and HI (HD-2282). Needed from Stephen Crabtree: rates for AK and HI, and whether we ship to PR and military addresses |
| WEB-144 | Class registration opens and closes seven hours early | /classes/register/; /classes/spring-2026/ and the class pages | Classes full at 9:00 am, the stated opening time. Notify Me message came at 2:00 am. Winter Birds closed on the morning of 2/12, not at 5:00 pm | Scheduler in ppa-field-registration 1.0, live with R26.01 on 1/27/26 (release note 3.2). It reads the Opens and Closes times as UTC, not Arizona time, so every job runs seven hours early. Staff entered the times correctly | Code | S1 | P1 | Larkspur Digital (P. Bradley) | New | 2026-02-02 | 2026-02-12 | 11 | 9 | 11 | Happens again Monday 3/2: opening jobs for FI-2631, 2634, 2637 and 2640 are set to run at 2:00 am, not 9:00. S1: visitors who came at the stated time could not register. Log 2/2: all 12 Night Sky and 14 Reading the Rocks seats went before 9:00. HD-2296 and HD-2309 are open |
| WEB-145 | Register button stays gray on older iPhones, iPads and Macs | /classes/register/ | Every box is filled in and the Register button cannot be pressed | class-registration.js 2.3.0, line 212, live with R26.01 on 1/27/26 (release note 3.1). Safari 15.6 to 16.3 cannot read a pattern on that line, so it appears the script stops and never turns the button on. Safari 16.6 and later, Chrome, Edge and Firefox work. Chrome on an older iPhone fails too | Code | S1 | P1 | Larkspur Digital (P. Bradley) | New | 2026-02-02 | 2026-02-18 | 11 | 10 | 11 | Larkspur lists Safari 15.6 and later as supported. Log: 24 sessions, 2/2 to 2/18. No one registered from an affected version |
| WEB-146 | Newsletter button opens Page Not Found | /classes/sping-2026/ (no such page; should be /classes/spring-2026/) | See the Spring Classes button in the 2/3 newsletter gives Page Not Found | Button address in the 2/3/26 email newsletter, typed as "sping-2026". The page itself is right | External | S2 | P2 | Communications, newsletter (B. Sanders) | Fixed | 2026-02-03 | 2026-02-04 | 6 | 6 | 6 | Fixed 2/5/26, the date set for the corrected edition (HD-2318); B. Sanders to confirm it went. Log: 31 visits to the wrong address, last on 2/4 |
| WEB-147 | Class confirmation emails do not arrive | /classes/register/ | Registered and paid, no confirmation. Resends do not arrive either. One found in junk | Mail records for paintedplateauparks.org. Class confirmations go through a new relay, fieldreg-relay, since R26.01 on 1/27/26 (release note 3.3). Gmail refuses them as unauthenticated; Yahoo and AOL on policy. The relay was to be added to our SPF record and its DKIM key published before launch; it … | Configuration | S2 | P2 | Systems (A. Contreras) | New | 2026-02-03 | 2026-02-16 | 8 | 7 | 8 | A. Contreras to confirm the records; values sent to her 1/14. Log: 42 of 67 confirmations bounced, every one to Gmail (22), Yahoo (14) and AOL (6). Those 42 are on the rosters and may not know it. Store receipts use the primary sender and are not affected. Not WEB-116, which was the primary sender |
| WEB-148 | Main menu does not open by keyboard or on iPad | All pages, screens 1024 px and wider | Keyboard and screen reader visitors cannot open the lists under Visit, Classes and Store. On iPad the list flashes and the page changes | Main menu in the ppa-2026 theme (main-nav.js 3.0 and its CSS :hover rule), live with R26.01 on 1/27/26 (release note 1.2). Panels open only when a pointer rests on the item, and the item itself is now a link. The old menu opened on a click | Code | S2 | P2 | Larkspur Digital (P. Bradley) | New | 2026-02-05 | 2026-02-16 | 5 | 5 | 5 | S2 at least: shuts out visitors with a disability. HD-2396 is open and asked to be told when fixed |
| WEB-149 | One-time gifts taken as monthly | /give/ | Meant to give once, receipt says Monthly | Give form opens with Monthly selected. Set that way in R26.01 on 1/27/26 at the request of Development, 1/12 (release note 2.4). It works as requested | Design | S1 | P2 | Susan Daniels | New | 2026-02-08 | 2026-02-19 | 3 | 3 | 3 | S1: takes money they did not mean to pay. FW-5206 (\$50, 2/8) has no change recorded and needs one before the next charge. Log since R26.01: 6 of 9 gifts monthly. Three of the six have not complained and may not know: 1/29 \$50, 2/3 \$35, 2/13 \$20 |

**Sheet: Feedback**

| Cycle | Item | Channel | Date | Page | Comment | Contact or session | Code | Passed to | Note |
|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | FW-5144 | Widget | 2025-12-29 | /store/ | search for isbn 9780938216049 = 0 results | 68fec101 | WEB-131 |   |   |
| 2026-01 | FW-5145 | Widget | 2025-12-30 | /store/prints-posters/ | Photos load very slowly | 5d0a684d | WEB-135 |   |   |
| 2026-01 | HD-2202 | Ticket | 2025-12-30 |   | Calendar arrived bent, would like another | CT-23248 | NOTWEB | Stephen Crabtree | Replacement sent |
| 2026-01 | PH-026 | Phone | 2025-12-31 | /account/reset-password/ | Reset link "already used". Work email | CT-30503 | WEB-127 |   |   |
| 2026-01 | FW-5146 | Widget | 2026-01-02 | /visit/elden-station/ |   | 9236c467 | NONE |   |   |
| 2026-01 | FW-5147 | Widget | 2026-01-02 | /store/gift-cards/ | Gift card came through within a minute, perfect | 154fe717 | PRAISE |   |   |
| 2026-01 | HD-2212 | Ticket | 2026-01-05 | /membership/renew/ | Renewal receipt shows 2025 as the expiration year. It should be 2027. | CT-46114 | WEB-129 |   |   |
| 2026-01 | PH-027 | Phone | 2026-01-06 | /membership/renew/ | receipt says membership expired 2025, he renewed yesterday | CT-45783 | WEB-129 |   |   |
| 2026-01 | FW-5148 | Widget | 2026-01-06 | /store/apparel/ | Page crawls on my phone | c6db686a | WEB-135 |   |   |
| 2026-01 | FW-5149 | Widget | 2026-01-07 | /classes/ | Will there be a pottery class again? | 8cede114 | NOTWEB | Thuy Price | Spring list goes up 1/27 |
| 2026-01 | FW-5150 | Widget | 2026-01-08 | / |   | a62553bb | NONE |   |   |
| 2026-01 | HD-2218 | Ticket | 2026-01-09 | /about/contact/ | I filled in the contact form and the thank you page was blank. Did you get my message? | CT-35276 | WEB-133 |   |   |
| 2026-01 | FW-5151 | Widget | 2026-01-10 | /store/books/ | why can't I search by author or isbn | a4d313f9 | WEB-131 |   | Author search works. Coded for the ISBN part |
| 2026-01 | FW-5152 | Widget | 2026-01-11 | /plan/fees/ | Clear and simple | fd265a01 | PRAISE |   |   |
| 2026-01 | PH-028 | Phone | 2026-01-12 |   | lost glasses, Red Mesa store | CT-44558 | NOTWEB | Stephen Crabtree |   |
| 2026-01 | FW-5153 | Widget | 2026-01-13 | /store/prints-posters/ | Too slow, left | f19bd77d | WEB-135 |   |   |
| 2026-01 | FW-5154 | Widget | 2026-01-14 | /about/contact/ | blank page after I pressed send | 97a7bcba | WEB-133 |   |   |
| 2026-01 | HD-2227 | Ticket | 2026-01-14 | /account/reset-password/ | The reset link has expired every time, I click within a minute of it arriving. | CT-46092 | WEB-127 |   |   |
| 2026-01 | FW-5155 | Widget | 2026-01-15 | /news/ | hi | ef5d6f35 | NONE |   |   |
| 2026-01 | FW-5156 | Widget | 2026-01-16 | /store/ | Sort by price please | 8550cb46 | IDEA |   |   |
| 2026-01 | HD-2237 | Ticket | 2026-01-16 | /store/ | ISBN search returned nothing, so I have attached my list of titles. I also left a comment on the site. | CT-30718 | WEB-131 |   | Same contact as FW-5157. One person |
| 2026-01 | FW-5157 | Widget | 2026-01-16 | /store/books/ | Searched five ISBNs with no luck | CT-30718 | WEB-131 |   |   |
| 2026-01 | FW-5158 | Widget | 2026-01-18 | /store/kids/ | It's broken | 5531a5c0 | UNCLEAR |   | Nothing in the events log for the session |
| 2026-01 | FW-5159 | Widget | 2026-01-19 | /visit/cinder-basin/ |   | fbf78a6f | NONE |   |   |
| 2026-01 | PH-029 | Phone | 2026-01-20 | /store/prints-posters/ | site slow on the poster pages, gave up and called | CT-28259 | WEB-135 |   |   |
| 2026-01 | HD-2245 | Ticket | 2026-01-20 | /store/gift-cards/ | The balance page shows my gift card as \$0.00, but the store in Elden Station says there is \$25 on it. | CT-16671 | WEB-138 |   |   |
| 2026-01 | FW-5160 | Widget | 2026-01-21 | /plan/trail-conditions/ | Glad this is kept current | d62b4e6f | PRAISE |   |   |
| 2026-01 | FW-5161 | Widget | 2026-01-22 | /store/gift-cards/ | balance says zero, card is new | 02872c0e | WEB-138 |   |   |
| 2026-01 | FW-5162 | Widget | 2026-01-24 | /store/ |   | 1aa31372 | NONE |   |   |
| 2026-01 | PH-030 | Phone | 2026-01-24 |   | price of senior pass | not given | NOTWEB | Frances Adams | Park number given |
| 2026-02 | FW-5163 | Widget | 2026-01-26 | /store/ | typed in an ISBN, 9780938216124, nothing. Found the book by scrolling through 6 pages. | 29df2882 | WEB-131 |   | Log: ISBN search, 0 results |
| 2026-02 | FW-5164 | Widget | 2026-01-26 | /visit/walnut-rim/ | Lovely staff and the page told us just what to bring. Thank you | 65c6a766 | PRAISE |   |   |
| 2026-02 | FW-5165 | Widget | 2026-01-27 | /account/reset-password/ | The reset link says it has already been used. I have clicked it ONCE. | CT-46528 | WEB-127 |   |   |
| 2026-02 | FW-5166 | Widget | 2026-01-27 | /plan/accessibility/ |   | a23b1514 | NONE |   | Rating only |
| 2026-02 | FW-5167 | Widget | 2026-01-28 | /store/checkout/ | It says my member number isn't found. I have been a member since 2006! No 15% off. | CT-14778 | WEB-139 |   | Log: lookup not found, number sent without its first 0. Same contact as HD-2265. One person |
| 2026-02 | FW-5168 | Widget | 2026-01-28 | /plan/maps/ | Cinder Basin trail map = page not found | CT-47107 | WEB-109 |   | Log: 404 on the map file |
| 2026-02 | FW-5169 | Widget | 2026-01-28 | / | New site looks great. Love the photos | 1558919b | PRAISE |   |   |
| 2026-02 | FW-5170 | Widget | 2026-01-29 | /classes/ | Who picked pale gray letters on a cream page? I have good eyes and I can't read the class details. | c4039cfe | WEB-140 |   |   |
| 2026-02 | HD-2265 | Ticket | 2026-01-29 | /store/checkout/ | I left a comment on the site yesterday as well. My order went through at full price because the checkout would not accept my member number. Card number is 031562, and I'm paid up through September. Please refund the 15%. | CT-14778 | WEB-139 |   | Refunded \$7.22 on order 61220. Same contact as FW-5167. One person |
| 2026-02 | HD-2271 | Ticket | 2026-01-29 |   | I left a blue rain jacket on the bench outside the store on Sunday. Has anyone turned it in? | CT-26458 | NOTWEB | Stephen Crabtree | Description passed to the store |
| 2026-02 | FW-5171 | Widget | 2026-01-29 | /store/books/ |   | 228c9e61 | NONE |   | Rating only |
| 2026-02 | HD-2274 | Ticket | 2026-01-30 | /store/checkout/ | Last night I bought two books and my bank shows the same amount twice. I have two confirmation emails with different order numbers, 61224 and 61225. I only wanted one set. The page didn't change after I pressed the button, so I pressed it again. | CT-17336 | WEB-141 |   | 61225 voided. Same contact as PH-036. One person |
| 2026-02 | FW-5172 | Widget | 2026-01-30 | /membership/renew/ | Tried to renew and it tells me there is no member with that number. The number is right off my card 027419. | CT-35831 | WEB-139 |   | Log: lookup not found, number sent without its first 0. Same contact as PH-035. One person |
| 2026-02 | PH-031 | Phone | 2026-01-30 |   | Says the new website is very handsome, wanted us to tell somebody | not given | PRAISE |   |   |
| 2026-02 | FW-5173 | Widget | 2026-01-30 | /about/ | A page saying who runs which store would be useful, with a direct phone number for each | 3044b9d4 | IDEA |   |   |
| 2026-02 | FW-5174 | Widget | 2026-01-31 | /plan/maps/ | none of the pdf maps open from my phone, tried three | de1a9bb6 | WEB-109 |   | Log: 404 on all three map files |
| 2026-02 | FW-5175 | Widget | 2026-01-31 | /visit/cinder-basin/ | Your page says open until 6. We got there at 4:50 and the store was dark. | CT-23703 | WEB-142 |   |   |
| 2026-02 | FW-5176 | Widget | 2026-02-01 | /store/prints-posters/ | took forever to load, pictures come in one at a time | 6117a4f4 | WEB-135 |   |   |
| 2026-02 | PH-032 | Phone | 2026-02-01 | /visit/cinder-basin/ | drove to C. Basin last night, web page said 6, closed. Also could not get the trail map off the maps page, "not found" | CT-10898 | WEB-142 |   | Hours part. Map part is on the next line |
| 2026-02 | PH-032b | Phone | 2026-02-01 | /plan/maps/ | drove to C. Basin last night, web page said 6, closed. Also could not get the trail map off the maps page, "not found" | CT-10898 | WEB-109 |   | Map part. Map mailed |
| 2026-02 | FW-5177 | Widget | 2026-02-01 | /store/cart/ | No shipping options were found for my address. I am in Anchorage. You have shipped to me before. | CT-27878 | WEB-143 |   | Log: no shipping method, AK. Same contact as HD-2282. One person |
| 2026-02 | FW-5178 | Widget | 2026-02-01 | /membership/ | the type is too faint, had to highlight it with the mouse to read the benefits | 2f163638 | WEB-140 |   |   |
| 2026-02 | FW-5179 | Widget | 2026-02-02 | /classes/spring-2026/ | The page says registration opens at 9 am today but it was already open when I got up at 6. Got my spot, but is that fair to everybody else? | CT-31464 | WEB-144 |   | Log: opening job ran at 2:00 am |
| 2026-02 | HD-2282 | Ticket | 2026-02-02 | /store/cart/ | I tried the store again this morning and it still says no shipping options were found for Anchorage, AK 99504. I would like the geology map set before my trip in March. | CT-27878 | WEB-143 |   | Order taken by phone. Retail confirms AK and HI. Same contact as FW-5177. One person |
| 2026-02 | FW-5180 | Widget | 2026-02-02 | /classes/night-sky-photography/ | It is 9:02 and Night Sky Photography is FULL. Registration opened at 9:00. How?? | CT-35461 | WEB-144 |   | Log: refused, class full. Same contact as HD-2285. One person |
| 2026-02 | FW-5181 | Widget | 2026-02-02 | /classes/reading-the-rocks/ | Logged in at nine on the dot and no seats left. Did you sell them ahead of time? | c451f611 | WEB-144 |   | Log: refused, class full |
| 2026-02 | HD-2285 | Ticket | 2026-02-02 | /classes/night-sky-photography/ | Your website and the January postcard both say registration opens Monday February 2 at 9:00 am. I was on the page at 8:55 and refreshing. At 9:01 I got as far as the form and it said class full. Please explain. | CT-35461 | WEB-144 |   | Opening job ran at 2:00 am. Same contact as FW-5180. One person |
| 2026-02 | PH-033 | Phone | 2026-02-02 | /classes/night-sky-photography/ | On at 9 sharp, Night Sky full. Wants to know who got in and how | CT-30523 | WEB-144 |   | Number taken for Thuy Price |
| 2026-02 | FW-5182 | Widget | 2026-02-02 | /classes/register/ | Filled in everything twice and the Register button stays gray. Wildflower Walks, one person. | CT-17107 | WEB-145 |   | Log: class-registration.js error for the session. Same contact as HD-2291. One person |

… (115 more rows in the original file)

**Sheet: Cycles**

| Cycle | From | To | Items received | Review completed | Completed by |
|---|---|---|---|---|---|
| 2025-12 | 2025-11-03 | 2025-11-30 | 48 | 2025-12-02 | S. Mendoza |
| 2025-13 | 2025-12-01 | 2025-12-28 | 57 | 2025-12-30 | S. Mendoza |
| 2026-01 | 2025-12-29 | 2026-01-25 | 30 | 2026-01-27 | S. Mendoza |
| 2026-02 | 2026-01-26 | 2026-02-22 | 141 | 2026-02-24 | S. Mendoza |
