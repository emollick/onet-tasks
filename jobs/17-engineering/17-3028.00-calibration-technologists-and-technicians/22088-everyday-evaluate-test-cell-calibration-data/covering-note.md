Keith,

The evaluation workbook and the scaling CSV for Cell 4, job 26-0038, are ready. Of the 21 channels, 10 are accepted, 6 rescaled and 5 held. Seven were found out of tolerance: CH 1, 6, 9, 13, 17, 20 and 21.

**Before Thursday:** once Walter loads the file, the DAQ will block the five held channels from test use. Check that the run can go without them.

| CH | What is wrong | Buy |
|---|---|---|
| 3 gallery oil pressure | Transducer hysteresis is 76 % of tolerance (limit 50 %). It is held even though its worst error is in tolerance. | One transducer, after a quick check off the engine |
| 9 intake manifold pressure | The DAQ input clips at 5.000 V, about 49.6 psia. The sensor is not the cause. | Nothing. Change the input range and recalibrate. |
| 13 exhaust back pressure | The transmitter is heat damaged because its pigtail is missing. | Transmitter and pigtail. A new one without the pigtail will fail the same way. |
| 20 intake air temperature | The probe fitted 18 November matches a 3916 curve, but the card is set for 385. The probe is not faulty. | Nothing, if the card can be set to the probe's curve. Otherwise one 385 probe. |
| 21 turbine-in temperature | The thermocouple has drifted low, 15.5 °F at 1200 °F. | One Type K thermocouple |

The evidence and the steps to get each one back are on the "Held channels" sheet, with charts on "Held evidence".

**Torque shunt check:** the new value is **718.25 lb-ft** at 1.43120 mV/V. It was 716.28.

**For Walter's review of runs since August** (signed errors are on the "OOT errors" sheet):
- **Torque:** it read low in both directions, by 2.8 lb-ft CW and 3.7 lb-ft CCW at 1000 lb-ft.
- **CH 20:** the errors apply only to runs from 18 November, when the probe was changed.
- **CH 9:** any reading near 50.14 psia means "49.6 or more", not a measurement.
- **All channels:** these are February errors that built up or began after August. Don't use them as exact corrections to older runs.

**Open item, CH 14:** our visit notes list DS-023 as the standard, but it only covers ±3 psi and the points go to 5 psig.
- The 4 and 5 psig points agree with the line through the lower ones, so I kept them and rescaled the channel.
- Without those two points it would have been accepted unchanged.
- We need to confirm from the run record which standard was used before you rely on CH 14. If it was DS-023, those two points must be repeated.

**Next due:** CH 1, 6 and 17 are due 13 May 2026. The drift on all three was larger this period than in the one before. The other dates are on the Summary sheet.

Files are in output/:
- Cell4_Calibration_Evaluation_26-0038.xlsx
- Cell4_Scaling_2026-02-13.csv
