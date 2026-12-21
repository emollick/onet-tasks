**From:** Mary Hunt <mary.hunt@tellridgemeasurement.com>
**To:** Keoni Nichols <keoni.nichols@tellridgemeasurement.com>
**Date:** Mon, 9 Nov 2026 07:48
**Subject:** UFX4 front end: simulation and build values, Friday noon

Keoni,

The prototype's zero drifted in the cold soak and Floyd has put it down to convection in the spool (FL-26-118). Our DR2 simulation said zero dT error at every temperature. I have a lab report and a simulation that disagree, and a board order that goes out Monday the 16th.

Build a simulation of the front end with the real transducers in it, from John's sweeps. Both directions, all four paths, -40 to +60. Use any solver you like. From it I need:

1. Does it reproduce Floyd's two soak runs, do you agree with him on the cause, and why did DR2 show nothing?
2. Values for R14, C21, R17 and C22. One set for every channel on every board, picked from the options sheet. Nothing else on the board moves.
3. Which of John's units go where on serial 0001, upstream and downstream on each path. His pairing is in his report. Use it or change it.
4. How that build stands against SPEC-310, clauses 5.2 to 5.5, with numbers, and the zero offset we should expect on each path at dry cal.

Send me:

- A SPICE deck (.cir) of the build you are releasing, all four paths both ways, that Mei can run as it stands in LTspice or ngspice. A few files is fine if one is awkward.
- A workbook (.xlsx) with the fitted transducer models, the soak comparison, the options you tried and the compliance results.
- A memo (.docx), two pages at most, addressed to me. I will forward it to Michelle, who signs the order, so put the decision first and tell her what she is signing for.

Friday noon. I'm in Midland all week and won't be picking up. Everything you need is in the folder.

Mary
