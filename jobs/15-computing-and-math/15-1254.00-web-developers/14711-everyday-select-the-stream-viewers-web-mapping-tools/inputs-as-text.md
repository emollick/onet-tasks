# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HEF\_Grant\_2025-117\_Section\_7.pdf

[Open the file](inputs/HEF_Grant_2025-117_Section_7.pdf) · PDF, 3 KB

```
Headwaters and Estuaries Fund. Grant Agreement 2025-117, extract
Page 1
Headwaters and Estuaries Fund
Grant Agreement 2025-117: summary and Section 7
Grantee
Potomac Tributary Watch, Washington, DC
Project
Public access to tributary water-quality data (Stream Data Viewer)
Award
$68,500
Term
October 1, 2025 to September 30, 2026
Program officer
Lars Little
Signed
September 22, 2025, for the grantee by Gloria Montgomery, Board Chair
Section 7. Software and data
7.1 Publication. The grantee will publish the source code of software developed with grant funds in a public
repository, under a license approved by the Open Source Initiative (OSI), within 30 days of launch.
7.2 Components. Every software component that is delivered to a visitor's browser as part of the funded work,
or that is needed to build it, must itself be available under an OSI-approved license. A script that the browser
loads from a supplier's own server is a delivered component.
7.3 Hosted services. Services that the software calls over the internet and that return data, such as map tiles,
search results or weather readings, are not components under 7.2. The grantee may use paid or proprietary
services of this kind, provided that the software can be pointed at another supplier without being rewritten.
7.4 Component list. The grantee will keep a list of components on file, giving the name, exact version and
license of each, and will send it to the Fund before building begins.
7.5 Data. Water-quality results shown by the software will be offered for download in an open format. Third-party
data will be credited as its license requires.
7.6 Running costs. Grant funds may be used for development and for service fees due within the term. Service
fees after the term are the responsibility of the grantee.
7.7 Exceptions. The Fund does not grant exceptions to 7.1 or 7.2.
```

## Halyard\_Quote\_HM-26-0318.pdf

[Open the file](inputs/Halyard_Quote_HM-26-0318.pdf) · PDF, 3 KB

```
Halyard Maps LLC, Portland, Maine. Quote HM-26-0318
Page 1
Halyard Maps LLC
Portland, Maine
Quote
HM-26-0318
Date
March 5, 2026. Open for signature until April 30, 2026
For
Potomac Tributary Watch, Washington, DC. Attn: Theresa Murphy
From
John Turner, Accounts
Use
Public water-quality map, start date July 1, 2026
Plans
One plan covers map tiles and address search. All prices are per calendar month in US dollars. The quoted
price includes our 25% nonprofit discount.
Plan
Units included each month
List price
Nonprofit price
Skiff
600,000
$40.00
$30.00
Sloop
3,000,000
$120.00
$90.00
Schooner
10,000,000
$320.00
$240.00
What uses units
Request
Units
One basemap request: vector tile, image tile, font or icon file
1
One address search request, including each suggestion request while a visitor types
10
Terms
1. The fee is flat. There are no overage charges. When a month's units are used up, further requests are refused
until the first of the next month. We email at 70% and 90%.
2. You may move to a larger or smaller plan from the first day of any month, with notice by the 25th of the month
before.
3. Prices are held for 36 months from the start date. There is no set-up fee and no minimum term beyond the
current month. Your federal tax-exempt certificate is on file, so no sales tax is added.
4. Tiles work with MapLibre GL JS, Leaflet, OpenLayers and any library that reads standard vector or image
tiles. Map styles are yours to edit.
5. Address search may be bought without using our tiles, and results may be shown on any map. Search covers
street addresses, ZIP codes and named places in the United States.
6. Search text is deleted after 24 hours and is not linked to a visitor or sold.
7. Keys can be limited to your web address. Please show "Halyard Maps" and "© OpenStreetMap contributors"
on any map that uses our tiles, and "Search by Halyard Maps" beside the search box.
8. Service level: 99.9% each month. Support by email, weekdays 8 am to 6 pm Eastern.
John Turner
Halyard Maps LLC
jturner@halyardmaps.com
```

## Prices\_Licenses\_Terms\_2026-03-06.docx

[Open the file](inputs/Prices_Licenses_Terms_2026-03-06.docx) · Word document, 39 KB

Henry Jimenez, March 6, 2026. Read from each supplier's public pages between March 2 and 6. Halyard is not here because they sent the Watch a written quote.

#### 1. Services billed by use

US dollars, per calendar month. The first block is free every month, and unused free use does not carry over. Each block's price applies only to the use inside that block.

[TABLE]

The present viewer looks up an address only when the button is pressed, so it does not use suggestions. The new one will. Treat every search as carried through.

#### 2. Versions and licenses

| **Component**                        | **Version** | **License**                 | **Latest release** | **Note**                                                                                      |
|--------------------------------------|-------------|-----------------------------|--------------------|-----------------------------------------------------------------------------------------------|
| MapLibre GL JS                       | 5.16.0      | BSD 3-Clause                | 2026               | Community project, frequent releases                                                          |
| pmtiles (browser script)             | 4.4.0       | BSD 3-Clause                | 2026               | Lets MapLibre read a .pmtiles file directly. Needed for our own layers in any MapLibre set-up |
| pmtiles (command-line tool)          | 1.28.0      | BSD 3-Clause                | 2025               | Build step only, cuts our region out of the Protomaps build                                   |
| @protomaps/basemaps                  | 5.7.0       | BSD 3-Clause                | 2025               | Ready-made, editable map styles for our own basemap                                           |
| Noto Sans map fonts                  | 2.015       | SIL Open Font License 1.1   | 2024               | OSI-approved. Labels on our own basemap, served from the host                                 |
| Mapbox GL JS                         | 3.18.1      | Mapbox Terms of Service     | 2026               | Version 2 and later are not open source. Needs a Mapbox account and token                     |
| Leaflet                              | 1.9.4       | BSD 2-Clause                | 2023               | Version 2.0 is in alpha                                                                       |
| Google Maps JavaScript API           | weekly      | Google Maps Platform Terms  | Rolling            | Loaded from Google, cannot be hosted by us                                                    |
| Chart.js                             | 4.5.1       | MIT                         | 2025               |                                                                                               |
| chartjs-plugin-annotation            | 3.1.0       | MIT                         | 2024               | For limit lines                                                                               |
| chartjs-adapter-date-fns             | 3.0.0       | MIT                         | 2022               | Time axis. Needs date-fns                                                                     |
| date-fns                             | 4.1.0       | MIT                         | 2024               | Used by the time axis                                                                         |
| Apache ECharts                       | 6.0.0       | Apache 2.0                  | 2025               |                                                                                               |
| Highcharts                           | 12.5.0      | Highsoft commercial license | 2026               | Source can be read but not freely reused. Price on request                                    |
| uPlot                                | 1.6.32      | MIT                         | 2025               | One main author                                                                               |
| tippecanoe                           | 2.79.0      | BSD 2-Clause                | 2025               | Build step only, makes our vector tiles                                                       |
| OpenStreetMap data (Protomaps build) | Mar 2, 2026 | ODbL 1.0 (data)             | Daily              | "© OpenStreetMap contributors" credit has to show on the map                                  |

#### 3. Terms that limit how parts combine

- Google: search results may not be shown on a map that is not Google's. Google's basemap may only be used through Google's own library. Daily quotas can be set, and the map stops working for the day once one is reached.

- Mapbox: temporary search results are to be shown with a Mapbox map. Mapbox map styles in a web page are used through Mapbox GL JS.

- Nominatim public server: at most one request a second across the whole site, and suggestions while typing are not allowed.

- US Census Geocoder: full street addresses only. Browsers cannot call it directly from another site in the ordinary way, so it would go through a small PHP script on the host.

- Halyard: see the quote.

#### 4. Upkeep, my estimate

| **Job**                                                               | **How often**              | **Hours a year** |
|-----------------------------------------------------------------------|----------------------------|------------------|
| Library updates and a check on phone and desktop                      | Twice a year               | 3                |
| New copy of our own basemap: cut the region, upload, check, swap over | Twice a year, 3 hours each | 6                |
| Hosted basemap (Halyard, Mapbox or Google): style and account check   | Once a year                | 1                |

The first two jobs apply to a set-up with our own basemap. The first and third apply to a hosted one.

## Stream\_Viewer\_Requirements\_v1.2.docx

[Open the file](inputs/Stream_Viewer_Requirements_v1.2.docx) · Word document, 39 KB

Version 1.2, February 27, 2026. Written by Carolyn Ortiz, Meridian Hill Mapworks. Agreed by Theresa Murphy and Edward Santos, Potomac Tributary Watch.

#### 1. The project

Potomac Tributary Watch shows its volunteer and sensor water-quality results on a public map, the Stream Data Viewer. The present viewer was built in 2016 on the Google Maps JavaScript API, jQuery and Flot. It is slow on phones, and since March 2025 Google has charged for it every month. A new viewer will replace it. Build starts in April 2026 and the new viewer goes live on July 1, 2026, the first day of the Watch's budget year.

#### 2. What the viewer has to do

"Must" items decide whether a tool can be used at all. "Should" items decide between tools that can.

| **No.** | **Level** | **Requirement**                                                                                                                                                                                                                   |
|---------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Must      | Show all 1,184 monitoring sites, colored by latest result, with filters for county, measure and year that work without reloading the page.                                                                                        |
| R2      | Must      | Show the 331 subwatershed outlines and the stream lines (61 MB of GIS files) at every zoom level from 8 to 16.                                                                                                                    |
| R3      | Must      | Map usable within 4.0 seconds on the test phone. Middle value of seven runs.                                                                                                                                                      |
| R4      | Must      | Work for at least 97% of 2025 visits. Anyone else gets the site list and tables without the map.                                                                                                                                  |
| R5      | Must      | Meet WCAG 2.1 AA. Every chart has a data table and a one-sentence summary on the page. The site list can be used by keyboard and screen reader in place of the map.                                                               |
| R6      | Must      | Search by street address, ZIP code and park or landing name in DC, Maryland and Virginia, with suggestions as people type. At least 27 of the 30 test searches land within 250 m.                                                 |
| R7      | Must      | Charts of one measure at one site over time: log scale, a line at the 410 MPN/100 mL E. coli limit, gaps left open where a sensor was down. A full year of 15-minute readings (35,040) drawn within 1.0 second on the test phone. |
| R8      | Must      | Meet the software terms of the Headwaters and Estuaries Fund grant, section 7.                                                                                                                                                    |
| R9      | Must      | Outside service fees of no more than \$1,200 in any budget year, at the planned use in section 3.                                                                                                                                 |
| R10     | Must      | Run on the Watch's present web host (section 4). No new server.                                                                                                                                                                   |
| R11     | Must      | Upkeep of the map tools takes no more than 10 hours a year of the 24 support hours the Watch already buys from Mapworks.                                                                                                          |
| R12     | Should    | Fees that are fixed, so that a busy month does not bring a larger bill.                                                                                                                                                           |
| R13     | Should    | Edward can change chart colors, limit lines and labels himself. He knows HTML and CSS and some JavaScript, and looks after the charts page of the annual report, which uses Chart.js 4.                                           |
| R14     | Should    | As few outside suppliers as the other requirements allow.                                                                                                                                                                         |
| R15     | Should    | Basemap shows stream and park names clearly, and its colors can be toned down so the site colors stand out.                                                                                                                       |

#### 3. Planned use

Budget years run July to June. Year 1 is July 2026 to June 2027. For each month, take the same calendar month of 2025 and add 30%, because the new viewer will also be linked from county beach and boating pages. Year 2 is 15% above year 1, and year 3 is 15% above year 2. Address searches grow at the same rates as map loads.

#### 4. The web host

| **Item**              | **Detail**                                                                                             |
|-----------------------|--------------------------------------------------------------------------------------------------------|
| Plan                  | Shared business hosting, paid to December 2028                                                         |
| Software              | Apache 2.4, PHP 8.3, MariaDB 10.6, HTTPS with HTTP/2. Cannot keep Node, Java or other programs running |
| Storage               | 60 GB, of which 11 GB is used. Largest single file 5 GB                                                |
| Transfer              | 500 GB a month. Busiest month of 2025 was June, 41 GB for the whole site                               |
| Partial file requests | Byte-range requests work. Confirmed by the host February 26                                            |
| Data updates          | Edward's nightly job already writes results to the host as CSV and GeoJSON                             |

#### 5. Shortlist

Agreed at the February 20 meeting. Choose one from each row.

| **Part**       | **Candidates**                                                                                            |
|----------------|-----------------------------------------------------------------------------------------------------------|
| Map library    | MapLibre GL JS, Mapbox GL JS, Leaflet, Google Maps JavaScript API                                         |
| Basemap        | Own copy of OpenStreetMap data as one Protomaps (.pmtiles) file on the host, Halyard Maps, Mapbox, Google |
| Address search | Halyard Maps, Mapbox, Google, Nominatim public server, US Census Geocoder                                 |
| Charts         | Chart.js, Apache ECharts, Highcharts, uPlot                                                               |

#### 6. Changes since version 1.1

R6: park and landing names added at Edward's request. R9: limit set at \$1,200 by Martha Papadakis, February 25. Section 4: byte-range check added.

## viewer\_tool\_tests\_2026-03.xlsx

[Open the file](inputs/viewer_tool_tests_2026-03.xlsx) · Excel workbook, 14 KB

**Sheet: Setup**

| Tested by | Henry Jimenez, Meridian Hill Mapworks, March 3 to 5, 2026 |
|---|---|
| Phone | Samsung Galaxy A15, Android 14, Chrome. Throttled to 9 Mbps down, 170 ms round trip. Cache cleared before each run. |
| Map page | Same test page for each set-up: 1,184 sites, 331 subwatershed outlines, stream lines, site filter. Minimal styling. |
| Script | Open map, pan to the Anacostia, zoom to a site, open its panel. Follows the typical 2025 visit. |
| Usable | Seconds from tap to sites, outlines and streams all drawn and the map answering a drag. |
| Our own layers | For MapLibre and Mapbox, the 61 MB of GIS files were cut to vector tiles with tippecanoe (one 14 MB .pmtiles file). Leaflet and Google do not draw vector tiles of our own without extra plugins or work, so they got the same layers simplified to 9.2 MB of GeoJSON (2.1 MB compressed). |
| Own basemap | Protomaps build of OpenStreetMap data, cut to DC, Maryland, Virginia and the WV panhandle, zoom 0 to 15. One file, 1.7 GB, read in pieces by the pmtiles script. Sat on the Watch's current host for the test. |
| Browsers | MapLibre 5 and Mapbox GL JS 3 are counted as needing WebGL 2. Leaflet does not need it. Shares are on the second sheet of Edward's usage file. |
| Map moves by keyboard | Arrow keys and + / - worked in all four libraries. In all four, sites drawn on the map cannot be reached one by one with Tab, so the page needs its own site list whichever is picked. |
| Charts | One year of 15-minute sonde turbidity from site ANA-07, 35,040 readings, 3 gaps. Same phone. Thinning of points switched on where the library has it. |
| Search | 30 places typed in full. Distance from the correct point. Our test box waits 250 ms after a keystroke and starts at 3 letters, which came to 6.0 suggestion requests per search on average. Use that figure for costs. |

**Sheet: Map runs**

| Run | Date | Library | Basemap | Usable (s) | Library script, compressed (KB) | All downloads (MB) | Of which from Watch host (MB) | Basemap requests | Note |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 5.3 | 276 | 2.3 | 2.3 | 26 | Phone lost signal for a moment, run kept |
| A2 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 3.4 | 276 | 2.3 | 2.3 | 27 |   |
| A3 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 3.3 | 276 | 2.2 | 2.2 | 26 |   |
| A4 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 3.5 | 276 | 2.4 | 2.4 | 25 |   |
| A5 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 3.4 | 276 | 2.3 | 2.3 | 26 |   |
| A6 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 3.2 | 276 | 2.3 | 2.3 | 26 |   |
| A7 | 2026-03-03 | MapLibre GL JS 5.16.0 | Own copy on Watch host | 3.6 | 276 | 2.2 | 2.2 | 27 |   |
| B1 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 3.3 | 271 | 2.2 | 1.2 | 27 |   |
| B2 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 3 | 271 | 2.1 | 1.2 | 26 |   |
| B3 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 3.1 | 271 | 2.2 | 1.2 | 26 |   |
| B4 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 3.1 | 271 | 2.2 | 1.2 | 26 |   |
| B5 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 2.9 | 271 | 2.3 | 1.2 | 25 |   |
| B6 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 3.2 | 271 | 2.2 | 1.3 | 26 |   |
| B7 | 2026-03-03 | MapLibre GL JS 5.16.0 | Halyard vector tiles | 3.1 | 271 | 2.1 | 1.1 | 26 |   |
| C1 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.8 | 489 | 2.9 | 1 | 31 |   |
| C2 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.6 | 489 | 2.8 | 0.9 | 30 |   |
| C3 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.5 | 489 | 2.9 | 0.9 | 31 |   |
| C4 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.7 | 489 | 3 | 0.8 | 32 |   |
| C5 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.6 | 489 | 2.9 | 1 | 31 |   |
| C6 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.4 | 489 | 2.8 | 0.9 | 30 |   |
| C7 | 2026-03-04 | Mapbox GL JS 3.18.1 | Mapbox Streets | 3.9 | 489 | 2.9 | 0.9 | 31 |   |
| D1 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 6.9 | 42 | 4.6 | 2.4 | 64 |   |
| D2 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 6.6 | 42 | 4.5 | 2.2 | 62 |   |
| D3 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 7.1 | 42 | 4.7 | 2.4 | 66 |   |
| D4 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 6.8 | 42 | 4.6 | 2.3 | 64 |   |
| D5 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 6.7 | 42 | 4.6 | 2.2 | 63 |   |
| D6 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 7.4 | 42 | 4.8 | 2.2 | 64 |   |
| D7 | 2026-03-04 | Leaflet 1.9.4 | Halyard image tiles | 6.8 | 42 | 4.5 | 2.3 | 65 |   |
| E1 | 2026-03-04 | Google Maps JS API (weekly) | Google | 5.4 | 238 | 4.1 | 2.2 |   | Billed per map load, tiles not counted |
| E2 | 2026-03-04 | Google Maps JS API (weekly) | Google | 5 | 238 | 4 | 2.3 |   |   |
| E3 | 2026-03-04 | Google Maps JS API (weekly) | Google | 5.1 | 238 | 4.2 | 2.3 |   |   |
| E4 | 2026-03-04 | Google Maps JS API (weekly) | Google | 5.3 | 238 | 4.1 | 2.3 |   |   |
| E5 | 2026-03-04 | Google Maps JS API (weekly) | Google | 4.9 | 238 | 4.1 | 2.4 |   |   |
| E6 | 2026-03-04 | Google Maps JS API (weekly) | Google | 5.1 | 238 | 4 | 2.3 |   |   |
| E7 | 2026-03-04 | Google Maps JS API (weekly) | Google | 5.2 | 238 | 4.2 | 2.2 |   |   |

**Sheet: Chart runs**

| Date | Library | Run | First draw (s) | Redraw on change of year (s) | Script, compressed (KB) |
|---|---|---|---|---|---|
| 2026-03-05 | Chart.js 4.5.1 + annotation 3.1.0 + date adapter | 1 | 0.64 | 0.21 | 96 |
| 2026-03-05 | Chart.js 4.5.1 + annotation 3.1.0 + date adapter | 2 | 0.61 | 0.2 | 96 |
| 2026-03-05 | Chart.js 4.5.1 + annotation 3.1.0 + date adapter | 3 | 0.66 | 0.22 | 96 |
| 2026-03-05 | Chart.js 4.5.1 + annotation 3.1.0 + date adapter | 4 | 0.62 | 0.2 | 96 |
| 2026-03-05 | Chart.js 4.5.1 + annotation 3.1.0 + date adapter | 5 | 0.6 | 0.21 | 96 |
| 2026-03-05 | Apache ECharts 6.0.0 (cut-down build) | 1 | 0.58 | 0.19 | 173 |
| 2026-03-05 | Apache ECharts 6.0.0 (cut-down build) | 2 | 0.6 | 0.18 | 173 |
| 2026-03-05 | Apache ECharts 6.0.0 (cut-down build) | 3 | 0.57 | 0.2 | 173 |
| 2026-03-05 | Apache ECharts 6.0.0 (cut-down build) | 4 | 0.63 | 0.19 | 173 |
| 2026-03-05 | Apache ECharts 6.0.0 (cut-down build) | 5 | 0.58 | 0.19 | 173 |
| 2026-03-05 | Highcharts 12.5.0 + boost + accessibility | 1 | 0.74 | 0.24 | 148 |
| 2026-03-05 | Highcharts 12.5.0 + boost + accessibility | 2 | 0.7 | 0.23 | 148 |
| 2026-03-05 | Highcharts 12.5.0 + boost + accessibility | 3 | 0.72 | 0.25 | 148 |
| 2026-03-05 | Highcharts 12.5.0 + boost + accessibility | 4 | 0.71 | 0.24 | 148 |
| 2026-03-05 | Highcharts 12.5.0 + boost + accessibility | 5 | 0.77 | 0.24 | 148 |
| 2026-03-05 | uPlot 1.6.32 | 1 | 0.11 | 0.05 | 23 |
| 2026-03-05 | uPlot 1.6.32 | 2 | 0.12 | 0.04 | 23 |
| 2026-03-05 | uPlot 1.6.32 | 3 | 0.11 | 0.05 | 23 |
| 2026-03-05 | uPlot 1.6.32 | 4 | 0.11 | 0.05 | 23 |
| 2026-03-05 | uPlot 1.6.32 | 5 | 0.13 | 0.05 | 23 |

**Sheet: Chart features**

| Feature | Chart.js | ECharts | Highcharts | uPlot |
|---|---|---|---|---|
| Log scale | Yes | Yes | Yes | Yes |
| Line at the 410 limit | Yes, annotation plugin | Yes, built in (markLine) | Yes, built in (plotLines) | Not built in, has to be drawn by our own code |
| Gaps stay open | Yes, once the series is split at each gap. With thinning on and one long series it joined across gaps | Yes | Yes | Yes |
| Thinning of long series | Built in: min-max or LTTB. Min-max kept the storm peaks | Built in: LTTB, min-max and others | Boost module | Not needed |
| Tooltip by touch | Yes | Yes | Yes | Needs our own code |
| Screen reader and keyboard | Nothing built in, canvas only | Can write a text description, no keyboard | Best of the four: keyboard, descriptions | Nothing built in, canvas only |
| Style changes | Plain settings object, one file | Plain settings object, long option names | Plain settings object | Mostly code |

**Sheet: Search checks**

| No. | Typed | Kind | Google | Mapbox | Halyard | Nominatim (public server) | US Census Geocoder |
|---|---|---|---|---|---|---|---|
| 1 | 1350 Pennsylvania Ave NW, Washington | Address | 27 | 7 | 4 | 3 | 42 |
| 2 | 3200 Martin Luther King Jr Ave SE, Washington | Address | 16 | 6 | 33 | 27 | 65 |
| 3 | 1901 C St SE, Washington | Address | 29 | 7 | 39 | 15 | 49 |
| 4 | 4601 Annapolis Rd, Bladensburg | Address | 24 | 8 | 22 | 24 | 16 |
| 5 | 9 Hillcrest Dr, Frederick | Address | 29 | 10 | 11 | no result | 46 |
| 6 | 7300 MacArthur Blvd, Glen Echo | Address | 9 | 3 | 6 | 32 | 77 |
| 7 | 100 Maryland Ave, Rockville | Address | 14 | 38 | 15 | 31 | 80 |
| 8 | 6901 Lakeview Dr, Falls Church | Address | 15 | 11 | 29 | 27 | 29 |
| 9 | 2300 Wilson Blvd, Arlington | Address | 28 | 29 | 16 | 3 | 49 |
| 10 | 301 King St, Alexandria | Address | 40 | 22 | 4 | 16 | 38 |
| 11 | 9200 Basil Ct, Largo | Address | 28 | 39 | 9 | no result | 20 |
| 12 | 12000 Government Center Pkwy, Fairfax | Address | 12 | 16 | 31 | 19 | 16 |
| 13 | 4800 Nannie Helen Burroughs Ave NE, Washington | Address | 24 | 21 | 27 | 7 | 24 |
| 14 | 1 Harry Byrd Hwy, Leesburg | Address | 8 | 16 | 1480 | no result | no result |
| 15 | 20019 | ZIP | 169 | 182 | 82 | 23 | no result |
| 16 | 20710 | ZIP | 173 | 114 | 115 | 179 | no result |
| 17 | 22207 | ZIP | 136 | 52 | 170 | 143 | no result |
| 18 | 20854 | ZIP | 167 | 54 | 118 | 66 | no result |
| 19 | 21701 | ZIP | 180 | 59 | 99 | 78 | no result |
| 20 | Fletcher's Boathouse | Place | 176 | 83 | 205 | 68 | no result |
| 21 | Bladensburg Waterfront Park | Place | 60 | 209 | 181 | 161 | no result |
| 22 | Kingman Island | Place | 70 | 195 | 119 | 143 | no result |
| 23 | Theodore Roosevelt Island | Place | 174 | 40 | 127 | 32 | no result |
| 24 | Great Falls Tavern | Place | 46 | 47 | 29 | 151 | no result |
| 25 | Riverbend Park | Place | 85 | 81 | 209 | 200 | no result |
| 26 | Lake Artemesia | Place | 120 | 85 | 127 | 172 | no result |
| 27 | Anacostia Park boat ramp | Place | 145 | 612 | 540 | no result | no result |
| 28 | Seneca Creek State Park | Place | 95 | 153 | 64 | 204 | no result |
| 29 | Huntley Meadows Park | Place | 37 | 52 | 78 | 142 | no result |
| 30 | Violettes Lock | Place | 163 | 187 | 177 | 177 | no result |
|   | Figures are meters from the correct point. For ZIP codes, from the center of the ZIP area. |   |   |   |   |   |   |
|   | Suggestions while typing: Google yes, Mapbox yes, Halyard yes, Nominatim no, Census no. |   |   |   |   |   |   |

## viewer\_usage\_2025.xlsx

[Open the file](inputs/viewer_usage_2025.xlsx) · Excel workbook, 7 KB

**Sheet: Monthly 2025**

| Stream Data Viewer: monthly use, 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| Visits from our site statistics. Map loads, searches and charges from the Google Cloud billing page. E. Santos, March 4, 2026 |   |   |   |   |   |
| Month | Page visits | Map loads | Address searches | Google charge (USD) | Note |
| 2025-01-01 | 15450 | 14212 | 1066 | 0 | Covered by Google's old \$200 monthly credit |
| 2025-02-01 | 17374 | 15887 | 1207 | 0 | Covered by credit (last month of it) |
| 2025-03-01 | 30635 | 27464 | 2142 | 122.25 | New Google pricing from March 1 |
| 2025-04-01 | 53234 | 48931 | 3866 | 272.52 |   |
| 2025-05-01 | 66855 | 61308 | 4904 | 359.16 | Memorial Day weekend, two TV weather links |
| 2025-06-01 | 73099 | 66742 | 5339 | 397.19 | Busiest month |
| 2025-07-01 | 62357 | 58219 | 4541 | 337.53 |   |
| 2025-08-01 | 48086 | 44087 | 3395 | 238.61 |   |
| 2025-09-01 | 43600 | 39716 | 2979 | 208.01 |   |
| 2025-10-01 | 39144 | 35342 | 2580 | 177.39 |   |
| 2025-11-01 | 20863 | 19578 | 1390 | 67.05 |   |
| 2025-12-01 | 13945 | 12934 | 893 | 20.54 |   |
| Total | 484642 | 444420 | 34302 | 2200.25 |   |
| A map load is one opening of the map page with the map drawn. Panning and zooming afterwards do not add loads. |   |   |   |   |   |

**Sheet: Browsers 2025**

| Browsers used on the map page, 2025 (share of visits) |   |   |   |   |
|---|---|---|---|---|
| Browser | Version | Device | Share of visits | WebGL 2 |
| Safari on iPhone/iPad | iOS 17 to 26 | Phone/tablet | 0.3312 | Yes |
| Safari on iPhone/iPad | iOS 16 | Phone/tablet | 0.0241 | Yes |
| Safari on iPhone/iPad | iOS 15 | Phone/tablet | 0.0083 | Yes |
| Safari on iPhone/iPad | iOS 14 and older | Phone/tablet | 0.0058 | No |
| Chrome on Android | 120 and later | Phone/tablet | 0.2147 | Yes |
| Chrome on Android | older than 120 | Phone/tablet | 0.0126 | Yes |
| Samsung Internet | 23 and later | Phone/tablet | 0.0274 | Yes |
| Chrome | 120 and later | Desktop | 0.2036 | Yes |
| Chrome | 109 (Windows 7/8) | Desktop | 0.0049 | Yes |
| Edge | 120 and later | Desktop | 0.0718 | Yes |
| Safari on Mac | 16 and later | Desktop | 0.0584 | Yes |
| Safari on Mac | 14 and older | Desktop | 0.0027 | No |
| Firefox | 115 and later | Desktop | 0.0283 | Yes |
| Other / unknown |   | Mixed | 0.0062 | Not known |
| WebGL 2 column filled in by Henry Jimenez, Meridian Hill Mapworks, March 5, 2026. |   |   |   |   |
