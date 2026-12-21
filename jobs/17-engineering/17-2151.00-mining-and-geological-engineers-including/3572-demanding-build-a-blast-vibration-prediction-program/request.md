**From:** Vincent Brooks, VP Engineering
**To:** Brittany Kaplan
**Date:** Tuesday, February 10, 2026, 7:42 AM
**Subject:** Replace VibCalc before Barrett Ridge 26-07

Brittany,

VibCalc is done. Condition 14 of the new Barrett Ridge permit wants every shot designed from our own vibration measurements, and a handbook curve in a spreadsheet does not do that. I need a program that does, and I need it run on the three February shots.

The program:

- Python 3, run from the command line on the blasting office laptop. It has numpy, pandas, scipy, openpyxl, matplotlib and ezdxf. No internet.
- It reads the 2025 blast, hole and seismograph records and works out how this site carries vibration.
- It reads a planned shot file in the format attached and tells the blaster, for each structure on the receptor list and the water main, what to expect, what is allowed, and go or no go.
- Ronald will use it on every shot after these three, so nothing hard-wired to them.

Then tell me, for 26-07, 26-08 and 26-09, whether each one goes as drawn. If one does not, give me the version that does. The holes are already drilled, so work with what is there, stay inside DS-04, and leave out as few holes as you can. Ground vibration only. Air overpressure is a separate job.

Send me:

1. The program, with a short readme (.py and .md or .txt).
2. The results workbook it writes (.xlsx). Include the record list Condition 14 asks for. Linda Clark at the county will want to see it.
3. A loading and timing file for each shot as it should be fired (.csv, DS-04 format).
4. A memo to me, one page (.docx or .pdf), that I can forward to Ronald and to Donald Fernandez at Dehesa. Say what goes, what changes, what it costs in tons, and anything that has to happen before a shot is fired.

I need it by noon Friday. Ronald loads 26-07 on Tuesday.

Vincent
