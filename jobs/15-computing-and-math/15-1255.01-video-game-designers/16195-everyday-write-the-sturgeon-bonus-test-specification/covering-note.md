Hi Tamika,

Your test spec for the Sturgeon Bonus is done, in your template and filled in from Cover to Coverage. I haven't run any of it on a cabinet. The expected numbers come from the design doc and tuning workbook.

| | Cases | Hours |
|---|---|---|
| P1 | 97 | 9.3 |
| P2 | 81 | 6.3 |
| P3 | 33 | 2.1 |
| **Total** | **211** | **17.7 of your 24** |

**Fit:** Cab A is 9.7 hours and Cab B is 8.0, against 12 each. The 6.3 hours left over are for bug reports, repeats and learning the game. Times are my estimates.

**Order:** The sheet runs P1, P2, P3, with config sets kept together inside each group. By my estimates all the P1s finish on Monday. If time runs short, stop where you are. The Cover says which tester takes the "Either" rows.

**Please don't cut SRH-LAS-001.** It checks that nothing flashes more than 3 times a second. On your scale it's a P2, but it's a safety limit and the public will be in front of it in Jerome. It runs first in the P2 group.

**What this pass can't fully prove** (all noted in Coverage):
- **Tagged fish limit:** no test key forces the 4-per-game limit, so the cases only show that no game goes over it.
- **Reel-in at exactly 8.0 s:** nobody can hit that by hand, so we test the last second instead.
- **Card reply lost after crediting:** the bench can't force this. SRH-PWR-020 is the nearest case.

**To have ready:** a phone that films at 60 frames a second, a PC for the log files, and a USB hub in case the coin door has only one port. The pass uses about 2,300 of Cab A's 6,000 tickets.

**Kwame, please confirm before Monday:**
1. Do the CARD_SEND log lines show the transaction number? The sample log has no card payout. If they don't, the testers judge from the laptop alone.
2. Does E11 come 5 seconds after the third send? I assumed it does.
3. Does a wedge picked with F5 in ATTRACT hold until the next spin? I assumed it does. If not, the testers press F5 again at PRESS TO SPIN.

The other places where I had to interpret the design are listed on the Cover.

Laura

Files are in output/:
- SRH_Sturgeon_Bonus_Test_Spec_v1.0.xlsx
