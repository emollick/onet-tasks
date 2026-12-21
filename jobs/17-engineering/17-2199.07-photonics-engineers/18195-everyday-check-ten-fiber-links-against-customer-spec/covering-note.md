Sandra,

The link workbook and the Monocacy compliance form are done. The standard pair meets spec on eight of the ten paths as is. The form takes exceptions on two clauses: 3.5 (G/T, on A2-D and A3-D) and 3.14 (monitoring).

| Exception | Where we are | What the form offers |
|---|---|---|
| **A2-D, G/T** | 0.057 dB against 0.050, so 0.007 over. Intermod is held at 61.9 dBc. | 0.06 dB maximum on this path. If Teresa won't take that, she can cut the fiber loss from 7.18 to 6.6 dB, or cap A2 at -13.6 dBm. |
| **A3-D, G/T** | 0.061 dB as found, so 0.011 over. Optical return loss is 35.8 dB and our laser noise rating needs 45, so even 0.061 isn't assured. | 0.05 dB once they change the HE-4 row C panel from SC/UPC to SC/APC. I forecast 0.048 dB after that, assuming the new panel loses 0.36 dB. |
| **SNMPv3 monitoring** | The JFL-1210 only does v1/v2c, which their network blocks. | The summary alarm relay on each module. It doesn't give separate bias, launch and receive alarms. |

**For pricing:** three paths need a 3 dB pad: A1-P, A2-P and A5-P. A2-P is the tightest path that passes, at 0.047 dB.

**Before it goes to Teresa**
1. **Where do the other four pairs come from?** Lot 2607 is only six pairs, and the form's numbers are based on that lot.
   - A1-D, A2-P, A2-D and A3-D need lot 2607 pairs at these settings.
   - The other six paths still meet spec with any pair that passes our data sheet, but their Table B numbers could change.
2. **Are you comfortable committing to 0.06 dB on A2-D?** It holds only with a lot 2607 pair. One at data sheet limits would give 0.068 dB.
3. **Who signs the form?** I left "Prepared by / date" blank.

**Flatness:** we only have sweeps at +25 °C. The form says so and marks it C at 2.07 dB against 3.0. We have no swept data at the temperature extremes.

**Retests:** type new losses and return loss into the blue cells on the Inputs sheet, and the pads, settings and results update. The form holds typed values, so any change has to be copied across. Keep the workbook in house, because it shows our lot data and margins.

Files are in output/:
- MT-26-041_JFL-1210_Link_Analysis.xlsx
- MT-26-041_Compliance_Form.xlsx
