Good morning Bernice,

The Fuller package is ready: the four map sheets, the tables workbook and the soils layer. There's one question for Hector below, ideally before Friday.

| | Surveyed acres | Cropland acres | of which CRP | Non-cropland acres | Avg. NCCPI |
|---|---|---|---|---|---|
| Tract 1 | 160.30 | 149.4 | 10.8 | 10.9 | 71.8 |
| Tract 2 | 80.18 | 73.4 | 6.5 | 6.8 | 71.2 |
| Tract 3 | 74.07 | 61.6 | 0.0 | 12.5 | 68.2 |
| **Whole farm** | **314.55** | **284.4** | **17.2** | **30.1** | **70.9** |

**For Hector**
- **Should the field-line wording cover Tract 1 too?** The listing sheet says Field 3 crosses the line between Tracts 2 and 3. The FSA lines also put about 12.6 acres of it in Tract 1, with 64.3 in Tract 2 and 11.4 in Tract 3. About 2.7 acres of Field 2 falls in Tract 2. Buyers of Tracts 1 and 2 will have a field line to set as well, so page 2 may need a change. The maps already show this correctly.
- **Our cropland is lower than FSA's.** FSA lists 286.12 acres and we show 284.4. About 1.2 acres of the difference is the strip of Field 4 inside the farmstead survey line. The rest is FSA edges just outside the tract lines and the State Plane measurement.

**For Crystal**
- Place the sheets at 100%, or the written scales won't hold. They are 1 inch = 600 feet on the tract map and 1 inch = 500 feet on the soils maps.
- The PDF is in RGB color, so check whether the printer wants CMYK.
- The workbook cells hold unrounded figures formatted to show as printed. Some columns miss their totals by 0.1 or 0.2, which the standard says to leave.

**For you**
- Soil 7867 covers only 0.02 acre of Tract 2, so it is left off that table and the map labels. It is still in the total, the average and the GIS layer.
- A few soil slivers were too small for a symbol and are identified by color only.
- I turned the maps so true north is straight up.
- I checked the GeoPackage's structure, shapes and acres, but I haven't opened it in GIS software.

Files are in output/:
- Fuller_26-041_maps.pdf
- Fuller_26-041_tables.xlsx
- Fuller_26-041_soils.gpkg
