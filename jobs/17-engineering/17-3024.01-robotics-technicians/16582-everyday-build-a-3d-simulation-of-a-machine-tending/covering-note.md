Cynthia,

I've built the 3D simulation as one HTML file and the timing chart as a one-page PDF (11x17). Both come from the same run. The simulation covers the first hour from an empty cell, 32 finished parts. It opens paused, so press Play. The **Part 10 to SPC** button jumps straight to the drop Quality wants to see.

**Answers to Juan's questions**
- **225 a shift:** Yes, but only just. The cell makes 230 at 88% uptime, averaging 103.3 s a part, or 34.8 an hour while running. Below 86.1% uptime it misses 225. A shift that starts with the cell empty makes 227.
- **Pace:** OP10 paces the cell, even with two machines. The robot waits 40% of the time.
- **Infeed:** A full infeed lasts about 20 minutes after the operator walks off.
- **Reach:** The robot reaches every station, with at least 245 mm of arm stretch to spare.
- **Spindle gap:** The least gap is 100 mm, as the robot enters and leaves. Juan's section drawing shows the part seated, where the gap is 200 mm.

**For Juan to look at before Thursday**
1. The 230 includes 23 parts sent to the SPC drawer. If Quality does not return them, 207 reach the outfeed, short of 225.
2. The tightest gap is not at the spindle. The open low jaws pass 20 mm above the part in the fixture.
3. The plan shows no fence above the SPC drawer cabinet (900 high) or above the conveyor tunnels (1250 high), while the fence is 2000. I drew it that way. Hannah Abebe in EHS may want to check it.

**What I assumed**
- I used the study and trial times as given. I split each robot step into its down, grip and up moves myself, keeping the step totals.
- Spindle motion while cutting, the air jet, and when people take finished parts away are for looks only. The **About** button lists these.

Please open the simulation once on the conference room PC before the review. I tested it only in Chrome on my machine. It needs a current browser with 3D graphics turned on, and shows a message if it can't run.

Files are in output/:
- VH-3_cell_simulation.html
- VH-3_timing_chart.pdf

Joshua
