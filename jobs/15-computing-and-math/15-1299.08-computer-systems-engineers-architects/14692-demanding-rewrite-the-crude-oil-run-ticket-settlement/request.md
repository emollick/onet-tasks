**From:** Terrence Rice <trice@ninnescahcrude.com>
**To:** Peter Hayes <phayes@ninnescahcrude.com>
**Date:** Tuesday, February 10, 2026, 1:52 PM
**Subject:** RUNCALC

Peter,

Between budget meetings so this is quick. The old XP box that runs RUNCALC died Friday. Stephen got the data directory off the drive but the program won't run on anything we own now. It ran December before it quit. January never got run, and Christine's owner checks go out on the 20th.

I need you to rewrite it. Python, one file, standard library only. The new server has 3.12 on it and nothing else. Stephen's night guy has to be able to run it from a command prompt by giving it the month and the data folder, like this:

    python runcalc.py 0126 D:\RUNCALC\DATA

Same two output files in the same layout, because AP imports them. The first line can say whatever you want, they skip it.

Marvin's source is in the folder (two .BAS files) along with his user's guide, the postings, tanks, leases and owners, both months of tickets, and a note from Duane about the tablets.

Do December first. REG1225 and OWN1225 are what the old box printed and what we paid on, so yours has to match to the penny. Then run January on the files as they sit. I want January to come out exactly what the old box would have given us, also to the penny. Christine does not want the method changing in the middle of this and neither do I. If there's something you would do differently, don't change it on me. Put it in the memo with the ticket numbers and the dollars and what you think we should do about it.

The memo goes to Christine and me. Word, two pages max. She's an accountant, not a programmer, and she'll decide from it what goes out on the 20th.

Send me:

- runcalc.py
- REG0126.OUT and OWN0126.OUT
- the memo (.docx)

Thursday noon. I'm in budget the rest of the week so don't wait on me. If something needs a call, make it and tell me what you did.

Terrence
