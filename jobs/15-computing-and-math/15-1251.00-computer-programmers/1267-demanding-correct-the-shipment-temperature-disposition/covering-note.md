Thomas,

TempCheck is fixed, and March 1 to June 30 is rerun. I've attached the zipped folder, the corrected dispositions and a two-page note to Bonnie.

**Please get the note to Bonnie today.** The program was holding good product, but it was also releasing product it should have stopped. Ten shipments released on July 6 now come out HOLD or REJECT, and she believes released freight is long delivered. Two are hepatitis B vaccine, now REJECT:
- **TQ-26-0222** (Quifarma) went below freezing.
- **TQ-26-0289** (Andina Vital) is over its exposure budget.

| | July 6 | Corrected |
|---|---|---|
| RELEASE | 27 | 33 |
| HOLD | 15 | 14 |
| REJECT | 9 | 4 |

- **Stopped freight:** 16 of the 24 stopped shipments now clear, and 8 stay stopped.
- **Danielle's trastuzumab:** all four shipments pass, subject to QA sign-off. The carton counts on those shipments don't add up in the WMS, so the note asks Bonnie to have them confirmed first.
- **Olivia's hand check:** three of her four match to the minute. The fourth, TQ-26-0271, stays on HOLD because her sheet took a °F calibration error as °C.
- **How I checked:** I recalculated all 51 shipments with separate code written from the procedure, and every figure agreed. The old program also reproduces the July 6 file exactly.

**Before you drop the folder in**
- **Keep the old folder.** The new ledger replaces the old program entries with one corrected line per shipment. QA's own entries are untouched.
- **Check for newer data.** If anyone has added to the ledger, shipments, calibration or logger files since you sent them, keep those versions and rerun. Do take the new `config.json`.
- **Command line and output columns are unchanged.** The program now also names on screen any logger record it couldn't use. This run names three.
- **Change record:** I left the initials blank on the 1.7 entry in `CHANGES.txt`.

**Still open**
- **TQ-26-0279:** the download from logger ST-40309 isn't in the folder. If Santo Domingo can find it, add it to `logger_files.zip` and rerun.
- **January and February:** those files weren't in the folder, and some of the faults were already there. I'd rerun those months too.
- **Andina Vital's 20-minute dock allowance:** I applied it at every pickup station. Miami only gives the same results for this period, and the note asks Bonnie which she intends.

Files are in output/:
- TempCheck.zip
- dispositions_2026-03-01_to_2026-06-30.csv
- Note_to_Bonnie_TempCheck.docx
