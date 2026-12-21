Lori,

The PCU-27 package is complete: schematic (3 sheets), netlist (127 pins), BOM (48 parts, all status A) and design note (8 pages). I checked the schematic, netlist and BOM against each other by program, and they agree on every designator and every pin. The evidence is calculation and simulation only; nothing has been built.

**Main results, worst case**

| Requirement | Result | Limit |
|---|---|---|
| Lowest internal supply voltage in any survey start | 37.47 V (event 13) | 36.99 V, where a false power-fail begins |
| 24 V held after PWR_GOOD opens | 108.2 ms | 100 ms |
| Input current | 2.73 A | 3.5 A |
| Rack power to 24 V valid | 3.44 s | 5.0 s |

**What the review should know**

- **Event 16 is not ridden through.** That battery had three cells open and the engine never started. The recorder gets its full shutdown and loses about 95 s of video. Riding through would take about 137 storage capacitors, and the lid pocket holds six.
- **Event 13 sets the design, with 0.48 V to spare.** The engine hung on compression 3.9 s into the crank. The survey's summary table doesn't show this.
- **R6 must stay fitted.** Without it, normal engine ripple would shut the unit down after 12 to 20 s.
- **I added D4 to the data book filter.** Without it, the 2 kV surge rings to 3.43 kV on a converter tested at 2.25 kV. With it the peak is 2.02 kV, or 2.22 kV if the choke saturates. It needs an emission check.

**Not proven on paper**

The data book lacks some figures, so page 1 of the note lists eight open points and what closes each. Two matter most:
- **Output ripple:** there is no figure for the converter. My 83 mV against the 240 mV limit is an estimate, so it must be measured on the first unit.
- **Input current:** it could pass 3.5 A briefly after a 10 ms interruption. The controller's response time is not given.

**Actions**

- **Dakota:** she can start placement. Before the board is released, confirm the pin markings of L1 and RS1 from the makers' drawings; I assumed them.
- **Otis:** please agree that C13 and C14 may cross the 8 mm barrier, and confirm the insulating pad under Q1 gives 8 mm round its edge.
- **Minh:** the BOM has a second sheet for 20 sets, $5,741 at the list's 500-unit prices, with no spares. The longest lead time is 16 weeks (Q1). Ordered October 19, that is about February 8 unless it is in stock, and the first recorders arrive November 16.

The drawn, checked and approved boxes are blank for signature.
