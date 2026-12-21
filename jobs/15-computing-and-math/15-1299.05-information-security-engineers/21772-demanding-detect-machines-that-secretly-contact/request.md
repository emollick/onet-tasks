**From:** Kelly Le, Director of Information Security <kelly.le@marrowstonepacific.com>
**To:** Security Engineering
**Date:** Monday, March 16, 2026, 3:42 PM
**Subject:** Fwd: Beacon detection

This one's yours. Build it, replay the last two weeks through it, and get it to me by end of day Thursday, March 19.

The requirements document is what Gregory and I agreed. The folder also has the sensor and DHCP logs, the delivery log, Pedro's network notes, the asset inventory, the service register and change log, and the current allowlist. Pedro's old script is in there too. Use it or bin it. Read Ruth's email before you write a single alert, because her desk has to work them.

Send me one zip, beaconwatch.zip, with:

1. The tool, in Python, with its settings file, tests and a short README that gives the exact command for a morning run and for the replay.
2. alerts.csv, held_back.csv and coverage.csv from the replay.
3. A Word note, two pages at most, to me with Ruth copied. Tell us what it raised and how sure you are of each one, where the tool falls short of the requirements and why, what it can't see, and which allowlist lines you'd change and to what.

I'm in Dutch Harbor with Angela until Thursday and mostly off the grid. Make the calls yourself and say in the note what you assumed.

Kelly

---------- Forwarded message ----------
**From:** Gregory Bell, Chief Information Officer <gregory.bell@marrowstonepacific.com>
**To:** Kelly Le
**Date:** Monday, March 16, 2026, 11:08 AM
**Subject:** Beacon detection

Kelly,

The insurer's renewal call is on the 24th. They'll ask how we'd know if something had been sitting on our network quietly for weeks, the way it did at that processor in Bellingham. We've put sensors at five sites and so far all we have to show is a script Ruth's team asked us to turn off.

I want something running on the collector before that call, and I want to know what it would have told us this month. Keep it quiet enough that Ruth's people still read it.

Gregory
