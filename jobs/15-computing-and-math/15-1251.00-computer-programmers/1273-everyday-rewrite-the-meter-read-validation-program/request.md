**#mtc-apps**, Thursday, March 12, 2026

**Gabriel Jensen** 9:14 AM
morning! ok so mtrval.pl, the nightly meter read validation. It's finally your turn with it, sorry 😅

**Gabriel Jensen** 9:15 AM
I need it rewritten in Python as mtrval.py, with the rev 4 logic. The flow chart is redone (mtrval_flow_rev4.pdf, 4 sheets) and the numbered triangles are what's new. Anything the chart doesn't cover, do what the Perl does.

**Gabriel Jensen** 9:17 AM
same command line, same file names, same layouts and return codes, because the scheduler and the CIS loader aren't changing. New server has Python 3.9 and nothing extra installed, so standard library only please

**Gabriel Jensen** 9:18 AM
and please don't just translate it line by line, all the gotos and globals... Jacob and Dylan have to live with this one after us

**Tiffany Tanaka** 9:24 AM
hi! billing exceptions here 👋 could I also get a list of what comes out different? Tuesday's cycle 07 is the one I know best. My team worked those holds by hand, and it's the night that 99,991 kWh bill went through on a brand new account 😬

**Gabriel Jensen** 9:26 AM
oh yes good idea. So run the new one on 3/10. Inputs are in the folder, plus what the Perl really put out that night (the two old_ files)

**Tiffany Tanaka** 9:29 AM
csv is great. One row per meter where the disposition, reason or usage changed, old and new next to each other, and which triangle number did it. I don't need the ones where only the expected usage moved, that'll be nearly everybody

**Gabriel Jensen** 9:31 AM
so, to hand over:
- mtrval.py
- valout_20260310.dat and valctl_20260310.txt from the new program
- changes_20260310.csv for Tiffany

Robert wants to look through the code Monday morning, so end of day tomorrow would be lovely. thank you!!
