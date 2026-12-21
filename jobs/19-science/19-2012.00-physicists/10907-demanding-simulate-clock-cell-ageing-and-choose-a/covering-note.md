Dear Diana,

**Release Build C, on condition that two extra evacuate-and-refill cycles with dry nitrogen are added to SOP-118 after the helium leak test.** With that change we can stand behind **0.45 ms** for the cell-gas line on every unit, at 395 days and at 455, against the 0.50 ms allocation. No build meets KBS-7715 with the housing procedure as it stands. No change to that procedure makes Build A or B meet it.

| Peak residual timing error | 395 days | 455 days |
|---|---|---|
| Build A as planned | 81 ms | 84 ms |
| Build B as planned | 82 ms | 84 ms |
| Build C as planned | 37 ms | 49 ms |
| Build C with two added cycles, best estimate | 0.06 ms | 0.07 ms |
| Build C with two added cycles, upper bound | 0.31 ms | 0.41 ms |

**Why the builds fail.** The leak test leaves about 450 times the helium of room air sealed in with the clock. The borosilicate cells also lose neon into their own glass. That alone takes A and B to three or four times the limit.

**Ryan's memo.** I reproduce his 80 °C slope and his 0.33 ms, and I agree that helium enters from room air. I disagree on these points:
- **The cells have not settled.** Helium gain and neon loss were cancelling each other.
- **The February step was helium.** It came from the leak-check cart left in Bay 3, not from the controller restart.
- **B-07 and B-08 are not leaking.** They lost helium when oven 2 went to nitrogen. Please ask Ryan not to section them.

**Dates that matter**
- **Before 2 June:** tell Kestrel Basin that the build will not be the borosilicate one they were shown.
- **2 June:** place the wafer order. Build C adds $17,212 for the 26 units. I also recommend three extra cells for an early test, which are not in that sum.
- **24 July:** Silvia releases the SOP-118 change. It makes each housing run about 9.5 hours instead of 7, and she should confirm the line can staff that.

**What could still be wrong**
- **No Rev D cell has been aged.** The step from the tested cells rests on the drawing and on diffusion theory. The three extra cells would check it before the first housing is sealed on 4 August.
- **Neon loss in the aluminosilicate glass is only bounded by the data.** It is the largest part of the gap between 0.06 and 0.45 ms.
- **Helium released by O-rings and other housing parts has not been measured.** I allowed for some, and the report proposes a reading to check it.
- **The path of gas through the glass matters to the bound.** If gas also spread sideways in the windows, the bound would be 0.49 ms at 455 days. The helium-tracer cells clearly rule against that, so I kept 0.45 ms.

I assumed standard room-air helium and neon levels, and about five hours in helium per leak test. The report is six pages and answers Gerald's points in section 5. I ran the simulation from a clean copy of its folder using the saved fit, which takes about 20 seconds. Repeating every fit takes about 10 minutes.

Files are in output/:
- OBN-4_cell_gas_report.pdf
- OBN-4_cell_gas_predictions.xlsx
- simulation/ (start with README.md)
