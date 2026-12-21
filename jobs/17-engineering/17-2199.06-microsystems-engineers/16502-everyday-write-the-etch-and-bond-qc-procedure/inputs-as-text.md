# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Black\_etch\_bond\_reaction\_notes.eml

[Open the file](inputs/Black_etch_bond_reaction_notes.eml) · email, 3 KB

```
From: Gabriel Black <gblack@loganbranchinst.com>
To: Heather Sanchez <hsanchez@loganbranchinst.com>
Cc: Jacob Phillips <jphillips@loganbranchinst.com>
Date: Thu, 08 Oct 2026 16:21:07 -0400
Subject: etch/bond, what we do when it goes wrong

Heather,

What we do at the etcher and the bonder when something is off. Jacob read it over and agrees.

SEND-AHEAD (slot 1)
- Etch it, strip it, measure depth and width on it before slots 2-6 go in.
- Wafer mean inside the lot control limits for depth and width, everything in spec: run the rest. Using the lot limits on one wafer is close enough.
- In spec but the mean is outside the control limits: stop and call me. I change the cycle count. One cycle is about 0.62 um. Techs don't touch the recipe.
- Anything out of spec: stop, hold, NCR. Once the resist is off you can't put a wafer back in the etcher, so shallow is as dead as deep.

DEPTH / WIDTH
- WLI drops out at a site: re-level and try once more. Still nothing, leave it blank. Fewer than 4 sites, call me.
- Depth off: look at RF hours, SF6 flow and platen temp first, then whether the season wafers got run.
- Non-uniformity up: nearly always the helium. Check leak-up rate, then the chuck lip seal, then how the wafer is seated.
- Width off: check the Op 030 develop reading for the lot first. If that was good, it's the C4F8 flow.
- Focus the CD scope on the top edge of the trench, not the floor.

GRASS / RESIDUE
- Soft brownish stuff is leftover polymer. One extra ST-12 strip is allowed, then look again. One only.
- Real grass is silicon needles and no strip will touch it. Reject the die. More than a couple of dies on a wafer, tell me, the chamber wants a clean.

BOND
- More than 2 h since spin dry: clean again, once. Second time, call me.
- Void with a dot in the middle and rings around it is a particle. Can't be fixed. Mark the dies, check the spin dryer and the bench filters.
- Edge not closed, no particle: you can rebond the wafer once, same recipe, then do the whole Op 080 inspection again and note it.
- Current never gets to 10% of peak: leave the wafer in, call me. Usually cathode contact or a heater.
- Bow high: check both heaters with the surface probe. Bow can't be reworked. That's how we found the bad TC in August.
- No wafer gets a second rebond.

SHEAR MONITOR
- First week of the month, before product. Blank silicon and glass pair, CL-4 clean, AB-380, dice 3 x 3 mm coupons, break 5 on SHR-01.
- One bad coupon: bonder stops, product bonded since the last good monitor goes on hold, call me. New monitor has to pass before product runs.

WHO
- Techs run, measure and fill in the sheet. Jacob checks the sheet and closes the lot. I release holds on tools and process. If I'm out, Aisha can release. Keisha needs to hear about any hold the same shift because it moves her schedule.
- Anything on NCR goes to MRB: Heather, me, Aisha.

Gabriel
```

## DS-2210\_RevC\_LBC-2\_wafer\_spec.pdf

[Open the file](inputs/DS-2210_RevC_LBC-2_wafer_spec.pdf) · PDF, 167 KB

```
--- page 1 of 2 ---
1 Part
LBC-2 is a two-meter gas chromatography column etched as a spiral in silicon and closed with anodically bonded
borosilicate glass. It goes into the PGC-40 portable gas chromatograph. The channel sets the gas velocity and the
plate height, so depth and width have to hold across the whole die. This sheet gives the limits that apply at wafer
level, before dicing.
Figure 1. Measurement sites 1 to 5 are the shaded dies C3, C1, E3, C5 and A3.
Logan Branch Instruments, Inc.
DS-2210   Rev C
LBC-2 Micro Column Chip, Wafer-Level Specification
Effective 13 Apr 2026
Company confidential. Printed copies are uncontrolled.
Page 1 of 2

--- page 2 of 2 ---
2 Wafer-level requirements
No.
Characteristic
Requirement
Applies to
Where and how defined
C1
Channel depth
240 ± 12 µm
Every site
Metrology trench, 100 µm wide and 2 mm
long, on the right-hand edge of each die.
Etched with the column. Not the inlet and
outlet ports, which are wider and etch
deeper.
C2
Channel width at the top
100 ± 5 µm
Every site
Same trench, at the top edge, after strip
C3
Depth non-uniformity in a
wafer
2.5% maximum
Every measured
wafer
(highest − lowest) ÷ (2 × wafer mean) × 100
C4
Grass or residue in a
channel
None
Every die
Reject the die
C5
Void touching a channel
or port
None
Every die
Reject the die
C6
Total void area
2.0% maximum
Every wafer
Unbonded area as a share of the area meant
to bond
C7
Bow of the bonded stack
60 µm maximum
Every measured
wafer
Room temperature, glass side up,
unclamped
C8
Crack or chip in the glass
Not within 1 mm of a
channel or port
Every die
Reject the die
C9
Rejected dies
4 of 21 maximum
Every wafer
Etch and bond rejects together. A die
rejected twice counts once.
C10
Bond shear strength
10 MPa minimum,
each coupon
Monthly monitor
3.0 × 3.0 mm coupon. The break must run
through glass or silicon. A break along the
bond line fails at any load.
Rejected dies are marked on the wafer map by die position (A3, C1 and so on) and are scrapped at dicing. They do
not put the wafer on hold unless the count in C9 is exceeded.
3 Revision history
Rev
Date
Change
Approved
A
22 Aug 2023
First issue
A. Watson
B
11 Jun 2024
Non-uniformity limit added
A. Watson
C
13 Apr 2026
Void area limit 3.0% to 2.0%. Shear coupon size set.
A. Watson
Logan Branch Instruments, Inc.
DS-2210   Rev C
LBC-2 Micro Column Chip, Wafer-Level Specification
Effective 13 Apr 2026
Company confidential. Printed copies are uncontrolled.
Page 2 of 2
```

## Fab\_gauge\_register.xlsx

[Open the file](inputs/Fab_gauge_register.xlsx) · Excel workbook, 7 KB

**Sheet: Fab gauges**

| Fab gauge register, printed 10/09/26 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Gauge ID | Description | Used for | Range | Resolution | Gauge R&amp;R<br>(P/T, %) | R&amp;R date | Last cal | Cal due | Status | Notes |
| WLI-01 | White-light interferometer, 5x | Depth | 0–500 µm | 0.1 µm | 14.2 | 2023-03-12 | 2025-02-10 | 2026-02-10 | Out of service | Replaced by WLI-02, waiting for surplus sale |
| WLI-02 | White-light interferometer, 10x long working distance | Depth, deep trenches | 0–600 µm | 0.1 µm | 7.8 | 2026-02-24 | 2026-06-15 | 2027-06-15 | In service | P/T against 240 ± 12 µm. Reaches the floor of a 100 µm wide trench. |
| PRO-01 | Stylus profiler, 60° cone tip | Step height, shallow | 0–100 µm | 0.01 µm | 4.1 | 2025-09-09 | 2026-09-08 | 2027-09-08 | In service | Resist and metal steps only. Tip does not reach a trench floor. |
| CDM-01 | Measuring microscope, 20x, manual edge | Width | 0–500 µm | 0.5 µm | 38 | 2026-02-25 | 2026-04-20 | 2027-04-20 | In service | P/T against 100 ± 5 µm. Saw setup and general looking. |
| CDM-03 | CD microscope, 50x, automatic edge | Width | 0–250 µm | 0.1 µm | 18.6 | 2026-02-25 | 2026-04-21 | 2027-04-21 | In service | P/T against 100 ± 5 µm, single reading |
| MIC-04 | Inspection microscope, 5x to 50x, darkfield | Visual | — | — |   |   | 2026-01-19 | 2027-01-19 | In service | Grass, residue, cracks. Attribute check with 30 dies passed 02/27/26. |
| IMG-01 | Bond imaging station, full-wafer camera and software | Void area | 0–100% | 0.01% | 9.2 | 2026-03-03 | 2026-05-11 | 2027-05-11 | In service | P/T against 0 to 2.0% |
| BOW-01 | Laser bow and warp gauge | Bow | 0–500 µm | 0.1 µm | 6.4 | 2026-03-04 | 2026-07-20 | 2027-07-20 | In service | P/T against 0 to 60 µm |
| SHR-01 | Shear tester, 500 N cell | Shear load | 0–500 N | 1 N |   |   | 2026-08-17 | 2027-08-17 | In service | Destructive, no R&amp;R. Cell checked at 50, 100, 250 N. |
| THK-02 | Film thickness, reflectometer | Resist | 0.5–20 µm | 0.01 µm | 5.5 | 2025-10-14 | 2026-03-16 | 2027-03-16 | In service |   |
| RES-03 | Rinse resistivity meter, wet bench 3 | DI water | 0–18.2 MΩ·cm | 0.1 MΩ·cm |   |   | 2026-05-04 | 2027-05-04 | In service |   |
| TC-11 | Thermocouple reader with type K surface probe | Hot chucks | 0–500 °C | 0.1 °C |   |   | 2026-08-12 | 2027-02-12 | In service | Six-month interval |

## LBC-2\_etch\_bond\_log\_2026.xlsx

[Open the file](inputs/LBC-2_etch_bond_log_2026.xlsx) · Excel workbook, 32 KB

**Sheet: Etch**

| LBC-2 post-etch readings, Op 050, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot | Etch date | Trav rev | Recipe | Wafer | Depth 1<br>(µm) | Depth 2<br>(µm) | Depth 3<br>(µm) | Depth 4<br>(µm) | Depth 5<br>(µm) | Width 1<br>(µm) | Width 2<br>(µm) | Width 3<br>(µm) | Width 4<br>(µm) | Width 5<br>(µm) | Grass, dies |
| 26-001 | 2026-01-12 | E | DR-240 C | 1 | 233.7 | 241.6 | 240.7 | 237.8 | 239.4 | 98 | 99.4 | 98.9 | 99.3 | 98.5 | 0 |
| 26-001 | 2026-01-12 | E | DR-240 C | 6 | 235.2 | 239.1 | 241.2 | 239.6 | 239.3 | 98.3 | 100.3 | 99.7 | 99.1 | 98.7 | 0 |
| 26-002 | 2026-01-19 | E | DR-240 C | 1 | 231.1 | 236.6 | 237.7 | 236.3 | 236.3 | 98.8 | 100.1 | 99 | 99.2 | 100.3 | 0 |
| 26-002 | 2026-01-19 | E | DR-240 C | 6 | 231.9 | 237.8 | 239.1 | 235.1 | 236.9 | 99.5 | 99.1 | 99.8 | 99.9 | 99.2 | 0 |
| 26-003 | 2026-01-26 | E | DR-240 C | 1 | 236.6 | 244.2 | 244.1 | 239.9 | 240.6 | 98.3 | 99 | 99.5 | 98.7 | 98.2 | 0 |
| 26-003 | 2026-01-26 | E | DR-240 C | 6 | 237.4 | 242.7 | 241.3 | 239.4 | 241.5 | 99.4 | 98.8 | 99.6 | 99.2 | 100 | 0 |
| 26-004 | 2026-02-02 | E | DR-240 C | 1 | 228.9 | 237.8 | 239.1 | 235 | 237.7 | 98 | 98.1 | 99.1 | 98.7 | 97.8 | 0 |
| 26-004 | 2026-02-02 | E | DR-240 C | 6 | 230.8 | 236.4 | 237.1 | 235.4 | 235 | 98.8 | 99.7 | 99.4 | 99 | 98.3 | 0 |
| 26-005 | 2026-02-09 | E | DR-240 C | 1 | 231.7 | 239.1 | 239 | 236 | 237.8 | 99.9 | 99.8 | 100.7 | 100.5 | 99.6 | 0 |
| 26-005 | 2026-02-09 | E | DR-240 C | 6 | 233.8 | 238.1 | 239.1 | 236.1 | 237.9 | 100.6 | 100 | 100.6 | 100 | 100.5 | 0 |
| 26-006 | 2026-02-16 | E | DR-240 C | 1 | 236.7 | 240.9 | 241.9 | 238.3 | 239 | 97.9 | 99.5 | 100.1 | 98.9 | 98.7 | 0 |
| 26-006 | 2026-02-16 | E | DR-240 C | 6 | 236.2 | 241 | 241.5 | 239.3 | 241.1 | 98.1 | 99.3 | 99.1 | 98 | 98.5 | 0 |
| 26-007 | 2026-02-23 | E | DR-240 C | 1 | 228.9 | 238 | 239.7 | 234.7 | 236.4 | 100.7 | 100.4 | 101.1 | 99.4 | 100.6 | 0 |
| 26-007 | 2026-02-23 | E | DR-240 C | 6 | 230.9 | 236.4 | 237.8 | 234.2 | 237.4 | 98.8 | 100 | 101.3 | 100.1 | 99.4 | 2 |
| 26-008 | 2026-03-02 | E | DR-240 C | 1 | 232.8 | 239.7 | 241.5 | 238.8 | 240.2 | 96 | 97.7 | 96.8 | 96.7 | 97.3 | 0 |
| 26-008 | 2026-03-02 | E | DR-240 C | 6 | 237.7 | 244 | 243.9 | 240.8 | 241.7 | 96.3 | 97 | 97.6 | 97 | 96.1 | 2 |
| 26-009 | 2026-03-09 | E | DR-240 C | 1 | 232 | 238.1 | 238.2 | 235.8 | 237.2 | 98.7 | 99.4 | 99.6 | 99.4 | 99.3 | 0 |
| 26-009 | 2026-03-09 | E | DR-240 C | 6 | 231.9 | 239.8 | 239.4 | 234.9 | 238.8 | 98.2 | 99.8 | 99.2 | 98.6 | 97.8 | 0 |
| 26-010 | 2026-03-16 | E | DR-240 C | 1 | 232.1 | 238.1 | 240.5 | 237.3 | 237.7 | 98.7 | 99.5 | 99.1 | 100 | 99.5 | 0 |
| 26-010 | 2026-03-16 | E | DR-240 C | 6 | 234.3 | 241 | 242.3 | 236.8 | 238.7 | 99.1 | 99.4 | 100.1 | 99.5 | 97.8 | 0 |
| 26-011 | 2026-03-23 | E | DR-240 C | 1 | 230.3 | 236.1 | 236.2 | 235.2 | 234.7 | 99.5 | 100.4 | 100 | 100.2 | 99.8 | 0 |
| 26-011 | 2026-03-23 | E | DR-240 C | 6 | 229.8 | 234.3 | 236.6 | 233.9 | 235.5 | 100.1 | 101 | 100.8 | 100.8 | 100.6 | 0 |
| 26-012 | 2026-03-30 | E | DR-240 C | 1 | 232.6 | 237.7 | 238.4 | 236.3 | 236.4 | 98.3 | 99.2 | 99.4 | 98.1 | 99 | 0 |
| 26-012 | 2026-03-30 | E | DR-240 C | 6 | 232.4 | 237.5 | 236.9 | 236 | 235.9 | 98.9 | 100.3 | 100.5 | 98.8 | 99.1 | 0 |
| 26-013 | 2026-04-06 | E | DR-240 C | 1 | 234.4 | 239.7 | 242.5 | 238 | 239.8 | 95 | 95.8 | 96.2 | 95.7 | 96.8 | 1 |
| 26-013 | 2026-04-06 | E | DR-240 C | 6 | 235.8 | 242.1 | 243.3 | 239 | 240.4 | 96.3 | 95.8 | 95.7 | 95.5 | 95.4 | 0 |
| 26-014 | 2026-04-13 | E | DR-240 C | 1 | 228.8 | 235.4 | 237 | 231.9 | 234.1 | 99.3 | 100.2 | 101.1 | 100.8 | 98.4 | 0 |
| 26-014 | 2026-04-13 | E | DR-240 C | 6 | 228.9 | 234.5 | 235.8 | 234.2 | 233.3 | 99 | 100.8 | 101.2 | 99.2 | 99 | 0 |
| 26-015 | 2026-04-21 | F | DR-240 D | 1 | 233.7 | 238.9 | 240 | 237.3 | 238.1 | 102.2 | 102.8 | 102.6 | 101.6 | 102.9 | 0 |
| 26-015 | 2026-04-21 | F | DR-240 D | 6 | 235.1 | 240.6 | 241 | 237.1 | 239.1 | 101.9 | 103 | 102.5 | 102 | 102.2 | 0 |
| 26-016 | 2026-04-27 | F | DR-240 D | 1 | 238.2 | 241.6 | 243.3 | 239.4 | 240 | 99.7 | 100.8 | 99.8 | 99.9 | 99.6 | 0 |
| 26-016 | 2026-04-27 | F | DR-240 D | 6 | 237.9 | 241.1 | 243.3 | 239.1 | 239.9 | 101.3 | 101.1 | 101.8 | 100.5 | 100.1 | 0 |
| 26-017 | 2026-05-01 | F | DR-240 D | 1 | 237.3 | 241.5 | 240.7 | 238.2 | 239.6 | 100.4 | 102.1 | 101.5 | 101.3 | 101.6 | 0 |
| 26-017 | 2026-05-01 | F | DR-240 D | 6 | 237.9 | 241.4 | 243.5 | 241.4 | 241.3 | 100.1 | 101.1 | 101.7 | 101 | 100.9 | 0 |
| 26-018 | 2026-05-05 | F | DR-240 D | 1 | 237.6 | 240.9 | 241.3 | 240.3 | 240.3 | 101 | 101 | 102.7 | 102.8 | 101.2 | 0 |
| 26-018 | 2026-05-05 | F | DR-240 D | 6 | 237.8 | 240.4 | 242.8 | 240.1 | 242.7 | 101.3 | 101.4 | 102.2 | 102.7 | 101.5 | 0 |
| 26-019 | 2026-05-11 | F | DR-240 D | 1 | 237.4 | 241.4 | 243.3 | 242 | 240.3 | 100.2 | 101.6 | 100.7 | 100.6 | 100.9 | 0 |
| 26-019 | 2026-05-11 | F | DR-240 D | 6 | 239 | 243.3 | 243.5 | 241.1 | 242.4 | 99.9 | 101.5 | 100.6 | 100.6 | 100.4 | 0 |
| 26-020 | 2026-05-15 | F | DR-240 D | 1 | 237.3 | 240.9 | 241.7 | 238.1 | 240.6 | 100.9 | 101.9 | 101 | 101.8 | 100.9 | 0 |
| 26-020 | 2026-05-15 | F | DR-240 D | 6 | 237.8 | 241.7 | 242.9 | 239.6 | 242 | 100.9 | 101.2 | 101.7 | 100.9 | 101.8 | 1 |
| 26-021 | 2026-05-20 | F | DR-240 D | 1 | 238.5 | 243 | 243 | 241.6 | 241.5 | 102.3 | 102.7 | 102.3 | 101.8 | 102.1 | 1 |
| 26-021 | 2026-05-20 | F | DR-240 D | 6 | 241.9 | 245.5 | 245.7 |   | 244.4 | 101.9 | 103.3 | 104.1 | 101.6 | 102.4 | 0 |
| 26-022 | 2026-05-25 | F | DR-240 D | 1 | 240.2 | 244.6 | 244.5 | 242.5 | 244.2 | 100.8 | 101.7 | 101.7 | 102.4 | 101.6 | 0 |
| 26-022 | 2026-05-25 | F | DR-240 D | 6 | 241.3 | 243.9 | 245 | 242.6 | 242.3 | 100.8 | 101.8 | 101.6 | 101.6 | 100.6 | 1 |
| 26-023 | 2026-05-28 | F | DR-240 D | 1 | 237.3 | 241.6 | 242.1 | 240.1 | 241.7 | 99.1 | 100.4 | 99.8 | 99.6 | 99.9 | 1 |
| 26-023 | 2026-05-28 | F | DR-240 D | 6 | 239 | 241 | 243.4 | 240.1 | 240 | 99.6 | 99.9 | 100.4 | 100 | 99.6 | 0 |
| 26-024E | 2026-06-01 | F | DR-240 D | 1 | 176.7 | 182.4 | 183.1 | 182 | 181.7 | 99.7 | 101 | 101.5 | 100.3 | 100 | 0 |
| 26-024E | 2026-06-01 | F | DR-240 D | 6 | 180.4 | 182.9 | 182.7 | 181.2 | 181.3 | 99.8 | 101.2 | 101 | 100.3 | 99.8 | 0 |
| 26-025 | 2026-06-08 | F | DR-240 D | 1 | 240 | 244 | 244.3 | 243.7 | 242.9 | 101.4 | 102.9 | 102.1 | 102.1 | 103.1 | 0 |
| 26-025 | 2026-06-08 | F | DR-240 D | 6 | 240.5 | 245 | 247.3 | 244.2 | 244.4 | 102.2 | 102.6 | 102.9 | 101.4 | 101.8 | 1 |
| 26-026 | 2026-06-11 | F | DR-240 D | 1 | 236.2 | 239.5 | 240.5 | 238 | 238.8 | 102.1 | 102.6 | 101.9 | 102.3 | 101.8 | 0 |
| 26-026 | 2026-06-11 | F | DR-240 D | 6 | 236.1 | 239.7 | 241.4 | 237.9 | 239.1 | 101.6 | 102.5 | 102.1 | 101.5 | 101.1 | 0 |
| 26-027 | 2026-06-15 | F | DR-240 D | 1 | 233.8 | 239.7 | 241.2 | 236.6 | 238.1 | 101.8 | 102 | 101.8 | 102.6 | 101.7 | 0 |
| 26-027 | 2026-06-15 | F | DR-240 D | 6 | 236.3 | 240.4 | 241.4 | 239.6 | 241.4 | 102.1 | 102.7 | 103.1 | 101.5 | 102 | 1 |
| 26-028 | 2026-06-22 | F | DR-240 D | 1 | 236 | 240.2 | 241.4 | 237.1 | 239.5 | 103.3 | 102.7 | 103.2 | 102.9 | 102.4 | 0 |
| 26-028 | 2026-06-22 | F | DR-240 D | 6 | 237.8 | 241.6 | 241.5 | 239.6 | 240.2 | 102.1 | 103.1 | 103.7 | 102.6 | 102.4 | 0 |
| 26-029 | 2026-06-26 | F | DR-240 D | 1 | 238.2 | 242.6 | 242.1 | 239.7 | 241.1 | 101.2 | 102 | 101.8 | 101.5 | 101.8 | 0 |
| 26-029 | 2026-06-26 | F | DR-240 D | 6 | 240.2 | 243.2 | 245.3 | 241.7 | 243 | 99.9 | 100.3 | 101.8 | 101 | 100.1 | 1 |

… (36 more rows and more columns in the original file)

**Sheet: Bond**

| LBC-2 bond run and post-bond readings, Ops 070 and 080, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot | Bond date | Trav rev | Recipe | Wafer | Peak current<br>(mA) | End current<br>(mA) | Time at voltage<br>(min) | Void area<br>(%) | Bow<br>(µm) | Dies rejected<br>at bond | Tech | Notes |
| 26-001 | 2026-01-13 | E | AB-380 B | 1 | 24.7 | 2.25 | 19 | 0.84 | 46.9 | 0 | RM |   |
| 26-001 | 2026-01-13 | E | AB-380 B | 2 | 27.2 | 2.53 | 22 | 0.54 |   | 1 | RM |   |
| 26-001 | 2026-01-13 | E | AB-380 B | 3 | 25.6 | 2.47 | 23 | 0.48 |   | 0 | RM |   |
| 26-001 | 2026-01-13 | E | AB-380 B | 4 | 24.5 | 2.21 | 21 | 0.55 |   | 0 | RM |   |
| 26-001 | 2026-01-13 | E | AB-380 B | 5 | 25.7 | 2.37 | 17 | 0.59 |   | 0 | RM |   |
| 26-001 | 2026-01-13 | E | AB-380 B | 6 | 27 | 1.95 | 20 | 1.37 | 48.3 | 0 | RM |   |
| 26-002 | 2026-01-22 | E | AB-380 B | 1 | 25.9 | 1.89 | 20 | 0.73 | 42.5 | 0 | JP |   |
| 26-002 | 2026-01-22 | E | AB-380 B | 2 | 25.8 | 1.92 | 18 | 1.24 |   | 1 | JP |   |
| 26-002 | 2026-01-22 | E | AB-380 B | 3 | 28.4 | 2.73 | 23 | 1.26 |   | 0 | JP |   |
| 26-002 | 2026-01-22 | E | AB-380 B | 4 | 25.7 | 2.31 | 21 | 1.02 |   | 0 | JP |   |
| 26-002 | 2026-01-22 | E | AB-380 B | 5 | 28.8 | 2.54 | 19 | 1.01 |   | 2 | JP |   |
| 26-002 | 2026-01-22 | E | AB-380 B | 6 | 26.8 | 2.11 | 22 | 0.81 | 47.3 | 0 | JP |   |
| 26-003 | 2026-01-29 | E | AB-380 B | 1 | 24.6 | 2.33 | 20 | 0.51 | 39 | 0 | TK |   |
| 26-003 | 2026-01-29 | E | AB-380 B | 2 | 27.1 | 2.23 | 23 | 1.69 |   | 1 | TK |   |
| 26-003 | 2026-01-29 | E | AB-380 B | 3 | 26.2 | 1.93 | 23 | 1.08 |   | 0 | TK |   |
| 26-003 | 2026-01-29 | E | AB-380 B | 4 | 29.8 | 2.64 | 20 | 0.77 |   | 0 | TK |   |
| 26-003 | 2026-01-29 | E | AB-380 B | 5 | 28.5 | 2.37 | 19 | 1 |   | 0 | TK |   |
| 26-003 | 2026-01-29 | E | AB-380 B | 6 | 26.1 | 2.53 | 17 | 0.41 | 34.3 | 0 | TK |   |
| 26-004 | 2026-02-04 | E | AB-380 B | 1 | 24.6 | 2.13 | 19 | 1.54 | 42.4 | 0 | JP |   |
| 26-004 | 2026-02-04 | E | AB-380 B | 2 | 24.1 | 2.22 | 18 | 0.79 |   | 0 | JP |   |
| 26-004 | 2026-02-04 | E | AB-380 B | 3 | 26.4 | 1.94 | 22 | 1.08 |   | 0 | JP |   |
| 26-004 | 2026-02-04 | E | AB-380 B | 4 | 24.1 | 1.85 | 20 | 0.54 |   | 1 | JP |   |
| 26-004 | 2026-02-04 | E | AB-380 B | 5 | 25.6 | 1.92 | 20 | 0.44 |   | 0 | JP |   |
| 26-004 | 2026-02-04 | E | AB-380 B | 6 | 23 | 1.79 | 23 | 0.71 | 49.3 | 0 | JP |   |
| 26-005 | 2026-02-10 | E | AB-380 B | 1 | 28.6 | 2.77 | 17 | 0.87 | 50.1 | 0 | JP |   |
| 26-005 | 2026-02-10 | E | AB-380 B | 2 | 24.9 | 1.86 | 18 | 1.09 |   | 1 | JP |   |
| 26-005 | 2026-02-10 | E | AB-380 B | 3 | 27.2 | 2.05 | 21 | 0.58 |   | 0 | JP |   |
| 26-005 | 2026-02-10 | E | AB-380 B | 4 | 27.8 | 2.26 | 17 | 0.7 |   | 0 | JP |   |
| 26-005 | 2026-02-10 | E | AB-380 B | 5 | 27.8 | 2.43 | 19 | 0.53 |   | 1 | JP |   |
| 26-005 | 2026-02-10 | E | AB-380 B | 6 | 26.6 | 2.56 | 23 | 0.91 | 52.1 | 2 | JP |   |
| 26-006 | 2026-02-19 | E | AB-380 B | 1 | 26.2 | 2.08 | 21 | 1.03 | 35.6 | 0 | JP |   |
| 26-006 | 2026-02-19 | E | AB-380 B | 2 | 23.6 | 1.88 | 22 | 0.67 |   | 0 | JP |   |
| 26-006 | 2026-02-19 | E | AB-380 B | 3 | 24.6 | 1.78 | 23 | 0.79 |   | 0 | JP |   |
| 26-006 | 2026-02-19 | E | AB-380 B | 4 | 23.9 | 2.2 | 18 | 0.69 |   | 0 | JP |   |
| 26-006 | 2026-02-19 | E | AB-380 B | 5 | 26.3 | 2.19 | 17 | 0.68 |   | 2 | JP |   |
| 26-006 | 2026-02-19 | E | AB-380 B | 6 | 29.1 | 2.61 | 19 | 0.69 | 35.8 | 0 | JP |   |
| 26-007 | 2026-02-24 | E | AB-380 B | 1 | 27.4 | 2.43 | 19 | 0.52 | 40.4 | 0 | RM |   |
| 26-007 | 2026-02-24 | E | AB-380 B | 2 | 27.8 | 2.58 | 18 | 0.57 |   | 1 | RM |   |
| 26-007 | 2026-02-24 | E | AB-380 B | 3 | 25.8 | 2.18 | 21 | 0.79 |   | 0 | RM |   |
| 26-007 | 2026-02-24 | E | AB-380 B | 4 | 28.2 | 2.04 | 19 | 0.53 |   | 0 | RM |   |
| 26-007 | 2026-02-24 | E | AB-380 B | 5 | 25.3 | 2.08 | 20 | 0.8 |   | 0 | RM |   |
| 26-007 | 2026-02-24 | E | AB-380 B | 6 | 27.8 | 2.61 | 21 | 0.65 | 38.7 | 0 | RM |   |
| 26-008 | 2026-03-03 | E | AB-380 B | 1 | 23.3 | 2.18 | 20 | 0.77 | 42.7 | 0 | JP |   |
| 26-008 | 2026-03-03 | E | AB-380 B | 2 | 24.7 | 2.04 | 18 | 0.6 |   | 1 | JP |   |
| 26-008 | 2026-03-03 | E | AB-380 B | 3 | 27.6 | 2.4 | 18 | 0.95 |   | 0 | JP |   |
| 26-008 | 2026-03-03 | E | AB-380 B | 4 | 29.1 | 2.49 | 17 | 0.99 |   | 0 | JP |   |
| 26-008 | 2026-03-03 | E | AB-380 B | 5 | 26.1 | 1.92 | 17 | 0.38 |   | 0 | JP |   |
| 26-008 | 2026-03-03 | E | AB-380 B | 6 | 25.2 | 2.11 | 17 | 1.89 | 40.9 | 0 | JP |   |
| 26-009 | 2026-03-10 | E | AB-380 B | 1 | 24.9 | 1.95 | 22 | 0.74 | 51.7 | 1 | JP |   |
| 26-009 | 2026-03-10 | E | AB-380 B | 2 | 27 | 1.97 | 23 | 1.29 |   | 0 | JP |   |
| 26-009 | 2026-03-10 | E | AB-380 B | 3 | 25.5 | 2.15 | 21 | 0.6 |   | 0 | JP |   |
| 26-009 | 2026-03-10 | E | AB-380 B | 4 | 26.1 | 2.35 | 21 | 0.6 |   | 0 | JP |   |
| 26-009 | 2026-03-10 | E | AB-380 B | 5 | 25.1 | 2.11 | 23 | 1.11 |   | 0 | JP |   |
| 26-009 | 2026-03-10 | E | AB-380 B | 6 | 25.4 | 2.03 | 23 | 0.65 | 48.3 | 0 | JP |   |
| 26-010 | 2026-03-18 | E | AB-380 B | 1 | 26.6 | 2.5 | 21 | 0.89 | 48.9 | 2 | RM |   |
| 26-010 | 2026-03-18 | E | AB-380 B | 2 | 27.4 | 2.36 | 21 | 0.73 |   | 0 | RM |   |
| 26-010 | 2026-03-18 | E | AB-380 B | 3 | 27.2 | 2.63 | 21 | 0.93 |   | 0 | RM |   |
| 26-010 | 2026-03-18 | E | AB-380 B | 4 | 26 | 2.21 | 22 | 0.81 |   | 0 | RM |   |

… (218 more rows in the original file)

**Sheet: Shear**

| Monthly bond shear monitor, load at break (N) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Date | Trav rev | Monitor | Coupon 1<br>(N) | Coupon 2<br>(N) | Coupon 3<br>(N) | Coupon 4<br>(N) | Coupon 5<br>(N) | Break through | Tech | Notes |
| 2026-01-14 | E | SM-26-01 | 148 | 167 | 165 | 141 | 144 | glass | BY | Load in N, coupon 3.0 x 3.0 mm |
| 2026-02-04 | E | SM-26-02 | 141 | 156 | 147 | 158 | 122 | glass (4), glass and Si (1) | JP |   |
| 2026-03-04 | E | SM-26-03 | 170 | 147 | 158 | 146 | 143 | glass | BY |   |
| 2026-04-23 | F | SM-26-04 | 169 | 175 | 160 | 161 | 173 | glass | JP |   |
| 2026-05-06 | F | SM-26-05 | 151 | 142 | 169 | 154 | 136 | glass | BY |   |
| 2026-06-03 | F | SM-26-06 | 152 | 156 | 146 | 142 | 164 | glass | JP |   |
| 2026-07-08 | F | SM-26-07 | 176 | 160 | 153 | 168 | 173 | glass | BY |   |
| 2026-08-05 | F | SM-26-08 | 159 | 171 | 178 | 160 | 152 | glass | JP |   |
| 2026-09-02 | F | SM-26-09 | 168 | 166 | 178 | 145 | 154 | glass | BY |   |
| 2026-10-05 | F | SM-26-10 | 151 | 139 | 165 | 170 | 153 | glass | JP |   |

## QS-012\_RevC\_SPC\_and\_sampling.pdf

[Open the file](inputs/QS-012_RevC_SPC_and_sampling.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
1 Purpose and scope
This standard sets how sampling, control limits and gauge use are decided for in-process inspection in the wafer
fab. Every QC procedure (QCP) issued for a fab operation follows it. It applies to lots of six 150 mm wafers run on
single-wafer tools.
2 Baseline data
2.1 The baseline is all product lots run since the latest traveler revision that changed a recipe or tool for the
operation. Earlier lots are not used.
2.2 Leave out engineering lots (lot number ends in E).
2.3 Leave out a lot when a closed NCR gives it an assigned cause. Leave it out only for the operations the cause
affected. A lot that looks odd but has no assigned cause stays in.
2.4 At least 20 lots are needed to set control limits. With fewer than 20, use the specification limits alone and say so
in the procedure.
2.5 A wafer needs at least four good sites out of five. Average the sites that are there.
3 Plotted points and control limits
3.1 The five sites on a wafer sit in fixed places and differ from each other in a repeatable way. They are not a
random subgroup, so X-bar and R limits built on the sites are not used here. Plot one point per lot on an individuals
chart.
Kind of characteristic
Plotted point
Limits
Two-sided (depth, width)
Lot mean, which is the mean of the wafer
means
Upper and lower
One-sided with a best value of zero (non-uniformity,
void area, bow)
Highest wafer in the lot
Upper only
3.2 Center line = mean of the plotted points. Limits = center line ± 2.66 × the average moving range. The moving
range is the absolute difference between consecutive baseline lots in date order. Where a lot is left out, take the
difference across the gap.
3.3 Calculate once, after the exclusions in 2.2 and 2.3. Round limits to the same number of decimals as the log.
Non-uniformity is rounded to two decimals.
3.4 Control limits never replace specification limits. Both appear in the procedure and on the data form.
4 Sampling plan
4.1 Sampling follows Ppk, calculated from every individual reading in the baseline with the overall standard deviation
(n − 1). For a one-sided characteristic use the upper side only.
Ppk
Wafers measured per lot of six
Which slots
1.67 and above
1
1
1.33 to below 1.67
2
1 and 6
1.00 to below 1.33
3
1, 3 and 6
Below 1.00
6
All
4.2 Visual inspection and void imaging are done on every wafer. A value worked out from other readings, such as
non-uniformity, follows the sampling of those readings.
Logan Branch Instruments, Inc.
QS-012   Rev C
Sampling, Control Limits and Gauge Use in the Wafer Fab
Effective 09 Feb 2026
Company confidential. Printed copies are uncontrolled.
Page 1 of 2

--- page 2 of 2 ---
4.3 When the new plan measures a different number of wafers than the baseline did, the calculated limits are issued
as interim. Recalculate them after 20 lots on the new plan.
4.4 Recalculate all limits when the traveler changes a recipe or tool, and in any case once a year.
5 Gauges
Gauge R&R, % of tolerance (P/T)
Use
10% or less
Accept. One reading per site.
Above 10%, up to 30%
Conditional. Take three readings at each site, refocusing each time, and record
the average.
Above 30%
Not to be used for acceptance.
The gauge must be in calibration on the day of use. Record the gauge ID and its calibration due date on the data
form.
6 Signals and what they mean
Signal
Action
Any reading outside specification
Lot on hold. Open an NCR on form F-009-1 in the same shift. Disposition
belongs to the Material Review Board: Quality, Process Engineering and
Product Engineering.
Rule 1: plotted point outside a control limit, all
readings in specification
Lot on hold and no new lot starts on that tool until Process Engineering finds the
cause and releases both in writing on the data form. No NCR.
Rule 2: eight points in a row on the same side of
the center line
Lot moves on. Tell Process Engineering in the same shift.
Rule 3: six points in a row rising, or six falling
Lot moves on. Tell Process Engineering in the same shift.
Rules 2 and 3 are read from the running chart kept by the lead technician. Process Engineering answers a hold
within one working day.
7 What a procedure and its data form carry
7.1 The procedure states where its limits come from: the lots and dates in the baseline, how many lots, what was left
out and why, the calculation, the Ppk, and when the limits are due for recalculation.
7.2 The data form carries its form number and revision, the procedure number, lot, traveler revision, gauge IDs and
calibration due dates, every site reading, initials and date for each operation, and the lot disposition. Operating limits
are shown beside the entry.
7.3 Completed forms are kept seven years in the lot folder at Q:\Fab\Lots\[lot number]. Name the file with the form
number and the lot number.
Rev
Date
Change
Approved
A
14 Mar 2022
First issue
H. Sanchez
B
06 Nov 2023
Added section 5, gauges
H. Sanchez
C
09 Feb 2026
Sampling tied to Ppk. Section 7 added.
H. Sanchez
Logan Branch Instruments, Inc.
QS-012   Rev C
Sampling, Control Limits and Gauge Use in the Wafer Fab
Effective 09 Feb 2026
Company confidential. Printed copies are uncontrolled.
Page 2 of 2
```

## QT-02\_RevD\_QCP\_template.docx

[Open the file](inputs/QT-02_RevD_QCP_template.docx) · Word document, 38 KB

**\[Title of procedure\]**

*\[Gray text in brackets is guidance. Delete it. Keep the section numbers and order. If a section does not apply, write "Not applicable".\]*

| **Role**            | **Name** | **Signature** | **Date** |
|---------------------|----------|---------------|----------|
| Prepared by         |          |               |          |
| Process Engineering |          |               |          |
| Product Engineering |          |               |          |
| Quality             |          |               |          |

#### 1 Purpose

*\[One or two sentences.\]*

#### 2 Scope

*\[Product, operations and tools covered. Say what is not covered and where it is.\]*

#### 3 References

*\[Document numbers, with revision where the procedure depends on it.\]*

#### 4 Definitions

*\[Only terms a technician could read two ways.\]*

#### 5 Responsibilities

*\[By role. Name the role, not only the person.\]*

#### 6 Equipment and gauges

*\[Gauge IDs for each measurement.\]*

#### 7 Safety

*\[Hazards at these operations and the EHS document for each.\]*

#### 8 Sampling and control plan

*\[One table: operation, characteristic, specification, control limits, gauge, wafers and sites, where it is recorded.\]*

#### 9 Procedure

*\[Numbered steps in the order the work is done. One action to a step.\]*

#### 10 Reaction plan

*\[For each signal: what the technician does first, who is told, what may be reworked, who releases.\]*

#### 11 Basis for limits

*\[See QS-012 section 7.1.\]*

#### 12 Records

*\[Forms, where they are kept and for how long.\]*

#### 13 Revision history

| **Rev** | **Date** | **Change** | **Author** |
|---------|----------|------------|------------|
|         |          |            |            |

## TR-2210\_RevF\_traveler\_LBC-2.pdf

[Open the file](inputs/TR-2210_RevF_traveler_LBC-2.pdf) · PDF, 63 KB

```
--- page 1 of 2 ---
Lot ____________ Start date ____________ Product LBC-2 Mask set LBC2 Rev 3 Glass lot ____________
Op
Operation
Tool
Recipe or instruction
Settings and limits
Wafers
Init / date
010
Scribe and log in
Bench
WI-2201
Lot of 6, slots 1 to 6, silicon 675 µm
1–6
020
Prime, coat, bake
TRK-1
PR-9
Resist 9.0 ± 0.5 µm
1–6
025
Expose and develop
ALN-2
Mask LBC2-ME Rev 3
WI-2204
1–6
030
Develop inspection, hard bake
CDM-03
WI-2205
Resist opening 98.5 ± 1.0 µm
1, 6
040
Deep etch, send-ahead
DRIE-1
DR-240 Rev D
390 cycles. Pre-run checks in Table 1.
1
042
Strip send-ahead, check depth
and width
ASH-1, wet bench
2
ST-12
O2 plasma 20 min, polymer strip 15 min at 65 °C, rinse, dry
1
044
Deep etch, rest of lot
DRIE-1
DR-240 Rev D
Same settings as Op 040, after send-ahead is released
2–6
045
Strip rest of lot
ASH-1, wet bench
2
ST-12
As Op 042
2–6
050
Post-etch inspection
Metrology
see bench card
DS-2210 C1 to C4
060
Pre-bond clean, silicon and
glass
Wet bench 3
CL-4
Piranha 120 ± 5 °C, 10 min. Rinse to 17.5 MΩ·cm minimum.
Spin dry. Start Op 070 within 2 h of spin dry.
1–6
070
Anodic bond
BND-1
AB-380 Rev C
Pre-run checks in Table 1. Glass on top, cathode on glass. End
when current is at or below 10% of peak and at least 15 min at
voltage. Unload below 100 °C.
1–6
080
Post-bond inspection
Metrology
see bench card
DS-2210 C5 to C9
090
Dice
SAW-1
WI-2217, QCP-027
To die inspection and leak test
1–6
Logan Branch Instruments, Inc.
TR-2210   Rev F
Lot Traveler, LBC-2 Micro Column Chip
Effective 20 Apr 2026
Company confidential. Printed copies are uncontrolled.
Page 1 of 2

--- page 2 of 2 ---
Table 1 Pre-run checks
Read from the tool screen or log before the first wafer of the lot.
Tool
Check
Setting
Allowed
DRIE-1
Recipe loaded
DR-240 Rev D, 390 cycles
Exact
DRIE-1
RF hours since last wet clean
—
40 h maximum
DRIE-1
Season wafers after a wet clean or 24 h idle
2 wafers
Done, or not required
DRIE-1
Base pressure
—
0.05 mTorr maximum
DRIE-1
Platen temperature
10 °C
± 1 °C
DRIE-1
Helium backside pressure
10.0 Torr
± 0.5 Torr
DRIE-1
Helium leak-up rate, wafer clamped
—
15 mTorr/min maximum
DRIE-1
SF6 flow, etch step
300 sccm
± 6 sccm
DRIE-1
C4F8 flow, passivation step
200 sccm
± 4 sccm
BND-1
Recipe loaded
AB-380 Rev C
Exact
BND-1
Top heater temperature
380 °C
± 5 °C
BND-1
Bottom heater temperature
380 °C
± 5 °C
BND-1
Voltage, cathode on glass
−800 V
± 10 V
BND-1
Tool force
400 N
± 20 N
BND-1
Chamber nitrogen pressure
1000 mbar
± 50 mbar
BND-1
Time since spin dry
—
2 h maximum
Safety: piranha at wet bench 3 follows EHS-07. Bonder high voltage and hot chuck follow EHS-11. DRIE gases and chamber opening follow EHS-04.
Rev
Date
Change
Approved
D
11 Jun 2024
Ops 042 and 044 split out, send-ahead wafer added
G. Black
E
03 Nov 2025
Resist to 9.0 µm
G. Black
F
20 Apr 2026
DRIE recipe DR-240 Rev C to Rev D. Bond recipe AB-380 Rev B to Rev C. Table 1 updated.
G. Black
Logan Branch Instruments, Inc.
TR-2210   Rev F
Lot Traveler, LBC-2 Micro Column Chip
Effective 20 Apr 2026
Company confidential. Printed copies are uncontrolled.
Page 2 of 2
```

## bench\_card\_photo.jpg

[Open the file](inputs/bench_card_photo.jpg) · picture, 150 KB

Picture, 1118 x 872 pixels (150 KB).
