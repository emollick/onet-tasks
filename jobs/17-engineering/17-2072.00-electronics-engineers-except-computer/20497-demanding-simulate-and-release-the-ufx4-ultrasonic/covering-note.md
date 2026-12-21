Mary,

The memo, the workbook and five SPICE decks are ready. My advice is to release the board order on Monday with four new values.

**1. The soak runs.** The simulation reproduces all ten of Floyd's readings within 2.4 ns, with nothing adjusted to fit. I don't agree that the cause is convection.
- **Cause:** the build A front end presents about 70 Ω to the transducer on transmit and about 9 kΩ on receive. Any difference between the two ends of a path then becomes a timing error that moves with temperature.
- **Why the swap misled him:** he exchanged the transducers but left the unequal harness in place, so that part of the drift kept its sign.
- **DR2:** it used identical models and harness at both ends, so it could only return zero.

**2. Values for every channel.** R14 = 820 Ω, C21 = 10 nF C0G, R17 = 820 Ω, C22 = 15 nF C0G. No certificate amendment is needed.

**3. Transducers, upstream / downstream**

| Path | Units | Zero offset at dry cal |
|---|---|---|
| A | 0413 / 0429 | -1.1 ns |
| B | 0415 / 0422 | -1.2 ns |
| C | 0416 / 0421 | -0.3 ns |
| D | 0426 / 0418 | -0.7 ns |

- Part tolerance can move any one board's offset by about ±10 ns.
- I changed two of John's pairs. 0430 splits into two resonances in the cold, and 0433 changed permanently during his cold step.

**4. SPEC-310.** In simulation the build meets 5.2 to 5.5, and all 5000 simulated boards passed. It misses one goal: at 100 psig, paths B and C are 1.6 and 1.4 dB short of the 6 dB signal margin. No stocked set meets both that goal and 5.4.

**Before Monday**
- **AGA 9 limit:** there is no copy in the folder. I used 0.02 ft/s (6 mm/s) per path from memory, and 5.2 and 5.4 both rest on it. Please check it against your edition.
- **Decks:** I had neither LTspice nor ngspice here. I checked the decks with my own netlist solver, and they match the workbook. Mei should run them before the order goes.
- **Drawing and BOM:** both still show build A and need revising.
- **Stock:** there is enough for 325 boards. I don't have the order quantity.

The 100 psig signal is extrapolated from Floyd's readings at 150 psig and above. The largest mismatch with his data is the run 2 drift to -40 °C: -14.7 ns simulated against -10.8 measured. The memo covers both, and suggests a quick hardware check on the prototype.

Files are in output/:
- UFX4_frontend_memo.docx
- UFX4_frontend_results.xlsx
- spice/UFX4_SN0001_buildB_m40C.cir
- spice/UFX4_SN0001_buildB_m10C.cir
- spice/UFX4_SN0001_buildB_p20C.cir
- spice/UFX4_SN0001_buildB_p40C.cir
- spice/UFX4_SN0001_buildB_p60C.cir
