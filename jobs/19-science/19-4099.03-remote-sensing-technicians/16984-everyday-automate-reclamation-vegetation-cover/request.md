**From:** Cheryl Cook, Manager, Geospatial Services <c.cook@echeconneeminerals.com>
**To:** Tunde Bell <t.bell@echeconneeminerals.com>
**Cc:** Amy James; Reggie Silva
**Date:** Monday, November 16, 2026
**Subject:** Automated routine for reclamation cover processing (GS-14)

Mr. Bell,

Mr. Silva currently works through GS-14 by hand in QGIS for every reclamation flight, and it takes him more than a day each month. Please write a Python routine that carries out the whole procedure, from the two reflectance maps and the parcel layer through to the finished workbook and class raster.

The routine will be used for all three mines, and Ms. James and Mr. Silva will run it themselves from the command line. Thresholds, seasons, cover targets and the other GS-14 limits should sit in a settings file, so that Ms. James can revise them without editing the code. If a flight fails the check in section 3.1, the routine should stop and state the reason plainly.

Our processing workstations have Python 3.13 with numpy, scipy, pandas, Pillow, shapely and openpyxl. They do not have GDAL or rasterio, and IT will not add packages this quarter, so please keep to that list.

I have attached the August and November flights for Savage Branch, the parcel layer, GS-14, and the August workbook Mr. Silva prepared by hand. Please confirm that the routine reproduces his August figures before you run November.

Please send me the following by Friday, November 20:

1. The routine (.py) and its settings file.
2. A short text file of instructions for running it.
3. The August and November workbooks (.xlsx) and class rasters (.tif) it produces.

Mr. Mensah will take the November workbook into the reclamation meeting on Monday the 23rd and will send the reseeding crew out from the patch list, so it should be ready to use as it stands.

Thank you for your attention to this.

Cheryl Cook
Manager, Geospatial Services
Echeconnee Minerals Company, Macon, Georgia
