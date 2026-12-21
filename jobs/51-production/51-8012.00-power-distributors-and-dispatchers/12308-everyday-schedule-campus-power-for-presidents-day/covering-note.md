Rebecca,

The import schedule and the dispatch plan for Saturday 14 to Tuesday 17 February are ready to submit. The import in the CSV and the import in the plan match in all 96 hours.

| | Sat 14 | Sun 15 | Mon 16 | Tue 17 |
|---|---|---|---|---|
| Campus electric load, MWh | 746.3 | 727.0 | 718.5 | 857.1 |
| Scheduled import, MWh | 51.0 | 326.4 | 260.2 | 136.2 |
| On-peak, MWh | 10.2 | 82.1 | 10.8 | 29.6 |
| Super off-peak, MWh | 30.0 | 160.7 | 223.7 | 13.6 |
| Off-peak, MWh | 10.8 | 83.6 | 25.7 | 93.0 |
| Highest import, MW | 2.6 (HE14) | 17.9 (HE14 to HE16) | 17.2 (HE14) | 10.5 (HE14) |

**GT-2 outage**
- **Out:** Sunday HE06, import goes from 2.1 to 16.0 MW, code UO.
- **Back:** Monday HE15, from 17.2 to 11.2 MW, code UR. HE17 drops from 8.1 to 2.1 MW as GT-2 and its steam return to normal loading, also UR.
- **No code at Monday HE16:** that change is only 3.1 MW. No other hour changes by more than 5.0 MW.

**For Arjun**
- **Turbine setpoints:** Where a turbine shows "MW", the plant holds that setpoint. Where it shows "BASE", the figure is expected output at the forecast temperature.
- **Import near the floor:** Outside the outage, import sits at 2.0 to 2.6 MW all Saturday and for much of the other nights. The turbines are held back to keep it at or above our 2.0 MW minimum.
- **Steam turbine ST-1:** It is off from Sunday HE06 to Monday HE16, and again on Tuesday in HE07 and HE08.

**For the control room**
- **Boiler AB-2:** It must start warming at 20:00 Saturday to be in hot standby by 04:00 Sunday, ahead of the GT-2 outage.
- **Battery:** Charging to the nearest 0.1 MW falls slightly short each day. Calculated charge therefore ends Tuesday's discharge at 19.2%, just under the normal 20% floor.

The plan uses Thursday's 13:00 forecast and load notices. Monday's load is based on Martin Luther King Jr. Day, the only other holiday this quarter. The other assumptions are on the last sheet of the workbook.

Files are in output/:
- TMU_IMP_20260214_20260217_v1.csv
- TMU_PLAN_20260214_20260217_v1.xlsx
