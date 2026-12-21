# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LotPin-2.3.1-test-results.xlsx

[Open the file](output/LotPin-2.3.1-test-results.xlsx) · Excel workbook, 196 KB

**Sheet: Decision**

| LotPin 2.3.1 for the Find a Shop page |   |   |   |
|---|---|---|---|
| Tested with Sauratown's own page, shop list and mailing ZIPs under WS-014 rev. 6 |   |   |   |
| Not accepted. Don't put LotPin 2.3.1 on the page, and hold off on buying it. |   |   |   |
| Why |   |   |   |
| 1 | It leaves out the closest shops. At the 25-mile start, 60 of the 78 mailing ZIPs get the wrong list. That is 92,590 of the 123,294 cards. For 29 ZIPs (42,174 cards) the very closest shop is missing. Somebody who scans a 27405 card isn't shown East Bessemer, 1.5 miles away; the list starts with … |   |   |
| 2 | Holidays land a day early. At 10 AM on Thanksgiving, 22 of your 27 shops say "Open now". On Christmas and New Year's Day all 27 do. The day before each holiday, every shop says closed. This is the locked-door problem from last year. (D3) |   |   |
| 3 | A doctored link can change what your page says. Anyone could send out a link to your real web address that shows their own message and phone number, or sends the visitor to another site. That alone rules it out on our servers. (D1) |   |   |
| 4 | Some visitors can't use all of it. People who use a keyboard can't see where they are or open a shop's hours, and the miles and "Closed now" are in gray that is too pale to read easily. (D4, D5, D6) |   |   |
| There are also three smaller faults: one shop's phone link, a list that can lag behind a new ZIP, and service names cut off in the menu. (D7, D8, D9) |   |   |   |
| What worked |   |   |   |
| Miles, open and closed times on ordinary days, results showing straight from the QR link, the coupon code on the Book buttons, directions, hiding Graham and West Wendover, the note for a bad ZIP, and hours changes by spreadsheet. Every mailing ZIP gets at least one shop. |   |   |   |
| Not tested: Safari on an iPhone, a call from an actual phone, your booking page picking up the code, and a screen reader. I didn't have those here. None of them would change the decision, but they need doing before any version goes live. |   |   |   |
| What I'd do next |   |   |   |
| 1 | Send LotPin the "Defects for LotPin" tab. Ask when a fixed version will be out, and ask them to extend the free copy past September 25. Copy that tab into its own file first: the other tabs show your card counts. |   |   |
| 2 | Don't pay the \$349 until a fixed version has passed. This decision covers 2.3.1 only, and a new version has to be tested again. |   |   |
| 3 | Line up a backup for October 5. If no fixed version has passed by Monday, September 28, I suggest a plain list on the page: all 27 open shops with address, hours, phone and a Book link that carries FALL26. The QR link stays the same either way, so card printing doesn't have to wait. |   |   |
| Could we work around the faults ourselves? |   |   |   |
| Only some. Writing closed dates as 11/26/2026 fixes the holidays. Telling LotPin to show up to 99 shops puts the closest first, but then some ZIPs list as many as 16 shops instead of five. No setting stops the doctored link, and our rules don't allow changing their code to make it pass. So the … |   |   |   |
| Two questions for you |   |   |   |
| 1 | Should Truck &amp; Fleet in Collinsville be in this finder? Your sheet lists it for commercial tires and fleet work, not regular tires, and it is among the five closest for seven ZIPs around Martinsville and Eden. |   |   |
| 2 | Is a shop missing from the list? The numbers run 101 to 130 but skip 122. I tested the 29 rows you sent. |   |   |
| Every need and check at a glance |   |   |   |
| 61 tests: 38 passed, 19 failed, 4 not run. A line fails if any of its tests failed. Details are in the Tests tab. |   |   |   |
| No. | What it covers | Result | What we found |
| W1 | Five closest shops, closest first | Fail | Wrong for 60 of 78 ZIPs (D2) |
| W2 | Switch between 10, 25 and 50 miles | Fail | Menu works; lists can be wrong (D2, D8) |
| W3 | Miles within half a mile | Pass | Off by 0.13 at most |
| W4 | QR link opens with results | Pass | Yes for all 78. Which shops it lists is W1 |
| W5 | Coupon code follows to booking | Fail | Code carries correctly, but the East Bessemer button you asked for is missing (D2) |
| W6 | Open now, opens next | Pass | Right on all ordinary days tested |
| W7 | Holidays | Fail | One day early (D3) |
| W8 | Tap to call, directions | Fail | All fine except the Collinsville phone link (D7) |
| W9 | Hide closed and coming shops | Pass | Graham and West Wendover never show |
| W10 | Friendly note with main number | Pass | Yes, and ZIP+4 works |
| W11 | A shop for every mailing ZIP | Pass | Yes, all 78 |
| W12 | Update by spreadsheet | Fail | Hours changes work; a shop added at the bottom often won't show (D2) |
| W13 | Pick a service (nice to have) | Fail | Filters correctly, but misses closer shops (D2) |
| W14 | Use my location (nice to have) | Fail | Works, but misses closer shops (D2) |
| H1 | Files are genuine | Pass | Checksums match |
| H2 | License | Pass | Covers live and staging; Sauratown must be the buyer |
| H3 | Weight | Pass | 15.5 KB of 75 KB allowed |
| H4 | Content security policy | Pass | Works with the page's policy unchanged |
| H5 | Outside calls | Pass | None with telemetry turned off |
| H6 | Clean console | Pass | No errors or warnings |
| H7 | Visitor input | Fail | Code in the link or ZIP box becomes part of the page (D1) |
| H8 | Accessibility | Fail | Focus, Show hours and contrast fail (D4, D5, D6) |
| H9 | Screen sizes | Fail | Page fits; some service names are cut off (D9) |
| H10 | Missing data | Pass | Useful message with the main number |
| H11 | Good neighbor | Pass | Rest of the page unchanged |

**Sheet: Tests**

| Tests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| W numbers are Cheryl's needs, H numbers are the WS-014 host checks, D numbers are in the Defects for LotPin tab. Settings and method are in the Setup tab. |   |   |   |   |   |   |
| Test no. | Covers | What was done, with what input | Expected | Actual | Result | Defect |
| 1 | W1 | Searched each of the 78 mailing ZIPs at 25 miles and compared the list with the five closest shops worked out separately from the spreadsheet (ZIP results tab). | All 78 lists match: the right five, closest first, or fewer if fewer are in range. | 18 match, 60 do not. In 29 of the 60 the very closest shop is missing. | Fail | D2 |
| 2 | W1 | ZIPs with five or fewer shops in range at 25 miles. Example: 24541 Danville. | Only the shops in range. 24541: Danville 2.2, Eden 17.7, Reidsville 20.5, Martinsville 24.9. | Right shops in the right order for every ZIP with five or fewer in range. 24541 lists those four. | Pass |   |
| 3 | W2 | Searched all 78 ZIPs at 10 miles. | The right shops for each ZIP, or the no-shop note. | 77 of 78 right. 27407 Greensboro has six shops in range and drops Randleman Rd, the second closest at 4.3 miles. | Fail | D2 |
| 4 | W2 | Searched all 78 ZIPs at 50 miles. | The right five for each ZIP. | 4 of 78 right. | Fail | D2 |
| 5 | W2 | Switched the distance menu between 25, 10 and 50 after a search. | The list refreshes and its heading shows the new distance. | It does, without pressing Find shops again. | Pass |   |
| 6 | W2 | Opened the 27405 link, typed 24541 over the ZIP, then changed the distance to 10 miles without pressing Find shops. | Danville shops, or no list until Find shops is pressed. | The box says 24541 but the list is still Greensboro shops for 27405. Pressing Find shops corrects it. | Fail | D8 |
| 7 | W3 | Compared every distance shown in the 234 searches above (78 ZIPs at 10, 25 and 50 miles) with a separate straight-line calculation (WGS84 earth model). | Within 0.5 mile. | Largest difference 0.13 mile. | Pass |   |
| 8 | W4 | Opened /find-a-shop/?zip=ZIP&amp;c=FALL26 for all 78 ZIPs. | Results are already showing, at 25 miles, with nothing to press. | They are, for all 78. The link gives the same list as typing the ZIP, so the W1 fault shows here too. | Pass |   |
| 9 | W4 | Opened the link with a ZIP+4: ?zip=27405-1234&amp;c=FALL26. | Same results as 27405. | Same results. | Pass |   |
| 10 | W5 | Opened ?zip=27405&amp;c=FALL26 and looked for the East Bessemer Book button. | East Bessemer is listed first and its button goes to /book/?shop=111&amp;c=FALL26. | East Bessemer is not in the list, so there is no button to press. | Fail | D2 |
| 11 | W5 | Same link, switched to 10 miles so East Bessemer appears, and pressed its Book button. | /book/?shop=111&amp;c=FALL26 | /book/?shop=111&amp;c=FALL26 | Pass |   |
| 12 | W5 | Checked all 372 Book buttons shown across the 78 links, then typed a different ZIP on the same visit. | Each button has its own shop number and FALL26, and the code survives a new search. | All 372 correct. The code carries through a new search. | Pass |   |
| 13 | W5 | Checked that the booking page itself picks up the shop and the code. | Booking form opens with both filled in. | Not run: the booking page was not in the files. The finder sends the right address. | Not run |   |
| 14 | W6 | Two normal weeks, October 5 to 18, 2026, all 27 active shops, every 15 minutes plus the minute before each half hour (54,432 checks). | Open or closed, closing time and next opening all match the spreadsheet. | All match. | Pass |   |
| 15 | W6 | The week the clocks change, October 31 to November 7, 2026, same method (31,104 checks). | All match the spreadsheet. | All match. | Pass |   |
| 16 | W6 | Opened the page itself at 7 set times, among them Tuesday 5:45 PM for 27292, Saturday 12:15 PM for 27006, and Sunday 11:00 AM for 24112. | 27292 on Tuesday: Lexington closed, opens Wed 7:00 AM; the others open until 6:00 PM. Other times per the spreadsheet. | All shown shops correct at all 7 times. | Pass |   |
| 17 | W7 | Thanksgiving, Thursday, November 26, 2026, 10:00 AM, all 27 shops. | All 27 closed. | 22 of 27 say "Open now". | Fail | D3 |
| 18 | W7 | The day before Thanksgiving, Wednesday, November 25, 10:00 AM. | All 27 open. | All 27 say closed. 22 of them say "opens Thu", which is Thanksgiving. | Fail | D3 |
| 19 | W7 | The Friday after, November 27, 10:00 AM. Madison, Eden, Lexington, Yadkinville and Collinsville are closed that day. | Those five closed, the other 22 open. | All 27 say "Open now". | Fail | D3 |
| 20 | W7 | Christmas Day and New Year's Day, 10:00 AM, and the day before each. | All 27 closed on the holiday, all 27 open the day before. | All 27 open on the holiday, all 27 closed the day before. | Fail | D3 |
| 21 | W8 | Checked the phone link for the 26 active shops with a plain 10-digit number. | Link dials the number in the spreadsheet. | All 26 correct. | Pass |   |
| 22 | W8 | Checked the phone link for Collinsville, 276-555-0129 ext. 4. | Link dials 276-555-0129. | Link dials 276-555-01294. The extension is run onto the number. | Fail | D7 |
| 23 | W8 | Checked the Directions link for all 27 active shops. | Opens Google Maps directions to the street address in the spreadsheet. | Every link carries the right address. | Pass |   |
| 24 | W8 | Tapped a number and a Directions link on an actual phone. | The call starts; the map opens at the shop. | Not run: no phone and no internet on the test machine. The link addresses were checked instead. | Not run |   |
| 25 | W9 | Looked for Graham (temp\_closed) and West Wendover (coming\_soon) in all 234 searches. | Neither appears. | Neither appears. | Pass |   |
| 26 | W10 | Typos: 2740, 27045x, ABCDE, 27O05 (letter O), 27405 1234 (space), 00000, and an empty box. | A friendly note with 336-555-0100. | "We don't recognize the ZIP code ..." plus our line with 336-555-0100, tap-to-call. The empty box gets the same note with empty quotes. | Pass |   |
| 27 | W10 | ZIPs we don't mail to: 28202 and 27499 typed, 99999 in the link. | A friendly note with 336-555-0100. | Same note, number included. | Pass |   |
| 28 | W10 | No shop in range: 27016, 27233, 27283, 27298 and 27326 at 10 miles. | A note saying so, with 336-555-0100. | "No shops within 10 miles." plus the number. | Pass |   |
| 29 | W10 | ZIP+4 typed as 27405-1234 and 274051234; spaces around 27405. | Works the same as 27405. | Works the same. | Pass |   |
| 30 | W11 | All 78 mailing ZIPs at 25 miles. | At least one shop each. | At least one shop for all 78. Fewest is 24586 Ringgold, with one. | Pass |   |
| 31 | W12 | Changed Danville to 9:00-19:30 in a copy of the spreadsheet, nothing else. | Page shows the new hours. | "Open now, until 7:30 PM". | Pass |   |
| 32 | W12 | Opened the shop list in a spreadsheet program, saved it as a workbook, saved that back to CSV and searched all 78 ZIPs. | Same results as the original file. | Same for all 78. | Pass |   |
| 33 | W12 | Added a made-up shop near Danville as the last row. | It appears for 24540. | It appears, first in the list. | Pass |   |
| 34 | W12 | Changed West Wendover to active, as you will in November, and searched all 78 ZIPs at 25 miles. | It is among the five closest for 23 ZIPs and the closest of all for 27282 and 27409. | It appears for none of them, because it is the last row of the sheet. | Fail | D2 |
| 35 | W13 | Picked each of the 8 services for all 78 ZIPs. | Only shops that do that service. | No shop without the service was ever listed. | Pass |   |
| 36 | W13 | Same searches, checked for the five closest shops that do it. | The right five for each ZIP. | Wrong for 55 to 60 ZIPs on Alignment, Brakes, NC Inspection, Oil Change and Tires. Right on Commercial Tires, Fleet Service and VA Inspection. | Fail | D2 |
| 37 | W14 | "Use my location" with the browser placed in Danville. | Danville, Eden, Reidsville, Martinsville. | Those four, in order. | Pass |   |
| 38 | W14 | "Use my location" with the browser placed in 27405. | East Bessemer first. | East Bessemer is missing, same as typing the ZIP. | Fail | D2 |
| 39 | W14 | "Use my location" with permission refused. | A useful message. | "We couldn't get your location. Try a ZIP code instead." plus the number. | Pass |   |
| 40 | H1 | Computed SHA-256 for lotpin.js and lotpin.css and compared them with SHA256SUMS. | Both match. | Both match. The list came inside the same zip, so this shows the files are intact, not independently who made them. | Pass |   |
| 41 | H2 | Read LICENSE.txt. | Allows the live site and our staging copy, with us as host. | Yes: one public site, staging copies are free, and a service provider may host it. The license belongs to the site owner, so Sauratown has to be the buyer. The free copy may not go on a public page. | Pass |   |
| 42 | H3 | Added up the JavaScript and CSS. There are no fonts. | 75 KB or less. | 15.5 KB (14,046 + 1,838 bytes). | Pass |   |
| 43 | H4 | Ran the page with its own security policy, unchanged. The start-up code went in its own file. | Works with the policy as is. | Works. | Pass |   |
| 44 | H5 | Recorded every request during 78 searches and 78 link visits, with telemetry: false. | No requests to other hosts. | None. | Pass |   |
| 45 | H5 | Repeated with telemetry left on, which is how it comes. We would not use this setting. | The page policy stops the call. | It tries to send our host name to usage.lotpin-locator.com. The policy blocks it and an error lands in the console, so telemetry has to be off. | Pass |   |
| 46 | H6 | Watched the console on load, a search with results (27405), and searches without (28202; 27233 at 10 miles). | No errors or warnings. | None. | Pass |   |
| 47 | H7 | Opened links with web page code in place of the ZIP. Exact inputs are in D1. | Shows as plain text. | The code becomes part of the page. A made-up heading and phone number appeared, and one link sent the visitor to another address. | Fail | D1 |
| 48 | H7 | Typed &lt;h1&gt;HI in the ZIP box. | Shows as plain text. | Shows as a large heading. | Fail | D1 |
| 49 | H7 | Put code in the coupon part of the link: c="&gt;&lt;b&gt;X&amp;y=1. | Stays plain text inside the Book address. | Stays plain text. | Pass |   |
| 50 | H8 | Used the form with the keyboard only: ZIP, distance, service, Find shops. | All work. | All work. | Pass |   |
| 51 | H8 | Tried to open "Show hours" with the keyboard. | Tab reaches it and Enter opens it. | Tab skips it. It only works with a mouse or a tap. | Fail | D5 |
| 52 | H8 | Tabbed through the page and compared pictures of each control with and without focus. | A visible outline on every control. | None on the menus, buttons or links in the finder. The ZIP box shows only the text cursor. The site's own outline still shows in the page header. | Fail | D4 |
| 53 | H8 | Checked labels on the form fields. | Every field has one. | ZIP code, Within and Service are all labeled. | Pass |   |
| 54 | H8 | Measured contrast of all finder text. | At least 4.5:1. | 2.8:1 for the miles and for "Closed now ...". Everything else is 6.3:1 or better. | Fail | D6 |
| 55 | H8 | Checked that the results area is marked up to be announced. | Marked as a live region that is on the page before a search. | role="status" and aria-live="polite", present before a typed search. | Pass |   |
| 56 | H8 | Listened with an actual screen reader. | Results are read out, including on a QR link. | Not run: none on the test machine. Worth doing on the next version, because on a QR link the area and its text arrive together. | Not run |   |
| 57 | H9 | Loaded results, the not-recognized note and the empty form at 360, 768 and 1280 pixels wide, hours open. | No sideways scrolling, nothing outside the page. | None at any width. | Pass |   |

… (4 more rows in the original file)

**Sheet: Defects for LotPin**

| LotPin Locator 2.3.1: defects found in testing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Version: 2.3.1, files as delivered (checksums match SHA256SUMS). Browser: Chrome for Testing 158.0.8127.88 on Ubuntu 24.04, time zone America/New\_York. |   |   |   |   |   |   |   |
| Settings: radius 25, radiusOptions \[10, 25, 50\], maxResults 5, services true, geolocate true, zipParam 'zip', passParams \['c'\], bookUrl '/book/?shop={id}', telemetry false, helpText with our phone number. |   |   |   |   |   |   |   |
| Our data: 27 active shops and 78 ZIPs. The steps below use your own example folder (example/index.html on a local web server), so you can repeat them without our files. |   |   |   |   |   |   |   |
| No. | Severity | What is wrong | Steps and exact input | What should happen | What happens | How far it reaches | Where it looks to be |
| D1 | Critical | Text in the ZIP box or the ?zip= address is put on the page as HTML. | 1. Open example/index.html?zip=&lt;h2&gt;Our%20number%20has%20changed&lt;/h2&gt;<br>2. Open example/index.html?zip=&lt;img%20src=x%20onerror="document.title='RAN'"&gt;<br>3. Open example/index.html?zip=&lt;meta%20http-equiv="refresh"%20content="0;url=https://example.com/"&gt;<br>4. Type … | The text appears as plain characters inside the "We don't recognize the ZIP code" message. | 1. A real heading appears on the page.<br>2. The script runs and the tab title changes to RAN.<br>3. The visitor is sent to the other address. (Our test machine has no internet, so we used a second local address in place of example.com.)<br>4. A real heading appears. | Every page that uses LotPin with zipParam on, which is the default. Our page's security policy blocked the script in step 2, but not the false content or the redirect. | dist/lotpin.js line 319: searchZip passes raw to message(), which sets innerHTML (line 312), without esc(). |
| D2 | Major | When more shops are in range than maxResults, the closest ones are left out. | 1. In example/index.html add maxResults: 2 to the options.<br>2. Search 28025 at 25 miles.<br>On our page: maxResults 5, ZIP 27405, 25 miles. | Corner Cup Concord (3.9 miles) first, then Corner Cup Plaza (18.9).<br>Ours: shops at 1.5, 5.1, 6.1, 8.2 and 15.0 miles. | Corner Cup Plaza (18.9) and Corner Cup Downtown (20.3). Concord is missing.<br>Ours: shops at 5.1, 8.2, 16.5, 18.3 and 22.7 miles. | Any search with more matches than maxResults. For us: 60 of 78 ZIPs at 25 miles, 74 at 50, 1 at 10. The closest shop of all is missing for 29 ZIPs at 25 miles. Also affects the service menu, "Use my location" and shops added at the end of the file. A very high maxResults avoids it but lists every … | dist/lotpin.js line 188: findNear stops at the first maxResults matches in file order, then sorts. It needs to sort first and cut after. |
| D3 | Major | closed\_dates take effect one day early in US time zones. | 1. Set the computer to America/New\_York.<br>2. In example/index.html add now: function () { return new Date(2026, 11, 25, 10, 0); }<br>3. Search 28202. The example file has closed\_dates 2026-12-25.<br>4. Change the date to new Date(2026, 11, 24, 10, 0) and repeat. | December 25: closed.<br>December 24: open until 6:00 PM. | December 25: "Open now, until 6:00 PM".<br>December 24: "Closed now, opens Fri 6:30 AM". | Every shop and every closed date, for visitors in New York and Los Angeles time; correct with the computer on UTC. Two closed dates in a row (2026-11-26;2026-11-27) both move a day. The "opens next" text is also wrong the evening before. Dates written 11/26/2026 work, but your README gives … | dist/lotpin.js line 100: new Date("2026-12-25") is midnight UTC, which is the evening before in the US. |
| D4 | Major | Keyboard focus is invisible. | 1. Open example/index.html and search 28202.<br>2. Press Tab through the form and the results. | A visible outline on whichever control has focus. | No change on the menus, buttons or links. The ZIP box shows only the text cursor. | Every control in the widget. It also overrides a focus style set by the host page, as ours does. | dist/lotpin.css line 4: outline: none on :focus, with nothing in its place. |
| D5 | Major | "Show hours" can't be used from the keyboard. | 1. Search 28202.<br>2. Press Tab through the first result. | Tab stops on "Show hours" and Enter or Space opens it. Screen readers hear a button and whether it is open. | Tab goes from the phone number to Directions. "Show hours" is skipped. | Every result. Weekday, Saturday and Sunday hours appear nowhere else in the widget. | dist/lotpin.js line 375: it is a span with a click handler, not a button. |
| D6 | Major | The miles and the "Closed now" line are too pale. | 1. Search 28202 and look at the miles.<br>2. For the closed line, add now: function () { return new Date(2026, 9, 6, 22, 0); } and search again. | Text contrast of at least 4.5:1. | 2.8:1 (#9A9A9A on white). | The miles on every result, and the status line on every closed shop. | dist/lotpin.css: .lp-miles and .lp-closed. |
| D7 | Minor | A phone extension is run onto the tap-to-call number. | 1. In example/locations.csv change the first phone to 704-555-0111 ext. 4<br>2. Search 28202 and look at the first phone link. | The link dials 704-555-0111, with or without the extension as a separate part. | The link is tel:+170455501114, one digit too many. | Any location with an extension; one of our 27. The number on screen is right, so a visitor can dial it by hand. | dist/lotpin.js line 374: every non-digit is removed and the rest is joined. |
| D8 | Minor | Changing the distance or service after typing a new ZIP keeps the old ZIP's results. | 1. Search 28202.<br>2. Type 28025 over it. Don't press Find shops.<br>3. Change Within to 10 miles. | Results for 28025 (Concord), or no new list until Find shops is pressed. | The box says 28025 but the list shows Downtown and Plaza, for 28202. Nothing on the page says which ZIP the list is for. | Any visitor who changes the ZIP and then a menu. Pressing Find shops corrects it. | dist/lotpin.js lines 296 to 298: the change handler reuses the last point. |
| D9 | Minor | Longer service names are cut off in the closed Service menu. | 1. Use a services value of Commercial Tires, NC Inspection or Fleet Service in the locations file.<br>2. Set the window to 768 pixels wide and pick it. Our content column is 728 pixels wide at that size. | The chosen service can be read in full. | "Commercial" and "NC Inspectio". At 1280 wide (820-pixel column) "Commercial Tires" still loses its end. It fits at 360. | Tablet and desktop widths. The full name shows when the menu is open. Seen with two fonts, Inter and Liberation Sans (same widths as Arial). | dist/lotpin.css: .lp-field has a 130-pixel base width, and the two buttons share the same row. |
| Severity |   |   |   |   |   |   |   |
|   | Critical | Lets someone outside put content on the page or run code in it, exposes data, or takes the page down. |   |   |   |   |   |
|   | Major | A must-have or a host check fails for ordinary visitors. |   |   |   |   |   |
|   | Minor | Wrong, but limited to a rare case or with an easy way around it for the visitor. |   |   |   |   |   |
| Pictures, from our page |   |   |   |   |   |   |   |
| D1. Address ends in ?zip=&lt;h2&gt;Our number has changed&lt;/h2&gt;&lt;p&gt;Call &lt;a href="tel:+19995550199"&gt;999-555-0199&lt;/a&gt; to claim your \$60&lt;/p&gt; |   |   |   | D2. ?zip=27405. The closest shop, East Bessemer at 1.5 miles, is missing. |   | D3. ?zip=27101 at 10:00 AM on Thanksgiving, November 26, 2026. Every shop is closed that day. |   |

**Sheet: ZIP results**

| What each mailing ZIP gets from the QR link, at 25 miles |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Right list: 18 of 78 ZIPs. Wrong list: 60 ZIPs, 92,590 of 123,294 cards. Closest shop missing: 29 ZIPs, 42,174 cards. |   |   |   |   |   |   |   |
| Shops are by city or street, with straight-line miles. "Should show" is worked out from the shop list, not from LotPin. |   |   |   |   |   |   |   |
| 27009 Belews Creek: the distances to Madison and University differ by only 0.02 mile, so either order counts as right. Its list is wrong either way. |   |   |   |   |   |   |   |
| ZIP | City | Cards | Shops in range | Should show | LotPin shows | Right list? | Closest shop missing? |
| 27006 | Advance | 863 | 10 | Clemmons 6.4, Mocksville 7.9, Peters Creek 12.9, Lexington 15.0, University 17.0 | Peters Creek 12.9, University 17.0, Kernersville 23.1, King 23.3, North Main 23.7 | No | Yes |
| 27009 | Belews Creek | 1001 | 15 | Walnut Cove 6.0, Kernersville 8.2, Madison 12.4, University 12.5, Battleground 14.9 | Walnut Cove 6.1, Kernersville 8.2, University 12.4, Peters Creek 15.4, King 15.7 | No |   |
| 27012 | Clemmons | 591 | 12 | Clemmons 1.5, Peters Creek 7.7, University 11.7, Mocksville 12.9, Lexington 16.2 | Peters Creek 7.7, University 11.7, Kernersville 18.2, King 18.7, Walnut Cove 24.2 | No | Yes |
| 27016 | Danbury | 1191 | 6 | Walnut Cove 10.1, King 13.5, Madison 13.8, University 19.5, Mount Airy 22.7 | Walnut Cove 10.1, King 13.5, Madison 13.7, University 19.5, Kernersville 23.6 | No |   |
| 27019 | Germanton | 1360 | 9 | Walnut Cove 5.1, King 7.2, University 8.5, Kernersville 13.9, Peters Creek 14.8 | Walnut Cove 5.0, King 7.2, University 8.5, Kernersville 13.9, Peters Creek 14.8 | Yes |   |
| 27021 | King | 697 | 9 | King 0.7, University 9.7, Walnut Cove 12.4, Peters Creek 16.5, Clemmons 17.6 | King 0.7, University 9.8, Walnut Cove 12.4, Peters Creek 16.5, Kernersville 19.8 | No |   |
| 27023 | Lewisville | 564 | 11 | Clemmons 4.8, University 9.1, Peters Creek 9.5, King 13.3, Yadkinville 13.5 | University 9.1, Peters Creek 9.5, King 13.4, Kernersville 19.2, Walnut Cove 21.3 | No | Yes |
| 27025 | Madison | 516 | 11 | Madison 0.7, Walnut Cove 10.9, Eden 15.2, Reidsville 17.4, Battleground 19.8 | Madison 0.7, Walnut Cove 10.9, Kernersville 20.2, King 22.2, University 23.2 | No |   |
| 27027 | Mayodan | 420 | 10 | Madison 2.0, Walnut Cove 12.5, Eden 13.8, Reidsville 17.2, Martinsville 19.4 | Madison 2.0, Walnut Cove 12.5, Kernersville 22.1, King 23.4, University 24.9 | No |   |
| 27028 | Mocksville | 1202 | 6 | Mocksville 0.7, Clemmons 12.8, Yadkinville 16.0, Lexington 19.6, Peters Creek 19.9 | Mocksville 0.7, Clemmons 12.8, Lexington 19.5, Peters Creek 19.9, University 23.1 | No |   |
| 27030 | Mount Airy | 1505 | 2 | Mount Airy 1.0, King 21.2 | Mount Airy 1.0, King 21.2 | Yes |   |
| 27040 | Pfafftown | 972 | 9 | University 5.1, King 7.4, Clemmons 9.8, Peters Creek 10.0, Walnut Cove 15.7 | University 5.1, King 7.4, Peters Creek 10.0, Walnut Cove 15.7, Kernersville 16.9 | No |   |
| 27041 | Pilot Mountain | 500 | 5 | Mount Airy 10.0, King 10.7, University 19.7, Walnut Cove 19.9, Yadkinville 20.8 | Mount Airy 10.0, King 10.7, University 19.7, Walnut Cove 19.8, Yadkinville 20.8 | Yes |   |
| 27045 | Rural Hall | 834 | 9 | King 4.6, University 5.1, Walnut Cove 9.8, Peters Creek 12.0, Kernersville 14.6 | King 4.6, University 5.1, Walnut Cove 9.8, Peters Creek 12.0, Kernersville 14.6 | Yes |   |
| 27048 | Stoneville | 1445 | 7 | Madison 7.0, Eden 8.8, Martinsville 14.8, Reidsville 15.4, Collinsville 17.1 | Madison 7.0, Eden 8.8, Reidsville 15.4, Walnut Cove 17.8, Battleground 24.0 | No |   |
| 27051 | Walkertown | 1479 | 14 | Kernersville 6.0, University 7.3, Walnut Cove 8.8, Peters Creek 9.7, King 13.3 | Kernersville 6.0, University 7.3, Walnut Cove 8.8, Peters Creek 9.7, King 13.3 | Yes |   |
| 27052 | Walnut Cove | 1117 | 10 | Walnut Cove 0.9, Madison 10.8, King 12.2, University 13.3, Kernersville 14.4 | Walnut Cove 0.9, King 12.1, University 13.3, Kernersville 14.5, Peters Creek 18.7 | No |   |
| 27055 | Yadkinville | 946 | 7 | Yadkinville 0.3, Mocksville 16.2, Clemmons 16.8, King 19.4, University 20.9 | Clemmons 16.8, King 19.4, University 20.9, Peters Creek 22.8, Mount Airy 24.6 | No | Yes |
| 27101 | Winston-Salem | 733 | 16 | Peters Creek 3.6, University 5.0, Kernersville 8.0, Clemmons 10.5, North Main 13.4 | Peters Creek 3.6, University 5.0, Kernersville 8.0, King 14.0, Walnut Cove 14.3 | No |   |
| 27103 | Winston-Salem | 2334 | 13 | Peters Creek 2.6, Clemmons 5.4, University 6.3, Kernersville 12.9, King 14.6 | Peters Creek 2.6, University 6.3, Kernersville 12.8, King 14.6, Walnut Cove 18.4 | No |   |
| 27104 | Winston-Salem | 916 | 12 | Peters Creek 4.4, University 4.8, Clemmons 5.8, King 12.6, Kernersville 13.6 | Peters Creek 4.4, University 4.8, King 12.6, Kernersville 13.6, Walnut Cove 17.3 | No |   |
| 27105 | Winston-Salem | 2778 | 14 | University 2.8, Peters Creek 6.6, Kernersville 9.1, King 10.8, Walnut Cove 11.3 | University 2.8, Peters Creek 6.6, Kernersville 9.1, King 10.8, Walnut Cove 11.3 | Yes |   |
| 27106 | Winston-Salem | 2005 | 12 | University 1.8, Peters Creek 6.5, Clemmons 9.0, King 9.5, Kernersville 13.1 | University 1.8, Peters Creek 6.5, King 9.5, Kernersville 13.0, Walnut Cove 14.3 | No |   |
| 27107 | Winston-Salem | 2966 | 15 | Peters Creek 4.1, Kernersville 8.1, North Main 9.8, University 9.9, Clemmons 10.9 | Peters Creek 4.1, Kernersville 8.1, University 9.9, Walnut Cove 18.5, King 19.0 | No |   |
| 27127 | Winston-Salem | 3013 | 14 | Peters Creek 2.4, Clemmons 6.9, University 9.2, Kernersville 11.8, North Main 13.6 | Peters Creek 2.5, University 9.3, Kernersville 11.8, King 18.1, Walnut Cove 20.2 | No |   |
| 27203 | Asheboro | 776 | 7 | Asheboro 0.5, South Main 17.8, Thomasville 18.2, Siler City 20.4, Randleman Rd 21.1 | Asheboro 0.5, South Main 17.8, Thomasville 18.2, Gate City Blvd 21.7, North Main 22.4 | No |   |
| 27205 | Asheboro | 717 | 5 | Asheboro 4.1, Thomasville 19.6, South Main 20.4, Siler City 22.3, Lexington 24.8 | Asheboro 4.1, Thomasville 19.6, South Main 20.4, Siler City 22.2, Lexington 24.8 | Yes |   |
| 27214 | Browns Summit | 1014 | 11 | East Bessemer 9.1, Reidsville 9.4, Battleground 10.5, Burlington 13.8, Randleman Rd 13.8 | Reidsville 9.4, Battleground 10.5, Madison 20.5, Eden 20.9, Kernersville 23.3 | No | Yes |
| 27215 | Burlington | 3086 | 8 | Burlington 1.5, Mebane 11.5, East Bessemer 15.7, Randleman Rd 18.1, Battleground 20.8 | Burlington 1.5, East Bessemer 15.6, Battleground 20.8, Gate City Blvd 21.8, Reidsville 22.3 | No |   |
| 27217 | Burlington | 3425 | 6 | Burlington 5.4, Mebane 8.9, East Bessemer 19.3, Reidsville 20.4, Randleman Rd 22.7 | Burlington 5.4, East Bessemer 19.3, Reidsville 20.3, Randleman Rd 22.6, Battleground 23.7 | No |   |
| 27233 | Climax | 557 | 10 | Randleman Rd 10.1, Gate City Blvd 12.6, East Bessemer 13.0, Asheboro 13.6, South Main 16.1 | Gate City Blvd 12.6, East Bessemer 13.0, South Main 16.1, Battleground 17.1, North Main 18.6 | No | Yes |
| 27235 | Colfax | 1620 | 16 | Kernersville 3.7, North Main 7.3, Gate City Blvd 9.5, Battleground 9.8, South Main 11.8 | Kernersville 3.7, Peters Creek 13.9, Walnut Cove 15.2, University 15.4, King 22.4 | No |   |
| 27244 | Elon | 1071 | 7 | Burlington 7.4, Reidsville 14.5, Mebane 14.8, East Bessemer 15.9, Battleground 19.5 | Burlington 7.4, Reidsville 14.5, East Bessemer 15.8, Battleground 19.5, Gate City Blvd 23.0 | No |   |
| 27248 | Franklinville | 1174 | 7 | Asheboro 7.0, Siler City 14.0, Randleman Rd 20.7, South Main 21.4, Gate City Blvd 22.4 | Asheboro 7.0, South Main 21.4, Gate City Blvd 22.4, Thomasville 23.3, East Bessemer 24.1 | No |   |
| 27249 | Gibsonville | 1416 | 7 | Burlington 5.4, East Bessemer 11.4, Randleman Rd 15.1, Battleground 15.7, Reidsville 15.9 | Burlington 5.4, East Bessemer 11.3, Battleground 15.7, Reidsville 15.9, Gate City Blvd 18.3 | No |   |
| 27253 | Graham | 889 | 5 | Burlington 6.6, Mebane 6.8, Siler City 21.0, East Bessemer 21.2, Randleman Rd 23.3 | Burlington 6.6, Mebane 6.8, Siler City 21.1, East Bessemer 21.2, Randleman Rd 23.3 | Yes |   |
| 27260 | High Point | 744 | 13 | South Main 1.3, North Main 3.4, Thomasville 7.4, Gate City Blvd 9.1, Kernersville 11.7 | Gate City Blvd 9.1, Kernersville 11.8, Battleground 14.8, Peters Creek 16.4, University 21.4 | No | Yes |
| 27262 | High Point | 886 | 14 | South Main 2.3, North Main 2.5, Thomasville 7.1, Gate City Blvd 9.9, Kernersville 10.7 | Kernersville 10.8, Peters Creek 15.0, Battleground 15.2, University 20.0, Walnut Cove 24.3 | No | Yes |
| 27263 | Archdale | 1349 | 11 | South Main 2.9, Thomasville 7.1, North Main 7.4, Gate City Blvd 10.5, Randleman Rd 12.5 | Gate City Blvd 10.5, Kernersville 15.8, Battleground 16.8, East Bessemer 17.1, Peters Creek 19.9 | No | Yes |
| 27265 | High Point | 3046 | 14 | North Main 1.6, South Main 5.5, Gate City Blvd 7.6, Kernersville 8.0, Thomasville 10.8 | Kernersville 8.0, Battleground 11.9, Peters Creek 14.8, University 18.7, Walnut Cove 21.3 | No | Yes |
| 27282 | Jamestown | 562 | 13 | Gate City Blvd 4.6, North Main 4.9, South Main 5.5, Randleman Rd 7.9, Battleground 10.3 | Battleground 10.4, Kernersville 11.1, Peters Creek 18.5, University 22.3, Walnut Cove 23.8 | No | Yes |
| 27283 | Julian | 1501 | 11 | Randleman Rd 11.7, East Bessemer 13.6, Gate City Blvd 14.8, Burlington 15.1, Asheboro 15.5 | East Bessemer 13.7, Gate City Blvd 14.7, Battleground 18.4, South Main 19.1, North Main 21.4 | No | Yes |
| 27284 | Kernersville | 3129 | 15 | Kernersville 0.5, North Main 8.7, Peters Creek 10.8, University 11.8, Gate City Blvd 13.0 | Kernersville 0.5, Peters Creek 10.8, University 11.8, Walnut Cove 13.2, King 19.0 | No |   |
| 27288 | Eden | 1929 | 6 | Eden 0.4, Reidsville 11.7, Martinsville 14.3, Madison 15.1, Collinsville 17.7 | Eden 0.4, Reidsville 11.7, Martinsville 14.3, Madison 15.1, Danville 19.0 | No |   |
| 27292 | Lexington | 3095 | 9 | Lexington 2.0, Thomasville 11.2, South Main 17.7, Clemmons 19.6, North Main 19.8 | Lexington 2.0, Thomasville 11.2, South Main 17.6, North Main 19.8, Peters Creek 20.0 | No |   |
| 27295 | Lexington | 3176 | 9 | Lexington 5.6, Thomasville 11.4, Clemmons 12.1, Peters Creek 12.9, Mocksville 16.6 | Peters Creek 12.9, South Main 16.7, North Main 17.0, University 19.6, Kernersville 19.9 | No | Yes |
| 27298 | Liberty | 1421 | 9 | Siler City 11.1, Burlington 16.1, Asheboro 16.4, Randleman Rd 17.5, East Bessemer 19.0 | Asheboro 16.4, East Bessemer 19.0, Gate City Blvd 20.6, Battleground 24.0, South Main 24.2 | No | Yes |
| 27301 | McLeansville | 779 | 10 | East Bessemer 5.5, Randleman Rd 9.6, Burlington 10.0, Battleground 10.1, Gate City Blvd 12.6 | East Bessemer 5.5, Battleground 10.1, Gate City Blvd 12.6, Reidsville 15.8, Kernersville 23.3 | No |   |
| 27302 | Mebane | 1227 | 2 | Mebane 1.8, Burlington 12.3 | Mebane 1.8, Burlington 12.3 | Yes |   |
| 27310 | Oak Ridge | 1247 | 15 | Kernersville 6.7, Battleground 8.8, Gate City Blvd 11.7, Walnut Cove 12.2, North Main 12.2 | Kernersville 6.7, Walnut Cove 12.2, University 16.4, Peters Creek 16.9, King 21.6 | No |   |
| 27313 | Pleasant Garden | 1606 | 11 | Randleman Rd 5.5, Gate City Blvd 7.9, East Bessemer 9.1, Battleground 12.6, South Main 13.0 | Gate City Blvd 7.9, East Bessemer 9.1, Battleground 12.6, North Main 14.7, Kernersville 20.5 | No | Yes |
| 27317 | Randleman | 970 | 11 | Asheboro 6.6, South Main 13.0, Randleman Rd 14.3, Gate City Blvd 15.0, Thomasville 15.6 | Gate City Blvd 15.1, North Main 17.0, East Bessemer 18.6, Battleground 21.2, Kernersville 25.0 | No | Yes |
| 27320 | Reidsville | 3665 | 9 | Reidsville 1.4, Eden 11.0, Madison 17.3, Battleground 18.8, East Bessemer 19.3 | Reidsville 1.4, Eden 11.0, Madison 17.3, Battleground 18.8, East Bessemer 19.3 | Yes |   |
| 27326 | Ruffin | 1304 | 5 | Reidsville 11.2, Danville 11.5, Eden 12.0, Martinsville 23.8, Madison 24.6 | Reidsville 11.2, Danville 11.5, Eden 11.9, Martinsville 23.8, Madison 24.5 | Yes |   |
| 27344 | Siler City | 710 | 3 | Siler City 1.4, Asheboro 19.8, Burlington 24.8 | Siler City 1.4, Asheboro 19.8, Burlington 24.8 | Yes |   |

… (23 more rows in the original file)

**Sheet: Setup**

| Setup |   |
|---|---|
| What was tested, and on what |   |
| Package | LotPin Locator 2.3.1, code unchanged (evaluation copy downloaded August 26, 2026) |
| Browser | Chrome for Testing 158.0.8127.88. No other browser was run. |
| Operating system | Ubuntu 24.04.5 LTS, time zone America/New\_York |
| Page | The staging Find a Shop page with its own security policy, served over http on localhost at /find-a-shop/. Three lines were added: one for the LotPin styles and two for its scripts. |
| Data | sauratown-shops.csv (29 shops, 27 active) and fall-mailing-zips.csv (78 ZIPs), as sent |
| Date and time | Set for each test to the date stated. Where no date is stated, Tuesday, October 6, 2026, 10:00 AM. |
| Driven by | Scripted browser runs (Playwright), with pictures checked by eye |
| Expected results | Worked out separately from the shop list: distances on the WGS84 earth model, hours and closed dates read straight from the sheet. For the long hours runs (W6, W7), LotPin's own search() function was called on the page, then spot-checked on screen. |
| LotPin settings used |   |
| locations | data/sauratown-shops.csv |
| zips | data/fall-mailing-zips.csv |
| radius | 25 |
| radiusOptions | \[10, 25, 50\] |
| maxResults | 5 |
| services | true |
| geolocate | true |
| zipParam | 'zip' |
| passParams | \['c'\] |
| bookUrl | '/book/?shop={id}' |
| bookLabel | 'Book a visit' |
| helpText | Call us at &lt;a href="tel:+13365550100"&gt;336-555-0100&lt;/a&gt; and we will find your shop for you. |
| telemetry | false (the default is true) |
| now, onSearch | left at their defaults |
| If a later version passes: notes for putting it live |   |
| Card counts | Any visitor can download the ZIP file the page uses, and the mailing file includes the number of cards per ZIP. Use a copy with only zip, lat and lng. Tested: same results for all 78 ZIPs. |
| Telemetry | Keep it off. |
| Hours in the spreadsheet | Use 24-hour times such as 7:30-18:00. A row with "7:30 AM-6:00 PM" showed the shop as closed that day, with no warning. |
| New shops | Each new row needs latitude and longitude. A row without them is left out, with no warning. |
| Status changes | West Wendover and Graham show up only after their status is changed to active in a new spreadsheet. |
| No match for a service | If no shop in range does the chosen service, the note only says "No shops within 25 miles." It doesn't mention the service. |
| Buying it | \$349 covers one public web site, in Sauratown's name. Updates to version 2 are included for 12 months. It is sold as is. |
