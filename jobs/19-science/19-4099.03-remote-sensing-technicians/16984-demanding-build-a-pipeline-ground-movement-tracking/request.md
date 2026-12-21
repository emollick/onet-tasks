**#cordero-main** · Punta Serena Water Company, Los Angeles · Tuesday 10 November 2026

**Evelyn Tanaka** 8:12 AM
Good morning! Matthew says you're the right person for this, and I've been hoping he'd say that 🙂

**Evelyn Tanaka** 8:14 AM
We have four drone flights now over the 12-inch main where it crosses the Cordero Canyon slide. I need to know how far the ground has carried each station, and which pieces of pipe are being stretched or squeezed enough to worry about. Nothing off the shelf does this for a pipeline, so I'd love our own routine for it.

**Matthew Wilson** 8:21 AM
Pedro wrote a small script in September for the first pair (offset_v0.py). Borrow from it or start over, whichever you like. Please make it one Python routine that takes all the flights, the stationing and the reference areas, and writes both tables from a single command. The next flight is 3 December and Patrick will be the one running it, so adding a flight shouldn't mean opening the code. Numpy, scipy, OpenCV, Pillow and openpyxl are all on his machine.

**Evelyn Tanaka** 8:26 AM
The table layouts, pipe limits and status rules are in PI-TN-031. Please follow it closely, since the dashboard is picky about column names.

**Evelyn Tanaka** 8:31 AM
What I'd love to have by Thursday noon:
• the routine (.py, plus a settings file if it needs one)
• station_movement.csv and segment_status.csv, run on all four flights
• a note to me, one page at most, in Word. Where do I send crews and how soon, what is the ground doing along the line, and how far can I lean on these numbers?

**Evelyn Tanaka** 8:33 AM
I have a call with Christine Allen in Operations at 2 on Thursday, and she'll decide on shutdowns from your note. She's lovely, but she has never seen a correlation peak in her life, so plain words please.

**Matthew Wilson** 8:36 AM
Everything is in the folder: the four orthos, flight log, stationing, reference areas, the survey crew's GNSS on the monuments through yesterday, and the Cordero work orders. I'm on leave until Friday, so use your judgment and say what you decided.

**Evelyn Tanaka** 8:37 AM
Thank you so much. This one has been keeping me up at night.
