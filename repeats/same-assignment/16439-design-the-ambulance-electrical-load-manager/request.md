**From:** Cheyenne Sorensen, Manager, Electrical & Controls <csorensen@brightmoorrescue.com>
**To:** Minh Gordon <mgordon@brightmoorrescue.com>
**Cc:** Terry Garrett, Christian Johnston
**Date:** Tuesday, July 14, 2026, 11:52 AM
**Subject:** S153 load manager, need the new logic by Thursday

Minh,

Between meetings so this is quick. I need you to design the load manager for the S153 ambulance. The old S149 logic can't carry over. Read Otis's note from Wexmere and you'll see why. It drops the inverter, brings it back five seconds later, and does that all night.

Requirements are in FR-214 Rev C, amps and shed order are in your load list, and alternator and battery numbers are in Janet's TR-0418. Terry has frozen the header, so work to that. How you decide when to shed and when to bring things back is your call, as long as it meets FR-214.

Christian's bench program is in the folder with the June 30 ride-along call. Run yours through it, with the two sensor dropouts as well. The old v2 file builds on it too, so you can compare.

What I need from you by end of day Thursday:

1. **load_mgr.c** and **load_mgr_cal.h**, finished and building clean. Terry flashes 0001 with them Monday.
2. **A design sheet, PDF**, four pages or so, for Opal's design review Friday. State diagram, the amp balance behind the fast idle set point, every calibration value with why it's that number, and the bench results, new against v2, with a plot of the call. If anything in FR-214 isn't shown by the bench run, say how you covered it.

Opal will go straight to the fast idle number and to what the crew loses on a hot night with everything on, so put those up front.

I'm at the chassis supplier all day tomorrow and mostly off email.

Thanks,
Cheyenne
