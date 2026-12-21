# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SLG-2026-DEM-02.xml

[Open the file](output/SLG-2026-DEM-02.xml) · XML, 17 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Mink Brook Aerial Surveys, Inc.</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20261014</pubdate>
        <title>Stark Ledge 2026 Bare-Earth DEM, 2 ft</title>
        <edition>SLG-2026-DEM-02</edition>
        <geoform>raster digital data</geoform>
        <pubinfo>
          <pubplace>Manchester, NH</pubplace>
          <publish>Soucook River Hydro, LLC</publish>
        </pubinfo>
        <onlink>\\srh-nas02\rsarchive\SLG\2026\SLG-2026-DEM-02\</onlink>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Hydro-flattened bare-earth digital elevation model of the Stark Ledge Project on the Contoocook River, Hopkinton and Henniker, New Hampshire. Interpolated at a 2-foot cell size from ground-classified lidar returns collected 14 and 16 April 2026. Delivered as 50 GeoTIFF tiles, 2,500 ft by 2,500 ft, covering 11.2 square miles: the project pool, both shorelines to about 3,900 ft from the river centerline, the dam and the upper tailwater. Coordinates are NAD83(2011) New Hampshire State Plane (EPSG 6525) in US survey feet. Elevations are NAVD88 in US survey feet, GEOID18.</abstract>
      <purpose>Base terrain for shoreline management, flowage easement review and dam-break inundation modeling at Stark Ledge.</purpose>
      <supplinf>Collected under SRH-26-0417. Pool at 371.5 ft NAVD88 on all flight days (station log). Breaklines used for hydro-flattening (2D, for the pool and for streams over 100 ft wide) are filed with this dataset as slg2026_breaklines.gpkg. The tile index (slg2026_tile_index.geojson), flight lines (slg2026_flightlines.gpkg), vendor ground control (slg2026_control_mbas.csv), vendor report (SLG2026_Final_Project_Report.pdf, Rev 1, 6 October 2026) and check points (SLG2026_SRH_check_points.csv) are filed with SLG-2026-LPC-02. Tiles are named by their southwest corner in hundreds of feet, easting then northing. Use the three Depot Road bridge tiles (09550_02525, 09575_02500, 09575_02525) only as redelivered on 6 October 2026; the first versions had part of the bridge deck in the surface. Companion datasets: SLG-2026-LPC-02, SLG-2026-ORT-03.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260414</begdate>
          <enddate>20260416</enddate>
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
        <westbc>-71.8232</westbc>
        <eastbc>-71.7201</eastbc>
        <northbc>43.2271</northbc>
        <southbc>43.1653</southbc>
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
    <datacred>Mink Brook Aerial Surveys, Inc., Lebanon, NH (acquisition and processing). Check points by Soucook River Hydro survey crew.</datacred>
    <native>GeoTIFF, 32-bit floating point; TerraModeler 024</native>
    <crossref>
      <citeinfo>
        <origin>Eastmount Geospatial</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20180928</pubdate>
        <title>Stark Ledge 2018 Bare-Earth DEM, 3 ft (SLG-2018-DEM-01), superseded by this dataset</title>
        <geoform>raster digital data</geoform>
      </citeinfo>
    </crossref>
    <crossref>
      <citeinfo>
        <origin>Mink Brook Aerial Surveys, Inc.</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20260615</pubdate>
        <title>Stark Ledge 2026 Bare-Earth DEM, 2 ft (pilot tiles) (SLG-2026-DEM-01), pilot delivery, retired and replaced by this dataset</title>
        <geoform>raster digital data</geoform>
      </citeinfo>
    </crossref>
  </idinfo>
  <dataqual>
    <attracc>
      <attraccr>Cell values are elevations; their accuracy is given under Vertical Positional Accuracy.</attraccr>
    </attracc>
    <logic>Tiles are edge-matched with no gaps or overlaps. All 50 tiles share one coordinate system, cell size, data type and nodata value (-999999). Water surfaces are flat bank to bank and step down in the direction of flow.</logic>
    <complete>Complete for the 50-tile footprint; tiles are full, with no clipping. Bridges are removed; culverts and the dam are retained as ground. Water areas hold the flattened water surface at the time of flight, not the bed: there is no bathymetry in this model. Ground returns are thin under dense softwood on the south shore in tiles 09500_02450 and 09525_02475, so the surface there rests on fewer points.</complete>
    <posacc>
      <horizpa>
        <horizpar>Not tested on this product. Lidar horizontal accuracy reported by the vendor, calculated from flying height and GNSS/IMU error: 0.13 m (0.43 ft) RMSEr.</horizpar>
      </horizpa>
      <vertacc>
        <vertaccr>DEM grid elevations tested by Soucook River Hydro against 24 non-vegetated and 14 vegetated check points surveyed by RTK GNSS on 5 and 6 May 2026 and withheld from the vendor. Non-vegetated: RMSEz 0.042 m (0.137 ft), NVA 0.082 m (0.268 ft) at the 95% confidence level. Vegetated: VVA 0.123 m (0.404 ft) at the 95th percentile. The vendor reports NVA 0.056 m (0.184 ft) at 30 points and VVA 0.073 m (0.240 ft) at 20 points of its own.</vertaccr>
        <qvertpa>
          <vertaccv>0.082</vertaccv>
          <vertacce>NVA at the 95% confidence level, 1.96 x RMSEz, 24 check points, meters</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <origin>Soucook River Hydro, LLC</origin>
            <pubdate>20261014</pubdate>
            <title>Stark Ledge 2026 Classified Lidar Point Cloud, 13.9 pls/m²</title>
            <geoform>lidar point cloud</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260414</begdate>
              <enddate>20260416</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SLG-2026-LPC-02</srccitea>
        <srccontr>Ground-classified (class 2) returns used as the elevation source.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>20260924</pubdate>
            <title>Stark Ledge 2026 hydro-flattening breaklines (slg2026_breaklines.gpkg)</title>
            <geoform>vector digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260414</begdate>
              <enddate>20260416</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SLG 2026 breaklines</srccitea>
        <srccontr>Water surface limits for flattening the pool and streams over 100 ft wide.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 ground control, 12 points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260409</begdate>
              <enddate>20260410</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>MBAS ground control 2026</srccitea>
        <srccontr>Vertical reference for the lidar, through swath calibration.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Soucook River Hydro, LLC</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 survey check points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260505</begdate>
              <enddate>20260506</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SRH check points 2026</srccitea>
        <srccontr>Independent test of vertical accuracy.</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>Lidar acquired with a RIEGL VQ-1560 II-S (1064 nm) from 5,200 ft above ground in two lifts, 14 and 16 April 2026, leaf-off and snow-free, 55 percent sidelap, aggregate nominal pulse density 13.9 pulses per square meter.</procdesc>
        <procdate>20260416</procdate>
      </procstep>
      <procstep>
        <procdesc>Trajectories post-processed, swaths calibrated and adjusted to 12 ground control points.</procdesc>
        <srcused>MBAS ground control 2026</srcused>
        <procdate>20260430</procdate>
      </procstep>
      <procstep>
        <procdesc>Returns classified to classes 1, 2, 7, 9, 17, 18 and 20 by automated routine and a manual edit of every tile.</procdesc>
        <srcused>SLG-2026-LPC-02</srcused>
        <procdate>20260710</procdate>
      </procstep>
      <procstep>
        <procdesc>Breaklines compiled for the pool and for streams over 100 ft wide. Class 2 returns and breaklines triangulated and sampled to a 2 ft grid; class 20 returns left out; bridges removed. Tiles written as 32-bit GeoTIFF.</procdesc>
        <srcused>SLG-2026-LPC-02</srcused>
        <srcused>SLG 2026 breaklines</srcused>

… (the rest is in the original file)
```

## SLG-2026-LPC-02.xml

[Open the file](output/SLG-2026-LPC-02.xml) · XML, 18 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Mink Brook Aerial Surveys, Inc.</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20261014</pubdate>
        <title>Stark Ledge 2026 Classified Lidar Point Cloud, 13.9 pls/m²</title>
        <edition>SLG-2026-LPC-02</edition>
        <geoform>lidar point cloud</geoform>
        <pubinfo>
          <pubplace>Manchester, NH</pubplace>
          <publish>Soucook River Hydro, LLC</publish>
        </pubinfo>
        <onlink>\\srh-nas02\rsarchive\SLG\2026\SLG-2026-LPC-02\</onlink>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Classified lidar point cloud of the Stark Ledge Project on the Contoocook River, Hopkinton and Henniker, New Hampshire. Collected 14 and 16 April 2026 at an aggregate nominal pulse density of 13.9 pulses per square meter (QL1). Delivered as 50 LAZ tiles, 2,500 ft by 2,500 ft, covering 11.2 square miles: the project pool, both shorelines to about 3,900 ft from the river centerline, the dam and the upper tailwater. 616,966,217 points in LAS 1.4, point format 6. Coordinates are NAD83(2011) New Hampshire State Plane (EPSG 6525) in US survey feet. Elevations are NAVD88 in US survey feet, GEOID18.</abstract>
      <purpose>Elevation source for the 2026 bare-earth DEM, and base data for shoreline management, flowage easement review and dam-break inundation modeling at Stark Ledge.</purpose>
      <supplinf>Collected under SRH-26-0417. Pool at 371.5 ft NAVD88 on all flight days (station log). The tile index (slg2026_tile_index.geojson), flight lines (slg2026_flightlines.gpkg), vendor ground control (slg2026_control_mbas.csv), vendor report (SLG2026_Final_Project_Report.pdf, Rev 1, 6 October 2026) and check points (SLG2026_SRH_check_points.csv) are filed with this dataset. Tiles are named by their southwest corner in hundreds of feet, easting then northing. Breaklines are filed with SLG-2026-DEM-02. Companion datasets: SLG-2026-DEM-02, SLG-2026-ORT-03.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260414</begdate>
          <enddate>20260416</enddate>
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
        <westbc>-71.8232</westbc>
        <eastbc>-71.7201</eastbc>
        <northbc>43.2271</northbc>
        <southbc>43.1653</southbc>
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
        <themekey>LPC</themekey>
      </theme>
      <theme>
        <themekt>None</themekt>
        <themekey>lidar</themekey>
        <themekey>classified point cloud</themekey>
        <themekey>LAS 1.4</themekey>
        <themekey>leaf-off</themekey>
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
    <datacred>Mink Brook Aerial Surveys, Inc., Lebanon, NH (acquisition and processing). Check points by Soucook River Hydro survey crew.</datacred>
    <native>LAZ 1.4 (LAS 1.4, point format 6, LAZ compressed); TerraScan 024</native>
    <crossref>
      <citeinfo>
        <origin>Eastmount Geospatial</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20180928</pubdate>
        <title>Stark Ledge 2018 Classified Lidar Point Cloud, 3.4 pls/m² (SLG-2018-LPC-01), superseded by this dataset</title>
        <geoform>lidar point cloud</geoform>
      </citeinfo>
    </crossref>
    <crossref>
      <citeinfo>
        <origin>Mink Brook Aerial Surveys, Inc.</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20260615</pubdate>
        <title>Stark Ledge 2026 Classified Lidar Point Cloud, 13.8 pls/m² (pilot tiles) (SLG-2026-LPC-01), pilot delivery, retired and replaced by this dataset</title>
        <geoform>lidar point cloud</geoform>
      </citeinfo>
    </crossref>
  </idinfo>
  <dataqual>
    <attracc>
      <attraccr>Every return carries an ASPRS class code; codes are listed under Entity and Attribute Information. Classes were assigned by automated routine and a manual edit of every tile. The vendor report gives no classification error rate.</attraccr>
    </attracc>
    <logic>Tiles meet with no gaps or overlaps. All 50 tiles share one coordinate system, LAS version and point format. Overlap and withheld points are kept in the files and carry the LAS flags; filter on the flags before use. GPS time is adjusted standard GPS time. Median swath-to-swath difference in overlap, reported by the vendor, is 0.021 m (0.07 ft) RMSDz against a limit of 0.08 m.</logic>
    <complete>Complete for the 50-tile footprint; tiles are full, with no clipping. Returns from open water at 1064 nm are few, so the pool surface is sparse or empty and nothing below water is mapped. Apart from the pool there are no voids larger than 4 x ANPS squared (vendor report). Ground points are thin under dense softwood on the south shore in tiles 09500_02450 and 09525_02475.</complete>
    <posacc>
      <horizpa>
        <horizpar>Not tested on this product. Lidar horizontal accuracy reported by the vendor, calculated from flying height and GNSS/IMU error: 0.13 m (0.43 ft) RMSEr.</horizpar>
      </horizpa>
      <vertacc>
        <vertaccr>TIN surface of the point cloud tested by Soucook River Hydro against 24 non-vegetated and 14 vegetated check points surveyed by RTK GNSS on 5 and 6 May 2026 and withheld from the vendor. Non-vegetated: RMSEz 0.032 m (0.106 ft), NVA 0.063 m (0.207 ft) at the 95% confidence level. Vegetated: VVA 0.105 m (0.344 ft) at the 95th percentile. The vendor reports NVA 0.051 m (0.168 ft) at 30 points and VVA 0.077 m (0.253 ft) at 20 points of its own.</vertaccr>
        <qvertpa>
          <vertaccv>0.063</vertaccv>
          <vertacce>NVA at the 95% confidence level, 1.96 x RMSEz, 24 check points, meters</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 raw lidar swaths, RIEGL VQ-1560 II-S</title>
            <geoform>lidar point cloud</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260414</begdate>
              <enddate>20260416</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>MBAS lidar swaths 2026</srccitea>
        <srccontr>Source of all returns in the point cloud.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 ground control, 12 points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260409</begdate>
              <enddate>20260410</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>MBAS ground control 2026</srccitea>
        <srccontr>Calibration of the lidar swaths.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Soucook River Hydro, LLC</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 survey check points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260505</begdate>
              <enddate>20260506</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SRH check points 2026</srccitea>
        <srccontr>Independent test of vertical accuracy.</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>Lidar acquired with a RIEGL VQ-1560 II-S (1064 nm) from 5,200 ft above ground in two lifts, 14 and 16 April 2026, leaf-off and snow-free, 58 degree field of view, 55 percent sidelap, seven block lines and two cross lines, aggregate nominal pulse density 13.9 pulses per square meter.</procdesc>
        <srcused>MBAS lidar swaths 2026</srcused>
        <procdate>20260416</procdate>
      </procstep>
      <procstep>
        <procdesc>Trajectories post-processed in POSPac MMS 8.9. Swaths extracted in RiPROCESS 1.9, calibrated and adjusted to each other and to 12 ground control points.</procdesc>
        <srcused>MBAS lidar swaths 2026</srcused>
        <srcused>MBAS ground control 2026</srcused>
        <procdate>20260430</procdate>
      </procstep>
      <procstep>
        <procdesc>Returns classified to classes 1, 2, 7, 9, 17, 18 and 20 by TerraScan routines and a manual edit of every tile. Written as LAS 1.4, point format 6, LAZ compressed.</procdesc>
        <srcused>MBAS lidar swaths 2026</srcused>
        <procdate>20260710</procdate>
      </procstep>
      <procstep>
        <procdesc>All 50 tiles delivered to Soucook River Hydro (DEL-01). None was changed by the later redelivery of three DEM tiles (DEL-02).</procdesc>
        <procdate>20260924</procdate>
      </procstep>
      <procstep>
        <procdesc>Checked by Soucook River Hydro for tile coverage against the manifest, checksums, edge match and header values. Accepted without rework.</procdesc>
        <procdate>20261014</procdate>
      </procstep>
      <procstep>
        <procdesc>Accuracy statistics computed by Soucook River Hydro from the check points during cataloging, under RS-STD-04 section 8.</procdesc>
        <srcused>SRH check points 2026</srcused>
        <procdate>20261019</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Point</direct>
    <ptvctinf>
      <sdtsterm>

… (the rest is in the original file)
```

## SLG-2026-ORT-03.xml

[Open the file](output/SLG-2026-ORT-03.xml) · XML, 16 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Mink Brook Aerial Surveys, Inc.</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20261014</pubdate>
        <title>Stark Ledge 2026 Orthoimagery, 0.25 ft</title>
        <edition>SLG-2026-ORT-03</edition>
        <geoform>remote-sensing image</geoform>
        <pubinfo>
          <pubplace>Manchester, NH</pubplace>
          <publish>Soucook River Hydro, LLC</publish>
        </pubinfo>
        <onlink>\\srh-nas02\rsarchive\SLG\2026\SLG-2026-ORT-03\</onlink>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Four-band (red, green, blue, near infrared) orthoimagery of the Stark Ledge Project on the Contoocook River, Hopkinton and Henniker, New Hampshire. Collected leaf-off on 16 and 21 April 2026 at a 0.25-foot pixel size. Delivered as 24 GeoTIFF tiles, 2,500 ft by 2,500 ft, covering 5.4 square miles: the tiles that touch the project pool and its near shoreline, including the dam. This is a smaller area than the 2026 lidar and DEM. Coordinates are NAD83(2011) New Hampshire State Plane (EPSG 6525) in US survey feet.</abstract>
      <purpose>Base imagery for shoreline management, flowage easement review and site monitoring at Stark Ledge.</purpose>
      <supplinf>Collected under SRH-26-0417. Pool at 371.5 ft NAVD88 on all flight days (station log). The tile index (slg2026_tile_index.geojson), flight lines (slg2026_flightlines.gpkg), vendor ground control (slg2026_control_mbas.csv), vendor report (SLG2026_Final_Project_Report.pdf, Rev 1, 6 October 2026) and check points (SLG2026_SRH_check_points.csv) are filed with SLG-2026-LPC-02. Tiles are named by their southwest corner in hundreds of feet, easting then northing. Companion datasets: SLG-2026-LPC-02, SLG-2026-DEM-02. Finer imagery of the dam and spillway from 12 May 2026 is cataloged separately as SLG-2026-ORT-02 and stays current.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260416</begdate>
          <enddate>20260421</enddate>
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
        <westbc>-71.8138</westbc>
        <eastbc>-71.7295</eastbc>
        <northbc>43.2202</northbc>
        <southbc>43.1721</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>imageryBaseMapsEarthCover</themekey>
        <themekey>inlandWaters</themekey>
      </theme>
      <theme>
        <themekt>SRH product code</themekt>
        <themekey>ORT</themekey>
      </theme>
      <theme>
        <themekt>None</themekt>
        <themekey>orthoimagery</themekey>
        <themekey>aerial photography</themekey>
        <themekey>4-band</themekey>
        <themekey>near infrared</themekey>
        <themekey>leaf-off</themekey>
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
    <datacred>Mink Brook Aerial Surveys, Inc., Lebanon, NH (acquisition and processing). Check points by Soucook River Hydro survey crew.</datacred>
    <native>GeoTIFF, 4-band, 8-bit unsigned integer; OrthoVista 14.1</native>
    <crossref>
      <citeinfo>
        <origin>Eastmount Geospatial</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20180928</pubdate>
        <title>Stark Ledge 2018 Orthoimagery, 0.5 ft (SLG-2018-ORT-01), superseded by this dataset</title>
        <geoform>remote-sensing image</geoform>
      </citeinfo>
    </crossref>
    <crossref>
      <citeinfo>
        <origin>Mink Brook Aerial Surveys, Inc.</origin>
        <origin>Soucook River Hydro, LLC</origin>
        <pubdate>20260615</pubdate>
        <title>Stark Ledge 2026 Orthoimagery, 0.25 ft (pilot tiles) (SLG-2026-ORT-01), pilot delivery, retired and replaced by this dataset</title>
        <geoform>remote-sensing image</geoform>
      </citeinfo>
    </crossref>
  </idinfo>
  <dataqual>
    <attracc>
      <attraccr>Pixel values are color-balanced 8-bit brightness for visual use. They are not calibrated to reflectance.</attraccr>
    </attracc>
    <logic>Tiles are edge-matched with no gaps or overlaps. All 24 tiles share one coordinate system, pixel size, band order and data type.</logic>
    <complete>Complete for the 24-tile footprint; tiles are full, with no clipping. No cloud in the mosaic. Light haze shadow remains along the north edge of tile 09600_02550. Elevated objects such as the Depot Road bridge deck were corrected by hand; other tall structures and trees show normal lean.</complete>
    <posacc>
      <horizpa>
        <horizpar>Tested by Soucook River Hydro against 15 photo-identifiable check points (paint stripes and concrete or asphalt features) surveyed by RTK GNSS on 5 and 6 May 2026 and withheld from the vendor. RMSEx 0.049 m (0.162 ft), RMSEy 0.057 m (0.186 ft), RMSEr 0.075 m (0.246 ft). Horizontal accuracy 0.130 m (0.427 ft) at the 95% confidence level. The vendor reports RMSEr 0.056 m (0.184 ft) at 20 points of its own.</horizpar>
        <qhorizpa>
          <horizpav>0.130</horizpav>
          <horizpae>Horizontal accuracy at the 95% confidence level, 1.7308 x RMSEr, 15 check points, meters</horizpae>
        </qhorizpa>
      </horizpa>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 aerial frames, Phase One iXM-RS 4-Band</title>
            <geoform>remote-sensing image</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260416</begdate>
              <enddate>20260421</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>MBAS aerial frames 2026</srccitea>
        <srccontr>Source of all pixel values.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 bare-earth DEM, first build of 14 August 2026</title>
            <geoform>raster digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260414</begdate>
              <enddate>20260416</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>MBAS DEM 14 August 2026</srccitea>
        <srccontr>Terrain surface for rectification. First build of SLG-2026-DEM-02, before the three Depot Road bridge tiles were rebuilt.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Mink Brook Aerial Surveys, Inc.</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 ground control, 12 points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260409</begdate>
              <enddate>20260410</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>MBAS ground control 2026</srccitea>
        <srccontr>Control for aerotriangulation.</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Soucook River Hydro, LLC</origin>
            <pubdate>Unpublished material</pubdate>
            <title>Stark Ledge 2026 survey check points</title>
            <geoform>tabular digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260505</begdate>
              <enddate>20260506</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>SRH check points 2026</srccitea>
        <srccontr>Independent test of horizontal accuracy, photo-identifiable points only.</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>Imagery acquired with a Phase One iXM-RS 4-Band camera from 6,000 ft above ground near midday, leaf-off, 60 percent forward overlap and 30 percent sidelap, native ground sample distance 0.25 ft. Lines 301 to 306 flown 16 April 2026; lines 304 and 305 repeated 21 April 2026 because of cloud shadow.</procdesc>
        <srcused>MBAS aerial frames 2026</srcused>
        <procdate>20260421</procdate>
      </procstep>
      <procstep>
        <procdesc>Aerotriangulation in Inpho MATCH-AT with 12 ground control points, sigma naught 2.6 micrometers. Frames rectified to the 2026 bare-earth DEM in OrthoMaster, mosaicked and color balanced in OrthoVista. Elevated objects such as the Depot Road bridge deck corrected by hand. Tiles written as 4-band, 8-bit GeoTIFF. Date given is completion of the mosaic.</procdesc>
        <srcused>MBAS aerial frames 2026</srcused>
        <srcused>MBAS DEM 14 August 2026</srcused>
        <srcused>MBAS ground control 2026</srcused>
        <procdate>20260821</procdate>
      </procstep>
      <procstep>
        <procdesc>All 24 tiles delivered to Soucook River Hydro (DEL-01). None was changed when three DEM tiles at the Depot Road bridge were rebuilt and redelivered (DEL-02, 6 October 2026).</procdesc>
        <procdate>20260924</procdate>
      </procstep>
      <procstep>
        <procdesc>Checked by Soucook River Hydro for tile coverage against the manifest, checksums, edge match and header values. Accepted without rework.</procdesc>
        <procdate>20261014</procdate>
      </procstep>
      <procstep>
        <procdesc>Accuracy statistics computed by Soucook River Hydro from the check points during cataloging, under RS-STD-04 section 8.</procdesc>
        <srcused>SRH check points 2026</srcused>
        <procdate>20261019</procdate>

… (the rest is in the original file)
```

## SRH\_RS\_Catalog.xlsx

[Open the file](output/SRH_RS_Catalog.xlsx) · Excel workbook, 29 KB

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

… (10 more rows and more columns in the original file)

**Sheet: Holdings**

| Holdings by site (Active and Provisional datasets) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site | LPC | DEM | DSM | ORT | BTH | TIR | SON | Datasets | Size GB |
| SLG | 2 | 2 | 0 | 3 | 1 | 1 | 0 | 9 | 25 |
| BGM | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 | 4.5 |
| TNF | 1 | 1 | 0 | 2 | 0 | 1 | 0 | 5 | 8 |
| RVH | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 5 | 22.8 |
| PKE | 1 | 1 | 0 | 2 | 1 | 1 | 1 | 7 | 53.2 |
| SWB | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 4 | 6.3 |
| QRR | 1 | 1 | 1 | 2 | 0 | 0 | 0 | 5 | 10.3 |
| CMF | 1 | 1 | 0 | 2 | 0 | 0 | 0 | 4 | 7.7 |
| MYD | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 | 1.2 |
| REG | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 155 |
| Total | 10 | 10 | 2 | 17 | 3 | 4 | 1 | 47 | 294 |
| Superseded / Retired, all sites (GB) |   |   |   |   |   |   |   |   | 62.9 |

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
| 2026-10-19 | SF | SLG-2026-LPC-02 | Added |
| 2026-10-19 | SF | SLG-2026-DEM-02 | Added |
| 2026-10-19 | SF | SLG-2026-ORT-03 | Added |
| 2026-10-19 | SF | SLG-2026-LPC-01 | Status Provisional to Retired, by SLG-2026-LPC-02 |
| 2026-10-19 | SF | SLG-2026-DEM-01 | Status Provisional to Retired, by SLG-2026-DEM-02 |
| 2026-10-19 | SF | SLG-2026-ORT-01 | Status Provisional to Retired, by SLG-2026-ORT-03 |
| 2026-10-19 | SF | SLG-2018-LPC-01 | Status Active to Superseded, by SLG-2026-LPC-02 |
| 2026-10-19 | SF | SLG-2018-DEM-01 | Status Active to Superseded, by SLG-2026-DEM-02 |
| 2026-10-19 | SF | SLG-2018-ORT-01 | Status Active to Superseded, by SLG-2026-ORT-03 |
