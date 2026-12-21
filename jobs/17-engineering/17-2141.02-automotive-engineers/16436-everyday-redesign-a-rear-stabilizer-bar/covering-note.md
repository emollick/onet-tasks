George, the SB-4417-2 Rev A drawing (DXF and PDF) and the calc sheet are ready for your check. The new bar is **1.750 dia with a 12.50 arm**. It's the only stocked size that meets both of Vikram's limits and DS-07.

**-1 against his tests:** the calc gives 6.30 deg/g against his 6.3. Bar roll stiffness comes out 1.5% above his measured figure. It also reproduces the -1 print's rate, proof load, cut length and weight.

| -2 check | Result | Limit |
|---|---|---|
| Roll gradient, bar 5% soft | 4.95 deg/g | 5.0 |
| Rear share, bar 5% stiff | 65.4% | 66% |
| Highest stress, nominal rate | 117,900 psi | 120,000 |
| Link load | 4,930 lb | 6,000 |

- **Arm length:** arms from 12.25 to 12.625 pass, and 12.50 has the best margins.
- **Smaller sizes:** 1.625 and under miss the gradient at every arm length. 1.625 x 11.00 passes with a nominal bar but gives 5.003 when 5% soft, and it's over on stress.
- **Larger sizes:** 1.875 and 2.000 go over 66% rear share, and their brackets don't fit the 4.00 holes.
- **Heat treat:** hardness on the print is now 42-47 HRC, because the bar is over 1.625.
- **Stock:** there's enough 1.750 bar and bushing sets for all 28.

**Settle before the print goes to Vikram:**
1. **Higher loads on his parts.** At full roll each axle bracket takes 4,930 lb, up from 1,930. Each bushing bracket puts about 7,500 lb into the crossmember, up from 2,940. The print shows only the 4,930, as the proof load. Sandra should give him both, so he can size the axle bracket and check the crossmember and bolts.
2. **Tailpipe.** The bar clears it by .875 against .75 required. The collar OD isn't in the stock list. If the pipe passes over a collar, the CR-175 has to be 2.00 OD or less. Can someone measure one?
3. **Link stud.** The eye is .88 thick, up from .62. Please confirm the LK-58 stud is long enough.

**Your call on stress:** DS-07 judges it at nominal rate, and that passes. A bar at +5% would reach about 122,500 psi.

On the drawing, DRAWN is Lauren, dated 2026-08-11, and CHECKED is blank for you. The revision line reads "NEW DASH NO., FROM SB-4417-1 REV C" rather than "RELEASED", since you haven't checked it yet.

In the workbook, change the two yellow cells on "-2 design" and everything recalculates. The "Drawing check" tab then shows which values on the print would need redrawing.

Files are in output/:
- SB-4417-2_RevA.dxf
- SB-4417-2_RevA.pdf
- SB-4417-2_calc.xlsx
