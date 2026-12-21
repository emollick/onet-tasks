**From:** Cheyenne Dubois <cdubois@shuttlemeadowcontrols.com>
**To:** Ravi Brooks <rbrooks@parkriverdevsec.com>
**Cc:** Rosa Medina <rmedina@parkriverdevsec.com>; Tuan Tran; Michael Bergstrom
**Date:** Tuesday, January 13, 2026, 9:12 AM
**Subject:** Door node fixes, design work following PR-25-118

Ravi,

Your November report has four findings on our door nodes. I need the design that closes them on the nodes already on customers' walls, as well as on new ones. Rosa has the signed quote.

Please send two things by Friday, January 23.

1. A design document in Word. Tuan will write the code from it, so where there is a choice, make it. He needs to know what each board revision runs, where it sits in memory, how keys are made, stored and changed, the frame layouts, what the door does when something fails, how a node gets from today's firmware to the new one, and what we test before release. Put a one-page summary at the front for me: what gets fixed, what doesn't, and what I have to decide.

2. An Excel workbook with one row per active bus. I need the speed it should run at, worst-case badge time and lockdown time under your design, which boards get replaced (by serial number), and whether somebody has to be on site for the change and why. Leave the formulas in so Michael can change a number.

What you have to work within:

- The Capitol Ridge specification is the target for every panel we have in service.
- There are 60 DN-3 boards on the shelf and no more until June.
- No new cable.
- Michael wants to do as much as he can overnight from his desk.
- The panel is not a constraint. Assume it can do whatever the bus side needs.

Tuan's current thinking is in the email thread. Use what is good in it and tell him plainly where you would do something else. If we can't meet something everywhere, say where and what you would do about it.

Attached: your report, the bus protocol, hardware notes, loader source, Tuan's size and crypto spreadsheet, the bench capture, Michael's node and bus lists, the Capitol Ridge section, and our thread.

Thanks,
Cheyenne

Cheyenne Dubois
VP Engineering, Shuttle Meadow Controls, Inc., New Britain, CT
