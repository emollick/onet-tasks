Karen,

The program and path sheet for the 24 x 20 window door are ready. The estimate is **27.3 s HOME to HOME**, against your 30 s limit. I checked the program's points against Curtis's CAD file and the path sheet. It hasn't been loaded on a controller or simulated, so Monday's dry run is its first real test.

| Bead | Order | Recipe | Speed | Pour time | Expected weight |
|---|---|---|---|---|---|
| W, window | 1st | 2 | 160 mm/s | 5.8 s | 7.0 g |
| D, door | 2nd | 1 | 150 mm/s | 14.3 s | 30.1 g |

Both joints are on the bottom runs, at the middle of the door.

**Different from DR1616**
- **Recipe change between beads:** after the window bead, the robot waits for SHOT ACTIVE to go off and then calls recipe 1. It lifts, moves to the door bead, and waits for RECIPE READY before dropping.
- **Recipe change at the start:** each door ends on recipe 1, so the next one has to change back to 2 at HOME. I allowed the full 1.5 s for that in the estimate. The program checks RECIPE READY at HOME and again above the window, in case the signal is slow to drop.
- **Full stop after each lift:** P18 and P48 are FINE instead of CNT50. Z 80 is only 3 mm above the minimum travel height, so the nozzle reaches full height before it moves sideways.

**To watch on Monday**
- **Latch jog, P25 to P36:** two of the straights there are only 6 mm long. If the robot slows down, the bead will be heavy at that spot.
- **Window studs:** the nozzle passes 6.3 mm from them, and the minimum is 5 mm.

**To settle with Charlotte before Tuesday**
- **How will she weigh each bead?** Her instruction calls for a weight before and after each one, but the program pours both without stopping. Pausing longer than 10 s between beads triggers a purge. I suggest pouring the window bead alone on a scrap door, stopping at P18, and then running the first article complete. The total for both beads should be about 37.1 g.

The sign-off results are blank, with separate weight and size lines for each bead.

Zach

Files are in output/:
- DR2420W.LS
- PATH-DR2420W.xlsx
