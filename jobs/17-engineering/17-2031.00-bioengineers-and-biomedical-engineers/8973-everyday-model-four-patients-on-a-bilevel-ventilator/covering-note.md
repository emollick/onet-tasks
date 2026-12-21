Hi Donna,

The workbook for Sean and Logan is ready, and so is the script. All four patients pass all three M-07 checks, and each has a setting for the bench:

| Patient | IPAP / EPAP (cmH2O) | Cycling | Steady PaCO2 (mmHg) | Tidal volume (mL/kg) | Settling time (min) |
|---|---|---|---|---|---|
| S01 COPD | 18 / 4 | **40 %** | 43.2 | 7.7 | 1.8 |
| S02 Obesity hypoventilation | 18 / 4 | 25 % | 43.6 | 9.0 | 1.4 |
| S03 ALS | 10 / 4 | 25 % | 42.3 | 5.0 | 1.6 |
| S04 Kyphoscoliosis | 14 / 4 | 25 % | 42.5 | 6.5 | 2.2 |

**Why S01 isn't on factory cycling:** At 25 % his breaths run longer and trap more air while his effort fades. After about 2 minutes he can no longer trigger, and the backup rate takes over. Tidal volume also goes over the limit, at 10.2 mL/kg. The line for Sean is on the first sheet.

**For Logan**
- **S01 at 25 %:** if anyone tries it on the bench, it looks fine for the first two minutes and takes 5.4 minutes to settle. A short run would miss the problem.
- **Effort settings:** effort drops a lot once PaCO2 comes down; S01 ends at 21 % of rest. The first sheet gives Pmax and rate both at rest and once settled, because resting effort alone won't reproduce the predictions.

**How firm the picks are:** They hold if any one fitted number is off by 5 %. They are more sensitive to the resting blood gas:
- If it were 2 mmHg lower, S01, S02 and S04 would each move to a lower IPAP.
- If it were 2 mmHg higher, S02 would move to 15 % cycling.
- If it were 3 mmHg higher, S01 would have no acceptable setting.

**Breaths left out:** I left out S02's cough breath and the next one, and S03's sigh, as Peggy's log asks. My readings of the few points Sean's request and M-07 leave open are on the Notes sheet. The main one is that the 5 s backup timer counts from the trigger.

**Running the script:** The folder already holds Peggy's files, so Logan just runs `run_patient_model.py`, which takes 2 to 3 minutes and rebuilds the workbook. For the second mask, he makes a new folder with the new subject sheet and recordings. Breaths to leave out are entered at the top of the script, and it stops if the log asks for one that hasn't been entered.

Files are in output/:
- ART-26-031_patient_model.xlsx
- ART-26-031_model/
