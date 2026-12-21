**From:** Kathryn Bowman <kbowman@deerfieldridgegenetics.com>
**To:** Oscar Hughes <ohughes@deerfieldridgegenetics.com>
**Cc:** Astrid Grant <agrant@deerfieldridgegenetics.com>
**Date:** Monday, November 16, 2026, 8:52 AM
**Subject:** Script for Astrid's monthly mating review

Morning Oscar!

Hope the weekend was good and you didn't get as much lake snow as we did.

Could you write Astrid a script for the monthly mating review? Linh has been building those lists by hand, one herd at a time, bless her, and with nine herds in the program it's just not sustainable. Astrid wrote up what she needs (carriers, at-risk services, females that still need a sample) in mating_review_notes.docx. Linh's October workbook for H121 is there too so you can see the layout. October is for format only, things have moved since.

Python please, since that's what Dennis has on the reporting box: 3.11 with pandas and openpyxl, nothing else. He'll run it from the command line on the third Monday of each month, so it should take the snapshot path, an as-of date, an output folder, and optionally one or more herd codes for when a rep only wants their own. No herd code means all the enrolled herds. One Excel workbook out per run, three tabs. Oh, and open the snapshot read-only! Other jobs use that file.

What I need back:

- the script (.py), with a usage note at the top so Dennis can run it without asking you
- the November workbook it produces (.xlsx), all enrolled herds, as of today, named mating_review_2026-11-16.xlsx
- in your reply, whatever bull codes it couldn't match, so Linh can get those loaded

Last night's snapshot is lims_snapshot_20261116.db and Dennis's data dictionary is the PDF.

Thursday would be great. The reps want to get out to the herds Monday and Tuesday, before everybody disappears for Thanksgiving.

Thanks so much!
Kathryn

Kathryn Bowman
Data Manager, Deerfield Ridge Genetics Cooperative
Utica, NY
