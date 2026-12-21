**From:** Amy Ward <award@splitrocklevel.com>
**To:** Luz Guzman <lguzman@splitrocklevel.com>
**Date:** Wed, 18 Nov 2026, 8:42 AM
**Subject:** Fwd: Equations for LT-40 roof temperature correction

Good morning Luz,

This one has your name on it. Hassan's column tests came out beautifully, and what we have now is a very good set of observations in words and tables. Could you turn them into a technical note that puts what he saw, and what we conclude from it, into equations? Carlos's message below says what he needs from it.

Please use the attached template and send me one Word file. The next number is TN-26-14, job RD-2631. Distribution is Carlos, Hassan and Heather Long. Hassan's fits are sound, so no need to redo them. Just show that your equations agree with them.

Wednesday the 25th would be lovely, so we can all enjoy Thanksgiving. Thank you, as always!

Amy

Attached: RD-2631 notebook (PDF), reduced results (Excel), EM-40 section 4 (PDF), TN template (Word)

---------- Forwarded message ----------
**From:** Carlos King <cking@splitrocklevel.com>
**To:** Amy Ward <award@splitrocklevel.com>
**Date:** Tue, 17 Nov 2026, 4:15 PM
**Subject:** Equations for LT-40 roof temperature correction

Hi Amy,

I'm starting on firmware 3.3 and would like to build in what Hassan learned. From R&D I need:

- The distance equation to use for each hardware option (none, -R, -P, -RP), in a form I can code directly, with no iteration or lookup tables
- What to do when the roof is warmer than the liquid and when it is colder
- The error that remains with each option, the range it holds over, and the uncertainty at about 4 m
- Distances worked through for runs B-05, C-04 and E-02 with every option, to 0.1 mm, so I can test my code

Heather would also love a simple rule for the application guide: how far off a stock LT-40 reads for a given distance and roof-to-liquid difference.

Many thanks to you both,
Carlos
