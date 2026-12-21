**#edms-migration** | Thursday, July 16, 2026

**Jeanette Wood** 8:06 AM
Batch 07 is yours. Six Houston-area sites, DocKeeper into Corvane. I need two files:

1. GPES_B07_LOAD.csv, the Corvane load file
2. GPES_B07_LOG.xlsx, the log workbook, same three tabs and same columns as batch 06

Both in the batch folder by end of day Tuesday, July 21. Sven imports on Thursday the 23rd, so use that as the load date.

**Jeanette Wood** 8:09 AM
In the folder: the DocKeeper index export, the staging manifest, crosswalk v1.6, the migration rules (RIM-MIG-003 rev 2), Corvane's import spec, Legal's hold register as of July 10, and the closed batch 06 log.

**Jeanette Wood** 8:14 AM
Things I will check:
- Every index row lands in exactly one place and the difference is zero at every site. Not close. Zero.
- Every Oyster Creek and Almeda Road item in scope of a hold carries its matter number, including anything you don't load.
- Nothing is guessed. If the crosswalk or the rules don't give you a value, hold the object and say who has to act.
- Shortened titles still make sense to someone at the site. Do not just cut them off at 100 characters.

**Sven Hanson** 8:21 AM
From my side: the import is all or nothing. One bad row and the whole file bounces, and my next window is August 6. Please check the file against the spec before you post it. Watch the leading zeros on the legacy IDs if you open the CSV in Excel.

**Martha Price** 8:30 AM
I'll go through the MISC items and the dates you filled in, so please make sure each one is on the Values changed tab with what you based it on.

**Jeanette Wood** 8:33 AM
Agreed. No cover memo needed. The log is the record.
