Martha,

Both programs and the setup sheet are done for the 4417-03 stud. I ran both tool paths through a cut simulation and the turned sizes match the print, with nothing hitting the jaws. The thread, drilling and tapping cycles I checked by hand. Nothing has run on the machine yet, so both programs are marked not proved out.

**Before Thursday night:** please have someone check that soft jaws SJ-14 are open all the way through. The traveler says they're bored 2.00 deep, but the stud is 3.375 long under the head and the 1.00 diameter alone runs 2.125. If that bore has a floor, the stud bottoms out before the head seats. It's also note 1 on the op 20 tab.

**For Alexis**
- **Bar out:** 4.23 past the jaws, 5 parts per bar. The 8 bars make 40 and you need 37.
- **Thread:** expect the first pass to measure big on pitch diameter. The sheet tells her to bring it down with wear and rerun that tool before part-off.
- **Bar jaws:** the traveler doesn't give a jaw set for the 1.750 bar, so the sheet only says jaws to hold that size.

**For Charlotte**
- The print limits are on both tabs: 19 checks for op 10 and 10 for op 20. I added three lines to the op 10 form to fit them all.
- The thread limits are the standard 3/4-16 UNF-2A numbers, since the print only gives the callout.
- The "check with" column is my suggestion. She can use whatever gages she has.

**Where I went a different way from O17710**
- **Fillet under the head:** the print says R.03 max, so I let the finish tool's nose leave about .016 instead of programming a full .03.
- **Bar stop move:** it feeds in inches per minute. The spindle is stopped there, so a per-rev feed may not move. O17710 has that move in per-rev, so it's worth asking Brittany about.
- **Threading:** I turned the automatic pull-out off (M24) so the thread runs full depth into the relief, then back on after.

Everything uses the standing tools with the 1144 speeds and feeds from the sheet, so there's nothing to buy. I put N. McDonald, 07/14/26 as programmer and date; change that if it should read differently.

Files are in output/:
- O17310.nc
- O17320.nc
- 4417-03_setup.xlsx
