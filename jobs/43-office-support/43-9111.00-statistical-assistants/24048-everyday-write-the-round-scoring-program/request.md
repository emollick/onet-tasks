**From:** Denise Schultz <dschultz@paintriverinterlab.com>
**To:** Miguel Rivera <mrivera@paintriverinterlab.com>
**Cc:** Janet Clark <jclark@paintriverinterlab.com>
**Date:** Tuesday, February 17, 2026, 10:52 AM
**Subject:** scoring program for WF rounds - need it for 26-1

Miguel,

Two minutes before my next call, so quick. Lucas's scoring workbook is finished. The macros won't run on the new Excel and nobody has the password. I don't want it patched, I want a proper program.

Please write it in Python (the office machine has Python 3 with pandas, numpy and openpyxl, nothing else, so stick to those). I give it a round number, it picks up that round's results and homogeneity files plus the scheme table, does everything in SP-07, and writes:

- the results workbook, `<round>_results.xlsx`, same sheets and columns as the 25-4 one we issued
- Janet's mail merge file, `<round>_merge.csv`, laid out per her field list

I'll be running it myself for 26-2 in May and Sanjay may add measurands before then, so nothing tied to this round. If it hits an entry or a unit it can't read, I want it to tell me which one, not drop it quietly. Put how to run it at the top of the file, and comment it so whoever comes after you can follow it against SP-07.

Run 25-4 through it first. That one was checked by hand before it went out, so your numbers should match the issued workbook to the last digit. Then run 26-1, which closed Friday.

Send me the .py file and the workbook and merge file for both rounds. Thursday noon if you can. Letters go out Friday and Janet needs the afternoon.

Everything is attached.

Thanks,
Denise

*Attachments: SP-07_rev4_Statistical_Evaluation.pdf, WF_scheme_table.csv, WF-25-4_results.csv, WF-25-4_homogeneity.csv, WF-25-4_issued_results.xlsx, WF-26-1_results.csv, WF-26-1_homogeneity.csv, merge_fields.txt*
