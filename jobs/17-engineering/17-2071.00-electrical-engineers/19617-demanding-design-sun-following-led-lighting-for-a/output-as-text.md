# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Meridian\_LED\_lighting\_workbook.xlsx

[Open the file](output/Meridian_LED_lighting_workbook.xlsx) · Excel workbook, 234 KB

**Sheet: Summary**

| Meridian Road Greens: LED lighting, the numbers on one page |   |   |   |   |   |
|---|---|---|---|---|---|
| Year runs July 1 to June 30. "Now" is July 2025 to June 2026 from the co-op meter. "New" is the same weather and the same other loads with the new lights. |   |   |   |   |   |
|   | Now | New | Change | % | Note |
| Lighting electricity, kWh | 323590 | 206314 | -117276 | -0.3624 | 64/64/32/64 fixtures, more light than now |
| Whole-site electricity, kWh | 507806 | 390530 | -117276 | -0.2309 | Now ties to the co-op summary |
| Electric bill | 60599.9 | 47978.1 | -12621.9 | -0.2083 | Energy, PCA, demand and base |
| Highest monthly peak, kW | 150.2 | 110 | -40.2 | -0.2676 | Held by the controller |
| Propane, gal | 28900 | 32135 | 3235 | 0.1119 | Modelled. Less lamp heat, more heater |
| Propane cost | 54621 | 60735.2 | 6114.15 | 0.1119 | At \$1.89 |
| Electric plus propane | 115221 | 108713 | -6507.72 | -0.0565 | Before any maintenance or lamp savings |
| Lighting by bay, new, kWh a year |   |   |   |   |   |
|   | Bay 1 | Bay 2 | Bay 3 | Bay 4 | All |
| Fixtures (PL-TL640-F) | 64 | 64 | 32 | 64 | 224 |
| kWh a year | 85688.4 | 55349.2 | 7918.54 | 57358.3 | 206314 |
| Lamp hours a year | 2363.75 | 1864 | 528.75 | 2063.75 |   |
| Weeks more than 0.5 mol under target | 6 | 4 | 3 | 23 | Bay 3 short in its first weeks after 1/5 |
| Lowest week, mol/m2/day | 14.6344 | 13.2717 | n/a | 8.9879 | Week of 11/9 in Bays 1 and 4, 11/23 in Bay 2 |
| Does it fit? |   |   |   |   |   |
| Check | Result |   |   |   | Where |
| Main, 110 kW site limit, highest leg against 320 A | OK |   |   |   | Panels and service, part 2 |
| Lighting panel feeders | OK |   |   |   | Panels and service, part 1 |
| Main if the controller limit fails | OVER |   |   |   | Why there is a backup relay |
| Truss load, heaviest, lb of 250 | 173 |   |   |   | Layout |
| Branch voltage drop, worst | 0.0296 |   |   |   | Circuit list |
| First season: the lights cannot be running before mid-September, so the small July and August use above starts in year two. |   |   |   |   |   |
| Sheets |   |   |   |   |   |
| Controller | What to type into the GC-8 |   |   |   |   |
| Layout | Plan, positions, truss loads |   |   |   |   |
| Fixture list | All 224, with zone and circuit |   |   |   |   |
| Circuit list | 56 circuits to wire from |   |   |   |   |
| Panels and service | Load calculations and notes for Samir |   |   |   |   |
| Take-off | Electrical quantities |   |   |   |   |
| Month by bay | Electricity, light and hours by month and bay |   |   |   |   |
| Bills | Electric and propane by month |   |   |   |   |
| Weekly light | Every week against Mei's targets |   |   |   |   |
| Fixture choice | The three fixtures side by side |   |   |   |   |
| What-ifs | Curtain, higher limit, more or less sun |   |   |   |   |
| Inputs | Numbers used, where they came from, assumptions |   |   |   |   |
| Daily | Day-by-day results behind the totals |   |   |   |   |

**Sheet: Controller**

| Controller program, bay by bay |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| GC-8, 8 zones. Clock times are wall-clock time. SR = sunrise, SS = sunset (Rockford). Type this in as shown. |   |   |   |   |   |   |   |   |   |
| 1. Windows and output, by period |   |   |   |   |   |   |   |   |   |
| Period (2026-27 dates) | Bay 1 window | Bay 1 output | Bay 2 window | Bay 2 output | Bay 3 window | Bay 3 output | Bay 4 window | Bay 4 output | Roof |
| May 31 to Sep 6 | SS - 8 h to SR + 18 h (midnight at latest) | 0.8 | SS - 8 h to SR + 16 h | 0.6 | off |   | SS - 8 h to SR + 18 h (midnight at latest) | 0.9 | whitewash on |
| Sep 7 to Sep 24 | SS - 8 h to SR + 18 h (midnight at latest) | 0.8 | SS - 8 h to SR + 16 h | 0.6 | off |   | SS - 8 h to SR + 18 h (midnight at latest) | 0.9 | clear |
| Sep 25 to Oct 18  DARK NIGHTS | SR to SS only | 0.8 | SR to SS only | 0.6 | SR to SS only | 0.6 | SR to SS only | 0.9 | clear |
| Oct 19 to Nov 20  DARK NIGHTS | SR to SS only | 1 | SR to SS only | 0.9 | SR to SS only | 0.9 | SR to SS only | 1 | clear |
| Nov 21 to Jan 31 | 4:00 am to 10:00 pm | 0.95 | 5:00 am to 9:00 pm | 0.8 | 11/21-12/8 SR to SS; 12/9-1/4 off; from 1/5 5:00 am to 9:00 pm | 1 | 4:00 am to 10:00 pm | 1 | clear |
| Feb 1 to Feb 28 | 4:00 am to 10:00 pm | 0.8 | 5:00 am to 9:00 pm | 0.6 | 5:00 am to 9:00 pm | 0.6 | 4:00 am to 10:00 pm | 1 | clear |
| Mar 1 to May 30 | SS - 8 h to SR + 18 h (midnight at latest) | 0.8 | SS - 8 h to SR + 16 h | 0.6 | SS - 8 h to SR + 16 h, off after 5/10 | 0.6 | SS - 8 h to SR + 18 h (midnight at latest) | 0.9 | clear |
| Output is percent of full light on both zones of the bay. Windows are when the lamps MAY run, not when they will: the 7-day sum in part 2 decides. First light to last light stays within 18 h (lettuce) and 16 h (basil, plugs). |   |   |   |   |   |   |   |   |   |
| 2. Seven-day light sum |   |   |   |   |   |   |   |   |   |
|   | Bay 1 | Bay 2 | Bay 3 | Bay 4 |   |   |   |   |   |
| Zones | 1 + 2 | 3 + 4 | 5 + 6 | 7 + 8 |   |   |   |   |   |
| Target, mol/m2/day, 7-day running average | 17 | 15 | see below | 17 |   |   |   |   |   |
| Sun at crop, umol per W/m2, roof clear | 1.1839 | 1.1839 | 1.1946 | 1.1839 |   |   |   |   |   |
| Sun at crop, umol per W/m2, whitewash on | 0.9367 | 0.9367 | 0.9452 | 0.9367 |   |   |   |   |   |
| Lamp credit at 100%, own bay, umol/m2/s | 173 | 173 | 97 | 173 |   |   |   |   |   |
| Added per 100% of Bay 1 running |   | 13.2 | 0.2 | 0 |   |   |   |   |   |
| Added per 100% of Bay 2 running | 13.2 |   | 13.2 | 0.2 |   |   |   |   |   |
| Added per 100% of Bay 3 running | 0.1 | 3.8 |   | 3.8 |   |   |   |   |   |
| Added per 100% of Bay 4 running | 0 | 0.2 | 13.2 |   |   |   |   |   |   |
| Rule: every few minutes, add sun and lamp light over the last 6 days plus today so far. If that is under 7 x target, lamps run at the output above; if not, they stay off. Bay 3 targets: 10 from 8/10, 7 from 11/21, none from 12/9, 12 from 1/5, none from 5/11. While Bay 3 has been in crop fewer than … |   |   |   |   |   |   |   |   |   |
| Change between the clear and whitewash factors on the day Mei puts it on or washes it off, not by the calendar. Check the 0-5 V solar input against Mei's hourly export before going live, and reset the lamp credits from a handheld reading after dark at start-up. |   |   |   |   |   |   |   |   |   |
| 3. Site kW limit (co-op meter pulse, 15-minute average) |   |   |   |   |   |   |   |   |   |
|   | Jul | Aug | Sep | Oct | Nov | Dec | Jan | Feb | Mar |
| Limit, kW | 75 | 75 | 90 | 105 | 110 | 110 | 110 | 110 | 100 |
|   | Apr | May | Jun |   |   |   |   |   |   |
| Limit, kW | 85 | 60 | 75 |   |   |   |   |   |   |
| When the site reaches the limit, dim in this order: Bay 4, then Bay 3, then Bay 2, then Bay 1. Below 20% output, switch the bay off. Never set above 110 until Samir has proved the main (Panels and service, part 4). Lower limits outside winter only trim the demand charge; Mei can raise them to 110 … |   |   |   |   |   |   |   |   |   |
| 4. Poinsettia lockout |   |   |   |   |   |   |   |   |   |
| September 25 through sunrise November 21: contactors for ALL FOUR panels open from sunset to sunrise. Not just dimmed. Bay 2 or Bay 4 running at night would put up to about 70 umol on the near poinsettias, and even Bay 1 would put up to 0.65 on them, twice Mei's 0.3. Yard light, headhouse door … |   |   |   |   |   |   |   |   |   |

**Sheet: Layout**

| Fixture layout: 224 x Pellaris PL-TL640-F |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Same positions on every truss in a bay. Lens at 13 ft 0 in, 10 ft above the crop. |   |   |   |   |   |   |   |   |
| Bay | Fixtures per truss | Trusses | Total fixtures | Distance from the west gutter line of that bay | Zone, west rows | Zone, east rows | Lamp light at 100%, new, own bay | Dimmest / average spot |
| Bay 1 | 4 | 16 | 64 | 4 ft 0 in, 13 ft 0 in, 22 ft 0 in, 31 ft 0 in | 1 | 2 | 182 | 0.74 |
| Bay 2 | 4 | 16 | 64 | 4 ft 0 in, 13 ft 0 in, 22 ft 0 in, 31 ft 0 in | 3 | 4 | 182 | 0.74 |
| Bay 3 | 2 | 16 | 32 | 10 ft 0 in, 25 ft 0 in | 5 | 6 | 102 | 0.74 |
| Bay 4 | 4 | 16 | 64 | 4 ft 0 in, 13 ft 0 in, 22 ft 0 in, 31 ft 0 in | 7 | 8 | 182 | 0.74 |
| All |   |   | 224 |   |   |   |   |   |
| Bay 1 is the west bay, so "west gutter line" for Bay 1 is the west outside wall. T1 is the truss at the headhouse (south) end, 6 ft off the gable; T16 is at the north end. |   |   |   |   |   |   |   |   |
| Lamp light is umol/m2/s averaged over the three ponds, from the photon file. Neighbors add up to 14 per side when they run flat out. Dimmest/average is for lamps alone; Bay 3 is figured with Bays 2 and 4 at 80%, which is how it runs. Sun evens it out further. |   |   |   |   |   |   |   |   |
| Hanging: strut across the bottom chord, two-point yoke, housing level. Bay 4 gutter drips near truss 11: keep boxes and splices at least 3 ft clear of the gutter line there. The notes do not say which end 11 was counted from, so treat T6 and T11 the same until it is checked. |   |   |   |   |   |   |   |   |
| Load on each truss |   |   |   |   |   |   |   |   |
| Bay | Fixtures, lb | Strut, lb | Conduit, boxes, wire, lb |   | Total, lb | Allowed, lb | Margin, lb |   |
| Bay 1, 2, 4 | 92 | 61 | 20 | strut 12 ga at 1.9 lb/ft, 32 ft / 18 ft | 173 | 250 | 77 |   |
| Bay 3 | 46 | 34 | 20 | strut 12 ga at 1.9 lb/ft, 32 ft / 18 ft | 100 | 250 | 150 |   |

**Sheet: Fixture list**

| Every fixture, with its zone and circuit |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tag = bay, truss, position from the west. |   |   |   |   |   |   |   |   |
| Tag | Bay | Truss | From south gable, ft | From west gutter line of bay, ft | Zone | Panel | Circuit | Row |
| B1-T01-1 | 1 | 1 | 6 | 4 | 1 | LP-1 | LP-1-1 | 1 |
| B1-T01-2 | 1 | 1 | 6 | 13 | 1 | LP-1 | LP-1-1 | 2 |
| B1-T01-3 | 1 | 1 | 6 | 22 | 2 | LP-1 | LP-1-1 | 3 |
| B1-T01-4 | 1 | 1 | 6 | 31 | 2 | LP-1 | LP-1-1 | 4 |
| B1-T02-1 | 1 | 2 | 18 | 4 | 1 | LP-1 | LP-1-2 | 1 |
| B1-T02-2 | 1 | 2 | 18 | 13 | 1 | LP-1 | LP-1-2 | 2 |
| B1-T02-3 | 1 | 2 | 18 | 22 | 2 | LP-1 | LP-1-2 | 3 |
| B1-T02-4 | 1 | 2 | 18 | 31 | 2 | LP-1 | LP-1-2 | 4 |
| B1-T03-1 | 1 | 3 | 30 | 4 | 1 | LP-1 | LP-1-3 | 1 |
| B1-T03-2 | 1 | 3 | 30 | 13 | 1 | LP-1 | LP-1-3 | 2 |
| B1-T03-3 | 1 | 3 | 30 | 22 | 2 | LP-1 | LP-1-3 | 3 |
| B1-T03-4 | 1 | 3 | 30 | 31 | 2 | LP-1 | LP-1-3 | 4 |
| B1-T04-1 | 1 | 4 | 42 | 4 | 1 | LP-1 | LP-1-4 | 1 |
| B1-T04-2 | 1 | 4 | 42 | 13 | 1 | LP-1 | LP-1-4 | 2 |
| B1-T04-3 | 1 | 4 | 42 | 22 | 2 | LP-1 | LP-1-4 | 3 |
| B1-T04-4 | 1 | 4 | 42 | 31 | 2 | LP-1 | LP-1-4 | 4 |
| B1-T05-1 | 1 | 5 | 54 | 4 | 1 | LP-1 | LP-1-5 | 1 |
| B1-T05-2 | 1 | 5 | 54 | 13 | 1 | LP-1 | LP-1-5 | 2 |
| B1-T05-3 | 1 | 5 | 54 | 22 | 2 | LP-1 | LP-1-5 | 3 |
| B1-T05-4 | 1 | 5 | 54 | 31 | 2 | LP-1 | LP-1-5 | 4 |
| B1-T06-1 | 1 | 6 | 66 | 4 | 1 | LP-1 | LP-1-6 | 1 |
| B1-T06-2 | 1 | 6 | 66 | 13 | 1 | LP-1 | LP-1-6 | 2 |
| B1-T06-3 | 1 | 6 | 66 | 22 | 2 | LP-1 | LP-1-6 | 3 |
| B1-T06-4 | 1 | 6 | 66 | 31 | 2 | LP-1 | LP-1-6 | 4 |
| B1-T07-1 | 1 | 7 | 78 | 4 | 1 | LP-1 | LP-1-7 | 1 |
| B1-T07-2 | 1 | 7 | 78 | 13 | 1 | LP-1 | LP-1-7 | 2 |
| B1-T07-3 | 1 | 7 | 78 | 22 | 2 | LP-1 | LP-1-7 | 3 |
| B1-T07-4 | 1 | 7 | 78 | 31 | 2 | LP-1 | LP-1-7 | 4 |
| B1-T08-1 | 1 | 8 | 90 | 4 | 1 | LP-1 | LP-1-8 | 1 |
| B1-T08-2 | 1 | 8 | 90 | 13 | 1 | LP-1 | LP-1-8 | 2 |
| B1-T08-3 | 1 | 8 | 90 | 22 | 2 | LP-1 | LP-1-8 | 3 |
| B1-T08-4 | 1 | 8 | 90 | 31 | 2 | LP-1 | LP-1-8 | 4 |
| B1-T09-1 | 1 | 9 | 102 | 4 | 1 | LP-1 | LP-1-9 | 1 |
| B1-T09-2 | 1 | 9 | 102 | 13 | 1 | LP-1 | LP-1-9 | 2 |
| B1-T09-3 | 1 | 9 | 102 | 22 | 2 | LP-1 | LP-1-9 | 3 |
| B1-T09-4 | 1 | 9 | 102 | 31 | 2 | LP-1 | LP-1-9 | 4 |
| B1-T10-1 | 1 | 10 | 114 | 4 | 1 | LP-1 | LP-1-10 | 1 |
| B1-T10-2 | 1 | 10 | 114 | 13 | 1 | LP-1 | LP-1-10 | 2 |
| B1-T10-3 | 1 | 10 | 114 | 22 | 2 | LP-1 | LP-1-10 | 3 |
| B1-T10-4 | 1 | 10 | 114 | 31 | 2 | LP-1 | LP-1-10 | 4 |
| B1-T11-1 | 1 | 11 | 126 | 4 | 1 | LP-1 | LP-1-11 | 1 |
| B1-T11-2 | 1 | 11 | 126 | 13 | 1 | LP-1 | LP-1-11 | 2 |
| B1-T11-3 | 1 | 11 | 126 | 22 | 2 | LP-1 | LP-1-11 | 3 |
| B1-T11-4 | 1 | 11 | 126 | 31 | 2 | LP-1 | LP-1-11 | 4 |
| B1-T12-1 | 1 | 12 | 138 | 4 | 1 | LP-1 | LP-1-12 | 1 |
| B1-T12-2 | 1 | 12 | 138 | 13 | 1 | LP-1 | LP-1-12 | 2 |
| B1-T12-3 | 1 | 12 | 138 | 22 | 2 | LP-1 | LP-1-12 | 3 |
| B1-T12-4 | 1 | 12 | 138 | 31 | 2 | LP-1 | LP-1-12 | 4 |
| B1-T13-1 | 1 | 13 | 150 | 4 | 1 | LP-1 | LP-1-13 | 1 |
| B1-T13-2 | 1 | 13 | 150 | 13 | 1 | LP-1 | LP-1-13 | 2 |
| B1-T13-3 | 1 | 13 | 150 | 22 | 2 | LP-1 | LP-1-13 | 3 |
| B1-T13-4 | 1 | 13 | 150 | 31 | 2 | LP-1 | LP-1-13 | 4 |
| B1-T14-1 | 1 | 14 | 162 | 4 | 1 | LP-1 | LP-1-14 | 1 |
| B1-T14-2 | 1 | 14 | 162 | 13 | 1 | LP-1 | LP-1-14 | 2 |
| B1-T14-3 | 1 | 14 | 162 | 22 | 2 | LP-1 | LP-1-14 | 3 |
| B1-T14-4 | 1 | 14 | 162 | 31 | 2 | LP-1 | LP-1-14 | 4 |
| B1-T15-1 | 1 | 15 | 174 | 4 | 1 | LP-1 | LP-1-15 | 1 |

… (167 more rows in the original file)

**Sheet: Circuit list**

| Circuit list to wire and price from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 56 circuits, 240 V line-to-line, 4 fixtures each. Blue cells are inputs. Conductor size column is picked so that branch voltage drop stays at or under 3% with every fixture at full output. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Panel | Circuit | Breaker spaces | Phases | Bay | Trusses | Fixtures (tags) | Qty | Dim zones | Load, A | Load x 1.25, A | Home run, ft | Along trusses, ft | Wire, AWG | Voltage drop, V | Voltage drop, % |
| LP-1 | 1 | 1,3 | A-B | Bay 1 | T1 | B1-T01-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 16 | 27 | 12 | 1.298 | 0.0054 |
| LP-1 | 2 | 2,4 | A-B | Bay 1 | T2 | B1-T02-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 28 | 27 | 12 | 1.826 | 0.0076 |
| LP-1 | 3 | 5,7 | C-A | Bay 1 | T3 | B1-T03-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 40 | 27 | 12 | 2.354 | 0.0098 |
| LP-1 | 4 | 6,8 | C-A | Bay 1 | T4 | B1-T04-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 52 | 27 | 12 | 2.882 | 0.012 |
| LP-1 | 5 | 9,11 | B-C | Bay 1 | T5 | B1-T05-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 64 | 27 | 12 | 3.41 | 0.0142 |
| LP-1 | 6 | 10,12 | B-C | Bay 1 | T6 | B1-T06-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 76 | 27 | 12 | 3.938 | 0.0164 |
| LP-1 | 7 | 13,15 | A-B | Bay 1 | T7 | B1-T07-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 88 | 27 | 12 | 4.466 | 0.0186 |
| LP-1 | 8 | 14,16 | A-B | Bay 1 | T8 | B1-T08-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 100 | 27 | 12 | 4.994 | 0.0208 |
| LP-1 | 9 | 17,19 | C-A | Bay 1 | T9 | B1-T09-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 112 | 27 | 12 | 5.522 | 0.023 |
| LP-1 | 10 | 18,20 | C-A | Bay 1 | T10 | B1-T10-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 124 | 27 | 12 | 6.05 | 0.0252 |
| LP-1 | 11 | 21,23 | B-C | Bay 1 | T11 | B1-T11-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 136 | 27 | 12 | 6.578 | 0.0274 |
| LP-1 | 12 | 22,24 | B-C | Bay 1 | T12 | B1-T12-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 148 | 27 | 12 | 7.106 | 0.0296 |
| LP-1 | 13 | 25,27 | A-B | Bay 1 | T13 | B1-T13-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 160 | 27 | 10 | 4.5804 | 0.0191 |
| LP-1 | 14 | 26,28 | A-B | Bay 1 | T14 | B1-T14-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 172 | 27 | 10 | 4.8972 | 0.0204 |
| LP-1 | 15 | 33,35 | B-C | Bay 1 | T15 | B1-T15-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 184 | 27 | 10 | 5.214 | 0.0217 |
| LP-1 | 16 | 34,36 | B-C | Bay 1 | T16 | B1-T16-1 to -4 | 4 | 1 + 2 | 11 | 13.75 | 196 | 27 | 10 | 5.5308 | 0.023 |
| LP-2 | 1 | 1,3 | A-B | Bay 2 | T1 | B2-T01-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 16 | 27 | 12 | 0.902 | 0.0038 |
| LP-2 | 2 | 2,4 | A-B | Bay 2 | T2 | B2-T02-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 28 | 27 | 12 | 1.43 | 0.006 |
| LP-2 | 3 | 5,7 | C-A | Bay 2 | T3 | B2-T03-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 40 | 27 | 12 | 1.958 | 0.0082 |
| LP-2 | 4 | 6,8 | C-A | Bay 2 | T4 | B2-T04-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 52 | 27 | 12 | 2.486 | 0.0104 |
| LP-2 | 5 | 9,11 | B-C | Bay 2 | T5 | B2-T05-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 64 | 27 | 12 | 3.014 | 0.0126 |
| LP-2 | 6 | 10,12 | B-C | Bay 2 | T6 | B2-T06-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 76 | 27 | 12 | 3.542 | 0.0148 |
| LP-2 | 7 | 13,15 | A-B | Bay 2 | T7 | B2-T07-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 88 | 27 | 12 | 4.07 | 0.017 |
| LP-2 | 8 | 14,16 | A-B | Bay 2 | T8 | B2-T08-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 100 | 27 | 12 | 4.598 | 0.0192 |
| LP-2 | 9 | 17,19 | C-A | Bay 2 | T9 | B2-T09-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 112 | 27 | 12 | 5.126 | 0.0214 |
| LP-2 | 10 | 18,20 | C-A | Bay 2 | T10 | B2-T10-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 124 | 27 | 12 | 5.654 | 0.0236 |
| LP-2 | 11 | 21,23 | B-C | Bay 2 | T11 | B2-T11-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 136 | 27 | 12 | 6.182 | 0.0258 |
| LP-2 | 12 | 22,24 | B-C | Bay 2 | T12 | B2-T12-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 148 | 27 | 12 | 6.71 | 0.028 |
| LP-2 | 13 | 25,27 | A-B | Bay 2 | T13 | B2-T13-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 160 | 27 | 10 | 4.3428 | 0.0181 |
| LP-2 | 14 | 26,28 | A-B | Bay 2 | T14 | B2-T14-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 172 | 27 | 10 | 4.6596 | 0.0194 |
| LP-2 | 15 | 33,35 | B-C | Bay 2 | T15 | B2-T15-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 184 | 27 | 10 | 4.9764 | 0.0207 |
| LP-2 | 16 | 34,36 | B-C | Bay 2 | T16 | B2-T16-1 to -4 | 4 | 3 + 4 | 11 | 13.75 | 196 | 27 | 10 | 5.2932 | 0.0221 |
| LP-3 | 1 | 1,3 | A-B | Bay 3 | T1 and T2 | B3-T01-1 to B3-T02-2 | 4 | 5 + 6 | 11 | 13.75 | 20 | 42 | 12 | 1.804 | 0.0075 |
| LP-3 | 2 | 2,4 | A-B | Bay 3 | T3 and T4 | B3-T03-1 to B3-T04-2 | 4 | 5 + 6 | 11 | 13.75 | 44 | 42 | 12 | 2.86 | 0.0119 |
| LP-3 | 3 | 5,7 | C-A | Bay 3 | T5 and T6 | B3-T05-1 to B3-T06-2 | 4 | 5 + 6 | 11 | 13.75 | 68 | 42 | 12 | 3.916 | 0.0163 |
| LP-3 | 4 | 6,8 | C-A | Bay 3 | T7 and T8 | B3-T07-1 to B3-T08-2 | 4 | 5 + 6 | 11 | 13.75 | 92 | 42 | 12 | 4.972 | 0.0207 |
| LP-3 | 5 | 9,11 | B-C | Bay 3 | T9 and T10 | B3-T09-1 to B3-T10-2 | 4 | 5 + 6 | 11 | 13.75 | 116 | 42 | 12 | 6.028 | 0.0251 |
| LP-3 | 6 | 10,12 | B-C | Bay 3 | T11 and T12 | B3-T11-1 to B3-T12-2 | 4 | 5 + 6 | 11 | 13.75 | 140 | 42 | 12 | 7.084 | 0.0295 |
| LP-3 | 7 | 13,15 | A-B | Bay 3 | T13 and T14 | B3-T13-1 to B3-T14-2 | 4 | 5 + 6 | 11 | 13.75 | 164 | 42 | 10 | 4.884 | 0.0204 |
| LP-3 | 8 | 21,23 | B-C | Bay 3 | T15 and T16 | B3-T15-1 to B3-T16-2 | 4 | 5 + 6 | 11 | 13.75 | 188 | 42 | 10 | 5.5176 | 0.023 |
| LP-4 | 1 | 1,3 | A-B | Bay 4 | T1 | B4-T01-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 16 | 27 | 12 | 1.298 | 0.0054 |
| LP-4 | 2 | 2,4 | A-B | Bay 4 | T2 | B4-T02-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 28 | 27 | 12 | 1.826 | 0.0076 |
| LP-4 | 3 | 5,7 | C-A | Bay 4 | T3 | B4-T03-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 40 | 27 | 12 | 2.354 | 0.0098 |
| LP-4 | 4 | 6,8 | C-A | Bay 4 | T4 | B4-T04-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 52 | 27 | 12 | 2.882 | 0.012 |
| LP-4 | 5 | 9,11 | B-C | Bay 4 | T5 | B4-T05-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 64 | 27 | 12 | 3.41 | 0.0142 |
| LP-4 | 6 | 10,12 | B-C | Bay 4 | T6 | B4-T06-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 76 | 27 | 12 | 3.938 | 0.0164 |
| LP-4 | 7 | 13,15 | A-B | Bay 4 | T7 | B4-T07-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 88 | 27 | 12 | 4.466 | 0.0186 |
| LP-4 | 8 | 14,16 | A-B | Bay 4 | T8 | B4-T08-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 100 | 27 | 12 | 4.994 | 0.0208 |
| LP-4 | 9 | 17,19 | C-A | Bay 4 | T9 | B4-T09-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 112 | 27 | 12 | 5.522 | 0.023 |
| LP-4 | 10 | 18,20 | C-A | Bay 4 | T10 | B4-T10-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 124 | 27 | 12 | 6.05 | 0.0252 |
| LP-4 | 11 | 21,23 | B-C | Bay 4 | T11 | B4-T11-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 136 | 27 | 12 | 6.578 | 0.0274 |
| LP-4 | 12 | 22,24 | B-C | Bay 4 | T12 | B4-T12-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 148 | 27 | 12 | 7.106 | 0.0296 |
| LP-4 | 13 | 25,27 | A-B | Bay 4 | T13 | B4-T13-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 160 | 27 | 10 | 4.5804 | 0.0191 |
| LP-4 | 14 | 26,28 | A-B | Bay 4 | T14 | B4-T14-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 172 | 27 | 10 | 4.8972 | 0.0204 |
| LP-4 | 15 | 33,35 | B-C | Bay 4 | T15 | B4-T15-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 184 | 27 | 10 | 5.214 | 0.0217 |
| LP-4 | 16 | 34,36 | B-C | Bay 4 | T16 | B4-T16-1 to -4 | 4 | 7 + 8 | 11 | 13.75 | 196 | 27 | 10 | 5.5308 | 0.023 |
| Total |   |   |   |   |   |   | 224 |   |   |   | 5920 | 1632 |   | 7.106 | 0.0296 |

… (6 more rows and more columns in the original file)

**Sheet: Panels and service**

| Panels, feeders and the 400 A service |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| B is the high leg (about 208 V to ground). All lighting is 240 V line-to-line; nothing connects to neutral. |   |   |   |   |   |   |   |
| 1. Lighting panels, every fixture at full output |   |   |   |   |   |   |   |
|   | LP-1 | LP-2 | LP-3 (new) | LP-4 | Total |   | Note |
| Circuits on A-B | 6 | 6 | 3 | 6 | 21 |   |   |
| Circuits on B-C | 6 | 6 | 3 | 6 | 21 |   |   |
| Circuits on C-A | 4 | 4 | 2 | 4 | 14 |   | Fewest here on purpose: the 120 V loads already sit on A and C |
| Fixtures | 64 | 64 | 32 | 64 | 224 |   |   |
| Amps per circuit | 11 | 11 | 11 | 11 |   |   |   |
| Line current A | 95.8958 | 95.8958 | 47.9479 | 95.8958 |   |   | Line current from two line-to-line loads 120 degrees apart |
| Line current B | 114.315 | 114.315 | 57.1577 | 114.315 |   |   |   |
| Line current C | 95.8958 | 95.8958 | 47.9479 | 95.8958 |   |   |   |
| Heaviest leg x 1.25 (continuous) | 142.894 | 142.894 | 71.4471 | 142.894 |   |   |   |
| Feeder breaker, 3-pole, A | 150 | 150 | 80 | 150 |   |   | LP-1, 2, 4 existing. LP-3 new, in one of the two open MDP spaces, 240 V rated |
| Feeder fits? | OK | OK | OK | OK |   |   |   |
| Feeder conductors | 1/0 Cu, exist. | 1/0 Cu, exist. | #4 Cu + #8 gnd | 1/0 Cu, exist. |   |   | #4 THWN: 85 A at 75 C. 1-1/4 in PVC, about 60 ft, confirm route |
| Panel | 42 sp, 225 A | 42 sp, 225 A | 30 sp, 125 A | 42 sp, 225 A |   |   | LP-3: 240 V, 3-phase, 3-wire plus ground, main lug, bolt-on, rated for 240 V delta |
| Breaker poles used | 32 | 32 | 16 | 32 |   |   |   |
| Feeder voltage drop, 110 ft, V | 2.6136 | 2.6136 | 1.8414 | 2.6136 |   |   | Longest feeder in the notes. With the worst branch the total stays under 5% |
| 2. The service: what the main sees. Clamp basis, Samir 1/14/2026 about 7 pm |   |   |   |   |   |   |   |
| Main is 400 A, 80% rated: 320 A is the most it should carry for 3 hours or more. The sodium lights run 16 hours. The readings below split into sodium lights (balanced across the legs), 120 V load on A and C, and three-phase load; the new lights are then put in their place. All currents added as if … |   |   |   |   |   |   |   |
|   | Leg A | Leg B | Leg C | Limit | Fits? | Site kW | Note |
| Measured last winter, sodium lights on | 338 | 296 | 344 | 320 | OVER | 110.1 | Already over the continuous rating. kW is the co-op meter, 7:00 to 7:15 pm |
| Sodium lights, amps per phase pair | 135.119 |   |   |   |   |   | 0.958 = sodium power factor from the co-op kVAR steps |
| Three-phase other load, A per leg | 61.9662 |   |   |   |   |   | From leg B |
| 120 V load carried A to C, A | 50.6327 |   |   |   |   |   | From the average of A and C |
| Other loads at that moment, kW | 16.9 |   |   |   |   |   | By co-op meter |
| New lights, site held to 110 kW | 320.067 | 319.067 | 320.067 | 320 | OK | 110 | This is where the 110 kW limit comes from. All three legs come out level at 320 A |
| New lights, site held to 120 kW | 343.087 | 346.683 | 343.087 | 320 | OVER | 120 | Only after clamp readings at start-up show the room is there |
| New lights, all at full output, no limit | 435.948 | 457.864 | 435.948 | 320 | OVER | 160.26 | Why the kW limit and the backup relay are not optional |
| 110 kW on the co-op meter basis | 275.645 | 275.645 | 275.645 | 320 | OK | 110 | If the meter is right and the clamps read high, there is room to go to about 120 |
| A quarter hour with heaters or fans all cycling on can push the top leg to roughly 326 A on the clamp basis at 110 kW. The 320 A rating is about loads lasting 3 hours or more, so that is acceptable, but it is why 110 is the starting number and not 120. |   |   |   |   |   |   |   |
| 3. Co-op side |   |   |   |   |   |   |   |
|   | Now | New | Limit |   |   |   | Note |
| Highest 15-minute demand, kVA | 158.9 | 114.3 | 160 |   |   |   | New stays under today and under the 150 kVA bank |
| Connected load, kVA (lights + 65 kVA summer peak of everything else) | 166.931 | 211.286 | 160 |   |   |   | Over the 160 kVA call-first line if every fixture is counted at full output. Call Brian and give him the 110 kW limit in writing before anything is connected |
| 4. Notes for Samir |   |   |   |   |   |   |   |
| BREAKERS. The 2-pole 20s in the lighting panels are stamped 120/240 V. That is a slash rating, good only where each leg is 120 V to ground (NEC 240.85). The B leg is about 208 V to ground, so they cannot be used on A-B or B-C. Any sodium circuit on those breakers and the B leg today has the same … |   |   |   |   |   |   |   |
| NEVER connect a fixture from a single leg to neutral. B to neutral is 208 V and would light the fixture. |   |   |   |   |   |   |   |
| LIMIT. The service works because the controller holds the site at 110 kW. Treat it as an energy management system with a 320 A setpoint (NEC 750.30, and 220.70 in the 2023 code) and clear that with the inspector before starting. Check which code year applies locally. |   |   |   |   |   |   |   |
| BACKUP. Add a current relay with CTs on the main: pick up at 340 A held for 5 minutes, drop the LP-4 contactor, then LP-2 if it is still over a minute later (340 so it does not nuisance-trip at the 320 A working point). A lost controller or a broken 0-10 V pair sends these drivers to full … |   |   |   |   |   |   |   |
| CONTACTORS. One 3-pole contactor ahead of each lighting panel, dropping out when the controller loses power. These also guarantee dark nights for the poinsettias. Use ones rated for LED/electronic driver inrush. |   |   |   |   |   |   |   |
| CONFIRM: feeder breakers are marked 240 V 3-pole; available fault current from Brian against the interrupting rating of new breakers and LP-3; GC-8 can drive 32 sinking 0-10 V inputs per zone and has outputs for four contactors. |   |   |   |   |   |   |   |
| START-UP. Clamp all three legs at the main with the site at 110 kW, morning and evening, for at least an hour. If the highest leg is under 320 A, the limit can go up in steps until it reads 320, but not past 120 kW. |   |   |   |   |   |   |   |

**Sheet: Take-off**

| Electrical take-off for pricing |   |   |   |
|---|---|---|---|
| Counts come from the circuit list. Fixtures and controller are priced by others. |   |   |   |
| Item | Quantity | Unit | Note |
| Pellaris PL-TL640-F fixture, 240 V | 224 | ea | Quoted by Priya. Shown for count |
| Two-point yoke or strut clamp set | 224 | ea |   |
| Strut 1-5/8 in, 12 ga, hot-dip galvanized or stainless | 1824 | ft | 48 trusses x 32 ft, 16 trusses x 18 ft |
| 2P 20 A bolt-on breaker, straight-rated 240 V | 44 | ea | All A-B and B-C circuits, plus all of LP-3 |
| 2P 20 A breaker, existing 120/240 V, stays | 12 | ea | C-A circuits in LP-1, 2, 4 only. Replace if you would rather have one kind |
| #12 Cu THWN-2, circuit conductors, with 10% waste | 10243.2 | ft | Two per circuit |
| #10 Cu THWN-2, circuit conductors, with 10% waste | 6371.2 | ft | Two per circuit |
| Equipment ground, with 10% waste | 3465 | ft | One per raceway, about 14 raceways averaging 105 ft, plus 30 ft per circuit along the trusses. Size to the largest circuit in the raceway |
| Home-run raceways, 4 circuits each | 14 | ea | 3/4 in PVC for #12, 1 in for #10 |
| LP-3: 30-space 125 A main-lug panel, 240 V 3-phase | 1 | ea | Bay 3, headhouse end |
| 80 A 3-pole breaker for MDP, 240 V | 1 | ea | Uses one of two open spaces |
| LP-3 feeder: 3 #4 + 1 #8 Cu THWN in 1-1/4 in PVC | 60 | ft | Confirm route |
| Lighting contactor, 3-pole, 150 A or larger, enclosed | 3 | ea | LP-1, LP-2, LP-4 |
| Lighting contactor, 3-pole, 80 A or larger, enclosed | 1 | ea | LP-3 |
| Current relay with three CTs, time delay, two stages | 1 | ea | On the main, sheds LP-4 then LP-2 |
| 0-10 V control pair, 18 AWG Class 2 | 3376 | ft | One trunk per zone up the bay, plus taps. Approximate |
| Remove sodium fixtures | 90 | ea | 86 working, 4 dead. Lamps are hazardous waste (mercury) |
| Co-op meter pulse connection | 1 | ea | Brian provides |

**Sheet: Month by bay**

| By month and by bay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Electricity sums and light averages are pulled from the Daily sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lighting electricity, kWh. Left: new LED. Right: sodium lights last season (metered 93.2 kW split by working lamps). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | New Bay 1 | New Bay 2 | New Bay 3 | New Bay 4 | New total | Now Bay 1 | Now Bay 2 | Now Bay 3 | Now Bay 4 | Now total | New less now | Change % |   |   |   |
| Jul 2026 | 1260.9 | 190.93 | 14.26 | 560.29 | 2026.38 | 0 | 0 | 0 | 0 | 0 | 2026.38 |   |   |   |   |
| Aug 2026 | 2715.35 | 670.45 | 14.26 | 1597.34 | 4997.4 | 0 | 0 | 0 | 0 | 0 | 4997.4 |   |   |   |   |
| Sep 2026 | 3490.53 | 1460.72 | 26.06 | 2670.4 | 7647.71 | 7490.68 | 8322.98 | 0 | 8045.54 | 23859.2 | -16211.5 | -0.6795 |   |   |   |
| Oct 2026 | 8840.81 | 5443.94 | 80.21 | 6692.93 | 21057.9 | 14513.2 | 16125.8 | 0 | 15588.2 | 46227.2 | -25169.3 | -0.5445 |   |   |   |
| Nov 2026 | 14734.2 | 11379.1 | 1893.52 | 5346.99 | 33353.9 | 14045 | 15605.6 | 0 | 15085.4 | 44736 | -11382.1 | -0.2544 |   |   |   |
| Dec 2026 | 19973.2 | 14825.4 | 118.19 | 13143.3 | 48060.1 | 14513.2 | 16125.8 | 0 | 15588.2 | 46227.2 | 1832.91 | 0.0397 |   |   |   |
| Jan 2027 | 17471.7 | 12704.7 | 3938.57 | 10326.2 | 44441.1 | 14513.2 | 16125.8 | 0 | 15588.2 | 46227.2 | -1786.07 | -0.0386 |   |   |   |
| Feb 2027 | 9969.7 | 6170.39 | 1620.67 | 10600.8 | 28361.5 | 13108.7 | 14565.2 | 0 | 14079.7 | 41753.6 | -13392 | -0.3207 |   |   |   |
| Mar 2027 | 4245.91 | 1987.05 | 170.94 | 4108.47 | 10512.4 | 14513.2 | 16125.8 | 0 | 15588.2 | 46227.2 | -35714.8 | -0.7726 |   |   |   |
| Apr 2027 | 1600.22 | 262.62 | 13.8 | 1382.3 | 3258.94 | 8895.18 | 9883.53 | 0 | 9554.08 | 28332.8 | -25073.9 | -0.885 |   |   |   |
| May 2027 | 28.52 | 28.52 | 14.26 | 28.52 | 99.82 | 0 | 0 | 0 | 0 | 0 | 99.82 |   |   |   |   |
| Jun 2027 | 1357.32 | 225.41 | 13.8 | 900.77 | 2497.3 | 0 | 0 | 0 | 0 | 0 | 2497.3 |   |   |   |   |
| Year | 85688.4 | 55349.2 | 7918.54 | 57358.3 | 206314 | 101592 | 112880 | 0 | 109118 | 323590 | -117276 | -0.3624 |   |   |   |
| Light at the crop, monthly average, mol/m2/day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Sun B1 | Lamps B1 | Total B1 | Target B1 | Sun B2 | Lamps B2 | Total B2 | Target B2 | Sun B3 | Lamps B3 | Total B3 | Target B3 | Sun B4 | Lamps B4 | Total B4 |
| Jul 2026 | 20.6547 | 0.632 | 21.2867 | 17 | 20.6547 | 0.1314 | 20.7862 | 15 | 20.8409 | 0.0275 | 20.8684 | 0 | 20.6547 | 0.2676 | 20.9224 |
| Aug 2026 | 18.0571 | 1.3876 | 19.4447 | 17 | 18.0571 | 0.4341 | 18.4913 | 15 | 18.2199 | 0.0868 | 18.3067 | 7.0968 | 18.0571 | 0.7863 | 18.8434 |
| Sep 2026 | 17.2343 | 1.8679 | 19.1022 | 17 | 17.2343 | 0.9003 | 18.1347 | 15 | 17.3897 | 0.172 | 17.5618 | 10 | 17.2343 | 1.3737 | 18.6081 |
| Oct 2026 | 12.4392 | 4.605 | 17.0441 | 17 | 12.4392 | 3.0836 | 15.5227 | 15 | 12.5514 | 0.5068 | 13.0582 | 10 | 12.4392 | 3.3405 | 15.7796 |
| Nov 2026 | 7.8377 | 7.9291 | 15.7668 | 17 | 7.8377 | 6.4915 | 14.3292 | 15 | 7.9083 | 1.7681 | 9.6765 | 9 | 7.8377 | 2.8257 | 10.6634 |
| Dec 2026 | 6.2206 | 10.4212 | 16.6418 | 17 | 6.2206 | 8.2448 | 14.4654 | 15 | 6.2766 | 1.1471 | 7.4237 | 1.8065 | 6.2206 | 6.6487 | 12.8693 |
| Jan 2027 | 7.9246 | 9.1061 | 17.0307 | 17 | 7.9246 | 7.1608 | 15.0854 | 15 | 7.9961 | 3.0847 | 11.0807 | 10.4516 | 7.9246 | 5.2331 | 13.1578 |
| Feb 2027 | 11.6716 | 5.8371 | 17.5087 | 17 | 11.6716 | 3.9782 | 15.6498 | 15 | 11.7769 | 1.7497 | 13.5267 | 12 | 11.6716 | 5.8986 | 17.5703 |
| Mar 2027 | 15.8457 | 2.2103 | 18.056 | 17 | 15.8457 | 1.178 | 17.0238 | 15 | 15.9886 | 0.3268 | 16.3154 | 12 | 15.8457 | 2.059 | 17.9047 |
| Apr 2027 | 20.1076 | 0.8316 | 20.9391 | 17 | 20.1076 | 0.1887 | 20.2962 | 15 | 20.2889 | 0.0641 | 20.3529 | 12 | 20.1076 | 0.7013 | 20.8088 |
| May 2027 | 24.2934 | 0 | 24.2934 | 17 | 24.2934 | 0 | 24.2934 | 15 | 24.5124 | 0 | 24.5124 | 3.871 | 24.2934 | 0 | 24.2934 |
| Jun 2027 | 21.4306 | 0.7039 | 22.1345 | 17 | 21.4306 | 0.1577 | 21.5883 | 15 | 21.624 | 0.0434 | 21.6674 | 0 | 21.4306 | 0.4533 | 21.8839 |
| Bay 3 target is an average over the month including the empty days. Months hide short weeks: see Weekly light. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lamp hours and how hard they run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Hours B1 | Hours B2 | Hours B3 | Hours B4 | Avg output B1 | Avg output B2 | Avg output B3 | Avg output B4 |   |   |   |   |   |   |   |
| Jul 2026 | 41.75 | 7.5 | 0 | 17.25 | 0.7461 | 0.5533 |   | 0.7716 |   |   |   |   |   |   |   |
| Aug 2026 | 89 | 31 | 0 | 56 | 0.7621 | 0.5287 |   | 0.6986 |   |   |   |   |   |   |   |
| Sep 2026 | 109 | 70 | 1.5 | 89.75 | 0.8 | 0.5234 | 0.4133 | 0.7365 |   |   |   |   |   |   |   |
| Oct 2026 | 248.5 | 190.75 | 6.25 | 246 | 0.8807 | 0.716 | 0.5392 | 0.675 |   |   |   |   |   |   |   |
| Nov 2026 | 369.25 | 331 | 133.75 | 220.25 | 0.9761 | 0.8553 | 0.7056 | 0.6066 |   |   |   |   |   |   |   |
| Dec 2026 | 516.25 | 465.75 | 6.5 | 548.25 | 0.9499 | 0.8 | 0.7985 | 0.6025 |   |   |   |   |   |   |   |
| Jan 2027 | 451.5 | 399 | 229.75 | 342 | 0.9499 | 0.8 | 0.847 | 0.7477 |   |   |   |   |   |   |   |
| Feb 2027 | 313 | 262.75 | 137.5 | 334.25 | 0.8 | 0.6 | 0.6 | 0.7874 |   |   |   |   |   |   |   |
| Mar 2027 | 132.75 | 83.75 | 13.5 | 137.25 | 0.8 | 0.6 | 0.5956 | 0.7449 |   |   |   |   |   |   |   |
| Apr 2027 | 49.5 | 10.25 | 0 | 41.75 | 0.8 | 0.5883 |   | 0.8089 |   |   |   |   |   |   |   |
| May 2027 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Jun 2027 | 43.25 | 12.25 | 0 | 31 | 0.7753 | 0.4098 |   | 0.7045 |   |   |   |   |   |   |   |
| Year | 2363.75 | 1864 | 528.75 | 2063.75 | 0.8945 | 0.7444 | 0.7351 | 0.6906 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Bills**

| Electric and propane bills, now and new |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GS-3: \$95.00 base, \$0.0785 energy + \$0.0041 PCA, \$13.25 per kW of monthly peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Other loads, kWh | Lights now, kWh | Lights new, kWh | Site now, kWh | Site new, kWh | Peak now, kW | Peak new, kW | Electric now | Electric new | Change | Propane now, gal | Propane new, gal | Propane change, \$ | Net change, electric + propane |
| Jul 2026 | 20885.4 | 0 | 2026.38 | 20885.4 | 22911.8 | 59.9 | 75 | 2613.81 | 2981.26 | 367.454 | 0 | 0 | 0 | 367.454 |
| Aug 2026 | 18776.4 | 0 | 4997.4 | 18776.4 | 23773.8 | 56.7 | 75 | 2397.21 | 3052.47 | 655.26 | 0 | 0 | 0 | 655.26 |
| Sep 2026 | 16206.7 | 23859.2 | 7647.71 | 40065.9 | 23854.4 | 150.2 | 90 | 5394.59 | 3257.87 | -2136.72 | 0 | 0 | 0 | -2136.72 |
| Oct 2026 | 13334.8 | 46227.2 | 21057.9 | 59562 | 34392.7 | 142.2 | 105 | 6898.97 | 4327.09 | -2571.89 | 1390 | 1912 | 986.58 | -1585.31 |
| Nov 2026 | 11726.6 | 44736 | 33353.9 | 56462.6 | 45080.5 | 129 | 110 | 6468.06 | 5276.15 | -1191.91 | 2704 | 3167 | 875.07 | -316.843 |
| Dec 2026 | 13626.3 | 46227.2 | 48060.1 | 59853.5 | 61686.4 | 128 | 110 | 6734.9 | 6647.8 | -87.1016 | 6161 | 6072 | -168.21 | -255.312 |
| Jan 2027 | 14397.6 | 46227.2 | 44441.1 | 60624.8 | 58838.7 | 129.9 | 110 | 6823.78 | 6412.58 | -411.204 | 7791 | 7862 | 134.19 | -277.014 |
| Feb 2027 | 12001.5 | 41753.6 | 28361.5 | 53755.1 | 40363.1 | 133.4 | 110 | 6302.72 | 4886.49 | -1416.23 | 4780 | 5314 | 1009.26 | -406.973 |
| Mar 2027 | 13050 | 46227.2 | 10512.4 | 59277.2 | 23562.4 | 142.4 | 100 | 6878.1 | 3366.25 | -3511.84 | 4000 | 5148 | 2169.72 | -1342.12 |
| Apr 2027 | 13192.8 | 28332.8 | 3258.94 | 41525.6 | 16451.7 | 135.9 | 85 | 5325.69 | 2580.16 | -2745.53 | 2074 | 2660 | 1107.54 | -1637.99 |
| May 2027 | 17341.3 | 0 | 99.82 | 17341.3 | 17441.1 | 55.3 | 55.4 | 2260.12 | 2269.69 | 9.5701 | 0 | 0 | 0 | 9.5701 |
| Jun 2027 | 19675.8 | 0 | 2497.3 | 19675.8 | 22173.1 | 59 | 75 | 2501.97 | 2920.25 | 418.277 | 0 | 0 | 0 | 418.277 |
| Year | 184215 | 323590 | 206314 | 507806 | 390530 |   |   | 60599.9 | 47978.1 | -12621.9 | 28900 | 32135 | 6114.15 | -6507.72 |
| "Now" ties to the co-op account summary: 507,808 kWh and \$60,600.12 for the twelve months. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Peak kW new is the highest 15-minute average in the simulation; it is set by the monthly kW limit on the Controller sheet in every month except May. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monthly propane is modelled both ways, and "now" is set to total 28,900 gal. The new lights put less heat into the house in fall and spring, so the heaters make up part of it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power factor stays at 92% or better every month, above the co-op 90% line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weekly light**

| Light at the crop, week by week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mol/m2/day, weekly average, Monday to Sunday (same weeks as the Week plan). Orange = more than 0.5 under target. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Sun B1 | Lamps B1 | Total B1 | Target B1 | Sun B2 | Lamps B2 | Total B2 | Target B2 | Sun B3 | Lamps B3 | Total B3 | Target B3 | Sun B4 | Lamps B4 | Total B4 |
| 2026-06-29 | 24.902 | 0.1724 | 25.0744 | 17 | 24.902 | 0.0132 | 24.9152 | 15 | 25.1266 | 0.0038 | 25.1304 | 0 | 24.902 | 0.0476 | 24.9496 |
| 2026-07-06 | 20.1979 | 0 | 20.1979 | 17 | 20.1979 | 0 | 20.1979 | 15 | 20.3801 | 0 | 20.3801 | 0 | 20.1979 | 0 | 20.1979 |
| 2026-07-13 | 14.2894 | 1.0069 | 15.2963 | 17 | 14.2894 | 0.2349 | 14.5243 | 15 | 14.4179 | 0.0326 | 14.4504 | 0 | 14.2894 | 0.2521 | 14.5416 |
| 2026-07-20 | 23.4789 | 1.6687 | 25.1476 | 17 | 23.4789 | 0.3377 | 23.8166 | 15 | 23.6903 | 0.0866 | 23.7769 | 0 | 23.4789 | 0.8991 | 24.378 |
| 2026-07-27 | 21.7864 | 0 | 21.7864 | 17 | 21.7864 | 0 | 21.7864 | 15 | 21.983 | 0 | 21.983 | 0 | 21.7864 | 0 | 21.7864 |
| 2026-08-03 | 23.4753 | 0 | 23.4753 | 17 | 23.4753 | 0 | 23.4753 | 15 | 23.6871 | 0 | 23.6871 | 0 | 23.4753 | 0 | 23.4753 |
| 2026-08-10 | 17.7187 | 0.7019 | 18.4206 | 17 | 17.7187 | 0.0536 | 17.7723 | 15 | 17.8783 | 0.0241 | 17.9024 | 10 | 17.7187 | 0.3034 | 18.0221 |
| 2026-08-17 | 14.0727 | 2.5044 | 16.5771 | 17 | 14.0727 | 0.495 | 14.5677 | 15 | 14.1996 | 0.0813 | 14.2809 | 10 | 14.0727 | 0.7163 | 14.789 |
| 2026-08-24 | 15.3624 | 2.9389 | 18.3013 | 17 | 15.3624 | 1.374 | 16.7364 | 15 | 15.501 | 0.279 | 15.78 | 10 | 15.3624 | 2.4624 | 17.8249 |
| 2026-08-31 | 17.4936 | 0.3024 | 17.796 | 17 | 17.4936 | 0.0231 | 17.5167 | 15 | 17.6513 | 0.0121 | 17.6634 | 10 | 17.4936 | 0.1543 | 17.6479 |
| 2026-09-07 | 23.3734 | 0.8426 | 24.216 | 17 | 23.3734 | 0.1476 | 23.521 | 15 | 23.5844 | 0.067 | 23.6514 | 10 | 23.3734 | 0.7833 | 24.1567 |
| 2026-09-14 | 15.178 | 1.133 | 16.311 | 17 | 15.178 | 0.2467 | 15.4247 | 15 | 15.3146 | 0.0874 | 15.402 | 10 | 15.178 | 0.9679 | 16.1459 |
| 2026-09-21 | 14.1956 | 5.0556 | 19.2511 | 17 | 14.1956 | 3.216 | 17.4116 | 15 | 14.3236 | 0.4711 | 14.7947 | 10 | 14.1956 | 2.8587 | 17.0543 |
| 2026-09-28 | 13.8334 | 2.7689 | 16.6023 | 17 | 13.8334 | 1.2886 | 15.122 | 15 | 13.9583 | 0.2694 | 14.2277 | 10 | 13.8334 | 2.4114 | 16.2449 |
| 2026-10-05 | 12.7527 | 5.0143 | 17.767 | 17 | 12.7527 | 3.6024 | 16.3551 | 15 | 12.8677 | 0.7026 | 13.5703 | 10 | 12.7527 | 4.2509 | 17.0036 |
| 2026-10-12 | 13.1076 | 3.9056 | 17.0131 | 17 | 13.1076 | 2.2783 | 15.3859 | 15 | 13.2257 | 0.4136 | 13.6393 | 10 | 13.1076 | 3.3789 | 16.4864 |
| 2026-10-19 | 12.1753 | 4.5424 | 16.7177 | 17 | 12.1753 | 3.0373 | 15.2126 | 15 | 12.285 | 0.4776 | 12.7626 | 10 | 12.1753 | 3.4964 | 15.6717 |
| 2026-10-26 | 11.149 | 5.7647 | 16.9137 | 17 | 11.149 | 4.2831 | 15.4321 | 15 | 11.2497 | 0.5574 | 11.8071 | 10 | 11.149 | 2.827 | 13.976 |
| 2026-11-02 | 9.5236 | 6.4821 | 16.0057 | 17 | 9.5236 | 5.5903 | 15.1139 | 15 | 9.6096 | 1.0577 | 10.6673 | 10 | 9.5236 | 1.8189 | 11.3424 |
| 2026-11-09 | 8.2761 | 6.3583 | 14.6344 | 17 | 8.2761 | 5.7239 | 14 | 15 | 8.3506 | 1.7 | 10.0506 | 10 | 8.2761 | 0.7117 | 8.9879 |
| 2026-11-16 | 8.9609 | 7.6711 | 16.632 | 17 | 8.9609 | 6.1976 | 15.1584 | 15 | 9.0416 | 2.2147 | 11.2563 | 9.1429 | 8.9609 | 2.2759 | 11.2367 |
| 2026-11-23 | 4.8359 | 10.9317 | 15.7676 | 17 | 4.8359 | 8.4359 | 13.2717 | 15 | 4.8794 | 2.1509 | 7.0303 | 7 | 4.8359 | 5.9964 | 10.8323 |
| 2026-11-30 | 6.8067 | 10.2019 | 17.0086 | 17 | 6.8067 | 8.2119 | 15.0186 | 15 | 6.8683 | 1.4847 | 8.353 | 7 | 6.8067 | 6.8409 | 13.6476 |
| 2026-12-07 | 7.6943 | 9.3156 | 17.0099 | 17 | 7.6943 | 7.3199 | 15.0141 | 15 | 7.7636 | 1.1674 | 8.931 | 2 | 7.6943 | 7.2553 | 14.9496 |
| 2026-12-14 | 6.4649 | 10.5557 | 17.0206 | 17 | 6.4649 | 8.4351 | 14.9 | 15 | 6.5231 | 1.0957 | 7.6189 | 0 | 6.4649 | 6.5544 | 13.0193 |
| 2026-12-21 | 5.4991 | 11.2546 | 16.7537 | 17 | 5.4991 | 8.7883 | 14.2874 | 15 | 5.5486 | 1.0804 | 6.629 | 0 | 5.4991 | 6.0396 | 11.5387 |
| 2026-12-28 | 6.0767 | 10.9593 | 17.036 | 17 | 6.0767 | 8.7661 | 14.8429 | 15 | 6.1314 | 1.1039 | 7.2353 | 0 | 6.0767 | 6.3507 | 12.4274 |
| 2027-01-04 | 6.1867 | 9.37 | 15.5567 | 17 | 6.1867 | 7.267 | 13.4537 | 15 | 6.2426 | 3.2071 | 9.4497 | 10.2857 | 6.1867 | 5.3206 | 11.5073 |
| 2027-01-11 | 7.8061 | 9.3416 | 17.1477 | 17 | 7.8061 | 7.4554 | 15.2616 | 15 | 7.8767 | 3.535 | 11.4117 | 12 | 7.8061 | 4.4733 | 12.2794 |
| 2027-01-18 | 8.4777 | 8.5379 | 17.0156 | 17 | 8.4777 | 6.5367 | 15.0144 | 15 | 8.5537 | 2.8509 | 11.4046 | 12 | 8.4777 | 5.4856 | 13.9633 |
| 2027-01-25 | 8.5846 | 8.5496 | 17.1341 | 17 | 8.5846 | 6.7087 | 15.2933 | 15 | 8.662 | 3.5936 | 12.2556 | 12 | 8.5846 | 5.1587 | 13.7433 |
| 2027-02-01 | 9.5279 | 7.6821 | 17.21 | 17 | 9.5279 | 5.7001 | 15.228 | 15 | 9.6137 | 2.9401 | 12.5539 | 12 | 9.5279 | 7.6487 | 17.1766 |
| 2027-02-08 | 12.5984 | 5.0413 | 17.6397 | 17 | 12.5984 | 3.2726 | 15.871 | 15 | 12.7124 | 1.3836 | 14.096 | 12 | 12.5984 | 5.3171 | 17.9156 |
| 2027-02-15 | 13.5384 | 4.2401 | 17.7786 | 17 | 13.5384 | 2.496 | 16.0344 | 15 | 13.6604 | 0.6354 | 14.2959 | 12 | 13.5384 | 4.4339 | 17.9723 |
| 2027-02-22 | 11.0219 | 6.3849 | 17.4067 | 17 | 11.0219 | 4.444 | 15.4659 | 15 | 11.1211 | 2.0399 | 13.161 | 12 | 11.0219 | 6.1949 | 17.2167 |
| 2027-03-01 | 13.9717 | 2.6313 | 16.603 | 17 | 13.9717 | 1.1101 | 15.0819 | 15 | 14.0977 | 0.385 | 14.4827 | 12 | 13.9717 | 2.7317 | 16.7034 |
| 2027-03-08 | 18.6894 | 1.8156 | 20.505 | 17 | 18.6894 | 1.0823 | 19.7717 | 15 | 18.8579 | 0.2076 | 19.0654 | 12 | 18.6894 | 1.7486 | 20.438 |
| 2027-03-15 | 12.1771 | 4.8151 | 16.9923 | 17 | 12.1771 | 2.8509 | 15.028 | 15 | 12.2869 | 0.7841 | 13.071 | 12 | 12.1771 | 3.8537 | 16.0309 |
| 2027-03-22 | 18.4113 | 0.5263 | 18.9376 | 17 | 18.4113 | 0.1737 | 18.585 | 15 | 18.5773 | 0.0706 | 18.6479 | 12 | 18.4113 | 0.7843 | 19.1956 |
| 2027-03-29 | 17.1077 | 0.695 | 17.8027 | 17 | 17.1077 | 0.0671 | 17.1749 | 15 | 17.2619 | 0.0571 | 17.319 | 12 | 17.1077 | 0.7244 | 17.8321 |
| 2027-04-05 | 14.9953 | 1.7264 | 16.7217 | 17 | 14.9953 | 0.3747 | 15.37 | 15 | 15.1304 | 0.1307 | 15.2611 | 12 | 14.9953 | 1.4447 | 16.44 |
| 2027-04-12 | 22.398 | 0.9821 | 23.3801 | 17 | 22.398 | 0.3543 | 22.7523 | 15 | 22.5999 | 0.0811 | 22.681 | 12 | 22.398 | 0.7681 | 23.1661 |
| 2027-04-19 | 21.816 | 0.1603 | 21.9763 | 17 | 21.816 | 0.0124 | 21.8284 | 15 | 22.013 | 0.0056 | 22.0186 | 12 | 21.816 | 0.0681 | 21.8841 |
| 2027-04-26 | 23.3153 | 0 | 23.3153 | 17 | 23.3153 | 0 | 23.3153 | 15 | 23.5254 | 0 | 23.5254 | 12 | 23.3153 | 0 | 23.3153 |
| 2027-05-03 | 21.5156 | 0 | 21.5156 | 17 | 21.5156 | 0 | 21.5156 | 15 | 21.7096 | 0 | 21.7096 | 12 | 21.5156 | 0 | 21.5156 |
| 2027-05-10 | 26.2789 | 0 | 26.2789 | 17 | 26.2789 | 0 | 26.2789 | 15 | 26.5159 | 0 | 26.5159 | 1.7143 | 26.2789 | 0 | 26.2789 |
| 2027-05-17 | 30.1181 | 0 | 30.1181 | 17 | 30.1181 | 0 | 30.1181 | 15 | 30.3897 | 0 | 30.3897 | 0 | 30.1181 | 0 | 30.1181 |
| 2027-05-24 | 21.8887 | 0 | 21.8887 | 17 | 21.8887 | 0 | 21.8887 | 15 | 22.086 | 0 | 22.086 | 0 | 21.8887 | 0 | 21.8887 |
| 2027-05-31 | 17.4091 | 0.8849 | 18.294 | 17 | 17.4091 | 0.068 | 17.4771 | 15 | 17.5661 | 0.0384 | 17.6046 | 0 | 17.4091 | 0.4869 | 17.896 |
| 2027-06-07 | 23.3427 | 0 | 23.3427 | 17 | 23.3427 | 0 | 23.3427 | 15 | 23.5534 | 0 | 23.5534 | 0 | 23.3427 | 0 | 23.3427 |
| 2027-06-14 | 15.2504 | 2.1317 | 17.3821 | 17 | 15.2504 | 0.6074 | 15.8579 | 15 | 15.3881 | 0.1293 | 15.5174 | 0 | 15.2504 | 1.2154 | 16.4659 |
| 2027-06-21 | 25.8409 | 0 | 25.8409 | 17 | 25.8409 | 0.0004 | 25.8413 | 15 | 26.074 | 0.0183 | 26.0923 | 0 | 25.8409 | 0.2404 | 26.0813 |
| 2027-06-28 | 26.2583 | 0 | 26.2583 | 17 | 26.2583 | 0 | 26.2583 | 15 | 26.4953 | 0 | 26.4953 | 0 | 26.2583 | 0 | 26.2583 |
| Weeks short |   |   | 6 |   |   |   | 4 |   |   |   | 3 |   |   |   | 23 |
| Lowest wk |   |   | 14.6344 |   |   |   | 13.2717 |   |   |   | n/a |   |   |   | 8.9879 |

… (more columns in the original file)

**Sheet: Fixture choice**

| Why the 640F and not the other two |   |   |   |   |
|---|---|---|---|---|
| All three at 240 V, which is what the service gives them. Sheet headline figures are for a 480 V driver. |   |   |   |   |
|   | TopLine 640W | TopLine 640F (pick) | GridBar 8 | What it means |
| Light output at 240 V, umol/s | 2180 | 2090 | 2340 | From the 240 V row of each sheet |
| Input at 240 V, W | 640 | 640 | 655 |   |
| Efficacy at 240 V, umol/J | 3.4062 | 3.2656 | 3.5725 | GridBar wins on paper |
| Headline on the sheet, umol/J | 3.5 | 3.35 | 3.65 | At 480 V. You do not have 480 V |
| Share of its light landing on its own bay (4 rows) | 0.77 | 0.85 | 0.77 | The 640F lens keeps light off the aisle ends, the outside wall and the neighbors |
| Sun it blocks per fixture, sq ft | 1.8594 | 1.8594 | 8.0278 | GridBar: eight 2.5 in bars plus an 8 in spine on a 47 in square |
| Share of a bay's sun blocked with 64 hung | 0.0177 | 0.0177 | 0.0765 | The sun is the cheap part, and this takes it away all winter |
| Fixture weight, lb | 22 | 23 | 38 |   |
| Truss load with 4, lb (incl. strut and conduit) | 169 | 173 | 233 | 250 lb allowed |
| Bay 1 spill onto Bay 3 after dark, worst spot, umol | 2.54 | 0.65 | 2.57 | Mei's limit is 0.3. None pass, so all bays go dark at sundown 9/25 to 11/20 |
| kWh a year, same program, 110 kW limit | 208100 | 206300 | 218200 | GridBar burns more and still delivers less light |
| kWh a year if the service were no limit and every bay got its full target | 229600 | 224000 | 250800 | Like for like. Best-possible schedule, 80/80/40/80 fixtures |
| How many: 64 per bay runs near its target in all but the dullest weeks and, at full output, loads the existing 150 A feeders to 143 A with the 25% continuous allowance. 72 or 80 per bay changed the yearly total by under 1%, because the service limit rather than the fixture count is what holds Bay 4 … |   |   |   |   |
| Dimming helps a little: these fixtures make about 5% more light per watt at 40 to 60% output than flat out. The program uses that where there is time to. |   |   |   |   |

**Sheet: What-ifs**

| What moves the answer |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each row is the full year re-run with one thing changed. |   |   |   |   |   |   |   |
| Case | Lighting, kWh/yr | Site, kWh/yr | Electric bill/yr | Bay 1 lowest week | Bay 4 lowest week | Bay 4 avg, 11/2 to 1/31 | Comment |
| Recommended program | 206300 | 390500 | 47980 | 14.6 | 9 | 12.3 | Basis of every other sheet |
| + blackout curtain on the Bay 2/3 gutter line | 217900 | 402100 | 48930 | 15.3 | 10.8 | 13.3 | Bays 1 and 2 do much of their lighting after dark (full output at night, half by day), which frees the day for Bay 4 |
| + limit raised to 120 kW, Nov to Jan | 217300 | 401500 | 49280 | 14.6 | 10.2 | 14 | Only if clamp readings at start-up allow it |
| + both | 227600 | 411800 | 50140 | 15.3 | 12.9 | 14.8 | Best you can do on this service |
| Basil let down to 13.5, Nov 1 to Jan 17 | 204600 | 388800 | 47830 | 14.6 | 9.6 | 12.8 | Moves Bay 4 by less than 1 mol. Not worth the risk to the basil |
| Controller cannot credit light from the next bay | 211500 | 395700 | 48410 | 14.6 | 8.7 | 11.9 | Runs lamps a little longer than it needs to |
| 10% less sun | 233100 | 417300 | 50250 | 13.8 | 7.7 | 11.1 |   |
| 10% more sun | 183800 | 368000 | 46120 | 15.4 | 10.5 | 13.4 |   |
| Fixtures stay spotless and at full rated light | 201900 | 386100 | 47610 | 15 | 9.1 | 12.7 | No 5% allowance |
| Holding every bay near its full target through the winter would take a site limit of about 140 kW. That is past the 400 A main and means a new service, at your cost, 38 to 46 weeks out. |   |   |   |   |   |   |   |
| Curtain case program, 9/25 to 11/20 only: Bay 1 window 4:00 am to 10:00 pm and Bay 2 5:00 am to 9:00 pm, 100% when the sun is down, 50% sunrise to sunset. Bays 3 and 4 unchanged. |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Inputs, Daily)

## Meridian\_LED\_lighting\_writeup.pdf

[Open the file](output/Meridian_LED_lighting_writeup.pdf) · PDF, 289 KB

```
--- page 1 of 4 ---
Meridian Road Greens lighting, job 26-0617
Page 1
New lights for the range
Meridian Road Greens, for Diana Drummond  |  Kishwaukee Grow Light & Controls, job 26-0617  |  July 2026
The short version
• Buy 224 of the Pellaris TopLine 640F. 64 each in Bays 1, 2 and 4, and 32 in Bay 3.
• It fits the service you have, as long as the controller holds the whole place to 110 kW. No new service.
• Lighting electricity drops 36%, from 323,600 to 206,300 kWh a year. It is not Brian's 60%, because Mei is asking
for about half again as much lamp light as the sodiums gave her.
• Your electric bill falls about $12,600 a year. Propane goes up about $6,100, because the new lamps give off
less heat in fall and spring. You come out about $6,500 a year ahead.
• What gives is Bay 4. From late October through January it runs short, averaging about 12 against Mei's target
of 17 (moles of light a day). Bays 1 and 2 stay close to target. One blackout curtain gets most of November
back, and I would hang it.
Which light
The GridBar looks best on its sheet, but it is the wrong light for a greenhouse. It is a four-foot-square grid that
hangs between your crop and the sun. With 64 in a bay it blocks 7.6% of the sunlight; the 640s block 1.8%. You
would pay for lamps to put back sun you already had. The sheets also lead with figures for 480 volts. You have 240,
so I used those.
At 240 volts
640W
640F (pick)
GridBar 8
Light per watt on paper (µmol/J)
3.41
3.27
3.57
Share of its light that lands on its own bay
77%
85%
77%
Share of the bay's sun it blocks, 64 hung
1.8%
1.8%
7.6%
kWh a year to give every bay its full target, if the service were no
limit
229,600
224,000
250,800
The 640W and 640F are close. The F wins because its tighter beam puts more light on the crop and less on the
walls and next door, which matters with poinsettias in Bay 3.
Where they hang
Four across on every truss in Bays 1, 2 and 4, at 4, 13, 22 and 31 ft from the bay's west gutter line. Two across in
Bay 3, at 10 and 25 ft. The heaviest truss carries about 173 lb of the 250 allowed, strut and wiring included. No
new steel. Every fixture has a tag and a circuit number in the spreadsheet.
Each square is one light. The two colors are the two dimming zones in each bay.

--- page 2 of 4 ---
Meridian Road Greens lighting, job 26-0617
Page 2
How they run through the year
Each bay keeps a running seven-day total of sun plus lamps, the way Mei grows. Lamps come on only when that
total is behind, and only inside these hours. The Controller sheet has the same table with the settings to type in.
When
Bay 1 lettuce
Bay 2 basil
Bay 3
Bay 4 heads
Mar to Sep 24
From 8 h before sunset until
18 h after sunrise (midnight at
latest), 80%
Same start, until 16 h
after sunrise, 60%
Off in summer and fall.
Plugs to May 10: as Bay 2
As Bay 1, 90%
Sep 25 to Oct 18
Sunrise to sunset, 80%
Sunrise to sunset, 60%
Sunrise to sunset, 60%
Sunrise to sunset,
90%
Oct 19 to Nov 20
Sunrise to sunset, 100%
Sunrise to sunset, 90%
Sunrise to sunset, 90%
Sunrise to sunset,
100%
Nov 21 to Jan 31
4 am to 10 pm, 95%
5 am to 9 pm, 80%
Daylight to Dec 8, then off.
From Jan 5, 5 am to 9 pm,
100%
4 am to 10 pm,
100%
February
4 am to 10 pm, 80%
5 am to 9 pm, 60%
5 am to 9 pm, 60%
4 am to 10 pm,
100%
The yellow rows are the poinsettia nights. Bays 2 and 4 are open to Bay 3 under the gutters. Either one running
after dark would put as much as 70 on the nearest pots, and Mei's limit is 0.3. Even Bay 1 would put twice the limit
on them. So every light in the range goes off at sundown from September 25 to November 20, with a contactor on
each panel to make sure of it. The yard light has to be off too.
Does it fit the service?
Yes, with the limit. Your main is good for 320 amps of steady load. Samir read 344 on one leg last January with the
sodiums on, so you are already over that. Last September, with fans and lights together, you peaked at 150 kW.
The new setup holds the site to 110 kW, and by Samir's readings that puts all three legs right at 320.
All 224 lights flat out would pull about 460 amps. So the limit cannot be just a setting: there is a backup relay on
the main that drops Bay 4, then Bay 2, if the controller ever fails. When the site nears 110 kW, the controller dims
Bay 4 first, Bay 3 next, Bay 2 next and Bay 1 last.
Two things for Samir. The 20-amp breakers in the lighting panels are stamped 120/240 V. They are not rated for
circuits that touch your high leg, which includes any sodium circuits on it today. He needs 44 new ones rated for
straight 240, counting Bay 3. Bay 3 also needs its own small panel, and there is an open space for it in the main
panel.
What has to give
To give every bay its full target all winter you would need about 140 kW. That is a new service and 38 to 46 weeks,
and I don't think it is worth it. So Bay 4 is short, for two reasons: the 110 kW limit in December and January, and
the poinsettia nights in November, when a ten-hour day is all the lamps get.

--- page 3 of 4 ---
Meridian Road Greens lighting, job 26-0617
Page 3
Weekly light at the crop. Solid red line is the target. The gray line is what the same bay got last season with the sodiums.
• Bay 4 is below Mei's livable 15 for fourteen weeks, from October 26 to January 31. The worst are the weeks of
November 9 (9.0) and November 23 (10.8). For about four weeks, up to November 22, it gets less than it does
today. After that it gets more than it does today.
• Bay 1 holds close to 17 most of the winter. It dips to 14.6 the week of November 9 and to about 16 in three
others.
• Bay 2 bottoms out at 13.3 for one week. It never goes under Mei's 13.
What I would do:
• Hang one blackout curtain on the gutter line between Bays 2 and 3, gutter to floor, 192 ft, closed sundown to
sunup through November 20. Then Bays 1 and 2 can light after dark and leave the daytime power to Bay 4. In
the three worst November weeks before the 20th, Bay 4 goes from 9 to 11 up to 14 to 15. It adds about 11,600
kWh and $950 a year. Mei should check Bay 3 with a meter at night before September 25.
• Have Samir clamp the main once the new lights are up. His January readings run about 18% above the co-op
meter, and I set the limit on his numbers to be safe. If there is room, go to 120 kW. That gives Bay 4 about 2
more through December and January, for about $1,300 a year.
• Plan Bay 4 slower for winter anyway. With both fixes it averages just under 15 from November through
January, with the worst weeks near 13.
What it uses and what it costs
A full year
Now
New
Change
Lighting, kWh
323,600
206,300
-117,300 (-36%)
Whole place, kWh
507,800
390,500
-117,300 (-23%)
Highest monthly peak, kW
150
110
-40
Electric bill
$60,600
$48,000
-$12,600
Propane at $1.89
$54,600
$60,700
+$6,100 (3,230 gal)
Electric and propane
$115,200
$108,700
-$6,500

--- page 4 of 4 ---
Meridian Road Greens lighting, job 26-0617
Page 4
Is Brian's 60% you? Light for light, nearly: these use about 58% less electricity than the sodiums for the same light
on the crop. If you wanted only the light you have now, you would save about that. But the sodiums gave 3.5 a
day, and in a dark December week Mei needs 10 or 11. The savings come in fall and spring, when the old clock ran
16 hours a day and the new lights wait for the sun. December is about even.
The numbers assume last year's weather. With 10% less sun, lighting is 233,000 kWh; with 10% more, 184,000.
The propane figure is an estimate from your heat loss letter and last season's gallons, and could land between
$4,000 and $6,600.
Dates, and what I need from you
If you order by Monday, July 27, the lights land around August 31. Two weeks to swap them puts you done by
about September 11, two weeks ahead of the dark nights. That is later than Mei wanted, and after the poinsettias
arrive on August 10. It won't hurt them: the sun alone covers Bay 3 until about November. If the swap runs past
September 25, the old time clock has to be reset to sunup and sundown.
• From you: a yes on 224 of the 640F, and a yes or no on the curtain.
• From Mei: that she can live with Bay 4 as shown, and that Bay 4 is still the one to short in November. Her sheet
only says December and January.
• Call Brian before anything is connected. Counted at full output, the lights take you past the 160 kVA where he
wants a call. Tell him the controller holds you to 110 kW, which is below what you pull now.
• From Samir: a price off the circuit list, and an OK from the inspector on running to a controlled limit.
```
