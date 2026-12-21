# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Code-Review-Record\_outage-center\_0.9.3.xlsx

[Open the file](output/Code-Review-Record_outage-center_0.9.3.xlsx) · Excel workbook, 17 KB

**Sheet: Code Review Record**

| Code Review Record |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Delivery reviewed |   | Outage center page, build 0.9.3, Fenwick Row Digital, delivered February 6, 2026 (report-outage.html, report-outage.css, report-outage.js) |   |   |   |   |
| Reviewed against |   | WS-014 Rev. 6, Web Front-End Coding Standard, and WS-014-B, Browser Support Matrix (January 30, 2026) |   |   |   |   |
| Reviewer's role |   | Web Developer, Web Platform |   |   |   |   |
| Date |   | February 12, 2026 |   |   |   |   |
| Disposition |   | Accepted as corrected. Every Blocker and Major finding has been corrected in the reviewed files. So has every Minor finding. |   |   |   |   |
| Findings |   | 14 Blocker, 30 Major, 16 Minor |   |   |   |   |
| No. | File | Line in delivered file | Rule | Severity | Finding | Correction |
| 1 | report-outage.html | 46, 48, 58, 60, 62, 76, 137–139 | 2.4 | Blocker | Inline script and event-handler attributes. The security header blocks them all, so the outage list never loads, and search, Refresh and sort do nothing. Send report falls back to a plain GET: the page reloads, nothing reaches OMS, and the address, phone and account number are put in the page … | All handlers are attached in report-outage.js with addEventListener. The inline script is removed and the script starts itself. The form also has method="post", so that details cannot go into the address if the script ever fails to run. |
| 2 | report-outage.js | 5 | 4.5, 2.4 | Blocker | The services are called on the Fenwick Row staging server, which customers cannot reach and the security header blocks. | API is now '/api/outage/v2', a path on the same host. |
| 3 | report-outage.js | 27 | 4.3 | Blocker | Regular expression with a lookbehind, (?&lt;=\\d). Safari has it only from 16.4. In Safari 15.6 it is a syntax error, so no part of the script runs. | fmtNumber uses Number(n).toLocaleString('en-US'). The output is the same. |
| 4 | report-outage.js | 48 | 4.3 | Blocker | AbortSignal.timeout() is missing from Safari 15.6 (added in 16.0). The call throws and the outage list never loads. | AbortController with setTimeout, in one request() function used for both services. The limit also covers reading the reply. |
| 5 | report-outage.js | 61 | 4.3 | Blocker | Object.groupBy() needs Chrome 117, Firefox 119 or Safari 17.4, so it is missing at every Tier 1 floor. It throws, and neither the county totals nor the table is drawn. | The totals are added up in a Map. |
| 6 | report-outage.js | 97 | 4.3 | Blocker | Array toSorted() is missing from Chrome and Edge 109 (added in 110), which includes the kiosks, and from Safari 15.6 (added in 16.0). The table is not drawn. | sort() on the array that filter() returns, which is already a copy. |
| 7 | report-outage.js | 35 | 4.3 | Blocker | new Date("2026-02-03 18:30") is not a standard format. Safari 15.6 returns Invalid Date, so every update and restoration time is wrong there. | fmtTime reads the parts itself and builds and formats them as UTC. The clock time matches the feed in any device time zone. No time zone conversion is made. |
| 8 | report-outage.css | 364 | 3.4 | Blocker | The downed-wire warning is shown only through :has(), which Firefox has only from 121. In Firefox 115 the customer selects "A wire is down or sparking" and no warning appears. | The script shows and hides the warning when the choice changes, and when the browser restores earlier answers. The :has() rule is removed. |
| 9 | report-outage.js | 52, 65, 67, 101–106, 109, 167–169 | 4.4 | Blocker | Feed text, the service's reply and the customer's own address are joined into innerHTML. Anything typed by a dispatcher or customer that looks like markup is run as markup. | Every element is built with createElement and filled with textContent or append. crewStatus goes into a class name only when it is a known value; an unknown one reads "Not yet known". |
| 10 | report-outage.js | 156–169 | 4.6 | Blocker | The response status is not checked. A 422 refusal shows "Thank you. We have your report. Report number undefined", so the customer believes the outage is reported when it is not. | Only a 201 shows the confirmation. A 422 shows each message beside its field, and messages for other fields beside the button. A 503 tells the customer to call 1-888-555-0142. |
| 11 | report-outage.js | 156–163 | 4.6 | Blocker | The report request has no time limit and its failures are not caught. On a 503, a lost connection or a hung service the spinner turns for good and the customer is told nothing. | Limit of 15 seconds. Any failure stops the spinner, frees the button, keeps what was typed and tells the customer to try again or call. |
| 12 | report-outage.js | 141–160 | 4.6 | Blocker | The form can be sent again while a request is in progress. A double click sends two reports to OMS. | The button is disabled and further submits are ignored until the request ends. |
| 13 | report-outage.js | 44–58, 110 | 4.6 | Blocker | If the areas feed fails, the page says "Loading outage information…" for good. A ZIP search then answers "No outages are recorded for that ZIP code", which is false: nothing was loaded. The response status is not checked. | The status and the shape of the reply are checked. A message says that the information is not available, or how old the list on screen is, and what to do. Nothing is said about a ZIP code until the feed has been read. |
| 14 | report-outage.js | 152 | 4.7 | Blocker | The whole report (address, phone, account number) is written to the browser console. Kiosks and library PCs are shared, so the next person can read it. | Line removed. |
| 15 | report-outage.html | 2 | 2.2, 5 (WCAG 3.1.1) | Major | The html element has no lang attribute. | lang="en" added. |
| 16 | report-outage.html | 7 | 5.6 | Major | maximum-scale=1 and user-scalable=no limit zoom. | Both removed. |
| 17 | report-outage.html | 17 | 2.6, 2.1 | Major | The logo has no alt text, so the home link has no name. Width and height are missing. | alt="Catoctin Potomac Energy home", width="220" height="40". |
| 18 | report-outage.html | 30–35 | 2.1 | Major | A list inside a paragraph. The browser closes the paragraph early and the later &lt;/p&gt; makes an empty one. | The paragraph ends before the list. |
| 19 | report-outage.html | 36 | 2.1, 2.5 | Major | A button inside a link: invalid, and two tab stops for one action. | One link with the button classes. text-decoration: none is added to .ro-btn. |
| 20 | report-outage.html | 40, 69 | 2.1 | Major | The "Current outages" section is closed with &lt;/div&gt;, so it stays open and the report section is drawn inside it, as a panel within a panel. | Closed with &lt;/section&gt;. The two panels now stand one below the other at full width. |
| 21 | report-outage.html | 40, 41 | 2.1, 5 (WCAG 1.3.1) | Major | aria-labelledby="outage-title" points to an id that does not exist. | id="outage-title" added to the heading. |
| 22 | report-outage.html | 46, 98, 99 | 2.1, 5.1 | Major | id="zip" is used twice. Selecting the label "ZIP code \*" in the form moves the customer to the search box above. | The search box is now id="zipFilter". Its label and the script are changed to match. |
| 23 | report-outage.html | 55, 60 | 2.1 | Major | Obsolete width and align attributes. | Removed. Neither had any effect, because the stylesheet overrides both, so the heading "Customers out" stays left-aligned as approved. |
| 24 | report-outage.html | 48, 58, 60, 62 | 2.5, 5.3 | Major | Refresh is a div and the sort controls are spans. They cannot be reached or worked from the keyboard. | All four are now button elements with type="button". .ro-sort has a reset so that they look the same. |
| 25 | report-outage.html | 55–65 | 5.7 | Major | The table has no caption, the column headings are td cells, and the sort order is not reported. On small screens the stacked layout (CSS 278–291) also makes some browsers stop treating it as a table. | Caption added for screen readers only. Headings are th scope="col", the area is th scope="row", and the script keeps aria-sort up to date. Explicit table roles keep the structure when stacked. The Nu checker may list these roles as warnings; they are not errors. |
| 26 | report-outage.html | 78–84 | 5.1 | Major | The radio buttons are not in a fieldset. Their question is only bold text. | fieldset and legend, styled to look the same. |
| 27 | report-outage.html | 80–84, 95, 99, 103 | 5.1 | Major | Required fields are marked with an asterisk only. | required added. The form keeps novalidate, so our own messages are used. |
| 28 | report-outage.html | 107, 108 | 5.1 | Major | for="account" matches no field, so "Account number" is not tied to its input. | for="accountNumber". |
| 29 | report-outage.html | 118 | 5.1 | Major | The notes field has no label, only a placeholder, which disappears on typing. | The approved words are split: "Anything the crew should know (optional)" is now the label, and "Locked gate, dog, medical equipment in use" a hint below. The placeholder is removed. |
| 30 | report-outage.html<br>report-outage.js | HTML 46, 95, 99, 103, 108<br>JS 127, 150 | 5.8, 2.5 | Major | No autocomplete values. Phone is a text field, and the number fields bring up the full keyboard. The phone check refuses a number with +1 in front, which is how phones often fill it in. | autocomplete address-line1, postal-code and tel; type="tel" for phone; inputmode="numeric" for ZIP and account number. A leading 1 is dropped, so OMS still gets 10 digits. (street-address is not allowed on a one-line input.) |
| 31 | report-outage.html<br>report-outage.js | HTML 49, 68, 86, 124, 127<br>JS 52, 110, 154, 163–167 | 5.5 | Major | The update time, the "no outages" message, the wire warning, the sending state and the confirmation appear without being announced. | role="status" for information and role="alert" for the wire warning and failures, on elements that are in the page from the start. Focus moves to the confirmation heading. |
| 32 | report-outage.html | 68, 124, 127 | 2.4 | Major | style="display:none" is blocked by the security header. The "No outages" message, the spinner and an empty green box show as soon as the page opens. | The hidden attribute is used, in the markup and in the script. |
| 33 | report-outage.js<br>report-outage.css<br>report-outage.html | JS 122–146<br>CSS 333–335<br>HTML 94–113 | 5.4 | Major | A field in error gets a red border and nothing else. There is no text, nothing in code, and focus does not move. Hints are not tied to their fields either. | A message below each field, tied with aria-describedby together with any hint, and aria-invalid on the field. Focus goes to the first field in error. Messages from the service use the same places. |
| 34 | report-outage.css | 6 | 3.5, 2.4 | Major | The font comes from Google. The security header blocks it and the page falls back to another typeface. | The @import is removed. /assets/css/brand-fonts.css is linked ahead of the page stylesheet (HTML 9). |
| 35 | report-outage.css | 76, 81, 92, 96, 124, 171, 181, 208, 215, 228, 235, 241, 261, 266, 311, 317, 318, 328, 333, 346, 403, 407 | 3.4 | Major | CSS nesting needs Chrome 112, Firefox 117 or Safari 16.5, so it fails at every Tier 1 floor. Nested rules are ignored: header and footer links turn blue on navy and hard to read (2.4:1), and the table and form fields lose their styles. | All nested rules are written out as ordinary rules. |
| 36 | report-outage.css | 121, 172, 262, 267, 392 | 3.4 | Major | color-mix() is missing from Chrome and Edge 109, Samsung Internet 21 and Safari 15.6. Those backgrounds turn transparent. An ordinary fallback line above would not help: because the value contains var(), the browser accepts it and fails later. | The mixed tints are worked out once and stored as custom properties with fixed values. The four background tints are the same colors as before. The hover tint has changed; see no. 42. |
| 37 | report-outage.css | 221, 273 | 3.4, 3.6 | Major | Container queries are missing from Safari 15.6 (added in 16.0). On an iPhone 6s or 7 the table does not stack and the page scrolls sideways. | An ordinary media query on the window width. |
| 38 | report-outage.css | 274–276 | 5 (WCAG 1.4.10), 6 | Major | The stacked layout hides the heading row, and the sort controls with it. Phones, and customers who zoom in, cannot sort. | In the stacked layout the heading row stays as a navy bar with the three sort buttons. This is a visible addition on small screens. |
| 39 | report-outage.css | 415 | 3.4 | Major | The range form (width &lt;= 640px) is missing from Safari 15.6 (added in 16.4). Old iPhones get the two- and three-column desktop layout. | @media (max-width: 640px). |
| 40 | report-outage.css | 45–47 | 5.3 | Major | The focus outline is removed from everything. | Outline of 3px on :focus-visible: Blue on light backgrounds, Amber on Navy. |
| 41 | report-outage.css | 27 | 5.3 | Major | The fixed header is 114 to 159px high on small screens, but only 80px (5rem) is kept clear. Links to "Current outages" and "Report an outage" land with the heading hidden, and so can a focused field. | scroll-padding-top is 11rem up to 767px wide. |
| 42 | report-outage.css | 168, 169, 172 | 5.2, Annex A | Major | White text on Amber has a contrast of 2.1:1, and 2.9:1 on hover. | Navy text, 6.0:1. Navy on the old darker hover shade would be only 4.4:1, so the hover shade is now lighter than Amber (80% Amber, 20% White), 6.9:1. |
| 43 | report-outage.css | 150 | 5.2, 3.2 | Major | Hint text #8e99a5 has a contrast of 2.9:1 on White and is not in the palette. | Slate, 7.6:1. |
| 44 | report-outage.css | 122 | 3.3 | Major | font-color is not a CSS property. It has no visible effect; it is Major because the code is invalid. | Removed. The text already inherits Navy. |
| 45 | report-outage.html | 41, 73 | 2.3 | Minor | Headings go from h1 to h3. | Both are now h2. The h3 in the confirmation is correct below them. |
| 46 | report-outage.html | 10 | 4.1 | Minor | The script in the head is loaded without defer. | defer added. |
| 47 | report-outage.js | 1–170 | 4.1 | Minor | Every function and variable is global, and strict mode is off. | The file is wrapped in a function, with 'use strict'. |
| 48 | report-outage.js | 5, 7, 8, 9, 11, 123, 124 | 4.2 | Minor | var is used. | const, or let where the value changes. |
| 49 | report-outage.js | 71, 75, 87, 110 | 4.2 | Minor | Loose equality, ==, is used in ordinary comparisons. (Lines 32, 84 and 85 test for null, which the rule allows.) | Changed to ===. |
| 50 | report-outage.js | 50, 56 | 4.7 | Minor | Console output. Line 50 also prints the internal cause of each outage. | Removed. |
| 51 | report-outage.js | 113–118 | 4.7 | Minor | Commented-out code for the map that was dropped. | Removed. |
| 52 | report-outage.css | 224, 274, 278, 284, 293, 368 | 3.1 | Minor | Rules are written against the IDs #outageTable and #sendBtn. | Written against .ro-table and a new class, .ro-btn--send. |

… (8 more rows in the original file)

**Sheet: Notes**

| Notes to the Code Review Record |   |
|---|---|
| To check on the host before publication (Web Platform) |   |
| Links to other pages (HTML 17, 21, 134) | /outages/safety, /privacy, /accessibility, /contact and the logo link are paths on outages.catoctinpotomac.com, where only the files of this page are known to exist. If that host does not redirect them, they need the full address of the main site. Left as delivered, because the files do not say … |
| Brand font | The stylesheet asks for the family name 'Source Sans 3'. Confirm that /assets/css/brand-fonts.css uses exactly that name. The file was not available for the review. |
| Services | Confirm one real load of the areas feed, and one report if OMS can take a test entry. The review used the saved feed and simulated replies. |
| Oldest browsers | Open the page once on a kiosk (Chrome 109), a storm center iPad (iPadOS 15.8) and Firefox 115. These versions were not available for the review. |
| Visible changes from the look approved on February 3 |   |
| All screens | Navy text on Amber buttons, with a lighter hover shade (no. 42). Darker hint text (no. 43). The report panel stands below the outage panel instead of inside it (no. 20). The notes field has a label above and a hint below (no. 29). Error text below fields (no. 33). |
| Small screens | A navy bar with the three sort buttons above the stacked list (no. 38). The list stacks at up to 767px instead of about 656px (no. 58). |
| Text written in this review |   |
| Errors beside fields | "Enter the street address where you see the problem."<br>"Enter a ZIP code of 5 digits."<br>"Enter a phone number of 10 digits, area code first."<br>"Enter all 10 digits, or leave this field empty." |
| Report not accepted | 503: "We cannot take reports online right now, and your report was not sent. Please call 1-888-555-0142."<br>Other failure or no reply: "We could not confirm that your report reached us. What you typed is still here. Please try again, or call 1-888-555-0142."<br>422 not tied to a field on the page: … |
| Outage list | "Outage information is not available right now. Select Refresh to try again, or call 1-888-555-0142."<br>"We could not refresh this list. It was last updated \[time\]. Select Refresh to try again, or call 1-888-555-0142."<br>"No outages are recorded at this time. If your power is out, please report … |
| Read by screen readers only | Logo: "Catoctin Potomac Energy home"<br>Table caption: "Current outages by area. The buttons in the column headings sort the table."<br>While sending: "Sending your report…" |
| Checked and left as delivered |   |
| 100dvh, accent-color, :focus-visible, flex gap, datetime-local | Every Tier 1 browser has them. |
| text-wrap: balance (CSS 114) | Only refines the appearance. Rule 3.4 allows it. |
| data: icon (HTML 8) | The security header allows data: for images. |
| Tests for null with == (JS 32, 84, 85) | Rule 4.2 allows it. |
| Request body | Field names and formats match the handover note. The internal cause is not shown to customers. |
| How the review was done |   |
| Corrected files | Run in Chrome 158 from a local server that sent the rule 2.4 header, with AbortSignal.timeout, Object.groupBy and toSorted removed from the browser. Tested: the saved feed; an empty, failed and hung feed; replies 201, 422, 500, 503 and none; double submit; three time zones; keyboard only; reduced … |
| Delivered files | The effects of the security header, of the 422 and 503 replies, of double submit, of a failed feed and of the repeated id were reproduced in the same browser. |
| From published browser support only | The behavior of Chrome and Edge 109, Samsung Internet 21, Firefox 115 and Safari 15.6. |
| Nu Html Checker | Not available offline. The markup was parsed with an HTML5 parser (no errors) and checked for repeated ids and broken references (none). |

## report-outage.css

[Open the file](output/report-outage.css) · style sheet, 9 KB

```
/* ==========================================================
   Catoctin Potomac Energy - outage center
   Fenwick Row Digital, build 0.9.3, corrected in WS-014 review
   ========================================================== */

:root {
  /* Palette, WS-014 Annex A */
  --ro-navy: #12355b;
  --ro-blue: #1f6fb2;
  --ro-amber: #f2a33a;
  --ro-slate: #4a5560;
  --ro-mist: #eef2f6;
  --ro-red: #b3261e;
  --ro-green: #27734a;
  --ro-white: #ffffff;
  --ro-rule: #d5dce4;

  /* Tints mixed from the palette. Written out because Chrome 109, Samsung
     Internet 21 and Safari 15.6 have no color-mix(). */
  --ro-amber-tint: #fdf0df;  /* amber 16%, white 84% */
  --ro-amber-light: #f5b561; /* amber 80%, white 20% */
  --ro-green-tint: #e1ebe6;  /* green 14%, white 86% */
  --ro-green-pale: #e9f1ed;  /* green 10%, white 90% */
  --ro-blue-tint: #e4eef6;   /* blue 12%, white 88% */
  --ro-red-tint: #faf2f2;    /* red 6%, white 94% */
  --ro-navy-glass: rgba(18, 53, 91, 0.9);
  --ro-navy-shadow: rgba(18, 53, 91, 0.18);

  --ro-radius: 6px;
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  scroll-padding-top: 5rem;
}

body {
  margin: 0;
  min-height: 100vh;
  min-height: 100dvh;
  background: var(--ro-mist);
  color: var(--ro-navy);
  font-family: 'Source Sans 3', 'Segoe UI', Arial, sans-serif;
  font-size: 1.0625rem;
  line-height: 1.5;
}

a {
  color: var(--ro-blue);
}

/* Blue on light backgrounds, Amber on Navy */
:focus-visible {
  outline: 3px solid var(--ro-blue);
  outline-offset: 2px;
}

.ro-header :focus-visible,
.ro-sort:focus-visible,
.ro-footer :focus-visible {
  outline-color: var(--ro-amber);
}

.ro-skip {
  position: absolute;
  left: -999px;
  top: 0;
  z-index: 20;
  padding: 0.75rem 1rem;
  background: var(--ro-white);
}

.ro-skip:focus {
  left: 0;
  outline-offset: -4px;
}

/* Read by screen readers, not shown */
.ro-hidden-text {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
}

/* ---------- Header ---------- */

.ro-header {
  position: sticky;
  top: 0;
  z-index: 10;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem 2rem;
  padding: 0.75rem 1.5rem;
  background: var(--ro-navy-glass);
  -webkit-backdrop-filter: blur(8px);
  backdrop-filter: blur(8px);
}

.ro-header a {
  color: var(--ro-white);
  text-decoration: none;
}

.ro-header img {
  display: block;
  height: 40px;
}

.ro-header__nav {
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem 1.5rem;
}

.ro-header__nav a {
  padding: 0.5rem 0;
  font-weight: 600;
}

.ro-header__nav a:hover {
  text-decoration: underline;
}

/* ---------- Page ---------- */

.ro-page {
  max-width: 1080px;
  margin: 0 auto;
  padding: 1.5rem;
}

h1 {
  margin: 0 0 1rem;
  font-size: 2.25rem;
  line-height: 1.15;
  text-wrap: balance;
}

.ro-notice {
  margin-bottom: 1.5rem;
  padding: 1rem 1.25rem;
  border-left: 6px solid var(--ro-amber);
  background: var(--ro-amber-tint);
}

.ro-notice ul {
  margin: 0.25rem 0 1rem;
  padding-left: 1.25rem;
}

.ro-notice__lead {
  margin: 0;
  font-weight: 600;
}

.ro-panel {
  margin-bottom: 1.5rem;
  padding: 1.5rem;
  border-radius: var(--ro-radius);
  background: var(--ro-white);
  box-shadow: 0 1px 3px var(--ro-navy-shadow);
}

.ro-panel__title {
  margin: 0 0 1rem;
  font-size: 1.5rem;
  line-height: 1.25;
}

.ro-hint {
  color: var(--ro-slate);
  font-size: 0.9375rem;
}

/* ---------- Buttons ---------- */

.ro-btn {
  display: inline-block;
  padding: 0.625rem 1.25rem;
  border: 2px solid transparent;
  border-radius: var(--ro-radius);
  font: inherit;
  font-weight: 600;
  text-decoration: none;
  cursor: pointer;
  -webkit-user-select: none;
  user-select: none;
}

.ro-btn:disabled {
  cursor: default;
  opacity: 0.6;
}

.ro-btn--primary {
  background: var(--ro-amber);
  color: var(--ro-navy);
}

.ro-btn--primary:hover {
  background: var(--ro-amber-light);
}

.ro-btn--quiet {
  border-color: var(--ro-blue);
  background: var(--ro-white);
  color: var(--ro-blue);
}

.ro-btn--quiet:hover {
  background: var(--ro-mist);
}

/* ---------- Current outages ---------- */

.ro-toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.ro-tiles {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.ro-tile {
  padding: 0.875rem 1rem;
  border-radius: var(--ro-radius);
  background: var(--ro-mist);
}

.ro-tile__count {
  display: block;
  font-size: 1.75rem;
  font-weight: 700;
  line-height: 1.2;
}

.ro-tile__name {
  color: var(--ro-slate);
}

/* Holds the caption, which is positioned out of view */
.ro-tablebox {
  position: relative;
}

.ro-table {
  width: 100%;
  border-collapse: collapse;
}

.ro-table th,
.ro-table td {
  padding: 0.625rem 0.75rem;
  border-bottom: 1px solid var(--ro-rule);
  font-weight: 400;
  text-align: left;
  vertical-align: top;
}

.ro-table thead th {
  background: var(--ro-navy);
  color: var(--ro-white);
  font-weight: 600;
}

.ro-table .ro-num {
  text-align: right;
  font-variant-numeric: tabular-nums;
}

.ro-sort {
  padding: 0;
  border: 0;
  background: none;
  color: inherit;
  font: inherit;
  text-align: inherit;
  text-decoration: underline;
  cursor: pointer;
}

.ro-status {
  display: inline-block;
  padding: 0.125rem 0.625rem;
  border-radius: 999px;
  background: var(--ro-mist);
  font-size: 0.9375rem;
  font-weight: 600;
  white-space: nowrap;
}

.ro-status--onsite {
  background: var(--ro-green-tint);
  color: var(--ro-green);
}

.ro-status--assigned {
  background: var(--ro-blue-tint);
  color: var(--ro-navy);
}

/* Stack the table into cards when the window is too narrow for five columns.
   Safari 15.6 has no container queries, so the limit is a window width. */
@media (max-width: 767px) {
  .ro-table tr {
    display: block;
    padding: 0.5rem 0;
    border-bottom: 2px solid var(--ro-navy);
  }

  .ro-table th,
  .ro-table td {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.25rem 0;
    border: 0;
    text-align: right;
  }

  .ro-table tbody th::before,
  .ro-table td::before {
    content: attr(data-label);
    color: var(--ro-slate);
    font-weight: 600;
    text-align: left;
  }

  /* The heading row stays as a bar with the three sort buttons. */
  .ro-table thead tr {
    display: flex;
    flex-wrap: wrap;
    gap: 0.25rem 1.5rem;
    padding: 0.5rem 0.75rem;
    background: var(--ro-navy);
  }

  .ro-table thead .ro-table__plain {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
  }
}

/* ---------- Report form ---------- */

.ro-problem {
  min-width: 0;
  margin: 0;
  padding: 0;
  border: 0;
}

.ro-problem__legend {
  padding: 0;
  font-weight: 700;
}

.ro-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem 1.5rem;
  margin: 1.25rem 0;
}

.ro-field label {
  display: block;
  margin-bottom: 0.25rem;
  font-weight: 600;
}

.ro-field input,
.ro-field textarea {
  width: 100%;
  padding: 0.625rem 0.75rem;
  border: 1px solid var(--ro-slate);
  border-radius: var(--ro-radius);
  background: var(--ro-white);
  color: var(--ro-navy);
  font: inherit;
}

.ro-field .ro-hint {
  display: block;
  margin-top: 0.25rem;
}

.ro-field--bad input,
.ro-field--bad textarea {
  border-color: var(--ro-red);
}

.ro-field--inline input {
  width: 14rem;
}

.ro-error {
  margin-top: 0.25rem;
  color: var(--ro-red);
  font-size: 0.9375rem;
  font-weight: 600;
}

.ro-choice {
  display: block;
  padding: 0.375rem 0;
}

.ro-choice input {
  width: 1.125rem;
  height: 1.125rem;
  margin-right: 0.5rem;
  accent-color: var(--ro-blue);
  vertical-align: -0.125rem;
}

.ro-danger {
  margin-top: 0.75rem;
  padding: 1rem 1.25rem;
  border-radius: var(--ro-radius);
  background: var(--ro-red);
  color: var(--ro-white);
}

.ro-btn--send {
  margin-top: 1rem;
}

.ro-spinner {
  width: 28px;
  height: 28px;
  margin-top: 1rem;
  border: 4px solid var(--ro-mist);
  border-top-color: var(--ro-blue);
  border-radius: 50%;
  animation: ro-spin 0.9s linear infinite;
}

@keyframes ro-spin {
  to {
    transform: rotate(360deg);
  }
}

@media (prefers-reduced-motion: reduce) {
  .ro-spinner {
    animation: none;
  }
}

.ro-failure {
  margin: 1.25rem 0 0;
  padding: 1rem 1.25rem;
  border-left: 6px solid var(--ro-red);
  background: var(--ro-red-tint);
}

.ro-confirm {
  margin-top: 1.25rem;
  padding: 1rem 1.25rem;
  border-left: 6px solid var(--ro-green);
  background: var(--ro-green-pale);
}

/* ---------- Footer ---------- */

.ro-footer {
  padding: 1.5rem;
  background: var(--ro-navy);
  color: var(--ro-white);
  text-align: center;
}

.ro-footer p {
  margin: 0.25rem 0;
}

.ro-footer a {
  margin: 0 0.5rem;
  color: var(--ro-white);
}

/* ---------- Small screens ---------- */

/* The header wraps onto two or three lines here, so leave more room above the
   place a link or an error message jumps to. */
@media (max-width: 767px) {
  html {
    scroll-padding-top: 11rem;
  }
}

@media (max-width: 640px) {
  .ro-page {
    padding: 1rem;
  }

  h1 {
    font-size: 1.75rem;
  }

  .ro-panel {
    padding: 1rem;
  }

  .ro-tiles,
  .ro-grid {
    grid-template-columns: 1fr;
  }

  .ro-field--inline,
  .ro-field--inline input {
    width: 100%;
  }
}
```

## report-outage.html

[Open the file](output/report-outage.html) · web page, 8 KB

```
Report an outage | Catoctin Potomac Energy 

   Skip to main content 

       Current outages 
       Report an outage 
       Storm safety 

     Power outages

       If you see a downed wire, stay at least 30 feet away and call 911. Then call us.

         Do not touch anything the wire is touching.

         Keep children and pets indoors.

       Call 1-888-555-0142 

       Current outages

           Find my area by ZIP code 

         Refresh 
         Loading outage information… 

           Current outages by area. The buttons in the column headings sort the table. 

                Area  
               County or district 
                Customers out  
               Status 
                Estimated restoration  

       Report an outage

       Fields marked * are required.

           What is the problem? * 
             My power is completely out 
             Part of my power is out 
             My lights are flickering or dim 
             A wire is down or sparking 
             A pole or transformer is damaged 

               Stay at least 30 feet away and call 911 now. 
              Treat every wire as live. After you have called 911, call us at 1-888-555-0142. You may also send this report.

             Street address * 

             ZIP code * 

             Phone number * 
             
             We call only if the crew needs to reach you. 

             Account number 
             
             10 digits, at the top right of your bill. 

             When did you notice it? 

           Anything the crew should know (optional) 
            
           Locked gate, dog, medical equipment in use 

           Text me updates about this outage 

         Send report 

     Catoctin Potomac Energy, Washington, DC. Emergencies and outages:  1-888-555-0142 , 24 hours a day.

      Privacy   Accessibility   Contact us
```

## report-outage.js

[Open the file](output/report-outage.js) · JavaScript code, 12 KB

```
/* Catoctin Potomac Energy - outage center
 * Fenwick Row Digital, build 0.9.3, corrected in WS-014 review
 */

(function () {
  'use strict';

  const API = '/api/outage/v2';
  const PHONE_TEXT = '1-888-555-0142';
  const PHONE_LINK = 'tel:+18885550142';
  const REFRESH_EVERY = 300000; // the feed is rebuilt every five minutes
  const AREAS_TIME_LIMIT = 8000;
  const REPORT_TIME_LIMIT = 15000;

  const STATUS_TEXT = {
    assessing: 'Assessing damage',
    assigned: 'Crew assigned',
    onsite: 'Crew on site'
  };

  // Every field that has a place for an error message in the page, in page order
  const ERROR_FIELDS = ['problemType', 'streetAddress', 'zip', 'phone', 'accountNumber', 'noticedAt', 'notes'];

  const byId = id => document.getElementById(id);
  const form = byId('reportForm');

  let areas = null; // null until the feed has been read once
  let areasTime = '';
  let loading = false;
  let sending = false;
  let sortKey = 'customersOut';
  let sortDir = -1;

  /* ---------- helpers ---------- */

  function make(tag, className, text) {
    const node = document.createElement(tag);
    if (className) {
      node.className = className;
    }
    if (text != null) {
      node.textContent = text;
    }
    return node;
  }

  // 12345 -> 12,345
  function fmtNumber(n) {
    return Number(n).toLocaleString('en-US');
  }

  // Feed times arrive as "2026-02-03 18:30", Eastern, and are shown with the same
  // clock time. They are built and formatted as UTC so that the time zone of the
  // device never moves them.
  function fmtTime(value) {
    const parts = /^(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})/.exec(value);
    if (!parts) {
      return 'Not yet known';
    }
    const [year, month, day, hour, minute] = parts.slice(1).map(Number);
    return new Date(Date.UTC(year, month - 1, day, hour, minute)).toLocaleString('en-US', {
      weekday: 'short',
      month: 'short',
      day: 'numeric',
      hour: 'numeric',
      minute: '2-digit',
      timeZone: 'UTC'
    });
  }

  // The time limit covers the whole reply, not only its first byte.
  // The body is read only for the statuses that carry JSON.
  async function request(path, timeLimit, options) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeLimit);
    try {
      const res = await fetch(API + path, { ...options, signal: controller.signal });
      const body = res.ok || res.status === 422 ? await res.json() : null;
      return { status: res.status, body };
    } finally {
      clearTimeout(timer);
    }
  }

  /* ---------- current outages ---------- */

  async function loadAreas() {
    if (loading) {
      return;
    }
    loading = true;
    const updated = byId('updated');
    try {
      const { status, body } = await request('/areas', AREAS_TIME_LIMIT);
      if (status !== 200 || !Array.isArray(body.areas)) {
        throw new Error('Areas feed not available');
      }
      areas = body.areas;
      areasTime = fmtTime(body.updatedAt);
      updated.textContent = `Updated ${areasTime}`;
      renderTiles();
      renderTable();
    } catch {
      updated.textContent = areas
        ? `We could not refresh this list. It was last updated ${areasTime}. Select Refresh to try again, or call ${PHONE_TEXT}.`
        : `Outage information is not available right now. Select Refresh to try again, or call ${PHONE_TEXT}.`;
    } finally {
      loading = false;
    }
  }

  function refreshNow() {
    if (!loading) {
      byId('updated').textContent = 'Loading outage information…';
      loadAreas();
    }
  }

  function renderTiles() {
    const totals = new Map();
    areas.forEach(a => {
      totals.set(a.jurisdiction, (totals.get(a.jurisdiction) || 0) + a.customersOut);
    });
    const tiles = [];
    totals.forEach((out, name) => {
      const tile = make('div', 'ro-tile');
      tile.append(
        make('span', 'ro-tile__count', fmtNumber(out)),
        make('span', 'ro-tile__name', name)
      );
      tiles.push(tile);
    });
    byId('tiles').replaceChildren(...tiles);
  }

  function sortBy(key) {
    if (key === sortKey) {
      sortDir = -sortDir;
    } else {
      sortKey = key;
      sortDir = key === 'customersOut' ? -1 : 1;
    }
    document.querySelectorAll('.ro-sort').forEach(button => {
      const heading = button.closest('th');
      if (button.dataset.sort === sortKey) {
        heading.setAttribute('aria-sort', sortDir === 1 ? 'ascending' : 'descending');
      } else {
        heading.removeAttribute('aria-sort');
      }
    });
    renderTable();
  }

  function compareAreas(a, b) {
    const x = a[sortKey];
    const y = b[sortKey];
    // areas with no estimate go last either way
    if (x == null || y == null) {
      return (x == null) - (y == null);
    }
    if (x === y) {
      return 0;
    }
    return (x > y ? 1 : -1) * sortDir;
  }

  function makeCell(tag, label, content, className) {
    const cell = make(tag, className);
    cell.dataset.label = label;
    cell.setAttribute('role', tag === 'th' ? 'rowheader' : 'cell');
    if (tag === 'th') {
      cell.scope = 'row';
    }
    cell.append(content);
    return cell;
  }

  function makeRow(a) {
    const row = make('tr');
    row.setAttribute('role', 'row');
    const status = make('span', 'ro-status', STATUS_TEXT[a.crewStatus] || 'Not yet known');
    if (a.crewStatus === 'onsite' || a.crewStatus === 'assigned') {
      status.classList.add(`ro-status--${a.crewStatus}`);
    }
    row.append(
      makeCell('th', 'Area', a.areaName),
      makeCell('td', 'County or district', a.jurisdiction),
      makeCell('td', 'Customers out', `${fmtNumber(a.customersOut)} of ${fmtNumber(a.customersServed)}`, 'ro-num'),
      makeCell('td', 'Status', status),
      makeCell('td', 'Estimated restoration', fmtTime(a.estimatedRestoration))
    );
    return row;
  }

  function renderTable() {
    // Until the feed has been read, say nothing about a ZIP code.
    if (!areas) {
      return;
    }
    const zip = byId('zipFilter').value.trim();
    const rows = areas
      .filter(a => zip.length < 5 || a.zips.includes(zip))
      .sort(compareAreas);
    byId('outageRows').replaceChildren(...rows.map(makeRow));

    const noMatch = byId('noMatch');
    const message = areas.length === 0
      ? 'No outages are recorded at this time. If your power is out, please report it below.'
      : 'No outages are recorded for that ZIP code. If your power is out, please report it below.';
    if (noMatch.textContent !== message) {
      noMatch.textContent = message;
    }
    noMatch.hidden = rows.length > 0;
  }

  /* ---------- report form ---------- */

  function showWireWarning() {
    byId('wireWarning').hidden = form.elements.problemType.value !== 'wire';
  }

  function controlFor(name) {
    // a set of radio buttons comes back as a list, so take the one selected
    return name === 'problemType'
      ? form.querySelector('[name="problemType"]:checked')
      : form.elements[name];
  }

  // An empty message clears the error.
  function setError(name, message) {
    const slot = byId(`${name}-error`);
    slot.textContent = message;
    slot.hidden = !message;
    if (name !== 'problemType') {
      const control = controlFor(name);
      control.closest('.ro-field').classList.toggle('ro-field--bad', Boolean(message));
      if (message) {
        control.setAttribute('aria-invalid', 'true');
      } else {
        control.removeAttribute('aria-invalid');
      }
    }
  }

  // errors: field name -> message. Focus goes to the first field in error.
  function showErrors(errors) {
    ERROR_FIELDS.forEach(name => setError(name, errors[name] || ''));
    const first = ERROR_FIELDS.find(name => errors[name]);
    if (first) {
      controlFor(first).focus();
    }
  }

  // The text is followed by the outage number as a link. No text hides the message.
  function showFailure(text) {
    const box = byId('sendError');
    box.replaceChildren();
    if (text) {
      const link = make('a', '', PHONE_TEXT);
      link.href = PHONE_LINK;
      box.append(`${text} `, link, '.');
    }
    box.hidden = !text;
  }

  function readForm() {
    const payload = Object.fromEntries(new FormData(form));
    payload.streetAddress = payload.streetAddress.trim();
    payload.zip = payload.zip.trim();
    payload.accountNumber = payload.accountNumber.trim();
    // autofill often adds the country code, as in +1 (202) 555-0100
    payload.phone = payload.phone.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, '');
    payload.noticedAt = payload.noticedAt || null;
    payload.smsOptIn = form.elements.smsOptIn.checked;
    return payload;
  }

  function checkReport(payload) {
    const errors = {};
    if (!payload.streetAddress) {
      errors.streetAddress = 'Enter the street address where you see the problem.';
    }
    if (!/^\d{5}$/.test(payload.zip)) {
      errors.zip = 'Enter a ZIP code of 5 digits.';
    }
    if (!/^\d{10}$/.test(payload.phone)) {
      errors.phone = 'Enter a phone number of 10 digits, area code first.';
    }
    if (!/^(\d{10})?$/.test(payload.accountNumber)) {
      errors.accountNumber = 'Enter all 10 digits, or leave this field empty.';
    }
    return errors;
  }

  function setSending(on) {
    sending = on;
    byId('sendBtn').disabled = on;
    byId('spinner').hidden = !on;
    byId('sendStatus').textContent = on ? 'Sending your report…' : '';
  }

  function showConfirmation(payload, reply) {
    const heading = make('h3', '', 'Thank you. We have your report.');
    heading.tabIndex = -1;
    const number = make('p');
    number.append('Report number ', make('strong', '', reply.reportId), ` for ${payload.streetAddress}.`);
    const area = make('p', '', `Area: ${reply.areaName}. Estimated restoration: ${fmtTime(reply.estimatedRestoration)}.`);

    // Nothing the customer typed stays behind on a shared computer.
    form.reset();
    showWireWarning();
    form.hidden = true;

    const box = byId('confirm');
    box.replaceChildren(heading, number, area);
    box.hidden = false;
    heading.focus();
  }

  // 422: show each message by its field, and anything else by the button.
  function showRejection(reply) {
    const list = reply && Array.isArray(reply.errors) ? reply.errors : [];
    const errors = {};
    const others = [];
    list.forEach(({ field, message }) => {
      if (ERROR_FIELDS.includes(field)) {
        errors[field] = message;
      } else {
        others.push(message);
      }
    });
    if (others.length > 0 || list.length === 0) {
      showFailure(`${others.join(' ') || 'We could not accept this report.'} Your report was not sent. If you need help, call`);
      byId('sendBtn').focus();
    }
    showErrors(errors);
  }

  async function sendReport(event) {
    event.preventDefault();
    if (sending) {
      return;
    }
    showFailure('');
    const payload = readForm();
    const errors = checkReport(payload);
    showErrors(errors);
    if (Object.keys(errors).length > 0) {
      return;
    }

    setSending(true);
    let result;
    try {
      result = await request('/reports', REPORT_TIME_LIMIT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
    } catch {
      result = { status: 0, body: null };
    }
    setSending(false);

    if (result.status === 201) {
      showConfirmation(payload, result.body);
    } else if (result.status === 422) {
      showRejection(result.body);
    } else {
      showFailure(result.status === 503
        ? 'We cannot take reports online right now, and your report was not sent. Please call'
        : 'We could not confirm that your report reached us. What you typed is still here. Please try again, or call');
      byId('sendBtn').focus();
    }
  }

  /* ---------- start ---------- */

  byId('refreshBtn').addEventListener('click', refreshNow);
  byId('zipFilter').addEventListener('input', renderTable);
  document.querySelectorAll('.ro-sort').forEach(button => {
    button.addEventListener('click', () => sortBy(button.dataset.sort));
  });
  form.addEventListener('change', showWireWarning);
  form.addEventListener('submit', sendReport);
  // Browsers may put back earlier answers when the page is reloaded or reopened.
  window.addEventListener('pageshow', () => {
    showWireWarning();
    renderTable();
  });

  loadAreas();
  setInterval(loadAreas, REFRESH_EVERY);
})();
```
