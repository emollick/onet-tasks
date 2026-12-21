Dear Ms. McCoy:

The corrected programs O2417.NC and O2418.NC, marked Program Rev B, are attached with one verification record (PDF, 6 pages). In the backplot, the 21 characteristics come out within the drawing limits, and every rapid move clears the part and jaws. The 1/4-20 thread depth also depends on your tap (item 2 below).

This was a computer backplot; Rev B has not been run on a machine. The same backplot run on Rev A matched your piece 1 results, including the pilot at 4.0300 against 4.0297 measured. Tool holders and stick-out were not on the setup sheet, so they were not checked.

**Corrections: 11 blocks, with block numbers kept**
- **Found by your shop, all in O02417:**
  - N1160: flange floor depth
  - N1340: pilot cutter offset
  - N1490: arc alarm
  - N1600: no spindle start
  - N2070: hole 4 location
- **Found in the portion not yet run:**
  - O02417 N2340: the 1/4-20 drill went .700 deep; the limit is .65.
  - O02417 N2470: the 1/4-20 tap feed was set for 18 threads per inch.
  - O02417 N2580: T10 called H09, which would have driven the drill into the flange at rapid.
  - O02417 N2840: the reamer would have hit the pilot on its way to the second dowel hole.
  - O02418 N630: the drain slot was on the wrong side.
  - O02418 N750: a missing decimal point would have put two counterbores beside the bore.

Apart from the Rev B marking, every other line is unchanged.

**Before piece 2**
1. The program numbers are the same, so Mr. Richards should delete Rev A from the control first. Section 5 of the record lists what he should check at each corrected block.
2. Please have him check the T8 drill point and the T9 tap lead. A full .50 of 1/4-20 thread needs a tap lead of two threads or less.

**Question for you**
- Do you want the Side A dowel chamfer opened slightly? O02417 N1930 cuts it to Ø.260, the minimum if Note 4 is read on diameter, and short if it is read per side. I left it unchanged because it meets the note on diameter. Changing Z-.38 to Z-.385 would match Side B at Ø.270.

The "Prepared by" and date lines on the record are blank for signature.

Files are in output/:
- O2417.NC
- O2418.NC
- 2417_RevB_Verification_Record.pdf
