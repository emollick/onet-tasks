# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WCS\_Pump\_Station\_Calcs.xlsx

[Open the file](output/WCS_Pump_Station_Calcs.xlsx) · Excel workbook, 277 KB

**Sheet: Summary**

| Wallabout Creek Substation: drainage pump station |   |   |   |   |
|---|---|---|---|---|
| Results. Every value on this sheet is live. Change a yellow cell on Inputs and it recalculates. |   |   |   |   |
| Result | Value | Unit | Check | Detail |
| Water in the yard |   |   |   |   |
| Permitted yard level today | 7.8 | ft |   | Set by RJB-4, live parts at el 8.30. The station cannot meet this. |
| Permitted yard level once RJB-4 is raised | 8.2 | ft |   | Then the TB-3 moat curb sets it. |
| Peak, LC1 surge | 8.1608 | ft | OK | Hour 26.6. Inflow peaks at 16.3 cfs. |
| Peak, LC2 cloudburst | 7.9971 | ft | OK | Hour 2.9. Inflow peaks at 20.8 cfs, the outfall takes 6.6. |
| Yard to station flow, highest | 12.7286 | cfs | OK | ES-CE-417 7.1 allows no-loss ponding up to 15 cfs |
| Pumps |   |   |   |   |
| Model | TH 8S-15 |   |   | Three installed, 2 running. 15 hp, 12 weeks |
| Each pump, all duty running, pump-off | 1176.4 | gpm | OK | 26.1 ft, 2,353 gpm in all |
| Each pump, all duty running, LC1 peak | 1389.58 | gpm | OK | 17.8 ft, 2,779 gpm in all |
| One pump alone, pump-off to second pump on | 1218.95 | gpm | OK | Rising to 1,316 gpm. Head 24.6 to 20.8 ft |
| Highest brake hp | 10.0944 | hp | OK | Motor is 15 hp |
| Header, one pump (slowest) | 3.2073 | ft/s | OK | At least 2 |
| Header, all duty pumps (fastest) | 7.3164 | ft/s | OK | At most 10 |
| Wet well |   |   |   |   |
| Pump-off | -2.5 | ft | OK | Lowest allowed -2.85 |
| Lead pump on | 1.5 | ft | OK | At inlet invert |
| Second pump on | 2 | ft |   |   |
| Starts per hour, worst | 8.6137 |   | OK | Limit 10 |
| Floor | -5.6 | ft | OK | Subgrade el -8.10, limit -8.50 |
| Base lip | 18 | in |   |   |
| Safety factor against floating | 1.1699 |   | OK | Minimum 1.15 |
| Station diesel |   |   |   |   |
| Running load | 24.8667 | kW | OK | Limit 26 |
| One start | 92.4222 | kVA | OK | Limit 100 |
| Interlock | YES: lock out the extra pump |   |   |   |
| Key: yellow with blue text = input. Green = result. Grey = pasted from the script. White = formula. |   |   |   |   |
| The margin in LC1 is small, about half an inch. See What-ifs for what uses it up. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Change them here and every sheet follows. Grey results pasted from the script do not follow. |   |   |   |
| Item | Value | Unit | Source or reason |
| Choices |   |   |   |
| Pump model | TH 8S-15 |   | Pick from the list. Everything follows, including the routing. |
| Duty pumps running (firm capacity, largest pump out) | 2 | pumps | ES-CE-417 7.1. With one of three out, two are left. The diesel can carry only two of this pump. |
| Pumps installed | 3 | pumps | Two duty plus one standby. Three is the limit of the 10-ft well (Bergen Point sheet). |
| Raise RJB-4 by | 14 | in | Same stand as RJB-2, C. Peterson 9 July. Set to 0 to see the yard as it stands today. |
| Pump-off level | -2.5 | ft | Chosen. Must be at or above floor + minimum submergence. 0.35 ft is left for level-sensor error. |
| Lead pump on | 1.5 | ft | ES-CE-417 7.6: at or below the 24-in inlet invert. |
| Second pump on | 2 | ft | ES-CE-417 7.6: 0.5 ft above lead. |
| Wet well height, floor to underside of top slab | 13.5 | ft | Must be a multiple of 0.5 ft (Bergen Point). Fixes the floor elevation. |
| Base lip past outside of wall | 18 | in | 0, 6, 12, 18 or 24 (Bergen Point) |
| Control house roof onto yard: 1 = when sewer is backed up, 2 = always, 0 = never | 1 |   | BCS-2026-1193 and site data Notes. See Notes sheet, item 1. |
| Outfall gate open in LC1 (0 = shut, 1 = open) | 0 |   | ES-CE-417 section 3: closed throughout |
| Outfall gate open in LC2 | 1 |   | ES-CE-417 section 3: open |
| Areas and runoff (site data rev 3, Subareas; C from ES-CE-417 Table 1) |   |   |   |
| A-1 north yard, crushed stone, area | 0.82 | acre | Site data |
| A-1 north yard, crushed stone, C | 0.7 |   | Table 1 |
| A-2 south yard, crushed stone, area | 0.64 | acre | Site data |
| A-2 south yard, crushed stone, C | 0.7 |   | Table 1 |
| A-3 paved drive and aprons, area | 0.66 | acre | Site data |
| A-3 paved drive and aprons, C | 0.95 |   | Table 1 |
| A-4 relay building roof, area | 0.12 | acre | Site data |
| A-4 relay building roof, C | 0.95 |   | Table 1 |
| A-5 control house roof, area | 0.44 | acre | Site data |
| A-5 control house roof, C | 0.95 |   | Table 1 |
| C x A, yard system | 1.763 | acre |   |
| C x A, control house roof | 0.418 | acre |   |
| Lowest leader boot rim | 7.65 | ft | Site data Notes: rims el 7.65 to 7.75 |
| Accuracy of the city sewer model | 0.3 | ft | BCS-2026-1193. Added to the grade line, so the roof switches to the yard sooner. |
| Seepage and gate leakage |   |   |   |
| Seepage rate | 0.042 | gpm/ft/ft | GTM-26-031 section 3 |
| Wall length | 742 | ft | GTM-26-031 section 2 |
| Closure openings | 3 |   | SK-WCS-C-301 note 4: east, west, rail |
| Leakage per opening | 25 | gpm | ES-CE-417 4.3 |
| Leakage starts when outside stage is above | 7 | ft | ES-CE-417 4.3 |
| Yard low point | 7.4 | ft | Site data, Ponding storage: zero volume |
| Pump discharge piping (SK-WCS-C-301 rev C; K from ES-CE-417 Table 2) |   |   |   |
| Header centerline at high point | 17.4 | ft | Sketch. AV-1 lets air in here, so there is no siphon and the pumps lift to this level whatever the creek does. |
| Peak outside stage, LC1 | 12.64 | ft | Storm file. Checked against the high point in the System sheet. |
| Header inside diameter | 12.46 | in | Sketch |
| Riser length, each pump | 24 | ft | Sketch |
| Header, wye to high point | 118 | ft | Sketch |
| Header, high point to flap valve | 96 | ft | Sketch |
| Hazen-Williams C | 120 |   | ES-CE-417 7.5 |
| K, each riser (on riser velocity) | 4.36 |   | 2 bends, ball check, plug valve, increaser, wye |
| K, header to high point | 0.84 |   | 3 bends |
| K, header after high point | 2.34 |   | 3 bends, flap valve, exit |
| Velocity head left at the high point, K | 1 |   | Pressure is zero at the air valve, but the water is still moving. Adds 0.8 ft. Set to 0 to drop it. |
| Riser diameter for the chosen pump | 8.39 | in | Sketch: 6, 8, 10-in DI |
| Gravity outfall, LC2 only |   |   |   |
| Diameter | 1.25 | ft | Sketch note 3: 15-in RCP |
| Length | 212 | ft | Sketch note 3 |
| Manning n | 0.013 |   | ES-CE-417 section 6 |
| Entrance + flap valve + exit | 2.3 |   | ES-CE-417 section 6: 0.5 + 0.8 + 1.0 |
| Outfall coefficient, flow = coefficient x sqrt(head) | 3.6634 | cfs/ft^0.5 | Full-pipe flow |
| Wet well and ground |   |   |   |
| Inside diameter | 10 | ft | Bergen Point 26-4471 |
| Wall thickness | 10 | in | Bergen Point |

… (61 more rows in the original file)

**Sheet: Yard limit**

| How high the water may get |   |   |   |   |   |
|---|---|---|---|---|---|
| ES-CE-417 5.1 (0.50 ft below live parts) and 5.2 (no yard water into oil containment). |   |   |   |   |   |
| Critical equipment | Lowest part today, ft | Critical | Limit today, ft | Limit after RJB-4 is raised, ft | Remarks |
| TB-1 control cabinet | 9.62 | Y | 9.12 | 9.12 |   |
| TB-2 control cabinet | 9.6 | Y | 9.1 | 9.1 |   |
| TB-3 control cabinet | 10.15 | Y | 9.65 | 9.65 | New 2025 |
| TB-4 control cabinet | 9.58 | Y | 9.08 | 9.08 |   |
| TB-1 cooling pump motors | 9.95 | Y | 9.45 | 9.45 |   |
| TB-2 cooling pump motors | 9.95 | Y | 9.45 | 9.45 |   |
| TB-3 cooling pump motors | 10.4 | Y | 9.9 | 9.9 |   |
| TB-4 cooling pump motors | 9.9 | Y | 9.4 | 9.4 |   |
| CB-11 mechanism cabinet | 9.32 | Y | 8.82 | 8.82 |   |
| CB-12 mechanism cabinet | 9.3 | Y | 8.8 | 8.8 |   |
| CB-13 mechanism cabinet | 9.35 | Y | 8.85 | 8.85 |   |
| CB-14 mechanism cabinet | 9.31 | Y | 8.81 | 8.81 |   |
| CB-21 mechanism cabinet | 9.1 | Y | 8.6 | 8.6 |   |
| CB-22 mechanism cabinet | 9.12 | Y | 8.62 | 8.62 |   |
| Relay junction cabinet RJB-1 | 8.97 | Y | 8.47 | 8.47 |   |
| Relay junction cabinet RJB-2 | 9.46 | Y | 8.96 | 8.96 | On 14-in stand, April 2026 |
| Relay junction cabinet RJB-3 | 8.95 | Y | 8.45 | 8.45 |   |
| Relay junction cabinet RJB-4 | 8.3 | Y | 7.8 | 8.9667 | 4-in pad |
| Control house door sill | 9.25 | Y | 8.75 | 8.75 |   |
| Relay building door sill | 9.2 | Y | 8.7 | 8.7 |   |
| Station service transformer SST-1 | 9.75 | Y | 9.25 | 9.25 |   |
| Station service transformer SST-2 | 9.75 | Y | 9.25 | 9.25 |   |
| Diesel generator skid | 11.2 | Y | 10.7 | 10.7 | Roofed enclosure |
| Disconnect 11A motor operator | 11.9 | Y | 11.4 | 11.4 |   |
| Disconnect 12A motor operator | 11.85 | Y | 11.35 | 11.35 |   |
| Welding receptacle WR-1 | 8.75 | N |   |   | Breaker opened by storm procedure |
| Welding receptacle WR-2 | 8.12 | N |   |   | Breaker opened by storm procedure |
| Yard lighting handhole HH-3 | 7.62 | N |   |   | Abandoned |
| Cathodic protection test box | 8.05 | N |   |   |   |
| Pump station control panel (future) | 10.5 | Y | 10 | 10 | By this project |
| Transformer moat | Lowest curb, ft |   |   |   |   |
| TB-1 | 8.35 |   |   |   |   |
| TB-2 | 8.4 |   |   |   |   |
| TB-3 | 8.2 |   |   |   |   |
| TB-4 | 8.3 |   |   |   |   |
| Lowest equipment limit today | 7.8 |   |   |   |   |
| Lowest equipment limit after the raise | 8.45 |   |   |   |   |
| Lowest moat curb | 8.2 |   |   |   |   |
| PERMITTED YARD LEVEL TODAY | 7.8 |   |   |   |   |
| PERMITTED YARD LEVEL AFTER THE RAISE | 8.2 |   |   |   |   |
| RJB-4 must come up at least, in | 4.8 |   |   |   |   |
| Do the moats hold their own rain? (no spill into the yard, no credit as storage) |   |   |   |   |   |
| Moat | Capacity to curb, cf | Plan area, sf | Oil, cf | Rain LC1 / LC2, cf | Room left after oil and the wetter storm, cf |
| TB-1 | 3560 | 3310 | 1189.76 | 1710.44 | 659.798 |
| TB-2 | 3610 | 3380 | 1223.18 | 1746.62 | 640.205 |
| TB-3 | 3890 | 3424 | 1550.7 | 1769.35 | 569.949 |
| TB-4 | 3600 | 3390 | 1223.18 | 1751.78 | 625.037 |
| Moat drains are locked shut, so moat rain stays in the moats. Each has room for its oil and the full storm if it starts empty. The moat column of the storage table is oil containment and is not used. |   |   |   |   |   |

**Sheet: Pump data**

| Torrance-Hale pump data, 60 Hz |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from data file TH-60-2026.2. The chosen pump is picked out at the bottom. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | Discharge (in) | Impeller (in) | Speed (rpm) | Motor (hp) | Motor efficiency | Locked rotor amps at 460 V | Max starts per hour | Best efficiency flow (gpm) | Allowable operating range, min (gpm) | Allowable operating range, max (gpm) | Min submergence above wet well floor (ft) | Lead time (weeks) |   |   |   |
| TH 6M-7.5 | 6 | 8.25 | 1750 | 7.5 | 0.875 | 64 | 12 | 700 | 350 | 900 | 2.25 | 8 |   |   |   |
| TH 8N-10 | 8 | 9.5 | 1165 | 10 | 0.885 | 81 | 10 | 950 | 500 | 1225 | 2.75 | 10 |   |   |   |
| TH 8S-10 | 8 | 10.25 | 1165 | 10 | 0.885 | 81 | 10 | 950 | 500 | 1300 | 2.75 | 12 |   |   |   |
| TH 8S-15 | 8 | 11 | 1165 | 15 | 0.9 | 116 | 10 | 1175 | 600 | 1500 | 2.75 | 12 |   |   |   |
| TH 10S-20 | 10 | 12.25 | 1165 | 20 | 0.91 | 145 | 10 | 2150 | 1100 | 2850 | 3.5 | 16 |   |   |   |
| TH 10N-25 | 10 | 12.75 | 1165 | 25 | 0.917 | 182 | 8 | 2000 | 1000 | 2700 | 3.75 | 6 |   |   |   |
| CHOSEN | 8 | 11 | 1165 | 15 | 0.9 | 116 | 10 | 1175 | 600 | 1500 | 2.75 | 12 |   |   |   |
| Point | TH 6M-7.5 gpm | Head ft | Brake hp | TH 8N-10 gpm | Head ft | Brake hp | TH 8S-10 gpm | Head ft | Brake hp | TH 8S-15 gpm | Head ft | Brake hp | TH 10S-20 gpm | Head ft | Brake hp |
| 1 | 0 | 40 | 4.8 | 0 | 30 | 4.5 | 0 | 41 | 6.3 | 0 | 47 | 8.7 | 0 | 48 | 15.9 |
| 2 | 100 | 39.6 | 5 | 100 | 29.9 | 4.7 | 100 | 40.8 | 6.5 | 100 | 46.8 | 9 | 200 | 47.8 | 16.5 |
| 3 | 200 | 38.4 | 5.3 | 200 | 29.7 | 4.9 | 200 | 40.2 | 6.8 | 200 | 46.4 | 9.4 | 400 | 47.3 | 17.2 |
| 4 | 300 | 36.4 | 5.5 | 300 | 29.4 | 5.2 | 300 | 39.2 | 7.1 | 300 | 45.6 | 9.7 | 600 | 46.5 | 17.9 |
| 5 | 400 | 33.6 | 5.7 | 400 | 28.9 | 5.5 | 400 | 37.8 | 7.4 | 400 | 44.6 | 10 | 800 | 45.3 | 18.6 |
| 6 | 500 | 30 | 5.7 | 500 | 28.3 | 5.8 | 500 | 36 | 7.6 | 500 | 43.2 | 10.3 | 1000 | 43.9 | 19.2 |
| 7 | 600 | 25.7 | 5.5 | 600 | 27.6 | 6.1 | 600 | 33.8 | 7.7 | 600 | 41.6 | 10.5 | 1200 | 42 | 19.6 |
| 8 | 700 | 20.5 | 5 | 700 | 26.7 | 6.4 | 700 | 31.2 | 7.7 | 700 | 39.6 | 10.7 | 1400 | 39.9 | 20.1 |
| 9 | 800 | 14.5 | 4.2 | 800 | 25.6 | 6.8 | 800 | 28.1 | 7.6 | 800 | 37.3 | 10.8 | 1600 | 37.4 | 20.3 |
| 10 | 900 | 7.7 | 2.7 | 900 | 24.5 | 7.2 | 900 | 24.7 | 7.4 | 900 | 34.8 | 10.8 | 1800 | 34.6 | 20.3 |
| 11 |   |   |   | 1000 | 23.2 | 7.5 | 1000 | 20.9 | 7 | 1000 | 31.9 | 10.7 | 2000 | 31.4 | 20.2 |
| 12 |   |   |   | 1100 | 21.8 | 8 | 1100 | 16.7 | 6.3 | 1100 | 28.7 | 10.4 | 2200 | 28 | 19.7 |
| 13 |   |   |   | 1200 | 20.2 | 8.7 | 1200 | 12.1 | 5.3 | 1200 | 25.3 | 10 | 2400 | 24.1 | 18.8 |
| 14 |   |   |   | 1300 | 18.5 | 9.5 | 1300 | 7 | 3.7 | 1300 | 21.5 | 9.3 | 2600 | 20 | 17.7 |
| 15 |   |   |   | 1400 | 16.7 | 10.9 |   |   |   | 1400 | 17.4 | 8.4 | 2800 | 15.5 | 15.8 |
| 16 |   |   |   |   |   |   |   |   |   | 1500 | 13 | 7.1 | 3000 | 10.7 | 13 |
| 17 |   |   |   |   |   |   |   |   |   | 1600 | 8.3 | 5.3 | 3200 | 5.6 | 8.5 |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Curve of the chosen pump |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Flow gpm | Head ft | Brake hp |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 0 | 47 | 8.7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 100 | 46.8 | 9 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 200 | 46.4 | 9.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 300 | 45.6 | 9.7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 400 | 44.6 | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 500 | 43.2 | 10.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 600 | 41.6 | 10.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 700 | 39.6 | 10.7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | 800 | 37.3 | 10.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | 900 | 34.8 | 10.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | 1000 | 31.9 | 10.7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | 1100 | 28.7 | 10.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | 1200 | 25.3 | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | 1300 | 21.5 | 9.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 | 1400 | 17.4 | 8.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | 1500 | 13 | 7.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 | 1600 | 8.3 | 5.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | 2600 | -41.7 | 5.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 | 3600 | -91.7 | 5.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | 4600 | -141.7 | 5.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Points past the end of the published curve are dummies (flow +1,000, head -50) that stop the look-up from running off the table. They are never used as operating points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: System**

| Pump and pipe curves |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For each flow per pump, the wet well level at which the pump and the pipe balance. No goal seek needed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating points of the chosen pump |   |   |   |   |   |   |   |   |   |   |   |   |
| Pumps running | Wet well level, ft | Condition |   |   | Flow per pump, gpm | Total flow, gpm | Head, ft | Brake hp | Header ft/s | In allowed flow range? | Within motor hp? | Static lift, ft |
| 1 | -2.5 | One pump, at pump-off |   |   | 1218.95 | 1218.95 | 24.5798 | 9.8673 | 3.2073 | OK | OK | 19.9 |
| 1 | 1.5 | One pump, lead pump starts |   |   | 1305.87 | 1305.87 | 21.2593 | 9.2472 | 3.436 | OK | OK | 15.9 |
| 1 | 2 | One pump, just before second starts |   |   | 1316.05 | 1316.05 | 20.8419 | 9.1555 | 3.4628 | OK | OK | 15.4 |
| 2 | -2.5 | All duty pumps, at pump-off |   |   | 1176.4 | 2352.8 | 26.1024 | 10.0944 | 6.1907 | OK | OK | 19.9 |
| 2 | 2 | All duty pumps, second just started |   |   | 1270.75 | 2541.5 | 22.6116 | 9.5048 | 6.6872 | OK | OK | 15.4 |
| 2 | 7.9971 | All duty pumps, LC2 peak |   |   | 1386.49 | 2772.98 | 17.9538 | 8.5216 | 7.2963 | OK | OK | 9.4029 |
| 2 | 8.1608 | All duty pumps, LC1 peak |   |   | 1389.58 | 2779.16 | 17.8273 | 8.4938 | 7.3125 | OK | OK | 9.2392 |
| 2 | 8.2 | All duty pumps, permitted level |   |   | 1390.32 | 2780.63 | 17.797 | 8.4872 | 7.3164 | OK | OK | 9.2 |
| 1 | 8.2 | One pump alone at permitted level (two out) |   |   | 1438.92 | 1438.92 | 15.6874 | 7.894 | 3.7861 | OK | OK | 9.2 |
| How it works: level = energy at the high point + losses up to it - pump head. Energy at the high point is the larger of (pipe centerline + velocity head) and (creek at LC1 peak + losses after the high point). |   |   |   |   |   |   |   |   |   |   |   |   |
| The first one wins at every duty flow: 4.76 ft is available beyond the high point and the far leg needs less (column K). So the creek level does not change the pump flow in either load case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Hazen-Williams: loss = 10.44 x length x gpm^1.852 / (C^1.852 x dia^4.8704), diameter in inches. |   |   |   |   |   |   |   |   |   |   |   |   |
| Curve table |   |   |   |   |   |   |   |   |   |   |   |   |
| Each pump |   |   | One pump running |   |   | All duty pumps running |   |   |   |   |   |   |
| Flow each, gpm | Pump head, ft | Riser loss, ft | Header loss to high point | Energy at high point, ft | Level, ft | Header total, gpm | Velocity head, ft | Header loss to high point | Energy at high point, ft | Far leg loss, ft | Level, ft | Head needed at pump-off, ft |
| 0 | 47 | 0 | 0 | 17.4 | -29.6 | 0 | 0 | 0 | 17.4 | 0 | -29.6 | 19.9 |
| 25 | 46.95 | 0.0019 | 0.0004 | 17.4001 | -29.5477 | 50 | 0.0003 | 0.0013 | 17.4003 | 0.0015 | -29.5465 | 19.9035 |
| 50 | 46.9 | 0.0073 | 0.0013 | 17.4003 | -29.4911 | 100 | 0.0011 | 0.005 | 17.4011 | 0.0058 | -29.4867 | 19.9133 |
| 75 | 46.85 | 0.0161 | 0.0029 | 17.4006 | -29.4304 | 150 | 0.0024 | 0.0106 | 17.4024 | 0.0127 | -29.4208 | 19.9292 |
| 100 | 46.8 | 0.0285 | 0.005 | 17.4011 | -29.3655 | 200 | 0.0043 | 0.0183 | 17.4043 | 0.022 | -29.349 | 19.951 |
| 125 | 46.7 | 0.0442 | 0.0075 | 17.4017 | -29.2466 | 250 | 0.0067 | 0.0278 | 17.4067 | 0.0337 | -29.2213 | 19.9787 |
| 150 | 46.6 | 0.0633 | 0.0106 | 17.4024 | -29.1236 | 300 | 0.0097 | 0.0392 | 17.4097 | 0.0479 | -29.0879 | 20.0121 |
| 175 | 46.5 | 0.0858 | 0.0142 | 17.4033 | -28.9967 | 350 | 0.0132 | 0.0524 | 17.4132 | 0.0644 | -28.9487 | 20.0513 |
| 200 | 46.4 | 0.1116 | 0.0183 | 17.4043 | -28.8658 | 400 | 0.0172 | 0.0673 | 17.4172 | 0.0833 | -28.8038 | 20.0962 |
| 225 | 46.2 | 0.1409 | 0.0228 | 17.4054 | -28.6309 | 450 | 0.0218 | 0.0841 | 17.4218 | 0.1045 | -28.5533 | 20.1467 |
| 250 | 46 | 0.1734 | 0.0278 | 17.4067 | -28.3921 | 500 | 0.0269 | 0.1025 | 17.4269 | 0.1279 | -28.2972 | 20.2028 |
| 275 | 45.8 | 0.2093 | 0.0333 | 17.4081 | -28.1493 | 550 | 0.0325 | 0.1227 | 17.4325 | 0.1537 | -28.0355 | 20.2645 |
| 300 | 45.6 | 0.2485 | 0.0392 | 17.4097 | -27.9026 | 600 | 0.0387 | 0.1446 | 17.4387 | 0.1817 | -27.7682 | 20.3318 |
| 325 | 45.35 | 0.2911 | 0.0455 | 17.4114 | -27.602 | 650 | 0.0454 | 0.1681 | 17.4454 | 0.212 | -27.4454 | 20.4046 |
| 350 | 45.1 | 0.3369 | 0.0524 | 17.4132 | -27.2975 | 700 | 0.0527 | 0.1933 | 17.4527 | 0.2446 | -27.117 | 20.483 |
| 375 | 44.85 | 0.3861 | 0.0596 | 17.4151 | -26.9891 | 750 | 0.0605 | 0.2202 | 17.4605 | 0.2793 | -26.7832 | 20.5668 |
| 400 | 44.6 | 0.4386 | 0.0673 | 17.4172 | -26.6768 | 800 | 0.0688 | 0.2487 | 17.4688 | 0.3163 | -26.4439 | 20.6561 |
| 425 | 44.25 | 0.4944 | 0.0755 | 17.4194 | -26.2607 | 850 | 0.0777 | 0.2788 | 17.4777 | 0.3555 | -25.9991 | 20.7509 |
| 450 | 43.9 | 0.5535 | 0.0841 | 17.4218 | -25.8407 | 900 | 0.0871 | 0.3106 | 17.4871 | 0.3969 | -25.5488 | 20.8512 |
| 475 | 43.55 | 0.6159 | 0.0931 | 17.4243 | -25.4168 | 950 | 0.097 | 0.344 | 17.497 | 0.4406 | -25.0931 | 20.9569 |
| 500 | 43.2 | 0.6816 | 0.1025 | 17.4269 | -24.989 | 1000 | 0.1075 | 0.3789 | 17.5075 | 0.4864 | -24.632 | 21.068 |
| 525 | 42.8 | 0.7506 | 0.1124 | 17.4296 | -24.5074 | 1050 | 0.1185 | 0.4155 | 17.5185 | 0.5344 | -24.1154 | 21.1846 |
| 550 | 42.4 | 0.8228 | 0.1227 | 17.4325 | -24.0219 | 1100 | 0.1301 | 0.4536 | 17.5301 | 0.5845 | -23.5935 | 21.3065 |
| 575 | 42 | 0.8984 | 0.1334 | 17.4355 | -23.5326 | 1150 | 0.1422 | 0.4933 | 17.5422 | 0.6369 | -23.0661 | 21.4339 |
| 600 | 41.6 | 0.9772 | 0.1446 | 17.4387 | -23.0395 | 1200 | 0.1548 | 0.5346 | 17.5548 | 0.6914 | -22.5334 | 21.5666 |
| 625 | 41.1 | 1.0593 | 0.1561 | 17.442 | -22.4425 | 1250 | 0.168 | 0.5774 | 17.568 | 0.748 | -21.8953 | 21.7047 |
| 650 | 40.6 | 1.1447 | 0.1681 | 17.4454 | -21.8417 | 1300 | 0.1817 | 0.6218 | 17.5817 | 0.8068 | -21.2518 | 21.8482 |
| 675 | 40.1 | 1.2334 | 0.1805 | 17.449 | -21.2371 | 1350 | 0.1959 | 0.6677 | 17.5959 | 0.8678 | -20.603 | 21.997 |
| 700 | 39.6 | 1.3253 | 0.1933 | 17.4527 | -20.6287 | 1400 | 0.2107 | 0.7152 | 17.6107 | 0.9309 | -19.9488 | 22.1512 |
| 725 | 39.025 | 1.4205 | 0.2066 | 17.4565 | -19.9414 | 1450 | 0.226 | 0.7642 | 17.626 | 0.9962 | -19.2143 | 22.3107 |
| 750 | 38.45 | 1.519 | 0.2202 | 17.4605 | -19.2504 | 1500 | 0.2419 | 0.8148 | 17.6419 | 1.0636 | -18.4744 | 22.4756 |
| 775 | 37.875 | 1.6207 | 0.2343 | 17.4646 | -18.5555 | 1550 | 0.2583 | 0.8668 | 17.6583 | 1.1331 | -17.7292 | 22.6458 |
| 800 | 37.3 | 1.7257 | 0.2487 | 17.4688 | -17.8568 | 1600 | 0.2752 | 0.9204 | 17.6752 | 1.2047 | -16.9787 | 22.8213 |
| 825 | 36.675 | 1.8339 | 0.2636 | 17.4732 | -17.1043 | 1650 | 0.2927 | 0.9755 | 17.6927 | 1.2785 | -16.1729 | 23.0021 |
| 850 | 36.05 | 1.9455 | 0.2788 | 17.4777 | -16.348 | 1700 | 0.3107 | 1.0321 | 17.7107 | 1.3543 | -15.3618 | 23.1882 |
| 875 | 35.425 | 2.0602 | 0.2945 | 17.4823 | -15.5879 | 1750 | 0.3292 | 1.0902 | 17.7292 | 1.4323 | -14.5453 | 23.3797 |
| 900 | 34.8 | 2.1783 | 0.3106 | 17.4871 | -14.8241 | 1800 | 0.3483 | 1.1498 | 17.7483 | 1.5124 | -13.7236 | 23.5764 |
| 925 | 34.075 | 2.2995 | 0.3271 | 17.492 | -13.9564 | 1850 | 0.3679 | 1.2109 | 17.7679 | 1.5947 | -12.7966 | 23.7784 |
| 950 | 33.35 | 2.4241 | 0.344 | 17.497 | -13.085 | 1900 | 0.3881 | 1.2735 | 17.7881 | 1.679 | -11.8644 | 23.9856 |
| 975 | 32.625 | 2.5518 | 0.3612 | 17.5022 | -12.2097 | 1950 | 0.4088 | 1.3376 | 17.8088 | 1.7654 | -10.9268 | 24.1982 |
| 1000 | 31.9 | 2.6829 | 0.3789 | 17.5075 | -11.3307 | 2000 | 0.43 | 1.4031 | 17.83 | 1.8539 | -9.984 | 24.416 |

… (88 more rows in the original file)

(1 chart on this sheet)

**Sheet: Storage**

| Yard storage and pump flow against yard level |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Volumes from site data rev 3, north + south yard. Moat stone is left out. Pump flow is all duty pumps, with the wet well at yard level (ES-CE-417 7.1). |   |   |   |   |   |   |
| Yard level, ft | North, cf | South, cf | Usable storage, cf | Flow per pump, gpm | Pumped flow, cfs | Gravity outfall at creek el 4.80, cfs |
| 7.4 | 0 | 0 | 0 | 1375.24 | 6.1281 | 5.9071 |
| 7.5 | 35 | 27 | 62 | 1377.12 | 6.1365 | 6.0196 |
| 7.6 | 147 | 111 | 258 | 1379.01 | 6.1449 | 6.1301 |
| 7.7 | 342 | 258 | 600 | 1380.89 | 6.1533 | 6.2386 |
| 7.8 | 624 | 471 | 1095 | 1382.78 | 6.1617 | 6.3452 |
| 7.9 | 996 | 751 | 1747 | 1384.66 | 6.1701 | 6.4501 |
| 8 | 1459 | 1101 | 2560 | 1386.55 | 6.1785 | 6.5533 |
| 8.1 | 2016 | 1520 | 3536 | 1388.43 | 6.1869 | 6.6549 |
| 8.2 | 2667 | 2012 | 4679 | 1390.32 | 6.1953 | 6.755 |
| 8.3 | 3415 | 2576 | 5991 | 1392.2 | 6.2037 | 6.8536 |
| 8.4 | 4260 | 3213 | 7473 | 1394.09 | 6.2121 | 6.9509 |
| 8.5 | 5203 | 3925 | 9128 | 1395.97 | 6.2205 | 7.0467 |
| 8.6 | 6245 | 4712 | 10957 | 1397.85 | 6.2289 | 7.1413 |
| 8.7 | 7388 | 5574 | 12962 | 1399.74 | 6.2373 | 7.2347 |
| 8.8 | 8632 | 6511 | 15143 | 1401.53 | 6.2453 | 7.3268 |
| 8.9 | 9977 | 7526 | 17503 | 1403.31 | 6.2532 | 7.4179 |
| 9 | 11425 | 8618 | 20043 | 1405.09 | 6.2611 | 7.5078 |

**Sheet: LC1 surge**

| LC1 routing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Design surge, 25-year 24-hour rain, outfall gate shut. 5-minute steps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, h | Minute | Rain, in | Creek, ft | Sewer grade, ft | Roof on yard? | Runoff, cfs | Gate leak, cfs | Seepage, cfs | Pumped, cfs | Gravity, cfs | Trial storage, cf | Trial table row | Trial level, ft | Trial net out, cfs | Storage, cf |
| 0 | 0 | 0 | 3.23 | 2.9 | 0 | 0 | 0 | 0 | 6.1281 | 0 |   |   |   |   | 0 |
| 0.0833 | 5 | 0 | 3.33 | 2.9028 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.1667 | 10 | 0 | 3.42 | 2.9056 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.25 | 15 | 0 | 3.51 | 2.9083 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.3333 | 20 | 0 | 3.6 | 2.9111 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.4167 | 25 | 0 | 3.68 | 2.9139 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.5 | 30 | 0 | 3.76 | 2.9167 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.5833 | 35 | 0 | 3.84 | 2.9194 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.6667 | 40 | 0 | 3.92 | 2.9222 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.75 | 45 | 0 | 4 | 2.925 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.8333 | 50 | 0 | 4.07 | 2.9278 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 0.9167 | 55 | 0 | 4.14 | 2.9306 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1 | 60 | 0 | 4.2 | 2.9333 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.0833 | 65 | 0 | 4.27 | 2.9361 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.1667 | 70 | 0 | 4.33 | 2.9389 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.25 | 75 | 0 | 4.38 | 2.9417 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.3333 | 80 | 0 | 4.43 | 2.9444 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.4167 | 85 | 0 | 4.48 | 2.9472 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.5 | 90 | 0 | 4.53 | 2.95 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.5833 | 95 | 0 | 4.57 | 2.9528 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.6667 | 100 | 0 | 4.6 | 2.9556 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.75 | 105 | 0 | 4.64 | 2.9583 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.8333 | 110 | 0 | 4.67 | 2.9611 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 1.9167 | 115 | 0 | 4.69 | 2.9639 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2 | 120 | 0 | 4.71 | 2.9667 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.0833 | 125 | 0 | 4.73 | 2.9694 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.1667 | 130 | 0 | 4.74 | 2.9722 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.25 | 135 | 0 | 4.75 | 2.975 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.3333 | 140 | 0 | 4.75 | 2.9778 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.4167 | 145 | 0 | 4.75 | 2.9806 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.5 | 150 | 0 | 4.75 | 2.9833 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.5833 | 155 | 0 | 4.74 | 2.9861 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.6667 | 160 | 0 | 4.72 | 2.9889 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.75 | 165 | 0 | 4.7 | 2.9917 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.8333 | 170 | 0 | 4.68 | 2.9944 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 2.9167 | 175 | 0 | 4.66 | 2.9972 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3 | 180 | 0 | 4.63 | 3 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.0833 | 185 | 0 | 4.59 | 3.0028 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.1667 | 190 | 0 | 4.55 | 3.0056 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.25 | 195 | 0 | 4.51 | 3.0083 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.3333 | 200 | 0 | 4.47 | 3.0111 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.4167 | 205 | 0 | 4.42 | 3.0139 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.5 | 210 | 0 | 4.36 | 3.0167 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.5833 | 215 | 0 | 4.31 | 3.0194 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.6667 | 220 | 0 | 4.25 | 3.0222 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.75 | 225 | 0 | 4.18 | 3.025 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.8333 | 230 | 0 | 4.12 | 3.0278 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 3.9167 | 235 | 0 | 4.05 | 3.0306 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4 | 240 | 0 | 3.97 | 3.0333 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.0833 | 245 | 0 | 3.9 | 3.0361 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.1667 | 250 | 0 | 3.82 | 3.0389 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.25 | 255 | 0 | 3.74 | 3.0417 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.3333 | 260 | 0 | 3.65 | 3.0444 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.4167 | 265 | 0 | 3.57 | 3.0472 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.5 | 270 | 0 | 3.48 | 3.05 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.5833 | 275 | 0 | 3.39 | 3.0528 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |
| 4.6667 | 280 | 0 | 3.3 | 3.0556 | 0 | 0 | 0 | 0 | 6.1281 | 0 | 0 | 1 | 7.4 | 6.1281 | 0 |

… (521 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: LC2 cloudburst**

| LC2 routing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean higher high water, 100-year 3-hour rain, outfall gate open. 5-minute steps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, h | Minute | Rain, in | Creek, ft | Sewer grade, ft | Roof on yard? | Runoff, cfs | Gate leak, cfs | Seepage, cfs | Pumped, cfs | Gravity, cfs | Trial storage, cf | Trial table row | Trial level, ft | Trial net out, cfs | Storage, cf |
| 0 | 0 | 0 | 2.48 | 3.1 | 0 | 0 | 0 | 0 | 6.1281 | 8.1259 |   |   |   |   | 0 |
| 0.0833 | 5 | 0 | 2.58 | 3.1167 | 0 | 0 | 0 | 0 | 6.1281 | 8.0429 | 0 | 1 | 7.4 | 14.171 | 0 |
| 0.1667 | 10 | 0 | 2.69 | 3.1333 | 0 | 0 | 0 | 0 | 6.1281 | 7.9506 | 0 | 1 | 7.4 | 14.0786 | 0 |
| 0.25 | 15 | 0 | 2.79 | 3.15 | 0 | 0 | 0 | 0 | 6.1281 | 7.8657 | 0 | 1 | 7.4 | 13.9938 | 0 |
| 0.3333 | 20 | 0 | 2.89 | 3.1667 | 0 | 0 | 0 | 0 | 6.1281 | 7.7799 | 0 | 1 | 7.4 | 13.908 | 0 |
| 0.4167 | 25 | 0 | 2.99 | 3.1833 | 0 | 0 | 0 | 0 | 6.1281 | 7.6932 | 0 | 1 | 7.4 | 13.8213 | 0 |
| 0.5 | 30 | 0 | 3.09 | 3.2 | 0 | 0 | 0 | 0 | 6.1281 | 7.6055 | 0 | 1 | 7.4 | 13.7336 | 0 |
| 0.5833 | 35 | 0 | 3.19 | 3.2167 | 0 | 0 | 0 | 0 | 6.1281 | 7.5167 | 0 | 1 | 7.4 | 13.6448 | 0 |
| 0.6667 | 40 | 0 | 3.28 | 3.2333 | 0 | 0 | 0 | 0 | 6.1281 | 7.4359 | 0 | 1 | 7.4 | 13.564 | 0 |
| 0.75 | 45 | 0 | 3.38 | 3.25 | 0 | 0 | 0 | 0 | 6.1281 | 7.3451 | 0 | 1 | 7.4 | 13.4732 | 0 |
| 0.8333 | 50 | 0 | 3.47 | 3.2667 | 0 | 0 | 0 | 0 | 6.1281 | 7.2625 | 0 | 1 | 7.4 | 13.3905 | 0 |
| 0.9167 | 55 | 0 | 3.56 | 3.2833 | 0 | 0 | 0 | 0 | 6.1281 | 7.1788 | 0 | 1 | 7.4 | 13.3069 | 0 |
| 1 | 60 | 0 | 3.65 | 3.3 | 0 | 0 | 0 | 0 | 6.1281 | 7.0942 | 0 | 1 | 7.4 | 13.2223 | 0 |
| 1.0833 | 65 | 0 | 3.74 | 3.3167 | 0 | 0 | 0 | 0 | 6.1281 | 7.0085 | 0 | 1 | 7.4 | 13.1366 | 0 |
| 1.1667 | 70 | 0 | 3.82 | 3.3333 | 0 | 0 | 0 | 0 | 6.1281 | 6.9315 | 0 | 1 | 7.4 | 13.0596 | 0 |
| 1.25 | 75 | 0 | 3.9 | 3.35 | 0 | 0 | 0 | 0 | 6.1281 | 6.8536 | 0 | 1 | 7.4 | 12.9817 | 0 |
| 1.3333 | 80 | 0 | 3.98 | 3.3667 | 0 | 0 | 0 | 0 | 6.1281 | 6.7749 | 0 | 1 | 7.4 | 12.9029 | 0 |
| 1.4167 | 85 | 0 | 4.06 | 3.3833 | 0 | 0 | 0 | 0 | 6.1281 | 6.6952 | 0 | 1 | 7.4 | 12.8232 | 0 |
| 1.5 | 90 | 0 | 4.13 | 3.4 | 0 | 0 | 0 | 0 | 6.1281 | 6.6246 | 0 | 1 | 7.4 | 12.7527 | 0 |
| 1.5833 | 95 | 0.047 | 4.2 | 3.9333 | 0 | 1.0026 | 0 | 0 | 6.1281 | 6.5533 | 0 | 1 | 7.4 | 12.6814 | 0 |
| 1.6667 | 100 | 0.049 | 4.26 | 4.4667 | 0 | 1.0453 | 0 | 0 | 6.1281 | 6.4916 | 0 | 1 | 7.4 | 12.6197 | 0 |
| 1.75 | 105 | 0.051 | 4.33 | 5 | 0 | 1.0879 | 0 | 0 | 6.1281 | 6.4188 | 0 | 1 | 7.4 | 12.5469 | 0 |
| 1.8333 | 110 | 0.054 | 4.39 | 5.5333 | 0 | 1.1519 | 0 | 0 | 6.1281 | 6.3558 | 0 | 1 | 7.4 | 12.4839 | 0 |
| 1.9167 | 115 | 0.057 | 4.44 | 6.0667 | 0 | 1.2159 | 0 | 0 | 6.1281 | 6.3028 | 0 | 1 | 7.4 | 12.4309 | 0 |
| 2 | 120 | 0.07 | 4.49 | 6.6 | 0 | 1.4933 | 0 | 0 | 6.1281 | 6.2493 | 0 | 1 | 7.4 | 12.3774 | 0 |
| 2.0833 | 125 | 0.074 | 4.54 | 7.0667 | 0 | 1.5786 | 0 | 0 | 6.1281 | 6.1954 | 0 | 1 | 7.4 | 12.3235 | 0 |
| 2.1667 | 130 | 0.079 | 4.59 | 7.5333 | 1 | 2.0848 | 0 | 0 | 6.1281 | 6.141 | 0 | 1 | 7.4 | 12.2691 | 0 |
| 2.25 | 135 | 0.085 | 4.63 | 8 | 1 | 2.2432 | 0 | 0 | 6.1281 | 6.0972 | 0 | 1 | 7.4 | 12.2252 | 0 |
| 2.3333 | 140 | 0.091 | 4.66 | 8.1667 | 1 | 2.4015 | 0 | 0 | 6.1281 | 6.064 | 0 | 1 | 7.4 | 12.1921 | 0 |
| 2.4167 | 145 | 0.1 | 4.69 | 8.3333 | 1 | 2.639 | 0 | 0 | 6.1281 | 6.0308 | 0 | 1 | 7.4 | 12.1588 | 0 |
| 2.5 | 150 | 0.135 | 4.72 | 8.5 | 1 | 3.5627 | 0 | 0 | 6.1281 | 5.9973 | 0 | 1 | 7.4 | 12.1254 | 0 |
| 2.5833 | 155 | 0.151 | 4.75 | 8.5333 | 1 | 3.9849 | 0 | 0 | 6.1281 | 5.9636 | 0 | 1 | 7.4 | 12.0917 | 0 |
| 2.6667 | 160 | 0.173 | 4.77 | 8.5667 | 1 | 4.5655 | 0 | 0 | 6.1281 | 5.9411 | 0 | 1 | 7.4 | 12.0692 | 0 |
| 2.75 | 165 | 0.231 | 4.78 | 8.6 | 1 | 6.0961 | 0 | 0 | 6.1281 | 5.9298 | 0 | 1 | 7.4 | 12.0579 | 0 |
| 2.8333 | 170 | 0.32 | 4.79 | 8.6 | 1 | 8.4448 | 0 | 0 | 6.1281 | 5.9184 | 0 | 1 | 7.4 | 12.0465 | 0 |
| 2.9167 | 175 | 0.79 | 4.8 | 8.6 | 1 | 20.8481 | 0 | 0 | 6.1782 | 6.5503 | 2640.47 | 7 | 8.0082 | 12.7409 | 2536.31 |
| 3 | 180 | 0.47 | 4.8 | 8.6 | 1 | 12.4033 | 0 | 0 | 6.1772 | 6.5383 | 2438.73 | 6 | 7.9851 | 12.7153 | 2440.73 |
| 3.0833 | 185 | 0.26 | 4.8 | 8.6 | 1 | 6.8614 | 0 | 0 | 6.1555 | 6.2668 | 684.485 | 4 | 7.7171 | 12.4116 | 730.07 |
| 3.1667 | 190 | 0.21 | 4.79 | 8.6 | 1 | 5.5419 | 0 | 0 | 6.1281 | 5.9184 | 0 | 1 | 7.4 | 12.0465 | 0 |
| 3.25 | 195 | 0.161 | 4.78 | 8.6 | 1 | 4.2488 | 0 | 0 | 6.1281 | 5.9298 | 0 | 1 | 7.4 | 12.0579 | 0 |
| 3.3333 | 200 | 0.142 | 4.77 | 8.5667 | 1 | 3.7474 | 0 | 0 | 6.1281 | 5.9411 | 0 | 1 | 7.4 | 12.0692 | 0 |
| 3.4167 | 205 | 0.128 | 4.75 | 8.5333 | 1 | 3.3779 | 0 | 0 | 6.1281 | 5.9636 | 0 | 1 | 7.4 | 12.0917 | 0 |
| 3.5 | 210 | 0.096 | 4.72 | 8.5 | 1 | 2.5334 | 0 | 0 | 6.1281 | 5.9973 | 0 | 1 | 7.4 | 12.1254 | 0 |
| 3.5833 | 215 | 0.088 | 4.69 | 8.45 | 1 | 2.3223 | 0 | 0 | 6.1281 | 6.0308 | 0 | 1 | 7.4 | 12.1588 | 0 |
| 3.6667 | 220 | 0.082 | 4.66 | 8.4 | 1 | 2.164 | 0 | 0 | 6.1281 | 6.064 | 0 | 1 | 7.4 | 12.1921 | 0 |
| 3.75 | 225 | 0.076 | 4.63 | 8.35 | 1 | 2.0056 | 0 | 0 | 6.1281 | 6.0972 | 0 | 1 | 7.4 | 12.2252 | 0 |
| 3.8333 | 230 | 0.072 | 4.59 | 8.3 | 1 | 1.9001 | 0 | 0 | 6.1281 | 6.141 | 0 | 1 | 7.4 | 12.2691 | 0 |
| 3.9167 | 235 | 0.068 | 4.54 | 8.25 | 1 | 1.7945 | 0 | 0 | 6.1281 | 6.1954 | 0 | 1 | 7.4 | 12.3235 | 0 |
| 4 | 240 | 0.055 | 4.49 | 8.2 | 1 | 1.4515 | 0 | 0 | 6.1281 | 6.2493 | 0 | 1 | 7.4 | 12.3774 | 0 |
| 4.0833 | 245 | 0.053 | 4.44 | 8.1 | 1 | 1.3987 | 0 | 0 | 6.1281 | 6.3028 | 0 | 1 | 7.4 | 12.4309 | 0 |
| 4.1667 | 250 | 0.05 | 4.39 | 8 | 1 | 1.3195 | 0 | 0 | 6.1281 | 6.3558 | 0 | 1 | 7.4 | 12.4839 | 0 |
| 4.25 | 255 | 0.048 | 4.33 | 7.9 | 1 | 1.2667 | 0 | 0 | 6.1281 | 6.4188 | 0 | 1 | 7.4 | 12.5469 | 0 |
| 4.3333 | 260 | 0.046 | 4.26 | 7.6333 | 1 | 1.2139 | 0 | 0 | 6.1281 | 6.4916 | 0 | 1 | 7.4 | 12.6197 | 0 |
| 4.4167 | 265 | 0.045 | 4.2 | 7.3667 | 1 | 1.1876 | 0 | 0 | 6.1281 | 6.5533 | 0 | 1 | 7.4 | 12.6814 | 0 |
| 4.5 | 270 | 0.044 | 4.13 | 7.1 | 0 | 0.9386 | 0 | 0 | 6.1281 | 6.6246 | 0 | 1 | 7.4 | 12.7527 | 0 |
| 4.5833 | 275 | 0 | 4.06 | 6.75 | 0 | 0 | 0 | 0 | 6.1281 | 6.6952 | 0 | 1 | 7.4 | 12.8232 | 0 |
| 4.6667 | 280 | 0 | 3.98 | 6.4 | 0 | 0 | 0 | 0 | 6.1281 | 6.7749 | 0 | 1 | 7.4 | 12.9029 | 0 |

… (17 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Wet well**

| Wet well floor, levels and pump starts |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ES-CE-417 7.6, GTM-26-031 section 5, Bergen Point 26-4471. |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Check |   |   |   |   |   |   |
| Floor elevation | -5.6 | ft |   |   |   |   |   |   |   |
| Underside of base | -7.1 | ft |   |   |   |   |   |   |   |
| Subgrade, underside of stone | -8.1 | ft | OK, 0.40 ft to spare |   |   |   |   |   |   |
| Height is a 6-in step | 0 |   | OK |   |   |   |   |   |   |
| Lowest pump-off, floor + minimum submergence | -2.85 | ft | OK, pump-off at -2.50 |   |   |   |   |   |   |
| Lead on at or below inlet invert 1.50 | 1.5 | ft | OK |   |   |   |   |   |   |
| Working volume, lead on to pump-off | 2274.07 | gal |   |   |   |   |   |   |   |
| One-pump flow at lead on (highest in the band) | 1305.87 | gpm |   |   |   |   |   |   |   |
| Worst inflow for starts, half the pump flow | 652.936 | gpm |   |   |   |   |   |   |   |
| Shortest time between starts, 4 x volume / flow | 6.9657 | min |   |   |   |   |   |   |   |
| Most starts per hour | 8.6137 | per h | OK, limit 10 |   |   |   |   |   |   |
| Working volume needed at the start limit | 1958.81 | gal | OK |   |   |   |   |   |   |
| Every floor the precast steps allow near the limit. Starts use the deepest pump-off each floor permits. |   |   |   |   |   |   |   |   |   |
| Floor-to-slab height, ft | Floor, ft | Subgrade, ft | Deep enough? Not too deep? | Starts per hour | FS, no lip | FS, 6 in | FS, 12 in | FS, 18 in | FS, 24 in |
| 12 | -4.1 | -6.6 | NO, too many starts | 12.0893 | 0.8679 | 0.9984 | 1.1013 | 1.1838 | 1.2511 |
| 12.5 | -4.6 | -7.1 | NO, too many starts | 10.285 | 0.8587 | 0.991 | 1.0953 | 1.1789 | 1.2471 |
| 13 | -5.1 | -7.6 | OK | 8.9493 | 0.8501 | 0.984 | 1.0896 | 1.1744 | 1.2434 |
| 13.5 | -5.6 | -8.1 | OK | 7.9206 | 0.8419 | 0.9773 | 1.0842 | 1.1699 | 1.2397 |
| 14 | -6.1 | -8.6 | NO, too deep | 7.104 | 0.8336 | 0.9703 | 1.0782 | 1.1647 | 1.2353 |
| Height 13.5 ft (floor el -5.60) is picked. It is the deepest standard height above Arjun's limit, and it leaves 0.35 ft over minimum submergence for level-sensor error. Height 13.0 ft also works but only with pump-off right at the submergence limit. |   |   |   |   |   |   |   |   |   |
| The wet well volume is not counted as storm storage. At about 410 cf between el 2.0 and 7.4, it covers the few seconds the second pump takes to start. |   |   |   |   |   |   |   |   |   |

**Sheet: Flotation**

| Will the empty wet well float? |   |   |   |
|---|---|---|---|
| ES-CE-417 section 8. Wet well empty, creek at LC1 peak, seepage pressure under the base from GTM-26-031 Table 2. |   |   |   |
| Item | Value | Unit | Note |
| Outside diameter | 11.6667 | ft |   |
| Base diameter with lip | 14.6667 | ft |   |
| Full base area | 168.948 | sf | Uplift acts on all of it |
| Weight of walls | 57432.2 | lb |   |
| Weight of base slab and lip | 38013.3 | lb |   |
| Weight of top slab less hatch | 12360.2 | lb | Aluminum cover not counted |
| Soil over the lip, total weight | 98281.6 | lb | Top of lip to yard grade. Ponded water not counted. |
| Total holding down | 206087 | lb |   |
| Total head at underside of base | 9.61 | ft | Table 2 at 22 ft from the wall, read between depths. Higher than the yard and the spring well readings (3.4 to 4.6) because the creek pushes under the wall. |
| Water pressure at underside | 1042.7 | psf |   |
| Total uplift | 176163 | lb |   |
| FACTOR OF SAFETY | 1.1699 |   | Minimum 1.15 |
| Check | OK |   |   |
| How sure is it? |   |   |   |
| Case | FS |   | What it means |
| 12-in lip with Table 2 pressure | 1.0842 |   | Not enough. |
| 12-in lip if you only used ponded water (LC1 peak level) | 1.1871 |   | Looks fine, but it is the wrong pressure. |
| 24-in lip with Table 2 pressure | 1.2397 |   | The fallback if the ground pressure turns out higher. |
| Chosen lip, pressure averaged over the near edge, center and far edge | 1.1676 |   | The side nearest the wall sees more pressure. Table 2, el -7 column. |
| Chosen lip, taking out the 24-in inlet hole and three 10-in riser holes | 1.1665 |   | Makes almost no difference. |
| Extra ground-water head that would bring the chosen lip down to the minimum, ft | 0.2887 |   | Geotechnical to confirm Table 2 is good to this. |
| During construction: top slab on, no backfill, dewatering stopped, well water at el 4.6 | 0.874 |   | Below 1.0, it floats. Keep the box dewatered until the backfill is up to grade. |
| Pressure on the ground with the well full of water and soil on the lip, psf | 1611.44 |   | Geotechnical allows 2,500 psf (GTM-26-031 section 5). No uplift taken off. |

**Sheet: Power**

| Station diesel |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Limits from M. Rice, 7 July 2026: 26 kW running at nameplate, 100 kVA for any one start. |   |   |   |   |   |   |   |   |
| Model | Motor hp | Efficiency | Locked rotor, A | kW each | kW, duty pumps | Start, kVA | Running OK? | Start OK? |
| TH 6M-7.5 | 7.5 | 0.875 | 64 | 6.3943 | 12.7886 | 50.9916 | OK | OK |
| TH 8N-10 | 10 | 0.885 | 81 | 8.4294 | 16.8588 | 64.5362 | OK | OK |
| TH 8S-10 | 10 | 0.885 | 81 | 8.4294 | 16.8588 | 64.5362 | OK | OK |
| TH 8S-15 | 15 | 0.9 | 116 | 12.4333 | 24.8667 | 92.4222 | OK | OK |
| TH 10S-20 | 20 | 0.91 | 145 | 16.3956 | 32.7912 | 115.528 | NO | NO |
| TH 10N-25 | 25 | 0.917 | 182 | 20.3381 | 40.6761 | 145.007 | NO | NO |
| For Monique Rice: chosen pump |   |   |   |   |   |   |   |   |
| Pumps installed |   |   | 3 |   |   |   |   |   |
| Most that may run together |   |   | 2 |   |   |   |   |   |
| Motor, hp |   |   | 15 |   |   |   |   |   |
| Locked rotor amps at 460 V |   |   | 116 |   |   |   |   |   |
| kW each, nameplate |   |   | 12.4333 |   |   |   |   |   |
| kW running, total |   |   | 24.8667 |   |   |   |   |   |
| kW if every installed pump ran |   |   | 37.3 |   |   |   |   |   |
| kVA, one start |   |   | 92.4222 |   |   |   |   |   |
| Interlock needed? |   |   | YES: lock out the extra pump |   |   |   |   |   |

**Sheet: Quote check**

| Torrance-Hale quote TH-Q-26-0718: 3 x TH 10N-25 |   |   |   |   |
|---|---|---|---|---|
| Quoted at 2,250 gpm and 26 ft each, two running, floor at el -9.5. |   |   |   |   |
| Check | Quoted pump | Limit | Result | Why |
| One motor start, kVA | 145.007 | 100 | NO | Station diesel |
| Two running, kW | 40.6761 | 26 | NO | Station diesel |
| Header velocity at 4,500 gpm, ft/s | 11.8404 | 10 | NO | 12-in header is already bought |
| Subgrade with floor at el -9.5, ft | -12 | -8.5 | NO | Ground heave. Geotechnical will not go deeper. |
| Starts per hour, floor -5.60, 3.75 ft submergence | 18.5951 | 8 | NO | One-pump flow 2361 gpm at lead on, from the script |
| Head really needed for 2,250 gpm each at el -5.5, ft | 36.9794 | 26 | NO | The quote lifts to the creek (el 12.64). The water has to go over the wall at el 17.40. |
| In its favor: with two running it would hold the yard to el 7.92 in LC1, and it ships in 6 weeks. But the diesel cannot start even one of them. |   |   |   |   |
| Quoted total: 3 pumps, 3 elbow and rail sets, panel, start-up | 208570 |   |   |   |

… (3 more sheets in the original file: Pump options, What-ifs, Notes)

## WCS\_pump\_station\_check.py

[Open the file](output/WCS_pump_station_check.py) · Python code, 10 KB

```
#!/usr/bin/env python3
"""
Wallabout Creek Substation - drainage pump station.
Independent check of the workbook WCS_Pump_Station_Calcs.xlsx (ES-CE-417 Rev 4).

The workbook routes in live formulas at the 5-minute step of the storm files.
This script repeats the routing at a 5-second step, runs every Torrance-Hale
model, and runs the what-if cases. Its printed results are pasted into the
workbook sheets "Pump options" and "What-ifs".

Run:  python WCS_pump_station_check.py <folder with the input files> [results.json]
Needs: openpyxl, numpy
"""
import csv, json, math, os, sys
import numpy as np
import openpyxl

IN = sys.argv[1] if len(sys.argv) > 1 else "inputs"
GPM = 448.831          # gpm per cfs
G = 32.2
DT = 300.0             # s, step of the storm files

# ---------------------------------------------------------------- input files
def read_storm(name):
    with open(os.path.join(IN, name)) as f:
        rows = [r for r in csv.reader(l for l in f if not l.startswith("#"))][1:]
    a = np.array(rows, float)
    return dict(t=a[:, 1], rain=a[:, 2], stage=a[:, 3])

STORM = {"LC1": read_storm("WCS_LC1_surge_48h.csv"),
         "LC2": read_storm("WCS_LC2_cloudburst_6h.csv")}

wb = openpyxl.load_workbook(os.path.join(IN, "WCS_site_data_rev3.xlsx"), data_only=False)
ws = wb["Ponding storage"]
EL = np.array([ws.cell(r, 1).value for r in range(4, 21)], float)
VOL = np.array([ws.cell(r, 2).value + ws.cell(r, 3).value for r in range(4, 21)], float)  # moats NOT counted
VOL_MOAT = np.array([ws.cell(r, 4).value for r in range(4, 21)], float)

wb = openpyxl.load_workbook(os.path.join(IN, "Torrance-Hale_pump_data_60Hz.xlsx"), data_only=True)
ws = wb["Summary"]
PUMP = {}
for r in range(4, 10):
    v = [ws.cell(r, c).value for c in range(1, 14)]
    tab = wb[v[0].replace("TH ", "")]
    cur = np.array([[tab.cell(i, c).value for c in range(1, 6)]
                    for i in range(4, tab.max_row + 1) if tab.cell(i, 1).value is not None], float)
    PUMP[v[0]] = dict(disc=v[1], hp=v[4], eff=v[5], lra=v[6], starts=v[7], qmin=v[9], qmax=v[10],
                      sub=v[11], weeks=v[12], q=cur[:, 0], h=cur[:, 1], bhp=cur[:, 3])

# -------------------------------------------------- constants from the folder
CA = dict(A1=0.82*0.70, A2=0.64*0.70, A3=0.66*0.95, A4=0.12*0.95)   # yard
CA_ROOF = 0.44*0.95                                                # control house roof, HC-2
A_MOAT = 0.31*1.00
SEEP = 0.042*742.0                # gpm per ft of head
GATE = 3*25.0                     # gpm when stage > 7.0
RIM, HGL_TOL = 7.65, 0.3          # lowest leader boot rim; accuracy of the city model
HGL = {"LC1": ([0,6,12,15,18,20,21,22,24,26,27,28,30,32,33,34,36,40,48],
               [2.9,3.1,3.0,3.6,5.2,6.9,7.9,8.3,8.7,8.9,8.9,8.9,8.8,8.4,8.0,7.3,5.6,3.9,3.0]),
       "LC2": ([0,1.5,2,2.25,2.5,2.75,3,3.25,3.5,4,4.25,4.5,5,6],
               [3.1,3.4,6.6,8.0,8.5,8.6,8.6,8.6,8.5,8.2,7.9,7.1,5.0,3.6])}
HP_EL, STAGE_PK = 17.40, 12.64
RISER_D = {6: 6.28, 8: 8.39, 10: 10.46}
L_RISER, L_UP, L_DN, D_HDR = 24.0, 118.0, 96.0, 12.46
K_RISER = 2*0.28 + 2.2 + 0.80 + 0.20 + 0.60    # 2 bends, check, plug, increaser, wye (on riser velocity)
K_UP, K_DN = 3*0.28, 3*0.28 + 0.50 + 1.0

# ------------------------------------------------------------------ hydraulics
def vh(q, d):                     # velocity head, ft; q gpm, d in
    return (q/GPM/(math.pi/4*(d/12)**2))**2/(2*G)
def hw(q, d, L, C):               # Hazen-Williams, ft
    return 10.44*L*q**1.852/(C**1.852*d**4.8704)

def pump_level(p, n, q, C=120., siphon=False, hscale=1.0, qscale=1.0,
               stage=STAGE_PK, kv=1.0):
    """Wet well level at which each of n pumps delivers q gpm."""
    qt, d = n*q, RISER_D[p["disc"]]
    up = K_RISER*vh(q, d) + hw(q, d, L_RISER, C) + K_UP*vh(qt, D_HDR) + hw(qt, D_HDR, L_UP, C)
    dn = K_DN*vh(qt, D_HDR) + hw(qt, D_HDR, L_DN, C)
    top = stage + dn if siphon else max(HP_EL + kv*vh(qt, D_HDR), stage + dn)
    return top + up - np.interp(q/qscale, p["q"], p["h"])*hscale

def q_each(p, n, wl, **kw):
    if n == 0: return 0.0
    lo, hi = 0.0, p["q"][-1]
    for _ in range(50):
        mid = (lo + hi)/2
        if pump_level(p, n, mid, **kw) < wl: lo = mid
        else: hi = mid
    return lo

def q_gravity(level, stage):      # 15-in RCP outfall, full pipe, cfs (ES-CE-417 s.6)
    D, n, L = 1.25, 0.013, 212.0
    K = 0.5 + 0.8 + 1.0 + 29.16*n**2*L/(D/4)**(4/3)
    return math.pi/4*D*D*math.sqrt(2*G*max(level - stage, 0)/K)

def route(case, p=None, n=2, q_const=None, roof="grade", moat=False, moat_storage=False, gravity=None,
          sub=60, **kw):
    s = STORM[case]
    vol = VOL + (VOL_MOAT - VOL_MOAT[0] if moat_storage else 0)
    gravity = (case == "LC2") if gravity is None else gravity
    grid = np.linspace(7.4, 9.0, 33)
    Qp = (np.full(33, q_const) if q_const is not None else
          np.array([n*q_each(p, n, e, **kw) for e in grid]))/GPM
    S, out, dt = 0.0, [(0, 7.4, 0, 0, 0, 0)], DT/sub
    for i in range(1, len(s["t"])):
        hgl = np.interp(s["t"][i], *HGL[case])
        on = {"grade": hgl + HGL_TOL >= RIM, "always": True, "never": False}[roof]
        ca = sum(CA.values()) + (CA_ROOF if on else 0) + (A_MOAT if moat else 0)
        runoff = ca*s["rain"][i]*12*1.00833          # acre-in/hr to cfs
        for k in range(sub):
            z = np.interp(S, vol, EL)
            st = s["stage"][i-1] + (k + .5)/sub*(s["stage"][i] - s["stage"][i-1])
            seep = (SEEP*max(st - z, 0) + (GATE if st > 7.0 else 0))/GPM
            qp, qg = np.interp(z, grid, Qp), q_gravity(z, st) if gravity else 0.0
            S = max(0.0, S + (runoff + seep - qp - qg)*dt)
        out.append((s["t"][i], np.interp(S, vol, EL), runoff, seep, qp, qg))
    a = np.array(out)
    j = a[:, 1].argmax()
    return dict(peak=float(a[j, 1]), t=float(a[j, 0]), qp=float(a[j, 4]*GPM), qg=float(a[j, 5]),
                inflow=float((a[:, 2] + a[:, 3]).max()), seep=float(a[:, 3].max()*GPM), series=a)

def required(case, limit, **kw):  # constant pump flow that holds the limit
    lo, hi = 0.0, 12000.0
    for _ in range(30):
        mid = (lo + hi)/2
        if route(case, q_const=mid, sub=30, **kw)["peak"] > limit: lo = mid
        else: hi = mid
    return hi

# ------------------------------------------------------------------- results
def main():
    R = {}
    print("Constant pump flow needed (gpm)")
    for lim in (7.80, 8.20):
        R[f"req{lim:.2f}"] = {c: required(c, lim) for c in STORM}
        print(f"  limit {lim:.2f}", {k: round(v) for k, v in R[f'req{lim:.2f}'].items()})

    print("\nAll models, 2 pumps running (firm). Levels: off = floor -5.60 + submergence, lead on 1.50, lag 2.00")
    R["models"] = {}
    for m, p in PUMP.items():
        off = -5.60 + p["sub"]
        a, b = route("LC1", p), route("LC2", p)
        pk = max(a["peak"], b["peak"])
        q1off, q1lag = q_each(p, 1, off), q_each(p, 1, 2.0)
        q1on = q_each(p, 1, 1.5)
        q2off, q2pk = q_each(p, 2, off), q_each(p, 2, pk)
        qs = [q1off, q1lag, q2off, q2pk]
        starts = 15*q1on/((1.5 - off)*76*7.4805)
        R["models"][m] = dict(LC1=a["peak"], LC2=b["peak"], q1off=q1off, q1lag=q1lag, q2off=q2off, q2pk=q2pk,
            v1=q1off/GPM/(math.pi/4*(D_HDR/12)**2), v2=2*q2pk/GPM/(math.pi/4*(D_HDR/12)**2),
            kw=2*p["hp"]*.746/p["eff"], kva=p["lra"]*.46*3**.5, starts=starts, maxstarts=p["starts"],
            bhp=float(max(np.interp(q, p["q"], p["bhp"]) for q in np.linspace(min(qs), max(qs), 60))),
            hp=p["hp"], aor=bool(min(qs) >= p["qmin"] and max(qs) <= p["qmax"]), weeks=p["weeks"],
            qmin=p["qmin"], qmax=p["qmax"])
        print(m, {k: round(v, 2) if isinstance(v, float) else v for k, v in R["models"][m].items()})

    p = PUMP["TH 8S-15"]
    print("\nWhat-ifs, two TH 8S-15 unless noted")
    base = {}
    W = [("Base case", {}),
         ("Control house roof left out (as the site data sheet has it)", dict(roof="never")),
         ("Control house roof on the yard for the whole storm", dict(roof="always")),
         ("Moat stone counted as storage (not allowed, 5.2)", dict(moat_storage=True)),
         ("Moats already full, moat rain spills to the yard", dict(moat=True)),
         ("Pump at low end of grade 1B: head 3% low, flow 5% low", dict(hscale=.97, qscale=.95)),
         ("Velocity head at the header high point left out", dict(kv=0.)),
         ("Pipe like new, C = 140", dict(C=140.)),
         ("Only one pump runs", dict(n=1)),
         ("Cloudburst with the outfall gate left shut", dict(gravity=False))]
    R["whatif"] = []
    for name, kw in W:
        a, b = route("LC1", p, **kw), route("LC2", p, **kw)
        R["whatif"].append((name, a["peak"], b["peak"]))
        print(f"  {name:62s} LC1 {a['peak']:.3f} at {a['t']:.2f} h   LC2 {b['peak']:.3f} at {b['t']:.2f} h")
    q = PUMP["TH 10N-25"]
    R["quote"] = {x: route(x, q)["peak"] for x in STORM}
    R["quote"]["q1on"] = q_each(q, 1, 1.5)
    R["siphon"] = {f"{st}": [q_each(p, n, 2.0, siphon=True, stage=st) for n in (1, 2)] for st in (2.5, 4.8, 12.64)}
    print("  If AV-1 sticks shut and the header siphons, gpm each at el 2.0, 1 and 2 pumps, by creek stage:", R["siphon"])
    a, b = route("LC1", p), route("LC2", p)
    for k, r in (("LC1", a), ("LC2", b)):
        R[k] = {x: r[x] for x in r if x != "series"}
        print(k, {x: round(v, 3) for x, v in R[k].items()})
    print("  steps of 300/60/5 s, LC1:", [round(route("LC1", p, sub=s)["peak"], 3) for s in (1, 5, 60)],
          "LC2:", [round(route("LC2", p, sub=s)["peak"], 3) for s in (1, 5, 60)])

    print("\nOperating points TH 8S-15")
    R["op"] = []
    for n, wl, C in [(1,-2.5,120),(1,1.5,120),(1,2.0,120),(2,-2.5,120),(2,2.0,120),(2,a["peak"],120),(2,8.2,120),
                     (1,8.2,120),(1,2.0,140),(2,8.2,140),(1,8.2,140)]:
        q = q_each(p, n, wl, C=C)
        R["op"].append((n, wl, C, q, float(np.interp(q, p["q"], p["h"])), float(np.interp(q, p["q"], p["bhp"]))))
        print("  n=%d level %.2f C=%d: %.0f gpm each, %.1f ft, %.1f bhp" % R["op"][-1])
    if len(sys.argv) > 2:
        R["series"] = {c: route(c, p)["series"].tolist() for c in STORM}
        json.dump(R, open(sys.argv[2], "w"))

if __name__ == "__main__":
    main()
```

## WCS\_Pump\_Station\_Design\_Memo.docx

[Open the file](output/WCS_Pump_Station_Design_Memo.docx) · Word document, 366 KB

**To:** Ruth Guzman **From:** Ethan Contreras **Cc:** Zachary Dixon, Monique Rice **Date:** July 17, 2026  
For project meeting. Calculations not yet checked by Arjun Bowman.

**Buy three Torrance-Hale TH 8S-15 pumps: two run, one stands by.** The worst storm then puts the yard water at el 8.16, against a limit of el 8.20 (el = elevation in feet, NAVD88).

**That limit only holds if relay cabinet RJB-4 is raised first.** As the yard stands today the limit is el 7.80. No pump can meet that, because the 12-inch pipe we have already bought cannot carry enough water. The last outage for the work this year is **October 17-18**.

**Zachary: no, do not buy the quote you have.** The station diesel cannot start even one of the quoted 25 hp motors. It also fails on four other points (section 5).

| **What**                                | **Answer**                                                                                                |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **Highest yard water**                  | Surge storm (LC1) el **8.16**. Cloudburst (LC2) el **8.00**.                                              |
| **Highest we can allow**                | El **7.80** today. El **8.20** once RJB-4 is raised.                                                      |
| **Pumps**                               | 3 x TH 8S-15, 15 hp, two running                                                                          |
| **What each really pumps, two running** | **1,175 gpm at 26.1 ft** at pump-off, up to **1,390 gpm at 17.8 ft** at peak water                        |
| **Pump levels**                         | Off **-2.50**, lead pump on **1.50**, second pump on **2.00**                                             |
| **Wet well**                            | Floor **-5.60**, base lip **18 in**. Safety factor against floating 1.17 (minimum 1.15).                  |
| **Station diesel**                      | **24.9 kW** running (26 allowed). **92.4 kVA** to start one (100 allowed). Third pump must be locked out. |

**What we need from others**

| **Who**             | **What**                                                                                                                                                             | **By**        |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| **Arjun Bowman**    | Check the workbook. Confirm the dig to el -8.10 and the ground water pressure under the base.                                                                        | July 31       |
| **Monique Rice**    | Confirm the diesel figures above and the lockout on the third pump.                                                                                                  | July 31       |
| **Zachary Dixon**   | Get a new quote for three TH 8S-15 to the data sheet on page 6. Order by August 14: they take 12 weeks, so November 6.                                               | August 14     |
| **Ruth Guzman**     | Release the wet well base to Bergen Point, once Arjun agrees (4 weeks to deliver).                                                                                   | August 7      |
| **Chris Peterson**  | Raise RJB-4 on a 14-inch stand, as done for RJB-2 (about \$3,800). Confirm the slot by August 14.                                                                    | October 17-18 |
| **Chris Peterson**  | Add to the storm procedure: drain the moats before a forecast storm, and shut the outfall gate only for a surge warning. Have sewer backwater valve BWV-1 inspected. | December 4    |
| **Wall contractor** | Leave the last closure gate out until RJB-4 is up and the pumps are tested.                                                                                          | December 4    |

#### 1. How high the water gets, and how high it may get

The lowest spot in the yard is el 7.40, so el 8.16 is about 9 inches of water there.

| **Storm**                                                     | **Peak level** | **Standing water lasts** | **Most water coming in** | **What takes it away at the peak** |
|---------------------------------------------------------------|----------------|--------------------------|--------------------------|------------------------------------|
| LC1 surge. 25-year rain, creek at el 12.64, outfall gate shut | 8.16           | About 40 min             | 16.3 cfs                 | Pumps only, 6.2 cfs                |
| LC2 cloudburst. 100-year rain, high tide, outfall gate open   | 8.00           | About 15 min             | 20.8 cfs                 | Pumps 6.2 cfs, outfall 6.6 cfs     |

(picture: Yard water level in both storms against the limits)

##### What sets the limit

- **Today, RJB-4.** Its live parts are at el 8.30, and the standard wants 6 inches of clearance. That gives el 7.80. Holding 7.80 in the surge would take about 5,690 gpm. The 12-inch pipe is limited to about 3,800 gpm.

- **Once RJB-4 is raised, the TB-3 oil moat.** Yard water may not enter oil containment, and the TB-3 curb is at el 8.20. A 14-inch stand puts the RJB-4 live parts at about el 9.47. It needs at least 5 inches.

- **If we miss October,** the next outage is in April. Until then a design surge would come within 2 inches of live parts in RJB-4.

##### Two things in the site data that change the answer

- **The control house roof counts.** The site data sends it to the city sewer. But the city says that sewer backs up to el 8.9 in the surge and 8.6 in the cloudburst. The roof leaders drop into open boots at about el 7.7, so the roof water spills into the yard. That adds 0.15 ft.

- **The moat stone does not count as storage.** The storage table includes it, but it is oil containment. Using it would show the water 0.20 ft too low in the surge.

##### The margin is half an inch

The standard is met, with little to spare. Water would go over the TB-3 curb if:

- the moats are already full when the surge storm comes (el 8.27)

- only one pump runs in the surge (el 8.46). Even then it stays below every live part, once RJB-4 is up

- the outfall gate is left shut in a cloudburst (el 8.38)

So station procedure must say: drain the moats before a forecast storm, and keep the outfall gate open unless there is a surge warning. **I also suggest raising the TB-3 curb by 1¼ inches.** TB-4 is the next lowest at el 8.30, so that takes the spare room from 0.04 to 0.14 ft. It is not needed to meet the standard.

#### 2. Which pumps, and what they really do

The pipe goes up and over the flood wall at el 17.40, with an air valve at the top. So the pumps always lift to el 17.40, whatever the creek is doing. The lift shrinks as water rises in the wet well, and each pump moves more. The figure shows where pump and pipe settle.

(picture: Pump curve against pipe curves at pump-off and at peak water)

| **Running**           | **Water level** | **Each pump** | **Total** | **Head** | **Motor load** | **Speed in 12-in pipe** |
|-----------------------|-----------------|---------------|-----------|----------|----------------|-------------------------|
| One, at pump-off      | -2.50           | 1,220 gpm     | 1,220 gpm | 24.6 ft  | 9.9 hp         | 3.2 ft/s                |
| One, as second starts | 2.00            | 1,315 gpm     | 1,315 gpm | 20.8 ft  | 9.2 hp         | 3.5 ft/s                |
| Two, at pump-off      | -2.50           | 1,175 gpm     | 2,350 gpm | 26.1 ft  | 10.1 hp        | 6.2 ft/s                |
| Two, cloudburst peak  | 8.00            | 1,385 gpm     | 2,775 gpm | 18.0 ft  | 8.5 hp         | 7.3 ft/s                |
| Two, surge peak       | 8.16            | 1,390 gpm     | 2,780 gpm | 17.8 ft  | 8.5 hp         | 7.3 ft/s                |
| Allowed               |                 | 600 to 1,500  |           |          | 15 hp          | 2 to 10 ft/s            |

The surge needs about 2,540 gpm at the peak with one pump out of service. Two TH 8S-15 give 2,780. If the pumps arrive at the bottom of the maker's test tolerance, the peak is el 8.18, still inside the limit.

**Why not the other five** (two running, one out)

| **Pump**              | **Surge peak** | **Result**                                                                                |
|-----------------------|----------------|-------------------------------------------------------------------------------------------|
| TH 6M-7.5             | 8.43           | No. Water too high. One pump alone moves the pipe water too slowly, so grit settles.      |
| TH 8N-10              | 8.17           | No. Runs past the maker's flow limit and overloads its 10 hp motor.                       |
| TH 8S-10              | 8.25           | No. Close, but water goes over the TB-3 curb.                                             |
| **TH 8S-15**          | **8.16**       | **Yes. Passes every check.**                                                              |
| TH 10S-20             | 7.91           | No. Too much for the diesel and the 12-in pipe. Overloads its motor and starts too often. |
| TH 10N-25 (the quote) | 7.92           | No. Too much for the diesel and the 12-in pipe, and starts too often.                     |

#### 3. Wet well: levels, floor and base lip

(picture: Section through the wet well with levels)

- **Floor, el -5.60.** Arjun allows no digging below el -8.5, because of pressurized gravel underneath. The precast comes in 6-inch steps. A 13 ft 6 in height is the deepest that fits. The dig stops at el -8.10.

- **Pump-off, el -2.50.** The pump needs 2.75 ft of water over the floor, so the lowest possible is -2.85. I left 0.35 ft for level-sensor error.

- **Pump-on.** The standard has the lead pump start no higher than the inlet pipe, el 1.50, and the second 0.5 ft above that. At worst a pump starts 8.6 times an hour. The maker allows 10.

- **Lip, 18 inches.** In a surge the creek pushes water under the wall. At the base it presses as if it stood at el 9.6, well above the yard. Against that, the weight of the well and the soil on its lip has to win by 15 percent.

| **Base lip**                                           | **12 in**   | **18 in**        | **24 in**    |
|--------------------------------------------------------|-------------|------------------|--------------|
| Safety factor, ground water pressure from Arjun's memo | 1.08, fails | **1.17, passes** | 1.24, passes |
| Same, if only yard water is used (wrong)               | 1.19        | 1.28             | 1.36         |

The 18-inch lip passes as long as the ground water pressure is no more than 0.29 ft higher than Arjun's figure. **If he cannot confirm that, order the 24-inch lip.** During construction the well would float without its backfill, so dewatering must run until the backfill is up to grade.

#### 4. Motor information for Monique

| **Item**                               | **Value**                                                                                                                                                    | **Limit**                           |
|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| **Pumps installed / running together** | 3 / 2                                                                                                                                                        | Two TH 8S-15 at most on this diesel |
| **Motor**                              | 15 hp, 460 V, 3-phase, 90.0% efficient                                                                                                                       |                                     |
| **Running load at nameplate**          | 12.43 kW each, **24.9 kW** for two                                                                                                                           | 26 kW                               |
| **Locked rotor amps**                  | 116 A                                                                                                                                                        |                                     |
| **Starting load, one motor**           | **92.4 kVA**                                                                                                                                                 | 100 kVA                             |
| **Starters**                           | Full voltage. No drives or soft starters (ES-CE-417 7.2).                                                                                                    |                                     |
| **Interlock**                          | **Yes.** Third pump locked out whenever two are running. All three would draw 37.3 kW. Starts staggered, one at a time, also after a transfer to the diesel. |                                     |

Full-load amps are not in the Torrance-Hale data. The data sheet asks for them. Chris is fine with the pump panel on the east side by the creek wall. Its live parts go at el 10.50 or higher.

#### 5. The Torrance-Hale quote (TH-Q-26-0718): no

The quote is for three TH 10N-25, 25 hp, \$208,570 with panel and start-up. The six-week delivery is attractive, but the pumps cannot be used here:

| **Check**                                | **Quoted pump** | **Our limit**   |
|------------------------------------------|-----------------|-----------------|
| Start one motor on the diesel            | 145 kVA         | 100 kVA         |
| Run two on the diesel                    | 40.7 kW         | 26 kW           |
| Speed in the 12-in pipe at 4,500 gpm     | 11.8 ft/s       | 10 ft/s         |
| Bottom of dig for their floor at el -9.5 | el -12.0        | el -8.5         |
| Starts per hour in our 10-ft well        | About 19        | 8 (their limit) |

The basis is also wrong. They used a 10-year storm, and they lifted the water to the creek level, not over the wall. At 4,500 gpm our pipe needs about 37 ft of head, not the 26 ft quoted. Ask the same vendor for the TH 8S-15. The quoted price runs out August 31, but it covers the wrong pump, so there is no reason to rush.

#### 6. What I assumed

- The moats start each storm empty. Their drains are locked shut, and each has room for its oil plus the full storm.

- Backwater valve BWV-1 holds. If it leaks, city sewage comes up through the roof leader boots. It should be inspected before December.

- Ground water pressure is read at the center of the well, 22 ft from the wall.

- The alarm level (el 3.00) and low-level cutout (el -2.85) on the data sheet are my proposals.

The workbook has the full list, the what-if cases and the sources. A separate script re-ran the storms at 5-second steps and matched the workbook within 0.01 ft.

#### Pump station data sheet

Wallabout Creek Substation, interior drainage pump station. Elevations in ft NAVD88. Basis: ES-CE-417 Rev 4.

[TABLE]
