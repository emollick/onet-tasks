**#gas-supply-models** · Tuesday, May 12, 2026

**Debra Chapman** 8:37 AM
Season's closed and April is posted. Time to retest the day-ahead sendout model. v2 ran short all winter and I want a replacement ready to load.

**Hassan Russell** 8:41 AM
Jan 19 it said 15,720 and we burned 20,754. My guys were hand-adding every cold morning, and by February on the mild ones too.

**Debra Chapman** 8:44 AM
Here's what I need:
1. Score v2 on each of the last three winters, same rules, so we can see when it went off. Is it just stale, or is the form wrong? I need to know before I sign.
2. Build v3, test it under section 4 of the model record, then refit for release.

**Debra Chapman** 8:46 AM
Hand over:
• `sendout_model.py` and `model_params.json`, v3, ready to drop in
• the v3 model record in Word, same form as Cheyenne's v2 record. Put the v2 scores and your reason for the change in there too. Leave the sign-off dates blank for Hassan and me
• Attachment A in Excel, v3 daily results for the test winter

**Hassan Russell** 8:49 AM
Please don't touch the command line or the columns. The nightly job is picky. Last night's input file is in the folder, so run v3 on it before you send it over. It has to run clean through next March.

**Debra Chapman** 8:51 AM
Meter counts and Hassan's ops log are in there as well. If v3 misses one of the new limits, write it up as an exception and tell us why.

Noon Friday please. I'm signing that afternoon.

*Files: sendout_daily.csv, weather_daily.csv, firm_meters.xlsx, ops_log.xlsx, model_record_v2.docx, sendout_model.py, model_params.json, nightly_input.csv*
