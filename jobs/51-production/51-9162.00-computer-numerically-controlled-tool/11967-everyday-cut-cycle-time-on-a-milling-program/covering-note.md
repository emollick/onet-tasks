Harold,

Rev D of O02217 and its setup sheet are ready. It comes out at **27.3 minutes of machine time per load**, figured the PS-104 way, against your limit of 35. Rev C is 82.1 on the same basis, and July actually logged 84.5. It has only been checked on the computer, so it stays marked NOT PROVED until Luz runs it Friday.

| Tool | Work | Rev C min | Rev D min |
|---|---|---|---|
| T1 | Face top | 12.3 | 2.2 |
| T2 | Chamfer tapped holes | 3.0 | 0.5 |
| T3 | Bolt holes | 6.0 | 1.3 |
| T4 | Rough bore, pockets, counterbores | 29.0 | 7.0 |
| T5 | 1/4-20 tap drill | 3.1 | 0.6 |
| T6 | 3/8-16 tap drill | 2.2 | 0.6 |
| T7 | Finish bore and pockets | 14.2 | 8.4 |
| T8 | Tap 1/4-20 | 2.0 | 0.9 |
| T9 | Tap 3/8-16 | 1.8 | 0.8 |
| T10 | Break edges | 8.5 | 5.0 |
| **Total** | | **82.1** | **27.3** |

**For Sandra:** 72 loads is about 33 hours of machine time. Load and unload adds 12 hours at July's 10 minutes a load. I allowed 2 minutes a load for the chip stop, which is my guess, not a measured time. That makes about 47 hours in all. PS-104 can be off by about 5 percent, so a load could log nearer 29 minutes.

**What changed**
- **Tool calls:** each tool is called once and does all four parts. It no longer goes home in X and Y between tools, and the table comes forward only at the end.
- **Facing:** one pass instead of three.
- **Drills:** T3, T5 and T6 run straight through on through-spindle coolant, with no pecking.
- **Speeds and feeds:** they are at Deborah's numbers and never over. Pockets are roughed in two levels to stay inside her depth limit.
- **Chip stop:** there is one, after T10 and before the taps.

**What did not change**
- **Seal bore finish:** the block in T7 is copied line for line at 7500 rpm and F18. T4 leaves the same .010 on the wall and floor, so the cut Jean studied is the same.
- **The part:** I ran Rev C and Rev D through a cutting simulation, and the finished shape matched at all four stations. Tap depths are the same as Rev C.

**For Luz on Friday**
- **T2 now runs after the drills.** The carbide drills don't need spotting, but T2 still puts the edge break on the six tapped holes. T10 doesn't reach those, so don't skip T2.
- **Check the drills in the machine.** The Rev C sheet still listed the old HSS drills. Rev D calls for the carbide ones, crib numbers DC-4062-5X, DC-2010-5X and DC-3125-5X.
- **Watch the first T4 pocket and the first hole from each drill.** Those are the biggest jumps from Rev C.
- **First-piece checks** are on the setup sheet, with a few added for Rev D.

I dated the revision 08/20/2026, for Thursday. Keep Rev C on the server until Rev D is proved. The second tab of the setup sheet shows how the time was figured.

Wei

Files are in output/:
- O02217_D.nc
- 40-2217_OP20_setup_RevD.xlsx
