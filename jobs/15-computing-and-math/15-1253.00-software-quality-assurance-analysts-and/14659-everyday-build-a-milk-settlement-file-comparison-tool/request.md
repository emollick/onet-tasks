**From:** Janet Campbell, Producer Payroll Manager, Coteau Ridge Dairy Cooperative, Watertown
**To:** Tuan Clark, QA, Split Rock Dairy Systems, Sioux Falls
**Cc:** Dylan Yazzie (Split Rock); Logan Powell, Reggie Garza (Coteau Ridge)
**Date:** Thursday, December 10, 2026, 8:12 AM
**Subject:** Compare tool for the parallel runs

Tuan,

Dylan says you are building our compare tool. We run November final settlement on both PatronPay and DairyLedger on Thursday the 17th. I need the tool by noon Wednesday the 16th.

What it does: takes a PatronPay extract and the DairyLedger export for the same run, compares them producer by producer, and lists every difference we haven't already agreed to live with. The rules we settled on December 4 are in the workbook. Build to those.

Reggie's conditions:
- Python script, run from the command line on Windows. Our PCs have Python 3.12 and nothing else. No add-on packages, no internet.
- It will also run overnight from Task Scheduler, so the exit codes matter.
- Tolerances, deduction codes, crosswalk and the accepted list will change during the parallel. Keep them in settings files Logan can edit in Excel or Notepad. He does not touch code.

Two sets of files are attached to build against. Logan checked the November advance by hand and found nothing beyond the accepted list. We gave up partway through October final. There are real differences in it and I want to see all of them.

Send me one zip with:
1. The script and its settings files, loaded with what is in the workbook now
2. The report and summary from running both sets
3. The automated checks you used to prove it works, so Reggie can rerun them after a change
4. A how-to for Logan, one or two pages, Word or PDF: how to run it, how to read the report, how to change the settings

You don't need to chase down why DairyLedger is off in October. I'll send your report to Dylan's developers.

Janet

Attached:
- Parallel_Compare_Rules.xlsx
- PatronPay_Extract_Layout_r7.pdf
- DairyLedger_Settlement_Export_3.1.docx
- PATRONPAY_20261031_F.DAT and settlement_export_2026-10-31_F.json
- PATRONPAY_20261115_A.DAT and settlement_export_2026-11-15_A.json
