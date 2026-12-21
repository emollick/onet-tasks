Martha,

The SVP-21 datasheet is done as a Word file and a PDF. It is DS-0021 Rev A, dated July 17, 2026, marked Preliminary on every page, and runs seven pages.

It follows the SVP-11 layout. I added two short sections, Ambient temperature and Other gases, because Michael's questions needed them.

**What it says on Michael's questions**

| Question | Answer |
|---|---|
| Accuracy | ±32 % from 0.001 to below 0.01 Torr, ±12 % from 0.01 to 100 Torr. That is ±1.6 mTorr at 5 mTorr and ±12 mTorr at 100 mTorr. |
| Smallest change | 0.08 mTorr |
| Ambient drift | 0.25 mTorr/°C at low pressure |
| Other gases | Factor 1.7 for argon, 0.82 for helium, plus a table of what it reads |
| Bake at 110 °C, 24 h | Fine with the heater off |
| Heater power | 0.60 mW at 1 mTorr, 2.0 mW at 1 Torr |
| Seal | Yes, the header can be the seal, in an 8.6 mm hole with epoxy |
| Circuit, voltages, math | All included, with a worked example |

**Please have Ngozi or Keisha check these before Friday**

1. **Drift with our circuit.** Keisha's 0.25 mTorr/°C is for G. Anyone converting from bridge voltage alone will see about 0.37, because the hot resistance also follows ambient. I calculated that from the circuit values; nobody has measured it. The datasheet gives both numbers and a way to remove the difference.
2. **Argon backfill warning.** Argon at 760 Torr reads only about 13 Torr, so someone filling by this sensor could overpressure a vessel. In helium above about 6 Torr the formula gives no valid answer. I added a bold warning.
3. **Supply current.** The bridge draws about 2.4 mA in high vacuum, or 12 mW at 5 V, far more than the heater alone. This is also calculated, and I included it for battery users.
4. **Dry air.** Keisha's check was within 1 % of G. At 0.01 Torr that could be as much as 4 mTorr, so the datasheet says the accuracy figures were measured in N2.
5. **Argon factor.** It works out at 1.65 using the datasheet formula, which rounds to 1.7. Comparing each part with its own N2 readings gives 1.63, which would round to 1.6.

**For your talk with Michael**
- A 20 °C swing moves the reading 5 to 7 mTorr, about the size of his healthy range. His 100 mTorr alarm is much less affected.
- The part is rated only down to -20 °C, and his ports are outdoors in Wisconsin.

**Small choices**
- Heater power at 760 Torr has no min/max of its own. The row points to the tested limits on G at atmosphere instead.
- I removed the title line from the circuit picture, since it carried our internal rev number.
- I checked the pages in LibreOffice, not Word, so give the Word file a quick look before you send it.

Files are in output/:
- SVP-21_datasheet_DS-0021_revA.docx
- SVP-21_datasheet_DS-0021_revA.pdf
