GS-14 RECLAMATION COVER ROUTINE: HOW TO RUN IT

Files
  gs14_cover.py        the routine
  gs14_settings.toml   thresholds, seasons, targets and other limits
Keep both in the same folder. Python 3.13 with numpy, scipy, Pillow, shapely
and openpyxl is needed (already on the processing workstations).


1. PUT THE FLIGHT IN ONE FOLDER
  SITE_YYYYMMDD_red.tif
  SITE_YYYYMMDD_nir.tif
  SITE_reclamation_parcels.geojson      (the current layer)


2. RUN IT
Open a command prompt in the folder that holds the routine and type, on one line:

  python gs14_cover.py SVB_20261112 --data D:\flights\SVB --out D:\results --by "R. Silva"

  SVB_20261112   the flight name: site code, underscore, flight date
  --data         folder with the files in step 1
  --out          folder for the results (created if it does not exist)
  --by           name for the "Processed by" line; today's date is added.
                 Without it, that line shows only the flight, season and GS-14
                 revision.

Put quotes around folder names that contain spaces. If "python" is not
recognized, try "py" instead. The other mines work the same way: BSM_..., DPS_...

Other options (python gs14_cover.py --help lists them all):
  --overwrite         replace results already in the output folder. Without it
                      the routine stops rather than write over them.
  --parcels FILE      parcel layer, if it is kept in another folder
  --settings FILE     use a different settings file
  --compare WORKBOOK  check the result against an earlier workbook (step 5)


3. WHAT YOU GET
  SITE_YYYYMMDD_cover.xlsx   sheets "Parcels" and "Bare patches"
  SITE_YYYYMMDD_class.tif    1 Bare, 2 Sparse, 3 Established, 4 Unclassified,
                             0 outside the reportable area (no data)
The screen lists each parcel's cover and status, then "Please check" notes:
RE-FLY parcels, NEW parcels with bare patches, patches whose mean position
falls off the patch, parcels that run off the maps. These notes are not in the
workbook. Read them before passing the patch list to a crew.


4. IF IT SAYS "STOPPED"
Nothing has been written. The message gives the reason.
  "failed the GS-14 section 3.1 check"   A map is missing or unreadable, the two
      maps do not match, or they are not in EPSG:26917. Return the flight to the
      processing queue.
  Anything else   A problem with the flight name, parcel layer, settings file or
      output folder. Correct what the message names and run it again.


5. CHECKING AGAINST AN EARLIER WORKBOOK
Add --compare and the workbook. Send the results to a different folder, because
the file names are the same:

  python gs14_cover.py SVB_20260813 --data D:\flights\SVB --out D:\check --compare D:\flights\SVB\SVB_20260813_cover.xlsx

The routine prints AGREES or DOES NOT AGREE by the GS-14 section 5 limits, and
lists every difference outside them. The results are written either way.


6. CHANGING THRESHOLDS, SEASONS OR TARGETS
Open gs14_settings.toml in Notepad, change the value, save. Each setting has its
GS-14 section beside it. If a value is missing or makes no sense (for example, a
date that falls in no season), the routine stops and says which.
  - Change the "procedure" line when GS-14 gets a new revision; it is printed in
    every workbook.
  - Keep a copy of the old settings file. Use it with --settings to rerun a
    flight under the earlier limits.


7. WHERE THE ROUTINE GOES BEYOND GS-14
  - Parcels that run past the edge of the maps. GS-14 does not cover this. Up to
    1 % of a parcel is left out of the figures, as in the August 2026 workbook
    (R01). Above 1 %, the missing pixels count as Unclassified, so a parcel the
    flight only partly covered comes out as RE-FLY. The limit is [map_edge] in
    the settings file.
  - Maps that pass section 3.1 but do not have 1 m pixels or the 65535 no-data
    value (section 2.1) also stop the run.
