**From:** Bonnie Harris <bharris@kishwaukeeaircargo.com>
**To:** Keoni Torres <ktorres@kishwaukeeaircargo.com>
**Cc:** Tunde Russell <trussell@kishwaukeeaircargo.com>; Hector Anderson <handerson@kishwaukeeaircargo.com>
**Date:** Monday, July 13, 2026, 7:52 AM
**Subject:** Building 4 tag tracking: build the decoder

Keoni,

Go ahead with the idea you floated in June: treat a container moving through Building 4 the way a speech recognizer treats a word. Hidden zones, noisy readings, a decoder that knows which doors connect to what. The dashboard's strongest-gateway rule has containers hopping between rooms, and the cool-chain desk has stopped believing it.

Hector has pulled everything together. Read his notes first. They cover the data, the current rule, the out-of-cooler clock, the bar we agreed with Tunde and the log layout.

I need three things by Wednesday noon:

1. **The decoder, in Python.** It should run from the command line on any night's file, with the site config, survey and manifest as inputs. Hector's team will run it, so tell them how in the header. Overnight batch is fine. Live can wait.
2. **The visit log for the night of July 8, as CSV,** in Hector's layout. All 17 containers.
3. **A write-up in Word, four pages or so,** for Tunde and Alan Garza. How the method works and what you assumed. How it scores on the 12 runs next to the current rule, run by run: zone accuracy, zone changes against the true count, and out-of-cooler minutes. Whether it clears the bar. Then out-of-cooler minutes for each of the 17 containers on July 8, which ones went over their limit, and what the current rule would have said. Tell them where it still gets things wrong.

Fit on the survey and the site config only. The 12 runs are for scoring, so keep them out of the fitting.

Alan will decide from this whether we change the dashboard, so give him a straight recommendation.

Bonnie
