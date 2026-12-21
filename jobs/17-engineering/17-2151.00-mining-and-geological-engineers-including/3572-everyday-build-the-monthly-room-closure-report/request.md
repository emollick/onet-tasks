**Ground control meeting, Thu May 28, 2026**
Present: Heather Castillo, Austin Kealoha, Denise Henry, Hiroshi Rose (by phone from Conneaut)
Notes: H. Castillo

**Closure report**
- Hiroshi builds the monthly report by hand and colors a print for the map. Two days' work each time. Agreed to replace it with a program.
- May round finished yesterday. Nobody has worked it up yet.

**Action item (you): write the program and run May with it. Due Fri June 5.**

- Python script Hiroshi can run from the command line each month. Give it a report date and the last report date, and it turns out the full report in GC-07 section 7.6.
- Inputs as they are now: reading log export, station register, Denise's base map. The log export is cumulative, so next month's file will be this one plus new rows. Don't change the input files.
- Output: an Excel workbook (status table, trend charts, queries) and the station map as DXF, plus a PDF of the map for the wall, 11 x 17.
- Follow the calculations in section 7 exactly. Trigger levels and window lengths go in a settings file, not in the code. We review them in July.
- Check it against April. Hiroshi's April report (4/29, last report 4/1) is right, and the program should give the same numbers and levels.
- The mine PC has Python 3.11 with pandas, numpy, openpyxl, matplotlib and ezdxf. IT won't add anything else.
- Hiroshi isn't a programmer. Include one page on how to run it and what to do when it stops with an error.

**Hand over:** one zip with the script, settings file, how-to page (.docx or .pdf), and the May report (report date 5/27, last report 4/29): workbook, DXF and PDF map. In your cover note, tell Austin and me anything in May we need to act on now.

Files attached:
- closure_readings_log.csv
- GC-REG-02_station_register.xlsx
- GC-07_Section_7_closure_monitoring.pdf
- CM-BASE-01_mine_base_map.dxf
- Closure_Report_2026-04-29.xlsx
