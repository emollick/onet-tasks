GS-14 COVER ROUTINE: HOW TO RUN IT

Keep gs14_cover.py and gs14_settings.toml in the same folder.

1. Put the flight's files in one folder, named as in GS-14 section 2:
     SVB_20261112_red.tif, SVB_20261112_nir.tif, SVB_reclamation_parcels.geojson

2. Open a command prompt in the routine's folder and run (one line):
     python gs14_cover.py SVB_20261112 --in "D:\flights\SVB" --out "D:\results" --by "R. Silva"
   Use BSM_... or DPS_... for the other mines.

3. The --out folder receives SVB_20261112_cover.xlsx and SVB_20261112_class.tif.
   The screen shows each parcel's status and any WARNING lines. Read them.

OPTIONS
  --by "NAME"         prints the name and today's date on the workbook
  --parcels FILE      parcel layer kept somewhere else
  --settings FILE     a different settings file
  --overwrite         replace existing results (otherwise the routine stops)
  --compare WORKBOOK  check against another workbook, using GS-14 section 5

IF IT STOPS
  "STOPPED" is followed by the reason, and no products are written.
  "FAILS the section 3.1 check": return the flight to the processing queue.

CHANGING LIMITS
  Edit gs14_settings.toml in Notepad. Each line is explained there.
  After a GS-14 revision, also change the "procedure" line, which is printed
  on the workbooks.

HOW IT TREATS CASES GS-14 DOES NOT COVER
  - Parts of a parcel the flight did not reach count as no data
    (Unclassified), with a warning.
  - Patches of equal area are numbered from north to south.
  - If parcels overlap, shared pixels count in each parcel but once in SITE.
