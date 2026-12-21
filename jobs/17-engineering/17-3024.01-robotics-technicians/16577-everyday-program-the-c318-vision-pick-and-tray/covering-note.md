Aaron,

The C318 program is written, and MAIN and the register list are updated. I had no FANUC software to compile them on, so Saturday's upload is the first real syntax check. I did run the logic through a simulation I wrote. All 12 pockets per hand match the prints, every reject path counts once, and every good trial snap sorts correctly.

**Values in C318_VPK**

| Item | LH (ID 1) | RH (ID 2) | Face down (ID 3) |
|---|---|---|---|
| Lowest good score | 82.3 | 79.1 | 73.2 |
| Highest wrong score | 61.2 | 68.4 | 57.5 |
| **Cutoff** | **72** | **74** | **65** |

- **Scores:** I left out snap 15, where the ring light cable fell out. I kept snap 92, the dark patch, because it wasn't marked bad. It sets the RH low.
- **Pick window:** Y 121 to 399.
- **Row 2:** turned 180°, shifted 22 mm toward pin B on LH and toward pin A on RH.
- **New registers:** R[34] to R[36] are the cutoffs, R[54] is the face-down count, and PR[12] is the 150 mm approach. The program loads PR[12] itself. The upload won't bring in register comments, so key those on the pendant.

**Different from C212**
- **Tray approach is FINE, not CNT50.** The carried part clears the 118 mm posts by only about 22 mm, so I didn't want the corner rounded. Single-stepping in T1 wouldn't show that rounding.
- **Pockets are figured from the taught pocket 1.** If you touch up P[3] or P[4], the whole tray follows. C212 overwrites X and Y with typed numbers.
- **Face down is rejected before the window check.** A face-down part near a rail counts as face down.

**Check before Tuesday**
1. **LH part angle:** Kelly's belt sketch shows the 318-L at about +14°, but the taught pick is R -14.2. The sketch, taught angles and tray print don't agree. I used her taught numbers. It may just be the drawing, but check how the first LH part lines up over pocket 1 before you lower it.
2. **Trays at changeover:** pull both C212 trays. The 318 trays fit either nest and nothing checks which one is in, so make sure L is in A and R is in B.
3. **Tray counts:** zero R[11] and R[12] after your T1 run, and any time someone aborts while the robot is waiting for tray OK to drop. Otherwise the next part can go to the wrong pocket or past the end of the tray. C212 has the same problem.
4. **HMI:** ask Sven to label R[54] as face down.

**For Patricia:** the program is ready for Tuesday if Saturday's load and your T1 run go well. 20 trays per hand hold 480 parts in total, so 1,400 housings means emptying and reusing them about three times.

I put GD and 3/12/26 on the rev lines, with C318_VPK at rev A and MAIN at rev G.

George

Files are in output/:
- C318_VPK.LS
- MAIN.LS
- Cell7_IO_Registers.xlsx
