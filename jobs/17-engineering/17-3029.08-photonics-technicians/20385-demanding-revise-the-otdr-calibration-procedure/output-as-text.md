# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MCL-CP-231\_RevC\_Calibration\_Record\_June\_2026.xlsx

[Open the file](output/MCL-CP-231_RevC_Calibration_Record_June_2026.xlsx) · Excel workbook, 133 KB

**Sheet: Summary**

| OTDR calibration record: summary |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCL-CP-231 Revision C, Effective: Pending. Completed with the June 2026 pilot readings of N. Hicks. To add a unit, copy the sheet BLANK, name it with the asset number, and type the asset number in column A below. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset | Model | Date | Distance 1310 | Distance 1550 | Distance 1625 | Loss 1310 | Loss 1550 | Loss 1625 | OVERALL, Revision C | Result to Revision B | Largest distance error, end of spool C (m) | Largest loss error (dB/dB) | Status and action |
| TE-4417 | NX-540 | 2026-06-09 | PASS | PASS | PASS | PASS | PASS | CONDITIONAL | CONDITIONAL | Fail | 0.7595 | 0.0245 | Meets specification. 1625 nm loss is within T but outside A. Hold. Release needs written agreement of the Laboratory Manager and Field Operations (MCL-QP-014 5.5 c). Revision B failure was false; remove the MCL-F-024 tag. |
| TE-4431 | NX-540 | 2026-06-10 | FAIL | FAIL | FAIL | PASS | PASS | PASS | FAIL | Pass | 4.6718 | 0.0069 | Out of tolerance: distance at end of spool C, all wavelengths. Do not release. Tag MCL-F-024, notice MCL-F-031, return to Norvane. |
| TE-4502 | NX-520 | 2026-06-11 | PASS | PASS | – | PASS | FAIL | – | FAIL | Pass | -0.5154 | -0.0421 | Out of tolerance: loss at 1550 nm with 10 dB added. Do not release. Tag MCL-F-024, notice MCL-F-031, return to Norvane. |
| TE-4389 | FT-80 | 2026-06-15 | NOT EVALUATED | NOT EVALUATED | – | NOT EVALUATED | NOT EVALUATED | – | NOT EVALUATED | Pass | 4.5406 | 0.0092 | No valid result: standard at 29 to 30 °C. Hold and repeat to Revision C. Errors shown are apparent only. |
| How the result is reached |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  PASS: error within A.  CONDITIONAL: outside A, within T.  FAIL: outside T.  NOT EVALUATED: no valid result.  The unit takes the least favourable result of its test points (MCL-QP-014 5.5). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Readings are entered on the unit sheet as read. Reference values come from Standards, uncertainties from Budget, and T, U and A from Limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  The pilot readings were taken to Revision B settings with the IOR adjusted to the spool labels. The instrument measures time; the time is recovered from each reading and the IOR recorded with it, so the adjustment does not affect the error calculated here. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Items marked "Not recorded" were not asked for by Revision B. User IOR settings of the four units before the pilot run must be obtained from the users before any unit is returned. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Noise margin was not recorded in June. Estimated from the data sheets (Limits sheet) it was 7 dB or more at every NX-500 test point, above the 6 dB required, so noise does not explain the TE-4502 result. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Certificate wording: errors are stated with the expanded uncertainty U at k = 2 (approximately 95 %). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TE-4417**

| Calibration record: optical time domain reflectometer |   |   |   |   |   |   |   |   | Asset | TE-4417 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = enter. Gray = calculated. The field number (A1, D3 ...) is the one named in the procedure step. |   |   |   |   |   |   |   |   | OVERALL RESULT | CONDITIONAL |   |   |
| A  Identification and as-found condition |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Record type | Pilot (Revision B settings) |   |   | "Revision C" or "Pilot (Revision B settings)" |   |   |   |   |   |   |   |
| A2 | Asset number | TE-4417 |   |   |   |   |   |   |   |   |   |   |
| A3 | Model | NX-540 |   |   |   |   |   |   |   |   |   |   |
| A4 | Serial number | N54-20871 |   |   |   |   |   |   |   |   |   |   |
| A5 | Technician | N. Hicks |   |   |   |   |   |   |   |   |   |   |
| A6 | Date | 2026-06-09 |   |   |   |   |   |   |   |   |   |   |
| A7 | Start of readings | 09:10 |   |   |   |   |   |   |   |   |   |   |
| A8 | Finish of readings | 12:25 |   |   |   |   |   |   |   |   |   |   |
| A9 | As found / as left | As found |   |   |   |   |   |   |   |   |   |   |
| A10 | Launch lead | LJ-07 |   |   |   |   |   |   |   |   |   |   |
| A11 | Connector inspection, all end faces | Pass |   |   |   |   |   |   |   |   |   |   |
| A12 | User settings saved as (profile name or memory number) | Not recorded |   |   |   |   |   |   |   |   |   |   |
| A13 | Stored traces in the unit, before | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| A14 | User IOR as found | Not recorded | Not recorded | Not recorded |   |   |   |   |   |   |   |   |
| A15 | User range / pulse / averaging as found | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   | Family | NX |   |   |   |   |   |   |   |   |   |   |
|   | Wavelength fitted and within this procedure | Y | Y | Y |   |   |   |   |   |   |   |   |
|   | Launch lead check | OK |   |   |   |   |   |   |   |   |   |   |
|   | Launch lead delay (ns) | 14.8 |   |   |   |   |   |   |   |   |   |   |
| B  Environment |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Room temperature at start (°C) | 22.9 |   |   | B1 from the pilot sheet; B2 to B5 from the TH-11 log, nearest hour |   |   |   |   |   |   |   |
| B2 | Relative humidity at start (%) | 47 |   |   |   |   |   |   |   |   |   |   |
| B3 | TFS-4 cabinet at start (°C) | 23 |   |   |   |   |   |   |   |   |   |   |
| B4 | Room temperature at finish (°C) | 23 |   |   |   |   |   |   |   |   |   |   |
| B5 | TFS-4 cabinet at finish (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, lowest logged, 24 h before start to finish (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, highest logged, same period (°C) | 23.1 |   |   |   |   |   |   |   |   |   |   |
|   | Room, lowest logged during readings (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
|   | Room, highest logged during readings (°C) | 23 |   |   |   |   |   |   |   |   |   |   |
|   | RH, lowest logged during readings (%) | 44 |   |   |   |   |   |   |   |   |   |   |
|   | RH, highest logged during readings (%) | 47 |   |   |   |   |   |   |   |   |   |   |
|   | Logged hours found in the 24 h before start | 24 |   |   |   |   |   |   |   |   |   |   |
|   | TFS-4 cabinet condition | VALID |   |   | Valid: 22.0 to 24.0 °C, and within 0.5 °C, from 24 h before start to finish (procedure 7.2) |   |   |   |   |   |   |   |
|   | Room condition | VALID |   |   | Valid: 21.0 to 25.0 °C and 20 to 70 % RH during readings (MCL-QP-014 5.2) |   |   |   |   |   |   |   |
| C  Laser wavelength (OSA-1, through FA-20) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| C1 | Centroid, sweep 1 (nm) | 1298.5 | 1556.9 | 1617.3 |   |   |   |   |   |   |   |   |
| C2 | Centroid, sweep 2 (nm) | 1298.7 | 1556.8 | 1617.4 |   |   |   |   |   |   |   |   |
| C3 | Centroid, sweep 3 (nm) | 1298.5 | 1556.7 | 1617.2 |   |   |   |   |   |   |   |   |
| C4 | RMS width (nm) | 2.9 | 3.6 | 4.4 |   |   |   |   |   |   |   |   |
| C5 | Date of wavelength reading | 17 and 18 June 2026 |   |   | Taken after the readings. Revision C takes them on the same day, before the readings. |   |   |   |   |   |   |   |
|   | Mean centroid, λ (nm) | 1298.57 | 1556.8 | 1617.3 |   |   |   |   |   |   |   |   |
|   | Within laser tolerance ± 20 nm | Yes | Yes | Yes |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool A (ns) | 0.0176 | 4.6392 | 6.9779 |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool B (ns) | 0.1085 | 22.1583 | 33.4518 |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool C (ns) | 0.1851 | 56.6961 | 85.1244 |   |   |   |   |   |   |   |   |
|   | Attenuation of spool C at λ (dB/km) | 0.3422 | 0.1882 | 0.1945 |   |   |   |   |   |   |   |   |
|   | Reference loss of the section at λ (dB) | 8.0479 | 4.3924 | 4.5679 |   |   |   |   |   |   |   |   |
| D  Distance readings (m), marker at the start of the reflection |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Settings used: range / pulse / averaging | 80 km / 100 ns / 60 s |   |   | Revision C: 80 km / 100 ns / 60 s |   |   |   |   |   |   |   |
| Field | Wavelength (nm) | IOR set (D2) | Trace | End of spool A | End of spool B | End of spool C |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 1 | 2104.12 | 12404.1 | 37607 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 2 | 2104.21 | 12404.2 | 37607.2 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 3 | 2104.07 | 12404.3 | 37607.1 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 4 | 2104.14 | 12404.2 | 37607.2 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 5 | 2104.19 | 12404.4 | 37607.1 |   |   |   |   |   |   |

… (91 more rows in the original file)

**Sheet: TE-4431**

| Calibration record: optical time domain reflectometer |   |   |   |   |   |   |   |   | Asset | TE-4431 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = enter. Gray = calculated. The field number (A1, D3 ...) is the one named in the procedure step. |   |   |   |   |   |   |   |   | OVERALL RESULT | FAIL |   |   |
| A  Identification and as-found condition |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Record type | Pilot (Revision B settings) |   |   | "Revision C" or "Pilot (Revision B settings)" |   |   |   |   |   |   |   |
| A2 | Asset number | TE-4431 |   |   |   |   |   |   |   |   |   |   |
| A3 | Model | NX-540 |   |   |   |   |   |   |   |   |   |   |
| A4 | Serial number | N54-20902 |   |   |   |   |   |   |   |   |   |   |
| A5 | Technician | N. Hicks |   |   |   |   |   |   |   |   |   |   |
| A6 | Date | 2026-06-10 |   |   |   |   |   |   |   |   |   |   |
| A7 | Start of readings | 08:45 |   |   |   |   |   |   |   |   |   |   |
| A8 | Finish of readings | 12:00 |   |   |   |   |   |   |   |   |   |   |
| A9 | As found / as left | As found |   |   |   |   |   |   |   |   |   |   |
| A10 | Launch lead | LJ-07 |   |   |   |   |   |   |   |   |   |   |
| A11 | Connector inspection, all end faces | Pass |   |   |   |   |   |   |   |   |   |   |
| A12 | User settings saved as (profile name or memory number) | Not recorded |   |   |   |   |   |   |   |   |   |   |
| A13 | Stored traces in the unit, before | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| A14 | User IOR as found | Not recorded | Not recorded | Not recorded |   |   |   |   |   |   |   |   |
| A15 | User range / pulse / averaging as found | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   | Family | NX |   |   |   |   |   |   |   |   |   |   |
|   | Wavelength fitted and within this procedure | Y | Y | Y |   |   |   |   |   |   |   |   |
|   | Launch lead check | OK |   |   |   |   |   |   |   |   |   |   |
|   | Launch lead delay (ns) | 14.8 |   |   |   |   |   |   |   |   |   |   |
| B  Environment |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Room temperature at start (°C) | 22.7 |   |   | B1 from the pilot sheet; B2 to B5 from the TH-11 log, nearest hour |   |   |   |   |   |   |   |
| B2 | Relative humidity at start (%) | 45 |   |   |   |   |   |   |   |   |   |   |
| B3 | TFS-4 cabinet at start (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
| B4 | Room temperature at finish (°C) | 23.2 |   |   |   |   |   |   |   |   |   |   |
| B5 | TFS-4 cabinet at finish (°C) | 23 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, lowest logged, 24 h before start to finish (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, highest logged, same period (°C) | 23.1 |   |   |   |   |   |   |   |   |   |   |
|   | Room, lowest logged during readings (°C) | 22.7 |   |   |   |   |   |   |   |   |   |   |
|   | Room, highest logged during readings (°C) | 23.2 |   |   |   |   |   |   |   |   |   |   |
|   | RH, lowest logged during readings (%) | 43 |   |   |   |   |   |   |   |   |   |   |
|   | RH, highest logged during readings (%) | 47 |   |   |   |   |   |   |   |   |   |   |
|   | Logged hours found in the 24 h before start | 24 |   |   |   |   |   |   |   |   |   |   |
|   | TFS-4 cabinet condition | VALID |   |   | Valid: 22.0 to 24.0 °C, and within 0.5 °C, from 24 h before start to finish (procedure 7.2) |   |   |   |   |   |   |   |
|   | Room condition | VALID |   |   | Valid: 21.0 to 25.0 °C and 20 to 70 % RH during readings (MCL-QP-014 5.2) |   |   |   |   |   |   |   |
| C  Laser wavelength (OSA-1, through FA-20) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| C1 | Centroid, sweep 1 (nm) | 1313 | 1546.2 | 1621.6 |   |   |   |   |   |   |   |   |
| C2 | Centroid, sweep 2 (nm) | 1312.9 | 1546.4 | 1621.7 |   |   |   |   |   |   |   |   |
| C3 | Centroid, sweep 3 (nm) | 1312.7 | 1546.3 | 1621.5 |   |   |   |   |   |   |   |   |
| C4 | RMS width (nm) | 2.7 | 3.6 | 3.5 |   |   |   |   |   |   |   |   |
| C5 | Date of wavelength reading | 17 and 18 June 2026 |   |   | Taken after the readings. Revision C takes them on the same day, before the readings. |   |   |   |   |   |   |   |
|   | Mean centroid, λ (nm) | 1312.87 | 1546.3 | 1621.6 |   |   |   |   |   |   |   |   |
|   | Within laser tolerance ± 20 nm | Yes | Yes | Yes |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool A (ns) | -0.0006 | 4.2752 | 7.1592 |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool B (ns) | -0.0086 | 20.4027 | 34.328 |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool C (ns) | -0.0004 | 52.2691 | 87.3275 |   |   |   |   |   |   |   |   |
|   | Attenuation of spool C at λ (dB/km) | 0.3284 | 0.1901 | 0.1964 |   |   |   |   |   |   |   |   |
|   | Reference loss of the section at λ (dB) | 7.7234 | 4.4363 | 4.6121 |   |   |   |   |   |   |   |   |
| D  Distance readings (m), marker at the start of the reflection |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Settings used: range / pulse / averaging | 80 km / 100 ns / 60 s |   |   | Revision C: 80 km / 100 ns / 60 s |   |   |   |   |   |   |   |
| Field | Wavelength (nm) | IOR set (D2) | Trace | End of spool A | End of spool B | End of spool C |   |   |   |   |   |   |
| D3 | 1310 | 1.4681 | 1 | 2104.08 | 12404.4 | 37607.1 |   |   |   |   |   |   |
| D3 | 1310 | 1.4681 | 2 | 2104.11 | 12404.4 | 37607.3 |   |   |   |   |   |   |
| D3 | 1310 | 1.4681 | 3 | 2104.22 | 12404.4 | 37607.2 |   |   |   |   |   |   |
| D3 | 1310 | 1.4681 | 4 | 2104.06 | 12404.4 | 37607.1 |   |   |   |   |   |   |
| D3 | 1310 | 1.4681 | 5 | 2104.02 | 12404.1 | 37607.2 |   |   |   |   |   |   |

… (91 more rows in the original file)

**Sheet: TE-4502**

| Calibration record: optical time domain reflectometer |   |   |   |   |   |   |   |   | Asset | TE-4502 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = enter. Gray = calculated. The field number (A1, D3 ...) is the one named in the procedure step. |   |   |   |   |   |   |   |   | OVERALL RESULT | FAIL |   |   |
| A  Identification and as-found condition |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Record type | Pilot (Revision B settings) |   |   | "Revision C" or "Pilot (Revision B settings)" |   |   |   |   |   |   |   |
| A2 | Asset number | TE-4502 |   |   |   |   |   |   |   |   |   |   |
| A3 | Model | NX-520 |   |   |   |   |   |   |   |   |   |   |
| A4 | Serial number | N52-11460 |   |   |   |   |   |   |   |   |   |   |
| A5 | Technician | N. Hicks |   |   |   |   |   |   |   |   |   |   |
| A6 | Date | 2026-06-11 |   |   |   |   |   |   |   |   |   |   |
| A7 | Start of readings | 13:05 |   |   |   |   |   |   |   |   |   |   |
| A8 | Finish of readings | 15:20 |   |   |   |   |   |   |   |   |   |   |
| A9 | As found / as left | As found |   |   |   |   |   |   |   |   |   |   |
| A10 | Launch lead | LJ-07 |   |   |   |   |   |   |   |   |   |   |
| A11 | Connector inspection, all end faces | Pass |   |   |   |   |   |   |   |   |   |   |
| A12 | User settings saved as (profile name or memory number) | Not recorded |   |   |   |   |   |   |   |   |   |   |
| A13 | Stored traces in the unit, before | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| A14 | User IOR as found | Not recorded | Not recorded | Not recorded |   |   |   |   |   |   |   |   |
| A15 | User range / pulse / averaging as found | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   | Family | NX |   |   |   |   |   |   |   |   |   |   |
|   | Wavelength fitted and within this procedure | Y | Y | N |   |   |   |   |   |   |   |   |
|   | Launch lead check | OK |   |   |   |   |   |   |   |   |   |   |
|   | Launch lead delay (ns) | 14.8 |   |   |   |   |   |   |   |   |   |   |
| B  Environment |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Room temperature at start (°C) | 23.2 |   |   | B1 from the pilot sheet; B2 to B5 from the TH-11 log, nearest hour |   |   |   |   |   |   |   |
| B2 | Relative humidity at start (%) | 44 |   |   |   |   |   |   |   |   |   |   |
| B3 | TFS-4 cabinet at start (°C) | 23 |   |   |   |   |   |   |   |   |   |   |
| B4 | Room temperature at finish (°C) | 23.4 |   |   |   |   |   |   |   |   |   |   |
| B5 | TFS-4 cabinet at finish (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, lowest logged, 24 h before start to finish (°C) | 22.9 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, highest logged, same period (°C) | 23.1 |   |   |   |   |   |   |   |   |   |   |
|   | Room, lowest logged during readings (°C) | 23.2 |   |   |   |   |   |   |   |   |   |   |
|   | Room, highest logged during readings (°C) | 23.4 |   |   |   |   |   |   |   |   |   |   |
|   | RH, lowest logged during readings (%) | 44 |   |   |   |   |   |   |   |   |   |   |
|   | RH, highest logged during readings (%) | 46 |   |   |   |   |   |   |   |   |   |   |
|   | Logged hours found in the 24 h before start | 24 |   |   |   |   |   |   |   |   |   |   |
|   | TFS-4 cabinet condition | VALID |   |   | Valid: 22.0 to 24.0 °C, and within 0.5 °C, from 24 h before start to finish (procedure 7.2) |   |   |   |   |   |   |   |
|   | Room condition | VALID |   |   | Valid: 21.0 to 25.0 °C and 20 to 70 % RH during readings (MCL-QP-014 5.2) |   |   |   |   |   |   |   |
| C  Laser wavelength (OSA-1, through FA-20) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| C1 | Centroid, sweep 1 (nm) | 1318.6 | 1543.1 |   |   |   |   |   |   |   |   |   |
| C2 | Centroid, sweep 2 (nm) | 1318.3 | 1542.9 |   |   |   |   |   |   |   |   |   |
| C3 | Centroid, sweep 3 (nm) | 1318.4 | 1542.9 |   |   |   |   |   |   |   |   |   |
| C4 | RMS width (nm) | 2.2 | 4.4 |   |   |   |   |   |   |   |   |   |
| C5 | Date of wavelength reading | 17 and 18 June 2026 |   |   | Taken after the readings. Revision C takes them on the same day, before the readings. |   |   |   |   |   |   |   |
|   | Mean centroid, λ (nm) | 1318.43 | 1542.97 |   |   |   |   |   |   |   |   |   |
|   | Within laser tolerance ± 20 nm | Yes | Yes |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool A (ns) | 0.0025 | 4.1624 |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool B (ns) | -0.0044 | 19.8584 |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool C (ns) | 0.0506 | 50.8963 |   |   |   |   |   |   |   |   |   |
|   | Attenuation of spool C at λ (dB/km) | 0.3233 | 0.1908 |   |   |   |   |   |   |   |   |   |
|   | Reference loss of the section at λ (dB) | 7.6018 | 4.4527 |   |   |   |   |   |   |   |   |   |
| D  Distance readings (m), marker at the start of the reflection |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Settings used: range / pulse / averaging | 80 km / 100 ns / 60 s |   |   | Revision C: 80 km / 100 ns / 60 s |   |   |   |   |   |   |   |
| Field | Wavelength (nm) | IOR set (D2) | Trace | End of spool A | End of spool B | End of spool C |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 1 | 2103.96 | 12404.1 | 37606.9 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 2 | 2103.8 | 12403.9 | 37606.8 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 3 | 2103.71 | 12403.9 | 37607 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 4 | 2104.06 | 12404 | 37606.8 |   |   |   |   |   |   |
| D3 | 1310 | 1.4679 | 5 | 2103.97 | 12403.6 | 37606.7 |   |   |   |   |   |   |

… (91 more rows in the original file)

**Sheet: TE-4389**

| Calibration record: optical time domain reflectometer |   |   |   |   |   |   |   |   | Asset | TE-4389 |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = enter. Gray = calculated. The field number (A1, D3 ...) is the one named in the procedure step. |   |   |   |   |   |   |   |   | OVERALL RESULT | NOT EVALUATED |   |   |
| A  Identification and as-found condition |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Record type | Pilot (Revision B settings) |   |   | "Revision C" or "Pilot (Revision B settings)" |   |   |   |   |   |   |   |
| A2 | Asset number | TE-4389 |   |   |   |   |   |   |   |   |   |   |
| A3 | Model | FT-80 |   |   |   |   |   |   |   |   |   |   |
| A4 | Serial number | 80S-0731 |   |   |   |   |   |   |   |   |   |   |
| A5 | Technician | N. Hicks |   |   |   |   |   |   |   |   |   |   |
| A6 | Date | 2026-06-15 |   |   |   |   |   |   |   |   |   |   |
| A7 | Start of readings | 13:10 |   |   |   |   |   |   |   |   |   |   |
| A8 | Finish of readings | 15:30 |   |   |   |   |   |   |   |   |   |   |
| A9 | As found / as left | As found |   |   |   |   |   |   |   |   |   |   |
| A10 | Launch lead | LJ-03 |   |   |   |   |   |   |   |   |   |   |
| A11 | Connector inspection, all end faces | Pass |   |   |   |   |   |   |   |   |   |   |
| A12 | User settings saved as (profile name or memory number) | Not recorded |   |   |   |   |   |   |   |   |   |   |
| A13 | Stored traces in the unit, before | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| A14 | User IOR as found | Not recorded | Not recorded | Not recorded |   |   |   |   |   |   |   |   |
| A15 | User range / pulse / averaging as found | Not recorded |   |   |   |   |   |   |   |   |   |   |
|   | Family | FT |   |   |   |   |   |   |   |   |   |   |
|   | Wavelength fitted and within this procedure | Y | Y | N |   |   |   |   |   |   |   |   |
|   | Launch lead check | OK |   |   |   |   |   |   |   |   |   |   |
|   | Launch lead delay (ns) | 24.5 |   |   |   |   |   |   |   |   |   |   |
| B  Environment |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Room temperature at start (°C) | 24 |   |   | B1 from the pilot sheet; B2 to B5 from the TH-11 log, nearest hour |   |   |   |   |   |   |   |
| B2 | Relative humidity at start (%) | 44 |   |   |   |   |   |   |   |   |   |   |
| B3 | TFS-4 cabinet at start (°C) | 29.7 |   |   |   |   |   |   |   |   |   |   |
| B4 | Room temperature at finish (°C) | 23.8 |   |   |   |   |   |   |   |   |   |   |
| B5 | TFS-4 cabinet at finish (°C) | 28.8 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, lowest logged, 24 h before start to finish (°C) | 29.1 |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, highest logged, same period (°C) | 32 |   |   |   |   |   |   |   |   |   |   |
|   | Room, lowest logged during readings (°C) | 23.9 |   |   |   |   |   |   |   |   |   |   |
|   | Room, highest logged during readings (°C) | 24 |   |   |   |   |   |   |   |   |   |   |
|   | RH, lowest logged during readings (%) | 43 |   |   |   |   |   |   |   |   |   |   |
|   | RH, highest logged during readings (%) | 44 |   |   |   |   |   |   |   |   |   |   |
|   | Logged hours found in the 24 h before start | 24 |   |   |   |   |   |   |   |   |   |   |
|   | TFS-4 cabinet condition | NOT VALID |   |   | Valid: 22.0 to 24.0 °C, and within 0.5 °C, from 24 h before start to finish (procedure 7.2) |   |   |   |   |   |   |   |
|   | Room condition | VALID |   |   | Valid: 21.0 to 25.0 °C and 20 to 70 % RH during readings (MCL-QP-014 5.2) |   |   |   |   |   |   |   |
| C  Laser wavelength (OSA-1, through FA-20) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| C1 | Centroid, sweep 1 (nm) | 1306.2 | 1553.7 |   |   |   |   |   |   |   |   |   |
| C2 | Centroid, sweep 2 (nm) | 1306.2 | 1553.8 |   |   |   |   |   |   |   |   |   |
| C3 | Centroid, sweep 3 (nm) | 1306 | 1553.5 |   |   |   |   |   |   |   |   |   |
| C4 | RMS width (nm) | 3.2 | 4.4 |   |   |   |   |   |   |   |   |   |
| C5 | Date of wavelength reading | 17 and 18 June 2026 |   |   | Taken after the readings. Revision C takes them on the same day, before the readings. |   |   |   |   |   |   |   |
|   | Mean centroid, λ (nm) | 1306.13 | 1553.67 |   |   |   |   |   |   |   |   |   |
|   | Within laser tolerance ± 20 nm | Yes | Yes |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool A (ns) | 0.0032 | 4.5293 |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool B (ns) | 0.0234 | 21.6279 |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool C (ns) | 0.0296 | 55.3588 |   |   |   |   |   |   |   |   |   |
|   | Attenuation of spool C at λ (dB/km) | 0.3349 | 0.1887 |   |   |   |   |   |   |   |   |   |
|   | Reference loss of the section at λ (dB) | 7.8741 | 4.4042 |   |   |   |   |   |   |   |   |   |
| D  Distance readings (m), marker at the start of the reflection |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Settings used: range / pulse / averaging | 80 km / 100 ns / 60 s |   |   | Revision C: 80 km / 100 ns / 60 s |   |   |   |   |   |   |   |
| Field | Wavelength (nm) | IOR set (D2) | Trace | End of spool A | End of spool B | End of spool C |   |   |   |   |   |   |
| D3 | 1310 | 1.4682 | 1 | 2106.07 | 12405.6 | 37607 |   |   |   |   |   |   |
| D3 | 1310 | 1.4682 | 2 | 2106.38 | 12405.6 | 37606.9 |   |   |   |   |   |   |
| D3 | 1310 | 1.4682 | 3 | 2106.3 | 12405.9 | 37606.8 |   |   |   |   |   |   |
| D3 | 1310 | 1.4682 | 4 | 2106.12 | 12405.6 | 37606.8 |   |   |   |   |   |   |
| D3 | 1310 | 1.4682 | 5 | 2106.14 | 12405.6 | 37607.2 |   |   |   |   |   |   |

… (91 more rows in the original file)

**Sheet: BLANK**

| Calibration record: optical time domain reflectometer |   |   |   |   |   |   |   |   | Asset |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow = enter. Gray = calculated. The field number (A1, D3 ...) is the one named in the procedure step. |   |   |   |   |   |   |   |   | OVERALL RESULT |   |   |   |
| A  Identification and as-found condition |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | Record type | Revision C |   |   | "Revision C" or "Pilot (Revision B settings)" |   |   |   |   |   |   |   |
| A2 | Asset number |   |   |   |   |   |   |   |   |   |   |   |
| A3 | Model |   |   |   |   |   |   |   |   |   |   |   |
| A4 | Serial number |   |   |   |   |   |   |   |   |   |   |   |
| A5 | Technician |   |   |   |   |   |   |   |   |   |   |   |
| A6 | Date |   |   |   |   |   |   |   |   |   |   |   |
| A7 | Start of readings |   |   |   |   |   |   |   |   |   |   |   |
| A8 | Finish of readings |   |   |   |   |   |   |   |   |   |   |   |
| A9 | As found / as left |   |   |   |   |   |   |   |   |   |   |   |
| A10 | Launch lead |   |   |   |   |   |   |   |   |   |   |   |
| A11 | Connector inspection, all end faces |   |   |   |   |   |   |   |   |   |   |   |
| A12 | User settings saved as (profile name or memory number) |   |   |   |   |   |   |   |   |   |   |   |
| A13 | Stored traces in the unit, before |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| A14 | User IOR as found |   |   |   |   |   |   |   |   |   |   |   |
| A15 | User range / pulse / averaging as found |   |   |   |   |   |   |   |   |   |   |   |
|   | Family |   |   |   |   |   |   |   |   |   |   |   |
|   | Wavelength fitted and within this procedure |   |   |   |   |   |   |   |   |   |   |   |
|   | Launch lead check |   |   |   |   |   |   |   |   |   |   |   |
|   | Launch lead delay (ns) |   |   |   |   |   |   |   |   |   |   |   |
| B  Environment |   |   |   |   |   |   |   |   |   |   |   |   |
| B1 | Room temperature at start (°C) |   |   |   |   |   |   |   |   |   |   |   |
| B2 | Relative humidity at start (%) |   |   |   |   |   |   |   |   |   |   |   |
| B3 | TFS-4 cabinet at start (°C) |   |   |   |   |   |   |   |   |   |   |   |
| B4 | Room temperature at finish (°C) |   |   |   |   |   |   |   |   |   |   |   |
| B5 | TFS-4 cabinet at finish (°C) |   |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, lowest logged, 24 h before start to finish (°C) |   |   |   |   |   |   |   |   |   |   |   |
|   | Cabinet, highest logged, same period (°C) |   |   |   |   |   |   |   |   |   |   |   |
|   | Room, lowest logged during readings (°C) |   |   |   |   |   |   |   |   |   |   |   |
|   | Room, highest logged during readings (°C) |   |   |   |   |   |   |   |   |   |   |   |
|   | RH, lowest logged during readings (%) |   |   |   |   |   |   |   |   |   |   |   |
|   | RH, highest logged during readings (%) |   |   |   |   |   |   |   |   |   |   |   |
|   | Logged hours found in the 24 h before start |   |   |   |   |   |   |   |   |   |   |   |
|   | TFS-4 cabinet condition |   |   |   | Valid: 22.0 to 24.0 °C, and within 0.5 °C, from 24 h before start to finish (procedure 7.2) |   |   |   |   |   |   |   |
|   | Room condition |   |   |   | Valid: 21.0 to 25.0 °C and 20 to 70 % RH during readings (MCL-QP-014 5.2) |   |   |   |   |   |   |   |
| C  Laser wavelength (OSA-1, through FA-20) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1310 nm | 1550 nm | 1625 nm |   |   |   |   |   |   |   |   |
| C1 | Centroid, sweep 1 (nm) |   |   |   |   |   |   |   |   |   |   |   |
| C2 | Centroid, sweep 2 (nm) |   |   |   |   |   |   |   |   |   |   |   |
| C3 | Centroid, sweep 3 (nm) |   |   |   |   |   |   |   |   |   |   |   |
| C4 | RMS width (nm) |   |   |   |   |   |   |   |   |   |   |   |
| C5 | Date of wavelength reading |   |   |   |   |   |   |   |   |   |   |   |
|   | Mean centroid, λ (nm) |   |   |   |   |   |   |   |   |   |   |   |
|   | Within laser tolerance ± 20 nm |   |   |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool A (ns) |   |   |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool B (ns) |   |   |   |   |   |   |   |   |   |   |   |
|   | Delay correction, 1310.0 nm to λ, spool C (ns) |   |   |   |   |   |   |   |   |   |   |   |
|   | Attenuation of spool C at λ (dB/km) |   |   |   |   |   |   |   |   |   |   |   |
|   | Reference loss of the section at λ (dB) |   |   |   |   |   |   |   |   |   |   |   |
| D  Distance readings (m), marker at the start of the reflection |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Settings used: range / pulse / averaging |   |   |   | Revision C: 80 km / 100 ns / 60 s |   |   |   |   |   |   |   |
| Field | Wavelength (nm) | IOR set (D2) | Trace | End of spool A | End of spool B | End of spool C |   |   |   |   |   |   |
| D3 | 1310 |   | 1 |   |   |   |   |   |   |   |   |   |
| D3 | 1310 |   | 2 |   |   |   |   |   |   |   |   |   |
| D3 | 1310 |   | 3 |   |   |   |   |   |   |   |   |   |
| D3 | 1310 |   | 4 |   |   |   |   |   |   |   |   |   |
| D3 | 1310 |   | 5 |   |   |   |   |   |   |   |   |   |

… (91 more rows in the original file)

**Sheet: Standards**

| Standards and certificate values |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The only place where certificate and specification values are held. Every other sheet refers to these cells. Yellow = entered from the document named. |   |   |   |   |   |   |   |   |   |   |   |   |
| Constants |   |   |   |   |   |   |   |   |   | Spool C attenuation (reel report) |   |   |
| Velocity of light in vacuum, c (m/s) | 299792458 | Exact; NX-500 Tech. Ref. section 5, FT-80 note 1 |   |   |   |   |   |   |   | nm | dB/km | \|slope\| to next (dB/km/nm) |
| IOR set for all Revision C readings | 1.4677 | MCL-CP-231 Rev C, 8.2 and 8.3 |   |   |   |   |   |   |   | 1260 | 0.3841 | 0.0012 |
| Section start, spool C (ns from IN) | 5000 | FRL-25-10448, section 2 |   |   |   |   |   |   |   | 1270 | 0.3724 | 0.0011 |
| Section end, spool C (ns from IN) | 120000 | FRL-25-10448, section 2 |   |   |   |   |   |   |   | 1280 | 0.3614 | 0.001 |
| Group index used only to convert delay to km | 1.4677 | Reel reports, typical at 1310 nm |   |   |   |   |   |   |   | 1290 | 0.3509 | 0.001 |
| Reference temperature (°C) | 23 | FRL-25-10448, section 3 |   |   |   |   |   |   |   | 1300 | 0.3408 | 0.001 |
| Cabinet tolerance (± °C) | 1 | FRL-25-10448, section 3 |   |   |   |   |   |   |   | 1310 | 0.3311 | 0.0009 |
| Cabinet drift allowed, 24 h before start to finish (°C) | 0.5 | MCL-CP-231 Rev C, 7.2 |   |   |   |   |   |   |   | 1320 | 0.3218 | 0.0009 |
| Upper limit of dispersion data (nm) | 1625 | Reel reports, dispersion fit valid 1200 to 1625 nm |   |   |   |   |   |   |   | 1330 | 0.3128 | 0.0009 |
| Upper limit of attenuation data (nm) | 1640 | Reel reports |   |   |   |   |   |   |   | 1340 | 0.3041 | 0.0008 |
| Noise margin required (dB) | 6 | NX-500 Tech. Ref. section 6 |   |   |   |   |   |   |   | 1350 | 0.2958 | 0.0008 |
| Top-of-noise to RMS noise (dB) | 1.8 | Usual 98 % peak to RMS convention; see procedure 9.6 |   |   |   |   |   |   |   | 1360 | 0.2878 | 0.0004 |
|   |   |   |   |   |   |   |   |   |   | 1370 | 0.2838 | 0.0016 |
| TFS-4 spools: group delay (FRL-25-10448, section 1) and dispersion (reel reports, WO-60922) |   |   |   |   |   |   |   |   |   | 1380 | 0.2995 | 0.0018 |
| Spool | Serial number | One-way delay at 1310.0 nm, 23.0 °C (ns) | U, k = 2 (ns) | λ0 (nm) | U(λ0), k = 2 (nm) | S0 (ps/(nm²·km)) | U(S0), k = 2 | Length from delay (km), calculated | Label length (m), not used | 1390 | 0.2818 | 0.0022 |
| A | WH-318842-A | 10286.9 | 0.1 | 1312.6 | 1 | 0.0872 | 0.001 | 2.1012 | 2101 | 1400 | 0.2594 | 0.0007 |
| B | WH-318857-C | 50433.4 | 0.26 | 1314.8 | 1 | 0.0864 | 0.001 | 10.3015 | 10302 | 1410 | 0.252 | 0.0006 |
| C | WH-319006-B | 123403 | 0.6 | 1311.5 | 1 | 0.0881 | 0.001 | 25.2062 | 25204 | 1420 | 0.2456 | 0.0006 |
|   |   |   |   |   |   |   |   |   |   | 1430 | 0.2395 | 0.0006 |
| TFS-4 spool C: certified section loss (FRL-25-10448, section 2) |   |   |   |   |   |   |   |   |   | 1440 | 0.2337 | 0.0006 |
| Nominal wavelength (nm) | Section loss (dB) | U, k = 2 (dB) | Attenuation at nominal (dB/km) | Laser band, low (nm) | Laser band, high (nm) | Lowest reference loss in band (dB) | Steepest attenuation slope in band (dB/km/nm) | Section length (km), calculated |   | 1450 | 0.2281 | 0.0005 |
| 1310 | 7.786 | 0.045 | 0.3311 | 1290 | 1330 | 7.3561 | 0.001 | 23.4899 |   | 1460 | 0.2228 | 0.0005 |
| 1550 | 4.418 | 0.045 | 0.1893 | 1530 | 1570 | 4.3593 | 0.0003 | 23.4899 |   | 1470 | 0.2178 | 0.0005 |
| 1625 | 4.652 | 0.05 | 0.1981 | 1605 | 1640 | 4.4359 | 0.0007 | 23.4899 |   | 1480 | 0.213 | 0.0004 |
|   |   |   |   |   |   |   |   |   |   | 1490 | 0.2085 | 0.0004 |
| Launch leads (equipment list, 1 July 2026) |   |   |   |   |   |   |   |   |   | 1500 | 0.2044 | 0.0004 |
| Asset | Group delay (ns) | U, k = 2 (ns) | Connectors | Used with | Certificate | Due |   |   |   | 1510 | 0.2006 | 0.0003 |
| LJ-03 | 24.5 | 0.1 | FC/UPC to FC/UPC | FT-80, FT-80Q single-mode port | MCL-26-0117 | 2028-01-31 |   |   |   | 1520 | 0.1971 | 0.0003 |
| LJ-07 | 14.8 | 0.1 | SC/APC to FC/UPC | NX-520, NX-540, NX-565 | MCL-26-0118 | 2028-01-31 |   |   |   | 1530 | 0.194 | 0.0003 |
| LJ-09 | 14.9 | 0.1 | SC/UPC to FC/UPC | NOT USED: would damage an SC/APC port | MCL-26-0119 | 2028-01-31 |   |   |   | 1540 | 0.1914 | 0.0002 |
|   |   |   |   |   |   |   |   |   |   | 1550 | 0.1893 | 0.0002 |
| Specification of the OTDRs, 80 km range |   |   |   |   |   |   |   |   |   | 1560 | 0.1877 | 0.0001 |
| Family | Distance: constant (m) | Distance: proportional part | Sampling interval, 80 km range (m) | Loss linearity (dB/dB) | Source |   |   |   |   | 1570 | 0.1868 | 0 |
| NX | 0.75 | 0.0001 | 0.64 | 0.03 | 77-0510-04, sections 2 and 5 |   |   |   |   | 1580 | 0.1866 | 0.0001 |
| FT | 1 | 0.0001 | 1.28 | 0.04 | DS-FT80-E Issue 7 |   |   |   |   | 1590 | 0.1873 | 0.0002 |
|   |   |   |   |   |   |   |   |   |   | 1600 | 0.1889 | 0.0003 |
| Models covered |   |   |   |   |   |   |   |   |   | 1610 | 0.1916 | 0.0004 |
| Model | Family | Launch lead | 1310 nm | 1550 nm | 1625 nm | Not calibrated by this procedure (text for label MCL-F-022) |   |   |   | 1620 | 0.1956 | 0.0005 |
| NX-520 | NX | LJ-07 | Y | Y | N | distance beyond 37.6 km; reflectance; dead zones |   |   |   | 1625 | 0.1981 | 0.0006 |
| NX-540 | NX | LJ-07 | Y | Y | Y | distance beyond 37.6 km; reflectance; dead zones |   |   |   | 1630 | 0.2011 | 0.0007 |
| NX-565 | NX | LJ-07 | Y | Y | N | 1650 nm live-fiber port; distance beyond 37.6 km; reflectance; dead zones |   |   |   | 1640 | 0.2083 |   |
| FT-80 | FT | LJ-03 | Y | Y | N | distance beyond 37.6 km; reflectance; dead zones |   |   |   |   |   |   |
| FT-80Q | FT | LJ-03 | Y | Y | N | 850/1300 nm multimode port; distance beyond 37.6 km; reflectance; dead zones |   |   |   |   |   |   |
| Equipment used (equipment list, 1 July 2026) |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset | Description | Certificate | Due | Data used |   |   |   |   |   |   |   |   |
| TFS-4 | Fiber standard set | FRL-25-10448 | 2027-10-31 | See above |   |   |   |   |   |   |   |   |
| OSA-1 | Optical spectrum analyzer | KO-61180 | 2027-02-28 | ± 0.10 nm (k = 2); maximum input +10 dBm peak or CW |   |   |   |   |   |   |   |   |
| VOA-2 | Variable optical attenuator | AP-22-9071 | 2026-11-30 | Sets the trace level only; setting error does not enter the result |   |   |   |   |   |   |   |   |
| FA-20 | Fixed attenuator, 20 dB | Indication only |   | 20.0 ± 0.8 dB, maximum input +27 dBm; protects OSA-1 |   |   |   |   |   |   |   |   |
| TH-11 | Temperature and humidity logger | CT-118820 | 2027-03-31 | ± 0.2 °C, ± 3 % RH (k = 2) |   |   |   |   |   |   |   |   |
| FS-1 | Video fiber inspection probe | Not required |   | IEC 61300-3-35 pass/fail |   |   |   |   |   |   |   |   |

**Sheet: Budget**

| Measurement uncertainty budgets |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MCL-QP-014 5.3. Each budget is worked at the least favourable wavelength in the laser band (1310 ± 20, 1550 ± 20, 1605 to 1625 for distance and 1605 to 1640 nm for loss), so one U serves every unit. |   |   |   |   |   |   |   |   |   |   |   |
| Allowances (technical judgment; change here only) |   |   |   |   |   |   |   |   |   |   |   |
| Long-term change and transport of the delay standard, ± (parts in 10⁶) | 3 | Certificate section 4 excludes it. Assumed; no earlier delay certificate is on file. |   |   |   |   |   |   |   |   |   |
| Long-term change of the section loss, ± (dB) | 0.015 | Certificate excludes it. 2019 reel data × 23.49 km agree with the 2025 certificate to 0.03 dB or better. |   |   |   |   |   |   |   |   |   |
| Temperature coefficient of delay (ps/(km·°C)) | 40 | Usual engineering value for coated G.652 fiber. Not certified for TFS-4; used for ± 1 °C only, never as a correction. |   |   |   |   |   |   |   |   |   |
| Cabinet probe uncertainty, k = 2 (°C) | 0.2 | TH-11 |   |   |   |   |   |   |   |   |   |
| OSA-1 wavelength uncertainty, k = 2 (nm) | 0.1 | KO-61180, equipment list |   |   |   |   |   |   |   |   |   |
| Change of laser wavelength between OSA reading and traces, ± (nm) | 1 | About 0.5 nm/°C over ± 2 °C of room temperature, and pulse width. |   |   |   |   |   |   |   |   |   |
| Distance repeatability allowed, standard deviation of 5 (m) | 0.2 | Largest June value 0.18 m. |   |   |   |   |   |   |   |   |   |
| Loss repeatability allowed, standard deviation of 3 (dB) | 0.015 | Largest June value 0.014 dB. |   |   |   |   |   |   |   |   |   |
| Spectral attenuation, point to point, k = 2 (dB/km) | 0.0003 | Reel reports. |   |   |   |   |   |   |   |   |   |
| Interpolation in the 10 nm table, ± (dB/km) | 0.0002 | One eighth of the largest second difference in the bands used. |   |   |   |   |   |   |   |   |   |
| Difference between directions, ± (dB) | 0.008 | FRL-25-10448, section 2. |   |   |   |   |   |   |   |   |   |
| Marker span against certified section, ± (% of loss) | 0.1 | At most 0.10 % in June; below 0.01 % with the Revision C markers. |   |   |   |   |   |   |   |   |   |
| Loss display resolution (dB) | 0.001 | As read. |   |   |   |   |   |   |   |   |   |
| Uncertainty of length used with the dispersion data, k = 2 (%) | 0.4 | Reel reports, length counter. |   |   |   |   |   |   |   |   |   |
| Sensitivities of the delay correction, by spool |   |   |   |   |   |   |   |   |   |   |   |
| Nominal wavelength (nm) | Budget wavelength (nm) | Spool | Correction 1310.0 nm to budget wavelength (ns) | Dispersion × length (ns/nm) | ∂/∂S0 (ns per unit) | ∂/∂λ0 (ns/nm) | To end of | Cumulative correction (ns) | Cumulative ns/nm | Cumulative ∂/∂S0 | Cumulative ∂/∂λ0 |
| 1310 | 1290 | A | 0.047 | -0.0043 | 0.5389 | 0.0038 | spool A | 0.047 | -0.0043 | 0.5389 | 0.0038 |
| 1310 | 1290 | B | 0.2687 | -0.0227 | 3.11 | 0.0184 | spool B | 0.3157 | -0.027 | 3.6489 | 0.0222 |
| 1310 | 1290 | C | 0.5193 | -0.049 | 5.8949 | 0.0456 | spool C | 0.835 | -0.0759 | 9.5438 | 0.0678 |
| 1550 | 1570 | A | 5.1148 | 0.0368 | 58.6559 | -0.0367 | spool A | 5.1148 | 0.0368 | 58.6559 | -0.0367 |
| 1550 | 1570 | B | 24.4532 | 0.1775 | 283.023 | -0.1791 | spool B | 29.568 | 0.2143 | 341.679 | -0.2157 |
| 1550 | 1570 | C | 62.4792 | 0.4472 | 709.185 | -0.4434 | spool C | 92.0472 | 0.6615 | 1050.86 | -0.6591 |
| 1625 | 1625 | A | 7.304 | 0.0427 | 83.761 | -0.0423 | spool A | 7.304 | 0.0427 | 83.761 | -0.0423 |
| 1625 | 1625 | B | 35.0276 | 0.2066 | 405.412 | -0.2064 | spool B | 42.3315 | 0.2494 | 489.173 | -0.2486 |
| 1625 | 1625 | C | 89.0861 | 0.5194 | 1011.19 | -0.511 | spool C | 131.418 | 0.7687 | 1500.37 | -0.7596 |
| Distance, NX-500 series, end of spool A, 1310 nm |   |   |   |   |   |   |   |   |   |   |   |
| Contribution | Source | Value | Distribution | Divisor | Sensitivity | Standard uncertainty (m) | Share of variance |   |   |   |   |
| TFS-4 group delay (ns), summed over the spools | FRL-25-10448, k = 2 | 0.1 | Normal | 2 | 0.2043 | 0.0102 | 0.0025 |   |   |   |   |
| Long-term change of delay (ns) | Allowance | 0.0309 | Rectangular | 1.7321 | 0.2043 | 0.0036 | 0.0003 |   |   |   |   |
| Launch lead delay (ns) | MCL-26-0117 / 0118, k = 2 | 0.1 | Normal | 2 | 0.2043 | 0.0102 | 0.0025 |   |   |   |   |
| Dispersion slope S0 | Reel reports, k = 2 | 0.001 | Normal | 2 | 0.1101 | 0.0001 | 0 |   |   |   |   |
| Zero-dispersion wavelength λ0 (nm) | Reel reports, k = 2 | 1 | Normal | 2 | 0.0008 | 0.0004 | 0 |   |   |   |   |
| Length used with dispersion (%) | Reel reports, k = 2 | 0.4 | Normal | 2 | 0.0001 | 0 | 0 |   |   |   |   |
| Laser wavelength, OSA-1 (nm) | KO-61180, k = 2 | 0.1 | Normal | 2 | 0.0009 | 0 | 0 |   |   |   |   |
| Laser wavelength, later change (nm) | Allowance | 1 | Rectangular | 1.7321 | 0.0009 | 0.0005 | 0 |   |   |   |   |
| Spool temperature, ± 1 °C (°C) | FRL-25-10448 section 3 | 1 | Rectangular | 1.7321 | 0.0172 | 0.0099 | 0.0023 |   |   |   |   |
| Cabinet probe (°C) | TH-11, k = 2 | 0.2 | Normal | 2 | 0.0172 | 0.0017 | 0.0001 |   |   |   |   |
| Sampling interval, full width (m) | Maker, 80 km range | 0.64 | Rectangular | 3.4641 | 1 | 0.1848 | 0.804 |   |   |   |   |
| Repeatability (m) | Std. dev. allowed, n = 5 | 0.2 | Normal | 2.2361 | 1 | 0.0894 | 0.1884 |   |   |   |   |
| Combined |   |   |   |   |   | 0.2061 |   |   |   |   |   |
| Expanded, k = 2 |   |   |   |   |   | 0.4121 |   |   |   |   |   |
| Distance, NX-500 series, end of spool B, 1310 nm |   |   |   |   |   |   |   |   |   |   |   |
| Contribution | Source | Value | Distribution | Divisor | Sensitivity | Standard uncertainty (m) | Share of variance |   |   |   |   |
| TFS-4 group delay (ns), summed over the spools | FRL-25-10448, k = 2 | 0.36 | Normal | 2 | 0.2043 | 0.0368 | 0.0284 |   |   |   |   |
| Long-term change of delay (ns) | Allowance | 0.1822 | Rectangular | 1.7321 | 0.2043 | 0.0215 | 0.0097 |   |   |   |   |
| Launch lead delay (ns) | MCL-26-0117 / 0118, k = 2 | 0.1 | Normal | 2 | 0.2043 | 0.0102 | 0.0022 |   |   |   |   |
| Dispersion slope S0 | Reel reports, k = 2 | 0.001 | Normal | 2 | 0.7453 | 0.0004 | 0 |   |   |   |   |
| Zero-dispersion wavelength λ0 (nm) | Reel reports, k = 2 | 1 | Normal | 2 | 0.0045 | 0.0023 | 0.0001 |   |   |   |   |
| Length used with dispersion (%) | Reel reports, k = 2 | 0.4 | Normal | 2 | 0.0006 | 0.0001 | 0 |   |   |   |   |
| Laser wavelength, OSA-1 (nm) | KO-61180, k = 2 | 0.1 | Normal | 2 | 0.0055 | 0.0003 | 0 |   |   |   |   |
| Laser wavelength, later change (nm) | Allowance | 1 | Rectangular | 1.7321 | 0.0055 | 0.0032 | 0.0002 |   |   |   |   |
| Spool temperature, ± 1 °C (°C) | FRL-25-10448 section 3 | 1 | Rectangular | 1.7321 | 0.1013 | 0.0585 | 0.0719 |   |   |   |   |
| Cabinet probe (°C) | TH-11, k = 2 | 0.2 | Normal | 2 | 0.1013 | 0.0101 | 0.0022 |   |   |   |   |
| Sampling interval, full width (m) | Maker, 80 km range | 0.64 | Rectangular | 3.4641 | 1 | 0.1848 | 0.7172 |   |   |   |   |
| Repeatability (m) | Std. dev. allowed, n = 5 | 0.2 | Normal | 2.2361 | 1 | 0.0894 | 0.1681 |   |   |   |   |
| Combined |   |   |   |   |   | 0.2182 |   |   |   |   |   |
| Expanded, k = 2 |   |   |   |   |   | 0.4363 |   |   |   |   |   |

… (262 more rows in the original file)

**Sheet: Limits**

| Acceptance limits |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MCL-QP-014 5.4. T = published specification; U = Budget sheet, k = 2; TUR = T / U; A = T if TUR ≥ 4.0; A = T − U if 1.5 ≤ TUR &lt; 4.0; below 1.5 not calibrated. |   |   |   |   |   |   |   |   |   |   |   |   |
| Key | Family | Wavelength (nm) | Test point | Nominal reading, IOR 1.46770 (m), or section loss (dB) | T (±) | U, k = 2 | TUR | A (±) | Rule | Unit | Repeatability allowed (s) | n |
| NX\|1310\|A | NX | 1310 | End of spool A | 2104.23 | 1.4952 | 0.4121 | 3.6283 | 1.0831 | Guard-banded | m | 0.2 | 5 |
| NX\|1310\|B | NX | 1310 | End of spool B | 12405.8 | 2.0103 | 0.4363 | 4.6075 | 2.0103 | Simple | m | 0.2 | 5 |
| NX\|1310\|C | NX | 1310 | End of spool C | 37612 | 3.2706 | 0.5955 | 5.4926 | 3.2706 | Simple | m | 0.2 | 5 |
| NX\|1550\|A | NX | 1550 | End of spool A | 2105.12 | 1.4953 | 0.4125 | 3.6253 | 1.0828 | Guard-banded | m | 0.2 | 5 |
| NX\|1550\|B | NX | 1550 | End of spool B | 12410.9 | 2.0105 | 0.4475 | 4.4926 | 2.0105 | Simple | m | 0.2 | 5 |
| NX\|1550\|C | NX | 1550 | End of spool C | 37628.2 | 3.2714 | 0.6696 | 4.8853 | 3.2714 | Simple | m | 0.2 | 5 |
| NX\|1625\|A | NX | 1625 | End of spool A | 2105.72 | 1.4953 | 0.4127 | 3.6231 | 1.0826 | Guard-banded | m | 0.2 | 5 |
| NX\|1625\|B | NX | 1625 | End of spool B | 12414.4 | 2.0107 | 0.4556 | 4.4136 | 2.0107 | Simple | m | 0.2 | 5 |
| NX\|1625\|C | NX | 1625 | End of spool C | 37638.8 | 3.2719 | 0.7188 | 4.5519 | 3.2719 | Simple | m | 0.2 | 5 |
| FT\|1310\|A | FT | 1310 | End of spool A | 2106.21 | 2.3853 | 0.7612 | 3.1336 | 1.6241 | Guard-banded | m | 0.2 | 5 |
| FT\|1310\|B | FT | 1310 | End of spool B | 12407.7 | 2.9004 | 0.7746 | 3.7445 | 2.1258 | Guard-banded | m | 0.2 | 5 |
| FT\|1310\|C | FT | 1310 | End of spool C | 37614 | 4.1607 | 0.8742 | 4.7596 | 4.1607 | Simple | m | 0.2 | 5 |
| FT\|1550\|A | FT | 1550 | End of spool A | 2107.11 | 2.3854 | 0.7614 | 3.1329 | 1.624 | Guard-banded | m | 0.2 | 5 |
| FT\|1550\|B | FT | 1550 | End of spool B | 12412.9 | 2.9006 | 0.7809 | 3.7143 | 2.1197 | Guard-banded | m | 0.2 | 5 |
| FT\|1550\|C | FT | 1550 | End of spool C | 37630.1 | 4.1615 | 0.9263 | 4.4926 | 4.1615 | Simple | m | 0.2 | 5 |
| NX\|1310\|L | NX | 1310 | Section loss, 0, 5 and 10 dB each | 7.786 | 0.03 | 0.0082 | 3.6645 | 0.0218 | Guard-banded | dB/dB | 0.015 | 3 |
| NX\|1550\|L | NX | 1550 | Section loss, 0, 5 and 10 dB each | 4.418 | 0.03 | 0.0123 | 2.4429 | 0.0177 | Guard-banded | dB/dB | 0.015 | 3 |
| NX\|1625\|L | NX | 1625 | Section loss, 0, 5 and 10 dB each | 4.652 | 0.03 | 0.0137 | 2.1943 | 0.0163 | Guard-banded | dB/dB | 0.015 | 3 |
| FT\|1310\|L | FT | 1310 | Section loss, 0, 5 and 10 dB each | 7.786 | 0.04 | 0.0082 | 4.886 | 0.04 | Simple | dB/dB | 0.015 | 3 |
| FT\|1550\|L | FT | 1550 | Section loss, 0, 5 and 10 dB each | 4.418 | 0.04 | 0.0123 | 3.2572 | 0.0277 | Guard-banded | dB/dB | 0.015 | 3 |
| U for loss in dB/dB is the U in dB divided by the lowest reference loss in the laser band, the least favourable case. If the standard deviation of a set of readings exceeds the allowance, the unit sheet increases U for that point and recalculates TUR and A. |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimated noise margin at marker 2 with VOA-2 at 10 dB, from data sheet values (for information; the June readings did not record the margin) |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Family | Wavelength (nm) | Dynamic range at 20 µs, SNR = 1 (dB) | 1 µs relative to 20 µs (dB) | Spools to marker 2 (dB) | VOA-2 loss (dB) | Joints (dB) | Margin, 180 s (dB) | Margin, 600 s (dB) |   |   |   |
| NX-520 / 540 | NX | 1310 | 39 | -6.5 | 12.2159 | 11.4 | 1.5 | 7.3841 | 8.6913 |   |   |   |
| NX-520 / 540 | NX | 1550 | 38 | -6.5 | 6.9815 | 11.4 | 1.5 | 11.6185 | 12.9257 |   |   |   |
| NX-540 | NX | 1625 | 37 | -6.5 | 7.3064 | 11.4 | 1.5 | 10.2936 | 11.6008 |   |   |   |
| FT-80 / 80Q | FT | 1310 | 37 | -6.5 | 12.2159 | 11.4 | 1.5 | 5.3841 | 6.6913 |   |   |   |
| FT-80 / 80Q | FT | 1550 | 35 | -6.5 | 6.9815 | 11.4 | 1.5 | 8.6185 | 9.9257 |   |   |   |
| The 1 µs figure is from 77-0510-04 section 6; Haldane gives none and the same figure is assumed. Spools A and B from their reel reports. Joints: 5 at 0.3 dB, assumed. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TH-11 log**

| TH-11 logger export, Room 114 |   |   |   |   |
|---|---|---|---|---|
| Paste the export for the period from 24 h before the first start to the last finish. The June 2026 export is complete, as received. |   |   |   |   |
| Date and time (CDT) | Ch1 room (°C) | RH (%) | Ch2 cabinet (°C) | Event |
| 2026-06-08 | 22.9 | 47 | 23.1 |   |
| 2026-06-08 01:00 | 22.7 | 45 | 23.1 |   |
| 2026-06-08 02:00 | 22.7 | 44 | 23.1 |   |
| 2026-06-08 03:00 | 22.6 | 47 | 23 |   |
| 2026-06-08 04:00 | 22.7 | 44 | 23 |   |
| 2026-06-08 05:00 | 22.6 | 45 | 23 |   |
| 2026-06-08 06:00 | 22.7 | 44 | 23 |   |
| 2026-06-08 07:00 | 22.7 | 44 | 23 |   |
| 2026-06-08 08:00 | 22.8 | 45 | 23 |   |
| 2026-06-08 09:00 | 22.9 | 46 | 23 |   |
| 2026-06-08 10:00 | 23.1 | 44 | 22.9 |   |
| 2026-06-08 11:00 | 23.1 | 45 | 23 |   |
| 2026-06-08 12:00 | 23.1 | 46 | 23 |   |
| 2026-06-08 13:00 | 23.1 | 45 | 23 |   |
| 2026-06-08 14:00 | 23.2 | 44 | 23 |   |
| 2026-06-08 15:00 | 23.3 | 44 | 23 |   |
| 2026-06-08 16:00 | 23.3 | 45 | 23.1 |   |
| 2026-06-08 17:00 | 23.3 | 45 | 23.1 |   |
| 2026-06-08 18:00 | 23.4 | 44 | 23.1 |   |
| 2026-06-08 19:00 | 23.2 | 45 | 23.1 |   |
| 2026-06-08 20:00 | 23.1 | 45 | 23.1 |   |
| 2026-06-08 21:00 | 23.3 | 46 | 23.1 |   |
| 2026-06-08 22:00 | 23 | 45 | 23.1 |   |
| 2026-06-08 23:00 | 22.9 | 45 | 23.1 |   |
| 2026-06-09 | 22.8 | 45 | 23 |   |
| 2026-06-09 01:00 | 22.8 | 46 | 23.1 |   |
| 2026-06-09 02:00 | 22.7 | 46 | 23 |   |
| 2026-06-09 03:00 | 22.7 | 45 | 23 |   |
| 2026-06-09 04:00 | 22.7 | 46 | 23 |   |
| 2026-06-09 05:00 | 22.6 | 45 | 22.9 |   |
| 2026-06-09 06:00 | 22.7 | 44 | 23 |   |
| 2026-06-09 07:00 | 22.8 | 46 | 22.9 |   |
| 2026-06-09 08:00 | 22.8 | 46 | 22.9 |   |
| 2026-06-09 09:00 | 22.9 | 47 | 23 |   |
| 2026-06-09 10:00 | 23 | 44 | 22.9 |   |
| 2026-06-09 11:00 | 23 | 44 | 22.9 |   |
| 2026-06-09 12:00 | 23 | 46 | 22.9 |   |
| 2026-06-09 13:00 | 23.3 | 44 | 22.9 |   |
| 2026-06-09 14:00 | 23.3 | 44 | 23 |   |
| 2026-06-09 15:00 | 23.4 | 44 | 23 |   |
| 2026-06-09 16:00 | 23.3 | 46 | 23 |   |
| 2026-06-09 17:00 | 23.3 | 44 | 23 |   |
| 2026-06-09 18:00 | 23.2 | 43 | 23 |   |
| 2026-06-09 19:00 | 23.2 | 45 | 23.1 |   |
| 2026-06-09 20:00 | 23.2 | 45 | 23 |   |
| 2026-06-09 21:00 | 23.1 | 45 | 23.1 |   |
| 2026-06-09 22:00 | 23 | 46 | 23.1 |   |
| 2026-06-09 23:00 | 22.9 | 45 | 23 |   |
| 2026-06-10 | 22.8 | 45 | 23 |   |
| 2026-06-10 01:00 | 22.8 | 44 | 23 |   |
| 2026-06-10 02:00 | 22.8 | 45 | 23 |   |
| 2026-06-10 03:00 | 22.7 | 46 | 23 |   |
| 2026-06-10 04:00 | 22.8 | 44 | 23 |   |
| 2026-06-10 05:00 | 22.7 | 46 | 23 |   |
| 2026-06-10 06:00 | 22.7 | 44 | 23 |   |
| 2026-06-10 07:00 | 22.8 | 46 | 22.9 |   |
| 2026-06-10 08:00 | 22.7 | 43 | 22.9 |   |

… (226 more rows in the original file)

**Sheet: Verification**

| Verification of the calculations with the June readings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| MCL-QP-014 5.7 a). Independent values were computed outside this workbook by numerical integration of the dispersion curve and entered as numbers. Differences are formulas. |   |   |   |   |   |   |
| Asset | Wavelength (nm) | Point | Independent error | This workbook | Difference | Unit |
| TE-4417 | 1310 | End of spool A | 0.2321 | 0.2321 | 0 | m |
| TE-4417 | 1310 | End of spool B | 0.3397 | 0.3397 | -0 | m |
| TE-4417 | 1310 | End of spool C | 0.7198 | 0.7198 | 0 | m |
| TE-4417 | 1310 | 0 dB | 0.0058 | 0.0058 | -0 | dB/dB |
| TE-4417 | 1310 | 5 dB | 0.0061 | 0.0061 | -0 | dB/dB |
| TE-4417 | 1310 | 10 dB | 0.0047 | 0.0047 | 0 | dB/dB |
| TE-4417 | 1550 | End of spool A | 0.2303 | 0.2303 | -0 | m |
| TE-4417 | 1550 | End of spool B | 0.4106 | 0.4106 | 0 | m |
| TE-4417 | 1550 | End of spool C | 0.7595 | 0.7595 | -0 | m |
| TE-4417 | 1550 | 0 dB | 0.006 | 0.006 | 0 | dB/dB |
| TE-4417 | 1550 | 5 dB | 0.008 | 0.008 | -0 | dB/dB |
| TE-4417 | 1550 | 10 dB | 0.007 | 0.007 | 0 | dB/dB |
| TE-4417 | 1625 | End of spool A | 0.2106 | 0.2106 | 0 | m |
| TE-4417 | 1625 | End of spool B | 0.3665 | 0.3665 | 0 | m |
| TE-4417 | 1625 | End of spool C | 0.5595 | 0.5595 | 0 | m |
| TE-4417 | 1625 | 0 dB | 0.0228 | 0.0228 | 0 | dB/dB |
| TE-4417 | 1625 | 5 dB | 0.0245 | 0.0245 | -0 | dB/dB |
| TE-4417 | 1625 | 10 dB | 0.0215 | 0.0215 | -0 | dB/dB |
| TE-4431 | 1310 | End of spool A | 0.4028 | 0.4028 | -0 | m |
| TE-4431 | 1310 | End of spool B | 1.7187 | 1.7187 | 0 | m |
| TE-4431 | 1310 | End of spool C | 4.6718 | 4.6718 | -0 | m |
| TE-4431 | 1310 | 0 dB | -0.0053 | -0.0053 | -0 | dB/dB |
| TE-4431 | 1310 | 5 dB | -0.0041 | -0.0041 | 0 | dB/dB |
| TE-4431 | 1310 | 10 dB | -0.0057 | -0.0057 | -0 | dB/dB |
| TE-4431 | 1550 | End of spool A | 0.3981 | 0.3981 | -0 | m |
| TE-4431 | 1550 | End of spool B | 1.5652 | 1.5652 | 0 | m |
| TE-4431 | 1550 | End of spool C | 4.6229 | 4.6229 | -0 | m |
| TE-4431 | 1550 | 0 dB | 0.0069 | 0.0069 | -0 | dB/dB |
| TE-4431 | 1550 | 5 dB | 0.0054 | 0.0054 | 0 | dB/dB |
| TE-4431 | 1550 | 10 dB | 0.0039 | 0.0039 | 0 | dB/dB |
| TE-4431 | 1625 | End of spool A | 0.3647 | 0.3647 | 0 | m |
| TE-4431 | 1625 | End of spool B | 1.6543 | 1.6543 | 0 | m |
| TE-4431 | 1625 | End of spool C | 4.5586 | 4.5586 | 0 | m |
| TE-4431 | 1625 | 0 dB | -0.0059 | -0.0059 | -0 | dB/dB |
| TE-4431 | 1625 | 5 dB | -0.002 | -0.002 | 0 | dB/dB |
| TE-4431 | 1625 | 10 dB | -0.0049 | -0.0049 | 0 | dB/dB |
| TE-4502 | 1310 | End of spool A | -0.0681 | -0.0681 | 0 | m |
| TE-4502 | 1310 | End of spool B | -0.3162 | -0.3162 | -0 | m |
| TE-4502 | 1310 | End of spool C | -0.5154 | -0.5154 | -0 | m |
| TE-4502 | 1310 | 0 dB | 0.0059 | 0.0059 | -0 | dB/dB |
| TE-4502 | 1310 | 5 dB | 0.0033 | 0.0033 | -0 | dB/dB |
| TE-4502 | 1310 | 10 dB | -0.014 | -0.014 | -0 | dB/dB |
| TE-4502 | 1550 | End of spool A | -0.214 | -0.214 | 0 | m |
| TE-4502 | 1550 | End of spool B | -0.3767 | -0.3767 | -0 | m |
| TE-4502 | 1550 | End of spool C | -0.4781 | -0.4781 | -0 | m |
| TE-4502 | 1550 | 0 dB | 0.0105 | 0.0105 | 0 | dB/dB |
| TE-4502 | 1550 | 5 dB | 0.0056 | 0.0056 | -0 | dB/dB |
| TE-4502 | 1550 | 10 dB | -0.0421 | -0.0421 | -0 | dB/dB |
| TE-4389 | 1310 | End of spool A | 0.64 | 0.64 | -0 | m |
| TE-4389 | 1310 | End of spool B | 1.7185 | 1.7185 | -0 | m |
| TE-4389 | 1310 | End of spool C | 4.5266 | 4.5266 | -0 | m |
| TE-4389 | 1310 | 0 dB | 0.0077 | 0.0077 | -0 | dB/dB |
| TE-4389 | 1310 | 5 dB | 0.0072 | 0.0072 | 0 | dB/dB |
| TE-4389 | 1310 | 10 dB | 0.0056 | 0.0056 | 0 | dB/dB |
| TE-4389 | 1550 | End of spool A | 0.596 | 0.596 | -0 | m |
| TE-4389 | 1550 | End of spool B | 1.6983 | 1.6983 | -0 | m |
| TE-4389 | 1550 | End of spool C | 4.5406 | 4.5406 | 0 | m |

… (5 more rows in the original file)

## MCL-CP-231\_RevC\_OTDR\_Calibration.docx

[Open the file](output/MCL-CP-231_RevC_OTDR_Calibration.docx) · Word document, 154 KB

#### 1 Purpose

To determine the error of the distance scale and of the loss scale of portable optical time domain reflectometers (OTDRs), with a stated measurement uncertainty, and to decide whether each test point meets the maker’s published specification.

#### 2 Scope and limitations

2.1 This procedure covers the OTDRs of Telecommunications Field Operations listed in Table 1, on the single-mode port and at the wavelengths shown.

**Table 1 Models, ports and launch leads**

| **Model** | **Port connector**   | **Calibrated here** | **Launch lead** | **Not calibrated here: send out under MCL-QP-009 if used** |
|-----------|----------------------|---------------------|-----------------|------------------------------------------------------------|
| NX-520    | SC/APC               | 1310, 1550 nm       | LJ-07           | –                                                          |
| NX-540    | SC/APC               | 1310, 1550, 1625 nm | LJ-07           | –                                                          |
| NX-565    | SC/APC               | 1310, 1550 nm       | LJ-07           | **1650 nm live-fiber port**                                |
| FT-80     | FC/UPC               | 1310, 1550 nm       | LJ-03           | –                                                          |
| FT-80Q    | FC/UPC (single-mode) | 1310, 1550 nm       | LJ-03           | **850/1300 nm multimode port**                             |

2.2 Range calibrated: distance from 2.1 km to 37.6 km; loss of one section of 4.4 dB to 8.3 dB at 1 µs pulse width, with 0, 5 and 10 dB of attenuation ahead of it.

2.3 The following cannot be calibrated with the standards held. They are named on the certificate and on the LIMITED CALIBRATION label (MCL-F-022) of every unit to which they apply (MCL-QP-014, 5.6).

> • 1650 nm port of the NX-565: the dispersion data of TFS-4 end at 1625 nm, its attenuation data end at 1640 nm, and it has no certified loss at 1650 nm.
>
> • Multimode port of the FT-80Q: TFS-4, the leads and the attenuators are single-mode. Joining them to a multimode port gives no valid reading.
>
> • Distance beyond 37.6 km, reflectance and dead zones, all models: no standard is held.
>
> • Distance at 1625 nm on an NX-540 whose laser is found above 1625.0 nm: the dispersion data of TFS-4 end there. The record shows NOT CALIBRATED for those three points. Loss at 1625 nm is still calibrated, up to 1640 nm.

2.4 This procedure does not give an IOR value to be set in a unit. The IOR (group index) belongs to the cable being tested, not to the OTDR, and is different at each wavelength. The calibration checks the time measurement and the zero of the instrument, which are the same whatever IOR is set. The user’s IOR settings are returned as found.

2.5 The laboratory makes no adjustment. Neither maker provides a user adjustment of the time base or of linearity. A unit that fails goes to its maker.

2.6 **Validation hold, FT-80 and FT-80Q.** The only FT-80 readings available (TE-4389, 15 June 2026) are not valid because TFS-4 was near 30 °C. Until a valid FT-80 run has been reported to the Quality Manager, do not release FT-80 or FT-80Q units under this revision (MCL-QP-014, 5.7 a). Document Control removes this step when the hold is lifted.

#### 3 References

MCL-QP-014 Revision 5, Preparation of Calibration Procedures; MCL-QP-009, calibrations placed with outside laboratories.

Certificate FRL-25-10448, 14 October 2025, Front Range Lightwave Standards: group delay and section loss of TFS-4.

Wrenhaven reel test reports, order WO-60922, 22 January 2019: dispersion and spectral attenuation of spools A, B and C.

Norvane 77-0510-04, NX-500 Series Technical Reference, sections 2, 5, 6 and 9. Haldane DS-FT80-E Issue 7, FT-80 data sheet and operating notes.

Calibration record MCL-CP-231 Revision C (Excel workbook). Forms MCL-F-020, MCL-F-022, MCL-F-024, MCL-F-031.

#### 4 Definitions

| **Term**              | **Meaning in this procedure**                                                                                                      |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Group delay**       | Time for light to travel once through the fiber. This is what TFS-4 is certified for, in nanoseconds. It depends on wavelength.    |
| **IOR**               | Group index entered in the OTDR to convert time to distance: distance = c × time / IOR, with c = 299 792 458 m/s and one-way time. |
| **Centroid, λ**       | Power-weighted mean wavelength of the OTDR laser, read on OSA-1. Makers allow ± 20 nm from the nominal value.                      |
| **Reference reading** | The distance a perfect OTDR would show at that point, at the laser’s wavelength and the IOR set. Calculated by the record.         |
| **Section loss**      | One-way loss of spool C between delays of 5.000 µs and 120.000 µs from its IN connector.                                           |
| **LSA**               | Least-squares straight-line fit between two markers.                                                                               |
| **Error**             | Mean reading minus reference value. Loss error is divided by the reference loss and given in dB/dB.                                |
| **T, U, TUR, A**      | Tolerance (maker’s specification); expanded uncertainty, k = 2; ratio T / U; acceptance limit applied to the error.                |

#### 5 Equipment and standards

**Table 2 Equipment used**

| **Asset** | **Item**                                                                | **Used for**                   | **Due**         |
|-----------|-------------------------------------------------------------------------|--------------------------------|-----------------|
| **TFS-4** | Fiber standard set, spools A, B, C, with cabinet                        | Reference delay and loss       | 31 Oct 2027     |
| **OSA-1** | Optical spectrum analyzer, maximum input **+10 dBm peak**               | Laser wavelength               | 28 Feb 2027     |
| **FA-20** | Fixed attenuator, 20 dB                                                 | Protects OSA-1                 | Indication only |
| **VOA-2** | Variable attenuator, 0 to 60 dB, maximum +27 dBm                        | Sets the trace level for loss  | 30 Nov 2026     |
| **LJ-07** | Launch lead, SC/APC to FC/UPC, 14.8 ns                                  | NX-500 series                  | 31 Jan 2028     |
| **LJ-03** | Launch lead, FC/UPC to FC/UPC, 24.5 ns                                  | FT-80 series, single-mode port | 31 Jan 2028     |
| **TH-11** | Logger: channel 1 room, channel 2 TFS-4 cabinet                         | Environment                    | 31 Mar 2027     |
| **FS-1**  | Video inspection probe with tips for FC/UPC, SC/APC and 2.5 mm bulkhead | End faces                      | –               |
| **Stock** | Click cleaners 2.5 mm, lint-free wipes, isopropyl alcohol 99 %          | Cleaning                       | –               |

5.1 Do not start if an item in Table 2 is past its due date.

5.2 **Do not use LJ-09** (SC/UPC). A flat connector in the angled SC/APC port of an NX-500 damages the port, and the maker does not cover it.

5.3 Do not use the lengths on the spool labels (2,101 m, 10,302 m, 25,204 m). They are rewind counter readings with an uncertainty of ± 0.4 %, about ± 150 m over the three spools. They are not reference values.

#### 6 Safety and handling

6.1 The OTDR laser is invisible and is Class 1M. Do not look into a port, connector or fiber end, and do not view one with a magnifier or microscope, while the laser is on. Use the video probe FS-1 only.

6.2 Switch the laser off before opening or making any connection.

6.3 **Never connect an OTDR to OSA-1 without FA-20.** The OTDR can put out +24 dBm peak. OSA-1 is damaged above +10 dBm peak. FA-20 brings the peak to +5 dBm or less. FA-10 is not enough (+14 dBm).

6.4 Never connect an OTDR to a live fiber or to a light source in this procedure.

6.5 Keep the 1650 nm port of the NX-565 and the multimode port of the FT-80Q capped throughout.

6.6 Clean and inspect both end faces before every connection. Replace the caps as soon as a connection is opened.

6.7 TFS-4 weighs 41 kg. Do not move it. Keep the cabinet closed.

#### 7 Environmental conditions and preparation

##### 7.1 Receipt and planning

7.1.1 Accept no more than two units a day: receive on day 1, calibrate on day 2, return on day 3. This keeps each unit in the laboratory for three working days and no more than six units at one time.

7.1.2 On receipt, place the unit in Room 114, switched off, until the next morning (at least 12 hours).

7.1.3 Allow about 3 h 45 min on the bench for an NX-540 and 2 h 45 min to 3 h 15 min for the other models.

##### 7.2 Laboratory and TFS-4

7.2.1 Read the last 24 hours of TH-11 channel 2 (cabinet). Every reading shall be from 22.0 °C to 24.0 °C, and the highest and lowest shall differ by no more than 0.5 °C. If not, **do not start**. The fiber follows the room slowly: after an air conditioning failure allow about three days, then check again.

7.2.2 Read TH-11 channel 1 (room). It shall be from 21.0 °C to 25.0 °C, and the humidity from 20 % to 70 % RH. If not, do not start.

##### 7.3 Opening the record

7.3.1 Open the calibration record workbook and save a copy for the batch.

7.3.2 Copy the sheet BLANK and name the copy with the asset number.

7.3.3 Select “Revision C” in field **A1**.

7.3.4 Enter asset, model, serial number, your name and the date in fields **A2** to **A6**.

7.3.5 Select “As found” in field **A9**. (For a unit back from repair select “As left”.)

7.3.6 On the Summary sheet, type the asset number in the next free row of column A.

##### 7.4 User settings and stored traces

Complete these steps before changing any setting. Stored traces are evidence for open outage reports.

7.4.1 Switch the OTDR on.

7.4.2 Write down the time. Readings may start 20 minutes later.

7.4.3 Open the list of stored traces and enter the number of traces in field **A13**. Do not delete, rename or move any trace.

7.4.4 Read the IOR set at each wavelength and enter the values in field **A14**, to five decimals.

7.4.5 Enter the range, pulse width and averaging as found in field **A15**.

7.4.6 NX-500 series: save the active profile to internal memory under the name CAL-RESTORE. FT-80 series: store the settings in an empty memory with SETUP, STORE. If all eight FT-80 memories are in use, do not overwrite one; write every setting in field **G6** instead.

7.4.7 Enter the profile name or memory number in field **A12**.

##### 7.5 Connectors

7.5.1 Select the launch lead from Table 1 and enter it in field **A10**. The record shows WRONG LEAD if it does not suit the model.

7.5.2 Clean the OTDR port, both ends of the lead, all six TFS-4 connectors, and the connectors of FA-20 and VOA-2.

7.5.3 Inspect each end face with FS-1, using the tip that matches the connector. Clean again and re-inspect any that does not pass.

7.5.4 Enter Pass in field **A11** when all pass. If one does not pass after three cleanings, stop and report it to the Laboratory Manager.

#### 8 Calibration procedure

##### 8.1 Laser wavelength

The wavelength is needed for both reference values. An OTDR laser may be up to 20 nm from nominal, which changes the 1550 nm distance by about 2.5 m at 37.6 km and the 1310 nm loss by about 6 %.

(picture: Figure 1 Laser wavelength. FA-20 is always in line.)

**Figure 1 Laser wavelength. FA-20 is always in line.**

8.1.1 Check that the OTDR laser is off.

8.1.2 Connect the launch lead to the single-mode port of the OTDR (NX-565: the 1310/1550 nm port).

8.1.3 Connect the FC/UPC end of the lead to FA-20.

8.1.4 Read the label on the attenuator. It must say **FA-20, 20 dB**.

8.1.5 Connect FA-20 to the input of OSA-1.

8.1.6 Set OSA-1: resolution 0.1 nm, sweep mode **peak hold**, span 1280 nm to 1340 nm.

8.1.7 Set the OTDR: 1310 nm, range 80 km, pulse width 1 µs, continuous (real-time) measurement.

8.1.8 When 20 minutes have passed since step 7.4.1, enter the time in field **A7** and switch the laser on.

8.1.9 Let peak hold run for 60 seconds.

8.1.10 Read the centroid and enter it in field **C1**, column 1310 nm.

8.1.11 Read the RMS width and enter it in field **C4**.

8.1.12 Clear the trace, let peak hold run for 60 seconds again, and enter the centroid in field **C2**.

8.1.13 Clear the trace, let peak hold run for 60 seconds again, and enter the centroid in field **C3**.

8.1.14 Switch the laser off.

8.1.15 Set the OTDR to 1550 nm and the OSA-1 span to 1520 nm to 1580 nm. Switch the laser on and repeat steps 8.1.9 to 8.1.14. Enter in column 1550 nm.

8.1.16 NX-540 only: set the OTDR to 1625 nm and the span to 1595 nm to 1655 nm. Switch the laser on and repeat steps 8.1.9 to 8.1.14. Enter in column 1625 nm.

8.1.17 Enter the date in field **C5**.

8.1.18 Check the line “Within laser tolerance ± 20 nm”. If it shows NO, STOP, do not continue; report the centroid to the Laboratory Manager.

8.1.19 Disconnect FA-20 from OSA-1 and from the lead, and cap all ends.

##### 8.2 Distance

(picture: Figure 2 Distance. IN end of each spool toward the OTDR. VOA-2 is not in line.)

**Figure 2 Distance. IN end of each spool toward the OTDR. VOA-2 is not in line.**

8.2.1 Check that the laser is off.

8.2.2 Connect lead – spool A – spool B – spool C as in Figure 2. Leave the OUT connector of spool C open and uncapped, pointing away from people.

8.2.3 Enter the room temperature, humidity and cabinet temperature from TH-11 in fields **B1**, **B2** and **B3**.

8.2.4 Set the OTDR: wavelength 1310 nm, range **80 km**, pulse width **100 ns**, averaging **60 s**.

8.2.5 Set the IOR to **1.46770**. Use this value at every wavelength. **Do not change the IOR to make a reading agree with a label or a reference value.** That would hide the error being measured.

8.2.6 Enter the range, pulse width and averaging in field **D1**, and the IOR in the IOR column (**D2**) of all five 1310 nm rows.

8.2.7 Take trace 1.

8.2.8 Check that there are reflections near the three distances of Table 3. If the joint of two spools is missing or shows a loss above 0.5 dB, clean that joint and take the trace again.

8.2.9 Place the marker at the **start of the rising edge** of the reflection at the end of spool A. Enter the reading to 0.01 m in field **D3**, trace 1, End of spool A.

8.2.10 Place the marker in the same way at the end of spool B and enter the reading in **D3**, trace 1, End of spool B.

8.2.11 Place the marker in the same way at the open end of spool C and enter the reading in **D3**, trace 1, End of spool C.

8.2.12 Take traces 2 to 5, repeating steps 8.2.9 to 8.2.11 for each, and enter the readings in **D3**.

8.2.13 Repeat steps 8.2.4 to 8.2.12 at 1550 nm. Enter in field **D4**.

8.2.14 NX-540 only: repeat steps 8.2.4 to 8.2.12 at 1625 nm. Enter in field **D5**.

8.2.15 Switch the laser off.

**Table 3 Distances to expect with IOR 1.46770, laser at the nominal wavelength (m)**

| **Unit and lead**    | **Wavelength** | **End of spool A** | **End of spool B** | **End of spool C** |
|----------------------|----------------|--------------------|--------------------|--------------------|
| NX-500 series, LJ-07 | 1310 nm        | 2,104              | 12,406             | 37,612             |
| NX-500 series, LJ-07 | 1550 nm        | 2,105              | 12,411             | 37,628             |
| NX-500 series, LJ-07 | 1625 nm        | 2,106              | 12,414             | 37,639             |
| FT-80 series, LJ-03  | 1310 nm        | 2,106              | 12,408             | 37,614             |
| FT-80 series, LJ-03  | 1550 nm        | 2,107              | 12,413             | 37,630             |

These values are for finding the reflections only. The exact reference, for the wavelength measured in 8.1, is calculated in section F of the record. It is normal for 1550 nm to read about 16 m, and 1625 nm about 27 m, longer than 1310 nm at the end of spool C when the IOR is the same.

##### 8.3 Loss

(picture: Figure 3 Loss. VOA-2 between the launch lead and spool A.)

**Figure 3 Loss. VOA-2 between the launch lead and spool A.**

8.3.1 Check that the laser is off.

8.3.2 Connect VOA-2 between the launch lead and the IN connector of spool A (Figure 3).

8.3.3 Set VOA-2 to 1310 nm and 0 dB.

8.3.4 Set the OTDR: wavelength 1310 nm, range **80 km**, pulse width **1 µs**, averaging **180 s**, IOR **1.46770**.

8.3.5 Enter the settings in field **E1** and the IOR in field **E2**.

8.3.6 Take a trace. This is trace 1 at 0 dB.

8.3.7 Place the marker at the start of the rising edge of the reflection at the joint of spool B and spool C (near 12,410 m). Enter the reading in field **E3**.

8.3.8 Read “Place marker 1 at” and “Place marker 2 at” below E3 in the record. They are 1,021.3 m and 24,511.2 m beyond the E3 reading.

8.3.9 Place marker 1 at the first value.

8.3.10 Enter its position in field **E4**.

8.3.11 Place marker 2 at the second value.

8.3.12 Enter its position in field **E5**.

8.3.13 Check “Marker span against certified section” in the record. It shall be between −0.02 % and +0.02 %.

8.3.14 Select **LSA** loss between the markers.

8.3.15 Read the loss to 0.001 dB and enter it in field **E6**, 0 dB, Trace 1.

8.3.16 Take traces 2 and 3 with the markers unchanged and enter the LSA loss in **E6**, 0 dB.

8.3.17 On trace 3, read the level of the trace at marker 2 and enter it in field **E9**.

8.3.18 On trace 3, read the level of the top of the noise between 55 km and 70 km and enter it in field **E10**. Read both levels on the same scale.

8.3.19 Check “Noise margin”. If it is below 6 dB, clean the joints ahead of spool C and repeat the three traces once. If it is still below 6 dB, leave the readings as they are; the record marks the point NOT EVALUATED.

8.3.20 Set VOA-2 to 5 dB. Take three traces with the markers unchanged and enter the results as in steps 8.3.15 to 8.3.19, row 5 dB.

8.3.21 FT-80 series at 1310 nm only: set the averaging to **600 s** for the next step. The FT-80 has less range, and 180 s may not give 6 dB of noise margin.

8.3.22 Set VOA-2 to 10 dB. Take three traces with the markers unchanged and enter the results as in steps 8.3.15 to 8.3.19, row 10 dB.

8.3.23 Set the averaging back to 180 s.

8.3.24 Repeat steps 8.3.3 to 8.3.22 at 1550 nm. Enter the loss in field **E7**.

8.3.25 NX-540 only: repeat steps 8.3.3 to 8.3.22 at 1625 nm. Enter the loss in field **E8**.

8.3.26 Switch the laser off.

8.3.27 Enter the time in field **A8**, and the room and cabinet temperatures in fields **B4** and **B5**.

##### 8.4 Check before taking the set-up apart

8.4.1 Export the TH-11 log from 24 hours before the start to the present and paste it in the sheet “TH-11 log”, below the existing rows.

8.4.2 Check that “TFS-4 cabinet condition” and “Room condition” in section B both show VALID.

8.4.3 Read section F. If any point shows INCOMPLETE, enter what is missing.

8.4.4 If a point shows CONDITIONAL or FAIL, check the lead, joints, settings and markers. If you find a fault, correct it, copy the sheet, repeat all the readings at that wavelength on the copy, and describe the fault in **G6**. Keep both sheets.

8.4.5 If you find no fault, the result stands. Do not repeat readings to obtain a better result, and do not average different test points or attenuator levels.

##### 8.5 Returning the unit to the user’s settings

8.5.1 Check that the laser is off, then disconnect the unit. Cap the port, the lead, VOA-2 and all TFS-4 connectors.

8.5.2 NX-500 series: reload the profile CAL-RESTORE. FT-80 series: recall the memory recorded in A12, or re-enter the settings written in G6.

8.5.3 Read the IOR at each wavelength and enter it in field **G1**. It must be the same as A14.

8.5.4 Compare range, pulse width and averaging with A15, then enter Yes in field **G2**.

8.5.5 Open the list of stored traces and enter the number in field **G3**. It must be the same as A13. If it is not, stop and tell the Laboratory Manager before the unit leaves.

#### 9 Calculations

The record makes these calculations. They are given so that any result can be checked by hand. Appendix B is a worked example.

9.1 **Delay at the laser wavelength.** The certificate gives the delay of each spool at 1310.0 nm. For each spool the record adds the change from 1310.0 nm to λ: Δτ = L × (S₀ / 8) × \[(λ − λ₀² / λ)² − (1310 − λ₀² / 1310)²\], in ps, with L in km and λ₀ and S₀ from the reel report. L is taken from the certified delay and group index 1.4677.

9.2 **Reference reading.** D_(ref) = c × (launch lead delay + corrected delays of the spools up to the point) / IOR set.

9.3 **Distance error** = mean of the five readings − D_(ref).

9.4 **Reference loss.** Loss_(ref) = certified section loss at the nominal wavelength + \[a(λ) − a(nominal)\] × 23.490 km, where a is the attenuation of spool C from its reel report, interpolated in the table.

9.5 **Loss error** = (mean of the three readings − Loss_(ref)) / Loss_(ref), separately at each VOA-2 level. The setting error of VOA-2 does not enter, because the whole section lies behind it.

9.6 **Noise margin** = E9 − E10 + 1.8 dB. The 1.8 dB converts the visible top of the noise to its RMS value, the basis of the makers’ dynamic range.

9.7 Intermediate values are not rounded. Errors are reported to the same decimal place as U, and U to two significant figures (record, section G).

#### 10 Measurement uncertainty

The budgets are worked at the least favourable wavelength in the laser band, so one value of U serves every unit. Tables 4 to 6 show the lowest and highest distance for each maker and the loss at each wavelength. The sheet “Budget” holds all 15 distance budgets. All contributions are treated as independent, except that the certificate uncertainties of the three spools are added directly because the certificate states that they are mainly common.

**Table 4 Distance, NX-500 series: end of spool A at 1310 nm (lowest) and end of spool C at 1625 nm (highest)**

| **Contribution**                               | **Source**               | **Dist.** | **Div.** | **2.1 km: value** | **Sens.** | **u (m)**  | **37.6 km: value** | **Sens.** | **u (m)**  |
|------------------------------------------------|--------------------------|-----------|----------|-------------------|-----------|------------|--------------------|-----------|------------|
| TFS-4 group delay (ns), summed over the spools | FRL-25-10448             | N         | 2        | 0.10              | 0.204     | 0.0102     | 0.96               | 0.204     | 0.0980     |
| Long-term change of delay (ns)                 | Allowance                | R         | √3       | 0.031             | 0.204     | 0.0036     | 0.55               | 0.204     | 0.0651     |
| Launch lead delay (ns)                         | MCL-26-0117 / 0118       | N         | 2        | 0.10              | 0.204     | 0.0102     | 0.10               | 0.204     | 0.0102     |
| Dispersion slope S0                            | Reel reports             | N         | 2        | 0.001             | 0.110     | 0.0001     | 0.001              | 306.5     | 0.1532     |
| Zero-dispersion wavelength λ0 (nm)             | Reel reports             | N         | 2        | 1.00              | 0.0008    | 0.0004     | 1.00               | 0.155     | 0.0776     |
| Length used with dispersion (%)                | Reel reports             | N         | 2        | 0.40              | 0.0001    | 0.0000     | 0.40               | 0.268     | 0.0537     |
| Laser wavelength, OSA-1 (nm)                   | KO-61180                 | N         | 2        | 0.10              | 0.0009    | 0.0000     | 0.10               | 0.157     | 0.0079     |
| Laser wavelength, later change (nm)            | Allowance                | R         | √3       | 1.00              | 0.0009    | 0.0005     | 1.00               | 0.157     | 0.0907     |
| Spool temperature, ± 1 °C (°C)                 | FRL-25-10448 section 3   | R         | √3       | 1.00              | 0.017     | 0.0099     | 1.00               | 0.307     | 0.1774     |
| Cabinet probe (°C)                             | TH-11                    | N         | 2        | 0.20              | 0.017     | 0.0017     | 0.20               | 0.307     | 0.0307     |
| Sampling interval, full width (m)              | Maker, 80 km range       | R         | √12      | 0.64              | 1.00      | 0.1848     | 0.64               | 1.00      | 0.1848     |
| Repeatability (m)                              | Std. dev. allowed, n = 5 | N         | √5       | 0.20              | 1.00      | 0.0894     | 0.20               | 1.00      | 0.0894     |
| **Combined**                                   |                          |           |          |                   |           | **0.2061** |                    |           | **0.3594** |
| **Expanded U, k = 2**                          |                          |           |          |                   |           | **0.412**  |                    |           | **0.719**  |

**Table 5 Distance, FT-80 series: end of spool A at 1310 nm (lowest) and end of spool C at 1550 nm (highest)**

| **Contribution**                               | **Source**               | **Dist.** | **Div.** | **2.1 km: value** | **Sens.** | **u (m)**  | **37.6 km: value** | **Sens.** | **u (m)**  |
|------------------------------------------------|--------------------------|-----------|----------|-------------------|-----------|------------|--------------------|-----------|------------|
| TFS-4 group delay (ns), summed over the spools | FRL-25-10448             | N         | 2        | 0.10              | 0.204     | 0.0102     | 0.96               | 0.204     | 0.0980     |
| Long-term change of delay (ns)                 | Allowance                | R         | √3       | 0.031             | 0.204     | 0.0036     | 0.55               | 0.204     | 0.0651     |
| Launch lead delay (ns)                         | MCL-26-0117 / 0118       | N         | 2        | 0.10              | 0.204     | 0.0102     | 0.10               | 0.204     | 0.0102     |
| Dispersion slope S0                            | Reel reports             | N         | 2        | 0.001             | 0.110     | 0.0001     | 0.001              | 214.6     | 0.1073     |
| Zero-dispersion wavelength λ0 (nm)             | Reel reports             | N         | 2        | 1.00              | 0.0008    | 0.0004     | 1.00               | 0.135     | 0.0673     |
| Length used with dispersion (%)                | Reel reports             | N         | 2        | 0.40              | 0.0001    | 0.0000     | 0.40               | 0.188     | 0.0376     |
| Laser wavelength, OSA-1 (nm)                   | KO-61180                 | N         | 2        | 0.10              | 0.0009    | 0.0000     | 0.10               | 0.135     | 0.0068     |
| Laser wavelength, later change (nm)            | Allowance                | R         | √3       | 1.00              | 0.0009    | 0.0005     | 1.00               | 0.135     | 0.0780     |
| Spool temperature, ± 1 °C (°C)                 | FRL-25-10448 section 3   | R         | √3       | 1.00              | 0.017     | 0.0099     | 1.00               | 0.307     | 0.1774     |
| Cabinet probe (°C)                             | TH-11                    | N         | 2        | 0.20              | 0.017     | 0.0017     | 0.20               | 0.307     | 0.0307     |
| Sampling interval, full width (m)              | Maker, 80 km range       | R         | √12      | 1.28              | 1.00      | 0.3695     | 1.28               | 1.00      | 0.3695     |
| Repeatability (m)                              | Std. dev. allowed, n = 5 | N         | √5       | 0.20              | 1.00      | 0.0894     | 0.20               | 1.00      | 0.0894     |
| **Combined**                                   |                          |           |          |                   |           | **0.3806** |                    |           | **0.4631** |
| **Expanded U, k = 2**                          |                          |           |          |                   |           | **0.761**  |                    |           | **0.926**  |

**Table 6 Section loss, all models, each VOA-2 level**

| **Contribution**                              | **Source**               | **Dist.** | **Div.** | **1310: value** | **Sens.** | **u (dB)** | **1550: value** | **Sens.** | **u (dB)** | **1625: value** | **Sens.** | **u (dB)** |
|-----------------------------------------------|--------------------------|-----------|----------|-----------------|-----------|------------|-----------------|-----------|------------|-----------------|-----------|------------|
| TFS-4 section loss (dB)                       | FRL-25-10448             | N         | 2        | 0.045           | 1.00      | 0.0225     | 0.045           | 1.00      | 0.0225     | 0.05            | 1.00      | 0.0250     |
| Long-term change of loss (dB)                 | Allowance                | R         | √3       | 0.015           | 1.00      | 0.0087     | 0.015           | 1.00      | 0.0087     | 0.015           | 1.00      | 0.0087     |
| Wavelength correction, point to point (dB/km) | Reel report C            | N         | 2        | 0.0003          | 23.49     | 0.0035     | 0.0003          | 23.49     | 0.0035     | 0.0003          | 23.49     | 0.0035     |
| Wavelength correction, interpolation (dB/km)  | Allowance                | R         | √3       | 0.0002          | 23.49     | 0.0027     | 0.0002          | 23.49     | 0.0027     | 0.0002          | 23.49     | 0.0027     |
| Laser wavelength, OSA-1 (nm)                  | KO-61180                 | N         | 2        | 0.10            | 0.024     | 0.0012     | 0.10            | 0.0061    | 0.0003     | 0.10            | 0.017     | 0.0008     |
| Laser wavelength, later change (nm)           | Allowance                | R         | √3       | 1.00            | 0.024     | 0.0137     | 1.00            | 0.0061    | 0.0035     | 1.00            | 0.017     | 0.0098     |
| Difference between directions (dB)            | FRL-25-10448 section 2   | R         | √3       | 0.008           | 1.00      | 0.0046     | 0.008           | 1.00      | 0.0046     | 0.008           | 1.00      | 0.0046     |
| Marker span (% of loss)                       | Allowance                | R         | √3       | 0.10            | 0.078     | 0.0045     | 0.10            | 0.044     | 0.0026     | 0.10            | 0.047     | 0.0027     |
| Display resolution, full width (dB)           | As read                  | R         | √12      | 0.001           | 1.00      | 0.0003     | 0.001           | 1.00      | 0.0003     | 0.001           | 1.00      | 0.0003     |
| Repeatability (dB)                            | Std. dev. allowed, n = 3 | N         | √3       | 0.015           | 1.00      | 0.0087     | 0.015           | 1.00      | 0.0087     | 0.015           | 1.00      | 0.0087     |
| **Combined**                                  |                          |           |          |                 |           | **0.0301** |                 |           | **0.0268** |                 |           | **0.0303** |
| **Expanded U, k = 2**                         |                          |           |          |                 |           | **0.060**  |                 |           | **0.054**  |                 |           | **0.061**  |

N = normal, R = rectangular (± half-width, except for sampling interval and display resolution, which are full width ÷ √12 as MCL-QP-014 5.3 c requires). To express the loss uncertainty in dB/dB, U is divided by the lowest reference loss in the laser band (7.356, 4.359 and 4.436 dB).

**Assumed values.** Four contributions are technical judgment, because no certificate covers them: long-term change of TFS-4 (± 3 parts in 10⁶ of delay, ± 0.015 dB of loss); temperature coefficient of delay, 40 ps/(km·°C); change of laser wavelength between the OSA-1 reading and the traces, ± 1.0 nm; and repeatability (0.20 m and 0.015 dB, just above the largest June 2026 values). If the standard deviation of a set exceeds the repeatability value, the record increases U for that point and recalculates A. The temperature coefficient covers ± 1 °C only. It is not used to correct readings taken outside 22.0 °C to 24.0 °C.

#### 11 Acceptance limits

T is the maker’s specification at the 80 km range: NX-500 series ± (0.75 m + 0.005 % + 0.64 m) and ± 0.03 dB/dB; FT-80 series ± (1 m + 0.005 % + 1.28 m) and ± 0.04 dB/dB. TUR = T / U. A = T where TUR is 4.0 or more; A = T − U where TUR is 1.5 to less than 4.0 (shaded). No point is below 1.5. The record applies the unrounded values.

**Table 7 Distance, NX-520, NX-540 (1625 nm: NX-540 only) and NX-565**

| **Wavelength** | **Test point**          | **T (m)** | **U (m)** | **TUR** | **A (m)**  | **Rule**     |
|----------------|-------------------------|-----------|-----------|---------|------------|--------------|
| 1310 nm        | End of spool A, 2.1 km  | ± 1.50    | 0.41      | 3.6     | **± 1.08** | Guard-banded |
| 1310 nm        | End of spool B, 12.4 km | ± 2.01    | 0.44      | 4.6     | **± 2.01** | Simple       |
| 1310 nm        | End of spool C, 37.6 km | ± 3.27    | 0.60      | 5.5     | **± 3.27** | Simple       |
| 1550 nm        | End of spool A, 2.1 km  | ± 1.50    | 0.41      | 3.6     | **± 1.08** | Guard-banded |
| 1550 nm        | End of spool B, 12.4 km | ± 2.01    | 0.45      | 4.5     | **± 2.01** | Simple       |
| 1550 nm        | End of spool C, 37.6 km | ± 3.27    | 0.67      | 4.9     | **± 3.27** | Simple       |
| 1625 nm        | End of spool A, 2.1 km  | ± 1.50    | 0.41      | 3.6     | **± 1.08** | Guard-banded |
| 1625 nm        | End of spool B, 12.4 km | ± 2.01    | 0.46      | 4.4     | **± 2.01** | Simple       |
| 1625 nm        | End of spool C, 37.6 km | ± 3.27    | 0.72      | 4.6     | **± 3.27** | Simple       |

**Table 8 Distance, FT-80 and FT-80Q, single-mode port**

| **Wavelength** | **Test point**          | **T (m)** | **U (m)** | **TUR** | **A (m)**  | **Rule**     |
|----------------|-------------------------|-----------|-----------|---------|------------|--------------|
| 1310 nm        | End of spool A, 2.1 km  | ± 2.39    | 0.76      | 3.1     | **± 1.62** | Guard-banded |
| 1310 nm        | End of spool B, 12.4 km | ± 2.90    | 0.77      | 3.7     | **± 2.13** | Guard-banded |
| 1310 nm        | End of spool C, 37.6 km | ± 4.16    | 0.87      | 4.8     | **± 4.16** | Simple       |
| 1550 nm        | End of spool A, 2.1 km  | ± 2.39    | 0.76      | 3.1     | **± 1.62** | Guard-banded |
| 1550 nm        | End of spool B, 12.4 km | ± 2.90    | 0.78      | 3.7     | **± 2.12** | Guard-banded |
| 1550 nm        | End of spool C, 37.6 km | ± 4.16    | 0.93      | 4.5     | **± 4.16** | Simple       |

**Table 9 Loss**

| **Model**     | **Test point**               | **T (dB/dB)** | **U (dB/dB)** | **TUR** | **A (dB/dB)** | **Rule**     |
|---------------|------------------------------|---------------|---------------|---------|---------------|--------------|
| NX-500 series | 1310 nm, each of 0, 5, 10 dB | ± 0.030       | 0.0082        | 3.7     | **± 0.0218**  | Guard-banded |
| NX-500 series | 1550 nm, each of 0, 5, 10 dB | ± 0.030       | 0.0123        | 2.4     | **± 0.0177**  | Guard-banded |
| NX-500 series | 1625 nm, each of 0, 5, 10 dB | ± 0.030       | 0.0137        | 2.2     | **± 0.0163**  | Guard-banded |
| FT-80 series  | 1310 nm, each of 0, 5, 10 dB | ± 0.040       | 0.0082        | 4.9     | **± 0.0400**  | Simple       |
| FT-80 series  | 1550 nm, each of 0, 5, 10 dB | ± 0.040       | 0.0123        | 3.3     | **± 0.0277**  | Guard-banded |

#### 12 Reporting and labelling

12.1 Judge each test point on its own: PASS, error within A; CONDITIONAL, outside A but within T; FAIL, outside T; NOT EVALUATED, no valid result. The unit takes the least favourable result of its test points. Points shown NOT CALIBRATED (2.3) are named as limitations and do not count in the overall result.

12.2 Act on the overall result (cell K2) as in Table 10.

**Table 10 Action on the overall result**

| **Result**        | **Action**                                                                                                                                                                                                                                       |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **PASS**          | Apply calibration label MCL-F-020, due 12 months after the date of the readings, and LIMITED CALIBRATION label MCL-F-022. Release.                                                                                                               |
| **CONDITIONAL**   | Hold the unit; apply no label. Tell the Laboratory Manager and the Field Operations supervisor, in writing, the test point, the error and U. Release only with written agreement of both. Enter the reference in **G5**, then label as for PASS. |
| **FAIL**          | Apply tag MCL-F-024. Send notice MCL-F-031 to Field Operations. Return the unit to its maker under MCL-QP-009. When it comes back, repeat the whole procedure as “As left” before release.                                                       |
| **NOT EVALUATED** | Hold the unit; apply no label. Correct the cause given in the last column of section F and repeat the readings.                                                                                                                                  |

12.3 Copy the text for label MCL-F-022 from section G of the record. It names what is not calibrated, for example: “Not calibrated: 1650 nm live-fiber port; distance beyond 37.6 km; reflectance; dead zones.”

12.4 On the certificate state: the values of section G with U at k = 2 (approximately 95 %); the laser centroids; the IOR used for calibration (1.46770) with the note that it is not a recommended field setting; the decision rule of MCL-QP-014 5.4; the environment; FRL-25-10448 as the source of traceability; and the same limitations as the label.

12.5 Enter the labels applied in field **G4** and any remarks in **G6**, and sign in **G7**. A second person checks the record and signs in **G8**.

12.6 If the unit is an FT-80Q or NX-565 whose excluded port is used in service, tell the Field Operations supervisor that the port must be calibrated by an outside laboratory under MCL-QP-009.

#### 13 Records

Keep the workbook, with the raw readings, the TH-11 log, the as-found data and any repeated sheets, with the certificate. Never overwrite as-found data. Retention is the life of the procedure plus seven years (MCL-QP-014, section 7).

#### 14 Revision history

[TABLE]

| **Prepared** | **Approved** | **Document Control** |
|--------------|--------------|----------------------|
|              |              |                      |

#### Appendix A Reference data for TFS-4

Held in the sheet “Standards” of the record. Check the sheet against this table, and both against the certificate, when TFS-4 is recalibrated.

| **Spool** | **Serial**  | **Delay at 1310.0 nm, 23.0 °C (ns)** | **U, k = 2 (ns)** | **λ₀ (nm)** | **S₀ (ps/(nm²·km))** |
|-----------|-------------|--------------------------------------|-------------------|-------------|----------------------|
| A         | WH-318842-A | 10,286.9                             | 0.10              | 1312.6      | 0.0872               |

… (the rest is in the original file)

## MCL-CP-231\_RevC\_Validation\_Memorandum.docx

[Open the file](output/MCL-CP-231_RevC_Validation_Memorandum.docx) · Word document, 41 KB

**To:** Amanda Cruz, Quality Manager **From:** Photonics Technician, Optical Bench

**Copy:** Vincent Phillips, Beverly Gilbert, Stephen Duncan

**Revision C is ready for review on 13 July and can be accepted for the Norvane NX-500 series.** It cannot yet be accepted for the Haldane FT-80 series: the only Haldane run in June was made with the fiber standard near 30 °C and is not valid, so MCL-QP-014 5.7 a) is not met for that maker. I recommend that Mr. Hicks repeat TE-4389 to Revision C by 10 July. **None of the four units can be released today.**

##### 1 Results for the four units (readings of June 2026, recalculated to Revision C)

| **Unit**            | **Rev. B** | **Rev. C**    | **Deciding result**                                                                                                                             | **Status**                                                                                           |
|---------------------|------------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **TE-4417, NX-540** | Fail       | CONDITIONAL   | 1625 nm loss +0.021 to +0.024 dB/dB at all three levels; U 0.014, A 0.016, T 0.030. Distance passes: +0.76 m or less, T 3.27 m.                 | Hold. The June “fail” was false. Remove tag MCL-F-024. Release needs written agreement (decision 2). |
| **TE-4431, NX-540** | Pass       | FAIL          | Distance +4.6 to +4.7 m at 37.6 km at all wavelengths; U 0.60 to 0.72, T 3.27 m. Time base runs about 120 parts in 10⁶ long.                    | Do not use. MCL-F-024, MCL-F-031. Return to Norvane.                                                 |
| **TE-4502, NX-520** | Pass       | FAIL          | 1550 nm loss −0.042 dB/dB with 10 dB added; U 0.012, T 0.030. Detector not linear at low level.                                                 | Do not use. MCL-F-024, MCL-F-031. Return to Norvane.                                                 |
| **TE-4389, FT-80**  | Pass       | NOT EVALUATED | Cabinet 29.7 °C falling to 28.8 °C; 22.0 to 24.0 °C required. Air conditioning failed 12 to 15 June. The room had recovered; the fiber had not. | Hold. Repeat. The apparent +4.5 m at 37.6 km includes perhaps 2 m from the warm fiber.               |

All 60 test point errors were recalculated outside the workbook; the largest difference was below 0.000 001 m and 0.000 000 01 dB/dB. The June runs used Revision B settings. Not yet exercised at the bench: wavelength reading on the same day before the traces, fixed IOR, markers set from the spool joint, noise margin, and return of user settings. The repeat of TE-4389 will exercise them.

##### 2 Changes to the method

| **Revision B**                                        | **Why it was wrong**                                                                                                                                      | **Revision C**                                                                       |
|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| IOR adjusted until the reading equals the spool label | Cancels the time base error it should find (TE-4431). Labels are ± 0.4 % counter lengths and omit the launch lead.                                        | IOR fixed at 1.46770. Reference is the certified delay, FRL-25-10448, plus the lead. |
| Nominal wavelength assumed                            | Lasers were 3 to 11 nm off nominal. The certificate gives delay at 1310 nm only; the same fiber reads 16 m longer at 1550 nm (the false fail of TE-4417). | Laser measured on OSA-1 through a 20 dB attenuator. Delay and loss corrected to it.  |
| Loss at 0, 5 and 10 dB averaged                       | Hides non-linearity (TE-4502: average −0.9 %, 10 dB level −4.2 %).                                                                                        | Each level judged alone.                                                             |
| Limits 6 m and 0.05 dB/dB                             | Wider than both makers’ specifications. No uncertainty.                                                                                                   | Maker’s specification, guard-banded where TUR is below 4.                            |
| Room temperature only                                 | Spools take days to follow the room (TE-4389).                                                                                                            | Cabinet log, 24 h before start to finish.                                            |

**Uncertainty (k = 2).** Distance: 0.41 m at 2.1 km to 0.72 m at 37.6 km (NX-500), 0.76 to 0.93 m (FT-80). Loss: 0.0082 dB/dB at 1310 nm, 0.012 at 1550 nm, 0.014 at 1625 nm. TUR is 2.2 or more at every point. Four inputs are my judgment and are listed in section 10 of the procedure: drift of TFS-4, its temperature coefficient, laser drift, and repeatability.

##### 3 Limitations

Not calibrated, because no standard is held: the 1650 nm port (NX-565), the multimode port (FT-80Q), distance beyond 37.6 km, reflectance and dead zones. Every unit therefore carries label MCL-F-022. On an NX-540 whose laser is above 1625 nm, 1625 nm distance is also excluded; how many units this affects is unknown until they are measured.

##### 4 Results issued under Revision B (ISO/IEC 17025, 7.10)

**They could have been wrong.** Two of the three units with valid readings passed Revision B and fail the maker’s specification. The units concerned are the four above and these 22 in service, all marked Pass: NX-540 TE-4406, 4413, 4415, 4424, 4433, 4443, 4449, 4455; NX-520 TE-4493, 4501, 4506, 4521, 4524; NX-565 TE-4601; FT-80 TE-4382, 4386, 4395, 4397, 4398, 4399; FT-80Q TE-4361, 4366. The Revision B result never covered the 1650 nm port of TE-4601 or the multimode ports of TE-4361 and TE-4366.

I recommend: (a) notify Field Operations now; (b) before 17 July, screen the filed data sheets. A 1310 nm IOR outside 1.46777 to 1.46802 (NX) or 1.46781 to 1.46813 (FT-80) points to a distance error beyond specification, and a difference above 3 % between the 10 dB and 0 dB loss readings points to non-linearity. Withdraw units that fail. The screen finds suspects; it does not clear a unit; (c) recalibrate all 22 first, suspects at the head.

##### 5 Reply to Mr. Duncan’s requirements of 25 June

1\. **All units, every port: not met in full.** The single-mode 1310, 1550 and 1625 nm functions are covered. The 1650 nm ports (TE-4601, 4604, 4606, 4609) and multimode ports in use (TE-4361, 4362, 4365, 4367; TE-4366 is not used) must go to an outside laboratory. Norvane quotes 15 working days. Please do not rely on those ports on TE-4601 and TE-4361 until this is done.

2\. **User settings and stored traces: met.** Settings are recorded, saved and restored; traces are counted before and after. For the four June units the IOR was changed and the original values were not written down. Please obtain them from the users.

3\. **An IOR value for each unit: cannot be given.** IOR belongs to the cable, not the OTDR, and differs by wavelength. For the line crews: “The 13 m difference is not a sign of a fault in TE-4412. Light at 1550 nm travels slightly slower in fiber than at 1310 nm, so with the same IOR the same splice reads 11 to 16 m farther at 31 km. Set each wavelength to the IOR on the cable record. If there is none, use 1.46770 at 1310 nm and 1.46820 at 1550 nm; the 31,425 m then reads 31,414 m. Before opening an enclosure, check it against the route record and a known splice. The OTDR gives length of fiber, not distance along the line.” This laboratory has not measured TE-4412; a time base fault would lengthen both readings alike and is checked at its next calibration.

4\. **Six units, three working days: met in the laboratory if units arrive two a day** (receive, calibrate, return), not six together. Transport and repair are extra. The 22 units take 11 working days. Eight of them are FT-80 types and wait for the hold to be lifted. TE-4386 and TE-4433 fall due on 16 and 21 July, before release starts; please withdraw them on those dates.

##### 6 Decisions needed

|     | **Decision**                          | **Who**                                 | **Recommendation**                                                                                                         |
|-----|---------------------------------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| 1   | Accept Revision C                     | Ms. Cruz, Mr. Phillips, 13 July         | Accept for NX-500. Keep the FT-80 hold (step 2.6) until the repeat of TE-4389 is reported.                                 |
| 2   | Release TE-4417                       | Mr. Phillips and Mr. Duncan, in writing | Release. It is inside specification, but with U the 1625 nm loss could be beyond it (up to 3.8 %). State this to the user. |
| 3   | Action on the 22 units                | Ms. Cruz                                | Section 4 (a) to (c).                                                                                                      |
| 4   | Outside calibration of excluded ports | Mr. Duncan, Mr. Phillips                | TE-4601 and TE-4361 first. Then one unit at a time, at the due date.                                                       |
