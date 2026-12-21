Marilyn,

The photo index database and its data dictionary are ready, built to Duane's sheet. The database holds all 8 rolls and cameras, 113 frames, 112 scans and the 7 sites.

Fatima can work from three ready-made views:
- **`frames_by_site`:** every frame that touches each site, oldest first, with the scan file to open.
- **`best_frame`:** the best single frame per site per roll, 56 rows.
- **`stereo_by_site`:** the stereo pairs per site per roll, 56 rows.

**Please have Duane open it in ArcGIS Pro this week.** I don't have Pro here. The file passed a GeoPackage standards check and opens cleanly in GDAL, the library QGIS uses. I also recalculated every calculated field a second way, and the results matched. If a view misbehaves in Pro, tell me and I'll fix it.

**What Fatima should know**
- **WC-07, 1974:** no usable frame holds the whole site, so the best frame is empty and there is no stereo. Frame 0003 shows 75% of the site.
- **WC-06, 1966:** Duane's rule gives zero stereo pairs because only one usable frame holds the whole site. Frames 0139, 0140 and 0141 together still cover all of it in stereo.
- **WC-06, 1980:** the only stereo pair (219-220) holds the site by about 60 ft. The photo centers are only good to about 100 ft, so check that pair on the scans. The dictionary lists the other close calls.
- **Best frames with flaws:** five of them have scratches, smoke or haze. The rule goes by distance to the site, not image quality. The film log remarks are in the view, so she can see where the problem falls.

**What Duane should know**
- **Stored values:** the calculated fields do not update if someone edits a frame, scan or site.
- **Site polygons:** your GeoJSON doesn't name a datum, so I took it as NAD83. If it is WGS84, the sites shift by a few feet.
- **1959 roll:** its camera has no calibration sheet, so scale and footprints use the nominal 8.25 in lens.

Ten frames are marked not usable: five have cloud, two are torn or missing, and three are good but were not in the scan order. Scanning those three would add only one stereo pair (WC-07, 1987) and change no best frame.

This goes on PO 26-0417-03.

Files are in output/:
- FL-26-0417_photo_index.gpkg
- FL-26-0417_data_dictionary.docx
