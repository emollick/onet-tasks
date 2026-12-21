The SW-2270 cooldown model, the cooling chart and the model note are finished. All three held-out runs pass all four MS-014 limits. I fitted only the nine calibration runs and settled the model form before scoring the held-out ones.

| Held-out run | Pack RMS error (limit 8 °C) | Wheel RMS error (limit 3 °C) | Peak wheel error (limit ±4 °C) | Time to 250 °C error (limit ±4 min) |
|---|---|---|---|---|
| R04, fan on | 5.3 | 1.9 | +0.8 | +1.1 |
| R09, fan off | 1.1 | 0.6 | 0.0 | +0.1 |
| R12, two stops | 3.1 | 1.8 | +1.9 | +1.4 |

**Chart (Doris, Daniel)**
- **Wheel caution:** two cases reach 150 °C, both 30 MJ with the fan off. They peak at 153 °C at 30 °C outside and 162 °C at 40 °C.
- **Outside the tested range:** 28 of the 48 cases, shaded gray or marked ▲. This includes every case at 0 and 15 °C, because no run was colder than 20 °C.
- **Cold, new brakes only:** in R12, a 14 MJ stop on a warm brake took 67 minutes to reach 250 °C, against about 46 from cold. A worn pack also heats the wheel more. Both warnings are in the workbook and should carry over to the dispatchers' page.

**Simulator (Piotr)**
- **Back-to-back stops:** put them all in one call. The model tracks a third temperature, the torque tube and piston housing, which the interface doesn't return. Restarting from the returned temperatures shifted the next cooldown by up to 2.2 minutes in my trials.
- **Fuse plugs:** the module doesn't model plug release at 177 °C, so the simulator should check for it. Two 22 MJ stops 45 minutes apart at 30 °C with the fan off go past it.
- **Python version:** I ran the module on Python 3.13 and only checked its syntax for 3.11. Run it once on the simulator host before loading.

**Assumptions to check**
- **Wheel surface:** I used textbook values for emissivity (0.80) and natural convection.
- **Carbon specific heat:** I extended the data sheet table above 1000 °C. No chart case gets that hot.
- **Fan cooling of the torque tube and housing:** this is the weakest fitted value, because nothing measured their temperature. One thermocouple on the torque tube in the next test series would fix that.

The model note has no author name; please add one.

Files are in output/:
- sw2270_thermal.py
- SW-2270_cooling_chart.xlsx
- SW-2270_model_note.docx
