# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Esri\_call\_notes\_2026-01-08.docx

[Open the file](inputs/Esri_call_notes_2026-01-08.docx) · Word document, 37 KB

#### Call with our Esri rep, Thurs 1/8/26

My notes, cleaned up Friday morning. Prices are what he read me, with tax in. He will hold them for orders placed by March 31.

##### What we own

- ArcGIS Desktop 10.8.2, shared (concurrent) seats: 1 Advanced, 4 Basic, 1 Spatial Analyst. Bought outright. Runs through the license manager on our server.

- We stopped paying maintenance 6/30/2022. Because of that we have no rights to ArcGIS Pro now.

- ArcMap is retired March 1, 2026. After that no patches, no fixes and no tech support. What we have installed does not shut off.

##### What they sell now

- No more shared seats. Every person who uses it has their own login, paid by the year. Logins can't be passed around. One person can have Pro on up to three computers.

- You can hand a license to a different person if somebody leaves.

- Year starts the day we order. We can add people mid-year, prorated to the same renewal date. Can't drop any until renewal.

- He said plan on 3% a year going up.

| User type              | What you get                            | Per person per year |
|------------------------|-----------------------------------------|---------------------|
| Viewer                 | Look at maps in a web browser. No Pro.  | \$110               |
| Creator                | ArcGIS Pro Basic, web maps, Field Maps  | \$760               |
| Professional           | ArcGIS Pro Standard, plus the above     | \$2,700             |
| Professional Plus      | ArcGIS Pro Advanced, plus the above     | \$4,200             |
| Spatial Analyst add-on | Added to one person's Creator or higher | \$550               |

##### Computer requirements he emailed for ArcGIS Pro 3.6

|            | Minimum                                                   | Recommended                     |
|------------|-----------------------------------------------------------|---------------------------------|
| Windows    | Windows 10 or 11, 64-bit                                  | Windows 11                      |
| Processor  | 4 cores                                                   | 8 cores or more                 |
| Memory     | 8 GB                                                      | 32 GB                           |
| Free disk  | 32 GB                                                     | 32 GB or more on an SSD         |
| Graphics   | DirectX 11, shader model 5.0 (built-in graphics will run) | Separate card with 4 GB or more |
| Also needs | Microsoft .NET Desktop Runtime 8 (64-bit)                 |                                 |

##### Other

- It can be installed next to ArcMap on the same computer, so both can run for a while.

- He offered a 3-day instructor class at \$2,100 a person. I said we would probably have Baggs Square show us instead.

## KFA\_GIS\_inventory.xlsx

[Open the file](inputs/KFA_GIS_inventory.xlsx) · Excel workbook, 12 KB

**Sheet: Computers**

| Kayuta Forestry Associates - computers as of 1/15/2026 (Dennis) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset | User | Make / model | Bought | Processor | RAM GB | RAM slots used | Graphics | Disk | Free GB | Windows | Notes |
| KFA-WS01 | Dennis Alvarado | Dell Precision 3640 tower | Nov 2020 | Core i7-10700, 8 core | 32 | 2 of 4 | Quadro P1000, 4 GB | 512 GB SSD | 140 | Win 10 Pro 22H2 | Main GIS machine. |
| KFA-WS02 | Minh Mejia | Dell OptiPlex 7050 SFF | Jun 2017 | Core i7-7700, 4 core | 16 | 2 of 4 | Intel HD 630 (built in) | 256 GB SSD | 38 | Win 10 Pro 22H2 | Windows Update says this PC can't run Windows 11. |
| KFA-WS03 | Roy Clark | Dell OptiPlex 5060 SFF | Sep 2018 | Core i5-8500, 6 core | 8 | 1 of 4 | Intel UHD 630 (built in) | 256 GB SSD | 91 | Win 10 Pro 22H2 | Slow with orthos on. Update says OK for Windows 11. |
| KFA-LT01 | George Castillo | Dell Latitude 5420 | Aug 2021 | Core i5-1135G7, 4 core | 16 | 1 of 2 | Intel Iris Xe (built in) | 512 GB SSD | 212 | Win 11 Pro 24H2 | Goes in the truck. Monitor and dock at desk. |
| KFA-LT02 | Kyle Harris | Dell Latitude 5490 | Oct 2018 | Core i5-8350U, 4 core | 8 | 1 of 2 | Intel UHD 620 (built in) | 256 GB SSD | 104 | Win 10 Pro 22H2 | Update says OK for Windows 11. Battery replaced 2024. |
| KFA-LT03 | Nicholas Carroll | Lenovo ThinkPad T14 Gen 3 | Oct 2022 | Core i5-1245U, 10 core | 16 | 1 of 1 (8 soldered) | Intel Iris Xe (built in) | 512 GB SSD | 260 | Win 11 Pro 24H2 | Has QGIS 3.40 on it too. |
| KFA-LT04 | Elizabeth Vega | Microsoft Surface Laptop 5 | Mar 2023 | Core i5-1235U, 10 core | 16 | soldered | Intel Iris Xe (built in) | 512 GB SSD | 305 | Win 11 Pro 24H2 |   |
| KFA-SRV | (server closet) | Dell PowerEdge T330 | May 2017 | Xeon E3-1230 v5, 4 core | 16 | 2 of 4 | n/a | 2 x 4 TB mirrored | 1480 | Server 2016 Std | F: drive (all GIS data, maps, Office files) and the ArcGIS License Manager. Nightly backup to USB plus offsite. |
| PLOTTER | shared | HP DesignJet T520 24-in | 2016 |   |   |   |   |   |   |   | On the network, everyone prints to it. Works fine. |

**Sheet: People**

| Who does what in GIS |   |   |   |
|---|---|---|---|
| Name | Job | What they use ArcMap for | Other |
| Dennis Alvarado | GIS forester | Everything. Keeps the stand geodatabase, all Moose River deliveries (stand topology, harvest maps), slope and contour work for skid trail layout. Runs stand\_acres.py. | Fills in on inventory crews in summer. |
| Minh Mejia | Inventory analyst | Cruise plot layout, plot points, joins cruise volumes to stands, thematic volume maps. Edits stand attributes. Covers stand\_acres.py when Dennis is out. | Owns the Access cruise database. |
| Roy Clark | Partner, senior forester | 480-a and stewardship plan maps. Digitizes stand lines on his own clients' tracts. Runs the 480-a export. | Heavy Nov to Feb. Does not like change, be gentle. |
| George Castillo | Forester | Draws his own harvest boundaries, landings, skid trails and property lines. Timber sale maps. | Would use it in the truck, no signal on most of our tracts. |
| Kyle Harris | Forester | Opens the tract map, turns layers on and off, prints. No editing. | Uses Avenza on his phone in the woods with PDFs Dennis exports. |
| Nicholas Carroll | Forester | Not really. Asks Dennis for shapefiles and makes his own field maps in QGIS. | Wants us all on QGIS. |
| Elizabeth Vega | Managing partner | Looks at a map before a landowner meeting. PDF is usually enough. |   |

**Sheet: Tools**

| Custom tools, templates and add-ons we use with ArcMap 10.8.2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # | Item | What it is | Who | How often | Last used | Notes |
| 1 | export\_480a\_maps.py | Python script, run from the ArcMap folder python (2.7) | Roy, Dennis | Weekly Nov-Feb | 2026-01-14 | Exports the 480-a map book to one PDF per tract. Copy attached. |
| 2 | stand\_acres.py | Python script (2.7) | Dennis, Minh | Every time lines change, about 2x a month | 2026-01-12 | Gross acres, stream buffer acres, net acres. Uses Erase, so it needs our one Advanced seat. Copy attached. |
| 3 | 480a\_book.mxd | Map document with Data Driven Pages on TRACTS | Roy, Dennis | Weekly Nov-Feb | 2026-01-14 | 118 tracts. Export script runs on this. |
| 4 | KFA\_Letter.mxt, KFA\_Tabloid.mxt, KFA\_24x36.mxt | Layout templates with logo, title block, north arrow, scale bar | Dennis, Minh, Roy, George | Daily | 2026-01-15 |   |
| 5 | KFA\_Toolbar.esriaddin | ArcMap add-in. Type a tract number and it zooms there. | Roy, George, Minh | Daily | 2026-01-15 | C#, made by a summer student in 2014. We never got the source code. |
| 6 | CruiseGrid.tbx | ModelBuilder tool: fishnet, clip to stand, number the plots | Minh | Every cruise | 2026-01-08 | Standard geoprocessing tools only. |
| 7 | Field calculator files (.cal), 5 of them | VBScript expressions: stocking class, basal area class, stand label, harvest year, owner name case | Dennis, Minh | Monthly | 2025-12-18 | 10 lines or less each. |
| 8 | KFA\_Forest.style | Forest type fills, blaze and boundary line symbols, landing and gate markers | Dennis, Minh, Roy, George | Daily | 2026-01-15 | Used in every map we make. 46 symbols. |
| 9 | Tract .mxd files | 63 working map documents on F:\\GIS\\Maps | Dennis, Minh, Roy, George | Daily | 2026-01-15 | About 20 opened in the last year, the rest are closed sales. |
| 10 | Layer files (.lyr) | 27 standard layers | Dennis, Minh, Roy, George | Daily | 2026-01-15 | Most point at Kayuta\_Stands.mdb. |
| 11 | ArcScan | Extension, traced the old paper type maps | Dennis | Not any more | 2019-03-06 | That project is finished. |
| 12 | Spatial Analyst | Extension, 1 shared seat | Dennis | About once a month | 2025-12-12 | Slope, contour, hillshade from the state LiDAR DEMs. |
| 13 | DNRGPS | Separate free program for downloading the Garmins | George, Kyle | Weekly in season | 2025-11-25 | Saves shapefiles. Does not need ArcMap open. |
| 14 | Avenza Maps (phones) | Georeferenced PDFs exported from ArcMap | All foresters | Daily in season | 2026-01-15 | PDF export from any layout. |

**Sheet: Data**

| GIS data on F:\\GIS |   |   |   |   |   |
|---|---|---|---|---|---|
| Data | Format | Size | Contents | Who edits | Notes |
| Kayuta\_Stands.mdb | Personal geodatabase | 412 MB | Master data: TRACTS (118), STANDS (2,346), ROADS, LANDINGS, STREAMS, BOUNDARIES. Domains on forest type and treatment. No geodatabase topology in this one. | Dennis, Minh, Roy, George | Started in 2005. Gets slow, compacted monthly. |
| Cruise.accdb | Access database | 188 MB | Plot and tree tallies since 2009. Minh's volume queries and the Volume by Stand report. | Minh | STANDS is a linked table straight from Kayuta\_Stands.mdb, for net acres. Volume table is joined to stands in ArcMap. |
| Moose\_River.gdb | File geodatabase (10.x) | 640 MB | Moose River Timberlands stands, harvests, roads. Topology. | Dennis | Separate from our own data. Delivered quarterly. |
| type\_1994 (9 folders) | ArcInfo coverages | 55 MB | 1994 cover type mapping, traced from paper | nobody | Reference only, opened a few times a year for old harvest history. |
| Client shapefiles | Shapefile, 212 of them | 1.1 GB | Survey lines, GPS tracks, timber sale lines by client | George, Kyle (GPS) |   |
| Orthos | MrSID and JPEG 2000 | 310 GB | State orthos 2003 to 2023 | nobody |   |
| LiDAR DEM | GeoTIFF, 1 m | 96 GB | Oneida, Lewis, Herkimer | nobody |   |
| State map services | Web services (REST) |   | State parcels and current ortho from the NYS GIS clearinghouse | nobody | Added to most maps. |

## Moose\_River\_GIS\_delivery\_standard\_rev4.pdf

[Open the file](inputs/Moose_River_GIS_delivery_standard_rev4.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MRT-GIS-02 Rev. 4   Issued December 1, 2025
Page 1
Moose River Timberlands LLC
GIS Data Delivery Standard for Contract Foresters
Document MRT-GIS-02, Revision 4. Issued December 1, 2025.
Applies to contract MRT-2024-017 (Kayuta Forestry Associates) and all other management contracts.
1. When this revision applies
Revision 4 applies to every delivery due on or after July 1, 2026. Deliveries due before that date may follow
Revision 3 or Revision 4.
Delivery
Covers
Due
Standard
2025 Q4
Oct-Dec 2025
January 15, 2026
Rev. 3 or 4
2026 Q1
Jan-Mar 2026
April 15, 2026
Rev. 3 or 4
2026 Q2
Apr-Jun 2026
July 15, 2026
Rev. 4
2026 Q3
Jul-Sep 2026
October 15, 2026
Rev. 4
2026 Q4
Oct-Dec 2026
January 15, 2027
Rev. 4
2. What to deliver
2.1 One file geodatabase named MRT_[block]_[year]Q[n].gdb. Shapefiles, personal geodatabases and
GeoPackages are not accepted.
2.2 One ArcGIS Pro project package (.ppkx) saved from ArcGIS Pro 3.x, holding the harvest map layout for
each active block. The package must open with no broken data links. Map documents (.mxd) and map
packages (.mpk) were accepted under Revision 3 and are not accepted under Revision 4.
2.3 PDF of each harvest map, 24 x 36 inches, 300 dpi, georeferenced.
2.4 A one-page change log in .docx or .pdf.
3. Geodatabase contents
Coordinate system is NAD 1983 (2011) UTM Zone 18N, meters. All feature classes sit in the feature dataset
MRT_Forest. Use only field types that ArcGIS 10.x can read. Do not use the 64-bit integer, date only, time
only or timestamp offset types.
Feature class
Geometry
Required fields
MRT_Stands
Polygon
STAND_ID (text 12), FOR_TYPE (domain), STRUCT (domain), BA_AC
(double), INV_DATE (date), GIS_AC (double), NET_AC (double)
MRT_Harvests
Polygon
HARV_ID (text 12), STAND_ID, RX (domain), STATUS (domain),
START_DT, END_DT, CONTRACTOR
MRT_Roads
Line
ROAD_ID (text 10), CLASS (domain), SURF (domain), GATED (Y/N)
MRT_Landings
Point
LAND_ID (text 10), HARV_ID, COND (domain)
MRT_StreamBuffers
Polygon
BUF_ID, WIDTH_FT (short), SOURCE
4. Topology
The feature dataset must contain a geodatabase topology named MRT_Forest_Topology, cluster tolerance
0.001 m, validated, with no dirty areas and no unmarked errors. Rules:
Rule
Feature class
Exceptions
Must not overlap
MRT_Stands
None
Must not have gaps
MRT_Stands
Outer block boundary only
Must be covered by
MRT_Harvests by MRT_Stands
None

--- page 2 of 2 ---
MRT-GIS-02 Rev. 4   Issued December 1, 2025
Page 2
Rule
Feature class
Exceptions
Must not have dangles
MRT_Roads
Road ends, marked as exceptions
5. Review
We open every package in ArcGIS Pro, check the topology and compare acreage to the prior quarter. A
delivery that fails is sent back within 10 business days and must be corrected within 10 business days of
return. The quarterly management fee is held until the delivery is accepted.
6. Revision history
Rev.
Date
Change
1
March 2015
First issue
2
June 2018
Stream buffers added
3
February 2022
NAD 1983 (2011), topology rules in Section 4
4
December 2025
Project package replaces .mxd and .mpk. GeoPackage added to formats not accepted.
Field type limits added.
```

## Oriskany\_Street\_Computer\_quote\_26-0114.pdf

[Open the file](inputs/Oriskany_Street_Computer_quote_26-0114.pdf) · PDF, 3 KB

```
Oriskany Street Computer Co.
1126 Oriskany Street West, Utica, NY 13502  |  (315) 555-0148
QUOTE 26-0114
Date: January 14, 2026
Good through: February 13, 2026
For: Kayuta Forestry Associates, 13 Schuyler Street, Boonville, NY 13309
Attn: Elizabeth Vega
Per your call, a price list to pick from. You told us the machines are for mapping software and sent the list of
what you have now. Order any quantity of each.
Item
Description
Price each
A
Workstation tower. Intel Core Ultra 7 265, 32 GB, 1 TB NVMe SSD, NVIDIA RTX A1000 8
GB, Windows 11 Pro, 3-yr onsite warranty
$2,240
B
Business desktop, small form factor. Intel Core i5-14500 (14 core), 32 GB, 512 GB NVMe
SSD, built-in graphics, Windows 11 Pro, 3-yr onsite warranty
$1,165
C
Mobile workstation, 14 in. Intel Core Ultra 7 155H, 32 GB, 1 TB NVMe SSD, NVIDIA RTX
500 Ada 4 GB, Windows 11 Pro, 3-yr onsite warranty
$1,980
D
Desktop memory kit, 32 GB (2 x 16 GB DDR4-2666 UDIMM). Fits OptiPlex 5060 and 7050.
Installed.
$185
E
Laptop memory, 16 GB (1 x 16 GB DDR4-3200 SODIMM). Fits Latitude 5420. Installed.
$95
F
NVIDIA T400 4 GB, low-profile bracket. Fits item B, OptiPlex 5060 and 7050. Installed.
$195
G
Windows 11 Pro in-place upgrade, on site, per PC. Covers backup image first. PC must
pass the Windows 11 compatibility check.
$85
H
New PC setup, on site, per PC. Join network, move user files and printers, wipe and recycle
the old one.
$150
Prices include delivery to Boonville and 8.75% Oneida County sales tax. New computers ship in about 10
business days. Memory and cards are in stock. On-site work is scheduled within a week of order. Terms net
30.
Core i7-7700 systems (OptiPlex 7050) are not on Microsoft's supported processor list for Windows 11, so
item G is not available for that machine.
Accepted by: ______________________________     Date: ______________
```

## export\_480a\_maps.py

[Open the file](inputs/export_480a_maps.py) · Python code, 2 KB

```
# export_480a_maps.py
# Exports one PDF per tract from the 480-a map book (Data Driven Pages)
# DA 11/2013, path change 3/2017, georef PDFs for Avenza 5/2019
# Run:  C:\Python27\ArcGIS10.8\python.exe export_480a_maps.py

import arcpy, os, sys, time

MXD    = r"F:\GIS\Maps\480a_book.mxd"
OUTDIR = r"F:\Plans\480a\PDF"

year = raw_input("Plan year (yyyy): ")
pick = raw_input("Tract numbers separated by commas, or ALL: ")

outyr = os.path.join(OUTDIR, year)
if not os.path.exists(outyr):
    os.mkdir(outyr)

mxd = arcpy.mapping.MapDocument(MXD)
df  = arcpy.mapping.ListDataFrames(mxd, "Layers")[0]
ddp = mxd.dataDrivenPages

# ortho off, it makes the PDFs huge
for lyr in arcpy.mapping.ListLayers(mxd, "", df):
    if lyr.name.startswith("Ortho"):
        lyr.visible = False

if pick.upper() == "ALL":
    tracts = None
else:
    tracts = [t.strip() for t in pick.split(",")]

n = 0
for pg in range(1, ddp.pageCount + 1):
    ddp.currentPageID = pg
    row   = ddp.pageRow
    tract = row.getValue("TRACT_NO")
    if tracts is not None and tract not in tracts:
        continue
    owner = row.getValue("OWNER")
    acres = row.getValue("CERT_AC")

    for el in arcpy.mapping.ListLayoutElements(mxd, "TEXT_ELEMENT"):
        if el.name == "txtTitle":
            el.text = "%s\nTract %s" % (owner, tract)
        elif el.name == "txtAcres":
            el.text = "%.1f certified acres" % acres
        elif el.name == "txtYear":
            el.text = "480-a Management Plan " + year

    # scale: round up to the next 100
    df.scale = (int(df.scale / 100) + 1) * 100
    arcpy.RefreshActiveView()

    pdf = os.path.join(outyr, "480a_%s_%s.pdf" % (tract, year))
    try:
        arcpy.mapping.ExportToPDF(mxd, pdf, "PAGE_LAYOUT", resolution=300,
                                  georef_info=True)
        n += 1
        print "  ok  ", tract, owner
    except Exception, e:
        print "  FAILED", tract, e

print "%d maps exported to %s" % (n, outyr)
del mxd
raw_input("Enter to close")
```

## license\_checkouts\_2025-07\_to\_2025-12.csv

[Open the file](inputs/license_checkouts_2025-07_to_2025-12.csv) · CSV table, 20 KB

| feature | user | host | checked\_out | checked\_in |
|---|---|---|---|---|
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-01 07:35:08 | 2025-07-01 10:46:23 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-01 11:52:33 | 2025-07-01 13:46:27 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-02 08:23:00 | 2025-07-02 10:24:11 |
| Viewer | rclark | KFA-WS03 | 2025-07-02 09:29:12 | 2025-07-02 11:16:45 |
| Viewer | mmejia | KFA-WS02 | 2025-07-02 12:16:37 | 2025-07-02 14:51:06 |
| Viewer | mmejia | KFA-WS02 | 2025-07-03 08:14:12 | 2025-07-03 10:42:14 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-03 08:14:21 | 2025-07-03 10:15:31 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-03 10:53:00 | 2025-07-03 13:13:27 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-08 08:08:57 | 2025-07-08 10:27:18 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-08 11:22:23 | 2025-07-08 13:22:00 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-09 08:14:37 | 2025-07-09 11:58:44 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-09 12:59:06 | 2025-07-09 15:23:44 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-10 08:39:30 | 2025-07-10 10:43:12 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-11 07:46:47 | 2025-07-11 09:37:04 |
| Viewer | mmejia | KFA-WS02 | 2025-07-11 08:13:05 | 2025-07-11 11:08:16 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-15 08:36:05 | 2025-07-15 11:51:37 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-15 12:55:09 | 2025-07-15 14:21:15 |
| Viewer | ncarroll | KFA-LT03 | 2025-07-16 09:20:13 | 2025-07-16 09:32:14 |
| Viewer | mmejia | KFA-WS02 | 2025-07-16 12:28:17 | 2025-07-16 15:10:12 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-17 08:04:18 | 2025-07-17 11:39:30 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-17 12:16:13 | 2025-07-17 14:58:41 |
| Viewer | gcastillo | KFA-LT01 | 2025-07-17 13:52:31 | 2025-07-17 14:40:53 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-18 07:41:07 | 2025-07-18 10:24:51 |
| Viewer | mmejia | KFA-WS02 | 2025-07-18 10:38:40 | 2025-07-18 12:30:11 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-18 11:09:07 | 2025-07-18 12:41:31 |
| Viewer | gcastillo | KFA-LT01 | 2025-07-21 07:37:21 | 2025-07-21 08:27:39 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-21 08:06:53 | 2025-07-21 11:30:46 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-21 12:18:12 | 2025-07-21 13:54:13 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-22 07:56:50 | 2025-07-22 10:36:30 |
| Viewer | kharris | KFA-LT02 | 2025-07-22 10:05:17 | 2025-07-22 10:11:23 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-22 11:20:06 | 2025-07-22 12:28:03 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-23 07:49:41 | 2025-07-23 11:18:01 |
| Spatial Analyst | dalvarado | KFA-WS01 | 2025-07-23 08:04:36 | 2025-07-23 09:13:55 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-23 12:05:06 | 2025-07-23 13:11:28 |
| Viewer | rclark | KFA-WS03 | 2025-07-23 12:51:31 | 2025-07-23 13:54:13 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-24 08:38:23 | 2025-07-24 12:07:53 |
| Viewer | gcastillo | KFA-LT01 | 2025-07-24 11:32:11 | 2025-07-24 12:57:01 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-24 13:00:05 | 2025-07-24 14:22:51 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-25 08:18:19 | 2025-07-25 11:51:16 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-25 12:59:28 | 2025-07-25 14:41:22 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-28 08:22:09 | 2025-07-28 12:07:03 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-28 13:08:17 | 2025-07-28 14:10:19 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-07-30 08:04:22 | 2025-07-30 10:49:39 |
| Viewer | mmejia | KFA-WS02 | 2025-07-30 11:37:57 | 2025-07-30 13:56:40 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-01 07:36:18 | 2025-08-01 09:32:48 |
| Spatial Analyst | dalvarado | KFA-WS01 | 2025-08-01 07:51:03 | 2025-08-01 08:45:45 |
| Viewer | mmejia | KFA-WS02 | 2025-08-01 08:54:43 | 2025-08-01 11:57:06 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-01 10:20:50 | 2025-08-01 13:02:04 |
| Viewer | gcastillo | KFA-LT01 | 2025-08-01 13:42:33 | 2025-08-01 15:31:00 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-04 07:46:13 | 2025-08-04 11:30:56 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-04 12:28:20 | 2025-08-04 15:14:08 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-05 08:02:18 | 2025-08-05 10:00:08 |
| Viewer | rclark | KFA-WS03 | 2025-08-05 08:24:21 | 2025-08-05 09:09:04 |
| Viewer | mmejia | KFA-WS02 | 2025-08-05 09:01:08 | 2025-08-05 11:35:07 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-05 11:04:35 | 2025-08-05 12:28:56 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-06 08:19:25 | 2025-08-06 11:53:08 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-06 12:34:18 | 2025-08-06 14:25:20 |
| Viewer | rclark | KFA-WS03 | 2025-08-07 08:18:52 | 2025-08-07 10:09:54 |
| ARC/INFO | dalvarado | KFA-WS01 | 2025-08-08 08:40:05 | 2025-08-08 11:30:47 |

… (244 more rows in the original file)

## stand\_acres.py

[Open the file](inputs/stand_acres.py) · Python code, 2 KB

```
# stand_acres.py
# Gross acres, stream buffer acres and net acres for every stand.
# Writes GIS_AC, BUF_AC, NET_AC back to STANDS and a csv for Minh.
# DA 2/2012. Needs the Advanced seat because of Erase.

import arcinfo          # grab Advanced before arcpy loads
import arcpy, csv, time

GDB    = r"F:\GIS\Data\Kayuta_Stands.mdb"
STANDS = GDB + r"\STANDS"
STREAM = GDB + r"\STREAMS"
CSVOUT = r"F:\Inventory\stand_acres.csv"

arcpy.env.workspace = GDB
arcpy.env.overwriteOutput = True

start = time.clock()

# 1. gross acres
arcpy.CalculateField_management(STANDS, "GIS_AC", "!shape.area@acres!", "PYTHON_9.3")

# 2. buffer streams (BUF_FT is 50 or 100 by stream class) and take it out
arcpy.Buffer_analysis(STREAM, "in_memory\\buf", "BUF_FT", "FULL", "ROUND", "ALL")
arcpy.Erase_analysis(STANDS, "in_memory\\buf", "in_memory\\net")

# 3. net acres by stand
net = {}
cur = arcpy.da.SearchCursor("in_memory\\net", ["STAND_ID", "SHAPE@"])
for sid, shp in cur:
    a = shp.getArea("PLANAR", "ACRES")
    if net.has_key(sid):
        net[sid] += a
    else:
        net[sid] = a
del cur

# 4. write back
out = open(CSVOUT, "wb")
w = csv.writer(out)
w.writerow(["STAND_ID", "GIS_AC", "BUF_AC", "NET_AC"])
cur = arcpy.da.UpdateCursor(STANDS, ["STAND_ID", "GIS_AC", "BUF_AC", "NET_AC"])
for row in cur:
    n = net.get(row[0], 0.0)
    row[2] = round(row[1] - n, 2)
    row[3] = round(n, 2)
    cur.updateRow(row)
    w.writerow(row)
del cur
out.close()

arcpy.Delete_management("in_memory\\buf")
arcpy.Delete_management("in_memory\\net")
print "Done, %d stands, %.0f sec" % (len(net), time.clock() - start)
```
