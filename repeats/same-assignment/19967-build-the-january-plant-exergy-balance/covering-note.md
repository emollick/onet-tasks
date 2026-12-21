Luis,

The January workbook and the one-page exergy flow diagram are ready for Rebecca. All four closure checks pass, and no figure departs from EM-07 Rev. 2.

| January 2026 | MWh | Mean kW | % of feed |
|---|---|---|---|
| Most work the feed could have done | 5,318.6 | 7,149 | 100% |
| Obtained (net power 1,251.2, building heat 87.3) | 1,338.5 | 1,799 | 25.2% |
| Rejected | 1,649.6 | 2,217 | 31.0% |
| Destroyed inside the plant | 2,330.5 | 3,132 | 43.8% |

- **Rejected, largest first:** digestate is 1,222.4 MWh, flare gas 229.1, dump radiator 114.7 and stack gas 83.4. The radiator carried 600.8 MWh of heat, but that heat could do only 114.7 MWh of work.
- **Destroyed:** the engines and their heat exchangers account for 1,976.6 MWh, or 85% of it.
- **Engines:** electrical exergy efficiency is 38.6% for Engine 1 and 38.0% for Engine 2.
- **ORC quote:** the maximum work available at the rated point is 195 kW. The quoted 74 kW net is 37.9% of that.
- **ORC, one addition:** January's radiator averaged 154 kW of maximum work. Its heat was below the module's 450 kW minimum on four days, judged on daily means. I put this beside the rated point, with nothing on price.
- **Outdoor temperature (28.9 °F mean):** maximum work would be 19.9% higher for stack gas and 21.5% higher for the radiator.

Four points where I had to make a call, each noted beside its number:

1. **Flare:** EM-07 gives CV-4 no outlet, which would make the flare gas destroyed, but it also lists flare gas as rejected. I counted it once, as rejected, so CV-4 destruction is zero. If it were counted as destroyed, 229.1 MWh would move from rejected to destroyed and nothing else would change. The next revision of EM-07 should settle this.
2. **Handheld readings:** I used the 157 °F and 158 °F readings for the whole of 19 and 20 January. They are spot readings, not daily means.
3. **Engine efficiency:** EM-07 does not define it per engine. I used gross power divided by the exergy of that engine's biogas.
4. **Digestate:** it has no energy figure, because EM-07 §9 does not ask for one.

On the diagram, the three boiler flows are too thin to draw to scale. They are shown at a minimum line width, and the page says so.

Files are in /work/output:
- January_2026_exergy_balance.xlsx
- January_2026_exergy_flow_diagram.pdf
