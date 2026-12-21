# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WEC-27\_Support\_Calculations.xlsx

[Open the file](output/WEC-27_Support_Calculations.xlsx) · Excel workbook, 117 KB

**Sheet: Summary**

| WEC-27 supporting calculations: summary |   |   |   |   |   |
|---|---|---|---|---|---|
| Goes with the Support Requirements Statement, Winter Endurance Campaign, Pendleton. Every figure on this sheet is a formula. |   |   |   |   |   |
| Result | A | B | C | D | Remarks |
| Start | 2026-10-05 | 2026-11-02 | 2027-01-04 | 2027-03-01 |   |
| Need date / report date | 2026-09-28 | 2026-10-26 | 2026-12-14 | 2027-02-22 | Five working days before the start |
| Flight hours per week | 30 | 75 | 108 | 80 |   |
| Maintenance labor hours per week | 181.017 | 306.073 | 347.579 | 344.69 |   |
| People required | 10 | 21 | 22 | 22 |   |
| People assigned | 11 | 13 | 12 | 14 | Available for the whole phase |
| People to be found | 0 | 8 | 10 | 8 | By specialty; surpluses do not offset |
| New people reporting for the phase | 0 | 8 | 2 | 0 |   |
| Equipment units required | 77 | 90 | 90 | 90 |   |
| Equipment lines short | 5 | 12 | 12 | 12 |   |
| Floor required, sq ft | 4933.61 | 6587.23 | 6587.23 | 6587.23 |   |
| Bay B floor margin, sq ft | 442.385 | -1211.23 | -1211.23 | -1211.23 |   |
| Power required, kVA | 39.26 | 50.69 | 50.69 | 50.69 |   |
| Bay B power margin, kVA | 3.9707 | -7.4593 | -7.4593 | -7.4593 |   |
| Bay B alone is enough? | Yes | NO | NO | NO | If NO, see the two-bay arrangement on the Facility sheet |
| Equipment to obtain |   |   |   |   |   |
| Item | SE ref | Units | Need date | Delivery | Source and result |
| Tow bar, M240 nose gear | SE-02 | 1 | 2026-10-26 | 2026-09-21 | Moses Lake pool: on time |
| Ground power cart, 28 VDC 200 A | SE-03 | 1 | 2026-10-26 | 2026-10-12 | Purchase: on time |
| Engine preheater, ducted | SE-05 | 1 | 2026-10-26 | 2026-10-12 | Purchase: on time |
| De-icing cart, heated glycol, 60 gal | SE-06 | 1 | 2026-10-26 | 2026-11-09 | Purchase: LATE by 14 days |
| Chock and tiedown set, M240 | SE-09 | 1 | 2026-10-26 | 2026-09-14 | Moses Lake pool: on time |
| Inlet, exhaust and pitot cover set, M240 | SE-10 | 2 | 2026-10-26 | 2026-10-05 | Purchase: on time |
| Avionics test set, ATS-240 | SE-23 | 1 | 2026-09-28 | 2026-11-23 | Moses Lake build: LATE by 56 days |
| Mobile generator, 60 kW, towable | SE-30 | 1 | 2026-09-28 | 2026-09-21 | Moses Lake pool: on time |
| Hot bonder and composite repair station | SE-34 | 1 | 2026-09-28 | 2026-10-19 | Purchase: LATE by 21 days |
| Wheeled fire extinguisher, 150 lb | SE-35 | 1 | 2026-10-26 | 2026-10-05 | Purchase: on time |
| Eyewash station, portable, 15 min | SE-37 | 1 | 2026-09-28 | 2026-09-14 | Purchase: on time |
| Tool control cabinet, M240 mechanic set | SE-40 | 1 | 2026-09-28 | 2026-09-28 | Purchase: on time |
| Checks |   |   |   |   |   |
| Check | Result |   |   |   | What to do if it fails |
| On-hand SE references all exist on the equipment list | OK |   |   |   | Correct the reference on the On hand sheet |
| Every task has a frequency in each phase, unless level D | OK |   |   |   | A basis or Per code is not recognized, or a usage rate is zero |
| Task hours add up to specialty hours | OK |   |   |   | A task has people in a column that is not counted |
| No line is short by more in a later phase | OK |   |   |   | Split the line into two requisitions with two need dates |
| Pre-campaign lab units all back by the first need date | OK |   |   |   | Ship earlier, or find cover |
| Rotation plan works for every unit | OK |   |   |   | Change the ship dates on the On hand sheet, columns V and X |
| Posts covered on both shifts | OK |   |   |   | Set a different split |
| Two-bay arrangement fits and stays within power | OK |   |   |   | Change column H on the Facility sheet |
| Every late line is on the Late items sheet | OK |   |   |   | Type the late SE reference in row 4 of the Late items sheet, and plan how the site manages |
| Lockers, fuel storage, yard, Bay B door | OK |   |   |   | See the Facility sheet |
| To rerun for a new flying program |   |   |   |   |   |
| 1. Enter the new figures on the Program sheet, rows 5 to 17, and the requisition and lab ship dates in rows 26 and 27. |   |   |   |   |   |
| 2. If the calendar changes, update the non-working days at the foot of the Factors sheet. |   |   |   |   |   |
| 3. If the stock or people change, update the shaded cells on the On hand and Roster sheets. Columns I to K of On hand hold our reading of the notes. Both sheets have spare rows at the foot. |   |   |   |   |   |
| 4. Read the checks above. Rotation ship dates and the split of equipment between the bays are planner choices and may need resetting. |   |   |   |   |   |
| 5. The workbook holds four phases. Set an unused phase by copying the dates and rates of a phase that stays. |   |   |   |   |   |
| Shaded cells with blue text are inputs. All other figures are formulas. |   |   |   |   |   |

**Sheet: Program**

| Flying program and planning dates |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: FTP-240-27-011 Rev C, 12 August 2026. Shaded cells with blue text are inputs. Change them here and the workbook recalculates. |   |   |   |   |   |
| Phase | A | B | C | D | Remarks |
| Purpose | Shakeout and crew qualification | Mid-duration sensor flights | Endurance block | High-tempo block |   |
| Start | 2026-10-05 | 2026-11-02 | 2027-01-04 | 2027-03-01 |   |
| End | 2026-10-30 | 2026-12-18 | 2027-02-26 | 2027-04-02 | Phase C ends on a Friday, so its last week has five flying days. The average week is not changed. |
| Flying weeks | 4 | 7 | 8 | 5 |   |
| AVs on site | 4 | 6 | 6 | 6 | 240-022 and -023 arrive in the week of 26 October, the last week of Phase A |
| Flying days per week | 5 | 5 | 6 | 5 |   |
| 8-hour shifts per flying day | 1 | 2 | 2 | 2 |   |
| Sorties per week | 10 | 15 | 12 | 20 | Already allows for weather |
| Average sortie, flight hours | 3 | 5 | 9 | 4 |   |
| Most AVs airborne at once | 1 | 2 | 2 | 2 |   |
| Share of sorties needing cold-weather prep | 0.1 | 0.4 | 0.7 | 0.25 |   |
| GCS on site | 2 | 2 | 2 | 2 | On site in all phases |
| GDT on site | 2 | 2 | 2 | 2 | One per GCS |
| System configuration and planning dates |   |   |   |   |   |
| Item | Value |   |   |   |   |
| AV wingspan, ft | 24.5 |   |   |   |   |
| AV length, ft | 14.8 |   |   |   |   |
| AV height, ft | 5.6 |   |   |   |   |
| Engine hours per flight hour | 1.1 |   |   |   |   |
| Fuel burn, gal per engine hour | 2.1 |   |   |   |   |
| Requisition release date | 2026-08-31 |   |   |   |   |
| Lab ship date, pre-campaign units | 2026-08-31 |   |   |   |   |
| Campaign end | 2027-04-02 |   |   |   |   |
| First need date | 2026-09-28 |   |   |   |   |
| Weekly usage and basis counts (used by the task and equipment sheets) |   |   |   |   |   |
| Basis code | A | B | C | D | How it is worked |
| SORT | 10 | 15 | 12 | 20 | Sorties per week |
| FH | 30 | 75 | 108 | 80 | Sorties x average sortie |
| EH | 33 | 82.5 | 118.8 | 88 | Flight hours x engine-hour ratio |
| CWX | 1 | 6 | 8.4 | 5 | Sorties x cold-weather share |
| Maintenance positions and need date | A | B | C | D | LSP-204 reference |
| Maintenance positions | 2 | 2 | 2 | 2 | 6.1: one for every three AVs on site, or part of three |
| Need date | 2026-09-28 | 2026-10-26 | 2026-12-14 | 2027-02-22 | 5.3 and 4.6: five working days before the phase starts; shutdown days do not count |
| Units on site, by code | A | B | C | D | Meaning |
| AV | 4 | 6 | 6 | 6 | Each AV on site |
| FLT | 1 | 2 | 2 | 2 | Each AV airborne at once |
| MP | 2 | 2 | 2 | 2 | Each maintenance position |
| GCS | 2 | 2 | 2 | 2 | Each ground control station |
| GDT | 2 | 2 | 2 | 2 | Each ground data terminal |
| SITE | 1 | 1 | 1 | 1 | Once per site |

**Sheet: Factors**

| LSP-204 planning factors and facility data |   |   |   |
|---|---|---|---|
| Sources: LSP-204 Issue 6, 1 February 2026; FDS-PDT-07 Rev 4, 3 August 2026. |   |   |   |
| LSP-204 factor | Value | Reference | Remarks |
| Paid hours per person per week | 40 | 3 |   |
| Less vacation, holidays and sick leave | 4.4 | 3 |   |
| Less training and safety meetings | 2 | 3 |   |
| Attendance hours (posts) | 33.6 | 3 | 33.6 |
| Less shift turnover, tool issue, records and cleanup | 5.6 | 3 |   |
| Direct labor hours (workload) | 28 | 3 | 28.0 |
| Hours per shift | 8 | 4.2 |   |
| Fraction covered by overtime and drops | 0.25 | 4.4 | A larger fraction rounds up |
| Report / need lead, working days before phase | 5 | 4.6, 5.3 |   |
| Lab turnaround, working days door to door | 15 | 5.4 |   |
| AVs per maintenance position | 3 | 6.1 |   |
| Parked AV clearance, ft added to span and length | 6 | 6.1 |   |
| Maintenance position clearance, ft added to span and length | 10 | 6.1 |   |
| Support equipment footprint multiplier | 1.5 | 6.1, 6.2 |   |
| Tool crib cage, sq ft | 240 | 6.1 |   |
| Circulation and fire lanes | 0.15 | 6.1 | On the sum of the other floor uses |
| Hangar door clearance each side, ft | 5 | 6.2 |   |
| Share of panel capacity that may be used | 0.8 | 6.3 |   |
| Fuel storage, days of use | 10 | 6.4 | Calendar days at the weekly average |
| Fuel trailer distance from hangar, ft | 50 | 6.4 |   |
| Posts per flying shift (4.2) | Posts |   | Remarks |
| AVM | 2 |   | Air vehicle mechanic |
| AVT | 1 |   | Avionics and payload technician |
| DLT | 1 |   | GCS and datalink technician |
| GSM | 0 |   | Ground support equipment mechanic: workload only |
| QAI | 1 |   | Quality inspector: no task workload |
| Building 7 data | Bay B | Bay C | Remarks |
| Clear floor width, ft | 84 | 40 |   |
| Clear floor depth, ft | 64 | 64 |   |
| Hangar door width, ft | 60 | 30 |   |
| Hangar door height, ft | 16 | 16 |   |
| Panel, A | 150 | 100 |   |
| Panel voltage, three-phase | 208 | 208 |   |
| Base load, kVA | 14.5 | 6.1 | Lights, unit heaters, door |
| Available to WEC-27 from | 2026-09-21 | 2026-10-19 | Bay C is not leased. Airport snow equipment is stored there through 16 October |
| SE yard width, ft | 60 |   | Fenced and lit |
| SE yard depth, ft | 40 |   |   |
| SE yard distance from building, ft | 70 |   |   |
| Jet A tank, gal | 1000 |   |   |
| Unassigned lockers | 24 |   |   |
| Airport lease notice, calendar days | 30 |   | In writing, through Layla Wallace |
| Non-working days (Labor Day and the site shutdown). Add others here if the site or the lab declares them. |   |   |   |
| Date |   |   | Reason |
| 2026-09-07 |   |   | Labor Day: Moses Lake lab closed |
| 2026-12-19 |   |   | Site and lab shutdown |
| 2026-12-20 |   |   | Site and lab shutdown |
| 2026-12-21 |   |   | Site and lab shutdown |
| 2026-12-22 |   |   | Site and lab shutdown |
| 2026-12-23 |   |   | Site and lab shutdown |
| 2026-12-24 |   |   | Site and lab shutdown |
| 2026-12-25 |   |   | Site and lab shutdown |
| 2026-12-26 |   |   | Site and lab shutdown |
| 2026-12-27 |   |   | Site and lab shutdown |
| 2026-12-28 |   |   | Site and lab shutdown |
| 2026-12-29 |   |   | Site and lab shutdown |
| 2026-12-30 |   |   | Site and lab shutdown |
| 2026-12-31 |   |   | Site and lab shutdown |

… (8 more rows in the original file)

**Sheet: Equipment**

| Support equipment: required, available, short, and delivery |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: LSA-240-0052 Rev F, 22 June 2026. Required = basis count x quantity per basis + site spare (LSP-204, 5.1). Available comes from the On hand sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Required |   |   |
| SE ref | Nomenclature | Basis of issue | Qty per basis | Site spare | Cal or proof interval, months | Load, kVA each | Demand factor | Length, ft | Width, ft | Kept in | Source | Lead time, weeks | A | B | C |
| SE-01 | Tow tractor, electric, 6,000 lb drawbar | FLT | 1 |   |   | 3.3 | 0.6 | 8 | 4 | Hangar | Moses Lake pool | 5 | 1 | 2 | 2 |
| SE-02 | Tow bar, M240 nose gear | FLT | 1 | 1 |   |   |   | 7 | 1 | Hangar | Moses Lake pool | 3 | 2 | 3 | 3 |
| SE-03 | Ground power cart, 28 VDC 200 A | FLT | 1 | 1 | 12 | 6 | 0.6 | 4 | 2.5 | Hangar | Purchase | 6 | 2 | 3 | 3 |
| SE-04 | Engine start cart | FLT | 1 | 1 |   | 1.5 | 0.4 | 3.5 | 2.5 | Hangar | Purchase | 7 | 2 | 3 | 3 |
| SE-05 | Engine preheater, ducted | FLT | 1 |   |   | 4.5 | 0.7 | 4 | 3 | Hangar | Purchase | 6 | 1 | 2 | 2 |
| SE-06 | De-icing cart, heated glycol, 60 gal | FLT | 1 |   |   | 3 | 0.7 | 6 | 3.5 | Hangar | Purchase | 10 | 1 | 2 | 2 |
| SE-07 | Fuel servicing trailer, Jet A, 100 gal | FLT | 1 |   |   |   |   | 10 | 5 | Outside | Moses Lake pool | 4 | 1 | 2 | 2 |
| SE-08 | Engine oil service unit | SITE | 1 |   |   |   |   | 3 | 2 | Hangar | Purchase | 2 | 1 | 1 | 1 |
| SE-09 | Chock and tiedown set, M240 | AV | 1 |   |   |   |   | 2 | 2 | Hangar | Moses Lake pool | 2 | 4 | 6 | 6 |
| SE-10 | Inlet, exhaust and pitot cover set, M240 | AV | 1 |   |   |   |   |   |   | Hangar | Purchase | 5 | 4 | 6 | 6 |
| SE-12 | Axle jack set, M240 | MP | 1 |   | 12 |   |   | 3 | 2 | Hangar | Moses Lake pool | 3 | 2 | 2 | 2 |
| SE-13 | Tripod jack set, 2-ton | MP | 1 |   | 12 |   |   | 6 | 4 | Hangar | Moses Lake pool | 3 | 2 | 2 | 2 |
| SE-14 | Wing removal sling, M240 | SITE | 1 |   | 12 |   |   | 4 | 2 | Hangar | Moses Lake pool | 4 | 1 | 1 | 1 |
| SE-15 | Portable gantry hoist, 1-ton | SITE | 1 |   | 12 | 1.2 | 0.3 | 12 | 7 | Hangar | Purchase | 6 | 1 | 1 | 1 |
| SE-16 | Engine build and transport stand | MP | 1 |   |   |   |   | 5 | 3.5 | Hangar | Moses Lake pool | 4 | 2 | 2 | 2 |
| SE-17 | Engine run restraint set | SITE | 1 |   | 12 |   |   | 6 | 4 | Outside | Moses Lake pool | 4 | 1 | 1 | 1 |
| SE-18 | Propeller dynamic balancer | SITE | 1 |   | 12 |   |   |   |   | Tool crib | Purchase | 5 | 1 | 1 | 1 |
| SE-19 | Video borescope, 6 mm | SITE | 1 |   |   |   |   |   |   | Tool crib | Purchase | 3 | 1 | 1 | 1 |
| SE-20 | Compression and injector test kit | SITE | 1 |   | 12 |   |   |   |   | Tool crib | Purchase | 3 | 1 | 1 | 1 |
| SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | MP | 1 | 1 | 6 |   |   |   |   | Tool crib | Purchase | 2 | 3 | 3 | 3 |
| SE-22 | Digital multimeter | MP | 2 | 1 | 12 |   |   |   |   | Tool crib | Purchase | 1 | 5 | 5 | 5 |
| SE-23 | Avionics test set, ATS-240 | SITE | 1 | 1 | 12 | 2 | 0.5 | 4 | 2.5 | Hangar | Moses Lake build | 12 | 2 | 2 | 2 |
| SE-24 | Pitot-static tester | SITE | 1 |   | 12 | 0.5 | 0.5 | 2.5 | 2 | Hangar | Purchase | 8 | 1 | 1 | 1 |
| SE-25 | Transponder ramp test set | SITE | 1 |   | 12 |   |   |   |   | Tool crib | Purchase | 8 | 1 | 1 | 1 |
| SE-26 | Battery charger / analyzer, 24 V | MP | 1 |   | 12 | 1.8 | 0.8 | 2 | 2 | Hangar | Purchase | 4 | 2 | 2 | 2 |
| SE-27 | Datalink RF test set | SITE | 1 |   | 12 | 0.8 | 0.5 | 3 | 2.5 | Hangar | Moses Lake pool | 6 | 1 | 1 | 1 |
| SE-28 | Spectrum analyzer, 9 kHz to 18 GHz | SITE | 1 |   | 12 |   |   |   |   | Tool crib | Purchase | 6 | 1 | 1 | 1 |
| SE-29 | Network and fiber test kit | SITE | 1 |   |   |   |   |   |   | Tool crib | Purchase | 2 | 1 | 1 | 1 |
| SE-30 | Mobile generator, 60 kW, towable | GCS | 1 | 1 |   |   |   | 12 | 6 | Outside | Moses Lake pool | 3 | 3 | 3 | 3 |
| SE-31 | UPS load bank | SITE | 1 |   |   |   |   | 2 | 2 | Hangar | Purchase | 4 | 1 | 1 | 1 |
| SE-32 | Aircraft platform scale set, 3-point | SITE | 1 |   | 12 |   |   | 4 | 3 | Hangar | Moses Lake pool | 4 | 1 | 1 | 1 |
| SE-33 | Nitrogen servicing cart, 2-bottle | SITE | 1 |   |   |   |   | 4 | 2.5 | Hangar | Purchase | 3 | 1 | 1 | 1 |
| SE-34 | Hot bonder and composite repair station | SITE | 1 |   | 12 | 3.6 | 0.5 | 8 | 4 | Hangar | Purchase | 7 | 1 | 1 | 1 |
| SE-35 | Wheeled fire extinguisher, 150 lb | FLT | 1 | 1 |   |   |   | 4 | 2.5 | Hangar | Purchase | 5 | 2 | 3 | 3 |
| SE-36 | Fuel spill kit, 55 gal | FLT | 1 | 1 |   |   |   | 2 | 2 | Hangar | Purchase | 1 | 2 | 3 | 3 |
| SE-37 | Eyewash station, portable, 15 min | MP | 1 |   |   |   |   | 2 | 2 | Hangar | Purchase | 2 | 2 | 2 | 2 |
| SE-38 | Hazmat storage locker, 2-hr rated | SITE | 1 |   |   |   |   | 10 | 8 | Outside | Purchase | 10 | 1 | 1 | 1 |
| SE-39 | Flammable liquids cabinet, 45 gal | SITE | 1 |   |   |   |   | 3.6 | 1.5 | Hangar | Purchase | 2 | 1 | 1 | 1 |
| SE-40 | Tool control cabinet, M240 mechanic set | MP | 2 |   |   |   |   | 4 | 2 | Hangar | Purchase | 4 | 4 | 4 | 4 |
| SE-41 | Workbench, 6 ft, with task light | MP | 2 |   |   | 0.6 | 0.6 | 6 | 3 | Hangar | Purchase | 2 | 4 | 4 | 4 |
| SE-42 | Parts rack, 8 ft | SITE | 6 |   |   |   |   | 8 | 3 | Hangar | Purchase | 2 | 6 | 6 | 6 |
| Total | Units |   |   |   |   |   |   |   |   |   |   |   | 77 | 90 | 90 |
| Lines | Lines short |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SE-11 (AV shipping container) was deleted at Rev D. If a line is short by more in a later phase than in the first short phase, the need date shown is for the first phase; the check on the Summary sheet flags it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: On hand**

| On-hand listing: what counts as available |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: PDT asset extract, 14 August 2026, 0712. Columns I to K read the status and notes; columns L onward apply LSP-204, 5.2 and 5.4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Planner reading of the notes |   |   |   |   |   |   | Counted for phase |
| Asset tag | SE ref | Nomenclature | Applies to | Status | Cal or proof load due | Location | Notes | Reserved to another program? | Confirmed return | Expired: can be recalibrated? | Usable? | Calibration action | Back from lab, pre-campaign | Available from | A |
| PDT-6382 | SE-01 | Tow tractor, electric, 6,000 lb drawbar | Common | Serviceable |   | Bldg 7 | Batteries replaced Mar 2026 |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6316 | SE-01 | Tow tractor, electric, 6,000 lb drawbar | Common | In repair |   | Vendor | Drive controller. Vendor confirmed return 11-Sep-2026 |   | 2026-09-11 |   | 1 | Not calibrated |   | 2026-09-11 | 1 |
| PDT-4871 |   | Tow tractor, diesel, 10,000 lb | M180 | Serviceable |   | Bldg 5 | Too heavy for M240 nose gear |   |   |   | 0 |   |   |   | 0 |
| PDT-6441 | SE-02 | Tow bar, M240 nose gear | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-5814 | SE-02 | Tow bar, M240 nose gear | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6104 |   | Tow bar, M180 | M180 | Serviceable |   | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-6637 |   | Tow bar, M180 | M180 | Serviceable |   | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-4299 | SE-03 | Ground power cart, 28 VDC 200 A | Common | Serviceable | 2027-05-14 | Bldg 7 |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-4842 | SE-03 | Ground power cart, 28 VDC 200 A | Common | Serviceable | 2027-06-02 | Bldg 7 |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-5599 | SE-03 | Ground power cart, 28 VDC 200 A | Common | On loan | 2026-12-04 | Moses Lake | Moses Lake flight line. Return date not set |   |   |   | 0 |   |   |   | 0 |
| PDT-6839 | SE-04 | Engine start cart | Common | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6253 | SE-04 | Engine start cart | Common | Serviceable |   | Bldg 7 | New hour meter 14-May-2026 |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4647 | SE-04 | Engine start cart | Common | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6440 | SE-05 | Engine preheater, ducted | Common | Serviceable |   | Bldg 7 | Serviced at end of last season |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4344 | SE-06 | De-icing cart, heated glycol, 60 gal | Common | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4584 | SE-07 | Fuel servicing trailer, Jet A, 100 gal | Common | Serviceable |   | Bldg 7 | Hose test 09-Jul-2026 |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4401 | SE-07 | Fuel servicing trailer, Jet A, 100 gal | Common | Serviceable |   | Bldg 7 | Hose test 09-Jul-2026 |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6129 | SE-08 | Engine oil service unit | Common | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4262 | SE-09 | Chock and tiedown set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-5365 | SE-09 | Chock and tiedown set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-5007 | SE-09 | Chock and tiedown set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-5818 | SE-09 | Chock and tiedown set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-5829 | SE-09 | Chock and tiedown set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4501 |   | Chock and tiedown set, M180 | M180 | Serviceable |   | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-4524 |   | Chock and tiedown set, M180 | M180 | Serviceable |   | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-4981 | SE-10 | Inlet, exhaust and pitot cover set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-5508 | SE-10 | Inlet, exhaust and pitot cover set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4419 | SE-10 | Inlet, exhaust and pitot cover set, M240 | M240 | Serviceable |   | Bldg 7 | Pitot cover streamer missing |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4305 | SE-10 | Inlet, exhaust and pitot cover set, M240 | M240 | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6484 | SE-12 | Axle jack set, M240 | M240 | Serviceable | 2027-01-20 | Bldg 7 |   |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |
| PDT-5119 | SE-12 | Axle jack set, M240 | M240 | Serviceable | 2027-04-30 | Bldg 7 |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-6279 |   | Axle jack set, M180 | M180 | Serviceable | 2026-11-05 | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-5281 | SE-13 | Tripod jack set, 2-ton | Common | Serviceable | 2027-02-10 | Bldg 7 |   |   |   |   | 1 | Rotate |   | On site | 1 |
| PDT-5853 | SE-13 | Tripod jack set, 2-ton | Common | Serviceable | 2027-05-11 | Bldg 7 |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-4255 | SE-13 | Tripod jack set, 2-ton | Common | On loan | 2027-06-08 | Airport shop | Airport maintenance shop. Confirmed back 14-Sep-2026 |   | 2026-09-14 |   | 1 | None due |   | 2026-09-14 | 1 |
| PDT-6180 | SE-14 | Wing removal sling, M240 | M240 | Serviceable | 2026-11-12 | Bldg 7 | Proof load |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |
| PDT-5331 | SE-15 | Portable gantry hoist, 1-ton | Common | Serviceable | 2027-06-30 | Bldg 7 | Proof load |   |   |   | 1 | None due |   | On site | 1 |
| PDT-6888 | SE-16 | Engine build and transport stand | Common | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6489 | SE-16 | Engine build and transport stand | Common | Serviceable |   | Bldg 7 |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-6768 |   | Engine build stand, M180 (two-cylinder) | M180 | Serviceable |   | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-4359 | SE-17 | Engine run restraint set | Common | Serviceable | 2027-03-15 | SE yard | Proof load |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |
| PDT-6296 | SE-18 | Propeller dynamic balancer | Common | Serviceable | 2026-12-09 | Tool crib |   |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |
| PDT-4692 | SE-19 | Video borescope, 6 mm | Common | Serviceable |   | Tool crib |   |   |   |   | 1 | Not calibrated |   | On site | 1 |
| PDT-4609 | SE-20 | Compression and injector test kit | Common | Serviceable | 2027-05-20 | Tool crib |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-4724 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | Common | Serviceable | 2026-09-22 | Tool crib |   |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |
| PDT-6345 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | Common | Serviceable | 2026-11-30 | Tool crib |   |   |   |   | 1 | Rotate |   | On site | 1 |
| PDT-5719 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | Common | Serviceable | 2027-01-15 | Tool crib |   |   |   |   | 1 | Rotate |   | On site | 1 |
| PDT-5726 | SE-22 | Digital multimeter | Common | Serviceable | 2027-04-19 | Tool crib |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-6198 | SE-22 | Digital multimeter | Common | Serviceable | 2027-04-19 | Tool crib |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-6454 | SE-22 | Digital multimeter | Common | Serviceable | 2027-06-07 | Tool crib |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-4487 | SE-22 | Digital multimeter | Common | Serviceable | 2027-06-07 | Tool crib |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-5087 | SE-22 | Digital multimeter | Common | Serviceable | 2027-07-01 | Tool crib |   |   |   |   | 1 | None due |   | On site | 1 |
| PDT-6359 | SE-22 | Digital multimeter | Common | Calibration expired | 2026-06-15 | Tool crib | Tagged out. Leads damaged, hold for disposal |   |   | N | 0 |   |   |   | 0 |
| PDT-4838 | SE-23 | Avionics test set, ATS-240 | Common | Serviceable | 2026-11-18 | Bldg 7 | Only ATS-240 at Pendleton |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |
| PDT-4388 |   | Avionics test set, ATS-180 | M180 | Serviceable | 2027-02-22 | Bldg 5 |   |   |   |   | 0 |   |   |   | 0 |
| PDT-4339 | SE-24 | Pitot-static tester | Common | Serviceable | 2027-01-28 | Bldg 7 |   |   |   |   | 1 | Before | 2026-09-22 | 2026-09-22 | 1 |

… (57 more rows and more columns in the original file)

**Sheet: Tasks**

| Maintenance tasks: weekly frequency and labor hours by phase |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: LSA-240-0037, 31 July 2026. Level D tasks are left out (LSP-204, 2.1). Field MTBM is used where listed (2.3). Support equipment units are the required quantity for the phase (2.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Task no. | Item | Task | Level | Type | Basis | Interval | Per | MTBM predicted, FH | MTBM field, FH | Elapsed hours | AVM | AVT | DLT | GSM | Support equipment |
| A00-01 | Air vehicle | Preflight inspection | O | S | SORT | 1 |   |   |   | 0.75 | 1 | 1 |   |   | SE-03 |
| A00-02 | Air vehicle | Launch: tow to position, engine start, pre-taxi checks, release | O | S | SORT | 1 |   |   |   | 0.75 | 2 |   |   |   | SE-01, 02, 04, 35 |
| A00-03 | Air vehicle | Recovery: safe, chock, tow in | O | S | SORT | 1 |   |   |   | 0.5 | 2 |   |   |   | SE-01, 02, 09 |
| A00-04 | Air vehicle | Postflight inspection | O | S | SORT | 1 |   |   |   | 0.75 | 1 |   |   |   | SE-10 |
| A00-05 | Air vehicle | Refuel and oil service | O | S | SORT | 1 |   |   |   | 0.4 | 2 |   |   |   | SE-07, 08, 36 |
| A00-06 | Air vehicle | Payload shutdown check and mission data download | O | S | SORT | 1 |   |   |   | 0.5 |   | 1 |   |   |   |
| A00-07 | Air vehicle | Daily inspection | O | S | FDAY | 1 | AV |   |   | 1 | 1 |   |   |   |   |
| A00-08 | Air vehicle | 50-hour inspection | O | S | FH | 50 |   |   |   | 4 | 2 |   |   |   | SE-12, 40 |
| A00-09 | Air vehicle | 100-hour inspection (tasks additional to 50-hour) | O | S | FH | 100 |   |   |   | 6 | 2 | 1 |   |   | SE-12, 13 |
| A00-10 | Air vehicle | 250-hour structural inspection (tasks additional to 100-hour) | I | S | FH | 250 |   |   |   | 10 | 2 | 1 |   |   | SE-13, 14, 19 |
| A00-11 | Air vehicle | Wash and corrosion inspection | O | S | CAL | 14 | AV |   |   | 1.5 | 2 |   |   |   |   |
| A00-12 | Air vehicle | Weight and balance check | I | S | CAL | 180 | AV |   |   | 2.5 | 2 |   |   |   | SE-32 |
| A00-13 | Air vehicle | Hard-landing inspection (conditional, planning rate) | O | S | SORT | 120 |   |   |   | 3 | 2 |   |   |   | SE-13 |
| A00-14 | Air vehicle | Cold weather: engine and battery bay preheat | O | S | CWX | 1 |   |   |   | 0.75 | 1 |   |   |   | SE-05 |
| A00-15 | Air vehicle | Cold weather: de-ice and clear-ice check | O | S | CWX | 1 |   |   |   | 0.5 | 2 |   |   |   | SE-06 |
| A01-01 | Airframe | Composite surface repair, minor | I | U | FH |   |   | 350 |   | 6 | 1 |   |   |   | SE-34 |
| A01-02 | Airframe | Composite repair, major (wing or boom) | D | U | FH |   |   | 1400 |   | 38 | 2 |   |   |   |   |
| A02-01 | Powerplant | Engine oil and filter change | O | S | EH | 25 |   |   |   | 1 | 1 |   |   |   | SE-08 |
| A02-02 | Powerplant | Injector and glow plug service | O | S | EH | 50 |   |   |   | 2 | 1 |   |   |   | SE-20 |
| A02-03 | Powerplant | Compression check and borescope | I | S | EH | 100 |   |   |   | 2.5 | 1 |   |   |   | SE-19, 20 |
| A02-04 | Powerplant | Propeller inspection and dynamic balance | O | S | EH | 50 |   |   |   | 1.5 | 2 |   |   |   | SE-17, 18 |
| A02-05 | Powerplant | Engine change, time-expired | I | S | EH | 300 |   |   |   | 8 | 2 | 1 |   |   | SE-15, 16 |
| A02-06 | Powerplant | Engine run after engine change | I | S | EH | 300 |   |   |   | 2 | 3 |   |   |   | SE-17, 35 |
| A02-07 | Powerplant | Engine overhaul | D | S | EH | 300 |   |   |   | 40 | 2 |   |   |   |   |
| A02-08 | Powerplant | Engine change, unscheduled (incl. run) | I | U | FH |   |   | 450 | 310 | 10 | 2 | 1 |   |   | SE-15, 16, 17 |
| A02-09 | Powerplant | Fuel pump remove and replace | O | U | FH |   |   | 380 | 295 | 2.5 | 1 |   |   |   |   |
| A02-10 | Powerplant | Fuel injection / glow system troubleshoot and repair | O | U | FH |   |   | 300 | 220 | 2.75 | 1 | 1 |   |   | SE-20, 22 |
| A02-11 | Powerplant | Exhaust and muffler repair | O | U | FH |   |   | 260 |   | 2 | 1 |   |   |   |   |
| A02-12 | Powerplant | Alternator / regulator remove and replace | O | U | FH |   |   | 500 | 410 | 2.5 | 1 | 1 |   |   | SE-03, 22 |
| A02-13 | Powerplant | Propeller remove and replace | O | U | FH |   |   | 220 | 175 | 1.5 | 2 |   |   |   | SE-18, 21 |
| A03-01 | Fuel system | Fuel leak isolate and repair | O | U | FH |   |   | 210 | 160 | 3.5 | 2 |   |   |   | SE-36 |
| A04-01 | Landing gear | Tire, wheel and brake service | O | S | SORT | 40 |   |   |   | 1.5 | 1 |   |   |   | SE-12, 33 |
| A04-02 | Landing gear | Gear and arresting fitting inspection | O | S | SORT | 75 |   |   |   | 2 | 2 |   |   |   | SE-13 |
| A04-03 | Landing gear | Gear / brake repair | O | U | FH |   |   | 180 | 140 | 2.5 | 2 |   |   |   | SE-12, 13 |
| A05-01 | Flight controls | Servo actuator remove, replace and rig | O | U | FH |   |   | 240 | 190 | 2.5 | 1 | 1 |   |   | SE-21, 23 |
| A06-01 | Avionics | Flight control computer remove and replace | O | U | FH |   |   | 900 |   | 2.5 |   | 1 |   |   | SE-23 |
| A06-02 | Avionics | Flight control computer repair | D | U | FH |   |   | 900 |   | 16 |   | 1 |   |   |   |
| A06-03 | Avionics | INS/GPS remove, replace and align | O | U | FH |   |   | 700 | 620 | 3 |   | 1 |   |   | SE-23 |
| A06-04 | Avionics | Air data system troubleshoot and repair | O | U | FH |   |   | 650 |   | 3 |   | 2 |   |   | SE-24 |
| A06-05 | Avionics | Pitot-static leak check | O | S | CAL | 90 | AV |   |   | 1.5 |   | 2 |   |   | SE-24 |
| A06-06 | Avionics | Software and configuration load verification | O | S | CAL | 28 | AV |   |   | 1 |   | 1 |   |   | SE-23 |
| A06-07 | Avionics | Transponder ramp check | O | S | CAL | 90 | AV |   |   | 1 |   | 1 |   |   | SE-25 |
| A06-08 | Avionics | Transponder remove and replace | O | U | FH |   |   | 1100 |   | 1.5 |   | 1 |   |   | SE-25 |
| A07-01 | Electrical | Backup battery capacity check | O | S | CAL | 30 | AV |   |   | 2 |   | 1 |   |   | SE-26 |
| A07-02 | Electrical | Backup battery remove and replace | O | U | FH |   |   | 320 |   | 1 |   | 1 |   |   | SE-26 |
| A07-03 | Electrical | Harness / connector troubleshoot and repair | O | U | FH |   |   | 150 | 95 | 3.5 |   | 1 |   |   | SE-22 |
| A08-01 | Airborne datalink | Airborne radio / antenna remove and replace | O | U | FH |   |   | 400 | 330 | 2 |   | 1 | 1 |   | SE-27 |
| A09-01 | Payload | Sensor turret remove, replace and boresight | O | U | FH |   |   | 260 | 205 | 3 | 1 | 1 |   |   | SE-23 |
| A09-02 | Payload | Sensor turret repair | D | U | FH |   |   | 260 | 205 | 22 |   | 2 |   |   |   |
| G01-01 | GCS | Daily power-up, BIT and comm check | O | S | FDAY | 1 | GCS |   |   | 0.75 |   |   | 1 |   | SE-30 |
| G01-02 | GCS | Link handover check | O | S | SORT | 1 |   |   |   | 0.5 |   |   | 1 |   |   |
| G01-03 | GCS | Filter and cooling service | O | S | CAL | 14 | GCS |   |   | 1 |   |   | 1 |   |   |
| G01-04 | GCS | 30-day preventive maintenance | O | S | CAL | 30 | GCS |   |   | 4 |   |   | 2 |   | SE-29 |
| G01-05 | GCS | UPS battery load test | I | S | CAL | 90 | GCS |   |   | 2 |   |   | 1 |   | SE-31 |
| G01-06 | GCS | Operator workstation repair | O | U | FH |   |   | 240 |   | 2 |   |   | 1 |   | SE-29 |
| G01-07 | GCS | Server / software restore | O | U | FH |   |   | 180 | 130 | 3 |   |   | 1 |   | SE-29 |
| G01-08 | GCS | Shelter HVAC repair | O | U | FH |   |   | 300 | 210 | 3 |   |   |   | 1 | SE-22 |

… (19 more rows and more columns in the original file)

**Sheet: Roster**

| People assigned to WEC-27, by phase |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Pendleton Maintenance Roster, 14 August 2026. Availability dates only; personal reasons are left out. A person counts for a phase if available for all of it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Employee no. | Specialty | Role | Program now | Available from | Available to | Away from | Away to | A | B | C | D | Remarks |
| E35768 | AVM | Crew chief | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E44656 | AVM |   | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E58477 | AVM |   | WEC-27 | 2026-10-05 |   | 2027-01-04 | 2027-02-26 | 1 | 1 | 0 | 1 | Not available 4 January to 26 February 2027 |
| E61418 | AVM |   | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E37408 | AVM | Crew chief | M180 | 2027-01-04 |   |   |   | 0 | 0 | 1 | 1 | Released by M180 after 18 December 2026 |
| E51478 | AVM |   | M180 |   |   |   |   | 0 | 0 | 0 | 0 | M180 sustaining, not available |
| E59989 | AVM |   | M180 |   |   |   |   | 0 | 0 | 0 | 0 | M180 sustaining, not available |
| E32977 | AVT | Lead technician | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E60099 | AVT |   | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E56077 | AVT |   | M180 | 2027-03-01 |   |   |   | 0 | 0 | 0 | 1 | Released by M180 after 26 February 2027 |
| E36006 | DLT | Lead technician | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E67410 | DLT |   | WEC-27 | 2026-10-19 |   |   |   | 0 | 1 | 1 | 1 | GCS Block 3 course through 16 October. On site for the last two weeks of Phase A |
| E56507 | DLT |   | M180 |   |   |   |   | 0 | 0 | 0 | 0 | M180 sustaining, not available |
| E21273 | GSM |   | WEC-27 | 2026-10-05 | 2026-12-18 |   |   | 1 | 1 | 0 | 0 | Last day 18 December 2026. Replacement requisition not open |
| E28958 | QAI | Inspector | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E75295 | QAI | Inspector | WEC-27 | 2026-10-26 |   |   |   | 0 | 1 | 1 | 1 | Inspection stamp authority due 23 October 2026 |
| E24705 | SML | Site maintenance lead | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E51162 | SUP | Supply and tool crib | WEC-27 | 2026-10-05 |   |   |   | 1 | 1 | 1 | 1 |   |
| E59250 | SUP | Supply and tool crib | M180 |   |   |   |   | 0 | 0 | 0 | 0 | M180 sustaining, not available |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | Spare row for a person found |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |
|   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |

**Sheet: Manning**

| Manning by phase and specialty |   |   |   |   |   |
|---|---|---|---|---|---|
| LSP-204, sections 2 to 4. Requirement is the larger of workload and posts, then rounded. |   |   |   |   |   |
| Weekly labor hours | A | B | C | D | How it is worked |
| AVM | 103.826 | 189.503 | 213.359 | 216.773 | Tasks sheet: times per week x elapsed hours x people |
| AVT | 24.7777 | 45.3331 | 50.5664 | 52.9442 |   |
| DLT | 27.5757 | 33.4226 | 36.877 | 36.2945 |   |
| GSM | 24.8377 | 37.8137 | 46.7764 | 38.6793 |   |
| Total | 181.017 | 306.073 | 347.579 | 344.69 |   |
| Workload requirement, people | A | B | C | D | How it is worked |
| AVM | 3.7081 | 6.768 | 7.62 | 7.7419 | 4.1: weekly hours / 28.0 |
| AVT | 0.8849 | 1.619 | 1.8059 | 1.8909 |   |
| DLT | 0.9848 | 1.1937 | 1.317 | 1.2962 |   |
| GSM | 0.8871 | 1.3505 | 1.6706 | 1.3814 |   |
| Post requirement, people | A | B | C | D | How it is worked |
| AVM | 2.381 | 4.7619 | 5.7143 | 4.7619 | 4.2: posts x shifts per week x 8 / 33.6 |
| AVT | 1.1905 | 2.381 | 2.8571 | 2.381 |   |
| DLT | 1.1905 | 2.381 | 2.8571 | 2.381 |   |
| GSM | 0 | 0 | 0 | 0 |   |
| QAI | 1.1905 | 2.381 | 2.8571 | 2.381 |   |
| Larger of the two | A | B | C | D | How it is worked |
| AVM | 3.7081 | 6.768 | 7.62 | 7.7419 | 4.3: the larger, not the sum |
| AVT | 1.1905 | 2.381 | 2.8571 | 2.381 |   |
| DLT | 1.1905 | 2.381 | 2.8571 | 2.381 |   |
| GSM | 0.8871 | 1.3505 | 1.6706 | 1.3814 |   |
| QAI | 1.1905 | 2.381 | 2.8571 | 2.381 |   |
| REQUIRED, people | A | B | C | D | How it is worked |
| AVM | 4 | 7 | 8 | 8 | 4.4: 0.25 or less is dropped, more rounds up, minimum one. 4.5: one SML; one SUP per shift |
| AVT | 1 | 3 | 3 | 3 |   |
| DLT | 1 | 3 | 3 | 3 |   |
| GSM | 1 | 2 | 2 | 2 |   |
| QAI | 1 | 3 | 3 | 3 |   |
| SML | 1 | 1 | 1 | 1 |   |
| SUP | 1 | 2 | 2 | 2 |   |
| Total | 10 | 21 | 22 | 22 |   |
| ASSIGNED, people | A | B | C | D | How it is worked |
| AVM | 4 | 4 | 4 | 5 | Roster sheet: available for the whole phase |
| AVT | 2 | 2 | 2 | 3 |   |
| DLT | 1 | 2 | 2 | 2 |   |
| GSM | 1 | 1 | 0 | 0 |   |
| QAI | 1 | 2 | 2 | 2 |   |
| SML | 1 | 1 | 1 | 1 |   |
| SUP | 1 | 1 | 1 | 1 |   |
| Total | 11 | 13 | 12 | 14 |   |
| TO BE FOUND, people short in the phase | A | B | C | D | How it is worked |
| AVM | 0 | 3 | 4 | 3 | Required less assigned. A surplus in one specialty does not offset another |
| AVT | 0 | 1 | 1 | 0 |   |
| DLT | 0 | 1 | 1 | 1 |   |
| GSM | 0 | 1 | 2 | 2 |   |
| QAI | 0 | 1 | 1 | 1 |   |
| SML | 0 | 0 | 0 | 0 |   |
| SUP | 0 | 1 | 1 | 1 |   |
| Total | 0 | 8 | 10 | 8 |   |
| New people first needed in the phase | A | B | C | D | How it is worked |
| AVM | 0 | 3 | 1 | 0 | Shortage above the largest shortage of any earlier phase |
| AVT | 0 | 1 | 0 | 0 |   |
| DLT | 0 | 1 | 0 | 0 |   |
| GSM | 0 | 1 | 1 | 0 |   |
| QAI | 0 | 1 | 0 | 0 |   |
| SML | 0 | 0 | 0 | 0 |   |
| SUP | 0 | 1 | 0 | 0 |   |

… (22 more rows in the original file)

**Sheet: Calibration**

| Calibration and proof-load plan |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| LSP-204, 5.4. Lists fill themselves from the On hand sheet. Rotation ship dates are planner inputs on the On hand sheet, columns V and X. |   |   |   |   |   |   |   |   |   |
| 1. To the Moses Lake lab before the campaign |   |   |   |   |   |   |   |   |   |
| Asset tag | SE ref | Nomenclature | Due now | Ship | Back on site | First need date | Latest ship date | In time? | Why before and not by rotation |
| PDT-6484 | SE-12 | Axle jack set, M240 | 2027-01-20 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-6180 | SE-14 | Wing removal sling, M240 | 2026-11-12 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-4359 | SE-17 | Engine run restraint set | 2027-03-15 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-6296 | SE-18 | Propeller dynamic balancer | 2026-12-09 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-4724 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | 2026-09-22 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Expires before the first need date |
| PDT-4838 | SE-23 | Avionics test set, ATS-240 | 2026-11-18 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-4339 | SE-24 | Pitot-static tester | 2027-01-28 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-5840 | SE-26 | Battery charger / analyzer, 24 V | 2026-10-30 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-6465 | SE-27 | Datalink RF test set | 2027-03-02 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Falls due in the campaign, no spare on hand |
| PDT-4719 | SE-28 | Spectrum analyzer, 9 kHz to 18 GHz | 2026-07-31 | 2026-08-31 | 2026-09-22 | 2026-09-28 | 2026-09-04 | Yes | Already expired |
| 2. By rotation during the campaign |   |   |   |   |   |   |   |   |   |
| Asset tag | SE ref | Nomenclature | Due | Ship | Back on site | Units left at site | Units needed | Plan works? | Remarks |
| PDT-5281 | SE-13 | Tripod jack set, 2-ton | 2027-02-10 | 2027-01-11 | 2027-02-01 | 2 | 2 | Yes | Spare or surplus unit covers the turnaround |
| PDT-6345 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | 2026-11-30 | 2026-11-02 | 2026-11-23 | 2 | 2 | Yes | Spare or surplus unit covers the turnaround |
| PDT-5719 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | 2027-01-15 | 2026-11-23 | 2026-12-14 | 2 | 2 | Yes | Spare or surplus unit covers the turnaround |
| PDT-4724 | SE-21 | Torque wrench set, 5 in-lb to 150 ft-lb | 2027-02-28 | 2027-02-08 | 2027-03-01 | 2 | 2 | Yes | Second trip: sent before the campaign, falls due again before it ends |
| "Plan works" means the unit leaves before it falls due, enough units stay at the site, and no other unit of the same line is away at the same time. |   |   |   |   |   |   |   |   |   |

**Sheet: Facility**

| Hangar, yard, power, fuel and lockers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| LSP-204, section 6, against FDS-PDT-07 Rev 4. |   |   |   |   |   |   |   |   |   |   |
| All equipment in Bay B | A | B | C | D |   |   |   |   |   |   |
| AVs in maintenance positions, sq ft | 1711.2 | 1711.2 | 1711.2 | 1711.2 |   |   |   |   |   |   |
| Parked AVs, sq ft | 1268.8 | 2537.6 | 2537.6 | 2537.6 |   |   |   |   |   |   |
| Support equipment kept in the hangar, sq ft | 1070.1 | 1239.22 | 1239.22 | 1239.22 |   |   |   |   |   |   |
| Tool crib cage, sq ft | 240 | 240 | 240 | 240 |   |   |   |   |   |   |
| Circulation and fire lanes, sq ft | 643.515 | 859.204 | 859.204 | 859.204 |   |   |   |   |   |   |
| Floor required, sq ft | 4933.61 | 6587.23 | 6587.23 | 6587.23 |   |   |   |   |   |   |
| Bay B clear floor, sq ft | 5376 | 5376 | 5376 | 5376 |   |   |   |   |   |   |
| Margin, sq ft (negative = short) | 442.385 | -1211.23 | -1211.23 | -1211.23 |   |   |   |   |   |   |
| Equipment load, kVA | 24.76 | 36.19 | 36.19 | 36.19 |   |   |   |   |   |   |
| Bay B base load, kVA | 14.5 | 14.5 | 14.5 | 14.5 |   |   |   |   |   |   |
| Power required, kVA | 39.26 | 50.69 | 50.69 | 50.69 |   |   |   |   |   |   |
| 80 percent of panel P-B, kVA | 43.2307 | 43.2307 | 43.2307 | 43.2307 |   |   |   |   |   |   |
| Margin, kVA (negative = short) | 3.9707 | -7.4593 | -7.4593 | -7.4593 |   |   |   |   |   |   |
| Does Bay B alone do? | Yes | NO | NO | NO |   |   |   |   |   |   |
| Late Phase A: Phase B equipment delivered, four AVs still on site, Bay C not yet open |   |   |   |   |   |   |   |   |   |   |
| Floor required in Bay B, sq ft | 5128.11 | Fits |   |   |   |   |   |   |   |   |
| Power if all of it is plugged in, kVA | 50.69 | OVER LIMIT |   |   |   |   |   |   |   |   |
| Two-bay arrangement for the busiest phase (equipment split set in column H of the table below) |   |   |   |   |   |   |   |   |   |   |
|   | Bay B | Bay C | Result |   |   |   |   |   |   |   |
| AVs, sq ft | 4248.8 | 0 |   |   |   |   |   |   |   |   |
| Support equipment, sq ft | 393 | 846.225 |   |   |   |   |   |   |   |   |
| Tool crib cage, sq ft | 0 | 240 |   |   |   |   |   |   |   |   |
| Circulation, sq ft | 696.27 | 162.934 |   |   |   |   |   |   |   |   |
| Floor required, sq ft | 5338.07 | 1249.16 |   |   |   |   |   |   |   |   |
| Clear floor, sq ft | 5376 | 2560 |   |   |   |   |   |   |   |   |
| Margin, sq ft | 37.93 | 1310.84 | Fits |   |   |   |   |   |   |   |
| Power required, kVA | 37.2 | 19.59 |   |   |   |   |   |   |   |   |
| 80 percent of panel, kVA | 43.2307 | 28.8205 |   |   |   |   |   |   |   |   |
| Margin, kVA | 6.0307 | 9.2305 | Within limit |   |   |   |   |   |   |   |
| Tool crib cage goes in bay (B or C) | C |   |   |   |   |   |   |   |   |   |
| Other facility checks |   |   |   |   |   |   |   |   |   |   |
| Item | Required | Site has | Result |   | Remarks |   |   |   |   |   |
| AV through Bay B door, width in ft | 34.5 | 60 | OK |   | Wingspan plus 5 ft each side |   |   |   |   |   |
| AV through Bay C door, width in ft | 34.5 | 30 | TOO NARROW |   | All AVs therefore stay in Bay B |   |   |   |   |   |
| AV height at either door, ft | 5.6 | 16 | OK |   |   |   |   |   |   |   |
| SE yard, sq ft | 630 | 2400 | OK |   | Fuel trailers, restraint set, generators, hazmat locker. Generators on the apron would reduce this |   |   |   |   |   |
| Fuel trailer distance from hangar, ft | 50 | 70 | OK |   | SE yard is 70 ft from the building |   |   |   |   |   |
| Outside equipment by phase (A to D), sq ft | 555 | 630 | 630 | 630 |   |   |   |   |   |   |
| AV fuel by phase (A to D), gal per week | 69.3 | 173.25 | 249.48 | 184.8 |   |   |   |   |   |   |
| Jet A storage, gal | 356.4 | 1000 | OK |   | Ten calendar days at the busiest weekly average. AV fuel only; no generator burn rate is given in the sources |   |   |   |   |   |
| Same, as ten flying days, gal | 415.8 | 1000 | OK |   | Stricter reading; same result |   |   |   |   |   |
| Lockers | 23 | 24 | OK |   | Highest number on site, including people reporting for the next phase |   |   |   |   |   |
| Bay C lease |   |   |   |   |   |   |   |   |   |   |
| Bay C needed by | 2026-10-26 | Need date of the first phase that does not fit Bay B. Same week as the last two AVs arrive |   |   |   |   |   |   |   |   |
| Bay C open to lease from | 2026-10-19 |   |   |   |   |   |   |   |   |   |
| Lease start planned | 2026-10-19 | Gives a week to move in |   |   |   |   |   |   |   |   |
| Latest notice for that start | 2026-09-18 | Last working day at least 30 calendar days before |   |   |   |   |   |   |   |   |
| Latest notice to meet the need date | 2026-09-25 | No time to move in |   |   |   |   |   |   |   |   |
| In time? | Yes |   |   |   |   |   |   |   |   |   |
| Equipment split between the bays at the busiest quantity. Column H is an input. |   |   |   |   |   |   |   |   |   |   |
| Support equipment | SE ref | Kept in | Most required | Floor each, sq ft | Load each, kVA | Quantity in Bay B | Bay B, sq ft | Bay C, sq ft | Bay B, kVA | Bay C, kVA |
| Tow tractor, electric, 6,000 lb drawbar | SE-01 | Hangar | 2 | 48 | 1.98 | 0 | 0 | 96 | 0 | 3.96 |
| Tow bar, M240 nose gear | SE-02 | Hangar | 3 | 10.5 | 0 | 0 | 0 | 31.5 | 0 | 0 |
| Ground power cart, 28 VDC 200 A | SE-03 | Hangar | 3 | 15 | 3.6 | 3 | 45 | 0 | 10.8 | 0 |
| Engine start cart | SE-04 | Hangar | 3 | 13.125 | 0.6 | 0 | 0 | 39.375 | 0 | 1.8 |
| Engine preheater, ducted | SE-05 | Hangar | 2 | 18 | 3.15 | 2 | 36 | 0 | 6.3 | 0 |
| De-icing cart, heated glycol, 60 gal | SE-06 | Hangar | 2 | 31.5 | 2.1 | 0 | 0 | 63 | 0 | 4.2 |

… (35 more rows in the original file)

**Sheet: Late items**

| Exposure until late equipment arrives |   |   |   |   |
|---|---|---|---|---|
| Flying between the phase start and the delivery date, and how much of it calls for the missing item. |   |   |   |   |
| Item | SE-06 | SE-23 | SE-34 | How it is worked |
| Need date | 2026-10-26 | 2026-09-28 | 2026-09-28 | Equipment sheet |
| Delivery date | 2026-11-09 | 2026-11-23 | 2026-10-19 | Equipment sheet |
| Flying weeks without it, Phase A | 0 | 4 | 2 | Phase start to the day before delivery |
| Flying weeks without it, Phase B | 1 | 3 | 0 |   |
| Flying weeks without it, Phase C | 0 | 0 | 0 |   |
| Flying weeks without it, Phase D | 0 | 0 | 0 |   |
| Flight hours without it | 75 | 345 | 60 | Weeks x weekly flight hours |
| Cold-weather sorties in that time (de-icing cart) | 6 |   |   | Planning share of sorties |
| Unscheduled defects needing the item, expected | 0 | 4.4385 | 0.1714 | Tasks sheet: unscheduled tasks that list the item |
| Use of the item, hours per week: Phase A | 0.5 | 2.0623 | 0.5143 | Elapsed hours of the tasks that list the item |
| Use of the item, hours per week: Phase B | 3 | 4.1556 | 1.2857 |   |
| Row 4 holds the lines that are late on Rev C. If a rerun shows a different late line on the Equipment sheet, type its SE reference in row 4. |   |   |   |   |

## WEC-27\_Support\_Requirements\_Statement.docx

[Open the file](output/WEC-27_Support_Requirements_Statement.docx) · Word document, 131 KB

**WEC-27 Winter Endurance Campaign, Pendleton Flight Operations**  
Model 240 Sandhill \| 21 August 2026 \| For approval at the readiness review, 27 August 2026

##### Summary

Phase A can start on 5 October with the people and floor space already assigned, if the equipment and calibration actions below start on 31 August. Phase B cannot start on 2 November without eight more people and a second hangar bay.

- **People.** The campaign needs 10 maintenance people in Phase A, 21 in Phase B and 22 in Phases C and D. Ten people must be found: eight to report by 26 October and two by 14 December.

- **Equipment.** Twelve of the 41 equipment lines are short, 13 units in all. Nine lines arrive by their need dates. Three arrive late: the second avionics test set (23 November), the hot bonder (19 October) and the second de-icing cart (9 November). The site can fly until they arrive, with the limits in Table 9.

- **Calibration.** Ten units must go to the Moses Lake lab on 31 August, and no later than 4 September. One is the only avionics test set at Pendleton.

- **Hangar.** Bay B is enough for Phase A only. From 26 October the site also needs Bay C. Written notice must reach the airport by 18 September for a lease from 19 October.

**The review is asked to approve** the requirements in Sections 2 to 5, the lease of Bay C, the release of the 12 equipment lines on 31 August, and the way the site will work until the three late items arrive.

#### 1. Basis

This statement is worked from the flying program at Revision C. Need and report dates are five working days before each phase starts. Shutdown days are not counted.

|                                   | **Phase A**                     | **Phase B**                 | **Phase C**          | **Phase D**         |
|-----------------------------------|---------------------------------|-----------------------------|----------------------|---------------------|
| Purpose                           | Shakeout and crew qualification | Mid-duration sensor flights | Endurance block      | High-tempo block    |
| Dates                             | 5 Oct to 30 Oct 2026            | 2 Nov to 18 Dec 2026        | 4 Jan to 26 Feb 2027 | 1 Mar to 2 Apr 2027 |
| Flying weeks                      | 4                               | 7                           | 8                    | 5                   |
| AVs on site                       | 4                               | 6                           | 6                    | 6                   |
| Flying days per week              | 5                               | 5                           | 6                    | 5                   |
| 8-hour shifts per flying day      | 1                               | 2                           | 2                    | 2                   |
| Sorties per week                  | 10                              | 15                          | 12                   | 20                  |
| Average sortie, flight hours      | 3                               | 5                           | 9                    | 4                   |
| Flight hours per week             | 30                              | 75                          | 108                  | 80                  |
| Most AVs airborne at once         | 1                               | 2                           | 2                    | 2                   |
| Sorties needing cold-weather prep | 10%                             | 40%                         | 70%                  | 25%                 |
| Maintenance positions             | 2                               | 2                           | 2                    | 2                   |
| **Need and report date**          | **28 Sep 2026**                 | **26 Oct 2026**             | **14 Dec 2026**      | **22 Feb 2027**     |

Table 1. Flying program and planning dates

Two GCS and two GDT are on site in all phases. AVs 240-022 and -023 arrive in the week of 26 October, so the site holds six AVs from the last week of Phase A.

##### Source documents

- FTP-240-27-011 Rev C, WEC-27 Flying Program, 12 August 2026

- LSP-204 Issue 6, Site Support Planning Factors, 1 February 2026

- LSA-240-0037, Maintenance Task Analysis Extract, 31 July 2026

- LSA-240-0052 Rev F, Support Equipment Requirements List, 22 June 2026

- Pendleton on-hand listing, 14 August 2026, and Pendleton maintenance roster, 14 August 2026

- FDS-PDT-07 Rev 4, Building 7 Facility Data Sheet, 3 August 2026

##### Assumptions

- Requisitions are released on 31 August 2026 and units for the lab leave the same day.

- Labor Day and the shutdown of 19 December to 3 January are the only non-working days. The sources list no others.

- Delivery dates are the listed lead times. No supplier has been asked to confirm them.

Spares (LSP-210) and cost are not covered. The workbook WEC-27_Support_Calculations.xlsx holds the calculations.

#### 2. Manning

| **Specialty**                           | **Required** |        |        |        | **Assigned** |        |        |        | **To be found** |       |        |       |
|-----------------------------------------|--------------|--------|--------|--------|--------------|--------|--------|--------|-----------------|-------|--------|-------|
|                                         | **A**        | **B**  | **C**  | **D**  | **A**        | **B**  | **C**  | **D**  | **A**           | **B** | **C**  | **D** |
| Air vehicle mechanic (AVM)              | 4            | 7      | 8      | 8      | 4            | 4      | 4      | 5      | –               | 3     | 4      | 3     |
| Avionics and payload technician (AVT)   | 1            | 3      | 3      | 3      | 2            | 2      | 2      | 3      | –               | 1     | 1      | –     |
| GCS and datalink technician (DLT)       | 1            | 3      | 3      | 3      | 1            | 2      | 2      | 2      | –               | 1     | 1      | 1     |
| Ground support equipment mechanic (GSM) | 1            | 2      | 2      | 2      | 1            | 1      | –      | –      | –               | 1     | 2      | 2     |
| Quality inspector (QAI)                 | 1            | 3      | 3      | 3      | 1            | 2      | 2      | 2      | –               | 1     | 1      | 1     |
| Site maintenance lead (SML)             | 1            | 1      | 1      | 1      | 1            | 1      | 1      | 1      | –               | –     | –      | –     |
| Supply and tool crib technician (SUP)   | 1            | 2      | 2      | 2      | 1            | 1      | 1      | 1      | –               | 1     | 1      | 1     |
| **Total**                               | **10**       | **21** | **22** | **22** | **11**       | **13** | **12** | **14** | **–**           | **8** | **10** | **8** |

Table 2. People required, assigned and to be found, by phase

“Assigned” counts people available for the whole phase. In Phase A the site has one AVT more than it needs. That surplus does not fill a gap in another specialty.

| **Specialty**        | **Phase A** | **Phase B** | **Phase C** | **Phase D** | **Set by** |
|----------------------|-------------|-------------|-------------|-------------|------------|
| AVM                  | 3.71 / 2.38 | 6.77 / 4.76 | 7.62 / 5.71 | 7.74 / 4.76 | Workload   |
| AVT                  | 0.88 / 1.19 | 1.62 / 2.38 | 1.81 / 2.86 | 1.89 / 2.38 | Posts      |
| DLT                  | 0.98 / 1.19 | 1.19 / 2.38 | 1.32 / 2.86 | 1.30 / 2.38 | Posts      |
| GSM                  | 0.89 / none | 1.35 / none | 1.67 / none | 1.38 / none | Workload   |
| QAI                  | none / 1.19 | none / 2.38 | none / 2.86 | none / 2.38 | Posts      |
| Labor hours per week | 181         | 306         | 348         | 345         |            |

Table 3. What sets the requirement: people by workload / by posts

The larger figure applies. A fraction of 0.25 or less is covered by overtime; a larger fraction rounds up. SML and SUP are fixed positions.

##### Split by shift

| **Specialty**                           | **Phase A** | **Phase B** | **Phase C** | **Phase D** |
|-----------------------------------------|-------------|-------------|-------------|-------------|
| Air vehicle mechanic (AVM)              | 4 / –       | 4 / 3       | 4 / 4       | 4 / 4       |
| Avionics and payload technician (AVT)   | 1 / –       | 2 / 1       | 2 / 1       | 2 / 1       |
| GCS and datalink technician (DLT)       | 1 / –       | 2 / 1       | 2 / 1       | 2 / 1       |
| Ground support equipment mechanic (GSM) | 1 / –       | 1 / 1       | 1 / 1       | 1 / 1       |
| Quality inspector (QAI)                 | 1 / –       | 2 / 1       | 2 / 1       | 2 / 1       |
| Site maintenance lead (SML)             | 1 / –       | 1 / –       | 1 / –       | 1 / –       |
| Supply and tool crib technician (SUP)   | 1 / –       | 1 / 1       | 1 / 1       | 1 / 1       |
| **Total**                               | **10 / –**  | **13 / 8**  | **13 / 9**  | **13 / 9**  |

Table 4. People required on each shift, day / swing

Shift times are 0700–1530 in Phase A, 0630–1500 and 1430–2300 in Phases B and D, and 0600–1430 and 1400–2230 in Phase C. The split is our proposal; LSP-204 fixes only the posts. Points for running it:

- **Single posts on swing.** AVT, DLT and QAI have one person each on swing. One of the two day-shift people must cover when that person is off. In Phase A the same holds for DLT (until 19 October), QAI (until 26 October) and GSM (all of the phase), with nobody on site to cover.

- **Six-day weeks in Phase C.** Each person works five shifts, so days off must be staggered. Two SUP technicians cover 10 of the 12 crib shifts. A crew lead must issue tools on the other two, and stand in for the site maintenance lead on the sixth day.

- **Crew chief on swing.** Only one AVM crew chief is assigned before January. Name a swing lead for Phase B.

- **Two-person GCS and GDT tasks.** Only one DLT is on site from 5 to 16 October. Plan the 30-day services for after 19 October.

- **Shutdown.** Calendar inspections that fall due from 19 December to 3 January must be signed off by 18 December or done on return. This work is on top of the average week.

##### People assigned

| **Employee no.** | **Specialty** | **A** | **B** | **C** | **D** | **Availability**                                          |
|------------------|---------------|-------|-------|-------|-------|-----------------------------------------------------------|
| E35768           | AVM           | ●     | ●     | ●     | ●     | Crew chief                                                |
| E44656           | AVM           | ●     | ●     | ●     | ●     |                                                           |
| E58477           | AVM           | ●     | ●     |       | ●     | Not available 4 Jan to 26 Feb 2027                        |
| E61418           | AVM           | ●     | ●     | ●     | ●     |                                                           |
| E37408           | AVM           |       |       | ●     | ●     | Crew chief. Joins from M180 on 4 Jan 2027                 |
| E32977           | AVT           | ●     | ●     | ●     | ●     | Lead technician                                           |
| E60099           | AVT           | ●     | ●     | ●     | ●     |                                                           |
| E56077           | AVT           |       |       |       | ●     | Joins from M180 on 1 Mar 2027                             |
| E36006           | DLT           | ●     | ●     | ●     | ●     | Lead technician                                           |
| E67410           | DLT           |       | ●     | ●     | ●     | On site from 19 Oct 2026                                  |
| E21273           | GSM           | ●     | ●     |       |       | Leaves on 18 Dec 2026                                     |
| E28958           | QAI           | ●     | ●     | ●     | ●     |                                                           |
| E75295           | QAI           |       | ●     | ●     | ●     | From 26 Oct 2026, if stamp authority is granted by 23 Oct |
| E24705           | SML           | ●     | ●     | ●     | ●     | Site maintenance lead                                     |
| E51162           | SUP           | ●     | ●     | ●     | ●     |                                                           |

Table 5. People assigned to WEC-27, by phase

##### People to be found

| **Specialty** | **People** | **Report by** | **Needed for**    | **Remarks**                                                       |
|---------------|------------|---------------|-------------------|-------------------------------------------------------------------|
| AVM           | 3          | 26 Oct 2026   | Phases B, C and D |                                                                   |
| AVT           | 1          | 26 Oct 2026   | Phases B and C    | E56077 fills this position from 1 March                           |
| DLT           | 1          | 26 Oct 2026   | Phases B, C and D |                                                                   |
| GSM           | 1          | 26 Oct 2026   | Phases B, C and D | Second GSM                                                        |
| QAI           | 1          | 26 Oct 2026   | Phases B, C and D | Two people if E75295 does not get stamp authority                 |
| SUP           | 1          | 26 Oct 2026   | Phases B, C and D | Swing-shift crib                                                  |
| AVM           | 1          | 14 Dec 2026   | Phase C only      | E58477 is back on 1 March                                         |
| GSM           | 1          | 14 Dec 2026   | Phases C and D    | Replaces E21273; one week of handover. No requisition is open yet |
| **Total**     | **10**     |               |                   | **Eight by 26 October, two by 14 December**                       |

Table 6. People to be found, with report dates

The other M180 staff on the roster are not available, so all ten must come from another site or be hired. Without them, the 13 people assigned to Phase B cannot man two shifts: the swing-shift crib would be empty, the two inspectors would have no relief, and 4 mechanics would face work that needs 7.

#### 3. Support equipment

Quantities in Phases B, C and D are the same, so they share one set of columns. “Available” follows LSP-204, 5.2, and includes units due back from repair, loan or the lab by the need date.

| **SE ref** | **Nomenclature**                         | **Phase A** |            |           | **Phases B, C and D** |            |           |
|------------|------------------------------------------|-------------|------------|-----------|-----------------------|------------|-----------|
|            |                                          | **Req.**    | **Avail.** | **Short** | **Req.**              | **Avail.** | **Short** |
| SE-01      | Tow tractor, electric, 6,000 lb drawbar  | 1           | 2          | –         | 2                     | 2          | –         |
| SE-02      | Tow bar, M240 nose gear                  | 2           | 2          | –         | 3                     | 2          | 1         |
| SE-03      | Ground power cart, 28 VDC 200 A          | 2           | 2          | –         | 3                     | 2          | 1         |
| SE-04      | Engine start cart                        | 2           | 3          | –         | 3                     | 3          | –         |
| SE-05      | Engine preheater, ducted                 | 1           | 1          | –         | 2                     | 1          | 1         |
| SE-06      | De-icing cart, heated glycol, 60 gal     | 1           | 1          | –         | 2                     | 1          | 1         |
| SE-07      | Fuel servicing trailer, Jet A, 100 gal   | 1           | 2          | –         | 2                     | 2          | –         |
| SE-08      | Engine oil service unit                  | 1           | 1          | –         | 1                     | 1          | –         |
| SE-09      | Chock and tiedown set, M240              | 4           | 5          | –         | 6                     | 5          | 1         |
| SE-10      | Inlet, exhaust and pitot cover set, M240 | 4           | 4          | –         | 6                     | 4          | 2         |
| SE-12      | Axle jack set, M240                      | 2           | 2          | –         | 2                     | 2          | –         |
| SE-13      | Tripod jack set, 2-ton                   | 2           | 3          | –         | 2                     | 3          | –         |
| SE-14      | Wing removal sling, M240                 | 1           | 1          | –         | 1                     | 1          | –         |
| SE-15      | Portable gantry hoist, 1-ton             | 1           | 1          | –         | 1                     | 1          | –         |
| SE-16      | Engine build and transport stand         | 2           | 2          | –         | 2                     | 2          | –         |
| SE-17      | Engine run restraint set                 | 1           | 1          | –         | 1                     | 1          | –         |
| SE-18      | Propeller dynamic balancer               | 1           | 1          | –         | 1                     | 1          | –         |
| SE-19      | Video borescope, 6 mm                    | 1           | 1          | –         | 1                     | 1          | –         |
| SE-20      | Compression and injector test kit        | 1           | 1          | –         | 1                     | 1          | –         |
| SE-21      | Torque wrench set, 5 in-lb to 150 ft-lb  | 3           | 3          | –         | 3                     | 3          | –         |
| SE-22      | Digital multimeter                       | 5           | 5          | –         | 5                     | 5          | –         |
| SE-23      | Avionics test set, ATS-240               | 2           | 1          | 1         | 2                     | 1          | 1         |
| SE-24      | Pitot-static tester                      | 1           | 1          | –         | 1                     | 1          | –         |
| SE-25      | Transponder ramp test set                | 1           | 1          | –         | 1                     | 1          | –         |
| SE-26      | Battery charger / analyzer, 24 V         | 2           | 2          | –         | 2                     | 2          | –         |
| SE-27      | Datalink RF test set                     | 1           | 1          | –         | 1                     | 1          | –         |
| SE-28      | Spectrum analyzer, 9 kHz to 18 GHz       | 1           | 1          | –         | 1                     | 1          | –         |
| SE-29      | Network and fiber test kit               | 1           | 1          | –         | 1                     | 1          | –         |
| SE-30      | Mobile generator, 60 kW, towable         | 3           | 2          | 1         | 3                     | 2          | 1         |
| SE-31      | UPS load bank                            | 1           | 1          | –         | 1                     | 1          | –         |
| SE-32      | Aircraft platform scale set, 3-point     | 1           | 1          | –         | 1                     | 1          | –         |
| SE-33      | Nitrogen servicing cart, 2-bottle        | 1           | 1          | –         | 1                     | 1          | –         |
| SE-34      | Hot bonder and composite repair station  | 1           | 0          | 1         | 1                     | 0          | 1         |
| SE-35      | Wheeled fire extinguisher, 150 lb        | 2           | 2          | –         | 3                     | 2          | 1         |
| SE-36      | Fuel spill kit, 55 gal                   | 2           | 3          | –         | 3                     | 3          | –         |
| SE-37      | Eyewash station, portable, 15 min        | 2           | 1          | 1         | 2                     | 1          | 1         |
| SE-38      | Hazmat storage locker, 2-hr rated        | 1           | 1          | –         | 1                     | 1          | –         |
| SE-39      | Flammable liquids cabinet, 45 gal        | 1           | 1          | –         | 1                     | 1          | –         |
| SE-40      | Tool control cabinet, M240 mechanic set  | 4           | 3          | 1         | 4                     | 3          | 1         |
| SE-41      | Workbench, 6 ft, with task light         | 4           | 4          | –         | 4                     | 4          | –         |
| SE-42      | Parts rack, 8 ft                         | 6           | 6          | –         | 6                     | 6          | –         |

Table 7. All equipment lines: required, available and short

SE-11 was deleted from the requirements list at Rev D.

##### Shortages

| **SE ref** | **Nomenclature**                         | **Units** | **Source**       | **Lead, weeks** | **Need date** | **Delivery** | **Result**       |
|------------|------------------------------------------|-----------|------------------|-----------------|---------------|--------------|------------------|
| SE-23      | Avionics test set, ATS-240               | 1         | Moses Lake build | 12              | 28 Sep 2026   | 23 Nov 2026  | **56 days late** |
| SE-30      | Mobile generator, 60 kW, towable         | 1         | Moses Lake pool  | 3               | 28 Sep 2026   | 21 Sep 2026  | On time          |
| SE-34      | Hot bonder and composite repair station  | 1         | Purchase         | 7               | 28 Sep 2026   | 19 Oct 2026  | **21 days late** |
| SE-37      | Eyewash station, portable, 15 min        | 1         | Purchase         | 2               | 28 Sep 2026   | 14 Sep 2026  | On time          |
| SE-40      | Tool control cabinet, M240 mechanic set  | 1         | Purchase         | 4               | 28 Sep 2026   | 28 Sep 2026  | On the day       |
| SE-02      | Tow bar, M240 nose gear                  | 1         | Moses Lake pool  | 3               | 26 Oct 2026   | 21 Sep 2026  | On time          |
| SE-03      | Ground power cart, 28 VDC 200 A          | 1         | Purchase         | 6               | 26 Oct 2026   | 12 Oct 2026  | On time          |
| SE-05      | Engine preheater, ducted                 | 1         | Purchase         | 6               | 26 Oct 2026   | 12 Oct 2026  | On time          |
| SE-06      | De-icing cart, heated glycol, 60 gal     | 1         | Purchase         | 10              | 26 Oct 2026   | 9 Nov 2026   | **14 days late** |
| SE-09      | Chock and tiedown set, M240              | 1         | Moses Lake pool  | 2               | 26 Oct 2026   | 14 Sep 2026  | On time          |
| SE-10      | Inlet, exhaust and pitot cover set, M240 | 2         | Purchase         | 5               | 26 Oct 2026   | 5 Oct 2026   | On time          |
| SE-35      | Wheeled fire extinguisher, 150 lb        | 1         | Purchase         | 5               | 26 Oct 2026   | 5 Oct 2026   | On time          |

Table 8. Source, need date and delivery date for each shortage

- **SE-40 has no margin.** A one-day slip misses the need date. Phase A itself starts a week later.

- **SE-03 may not need buying.** PDT-5599 is on loan to the Moses Lake flight line with no return date, so it is not counted. If Moses Lake confirms its return by 26 October, the purchase can be dropped. Its calibration falls due on 4 December and would then rotate through the lab.

- **New calibrated units** (SE-03, SE-23, SE-34) must arrive with calibration valid beyond 2 April 2027.

##### Until the late items arrive

[TABLE]

Table 9. How the site will manage

##### Units we are counting on, and units we are not

Three units count only because a return date is confirmed: tow tractor PDT-6316 (11 September), tripod jack set PDT-4255 (14 September) and battery charger PDT-6596 (18 September). The charger is needed for Phase A on 28 September.

These units are on the listing but do not count: ground power cart PDT-5599 (no return date), fire extinguisher PDT-5958 (reserved for M180), generator PDT-6413 (beyond repair), hot bonder PDT-4437 (transferred) and multimeter PDT-6359 (for disposal). M180-only equipment does not count either. Cover set PDT-4419 does count, but its missing pitot cover streamer must be replaced before use.

#### 4. Calibration plan

##### To the lab before the campaign

Ten units ship to Moses Lake on 31 August. With 15 working days door to door and Labor Day closed, they are back on 22 September. The last ship date that still meets 28 September is **4 September**.

| **Asset tag** | **SE ref** | **Nomenclature**                        | **Now due** | **Why it goes first**                  |
|---------------|------------|-----------------------------------------|-------------|----------------------------------------|
| PDT-6484      | SE-12      | Axle jack set, M240                     | 20 Jan 2027 | Due in the campaign, no spare to cover |
| PDT-6180      | SE-14      | Wing removal sling, M240                | 12 Nov 2026 | Due in the campaign, no spare to cover |
| PDT-4359      | SE-17      | Engine run restraint set                | 15 Mar 2027 | Due in the campaign, no spare to cover |
| PDT-6296      | SE-18      | Propeller dynamic balancer              | 9 Dec 2026  | Due in the campaign, no spare to cover |
| PDT-4724      | SE-21      | Torque wrench set, 5 in-lb to 150 ft-lb | 22 Sep 2026 | Expires before the need date           |
| PDT-4838      | SE-23      | Avionics test set, ATS-240              | 18 Nov 2026 | Due in the campaign, no spare to cover |
| PDT-4339      | SE-24      | Pitot-static tester                     | 28 Jan 2027 | Due in the campaign, no spare to cover |
| PDT-5840      | SE-26      | Battery charger / analyzer, 24 V        | 30 Oct 2026 | Due in the campaign, no spare to cover |
| PDT-6465      | SE-27      | Datalink RF test set                    | 2 Mar 2027  | Due in the campaign, no spare to cover |
| PDT-4719      | SE-28      | Spectrum analyzer, 9 kHz to 18 GHz      | 31 Jul 2026 | Already expired                        |

Table 10. Units for the lab before the campaign

PDT-4838 (SE-23) and PDT-5840 (SE-26) should go first through the lab. The site has no other avionics test set, and its second charger is in repair until 18 September.

##### By rotation during the campaign

A spare or surplus unit covers each of these. Torque wrench sets go one at a time, so that two stay on site.

| **Asset tag** | **SE ref** | **Nomenclature**  | **Due**          | **Ship**    | **Back**    | **Remarks**                         |
|---------------|------------|-------------------|------------------|-------------|-------------|-------------------------------------|
| PDT-6345      | SE-21      | Torque wrench set | 30 Nov 2026      | 2 Nov 2026  | 23 Nov 2026 | Three sets on site, two in use      |
| PDT-5719      | SE-21      | Torque wrench set | 15 Jan 2027      | 23 Nov 2026 | 14 Dec 2026 | Ships when PDT-6345 is back         |
| PDT-5281      | SE-13      | Tripod jack set   | 10 Feb 2027      | 11 Jan 2027 | 1 Feb 2027  | Covered by PDT-4255, back from loan |
| PDT-4724      | SE-21      | Torque wrench set | from 28 Feb 2027 | 8 Feb 2027  | 1 Mar 2027  | Second trip. See below              |

Table 11. Units that rotate through the lab

Torque wrench sets have a six-month interval. PDT-4724, calibrated in September, falls due again between 28 February and 22 March 2027, before the campaign ends. It therefore goes to the lab twice.

#### 5. Facility

| **Requirement**                         | **Phase A**         | **Phases B, C and D**    | **Site has**                   | **Result**                         |
|-----------------------------------------|---------------------|--------------------------|--------------------------------|------------------------------------|
| Hangar floor, sq ft                     | 4,934               | 6,587                    | Bay B: 5,376                   | A fits. B to D short by 1,211      |
| Hangar power, kVA                       | 39.3                | 50.7                     | Bay B: 43.2 (80% of panel P-B) | A within limit. B to D over by 7.5 |
| Hangar door, ft                         | 34.5                | 34.5                     | Bay B: 60. Bay C: 30           | AVs can use Bay B only             |
| SE yard, sq ft                          | 555                 | 630                      | 2,400                          | Enough                             |
| Fuel trailers, distance from hangar, ft | 50                  | 50                       | 70 (SE yard)                   | Enough                             |
| Jet A storage, ten days, gal            | 99                  | 356 (Phase C)            | 1,000                          | Enough                             |
| Lockers                                 | 21 in the last week | 23 in the week of 14 Dec | 24                             | Enough, one spare                  |

Table 12. Facility requirements against what the site has

##### What must be obtained: Bay C

Lease Bay C from 19 October 2026 to at least 2 April 2027. A fixed term is safer than month to month, because the site cannot hold six AVs without it. The airport needs 30 calendar days of written notice: **by 18 September** for a 19 October start. Notice by 25 September would still give the bay on 26 October, with no time to move in. Bay C cannot be had earlier, because airport snow equipment is stored there through 16 October.

If Bay C is not leased, AVs 240-022 and -023 must not come to Pendleton. Bay B has floor for four AVs with the Phase B equipment, but not for five.

##### How the two bays work from 26 October

An AV with the required clearance does not fit the Bay C door. All six AVs therefore stay in Bay B, and the tool crib and most of the equipment move to Bay C.

|                           | **Bay B**                                                                                        | **Bay C**                                                        |
|---------------------------|--------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| Contents                  | Six AVs, two in maintenance positions. SE-03, 05, 09, 12, 13, 23, 26, 35 (two), 37, 40, 41 (two) | Tool crib cage and all other hangar equipment, racks and benches |
| Floor used / clear, sq ft | 5,338 / 5,376                                                                                    | 1,249 / 2,560                                                    |
| Power used / limit, kVA   | 37.2 / 43.2                                                                                      | 19.6 / 28.8                                                      |

Table 13. Two-bay arrangement, Phases B, C and D

(picture: Scale plan of Bay B with six AVs and Bay C with the tool crib and equipment)

Figure 1. One arrangement of six AVs that fits, to scale. Dashed lines include LSP-204 clearances. MP = maintenance position.

- **Bay B is tight.** Only 38 sq ft is left over. Samuel should tape out the floor before the last two AVs arrive. AVs at the back come out only after those in front are moved.

- **The tool crib cage has to move** between 19 and 23 October. The data sheet does not say whether the cage can be moved. If it cannot, the plan still works with the jacks, tool cabinets, benches and chocks in Bay C instead.

- **Power before Bay C opens.** The new ground power cart and preheater arrive on 12 October. Do not plug either in until Bay C is open on 19 October. With all Phase B equipment running, Bay B would be over its limit.

- **Early arrivals.** Bay B is assigned to WEC-27 from 21 September. Units due from 11 to 18 September (PDT-6316, PDT-4255, PDT-6596, SE-09, SE-37) need a place in Building 7 before that.

- **Generator fuel.** The 1,000 gal tank is checked for AV fuel only. The sources give no burn rate for the GCS generators. If they draw from this tank, the site must check the refill rate.

#### 6. Actions

Grouped by owner. Dates in bold are the last dates that still protect a need date.

| **No.** | **Owner**      | **Action**                                                                                                                   | **Date**                               |
|---------|----------------|------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| 1       | Cynthia Wood   | Approve this statement at the readiness review                                                                               | 27 Aug 2026                            |
| 2       | Lucas Dean     | Get a return date for PDT-5599 from the Moses Lake flight line. Drop the SE-03 purchase if it is by 26 October               | 28 Aug 2026                            |
| 3       | Lucas Dean     | Release the requisitions for the 12 lines in Table 8                                                                         | 31 Aug 2026                            |
| 4       | Lucas Dean     | Ask Moses Lake for an earlier ATS-240 build date, or a loan set until 23 November                                            | 4 Sep 2026                             |
| 5       | Luz Bennett    | Open requisitions for all ten people in Table 6, including the GSM replacement                                               | 31 Aug 2026                            |
| 6       | Luz Bennett    | Confirm with M180 the release of E37408 (from 4 January) and E56077 (from 1 March), and that both are qualified on Model 240 | 30 Sep 2026                            |
| 7       | Luz Bennett    | Confirm stamp authority for E75295, or find a second inspector                                                               | 23 Oct 2026                            |
| 8       | Luz Bennett    | Eight people report at Pendleton                                                                                             | **26 Oct 2026**                        |
| 9       | Luz Bennett    | Two people report at Pendleton                                                                                               | **14 Dec 2026**                        |
| 10      | Layla Wallace  | Give the airport written notice for Bay C from 19 October                                                                    | 31 Aug 2026; last date **18 Sep 2026** |
| 11      | Layla Wallace  | Agree where early arrivals go in Building 7 before 21 September                                                              | 4 Sep 2026                             |
| 12      | Layla Wallace  | Confirm whether the tool crib cage can be moved                                                                              | 18 Sep 2026                            |
| 13      | Layla Wallace  | Hand over Bay C to the site                                                                                                  | 19 Oct 2026                            |
| 14      | Edward Mendoza | Confirm the lab can take ten units at once, with PDT-4838 and PDT-5840 first                                                 | 28 Aug 2026                            |
| 15      | Edward Mendoza | Return the ten units in Table 10                                                                                             | 22 Sep 2026; last date **28 Sep 2026** |
| 16      | Edward Mendoza | Receive the rotation units on 2 and 23 November, 11 January and 8 February, and return each in 15 working days               | Table 11                               |
| 17      | Samuel Griffin | Ship the ten units in Table 10 to the lab                                                                                    | 31 Aug 2026; last date **4 Sep 2026**  |
| 18      | Samuel Griffin | Confirm that PDT-6316, PDT-4255 and PDT-6596 are back                                                                        | 11, 14 and 18 Sep 2026                 |
| 19      | Samuel Griffin | Check whether the GCS generators use the Jet A tank, and how much                                                            | 18 Sep 2026                            |
| 20      | Samuel Griffin | Brief all crews on the limits in Table 9                                                                                     | 2 Oct 2026                             |
| 21      | Samuel Griffin | Tape out the Bay B floor for six AVs                                                                                         | 16 Oct 2026                            |
| 22      | Samuel Griffin | Move the tool crib and Bay C equipment                                                                                       | 19 to 23 Oct 2026                      |
| 23      | Samuel Griffin | Ship the rotation units on the dates in Table 11                                                                             | 2 Nov 2026 to 8 Feb 2027               |

Table 14. Actions

#### 7. Signatures

[TABLE]
