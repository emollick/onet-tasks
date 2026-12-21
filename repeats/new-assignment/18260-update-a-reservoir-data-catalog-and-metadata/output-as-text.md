# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LSR\_2026\_BATHYDEM\_v01.xml

[Open the file](output/LSR_2026_BATHYDEM_v01.xml) · XML, 11 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20260930</pubdate>
        <title>Laurel Shoals Reservoir Bathymetric DEM, 2026</title>
        <geoform>raster digital data</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Seamless bathymetric and topographic elevation model of Laurel Shoals Reservoir, Pickens County, South Carolina, from the dam to the 1,120 ft contour. The submerged part is from a multibeam sonar survey made 9 to 13 March and 24 March 2026. The part above elevation 1,086 ft is from UAS lidar flown 17 and 18 February 2026. Cell size is 3 ft. Elevations are NAVD 88 in international feet.</abstract>
      <purpose>Part of the 2026 survey of Laurel Shoals Reservoir, the first whole-reservoir survey since Hurricane Helene. Supports the capacity table update and the sediment program.</purpose>
      <supplinf>EPSG codes: 6570 horizontal, 8228 vertical. Geoid model: GEOID18. Coordinates are NAD83(2011) epoch 2010.00. Sensors: Norbit iWBMSe multibeam sonar and RIEGL miniVUX-3UAV lidar.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260217</begdate>
          <enddate>20260324</enddate>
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
        <westbc>-82.64333</westbc>
        <eastbc>-82.61341</eastbc>
        <northbc>35.05084</northbc>
        <southbc>35.00514</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>elevation</themekey>
        <themekey>inlandWaters</themekey>
      </theme>
      <theme>
        <themekt>OVWA Type Keywords</themekt>
        <themekey>bathymetry</themekey>
        <themekey>DEM</themekey>
      </theme>
      <place>
        <placekt>None</placekt>
        <placekey>Laurel Shoals Reservoir</placekey>
        <placekey>Pickens County</placekey>
        <placekey>South Carolina</placekey>
      </place>
    </keywords>
    <accconst>Restricted. Authority staff and approved contractors only. Contains water supply infrastructure information.</accconst>
    <useconst>Not for navigation. Not a boundary or property survey. Users are responsible for checking that the data suit their purpose. Credit the Oolenoy Valley Water Authority.</useconst>
    <ptcontac>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </ptcontac>
    <datacred>Blue Wall Hydrographic, LLC</datacred>
  </idinfo>
  <dataqual>
    <logic>Cells hold a single bare-earth or lakebed elevation. The file opens and was checked for coordinate system and extent. No faults remain. Mean step at the sonar to lidar join is 0.03 ft.</logic>
    <complete>Covers the whole reservoir and shoreline to elevation 1,120 ft. At the head of the upper arm, 11.4 acres on the post-storm delta were too shallow for the sonar boat and still wet at drawdown. Elevations there are interpolated.</complete>
    <posacc>
      <horizpa>
        <horizpar>Horizontal accuracy was not tested against checkpoints. Expected horizontal RMSE is 0.5 ft, from the sensor and positioning specifications.</horizpar>
        <qhorizpa>
          <horizpav>0.152</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
      <vertacc>
        <vertaccr>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. RMSEz 0.24 ft for submerged cells (31 pole and lead line soundings) and 0.13 ft for exposed cells (32 checkpoints). The value below is the submerged figure.</vertaccr>
        <qvertpa>
          <vertaccv>0.073</vertaccv>
          <vertacce>RMSE in meters. See the report text for feet and method.</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Blue Wall Hydrographic, LLC</origin>
            <pubdate>20260930</pubdate>
            <title>Laurel Shoals Reservoir Bathymetric Soundings, 2026</title>
            <geoform>vector digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260309</begdate>
              <enddate>20260324</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>LSR_2026_BATHYPTS_v01</srccitea>
        <srccontr>Lakebed elevations below 1,086 ft</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Blue Wall Hydrographic, LLC</origin>
            <pubdate>20260930</pubdate>
            <title>Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2026</title>
            <geoform>vector digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260217</begdate>
              <enddate>20260218</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>LSR_2026_LIDAR_v01</srccitea>
        <srccontr>Ground elevations above 1,086 ft</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>Lidar ground points and soundings combined in one terrain surface, joined at elevation 1,086 ft. Mean step at the join was 0.03 ft.</procdesc>
        <srcused>LSR_2026_BATHYPTS_v01</srcused>
        <srcused>LSR_2026_LIDAR_v01</srcused>
        <procdate>20260512</procdate>
      </procstep>
      <procstep>
        <procdesc>Surface gridded to 3 ft by natural neighbor, clipped at elevation 1,120 ft and written as a Cloud Optimized GeoTIFF with DEFLATE compression.</procdesc>
        <procdate>20260520</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Raster</direct>
    <rastinfo>
      <rasttype>Grid Cell</rasttype>
      <rowcount>5500</rowcount>
      <colcount>2900</colcount>
    </rastinfo>
  </spdoinfo>
  <spref>
    <horizsys>
      <planar>
        <gridsys>
          <gridsysn>State Plane Coordinate System 1983</gridsysn>
          <spcs>
            <spcszone>3900</spcszone>
            <lambertc>
              <stdparll>32.5</stdparll>
              <stdparll>34.833333</stdparll>
              <longcm>-81.0</longcm>
              <latprjo>31.833333</latprjo>
              <feast>2000000.0</feast>
              <fnorth>0.0</fnorth>
            </lambertc>
          </spcs>
        </gridsys>
        <planci>
          <plance>row and column</plance>
          <coordrep>
            <absres>3</absres>
            <ordres>3</ordres>
          </coordrep>
          <plandu>international feet</plandu>
        </planci>
      </planar>
      <geodetic>
        <horizdn>North American Datum of 1983 (2011)</horizdn>
        <ellips>Geodetic Reference System 80</ellips>
        <semiaxis>6378137.0</semiaxis>
        <denflat>298.257222101</denflat>
      </geodetic>
    </horizsys>
    <vertdef>
      <altsys>
        <altdatum>North American Vertical Datum of 1988</altdatum>
        <altres>0.01</altres>
        <altunits>international feet</altunits>
        <altenc>Explicit elevation coordinate included with horizontal coordinates</altenc>
      </altsys>
    </vertdef>
  </spref>
  <eainfo>
    <detailed>
      <enttyp>
        <enttypl>LSR_2026_BATHYDEM_v01.tif</enttypl>
        <enttypd>Single band elevation grid, 32-bit floating point. NoData is -9999.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>Value</attrlabl>
        <attrdef>Elevation of the ground or lakebed at the cell</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>988.34</rdommin>
            <rdommax>1120.00</rdommax>
            <attrunit>international feet</attrunit>
          </rdom>
        </attrdomv>
      </attr>
    </detailed>
  </eainfo>
  <distinfo>
    <distrib>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </distrib>
    <resdesc>LSR_2026_BATHYDEM_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>COG</formname>
          <transize>41.7</transize>
        </digtinfo>
        <digtopt>
          <offoptn>
            <offmedia>Copy on request from the Authority</offmedia>
            <recfmt>As stored</recfmt>
          </offoptn>
        </digtopt>
      </digform>
      <fees>None</fees>
    </stdorder>
  </distinfo>
  <metainfo>
    <metd>20261015</metd>
    <metc>
      <cntinfo>
        <cntorgp>
          <cntorg>Blue Wall Hydrographic, LLC</cntorg>
          <cntper>Alexis Jacobs</cntper>
        </cntorgp>
        <cntpos>Geospatial Data Manager</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>118-B Rutherford Street</address>
          <city>Greenville</city>
          <state>SC</state>
          <postal>29609</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0176</cntvoice>
        <cntemail>archive@bluewallhydro.com</cntemail>
      </cntinfo>
    </metc>
    <metstdn>FGDC Content Standard for Digital Geospatial Metadata</metstdn>
    <metstdv>FGDC-STD-001-1998</metstdv>
  </metainfo>
</metadata>
```

## LSR\_2026\_BATHYPTS\_v01.xml

[Open the file](output/LSR_2026_BATHYPTS_v01.xml) · XML, 9 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20260930</pubdate>
        <title>Laurel Shoals Reservoir Bathymetric Soundings, 2026</title>
        <geoform>vector digital data</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Multibeam soundings of the whole of Laurel Shoals Reservoir, Pickens County, South Carolina, surveyed 9 to 13 March 2026 with fill lines in two arms on 24 March 2026. Collected from a 19 ft skiff with a Norbit iWBMSe multibeam sonar at 400 kHz and tightly coupled GNSS and inertial positioning. One sounding per 1 ft cell, as lakebed elevation in NAVD 88 international feet.</abstract>
      <purpose>Part of the 2026 survey of Laurel Shoals Reservoir, the first whole-reservoir survey since Hurricane Helene. Supplies the lakebed elevations for the 2026 bathymetric DEM and supports the capacity table update and the sediment program.</purpose>
      <supplinf>EPSG codes: 6570 horizontal, 8228 vertical. Geoid model: GEOID18. Coordinates are NAD83(2011) epoch 2010.00. Sensor: Norbit iWBMSe multibeam sonar.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260309</begdate>
          <enddate>20260324</enddate>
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
        <westbc>-82.64309</westbc>
        <eastbc>-82.61384</eastbc>
        <northbc>35.04934</northbc>
        <southbc>35.00538</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>elevation</themekey>
        <themekey>inlandWaters</themekey>
      </theme>
      <theme>
        <themekt>OVWA Type Keywords</themekt>
        <themekey>bathymetry</themekey>
        <themekey>soundings</themekey>
      </theme>
      <place>
        <placekt>None</placekt>
        <placekey>Laurel Shoals Reservoir</placekey>
        <placekey>Pickens County</placekey>
        <placekey>South Carolina</placekey>
      </place>
    </keywords>
    <accconst>Restricted. Authority staff and approved contractors only. Contains water supply infrastructure information.</accconst>
    <useconst>Not for navigation. Not a boundary or property survey. Users are responsible for checking that the data suit their purpose. Credit the Oolenoy Valley Water Authority.</useconst>
    <ptcontac>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </ptcontac>
    <datacred>Blue Wall Hydrographic, LLC</datacred>
  </idinfo>
  <dataqual>
    <logic>One point per 1 ft cell from a CUBE surface. All points carry class 40, bathymetric point. The file opens and was checked for coordinate system, extent and duplicate points. No faults remain. Sonar crosslines agreed with the main lines to 0.15 ft (one standard deviation).</logic>
    <complete>Full coverage of water deeper than about 3 ft, about 808 acres. Shallower water was not surveyed. This includes 11.4 acres on the post-storm delta at the head of the upper arm, where the water was too shallow for the boat.</complete>
    <posacc>
      <horizpa>
        <horizpar>Horizontal accuracy was not tested against checkpoints. Expected horizontal RMSE is 0.5 ft, from the sensor and positioning specifications.</horizpar>
        <qhorizpa>
          <horizpav>0.152</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
      <vertacc>
        <vertaccr>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. RMSEz 0.21 ft from 31 pole and lead line soundings.</vertaccr>
        <qvertpa>
          <vertaccv>0.064</vertaccv>
          <vertacce>RMSE in meters. See the report text for feet and method.</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <procstep>
        <procdesc>Vessel trajectory post-processed, sound speed and patch test corrections applied in QPS Qimera.</procdesc>
        <procdate>20260402</procdate>
      </procstep>
      <procstep>
        <procdesc>Soundings cleaned and a 1 ft CUBE surface made.</procdesc>
        <procdate>20260416</procdate>
      </procstep>
      <procstep>
        <procdesc>Surface nodes exported to LAZ as bathymetric points, class 40.</procdesc>
        <procdate>20260421</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Point</direct>
    <ptvctinf>
      <sdtsterm>
        <sdtstype>Point</sdtstype>
        <ptvctcnt>35214886</ptvctcnt>
      </sdtsterm>
    </ptvctinf>
  </spdoinfo>
  <spref>
    <horizsys>
      <planar>
        <gridsys>
          <gridsysn>State Plane Coordinate System 1983</gridsysn>
          <spcs>
            <spcszone>3900</spcszone>
            <lambertc>
              <stdparll>32.5</stdparll>
              <stdparll>34.833333</stdparll>
              <longcm>-81.0</longcm>
              <latprjo>31.833333</latprjo>
              <feast>2000000.0</feast>
              <fnorth>0.0</fnorth>
            </lambertc>
          </spcs>
        </gridsys>
        <planci>
          <plance>coordinate pair</plance>
          <coordrep>
            <absres>0.01</absres>
            <ordres>0.01</ordres>
          </coordrep>
          <plandu>international feet</plandu>
        </planci>
      </planar>
      <geodetic>
        <horizdn>North American Datum of 1983 (2011)</horizdn>
        <ellips>Geodetic Reference System 80</ellips>
        <semiaxis>6378137.0</semiaxis>
        <denflat>298.257222101</denflat>
      </geodetic>
    </horizsys>
    <vertdef>
      <altsys>
        <altdatum>North American Vertical Datum of 1988</altdatum>
        <altres>0.01</altres>
        <altunits>international feet</altunits>
        <altenc>Explicit elevation coordinate included with horizontal coordinates</altenc>
      </altsys>
    </vertdef>
  </spref>
  <eainfo>
    <detailed>
      <enttyp>
        <enttypl>LSR_2026_BATHYPTS_v01.laz</enttypl>
        <enttypd>LAS 1.4 point format 6 point cloud.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>Z</attrlabl>
        <attrdef>Lakebed elevation</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>988.4</rdommin>
            <rdommax>1087.1</rdommax>
            <attrunit>international feet</attrunit>
          </rdom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>Classification</attrlabl>
        <attrdef>Point class</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <edom>
            <edomv>40</edomv>
            <edomvd>Bathymetric point</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
      </attr>
    </detailed>
  </eainfo>
  <distinfo>
    <distrib>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </distrib>
    <resdesc>LSR_2026_BATHYPTS_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>LAZ</formname>
          <transize>206.9</transize>
        </digtinfo>
        <digtopt>
          <offoptn>
            <offmedia>Copy on request from the Authority</offmedia>
            <recfmt>As stored</recfmt>
          </offoptn>
        </digtopt>
      </digform>
      <fees>None</fees>
    </stdorder>
  </distinfo>
  <metainfo>
    <metd>20261015</metd>
    <metc>
      <cntinfo>
        <cntorgp>
          <cntorg>Blue Wall Hydrographic, LLC</cntorg>
          <cntper>Alexis Jacobs</cntper>
        </cntorgp>
        <cntpos>Geospatial Data Manager</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>118-B Rutherford Street</address>
          <city>Greenville</city>
          <state>SC</state>
          <postal>29609</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0176</cntvoice>
        <cntemail>archive@bluewallhydro.com</cntemail>
      </cntinfo>
    </metc>
    <metstdn>FGDC Content Standard for Digital Geospatial Metadata</metstdn>
    <metstdv>FGDC-STD-001-1998</metstdv>
  </metainfo>
</metadata>
```

## LSR\_2026\_CONTOUR\_v01.xml

[Open the file](output/LSR_2026_CONTOUR_v01.xml) · XML, 12 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20260930</pubdate>
        <title>Laurel Shoals Reservoir Contours, 2026</title>
        <geoform>vector digital data</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Contour lines of the lakebed and shore of Laurel Shoals Reservoir, Pickens County, South Carolina, at a 2 ft interval from 990 to 1,118 ft. Drawn from the 3 ft 2026 bathymetric DEM, which combines multibeam soundings surveyed 9 to 13 March and 24 March 2026 with UAS lidar flown 17 and 18 February 2026. Elevations are NAVD 88 in international feet.</abstract>
      <purpose>Part of the 2026 survey of Laurel Shoals Reservoir, the first whole-reservoir survey since Hurricane Helene. Supports the capacity table update and the sediment program.</purpose>
      <supplinf>EPSG codes: 6570 horizontal, 8228 vertical. Geoid model: GEOID18. Coordinates are NAD83(2011) epoch 2010.00. Source sensors: Norbit iWBMSe multibeam sonar and RIEGL miniVUX-3UAV lidar.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260217</begdate>
          <enddate>20260324</enddate>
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
        <westbc>-82.64328</westbc>
        <eastbc>-82.61344</eastbc>
        <northbc>35.05079</northbc>
        <southbc>35.00517</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>elevation</themekey>
        <themekey>inlandWaters</themekey>
      </theme>
      <theme>
        <themekt>OVWA Type Keywords</themekt>
        <themekey>bathymetry</themekey>
        <themekey>contours</themekey>
      </theme>
      <place>
        <placekt>None</placekt>
        <placekey>Laurel Shoals Reservoir</placekey>
        <placekey>Pickens County</placekey>
        <placekey>South Carolina</placekey>
      </place>
    </keywords>
    <accconst>Restricted. Authority staff and approved contractors only. Contains water supply infrastructure information.</accconst>
    <useconst>Not for navigation. Not a boundary or property survey. Users are responsible for checking that the data suit their purpose. Credit the Oolenoy Valley Water Authority.</useconst>
    <ptcontac>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </ptcontac>
    <datacred>Blue Wall Hydrographic, LLC</datacred>
  </idinfo>
  <dataqual>
    <logic>Topology was checked for crossings and dangles. The file opens and was checked for coordinate system and extent. No faults remain. Lines shorter than 30 ft were removed, except closed depressions. All attributes are filled.</logic>
    <complete>Covers the whole reservoir and shoreline, contours 990 to 1,118 ft. At the head of the upper arm, 11.4 acres on the post-storm delta were too shallow for the sonar boat and still wet at drawdown. Contours there rest on interpolated elevations and are marked INTERP in the SRC field.</complete>
    <posacc>
      <horizpa>
        <horizpar>Horizontal accuracy was not tested against checkpoints. Expected horizontal RMSE is 0.5 ft, from the sensor and positioning specifications.</horizpar>
        <qhorizpa>
          <horizpav>0.152</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
      <vertacc>
        <vertaccr>Contours were not tested apart from the DEM and take its value. The DEM was tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. RMSEz 0.24 ft for submerged cells (31 pole and lead line soundings) and 0.13 ft for exposed cells (32 checkpoints). The value below is the submerged figure.</vertaccr>
        <qvertpa>
          <vertaccv>0.073</vertaccv>
          <vertacce>RMSE in meters. See the report text for feet and method.</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Blue Wall Hydrographic, LLC</origin>
            <pubdate>20260930</pubdate>
            <title>Laurel Shoals Reservoir Bathymetric DEM, 2026</title>
            <geoform>raster digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20260217</begdate>
              <enddate>20260324</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>LSR_2026_BATHYDEM_v01</srccitea>
        <srccontr>Elevation surface the contours were drawn from</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>DEM smoothed with a 5 by 5 cell mean filter and 2 ft contours drawn. Lines shorter than 30 ft removed, except closed depressions.</procdesc>
        <srcused>LSR_2026_BATHYDEM_v01</srcused>
        <procdate>20260528</procdate>
      </procstep>
      <procstep>
        <procdesc>Attributes filled, topology checked for crossings and dangles, and lines written to GeoPackage.</procdesc>
        <procdate>20260603</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Vector</direct>
    <ptvctinf>
      <sdtsterm>
        <sdtstype>String</sdtstype>
        <ptvctcnt>6412</ptvctcnt>
      </sdtsterm>
    </ptvctinf>
  </spdoinfo>
  <spref>
    <horizsys>
      <planar>
        <gridsys>
          <gridsysn>State Plane Coordinate System 1983</gridsysn>
          <spcs>
            <spcszone>3900</spcszone>
            <lambertc>
              <stdparll>32.5</stdparll>
              <stdparll>34.833333</stdparll>
              <longcm>-81.0</longcm>
              <latprjo>31.833333</latprjo>
              <feast>2000000.0</feast>
              <fnorth>0.0</fnorth>
            </lambertc>
          </spcs>
        </gridsys>
        <planci>
          <plance>coordinate pair</plance>
          <coordrep>
            <absres>0.1</absres>
            <ordres>0.1</ordres>
          </coordrep>
          <plandu>international feet</plandu>
        </planci>
      </planar>
      <geodetic>
        <horizdn>North American Datum of 1983 (2011)</horizdn>
        <ellips>Geodetic Reference System 80</ellips>
        <semiaxis>6378137.0</semiaxis>
        <denflat>298.257222101</denflat>
      </geodetic>
    </horizsys>
    <vertdef>
      <altsys>
        <altdatum>North American Vertical Datum of 1988</altdatum>
        <altres>2</altres>
        <altunits>international feet</altunits>
        <altenc>Explicit elevation coordinate included with horizontal coordinates</altenc>
      </altsys>
    </vertdef>
  </spref>
  <eainfo>
    <detailed>
      <enttyp>
        <enttypl>contour_2ft</enttypl>
        <enttypd>Contour line layer in LSR_2026_CONTOUR_v01.gpkg. Geometry is 3D line string, one feature per line. The fid and geom columns are kept by the GeoPackage format.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>ELEV_FT</attrlabl>
        <attrdef>Contour elevation, NAVD 88. Integer, even values only</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>990</rdommin>
            <rdommax>1118</rdommax>
            <attrunit>international feet</attrunit>
          </rdom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>CTYPE</attrlabl>
        <attrdef>Contour type. Text</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <edom>
            <edomv>Index</edomv>
            <edomvd>Index contour, every 10 ft</edomvd>
            <edomvds>Blue Wall Hydrographic</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>Intermediate</edomv>
            <edomvd>Contour between index contours</edomvd>
            <edomvds>Blue Wall Hydrographic</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>Depression</edomv>
            <edomvd>Contour around a closed depression</edomvd>
            <edomvds>Blue Wall Hydrographic</edomvds>
          </edom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>SRC</attrlabl>
        <attrdef>What the line rests on over most of its length. Text</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <edom>
            <edomv>MBES</edomv>
            <edomvd>Multibeam soundings</edomvd>
            <edomvds>Blue Wall Hydrographic</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>LIDAR</edomv>
            <edomvd>Lidar ground points</edomvd>
            <edomvds>Blue Wall Hydrographic</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>INTERP</edomv>
            <edomvd>Interpolated elevations</edomvd>
            <edomvds>Blue Wall Hydrographic</edomvds>
          </edom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>SURV_YR</attrlabl>
        <attrdef>Survey year. Integer, 2026 on every line</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>2026</rdommin>
            <rdommax>2026</rdommax>
            <attrunit>year</attrunit>
          </rdom>
        </attrdomv>
      </attr>
    </detailed>
  </eainfo>
  <distinfo>
    <distrib>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </distrib>
    <resdesc>LSR_2026_CONTOUR_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>GPKG</formname>
          <transize>46.8</transize>
        </digtinfo>
        <digtopt>
          <offoptn>
            <offmedia>Copy on request from the Authority</offmedia>
            <recfmt>As stored</recfmt>
          </offoptn>
        </digtopt>
      </digform>
      <fees>None</fees>
    </stdorder>
  </distinfo>
  <metainfo>
    <metd>20261015</metd>
    <metc>
      <cntinfo>
        <cntorgp>
          <cntorg>Blue Wall Hydrographic, LLC</cntorg>
          <cntper>Alexis Jacobs</cntper>
        </cntorgp>
        <cntpos>Geospatial Data Manager</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>118-B Rutherford Street</address>
          <city>Greenville</city>
          <state>SC</state>
          <postal>29609</postal>
          <country>USA</country>
        </cntaddr>

… (the rest is in the original file)
```

## LSR\_2026\_LIDAR\_v01.xml

[Open the file](output/LSR_2026_LIDAR_v01.xml) · XML, 11 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20260930</pubdate>
        <title>Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2026</title>
        <geoform>vector digital data</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Classified UAS lidar point cloud of the shoreline of Laurel Shoals Reservoir, Pickens County, South Carolina. Flown 17 and 18 February 2026, leaf-off, with the pool at winter drawdown (1,084.2 ft). Collected with a RIEGL miniVUX-3UAV scanner at 260 ft above ground with 50 percent side overlap. Pulse density averages 24 per square meter on open ground, all swaths combined. Covers the shore from the drawn-down water line to at least elevation 1,120 ft, in 23 tiles of 2,500 ft. Elevations are NAVD 88 in international feet.</abstract>
      <purpose>Part of the 2026 survey of Laurel Shoals Reservoir, the first whole-reservoir survey since Hurricane Helene. Supplies the shore elevations for the 2026 bathymetric DEM and supports the capacity table update and the sediment program.</purpose>
      <supplinf>EPSG codes: 6570 horizontal, 8228 vertical. Geoid model: GEOID18. Coordinates are NAD83(2011) epoch 2010.00. Sensor: RIEGL miniVUX-3UAV.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260217</begdate>
          <enddate>20260218</enddate>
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
        <westbc>-82.64479</westbc>
        <eastbc>-82.61307</eastbc>
        <northbc>35.05161</northbc>
        <southbc>35.00518</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>elevation</themekey>
      </theme>
      <theme>
        <themekt>OVWA Type Keywords</themekt>
        <themekey>lidar</themekey>
        <themekey>point cloud</themekey>
      </theme>
      <place>
        <placekt>None</placekt>
        <placekey>Laurel Shoals Reservoir</placekey>
        <placekey>Pickens County</placekey>
        <placekey>South Carolina</placekey>
      </place>
    </keywords>
    <accconst>None. Available to the public on request to the Authority.</accconst>
    <useconst>Not for navigation. Not a boundary or property survey. Users are responsible for checking that the data suit their purpose. Credit the Oolenoy Valley Water Authority.</useconst>
    <ptcontac>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </ptcontac>
    <datacred>Blue Wall Hydrographic, LLC</datacred>
  </idinfo>
  <dataqual>
    <logic>All 23 tiles open. Every tile was checked for coordinate system, extent, tile edge match and duplicate points. No faults remain. Mean swath to swath difference is 0.06 ft. Every point carries one of the six classes listed in the attribute section.</logic>
    <complete>Covers the whole shoreline from the drawn-down water line to at least elevation 1,120 ft. No voids larger than four square meters on land. Standing water returns are sparse and classed as water. At the head of the upper arm, 11.4 acres on the post-storm delta were still wet at drawdown, so the lidar does not map the lakebed there. Two private docks on the west arm were moving during flight and were left unclassified.</complete>
    <posacc>
      <horizpa>
        <horizpar>Horizontal accuracy was not tested against checkpoints. Expected horizontal RMSE is 0.22 ft, from the sensor and positioning specifications.</horizpar>
        <qhorizpa>
          <horizpav>0.067</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
      <vertacc>
        <vertaccr>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. Non-vegetated RMSEz 0.11 ft from 32 checkpoints. Vegetated RMSEz 0.25 ft from 30 checkpoints. The value below is the non-vegetated figure.</vertaccr>
        <qvertpa>
          <vertaccv>0.034</vertaccv>
          <vertacce>RMSE in meters. See the report text for feet and method.</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <procstep>
        <procdesc>Flight trajectories post-processed against base stations LSR-1 and LSR-4 in NovAtel Inertial Explorer.</procdesc>
        <procdate>20260226</procdate>
      </procstep>
      <procstep>
        <procdesc>Swaths aligned to each other and shifted to ground control. Mean swath to swath difference was 0.06 ft.</procdesc>
        <procdate>20260305</procdate>
      </procstep>
      <procstep>
        <procdesc>Points classified in TerraScan: unclassified (1), ground (2), low noise (7), water (9), high noise (18), ignored ground near the water line (20).</procdesc>
        <procdate>20260327</procdate>
      </procstep>
      <procstep>
        <procdesc>Ground class edited by hand, then cut to 2,500 ft tiles and written as LAS 1.4, point format 6, LAZ compressed.</procdesc>
        <procdate>20260410</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Point</direct>
    <ptvctinf>
      <sdtsterm>
        <sdtstype>Point</sdtstype>
        <ptvctcnt>231948617</ptvctcnt>
      </sdtsterm>
    </ptvctinf>
  </spdoinfo>
  <spref>
    <horizsys>
      <planar>
        <gridsys>
          <gridsysn>State Plane Coordinate System 1983</gridsysn>
          <spcs>
            <spcszone>3900</spcszone>
            <lambertc>
              <stdparll>32.5</stdparll>
              <stdparll>34.833333</stdparll>
              <longcm>-81.0</longcm>
              <latprjo>31.833333</latprjo>
              <feast>2000000.0</feast>
              <fnorth>0.0</fnorth>
            </lambertc>
          </spcs>
        </gridsys>
        <planci>
          <plance>coordinate pair</plance>
          <coordrep>
            <absres>0.01</absres>
            <ordres>0.01</ordres>
          </coordrep>
          <plandu>international feet</plandu>
        </planci>
      </planar>
      <geodetic>
        <horizdn>North American Datum of 1983 (2011)</horizdn>
        <ellips>Geodetic Reference System 80</ellips>
        <semiaxis>6378137.0</semiaxis>
        <denflat>298.257222101</denflat>
      </geodetic>
    </horizsys>
    <vertdef>
      <altsys>
        <altdatum>North American Vertical Datum of 1988</altdatum>
        <altres>0.01</altres>
        <altunits>international feet</altunits>
        <altenc>Explicit elevation coordinate included with horizontal coordinates</altenc>
      </altsys>
    </vertdef>
  </spref>
  <eainfo>
    <detailed>
      <enttyp>
        <enttypl>LSR_2026_LIDAR_v01</enttypl>
        <enttypd>LAS 1.4 point format 6 point cloud in 23 tiles. The other fields of point format 6, such as intensity and return number, follow the ASPRS LAS 1.4 specification.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>Z</attrlabl>
        <attrdef>Elevation of the point, all classes including noise</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>1083.9</rdommin>
            <rdommax>1263.4</rdommax>
            <attrunit>international feet</attrunit>
          </rdom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>Classification</attrlabl>
        <attrdef>Point class</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <edom>
            <edomv>1</edomv>
            <edomvd>Unclassified</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>2</edomv>
            <edomvd>Ground</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>7</edomv>
            <edomvd>Low noise</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>9</edomv>
            <edomvd>Water</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>18</edomv>
            <edomvd>High noise</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
        <attrdomv>
          <edom>
            <edomv>20</edomv>
            <edomvd>Ignored ground near the water line</edomvd>
            <edomvds>ASPRS LAS 1.4</edomvds>
          </edom>
        </attrdomv>
      </attr>
    </detailed>
  </eainfo>
  <distinfo>
    <distrib>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </distrib>
    <resdesc>LSR_2026_LIDAR_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>LAZ</formname>
          <transize>1134.6</transize>
        </digtinfo>
        <digtopt>
          <offoptn>
            <offmedia>Copy on request from the Authority</offmedia>
            <recfmt>As stored</recfmt>
          </offoptn>
        </digtopt>
      </digform>
      <fees>None</fees>
    </stdorder>
  </distinfo>
  <metainfo>
    <metd>20261015</metd>
    <metc>
      <cntinfo>
        <cntorgp>
          <cntorg>Blue Wall Hydrographic, LLC</cntorg>
          <cntper>Alexis Jacobs</cntper>
        </cntorgp>
        <cntpos>Geospatial Data Manager</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>118-B Rutherford Street</address>
          <city>Greenville</city>
          <state>SC</state>
          <postal>29609</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0176</cntvoice>
        <cntemail>archive@bluewallhydro.com</cntemail>
      </cntinfo>
    </metc>
    <metstdn>FGDC Content Standard for Digital Geospatial Metadata</metstdn>
    <metstdv>FGDC-STD-001-1998</metstdv>
  </metainfo>
</metadata>
```

## LSR\_2026\_ORTHO\_v01.xml

[Open the file](output/LSR_2026_ORTHO_v01.xml) · XML, 9 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20260930</pubdate>
        <title>Laurel Shoals Reservoir Orthoimagery, 2026</title>
        <geoform>remote-sensing image</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Orthoimagery of Laurel Shoals Reservoir and its shoreline, Pickens County, South Carolina. Flown on 19 February 2026, with the north block reflown on 2 March 2026 because of sun glare. Three band natural color, 0.25 ft pixels, in 23 tiles of 2,500 ft. Collected with a Sony ILX-LR1 camera at a ground pixel of 0.20 ft with 80 percent forward and 70 percent side overlap. The images carry no elevations. They were orthorectified on the 2026 bathymetric DEM, which is NAVD 88 in international feet.</abstract>
      <purpose>Part of the 2026 survey of Laurel Shoals Reservoir, the first whole-reservoir survey since Hurricane Helene. Natural color base image of the reservoir and shoreline.</purpose>
      <supplinf>EPSG codes: 6570 horizontal. No vertical system or geoid model applies to the image tiles. Coordinates are NAD83(2011) epoch 2010.00. Camera: Sony ILX-LR1, 61 megapixels, 35 mm lens.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20260219</begdate>
          <enddate>20260302</enddate>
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
        <westbc>-82.64536</westbc>
        <eastbc>-82.61105</eastbc>
        <northbc>35.05224</northbc>
        <southbc>35.00374</southbc>
      </bounding>
    </spdom>
    <keywords>
      <theme>
        <themekt>ISO 19115 Topic Category</themekt>
        <themekey>imageryBaseMapsEarthCover</themekey>
      </theme>
      <theme>
        <themekt>OVWA Type Keywords</themekt>
        <themekey>orthoimagery</themekey>
      </theme>
      <place>
        <placekt>None</placekt>
        <placekey>Laurel Shoals Reservoir</placekey>
        <placekey>Pickens County</placekey>
        <placekey>South Carolina</placekey>
      </place>
    </keywords>
    <accconst>None. Available to the public on request to the Authority.</accconst>
    <useconst>Not for navigation. Not a boundary or property survey. Users are responsible for checking that the data suit their purpose. Credit the Oolenoy Valley Water Authority.</useconst>
    <ptcontac>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </ptcontac>
    <datacred>Blue Wall Hydrographic, LLC</datacred>
  </idinfo>
  <dataqual>
    <logic>All 23 tiles open. Every tile was checked for coordinate system, extent and tile edge match. No faults remain.</logic>
    <complete>Complete over all 23 tiles, with no known gaps. The waterline differs between the north block (2 March 2026) and the rest (19 February 2026) because the pool rose 1.5 ft between flights.</complete>
    <posacc>
      <horizpa>
        <horizpar>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. Horizontal RMSE 0.29 ft from 30 checkpoints.</horizpar>
        <qhorizpa>
          <horizpav>0.088</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
    </posacc>
    <lineage>
      <procstep>
        <procdesc>Images aligned in Agisoft Metashape Professional with post-processed camera positions and 8 ground control points.</procdesc>
        <procdate>20260318</procdate>
      </procstep>
      <procstep>
        <procdesc>Images orthorectified on the 2026 bathymetric DEM and mosaicked. The north block uses the 2 March 2026 images.</procdesc>
        <procdate>20260526</procdate>
      </procstep>
      <procstep>
        <procdesc>Seamlines edited, color balanced, cut to 2,500 ft tiles and written as Cloud Optimized GeoTIFF with JPEG compression.</procdesc>
        <procdate>20260609</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Raster</direct>
    <rastinfo>
      <rasttype>Pixel</rasttype>
      <rowcount>70000</rowcount>
      <colcount>40000</colcount>
    </rastinfo>
  </spdoinfo>
  <spref>
    <horizsys>
      <planar>
        <gridsys>
          <gridsysn>State Plane Coordinate System 1983</gridsysn>
          <spcs>
            <spcszone>3900</spcszone>
            <lambertc>
              <stdparll>32.5</stdparll>
              <stdparll>34.833333</stdparll>
              <longcm>-81.0</longcm>
              <latprjo>31.833333</latprjo>
              <feast>2000000.0</feast>
              <fnorth>0.0</fnorth>
            </lambertc>
          </spcs>
        </gridsys>
        <planci>
          <plance>row and column</plance>
          <coordrep>
            <absres>0.25</absres>
            <ordres>0.25</ordres>
          </coordrep>
          <plandu>international feet</plandu>
        </planci>
      </planar>
      <geodetic>
        <horizdn>North American Datum of 1983 (2011)</horizdn>
        <ellips>Geodetic Reference System 80</ellips>
        <semiaxis>6378137.0</semiaxis>
        <denflat>298.257222101</denflat>
      </geodetic>
    </horizsys>
  </spref>
  <eainfo>
    <detailed>
      <enttyp>
        <enttypl>LSR_2026_ORTHO_v01</enttypl>
        <enttypd>Three band 8-bit image tiles.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>Band 1</attrlabl>
        <attrdef>Red brightness value</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>0</rdommin>
            <rdommax>255</rdommax>
            <attrunit>digital number</attrunit>
          </rdom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>Band 2</attrlabl>
        <attrdef>Green brightness value</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>0</rdommin>
            <rdommax>255</rdommax>
            <attrunit>digital number</attrunit>
          </rdom>
        </attrdomv>
      </attr>
      <attr>
        <attrlabl>Band 3</attrlabl>
        <attrdef>Blue brightness value</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>0</rdommin>
            <rdommax>255</rdommax>
            <attrunit>digital number</attrunit>
          </rdom>
        </attrdomv>
      </attr>
    </detailed>
  </eainfo>
  <distinfo>
    <distrib>
      <cntinfo>
        <cntorgp>
          <cntorg>Oolenoy Valley Water Authority</cntorg>
          <cntper>Wanda Kealoha</cntper>
        </cntorgp>
        <cntpos>GIS and Records Coordinator</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>2215 Moorefield Highway</address>
          <city>Pickens</city>
          <state>SC</state>
          <postal>29671</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0142</cntvoice>
      </cntinfo>
    </distrib>
    <resdesc>LSR_2026_ORTHO_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>COG</formname>
          <transize>1371.1</transize>
        </digtinfo>
        <digtopt>
          <offoptn>
            <offmedia>Copy on request from the Authority</offmedia>
            <recfmt>As stored</recfmt>
          </offoptn>
        </digtopt>
      </digform>
      <fees>None</fees>
    </stdorder>
  </distinfo>
  <metainfo>
    <metd>20261015</metd>
    <metc>
      <cntinfo>
        <cntorgp>
          <cntorg>Blue Wall Hydrographic, LLC</cntorg>
          <cntper>Alexis Jacobs</cntper>
        </cntorgp>
        <cntpos>Geospatial Data Manager</cntpos>
        <cntaddr>
          <addrtype>mailing and physical</addrtype>
          <address>118-B Rutherford Street</address>
          <city>Greenville</city>
          <state>SC</state>
          <postal>29609</postal>
          <country>USA</country>
        </cntaddr>
        <cntvoice>864-555-0176</cntvoice>
        <cntemail>archive@bluewallhydro.com</cntemail>
      </cntinfo>
    </metc>
    <metstdn>FGDC Content Standard for Digital Geospatial Metadata</metstdn>
    <metstdv>FGDC-STD-001-1998</metstdv>
  </metainfo>
</metadata>
```

## OVWA\_Reservoir\_Data\_Catalog\_2026-10.xlsx

[Open the file](output/OVWA_Reservoir_Data_Catalog_2026-10.xlsx) · Excel workbook, 17 KB

**Sheet: Catalog**

| CatalogID | DatasetName | Reservoir | TypeCode | Title | CollStart | CollEnd | CollectedBy | Sensor | Format | FileCount | SizeMB | HorizEPSG | HorizUnit | VertDatum | Geoid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OV-001 | LSR\_2009\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2009 | 2009-02-12 | 2009-02-12 | Keowee Aerial Mapping Co. | Zeiss RMK TOP 15 film, scanned 14 um | GeoTIFF | 23 | 433.7 | 2273 | ft | N/A | N/A |
| OV-002 | LSR\_2009\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2009 | 2009-06-08 | 2009-06-19 | Piedmont Soundings, Inc. | Odom Hydrotrac 200 kHz SBES | GeoTIFF | 1 | 4 | 2273 | ft | NGVD29 | N/A |
| OV-003 | LSR\_2009\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2009 | 2009-06-08 | 2009-06-19 | Piedmont Soundings, Inc. | Odom Hydrotrac 200 kHz SBES | XYZ | 1 | 1.6 | 2273 | ft | NGVD29 | N/A |
| OV-004 | LSR\_2009\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2009 | 2009-06-08 | 2009-06-19 | Piedmont Soundings, Inc. | Odom Hydrotrac 200 kHz SBES | SHP | 5 | 7.2 | 2273 | ft | NGVD29 | N/A |
| OV-005 | DCR\_2012\_BATHYDEM\_v01 | DCR | BATHYDEM | Doddies Creek Reservoir Bathymetric DEM, 2012 | 2012-05-14 | 2012-05-18 | Piedmont Soundings, Inc. | Odom Echotrac CV100 SBES | GeoTIFF | 1 | 1.5 | 3361 | ft | NAVD88 | GEOID09 |
| OV-006 | DCR\_2012\_BATHYPTS\_v01 | DCR | BATHYPTS | Doddies Creek Reservoir Bathymetric Soundings, 2012 | 2012-05-14 | 2012-05-18 | Piedmont Soundings, Inc. | Odom Echotrac CV100 SBES | XYZ | 1 | 0.9 | 3361 | ft | NAVD88 | GEOID09 |
| OV-007 | LSR\_2015\_LIDAR\_v01 | LSR | LIDAR | Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2015 | 2015-01-27 | 2015-01-27 | Keowee Aerial Mapping Co. | Optech ALTM Gemini | LAZ | 23 | 204.9 | 6570 | ft | NAVD88 | GEOID12B |
| OV-008 | LSR\_2015\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2015 | 2015-02-03 | 2015-02-03 | Keowee Aerial Mapping Co. | Leica ADS80 | GeoTIFF | 12 | 268.8 | 26917 | m | N/A | N/A |
| OV-009 | DCR\_2018\_LIDAR\_v01 | DCR | LIDAR | Doddies Creek Reservoir Shoreline Lidar Point Cloud, 2018 | 2018-02-21 | 2018-02-22 | Blue Wall Hydrographic, LLC | RIEGL VUX-1UAV | LAZ | 10 | 358.1 | 6570 | ft | NAVD88 | GEOID12B |
| OV-010 | DCR\_2018\_ORTHO\_v01 | DCR | ORTHO | Doddies Creek Reservoir Orthoimagery, 2018 | 2018-02-23 | 2018-02-23 | Blue Wall Hydrographic, LLC | Sony A7R II, 35 mm | GeoTIFF | 10 | 264.8 | 6570 | ft | N/A | N/A |
| OV-011 | LSR\_2020\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2020 | 2020-01-28 | 2020-03-20 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 15.3 | 6570 | ft | NAVD88 | GEOID12B |
| OV-012 | LSR\_2020\_BATHYDEM\_v02 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2020 | 2020-01-28 | 2020-03-20 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 15.1 | 6570 | ft | NAVD88 | GEOID18 |
| OV-013 | LSR\_2020\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2020 | 2020-01-28 | 2020-03-20 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 38.3 | 6570 | ft | NAVD88 | GEOID18 |
| OV-014 | LSR\_2020\_LIDAR\_v01 | LSR | LIDAR | Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2020 | 2020-01-28 | 2020-01-30 | Blue Wall Hydrographic, LLC | RIEGL VUX-1UAV | LAZ | 23 | 867.8 | 6570 | ft | NAVD88 | GEOID18 |
| OV-015 | LSR\_2020\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2020 | 2020-01-31 | 2020-01-31 | Blue Wall Hydrographic, LLC | Sony A7R IV, 35 mm | COG | 23 | 500.2 | 6570 | ft | N/A | N/A |
| OV-016 | LSR\_2020\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2020 | 2020-03-16 | 2020-03-20 | Blue Wall Hydrographic, LLC | R2Sonic 2022 MBES | LAZ | 1 | 88.7 | 6570 | ft | NAVD88 | GEOID18 |
| OV-017 | DCR\_2022\_BATHYDEM\_v01 | DCR | BATHYDEM | Doddies Creek Reservoir Bathymetric DEM, 2022 | 2018-02-21 | 2022-04-06 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 14.9 | 6570 | ft | NAVD88 | GEOID18 |
| OV-018 | DCR\_2022\_CONTOUR\_v01 | DCR | CONTOUR | Doddies Creek Reservoir Contours, 2022 | 2018-02-21 | 2022-04-06 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 18.1 | 6570 | ft | NAVD88 | GEOID18 |
| OV-019 | DCR\_2022\_ORTHO\_v01 | DCR | ORTHO | Doddies Creek Reservoir Orthoimagery, 2022 | 2022-02-10 | 2022-02-10 | Blue Wall Hydrographic, LLC | Sony A7R IV, 35 mm | COG | 10 | 650.3 | 6570 | ft | N/A | N/A |
| OV-020 | DCR\_2022\_BATHYPTS\_v01 | DCR | BATHYPTS | Doddies Creek Reservoir Bathymetric Soundings, 2022 | 2022-04-04 | 2022-04-06 | Blue Wall Hydrographic, LLC | Norbit iWBMS MBES | LAZ | 1 | 70.1 | 6570 | ft | NAVD88 | GEOID18 |
| OV-021 | LSR\_2023\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2023 | 2020-01-28 | 2023-03-17 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 40.9 | 6570 | ft | NAVD88 | GEOID18 |
| OV-022 | LSR\_2023\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2023 | 2020-01-28 | 2023-03-17 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 43.8 | 6570 | ft | NAVD88 | GEOID18 |
| OV-023 | LSR\_2023\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2023 | 2023-02-08 | 2023-02-08 | Blue Wall Hydrographic, LLC | Sony A7R IV, 35 mm | COG | 23 | 1223.1 | 6570 | ft | N/A | N/A |
| OV-024 | LSR\_2023\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2023 | 2023-03-13 | 2023-03-17 | Blue Wall Hydrographic, LLC | Norbit iWBMS MBES | LAZ | 1 | 194.6 | 6570 | ft | NAVD88 | GEOID18 |
| OV-025 | LSR\_2024\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Upper Arm Orthoimagery, Post-Helene, 2024 | 2024-10-08 | 2024-10-08 | Blue Wall Hydrographic, LLC | Sony ILX-LR1, 35 mm | COG | 6 | 346.3 | 6570 | ft | N/A | N/A |
| OV-026 | LSR\_2024\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Upper Arm Bathymetric Soundings, Post-Helene, 2024 | 2024-10-15 | 2024-10-16 | Blue Wall Hydrographic, LLC | Norbit iWBMS MBES | LAZ | 1 | 26.6 | 6570 | ft | NAVD88 | GEOID18 |
| OV-027 | LSR\_2026\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2026 | 2026-02-17 | 2026-03-24 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 41.7 | 6570 | ft | NAVD88 | GEOID18 |
| OV-028 | LSR\_2026\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2026 | 2026-02-17 | 2026-03-24 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 46.8 | 6570 | ft | NAVD88 | GEOID18 |
| OV-029 | LSR\_2026\_LIDAR\_v01 | LSR | LIDAR | Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2026 | 2026-02-17 | 2026-02-18 | Blue Wall Hydrographic, LLC | RIEGL miniVUX-3UAV | LAZ | 23 | 1134.6 | 6570 | ft | NAVD88 | GEOID18 |
| OV-030 | LSR\_2026\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2026 | 2026-02-19 | 2026-03-02 | Blue Wall Hydrographic, LLC | Sony ILX-LR1, 35 mm | COG | 23 | 1371.1 | 6570 | ft | N/A | N/A |
| OV-031 | LSR\_2026\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2026 | 2026-03-09 | 2026-03-24 | Blue Wall Hydrographic, LLC | Norbit iWBMSe MBES | LAZ | 1 | 206.9 | 6570 | ft | NAVD88 | GEOID18 |

… (more columns in the original file)

**Sheet: Change Log**

| Date | CatalogID | DatasetName | Field | OldValue | NewValue | Basis | By |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | OV-001 to OV-010 | (10 rows) | Row added |   |   | Catalog set up from the project binders and drive | SP |
| 2020-12-03 | OV-011 | LSR\_2020\_BATHYDEM\_v01 | Row added |   |   | 2020 delivery | SP |
| 2020-12-03 | OV-013 | LSR\_2020\_CONTOUR\_v01 | Row added |   |   | 2020 delivery | SP |
| 2020-12-03 | OV-014 | LSR\_2020\_LIDAR\_v01 | Row added |   |   | 2020 delivery | SP |
| 2020-12-03 | OV-015 | LSR\_2020\_ORTHO\_v01 | Row added |   |   | 2020 delivery | SP |
| 2020-12-03 | OV-016 | LSR\_2020\_BATHYPTS\_v01 | Row added |   |   | 2020 delivery | SP |
| 2021-04-29 | OV-012 | LSR\_2020\_BATHYDEM\_v02 | Row added |   |   | Reissue on GEOID18. ID held back for it at set-up | SP |
| 2021-04-29 | OV-011 | LSR\_2020\_BATHYDEM\_v01 | Status | Current | Superseded | Replaced by v02 | SP |
| 2021-04-29 | OV-011 | LSR\_2020\_BATHYDEM\_v01 | SupersededBy |   | LSR\_2020\_BATHYDEM\_v02 | Replaced by v02 | SP |
| 2022-11-02 | OV-017 | DCR\_2022\_BATHYDEM\_v01 | Row added |   |   | 2022 delivery | SP |
| 2022-11-02 | OV-018 | DCR\_2022\_CONTOUR\_v01 | Row added |   |   | 2022 delivery | SP |
| 2022-11-02 | OV-019 | DCR\_2022\_ORTHO\_v01 | Row added |   |   | 2022 delivery | SP |
| 2022-11-02 | OV-020 | DCR\_2022\_BATHYPTS\_v01 | Row added |   |   | 2022 delivery | SP |
| 2022-11-02 | OV-006 | DCR\_2012\_BATHYPTS\_v01 | Status | Current | Superseded | 2022 full survey | SP |
| 2022-11-02 | OV-006 | DCR\_2012\_BATHYPTS\_v01 | SupersededBy |   | DCR\_2022\_BATHYPTS\_v01 | 2022 full survey | SP |
| 2022-11-02 | OV-010 | DCR\_2018\_ORTHO\_v01 | Status | Current | Superseded | 2022 full survey | SP |
| 2022-11-02 | OV-010 | DCR\_2018\_ORTHO\_v01 | SupersededBy |   | DCR\_2022\_ORTHO\_v01 | 2022 full survey | SP |
| 2024-02-29 | OV-021 | LSR\_2023\_BATHYDEM\_v01 | Row added |   |   | 2023 delivery | SP |
| 2024-02-29 | OV-022 | LSR\_2023\_CONTOUR\_v01 | Row added |   |   | 2023 delivery | SP |
| 2024-02-29 | OV-023 | LSR\_2023\_ORTHO\_v01 | Row added |   |   | 2023 delivery | SP |
| 2024-02-29 | OV-024 | LSR\_2023\_BATHYPTS\_v01 | Row added |   |   | 2023 delivery | SP |
| 2024-02-29 | OV-012 | LSR\_2020\_BATHYDEM\_v02 | Status | Current | Superseded | 2023 full survey | SP |
| 2024-02-29 | OV-012 | LSR\_2020\_BATHYDEM\_v02 | SupersededBy |   | LSR\_2023\_BATHYDEM\_v01 | 2023 full survey | SP |
| 2024-02-29 | OV-013 | LSR\_2020\_CONTOUR\_v01 | Status | Current | Superseded | 2023 full survey | SP |
| 2024-02-29 | OV-013 | LSR\_2020\_CONTOUR\_v01 | SupersededBy |   | LSR\_2023\_CONTOUR\_v01 | 2023 full survey | SP |
| 2024-02-29 | OV-015 | LSR\_2020\_ORTHO\_v01 | Status | Current | Superseded | 2023 full survey | SP |
| 2024-02-29 | OV-015 | LSR\_2020\_ORTHO\_v01 | SupersededBy |   | LSR\_2023\_ORTHO\_v01 | 2023 full survey | SP |
| 2024-02-29 | OV-016 | LSR\_2020\_BATHYPTS\_v01 | Status | Current | Superseded | 2023 full survey | SP |
| 2024-02-29 | OV-016 | LSR\_2020\_BATHYPTS\_v01 | SupersededBy |   | LSR\_2023\_BATHYPTS\_v01 | 2023 full survey | SP |
| 2026-10-15 | OV-001 | LSR\_2009\_ORTHO\_v01 | StoragePath | LSR/old\_2009/LSR\_2009\_ORTHO\_v01/ | LSR/2009/LSR\_2009\_ORTHO\_v01/ | File listing 2026-10-14, folder is LSR/2009 | AJ |
| 2026-10-15 | OV-002 | LSR\_2009\_BATHYDEM\_v01 | StoragePath | LSR/old\_2009/LSR\_2009\_BATHYDEM\_v01/ | LSR/2009/LSR\_2009\_BATHYDEM\_v01/ | File listing 2026-10-14, folder is LSR/2009 | AJ |
| 2026-10-15 | OV-002 | LSR\_2009\_BATHYDEM\_v01 | VertDatum | NAVD88 | NGVD29 | File header 2026-10-14, EPSG:5702 NGVD29 height (ftUS) | AJ |
| 2026-10-15 | OV-002 | LSR\_2009\_BATHYDEM\_v01 | Geoid | GEOID03 | N/A | Standard Rev. 3: N/A for NGVD29 | AJ |
| 2026-10-15 | OV-002 | LSR\_2009\_BATHYDEM\_v01 | VertUnit | ft | ftUS | File header 2026-10-14, EPSG:5702 NGVD29 height (ftUS) | AJ |
| 2026-10-15 | OV-003 | LSR\_2009\_BATHYPTS\_v01 | StoragePath | LSR/old\_2009/LSR\_2009\_BATHYPTS\_v01/ | LSR/2009/LSR\_2009\_BATHYPTS\_v01/ | File listing 2026-10-14, folder is LSR/2009 | AJ |
| 2026-10-15 | OV-004 | LSR\_2009\_CONTOUR\_v01 | StoragePath | LSR/old\_2009/LSR\_2009\_CONTOUR\_v01/ | LSR/2009/LSR\_2009\_CONTOUR\_v01/ | File listing 2026-10-14, folder is LSR/2009 | AJ |
| 2026-10-15 | OV-005 | DCR\_2012\_BATHYDEM\_v01 | Status | Current | Superseded | 2022 full survey, missed in the 2022-11-02 update | AJ |
| 2026-10-15 | OV-005 | DCR\_2012\_BATHYDEM\_v01 | SupersededBy |   | DCR\_2022\_BATHYDEM\_v01 | 2022 full survey, missed in the 2022-11-02 update | AJ |
| 2026-10-15 | OV-006 | DCR\_2012\_BATHYPTS\_v01 | MetadataFile | DCR\_2012\_BATHYPTS\_v01.xml | None | File listing 2026-10-14, no metadata record in the folder | AJ |
| 2026-10-15 | OV-007 | LSR\_2015\_LIDAR\_v01 | Format | LAS | LAZ | File header 2026-10-14, compressed. Files dated 2024-06-18 | AJ |
| 2026-10-15 | OV-007 | LSR\_2015\_LIDAR\_v01 | SizeMB | 1177.4 | 204.9 | File listing 2026-10-14, 23 LAZ tiles | AJ |
| 2026-10-15 | OV-008 | LSR\_2015\_ORTHO\_v01 | HorizEPSG | 2273 | 26917 | File header 2026-10-14, NAD83 / UTM zone 17N | AJ |
| 2026-10-15 | OV-008 | LSR\_2015\_ORTHO\_v01 | HorizUnit | ft | m | File header 2026-10-14, NAD83 / UTM zone 17N | AJ |
| 2026-10-15 | OV-008 | LSR\_2015\_ORTHO\_v01 | Resolution | 1 | 0.3 | File header 2026-10-14, pixel size 0.3 m | AJ |
| 2026-10-15 | OV-009 | DCR\_2018\_LIDAR\_v01 | West | -82.5453 | -82.5658 | File header 2026-10-14, West and East were swapped | AJ |
| 2026-10-15 | OV-009 | DCR\_2018\_LIDAR\_v01 | East | -82.5658 | -82.5453 | File header 2026-10-14, West and East were swapped | AJ |
| 2026-10-15 | OV-014 | LSR\_2020\_LIDAR\_v01 | Status | Current | Superseded | 2026 full survey | AJ |
| 2026-10-15 | OV-014 | LSR\_2020\_LIDAR\_v01 | SupersededBy |   | LSR\_2026\_LIDAR\_v01 | 2026 full survey | AJ |
| 2026-10-15 | OV-015 | LSR\_2020\_ORTHO\_v01 | Format | GeoTIFF | COG | File header 2026-10-14, layout COG. Files dated 2022-03-15 | AJ |
| 2026-10-15 | OV-015 | LSR\_2020\_ORTHO\_v01 | FileCount | 84 | 23 | File listing 2026-10-14, 23 tiles | AJ |
| 2026-10-15 | OV-015 | LSR\_2020\_ORTHO\_v01 | SizeMB | 1388.6 | 500.2 | File listing 2026-10-14, 23 tiles | AJ |
| 2026-10-15 | OV-019 | DCR\_2022\_ORTHO\_v01 | North | 34.9659 | 34.9569 | File header 2026-10-14, digits were transposed | AJ |
| 2026-10-15 | OV-021 | LSR\_2023\_BATHYDEM\_v01 | Status | Current | Superseded | 2026 full survey | AJ |
| 2026-10-15 | OV-021 | LSR\_2023\_BATHYDEM\_v01 | SupersededBy |   | LSR\_2026\_BATHYDEM\_v01 | 2026 full survey | AJ |
| 2026-10-15 | OV-022 | LSR\_2023\_CONTOUR\_v01 | Status | Current | Superseded | 2026 full survey | AJ |
| 2026-10-15 | OV-022 | LSR\_2023\_CONTOUR\_v01 | SupersededBy |   | LSR\_2026\_CONTOUR\_v01 | 2026 full survey | AJ |
| 2026-10-15 | OV-023 | LSR\_2023\_ORTHO\_v01 | Status | Current | Superseded | 2026 full survey | AJ |
| 2026-10-15 | OV-023 | LSR\_2023\_ORTHO\_v01 | SupersededBy |   | LSR\_2026\_ORTHO\_v01 | 2026 full survey | AJ |
| 2026-10-15 | OV-024 | LSR\_2023\_BATHYPTS\_v01 | Status | Current | Superseded | 2026 full survey | AJ |

… (8 more rows in the original file)

**Sheet: Codes**

| List | Code | Meaning |
|---|---|---|
| Reservoir | LSR | Laurel Shoals Reservoir |
| Reservoir | DCR | Doddies Creek Reservoir |
| TypeCode | BATHYPTS | Bathymetric Soundings |
| TypeCode | LIDAR | Shoreline Lidar Point Cloud |
| TypeCode | BATHYDEM | Bathymetric DEM |
| TypeCode | CONTOUR | Contours |
| TypeCode | ORTHO | Orthoimagery |
| Status | Current | Newest whole-reservoir dataset of its type |
| Status | Superseded | Replaced by a newer version or newer whole-reservoir survey |
| Status | Event | Part of a reservoir, or made for one event |
| Status | Withdrawn | Pulled from use, nothing replaces it |
| Format | GeoTIFF | GeoTIFF, not cloud optimized |
| Format | COG | Cloud Optimized GeoTIFF |
| Format | LAZ | Compressed LAS |
| Format | LAS | Uncompressed LAS |
| Format | XYZ | Delimited text soundings |
| Format | GPKG | GeoPackage |
| Format | SHP | Shapefile |
| Unit | ft | International foot |
| Unit | ftUS | US survey foot |
| Unit | m | Meter |
| By | SP | Sven Phillips, OVWA (to June 2024) |
| By | WK | Wanda Kealoha, OVWA |
| By | AJ | Alexis Jacobs, Blue Wall Hydrographic |
