Delia,

TP-MRV-03 Rev D and its read file are ready for you to review. Rev D covers all 18 requirements in FS-214 v2.0, including the five CRs, and all eight of Joshua's comments are in.

The file has 55 records and covers every case in one run. The expected totals are 26 accepted, 2 estimated, 15 held and 12 rejected. I worked the expected results from FS-214 and Jerry's workbook and recalculated them separately, but nothing has been run in QA2.

**Before January 5**
- **Book QA2 for Linda.** The restore resets every meter on the test bed, including the four reserved for TP-BIL-02. It also clears the worklist and empties the input folder. Whoever is running billing needs to be clear of it each time Linda restores.
- **Confirm the install and her access.** Build 3 and Linda's QA-MTR role are both due by January 4, the day before she starts. The entry criteria and early steps check for both. Jerry's extension is in the procedure only for a failed restore or an incomplete install.

**Changes to know when you sign**
- **TC-15 is retired.** It tested the 90% rollover rule, which CR-1204 removes. TC-36 to TC-40 now cover rollover.
- **Three cases have a new expected code.** TC-12 is now H30, correcting the Rev C misprint. TC-17 is now A00 (CR-1210), and TC-18 is now H50 (CR-1199).
- **TC-21 to TC-59 are new.** They cover the changed limits and the rules Rev C missed or only partly tested.
- **The duplicate pair, TC-08 and TC-09, now has read dates a day apart.** With the same date, FS-214's processing order could give R03 instead of R02 on the second record.
- **The case table follows the report's order, not case number order.** Linda can go straight down both together. Appendix A lists the cases by number.

**One gap:** no test bed meter can show a rollover being accepted under the new 20 CCF cap. Section 2 says so. Closing it would need Jerry to add a low-usage meter close to rolling over.

**For you to fill in:** I left the signatures and the "By" box for Rev D blank. I dated the revision December 11, so change that if you issue it on another day.

Files are in output/:
- TP-MRV-03_Rev_D.docx
- TP-MRV-03D_reads.csv
