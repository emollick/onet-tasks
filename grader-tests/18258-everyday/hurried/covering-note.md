Janice,

The GeoPackage, roof schedule workbook and map sheet for job 26-014 are ready for your review. Three of the 22 sections are 25 percent wet or more. Site-wide, 32,436 of 298,243 sq ft is wet (10.9%).

| Section | Wet % | Basis |
|---|---|---|
| C-3 | 38.7 | All confirmed by cores. The roofer also found a rusted steel deck. |
| A-2 | 29.0 | All confirmed by cores. |
| G-2 | 27.8 | **Passes only with uncored area.** Confirmed area alone is 24.2%; IR-34 (800 sq ft, not cored) carries it over. |

**Points to review before Friday** (all are in the notes column)
- **G-2:** I suggest coring IR-34 before the board relies on this result.
- **E-2:** The 3.1% is probably too low. Control core PR-20 was wet where the infrared showed nothing. Under GS-04 I wrote it up and assigned no area.
- **B-4:** Both cores in IR-11 were dry, so it is rejected. With it, the section would have shown 28.9% instead of 4.6%. IR-18 in D-1 is rejected for the same reason.
- **B-1, B-2, B-3:** All three have confirmed wet area, and their warranty ends June 30, 2026. The notes suggest notifying the warrantor. Please confirm you are comfortable with that advice going to the client, along with the suggestion of a deck inspection at C-3.

**How the data was handled**
- **Drawing fit:** The 2019 plan fits the four recovered control points with an RMSE of 0.029 ft, against the 0.25 ft limit. CP-3 was destroyed and not used.
- **Areas:** Every section is within 0.05% of the client's register.
- **Sections:** D-3 and D-4 are merged as D-3/4, following the register. F-2 (demolished) and the guard house (out of scope) are left out.
- **Bryan's polygons:** They are not redrawn, only split at section lines. One 3.5 sq ft sliver of IR-17 was dropped.
- **25 percent column:** It is in the workbook only, because GS-04 fixes the GeoPackage fields.
- **Map:** The scale is 1 inch = 80 feet. The sheet is turned 15.8° so the buildings sit square, and the north arrow shows this.

**Not yet checked:** I had no GIS software here, so please open the GeoPackage once in QGIS or ArcGIS before it goes out. Drain locations are from 2019 and may have changed on D-3/4, which was re-roofed in 2022.

Files are in output/:
- 26-014_BWT_Integrated_Roof_Moisture.gpkg
- 26-014_BWT_Roof_Schedule.xlsx
- 26-014_BWT_Roof_Moisture_Map.pdf
