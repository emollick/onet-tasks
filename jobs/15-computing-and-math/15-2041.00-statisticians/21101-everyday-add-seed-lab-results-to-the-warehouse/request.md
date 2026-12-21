**#biometrics-data** · Monday, November 9, 2026

**Raul Stewart** 8:14 AM
Malia, next up for the warehouse is the seed lab. I want the germ, vigor and purity results from the LIMS stored in obs_wh, so the storage-life models run off the warehouse and not off Keith's exports. Please design the tables, load the history, and tie it to the lot and variety dimensions we already have.

**Keith Ivanova** 8:21 AM
Friday's extract is in the folder: samples, tests, reps and purity, July 2023 to now. Layouts, code lists and control totals are in lims_layout_codes.xlsx. Skip the pending tests until they're read. Load the voids, but mark them void so nobody uses them.

**Raul Stewart** 8:26 AM
Keep the individual reps, I need the variation between them. Date each result by its read date. I also want a view with one row per count test: percentages from the summed counts, and the spread between the high and low rep in percent normal.

**Shirley Hudson** 8:33 AM
Could I get each lot's latest germ next to what we have on hand?

**Raul Stewart** 8:37 AM
Yes, make that a second view. One row for every lot on hand at the latest month-end, with total pounds and its most recent reportable standard germ. Leave the germ blank if there isn't one.

Follow Julia's standards (wh_standards.docx). Keith sends the same four files every month, so the script has to run again in December with only the file names changed.

By Friday the 13th I need:
- obs_wh.db with the new tables and views, loaded
- the build and load script (.py or .sql), which I'll run against the current obs_wh.db
- wh_data_dictionary.xlsx with the new tables, views and columns added
