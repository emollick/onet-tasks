Monique,

Buy the RC-2206. It meets your 98 % pass mark at 43 °C with an end-of-life (EOL) module, and the RC-2204 does not. The model, the results workbook and a two-page PDF are attached.

| 43 °C ambient, EOL module | RC-2204 | RC-2206 |
|---|---|---|
| Requested energy delivered | 95.1 %, fails | 99.0 %, passes |
| Peak stack outlet | 82.0 °C | 81.0 °C |
| Time below requested power, of 2 h | 26 min | 11 min |
| Ambient limit (stack outlet at or under 80 °C all cycle) | 29.5 °C | 37.5 °C |

**Core factor:** You were right about the tunnel numbers. On the truck the core gives 0.90 of the published heat rejection (0.898 in the model), and I used the same factor for the RC-2206. With it, the model is within 0.05 °C on average at every steady hold, and within 0.5 °C at any second.

**Before you order:**
- **The RC-2206 still derates at 43 °C late in life.** Power drops to 72 kW at the lowest, and the battery covers 0.8 kWh over the two hours. With a new module it peaks at 79.8 °C and does not derate.
- **The pass has limited margin.** The RC-2206 holds 98 % down to a factor of 0.84, or with air at the core 7 °C above ambient instead of 5. It fails if both slip: a factor of 0.85 with 6 °C gives 97.7 %.
- **The RC-2206 factor is carried over, not measured.** Once the first one is fitted, please have Ruben repeat the 80 kW hold with fans at 70 %, and rerun the model with the new factor.
- **The RC-2204 is marginal even when new.** It delivers 98.1 % at 43 °C with a new module, and it fails at end of life even on the full published figures (97.5 %).

**Stack temperature rise:** When the thermostat valve first opens onto a cold core, the rise across the stack goes over the ICD's 10 °C maximum for a few seconds. Ruben's log shows it too, at up to 12.4 °C for 10 s. I will ask our stack group whether that matters. It does not affect the core choice.

**Not covered:** The low-temperature circuit (DC/DC converter and compressor motor) is not modeled.

**For Roger:** The model needs Python 3.8 or later and openpyxl. It reads your workbook and both CSV files unchanged, and the ICD table is typed in from Rev C. A full run took about 15 seconds here:

`python3 TC85_SPM80_thermal_model.py --inputs <your folder> --out <results folder>`

Caleb

Files are in output/:
- TC85_SPM80_thermal_model.py
- TC85_SPM80_results.xlsx
- TC85_core_selection.pdf
