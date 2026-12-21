MILEPOST LOCATOR: REBUILDING IT (for GIS)

Dispatchers do not need this folder. They need only milepost_locator.html.

When a source changes
1. Put the new file in the inputs folder under its existing name. If the Track Chart Supplement changes,
   edit mile_lengths.csv here. If the timetable stations change, edit stations.csv here.
   Remarks like the 156 sign and posts that are down come from the sign survey, not from typing.
2. python build_locator.py INPUT_FOLDER milepost_locator.html "2, MONTH YEAR"
   The last part is the version shown at the bottom of the screen. Change it every time.
   It stops with CHECK FAILED if the mile lengths do not match the centerline, a crossing number is bad,
   a crossing is off the track or in the wrong county, or a county has no 911 center.
3. python run_tests.py INPUT_FOLDER milepost_locator.html OUTPUT_FOLDER BROWSER_PATH
   Types every test call and hi-rail stop into the page in a real browser and writes both CSV files.
   Compare test_results.csv with the last one. Only rows touched by the change should differ.
4. Replace the file on the shared drive and on every tablet.

Needs: Python 3 with pyproj and openpyxl. Step 3 also needs Node 22 or later, and Edge or Chrome.

Rules set in locator_template.html: both counties are given within 300 feet of a county line
(NEAR_LINE_FT); the line is mentioned within a quarter mile (MENTION_LINE_FT).

run_tests.py labels the nine April 21 stops and the 156 sign stop by name. Change those lines for new checks.
