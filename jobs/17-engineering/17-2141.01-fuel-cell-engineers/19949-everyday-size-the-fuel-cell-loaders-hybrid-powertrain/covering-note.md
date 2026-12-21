Walter, the sizing workbook and the one-page architecture diagram are ready for Thursday. The picks below meet R1 to R12 at 571 kg dry, against the 600 kg limit.

| Item | Pick | Mass, kg |
|---|---|---|
| Fuel cell module | FC-32A | 118 |
| DC/DC | DC-40B | 21 |
| Battery pack | ES-25P | 236 |
| Cylinders | 2 x HT-155 | 122 |
| Fixed items | SYS-003 section 4 | 74 |

- **Fuel cell:** the blocks need 23.8 kW average at the bus. An aged FC-32A gives 26.3 kW at 1,500 m; the FC-25A gives only 20.5 kW.
- **Battery:** the two lighter approved packs fail. ES-17P misses R5, R6 and R7, and ES-31E misses R7.
- **SOC:** it starts at 76% in both blocks and ends at 78% in the morning and 80% in the afternoon. The lowest point is 33%, against a 25% floor.
- **Hydrogen:** the morning uses 5.96 kg and the afternoon 5.99 kg, from 7.06 kg usable. That leaves 15%, against the 10% required.

**Raise these on Thursday**
1. **Dispenser:** R11 is met only if the dispenser corrects for temperature. If it stops at 350 bar with the gas at 40 °C, about 9% is left and R11 is missed. No larger listed cylinder fits the bay.
2. **Load growth:** about 3% more drive load than EM-2 logged brings the afternoon SOC close to the 25% floor, and 4% goes below it. The next module up, FC-45A, would make the powertrain 619.5 kg.
3. **Freeze start:** the candidate list has no -20 °C start data for the fuel cells. I checked cold days for energy and auxiliaries only.

**My assumption on fuel cell control:** SYS-003 gives no control rule, so I assumed full output at 74% SOC and below, falling to minimum at 78%. Both blocks meet R4 from the 76% start. When SOC carries over day to day, the morning ends 2 points below its start and the afternoon recovers it. Please confirm you accept that reading of R4.

**Lisa:** peak and RMS amps are on every HV branch of the diagram.
- **HV auxiliaries:** the 10 A shown is an average. With the loads on, it is 15 A on a hot day and 22 A on a cold day, so fuse on those.
- **Fuel cell branches:** these can run at full current continuously, so their peak and RMS are the same.

The what-if table in "Checks and notes" holds stored results and won't update if you change the inputs.

Files are in output/:
- CWL75H_energy_side_sizing.xlsx
- CWL75H_architecture_diagram.pdf
