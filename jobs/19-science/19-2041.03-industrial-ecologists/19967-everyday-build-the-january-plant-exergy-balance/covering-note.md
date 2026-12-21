The January workbook and the one-page flow diagram are ready for Rebecca. All four closure checks pass, and a separate recalculation outside the workbook gave the same monthly figures.

| January 2026 | MWh | Mean kW | % of feed |
|---|---|---|---|
| Maximum work in the feed | 5,318.6 | 7,149 | 100% |
| Got: net power 1,251.2, building heat 87.3 | 1,338.5 | 1,799 | 25.2% |
| Left the plant unused | 1,649.6 | 2,217 | 31.0% |
| Destroyed inside the plant | 2,330.5 | 3,132 | 43.8% |

- **Rejected streams, largest first:** digestate is 1,222.4 MWh, flare gas 229.1, dump radiator 114.7 and stack gas 83.4.
- **Flare:** 72% of the flare gas burned on the five days an engine was down for part or all of the day. January therefore overstates a normal month's surplus.
- **Engines:** 1,976.6 MWh is destroyed in the engines, more than all the rejected streams together. Electrical exergy efficiency is 38.6% for Engine 1 and 38.0% for Engine 2.
- **ORC quote:** maximum work at the rated point is 195.1 kW, and the quoted 74 kW net is 37.9% of it. The rated point needs 1,026 kW of heat. The radiator averaged 808 kW in January and was below the module's 450 kW minimum on four days. I put that beside the quote so nobody reads 74 kW as a monthly average.
- **Outdoor temperature:** at January's mean of 28.9 °F, the radiator rises to 139.4 MWh and the stacks to 100.0 MWh.

**EM-07 points, marked beside the numbers**
1. **Departure:** the dump radiator figures for 19 and 20 January use the two handheld readings, as you asked, not daily means. A 2 °F error in both would move the month by 0.4 MWh.
2. **Conflict in the method:** §2 gives the flare no outlet, which would make its gas destroyed, but §7 lists it as rejected. I counted it once, as rejected. The other reading moves 229.1 MWh from rejected to destroyed and leaves plant efficiency unchanged. Agnieszka may want to fix this in the next revision.
3. **Not defined in EM-07:** I took engine electrical efficiency as gross generation over biogas exergy, because the CHP auxiliaries are not metered by engine.
4. **Constants missing from §5:** I added the gas constant, molar masses and unit conversions, listed separately on the Constants sheet.

The diagram is drawn from this version of the workbook and will not update if an input changes. Boiler hot water (1.8 MWh) is too thin to see at scale, so it is drawn at a minimum width and marked.

Files are in output/:
- Exergy_balance_2026-01.xlsx
- Exergy_flow_diagram_2026-01.pdf
