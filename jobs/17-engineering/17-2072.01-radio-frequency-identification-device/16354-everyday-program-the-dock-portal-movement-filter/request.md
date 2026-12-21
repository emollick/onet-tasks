**From:** Nicole Richards <nrichards@corwithstage.com>
**To:** Dakota Kennedy <dkennedy@corwithstage.com>
**Cc:** Lars Jordan <ljordan@corwithstage.com>
**Date:** Thursday, May 14, 2026, 8:52 AM
**Subject:** Dock portal program, due Monday noon

Dakota,

The toggle rule in the dock middleware has to go. On Tuesday it posted 1,195 movements to the rental system. Raymond's truck sheet for the same day shows 468 pieces. Michelle's inventory is useless until this is fixed.

Write the replacement: a Python program, dock_events.py, that takes a day's raw reader log and produces the movements file and the exceptions file. Rules, file layouts and command line are in the rules document, rev C. Follow it to the letter. The import will not accept a renamed or extra column.

Set your thresholds from Brittany's walk test of May 6, not from habit. The program has to reproduce her sheet exactly, every crossing and nothing more, before you run it on Tuesday's log.

By noon Monday I want:

1. dock_events.py
2. movements_2026-05-12.csv and exceptions_2026-05-12.csv, as your program wrote them
3. A reply to me, one page at most, as a Word document. Give the thresholds you settled on and why. Then set your count against Raymond's sheet truck by truck, and account for every piece where the two differ. "Close" is not an explanation.

Comment the code so that someone other than you can maintain it.

Attached:
- dock_portal_movement_rules_revC.docx
- portal_config.json
- asset_master.csv (rental system export)
- walktest_reads_2026-05-06.csv and walktest_sheet_2026-05-06.xlsx
- dock_reads_2026-05-12.csv
- truck_sheet_2026-05-12.xlsx

Nicole

Nicole Richards
Director, Warehouse Systems
Corwith Stage Lighting, Inc., New York, NY
