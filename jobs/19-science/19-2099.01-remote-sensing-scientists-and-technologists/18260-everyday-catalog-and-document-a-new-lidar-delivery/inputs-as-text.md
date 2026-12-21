# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RS-STD-04\_Cataloging\_and\_Metadata\_Rev6.docx

[Open the file](inputs/RS-STD-04_Cataloging_and_Metadata_Rev6.docx) · Word document, 41 KB

Revision 6, effective 2 January 2025. Owner: Jean Gomez, Manager, Remote Sensing and GIS. Replaces Rev 5 (March 2022).

#### 1. Scope

Every accepted remote sensing product gets one Dataset ID, one row in SRH_RS_Catalog.xlsx and one metadata record. A delivery with three products is three datasets. Supporting files (breaklines, tile index, flight lines, control, vendor report) are filed with the dataset they support and named in its metadata record. They do not get an ID or a row. Breaklines go with the DEM.

#### 2. Dataset IDs

SITE-YYYY-PRD-NN. SITE and PRD are in the catalog (Sites and Codes tabs). YYYY is the year of collection. NN is the next number not yet used for that site, year and product. An ID is never reused, including IDs of pilot and retired datasets.

#### 3. Catalog row

| **Column**                   | **Rule**                                                                                                                                                |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Title                        | Station, year, product name from the Codes tab, resolution. Same wording as the title in the metadata record.                                           |
| Collection Start / End       | First and last day the sensor flew for that product. Lidar and imagery from one contract often differ.                                                  |
| Source / Vendor, PO, Sensor  | As in the vendor report. Sensor is the instrument that made the product; a DEM carries the lidar sensor.                                                |
| Horizontal CRS, EPSG         | From the file headers, not from the report.                                                                                                             |
| Vertical Datum, Geoid        | n/a for orthoimagery.                                                                                                                                   |
| Resolution                   | Cell size in feet for rasters. Aggregate nominal pulse density, pls/m², for point clouds.                                                               |
| File Count, Size GB          | Data tiles only, from the vendor manifest. 1 GB = 1,000,000,000 bytes, one decimal.                                                                     |
| West, East, South, North     | Outer limits of that product's own tiles, NAD83 decimal degrees, four places.                                                                           |
| Storage Path                 | \\srh-nas02\rsarchive\SITE\YYYY\Dataset ID\\                                                                                                            |
| Access                       | See section 5.                                                                                                                                          |
| Retention Review             | 31 December of the collection end year plus the period on the Codes tab.                                                                                |
| Status, Status Date          | See section 4. Status Date is the day we accepted the dataset. For a dataset that is superseded or retired, it is the day its replacement was accepted. |
| Supersedes, Superseded By    | Dataset IDs, both directions. Separate several IDs with a semicolon.                                                                                    |
| Metadata File, Metadata Date | Dataset ID plus .xml, and the day the record was finished.                                                                                              |
| Entered By, Notes            | Initials. Keep notes to a few words.                                                                                                                    |

#### 4. Status

| **Status**  | **Use**                                                                                                                                                                                                                                                             |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Active      | Accepted and current.                                                                                                                                                                                                                                               |
| Provisional | Pilot or partial delivery, logged so people can find it. Not for engineering use. No metadata record.                                                                                                                                                               |
| Superseded  | Replaced by a newer dataset of the same site and product whose footprint contains the whole of the old one, at equal or better resolution (smaller cell, or higher pulse density). All three conditions must hold. If one does not, the older dataset stays Active. |
| Retired     | A pilot whose final delivery has been accepted. The final dataset lists it under Supersedes.                                                                                                                                                                        |

Compare footprints using the catalog limits. Superseded and retired rows stay in the catalog with their original retention date and path. Their metadata records are not edited.

#### 5. Access

- Public: obtained from a public source and not altered by us.

- Restricted: footprint takes in a station dam (coordinates on the Sites tab), and the product is a point cloud or has a cell size of 3 ft or finer.

- Internal: everything else.

#### 6. Retention

Periods are on the Codes tab. The review decides whether to keep the data; nothing is deleted by date alone.

#### 7. Metadata record

FGDC Content Standard for Digital Geospatial Metadata, FGDC-STD-001-1998, as XML. UTF-8, well formed, standard short tag names, elements in the order the standard gives. One file per dataset, named Dataset ID.xml. SLG-2018-DEM-01.xml is a good pattern. House requirements by section:

| **Section**                 | **Required content**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Identification            | Originators: the vendor and Soucook River Hydro, LLC. Publication date is our acceptance date. Dataset ID goes in edition. Abstract states product, place, dates, resolution, tile count, area, CRS and units. Supplemental information gives the PO, the pool level at acquisition, supporting files and companion datasets. Bounding coordinates match the catalog. Theme keywords include the ISO topic categories that fit the product, and the SRH product code. Place keywords include state, county, towns, river and site code. Native environment gives the file format. Each superseded or retired dataset gets a cross reference. |
| 2 Data quality              | Logical consistency and completeness, with known voids or limits. Positional accuracy as in section 8. Lineage: a source entry for each input (including our check points) and dated process steps for acquisition, each main processing stage, any rework or redelivery, and our check and acceptance. Cloud cover for imagery.                                                                                                                                                                                                                                                                                                             |
| 3 Spatial data organization | Raster: grid cell or pixel, rows, columns and bands per tile. Point cloud: object type and total point count.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 4 Spatial reference         | State Plane zone 2800 with projection parameters, horizontal resolution, horizontal datum and ellipsoid. Vertical datum with geoid model for elevation products. Orthoimagery has no vertical section.                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 5 Entity and attribute      | DEM: what the cell value is, its unit and the nodata value. Orthoimagery: band order and bit depth. Point cloud: LAS version, point format and every classification code used, with its meaning.                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 6 Distribution              | Contact, Dataset ID, liability statement, format, tile count, transfer size in MB, path.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 7 Metadata reference        | Date finished, contact, standard name and version.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

Contact for every contact block: Jean Gomez, Manager, Remote Sensing and GIS, 410 Canal Street, Suite 300, Manchester, NH 03101, 603-555-0142, rsdata@soucookhydro.com.

Fixed wording, to be used as is:

**Access constraints, Restricted data:** Restricted. Contains Critical Energy/Electric Infrastructure Information (CEII). Release outside Soucook River Hydro requires a signed non-disclosure agreement and approval by the Remote Sensing and GIS Manager.

**Use constraints:** For planning, engineering screening and monitoring by Soucook River Hydro and its authorized consultants. Not a substitute for a ground survey for design, construction or boundary determination. Users must read the accuracy statement in this record before use and cite the Dataset ID.

**Distribution liability:** Soucook River Hydro, LLC provides these data as is, without warranty of any kind, and accepts no liability for their use beyond the purpose stated in this record.

#### 8. Accuracy

Positional accuracy comes from our own check points, which the vendor does not see. Vendor results may be mentioned in the text but never replace ours. Test each product by itself: the point cloud from the TIN elevation, the DEM from the grid elevation.

| **Measure**         | **How**                                                                                                      |
|---------------------|--------------------------------------------------------------------------------------------------------------|
| RMSEz               | Product elevation minus surveyed elevation, class NVA points.                                                |
| NVA                 | 1.96 x RMSEz, 95% confidence level.                                                                          |
| VVA                 | 95th percentile of the absolute errors, class VVA points, interpolated between ranks (Excel PERCENTILE.INC). |
| RMSEx, RMSEy, RMSEr | Orthoimagery. Photo-identifiable points only. RMSEr is the root of the sum of squares of RMSEx and RMSEy.    |
| Horizontal accuracy | 1.7308 x RMSEr, 95% confidence level.                                                                        |

The numeric value elements are in meters, three decimals (1 US survey ft = 0.3048006 m). vertaccv holds NVA and horizpav holds horizontal accuracy at 95%. The report text gives RMSE and the 95% figures in both meters and feet, the number of points in each class and the survey dates. For lidar products the horizontal text quotes the vendor's reported figure and says it was not tested.

#### 9. Change Log

One line for each catalog row added or changed: date, initials, Dataset ID, what changed.

## SLG-2018-DEM-01.xml

[Open the file](inputs/SLG-2018-DEM-01.xml) · XML, 13 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Eastmount Geospatial</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20180928</pubdate>
        <title>Stark Ledge 2018 Bare-Earth DEM, 3 ft</title>
        <edition>SLG-2018-DEM-01</edition>
        <geoform>raster digital data</geoform>
        <pubinfo>
          <pubplace>Manchester, NH</pubplace>
          <publish>Soucook River Hydro, LLC</publish>
        </pubinfo>
        <onlink>\\srh-nas02\rsarchive\SLG\2018\SLG-2018-DEM-01\</onlink>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Hydro-flattened bare-earth digital elevation model of the Stark Ledge Project on the Contoocook River, Hopkinton and Henniker, New Hampshire. Interpolated at a 3-foot cell size from ground-classified lidar returns collected 27 to 29 April 2018. Delivered as 34 GeoTIFF tiles, 3,000 ft by 3,000 ft, covering 11.0 square miles: the project pool, both shorelines, the dam and 1,500 ft of tailwater. Elevations are NAVD88 in US survey feet, GEOID12B.</abstract>
      <purpose>Base terrain for shoreline management, flowage easement review and dam-break inundation modeling at Stark Ledge.</purpose>
      <supplinf>Collected under SRH-18-0251 with the Bog Mill and Mast Yard Road projects. Pool held at 371.8 ft NAVD88 during acquisition. Breaklines used for hydro-flattening (2D polygons for the pool and for streams over 100 ft wide) are filed with this dataset as stark18_breaklines.gdb. Companion datasets: SLG-2018-LPC-01, SLG-2018-ORT-01.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20180427</begdate>
          <enddate>20180429</enddate>
        </rngdates>
      </timeinfo>
      <current>ground condition</current>
    </timeperd>
    <status>
      <progress>Complete</progress>
      <update>None planned</update>
    </status>
    <spdom>
      <bounding>
        <westbc>-71.8190</westbc>
        <eastbc>-71.7245</eastbc>
        <northbc>43.2240</northbc>
        <southbc>43.1690</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>elevation</themekey>
        <themekey>inlandWaters</themekey>
      </theme>
      <theme>
        <themekt>SRH product code</themekt>
        <themekey>DEM</themekey>
      </theme>
      <theme>
        <themekt>None</themekt>
        <themekey>lidar</themekey>
        <themekey>bare earth</themekey>
        <themekey>digital elevation model</themekey>
        <themekey>hydro-flattened</themekey>
      </theme>
      <place>
        <placekt>Geographic Names Information System</placekt>
        <placekey>New Hampshire</placekey>
        <placekey>Merrimack County</placekey>
        <placekey>Hopkinton</placekey>
        <placekey>Henniker</placekey>
        <placekey>Contoocook River</placekey>
      </place>
      <place>
        <placekt>SRH site code</placekt>
        <placekey>SLG</placekey>
      </place>
    </keywords>
    <accconst>Restricted. Contains Critical Energy/Electric Infrastructure Information (CEII). Release outside Soucook River Hydro requires a signed non-disclosure agreement and approval by the Remote Sensing and GIS Manager.</accconst>
    <useconst>For planning, engineering screening and monitoring by Soucook River Hydro and its authorized consultants. Not a substitute for a ground survey for design, construction or boundary determination. Users must read the accuracy statement in this record before use and cite the Dataset ID.</useconst>
    <ptcontac>
      <cntinfo>
        <cntorgp>
          <cntorg>Soucook River Hydro, LLC</cntorg>
          <cntper>Jean Gomez</cntper>
        </cntorgp>
        <cntpos>Manager, Remote Sensing and GIS</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>410 Canal Street, Suite 300</address>
          <city>Manchester</city>
          <state>NH</state>
          <postal>03101</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>603-555-0142</cntvoice>
        <cntemail>rsdata@soucookhydro.com</cntemail>
      </cntinfo>
    </ptcontac>
    <datacred>Eastmount Geospatial, Portland, ME (acquisition and processing). Check points by Soucook River Hydro survey crew.</datacred>
    <native>GeoTIFF, 32-bit floating point; ArcGIS Desktop 10.6</native>
    <crossref>
      <citeinfo>
        <origin>State of New Hampshire, NH GRANIT</origin>
        <pubdate>2011</pubdate>
        <title>Stark Ledge 2011 Bare-Earth DEM, 6 ft (SLG-2011-DEM-01), superseded by this dataset</title>
        <geoform>raster digital data</geoform>
      </citeinfo>
    </crossref>
  </idinfo>
  <dataqual>
    <attracc>
      <attraccr>Cell values are elevations; their accuracy is given under Vertical Positional Accuracy.</attraccr>
    </attracc>
    <logic>Tiles are edge-matched with no gaps or overlaps. All 34 tiles share one origin, cell size, data type and nodata value (-9999). Water surfaces are flat bank to bank and step downstream. No negative or spike cells remain inside the tile footprint.</logic>
    <complete>Complete for the 34-tile footprint. No voids other than cells outside the tile scheme. Bridges are removed; culverts and the dam are retained as ground.</complete>
    <posacc>
      <horizpa>
        <horizpar>Not tested on this product. Lidar horizontal accuracy reported by the vendor, from flying height and GNSS/IMU error: 0.33 m (1.08 ft) RMSEr.</horizpar>
      </horizpa>
      <vertacc>
        <vertaccr>Tested by Soucook River Hydro against 21 non-vegetated and 11 vegetated check points surveyed by RTK GNSS on 8 and 9 May 2018 and withheld from the vendor. Non-vegetated: RMSEz 0.075 m (0.245 ft), NVA 0.146 m (0.480 ft) at the 95% confidence level. Vegetated: VVA 0.231 m (0.758 ft) at the 95th percentile.</vertaccr>
        <qvertpa>
          <vertaccv>0.146</vertaccv>
          <vertacce>NVA at the 95% confidence level, 1.96 x RMSEz, 21 check points, meters</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Eastmount Geospatial</origin>
            <pubdate>20180921</pubdate>
            <title>Stark Ledge, Bog Mill and Mast Yard Road 2018 lidar, classified point cloud</title>
            <geoform>lidar point cloud</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20180427</begdate>
              <enddate>20180429</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SLG-2018-LPC-01</srccitea>
        <srccontr>Ground-classified (class 2) returns used as the elevation source.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Soucook River Hydro, LLC</origin>
            <pubdate>20180511</pubdate>
            <title>Stark Ledge 2018 survey check points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20180508</begdate>
              <enddate>20180509</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SRH check points 2018</srccitea>
        <srccontr>Independent test of vertical accuracy.</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>Lidar acquired with a Leica ALS80-HP from 6,900 ft above ground, leaf-off and snow-free, 50 percent sidelap, aggregate nominal pulse density 3.4 pulses per square meter.</procdesc>
        <procdate>20180429</procdate>
      </procstep>
      <procstep>
        <procdesc>Trajectories post-processed, swaths calibrated and adjusted to 9 ground control points. Returns classified to ASPRS classes 1, 2, 7, 9, 10 and 17 by automated routine and manual edit.</procdesc>
        <srcused>SLG-2018-LPC-01</srcused>
        <procdate>20180720</procdate>
      </procstep>
      <procstep>
        <procdesc>Breaklines compiled for the pool and for streams over 100 ft wide. Class 2 returns and breaklines triangulated and sampled to a 3 ft grid; bridges removed. Tiles written as 32-bit GeoTIFF.</procdesc>
        <srcused>SLG-2018-LPC-01</srcused>
        <procdate>20180831</procdate>
      </procstep>
      <procstep>
        <procdesc>Checked by Soucook River Hydro for tile coverage, edge match, hydro-flattening and header values, and tested against survey check points. Accepted without rework.</procdesc>
        <srcused>SRH check points 2018</srcused>
        <procdate>20180928</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Raster</direct>
    <rastinfo>
      <rasttype>Grid Cell</rasttype>
      <rowcount>1000</rowcount>
      <colcount>1000</colcount>
      <vrtcount>1</vrtcount>
    </rastinfo>
  </spdoinfo>
  <spref>
    <horizsys>
      <planar>
        <gridsys>
          <gridsysn>State Plane Coordinate System 1983</gridsysn>
          <spcs>
            <spcszone>2800</spcszone>
            <transmer>
              <sfctrmer>0.999966667</sfctrmer>
              <longcm>-71.666667</longcm>
              <latprjo>42.500000</latprjo>
              <feast>984250.000</feast>
              <fnorth>0.000</fnorth>
            </transmer>
          </spcs>
        </gridsys>
        <planci>
          <plance>row and column</plance>
          <coordrep>
            <absres>3.0</absres>
            <ordres>3.0</ordres>
          </coordrep>
          <plandu>survey feet</plandu>
        </planci>
      </planar>
      <geodetic>
        <horizdn>NAD83 (2011) epoch 2010.00, EPSG 6525</horizdn>
        <ellips>Geodetic Reference System 80</ellips>
        <semiaxis>6378137.0</semiaxis>
        <denflat>298.257222101</denflat>
      </geodetic>
    </horizsys>
    <vertdef>
      <altsys>
        <altdatum>North American Vertical Datum of 1988, GEOID12B</altdatum>
        <altres>0.01</altres>
        <altunits>survey feet</altunits>
        <altenc>Explicit elevation coordinate included with horizontal coordinates</altenc>
      </altsys>
    </vertdef>
  </spref>
  <eainfo>
    <overview>
      <eaover>Single band, 32-bit floating point. Cell value is bare-earth elevation in US survey feet, NAVD88. Nodata is -9999.</eaover>
      <eadetcit>RS-STD-04, Soucook River Hydro</eadetcit>
    </overview>
  </eainfo>
  <distinfo>
    <distrib>
      <cntinfo>
        <cntorgp>
          <cntorg>Soucook River Hydro, LLC</cntorg>
          <cntper>Jean Gomez</cntper>
        </cntorgp>
        <cntpos>Manager, Remote Sensing and GIS</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>410 Canal Street, Suite 300</address>
          <city>Manchester</city>
          <state>NH</state>
          <postal>03101</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>603-555-0142</cntvoice>
        <cntemail>rsdata@soucookhydro.com</cntemail>
      </cntinfo>
    </distrib>
    <resdesc>SLG-2018-DEM-01</resdesc>
    <distliab>Soucook River Hydro, LLC provides these data as is, without warranty of any kind, and accepts no liability for their use beyond the purpose stated in this record.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>GeoTIFF</formname>
          <formcont>34 tiles, 3,000 ft by 3,000 ft</formcont>
          <transize>136</transize>
        </digtinfo>
        <digtopt>
          <onlinopt>
            <computer>
              <networka>
                <networkr>\\srh-nas02\rsarchive\SLG\2018\SLG-2018-DEM-01\</networkr>
              </networka>
            </computer>

… (the rest is in the original file)
```

## SLG2026\_Final\_Project\_Report.pdf

[Open the file](inputs/SLG2026_Final_Project_Report.pdf) · PDF, 181 KB

```
--- page 1 of 7 ---
Mink Brook Aerial Surveys, Inc.
14 Evans Drive, Lebanon, NH 03766
Final Project Report
Stark Ledge Project, Contoocook River
2026 Lidar, Bare-Earth DEM and Orthoimagery
Item
Detail
Client
Soucook River Hydro, LLC, Manchester, NH
Client PO
SRH-26-0417
MBAS project
26-031
Report
Rev 1, 6 October 2026 (Rev 0 issued 22 September 2026)
Prepared by
Peter Kealoha, CP, Project Manager

--- page 2 of 7 ---
MBAS 26-031  Stark Ledge Final Project Report, Rev 1
Page 2
1. Project summary
Mink Brook Aerial Surveys (MBAS) collected leaf-off lidar and four-band imagery over the Stark Ledge Project
in April 2026. Lidar covers 50 tiles (11.2 sq mi): the project pool, both shorelines to about 3,900 ft from the river
centerline, the dam and the upper tailwater. Orthoimagery covers the 24 tiles (5.4 sq mi) that touch the pool
and its near shoreline. The lidar is larger because the client also uses it for inundation modeling. All tiles are
2,500 ft by 2,500 ft and delivered full, with no clipping.
Table 1. Project parameters
Parameter
Value
Horizontal reference
NAD83(2011) epoch 2010.00, New Hampshire State Plane, US survey feet
Vertical reference
NAVD88, GEOID18, US survey feet
Point cloud
LAS 1.4, point format 6, LAZ compressed, adjusted standard GPS time
Lidar quality level
QL1. Aggregate nominal pulse density (ANPD) 13.9 pls/m², nominal pulse spacing 0.27 m
DEM
2 ft cell, 32-bit float GeoTIFF, hydro-flattened
Orthoimagery
0.25 ft pixel, 4-band, 8-bit GeoTIFF
Ground conditions
Leaf-off, snow-free, no ice. Pool 371.5 ft NAVD88 on all flight days (station log)
Figure 1. Tile layout. Tile names give the southwest corner in hundreds of feet, easting then northing.

--- page 3 of 7 ---
MBAS 26-031  Stark Ledge Final Project Report, Rev 1
Page 3
2. Acquisition
2.1 Lidar
Aircraft: Cessna 208B Grand Caravan, N417MB. Base: Concord Municipal (KCON). Lift 1 ended early when
the ceiling came down; Lift 2 finished the block two days later.
Table 2. Lidar acquisition parameters
Parameter
Value
Sensor
RIEGL VQ-1560 II-S, 1064 nm
Flying height
5,200 ft above ground
Ground speed
130 kt
Pulse rate
2 x 540 kHz
Field of view
58 degrees
Sidelap
55 percent
Lines
7 block lines, 2 cross lines
Table 3. Lidar flight log
Lift
Date
Lines
UTC start
UTC end
Conditions
1
14 Apr 2026
101-104, 201
13:52
15:07
Overcast above 7,000 ft, wind NW 8 kt
2
16 Apr 2026
105-107, 202
12:41
13:49
Clear, wind calm
2.2 Imagery
Flown as a separate mission at 6,000 ft above ground, near midday, 60 percent forward overlap and 30 percent
sidelap. Native ground sample distance 0.25 ft. Two lines were repeated on 21 April because of cloud shadow
on 16 April.
Table 4. Imagery flight log. Camera: Phase One iXM-RS 4-Band (RGB and NIR).
Mission
Date
Lines
UTC start
UTC end
Sun angle
Conditions
I-1
16 Apr 2026
301-306
15:48
16:36
54-57 deg
Clear, small cumulus
from 16:20
I-2
21 Apr 2026
304, 305 (repeat)
16:12
16:31
58-59 deg
Clear
2.3 Ground control
MBAS set 12 ground control points by static and network RTK GNSS on 9 and 10 April 2026, tied to the CORS
network and NAVD88 through GEOID18. Control was used for calibration and aerotriangulation only.
Coordinates are in Appendix A.
3. Lidar processing
Trajectories were post-processed in POSPac MMS 8.9. Swaths were extracted in RiPROCESS 1.9 and
adjusted to each other and to control; median swath-to-swath difference in overlap is 0.07 ft (2.1 cm) RMSDz
against a limit of 8 cm. Calibration was finished on 30 April 2026. Classification used TerraScan routines
followed by a manual edit of every tile, finished on 10 July 2026.

--- page 4 of 7 ---
MBAS 26-031  Stark Ledge Final Project Report, Rev 1
Page 4
Table 5. Point classes in the delivered files
Class
Meaning
Points
Percent
1
Processed, unclassified
376,657,875
61.05
2
Ground
226,488,298
36.71
7
Low noise
370,179
0.06
9
Water
8,822,616
1.43
17
Bridge deck
67,866
0.01
18
High noise
678,662
0.11
20
Ignored ground, within 2 ft of a breakline
3,880,721
0.63
Total
616,966,217
100.00
Overlap and withheld points carry the LAS flags and stay in the files. Mean density over the block, all returns, is
21.3 points per square meter. There are few returns from open water at 1064 nm, so the pool surface is sparse
or empty in the point cloud. Apart from the pool there are no voids larger than 4 x ANPS squared. Ground is
thin under dense softwood on the south shore in tiles 09500_02450 and 09525_02475.
4. Breaklines and DEM
Two-dimensional breaklines were drawn for the pool and for streams wider than 100 ft. Water surfaces are flat
bank to bank and step down in the direction of flow. The DEM was made by triangulating class 2 points with the
breaklines and sampling to a 2 ft grid (1,250 rows by 1,250 columns per tile). Class 20 points were left out.
Bridges are removed; the dam and culverts are kept as ground. Nodata is -999999. The DEM was finished on
14 August 2026.
5. Orthoimagery
Aerotriangulation was run in Inpho MATCH-AT with the 12 control points (sigma naught 2.6 micrometers).
Frames were rectified to the 2026 bare-earth DEM in OrthoMaster and mosaicked and color balanced in
OrthoVista. Elevated objects such as the Depot Road bridge deck were corrected by hand; other tall structures
and trees show normal lean. Band order is red, green, blue, near infrared. There is no cloud in the mosaic; light
haze shadow remains along the north edge of tile 09600_02550. The mosaic was finished on 21 August 2026.
6. Vendor accuracy tests
MBAS tested its products against 30 non-vegetated and 20 vegetated points surveyed on 21 to 23 April 2026,
none used in processing. The client holds its own points and tests separately.
Table 6. Vendor results
Product
Measure
Points
Result
Point cloud
RMSEz, non-vegetated
30
0.086 ft (2.6 cm)
Point cloud
NVA, 95% confidence
30
0.168 ft (5.1 cm)
Point cloud
VVA, 95th percentile
20
0.253 ft (7.7 cm)
DEM
RMSEz, non-vegetated
30
0.094 ft (2.9 cm)
DEM
NVA, 95% confidence
30
0.184 ft (5.6 cm)
DEM
VVA, 95th percentile
20
0.240 ft (7.3 cm)
Orthoimagery
RMSEx / RMSEy
20
0.119 ft / 0.141 ft
Orthoimagery
RMSEr
20
0.184 ft (5.6 cm)

--- page 5 of 7 ---
MBAS 26-031  Stark Ledge Final Project Report, Rev 1
Page 5
Figure 2. Vertical differences at the vendor check points.
Lidar horizontal accuracy, calculated from flying height and GNSS/IMU error, is 0.43 ft (0.13 m) RMSEr. It was
not tested in the field.
7. Deliveries
Table 7. Delivery log
Delivery
Date delivered
Contents
Pilot
12 Jun 2026
4 tiles of each product at the dam, for format review
DEL-01
24 Sep 2026
50 LAZ, 50 DEM and 24 ortho tiles; breaklines; tile index; flight lines; control;
report Rev 0
DEL-02
6 Oct 2026
3 replacement DEM tiles (09550_02525, 09575_02500, 09575_02525); report
Rev 1
DEL-02: the client found part of the Depot Road bridge deck left in the DEM. The deck points were already in
class 17 in the delivered LAZ, but these three tiles had been built from an earlier classification. MBAS rebuilt
the surface on 5 October 2026 and reissued the three DEM tiles. No LAZ or ortho tile changed.
8. Certification
The work was done under my direction and meets the requirements of SRH-26-0417.
Peter Kealoha, Certified Photogrammetrist
Mink Brook Aerial Surveys, Inc.
6 October 2026

--- page 6 of 7 ---
MBAS 26-031  Stark Ledge Final Project Report, Rev 1
Page 6
Appendix A. Ground control
Point
Easting, ft
Northing, ft
Elevation, ft
dz after fit, ft
GC01
955269.69
251026.21
382.99
-0.02
GC02
957688.17
256257.98
432.59
+0.04
GC03
944083.74
251148.92
492.54
+0.03
GC04
961642.23
252718.45
452.81
+0.08
GC05
949307.32
245385.37
455.04
+0.00
GC06
958646.35
259645.50
484.88
-0.07
GC07
953038.63
253571.80
442.42
+0.10
GC08
943462.82
244823.99
484.60
+0.05
GC09
954489.67
247588.68
465.43
-0.05
GC10
964400.07
253692.61
477.13
+0.07
GC11
969133.40
256040.99
518.10
+0.00
GC12
948527.95
251360.89
453.98
-0.09
Appendix B. Vendor check point differences
Feet, product minus survey
NVA
LAZ dz
DEM dz
NVA
LAZ dz
DEM dz
VVA
LAZ dz
DEM dz
A01
-0.07
-0.13
A16
-0.16
-0.16
B01
+0.23
+0.19
A02
-0.12
-0.12
A17
+0.00
+0.00
B02
+0.23
+0.18
A03
-0.01
-0.02
A18
-0.10
-0.20
B03
+0.01
+0.05
A04
+0.05
+0.04
A19
-0.05
-0.06
B04
+0.09
+0.05
A05
+0.12
+0.07
A20
-0.04
-0.05
B05
+0.30
+0.25
A06
+0.02
+0.00
A21
-0.06
-0.01
B06
+0.04
+0.10
A07
-0.04
-0.10
A22
+0.06
+0.01
B07
+0.13
+0.08
A08
-0.07
-0.13
A23
+0.00
+0.04
B08
+0.10
+0.10
A09
+0.08
+0.09
A24
-0.05
-0.10
B09
+0.19
+0.21
A10
+0.17
+0.11
A25
+0.05
+0.03
B10
+0.05
+0.04
A11
+0.04
+0.10
A26
+0.09
+0.05
B11
+0.08
+0.09
A12
-0.11
-0.08
A27
-0.15
-0.08
B12
+0.14
+0.24
A13
-0.08
-0.18
A28
-0.02
+0.01
B13
+0.12
+0.10
A14
+0.17
+0.18
A29
-0.09
+0.04
B14
-0.03
-0.09
A15
+0.03
-0.03
A30
-0.01
+0.03
B15
+0.23
+0.14
B16
-0.09
-0.09
B17
-0.08
-0.08
B18
-0.09
-0.06
B19
+0.25
+0.24
B20
+0.05
+0.04

--- page 7 of 7 ---
MBAS 26-031  Stark Ledge Final Project Report, Rev 1
Page 7
Orthoimagery, feet
Point
dE
dN
Point
dE
dN
H01
-0.11
-0.08
H11
+0.28
-0.18
H02
+0.02
-0.06
H12
+0.04
-0.05
H03
+0.02
+0.29
H13
-0.16
-0.15
H04
+0.07
-0.24
H14
+0.00
+0.07
H05
+0.26
+0.05
H15
-0.08
+0.01
H06
-0.14
+0.14
H16
+0.11
+0.04
H07
+0.00
-0.09
H17
+0.13
+0.07
H08
-0.10
-0.15
H18
+0.07
+0.27
H09
+0.01
+0.16
H19
+0.09
+0.02
H10
-0.05
+0.06
H20
+0.11
-0.14
```

## SLG2026\_SRH\_check\_points.csv

[Open the file](inputs/SLG2026_SRH_check_points.csv) · CSV table, 3 KB

| pt\_id | class | cover | survey\_date | e\_survey\_ft | n\_survey\_ft | z\_survey\_ft | z\_lpc\_tin\_ft | z\_dem\_ft | e\_ort\_ft | n\_ort\_ft |
|---|---|---|---|---|---|---|---|---|---|---|
| N01 | NVA | mown grass | 2026-05-05 | 946681.75 | 250997.28 | 465.94 | 466.04 | 465.98 |   |   |
| V01 | VVA | tall weeds | 2026-05-05 | 947579.54 | 249637.07 | 411.31 | 411.66 | 411.71 |   |   |
| V02 | VVA | forest, softwood | 2026-05-05 | 949316.24 | 249296.96 | 388.88 | 388.86 | 389.04 |   |   |
| V03 | VVA | forest, mixed | 2026-05-05 | 949766.19 | 245534.03 | 453.11 | 452.83 | 452.85 |   |   |
| V04 | VVA | forest, softwood | 2026-05-05 | 950545.53 | 250332.30 | 405.91 | 406.25 | 406.32 |   |   |
| V05 | VVA | forest, softwood | 2026-05-05 | 950975.71 | 251798.78 | 427.26 | 427.34 | 427.32 |   |   |
| N02 | NVA | concrete | 2026-05-05 | 951093.88 | 247319.62 | 410.83 | 410.57 | 410.65 | 951093.83 | 247319.45 |
| N03 | NVA | asphalt | 2026-05-05 | 951996.49 | 251211.96 | 392.08 | 391.96 | 391.96 | 951996.67 | 251211.82 |
| N04 | NVA | mown grass | 2026-05-05 | 952220.81 | 253286.08 | 445.60 | 445.71 | 445.79 |   |   |
| N05 | NVA | concrete | 2026-05-05 | 952791.07 | 249231.28 | 388.40 | 388.30 | 388.16 | 952791.33 | 249231.60 |
| N06 | NVA | concrete | 2026-05-05 | 953619.24 | 249761.81 | 386.90 | 387.00 | 387.03 | 953619.55 | 249761.82 |
| N07 | NVA | gravel road | 2026-05-05 | 954016.62 | 247635.53 | 456.45 | 456.51 | 456.53 |   |   |
| N08 | NVA | asphalt | 2026-05-05 | 954176.67 | 252669.98 | 397.35 | 397.14 | 397.05 | 954176.77 | 252670.00 |
| N09 | NVA | paint stripe | 2026-05-05 | 955332.09 | 250958.96 | 384.52 | 384.62 | 384.48 | 955332.37 | 250959.13 |
| N10 | NVA | mown grass | 2026-05-05 | 956127.01 | 249955.27 | 412.75 | 412.85 | 412.88 |   |   |
| N11 | NVA | asphalt | 2026-05-05 | 956395.80 | 252451.44 | 393.10 | 393.15 | 393.09 | 956395.93 | 252451.74 |
| N12 | NVA | asphalt | 2026-05-05 | 956628.10 | 255648.55 | 454.49 | 454.51 | 454.47 |   |   |
| V06 | VVA | forest, softwood | 2026-05-05 | 957313.94 | 248204.31 | 463.96 | 464.23 | 464.21 |   |   |
| N13 | NVA | paint stripe | 2026-05-05 | 957476.01 | 253901.74 | 403.15 | 403.19 | 403.18 | 957476.04 | 253901.66 |
| N14 | NVA | asphalt | 2026-05-05 | 957594.75 | 251376.76 | 389.57 | 389.61 | 389.62 | 957594.74 | 251376.80 |
| V07 | VVA | tall weeds | 2026-05-06 | 958698.63 | 248983.42 | 462.53 | 462.83 | 462.77 |   |   |
| N15 | NVA | paint stripe | 2026-05-06 | 959164.08 | 254964.38 | 382.03 | 382.02 | 382.05 | 959164.18 | 254964.80 |
| V08 | VVA | forest, hardwood | 2026-05-06 | 959567.24 | 251714.53 | 436.68 | 436.90 | 437.00 |   |   |
| N16 | NVA | gravel lot | 2026-05-06 | 959640.36 | 250568.68 | 461.02 | 461.16 | 461.24 |   |   |
| N17 | NVA | paint stripe | 2026-05-06 | 959775.31 | 256957.26 | 391.41 | 391.50 | 391.56 | 959775.34 | 256957.15 |
| V09 | VVA | forest, softwood | 2026-05-06 | 960434.23 | 257737.10 | 396.40 | 396.40 | 396.40 |   |   |
| N18 | NVA | gravel road | 2026-05-06 | 960468.21 | 252422.91 | 437.10 | 437.22 | 437.29 |   |   |
| V10 | VVA | brush | 2026-05-06 | 960597.66 | 250581.50 | 479.66 | 479.77 | 479.89 |   |   |
| V11 | VVA | tall weeds | 2026-05-06 | 961354.53 | 255941.99 | 381.05 | 381.29 | 381.31 |   |   |
| N19 | NVA | gravel road | 2026-05-06 | 961395.58 | 259304.44 | 441.05 | 440.97 | 440.90 |   |   |
| N20 | NVA | concrete | 2026-05-06 | 962471.90 | 258185.88 | 397.19 | 397.14 | 397.11 | 962472.09 | 258185.94 |
| N21 | NVA | concrete | 2026-05-06 | 962859.33 | 256171.50 | 395.32 | 395.20 | 395.20 | 962859.24 | 256171.66 |
| N22 | NVA | asphalt | 2026-05-06 | 963413.52 | 259284.42 | 405.59 | 405.54 | 405.46 | 963413.52 | 259284.41 |
| N23 | NVA | bare earth | 2026-05-06 | 964267.84 | 254591.27 | 456.53 | 456.58 | 456.56 |   |   |
| N24 | NVA | paint stripe | 2026-05-06 | 965568.27 | 258110.71 | 406.10 | 406.12 | 406.14 | 965568.45 | 258110.86 |
| V12 | VVA | forest, hardwood | 2026-05-06 | 965688.27 | 255885.84 | 461.87 | 461.91 | 461.92 |   |   |
| V13 | VVA | forest, softwood | 2026-05-06 | 965974.20 | 257027.01 | 445.46 | 445.74 | 445.83 |   |   |
| V14 | VVA | forest, softwood | 2026-05-06 | 966660.54 | 256052.90 | 479.84 | 479.82 | 479.78 |   |   |

## SLG2026\_vendor\_manifest.csv

[Open the file](inputs/SLG2026_vendor_manifest.csv) · CSV table, 16 KB

| product | file\_name | bytes | md5 | min\_e\_ft | min\_n\_ft | max\_e\_ft | max\_n\_ft | point\_count | delivery | delivered |
|---|---|---|---|---|---|---|---|---|---|---|
| LPC | slg2026\_lpc\_09425\_02425.laz | 67537389 | 764c4f97142126d58f988bea2c051b50 | 942500 | 242500 | 945000 | 245000 | 11743064 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09425\_02450.laz | 75585906 | 470026d48bd7213620af8a6e27e2e995 | 942500 | 245000 | 945000 | 247500 | 12746358 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09425\_02475.laz | 65661556 | 08873fcc63a3cebd8924709fad676cb7 | 942500 | 247500 | 945000 | 250000 | 11700952 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09425\_02500.laz | 74968964 | 0c993e506978d2a0dd32c747b42a0942 | 942500 | 250000 | 945000 | 252500 | 12974271 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09450\_02425.laz | 77602032 | 9e1c59c1b8766412236a6db355094a92 | 945000 | 242500 | 947500 | 245000 | 13440128 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09450\_02450.laz | 77522424 | 336da00645956dc015a11251260c5f0d | 945000 | 245000 | 947500 | 247500 | 13174994 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09450\_02475.laz | 69690895 | 515eac440bd637c207e9145ded1d1e83 | 945000 | 247500 | 947500 | 250000 | 12029650 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09450\_02500.laz | 69985598 | eab014950c4d8a9dc244041019044587 | 945000 | 250000 | 947500 | 252500 | 12051725 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09475\_02425.laz | 69255946 | d8005ddd8b35c70907a132b1ea50a7f7 | 947500 | 242500 | 950000 | 245000 | 11721646 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09475\_02450.laz | 74359333 | 24f1576752ebff7a9996ff61f0c789fc | 947500 | 245000 | 950000 | 247500 | 12587529 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09475\_02475.laz | 62342306 | 72448918073fc97694067b00f622baa6 | 947500 | 247500 | 950000 | 250000 | 10675611 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09475\_02500.laz | 67373059 | 69286670acc8ceabbdca889ff2492798 | 947500 | 250000 | 950000 | 252500 | 11975822 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09475\_02525.laz | 83160785 | acccdabffc33a991063f76df3513b901 | 947500 | 252500 | 950000 | 255000 | 13942254 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09500\_02425.laz | 80972047 | 159e4ce93806306781a0638b51e5f5f4 | 950000 | 242500 | 952500 | 245000 | 13495728 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09500\_02450.laz | 70616340 | aa2f61e35e0fe6ea1722610127152da7 | 950000 | 245000 | 952500 | 247500 | 12750867 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09500\_02475.laz | 55741040 | e207c5dce3980c0eede7628bf411dcb3 | 950000 | 247500 | 952500 | 250000 | 9645906 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09500\_02500.laz | 68423540 | f947b5f8dfda701ec277e36e6617c09e | 950000 | 250000 | 952500 | 252500 | 11943941 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09500\_02525.laz | 80043412 | 21633e6ce1fd54738da376d72aa60481 | 950000 | 252500 | 952500 | 255000 | 13677987 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09525\_02450.laz | 71186510 | 8fa87ac45d70a38f4d7841ed9ffc69bd | 952500 | 245000 | 955000 | 247500 | 12913958 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09525\_02475.laz | 74522564 | 32806921a54d4591b1385867c72d0e00 | 952500 | 247500 | 955000 | 250000 | 13116080 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09525\_02500.laz | 55964625 | c614d43a60d0236d2c9d522aae7b9f46 | 952500 | 250000 | 955000 | 252500 | 9819412 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09525\_02525.laz | 74367114 | 37ae3cead9f103ac63e6aa952993ec5b | 952500 | 252500 | 955000 | 255000 | 12935149 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09525\_02550.laz | 67520682 | f4a82853e8a7c62d24b0eb8035105b2b | 952500 | 255000 | 955000 | 257500 | 11736238 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09550\_02475.laz | 77461489 | c8bb3606d51961e825cc8c0a824f4c9e | 955000 | 247500 | 957500 | 250000 | 13355239 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09550\_02500.laz | 60144992 | ffa756a8f0e4a29987ed507be85678d5 | 955000 | 250000 | 957500 | 252500 | 10094190 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09550\_02525.laz | 68952333 | 47d400a9b342fd45f24f79b8514a7760 | 955000 | 252500 | 957500 | 255000 | 12075751 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09550\_02550.laz | 79235751 | caef47148437c76d65b78124a874016b | 955000 | 255000 | 957500 | 257500 | 13805112 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09575\_02475.laz | 70353520 | 9ff50486cf92377a8b43527a8760213e | 957500 | 247500 | 960000 | 250000 | 12762108 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09575\_02500.laz | 64131557 | 3918a171fb219d97d60f15acf960d41e | 957500 | 250000 | 960000 | 252500 | 11525126 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09575\_02525.laz | 50381590 | ca375054502850833fd0fc75c7d9027c | 957500 | 252500 | 960000 | 255000 | 8608807 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09575\_02550.laz | 74703074 | 4298684ece0053a0c9550f5e3461b7d4 | 957500 | 255000 | 960000 | 257500 | 13456890 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09575\_02575.laz | 74719484 | 1ab01b2504ac5501623b381f9c3cc82c | 957500 | 257500 | 960000 | 260000 | 13028635 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09600\_02500.laz | 71137808 | 2c0096cf791a3d16eab3e3aed2d7e843 | 960000 | 250000 | 962500 | 252500 | 12670455 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09600\_02525.laz | 78841865 | 455bc6abb9a0d3be1f534f3d9d1edba1 | 960000 | 252500 | 962500 | 255000 | 13562243 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09600\_02550.laz | 54826398 | dec504cf14d7e5604ed3f660b97e9e5a | 960000 | 255000 | 962500 | 257500 | 9560460 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09600\_02575.laz | 82791979 | 219d96db7ceafeb711c79000356bbb57 | 960000 | 257500 | 962500 | 260000 | 13813368 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09600\_02600.laz | 74171905 | ba90966ed9a00f82467d150184fd9966 | 960000 | 260000 | 962500 | 262500 | 12832736 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09625\_02525.laz | 74346789 | 4ae78705181d8c78b173942ebb176836 | 962500 | 252500 | 965000 | 255000 | 13149848 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09625\_02550.laz | 71973706 | 0ed794db84705047f90ed7583c327026 | 962500 | 255000 | 965000 | 257500 | 12515099 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09625\_02575.laz | 62482139 | f8f90304017289aab7bc4a6a9f137e41 | 962500 | 257500 | 965000 | 260000 | 10514940 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09625\_02600.laz | 70844803 | 2064504704b06ebaf62a77119a1f7a1b | 962500 | 260000 | 965000 | 262500 | 12545149 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09625\_02625.laz | 66894160 | 74bf0df6c66db63ae5c30f0ab442b098 | 962500 | 262500 | 965000 | 265000 | 12126076 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09650\_02525.laz | 76042137 | bab5f58cbf3d138d8261127eaa96b223 | 965000 | 252500 | 967500 | 255000 | 13113796 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09650\_02550.laz | 72648535 | 5197b699a5baf39cd9a782001db8f7e3 | 965000 | 255000 | 967500 | 257500 | 12609431 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09650\_02575.laz | 72041325 | 816a8cb4fde68d1b7b8ec0091724f154 | 965000 | 257500 | 967500 | 260000 | 12085940 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09650\_02600.laz | 69506489 | 46b8b60127c5e9d856da4bfab6f1cd87 | 965000 | 260000 | 967500 | 262500 | 12103273 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09650\_02625.laz | 75361924 | ae370f5c43ec8016230068eb2d524ad0 | 965000 | 262500 | 967500 | 265000 | 12744938 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09675\_02550.laz | 78032402 | 3f311ae29a4fca269120470428a7436c | 967500 | 255000 | 970000 | 257500 | 13502941 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09675\_02575.laz | 81380264 | 63263ec8873faf0041caa22e3d0759ce | 967500 | 257500 | 970000 | 260000 | 13756655 | DEL-01 | 2026-09-24 |
| LPC | slg2026\_lpc\_09675\_02600.laz | 72977011 | 3cc41a0e0c5cf201ca3dbd0c81d58642 | 967500 | 260000 | 970000 | 262500 | 12247741 | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09425\_02425.tif | 6260482 | 9c21b917f1d1759a6c9c63ebfee0aa64 | 942500 | 242500 | 945000 | 245000 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09425\_02450.tif | 6260482 | a221d62e31ffddd05a7403c2040277f7 | 942500 | 245000 | 945000 | 247500 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09425\_02475.tif | 6260482 | a8bd7fa74848e4ce5000f4bb6c4af545 | 942500 | 247500 | 945000 | 250000 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09425\_02500.tif | 6260482 | ab689982708232bea65587ea5c30af97 | 942500 | 250000 | 945000 | 252500 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09450\_02425.tif | 6260482 | da26d37776362a97a6886d6db468472a | 945000 | 242500 | 947500 | 245000 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09450\_02450.tif | 6260482 | 0f20340b46cfebb36f35d728e527862d | 945000 | 245000 | 947500 | 247500 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09450\_02475.tif | 6260482 | 80667abad3b8503e32a3af55873daa41 | 945000 | 247500 | 947500 | 250000 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09450\_02500.tif | 6260482 | 23cf0343ca60017f1d0aebf29aec92fb | 945000 | 250000 | 947500 | 252500 |   | DEL-01 | 2026-09-24 |
| DEM | slg2026\_dem\_09475\_02425.tif | 6260482 | f4b0a8d781ed2dbbf192746b104fd847 | 947500 | 242500 | 950000 | 245000 |   | DEL-01 | 2026-09-24 |

… (70 more rows in the original file)

## SRH\_RS\_Catalog.xlsx

[Open the file](inputs/SRH_RS_Catalog.xlsx) · Excel workbook, 28 KB

**Sheet: Catalog**

| Soucook River Hydro: Remote Sensing Data Catalog |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained under RS-STD-04. New rows go at the bottom. Dataset IDs are never reused. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dataset ID | Title | Site | Product | Collection Start | Collection End | Source / Vendor | PO | Sensor | Horizontal CRS | EPSG | Vertical Datum | Geoid | Units | Resolution | Format |
| REG-2010-ORT-01 | Merrimack Basin 2010 Orthoimagery, 1 ft | REG | ORT | 2010-04-18 | 2010-05-02 | NH GRANIT (public) | n/a | DMC II 140 | NAD83 / NH State Plane (ftUS) | 3437 | n/a | n/a | ftUS | 1 ft | GeoTIFF |
| SLG-2011-LPC-01 | Stark Ledge 2011 Classified Lidar Point Cloud, 1.9 pls/m² | SLG | LPC | 2011-04-12 | 2011-05-03 | NH GRANIT (public) | n/a | ALS60 | NAD83 / NH State Plane (ftUS) | 3437 | NAVD88 | GEOID09 | ftUS | 1.9 pls/m² | LAS 1.2 |
| SLG-2011-DEM-01 | Stark Ledge 2011 Bare-Earth DEM, 6 ft | SLG | DEM | 2011-04-12 | 2011-05-03 | NH GRANIT (public) | n/a | ALS60 | NAD83 / NH State Plane (ftUS) | 3437 | NAVD88 | GEOID09 | ftUS | 6 ft | Esri Grid |
| RVH-2011-LPC-01 | River Hill 2011 Classified Lidar Point Cloud, 1.9 pls/m² | RVH | LPC | 2011-04-12 | 2011-05-03 | NH GRANIT (public) | n/a | ALS60 | NAD83 / NH State Plane (ftUS) | 3437 | NAVD88 | GEOID09 | ftUS | 1.9 pls/m² | LAS 1.2 |
| RVH-2011-DEM-01 | River Hill 2011 Bare-Earth DEM, 6 ft | RVH | DEM | 2011-04-12 | 2011-05-03 | NH GRANIT (public) | n/a | ALS60 | NAD83 / NH State Plane (ftUS) | 3437 | NAVD88 | GEOID09 | ftUS | 6 ft | Esri Grid |
| PKE-2011-LPC-01 | Perkins Eddy 2011 Classified Lidar Point Cloud, 1.9 pls/m² | PKE | LPC | 2011-04-12 | 2011-05-03 | NH GRANIT (public) | n/a | ALS60 | NAD83 / NH State Plane (ftUS) | 3437 | NAVD88 | GEOID09 | ftUS | 1.9 pls/m² | LAS 1.2 |
| PKE-2011-DEM-01 | Perkins Eddy 2011 Bare-Earth DEM, 6 ft | PKE | DEM | 2011-04-12 | 2011-05-03 | NH GRANIT (public) | n/a | ALS60 | NAD83 / NH State Plane (ftUS) | 3437 | NAVD88 | GEOID09 | ftUS | 6 ft | Esri Grid |
| RVH-2013-ORT-01 | River Hill 2013 Orthoimagery, 0.5 ft | RVH | ORT | 2013-04-24 | 2013-04-24 | Eastmount Geospatial, Portland ME | SRH-13-0122 | UltraCam Eagle | NAD83(NSRS2007) / NH State Plane (ftUS) | 3614 | n/a | n/a | ftUS | 0.5 ft | GeoTIFF |
| PKE-2013-ORT-01 | Perkins Eddy 2013 Orthoimagery, 0.5 ft | PKE | ORT | 2013-04-25 | 2013-04-25 | Eastmount Geospatial, Portland ME | SRH-13-0122 | UltraCam Eagle | NAD83(NSRS2007) / NH State Plane (ftUS) | 3614 | n/a | n/a | ftUS | 0.5 ft | GeoTIFF |
| REG-2015-ORT-01 | Merrimack Basin 2015 Orthoimagery, 1 ft | REG | ORT | 2015-04-20 | 2015-05-06 | NH GRANIT (public) | n/a | UltraCam Eagle | NAD83 / NH State Plane (ftUS) | 3437 | n/a | n/a | ftUS | 1 ft | JPEG2000 |
| PKE-2016-SON-01 | Perkins Eddy 2016 Side-Scan Sonar Mosaic, 0.5 ft | PKE | SON | 2016-08-09 | 2016-08-11 | Great Bay Hydrographic, Newington NH | SRH-16-0388 | EdgeTech 4125 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.5 ft | GeoTIFF |
| SLG-2018-LPC-01 | Stark Ledge 2018 Classified Lidar Point Cloud, 3.4 pls/m² | SLG | LPC | 2018-04-27 | 2018-04-29 | Eastmount Geospatial, Portland ME | SRH-18-0251 | Leica ALS80-HP | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3.4 pls/m² | LAZ 1.4 |
| SLG-2018-DEM-01 | Stark Ledge 2018 Bare-Earth DEM, 3 ft | SLG | DEM | 2018-04-27 | 2018-04-29 | Eastmount Geospatial, Portland ME | SRH-18-0251 | Leica ALS80-HP | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3 ft | GeoTIFF |
| SLG-2018-ORT-01 | Stark Ledge 2018 Orthoimagery, 0.5 ft | SLG | ORT | 2018-04-30 | 2018-04-30 | Eastmount Geospatial, Portland ME | SRH-18-0251 | UltraCam Eagle M3 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.5 ft | GeoTIFF |
| BGM-2018-LPC-01 | Bog Mill 2018 Classified Lidar Point Cloud, 3.4 pls/m² | BGM | LPC | 2018-04-27 | 2018-04-29 | Eastmount Geospatial, Portland ME | SRH-18-0251 | Leica ALS80-HP | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3.4 pls/m² | LAZ 1.4 |
| BGM-2018-DEM-01 | Bog Mill 2018 Bare-Earth DEM, 3 ft | BGM | DEM | 2018-04-27 | 2018-04-29 | Eastmount Geospatial, Portland ME | SRH-18-0251 | Leica ALS80-HP | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3 ft | GeoTIFF |
| BGM-2018-ORT-01 | Bog Mill 2018 Orthoimagery, 0.5 ft | BGM | ORT | 2018-04-30 | 2018-04-30 | Eastmount Geospatial, Portland ME | SRH-18-0251 | UltraCam Eagle M3 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.5 ft | GeoTIFF |
| MYD-2018-LPC-01 | Mast Yard Road 2018 Classified Lidar Point Cloud, 3.4 pls/m² | MYD | LPC | 2018-04-27 | 2018-04-29 | Eastmount Geospatial, Portland ME | SRH-18-0251 | Leica ALS80-HP | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3.4 pls/m² | LAZ 1.4 |
| MYD-2018-DEM-01 | Mast Yard Road 2018 Bare-Earth DEM, 3 ft | MYD | DEM | 2018-04-27 | 2018-04-29 | Eastmount Geospatial, Portland ME | SRH-18-0251 | Leica ALS80-HP | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3 ft | GeoTIFF |
| MYD-2018-ORT-01 | Mast Yard Road 2018 Orthoimagery, 0.5 ft | MYD | ORT | 2018-04-30 | 2018-04-30 | Eastmount Geospatial, Portland ME | SRH-18-0251 | UltraCam Eagle M3 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.5 ft | GeoTIFF |
| RVH-2018-BTH-01 | River Hill 2018 Bathymetric Surface, 3 ft | RVH | BTH | 2018-07-16 | 2018-07-19 | Great Bay Hydrographic, Newington NH | SRH-18-0307 | R2Sonic 2024 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 3 ft | GeoTIFF |
| RVH-2019-LPC-01 | River Hill 2019 Classified Lidar Point Cloud, 9.1 pls/m² | RVH | LPC | 2019-04-23 | 2019-04-30 | Eastmount Geospatial, Portland ME | SRH-19-0198 | Leica TerrainMapper | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 9.1 pls/m² | LAZ 1.4 |
| RVH-2019-DEM-01 | River Hill 2019 Bare-Earth DEM, 2 ft | RVH | DEM | 2019-04-23 | 2019-04-30 | Eastmount Geospatial, Portland ME | SRH-19-0198 | Leica TerrainMapper | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 2 ft | GeoTIFF |
| PKE-2019-LPC-01 | Perkins Eddy 2019 Classified Lidar Point Cloud, 9.1 pls/m² | PKE | LPC | 2019-04-23 | 2019-04-30 | Eastmount Geospatial, Portland ME | SRH-19-0198 | Leica TerrainMapper | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 9.1 pls/m² | LAZ 1.4 |
| PKE-2019-DEM-01 | Perkins Eddy 2019 Bare-Earth DEM, 2 ft | PKE | DEM | 2019-04-23 | 2019-04-30 | Eastmount Geospatial, Portland ME | SRH-19-0198 | Leica TerrainMapper | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 2 ft | GeoTIFF |
| SWB-2019-LPC-01 | Sawyer Bend 2019 Classified Lidar Point Cloud, 9.1 pls/m² | SWB | LPC | 2019-04-23 | 2019-04-30 | Eastmount Geospatial, Portland ME | SRH-19-0198 | Leica TerrainMapper | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 9.1 pls/m² | LAZ 1.4 |
| SWB-2019-DEM-01 | Sawyer Bend 2019 Bare-Earth DEM, 2 ft | SWB | DEM | 2019-04-23 | 2019-04-30 | Eastmount Geospatial, Portland ME | SRH-19-0198 | Leica TerrainMapper | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID12B | ftUS | 2 ft | GeoTIFF |
| QRR-2020-ORT-01 | Quarry Rapids 2020 Orthoimagery, 0.1 ft | QRR | ORT | 2020-05-20 | 2020-05-20 | SRH UAS crew | in-house | DJI Phantom 4 RTK | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| QRR-2020-DSM-01 | Quarry Rapids 2020 Digital Surface Model, 0.2 ft | QRR | DSM | 2020-05-20 | 2020-05-20 | SRH UAS crew | in-house | DJI Phantom 4 RTK | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 0.2 ft | GeoTIFF |
| TNF-2020-ORT-01 | Tannery Falls 2020 Orthoimagery, 0.1 ft | TNF | ORT | 2020-09-15 | 2020-09-15 | SRH UAS crew | in-house | DJI Phantom 4 RTK | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| SLG-2021-ORT-01 | Stark Ledge 2021 Orthoimagery, 0.1 ft | SLG | ORT | 2021-05-11 | 2021-05-11 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| CMF-2021-ORT-01 | Clark Mill 2021 Orthoimagery, 0.1 ft | CMF | ORT | 2021-05-13 | 2021-05-13 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| RVH-2021-TIR-01 | River Hill 2021 Thermal Mosaic, 0.4 ft | RVH | TIR | 2021-11-03 | 2021-11-03 | SRH UAS crew | in-house | DJI M300 / Zenmuse H20T | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.4 ft | GeoTIFF |
| TNF-2022-LPC-01 | Tannery Falls 2022 Classified Lidar Point Cloud, 12.6 pls/m² | TNF | LPC | 2022-04-11 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 12.6 pls/m² | LAZ 1.4 |
| TNF-2022-DEM-01 | Tannery Falls 2022 Bare-Earth DEM, 2 ft | TNF | DEM | 2022-04-11 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 2 ft | GeoTIFF |
| TNF-2022-ORT-01 | Tannery Falls 2022 Orthoimagery, 0.25 ft | TNF | ORT | 2022-04-13 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | Phase One iXM-RS 4-Band | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.25 ft | GeoTIFF |
| QRR-2022-LPC-01 | Quarry Rapids 2022 Classified Lidar Point Cloud, 12.6 pls/m² | QRR | LPC | 2022-04-11 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 12.6 pls/m² | LAZ 1.4 |
| QRR-2022-DEM-01 | Quarry Rapids 2022 Bare-Earth DEM, 2 ft | QRR | DEM | 2022-04-11 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 2 ft | GeoTIFF |
| QRR-2022-ORT-01 | Quarry Rapids 2022 Orthoimagery, 0.25 ft | QRR | ORT | 2022-04-13 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | Phase One iXM-RS 4-Band | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.25 ft | GeoTIFF |
| CMF-2022-LPC-01 | Clark Mill 2022 Classified Lidar Point Cloud, 12.6 pls/m² | CMF | LPC | 2022-04-11 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 12.6 pls/m² | LAZ 1.4 |
| CMF-2022-DEM-01 | Clark Mill 2022 Bare-Earth DEM, 2 ft | CMF | DEM | 2022-04-11 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 2 ft | GeoTIFF |
| CMF-2022-ORT-01 | Clark Mill 2022 Orthoimagery, 0.25 ft | CMF | ORT | 2022-04-13 | 2022-04-13 | Mink Brook Aerial Surveys, Lebanon NH | SRH-22-0160 | Phase One iXM-RS 4-Band | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.25 ft | GeoTIFF |
| SLG-2022-LPC-01 | Stark Ledge 2022 Classified Lidar Point Cloud, 185 pls/m² | SLG | LPC | 2022-10-27 | 2022-10-27 | SRH UAS crew | in-house | DJI M300 / Zenmuse L2 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 185 pls/m² | LAZ 1.4 |
| SLG-2022-DEM-01 | Stark Ledge 2022 Bare-Earth DEM, 0.5 ft | SLG | DEM | 2022-10-27 | 2022-10-27 | SRH UAS crew | in-house | DJI M300 / Zenmuse L2 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 0.5 ft | GeoTIFF |
| SLG-2022-BTH-01 | Stark Ledge 2022 Bathymetric Surface, 3 ft | SLG | BTH | 2022-08-22 | 2022-08-24 | Great Bay Hydrographic, Newington NH | SRH-22-0341 | R2Sonic 2024 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 3 ft | GeoTIFF |
| QRR-2023-ORT-01 | Quarry Rapids 2023 Orthoimagery, 0.1 ft | QRR | ORT | 2023-05-17 | 2023-05-17 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| QRR-2023-DSM-01 | Quarry Rapids 2023 Digital Surface Model, 0.2 ft | QRR | DSM | 2023-05-17 | 2023-05-17 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 0.2 ft | GeoTIFF |
| TNF-2023-ORT-01 | Tannery Falls 2023 Orthoimagery, 0.1 ft | TNF | ORT | 2023-09-26 | 2023-09-26 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| PKE-2023-BTH-01 | Perkins Eddy 2023 Bathymetric Surface, 3 ft | PKE | BTH | 2023-08-07 | 2023-08-10 | Great Bay Hydrographic, Newington NH | SRH-23-0319 | R2Sonic 2024 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 3 ft | GeoTIFF |
| SLG-2024-TIR-01 | Stark Ledge 2024 Thermal Mosaic, 0.3 ft | SLG | TIR | 2024-11-06 | 2024-11-06 | SRH UAS crew | in-house | DJI M300 / Zenmuse H20T | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.3 ft | GeoTIFF |
| CMF-2024-ORT-01 | Clark Mill 2024 Orthoimagery, 0.1 ft | CMF | ORT | 2024-05-15 | 2024-05-15 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| BGM-2024-LPC-01 | Bog Mill 2024 Classified Lidar Point Cloud, 13.1 pls/m² | BGM | LPC | 2024-04-16 | 2024-04-16 | Mink Brook Aerial Surveys, Lebanon NH | SRH-24-0203 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 13.1 pls/m² | LAZ 1.4 |
| BGM-2024-DEM-01 | Bog Mill 2024 Bare-Earth DEM, 2 ft | BGM | DEM | 2024-04-16 | 2024-04-16 | Mink Brook Aerial Surveys, Lebanon NH | SRH-24-0203 | RIEGL VQ-1560 II | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 2 ft | GeoTIFF |
| BGM-2024-ORT-01 | Bog Mill 2024 Orthoimagery, 0.25 ft | BGM | ORT | 2024-04-16 | 2024-04-16 | Mink Brook Aerial Surveys, Lebanon NH | SRH-24-0203 | Phase One iXM-RS 4-Band | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.25 ft | GeoTIFF |
| SWB-2025-ORT-01 | Sawyer Bend 2025 Orthoimagery, 0.1 ft | SWB | ORT | 2025-05-14 | 2025-05-14 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |
| SWB-2025-DSM-01 | Sawyer Bend 2025 Digital Surface Model, 0.2 ft | SWB | DSM | 2025-05-14 | 2025-05-14 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | NAVD88 | GEOID18 | ftUS | 0.2 ft | GeoTIFF |
| PKE-2025-ORT-01 | Perkins Eddy 2025 Orthoimagery, 0.1 ft | PKE | ORT | 2025-05-21 | 2025-05-21 | SRH UAS crew | in-house | DJI M300 / Zenmuse P1 | NAD83(2011) / NH State Plane (ftUS) | 6525 | n/a | n/a | ftUS | 0.1 ft | GeoTIFF |

… (7 more rows and more columns in the original file)

**Sheet: Holdings**

| Holdings by site (Active and Provisional datasets) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site | LPC | DEM | DSM | ORT | BTH | TIR | SON | Datasets | Size GB |
| SLG | 3 | 3 | 0 | 4 | 1 | 1 | 0 | 12 | 16.3 |
| BGM | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 | 4.5 |
| TNF | 1 | 1 | 0 | 2 | 0 | 1 | 0 | 5 | 8 |
| RVH | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 5 | 22.8 |
| PKE | 1 | 1 | 0 | 2 | 1 | 1 | 1 | 7 | 53.2 |
| SWB | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 4 | 6.3 |
| QRR | 1 | 1 | 1 | 2 | 0 | 0 | 0 | 5 | 10.3 |
| CMF | 1 | 1 | 0 | 2 | 0 | 0 | 0 | 4 | 7.7 |
| MYD | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 | 1.2 |
| REG | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 155 |
| Total | 11 | 11 | 2 | 18 | 3 | 4 | 1 | 50 | 285.3 |
| Superseded / Retired, all sites (GB) |   |   |   |   |   |   |   |   | 57.6 |

**Sheet: Codes**

| Product | Name | Retention (yr) | Status | Access | Initials | Name |
|---|---|---|---|---|---|---|
| LPC | Classified Lidar Point Cloud | 15 | Active | Public | AG | Aisha Gonzalez |
| DEM | Bare-Earth DEM | 15 | Provisional | Internal | DP | Deepa Parker |
| DSM | Digital Surface Model | 10 | Superseded | Restricted | JG | Jean Gomez |
| ORT | Orthoimagery | 10 | Retired |   | SF | Sean Friedman |
| BTH | Bathymetric Surface | 20 |   |   |   |   |
| TIR | Thermal Mosaic | 7 |   |   |   |   |
| SON | Side-Scan Sonar Mosaic | 10 |   |   |   |   |

**Sheet: Sites**

| Site | Station | River | Town(s) | Dam Latitude | Dam Longitude | Pool Length (mi) |
|---|---|---|---|---|---|---|
| SLG | Stark Ledge | Contoocook River | Hopkinton / Henniker | 43.2115 | -71.738 | 4.4 |
| BGM | Bog Mill | Warner River | Warner | 43.2752 | -71.8017 | 0.6 |
| TNF | Tannery Falls | Suncook River | Pittsfield | 43.3049 | -71.3268 | 0.8 |
| RVH | River Hill | Contoocook River | Concord (Penacook) | 43.2768 | -71.6203 | 3.1 |
| PKE | Perkins Eddy | Pemigewasset River | Bristol / New Hampton | 43.6021 | -71.7104 | 6.2 |
| SWB | Sawyer Bend | Winnipesaukee River | Northfield / Tilton | 43.4389 | -71.5957 | 1.8 |
| QRR | Quarry Rapids | Piscataquog River | Goffstown | 43.0187 | -71.6012 | 1.2 |
| CMF | Clark Mill | Souhegan River | Milford | 42.8391 | -71.6188 | 0.9 |
| MYD | Mast Yard Road | Blackwater River | Salisbury / Webster | 43.3704 | -71.7411 | 0.5 |
| REG | Regional / multi-site | Merrimack basin |   |   |   |   |

**Sheet: Change Log**

| Date | Initials | Dataset ID | Change |
|---|---|---|---|
| 2022-09-14 | SF | TNF-2022-LPC-01 | Added |
| 2022-09-14 | SF | TNF-2022-DEM-01 | Added |
| 2022-09-14 | SF | TNF-2022-ORT-01 | Added |
| 2022-09-14 | SF | QRR-2022-LPC-01 | Added |
| 2022-09-14 | SF | QRR-2022-DEM-01 | Added |
| 2022-09-14 | SF | QRR-2022-ORT-01 | Added |
| 2022-09-14 | SF | CMF-2022-LPC-01 | Added |
| 2022-09-14 | SF | CMF-2022-DEM-01 | Added |
| 2022-09-14 | SF | CMF-2022-ORT-01 | Added |
| 2022-11-15 | SF | SLG-2022-LPC-01 | Added |
| 2022-11-15 | SF | SLG-2022-DEM-01 | Added |
| 2022-11-30 | SF | SLG-2022-BTH-01 | Added |
| 2023-01-18 | DP | RVH-2018-BTH-01 | Notes: study name added |
| 2023-06-02 | SF | QRR-2023-ORT-01 | Added |
| 2023-06-02 | SF | QRR-2020-ORT-01 | Status Active to Superseded, by QRR-2023-ORT-01 |
| 2023-06-02 | SF | QRR-2023-DSM-01 | Added |
| 2023-06-02 | SF | QRR-2020-DSM-01 | Status Active to Superseded, by QRR-2023-DSM-01 |
| 2023-10-12 | SF | TNF-2023-ORT-01 | Added |
| 2023-10-12 | SF | TNF-2020-ORT-01 | Status Active to Superseded, by TNF-2023-ORT-01 |
| 2023-11-08 | SF | PKE-2023-BTH-01 | Added |
| 2024-02-06 | AG | PKE-2016-SON-01 | Size corrected, 1.9 to 2.2 GB |
| 2024-05-31 | SF | CMF-2024-ORT-01 | Added |
| 2024-05-31 | SF | CMF-2021-ORT-01 | Status Active to Superseded, by CMF-2024-ORT-01 |
| 2024-09-20 | SF | BGM-2024-LPC-01 | Added |
| 2024-09-20 | SF | BGM-2018-LPC-01 | Status Active to Superseded, by BGM-2024-LPC-01 |
| 2024-09-20 | SF | BGM-2024-DEM-01 | Added |
| 2024-09-20 | SF | BGM-2018-DEM-01 | Status Active to Superseded, by BGM-2024-DEM-01 |
| 2024-09-20 | SF | BGM-2024-ORT-01 | Added |
| 2024-09-20 | SF | BGM-2018-ORT-01 | Status Active to Superseded, by BGM-2024-ORT-01 |
| 2024-11-22 | DP | SLG-2024-TIR-01 | Added |
| 2025-05-30 | SF | SWB-2025-ORT-01 | Added |
| 2025-05-30 | SF | SWB-2025-DSM-01 | Added |
| 2025-06-06 | SF | PKE-2025-ORT-01 | Added |
| 2025-11-21 | DP | PKE-2025-TIR-01 | Added |
| 2025-12-09 | DP | REG-2015-ORT-01 | Retention review: keep to 2030, note added |
| 2026-01-13 | SF | SLG-2011-DEM-01 | Retention review due end of 2026, list for JG |
| 2026-06-15 | SF | SLG-2026-LPC-01 | Added, Provisional (pilot tiles) |
| 2026-06-15 | SF | SLG-2026-DEM-01 | Added, Provisional (pilot tiles) |
| 2026-06-15 | SF | SLG-2026-ORT-01 | Added, Provisional (pilot tiles) |
| 2026-06-22 | SF | SLG-2026-ORT-02 | Added |
| 2026-06-22 | SF | QRR-2026-ORT-01 | Added |
| 2026-06-22 | SF | QRR-2023-ORT-01 | Status Active to Superseded, by QRR-2026-ORT-01 |
| 2026-10-07 | SF | TNF-2026-TIR-01 | Added |

## slg2026\_header\_dumps.txt

[Open the file](inputs/slg2026_header_dumps.txt) · text, 8 KB

```
Header dumps, one tile per product, SLG 2026 delivery
D. Parker 2026-10-13.  All other tiles in each set read the same for CRS, cell size, bands, type and nodata.
==============================================================================
$ pdal info --metadata slg2026_lpc_09575_02550.laz
{
  "file_size": 74703074,
  "filename": "slg2026_lpc_09575_02550.laz",
  "metadata": {
    "comp_spatialreference": "COMPD_CS[\"NAD83(2011) / New Hampshire (ftUS) + NAVD88 height (ftUS)\",PROJCS[\"NAD83(2011) / New Hampshire (ftUS)\",GEOGCS[\"NAD83(2011)\",DATUM[\"NAD83_National_Spatial_Reference_System_2011\",SPHEROID[\"GRS 1980\",6378137,298.257222101,AUTHORITY[\"EPSG\",\"7019\"]],AUTHORITY[\"EPSG\",\"1116\"]],PRIMEM[\"Greenwich\",0,AUTHORITY[\"EPSG\",\"8901\"]],UNIT[\"degree\",0.0174532925199433,AUTHORITY[\"EPSG\",\"9122\"]],AUTHORITY[\"EPSG\",\"6318\"]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"latitude_of_origin\",42.5],PARAMETER[\"central_meridian\",-71.6666666666667],PARAMETER[\"scale_factor\",0.999966667],PARAMETER[\"false_easting\",984250],PARAMETER[\"false_northing\",0],UNIT[\"US survey foot\",0.304800609601219,AUTHORITY[\"EPSG\",\"9003\"]],AXIS[\"Easting\",EAST],AXIS[\"Northing\",NORTH],AUTHORITY[\"EPSG\",\"6525\"]],VERT_CS[\"NAVD88 height (ftUS)\",VERT_DATUM[\"North American Vertical Datum 1988\",2005,AUTHORITY[\"EPSG\",\"5103\"]],UNIT[\"US survey foot\",0.304800609601219,AUTHORITY[\"EPSG\",\"9003\"]],AXIS[\"Gravity-related height\",UP],AUTHORITY[\"EPSG\",\"6360\"]]]",
    "compressed": true,
    "copc": false,
    "count": 13456890,
    "creation_doy": 247,
    "creation_year": 2026,
    "dataformat_id": 6,
    "dataoffset": 1961,
    "filesource_id": 0,
    "global_encoding": 17,
    "header_size": 375,
    "major_version": 1,
    "minor_version": 4,
    "maxx": 959999.999,
    "maxy": 257499.998,
    "maxz": 559.159,
    "minx": 957500,
    "miny": 255000.001,
    "minz": 371.318,
    "offset_x": 0,
    "offset_y": 0,
    "offset_z": 0,
    "point_length": 30,
    "scale_x": 0.001,
    "scale_y": 0.001,
    "scale_z": 0.001,
    "software_id": "TerraScan 024",
    "system_id": "RIEGL VQ-1560 II-S"
  },
  "now": "2026-10-13T10:22:41-0400",
  "pdal_version": "2.8.4",
  "reader": "readers.las"
}

==============================================================================
$ gdalinfo -stats slg2026_dem_09575_02550.tif
Driver: GTiff/GeoTIFF
Files: slg2026_dem_09575_02550.tif
Size is 1250, 1250
Coordinate System is:
PROJCRS["NAD83(2011) / New Hampshire (ftUS)",
    BASEGEOGCRS["NAD83(2011)",
        DATUM["NAD83 (National Spatial Reference System 2011)",
            ELLIPSOID["GRS 1980",6378137,298.257222101,
                LENGTHUNIT["metre",1]],
            ANCHOREPOCH[2010]],
        PRIMEM["Greenwich",0,
            ANGLEUNIT["degree",0.0174532925199433]],
        ID["EPSG",6318]],
    CONVERSION["SPCS83 New Hampshire zone (US survey foot)",
        METHOD["Transverse Mercator",
            ID["EPSG",9807]],
        PARAMETER["Latitude of natural origin",42.5,
            ANGLEUNIT["degree",0.0174532925199433],
            ID["EPSG",8801]],
        PARAMETER["Longitude of natural origin",-71.6666666666667,
            ANGLEUNIT["degree",0.0174532925199433],
            ID["EPSG",8802]],
        PARAMETER["Scale factor at natural origin",0.999966667,
            SCALEUNIT["unity",1],
            ID["EPSG",8805]],
        PARAMETER["False easting",984250,
            LENGTHUNIT["US survey foot",0.304800609601219],
            ID["EPSG",8806]],
        PARAMETER["False northing",0,
            LENGTHUNIT["US survey foot",0.304800609601219],
            ID["EPSG",8807]]],
    CS[Cartesian,2],
        AXIS["easting (X)",east,
            ORDER[1],
            LENGTHUNIT["US survey foot",0.304800609601219]],
        AXIS["northing (Y)",north,
            ORDER[2],
            LENGTHUNIT["US survey foot",0.304800609601219]],
    USAGE[
        SCOPE["Engineering survey, topographic mapping."],
        AREA["United States (USA) - New Hampshire - counties of Belknap; Carroll; Cheshire; Coos; Grafton; Hillsborough; Merrimack; Rockingham; Strafford; Sullivan."],
        BBOX[42.69,-72.56,45.31,-70.63]],
    ID["EPSG",6525]]
Data axis to CRS axis mapping: 1,2
Origin = (957500.000000000000000,257500.000000000000000)
Pixel Size = (2.000000000000000,-2.000000000000000)
Metadata:
  AREA_OR_POINT=Area
  TIFFTAG_SOFTWARE=TerraModeler 024
Image Structure Metadata:
  INTERLEAVE=BAND
Corner Coordinates:
Upper Left  (  957500.000,  257500.000) ( 71d46' 1.19"W,  43d12'23.36"N)
Lower Left  (  957500.000,  255000.000) ( 71d46' 1.15"W,  43d11'58.67"N)
Upper Right (  960000.000,  257500.000) ( 71d45'27.44"W,  43d12'23.39"N)
Lower Right (  960000.000,  255000.000) ( 71d45'27.40"W,  43d11'58.70"N)
Center      (  958750.000,  256250.000) ( 71d45'44.30"W,  43d12'11.03"N)
Band 1 Block=1250x1 Type=Float32, ColorInterp=Gray
  Description = Bare-earth elevation, NAVD88 (GEOID18), US survey feet
  Minimum=371.500, Maximum=462.742, Mean=406.795, StdDev=20.391
  NoData Value=-999999
  Unit Type: US survey foot

==============================================================================
$ gdalinfo slg2026_ort_09575_02550.tif
Driver: GTiff/GeoTIFF
Files: slg2026_ort_09575_02550.tif
Size is 10000, 10000
Coordinate System is:
PROJCRS["NAD83(2011) / New Hampshire (ftUS)",
    BASEGEOGCRS["NAD83(2011)",
        DATUM["NAD83 (National Spatial Reference System 2011)",
            ELLIPSOID["GRS 1980",6378137,298.257222101,
                LENGTHUNIT["metre",1]],
            ANCHOREPOCH[2010]],
        PRIMEM["Greenwich",0,
            ANGLEUNIT["degree",0.0174532925199433]],
        ID["EPSG",6318]],
    CONVERSION["SPCS83 New Hampshire zone (US survey foot)",
        METHOD["Transverse Mercator",
            ID["EPSG",9807]],
        PARAMETER["Latitude of natural origin",42.5,
            ANGLEUNIT["degree",0.0174532925199433],
            ID["EPSG",8801]],
        PARAMETER["Longitude of natural origin",-71.6666666666667,
            ANGLEUNIT["degree",0.0174532925199433],
            ID["EPSG",8802]],
        PARAMETER["Scale factor at natural origin",0.999966667,
            SCALEUNIT["unity",1],
            ID["EPSG",8805]],
        PARAMETER["False easting",984250,
            LENGTHUNIT["US survey foot",0.304800609601219],
            ID["EPSG",8806]],
        PARAMETER["False northing",0,
            LENGTHUNIT["US survey foot",0.304800609601219],
            ID["EPSG",8807]]],
    CS[Cartesian,2],
        AXIS["easting (X)",east,
            ORDER[1],
            LENGTHUNIT["US survey foot",0.304800609601219]],
        AXIS["northing (Y)",north,
            ORDER[2],
            LENGTHUNIT["US survey foot",0.304800609601219]],
    USAGE[
        SCOPE["Engineering survey, topographic mapping."],
        AREA["United States (USA) - New Hampshire - counties of Belknap; Carroll; Cheshire; Coos; Grafton; Hillsborough; Merrimack; Rockingham; Strafford; Sullivan."],
        BBOX[42.69,-72.56,45.31,-70.63]],
    ID["EPSG",6525]]
Data axis to CRS axis mapping: 1,2
Origin = (957500.000000000000000,257500.000000000000000)
Pixel Size = (0.250000000000000,-0.250000000000000)
Metadata:
  AREA_OR_POINT=Area
  TIFFTAG_SOFTWARE=OrthoVista 14.1
Image Structure Metadata:
  INTERLEAVE=PIXEL
Corner Coordinates:
Upper Left  (  957500.000,  257500.000) ( 71d46' 1.19"W,  43d12'23.36"N)
Lower Left  (  957500.000,  255000.000) ( 71d46' 1.15"W,  43d11'58.67"N)
Upper Right (  960000.000,  257500.000) ( 71d45'27.44"W,  43d12'23.39"N)
Lower Right (  960000.000,  255000.000) ( 71d45'27.40"W,  43d11'58.70"N)
Center      (  958750.000,  256250.000) ( 71d45'44.30"W,  43d12'11.03"N)
Band 1 Block=256x256 Type=Byte, ColorInterp=Red
  Description = Red
Band 2 Block=256x256 Type=Byte, ColorInterp=Green
  Description = Green
Band 3 Block=256x256 Type=Byte, ColorInterp=Blue
  Description = Blue
Band 4 Block=256x256 Type=Byte, ColorInterp=Undefined
  Description = NIR
```

## slg2026\_tile\_index.geojson

[Open the file](inputs/slg2026_tile_index.geojson) · map data, 20 KB

```
{"type":"FeatureCollection","name":"slg2026_tile_index","crs":{"type":"name","properties":{"name":"urn:ogc:def:crs:EPSG::6318"}},"features":[
{"type": "Feature", "properties": {"tile_id": "09425_02425", "min_e_ft": 942500, "min_n_ft": 242500, "lpc_file": "slg2026_lpc_09425_02425.laz", "dem_file": "slg2026_dem_09425_02425.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8231537, 43.165272], [-71.8137832, 43.1652845], [-71.8137997, 43.1721436], [-71.8231712, 43.1721312], [-71.8231537, 43.165272]]]}},
{"type": "Feature", "properties": {"tile_id": "09425_02450", "min_e_ft": 942500, "min_n_ft": 245000, "lpc_file": "slg2026_lpc_09425_02450.laz", "dem_file": "slg2026_dem_09425_02450.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8231712, 43.1721312], [-71.8137997, 43.1721436], [-71.8138162, 43.1790028], [-71.8231887, 43.1789903], [-71.8231712, 43.1721312]]]}},
{"type": "Feature", "properties": {"tile_id": "09425_02475", "min_e_ft": 942500, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09425_02475.laz", "dem_file": "slg2026_dem_09425_02475.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8231887, 43.1789903], [-71.8138162, 43.1790028], [-71.8138326, 43.1858619], [-71.8232062, 43.1858495], [-71.8231887, 43.1789903]]]}},
{"type": "Feature", "properties": {"tile_id": "09425_02500", "min_e_ft": 942500, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09425_02500.laz", "dem_file": "slg2026_dem_09425_02500.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8232062, 43.1858495], [-71.8138326, 43.1858619], [-71.8138491, 43.192721], [-71.8232238, 43.1927086], [-71.8232062, 43.1858495]]]}},
{"type": "Feature", "properties": {"tile_id": "09450_02425", "min_e_ft": 945000, "min_n_ft": 242500, "lpc_file": "slg2026_lpc_09450_02425.laz", "dem_file": "slg2026_dem_09450_02425.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8137832, 43.1652845], [-71.8044128, 43.1652961], [-71.8044282, 43.1721553], [-71.8137997, 43.1721436], [-71.8137832, 43.1652845]]]}},
{"type": "Feature", "properties": {"tile_id": "09450_02450", "min_e_ft": 945000, "min_n_ft": 245000, "lpc_file": "slg2026_lpc_09450_02450.laz", "dem_file": "slg2026_dem_09450_02450.tif", "ort_file": "slg2026_ort_09450_02450.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8137997, 43.1721436], [-71.8044282, 43.1721553], [-71.8044436, 43.1790144], [-71.8138162, 43.1790028], [-71.8137997, 43.1721436]]]}},
{"type": "Feature", "properties": {"tile_id": "09450_02475", "min_e_ft": 945000, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09450_02475.laz", "dem_file": "slg2026_dem_09450_02475.tif", "ort_file": "slg2026_ort_09450_02475.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8138162, 43.1790028], [-71.8044436, 43.1790144], [-71.804459, 43.1858736], [-71.8138326, 43.1858619], [-71.8138162, 43.1790028]]]}},
{"type": "Feature", "properties": {"tile_id": "09450_02500", "min_e_ft": 945000, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09450_02500.laz", "dem_file": "slg2026_dem_09450_02500.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8138326, 43.1858619], [-71.804459, 43.1858736], [-71.8044745, 43.1927327], [-71.8138491, 43.192721], [-71.8138326, 43.1858619]]]}},
{"type": "Feature", "properties": {"tile_id": "09475_02425", "min_e_ft": 947500, "min_n_ft": 242500, "lpc_file": "slg2026_lpc_09475_02425.laz", "dem_file": "slg2026_dem_09475_02425.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8044128, 43.1652961], [-71.7950423, 43.165307], [-71.7950567, 43.1721662], [-71.8044282, 43.1721553], [-71.8044128, 43.1652961]]]}},
{"type": "Feature", "properties": {"tile_id": "09475_02450", "min_e_ft": 947500, "min_n_ft": 245000, "lpc_file": "slg2026_lpc_09475_02450.laz", "dem_file": "slg2026_dem_09475_02450.tif", "ort_file": "slg2026_ort_09475_02450.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8044282, 43.1721553], [-71.7950567, 43.1721662], [-71.795071, 43.1790253], [-71.8044436, 43.1790144], [-71.8044282, 43.1721553]]]}},
{"type": "Feature", "properties": {"tile_id": "09475_02475", "min_e_ft": 947500, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09475_02475.laz", "dem_file": "slg2026_dem_09475_02475.tif", "ort_file": "slg2026_ort_09475_02475.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8044436, 43.1790144], [-71.795071, 43.1790253], [-71.7950854, 43.1858845], [-71.804459, 43.1858736], [-71.8044436, 43.1790144]]]}},
{"type": "Feature", "properties": {"tile_id": "09475_02500", "min_e_ft": 947500, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09475_02500.laz", "dem_file": "slg2026_dem_09475_02500.tif", "ort_file": "slg2026_ort_09475_02500.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.804459, 43.1858736], [-71.7950854, 43.1858845], [-71.7950998, 43.1927436], [-71.8044745, 43.1927327], [-71.804459, 43.1858736]]]}},
{"type": "Feature", "properties": {"tile_id": "09475_02525", "min_e_ft": 947500, "min_n_ft": 252500, "lpc_file": "slg2026_lpc_09475_02525.laz", "dem_file": "slg2026_dem_09475_02525.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.8044745, 43.1927327], [-71.7950998, 43.1927436], [-71.7951142, 43.1996027], [-71.8044899, 43.1995918], [-71.8044745, 43.1927327]]]}},
{"type": "Feature", "properties": {"tile_id": "09500_02425", "min_e_ft": 950000, "min_n_ft": 242500, "lpc_file": "slg2026_lpc_09500_02425.laz", "dem_file": "slg2026_dem_09500_02425.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7950423, 43.165307], [-71.7856718, 43.1653172], [-71.7856852, 43.1721763], [-71.7950567, 43.1721662], [-71.7950423, 43.165307]]]}},
{"type": "Feature", "properties": {"tile_id": "09500_02450", "min_e_ft": 950000, "min_n_ft": 245000, "lpc_file": "slg2026_lpc_09500_02450.laz", "dem_file": "slg2026_dem_09500_02450.tif", "ort_file": "slg2026_ort_09500_02450.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7950567, 43.1721662], [-71.7856852, 43.1721763], [-71.7856985, 43.1790355], [-71.795071, 43.1790253], [-71.7950567, 43.1721662]]]}},
{"type": "Feature", "properties": {"tile_id": "09500_02475", "min_e_ft": 950000, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09500_02475.laz", "dem_file": "slg2026_dem_09500_02475.tif", "ort_file": "slg2026_ort_09500_02475.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.795071, 43.1790253], [-71.7856985, 43.1790355], [-71.7857118, 43.1858946], [-71.7950854, 43.1858845], [-71.795071, 43.1790253]]]}},
{"type": "Feature", "properties": {"tile_id": "09500_02500", "min_e_ft": 950000, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09500_02500.laz", "dem_file": "slg2026_dem_09500_02500.tif", "ort_file": "slg2026_ort_09500_02500.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7950854, 43.1858845], [-71.7857118, 43.1858946], [-71.7857251, 43.1927537], [-71.7950998, 43.1927436], [-71.7950854, 43.1858845]]]}},
{"type": "Feature", "properties": {"tile_id": "09500_02525", "min_e_ft": 950000, "min_n_ft": 252500, "lpc_file": "slg2026_lpc_09500_02525.laz", "dem_file": "slg2026_dem_09500_02525.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7950998, 43.1927436], [-71.7857251, 43.1927537], [-71.7857385, 43.1996129], [-71.7951142, 43.1996027], [-71.7950998, 43.1927436]]]}},
{"type": "Feature", "properties": {"tile_id": "09525_02450", "min_e_ft": 952500, "min_n_ft": 245000, "lpc_file": "slg2026_lpc_09525_02450.laz", "dem_file": "slg2026_dem_09525_02450.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7856852, 43.1721763], [-71.7763136, 43.1721857], [-71.7763259, 43.1790448], [-71.7856985, 43.1790355], [-71.7856852, 43.1721763]]]}},
{"type": "Feature", "properties": {"tile_id": "09525_02475", "min_e_ft": 952500, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09525_02475.laz", "dem_file": "slg2026_dem_09525_02475.tif", "ort_file": "slg2026_ort_09525_02475.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7856985, 43.1790355], [-71.7763259, 43.1790448], [-71.7763382, 43.185904], [-71.7857118, 43.1858946], [-71.7856985, 43.1790355]]]}},
{"type": "Feature", "properties": {"tile_id": "09525_02500", "min_e_ft": 952500, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09525_02500.laz", "dem_file": "slg2026_dem_09525_02500.tif", "ort_file": "slg2026_ort_09525_02500.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7857118, 43.1858946], [-71.7763382, 43.185904], [-71.7763505, 43.1927631], [-71.7857251, 43.1927537], [-71.7857118, 43.1858946]]]}},
{"type": "Feature", "properties": {"tile_id": "09525_02525", "min_e_ft": 952500, "min_n_ft": 252500, "lpc_file": "slg2026_lpc_09525_02525.laz", "dem_file": "slg2026_dem_09525_02525.tif", "ort_file": "slg2026_ort_09525_02525.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7857251, 43.1927537], [-71.7763505, 43.1927631], [-71.7763628, 43.1996222], [-71.7857385, 43.1996129], [-71.7857251, 43.1927537]]]}},
{"type": "Feature", "properties": {"tile_id": "09525_02550", "min_e_ft": 952500, "min_n_ft": 255000, "lpc_file": "slg2026_lpc_09525_02550.laz", "dem_file": "slg2026_dem_09525_02550.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7857385, 43.1996129], [-71.7763628, 43.1996222], [-71.7763751, 43.2064814], [-71.7857518, 43.206472], [-71.7857385, 43.1996129]]]}},
{"type": "Feature", "properties": {"tile_id": "09550_02475", "min_e_ft": 955000, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09550_02475.laz", "dem_file": "slg2026_dem_09550_02475.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7763259, 43.1790448], [-71.7669533, 43.1790534], [-71.7669646, 43.1859126], [-71.7763382, 43.185904], [-71.7763259, 43.1790448]]]}},
{"type": "Feature", "properties": {"tile_id": "09550_02500", "min_e_ft": 955000, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09550_02500.laz", "dem_file": "slg2026_dem_09550_02500.tif", "ort_file": "slg2026_ort_09550_02500.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7763382, 43.185904], [-71.7669646, 43.1859126], [-71.7669758, 43.1927717], [-71.7763505, 43.1927631], [-71.7763382, 43.185904]]]}},
{"type": "Feature", "properties": {"tile_id": "09550_02525", "min_e_ft": 955000, "min_n_ft": 252500, "lpc_file": "slg2026_lpc_09550_02525.laz", "dem_file": "slg2026_dem_09550_02525.tif", "ort_file": "slg2026_ort_09550_02525.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7763505, 43.1927631], [-71.7669758, 43.1927717], [-71.766987, 43.1996309], [-71.7763628, 43.1996222], [-71.7763505, 43.1927631]]]}},
{"type": "Feature", "properties": {"tile_id": "09550_02550", "min_e_ft": 955000, "min_n_ft": 255000, "lpc_file": "slg2026_lpc_09550_02550.laz", "dem_file": "slg2026_dem_09550_02550.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7763628, 43.1996222], [-71.766987, 43.1996309], [-71.7669983, 43.20649], [-71.7763751, 43.2064814], [-71.7763628, 43.1996222]]]}},
{"type": "Feature", "properties": {"tile_id": "09575_02475", "min_e_ft": 957500, "min_n_ft": 247500, "lpc_file": "slg2026_lpc_09575_02475.laz", "dem_file": "slg2026_dem_09575_02475.tif", "ort_file": null}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7669533, 43.1790534], [-71.7575808, 43.1790613], [-71.757591, 43.1859204], [-71.7669646, 43.1859126], [-71.7669533, 43.1790534]]]}},
{"type": "Feature", "properties": {"tile_id": "09575_02500", "min_e_ft": 957500, "min_n_ft": 250000, "lpc_file": "slg2026_lpc_09575_02500.laz", "dem_file": "slg2026_dem_09575_02500.tif", "ort_file": "slg2026_ort_09575_02500.tif"}, "geometry": {"type": "Polygon", "coordinates": [[[-71.7669646, 43.1859126], [-71.757591, 43.1859204], [-71.7576011, 43.1927796], [-71.7669758, 43.1927717], [-71.7669646, 43.1859126]]]}},

… (the rest is in the original file)
```
