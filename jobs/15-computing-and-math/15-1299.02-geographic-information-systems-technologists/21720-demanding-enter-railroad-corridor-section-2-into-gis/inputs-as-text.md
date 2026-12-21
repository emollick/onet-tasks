# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-06-19\_begay\_field\_ties.eml

[Open the file](inputs/2026-06-19_begay_field_ties.eml) · email, 2 KB

```
From: Vernon Begay <vbegay@waterfordgradetrail.org>
To: Andrea Webb <awebb@waterfordgradetrail.org>
Cc: Henry Powell <hpowell@waterfordgradetrail.org>
Date: Fri, 19 Jun 2026 16:42:10 -0400
Subject: Section 2 field ties

Andrea,

Eight points shot Thursday, file attached: begay_ties_2026-06-18.csv. Point, north, east, elevation, description. State Plane PA North, NAD83(2011), US survey feet, NAVD88. Network RTK, two sessions on each point about three hours apart. They repeat within a tenth.

201  Cut stone at the west right-of-way line at the Hazen/Doolittle line. Solid, plumb, "R" on the track face. There is an old fence coming into it from the west.
202  Cut stone on the east side opposite 575+00. Same pattern as 201. In the brush, about a foot out of the ground.
203  Culvert 10.96. Middle of the barrel on the center of the grade. Shot the crown at both ends and meaned it.
204  Bridge 11.64, north bearing seat, center between the anchor bolts.
205  Cut stone on the east side opposite 640+00. Same pattern. In a concrete collar next to a driveway.
206  Bridge 12.38, north bearing seat, center between the anchor bolts.
207  Cut stone at the west right-of-way line at the Shields/Whitley line. Solid.
208  Culvert 13.11, middle of the barrel, same method as 203.

I looked for the stone at 609+00 and for anything at the old station grounds and found nothing. The rails and ties are gone the whole way, so there is no track to shoot. I did not go north of 540+00.

I have not worked these against the map. The rest of it is yours.

Vernon
```

## EWS\_ValMap\_V3\_sheets\_11-14\_16-17.pdf

[Open the file](inputs/EWS_ValMap_V3_sheets_11-14_16-17.pdf) · PDF, 2.0 MB

6 drawn or scanned pages (2,085 KB).

## begay\_ties\_2026-06-18.csv

[Open the file](inputs/begay_ties_2026-06-18.csv) · CSV table, 1 KB

| 201 | 670234.53 | 1351231.16 | 1186.42 | STONE RW W |
|---|---|---|---|---|
| 202 | 667620.30 | 1351283.57 | 1174.10 | STONE RW E |
| 203 | 667276.12 | 1351160.82 | 1169.85 | CULV 10.96 CL BBL |
| 204 | 664068.64 | 1352289.14 | 1161.33 | BR 11.64 CL N BRG SEAT |
| 205 | 661532.80 | 1353516.29 | 1166.71 | STONE RW E |
| 206 | 660520.30 | 1353384.35 | 1158.20 | BR 12.38 CL N BRG SEAT |
| 207 | 659776.83 | 1353326.02 | 1163.94 | STONE RW W |
| 208 | 656692.88 | 1353076.94 | 1171.58 | CULV 13.11 CL BBL |

## corridor\_entry\_standard\_v1.3.docx

[Open the file](inputs/corridor_entry_standard_v1.3.docx) · Word document, 38 KB

#### Corridor database: entry standard

Waterford Grade Trail Conservancy. Version 1.3, February 2026. Andrea Webb, with interest codes by Luz Jimenez.

##### 1. The file

wgt_corridor.gpkg is the working copy. Coordinates are NAD83 / Pennsylvania North, US survey feet (EPSG:2271). Section 1 (480+00 to 540+00) was loaded in 2023 and accepted. Section 2 is 540+00 to 690+00 and Section 3 is 690+00 to 742+10. Section limits are cut square to the center line.

Accepted sections are locked. Any change to one goes through Andrea first. The center line is meant to read as one line from section to section.

##### 2. Layers and fields

Dates are YYYY-MM-DD. Stations are text, as printed on the source, for example 556+40.0. Line feet (line_from, line_to, line_ft) are the running distance in feet from the start of the section along the center line, as chained. Leave a field null when the source is silent.

| **Layer**                 | **One record per**                                                                   | **Fields that need explaining**                                                                                                                                                                                                                                                                                                                                         |
|---------------------------|--------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| centerline (line)         | Tangent or curve                                                                     | seg_type TAN, CUR or DIG. src_bearing is the bearing on the source, grid_bearing is the bearing entered (both at the start of the segment). degree_d, delta, curve_dir (L/R) and radius_ft for curves, radius to 0.01 ft. Draw curves with a vertex at least every 10 ft.                                                                                               |
| row_parcel (polygon)      | Instrument by which the railroad took land or rights, or each gap with no instrument | Enter it as acquired, inside the section limits. Do not clip it for later sales. width_l_ft and width_r_ft are railroad left and right. ac_source is the acreage on the source. ac_gis is computed from the polygon, to 0.01. status is HELD, PART SOLD or SOLD. A parcel not on the railroad's schedule takes the number of the parcel it adjoins and the next letter. |
| row_disposition (polygon) | Sale or release by the railroad                                                      | parent_parcel is the parcel it came out of.                                                                                                                                                                                                                                                                                                                             |
| asset_pt (point)          | Register card                                                                        | type and status codes as on the cards. Load cards in the section only. loc_code S is placed from station and offset, G is field located, U is not placed (record entered, geometry left null, reason in remarks).                                                                                                                                                       |
| control_tie (point)       | Field tie                                                                            | Geometry is the field position. resid_ft is the distance from the field position to the same point computed from the entered line. used is Y or N.                                                                                                                                                                                                                      |

##### 3. Interest codes

From Luz: code what the instrument grants, in its own words, whatever it is captioned or indexed as. This is an index for finding files. It is not a title opinion.

| **Code** | **Use when**                                                                                                                       |
|----------|------------------------------------------------------------------------------------------------------------------------------------|
| FEE      | Land is granted (strip, piece, parcel of land). Words that only describe railroad use do not change the code. Put them in remarks. |
| FEEDET   | Land is granted, and the instrument says it ends or reverts if the use stops.                                                      |
| EASE     | A right, way, privilege or release is granted, and not the land.                                                                   |
| COND     | Taken by court proceeding.                                                                                                         |
| UNK      | No instrument found.                                                                                                               |

##### 4. Accuracy

Work entered by coordinate geometry should sit within 1.5 ft of good field ties. Adjoining parcels share their common line, with no gaps or overlaps. State Plane acreage is close enough for this database.

##### 5. Entry log

Every section comes with an entry log in Excel, so that someone else could rebuild the entry from the sources. It has the center line course by course with coordinates, the ties and residuals, the parcels with source acreage beside entered acreage, the decisions made and why, and anything left open. See that another person could follow it without asking you.

## structures\_occupancies\_register.xlsx

[Open the file](inputs/structures_occupancies_register.xlsx) · Excel workbook, 8 KB

**Sheet: Register**

| Waterford Grade Trail Conservancy: structures and occupancies, typed from the railroad card file |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cards were last posted about 1961. MP is the number on the card, miles from Erie. Typed by C. Schultz, March 2026. Blank means blank on the card. |   |   |   |   |   |   |   |   |   |   |   |   |
| Reg no. | Type | Description | Station | MP | Val. sheet | Side | Offset ft | Other party | Agreement | Agmt date | Status | Card note |
| A-101 | CULV | 24" C.I. pipe | 486+20 |   | V-3/10 | CL | 0 |   |   |   | In place | loaded w/ Sec 1 |
| A-102 | XING | Public crossing, Donation Rd (T-462) | 501+75 |   | V-3/10 | CL | 0 | Waterford Twp |   |   | In place |   |
| A-103 | CULV | 3x3 stone box | 518+40 | 9.82 | V-3/10 | CL | 0 |   |   |   | In place |   |
| A-104 | WIRE | Telephone, overhead | 527+10 |   | V-3/10 | CL | 0 | Mutual Telephone Co. | L-311 | 1909-06-01 | Cancelled | removed 1948 |
| A-105 | XING | Farm crossing | 536+65 |   | V-3/10 | CL | 0 | J. Carter |   |   | In place |   |
| A-106 | CULV | 18" C.I. pipe | 543+15 | 10.29 | V-3/11 | CL | 0 |   |   |   | In place |   |
| A-107 | XING | Farm crossing | 547+20 |   | V-3/11 | CL | 0 | A. Hazen |   |   | In place | planked |
| A-108 | WIRE | Electric, overhead, 2300 v. | 551+90 |   | V-3/11 | CL | 0 | Erie County Electric Co. | L-402 | 1915-08-16 | In force | now Penelec |
| A-109 | CULV | 2x3 stone box | 558+05 | 10.57 | V-3/11 | CL | 0 |   |   |   | In place | on curve |
| A-110 | SIGN | Whistle post | 562+30 |   | V-3/11 | R | 12 |   |   |   | Gone |   |
| A-111 | XING | Public crossing, Judson Rd (T-448) | 566+85 |   | V-3/11 | CL | 0 | Waterford Twp |   |   | In place | paved 1936 |
| A-112 | PIPE | 2" gas in 4" casing | 569+40 |   | V-3/11 | CL | 0 | Pennsylvania Gas Co. | L-588 | 1921-04-11 | In force |   |
| A-113 | CULV | 4x4 stone box | 578+62 | 10.96 | V-3/11 | CL | 0 |   |   |   | In place |   |
| A-114 | PIPE | 8" vitrified drain, outlet | 584+75 |   | V-3/12 | L | 30 | P. Garvey | L-097 | 1893-10-02 | In force |   |
| A-115 | BRDG | 14-ft stone arch | 589+90 | 11.17 | V-3/12 | CL | 0 |   |   |   | In place | under high fill |
| A-116 | SIGN | Milepost 11 (from Erie) | 580+80 | 11 | V-3/12 | R | 10 |   |   |   | In place | leaning |
| A-117 | BLDG | LeBoeuf station, frame 20x48 | 602+10 |   | V-3/12 | R | 46 |   |   |   | Gone | burned 1957 |
| A-118 | XING | Public crossing, Depot St | 600+20 |   | V-3/12 | CL | 0 | LeBoeuf Twp |   |   | In place |   |
| A-119 | WIRE | Telephone, overhead | 607+95 |   | V-3/12 | CL | 0 | Mutual Telephone Co. | L-355 | 1912-03-20 | Cancelled |   |
| A-120 | PIPE | 3/4" water service to station | 603+60 |   | V-3/12 | CL | 0 | W. S. Judson | L-101 | 1894-05-07 | Cancelled |   |
| A-121 | XING | Farm crossing | 614+05 |   |   | CL | 0 | H. Skelly | reserved in deed | 1881-06-25 | In place | D.B. 71 p. 402 |
| A-122 | BRDG | 18-ft I-beam on stone abuts, Trout Run | 614+52 | 11.64 | V-3/12 | CL | 0 |   |   |   | In place | N. bearing seat |
| A-123 | CULV | 30" C.I. pipe | 614+90 | 11.71 |   | CL | 0 |   |   |   | In place |   |
| A-124 | WIRE | Electric, overhead, 12 kv. | 615+75 |   |   | CL | 0 | Erie County Electric Co. | L-731 | 1931-09-08 | In force | now Penelec |
| A-125 | PIPE | 6" gas in 10" casing | 616+20 |   | V-3/13 | CL | 0 | Pennsylvania Gas Co. | L-702 | 1929-07-22 | In force | now National Fuel |
| A-126 | SIGN | Switch stand, S. end siding | 618+00 |   | V-3/13 | R | 8 |   |   |   | Gone |   |
| A-127 | CULV | 24" C.I. pipe | 626+35 | 11.92 | V-3/13 | CL | 0 |   |   |   | In place |   |
| A-128 | SIGN | Milepost 12 (from Erie) | 630+40 | 12 | V-3/13 | R | 10 |   |   |   | In place |   |
| A-129 | XING | Private crossing | 636+10 |   | V-3/13 | CL | 0 | F. J. Kahle | L-214 | 1907-04-02 | In force |   |
| A-130 | XING | Public crossing, Kahle Rd (T-439) | 646+80 |   | V-3/13 | CL | 0 | LeBoeuf Twp |   |   | In place |   |
| A-131 | BRDG | 32-ft deck girder, W. Br. LeBoeuf Cr. | 650+24 | 12.38 | V-3/13 | CL | 0 |   |   |   | In place | N. bearing seat |
| A-132 | CULV | 3x4 stone box | 656+90 | 12.5 | V-3/14 | CL | 0 |   |   |   | In place | on curve |
| A-133 | WIRE | Electric, overhead, 34.5 kv. | 663+35 |   | V-3/14 | CL | 0 | Pennsylvania Electric Co. | L-1044 | 1954-11-30 | In force |   |
| A-134 | XING | Farm crossing | 671+25 |   | V-3/14 | CL | 0 | C. M. Phelps |   |   | In place |   |
| A-135 | PIPE | 10" crude oil | 676+80 |   | V-3/14 | CL | 0 | National Transit Co. | L-166 | 1902-06-18 | Cancelled | line pulled 1961 |
| A-136 | SIGN | Milepost 13 (from Erie) | 683+20 | 13 | V-3/14 | R | 10 |   |   |   | Gone |   |
| A-137 | CULV | 3x3 stone box | 689+10 | 13.11 | V-3/14 | CL | 0 |   |   |   | In place |   |
| A-138 | XING | Public crossing, Waggoner Rd (T-431) | 693+45 |   | V-3/15 | CL | 0 | LeBoeuf Twp |   |   | In place |   |
| A-139 | CULV | 18" C.I. pipe | 704+20 | 13.4 | V-3/15 | CL | 0 |   |   |   | In place |   |
| A-140 | WIRE | Telephone, underground | 711+85 |   | V-3/15 | CL | 0 | Mutual Telephone Co. | L-790 | 1938-02-14 | In force |   |

## thompson\_abstract\_section2.docx

[Open the file](inputs/thompson_abstract_section2.docx) · Word document, 40 KB

#### Abstract of Instruments

Former Erie, Waterford & Southern Railway, Valuation Section 3, parcels 41 to 55  
Prepared for Waterford Grade Trail Conservancy, Erie, PA, attention Andrea Webb  
Olga Thompson, title abstractor. File 26-0417. Records searched to June 5, 2026

Instruments were read at the Erie County Recorder of Deeds and the Prothonotary. "D.B." is Deed Book and "R.B." is Record Book. Descriptions in quotation marks are copied from the record, including spelling. Railroad grantees are the Erie & Waterford Railroad Company (to 1902) and the Erie, Waterford & Southern Railway Company (after). Parcel numbers are the railroad's. This is an abstract and not an opinion of title.

**1. Parcel 46. Deed, April 19, 1881**

> D.B. 71, p. 266. Recorded April 23, 1881  
> Wm. Strong Judson to Erie & Waterford Railroad Co. \$210
>
> "…doth grant, bargain, sell and convey… all that certain strip of land situate in the Township of LeBoeuf, for the purposes of a railroad, sixty-six feet in width, being thirty-three feet on each side of the centre line of said Railroad as the same is located and staked, extending from the line of land of Patrick Garvey to the line of land of Hugh Skelly, a distance of eleven hundred and seventy feet, be the same more or less, containing one acre and one hundred and twenty-three perches. To have and to hold… to the said Company, its successors and assigns, forever."
>
> *Note: No words of reverter.*

**2. Parcel 41. Deed, May 3, 1881**

> D.B. 71, p. 318. Recorded May 7, 1881  
> Amos Hazen and Sarah, his wife, to Erie & Waterford Railroad Co. \$165
>
> "…grant, bargain, sell, release and confirm… a strip or piece of land four perches in width, two perches on each side of the centre line of the Railroad, from land of James Carter at Station five hundred and forty, Southwardly to land of John C. Doolittle, eight hundred and thirty feet… together with the hereditaments and appurtenances."
>
> *Note: General warranty.*

**3. Parcel 42. Deed, May 3, 1881**

> D.B. 71, p. 321. Recorded May 7, 1881  
> John C. Doolittle to Erie & Waterford Railroad Co. \$150
>
> "…for and in consideration… doth grant and convey unto the said Company, its successors and assigns, the right of way for the construction, maintenance and use of a Railroad through, over and across the lands of the said grantor, the said way to be four perches in width, two perches on each side of the centre line, from land of Amos Hazen to land of the heirs of Eliza Moorhead, eleven hundred and forty-five feet…"
>
> *Note: Captioned "Deed" in the record and indexed as a deed.*

**4. Parcel 44. Deed, June 11, 1881**

> D.B. 71, p. 377. Recorded June 14, 1881  
> Silas W. Brotherton, unmarried, to Erie & Waterford Railroad Co. \$240
>
> "…all that strip or parcel of land eighty-three feet in width, fifty feet thereof being on the Easterly side and thirty-three feet thereof on the Westerly side of the centre line of said Railroad, the greater width being for the ditch and waste bank, extending from land late of Eliza Moorhead Southwardly ten hundred and eighty feet to the line of land of Patrick Garvey, which said line bears North seventy-four degrees East and crosses the said centre line where the same bears South twelve and one half degrees West… containing two acres and nine perches."
>
> *Note: General warranty. No later instrument found changing the widths.*

**5. Parcel 45. Deed, June 11, 1881**

> D.B. 71, p. 380. Recorded June 14, 1881  
> Patrick Garvey and Honora, his wife, to Erie & Waterford Railroad Co. \$325
>
> "…a strip of land sixty-six feet in width, thirty-three feet on each side of the centre line, from the line of Silas W. Brotherton (North seventy-four degrees East) to the line of Wm. S. Judson, fifteen hundred and thirty feet, and also an additional width of twenty-seven feet along the Easterly side thereof for the slope of the embankment at the run, for a length of six hundred feet, between Stations 586 and 592… containing two acres and one hundred and nine perches."
>
> *Note: General warranty.*

**6. Parcel 47. Deed, June 25, 1881**

> D.B. 71, p. 402. Recorded July 2, 1881  
> Hugh Skelly and Margaret, his wife, to Erie & Waterford Railroad Co. \$90
>
> "…do grant and convey to the said Railroad Company the free and perpetual right and privilege of a way, sixty-six feet wide, thirty-three feet on either side of the centre line, over and across our farm, from the line of Wm. S. Judson to the line of Martha A. Vincent, six hundred feet, for the use of their Railroad… reserving to the grantors, their heirs and assigns, one farm crossing at grade near the Southerly end thereof."

**7. Parcel 53. Release, July 30, 1881**

> D.B. 72, p. 19. Recorded August 3, 1881  
> Benj. Whitley to Erie & Waterford Railroad Co. \$112
>
> "…do hereby remise, release and forever discharge the said Company of and from all damages by reason of the location and construction of its Railroad through my land, and do grant to it the right to enter upon and use for the said Railroad a width of sixty-six feet, thirty-three feet on each side of the centre line, for ten hundred and eighty feet from land of Orrin Shields to land of C. M. Phelps."

**8. Parcel 54. Quitclaim deed, August 6, 1881**

> D.B. 72, p. 33. Recorded August 10, 1881  
> Corinth M. Phelps, Daniel Phelps and Ada Phelps Rowe to Erie & Waterford Railroad Co. \$185
>
> "…remise, release and quit-claim… all our right, title, interest and claim in and to all that strip of land five perches in width, two and one half perches on each side of the centre line, from land of Benj. Whitley to land of Jerome Waggoner, ten hundred and sixty feet… to have and to hold the said premises… forever."
>
> *Note: Ada Phelps Rowe signed separately, acknowledged August 9, 1881.*

**9. Parcel 55. Deed, August 6, 1881**

> D.B. 72, p. 36. Recorded August 10, 1881  
> Jerome Waggoner and Lovina, his wife, to Erie & Waterford Railroad Co. \$230
>
> "…a strip of land four perches in width, two perches on each side of the centre line, from land of C. M. Phelps Southwardly through the land of the grantors, eighteen hundred and forty feet… containing two acres and one hundred and twenty-six perches."
>
> *Note: General warranty.*

**10. Parcel 43. Condemnation, confirmed February 27, 1882**

> Court of Common Pleas of Erie County, No. 61, February Term 1882  
> Erie & Waterford Railroad Co. v. Heirs of Eliza Moorhead
>
> Petition for viewers. The report of viewers describes "a width of sixty-six feet, being thirty-three feet on each side of the centre line as surveyed, for a distance of eleven hundred and forty-five feet." Damages assessed at \$340. Report confirmed absolutely. Docket entry: "money paid into Court, March 20, 1882."
>
> *Note: No deed from the heirs found, 1880 to 1920.*

**11. Parcel 46A. Deed, September 2, 1889**

> D.B. 94, p. 143. Recorded September 5, 1889  
> Wm. Strong Judson to Erie & Waterford Railroad Co. \$400
>
> "…all that certain piece or parcel of land for station grounds, Beginning at a post in the Westerly line of the right of way of said Railroad, thirty-three feet from the centre line thereof and opposite Station 600 and 50 feet; thence South fifty-seven degrees West, seven perches and ten links to a post; thence South twenty-eight and one half degrees East, thirty perches and five links to a stone; thence North sixty degrees East, nine perches and twenty links to the Westerly line of the right of way aforesaid; thence along the same Northwestwardly (the centre line of the Railroad there bearing North thirty-three degrees West), thirty perches and fifteen links to the place of beginning. Containing one acre and one hundred and one perches."
>
> *Note: General warranty.*

**12. Parcel 48. Deed, March 14, 1907**

> D.B. 163, p. 58. Recorded March 18, 1907  
> Martha A. Vincent, widow, to Erie, Waterford & Southern Railway Co. \$650
>
> "…all that strip of land one hundred feet in width, fifty feet on each side of the centre line of the Railway as revised, from the line of land of Hugh Skelly to the line of land of George Lindsley, thirteen hundred feet along said centre line… containing two and ninety-eight hundredths acres."
>
> *Note: General warranty.*

**13. Parcel 49. Deed, March 14, 1907**

> D.B. 163, p. 61. Recorded March 18, 1907  
> George Lindsley and Anna Lindsley to Erie, Waterford & Southern Railway Co. \$480
>
> "…a strip of land one hundred feet in width, fifty feet on each side of the centre line of the Railway as revised, from the line of Martha A. Vincent to the line of F. J. Kahle, nine hundred and forty feet… to have and to hold so long as the same shall be used and occupied for the purposes of a railway, and upon the abandonment of such use the said land shall revert to the grantors, their heirs and assigns."

**14. Parcel 50. Deed, April 2, 1907**

> D.B. 163, p. 109. Recorded April 4, 1907  
> F. J. Kahle to Erie, Waterford & Southern Railway Co. \$500
>
> "…a strip of land one hundred feet in width, fifty feet on each side of the centre line of the Railway as revised, beginning at the line of George Lindsley and extending Southwardly seven hundred and eighty feet… the Railway Company to provide one private crossing."
>
> *Note: General warranty.*

**15. Parcel 52. Executors' deed, May 20, 1907**

> D.B. 163, p. 204. Recorded May 24, 1907  
> Executors of Orrin Shields, deceased, to Erie, Waterford & Southern Railway Co. \$420
>
> "…all that strip of land sixty-six feet in width, thirty-three feet on each side of the centre line, for railway purposes, from a point in the centre line at Station 645 plus 15 to the line of Benj. Whitley, twelve hundred and forty-five feet…"
>
> *Note: No words of reverter.*

**16. Parcel 51. No instrument found**

> Grantor and grantee indexes searched from 1875 to 1930 under Kahle, Shields, Sharpe and both railroad names. The 780 feet in the Kahle deed and the 1,245 feet in the Shields deed leave 315 feet between them. The assessment rolls carry it as "R.R." from 1908.

**17. Not on schedule. Deed, October 6, 1924**

> D.B. 268, p. 77. Recorded October 9, 1924  
> Martha A. Vincent to Erie, Waterford & Southern Railway Co. \$75
>
> "…grants to the said Railway Company, its successors and assigns, the right to construct, maintain and use a side track and the appurtenances thereof, in, upon and over a strip thirty feet in width adjoining the Westerly line of the Company's present right of way of fifty feet, and extending from opposite Station 615 plus 30 to opposite Station 618 plus 00 of the Company's valuation survey, a distance of five hundred and ninety feet, containing forty-one hundredths of an acre."

**18. Out of 46A. Deed, November 17, 1953**

> D.B. 641, p. 212. Recorded November 20, 1953  
> Erie, Waterford & Southern Railway Co. to LeBoeuf Grange Milling Co. \$1,800
>
> "…all that portion of the former LeBoeuf station grounds lying Westerly of a line parallel with and fifty feet distant Westerly, at right angles, from the centre line of the main track, and Southerly of a line drawn at right angles to said centre line at Station 603 plus 00, being part of the same premises conveyed by Wm. Strong Judson by deed recorded in Deed Book 94, page 143. Containing seventy-seven hundredths of an acre, more or less."
>
> *Note: Special warranty. Now a farm supply lot, assessed to a private owner.*

**19. Various. Mortgage, July 1, 1912**

> Mortgage Book 88, p. 301  
> Erie, Waterford & Southern Railway Co. to Commonwealth Trust Co., trustee
>
> General mortgage on all railroad property. Satisfied of record January 12, 1946.

**20. Parcel 41 to 55. Quitclaim deed, August 21, 1998**

> R.B. 587, p. 1406. Recorded August 24, 1998  
> Lake Region Rail Properties, Inc. (successor by merger) to Waterford Grade Trail Conservancy. \$1
>
> "…all its right, title and interest in the abandoned line of railroad of the former Erie, Waterford & Southern Railway Company from Valuation Station 480+00 to Valuation Station 742+10, and all lands and rights acquired therefor, excepting thereout the premises conveyed to LeBoeuf Grange Milling Co. by deed recorded in Deed Book 641, page 212."
>
> *Note: No later conveyance out of the Conservancy found.*

## wgt\_corridor.gpkg

[Open the file](inputs/wgt_corridor.gpkg) · map data, 96 KB

**Table: centerline** (1 rows)

| fid | geom | section\_no | seq | seg\_type | sta\_from | sta\_to | line\_from | line\_to | src\_bearing | grid\_bearing | curve\_dir | degree\_d | delta | radius\_ft | seg\_len\_ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 1 | 1 | DIG | 480+00.0 | 540+00.0 | 0 | 6000 |   |   |   |   |   |   | 6001.5 |

… (more columns in the original file)

**Table: row\_parcel** (4 rows)

| fid | geom | parcel\_no | section\_no | grantor | instr\_kind | instr\_date | rec\_book | rec\_page | interest | sta\_from | sta\_to | line\_from | line\_to | width\_l\_ft | width\_r\_ft |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | 37 | 1 | Township of Waterford | Deed | 1881-04-02 | D.B. 71 | 212 | EASE | 480+00 | 491+80 | 0 | 1180 | 33 | 33 |
| 2 | (binary) | 38 | 1 | Robt. &amp; Jane Ensworth | Deed | 1881-04-12 | D.B. 71 | 240 | FEE | 491+80 | 506+35 | 1180 | 2635 | 33 | 33 |
| 3 | (binary) | 39 | 1 | Lucius Boyd | Deed | 1881-04-12 | D.B. 71 | 243 | FEE | 506+35 | 524+90 | 2635 | 4490 | 33 | 33 |
| 4 | (binary) | 40 | 1 | James Carter | Deed | 1881-05-03 | D.B. 71 | 315 | FEE | 524+90 | 540+00 | 4490 | 6000 | 33 | 33 |

… (more columns in the original file)

**Table: row\_disposition** (0 rows)

| fid | geom | disp\_no | section\_no | parent\_parcel | grantee | instr\_kind | instr\_date | rec\_book | rec\_page | ac\_source | ac\_gis | source | remarks | entered\_by | entered\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Table: asset\_pt** (5 rows)

| fid | geom | reg\_no | section\_no | asset\_type | descr | sta | line\_ft | side | offset\_ft | party | agmt\_no | agmt\_date | status | loc\_code | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | (binary) | A-101 | 1 | CULV | 24" C.I. pipe | 486+20 | 620 | CL | 0 |   |   |   | In place | S |   |
| 2 | (binary) | A-102 | 1 | XING | Public crossing, Donation Rd (T-462) | 501+75 | 2175 | CL | 0 | Waterford Twp |   |   | In place | S |   |
| 3 | (binary) | A-103 | 1 | CULV | 3x3 stone box | 518+40 | 3840 | CL | 0 |   |   |   | In place | S |   |
| 4 | (binary) | A-104 | 1 | WIRE | Telephone, overhead | 527+10 | 4710 | CL | 0 | Mutual Telephone Co. | L-311 | 1909-06-01 | Cancelled | S | removed 1948 |
| 5 | (binary) | A-105 | 1 | XING | Farm crossing | 536+65 | 5665 | CL | 0 | J. Carter |   |   | In place | S |   |

… (more columns in the original file)

**Table: control\_tie** (0 rows)

| fid | geom | pt\_no | section\_no | descr | sta | line\_ft | side | offset\_ft | elev\_ft | resid\_ft | used | source | remarks | entered\_by | entered\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Table: dom\_interest** (5 rows)

| fid | code | meaning |
|---|---|---|
| 1 | FEE | Land granted |
| 2 | FEEDET | Land granted, ends or reverts if use stops |
| 3 | EASE | Right, way, privilege or release |
| 4 | COND | Court taking |
| 5 | UNK | No instrument found |

**Table: dom\_loc\_code** (3 rows)

| fid | code | meaning |
|---|---|---|
| 1 | S | Placed from station and offset |
| 2 | G | Field located |
| 3 | U | Not placed |

**Table: dom\_method** (4 rows)

| fid | code | meaning |
|---|---|---|
| 1 | COGO | Coordinate geometry |
| 2 | DIG | Heads-up digitized |
| 3 | GPS | Field GPS |
| 4 | KEY | Keyed from document |

**Table: dom\_parcel\_status** (3 rows)

| fid | code | meaning |
|---|---|---|
| 1 | HELD | All held |
| 2 | PART SOLD | Part sold by railroad |
| 3 | SOLD | All sold by railroad |
