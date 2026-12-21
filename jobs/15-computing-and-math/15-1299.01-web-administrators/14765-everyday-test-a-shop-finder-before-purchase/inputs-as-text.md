# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WS-014-package-acceptance-testing.pdf

[Open the file](inputs/WS-014-package-acceptance-testing.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
WS-014 rev. 6
Page 1
WS-014 Acceptance testing of third-party packages
Lindley Graphic Communications, Web Services. Owner: Albert Reed. Revision 6, March 2, 2026.
1. When this applies
Any plugin, script, widget or library that is new to a site we host, whoever picked it. It is tested on a local or staging
copy before it goes on a live host. Test the package as delivered. Do not change its code.
2. Setup
Use the client’s own page and data, not the vendor’s example. Serve the page over http on localhost or staging. Set
the test machine to Eastern time (America/New_York). Record the package version, the browser and version, the
operating system, and every package setting used. Chrome or Edge, current version, is the minimum. List any other
browser the page was run in.
3. Host checks
These are in addition to whatever the client needs the package to do.
No.
Check
Passes when
H1
Files are genuine
Checksums match the ones the publisher supplied.
H2
License
It allows use on the live site and on our staging copy, with us as the host.
H3
Weight
JavaScript, CSS and fonts together are 75 KB or less before compression. Data files are
not counted.
H4
Content security policy
Works under the policy already on the page. The policy is not loosened for a package.
H5
Outside calls
With the settings we would use, the page makes no requests to other hosts on its own.
Links a visitor clicks are fine.
H6
Clean console
With the settings we would use, no errors or warnings from the package on load, on a
search with results and on a search without.
H7
Visitor input
Anything typed in or carried in the page address shows as plain text, never as markup.
H8
Accessibility
Every control works from the keyboard. Focus is visible. Form fields have labels. Text
contrast is at least 4.5:1. Results are announced to screen readers.
H9
Screen sizes
No sideways scrolling and nothing cut off at 360, 768 and 1280 pixels wide.
H10
Missing data
If a data file does not load, the visitor sees a useful message, not a blank space.
H11
Good neighbor
Does not change the look or behavior of the rest of the page.
4. Test log
One row per test: test number, the need or check it covers (W or H number), what was done and with what input,
expected result, actual result, Pass / Fail / Not run, and defect number if it failed. Expected results come from the
client’s data or needs, not from the package’s own output. Every need and every check has at least one test.
Anything not run says why.

--- page 2 of 2 ---
WS-014 rev. 6
Page 2
5. Defects
One entry per fault, however many tests it fails. Each has steps another person can repeat, the exact input, what
should have happened, what did happen, and how far it reaches.
Severity
Meaning
Critical
Lets someone outside put content on the page or run code in it, exposes data, or takes the page down.
Major
A client must-have or a host check fails for ordinary visitors.
Minor
Wrong, but limited to a rare case or with an easy way around it for the visitor.
6. Decision
Decision
When
Accepted
Every must-have and host check passes.
Accepted with conditions
Only Minor defects are open. List the conditions and the settings to use.
Not accepted
Any Critical or Major defect is open. The decision is for this version only. A later version is
tested again.
```

## fall-mailing-zips.csv

[Open the file](inputs/fall-mailing-zips.csv) · CSV table, 3 KB

| zip | city | state | lat | lng | pieces |
|---|---|---|---|---|---|
| 27006 | Advance | NC | 35.945 | -80.440 | 863 |
| 27009 | Belews Creek | NC | 36.228 | -80.078 | 1001 |
| 27012 | Clemmons | NC | 36.005 | -80.378 | 591 |
| 27016 | Danbury | NC | 36.433 | -80.213 | 1191 |
| 27019 | Germanton | NC | 36.271 | -80.226 | 1360 |
| 27021 | King | NC | 36.281 | -80.364 | 697 |
| 27023 | Lewisville | NC | 36.089 | -80.423 | 564 |
| 27025 | Madison | NC | 36.391 | -79.984 | 516 |
| 27027 | Mayodan | NC | 36.416 | -79.972 | 420 |
| 27028 | Mocksville | NC | 35.911 | -80.563 | 1202 |
| 27030 | Mount Airy | NC | 36.501 | -80.613 | 1505 |
| 27040 | Pfafftown | NC | 36.168 | -80.373 | 972 |
| 27041 | Pilot Mountain | NC | 36.393 | -80.479 | 500 |
| 27045 | Rural Hall | NC | 36.229 | -80.295 | 834 |
| 27048 | Stoneville | NC | 36.471 | -79.903 | 1445 |
| 27051 | Walkertown | NC | 36.171 | -80.153 | 1479 |
| 27052 | Walnut Cove | NC | 36.312 | -80.142 | 1117 |
| 27055 | Yadkinville | NC | 36.132 | -80.655 | 946 |
| 27101 | Winston-Salem | NC | 36.102 | -80.222 | 733 |
| 27103 | Winston-Salem | NC | 36.067 | -80.303 | 2334 |
| 27104 | Winston-Salem | NC | 36.094 | -80.322 | 916 |
| 27105 | Winston-Salem | NC | 36.152 | -80.233 | 2778 |
| 27106 | Winston-Salem | NC | 36.142 | -80.309 | 2005 |
| 27107 | Winston-Salem | NC | 36.034 | -80.190 | 2966 |
| 27127 | Winston-Salem | NC | 36.023 | -80.262 | 3013 |
| 27203 | Asheboro | NC | 35.725 | -79.806 | 776 |
| 27205 | Asheboro | NC | 35.669 | -79.831 | 717 |
| 27214 | Browns Summit | NC | 36.206 | -79.680 | 1014 |
| 27215 | Burlington | NC | 36.062 | -79.478 | 3086 |
| 27217 | Burlington | NC | 36.136 | -79.416 | 3425 |
| 27233 | Climax | NC | 35.905 | -79.708 | 557 |
| 27235 | Colfax | NC | 36.104 | -80.014 | 1620 |
| 27244 | Elon | NC | 36.188 | -79.500 | 1071 |
| 27248 | Franklinville | NC | 35.744 | -79.692 | 1174 |
| 27249 | Gibsonville | NC | 36.132 | -79.560 | 1416 |
| 27253 | Graham | NC | 36.036 | -79.383 | 889 |
| 27260 | High Point | NC | 35.953 | -79.994 | 744 |
| 27262 | High Point | NC | 35.961 | -80.018 | 886 |
| 27263 | Archdale | NC | 35.903 | -79.957 | 1349 |
| 27265 | High Point | NC | 36.013 | -79.999 | 3046 |
| 27282 | Jamestown | NC | 35.998 | -79.934 | 562 |
| 27283 | Julian | NC | 35.910 | -79.653 | 1501 |
| 27284 | Kernersville | NC | 36.115 | -80.077 | 3129 |
| 27288 | Eden | NC | 36.503 | -79.742 | 1929 |
| 27292 | Lexington | NC | 35.769 | -80.234 | 3095 |
| 27295 | Lexington | NC | 35.872 | -80.281 | 3176 |
| 27298 | Liberty | NC | 35.858 | -79.571 | 1421 |
| 27301 | McLeansville | NC | 36.113 | -79.662 | 779 |
| 27302 | Mebane | NC | 36.104 | -79.268 | 1227 |
| 27310 | Oak Ridge | NC | 36.173 | -79.989 | 1247 |
| 27313 | Pleasant Garden | NC | 35.957 | -79.763 | 1606 |
| 27317 | Randleman | NC | 35.823 | -79.806 | 970 |
| 27320 | Reidsville | NC | 36.359 | -79.664 | 3665 |
| 27326 | Ruffin | NC | 36.461 | -79.541 | 1304 |
| 27344 | Siler City | NC | 35.723 | -79.463 | 710 |
| 27350 | Sophia | NC | 35.820 | -79.900 | 857 |
| 27357 | Stokesdale | NC | 36.237 | -79.981 | 1004 |
| 27358 | Summerfield | NC | 36.208 | -79.903 | 911 |
| 27360 | Thomasville | NC | 35.881 | -80.083 | 2077 |

… (19 more rows in the original file)

## find-a-shop-needs.docx

[Open the file](inputs/find-a-shop-needs.docx) · Word document, 37 KB

Sauratown Tire & Auto, marketing. Cheryl Wagner, updated September 10, 2026.

The cards go out to 78 ZIP codes around the Triad and up into Danville and Martinsville. Each card has a QR code with that household’s ZIP already in it. Somebody scans it, sees their shops, and calls or books. That’s the whole job. Everybody looking at this page is on Eastern time, and so are all the shops.

#### Must have

| **No.** | **What it has to do**                                                                                                                                                                                  |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| W1      | Put in a ZIP and get the five closest shops, closest first, with the miles. Start at 25 miles. If there are fewer than five in range, just show those.                                                 |
| W2      | People can switch between 10, 25 and 50 miles.                                                                                                                                                         |
| W3      | Miles are straight-line and within half a mile of right. We don’t need driving distance.                                                                                                               |
| W4      | The QR link opens with the results already showing. The links look like this: sauratowntire.com/find-a-shop/?zip=27405&c=FALL26                                                                        |
| W5      | The coupon code follows them to the booking page. From that link, the Book button for East Bessemer should go to /book/?shop=111&c=FALL26                                                              |
| W6      | Says whether each shop is open right now, and when it opens next if it isn’t. Weekday, Saturday and Sunday hours are different, and some shops are different from the others.                          |
| W7      | Holidays are right. The days each shop is closed are in the spreadsheet. Some shops also take the Friday after Thanksgiving. People drove to a locked shop last year and I heard about it for a month. |
| W8      | On a phone, tapping the number calls the shop, and there’s a directions link to the right address.                                                                                                     |
| W9      | Shops marked temp_closed or coming_soon don’t show up. Right now that’s Graham (remodel) and West Wendover (opens in November).                                                                        |
| W10     | A typo or a ZIP we don’t mail to gets a friendly note with our main number, 336-555-0100. Same if there’s no shop in range. ZIP+4 works too.                                                           |
| W11     | Every ZIP in the mailing brings up at least one shop at 25 miles.                                                                                                                                      |
| W12     | We can change a shop’s hours or add a shop by sending a new spreadsheet. No coding.                                                                                                                    |

#### Nice to have

| **No.** | **What it has to do**                                                               |
|---------|-------------------------------------------------------------------------------------|
| W13     | Pick a service (inspection, alignment and so on) and see only the shops that do it. |
| W14     | “Use my location” instead of typing a ZIP.                                          |

## lotpin-2.3.1.zip

[Open the file](inputs/lotpin-2.3.1.zip) · ZIP archive, 10 KB

```
lotpin-2.3.1/CHANGELOG.md  (761 bytes)
lotpin-2.3.1/LICENSE.txt  (1,171 bytes)
lotpin-2.3.1/README.md  (3,735 bytes)
lotpin-2.3.1/SHA256SUMS  (163 bytes)
lotpin-2.3.1/dist/lotpin.css  (1,838 bytes)
lotpin-2.3.1/dist/lotpin.js  (14,046 bytes)
lotpin-2.3.1/example/index.html  (444 bytes)
lotpin-2.3.1/example/locations.csv  (681 bytes)
lotpin-2.3.1/example/zips.csv  (104 bytes)
```

## sauratown-shops.csv

[Open the file](inputs/sauratown-shops.csv) · CSV table, 6 KB

| shop\_id | name | address | city | state | zip | phone | lat | lng | mon\_fri | sat | sun | services | closed\_dates | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | Sauratown Tire &amp; Auto, King | 612 S Main St | King | NC | 27021 | 336-555-0101 | 36.2744 | -80.3547 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 102 | Sauratown Tire &amp; Auto, Walnut Cove | 305 N Main St | Walnut Cove | NC | 27052 | 336-555-0102 | 36.2987 | -80.1421 | 7:30-18:00 | 8:00-12:30 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 103 | Sauratown Tire &amp; Auto, Peters Creek | 2840 Peters Creek Pkwy | Winston-Salem | NC | 27127 | 336-555-0103 | 36.0583 | -80.2571 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 104 | Sauratown Tire &amp; Auto, University | 5116 University Pkwy | Winston-Salem | NC | 27106 | 336-555-0104 | 36.1561 | -80.2824 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 105 | Sauratown Tire &amp; Auto, Kernersville | 731 S Main St | Kernersville | NC | 27284 | 336-555-0105 | 36.1087 | -80.0792 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 106 | Sauratown Tire &amp; Auto, Madison | 418 W Academy St | Madison | NC | 27025 | 336-555-0106 | 36.3868 | -79.9726 | 7:30-18:00 | 8:00-12:30 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-11-27;2026-12-25;2027-01-01 | active |
| 107 | O'Dell's Tire &amp; Alignment | 226 W Kings Hwy | Eden | NC | 27288 | 336-555-0107 | 36.5031 | -79.7494 | 8:00-17:30 | closed | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-11-27;2026-12-25;2027-01-01 | active |
| 108 | Sauratown Tire &amp; Auto, Reidsville | 1703 Freeway Dr | Reidsville | NC | 27320 | 336-555-0108 | 36.3419 | -79.6771 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 109 | Sauratown Tire &amp; Auto, Battleground | 3322 Battleground Ave | Greensboro | NC | 27410 | 336-555-0109 | 36.1278 | -79.8412 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 110 | Sauratown Tire &amp; Auto, Gate City Blvd | 4009 W Gate City Blvd | Greensboro | NC | 27407 | 336-555-0110 | 36.0356 | -79.8662 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 111 | Sauratown Tire &amp; Auto, East Bessemer | 1915 E Bessemer Ave | Greensboro | NC | 27405 | 336-555-0111 | 36.0893 | -79.7561 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 112 | Sauratown Tire &amp; Auto, North Main | 2507 N Main St | High Point | NC | 27262 | 336-555-0112 | 35.9978 | -80.0206 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 113 | Sauratown Tire &amp; Auto, South Main | 1840 S Main St | High Point | NC | 27260 | 336-555-0113 | 35.9337 | -79.9931 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 114 | Sauratown Tire &amp; Auto, Thomasville | 920 Randolph St | Thomasville | NC | 27360 | 336-555-0114 | 35.8698 | -80.0773 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 115 | Hutchens Tire, a Sauratown Shop | 1411 Cotton Grove Rd | Lexington | NC | 27292 | 336-555-0115 | 35.7969 | -80.2436 | 7:00-17:30 | 8:00-12:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-11-27;2026-12-25;2027-01-01 | active |
| 116 | Sauratown Tire &amp; Auto, Asheboro | 1208 N Fayetteville St | Asheboro | NC | 27203 | 336-555-0116 | 35.7276 | -79.8152 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 117 | Sauratown Tire &amp; Auto, Burlington | 2936 S Church St | Burlington | NC | 27215 | 336-555-0117 | 36.0818 | -79.4869 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 118 | Sauratown Tire &amp; Auto, Graham | 517 S Main St | Graham | NC | 27253 | 336-555-0118 | 36.0622 | -79.4008 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | temp\_closed |
| 119 | Sauratown Tire &amp; Auto, Mount Airy | 1027 Rockford St | Mount Airy | NC | 27030 | 336-555-0119 | 36.4871 | -80.6149 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 120 | Sauratown Tire &amp; Auto, Danville | 2211 Riverside Dr | Danville | VA | 24540 | 434-555-0120 | 36.5966 | -79.4204 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|VA Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 121 | Sauratown Tire &amp; Auto, Martinsville | 734 Memorial Blvd S | Martinsville | VA | 24112 | 276-555-0121 | 36.6842 | -79.8668 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|VA Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 123 | Sauratown Tire &amp; Auto, Clemmons | 2550 Lewisville-Clemmons Rd | Clemmons | NC | 27012 | 336-555-0123 | 36.0262 | -80.3844 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 124 | Sauratown Tire &amp; Auto, Mocksville | 1109 Yadkinville Rd | Mocksville | NC | 27028 | 336-555-0124 | 35.9072 | -80.5738 | 7:30-18:00 | 8:00-12:30 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 125 | Sauratown Tire &amp; Auto, Randleman Rd | 2618 Randleman Rd | Greensboro | NC | 27406 | 336-555-0125 | 36.0309 | -79.7998 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 126 | Sauratown Tire &amp; Auto, Yadkinville | 321 S State St | Yadkinville | NC | 27055 | 336-555-0126 | 36.1291 | -80.6588 | 7:30-18:00 | 8:00-12:30 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-11-27;2026-12-25;2027-01-01 | active |
| 127 | Sauratown Tire &amp; Auto, Mebane | 1246 S Fifth St | Mebane | NC | 27302 | 336-555-0127 | 36.0786 | -79.2731 | 7:30-18:00 | 8:00-14:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 128 | Sauratown Tire &amp; Auto, Siler City | 1505 E 11th St | Siler City | NC | 27344 | 336-555-0128 | 35.7349 | -79.4435 | 7:30-18:00 | 8:00-12:30 | closed | Tires\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | active |
| 129 | Sauratown Truck &amp; Fleet, Collinsville | 3340 Virginia Ave | Collinsville | VA | 24078 | 276-555-0129 ext. 4 | 36.7189 | -79.9141 | 6:30-17:00 | closed | closed | Commercial Tires\|Alignment\|Brakes\|Fleet Service | 2026-11-26;2026-11-27;2026-12-25;2027-01-01 | active |
| 130 | Sauratown Tire &amp; Auto, West Wendover | 5402 W Wendover Ave | Greensboro | NC | 27407 | 336-555-0130 | 36.0464 | -79.9263 | 7:30-18:00 | 8:00-15:00 | closed | Tires\|Alignment\|Brakes\|Oil Change\|NC Inspection | 2026-11-26;2026-12-25;2027-01-01 | coming\_soon |

## staging-find-a-shop/css/site.css

[Open the file](inputs/staging-find-a-shop/css/site.css) · style sheet, 1 KB

```
/* sauratowntire.com, shared styles. LGC job 26-4471 */
* { box-sizing: border-box; }
body { margin: 0; font: 16px/1.5 "Segoe UI", Arial, Helvetica, sans-serif; color: #222; background: #fff; }
a { color: #8a1c1c; }
a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible { outline: 3px solid #8a1c1c; outline-offset: 2px; }
.site-head { display: flex; flex-wrap: wrap; gap: 8px 24px; align-items: center; padding: 14px 20px; background: #262626; }
.brand { color: #fff; font-size: 1.25rem; font-weight: 700; text-decoration: none; }
.site-head nav { display: flex; flex-wrap: wrap; gap: 4px 18px; }
.site-head nav a { color: #fff; text-decoration: none; padding: 4px 0; }
.site-head nav a[aria-current] { border-bottom: 3px solid #f2b632; }
.site-head a:focus-visible { outline-color: #f2b632; }
main { max-width: 860px; margin: 0 auto; padding: 20px; }
.coupon { padding: 18px 20px; border: 2px dashed #8a1c1c; background: #fdf6e7; }
.coupon h1 { margin: 0 0 4px; font-size: 1.75rem; color: #8a1c1c; }
.coupon p { margin: 0; }
.finder h2 { margin: 26px 0 12px; }
.site-foot { max-width: 860px; margin: 30px auto 0; padding: 16px 20px; border-top: 1px solid #ccc; font-size: .9375rem; }
```

## staging-find-a-shop/index.html

[Open the file](inputs/staging-find-a-shop/index.html) · web page, 1 KB

```
Find a Shop | Sauratown Tire & Auto 

   Sauratown Tire & Auto 
   
     Tires 
     Service 
     Find a Shop 
     Book 

     $60 off a set of four

     Plus a free alignment check. Bring your card in, or book online and the code comes with you. Good October 5 through November 14, 2026.

     Find your shop

   Questions? Call  336-555-0100 , Monday to Friday, 7:30 AM to 6:00 PM.

   © 2026 Sauratown Tire & Auto Service, Inc.
```
