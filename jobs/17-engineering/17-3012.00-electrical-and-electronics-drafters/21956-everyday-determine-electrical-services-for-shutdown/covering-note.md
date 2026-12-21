Jin,

I have completed the Electrical Service Schedule and raised E2-601 to Rev 8, dated 03/13/2026. The fourteen work orders come to 22 items: 17 new circuits, 1 revised (P-214) and 4 existing lighting circuits with load changes only. All five panels changed.

**Please decide before Omar orders**
- **Chargers BC-1, BC-2 and BC-3 (WO 118223):** the data sheet gives a NEMA 3R enclosure, but Battery Charging is area class W, which calls for NEMA 4X stainless. Do you accept the chargers as they are, or should they change? The circuits are the same either way, and I scheduled their disconnects as NEMA 4X stainless.

**Service types that differ from the trade code**
- **SW-2 (ELEC-PWR):** dedicated equipment.
- **Filling Hall outlets (ELEC-PWR):** convenience receptacles.
- **EV-3 drain (PLUMBING):** dedicated heat trace circuit with ground-fault protection.
- **Dock 5 and 6 (ELEC-LTG):** two power circuits, one dedicated equipment circuit and added load on the dock lighting circuit.

**Panel loading, highest phase against the 80% limit**

| Panel | Rev 8 load, % of main |
|---|---|
| PP-2A | 75% |
| PP-2B | 50% |
| LP-2A | 38% |
| RP-2A | 44% |
| RP-2B | 44% |

PP-2A has about 20 A per phase left before the limit.

**For ordering**
- **Breakers:** 16 are needed. INC-2 and the yard lights use existing 20 A spares.
- **Autoclave ACL-1:** I put its GFCI protection in a 2-pole, 30 A breaker, not in the receptacle.
- **Voltage drop:** VR-5/6, SW-2, the EV-3 heat trace, the yard lights and the Filling Hall outlets go from #12 to #10, with grounds increased to match.
- **P-214:** the 15 HP motor also needs a 60 A breaker, #10 wire, a 60 A disconnect and a Size 2 starter.

**Choices to check**
- Conduit type is given for the area at the equipment. Where a run crosses another class, the plan sheets will need to apply Table 4.
- For the dock lights and exit units, the schedule shows only the new units' load. The circuit totals are in the remarks.
- I changed the panel status from "AS-BUILT" to "PROPOSED, SD-2026-04 (not as-built)", since the work is not yet installed.
- On LP-2A, a lighter shade marks circuits where only the load changed.
- The "Prepared by" name and the "Checked by" line on ESS-1 are blank for you to complete.

Files are in /work/output:
- ESS-1_electrical_service_schedule_SD-2026-04.xlsx
- E2-601_panel_schedules_rev8.xlsx
