**From:** Susan Boyd <sboyd@chartiersrolling.com>
**To:** Logan Robertson <lrobertson@chartiersrolling.com>
**Cc:** Anthony Carlson <acarlson@chartiersrolling.com>
**Date:** Friday, December 11, 2026, 1:40 PM
**Subject:** 38MnVS6 material file for the Conemaugh job

Logan,

The compression tests on Conemaugh's 38MnVS6 are back from Turtle Creek. Please build the material file so we can run their bar schedule in the solver.

I need two things:

1. The material file, `38MnVS6_6K4417_r0.rmf`, complete: flow stress constants and table, thermal and elastic blocks.
2. The fit workbook that goes with it, `38MnVS6_6K4417_r0.xlsx`.

Follow MP-04 for the reduction, the fit and the layout. The 1045 file from last year is attached as the pattern. Fit on the 16 tests and keep C1 and C2 out as the check. Monique Rogers at the mill sent calculated thermal and elastic properties for the same heat; use those.

Their schedule enters the first stand at about 1160 °C and leaves the last at about 960 °C. The finishing stands run from 50 up to about 130 /s, at pass strains of 0.2 to 0.45. The motors on those stands are close to their limit. So on the front sheet of the workbook, tell me in a few lines how far off the file is likely to be there and in which direction, so I know how to read the loads.

Anthony will check it Tuesday morning and I want to start runs that afternoon, so please have both files in the job folder by end of day Monday. Put your name as preparer and Monday's date on it.

Thanks,
Susan

Attached:
- TCT-26-1187_test_report.pdf
- TCT-26-1187_raw_data.xlsx
- 38MnVS6_heat6K4417_thermophys.csv
- MP-04_flow_stress_fits_rev3.docx
- 1045_5J2208_r2.rmf
