# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_C\_Selection\_Schedule\_Completed.xlsx

[Open the file](output/Exhibit_C_Selection_Schedule_Completed.xlsx) · Excel workbook, 196 KB

**Sheet: Exhibit C**

| Exhibit C: Technology selection schedule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Antelope Draw Water Conservancy District. Project 2026-03, replacement of RideLog. |   |   |   |   |   |   |   |   |
| One selection per line. Give the exact version to be installed. Write "none published" where a product has no end date. |   |   |   |   |   |   |   |   |
| Versions are those current on January 12, 2026. Install the newest fix release in the same line on the day. Dollar differences are over five years, from the Cost lines sheet. |   |   |   |   |   |   |   |   |
| Item | What is being selected | Selected product | Version | Licence | Security fixes end (published date) | Oldest District device or browser it must run on | Why this one | Runner-up, and why not |
| 1 | Language for the browser side | TypeScript | 5.9.3 | Apache 2.0 | none published | Turned into plain JavaScript by item 3, so it runs on Chrome 109 (PC-07) and Safari 15.6 (iPad mini 4, T-09 and T-12) | Finds many mistakes before a release goes out, which matters when one person looks after the system. No extra build hours on the estimating sheet. Lark Bunting chose it too. | Plain JavaScript. Tammy Chavez knows it, but it adds 6 upkeep hours a year for tracing faults (\$3,759 over five years). |
| 2 | User interface framework | Vue | 3.5.26 | MIT | none published | Chrome 109 (PC-07) and Safari 15.6 (iPad mini 4, T-09 and T-12) | Tammy Chavez has used Vue 2 on the permit site and Kestrel has done nine Vue jobs. Lowest hours of the five frameworks estimated. | React 19. Meets the policy, but costs \$5,436 more over five years and is new to Tammy Chavez. |
| 3 | Build tool, and the oldest browsers it is set to build for | Vite | 7.3.1<br>Builds for: Chrome 109, Edge 109, Firefox 115, Safari 15.6 (Mac, iPhone, iPad) | MIT | none published | The build targets are set by PC-07 (Chrome 109) and the iPad mini 4 (Safari 15.6) | These targets cover 99.3% of 2025 portal sessions. They must be typed in: Vite's own default starts at Safari 16.0, which gives 96.6%, misses R-16 and locks out the iPad mini 4s. | webpack 5. Does the same job for \$6,038 more over five years. |
| 4 | Styles and screen components | Bootstrap | 5.3.8 | MIT | none published | Chrome 109 (PC-07) and Safari 15.6 (iPad mini 4, T-09 and T-12) | Its published browser list goes back well past Chrome 109 and Safari 15.6. Fewest hours of the three. | Tailwind CSS 4 (Lark Bunting's choice). Needs Chrome 111 and Safari 16.4, so it fails on PC-07 and the iPad mini 4s. Also \$1,954 more. |
| 5 | Storage on the tablet | IndexedDB (built into the browser) with the Dexie library | Dexie 4.2.1 | Apache 2.0 | none published | Field app only: Chrome 138 on Android 9 (Galaxy Tab Active2) and Safari 15.6 (iPad mini 4) | Each record and each original photo file is written to the tablet before the screen says 'saved', so a flat battery or an expired sign-in loses nothing. | SQLite compiled to WebAssembly. Works, but costs \$11,573 more over five years and offers nothing this app needs. |
| 6 | Opening and running with no signal | Workbox service worker, with the app placed on the home screen from the browser | 7.4.0 | MIT | none published | Field app only: Chrome 138 on Android 9 (Galaxy Tab Active2) and Safari 15.6 (iPad mini 4) | Keeps the whole app on the tablet so it opens with no signal. The home screen icon matters on iPads: Safari can clear a site's stored data after seven days without use, and home screen apps are spared that. | Hand-written service worker. Same result, \$7,064 more, and harder for Tammy Chavez to look after. |
| 7 | Sending waiting records and photos | Own send queue with resumable photo upload, started by Chrome's Background Sync on Android | 1.0, written for this project | No outside code. The contract should give the District free use | none published (our own code) | Field app only: Chrome 138 on Android 9 (Galaxy Tab Active2) and Safari 15.6 (iPad mini 4) | Sends in small pieces, resumes after a dropped signal and checks each photo arrived byte for byte. Android sends with the app closed. iPads have no such feature and send when the app is next opened (R-13 partly met). | CouchDB replication. A second database for Tammy Chavez to run, \$12,126 more. A hosted sync service is \$6,463 cheaper before its charges but fails Policy 7.4.2. |
| 8 | Connection to the LT-300 logger | Web Bluetooth (built into Chrome on Android) | No version of its own. Chrome 138 or newer on Android | Browser feature, no licence | none published | Chrome 138 on Android 9 (Galaxy Tab Active2). Not available in any browser on an iPad | The only way to read the LT-300 from a web page. It works only on Android, so all 12 logger routes get Android tablets. | An installed shell app for the iPads (Capacitor). Adds \$60,625 over five years and needs app distribution and device management, which R-04 rules out. Typed entry fails R-09. |
| 9 | Map display | MapLibre GL JS | 5.15.0 | BSD 3-clause | none published | Field app only: Chrome 138 on Android 9 (Galaxy Tab Active2) and Safari 15.6 (iPad mini 4) | Draws the map from a file on the tablet with no signal, key or fee. Released within the last 12 months, as Policy 7.4.3 asks. | Leaflet 1.9.4. \$2,254 cheaper, but its last full release was May 2023, so it fails Policy 7.4.3. Mapbox GL JS 3 (Lark Bunting) needs a key and paid terms and fails 7.4.4. |
| 10 | Map data and file format | Own map packs, one per route, in PMTiles format, from USGS and County public data | PMTiles format 3; pmtiles reader 4.3.0 | BSD 3-clause (reader). Public data | none published | Field app only: Chrome 138 on Android 9 (Galaxy Tab Active2) and Safari 15.6 (iPad mini 4) | The 22 trial packs already exist and are the sizes used in the storage check. They sit on the tablet and belong to the District. | Vendor tile service. \$6,112 cheaper before charges, but needs a signal (R-08, R-10) and an outside vendor (Policy 7.4.2). |
| 11 | Server language | PHP | 8.4.16 | PHP License 3.01 | December 31, 2028 | Not applicable: runs on the server | Tammy Chavez works in PHP every week. Support runs nine months past the April 1, 2028 policy date. Installed from Ondrej Sury's packages (ppa:ondrej/php), which are builds of the PHP project's own releases. | PHP 8.3, the version that comes with Ubuntu 24.04. Its own project ends fixes December 31, 2027, three months short. Ubuntu's carried-back fixes do not count under 7.4.3. |
| 12 | Server framework | Symfony | 7.4.3 (long-term support) | MIT | November 2029 | Not applicable: runs on the server | The only PHP framework on the sheet that passes the policy. Laravel is itself built on parts of Symfony, and 12 hours of training for Tammy Chavez are in the price. | Laravel 12. \$5,486 cheaper and Tammy Chavez's preference, but fixes end February 24, 2027. Laravel 13 is not out; its announced end, the first quarter of 2028, is also too early. |
| 13 | Database | MySQL Community Server | 8.4.7 (long-term support) | GPL 2.0 (database servers are outside Policy 7.4.4) | April 30, 2029 (Premier Support) | Not applicable: runs on the server | Straight carry-over from RideLog and the lowest hours. Must be installed from MySQL's own download site: Ubuntu 24.04 supplies 8.0, whose fixes end April 30, 2026. | PostgreSQL 18. Very sound and supported to November 2030, but converting tables and reports costs \$2,930 more. |
| 14 | Server operating system | Ubuntu Server LTS | 24.04.3 | Open source (operating systems are outside Policy 7.4.4) | April 2029 (standard support) | Not applicable: runs on the server | Tammy Chavez runs Ubuntu now. County IT can supply two new servers in about a week. | Ubuntu 22.04, what RideLog runs on. Standard support ends April 2027, a year short. Debian 13 passes (August 2028) but is new to Tammy Chavez. |
| 15 | Sign-in, staff and shareholders | Staff: Microsoft Entra ID. Shareholders: own accounts in our database, using Symfony Security | Entra ID: hosted, no version<br>Symfony Security 7.4.3<br>league/oauth2-client 2.9.0 | Entra ID is in the District's Microsoft 365 plan. Others MIT | Symfony: November 2029. Entra ID and oauth2-client: none published | Chrome 109 (PC-07) and Safari 15.6 (iPad mini 4, T-09 and T-12) | Staff use the account and Authenticator app they have, ending within 24 hours. No fee for each person. Microsoft 365 is the one hosted service Policy 7.4.2 allows. | Third-party sign-in service, as Lark Bunting proposes. \$2,930 cheaper before charges, but shareholder sign-in would depend on an outside vendor (Policy 7.4.2). |
| 16 | Statement PDF | Dompdf | 3.1.4 | LGPL 2.1, used unchanged | none published | Made on the server. Opens on every device as an ordinary PDF | A true PDF file each month, kept and reprinted at will. Lowest hours. The same figures are shown as an accessible web page beside it. | Headless Chromium. Equal result, \$2,555 more. mPDF, a common PHP choice, is GPL and fails Policy 7.4.4. |
| 17 | Charts on the dispatch board | Chart.js | 4.5.1 | MIT | none published | Chrome 109 on PC-07 | Runs on PC-07's old browser, free to pass on. | Highcharts (Lark Bunting's choice). \$326 cheaper to build, but it needs a paid licence, and a licence held by their agency does not pass to the District (7.4.4). |
| 18 | Automated tests, including accessibility | Playwright with axe-core | Playwright 1.57.0<br>@axe-core/playwright 4.11.0 | Apache 2.0; MPL 2.0, used unchanged | none published | Automated runs use current browsers. Before each release we also test by hand on PC-07, an iPad mini 4 and a Tab Active2 | Runs in Chrome, Firefox and Safari engines in one tool, with accessibility checks on every screen. | Cypress. \$651 more, and its Safari-engine testing is still labelled experimental. |
| 19 | Interface design tool | Figma | Hosted, no version number | Commercial. Seats are Kestrel's cost. Not part of the application, so outside 7.4.4 | none published | Not applicable: used during design only | The District can review screens from a link. Lark Bunting chose it too. At handover we give the District PDF and SVG copies of every screen, so nothing depends on it. | Penpot. Open source and free, but our designers would be learning it on this job. Same hours on the sheet. |
| 20 | Error log and uptime check | Own error log using Monolog, with each server checking the other and emailing Tammy Chavez | Monolog 3.10.0 | MIT | none published | Not applicable: runs on the server | No vendor, no fee and no extra server product to patch. It will not notice if the whole County data center goes down. | Hosted error monitoring. \$1,603 cheaper before charges, but charges by use are not accepted under 7.4.4. |

**Sheet: R check**

| Requirements R-01 to R-20: how each is met or not met |   |   |   |   |   |
|---|---|---|---|---|---|
| "Partly met" means a real gap that is explained in the report. The last two columns judge Lark Bunting's proposal as it was written. |   |   |   |   |   |
| No. | Requirement | Our recommendation | How, or what is missing | Lark Bunting as proposed | Why |
| R-01 | One system: field app, portal, dispatch board, same records. Replaces RideLog | Met | One application and one MySQL database behind all three parts. RideLog records and photos from 2017 are moved across (estimating sheet F-5). | Met | One codebase. The proposal does not price moving RideLog records. |
| R-02 | In service October 1, 2026 | Met if approved January 29 | 1,430 build hours between a February contract and September. Logger field trial in spring, riders testing in July. RideLog is switched off October 1, after the moved records are checked. | Met | Same date offered. |
| R-03 | Use the tablets we own; one each; no sharing | Partly met | 24 of the 26 places use tablets you own. Two logger routes cannot be served by any tablet you own, so two must be bought: \$1,376. See Tablets and Routes. | Not met as proposed | Says riders keep the tablets they have. Seven of the 12 logger routes have iPads or too little space. |
| R-04 | Everything in a web browser; no app store; no device management | Met | Opens in Chrome or Safari. An icon is put on the home screen from the browser, with no app store. | Met | Also browser based. |
| R-05 | Follow Policy 7.4 | Met, on two readings you should confirm | See Support dates for every product. Two points of 7.4.5 need your written agreement: the send-only key and opening the app off signal after 24 hours (report, part 8). | Not met | Breaks 7.4.1 (where it runs), 7.4.2 (depends on a vendor), 7.4.3 (Next.js 16) and 7.4.4 (Mapbox, Highcharts). |
| R-06 | Tammy Chavez can look after it alone | Met | PHP, Vue, MySQL and Ubuntu are things she already uses. Symfony is new to her: 12 hours of training are priced in. | Partly met | No servers to patch, but she has not used React or Node, and cannot fix the vendor's platform. |
| R-07 | WCAG 2.1 AA; may wait for spring 2027 | Met from the first release | Built in from the start: 72 build hours, against 196 if added later. That saves \$20,187. Colorado law may already apply (report, part 3). | Optional extra | \$24,500 on top of the price. |
| R-08 | Full trip with no signal | Met | App, map pack, last readings and new records are all held on the tablet (items 5, 6, 9, 10). | Partly met | Records are kept, but the map and the photo upload are not designed for days without signal. |
| R-09 | LT-300 readings over Bluetooth, no typing | Met | All 12 logger routes get Android tablets with Chrome. The six-digit passkey is typed once for each logger on each tablet, never a reading. | Not met on iPads | Chrome on an iPad does not support Web Bluetooth. It uses Apple's engine, as every iPad browser in the US must. |
| R-10 | Map with the rider's position, no signal | Partly met | Map: met on all 22 routes. Position: met on the 14 Android routes. The iPads are Wi-Fi models with no GPS receiver, so on 8 short routes the position does not show off signal. We also need to add section lines to the trial packs if they are not in them. | Not met | Mapbox's terms do not allow storing its map for use off signal on the web, and the iPad position limit is the same. |
| R-11 | Photos kept exactly as taken | Met | The camera file is stored and sent untouched, and a fingerprint (SHA-256) taken on the tablet is compared on the server. The newer iPads (T-04 and T-22 on routes) must be set to 'Most Compatible' so the camera writes JPEG. We will test each tablet model before the build goes far. | Not stated | No mention of keeping originals unchanged. |
| R-12 | Room for the map pack plus twice the photos | Met | All 22 routes pass; see Routes. The tightest are PR-02 and HM-02, each with about 2 GB over. Memory cards do not help: the browser keeps its data on the tablet's own storage. | Not met as proposed | AD-05 needs 4.9 GB and its tablet has 3.9 GB. |
| R-13 | Waiting records go by themselves, app closed | Partly met | Met on the 14 Android routes. On the 8 iPad routes the rider must open the app once. All 8 are one-day routes that end at a yard with signal. | Not met | The Firestore queue goes only while the app is open, and photos are not queued at all. |
| R-14 | Nothing is lost | Met | Saved to the tablet before the screen confirms; permanent storage requested; a record stays until the server confirms it. Recording continues when the sign-in has run out. Riders must not clear browser data. | Partly met | Records survive a restart. Photos waiting to upload are not protected. |
| R-15 | Orders, balance, deliveries to date | Met | Nine portal screens (F-3). | Met | Included. |
| R-16 | Works on 97 of every 100 portal sessions | Met | Chrome 109, Firefox 115 and Safari 15.6 and newer: 99.3% of all 55,786 sessions. | Not met | Their stated browsers come to 94.5%. They appear to have counted Chrome on an old iPhone as a new browser. |
| R-17 | Monthly statement as a PDF | Met | Made on the server by Dompdf and kept with the account. | Not met | A web page with a Save as PDF button is not a PDF on the portal. |
| R-18 | Dispatch board on PC-07, unchanged | Met | Built for Chrome 109 and view-only at Station 2. Nothing is installed on PC-07. Microsoft sign-in on a browser this old must be tested early; Microsoft does not promise to support it. | Not met | Tailwind CSS 4 needs Chrome 111. PC-07 has Chrome 109 and cannot be updated. |
| R-19 | Monthly State CSV, same layout | Met | Fixed work F-6. Checked line by line against RideLog's file for the same month before the switch. | Not stated | The proposal does not mention it. |
| R-20 | No more than \$343,000 over five years | Met | Five-year cost \$311,674, or \$339,500 with S-1, S-2 and S-4. That leaves \$3,500. | Not met | Over the limit once the proposal's own notes are applied, before accessibility or upkeep. |

**Sheet: Cost summary**

| Cost summary: five years of service, October 2026 to September 2031 |   |   |   |   |
|---|---|---|---|---|
| All four options use the same quantities, the same years and the same upkeep rates. No discounting. Prices held flat except the upkeep rate. |   |   |   |   |
|   | A. Recommended: Vue, Symfony, MySQL, two new tablets | B. Same, with Laravel in place of Symfony | C. Same, with an installed app for iPads and no new tablets | D. Lark Bunting Digital, proposal LB-1147 |
| Build | 215222 | 210989 | 241921 | 198000 |
| Accessibility audit and corrections (in build for A to C) | 0 | 0 | 0 | 24500 |
| Upkeep, year 1 | 14750 | 14514 | 20414 | 11210 |
| Upkeep, year 2 | 15192.5 | 14949.4 | 21026.4 | 11546.3 |
| Upkeep, year 3 | 15648.3 | 15397.9 | 21657.2 | 11892.7 |
| Upkeep, year 4 | 16117.7 | 15859.8 | 22306.9 | 12249.5 |
| Upkeep, year 5 | 16601.3 | 16335.6 | 22976.1 | 12617 |
| County servers | 11520 | 11520 | 11520 | 0 |
| County photo storage | 5246.4 | 5246.4 | 5246.4 | 0 |
| New tablets, cases and freight | 1376 | 1376 | 0 | 1376 |
| Apple program and device management | 0 | 0 | 3855 | 0 |
| Vendor platform | 0 | 0 | 0 | 23400 |
| Vendor photo storage | 0 | 0 | 0 | 23608.8 |
| Vendor charge for users over 150 a month | 0 | 0 | 0 | 105971 |
| Five-year cost, no S items | 311674 | 306188 | 370923 | 436371 |
| Limit (R-20) | 343000 | 343000 | 343000 | 343000 |
| Left under the limit (minus means over) | 31326.2 | 36812 | -27922.9 | -93371.5 |
| S items included (A only) | 27826.6 |   |   |   |
| Five-year cost with S items | 339500 |   |   |   |
| Left under the limit with S items | 3499.63 |   |   |   |
| Can it be chosen? | Yes | No: Laravel 12 misses the support date in Policy 7.4.3 | No: over the limit, and R-04 rules out device management | No: over the limit, and breaks Policy 7.4 and several requirements |
| From the price Lark Bunting printed to the price on the same basis |   |   |   |   |
| Step | Added | Running total | Where it comes from |   |
| Five-year total as printed |   | 235548 | File 07, Price |   |
| Photo storage as it grows | 9460.8 | 245009 | Note 2 bills the amount held at each year end. The proposal priced only today's 1,310 GB |   |
| Users over 150 a month | 105971 | 350980 | Note 1. Every month of 2025 was over 150 (file 11). The proposal shows \$0 |   |
| Accessibility | 24500 | 375480 | Optional in the proposal, required by R-07 |   |
| Two new tablets | 1376 | 376856 | Same 12 logger routes, same shortage |   |
| Upkeep at Kestrel rates | 59515.4 | 436371 | R-20 counts upkeep no matter who does it. The proposal does not mention upkeep |   |
| Check against column D above |   | 0 | Should be zero |   |
| Leaving out all upkeep, Lark Bunting would still be over the limit by |   | 33856.1 |   |   |
| Not added, because the proposal is silent: moving RideLog records and photos, training, the State file, and any field trial with loggers. County costs would be nil under D if both servers were given up. |   |   |   |   |
| Small purchase check (Policy 5.2.1) |   |   |   |   |
| Two tablets, cases and freight | 1376 |   |   |   |
| General Manager limit for the calendar year | 2500 |   |   |   |
| Other 2026 small purchases must be no more than | 1124 |   |   |   |
| Saving from building accessibility in now (A-1, not A-2) | 20187.2 |   |   |   |

**Sheet: Cost lines**

| Cost lines: hours for every option on the estimating sheet |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Put 1 in a column to select a line, 0 or blank to leave it out. The Cost summary follows. Hours are from file 08; five-year cost is at Kestrel rates with contingency on build only. |   |   |   |   |   |   |   |   |   |   |
| A = recommended. B = the same with Laravel. C = the same with an installed app for the iPads. D = Lark Bunting: upkeep hours only are counted, since their build is a fixed price. Vendor charges are on Cost summary. |   |   |   |   |   |   |   |   |   |   |
| Item | Option | Build hours | Upkeep hours a year | Five-year cost | Dearer (+) or cheaper (-) than A's choice | A | B | C | D | Remarks |
| 1 | TypeScript | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | Included in screen hours |
| 1 | JavaScript | 0 | 6 | 3758.87 | 3758.87 | 0 | 0 | 0 | 0 | More time tracing faults later |
| 2 | Vue | 0 | 12 | 7517.74 | 0 | 1 | 1 | 1 | 0 | We have nine Vue jobs behind us |
| 2 | React | 18 | 16 | 12954 | 5436.31 | 0 | 0 | 0 | 0 |   |
| 2 | Svelte | 30 | 16 | 14907.6 | 7389.91 | 0 | 0 | 0 | 0 | First job on it for us |
| 2 | Angular | 44 | 30 | 25957.5 | 18439.8 | 0 | 0 | 0 | 0 |   |
| 2 | Next.js (React) | 38 | 28 | 23727.8 | 16210 | 0 | 0 | 0 | 1 | Needs its own Node service running |
| 3 | Vite | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | Set-up is in slot 2 |
| 3 | webpack | 14 | 6 | 6038.07 | 6038.07 | 0 | 0 | 0 | 0 |   |
| 4 | Bootstrap | 40 | 4 | 9017.91 | 0 | 1 | 1 | 1 | 0 |   |
| 4 | Tailwind CSS | 52 | 4 | 10971.5 | 1953.6 | 0 | 0 | 0 | 1 | Any version, we build the components |
| 4 | Own CSS, no library | 86 | 8 | 19012.6 | 9994.71 | 0 | 0 | 0 | 0 |   |
| 5 | IndexedDB with a small wrapper library | 48 | 4 | 10320.3 | 0 | 1 | 1 | 1 | 0 |   |
| 5 | SQLite compiled to WebAssembly | 96 | 10 | 21893.6 | 11573.3 | 0 | 0 | 0 | 0 |   |
| 5 | PouchDB | 58 | 6 | 13201.3 | 2880.96 | 0 | 0 | 0 | 0 | Goes with CouchDB in slot 7 |
| 6 | Workbox | 28 | 4 | 7064.31 | 0 | 1 | 1 | 1 | 1 |   |
| 6 | Hand-written service worker | 56 | 8 | 14128.6 | 7064.31 | 0 | 0 | 0 | 0 |   |
| 7 | Own send queue, resumable photo upload | 92 | 8 | 19989.4 | 0 | 1 | 1 | 1 | 0 |   |
| 7 | CouchDB replication | 128 | 18 | 32115 | 12125.6 | 0 | 0 | 0 | 0 | Second database to run |
| 7 | Hosted sync service | 60 | 6 | 13526.9 | -6462.56 | 0 | 0 | 0 | 1 | Plus the vendor's charges |
| 8 | Web Bluetooth | 54 | 6 | 12550.1 | 0 | 1 | 1 | 1 | 1 | Includes a week in the field with two loggers |
| 8 | Capacitor shell for iPads, on top of Web Bluetooth | 164 | 48 | 56770.1 | 56770.1 | 0 | 0 | 1 | 0 | Plus Apple developer program \$99 a year and device management \$4 per tablet per month, 14 iPads |
| 8 | Typed entry screen only | 10 | 1 | 2254.48 | -10295.6 | 0 | 0 | 0 | 0 |   |
| 9 | MapLibre GL JS | 44 | 4 | 9669.11 | 0 | 1 | 1 | 1 | 0 |   |
| 9 | Leaflet | 34 | 3 | 7414.63 | -2254.48 | 0 | 0 | 0 | 0 |   |
| 9 | OpenLayers | 50 | 4 | 10645.9 | 976.8 | 0 | 0 | 0 | 0 |   |
| 9 | Mapbox GL JS | 40 | 4 | 9017.91 | -651.2 | 0 | 0 | 0 | 1 | Plus the vendor's charges, if any |
| 10 | Own map packs cut from public data | 42 | 6 | 10596.5 | 0 | 1 | 1 | 1 | 0 | 22 packs, recut yearly |
| 10 | Vendor tile service | 16 | 3 | 4484.23 | -6112.23 | 0 | 0 | 0 | 1 | Plus the vendor's charges, if any |
| 12 | PHP with Laravel | 96 | 14 | 24399.5 | -5485.76 | 0 | 1 | 0 | 0 | Covers slot 11 as well |
| 12 | PHP with Symfony | 122 | 16 | 29885.2 | 0 | 1 | 0 | 1 | 0 | Covers slot 11 as well. Includes 12 h bringing T. Chavez up to speed |
| 12 | Python with Django | 130 | 24 | 36199.5 | 6314.22 | 0 | 0 | 0 | 0 | Covers slot 11 as well |
| 12 | C# with ASP.NET Core | 140 | 26 | 39080.4 | 9195.18 | 0 | 0 | 0 | 0 | Covers slot 11 as well |
| 12 | Node with NestJS or Express | 132 | 26 | 37778 | 7892.78 | 0 | 0 | 0 | 0 | Covers slot 11 as well |
| 13 | MySQL | 16 | 3 | 4484.23 | 0 | 1 | 1 | 1 | 0 | Straight carry-over from RideLog |
| 13 | MariaDB | 20 | 3 | 5135.43 | 651.2 | 0 | 0 | 0 | 0 |   |
| 13 | PostgreSQL | 34 | 3 | 7414.63 | 2930.4 | 0 | 0 | 0 | 0 | Convert tables and reports |
| 14 | Ubuntu LTS server set-up | 10 | 6 | 5386.87 | 0 | 1 | 1 | 1 | 0 |   |
| 15 | Microsoft Entra ID for staff, own accounts for shareholders | 48 | 4 | 10320.3 | 0 | 1 | 1 | 1 | 0 |   |
| 15 | Third-party sign-in service | 30 | 4 | 7389.91 | -2930.4 | 0 | 0 | 0 | 1 | Plus the vendor's charges |
| 16 | PHP PDF library | 26 | 2 | 5485.76 | 0 | 1 | 1 | 1 | 0 |   |
| 16 | Headless Chromium printing an HTML statement | 34 | 4 | 8041.11 | 2555.36 | 0 | 0 | 0 | 0 |   |
| 16 | WeasyPrint | 36 | 4 | 8366.71 | 2880.96 | 0 | 0 | 0 | 0 |   |
| 17 | Open-source chart library | 18 | 2 | 4183.36 | 0 | 1 | 1 | 1 | 0 |   |
| 17 | Highcharts | 16 | 2 | 3857.76 | -325.6 | 0 | 0 | 0 | 1 | Plus licence |
| 18 | Playwright with axe checks | 44 | 8 | 12175 | 0 | 1 | 1 | 1 | 0 |   |
| 18 | Cypress with axe checks | 48 | 8 | 12826.2 | 651.2 | 0 | 0 | 0 | 0 |   |
| 19 | Any design tool | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | Seats are our cost during the build |
| 20 | Self-hosted error log and uptime check | 12 | 2 | 3206.56 | 0 | 1 | 1 | 1 | 0 |   |
| 20 | Hosted error monitoring | 6 | 1 | 1603.28 | -1603.28 | 0 | 0 | 0 | 0 | Plus the vendor's charges |
| F-1 | Project management and meetings | 96 | 0 | 15628.8 |   | 1 | 1 | 1 | 0 |   |
| F-2 | Field app screens (14) | 188 | 0 | 30606.4 |   | 1 | 1 | 1 | 0 |   |
| F-3 | Shareholder portal screens (9) | 132 | 0 | 21489.6 |   | 1 | 1 | 1 | 0 |   |
| F-4 | Dispatch board | 74 | 0 | 12047.2 |   | 1 | 1 | 1 | 0 |   |
| F-5 | Move RideLog records and photos, 2017 to date | 62 | 0 | 10093.6 |   | 1 | 1 | 1 | 0 |   |
| F-6 | Monthly State diversion file | 18 | 2 | 4183.36 |   | 1 | 1 | 1 | 1 |   |

… (7 more rows in the original file)

**Sheet: Cost inputs**

| Cost inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Every rate, price and quantity used on the cost sheets. Blue figures are typed in from the file named; black figures are worked out. |   |   |   |   |   |
| Input | Value | Unit | From |   |   |
| Build rate | 148 | per hour | File 08, Rates and method |   |   |
| Contingency on build | 0.1 | added to build | File 08 |   |   |
| Upkeep rate, service year 1 | 118 | per hour | File 08 |   |   |
| Rise in upkeep rate | 0.03 | each year after the first | File 08 |   |   |
| Limit for five years (R-20) | 343000 |   | File 01, R-20 |   |   |
| Goes into service | 2026-10-01 |   | File 01, R-02 |   |   |
| Date used for versions and support | 2026-01-12 |   | Request |   |   |
| County server | 96 | per server per month | File 11 |   |   |
| Servers needed | 2 |   | File 11 |   |   |
| County file storage | 0.04 | per GB per month | File 11 |   |   |
| Photos held at changeover | 1310 | GB | File 11 |   |   |
| Photos added each service year | 292 | GB | File 11 |   |   |
| New tablet, Galaxy Tab Active5 | 612 | each | File 10 |   |   |
| Strap case with truck mount | 58 | each | File 10 |   |   |
| Freight, any quantity up to 12 | 36 | per order | File 10 |   |   |
| New tablets needed | 2 |   | Tablets sheet |   |   |
| General Manager small purchase limit | 2500 | per calendar year, all purchases | File 06, 5.2.1 |   |   |
| Apple developer program | 99 | per year | File 08, Options |   |   |
| Device management | 4 | per iPad per month | File 08, Options |   |   |
| iPads in use now | 14 |   | Tablets sheet |   |   |
| Lark Bunting: design and build | 198000 | once | File 07 |   |   |
| Lark Bunting: platform | 390 | per month | File 07 |   |   |
| Lark Bunting: photo storage | 0.18 | per GB per month | File 07 |   |   |
| Lark Bunting: active users included | 150 | per month | File 07, note 1 |   |   |
| Lark Bunting: each further active user | 5.25 | per month | File 07, note 1 |   |   |
| Lark Bunting: WCAG audit and corrections | 24500 | once | File 07, option |   |   |
| Lark Bunting: five-year total as printed | 235548 |   | File 07 |   |   |
| By service year |   |   |   |   |   |
| Service year | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
| Upkeep rate per hour | 118 | 121.54 | 125.186 | 128.942 | 132.81 |
| Photos held at the end of the year, GB | 1602 | 1894 | 2186 | 2478 | 2770 |
| Both storage prices are applied to the amount held at the end of each year, for twelve months, which is how Lark Bunting bills (note 2). Using it for both keeps the comparison even. |   |   |   |   |   |
| Active users, 2025 (file 11). Assumed the same each year, as Tammy Chavez expects. |   |   |   |   |   |
| Month | Signed in | Over the number included | Charge for the month |   |   |
| Jan | 231 | 81 | 425.25 |   |   |
| Feb | 214 | 64 | 336 |   |   |
| Mar | 286 | 136 | 714 |   |   |
| Apr | 574 | 424 | 2226 |   |   |
| May | 713 | 563 | 2955.75 |   |   |
| Jun | 768 | 618 | 3244.5 |   |   |
| Jul | 781 | 631 | 3312.75 |   |   |
| Aug | 752 | 602 | 3160.5 |   |   |
| Sep | 634 | 484 | 2541 |   |   |
| Oct | 419 | 269 | 1412.25 |   |   |
| Nov | 243 | 93 | 488.25 |   |   |
| Dec | 222 | 72 | 378 |   |   |
| One year | 5837 | 4037 | 21194.2 |   |   |

**Sheet: S items**

| S items: what the remaining money reaches |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Taken in the order ranked in Exhibit B. An item is included if its five-year cost fits in what is left after the ones above it. |   |   |   |   |   |   |   |   |   |
| Ref | Item | Build hours | Upkeep hours a year | Outside charges a year | Five-year cost | Left before this item | Include? | Left after | Note |
| S-1 | Text message when a water order is set | 46 | 6 | 420 | 13347.7 | 31326.2 | Yes | 17978.6 | Build, upkeep and the \$420 a year for messages |
| S-2 | Spanish version of the shareholder portal | 38 | 5 | 0 | 9318.79 | 17978.6 | Yes | 8659.79 | Spanish text for all nine portal screens |
| S-3 | Live gauge charts for shareholders | 92 | 12 | 0 | 22495.3 | 8659.79 | No | 8659.79 | Does not fit once S-1 and S-2 are in. Could be added later if the limit is raised |
| S-4 | Mark-up on photos | 24 | 2 | 0 | 5160.16 | 8659.79 | Yes | 3499.63 | Saved as a separate layer. The original photo is never changed (R-11) |
| S-5 | Voice notes on a ride record | 30 | 3 | 0 | 6763.43 | 3499.63 | No | 3499.63 | Does not fit after S-4 |
|   | Included, five years |   |   |   | 27826.6 |   |   |   |   |
|   | Included, build hours | 108 |   |   |   |   |   |   |   |
| If the Board wants Android tablets on the eight iPad routes as well (R-10 position and R-13) |   |   |   |   |   |   |   |   |   |
|   | Routes still on iPads | 8 |   |   |   |   |   |   |   |
|   | Cost of one more tablet each, on the same order as the first two | 5360 |   |   |   |   |   |   |   |
|   | Left after S-1 and S-2 | 8659.79 |   |   |   |   |   |   |   |
|   | Left after those tablets | 3299.79 |   |   |   |   |   |   |   |
|   | Cost of S-4 | 5160.16 |   |   |   |   |   |   |   |
|   | Does S-4 still fit? | No |   |   |   |   |   |   |   |
|   | All tablets bought, with freight | 6736 |   |   |   |   |   |   |   |
|   | Within the General Manager's limit? | No, Board approval needed |   |   |   |   |   |   |   |

**Sheet: Tablets**

| Tablets: where each one goes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are from the December 2025 inventory (file 03) and the quote (file 10). Only Android tablets can read the LT-300 from a web page, and only they send with the app closed. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Model | System | Browser | Storage, GB | Free space, GB | Status | Where it is now | Reads LT-300? | Where it goes | Moves? | Reason |
| T-01 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 44.1 | In use | BC-01 | Yes | BC-01 | - | Stays |
| T-02 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 43.7 | In use | CR-01 | Yes | CR-01 | - | Stays |
| T-03 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 142 | 64 | 44 | In use | AD-01 | Yes | AD-01 | - | Stays |
| T-04 | Apple iPad 6th gen (A1893) | iPadOS 17.7.10 | Safari 17.6 | 32 | 18.9 | In use | HM-04 | No | HM-03 | Moves | Logger route needed an Android. Good on a one-day route |
| T-05 | Samsung Galaxy Tab A7 Lite (SM-T220) | Android 14 | Chrome 143 | 32 | 15.2 | In use | AD-03 | Yes | AD-02 | Moves | Android, enough space for a 4-day trip. Not a rugged model |
| T-06 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 4.4 | In use | BC-04 | Yes | HM-02 | Moves | Android. Space is small but enough for this route |
| T-07 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 43.2 | In use | Dispatch desk, Hudson | Yes | HM-04 | Moves | A rugged Android is needed on the ride more than on the desk |
| T-08 | Samsung Galaxy Tab A7 Lite (SM-T220) | Android 14 | Chrome 143 | 32 | 14.8 | In use | HM-03 | Yes | AD-05 | Moves | Android, enough space. Replaces the tablet that filled up in August. Not a rugged model |
| T-09 | Apple iPad mini 4 (A1538) | iPadOS 15.8.5 | Safari 15.6 | 64 | 47.5 | In use | PR-04 | No | PR-04 | - | Stays |
| T-10 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 4.1 | In use | AD-04 | Yes | PR-02 | Moves | Android. Space is small but enough for this route |
| T-11 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 3.9 | In use | AD-05 | Yes | AD-04 | Moves | Too small for AD-05. Same model the AD-04 rider has now |
| T-12 | Apple iPad mini 4 (A1538) | iPadOS 15.8.5 | Safari 15.6 | 64 | 48 | In use | CR-03 | No | CR-03 | - | Stays |
| T-13 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 143 | 64 | 43.9 | In use | HM-01 | Yes | HM-01 | - | Stays |
| T-14 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.4 | In use | BC-02 | No | CR-04 | Moves | Replaces T-25, whose battery lasts about 6 hours |
| T-15 | Samsung Galaxy Tab A 8.0 2019 (SM-T290) | Android 11 | Chrome 143 | 32 | 17.6 | In use | PR-02 | Yes | CR-02 | Moves | Android, enough space. Not a rugged model |
| T-16 | Apple iPad mini 4 (A1538) | iPadOS 15.8.4 | Safari 15.6 | 64 | 46.8 | In use | CR-05 | No | Spare | Spare | Spare: home button sticks |
| T-17 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 | 3.6 | In use | Shop and parts counter | Yes | BC-04 | Moves | Same model the BC-04 rider has now. Sends by itself, shows position |
| T-18 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.1 | In use | PR-01 | No | CR-05 | Moves | Replaces T-16, whose home button sticks |
| T-19 | Apple iPad 5th gen (A1822) | iPadOS 16.7.11 | Safari 16.6 | 32 | 16.8 | In use | CR-02 | No | Shop and parts counter | Moves | Desk use, parts look-up |
| T-20 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.3 | In use | PR-03 | No | PR-03 | - | Stays |
| T-21 | Apple iPad 7th gen (A2197) | iPadOS 18.7.2 | Safari 18.7 | 32 | 15.9 | In use | AD-02 | No | Dispatch desk, Hudson | Moves | Desk use. Check that the keyboard now used with T-07 pairs with it |
| T-22 | Apple iPad 6th gen (A1893) | iPadOS 17.7.10 | Safari 17.6 | 32 | 18.5 | In use | HM-02 | No | AD-03 | Moves | Logger route needed an Android. Good on a one-day route |
| T-23 | Apple iPad 9th gen (A2602) | iPadOS 26.1 | Safari 26.1 | 64 | 41.3 | In use | Front counter, shareholder services | No | Front counter, shareholder services | - | Stays |
| T-24 | Apple iPad 5th gen (A1822) | iPadOS 16.7.12 | Safari 16.6 | 32 | 17.2 | In use | BC-03 | No | BC-03 | - | Stays |
| T-25 | Apple iPad mini 4 (A1538) | iPadOS 15.8.5 | Safari 15.6 | 64 | 47.9 | In use | CR-04 | No | Spare | Spare | Spare: battery about 6 hours |
| T-26 | Apple iPad 6th gen (A1893) | iPadOS 17.7.10 | Safari 17.6 | 32 | 18.8 | In use | Station 2 control house | No | Station 2 control house | - | Stays |
| T-27 | Samsung Galaxy Tab Active3 (SM-T570) | Android 13 | Chrome 139 | 64 |   | Out of service |   | Yes | None | - | Already out of service |
| T-28 | Samsung Galaxy Tab Active2 (SM-T390) | Android 9 | Chrome 138 | 16 |   | Missing |   | Yes | None | - | Already missing |
| T-29 | Apple iPad mini 4 (A1538) | iPadOS 15.8.3 | Safari 15.6 | 64 |   | Out of service |   | No | None | - | Already out of service |
| N-1 | Samsung Galaxy Tab Active5 (SM-X300) | Android 14 | Chrome, current | 128 | 100 | To buy |   | Yes | BC-02 | New | Buy. Five-day trip, rugged model |
| N-2 | Samsung Galaxy Tab Active5 (SM-X300) | Android 14 | Chrome, current | 128 | 100 | To buy |   | Yes | PR-01 | New | Buy. Five-day trip, rugged model |
| Why two must be bought |   |   |   |   |   |   |   |   |   |   |   |
|   | Routes with LT-300 loggers | 12 |   |   |   |   |   |   |   |   |   |
|   | Android tablets in use | 12 |   |   |   |   |   |   |   |   |   |
|   | Free space on the roomiest Tab Active2, GB | 4.4 |   |   |   |   |   |   |   |   |   |
|   | Logger routes that need more than that | 10 |   |   |   |   |   |   |   |   |   |
|   | Android tablets in use with more than that | 8 |   |   |   |   |   |   |   |   |   |
|   | Short by | 2 |   |   |   |   |   |   |   |   |   |
| PCs (file 03) against the browsers we build for |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Model | System | Browser | Used by | Oldest version | Passes? |   |   |   |   |   |
| PC-01 | Dell OptiPlex 7010 | Windows 11 24H2 | Edge 143, Chrome 143 | F. Espinoza | 143 | Yes |   |   |   |   |   |
| PC-02 | Dell OptiPlex 7010 | Windows 11 24H2 | Edge 143 | D. Walsh | 143 | Yes |   |   |   |   |   |
| PC-03 | Lenovo ThinkCentre M70q | Windows 11 24H2 | Edge 143, Firefox 146 | T. Chavez | 143 | Yes |   |   |   |   |   |
| PC-04 | Lenovo ThinkCentre M70q | Windows 11 24H2 | Edge 143 | Accounts | 143 | Yes |   |   |   |   |   |
| PC-05 | Dell Latitude 5440 | Windows 11 24H2 | Edge 143, Chrome 143 | Board room | 143 | Yes |   |   |   |   |   |
| PC-06 | Dell OptiPlex 3080 | Windows 11 23H2 | Edge 142 | Front counter | 142 | Yes |   |   |   |   |   |
| PC-07 | Advantech ARK-3500 panel PC | Windows 7 SP1 Embedded | Chrome 109 | Station 2 control house | 109 | Yes |   |   |   |   |   |
| PC-08 | Dell Latitude 5440 | Windows 11 24H2 | Edge 143 | Pool laptop | 143 | Yes |   |   |   |   |   |

**Sheet: Routes**

| Routes: space needed, and the tablet for each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Space needed = map pack + 2 x (structures a day x photos each x days x 4.6 MB), as R-12 says. Routes from file 04, packs from file 04a. 1 GB = 1,000 MB. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Photo size, MB |   | 4.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route | Name | Structures a day | Photos at each | Longest trip, days | LT-300 loggers | Map pack, bytes | Map pack, GB | Photos, longest trip, GB | Twice photos, GB | Space needed, GB | Tablet | System | Free space, GB | GB to spare | Fits? |
| AD-01 | Antelope Draw Main, upper | 36 | 4 | 5 | 4 | 811939563 | 0.8119 | 3.312 | 6.624 | 7.4359 | T-03 | Android 13 | 44 | 36.5641 | Yes |
| AD-02 | Antelope Draw Main, lower | 31 | 4 | 4 | 3 | 643758176 | 0.6438 | 2.2816 | 4.5632 | 5.207 | T-05 | Android 14 | 15.2 | 9.993 | Yes |
| AD-03 | Kettle Lateral | 12 | 3 | 1 | 0 | 141014002 | 0.141 | 0.1656 | 0.3312 | 0.4722 | T-22 | iPadOS 17.7.10 | 18.5 | 18.0278 | Yes |
| AD-04 | Sandhill Lateral | 16 | 3 | 1 | 0 | 173282554 | 0.1733 | 0.2208 | 0.4416 | 0.6149 | T-11 | Android 9 | 3.9 | 3.2851 | Yes |
| AD-05 | Horse Pasture Extension | 29 | 4 | 4 | 2 | 587650631 | 0.5877 | 2.1344 | 4.2688 | 4.8565 | T-08 | Android 14 | 14.8 | 9.9435 | Yes |
| BC-01 | Box Canyon Feeder | 33 | 4 | 7 | 5 | 1173675954 | 1.1737 | 4.2504 | 8.5008 | 9.6745 | T-01 | Android 13 | 44.1 | 34.4255 | Yes |
| BC-02 | Box Canyon Tunnel and Siphon | 22 | 4 | 5 | 3 | 1046161913 | 1.0462 | 2.024 | 4.048 | 5.0942 | N-1 | Android 14 | 100 | 94.9058 | Yes |
| BC-03 | Schramm Ditch | 14 | 3 | 1 | 0 | 121698702 | 0.1217 | 0.1932 | 0.3864 | 0.5081 | T-24 | iPadOS 16.7.12 | 17.2 | 16.6919 | Yes |
| BC-04 | Middle Schramm | 17 | 3 | 1 | 0 | 137983452 | 0.138 | 0.2346 | 0.4692 | 0.6072 | T-17 | Android 9 | 3.6 | 2.9928 | Yes |
| CR-01 | Coyote Run High Line | 40 | 4 | 6 | 6 | 1391211097 | 1.3912 | 4.416 | 8.832 | 10.2232 | T-02 | Android 13 | 43.7 | 33.4768 | Yes |
| CR-02 | Coyote Run Low Line | 27 | 4 | 4 | 2 | 1121660816 | 1.1217 | 1.9872 | 3.9744 | 5.0961 | T-15 | Android 11 | 17.6 | 12.5039 | Yes |
| CR-03 | Wiedeman Lateral | 13 | 3 | 1 | 0 | 117132084 | 0.1171 | 0.1794 | 0.3588 | 0.4759 | T-12 | iPadOS 15.8.5 | 48 | 47.5241 | Yes |
| CR-04 | Wiedeman East | 11 | 3 | 1 | 0 | 108825127 | 0.1088 | 0.1518 | 0.3036 | 0.4124 | T-14 | iPadOS 16.7.12 | 17.4 | 16.9876 | Yes |
| CR-05 | Gravel Pit Turnouts | 9 | 4 | 1 | 0 | 95639317 | 0.0956 | 0.1656 | 0.3312 | 0.4268 | T-18 | iPadOS 16.7.12 | 17.1 | 16.6732 | Yes |
| HM-01 | Horsetail Reservoir Inlet | 24 | 4 | 8 | 4 | 1267690122 | 1.2677 | 3.5328 | 7.0656 | 8.3333 | T-13 | Android 13 | 43.9 | 35.5667 | Yes |
| HM-02 | Horsetail Outlet and Spillway | 18 | 4 | 3 | 2 | 402054710 | 0.4021 | 0.9936 | 1.9872 | 2.3893 | T-06 | Android 9 | 4.4 | 2.0107 | Yes |
| HM-03 | Old Mill Ditch | 15 | 3 | 1 | 0 | 131038485 | 0.131 | 0.207 | 0.414 | 0.545 | T-04 | iPadOS 17.7.10 | 18.9 | 18.355 | Yes |
| HM-04 | Mile Post Nine | 35 | 4 | 6 | 3 | 933673248 | 0.9337 | 3.864 | 7.728 | 8.6617 | T-07 | Android 13 | 43.2 | 34.5383 | Yes |
| PR-01 | Prairie Ridge North | 30 | 4 | 5 | 3 | 866852353 | 0.8669 | 2.76 | 5.52 | 6.3869 | N-2 | Android 14 | 100 | 93.6131 | Yes |
| PR-02 | Prairie Ridge South | 16 | 4 | 3 | 2 | 370695119 | 0.3707 | 0.8832 | 1.7664 | 2.1371 | T-10 | Android 9 | 4.1 | 1.9629 | Yes |
| PR-03 | County Line Waste Ditch | 12 | 3 | 1 | 0 | 128177814 | 0.1282 | 0.1656 | 0.3312 | 0.4594 | T-20 | iPadOS 16.7.12 | 17.3 | 16.8406 | Yes |
| PR-04 | Fenner Turnouts | 10 | 4 | 1 | 0 | 103045140 | 0.103 | 0.184 | 0.368 | 0.471 | T-09 | iPadOS 15.8.5 | 47.5 | 47.029 | Yes |
| Total |   |   |   |   | 12 routes |   | 11.8749 |   |   |   |   |   |   |   | 22 yes, 0 no |
| Desks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Desk |   | Tablet | System |   |   |   |   |   |   |   |   |   |   |   |   |
| Dispatch desk, Hudson |   | T-21 | iPadOS 18.7.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Front counter, shareholder services |   | T-23 | iPadOS 26.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop and parts counter |   | T-19 | iPadOS 16.7.11 |   |   |   |   |   |   |   |   |   |   |   |   |
| Station 2 control house |   | T-26 | iPadOS 17.7.10 |   |   |   |   |   |   |   |   |   |   |   |   |
| Safari older than version 17 gives a web app about 1 GB before it asks for more. Every iPad route here needs less than that. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest space needed on an iPad route, GB |   |   |   | 0.545 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Browser count**

| Browser count for R-16 |   |   |   |
|---|---|---|---|
| Share of 2025 portal sessions that can use the public pages. Change a version in blue and everything below follows. |   |   |   |
| Engine | Recommended build targets | Lark Bunting's stated browsers | Vite's own default |
| Chromium | 109 | 111 | 107 |
| Firefox | 115 | 128 | 104 |
| Safari | 15.6 | 16.4 | 16 |
| All sessions in the export | 55786 | 55786 | 55786 |
| Sessions that work | 55412 | 52729 | 53869 |
| Sessions that do not | 374 | 3057 | 1917 |
| Share that works | 0.9933 | 0.9452 | 0.9656 |
| Needed (R-16) | 0.97 | 0.97 | 0.97 |
| Meets R-16? | Yes | No | No |
| If the name and version on the label are believed, Lark Bunting's list comes to |   | 0.9759 |   |
| That is close to the "more than 97%" in the proposal. But Chrome on an old iPhone runs on the old Safari engine, whatever its own version number, and fails in the same way. |   |   |   |
| Older groups | Sessions | Work on ours? | Work on Lark Bunting's? |
| iPhone and iPad on system 15.8 (every browser) | 1434 | Yes | No |
| iPhone and iPad on 16.1 to 16.3 | 660 | Yes | No |
| iPhone and iPad on 12 and 14 | 185 | No | No |
| Mac, Safari 15.6 | 109 | Yes | No |
| Windows 7 and 8.1, Chrome 109 | 389 | Yes | No |
| Windows 7, Firefox 115 | 91 | Yes | No |
| Android 6, Chrome 106 | 79 | No | No |
| Samsung Internet 19 (Chromium 102) | 56 | No | No |
| Internet Explorer 11 | 54 | No | No |
| Do not work, total (agrees with row 12) |   | 374 | 3057 |
| Chromium version inside other browsers |   |   |   |
| From the makers' release notes, not from your files. Only Samsung Internet 19 is old enough to affect the result. |   |   |   |
| Browser | Its version | Chromium inside |   |
| Samsung Internet | 19 | 102 |   |
| Samsung Internet | 27 | 125 |   |
| Samsung Internet | 28 | 130 |   |
| Samsung Internet | 29 | 136 |   |
| Opera | 118 | 133 |   |
| Opera | 121 | 137 |   |
| Opera | 125 | 141 |   |
| Opera | 127 | 143 |   |

**Sheet: Browser data**

| Browser data: the 2025 export, all rows |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to G are file 05 as received. H to M are formulas. On an iPhone or iPad every browser uses the Safari engine that came with the system, so the system version is what counts. |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Operating system | OS version | Browser | Browser version | Device category | Sessions | Engine | Engine version | Sessions that work: our list | Sessions that work: Lark Bunting list | Sessions that work: Vite default | Works by name on the label, Lark Bunting list |
| 2025-01 | iOS | 18.2.1 | Safari | 18.2 | mobile | 281 | Safari | 18.2 | 281 | 281 | 281 | 281 |
| 2025-01 | Windows | 10 | Chrome | 132.0.6834.160 | desktop | 226 | Chromium | 132 | 226 | 226 | 226 | 226 |
| 2025-01 | iOS | 18.1.1 | Safari | 18.1 | mobile | 132 | Safari | 18.1 | 132 | 132 | 132 | 132 |
| 2025-01 | Windows | 11 | Chrome | 132.0.6834.160 | desktop | 129 | Chromium | 132 | 129 | 129 | 129 | 129 |
| 2025-01 | Android | 14 | Chrome | 132.0.6834.160 | mobile | 115 | Chromium | 132 | 115 | 115 | 115 | 115 |
| 2025-01 | Android | 15 | Chrome | 132.0.6834.160 | mobile | 114 | Chromium | 132 | 114 | 114 | 114 | 114 |
| 2025-01 | Windows | 10 | Chrome | 131.0.6778.265 | desktop | 110 | Chromium | 131 | 110 | 110 | 110 | 110 |
| 2025-01 | Windows | 11 | Edge | 132.0.3117.66 | desktop | 89 | Chromium | 132 | 89 | 89 | 89 | 89 |
| 2025-01 | iOS | 17.6.1 | Safari | 17.6 | mobile | 76 | Safari | 17.6 | 76 | 76 | 76 | 76 |
| 2025-01 | Android | 14 | Samsung Internet | 27.0 | mobile | 70 | Chromium | 125 | 70 | 70 | 70 | 70 |
| 2025-01 | iOS | 18.2.1 | Safari (in-app) | (not set) | mobile | 66 | Safari | 18.2 | 66 | 66 | 66 | 66 |
| 2025-01 | Windows | 11 | Chrome | 131.0.6778.265 | desktop | 65 | Chromium | 131 | 65 | 65 | 65 | 65 |
| 2025-01 | Windows | 10 | Edge | 132.0.3117.66 | desktop | 65 | Chromium | 132 | 65 | 65 | 65 | 65 |
| 2025-01 | Android | 15 | Chrome | 131.0.6778.265 | mobile | 59 | Chromium | 131 | 59 | 59 | 59 | 59 |
| 2025-01 | Macintosh | 10.15.7 | Chrome | 132.0.6834.160 | desktop | 57 | Chromium | 132 | 57 | 57 | 57 | 57 |
| 2025-01 | Android | 14 | Chrome | 131.0.6778.265 | mobile | 54 | Chromium | 131 | 54 | 54 | 54 | 54 |
| 2025-01 | Windows | 11 | Edge | 131.0.3017.65 | desktop | 52 | Chromium | 131 | 52 | 52 | 52 | 52 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 18.2 | desktop | 49 | Safari | 18.2 | 49 | 49 | 49 | 49 |
| 2025-01 | iOS | 18.2.1 | Chrome | 132.0.6834.160 | mobile | 48 | Safari | 18.2 | 48 | 48 | 48 | 48 |
| 2025-01 | Android | 13 | Chrome | 132.0.6834.160 | mobile | 42 | Chromium | 132 | 42 | 42 | 42 | 42 |
| 2025-01 | Windows | 10 | Edge | 131.0.3017.65 | desktop | 41 | Chromium | 131 | 41 | 41 | 41 | 41 |
| 2025-01 | Android | 14 | Android Webview | 132.0.6834.160 | mobile | 37 | Chromium | 132 | 37 | 37 | 37 | 37 |
| 2025-01 | Windows | 10 | Firefox | 134.0 | desktop | 29 | Firefox | 134 | 29 | 29 | 29 | 29 |
| 2025-01 | Macintosh | 10.15.7 | Chrome | 131.0.6778.265 | desktop | 27 | Chromium | 131 | 27 | 27 | 27 | 27 |
| 2025-01 | iOS | 18.1.1 | Safari (in-app) | (not set) | mobile | 26 | Safari | 18.1 | 26 | 26 | 26 | 26 |
| 2025-01 | Windows | 11 | Firefox | 134.0 | desktop | 24 | Firefox | 134 | 24 | 24 | 24 | 24 |
| 2025-01 | Android | 13 | Chrome | 131.0.6778.265 | mobile | 23 | Chromium | 131 | 23 | 23 | 23 | 23 |
| 2025-01 | Android | 14 | Android Webview | 131.0.6778.265 | mobile | 23 | Chromium | 131 | 23 | 23 | 23 | 23 |
| 2025-01 | iOS | 16.7.10 | Safari | 16.6 | mobile | 23 | Safari | 16.7 | 23 | 23 | 23 | 23 |
| 2025-01 | Chrome OS | 16181.61.0 | Chrome | 132.0.6834.160 | desktop | 22 | Chromium | 132 | 22 | 22 | 22 | 22 |
| 2025-01 | iOS | 18.2.1 | Google App | 350.1 | mobile | 21 | Safari | 18.2 | 21 | 21 | 21 | 21 |
| 2025-01 | iOS | 18.1.1 | Chrome | 132.0.6834.160 | mobile | 21 | Safari | 18.1 | 21 | 21 | 21 | 21 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 18.1 | desktop | 21 | Safari | 18.1 | 21 | 21 | 21 | 21 |
| 2025-01 | iOS | 15.8.3 | Chrome | 125.0.6422.145 | mobile | 21 | Safari | 15.8 | 21 | 0 | 0 | 21 |
| 2025-01 | Android | 12 | Chrome | 132.0.6834.160 | mobile | 18 | Chromium | 132 | 18 | 18 | 18 | 18 |
| 2025-01 | Windows | 7 | Chrome | 109.0.5414.120 | desktop | 15 | Chromium | 109 | 15 | 0 | 15 | 0 |
| 2025-01 | iOS | 17.6.1 | Safari (in-app) | (not set) | mobile | 15 | Safari | 17.6 | 15 | 15 | 15 | 15 |
| 2025-01 | Android | 9 | Chrome | 132.0.6834.160 | mobile | 13 | Chromium | 132 | 13 | 13 | 13 | 13 |
| 2025-01 | iOS | 15.8.3 | Chrome | 126.0.6478.153 | mobile | 13 | Safari | 15.8 | 13 | 0 | 0 | 13 |
| 2025-01 | iOS | 16.3.1 | Chrome | 131.0.6778.154 | mobile | 12 | Safari | 16.3 | 12 | 0 | 12 | 12 |
| 2025-01 | iOS | 16.7.10 | Chrome | 132.0.6834.160 | mobile | 11 | Safari | 16.7 | 11 | 11 | 11 | 11 |
| 2025-01 | iOS | 15.8.3 | Safari (in-app) | (not set) | mobile | 11 | Safari | 15.8 | 11 | 0 | 0 | 11 |
| 2025-01 | Android | 12 | Chrome | 131.0.6778.265 | mobile | 10 | Chromium | 131 | 10 | 10 | 10 | 10 |
| 2025-01 | iOS | 17.6.1 | Chrome | 132.0.6834.160 | mobile | 10 | Safari | 17.6 | 10 | 10 | 10 | 10 |
| 2025-01 | iOS | 15.8.3 | Safari | 15.6 | mobile | 10 | Safari | 15.8 | 10 | 0 | 0 | 0 |
| 2025-01 | Linux | (not set) | Chrome | 132.0.6834.160 | desktop | 10 | Chromium | 132 | 10 | 10 | 10 | 10 |
| 2025-01 | iOS | 18.1.1 | Google App | 350.1 | mobile | 9 | Safari | 18.1 | 9 | 9 | 9 | 9 |
| 2025-01 | iOS | 15.8.3 | Google App | 319.0 | mobile | 7 | Safari | 15.8 | 7 | 0 | 0 | 7 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 16.6 | desktop | 7 | Safari | 16.6 | 7 | 7 | 7 | 7 |
| 2025-01 | iOS | 17.6.1 | Google App | 350.1 | mobile | 6 | Safari | 17.6 | 6 | 6 | 6 | 6 |
| 2025-01 | iOS | 16.1.1 | Safari | 16.1 | mobile | 6 | Safari | 16.1 | 6 | 0 | 6 | 0 |
| 2025-01 | iOS | 16.1.1 | Chrome | 126.0.6478.153 | mobile | 6 | Safari | 16.1 | 6 | 0 | 6 | 6 |
| 2025-01 | iOS | 16.2 | Safari (in-app) | (not set) | mobile | 6 | Safari | 16.2 | 6 | 0 | 6 | 6 |
| 2025-01 | iOS | 12.5.7 | Safari | 12.1 | mobile | 6 | Safari | 12.5 | 0 | 0 | 0 | 0 |
| 2025-01 | Macintosh | 10.15.7 | Safari | 15.6 | desktop | 5 | Safari | 15.6 | 5 | 0 | 0 | 0 |
| 2025-01 | Windows | 7 | Firefox | 115.0 | desktop | 4 | Firefox | 115 | 4 | 0 | 4 | 0 |
| 2025-01 | Android | 7.0 | Chrome | 119.0.6045.193 | mobile | 3 | Chromium | 119 | 3 | 3 | 3 | 3 |

… (693 more rows in the original file)

**Sheet: Support dates**

| Support dates and licences (Policy 7.4.3 and 7.4.4) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Server products need a published end date for fixes at least 18 months after October 1, 2026. Others need an end date that passes, or a release in the last 12 months with no end announced. |   |   |   |   |   |   |   |   |   |   |
| Versions and dates are from our working knowledge of the makers' published pages. We had no internet access while preparing this, so check each one at the page named before the contract is signed. |   |   |   |   |   |   |   |   |   |   |
| Earliest acceptable end date |   |   | 2028-04-01 |   |   |   |   | Oldest release | 2025-01-12 |   |
| Item | Product and version | Kind | Fixes end | Last release (month) | Support passes? | Licence | Licence accepted? | Place in this report | Note | Where to check |
| 11 | PHP 8.4.16 | Server | 2028-12-31 | 2025-12-01 | Yes | PHP License 3.01 | Yes | Selected |   | php.net/supported-versions |
| 12 | Symfony 7.4.3 LTS | Server | 2029-11-30 | 2025-12-01 | Yes | MIT | Yes | Selected | Published as November 2029 | symfony.com/releases/7.4 |
| 13 | MySQL 8.4.7 LTS | Server | 2029-04-30 | 2025-10-01 | Yes | GPL 2.0 | Exempt | Selected | Premier Support date. Oracle lists a further three years of Extended Support | oracle.com, Lifetime Support Policy, Technology Products |
| 14 | Ubuntu Server 24.04.3 LTS | Server | 2029-04-30 | 2025-08-01 | Yes | Open source | Exempt | Selected | Published as April 2029, standard support. Paid extensions not counted | ubuntu.com/about/release-cycle |
| 1 | TypeScript 5.9.3 | Browser | none published | 2025-10-01 | Yes | Apache 2.0 | Yes | Selected |   | npmjs.com/package/typescript |
| 2 | Vue 3.5.26 | Browser | none published | 2025-12-01 | Yes | MIT | Yes | Selected | Vue 2 ended December 31, 2023. No date for Vue 3 | vuejs.org/about/releases |
| 3 | Vite 7.3.1 | Build tool | none published | 2026-01-01 | Yes | MIT | Yes | Selected |   | vite.dev/releases |
| 4 | Bootstrap 5.3.8 | Browser | none published | 2025-08-01 | Yes | MIT | Yes | Selected |   | getbootstrap.com |
| 5 | Dexie 4.2.1 | Browser | none published | 2025-10-01 | Yes | Apache 2.0 | Yes | Selected |   | npmjs.com/package/dexie |
| 6 | Workbox 7.4.0 | Browser | none published | 2025-11-01 | Yes | MIT | Yes | Selected |   | npmjs.com/package/workbox-build |
| 9 | MapLibre GL JS 5.15.0 | Browser | none published | 2025-12-01 | Yes | BSD 3-clause | Yes | Selected | A newer 5.x may be out; take the newest | npmjs.com/package/maplibre-gl |
| 10 | pmtiles 4.3.0 | Browser | none published | 2025-03-01 | Yes | BSD 3-clause | Yes | Selected | Release month to be confirmed | npmjs.com/package/pmtiles |
| 15 | league/oauth2-client 2.9.0 | Server library | none published | 2025-11-01 | Yes | MIT | Yes | Selected | A library, not a framework | packagist.org/packages/league/oauth2-client |
| 16 | Dompdf 3.1.4 | Server library | none published | 2025-10-01 | Yes | LGPL 2.1 | Yes | Selected | Used unchanged | packagist.org/packages/dompdf/dompdf |
| 17 | Chart.js 4.5.1 | Browser | none published | 2025-10-01 | Yes | MIT | Yes | Selected |   | npmjs.com/package/chart.js |
| 18 | Playwright 1.57.0 | Test tool | none published | 2025-11-01 | Yes | Apache 2.0 | Yes | Selected | Not part of the application | npmjs.com/package/@playwright/test |
| 18 | @axe-core/playwright 4.11.0 | Test tool | none published | 2025-10-01 | Yes | MPL 2.0 | Yes | Selected | Used unchanged | npmjs.com/package/@axe-core/playwright |
| 20 | Monolog 3.10.0 | Server library | none published | 2026-01-01 | Yes | MIT | Yes | Selected |   | packagist.org/packages/monolog/monolog |
| 12 | Laravel 12 | Server | 2027-02-24 |   | No | MIT | Yes | Runner-up |   | laravel.com/docs/releases |
| 12 | Laravel 13 (not released) | Server | 2028-03-31 |   | No | MIT | Yes | Considered | Announced as "Q1 2028": March 31 is the latest reading, one day short | laravel.com/docs/releases |
| 12 | Django 5.2 LTS | Server | 2028-04-30 |   | Yes | BSD 3-clause | Yes | Considered | Published as "April 2028", so it passes by days at most. \$6,314 more | djangoproject.com/download |
| 12 | ASP.NET Core 10 LTS | Server | 2028-11-14 |   | Yes | MIT | Yes | Considered | Passes. \$9,195 more, and C# is new to Tammy Chavez | dotnet.microsoft.com, support policy |
| 12 | NestJS 11 | Server | none published |   | No | MIT | Yes | Considered | A server framework must have a published date | docs.nestjs.com |
| 2 | Next.js 16 | Server | 2027-10-21 |   | No | MIT | Yes | Lark Bunting | Two years from its first release, October 21, 2025 | nextjs.org/support-policy |
| 2 | React 19 | Browser | none published | 2025-12-01 | Yes | MIT | Yes | Lark Bunting; runner-up | Sound in itself | react.dev/versions |
| 4 | Tailwind CSS 4 | Browser | none published | 2025-12-01 | Yes | MIT | Yes | Lark Bunting; runner-up | Passes policy. Fails on PC-07 and iPad mini 4 | tailwindcss.com/docs/compatibility |
| 9 | Mapbox GL JS 3 | Browser | none published | 2025-12-01 | Yes | Mapbox terms | No | Lark Bunting | Needs a key; charged by use above a free amount | mapbox.com/legal/tos |
| 17 | Highcharts 12 | Browser | none published | 2025-12-01 | Yes | Commercial | No | Lark Bunting; runner-up | Paid licence held by the agency | highcharts.com/license |
| 9 | Leaflet 1.9.4 | Browser | none published | 2023-05-01 | No | BSD 2-clause | Yes | Runner-up | Version 2 is still a test release | npmjs.com/package/leaflet |
| 11 | PHP 8.3 | Server | 2027-12-31 |   | No | PHP License 3.01 | Yes | Runner-up | What Ubuntu 24.04 supplies | php.net/supported-versions |
| 13 | MySQL 8.0 | Server | 2026-04-30 |   | No | GPL 2.0 | Exempt | In use now | What Ubuntu 24.04 supplies | oracle.com, Lifetime Support Policy |
| 13 | PostgreSQL 18 | Server | 2030-11-14 |   | Yes | PostgreSQL Licence | Exempt | Runner-up |   | postgresql.org/support/versioning |
| 14 | Ubuntu Server 22.04 LTS | Server | 2027-04-30 |   | No | Open source | Exempt | Runner-up; in use now |   | ubuntu.com/about/release-cycle |
| 14 | Debian 13 | Server | 2028-08-09 |   | Yes | Open source | Exempt | Considered |   | debian.org/releases |
| 16 | mPDF 8 | Server library | none published | 2025-12-01 | Yes | GPL 2.0 | No | Considered |   | packagist.org/packages/mpdf/mpdf |
| Built into the browser or written for this project, so no row above: items 7 (send queue), 8 (Web Bluetooth) and the storage part of 5. Item 19 (Figma) is not part of the application. |   |   |   |   |   |   |   |   |   |   |
| Small helper libraries picked during the build must pass the same two tests. None of the server products lasts to September 2031: plan one upgrade of PHP by December 2028, of Ubuntu and MySQL by April 2029 and of Symfony by November 2029. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sources**

| Sources and assumptions |   |   |   |
|---|---|---|---|
| What we relied on that is not in the District's files, and what we assumed. Product versions and support dates are on the Support dates sheet. |   |   |   |
| Subject | What we relied on | Used for | How to check it |
| iPads and Bluetooth | No browser on an iPad sold in the US can use Web Bluetooth. Apple requires every browser there to use its own engine, which does not have it. This includes Chrome. | R-09, tablets, cost | On T-14, which has Chrome, open our test page and tap the logger button. It will report that Bluetooth is not available. Public list: caniuse.com/web-bluetooth |
| Android and Bluetooth | Chrome on Android 6 and later supports Web Bluetooth. All five Android models have Bluetooth 4.2 or newer, as the LT-300 needs. | R-09 | Field trial with two loggers, already priced in Options item 8 |
| iPads and sending | Safari has no Background Sync, so a web app on an iPad cannot send while closed. Chrome on Android has it. | R-13 | caniuse.com/background-sync. Trial: leave a closed tablet to pick up signal |
| iPads and position | The model numbers in the inventory (A1538, A1822, A1893, A2197, A2602) are Wi-Fi models, which have no GPS receiver. The Samsung Wi-Fi models have one. | R-10 | Apple technical specifications. Walk test with the signal off |
| Three tablets with SIMs | File 11 says three tablets have SIMs. The inventory does not say which, and every model number in it is a Wi-Fi model. We assumed none has GPS because of a SIM. | R-10 | Tammy Chavez to name the three |
| Memory cards | Chrome keeps website storage on the tablet's internal storage. A microSD card gives the app no more room. | R-12 | Chromium storage documentation |
| Safari clearing data | Safari can delete a site's stored data after seven days without use. An app opened from the home screen is spared. | R-14 | webkit.org, Full Third-Party Cookie Blocking and More |
| Chrome on Android 9 | Chrome 138 is the last version for Android 9, so the four Tab Active2s will not get newer browsers or Android fixes. | Tablets | Chrome Enterprise release notes |
| iPad browsers in the export | Chrome, Google App and in-app browsers on iPhone and iPad are counted at the Safari version that comes with the system version. 2,660 in-app sessions with no browser version were placed this way. | R-16 | Browser data, columns H and I |
| Federal accessibility rule | We agree with Natalie Murphy's date for special districts, April 26, 2027, as it stands on January 12, 2026. | R-07 | 28 CFR 35.200 |
| Colorado accessibility law | House Bill 21-1110 and later amendments require public entities in Colorado, which we understand to include special districts, to make their websites accessible, with deadlines already past (July 1, 2024, with a grace period to July 1, 2025). We are not lawyers. | R-07 | Natalie Murphy to confirm: C.R.S. 24-34-802 and 24-85-103; rules at 8 CCR 1501-11 |
| Google Cloud in Colorado | Google has no data center region in Colorado, so Firestore and Cloud Storage could not keep District records in the state. | Policy 7.4.1, Lark Bunting | cloud.google.com/about/locations |
| Mapbox terms | Mapbox's web library needs a key, and its terms do not allow map tiles to be stored for later use on the web. | R-10, Policy 7.4.4 | mapbox.com/legal/tos |
| Section lines | The trial packs are said to include ditches and structures. Section lines (R-10) are not mentioned. We assumed they can be added from public land survey data within the 42 hours for item 10. | R-10 | Open one pack and look |
| Backups | The files give no price for a second copy of the photos. None is in the cost. At the County storage rate it would be about \$5,246 over five years, more than the money left. | R-14, R-20 | Ask County IT what is backed up now |
| Freight | One order of two tablets. Freight is \$36 per order. | R-20 | File 10 |
| Upgrades within five years | The yearly upkeep hours in file 08 are taken to cover the upgrades of PHP, Ubuntu, MySQL and Symfony that fall before 2031. | R-20 | Paul Perez to confirm |
| Lark Bunting upkeep | The proposal does not mention upkeep. We used the lowest fair reading from file 08, 95 hours a year. Leaving it out does not change the result. | Cost | Cost summary, row 38 |

## RideLog\_Replacement\_Board\_Report.docx

[Open the file](output/RideLog_Replacement_Board_Report.docx) · Word document, 98 KB

Report to the Board of the Antelope Draw Water Conservancy District, for the meeting of January 29, 2026. From Kestrel Basin Engineers, Web Applications Group. Versions and support dates are as of January 12, 2026.

#### 1. What we recommend

Build the new system as a website that also works without signal, running on two servers of the District's own at the County data center. Use free, widely used software: **PHP with the Symfony framework** on the server, a **MySQL** database, and **Vue** for the screens. Buy **two Android tablets** for \$1,376. Do not accept the Lark Bunting proposal.

Over five years this costs **\$311,674**. Adding text messages (S-1), the Spanish portal (S-2) and photo mark-up (S-4) brings it to **\$339,500**, which is \$3,500 under the Board's \$343,000 limit.

Table 1. Five-year cost, October 2026 through September 2031, on the same basis

|                                     | **Our recommendation** | **Lark Bunting Digital** |
|-------------------------------------|------------------------|--------------------------|
| Build, including accessibility      | \$215,222              | \$222,500                |
| Upkeep, at Kestrel's rates          | \$78,310               | \$59,515                 |
| Servers, platform and photo storage | \$16,766               | \$47,009                 |
| Charge for users over 150 a month   | \$0                    | \$105,971                |
| Two new tablets                     | \$1,376                | \$1,376                  |
| **Five-year cost, no S items**      | **\$311,674**          | **\$436,371**            |
| Compared with the \$343,000 limit   | \$31,326 under         | \$93,371 over            |
| S-1, S-2 and S-4                    | \$27,827               | not priced               |
| **Five-year cost with S items**     | **\$339,500**          |                          |

Of the 20 requirements, 17 are met. Three are met only in part: two tablets must be bought (R-03), and on eight short routes the iPads will not show the rider's position without signal (R-10) or send records while the app is closed (R-13). Part 7 explains these. Meeting the sign-in policy (R-05) also depends on two readings of it that we ask the General Manager to confirm.

Kestrel would be paid to build what we recommend, so please do not take our word for the comparison. The workbook's formulas are live, and the Sources sheet says how to check each outside fact.

#### 2. What it will be built with

These are the parts the Board is most likely to hear named. All 20 lines, with licences and runners-up, are in the Exhibit C workbook.

| **Part**                      | **Choice and version**                        | **What it does**                                       | **Security fixes until** |
|-------------------------------|-----------------------------------------------|--------------------------------------------------------|--------------------------|
| Server language and framework | PHP 8.4.16, Symfony 7.4.3                     | Runs the rules: orders, balances, sign-in              | Dec 2028 and Nov 2029    |
| Database                      | MySQL 8.4.7                                   | Holds the records. Same family as RideLog              | April 2029               |
| Server system                 | Ubuntu 24.04.3 LTS                            | Runs the two County servers                            | April 2029               |
| Screens                       | Vue 3.5.26, TypeScript 5.9.3, Bootstrap 5.3.8 | What riders, shareholders and dispatchers see          | No end date published    |
| Work without signal           | IndexedDB with Dexie 4.2.1, Workbox 7.4.0     | Keeps the app, records and photos on the tablet        | No end date published    |
| Map                           | MapLibre GL JS 5.15.0, our own map packs      | Draws the ditches from a file on the tablet            | No end date published    |
| Loggers                       | Web Bluetooth, part of Chrome on Android      | Reads the LT-300 at the tap of a button                | Follows Chrome           |
| Design tool                   | Figma                                         | Lets the District review screens before they are built | Used in design only      |

The four server parts all need an upgrade before 2031, the first by December 2028. We have taken the yearly upkeep hours to cover that work.

#### 3. What decided the main choices

##### The loggers decided the tablets

The Stillwell loggers speak only Bluetooth. Web pages can use Bluetooth in Chrome on Android, but in no browser on an iPad. Chrome on an iPad is Chrome in name only: Apple makes every browser there use its own engine. So all 12 logger routes need Android tablets. You have 12 in use, but four are too small for most of these routes. Ten of the routes need more space than those four have, and only eight roomier Android tablets exist. That is why two must be bought. Memory cards do not help, because a browser cannot keep its files on one.

The only way to use iPads is an installed app with device management, which R-04 rules out. It would bring the five-year cost to \$370,923.

##### Days without signal decided where things are kept

The longest trip is eight days. The app, map, last readings, new records and original photos therefore all live on the tablet, and each record is stored before the screen says "saved". Photos are never shrunk or re-saved.

##### One old PC and four old iPads decided the screens

PC-07 at Station 2 is fixed at Chrome 109, and the iPad mini 4s at Safari 15.6. Every screen part was picked to run on both. The same choice covers **99.3%** of last year's 55,786 portal sessions, against the 97% you asked for.

##### The District's 18-month support rule decided the server side

Policy 7.4.3 needs security fixes to run to April 1, 2028 or later. Tammy Chavez would like to stay with Laravel, and it is \$5,486 cheaper. But fixes for the current version, Laravel 12, end in February 2027, and the announced date for the next version also falls short. Symfony runs to November 2029. It is PHP, Laravel is built on parts of it, and 12 hours of training for her are in the price.

##### Accessibility should be built in from the start

R-07 allows this to wait until 2027. We advise against waiting. Adding it later takes 196 hours instead of 72, \$20,187 more, and S-1 would no longer fit under the limit. Natalie Murphy's federal date is right as far as we know. However, we understand that **Colorado's own law** (House Bill 21-1110) already covers special districts. It is not in your files and we are not lawyers, so please ask her to confirm.

#### 4. The Lark Bunting proposal

It is a capable set of tools, and three of the choices are the same as ours. The rest do not fit your policy, your equipment or your limit.

Table 2. What we would keep and what we would not

| **Their choice**                                       | **Keep?**           | **Why**                                                                                                                                          |
|--------------------------------------------------------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| TypeScript                                             | **Yes**             | Catches mistakes early. We chose it too.                                                                                                         |
| Web Bluetooth                                          | **Yes, on Android** | Right tool, but it does not work in Chrome on iPads as they say. Six logger routes have iPads today.                                             |
| Figma                                                  | **Yes**             | Good for reviewing designs. Nothing depends on it afterward.                                                                                     |
| React 19 and Next.js 16                                | No                  | Fixes for Next.js 16 end in October 2027, too early for 7.4.3. React alone is sound, but costs \$5,436 more than Vue and is new to Tammy Chavez. |
| Tailwind CSS 4                                         | No                  | Needs Chrome 111 and Safari 16.4. Fails on PC-07 and the iPad mini 4s.                                                                           |
| Lark Cloud, Firestore, Cloud Storage, Firebase sign-in | No                  | The system would stop if the vendor did (7.4.2), and the records would not be on County servers in Colorado (7.4.1).                             |
| Mapbox GL JS 3                                         | No                  | Needs a key and paid terms (7.4.4). Its terms do not allow storing the map for use without signal.                                               |
| Highcharts                                             | No                  | A paid licence held by their agency, not by the District (7.4.4).                                                                                |
| Web page with "Save as PDF"                            | No                  | R-17 asks for a PDF on the portal.                                                                                                               |

**Browsers.** They say their browser list covers more than 97% of your sessions. We count **94.5%**. Chrome on an old iPhone reports a new version number but runs on the phone's old engine.

**Price.** Their printed total is \$235,548. Their own notes add \$9,461 for photo storage as it grows and \$105,971 for users over 150 a month, because every month of 2025 was above 150. That is **\$350,980**, already over the limit. Accessibility, two tablets and upkeep bring it to **\$436,371**. Their proposal does not mention upkeep, so we used a low estimate of 95 hours a year. With no upkeep at all they would still be \$33,856 over.

Figure 1. Five-year cost: as printed, and on the same basis as ours

(picture: Bar chart of five-year cost. Lark Bunting as printed \$235,548; Lark Bunting on the same basis \$436,371; our recommendation with S-1, S-2 and S-4 \$339,500; limit \$343,000.)

#### 5. Which tablet goes where

"Needs" is the map pack plus twice the photos from the longest trip. Every route fits. Tablets in bold are moving or new.

Table 3. Tablets for the 22 routes and four desks

| **Logger route**              | **Tablet (all Android)** | **Needs / has GB** | **Other route or desk**   | **Tablet**            | **Needs / has GB** |
|-------------------------------|--------------------------|--------------------|---------------------------|-----------------------|--------------------|
| AD-01 Main, upper             | T-03 Tab Active3         | 7.4 / 44.0         | AD-03 Kettle Lateral      | **T-22 iPad 6th gen** | 0.5 / 18.5         |
| AD-02 Main, lower             | **T-05 Tab A7 Lite**     | 5.2 / 15.2         | AD-04 Sandhill Lateral    | **T-11 Tab Active2**  | 0.6 / 3.9          |
| AD-05 Horse Pasture Extension | **T-08 Tab A7 Lite**     | 4.9 / 14.8         | BC-03 Schramm Ditch       | T-24 iPad 5th gen     | 0.5 / 17.2         |
| BC-01 Box Canyon Feeder       | T-01 Tab Active3         | 9.7 / 44.1         | BC-04 Middle Schramm      | **T-17 Tab Active2**  | 0.6 / 3.6          |
| BC-02 Tunnel and Siphon       | **New Tab Active5**      | 5.1 / 100.0        | CR-03 Wiedeman Lateral    | T-12 iPad mini 4      | 0.5 / 48.0         |
| CR-01 Coyote Run High Line    | T-02 Tab Active3         | 10.2 / 43.7        | CR-04 Wiedeman East       | **T-14 iPad 5th gen** | 0.4 / 17.4         |
| CR-02 Coyote Run Low Line     | **T-15 Tab A 8.0**       | 5.1 / 17.6         | CR-05 Gravel Pit Turnouts | **T-18 iPad 5th gen** | 0.4 / 17.1         |
| HM-01 Reservoir Inlet         | T-13 Tab Active3         | 8.3 / 43.9         | HM-03 Old Mill Ditch      | **T-04 iPad 6th gen** | 0.5 / 18.9         |
| HM-02 Outlet and Spillway     | **T-06 Tab Active2**     | 2.4 / 4.4          | PR-03 County Line Waste   | T-20 iPad 5th gen     | 0.5 / 17.3         |
| HM-04 Mile Post Nine          | **T-07 Tab Active3**     | 8.7 / 43.2         | PR-04 Fenner Turnouts     | T-09 iPad mini 4      | 0.5 / 47.5         |
| PR-01 Prairie Ridge North     | **New Tab Active5**      | 6.4 / 100.0        | Dispatch desk, Hudson     | **T-21 iPad 7th gen** | desk               |
| PR-02 Prairie Ridge South     | **T-10 Tab Active2**     | 2.1 / 4.1          | Front counter             | T-23 iPad 9th gen     | desk               |
|                               |                          |                    | Shop and parts counter    | **T-19 iPad 5th gen** | desk               |
|                               |                          |                    | Station 2 control house   | T-26 iPad 6th gen     | desk               |

AD-04 and BC-04 also keep Android tablets, so 14 of the 22 routes have them. T-16 (sticking home button) and T-25 (short battery) become spares. The three non-rugged Samsungs (T-05, T-08, T-15) go on four-day routes, not the longest ones. The four Tab Active2s no longer receive Android or Chrome updates, so they should be the first replaced. Tammy Chavez should clear each tablet before it moves.

#### 6. Which S items the money reaches

We took them in your ranked order. After the base system, \$31,326 is left.

Table 4. S items, five-year cost

| **Item**                                      | **Cost** | **Left after** | **In?** |
|-----------------------------------------------|----------|----------------|---------|
| S-1 Text message when a water order is set    | \$13,348 | \$17,979       | **Yes** |
| S-2 Spanish version of the shareholder portal | \$9,319  | \$8,660        | **Yes** |
| S-3 Live gauge charts for shareholders        | \$22,495 | \$8,660        | No      |
| S-4 Mark-up on photos                         | \$5,160  | \$3,500        | **Yes** |
| S-5 Voice notes on a ride record              | \$6,763  | \$3,500        | No      |

The \$3,500 left is thin. The build price does include a 10% allowance. If more money is needed, S-4 is the item to drop. Your files give no price for a second copy of the photos. At the County's storage rate it would cost about \$5,200 over five years, and paying for it would mean dropping S-4.

#### 7. What is not fully met

- **Two tablets have to be bought (R-03).** No arrangement of the tablets you own covers all 12 logger routes.

- **Records do not send themselves on eight routes (R-13).** On AD-03, BC-03, CR-03, CR-04, CR-05, HM-03, PR-03 and PR-04 the rider must open the app once where there is signal. These are one-day routes that end at a yard with signal. Nothing is lost if the rider forgets.

- **The map shows no position on the same eight routes (R-10)** when there is no signal. These iPads are Wi-Fi models without GPS. The map itself works.

- **Three things we must check early.** Microsoft's sign-in page on PC-07's old browser, which Microsoft does not promise to support. Sending a full trip of photos with the app closed, on each Android model. And whether the trial map packs include section lines, which their notes do not mention.

#### 8. What the Board has to decide, and what the General Manager has to do

##### For the Board on January 29

1.  **Approve this selection and a build contract with Kestrel** (Policy 5.2.4). The build with the three S items is \$232,804; the rest of the \$339,500 falls due over the five years, except the tablets.

2.  **Include S-1, S-2 and S-4.** Leave out S-3 and S-5.

3.  **Require accessibility from the first release,** in place of the spring 2027 phase in R-07.

4.  **Accept the gap on the eight iPad routes.** We advise accepting it for the first season. Closing it means eight more Android tablets for \$5,360, Board approval under Policy 5.2.3, and giving up S-4.

##### For the General Manager

- **Order two tablets on quote Q-20718 by March 31:** \$1,376 with cases and freight. This is within the \$2,500 a year the General Manager may spend under Policy 5.2.1 if other small purchases in 2026 come to no more than \$1,124. Because the Board struck the tablet line, tell the Board on January 29 before ordering, and report the purchase at the next meeting.

- **Ask Natalie Murphy** whether Colorado's accessibility law already applies to the District.

- **Agree in writing to two readings of Policy 7.4.5,** which ends every sign-in after 24 hours. First, a rider on a long trip can still open the app and record, seeing only that tablet's own route. Second, when signal returns the tablet sends its waiting records with a key that can only deliver, not read. Without these, R-13 and R-14 cannot be met on trips longer than a day.

- **Answer Lark Bunting.** Their offer lapses on February 22.

- **Ask Tammy Chavez** to request the two new servers, find out from County IT what is backed up and at what price, and name the three tablets with SIMs.

**If the Board approves,** we sign in February, try the loggers in the field and move the tablets in spring, have riders testing in July, and switch RideLog off on October 1. The work is 1,430 hours, so a later start puts October at risk.

#### 9. What we relied on that is not in your files

We had no internet access while preparing this. **Product versions, support dates and licences come from our working knowledge of the makers' published pages, not from a fresh look-up.** Someone should check them against the pages listed on the Support dates sheet before the contract is signed. These are the facts that matter most.

Table 5. Outside facts and assumptions behind the recommendation

| **What we relied on**                                                                | **What it decides**                              | **How to check it**                                                                  |
|--------------------------------------------------------------------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------|
| No iPad browser can use Web Bluetooth, Chrome included                               | Android on all logger routes; two tablets to buy | T-14 has Chrome. Open a Web Bluetooth test page on it and see that it cannot connect |
| iPads cannot send while the app is closed. Wi-Fi iPads have no GPS                   | The gaps in R-10 and R-13                        | Test one iPad with signal off, then on                                               |
| Support dates for PHP, Symfony, Laravel, MySQL, Ubuntu and Next.js                   | Symfony in place of Laravel; no Next.js          | Makers' support pages, named on the Support dates sheet                              |
| Every browser on an iPhone runs on the phone's own Safari engine                     | The 94.5% count for Lark Bunting                 | Apple's developer pages. The Browser data sheet shows how each row was placed        |
| Colorado accessibility law covers special districts                                  | Accessibility in the first release               | Natalie Murphy. The cost saving stands either way                                    |
| County and vendor prices stay flat; users stay as in 2025; photos grow 292 GB a year | Both five-year costs                             | Cost inputs sheet. Change a figure and the totals follow                             |

The Sources sheet in the workbook has the full list.
