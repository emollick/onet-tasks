Rachel,

The 3D model, clearance schedule and profile for Joyce's July 23 meeting are ready. As drawn, the duct bank hits the chilled water return line and is too close to four other active lines. I left Randy's design unchanged.

**What falls short**

| Line | Station | Clearance we have | Clearance we need |
|---|---|---|---|
| Steam tunnel (TUN-501) | 1+65.01 | 18.6 in. | 24 in. |
| 24 in. storm sewer (ST-211) | 2+82.44 | 8.7 in. | 12 in. |
| Chilled water supply (CHS-402) | 3+54.86 | 1.1 in. | 12 in. |
| Chilled water return (CHR-412) | 3+58.86 | Overlaps by 3.7 in. | 12 in. |
| Gas main alongside (GM-702) | 5+90.83 to 7+16.43 | 25.9 in. at the tightest | 36 in. |

- **Other active crossings:** the remaining 12 of 16 meet the standard.
- **Abandoned water main:** WM-390 runs through the concrete at 2+02.00, so its removal needs to go on the drawings.

**What to raise on Thursday**
- **West Garage water service (WS-311, 1+00.00):** it meets by only 2.7 in., based on record depth with no test hole. The test holes found most lines deeper than record, by up to 1.3 ft. If this one is more than 0.22 ft deeper, it fails, so I suggest a test hole there.
- **Steam tunnel:** its elevation comes from 1958 drawings on Plant Datum, which I converted per GIS-07. Nobody measured it in June.
- **Vaults EMH-1 and EMH-9:** these sit at the two ends of the duct bank but aren't in the survey or the extract, so they aren't in the model.

**For Randy**
- **Not tested in Civil 3D:** I checked the model's crossing elevations against the schedule, but I had no copy of Civil 3D to open it in.
- **Attaching it:** if Civil 3D won't attach the DXF directly, open it and save it as a DWG first.
- **Units:** the file is in US survey feet. Attach it at 0,0 with a scale of exactly 1. If the units don't match, it will shift about 2 ft. The start of the duct bank should land at N 1011292.43, E 893486.74.

Sheet 1 of the PDF is the one for the table. Its vertical scale is stretched 10 times so the depths can be read. I added sheet 2, which shows the problem spots in true proportion with a key plan.

Files are in output/:
- EDB-3_3D_utility_model.dxf
- EDB-3_clearance_schedule.xlsx
- EDB-3_profile_11x17.pdf
