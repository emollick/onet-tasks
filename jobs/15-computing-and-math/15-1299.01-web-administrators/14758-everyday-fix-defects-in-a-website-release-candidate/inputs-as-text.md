# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-STD-014\_Web-Release-Standards\_v3.2.docx

[Open the file](inputs/DS-STD-014_Web-Release-Standards_v3.2.docx) · Word document, 39 KB

Wabash & Erie Freight Lines, Inc. \| Digital Services \| DS-STD-014, version 3.2, effective June 15, 2026 \| Owner: Grace Stallworth

#### 1. Scope

These standards cover every release to www.wabasheriefreight.com. Web QA tests against them. A release goes live when no High defect is Open and every other defect has a status in section 9.

#### 2. Files and links

2.1 File names are lower case with hyphens. The web server and the document server are case-sensitive.

2.2 Link to our own pages with root-relative paths (/shipping/claims.html).

2.3 Link to the current edition of a document. Superseded editions are taken off the document server.

2.4 Don't publish a link to a document that isn't on the document server. If the document is late, take the link out and put it back when the owner supplies the file.

#### 3. Redirects

3.1 Each retired URL goes to its replacement in one step with a 301. No chains and no 302s.

3.2 Match old URLs without regard to case. The old site ran on IIS and people linked to it every way.

3.3 Keep the query string.

3.4 Put specific rules above general ones.

#### 4. Search engines

4.1 Each page has one canonical link, to its own address on https://www.wabasheriefreight.com.

4.2 No robots noindex on public pages. Staging is blocked at the server, not in the pages.

4.3 The section sitemap lists every page in the section at its final address and nothing else.

#### 5. Accessibility

We meet WCAG 2.1 level AA.

5.1 Text contrast is at least 4.5:1. Use the palette in section 6.

5.2 Everything works by keyboard, and the focused item is always visibly marked.

5.3 A control that opens and closes something is a real button and reports its state with aria-expanded.

5.4 Forms: every field has a visible label tied to it. On a failed submit, focus moves to the first field in error, and each message is tied to its field with aria-describedby and aria-invalid. Results are announced through a status region.

5.5 Wide tables sit in a scrolling box that can take keyboard focus and has a name. Use the .table-scroll pattern.

5.6 Images that carry meaning have alt text that says what they show.

#### 6. Color palette

| **Name**        | **Hex**  | **Use**                                                           |
|-----------------|----------|-------------------------------------------------------------------|
| Canal Blue      | \#0B4F7A | Links, buttons, navigation, focus outline on light backgrounds    |
| Canal Blue Dark | \#083A5A | Hover and current page in navigation                              |
| Lantern Orange  | \#F28C28 | Rules, borders and icons only. Never text, and never behind text. |
| Lock Grey       | \#4A5560 | Secondary and hint text                                           |
| Ink             | \#1F2933 | Body text                                                         |
| Mist            | \#F3F5F6 | Panel and table heading backgrounds                               |
| Signal Red      | \#B3261E | Error messages and error borders                                  |

#### 7. Browsers and widths

7.1 Current and previous versions of Chrome, Edge, Firefox and Safari, on desktop and phone. Internet Explorer, including IE mode in Edge, is not supported and gets no fixes.

7.2 Pages work from 360 to 1920 px wide with no sideways scrolling of the page itself.

#### 8. Who owns what

Web Administration owns the pages, styles, scripts, redirects and sitemap, and corrects defects in them. Prices, tariff wording and safety wording are changed only when the owner confirms the change.

| **Item**                                                                                                    | **Owner**                           |
|-------------------------------------------------------------------------------------------------------------|-------------------------------------|
| Accessorial charges, fuel surcharge, tariffs                                                                | Ann Reed, Pricing                   |
| Terminal master. The directory shows terminals with status OPEN; closed and planned terminals are left off. | Carl Martin, Terminal Operations    |
| Hazmat content and documents                                                                                | Stephen Zhou, Safety                |
| Pickup API and the emails it sends                                                                          | Joseph Lawson, Integration Services |
| Shipment tracker (LoadLantern), inside the frame. Fixes go through a vendor ticket.                         | Raul Tucker, Vendor Management      |
| Release approval                                                                                            | Grace Stallworth, Digital Services  |

#### 9. Defect log

Web Administration fills in the columns from Status onward for every defect before the next release candidate goes to QA.

| **Status**     | **When to use it**                                                                                                                                                            |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fixed - retest | Corrected in the files. Give the cause, what was changed and which files.                                                                                                     |
| Referred       | The fix belongs to someone else. Name the owner, what you recommend they do, and what we have done or will show in the meantime. If part of it was ours and is fixed, say so. |
| Duplicate      | Same fault as another entry. Give its number.                                                                                                                                 |
| Won't fix      | Outside these standards. Give the reason and what the user can do instead.                                                                                                    |

#### 10. Release candidates

10.1 Each round of corrections is a new candidate: rc1, rc2 and so on. The zip and its top folder have the same name: release, then candidate, as in SHIP-26.06-rc3.

10.2 Same layout as the last candidate, all files included, not only the changed ones.

10.3 Update the candidate number, date and name in BUILD.txt.

## SHIP-214\_transit-times\_375px.png

[Open the file](inputs/SHIP-214_transit-times_375px.png) · picture, 68 KB

Picture, 750 x 1480 pixels (68 KB).

## SHIP-26.09-rc1.zip

[Open the file](inputs/SHIP-26.09-rc1.zip) · ZIP archive, 64 KB

```
SHIP-26.09-rc1/.htaccess  (1,734 bytes)
SHIP-26.09-rc1/BUILD.txt  (726 bytes)
SHIP-26.09-rc1/docs-listing.csv  (1,382 bytes)
SHIP-26.09-rc1/sitemap-shipping.xml  (995 bytes)
SHIP-26.09-rc1/assets/css/site.css  (4,356 bytes)
SHIP-26.09-rc1/assets/img/bol-sample.png  (32,953 bytes)
SHIP-26.09-rc1/assets/img/pallet-measure.png  (11,468 bytes)
SHIP-26.09-rc1/assets/img/wef-logo.svg  (540 bytes)
SHIP-26.09-rc1/assets/js/density.js  (1,151 bytes)
SHIP-26.09-rc1/assets/js/nav.js  (121 bytes)
SHIP-26.09-rc1/assets/js/pickup.js  (3,296 bytes)
SHIP-26.09-rc1/assets/js/terminals.js  (932 bytes)
SHIP-26.09-rc1/assets/js/track.js  (239 bytes)
SHIP-26.09-rc1/shipping/claims.html  (3,670 bytes)
SHIP-26.09-rc1/shipping/freight-class.html  (4,515 bytes)
SHIP-26.09-rc1/shipping/hazmat.html  (3,389 bytes)
SHIP-26.09-rc1/shipping/holidays.html  (3,274 bytes)
SHIP-26.09-rc1/shipping/index.html  (4,466 bytes)
SHIP-26.09-rc1/shipping/rates-tariffs.html  (5,473 bytes)
SHIP-26.09-rc1/shipping/request-pickup.html  (5,124 bytes)
SHIP-26.09-rc1/shipping/terminals.html  (12,439 bytes)
SHIP-26.09-rc1/shipping/track.html  (2,711 bytes)
SHIP-26.09-rc1/shipping/transit-times.html  (6,031 bytes)
```

## SHIP-26.09\_defect-log.xlsx

[Open the file](inputs/SHIP-26.09_defect-log.xlsx) · Excel workbook, 14 KB

**Sheet: Defects**

| SHIP-26.09 Shipper Resources: defect log, rc1 test pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tested Sept 2 to 9, 2026 on stage-www by Soo-ah Harvey (Web QA), with user testing by Yolanda Romero (Customer Service) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Title | Page or file | Severity | Found by | Date | Tested with | Steps | Expected | Actual | Evidence | Status | Cause | Resolution or recommended action | Files changed | Referred to |
| SHIP-201 | Pickup date a day late in the evening | /shipping/request-pickup.html | High | S. Harvey | 2026-09-02 | Chrome 139 / Win 11 | Open the form Wed 9/2 at 8:40 p.m. Eastern. Look at the default pickup date. | Thu 9/3 (next business day) | Fri 9/4. Same request at 2:00 p.m. correctly gave 9/3. |   | Open |   |   |   |   |
| SHIP-202 | Pickup date offers weekends and holidays | /shipping/request-pickup.html | High | S. Harvey | 2026-09-04 | Chrome 139 / Win 11 | 1. Open the form Fri 9/4 at 3:15 p.m.<br>2. Separately, type Sat 9/12, then Thu 11/26, and submit. | 1. Tue 9/8, because Mon 9/7 is Labor Day.<br>2. Both rejected. No pickup on weekends or company holidays. | 1. Sat 9/5.<br>2. Both accepted. |   | Open |   |   |   |   |
| SHIP-203 | Phone field rejects normal formats | /shipping/request-pickup.html | Medium | Y. Romero | 2026-09-03 | Edge 139 / Win 11 | Enter (260) 555-0142, 260.555.0142, 2605550142 and 260-555-0142 ext. 12. | All four accepted. Too few digits still rejected. | Only 260-555-0142 gets through. The rest give "Enter a valid phone number." |   | Open |   |   |   |   |
| SHIP-204 | Weight check wrong at both ends | /shipping/request-pickup.html | High | Y. Romero | 2026-09-03 | Edge 139 / Win 11 | Submit with weights 950, 2500, 9500, 19999, 20000 and 100000. | 1 to 19,999 lb accepted, anything over rejected. | 950, 2500 and 9500 rejected. 100000 accepted. 1200, 19999 and 20000 behave. |   | Open |   |   |   |   |
| SHIP-205 | Double-click books two pickups | /shipping/request-pickup.html | High | S. Harvey | 2026-09-08 | Chrome 139 / Win 11 | Fill in a valid request and double-click Request pickup. | One request sent. Button usable again if the request fails. | Two POSTs, two confirmations (PU-0908112 and PU-0908113). |   | Open |   |   |   |   |
| SHIP-206 | Screen reader gets no form errors or result | /shipping/request-pickup.html | High | S. Harvey | 2026-09-08 | NVDA 2026.1 / Firefox 142 | Submit the empty form. Then submit a valid one. | Standards 5.4: focus goes to the first field in error, each message is tied to its field, and the result is announced. | Focus stays on the button and nothing is read. Confirmation isn't read either. |   | Open |   |   |   |   |
| SHIP-207 | Two pickup fields have no label | /shipping/request-pickup.html | Medium | S. Harvey | 2026-09-08 | axe + manual | Run axe, then tab through with NVDA. | Every field has a visible label tied to it. | "Dock closes at" is plain text beside the field (axe: label). ZIP has only a placeholder, which axe lets through but it vanishes as you type. | axe-results\_rc1\_2026-09-08.json | Open |   |   |   |   |
| SHIP-208 | Calculator gives wrong class at tier limits | /shipping/freight-class.html | High | S. Harvey | 2026-09-03 | Chrome 139 / Win 11 | 1. 48 x 48 x 48, 1 pc, 640 lb (10.00 lb/cu ft)<br>2. 48 x 48 x 36, 1 pc, 1440 lb (30.00 lb/cu ft) | 1. Class 92.5<br>2. Class 60<br>as in the density scale on the page | 1. Class 100<br>2. Class 65 |   | Open |   |   |   |   |
| SHIP-209 | Calculator ignores number of pieces | /shipping/freight-class.html | High | Y. Romero | 2026-09-03 | Edge 139 / Win 11 | 48 x 40 x 50, 3 pieces, 1500 lb total. | 9.00 lb/cu ft, class 100 | 27.00 lb/cu ft, class 65. Same answer with 1 piece. |   | Open |   |   |   |   |
| SHIP-210 | State filter shows other states | /shipping/terminals.html | High | Y. Romero | 2026-09-03 | Edge 139 / Win 11 | Choose Indiana. | Indiana terminals only. | 14 rows, including Cincinnati, Flint, Lansing and Toledo. Missouri shows the whole list. |   | Open |   |   |   |   |
| SHIP-211 | Terminal details don't match the master | /shipping/terminals.html | High | S. Harvey | 2026-09-04 | Data check | Sampled 8 terminals against the Terminal Operations master of 9/1. | Directory matches the master for every open terminal. | 3 of 8 wrong: Toledo phone, South Bend address, Green Bay missing. The other 5 were fine. Rest of the list not checked; needs a full compare. | terminal-master\_2026-09-01.csv | Open |   |   |   |   |
| SHIP-212 | Low contrast on buttons and hint text | All pages with .btn-primary or .hint | High | S. Harvey | 2026-09-08 | axe | Run axe on all pages. | 4.5:1 or better, using the approved palette. | White on orange 2.45:1. Grey hint text 2.62:1. | axe-results\_rc1\_2026-09-08.json | Open |   |   |   |   |
| SHIP-213 | Menu and focus unusable by keyboard | All pages | High | S. Harvey | 2026-09-08 | Chrome 139 at 375 px, NVDA | Tab through any page at phone width, then at desktop width. | Menu reachable and works with Enter and Space, says if it is open or closed. Focus always visible. | Tab skips Menu. No focus outline on anything at any width. |   | Open |   |   |   |   |
| SHIP-214 | Transit page scrolls sideways on phones | /shipping/transit-times.html | Medium | S. Harvey | 2026-09-08 | Chrome device mode, 360 and 375 px | Open at 375 px. | Page fits. Only the table scrolls, inside its own box, as on the terminal page. | Whole page is 1,416 px wide. Heading and text slide off the left as you scroll. | SHIP-214\_transit-times\_375px.png | Open |   |   |   |   |
| SHIP-215 | Transit times too wide on my phone | /shipping/transit-times.html | Low | Y. Romero | 2026-09-09 | iPhone 15, Safari | Opened it on my phone to check a lane for a customer. | Should fit the screen. | Have to drag the page left and right, the menu bar doesn't stretch either. |   | Open |   |   |   |   |
| SHIP-216 | Broken links | See crawl file | High | S. Harvey | 2026-09-08 | Link crawl | Crawl all 10 pages. Mail links checked by hand. | All links resolve. | 8 links return 404 (one is the hazmat sample, logged on its own as SHIP-225). The "concealed damage" jump link on the claims page goes nowhere. The claims email link opens with a bad address. | link-crawl\_rc1\_2026-09-08.csv | Open |   |   |   |   |
| SHIP-217 | Old-site redirects failing | .htaccess | High | S. Harvey | 2026-09-08 | curl | 22 old URLs from the redirect plan. See Redirect checks tab. | One 301 straight to the planned page. | 7 of 22 fail. | Redirect checks tab | Open |   |   |   |   |
| SHIP-218 | Search engine tags left from staging | Several pages, sitemap-shipping.xml | High | S. Harvey | 2026-09-08 | View source | Check canonical, robots and sitemap against Standards section 4. | Production canonicals, no noindex, sitemap lists all 10 pages. | Canonical points to stage-www on terminals, freight-class and claims. Noindex on index and request-pickup. Sitemap still has locations.html and is missing pages. |   | Open |   |   |   |   |
| SHIP-219 | Remaining axe findings | Several pages | Medium | S. Harvey | 2026-09-08 | axe | Run axe on all pages. | No violations from our own code. | image-alt (2), heading-order (1), html-has-lang (1), skip-link (all 10 pages). | axe-results\_rc1\_2026-09-08.json | Open |   |   |   |   |
| SHIP-220 | Tracker fails accessibility checks | /shipping/track.html | High | S. Harvey | 2026-09-08 | axe | Run axe on the tracking page. | No violations. | frame-title on the iframe. Inside the frame, label on the search box and color-contrast on the help text. | axe-results\_rc1\_2026-09-08.json | Open |   |   |   |   |
| SHIP-221 | Thanksgiving dates are last year's | /shipping/holidays.html | High | Y. Romero | 2026-09-03 | Edge 139 / Win 11 | Compare with the HR 2026 holiday calendar. | Thu Nov 26 and Fri Nov 27, 2026 | Thursday, November 27 and Friday, November 28. All the others match. |   | Open |   |   |   |   |
| SHIP-222 | Two prices for limited access | /shipping/rates-tariffs.html | High | Y. Romero | 2026-09-03 | Edge 139 / Win 11 | Compare Item 565 in the table with the answer under "What counts as a limited access location?" | One price. | \$95.00 in the table, \$120.00 in the answer. I don't know which is right. |   | Open |   |   |   |   |
| SHIP-223 | Confirmation email leaves out terminal | Pickup confirmation email | Medium | S. Harvey | 2026-09-08 | Outlook | Submit a pickup from ZIP 46802 and open the email. | "...handled by our Fort Wayne terminal." | "...handled by our  terminal." Same on 3 of 3 tries. The API response on screen did include "originTerminal":"FWA". Email footer shows template PICKUP\_CONF\_02. |   | Open |   |   |   |   |
| SHIP-224 | PRO not filled in from link in IE mode | /shipping/track.html?pro=417220836 | Low | Y. Romero | 2026-09-09 | Edge 139, IE mode | Open the tracking link from the old dispatch screen, which forces IE mode. | Tracker opens with the PRO filled in. | Tracker opens blank. Same link is fine in normal Edge and Chrome. |   | Open |   |   |   |   |
| SHIP-225 | Sample hazmat shipping paper missing | /shipping/hazmat.html | Medium | S. Harvey | 2026-09-08 | Link crawl | Click Sample hazmat shipping paper (PDF). | PDF opens. | 404. Not on the document server under any name. S. Zhou says Safety is still working on it, no date. | link-crawl\_rc1\_2026-09-08.csv | Open |   |   |   |   |

… (more columns in the original file)

**Sheet: Redirect checks**

| Redirect checks, rc1, 9/8/2026 (SHIP-217) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| curl -sIL against stage-www. Planned target is from the approved redirect plan. |   |   |   |   |   |   |   |   |
| No. | Old URL | Planned target | First status | Redirects followed | Ended at | Final status | Result | rc2 result |
| 1 | /services/ltl.aspx | /shipping/ | 301 | 1 | /shipping/ | 200 | Pass |   |
| 2 | /services/ltl/terminals.aspx | /shipping/terminals.html | 301 | 1 | /shipping/terminals.html | 200 | Pass |   |
| 3 | /terminal-locator.aspx | /shipping/terminals.html | 301 | 2 | /shipping/terminals.html | 200 | Fail |   |
| 4 | /shipping/locations.html | /shipping/terminals.html | 301 | 1 | /shipping/terminals.html | 200 | Pass |   |
| 5 | /tools/transit-time.aspx | /shipping/transit-times.html | 301 | 1 | /shipping/transit-times.html | 200 | Pass |   |
| 6 | /tools/density-calculator.aspx | /shipping/freight-class.html | 301 | 1 | /shipping/ | 200 | Fail |   |
| 7 | /tools/zip-lookup.aspx | /shipping/ | 301 | 1 | /shipping/ | 200 | Pass |   |
| 8 | /tools/ | /shipping/ | 301 | 1 | /shipping/ | 200 | Pass |   |
| 9 | /pickup | /shipping/request-pickup.html | 302 | 1 | /shipping/request-pickup.html | 200 | Fail |   |
| 10 | /pickup/schedule.aspx | /shipping/request-pickup.html | 301 | 1 | /shipping/request-pickup.html | 200 | Pass |   |
| 11 | /track.aspx?pro=417220836 | /shipping/track.html?pro=417220836 | 301 | 1 | /shipping/track.html | 200 | Fail |   |
| 12 | /forms/bol.aspx | /docs/bol/wef-bol-short-form.pdf | 301 | 1 | /docs/bol/wef-bol-short-form.pdf | 200 | Pass |   |
| 13 | /Forms/BOL.aspx | /docs/bol/wef-bol-short-form.pdf | 404 | 0 | /Forms/BOL.aspx | 404 | Fail |   |
| 14 | /forms/claim-form.aspx | /docs/claims/wef-cargo-claim-form-2026.pdf | 301 | 1 | /docs/claims/wef-cargo-claim-form-2026.pdf | 200 | Pass |   |
| 15 | /claims.aspx | /shipping/claims.html | 301 | 1 | /shipping/claims.html | 200 | Pass |   |
| 16 | /claims/concealed-damage.aspx | /shipping/claims.html#concealed-damage | 301 | 1 | /shipping/claims.html#concealed-damage | 200 | Pass |   |
| 17 | /claims/packaging.aspx | /docs/claims/wef-packaging-guide.pdf | 301 | 1 | /docs/claims/wef-packaging-guide.pdf | 200 | Pass |   |
| 18 | /rates/rules-tariff.aspx | /shipping/rates-tariffs.html#rules | 301 | 1 | /shipping/rates-tariffs.html#rules | 200 | Pass |   |
| 19 | /rates/fuel.aspx | /shipping/rates-tariffs.html#fuel | 301 | Over 20 | Too many redirects | None | Fail |   |
| 20 | /fuel-surcharge | /shipping/rates-tariffs.html#fuel | 301 | Over 20 | Too many redirects | None | Fail |   |
| 21 | /hazmat/default.aspx | /shipping/hazmat.html | 301 | 1 | /shipping/hazmat.html | 200 | Pass |   |
| 22 | /about/holidays.aspx | /shipping/holidays.html | 301 | 1 | /shipping/holidays.html | 200 | Pass |   |

**Sheet: Run summary**

| Run summary, rc1 |   |   |   |   |
|---|---|---|---|---|
| Area | Checks | Passed | Failed | Defects |
| Pickup request form | 31 | 23 | 8 | SHIP-201 to 207, 223 |
| Freight class calculator | 16 | 13 | 3 | SHIP-208, 209 |
| Terminal directory filter | 11 | 5 | 6 | SHIP-210 |
| Terminal details, sample | 8 | 5 | 3 | SHIP-211 |
| Page content read-through | 10 | 8 | 2 | SHIP-221, 222 |
| Links followed by crawler | 192 | 173 | 19 | SHIP-216, 219 (skip links), 225 |
| Old-site redirects | 22 | 15 | 7 | SHIP-217 |
| axe, pages with no violations | 10 | 0 | 10 | SHIP-207, 212, 219, 220 |
| Keyboard and screen reader | 12 | 9 | 3 | SHIP-206, 207, 213 |
| Phone and tablet widths | 20 | 18 | 2 | SHIP-214, 215 |
| Search tags and sitemap | 21 | 15 | 6 | SHIP-218 |
| User testing, scripted tasks | 14 | 12 | 2 | SHIP-215, 224 |

## axe-results\_rc1\_2026-09-08.json

[Open the file](inputs/axe-results_rc1_2026-09-08.json) · JSON data, 16 KB

```
[
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/",
    "timestamp": "2026-09-08T14:10:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "color-contrast",
        "impact": "serious",
        "tags": [
          "wcag2aa",
          "wcag143"
        ],
        "help": "Elements must meet minimum color contrast ratio thresholds",
        "nodes": [
          {
            "html": "<a class=\"btn-primary\" href=\"/shipping/request-pickup.html\">Request a pickup</a>",
            "impact": "serious",
            "target": [
              ".btn-primary"
            ],
            "failureSummary": "Fix any of the following:\n  Element has insufficient color contrast of 2.45 (foreground color: #ffffff, background color: #f28c28, font size: 12.0pt (16px), font weight: normal). Expected contrast ratio of 4.5:1"
          }
        ]
      },
      {
        "id": "image-alt",
        "impact": "critical",
        "tags": [
          "wcag2a",
          "wcag111"
        ],
        "help": "Images must have alternative text",
        "nodes": [
          {
            "html": "<img src=\"/assets/img/bol-sample.png\" width=\"260\" height=\"336\">",
            "impact": "critical",
            "target": [
              "img"
            ],
            "failureSummary": "Fix any of the following:\n  Element does not have an alt attribute"
          }
        ]
      },
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/claims.html",
    "timestamp": "2026-09-08T14:11:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "heading-order",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "Heading levels should only increase by one",
        "nodes": [
          {
            "html": "<h4 id=\"concealed-damage\">Concealed damage</h4>",
            "impact": "moderate",
            "target": [
              "#concealed-damage"
            ],
            "failureSummary": "Fix any of the following:\n  Heading order invalid"
          }
        ]
      },
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/freight-class.html",
    "timestamp": "2026-09-08T14:12:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "color-contrast",
        "impact": "serious",
        "tags": [
          "wcag2aa",
          "wcag143"
        ],
        "help": "Elements must meet minimum color contrast ratio thresholds",
        "nodes": [
          {
            "html": "<button type=\"submit\" class=\"btn-primary\">Calculate</button>",
            "impact": "serious",
            "target": [
              ".btn-primary"
            ],
            "failureSummary": "Fix any of the following:\n  Element has insufficient color contrast of 2.45 (foreground color: #ffffff, background color: #f28c28, font size: 12.0pt (16px), font weight: normal). Expected contrast ratio of 4.5:1"
          },
          {
            "html": "<p class=\"hint\">The calculator gives an estimate. The NMFC item for your commodity governs, and some items are not classed by density.</p>",
            "impact": "serious",
            "target": [
              ".hint"
            ],
            "failureSummary": "Fix any of the following:\n  Element has insufficient color contrast of 2.62 (foreground color: #98a1a8, background color: #ffffff, font size: 11.2pt (15px), font weight: normal). Expected contrast ratio of 4.5:1"
          }
        ]
      },
      {
        "id": "image-alt",
        "impact": "critical",
        "tags": [
          "wcag2a",
          "wcag111"
        ],
        "help": "Images must have alternative text",
        "nodes": [
          {
            "html": "<img src=\"/assets/img/pallet-measure.png\" width=\"320\" height=\"260\">",
            "impact": "critical",
            "target": [
              "img"
            ],
            "failureSummary": "Fix any of the following:\n  Element does not have an alt attribute"
          }
        ]
      },
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/hazmat.html",
    "timestamp": "2026-09-08T14:13:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "html-has-lang",
        "impact": "serious",
        "tags": [
          "wcag2a",
          "wcag311"
        ],
        "help": "<html> element must have a lang attribute",
        "nodes": [
          {
            "html": "<html>",
            "impact": "serious",
            "target": [
              "html"
            ],
            "failureSummary": "Fix any of the following:\n  The <html> element does not have a lang attribute"
          }
        ]
      },
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/holidays.html",
    "timestamp": "2026-09-08T14:14:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/rates-tariffs.html",
    "timestamp": "2026-09-08T14:15:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/request-pickup.html",
    "timestamp": "2026-09-08T14:16:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {
        "id": "color-contrast",
        "impact": "serious",
        "tags": [
          "wcag2aa",
          "wcag143"
        ],
        "help": "Elements must meet minimum color contrast ratio thresholds",
        "nodes": [
          {
            "html": "<span class=\"hint\">Include an extension if you have one.</span>",
            "impact": "serious",
            "target": [
              ".hint"
            ],
            "failureSummary": "Fix any of the following:\n  Element has insufficient color contrast of 2.62 (foreground color: #98a1a8, background color: #ffffff, font size: 11.2pt (15px), font weight: normal). Expected contrast ratio of 4.5:1"
          },
          {
            "html": "<button id=\"pickup-submit\" type=\"submit\" class=\"btn-primary\">Request pickup</button>",
            "impact": "serious",
            "target": [
              "#pickup-submit"
            ],
            "failureSummary": "Fix any of the following:\n  Element has insufficient color contrast of 2.45 (foreground color: #ffffff, background color: #f28c28, font size: 12.0pt (16px), font weight: normal). Expected contrast ratio of 4.5:1"
          }
        ]
      },
      {
        "id": "label",
        "impact": "critical",
        "tags": [
          "wcag2a",
          "wcag412"
        ],
        "help": "Form elements must have labels",
        "nodes": [
          {
            "html": "<input id=\"close\" name=\"close\" type=\"time\" value=\"17:00\">",
            "impact": "critical",
            "target": [
              "#close"
            ],
            "failureSummary": "Fix any of the following:\n  Form element does not have an implicit (wrapped) or explicit <label>"
          }
        ]
      },
      {
        "id": "skip-link",
        "impact": "moderate",
        "tags": [
          "best-practice"
        ],
        "help": "The skip-link target should exist and be focusable",
        "nodes": [
          {
            "html": "<a class=\"skip-link\" href=\"#main\">Skip to main content</a>",
            "impact": "moderate",
            "target": [
              ".skip-link"
            ],
            "failureSummary": "Fix any of the following:\n  No skip link target"
          }
        ]
      }
    ]
  },
  {
    "url": "https://stage-www.wabasheriefreight.com/shipping/terminals.html",
    "timestamp": "2026-09-08T14:17:07.000Z",
    "testEngine": {
      "name": "axe-core",
      "version": "4.10.3"
    },
    "testEnvironment": {
      "windowWidth": 1366,
      "windowHeight": 900
    },
    "violations": [
      {

… (the rest is in the original file)
```

## link-crawl\_rc1\_2026-09-08.csv

[Open the file](inputs/link-crawl_rc1_2026-09-08.csv) · CSV table, 34 KB

| Source page | Position | Link text | Destination | Status code | Status | Fragment found |
|---|---|---|---|---|---|---|
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Skip to main content | https://stage-www.wabasheriefreight.com/shipping/#main | 200 | OK | No |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Wabash &amp; Erie Freight Lines home | https://stage-www.wabasheriefreight.com/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Shipper resources | https://stage-www.wabasheriefreight.com/shipping/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Request a pickup | https://stage-www.wabasheriefreight.com/shipping/request-pickup.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Track | https://stage-www.wabasheriefreight.com/shipping/track.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Terminals | https://stage-www.wabasheriefreight.com/shipping/terminals.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Transit times | https://stage-www.wabasheriefreight.com/shipping/transit-times.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Freight class | https://stage-www.wabasheriefreight.com/shipping/freight-class.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Rates &amp; tariffs | https://stage-www.wabasheriefreight.com/shipping/rates-tariffs.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Claims | https://stage-www.wabasheriefreight.com/shipping/claims.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Hazmat | https://stage-www.wabasheriefreight.com/shipping/hazmat.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Header | Holidays | https://stage-www.wabasheriefreight.com/shipping/holidays.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Request a pickup | https://stage-www.wabasheriefreight.com/shipping/request-pickup.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Track a shipment | https://stage-www.wabasheriefreight.com/shipping/track.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Find a terminal | https://stage-www.wabasheriefreight.com/shipping/terminal.html | 404 | Not Found |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Check transit times | https://stage-www.wabasheriefreight.com/shipping/transit-times.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Work out freight class | https://stage-www.wabasheriefreight.com/shipping/freight-class.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | See charges and tariffs | https://stage-www.wabasheriefreight.com/shipping/rates-tariffs.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Ship hazardous materials | https://stage-www.wabasheriefreight.com/shipping/hazmat.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | File a cargo claim | https://stage-www.wabasheriefreight.com/shipping/claims.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Bill of lading, short form (PDF) | https://stage-www.wabasheriefreight.com/docs/bol/WEF-BOL-Short-Form.pdf | 404 | Not Found |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | How to complete the bill of lading (PDF) | https://stage-www.wabasheriefreight.com/docs/bol/wef-bol-instructions.pdf | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | Pallet label template (PDF) | https://stage-www.wabasheriefreight.com/docs/labels/wef-pallet-label-template.pdf | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Content | holiday schedule | https://stage-www.wabasheriefreight.com/shipping/holidays.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Footer | 800-555-0140 | tel:+18005550140 |   | Not checked |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Footer | Contact us | https://stage-www.wabasheriefreight.com/contact/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Footer | Careers | https://stage-www.wabasheriefreight.com/careers/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Footer | About | https://stage-www.wabasheriefreight.com/about/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/ | Footer | Privacy | https://stage-www.wabasheriefreight.com/privacy/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | Skip to main content | https://stage-www.wabasheriefreight.com/shipping/claims.html#main | 200 | OK | No |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Wabash &amp; Erie Freight Lines home | https://stage-www.wabasheriefreight.com/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Shipper resources | https://stage-www.wabasheriefreight.com/shipping/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Request a pickup | https://stage-www.wabasheriefreight.com/shipping/request-pickup.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Track | https://stage-www.wabasheriefreight.com/shipping/track.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Terminals | https://stage-www.wabasheriefreight.com/shipping/terminals.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Transit times | https://stage-www.wabasheriefreight.com/shipping/transit-times.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Freight class | https://stage-www.wabasheriefreight.com/shipping/freight-class.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Rates &amp; tariffs | https://stage-www.wabasheriefreight.com/shipping/rates-tariffs.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Claims | https://stage-www.wabasheriefreight.com/shipping/claims.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Hazmat | https://stage-www.wabasheriefreight.com/shipping/hazmat.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Header | Holidays | https://stage-www.wabasheriefreight.com/shipping/holidays.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | file a claim | https://stage-www.wabasheriefreight.com/shipping/claims.html#file | 200 | OK | Yes |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | concealed damage | https://stage-www.wabasheriefreight.com/shipping/claims.html#concealed | 200 | OK | No |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | what happens next | https://stage-www.wabasheriefreight.com/shipping/claims.html#after | 200 | OK | Yes |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | cargo claim form (PDF) | https://stage-www.wabasheriefreight.com/docs/claims/WEF-Cargo-Claim-Form.pdf | 404 | Not Found |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | claims@wabasheriefreight.com | mailto:claims@wabasheriefreight,com |   | Not checked |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Content | packaging guide (PDF) | https://stage-www.wabasheriefreight.com/docs/claims/wef-packaging-guide.pdf | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Footer | 800-555-0140 | tel:+18005550140 |   | Not checked |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Footer | Contact us | https://stage-www.wabasheriefreight.com/about/contact-us.html | 404 | Not Found |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Footer | Careers | https://stage-www.wabasheriefreight.com/careers/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Footer | About | https://stage-www.wabasheriefreight.com/about/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/claims.html | Footer | Privacy | https://stage-www.wabasheriefreight.com/privacy/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Content | Skip to main content | https://stage-www.wabasheriefreight.com/shipping/freight-class.html#main | 200 | OK | No |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Header | Wabash &amp; Erie Freight Lines home | https://stage-www.wabasheriefreight.com/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Header | Shipper resources | https://stage-www.wabasheriefreight.com/shipping/ | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Header | Request a pickup | https://stage-www.wabasheriefreight.com/shipping/request-pickup.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Header | Track | https://stage-www.wabasheriefreight.com/shipping/track.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Header | Terminals | https://stage-www.wabasheriefreight.com/shipping/terminals.html | 200 | OK |   |
| https://stage-www.wabasheriefreight.com/shipping/freight-class.html | Header | Transit times | https://stage-www.wabasheriefreight.com/shipping/transit-times.html | 200 | OK |   |

… (180 more rows in the original file)

## terminal-master\_2026-09-01.csv

[Open the file](inputs/terminal-master_2026-09-01.csv) · CSV table, 3 KB

| term\_code | city | state | street | zip | phone | dock\_days | dock\_open | dock\_close | status | status\_date | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AZO | Kalamazoo | MI | 4410 Covington Rd | 49001 | 269-555-0117 | M-F | 0700 | 1800 | OPEN | 1994-03-01 |   |
| BNA | Nashville | TN | 1185 Elm Hill Pike | 37210 | 615-555-0164 | M-F | 0700 | 1900 | OPEN | 2011-05-16 |   |
| CAK | Akron | OH | 2770 Gilchrist Rd | 44305 | 330-555-0128 | M-F | 0600 | 2000 | OPEN | 1988-09-12 |   |
| CHI | McCook | IL | 8700 W 47th St | 60525 | 708-555-0151 | M-Sa | 0500 | 2200 | OPEN | 1979-04-02 |   |
| CLE | Cleveland | OH | 5300 Hummel Rd | 44142 | 216-555-0173 | M-F | 0600 | 2000 | OPEN | 1981-06-15 |   |
| CMH | Columbus | OH | 3995 Fisher Rd | 43228 | 614-555-0109 | M-Sa | 0600 | 2100 | OPEN | 1984-02-06 |   |
| CMI | Champaign | IL | 2609 N Mattis Ave | 61822 | 217-555-0136 | M-F | 0700 | 1800 | OPEN | 2003-10-20 |   |
| CVG | Cincinnati | OH | 11240 Mosteller Rd | 45241 | 513-555-0182 | M-F | 0600 | 2000 | OPEN | 1986-11-03 |   |
| DAY | Dayton | OH | 2121 Harshman Rd | 45424 | 937-555-0145 | M-F | 0700 | 1900 | OPEN | 1986-11-03 |   |
| DET | Detroit | MI | 9400 Central Ave | 48204 | 313-555-0120 | M-Sa | 0500 | 2200 | OPEN | 1980-01-14 |   |
| DSM | Des Moines | IA | 4747 NE 22nd St | 50313 | 515-555-0158 | M-F | 0700 | 1800 | OPEN | 2008-08-04 |   |
| DVN | Davenport | IA | 6310 N Brady St | 52806 | 563-555-0113 | M-F | 0700 | 1800 | OPEN | 2008-08-04 |   |
| ERI | Erie | PA | 1920 Pittsburgh Ave | 16505 | 814-555-0177 | M-F | 0700 | 1800 | OPEN | 1992-04-27 |   |
| EVV | Evansville | IN | 7501 Baumgart Rd | 47725 | 812-555-0131 | M-F | 0700 | 1900 | OPEN | 1990-07-09 |   |
| FNT | Flint | MI | 3225 Lapeer Rd | 48503 | 810-555-0166 | M-F | 0700 | 1800 | OPEN | 1995-01-23 |   |
| FWA | Fort Wayne | IN | 4900 Adams Center Rd | 46806 | 260-555-0100 | M-Sa | 0500 | 2300 | OPEN | 1952-06-02 |   |
| GRB | Green Bay | WI | 1640 Lime Kiln Rd | 54302 | 920-555-0139 | M-F | 0700 | 1800 | OPEN | 2026-07-13 | New terminal |
| GRR | Grand Rapids | MI | 3838 Roger B Chaffee Blvd SE | 49548 | 616-555-0104 | M-F | 0600 | 2000 | OPEN | 1985-03-18 |   |
| GYY | Gary | IN | 6100 W Chicago Ave | 46406 | 219-555-0148 | M-F | 0600 | 2000 | OPEN | 1982-10-25 |   |
| IND | Indianapolis | IN | 2350 S Tibbs Ave | 46241 | 317-555-0122 | M-Sa | 0500 | 2300 | OPEN | 1968-05-06 |   |
| LAF | Lafayette | IN | 3600 Haggerty Ln | 47905 | 765-555-0155 | M-F | 0600 | 1900 | OPEN | 1989-08-21 | Dock hours extended 8/3/26 |
| LAN | Lansing | MI | 5015 N Grand River Ave | 48906 | 517-555-0111 | M-F | 0700 | 1800 | OPEN | 1995-01-23 |   |
| LEX | Lexington | KY | 1780 Old Frankfort Pike | 40504 | 859-555-0186 | M-F | 0700 | 1800 | OPEN | 2001-03-12 |   |
| LIM | Lima | OH | 1455 Neubrecht Rd | 45801 | 419-555-0142 | M-F | 0700 | 1800 | OPEN | 1975-09-29 |   |
| MKE | Milwaukee | WI | 6655 S 13th St | 53221 | 414-555-0160 | M-F | 0600 | 2000 | OPEN | 1991-05-13 |   |
| MSN | Madison | WI | 3102 Progress Rd | 53716 | 608-555-0179 | M-F | 0700 | 1800 | OPEN | 1999-06-07 |   |
| MSP | Fridley | MN | 7585 Commerce Ln NE | 55432 | 763-555-0125 | M-F | 0600 | 2000 | OPEN | 2014-09-15 |   |
| MUN | Muncie | IN | 2801 S Cowan Rd | 47302 | 765-555-0108 | M-F | 0800 | 1700 | CLOSED | 2023-12-29 | Consolidated into FWA and IND |
| PIA | Peoria | IL | 5925 W Plank Rd | 61604 | 309-555-0134 | M-F | 0700 | 1800 | OPEN | 2003-10-20 |   |
| PIT | Pittsburgh | PA | 290 Bilmar Dr | 15205 | 412-555-0170 | M-F | 0600 | 2000 | OPEN | 1992-04-27 |   |
| RFD | Rockford | IL | 4680 Kishwaukee St | 61109 | 815-555-0106 | M-F | 0700 | 1800 | OPEN | 1997-02-10 |   |
| SBN | South Bend | IN | 25770 Edison Rd | 46628 | 574-555-0119 | M-F | 0600 | 1900 | OPEN | 2026-06-22 | Relocated from 3333 N Kenmore St 6/22/26 |
| SDF | Louisville | KY | 4501 Robards Ln | 40218 | 502-555-0153 | M-F | 0600 | 2000 | OPEN | 1998-04-20 |   |
| STL | St. Louis | MO | 1330 Hall St | 63147 | 314-555-0127 | M-F | 0600 | 2000 | OPEN | 2000-07-31 |   |
| TOL | Toledo | OH | 1825 Matzinger Rd | 43612 | 419-555-0168 | M-F | 0600 | 2000 | OPEN | 1971-03-08 |   |
| TVC | Traverse City | MI | 2250 Cass Rd | 49684 | 231-555-0115 | M-F | 0800 | 1700 | PLANNED | 2026-10-05 | Opens 10/5/26 |
| YNG | Youngstown | OH | 740 Salt Springs Rd | 44509 | 330-555-0190 | M-F | 0700 | 1800 | CLOSED | 2026-07-31 | Consolidated into CAK |
