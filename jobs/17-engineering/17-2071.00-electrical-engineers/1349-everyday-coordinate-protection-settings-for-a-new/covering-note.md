Vernon,

The SUB-9 TCC sheets and the filled-in settings sheet are ready for Brenda's review on the 15th. Every margin in HFT-EE-014 is met, and 52-M is unchanged. TCC-2 was crowded, so it runs over two pages and the PDF has five.

**52-F6**

| Element | Setting |
|---|---|
| 51P | 2.25 A sec (135 A), U3, TD 4.15 |
| 50P | 40 A sec (2,400 A), no delay |
| 51G | 0.60 A sec (36 A), U3, TD 1.00 |
| 50G | 5.00 A sec (300 A), 0.05 s |

**SWBD-9** (tsd and tg I2t are OFF on all)

| Breaker | Ir | tr | Isd | tsd | Ii | Ig | tg |
|---|---|---|---|---|---|---|---|
| 52-S9 | 0.95 | 0.5 | 2 | 0.3 | OFF | G (1,040 A) | 0.3 |
| 52-9-1 | 0.95 | 0.5 | 2.5 | 0.1 | 10 | D (800 A) | 0.1 |
| 52-9-2 | 0.9 | 4 | 4 | 0.1 | 10 | D (400 A) | 0.1 |
| 52-9-3 | 0.9 | 2 | 2.5 | 0.1 | 10 | D (600 A) | 0.1 |
| 52-9-4 | 0.8 | 4 | 5 | 0.1 | 10 | D (300 A) | 0.1 |
| 52-9-5 spare | 0.4 | 0.5 | 1.5 | 0.1 | 2 | A (160 A) | 0.1 |

- **Tightest margin:** 52-F6 sits 0.255 s above 52-S9, against 0.25 s required.
- **Compared with SUB-3:** 50P and the 51G settings are the same. The 51P is faster, about 0.58 s instead of 0.75 s for a bolted fault on the 480 V bus. The 50G delay is 0.05 s instead of 0.10 s.

**For Brenda to decide: 52-S9 tr**
- I used 0.5 because the standard says to take the fastest setting that passes, and it clears every feeder at the same current.
- With the other feeders loaded, though, the main can trip before the feeder. That needs an overload of roughly 1.3 to 3.2 kA on 52-9-2, 52-9-3 or 52-9-4 lasting more than about 5 s.
- Setting tr to 2 fixes it, but 51P then has to go to 3.60 A sec, TD 2.80. That makes 52-F6 about 0.3 s slower on a typical 480 V arcing fault, and its curve crosses the shifted T9 damage curve just above pickup.
- If she prefers that, the settings sheet, TCC-1 and both TCC-2 pages need reissuing before Kyle loads on the 19th.

**To check before energizing on the 21st**
- **Arc energy reduction on 52-S9:** its instantaneous is OFF and zone interlocking isn't wired. I see no maintenance switch or other method on E-901. NEC 240.87 normally requires one at this size, so someone should confirm what was bought.
- **Neutral CTs:** DP-9 is a 4-wire feeder. If 52-S9 and 52-9-4 sense ground residually, they need neutral CTs, or unbalanced load will look like a ground fault. The drawings don't show any.

**Assumptions**
- The export has no maximum line-to-ground current through T9 alone. I worked out about 36,200 A, and it only sets where the 52-S9 curve ends on TCC-4.
- For the spare, I took "every pickup at minimum" to include instantaneous, so Ii is 2 x In rather than the 10 x feeder rule.
- I had no motor data for DP-9, so no motor start is plotted there.

The Prepared line and the title blocks say only "Tamika", so the surname still needs adding. Brenda's and Kyle's dates and notes are blank.

Files are in /work/output:
- SUB9_TCC_sheets.pdf
- SUB9_settings_sheet.xlsx
