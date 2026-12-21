# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LSR\_2023\_BATHYDEM\_v01.xml

[Open the file](inputs/LSR_2023_BATHYDEM_v01.xml) · XML, 10 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20240215</pubdate>
        <title>Laurel Shoals Reservoir Bathymetric DEM, 2023</title>
        <geoform>raster digital data</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Seamless bathymetric and topographic elevation model of Laurel Shoals Reservoir, Pickens County, South Carolina, from the dam to the 1,120 ft contour. The submerged part is from a multibeam sonar survey made 13 to 17 March 2023. The part above elevation 1,086 ft is from UAS lidar flown 28 to 30 January 2020. Cell size is 3 ft. Elevations are NAVD 88 in international feet.</abstract>
      <purpose>Supports reservoir capacity tables, sediment tracking and intake planning by the Authority.</purpose>
      <supplinf>EPSG codes: 6570 horizontal, 8228 vertical. Geoid model: GEOID18.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20200128</begdate>
          <enddate>20230317</enddate>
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
    <logic>Cells hold a single bare-earth or lakebed elevation. Checked for voids, spikes over 1 ft and steps along the sonar to lidar seam. None remain.</logic>
    <complete>Covers the whole reservoir and shoreline to elevation 1,120 ft. About 14.8 acres at the head of the upper arm were too shallow for the sonar boat and above the lidar water line. Elevations there are interpolated.</complete>
    <posacc>
      <horizpa>
        <horizpar>Horizontal accuracy was not tested separately. Expected horizontal RMSE is 0.5 ft, from the positioning specifications of the sonar and lidar systems.</horizpar>
        <qhorizpa>
          <horizpav>0.152</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
      <vertacc>
        <vertaccr>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. RMSEz 0.26 ft for submerged cells (30 soundings by pole and lead line) and 0.15 ft for exposed cells (33 checkpoints). The value below is the submerged figure.</vertaccr>
        <qvertpa>
          <vertaccv>0.079</vertaccv>
          <vertacce>RMSE in meters. See the report text for feet and method.</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Blue Wall Hydrographic, LLC</origin>
            <pubdate>20240215</pubdate>
            <title>Laurel Shoals Reservoir Bathymetric Soundings, 2023</title>
            <geoform>vector digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20230313</begdate>
              <enddate>20230317</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>LSR_2023_BATHYPTS_v01</srccitea>
        <srccontr>Lakebed elevations below 1,086 ft</srccontr>
      </srcinfo>
      <srcinfo>
        <srccite>
          <citeinfo>
            <origin>Blue Wall Hydrographic, LLC</origin>
            <pubdate>20201130</pubdate>
            <title>Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2020</title>
            <geoform>vector digital data</geoform>
          </citeinfo>
        </srccite>
        <typesrc>online</typesrc>
        <srctime>
          <timeinfo>
            <rngdates>
              <begdate>20200128</begdate>
              <enddate>20200130</enddate>
            </rngdates>
          </timeinfo>
          <srccurr>ground condition</srccurr>
        </srctime>
        <srccitea>LSR_2020_LIDAR_v01</srccitea>
        <srccontr>Ground elevations above 1,086 ft</srccontr>
      </srcinfo>
      <procstep>
        <procdesc>Lidar ground points and 1 ft sonar soundings combined in one terrain surface, joined at elevation 1,086 ft. Mean step at the join was 0.04 ft.</procdesc>
        <srcused>LSR_2023_BATHYPTS_v01</srcused>
        <srcused>LSR_2020_LIDAR_v01</srcused>
        <procdate>20230523</procdate>
      </procstep>
      <procstep>
        <procdesc>Surface gridded to 3 ft by natural neighbor and clipped at elevation 1,120 ft.</procdesc>
        <procdate>20230530</procdate>
      </procstep>
      <procstep>
        <procdesc>Grid reviewed against contours and checkpoints, then written as a Cloud Optimized GeoTIFF with DEFLATE compression.</procdesc>
        <procdate>20230608</procdate>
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
        <enttypl>LSR_2023_BATHYDEM_v01.tif</enttypl>
        <enttypd>Single band elevation grid, 32-bit floating point. NoData is -9999.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>Value</attrlabl>
        <attrdef>Elevation of the ground or lakebed at the cell</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>989.04</rdommin>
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
    <resdesc>LSR_2023_BATHYDEM_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>COG</formname>
          <transize>40.9</transize>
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
    <metd>20240227</metd>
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

## LSR\_2024\_BATHYPTS\_v01.xml

[Open the file](inputs/LSR_2024_BATHYPTS_v01.xml) · XML, 9 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20241120</pubdate>
        <title>Laurel Shoals Reservoir Upper Arm Bathymetric Soundings, Post-Helene, 2024</title>
        <geoform>vector digital data</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Multibeam soundings of the upper arm of Laurel Shoals Reservoir surveyed 15 and 16 October 2024, after Hurricane Helene. One sounding per 1 ft cell, as lakebed elevation in NAVD 88 international feet. The survey was made to size the new delta deposit.</abstract>
      <purpose>Post-storm sediment volume estimate for the Authority. Made for this event and does not replace the 2023 whole-reservoir survey.</purpose>
      <supplinf>EPSG codes: 6570 horizontal, 8228 vertical. Geoid model: GEOID18. Sensor: Norbit iWBMS multibeam sonar.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <rngdates>
          <begdate>20241015</begdate>
          <enddate>20241016</enddate>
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
        <westbc>-82.63401</westbc>
        <eastbc>-82.61453</eastbc>
        <northbc>35.04935</northbc>
        <southbc>35.03882</southbc>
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
    <logic>One point per 1 ft cell from a CUBE surface. All points carry class 40, bathymetric point. No duplicate positions.</logic>
    <complete>Covers the navigable part of the upper arm only. Water shallower than about 3 ft and debris rafts were not surveyed.</complete>
    <posacc>
      <horizpa>
        <horizpar>Horizontal accuracy was not tested separately. Expected horizontal RMSE is 0.5 ft, from the sonar and positioning specifications.</horizpar>
        <qhorizpa>
          <horizpav>0.152</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
      <vertacc>
        <vertaccr>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. RMSEz 0.24 ft from 30 pole and lead line soundings.</vertaccr>
        <qvertpa>
          <vertaccv>0.073</vertaccv>
          <vertacce>RMSE in meters. See the report text for feet and method.</vertacce>
        </qvertpa>
      </vertacc>
    </posacc>
    <lineage>
      <procstep>
        <procdesc>Vessel trajectory post-processed and sound speed profiles applied in QPS Qimera.</procdesc>
        <procdate>20241021</procdate>
      </procstep>
      <procstep>
        <procdesc>Soundings cleaned and a 1 ft CUBE surface made.</procdesc>
        <procdate>20241030</procdate>
      </procstep>
      <procstep>
        <procdesc>Surface nodes exported to LAZ, class 40, with elevations on GEOID18.</procdesc>
        <procdate>20241104</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Point</direct>
    <ptvctinf>
      <sdtsterm>
        <sdtstype>Point</sdtstype>
        <ptvctcnt>4418265</ptvctcnt>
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
        <enttypl>LSR_2024_BATHYPTS_v01.laz</enttypl>
        <enttypd>LAS 1.4 point format 6 point cloud.</enttypd>
        <enttypds>Blue Wall Hydrographic</enttypds>
      </enttyp>
      <attr>
        <attrlabl>Z</attrlabl>
        <attrdef>Lakebed elevation</attrdef>
        <attrdefs>Blue Wall Hydrographic</attrdefs>
        <attrdomv>
          <rdom>
            <rdommin>1041.7</rdommin>
            <rdommax>1086.2</rdommax>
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
    <resdesc>LSR_2024_BATHYPTS_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>LAZ</formname>
          <transize>26.6</transize>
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
    <metd>20241204</metd>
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

## LSR\_2024\_ORTHO\_v01.xml

[Open the file](inputs/LSR_2024_ORTHO_v01.xml) · XML, 8 KB

```
<?xml version='1.0' encoding='UTF-8'?>
<metadata>
  <idinfo>
    <citation>
      <citeinfo>
        <origin>Oolenoy Valley Water Authority</origin>
        <pubdate>20241120</pubdate>
        <title>Laurel Shoals Reservoir Upper Arm Orthoimagery, Post-Helene, 2024</title>
        <geoform>remote-sensing image</geoform>
      </citeinfo>
    </citation>
    <descript>
      <abstract>Orthoimagery of the upper arm of Laurel Shoals Reservoir flown on 8 October 2024, eleven days after the remnants of Hurricane Helene crossed the watershed. Three band natural color, 0.25 ft pixels. Shows debris rafts, bank failures and new delta deposits.</abstract>
      <purpose>Records storm damage for the Authority and its insurer. Made for this event and does not replace the 2023 orthoimagery.</purpose>
      <supplinf>EPSG codes: 6570 horizontal. Camera: Sony ILX-LR1, 35 mm lens, on a multirotor UAS.</supplinf>
    </descript>
    <timeperd>
      <timeinfo>
        <sngdate>
          <caldate>20241008</caldate>
        </sngdate>
      </timeinfo>
      <current>ground condition</current>
    </timeperd>
    <status>
      <progress>Complete</progress>
      <update>None planned</update>
    </status>
    <spdom>
      <bounding>
        <westbc>-82.63701</westbc>
        <eastbc>-82.61170</eastbc>
        <northbc>35.05224</northbc>
        <southbc>35.03819</southbc>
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
    <logic>Tiles share one grid and meet without gaps or overlap. All tiles open and carry the same coordinate system.</logic>
    <complete>Covers the upper arm only, six tiles north of grid line N1170000. Turbid water and floating debris hide the shoreline in places.</complete>
    <posacc>
      <horizpa>
        <horizpar>Tested to ASPRS Positional Accuracy Standards, Edition 2, with checkpoint survey error included. Horizontal RMSE 0.41 ft from 30 checkpoints.</horizpar>
        <qhorizpa>
          <horizpav>0.125</horizpav>
          <horizpae>RMSE in meters. See the report text for feet and method.</horizpae>
        </qhorizpa>
      </horizpa>
    </posacc>
    <lineage>
      <procstep>
        <procdesc>Image block adjusted in Agisoft Metashape Professional 2.1 with post-processed camera positions and 6 ground control points.</procdesc>
        <procdate>20241014</procdate>
      </procstep>
      <procstep>
        <procdesc>Images orthorectified on the 2023 bathymetric DEM and mosaicked. Seamlines edited by hand around debris.</procdesc>
        <procdate>20241028</procdate>
      </procstep>
      <procstep>
        <procdesc>Mosaic cut to 2,500 ft tiles and written as Cloud Optimized GeoTIFF.</procdesc>
        <procdate>20241106</procdate>
      </procstep>
    </lineage>
  </dataqual>
  <spdoinfo>
    <direct>Raster</direct>
    <rastinfo>
      <rasttype>Pixel</rasttype>
      <rowcount>20000</rowcount>
      <colcount>30000</colcount>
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
        <enttypl>LSR_2024_ORTHO_v01</enttypl>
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
    <resdesc>LSR_2024_ORTHO_v01</resdesc>
    <distliab>The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any particular use. The Authority is not liable for damages arising from use of the data.</distliab>
    <stdorder>
      <digform>
        <digtinfo>
          <formname>COG</formname>
          <transize>346.3</transize>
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
    <metd>20241204</metd>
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

## LSR\_2026\_Survey\_Report.docx

[Open the file](inputs/LSR_2026_Survey_Report.docx) · Word document, 142 KB

Laurel Shoals Reservoir, Pickens County, South Carolina  
Prepared for the Oolenoy Valley Water Authority  
Blue Wall Hydrographic, LLC, 118-B Rutherford Street, Greenville, SC 29609  
Project BWH-2604. Issued September 30, 2026

#### 1. Scope

Blue Wall Hydrographic surveyed the whole of Laurel Shoals Reservoir between February 17 and March 24, 2026. The work repeats the 2023 survey and adds new shoreline lidar, the first since 2020. It is the first whole-reservoir survey since Hurricane Helene and is meant for the capacity table update and the sediment program. Amy Maldonado, Reservoir Operations Manager, held the pool at winter drawdown until the lidar and first image flights were done.

| **Product**           | **Description**                                              |
|-----------------------|--------------------------------------------------------------|
| LSR_2026_LIDAR_v01    | Classified shoreline lidar, 23 LAZ tiles of 2,500 ft         |
| LSR_2026_BATHYPTS_v01 | Multibeam soundings, one per 1 ft cell, one LAZ file         |
| LSR_2026_BATHYDEM_v01 | 3 ft DEM of lakebed and shore to elevation 1,120 ft, one COG |
| LSR_2026_CONTOUR_v01  | 2 ft contours, one GeoPackage                                |
| LSR_2026_ORTHO_v01    | 0.25 ft natural color orthoimagery, 23 COG tiles of 2,500 ft |

#### 2. Control, datums and pool level

All products are on NAD83(2011), epoch 2010.00, South Carolina State Plane, international feet. Elevations are NAVD 88 in international feet, from ellipsoid heights and GEOID18. Two base stations, LSR-1 at the dam and LSR-4 at the upper boat ramp, were tied to NGS CORS by static GNSS sessions. Checkpoints were measured by RTK from these bases. Their own survey error is 0.05 ft RMSE, horizontal and vertical.

| **Dates**    | **Work**                                          | **Pool elevation (NAVD 88)** |
|--------------|---------------------------------------------------|------------------------------|
| Feb 17 to 18 | Lidar flights                                     | 1,084.2 ft, winter drawdown  |
| Feb 19       | Image flights, all blocks                         | 1,084.2 ft                   |
| Mar 2        | Image reflight, north block (sun glare on Feb 19) | 1,085.7 ft, refilling        |
| Mar 9 to 13  | Multibeam survey, main lines                      | 1,089.6 to 1,089.9 ft        |
| Mar 24       | Multibeam fill lines, two arms                    | 1,090.1 ft                   |

#### 3. Field collection

##### Lidar

Donald Jackson flew a RIEGL miniVUX-3UAV on a multirotor UAS at 260 ft above ground with 50 percent side overlap. Pulse density averages 24 per square meter on open ground, all swaths combined. Leaf-off conditions. The shore was covered from the drawn-down water line to at least elevation 1,120 ft.

##### Multibeam sonar

Samir Bishop led the survey on the 19 ft survey skiff with a Norbit iWBMSe multibeam sonar at 400 kHz and tightly coupled GNSS and inertial positioning. Lines were run for full bottom coverage in water deeper than about 3 ft. Sound speed was cast at least every two hours.

##### Imagery

Sony ILX-LR1 camera, 61 megapixels, 35 mm lens, flown at a ground pixel of 0.20 ft with 80 percent forward and 70 percent side overlap.

#### 4. Processing

Dwight Stephens processed the data. Steps and completion dates are below.

| **Product** | **Done**   | **Step**                                                                                                                                         |
|-------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| LIDAR       | 2026-02-26 | Flight trajectories post-processed against LSR-1 and LSR-4 in NovAtel Inertial Explorer                                                          |
| LIDAR       | 2026-03-05 | Swaths aligned to each other and shifted to ground control. Mean swath to swath difference 0.06 ft                                               |
| LIDAR       | 2026-03-27 | Points classified in TerraScan: unclassified (1), ground (2), low noise (7), water (9), high noise (18), ignored ground near the water line (20) |
| LIDAR       | 2026-04-10 | Ground class edited by hand, then cut to 2,500 ft tiles and written as LAS 1.4, point format 6, LAZ compressed                                   |
| BATHYPTS    | 2026-04-02 | Vessel trajectory post-processed, sound speed and patch test corrections applied in QPS Qimera                                                   |
| BATHYPTS    | 2026-04-16 | Soundings cleaned and a 1 ft CUBE surface made                                                                                                   |
| BATHYPTS    | 2026-04-21 | Surface nodes exported to LAZ as bathymetric points (class 40)                                                                                   |
| BATHYDEM    | 2026-05-12 | Lidar ground points and soundings combined in one terrain surface, joined at elevation 1,086 ft. Mean step at the join 0.03 ft                   |
| BATHYDEM    | 2026-05-20 | Gridded to 3 ft by natural neighbor, clipped at elevation 1,120 ft, written as COG with DEFLATE compression                                      |
| CONTOUR     | 2026-05-28 | DEM smoothed with a 5 by 5 cell mean filter and 2 ft contours drawn. Lines shorter than 30 ft removed, except closed depressions                 |
| CONTOUR     | 2026-06-03 | Attributes filled, topology checked for crossings and dangles, written to GeoPackage                                                             |
| ORTHO       | 2026-03-18 | Images aligned in Agisoft Metashape Professional with post-processed camera positions and 8 ground control points                                |
| ORTHO       | 2026-05-26 | Images orthorectified on the 2026 DEM and mosaicked. North block uses the March 2 images                                                         |
| ORTHO       | 2026-06-09 | Seamlines edited, color balanced, cut to 2,500 ft tiles, written as COG with JPEG compression                                                    |

##### Contour attributes

| **Field** | **Type** | **Meaning**                                                              |
|-----------|----------|--------------------------------------------------------------------------|
| ELEV_FT   | Integer  | Contour elevation, NAVD 88, international feet. Even values, 990 to 1118 |
| CTYPE     | Text     | Index (every 10 ft), Intermediate, Depression                            |
| SRC       | Text     | What the line rests on over most of its length: MBES, LIDAR or INTERP    |
| SURV_YR   | Integer  | Survey year, 2026 on every line                                          |

#### 5. Accuracy

Tested to the ASPRS Positional Accuracy Standards for Digital Geospatial Data, Edition 2. Final RMSE combines the measured RMSE with the 0.05 ft checkpoint survey error as the root sum of squares. All values are in feet.

| **Product** | **Test**                    | **Checks**                      | **Measured RMSE** | **Final RMSE** |
|-------------|-----------------------------|---------------------------------|-------------------|----------------|
| LIDAR       | Vertical, non-vegetated     | 32 checkpoints                  | 0.10              | 0.11           |
| LIDAR       | Vertical, vegetated         | 30 checkpoints                  | 0.24              | 0.25           |
| BATHYPTS    | Vertical                    | 31 pole and lead line soundings | 0.20              | 0.21           |
| BATHYDEM    | Vertical, exposed           | 32 checkpoints                  | 0.12              | 0.13           |
| BATHYDEM    | Vertical, submerged         | 31 pole and lead line soundings | 0.23              | 0.24           |
| ORTHO       | Horizontal (X 0.21, Y 0.19) | 30 checkpoints                  | 0.28              | 0.29           |

Horizontal accuracy of the elevation products was not tested against checkpoints. From sensor and positioning specifications, the expected horizontal RMSE is 0.22 ft for the lidar and 0.5 ft for the soundings, the DEM and the contours. Contours were not tested apart from the DEM. Sonar crosslines agreed with the main lines to 0.15 ft (one standard deviation).

#### 6. Coverage and checks

- Lidar: no voids larger than four square meters on land. Standing water returns are sparse and classed as water. Two private docks on the west arm were moving during flight and were left unclassified.

- Soundings: full coverage of water deeper than about 3 ft, about 808 acres.

- DEM and contours: 11.4 acres at the head of the upper arm, on the post-storm delta, were too shallow for the boat and still wet at drawdown. Elevations there are interpolated and contours are marked INTERP. See Figure 1.

- Orthoimagery: complete over all 23 tiles. The waterline differs between the north block (March 2) and the rest (February 19) because the pool rose 1.5 ft between flights.

- All files open. Every tile was checked for coordinate system, extent, tile edge match and duplicate points. No faults remain.

(picture)

*Figure 1. Tile layout, reservoir outline and interpolated area. Lidar and orthoimagery share the same tiles.*

Reviewed and approved:  
Margaret Fernandez, ACSM Certified Hydrographer, Principal

## OVWA\_Reservoir\_Data\_Catalog\_2024-02.xlsx

[Open the file](inputs/OVWA_Reservoir_Data_Catalog_2024-02.xlsx) · Excel workbook, 14 KB

**Sheet: Catalog**

| CatalogID | DatasetName | Reservoir | TypeCode | Title | CollStart | CollEnd | CollectedBy | Sensor | Format | FileCount | SizeMB | HorizEPSG | HorizUnit | VertDatum | Geoid |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OV-001 | LSR\_2009\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2009 | 2009-02-12 | 2009-02-12 | Keowee Aerial Mapping Co. | Zeiss RMK TOP 15 film, scanned 14 um | GeoTIFF | 23 | 433.7 | 2273 | ft | N/A | N/A |
| OV-002 | LSR\_2009\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2009 | 2009-06-08 | 2009-06-19 | Piedmont Soundings, Inc. | Odom Hydrotrac 200 kHz SBES | GeoTIFF | 1 | 4 | 2273 | ft | NAVD88 | GEOID03 |
| OV-003 | LSR\_2009\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2009 | 2009-06-08 | 2009-06-19 | Piedmont Soundings, Inc. | Odom Hydrotrac 200 kHz SBES | XYZ | 1 | 1.6 | 2273 | ft | NGVD29 | N/A |
| OV-004 | LSR\_2009\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2009 | 2009-06-08 | 2009-06-19 | Piedmont Soundings, Inc. | Odom Hydrotrac 200 kHz SBES | SHP | 5 | 7.2 | 2273 | ft | NGVD29 | N/A |
| OV-005 | DCR\_2012\_BATHYDEM\_v01 | DCR | BATHYDEM | Doddies Creek Reservoir Bathymetric DEM, 2012 | 2012-05-14 | 2012-05-18 | Piedmont Soundings, Inc. | Odom Echotrac CV100 SBES | GeoTIFF | 1 | 1.5 | 3361 | ft | NAVD88 | GEOID09 |
| OV-006 | DCR\_2012\_BATHYPTS\_v01 | DCR | BATHYPTS | Doddies Creek Reservoir Bathymetric Soundings, 2012 | 2012-05-14 | 2012-05-18 | Piedmont Soundings, Inc. | Odom Echotrac CV100 SBES | XYZ | 1 | 0.9 | 3361 | ft | NAVD88 | GEOID09 |
| OV-007 | LSR\_2015\_LIDAR\_v01 | LSR | LIDAR | Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2015 | 2015-01-27 | 2015-01-27 | Keowee Aerial Mapping Co. | Optech ALTM Gemini | LAS | 23 | 1177.4 | 6570 | ft | NAVD88 | GEOID12B |
| OV-008 | LSR\_2015\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2015 | 2015-02-03 | 2015-02-03 | Keowee Aerial Mapping Co. | Leica ADS80 | GeoTIFF | 12 | 268.8 | 2273 | ft | N/A | N/A |
| OV-009 | DCR\_2018\_LIDAR\_v01 | DCR | LIDAR | Doddies Creek Reservoir Shoreline Lidar Point Cloud, 2018 | 2018-02-21 | 2018-02-22 | Blue Wall Hydrographic, LLC | RIEGL VUX-1UAV | LAZ | 10 | 358.1 | 6570 | ft | NAVD88 | GEOID12B |
| OV-010 | DCR\_2018\_ORTHO\_v01 | DCR | ORTHO | Doddies Creek Reservoir Orthoimagery, 2018 | 2018-02-23 | 2018-02-23 | Blue Wall Hydrographic, LLC | Sony A7R II, 35 mm | GeoTIFF | 10 | 264.8 | 6570 | ft | N/A | N/A |
| OV-011 | LSR\_2020\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2020 | 2020-01-28 | 2020-03-20 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 15.3 | 6570 | ft | NAVD88 | GEOID12B |
| OV-012 | LSR\_2020\_BATHYDEM\_v02 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2020 | 2020-01-28 | 2020-03-20 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 15.1 | 6570 | ft | NAVD88 | GEOID18 |
| OV-013 | LSR\_2020\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2020 | 2020-01-28 | 2020-03-20 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 38.3 | 6570 | ft | NAVD88 | GEOID18 |
| OV-014 | LSR\_2020\_LIDAR\_v01 | LSR | LIDAR | Laurel Shoals Reservoir Shoreline Lidar Point Cloud, 2020 | 2020-01-28 | 2020-01-30 | Blue Wall Hydrographic, LLC | RIEGL VUX-1UAV | LAZ | 23 | 867.8 | 6570 | ft | NAVD88 | GEOID18 |
| OV-015 | LSR\_2020\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2020 | 2020-01-31 | 2020-01-31 | Blue Wall Hydrographic, LLC | Sony A7R IV, 35 mm | GeoTIFF | 84 | 1388.6 | 6570 | ft | N/A | N/A |
| OV-016 | LSR\_2020\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2020 | 2020-03-16 | 2020-03-20 | Blue Wall Hydrographic, LLC | R2Sonic 2022 MBES | LAZ | 1 | 88.7 | 6570 | ft | NAVD88 | GEOID18 |
| OV-017 | DCR\_2022\_BATHYDEM\_v01 | DCR | BATHYDEM | Doddies Creek Reservoir Bathymetric DEM, 2022 | 2018-02-21 | 2022-04-06 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 14.9 | 6570 | ft | NAVD88 | GEOID18 |
| OV-018 | DCR\_2022\_CONTOUR\_v01 | DCR | CONTOUR | Doddies Creek Reservoir Contours, 2022 | 2018-02-21 | 2022-04-06 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 18.1 | 6570 | ft | NAVD88 | GEOID18 |
| OV-019 | DCR\_2022\_ORTHO\_v01 | DCR | ORTHO | Doddies Creek Reservoir Orthoimagery, 2022 | 2022-02-10 | 2022-02-10 | Blue Wall Hydrographic, LLC | Sony A7R IV, 35 mm | COG | 10 | 650.3 | 6570 | ft | N/A | N/A |
| OV-020 | DCR\_2022\_BATHYPTS\_v01 | DCR | BATHYPTS | Doddies Creek Reservoir Bathymetric Soundings, 2022 | 2022-04-04 | 2022-04-06 | Blue Wall Hydrographic, LLC | Norbit iWBMS MBES | LAZ | 1 | 70.1 | 6570 | ft | NAVD88 | GEOID18 |
| OV-021 | LSR\_2023\_BATHYDEM\_v01 | LSR | BATHYDEM | Laurel Shoals Reservoir Bathymetric DEM, 2023 | 2020-01-28 | 2023-03-17 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | COG | 1 | 40.9 | 6570 | ft | NAVD88 | GEOID18 |
| OV-022 | LSR\_2023\_CONTOUR\_v01 | LSR | CONTOUR | Laurel Shoals Reservoir Contours, 2023 | 2020-01-28 | 2023-03-17 | Blue Wall Hydrographic, LLC | MBES + UAS lidar | GPKG | 1 | 43.8 | 6570 | ft | NAVD88 | GEOID18 |
| OV-023 | LSR\_2023\_ORTHO\_v01 | LSR | ORTHO | Laurel Shoals Reservoir Orthoimagery, 2023 | 2023-02-08 | 2023-02-08 | Blue Wall Hydrographic, LLC | Sony A7R IV, 35 mm | COG | 23 | 1223.1 | 6570 | ft | N/A | N/A |
| OV-024 | LSR\_2023\_BATHYPTS\_v01 | LSR | BATHYPTS | Laurel Shoals Reservoir Bathymetric Soundings, 2023 | 2023-03-13 | 2023-03-17 | Blue Wall Hydrographic, LLC | Norbit iWBMS MBES | LAZ | 1 | 194.6 | 6570 | ft | NAVD88 | GEOID18 |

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

## OVWA\_Reservoir\_Geospatial\_Data\_Standard\_Rev3.pdf

[Open the file](inputs/OVWA_Reservoir_Geospatial_Data_Standard_Rev3.pdf) · PDF, 100 KB

```
--- page 1 of 3 ---
Reservoir Geospatial Data Standard
Oolenoy Valley Water Authority, Pickens, South Carolina
Revision 3, effective January 17, 2024
This standard covers the survey, lidar and image data the Authority keeps for Laurel Shoals Reservoir and Doddies 
Creek Reservoir. The archive is held for the Authority by its survey contractor. The archive has three parts that must 
agree: the files, the Reservoir Data Catalog, and one metadata record for each dataset.
1. Archive layout and names
Each dataset sits in its own folder, at <Reservoir>/<Year>/<DatasetName>/. The metadata record sits in the same 
folder and is named <DatasetName>.xml. Nothing else goes in a dataset folder.
Dataset names take the form RES_YYYY_TYPE_vNN, for example LSR_2023_BATHYDEM_v01. YYYY is the survey year. 
A reissue of the same dataset takes the next version number. Tiles add the lower left corner of the tile in hundreds 
of grid units, for example _E15075N11625.
Type code
Type name
Contents
BATHYPTS
Bathymetric Soundings
Sonar soundings as lakebed elevations
LIDAR
Shoreline Lidar Point Cloud
Classified lidar points, tiled
BATHYDEM
Bathymetric DEM
Elevation grid of lakebed and shore
CONTOUR
Contours
Contour lines made from the DEM
ORTHO
Orthoimagery
Orthorectified image tiles
2. Coordinate systems and units
New data are delivered on EPSG:6570, NAD83(2011) / South Carolina (ft), with NAVD 88 heights in international feet, 
EPSG:8228, on the current NGS geoid model. Older data stay on the system they were delivered in. The catalog 
states what each dataset is really on. The file header governs if the catalog and the header differ.
3. Catalog
The catalog has one row for every dataset folder in the archive. Where a value is held in the file listing or the file 
headers, the row must match them. Values held in neither place (sensor, dates, geoid, accuracy) come from the 
metadata record or survey report.
Field
Rule
CatalogID
OV-001 onward. Never changed or reused. New rows take the next numbers in order of 
CollStart, then DatasetName.
DatasetName, Reservoir, 
TypeCode
As in section 1.
Title
Same as the title in the metadata record: reservoir name, type name, comma, year. Event 
surveys add the area and event.
CollStart, CollEnd
First and last day of field collection. For a dataset made from others, the full range of its 
sources.
CollectedBy, Sensor
Firm that did the survey. Make and model of the sensor. For a merged product, "MBES + 
UAS lidar".
Format
Code from the Codes tab.
FileCount, SizeMB
All files in the dataset folder except the metadata record. Each part of a shapefile counts 
as a file. 1 MB is 1,000,000 bytes. One decimal.
OVWA Reservoir Geospatial Data Standard, Rev. 3    Page 1

--- page 2 of 3 ---
Field
Rule
HorizEPSG, HorizUnit
EPSG code and unit of the horizontal system. ft is the international foot, ftUS the US 
survey foot, m the meter.
VertDatum, Geoid, VertUnit
NAVD88 or NGVD29, geoid model, and unit of elevation. Geoid is N/A for NGVD29. All 
three are N/A for ORTHO.
Resolution
Cell or pixel size in HorizUnit. For CONTOUR, the contour interval in VertUnit. N/A for 
point data.
West, East, South, North
Geographic extent in decimal degrees, five decimals, west longitude negative.
HorizRMSE_ft
ORTHO only, otherwise N/A.
VertRMSE_ft
N/A for ORTHO. For LIDAR, the non-vegetated value. For BATHYDEM, the larger of the 
submerged and exposed values. CONTOUR takes the value of its DEM.
Status, SupersededBy
See section 4.
MetadataFile
File name of the metadata record. "None" if the folder has no record.
StoragePath
Dataset folder, from the archive root, with a closing slash.
LastVerified
Date of the file listing and headers the row was last checked against.
Notes
Anything a later user needs that has no field. May be blank.
4. Status
Status
Meaning
Current
The newest whole-reservoir dataset of its type. There is only one for each reservoir and type.
Superseded
A newer version or a newer whole-reservoir survey of the same type has replaced it. SupersededBy 
names the dataset that directly replaced it and is not changed when that one is replaced in turn.
Event
Covers part of a reservoir, or was made for one event such as a storm. An Event dataset does not 
supersede anything and is not superseded.
Withdrawn
Pulled from use with nothing to replace it.
5. Change Log
Every edit to an existing row is logged: one line for each field changed, with the old value, the new value and the 
basis for the change. A new row is one line, "Row added". LastVerified dates are not logged. Earlier log lines are 
never edited.
6. Metadata records
Records follow the FGDC Content Standard for Digital Geospatial Metadata, FGDC-STD-001-1998, as XML with the 
standard short element names in the standard order. They must open and parse without errors. Each record 
describes one dataset, all tiles together, and its values must agree with the catalog row.
Section
Elements
Authority requirement
1 Identification
citation
Origin is the Authority. Publication date is the issue date of the survey 
report. Title as in the catalog.
descript
Abstract says what the data are, where, when, how collected, cell size or 
density, and vertical reference. Supplemental information gives EPSG codes 
and geoid model.
timeperd
Same dates as CollStart and CollEnd. Currentness is "ground condition".
spdom
Same extent as the catalog.
keywords
ISO 19115 Topic Category and OVWA Type Keywords from section 7. Place 
keywords: reservoir, county, state.
accconst, useconst
Wording from section 7.
ptcontac, datacred
Contact is the Authority's GIS and Records Coordinator. Credit the survey 
firm.
OVWA Reservoir Geospatial Data Standard, Rev. 3    Page 2

--- page 3 of 3 ---
Section
Elements
Authority requirement
2 Data quality
logic, complete
What was checked. What is covered, and every known gap with its size and 
cause.
posacc
Horizontal and vertical report, with RMSE, number of checks and test 
method. Include checkpoint survey error, per ASPRS Edition 2. Write feet in 
the report text. The numeric value elements are in meters to three 
decimals, as FGDC defines them (feet x 0.3048). Vertical is left out for 
ORTHO.
lineage
One process step for each step in the survey report, with its date. For 
BATHYDEM and CONTOUR, a source entry for each archived dataset used.
3 Spatial data 
organization
spdoinfo
Rows and columns for rasters, counting the whole tile mosaic. Object type 
and count for points and lines.
4 Spatial reference
spref
Full State Plane parameters, zone 3900, and geodetic model. Vertical 
definition for all types but ORTHO.
5 Entity and attribute
eainfo
Every attribute or band, with definition, units and range or codes. For point 
clouds, every class present.
6 Distribution
distinfo
Distributor is the Authority. Liability wording from section 7. Format and 
size in MB as in the catalog.
7 Metadata reference
metainfo
Date written. Contact is the person at the survey firm who keeps the 
archive.
7. Standard wording and keywords
Type
ISO 19115 topic category
OVWA type keywords
Access
BATHYPTS
elevation, inlandWaters
bathymetry, soundings
Restricted
LIDAR
elevation
lidar, point cloud
Open
BATHYDEM
elevation, inlandWaters
bathymetry, DEM
Restricted
CONTOUR
elevation, inlandWaters
bathymetry, contours
Restricted
ORTHO
imageryBaseMapsEarthCover
orthoimagery
Open
Access, Restricted: Restricted. Authority staff and approved contractors only. Contains water supply infrastructure 
information.
Access, Open: None. Available to the public on request to the Authority.
Use: Not for navigation. Not a boundary or property survey. Users are responsible for checking that the data suit 
their purpose. Credit the Oolenoy Valley Water Authority.
Liability: The Authority provides these data as is and makes no warranty as to their accuracy or fitness for any 
particular use. The Authority is not liable for damages arising from use of the data.
Revision history
Rev.
Date
Change
1
2020-11-16
First issue
2
2022-10-03
COG and GeoPackage accepted. Event status added.
3
2024-01-17
Accuracy stated as RMSE, per ASPRS Edition 2. Standard wording moved to section 7.
OVWA Reservoir Geospatial Data Standard, Rev. 3    Page 3
```

## archive\_file\_listing\_2026-10-14.csv

[Open the file](inputs/archive_file_listing_2026-10-14.csv) · CSV table, 23 KB

| path | size\_bytes | modified |
|---|---|---|
| docs/OVWA\_Reservoir\_Data\_Catalog\_2024-02.xlsx | 13987 | 2024-02-29 15:12 |
| docs/OVWA\_Reservoir\_Geospatial\_Data\_Standard\_Rev3.pdf | 102619 | 2024-01-17 10:05 |
| docs/LSR\_2026\_Survey\_Report.docx | 145353 | 2026-10-06 09:41 |
| DCR/2012/DCR\_2012\_BATHYDEM\_v01/DCR\_2012\_BATHYDEM\_v01.tif | 1482516 | 2016-05-11 14:24 |
| DCR/2012/DCR\_2012\_BATHYDEM\_v01/DCR\_2012\_BATHYDEM\_v01.xml | 12425 | 2020-12-02 11:38 |
| DCR/2012/DCR\_2012\_BATHYPTS\_v01/DCR\_2012\_BATHYPTS\_v01.txt | 945292 | 2016-05-11 10:14 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15325N11300.laz | 26044128 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15350N11300.laz | 40756807 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15300N11325.laz | 45882885 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15325N11325.laz | 22824865 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15350N11325.laz | 41730705 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15300N11350.laz | 38993983 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15325N11350.laz | 34397113 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15350N11350.laz | 43011158 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15300N11375.laz | 30099565 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01\_E15325N11375.laz | 34349288 | 2018-09-27 11:08 |
| DCR/2018/DCR\_2018\_LIDAR\_v01/DCR\_2018\_LIDAR\_v01.xml | 9366 | 2020-12-02 09:16 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15325N11300.tif | 27841873 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15350N11300.tif | 21183405 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15300N11325.tif | 26763273 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15325N11325.tif | 20078319 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15350N11325.tif | 24490017 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15300N11350.tif | 34480649 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15325N11350.tif | 23083568 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15350N11350.tif | 33128182 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15300N11375.tif | 25143089 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01\_E15325N11375.tif | 28582512 | 2018-09-27 14:33 |
| DCR/2018/DCR\_2018\_ORTHO\_v01/DCR\_2018\_ORTHO\_v01.xml | 12194 | 2020-12-02 18:44 |
| DCR/2022/DCR\_2022\_BATHYDEM\_v01/DCR\_2022\_BATHYDEM\_v01.tif | 14920920 | 2022-10-20 09:39 |
| DCR/2022/DCR\_2022\_BATHYDEM\_v01/DCR\_2022\_BATHYDEM\_v01.xml | 13545 | 2022-11-01 15:12 |
| DCR/2022/DCR\_2022\_BATHYPTS\_v01/DCR\_2022\_BATHYPTS\_v01.laz | 70115596 | 2022-10-20 14:39 |
| DCR/2022/DCR\_2022\_BATHYPTS\_v01/DCR\_2022\_BATHYPTS\_v01.xml | 10867 | 2022-11-01 17:13 |
| DCR/2022/DCR\_2022\_CONTOUR\_v01/DCR\_2022\_CONTOUR\_v01.gpkg | 18057593 | 2022-10-20 13:24 |
| DCR/2022/DCR\_2022\_CONTOUR\_v01/DCR\_2022\_CONTOUR\_v01.xml | 9298 | 2022-11-01 18:13 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15325N11300.tif | 60258792 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15350N11300.tif | 44874829 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15300N11325.tif | 72909294 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15325N11325.tif | 56951284 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15350N11325.tif | 73214307 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15300N11350.tif | 73821414 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15325N11350.tif | 67820830 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15350N11350.tif | 68865774 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15300N11375.tif | 68499075 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01\_E15325N11375.tif | 63104493 | 2022-10-20 10:29 |
| DCR/2022/DCR\_2022\_ORTHO\_v01/DCR\_2022\_ORTHO\_v01.xml | 9277 | 2022-11-01 18:11 |
| LSR/2009/LSR\_2009\_BATHYDEM\_v01/LSR\_2009\_BATHYDEM\_v01.tif | 3965903 | 2016-05-11 13:05 |
| LSR/2009/LSR\_2009\_BATHYDEM\_v01/LSR\_2009\_BATHYDEM\_v01.xml | 11713 | 2020-12-02 16:43 |
| LSR/2009/LSR\_2009\_BATHYPTS\_v01/LSR\_2009\_BATHYPTS\_v01.txt | 1634462 | 2016-05-11 09:30 |
| LSR/2009/LSR\_2009\_BATHYPTS\_v01/LSR\_2009\_BATHYPTS\_v01.xml | 10697 | 2020-12-02 13:25 |
| LSR/2009/LSR\_2009\_CONTOUR\_v01/LSR\_2009\_CONTOUR\_v01.shp | 6247904 | 2016-05-11 08:17 |
| LSR/2009/LSR\_2009\_CONTOUR\_v01/LSR\_2009\_CONTOUR\_v01.dbf | 969554 | 2016-05-11 08:17 |
| LSR/2009/LSR\_2009\_CONTOUR\_v01/LSR\_2009\_CONTOUR\_v01.shx | 9494 | 2016-05-11 08:17 |
| LSR/2009/LSR\_2009\_CONTOUR\_v01/LSR\_2009\_CONTOUR\_v01.prj | 504 | 2016-05-11 08:17 |
| LSR/2009/LSR\_2009\_CONTOUR\_v01/LSR\_2009\_CONTOUR\_v01.cpg | 5 | 2016-05-11 08:17 |
| LSR/2009/LSR\_2009\_CONTOUR\_v01/LSR\_2009\_CONTOUR\_v01.xml | 10862 | 2020-12-02 16:00 |
| LSR/2009/LSR\_2009\_ORTHO\_v01/LSR\_2009\_ORTHO\_v01\_E15100N11575.tif | 23664010 | 2016-05-11 14:13 |
| LSR/2009/LSR\_2009\_ORTHO\_v01/LSR\_2009\_ORTHO\_v01\_E15125N11575.tif | 20235381 | 2016-05-11 14:13 |
| LSR/2009/LSR\_2009\_ORTHO\_v01/LSR\_2009\_ORTHO\_v01\_E15075N11600.tif | 12862269 | 2016-05-11 14:13 |
| LSR/2009/LSR\_2009\_ORTHO\_v01/LSR\_2009\_ORTHO\_v01\_E15100N11600.tif | 22797464 | 2016-05-11 14:13 |

… (201 more rows in the original file)

## archive\_headers\_2026-10-14.txt

[Open the file](inputs/archive_headers_2026-10-14.txt) · text, 49 KB

```
OVWA archive header dump
Run 2026-10-14 by D. Stephens, Blue Wall Hydrographic, with arc_headers.sh
Root: \\BWH-NAS2\OVWA_Archive\

Single rasters:  gdalinfo -stats -wkt_format WKT1
Tiled rasters:   gdalbuildvrt to a temporary VRT, then gdalinfo on the VRT. Compression and layout are from the first tile.
Point clouds:    pdal info per tile, rolled up into one block per dataset. min/max are over all tiles.
Vectors:         ogrinfo -so -al
XYZ text:        first lines of the file, then row count and min/max
"Geographic extent" at the end of each block is the min/max of the four corners in decimal degrees on the dataset's own NAD83 realization.
31 dataset folders found.

==============================================================================
[01] DCR/2012/DCR_2012_BATHYDEM_v01/
==============================================================================
Driver: GTiff/GeoTIFF
Files: DCR_2012_BATHYDEM_v01.tif
Size is 610, 920
Coordinate System is:
COMPD_CS["NAD83(HARN) / South Carolina (ft) + NAVD88 height (ftUS)",
    PROJCS["NAD83(HARN) / South Carolina (ft)",
        GEOGCS["NAD83(HARN)",
            DATUM["NAD83_High_Accuracy_Reference_Network",
                SPHEROID["GRS 1980",6378137,298.257222101,
                    AUTHORITY["EPSG","7019"]],
                AUTHORITY["EPSG","6152"]],
            PRIMEM["Greenwich",0,
                AUTHORITY["EPSG","8901"]],
            UNIT["degree",0.0174532925199433,
                AUTHORITY["EPSG","9122"]],
            AUTHORITY["EPSG","4152"]],
        PROJECTION["Lambert_Conformal_Conic_2SP"],
        PARAMETER["latitude_of_origin",31.8333333333333],
        PARAMETER["central_meridian",-81],
        PARAMETER["standard_parallel_1",34.8333333333333],
        PARAMETER["standard_parallel_2",32.5],
        PARAMETER["false_easting",2000000],
        PARAMETER["false_northing",0],
        UNIT["foot",0.3048,
            AUTHORITY["EPSG","9002"]],
        AXIS["Easting",EAST],
        AXIS["Northing",NORTH],
        AUTHORITY["EPSG","3361"]],
    VERT_CS["NAVD88 height (ftUS)",
        VERT_DATUM["North American Vertical Datum 1988",2005,
            AUTHORITY["EPSG","5103"]],
        UNIT["US survey foot",0.304800609601219,
            AUTHORITY["EPSG","9003"]],
        AXIS["Gravity-related height",UP],
        AUTHORITY["EPSG","6360"]]]
Data axis to CRS axis mapping: 1,2
Origin = (1530800.000000000000000,1139400.000000000000000)
Pixel Size = (10.000000000000000,-10.000000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  COMPRESSION=DEFLATE
  INTERLEAVE=BAND
Corner Coordinates:
Upper Left  ( 1530800.000, 1139400.000) ( 82d33'56.64"W, 34d57'18.06"N)
Lower Left  ( 1530800.000, 1130200.000) ( 82d33'54.97"W, 34d55'47.07"N)
Upper Right ( 1536900.000, 1139400.000) ( 82d32'43.37"W, 34d57'18.96"N)
Lower Right ( 1536900.000, 1130200.000) ( 82d32'41.72"W, 34d55'47.98"N)
Band 1 Block=610x1 Type=Float32, ColorInterp=Gray
  Description = Elevation
  Min=860.720 Max=913.500
  NoData Value=-9999
Geographic extent: W -82.56573  E -82.54492  S 34.92974  N 34.95527

==============================================================================
[02] DCR/2012/DCR_2012_BATHYPTS_v01/
==============================================================================
$ head -8 DCR_2012_BATHYPTS_v01.txt
# Doddies Creek Reservoir sounding survey  Piedmont Soundings, Inc.
# Survey dates 2012-05-14 to 2012-05-18
# Horizontal: NAD83(HARN) South Carolina SPC 3900, international feet
# Vertical: NAVD 88 (GEOID09), US survey feet
# Easting,Northing,Elevation
1533304.6,1138535.4,902.3
1532782.0,1134788.7,875.6
1532427.8,1137951.2,880.9
rows: 27,604
E 1530944.7 to 1536702.3   N 1130388.5 to 1139204.2   Z 861.0 to 912.2
Geographic extent: W -82.56524  E -82.54559  S 34.93027  N 34.95472

==============================================================================
[03] DCR/2018/DCR_2018_LIDAR_v01/
==============================================================================
files:            10
LAS version:      1.4, point format 6
compressed:       true (LAZ)
point count:      66,210,487
min x, y, z:      1530783.97, 1130108.08, 908.30
max x, y, z:      1536798.58, 1139643.56, 1042.60
scale x, y, z:    0.01, 0.01, 0.01
classification:
     1  Unclassified            36,534,948
     2  Ground                  21,935,534
     7  Low noise                   39,726
     9  Water                    7,700,279
SRS:              NAD83(2011) / South Carolina (ft) + NAVD88 height (ftUS)
                  EPSG:6570+6360
units:            horizontal foot, vertical US survey foot
Geographic extent: W -82.56580  E -82.54526  S 34.92949  N 34.95593

==============================================================================
[04] DCR/2018/DCR_2018_ORTHO_v01/
==============================================================================
Driver: VRT/Virtual Raster
Files: DCR_2018_ORTHO_v01.vrt (temporary, 10 source tiles)
Size is 15000, 20000
Coordinate System is:
PROJCS["NAD83(2011) / South Carolina (ft)",
    GEOGCS["NAD83(2011)",
        DATUM["NAD83_National_Spatial_Reference_System_2011",
            SPHEROID["GRS 1980",6378137,298.257222101,
                AUTHORITY["EPSG","7019"]],
            AUTHORITY["EPSG","1116"]],
        PRIMEM["Greenwich",0,
            AUTHORITY["EPSG","8901"]],
        UNIT["degree",0.0174532925199433,
            AUTHORITY["EPSG","9122"]],
        AUTHORITY["EPSG","6318"]],
    PROJECTION["Lambert_Conformal_Conic_2SP"],
    PARAMETER["latitude_of_origin",31.8333333333333],
    PARAMETER["central_meridian",-81],
    PARAMETER["standard_parallel_1",34.8333333333333],
    PARAMETER["standard_parallel_2",32.5],
    PARAMETER["false_easting",2000000],
    PARAMETER["false_northing",0],
    UNIT["foot",0.3048,
        AUTHORITY["EPSG","9002"]],
    AXIS["Easting",EAST],
    AXIS["Northing",NORTH],
    AUTHORITY["EPSG","6570"]]
Data axis to CRS axis mapping: 1,2
Origin = (1530000.000000000000000,1140000.000000000000000)
Pixel Size = (0.500000000000000,-0.500000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  COMPRESSION=YCbCr JPEG
  INTERLEAVE=PIXEL
Corner Coordinates:
Upper Left  ( 1530000.000, 1140000.000) ( 82d34' 6.36"W, 34d57'23.87"N)
Lower Left  ( 1530000.000, 1130000.000) ( 82d34' 4.54"W, 34d55'44.98"N)
Upper Right ( 1537500.000, 1140000.000) ( 82d32'36.27"W, 34d57'24.99"N)
Lower Right ( 1537500.000, 1130000.000) ( 82d32'34.48"W, 34d55'46.09"N)
Band 1 Block=256x256 Type=Byte, ColorInterp=Red
Band 2 Block=256x256 Type=Byte, ColorInterp=Green
Band 3 Block=256x256 Type=Byte, ColorInterp=Blue
Geographic extent: W -82.56843  E -82.54291  S 34.92916  N 34.95694

==============================================================================
[05] DCR/2022/DCR_2022_BATHYDEM_v01/
==============================================================================
Driver: GTiff/GeoTIFF
Files: DCR_2022_BATHYDEM_v01.tif
Size is 2033, 3066
Coordinate System is:
COMPD_CS["NAD83(2011) / South Carolina (ft) + NAVD88 height (ft)",
    PROJCS["NAD83(2011) / South Carolina (ft)",
        GEOGCS["NAD83(2011)",
            DATUM["NAD83_National_Spatial_Reference_System_2011",
                SPHEROID["GRS 1980",6378137,298.257222101,
                    AUTHORITY["EPSG","7019"]],
                AUTHORITY["EPSG","1116"]],
            PRIMEM["Greenwich",0,
                AUTHORITY["EPSG","8901"]],
            UNIT["degree",0.0174532925199433,
                AUTHORITY["EPSG","9122"]],
            AUTHORITY["EPSG","6318"]],
        PROJECTION["Lambert_Conformal_Conic_2SP"],
        PARAMETER["latitude_of_origin",31.8333333333333],
        PARAMETER["central_meridian",-81],
        PARAMETER["standard_parallel_1",34.8333333333333],
        PARAMETER["standard_parallel_2",32.5],
        PARAMETER["false_easting",2000000],
        PARAMETER["false_northing",0],
        UNIT["foot",0.3048,
            AUTHORITY["EPSG","9002"]],
        AXIS["Easting",EAST],
        AXIS["Northing",NORTH],
        AUTHORITY["EPSG","6570"]],
    VERT_CS["NAVD88 height (ft)",
        VERT_DATUM["North American Vertical Datum 1988",2005,
            AUTHORITY["EPSG","5103"]],
        UNIT["foot",0.3048,
            AUTHORITY["EPSG","9002"]],
        AXIS["Gravity-related height",UP],
        AUTHORITY["EPSG","8228"]]]
Data axis to CRS axis mapping: 1,2
Origin = (1530801.000000000000000,1139400.000000000000000)
Pixel Size = (3.000000000000000,-3.000000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  LAYOUT=COG
  COMPRESSION=DEFLATE
  INTERLEAVE=BAND
Corner Coordinates:
Upper Left  ( 1530801.000, 1139400.000) ( 82d33'56.63"W, 34d57'18.06"N)
Lower Left  ( 1530801.000, 1130202.000) ( 82d33'54.95"W, 34d55'47.09"N)
Upper Right ( 1536900.000, 1139400.000) ( 82d32'43.37"W, 34d57'18.96"N)
Lower Right ( 1536900.000, 1130202.000) ( 82d32'41.72"W, 34d55'48.00"N)
Band 1 Block=512x512 Type=Float32, ColorInterp=Gray
  Description = Elevation
  Min=858.800 Max=940.000
  NoData Value=-9999
Geographic extent: W -82.56573  E -82.54492  S 34.92975  N 34.95527

==============================================================================
[06] DCR/2022/DCR_2022_BATHYPTS_v01/
==============================================================================
files:            1
LAS version:      1.4, point format 6
compressed:       true (LAZ)
point count:      12,044,093
min x, y, z:      1530911.00, 1130342.00, 858.91
max x, y, z:      1536735.00, 1139238.00, 910.80
scale x, y, z:    0.01, 0.01, 0.01
classification:
    40  Bathymetric point       12,044,093
SRS:              NAD83(2011) / South Carolina (ft) + NAVD88 height (ft)
                  EPSG:6570+8228
units:            horizontal foot, vertical foot
Geographic extent: W -82.56535  E -82.54548  S 34.93014  N 34.95482

==============================================================================
[07] DCR/2022/DCR_2022_CONTOUR_v01/
==============================================================================
INFO: Open of `DCR_2022_CONTOUR_v01.gpkg'
      using driver `GPKG' successful.

Layer name: contour_2ft
Geometry: 3D Line String
Feature Count: 2466
Extent: (1530815.400000, 1130217.700000) - (1536887.100000, 1139388.000000)
Layer SRS WKT:
PROJCS["NAD83(2011) / South Carolina (ft)",
    GEOGCS["NAD83(2011)",
        DATUM["NAD83_National_Spatial_Reference_System_2011",
            SPHEROID["GRS 1980",6378137,298.257222101,
                AUTHORITY["EPSG","7019"]],
            AUTHORITY["EPSG","1116"]],
        PRIMEM["Greenwich",0,
            AUTHORITY["EPSG","8901"]],
        UNIT["degree",0.0174532925199433,
            AUTHORITY["EPSG","9122"]],
        AUTHORITY["EPSG","6318"]],
    PROJECTION["Lambert_Conformal_Conic_2SP"],
    PARAMETER["latitude_of_origin",31.8333333333333],
    PARAMETER["central_meridian",-81],
    PARAMETER["standard_parallel_1",34.8333333333333],
    PARAMETER["standard_parallel_2",32.5],
    PARAMETER["false_easting",2000000],
    PARAMETER["false_northing",0],
    UNIT["foot",0.3048,
        AUTHORITY["EPSG","9002"]],
    AXIS["Easting",EAST],
    AXIS["Northing",NORTH],
    AUTHORITY["EPSG","6570"]]
Data axis to CRS axis mapping: 1,2
FID Column = fid
Geometry Column = geom
ELEV_FT: Integer (0.0) NOT NULL
CTYPE: String (12.0)
SRC: String (6.0)
SURV_YR: Integer (0.0)
ELEV_FT min/max: 860 / 938
Geographic extent: W -82.56568  E -82.54497  S 34.92979  N 34.95523

==============================================================================
[08] DCR/2022/DCR_2022_ORTHO_v01/
==============================================================================
Driver: VRT/Virtual Raster
Files: DCR_2022_ORTHO_v01.vrt (temporary, 10 source tiles)
Size is 30000, 40000
Coordinate System is:
PROJCS["NAD83(2011) / South Carolina (ft)",
    GEOGCS["NAD83(2011)",
        DATUM["NAD83_National_Spatial_Reference_System_2011",
            SPHEROID["GRS 1980",6378137,298.257222101,
                AUTHORITY["EPSG","7019"]],
            AUTHORITY["EPSG","1116"]],
        PRIMEM["Greenwich",0,
            AUTHORITY["EPSG","8901"]],
        UNIT["degree",0.0174532925199433,
            AUTHORITY["EPSG","9122"]],
        AUTHORITY["EPSG","6318"]],
    PROJECTION["Lambert_Conformal_Conic_2SP"],
    PARAMETER["latitude_of_origin",31.8333333333333],
    PARAMETER["central_meridian",-81],
    PARAMETER["standard_parallel_1",34.8333333333333],
    PARAMETER["standard_parallel_2",32.5],
    PARAMETER["false_easting",2000000],
    PARAMETER["false_northing",0],
    UNIT["foot",0.3048,
        AUTHORITY["EPSG","9002"]],
    AXIS["Easting",EAST],
    AXIS["Northing",NORTH],
    AUTHORITY["EPSG","6570"]]
Data axis to CRS axis mapping: 1,2
Origin = (1530000.000000000000000,1140000.000000000000000)
Pixel Size = (0.250000000000000,-0.250000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  LAYOUT=COG
  COMPRESSION=YCbCr JPEG
  INTERLEAVE=PIXEL
Corner Coordinates:
Upper Left  ( 1530000.000, 1140000.000) ( 82d34' 6.36"W, 34d57'23.87"N)
Lower Left  ( 1530000.000, 1130000.000) ( 82d34' 4.54"W, 34d55'44.98"N)
Upper Right ( 1537500.000, 1140000.000) ( 82d32'36.27"W, 34d57'24.99"N)
Lower Right ( 1537500.000, 1130000.000) ( 82d32'34.48"W, 34d55'46.09"N)
Band 1 Block=512x512 Type=Byte, ColorInterp=Red
Band 2 Block=512x512 Type=Byte, ColorInterp=Green
Band 3 Block=512x512 Type=Byte, ColorInterp=Blue
Geographic extent: W -82.56843  E -82.54291  S 34.92916  N 34.95694

==============================================================================
[09] LSR/2009/LSR_2009_BATHYDEM_v01/
==============================================================================
Driver: GTiff/GeoTIFF
Files: LSR_2009_BATHYDEM_v01.tif
Size is 870, 1650
Coordinate System is:
COMPD_CS["NAD83 / South Carolina (ft) + NGVD29 height (ftUS)",
    PROJCS["NAD83 / South Carolina (ft)",
        GEOGCS["NAD83",
            DATUM["North_American_Datum_1983",
                SPHEROID["GRS 1980",6378137,298.257222101,
                    AUTHORITY["EPSG","7019"]],
                AUTHORITY["EPSG","6269"]],
            PRIMEM["Greenwich",0,
                AUTHORITY["EPSG","8901"]],
            UNIT["degree",0.0174532925199433,
                AUTHORITY["EPSG","9122"]],
            AUTHORITY["EPSG","4269"]],
        PROJECTION["Lambert_Conformal_Conic_2SP"],
        PARAMETER["latitude_of_origin",31.8333333333333],
        PARAMETER["central_meridian",-81],
        PARAMETER["standard_parallel_1",34.8333333333333],
        PARAMETER["standard_parallel_2",32.5],
        PARAMETER["false_easting",2000000],
        PARAMETER["false_northing",0],
        UNIT["foot",0.3048,
            AUTHORITY["EPSG","9002"]],
        AXIS["Easting",EAST],
        AXIS["Northing",NORTH],
        AUTHORITY["EPSG","2273"]],
    VERT_CS["NGVD29 height (ftUS)",
        VERT_DATUM["National Geodetic Vertical Datum 1929",2005,
            AUTHORITY["EPSG","5102"]],
        UNIT["US survey foot",0.304800609601219,
            AUTHORITY["EPSG","9003"]],
        AXIS["Gravity-related height",UP],
        AUTHORITY["EPSG","5702"]]]
Data axis to CRS axis mapping: 1,2
Origin = (1508100.000000000000000,1174500.000000000000000)
Pixel Size = (10.000000000000000,-10.000000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  COMPRESSION=DEFLATE
  INTERLEAVE=BAND
Corner Coordinates:
Upper Left  ( 1508100.000, 1174500.000) ( 82d38'36.00"W, 35d 3' 1.67"N)
Lower Left  ( 1508100.000, 1158000.000) ( 82d38'32.85"W, 35d 0'18.51"N)
Upper Right ( 1516800.000, 1174500.000) ( 82d36'51.39"W, 35d 3' 3.02"N)
Lower Right ( 1516800.000, 1158000.000) ( 82d36'48.29"W, 35d 0'19.86"N)
Band 1 Block=870x1 Type=Float32, ColorInterp=Gray
  Description = Elevation
  Min=991.870 Max=1090.200
  NoData Value=-9999
Geographic extent: W -82.64333  E -82.61341  S 35.00514  N 35.05084

==============================================================================
[10] LSR/2009/LSR_2009_BATHYPTS_v01/
==============================================================================
$ head -8 LSR_2009_BATHYPTS_v01.txt
# Laurel Shoals Reservoir sounding survey  Piedmont Soundings, Inc.
# Survey dates 2009-06-08 to 2009-06-19
# Horizontal: NAD83 South Carolina SPC 3900, international feet
# Vertical: NGVD 29, US survey feet
# Easting,Northing,Elevation
1513905.2,1166074.0,998.1
1515199.6,1163475.0,1030.0
1511038.6,1171011.0,1030.8
rows: 48,216
E 1508212.4 to 1516604.9   N 1158120.8 to 1173988.1   Z 992.1 to 1089.4
Geographic extent: W -82.64293  E -82.61407  S 35.00548  N 35.04943

==============================================================================
[11] LSR/2009/LSR_2009_CONTOUR_v01/
==============================================================================
INFO: Open of `LSR_2009_CONTOUR_v01.shp'
      using driver `ESRI Shapefile' successful.

Layer name: LSR_2009_CONTOUR_v01
Geometry: Line String
Feature Count: 1187
Extent: (1508188.200000, 1158104.600000) - (1516633.700000, 1174011.900000)
Layer SRS WKT:
PROJCS["NAD83 / South Carolina (ft)",
    GEOGCS["NAD83",
        DATUM["North_American_Datum_1983",
            SPHEROID["GRS 1980",6378137,298.257222101,
                AUTHORITY["EPSG","7019"]],
            AUTHORITY["EPSG","6269"]],
        PRIMEM["Greenwich",0,
            AUTHORITY["EPSG","8901"]],
        UNIT["degree",0.0174532925199433,
            AUTHORITY["EPSG","9122"]],
        AUTHORITY["EPSG","4269"]],
    PROJECTION["Lambert_Conformal_Conic_2SP"],
    PARAMETER["latitude_of_origin",31.8333333333333],
    PARAMETER["central_meridian",-81],
    PARAMETER["standard_parallel_1",34.8333333333333],
    PARAMETER["standard_parallel_2",32.5],
    PARAMETER["false_easting",2000000],
    PARAMETER["false_northing",0],
    UNIT["foot",0.3048,
        AUTHORITY["EPSG","9002"]],
    AXIS["Easting",EAST],
    AXIS["Northing",NORTH],
    AUTHORITY["EPSG","2273"]]
Data axis to CRS axis mapping: 1,2
ELEV_NGVD: Integer (6.0)
INDEX: String (1.0)
ELEV_NGVD min/max: 992 / 1090
Geographic extent: W -82.64301  E -82.61397  S 35.00543  N 35.04949

==============================================================================
[12] LSR/2009/LSR_2009_ORTHO_v01/
==============================================================================
Driver: VRT/Virtual Raster
Files: LSR_2009_ORTHO_v01.vrt (temporary, 23 source tiles)
Size is 10000, 17500
Coordinate System is:
PROJCS["NAD83 / South Carolina (ft)",
    GEOGCS["NAD83",
        DATUM["North_American_Datum_1983",
            SPHEROID["GRS 1980",6378137,298.257222101,
                AUTHORITY["EPSG","7019"]],
            AUTHORITY["EPSG","6269"]],
        PRIMEM["Greenwich",0,
            AUTHORITY["EPSG","8901"]],
        UNIT["degree",0.0174532925199433,
            AUTHORITY["EPSG","9122"]],
        AUTHORITY["EPSG","4269"]],
    PROJECTION["Lambert_Conformal_Conic_2SP"],
    PARAMETER["latitude_of_origin",31.8333333333333],
    PARAMETER["central_meridian",-81],
    PARAMETER["standard_parallel_1",34.8333333333333],
    PARAMETER["standard_parallel_2",32.5],
    PARAMETER["false_easting",2000000],
    PARAMETER["false_northing",0],
    UNIT["foot",0.3048,
        AUTHORITY["EPSG","9002"]],
    AXIS["Easting",EAST],
    AXIS["Northing",NORTH],
    AUTHORITY["EPSG","2273"]]
Data axis to CRS axis mapping: 1,2
Origin = (1507500.000000000000000,1175000.000000000000000)
Pixel Size = (1.000000000000000,-1.000000000000000)
Metadata:
  AREA_OR_POINT=Area
Image Structure Metadata:
  COMPRESSION=YCbCr JPEG
  INTERLEAVE=PIXEL
Corner Coordinates:
Upper Left  ( 1507500.000, 1175000.000) ( 82d38'43.31"W, 35d 3' 6.52"N)
Lower Left  ( 1507500.000, 1157500.000) ( 82d38'39.96"W, 35d 0'13.47"N)
Upper Right ( 1517500.000, 1175000.000) ( 82d36'43.06"W, 35d 3' 8.08"N)
Lower Right ( 1517500.000, 1157500.000) ( 82d36'39.78"W, 35d 0'15.02"N)
Band 1 Block=256x256 Type=Byte, ColorInterp=Red
Band 2 Block=256x256 Type=Byte, ColorInterp=Green
Band 3 Block=256x256 Type=Byte, ColorInterp=Blue
Geographic extent: W -82.64536  E -82.61105  S 35.00374  N 35.05224


… (the rest is in the original file)
```
