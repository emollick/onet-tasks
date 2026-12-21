# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Howell solar wells - design and cost.xlsx

[Open the file](output/Howell%20solar%20wells%20-%20design%20and%20cost.xlsx) · Excel workbook, 193 KB

**Sheet: Summary**

| Howell Land &amp; Cattle: solar on six stock wells |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Design summary, April 15, 2026. Everything on this page is pulled from the sheets behind it. Change a yellow cell on another sheet and this page follows. |   |   |   |   |   |   |   |
| The recommendation |   |   |   |   |   |   |   |
|   | North Table | Sheep Draw | Cottonwood | Calving Ground | School Section | Butte |   |
| Pump | DR-12 | DR-12 | DR-12 | DR-18 | DR-8 | DR-4 |   |
| Controller | DS-20 (trailer) | DS-20 (trailer) | DS-20 (trailer) | DS-20 (trailer) | DS-9 | DS-9 |   |
| Modules | 6 x NF-545 | 6 x NF-545 | 6 x NF-545 | 6 x NF-545 | 2 x NF-545 | 2 x NF-545 |   |
| Strings | 2 strings of 3 | 2 strings of 3 | 2 strings of 3 | 2 strings of 3 | 1 string of 2 | 1 string of 2 |   |
| Sits on | Trailer TR-6 | Trailer TR-6 | Trailer TR-6 | Trailer TR-6 | Pole mount PM-2 | Pole mount PM-2 |   |
| Tilt, degrees | 15 spring, 30 fall | 15 | 30 | 60 | 30 | 15 |   |
| Flow limit, gpm | 10 | 10 | 10 | none | none | 3.5 |   |
| Design flow, gpm | 10 | 10 | 10 | 17.7 | 8 | 3.5 |   |
| Pumping level, ft | 197 | 378 | 192 | 117.625 | 180.333 | 271 |   |
| Total head, ft | 322.429 | 450.768 | 205.449 | 146.702 | 207.834 | 291.708 |   |
| Highest need, gal/day | 4050 | 4050 | 4050 | 4900 | 2565 | 2565 |   |
| Tightest month makes, gal/day | 4896 | 4608 | 4176 | 5996.38 | 3334.26 | 1738.8 |   |
| Storage needed, gal | 12150 | 12150 | 12150 | 14700 | 7695 | 22566.6 |   |
| Storage it will have, gal | 12300 | 12800 | 12300 | 15000 | 7900 | 24600 |   |
| New storage | none | 24 ft tank | none | 5,000 gal cistern | none | 30 ft tank |   |
| Cost at the well | 7749 | 14686 | 7605 | 15951 | 12149 | 19073 |   |
| Tightest month: the month with the least to spare at the highest rate. Butte makes less than it needs by design; the difference comes out of storage filled in June. All arrays face true south. Stringing and controller in the first four columns are one unit that moves. |   |   |   |   |   |   |   |
| The money |   |   |   | Checks against the program and the equipment limits |   |   | Result |
| Trailer unit (frame, six modules, controller) |   | 16206 |   | Pump meets every month, or storage covers it |   |   | OK |
| Six wells |   | 77213 |   | No well pumped faster than its test |   |   | OK |
| Mobilization |   | 1900 |   | Head, submergence and motor watts in range |   |   | OK |
| Total job |   | 95319 |   | String volts and amps in range, -40 to 100 F |   |   | OK |
| NRD pays |   | 36000 |   | Storage: three days plus any shortage |   |   | OK |
| Charles pays |   | 59319 |   | Three days on hand at every turn-in |   |   | OK |
| Left under his \$60,000 |   | 681 |   | Tank carries the herd after the trailer leaves |   |   | OK |
|   |   |   |   | No tank runs dry on any day of the year |   |   | OK |
| Where the trailer is |   |   |   | Charles at or under \$60,000 |   |   | OK |
| Well | From | Through | Tilt | Cattle turn in |   |   |   |
| North Table | 2026-05-15 | 2026-06-18 | 15 | 2026-05-18 |   |   |   |
| Sheep Draw | 2026-06-19 | 2026-07-30 | 15 | 2026-06-22 |   |   |   |
| Cottonwood | 2026-07-31 | 2026-09-17 | 30 | 2026-08-03 |   |   |   |
| North Table | 2026-09-18 | 2026-10-19 | 30 | 2026-09-21 |   |   |   |
| Calving Ground | 2026-10-20 | 2027-05-06 | 60 | 2026-11-23 |   |   |   |
| North Table | 2027-05-07 | 2027-06-18 | 15 | 2027-05-18 |   |   |   |

**Sheet: Sizing**

| Pump, controller and array for each well |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Read down a column. Yellow cells are the design choices; everything below them is worked out. |   |   |   |   |   |   |   |
|   | North Table | Sheep Draw | Cottonwood | Calving Ground | School Section | Butte | How it is figured |
| 1. Water needed |   |   |   |   |   |   |   |
| Highest design need, gal/day | 4050 | 4050 | 4050 | 4900 | 2565 | 2565 | Largest day on the Daily sheet (head x NRD rate) |
| 2. Pump and lift |   |   |   |   |   |   |   |
| Pump | DR-12 | DR-12 | DR-12 | DR-18 | DR-8 | DR-4 | Smallest pump that meets every month. See Notes for the ones that fell short |
| Controller | DS-20 | DS-20 | DS-20 | DS-20 | DS-9 | DS-9 | The four DS-20 columns are the same controller, riding on the trailer |
| Design flow used for head, gpm | 10 | 10 | 10 | 17.7 | 8 | 3.5 | Trailer pumps are held to 10 gpm at all three summer wells so nothing has to be reset between them |
| Flow limit to set in the controller, gpm | 10 | 10 | 10 | none | none | 3.5 | Cottonwood and Butte must be held back or they suck air |
| Highest rate the well held steady, gpm | 14 | 13 | 10 | 18 | 12 | 3.5 | Well tests |
| Design flow within the test? | OK | OK | OK | OK | OK | OK | SW-4 section 3 |
| Pumping level at that flow, ft | 197 | 378 | 192 | 117.625 | 180.333 | 271 | Straight line between Jeffrey's steady test points |
| Tank inlet above casing, ft | 84 | 46 | 9 | 14 | 22 | 18 | Well tests |
| Pipe friction, ft | 41.429 | 26.7684 | 4.4492 | 15.0771 | 5.5003 | 2.7078 | Hazen-Williams, drop pipe plus line to tank |
| Total head, ft | 322.429 | 450.768 | 205.449 | 146.702 | 207.834 | 291.708 | Level + lift + friction |
| Pump can lift this high? | OK | OK | OK | OK | OK | OK | Bulletin DR-410 section 1 |
| Water over the pump inlet, ft | 43 | 57 | 33 | 42.375 | 39.6667 | 39 | Setting depth less pumping level. Needs 5 ft or more |
| Enough water over the inlet? | OK | OK | OK | OK | OK | OK |   |
| Dry-run probe at, ft | 230 | 425 | 215 | 150 | 210 | 300 | 10 ft above the inlet, below the pumping level at every well |
| 3. Array |   |   |   |   |   |   |   |
| Module | NF-545 | NF-545 | NF-545 | NF-545 | NF-545 | NF-545 | One module for the whole ranch |
| Modules in each string | 3 | 3 | 3 | 3 | 2 | 2 | Set by controller voltage, section 4 |
| Strings side by side | 2 | 2 | 2 | 2 | 1 | 1 |   |
| Modules | 6 | 6 | 6 | 6 | 2 | 2 | The six on the trailer serve the first four wells |
| Sits on | Trailer TR-6 | Trailer TR-6 | Trailer TR-6 | Trailer TR-6 | Pole mount PM-2 | Pole mount PM-2 | Trailer parks at a docking post. Cottonwood: park 120 ft east of the well, clear of the trees |
| Tilt, degrees | 15 spring, 30 fall | 15 | 30 | 60 | 30 | 15 | From Trailer year. One setting per stop, all facing true south |
| Array nameplate, W | 3270 | 3270 | 3270 | 3270 | 1090 | 1090 |   |
| Watts at the pump | 2616 | 2616 | 2616 | 2616 | 872 | 872 | Nameplate x 0.80 |
| Row of the pump table used | 22 | 25 | 20 | 28 | 14 | 5 | Finds the two heads to read between |
| Full-speed watts at this head | 1276.74 | 1730.64 | 850.053 | 898.059 | 600.897 | 493.728 | Pump tables, read between rows |
| Full-speed flow at this head, gpm | 12.1 | 11.8985 | 12.2891 | 17.7198 | 7.9843 | 4.2166 | Pump tables, read between rows |
| Within controller and pump watts? | OK | OK | OK | OK | OK | OK |   |
| Array as a multiple of full-speed watts | 2.5612 | 1.8895 | 3.8468 | 3.6412 | 1.814 | 2.2077 | Nameplate / full-speed watts |
| Daily gallons multiplier | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.20 when the array is 1.5 times or more, otherwise 1.00 |
| Flow used for daily gallons, gpm | 10 | 10 | 10 | 17.7198 | 7.9843 | 3.5 | Lower of the limit and what the pump does on this array |
| 4. String voltage and current |   |   |   |   |   |   |   |
| Open-circuit volts at record cold | 174.914 | 174.914 | 174.914 | 174.914 | 116.61 | 116.61 | At -40 F, the record low. The limit is for "any condition", so the record is used |
| Open-circuit volts at an average year's low | 170.674 | 170.674 | 170.674 | 170.674 | 113.782 | 113.782 | At -21 F, for comparison |
| Controller maximum, V | 200 | 200 | 200 | 200 | 150 | 150 |   |
| Cold volts under the maximum? | OK | OK | OK | OK | OK | OK | One more module in a string would go over on either controller |
| Running volts at 100 F | 107.217 | 107.217 | 107.217 | 107.217 | 71.478 | 71.478 | Cells run near 69 C on a 100 F day |
| Running volts at record cold | 150.758 | 150.758 | 150.758 | 150.758 | 100.506 | 100.506 |   |
| Running volts in the full-speed range? | OK | OK | OK | OK | OK | OK | DS-9: 60 to 130 V. DS-20: 100 to 170 V |
| Array short-circuit current, A | 27.8 | 27.8 | 27.8 | 27.8 | 13.9 | 13.9 | Nameplate. Back-side gain not included; see Notes |
| Current under the controller maximum? | OK | OK | OK | OK | OK | OK | DS-9: 16 A. DS-20: 30 A |

**Sheet: Month check**

| Pump against need, every month each well is used |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SW-4 section 3: pump and array must meet the design rate in every month of use, on average sun. |   |   |   |   |   |   |   |   |   |   |   |
| Well | Month | Tilt | Sun hours | Flow, gpm | Multiplier | Makes, gal/day | Highest need, gal/day | Days with cattle | Spare, gal/day | Shortage for the stay, gal | Result |
| North Table | 2026-05-01 | 15 | 6.1 | 10 | 1.2 | 4392 | 3000 | 14 | 1392 | 0 | OK |
| North Table | 2026-06-01 | 15 | 6.8 | 10 | 1.2 | 4896 | 4050 | 21 | 846 | 0 | OK |
| North Table | 2026-09-01 | 30 | 5.8 | 10 | 1.2 | 4176 | 3000 | 10 | 1176 | 0 | OK |
| North Table | 2026-10-01 | 30 | 4.9 | 10 | 1.2 | 3528 | 3000 | 18 | 528 | 0 | OK |
| Sheep Draw | 2026-06-01 | 15 | 6.8 | 10 | 1.2 | 4896 | 4050 | 9 | 846 | 0 | OK |
| Sheep Draw | 2026-07-01 | 15 | 6.9 | 10 | 1.2 | 4968 | 4050 | 31 | 918 | 0 | OK |
| Sheep Draw | 2026-08-01 | 15 | 6.4 | 10 | 1.2 | 4608 | 4050 | 2 | 558 | 0 | OK |
| Cottonwood | 2026-07-01 | 30 | 6.6 | 10 | 1.2 | 4752 | 0 | 0 | 4752 | 0 | Filling only, no cattle |
| Cottonwood | 2026-08-01 | 30 | 6.3 | 10 | 1.2 | 4536 | 4050 | 29 | 486 | 0 | OK |
| Cottonwood | 2026-09-01 | 30 | 5.8 | 10 | 1.2 | 4176 | 4050 | 20 | 126 | 0 | OK |
| Calving Ground | 2026-10-01 | 60 | 5.3 | 17.7198 | 1.2 | 6761.87 | 0 | 0 | 6761.87 | 0 | Filling only, no cattle |
| Calving Ground | 2026-11-01 | 60 | 4.6 | 17.7198 | 1.2 | 5868.79 | 2940 | 8 | 2928.79 | 0 | OK |
| Calving Ground | 2026-12-01 | 60 | 4.3 | 17.7198 | 1.2 | 5486.05 | 2940 | 31 | 2546.05 | 0 | OK |
| Calving Ground | 2026-01-01 | 60 | 4.7 | 17.7198 | 1.2 | 5996.38 | 2940 | 31 | 3056.38 | 0 | OK |
| Calving Ground | 2026-02-01 | 60 | 5.1 | 17.7198 | 1.2 | 6506.71 | 2940 | 28 | 3566.71 | 0 | OK |
| Calving Ground | 2026-03-01 | 60 | 5.2 | 17.7198 | 1.2 | 6634.29 | 4900 | 31 | 1734.29 | 0 | OK |
| Calving Ground | 2026-04-01 | 60 | 4.8 | 17.7198 | 1.2 | 6123.96 | 4900 | 30 | 1223.96 | 0 | OK |
| Calving Ground | 2026-05-01 | 60 | 4.7 | 17.7198 | 1.2 | 5996.38 | 4900 | 5 | 1096.38 | 0 | OK |
| School Section | 2026-05-01 | 30 | 5.8 | 7.9843 | 1.2 | 3334.26 | 1900 | 14 | 1434.26 | 0 | OK |
| School Section | 2026-06-01 | 30 | 6.4 | 7.9843 | 1.2 | 3679.18 | 2565 | 30 | 1114.18 | 0 | OK |
| School Section | 2026-07-01 | 30 | 6.6 | 7.9843 | 1.2 | 3794.15 | 2565 | 13 | 1229.15 | 0 | OK |
| School Section | 2026-08-01 | 30 | 6.3 | 7.9843 | 1.2 | 3621.69 | 2565 | 31 | 1056.69 | 0 | OK |
| School Section | 2026-09-01 | 30 | 5.8 | 7.9843 | 1.2 | 3334.26 | 2565 | 30 | 769.257 | 0 | OK |
| School Section | 2026-10-01 | 30 | 4.9 | 7.9843 | 1.2 | 2816.87 | 1900 | 10 | 916.873 | 0 | OK |
| Butte | 2026-06-01 | 15 | 6.8 | 3.5 | 1.2 | 1713.6 | 0 | 0 | 1713.6 | 0 | Filling only, no cattle |
| Butte | 2026-07-01 | 15 | 6.9 | 3.5 | 1.2 | 1738.8 | 2565 | 18 | -826.2 | 14871.6 | OK from storage (section 4) |
| Cottonwood in September is the tightest month on the ranch. It is the reason the trailer is tilted to 30 there. At 15 degrees it would make 3,960 gal/day and come up short of 4,050. |   |   |   |   |   |   |   |   |   |   |   |
| Butte is the one well that cannot keep up. It is the well, not the pump: it holds 3.5 gpm and no more. The shortage is put in storage ahead of time, which section 4 allows. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Storage**

| Storage |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SW-4 section 4: three days at the highest design rate, plus the whole shortage where the well cannot keep up. |   |   |   |   |   |   |   |   |   |   |   |
| Well | Highest need, gal/day | 3 days, gal | Shortage for the stay, gal | Must hold, gal | There now, gal | Added, gal | Will hold, gal | Spare, gal | Enough? | Open water, sq ft | What is added |
| North Table | 4050 | 12150 | 0 | 12150 | 12300 | 0 | 12300 | 150 | OK | 706.858 | Nothing. The 30 ft bottomless tank stays |
| Sheep Draw | 4050 | 12150 | 0 | 12150 | 4900 | 7900 | 12800 | 650 | OK | 766.549 | 24 ft bottomless, with a float valve feeding the shallower old tank |
| Cottonwood | 4050 | 12150 | 0 | 12150 | 12300 | 0 | 12300 | 150 | OK | 706.858 | Nothing. The 30 ft bottomless tank stays |
| Calving Ground | 4900 | 14700 | 0 | 14700 | 10200 | 4800 | 15000 | 300 | OK | 226.195 | 5,000 gal buried cistern beside the old one, tied in level |
| School Section | 2565 | 7695 | 0 | 7695 | 7900 | 0 | 7900 | 205 | OK | 452.389 | Nothing. The 24 ft tank stays |
| Butte | 2565 | 7695 | 14871.6 | 22566.6 | 12300 | 12300 | 24600 | 2033.4 | OK | 1413.72 | Second 30 ft bottomless, set level with the old one and tied in |
| Can Butte be filled before the cattle come? |   |   |   |   |   |   |   |   |   |   |   |
| Must be on hand at turn-in, gal |   | 22566.6 |   |   |   |   |   |   |   |   |   |
| Well makes in June, gal/day |   | 1713.6 |   |   |   |   |   |   |   |   |   |
| Days of pumping from dry |   | 13.1691 |   |   |   |   |   |   |   |   |   |
| Latest day to start in an average June |   | 2026-06-26 |   |   |   |   |   |   |   |   |   |
| Planned start |   | 2026-06-15 |   |   |   |   |   |   |   |   |   |
| On hand the morning of turn-in, gal |   | 24600 |   |   |   |   |   |   |   |   |   |
| Left when the herd leaves July 27, gal |   | 9728.4 |   |   |   |   |   |   |   |   |   |
| Old steel tank at Sheep Draw: the figure on the field sheet |   |   |   |   |   |   |   |   |   |   |   |
| Diameter on the sheet, ft |   | 20 |   |   |   |   |   |   |   |   |   |
| Depth on the sheet, ft |   | 2 |   |   |   |   |   |   |   |   |   |
| Brim full, gal |   | 4699.82 |   |   |   |   |   |   |   |   |   |
| Usable on the sheet, gal |   | 4900 |   |   |   |   |   |   |   |   |   |
| It has to hold at least this much, gal |   | 4250 |   |   |   |   |   |   |   |   |   |
| That is this deep in the tank, inches |   | 21.7029 |   |   |   |   |   |   |   |   |   |
| A 20 ft tank 2 ft deep holds about 4,700 gal to the brim, so 4,900 usable cannot be right for both. The design needs at least 4,250 gal from it, 21.7 inches of water. Measure it before the application goes in. If it holds less, the new tank has to be the 30 ft (12,300 gal) instead of the 24 ft, … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trailer year**

| Where the equipment is, for a full year |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One trailer follows the A herd and spends the winter at the Calving Ground. It goes ahead of the cattle in summer so the next tank is full when they arrive. School Section and Butte have their own outfits that stay put. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stop | Well | First day pumping | Last day pumping | Trailer moved evening of | Tilt | Pump code | Flow limit, gpm | Comes from | Road miles | Cattle turn in | Cattle leave | Days ahead of cattle |   |
| 1 | North Table | 2026-05-15 | 2026-06-18 | set up new | 15 | DR-12 | 10 | Shop | - | 2026-05-18 | 2026-06-21 | 3 |   |
| 2 | Sheep Draw | 2026-06-19 | 2026-07-30 | 2026-06-18 | 15 | DR-12 | 10 | North Table | 5.2 | 2026-06-22 | 2026-08-02 | 3 |   |
| 3 | Cottonwood | 2026-07-31 | 2026-09-17 | 2026-07-30 | 30 | DR-12 | 10 | Sheep Draw | 3.4 | 2026-08-03 | 2026-09-20 | 3 |   |
| 4 | North Table | 2026-09-18 | 2026-10-19 | 2026-09-17 | 30 | DR-12 | 10 | Cottonwood | 3.5 | 2026-09-21 | 2026-10-18 | 3 |   |
| 5 | Calving Ground | 2026-10-20 | 2027-05-06 | 2026-10-19 | 60 | DR-18 | none | North Table | 3.9 | 2026-11-23 | 2027-05-05 | 34 |   |
| 6 | North Table | 2027-05-07 | 2027-06-18 | 2027-05-06 | 15 | DR-12 | 10 | Calving Ground | 3.9 | 2027-05-18 | 2027-06-21 | 11 |   |
|   |   |   |   |   |   |   |   | Miles in a year | 19.9 |   |   |   |   |
| Pump code and flow limit are changed only twice a year: going into the Calving Ground (October) and coming out (May). The three summer wells have the same pump and the same 10 gpm limit. Every later year is the same dates. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outfits that stay put |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Well | On | Off for winter | On again | Tilt | Pump code | Flow limit, gpm |   |   |   |   |   |   |
|   | School Section | 2026-05-15 | 2026-10-10 | 2027-05-15 | 30 | DR-8 | none |   |   |   |   |   |   |
|   | Butte | 2026-06-15 | 2026-07-27 | 2027-06-15 | 15 | DR-4 | 3.5 |   |   |   |   |   |   |
| Checking each change-over (SW-4 sections 4 and 5) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Herd going to | Entry day need, gal/day | 3 days must be on hand, gal | On hand that morning, gal |   | 3 days on hand? |   | Herd still at | Days without trailer | They drink, gal | In the tank when it leaves, gal | Tank carries them? | Share of 1st day needed |
| 1 | North Table | 3000 | 9000 | 12300 |   | OK |   | first season | - | - | - | - | - |
| 2 | Sheep Draw | 4050 | 12150 | 12800 |   | OK |   | North Table | 3 | 12150 | 12300 | OK | 0.4816 |
| 3 | Cottonwood | 4050 | 12150 | 12300 |   | OK |   | Sheep Draw | 3 | 12150 | 12800 | OK | 0.6477 |
| 4 | North Table | 3000 | 9000 | 12300 |   | OK |   | Cottonwood | 3 | 9000 | 12300 | OK | 0.1552 |
| 5 | Calving Ground | 2940 | 8820 | 15000 |   | OK |   | no cattle waiting | - | - | - | - | - |
|   | School Section | 1900 | 5700 | 7900 |   | OK |   | own outfit | - | - | - | - | - |
|   | School Section | 2565 | 7695 | 7900 |   | OK |   | own outfit | - | - | - | - | - |
|   | Butte | 2565 | 7695 | 24600 |   | OK |   | own outfit | - | - | - | - | - |
| Last column: how much of the first day's sun the trailer has to catch at the new well, from a bone-dry tank, to have three days on hand at turn-in. At Cottonwood it needs about two thirds of July 31, so if the trailer is not moved the evening before it has to be pumping by about 10 in the morning. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why not move the same day as the cattle: SW-4 wants three days of water in the new tank before they turn in, and the old tank only carries the herd three days. On the two summer moves, three days ahead is the timing that does both. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calendar**

| The year on one page |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read from the Daily sheet. NT North Table, SD Sheep Draw, CW Cottonwood, CG Calving Ground, SS School Section, BU Butte, ow = creek or Dahl hydrant, not one of the six wells. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where the trailer is each day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 2026-05-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   | NT |
| 2026-06-01 | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT |
| 2026-07-01 | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD |
| 2026-08-01 | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW |
| 2026-09-01 | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW |
| 2026-10-01 | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT |
| 2026-11-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2026-12-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-01-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-02-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-03-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-04-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-05-01 | CG | CG | CG | CG | CG | CG | NT | NT | NT | NT | NT | NT | NT | NT | NT |
| Where the A herd is each day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 2026-05-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   | ow |
| 2026-06-01 | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT |
| 2026-07-01 | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD | SD |
| 2026-08-01 | SD | SD | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW |
| 2026-09-01 | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW | CW |
| 2026-10-01 | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT | NT |
| 2026-11-01 | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow |
| 2026-12-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-01-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-02-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-03-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-04-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-05-01 | CG | CG | CG | CG | CG | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow |
| Where the B herd is each day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 2026-05-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   | ow |
| 2026-06-01 | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS |
| 2026-07-01 | SS | SS | SS | SS | SS | SS | SS | SS | SS | BU | BU | BU | BU | BU | BU |
| 2026-08-01 | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS |
| 2026-09-01 | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS |
| 2026-10-01 | SS | SS | SS | SS | SS | SS | SS | SS | SS | SS | ow | ow | ow | ow | ow |
| 2026-11-01 | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow |
| 2026-12-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-01-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-02-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-03-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-04-01 | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG | CG |
| 2027-05-01 | CG | CG | CG | CG | CG | ow | ow | ow | ow | ow | ow | ow | ow | ow | ow |

… (more columns in the original file)

**Sheet: Cost**

| Itemized cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every price is looked up in the Price book sheet. Quantities tie back to Sizing, Well tests and Storage. |   |   |   |   |   |   |   |   |
| For | Code | Item | Qty | Unit | Price | Amount | NRD eligible | Eligible amount |
| Trailer unit | TR-6 | Trailer frame, holds 6 NF-545 or 8 NF-400 | 1 | each | 12400 | 12400 | No | 0 |
| Trailer unit | SM-545 | Northfork NF-545 module | 6 | each | 236 | 1416 | Yes | 1416 |
| Trailer unit | DS-20 | Halvorsen DS-20 controller with probe and float switch | 1 | each | 2390 | 2390 | Yes | 2390 |
| Trailer unit |   | Subtotal |   |   |   | 16206 |   | 3806 |
| North Table | DR-12 | Halvorsen DR-12 | 1 | each | 2890 | 2890 | Yes | 2890 |
| North Table | DR-WP | Frost drain port, factory fitted | 1 | each | 85 | 85 | Yes | 85 |
| North Table | DPC | Drop pipe, submersible cable, safety rope and splices | 240 | per ft | 9.6 | 2304 | Yes | 2304 |
| North Table | PULL | Pull and haul off what is in the hole | 1 | per well | 680 | 680 | Yes | 680 |
| North Table | LAB-T | Labor, trailer site | 1 | per well | 1050 | 1050 | Yes | 1050 |
| North Table | DP-1 | Docking post for trailer, 150 ft cable and plug | 1 | per well | 740 | 740 | Yes | 740 |
| North Table |   | Subtotal |   |   |   | 7749 |   | 7749 |
| Sheep Draw | DR-12 | Halvorsen DR-12 | 1 | each | 2890 | 2890 | Yes | 2890 |
| Sheep Draw | DR-WP | Frost drain port, factory fitted | 1 | each | 85 | 85 | Yes | 85 |
| Sheep Draw | DPC | Drop pipe, submersible cable, safety rope and splices | 435 | per ft | 9.6 | 4176 | Yes | 4176 |
| Sheep Draw | PULL | Pull and haul off what is in the hole | 1 | per well | 680 | 680 | Yes | 680 |
| Sheep Draw | LAB-T | Labor, trailer site | 1 | per well | 1050 | 1050 | Yes | 1050 |
| Sheep Draw | DP-1 | Docking post for trailer, 150 ft cable and plug | 1 | per well | 740 | 740 | Yes | 740 |
| Sheep Draw | BT-24 | 24 ft bottomless steel rim tank, 3 ft | 1 | each | 4900 | 4900 | Yes | 4900 |
| Sheep Draw | FV-2 | High-flow float valve, 2 in. | 1 | each | 165 | 165 | Yes | 165 |
| Sheep Draw |   | Subtotal |   |   |   | 14686 |   | 14686 |
| Cottonwood | DR-12 | Halvorsen DR-12 | 1 | each | 2890 | 2890 | Yes | 2890 |
| Cottonwood | DR-WP | Frost drain port, factory fitted | 1 | each | 85 | 85 | Yes | 85 |
| Cottonwood | DPC | Drop pipe, submersible cable, safety rope and splices | 225 | per ft | 9.6 | 2160 | Yes | 2160 |
| Cottonwood | PULL | Pull and haul off what is in the hole | 1 | per well | 680 | 680 | Yes | 680 |
| Cottonwood | LAB-T | Labor, trailer site | 1 | per well | 1050 | 1050 | Yes | 1050 |
| Cottonwood | DP-1 | Docking post for trailer, 150 ft cable and plug | 1 | per well | 740 | 740 | Yes | 740 |
| Cottonwood |   | Subtotal |   |   |   | 7605 |   | 7605 |
| Calving Ground | DR-18 | Halvorsen DR-18 | 1 | each | 2960 | 2960 | Yes | 2960 |
| Calving Ground | DR-WP | Frost drain port, factory fitted | 1 | each | 85 | 85 | Yes | 85 |
| Calving Ground | DPC | Drop pipe, submersible cable, safety rope and splices | 160 | per ft | 9.6 | 1536 | Yes | 1536 |
| Calving Ground | PULL | Pull and haul off what is in the hole | 1 | per well | 680 | 680 | Yes | 680 |
| Calving Ground | LAB-T | Labor, trailer site | 1 | per well | 1050 | 1050 | Yes | 1050 |
| Calving Ground | DP-1 | Docking post for trailer, 150 ft cable and plug | 1 | per well | 740 | 740 | Yes | 740 |
| Calving Ground | CT-5 | Cistern, buried, 5,000 gal | 1 | each | 8900 | 8900 | Yes | 8900 |
| Calving Ground |   | Subtotal |   |   |   | 15951 |   | 15951 |
| School Section | DR-8 | Halvorsen DR-8 | 1 | each | 2420 | 2420 | Yes | 2420 |
| School Section | DR-WP | Frost drain port, factory fitted | 1 | each | 85 | 85 | Yes | 85 |
| School Section | DPC | Drop pipe, submersible cable, safety rope and splices | 220 | per ft | 9.6 | 2112 | Yes | 2112 |
| School Section | PULL | Pull and haul off what is in the hole | 1 | per well | 680 | 680 | Yes | 680 |
| School Section | PM-2 | Pole mount, holds 2 NF-545 or 2 NF-400 | 1 | each | 2750 | 2750 | Yes | 2750 |
| School Section | SM-545 | Northfork NF-545 module | 2 | each | 236 | 472 | Yes | 472 |
| School Section | DS-9 | Halvorsen DS-9 controller with probe and float switch | 1 | each | 1480 | 1480 | Yes | 1480 |
| School Section | LAB-F | Labor, fixed site | 1 | per well | 2150 | 2150 | Yes | 2150 |
| School Section |   | Subtotal |   |   |   | 12149 |   | 12149 |
| Butte | DR-4 | Halvorsen DR-4 | 1 | each | 2180 | 2180 | Yes | 2180 |
| Butte | DR-WP | Frost drain port, factory fitted | 1 | each | 85 | 85 | Yes | 85 |
| Butte | DPC | Drop pipe, submersible cable, safety rope and splices | 310 | per ft | 9.6 | 2976 | Yes | 2976 |
| Butte | PULL | Pull and haul off what is in the hole | 1 | per well | 680 | 680 | Yes | 680 |
| Butte | PM-2 | Pole mount, holds 2 NF-545 or 2 NF-400 | 1 | each | 2750 | 2750 | Yes | 2750 |
| Butte | SM-545 | Northfork NF-545 module | 2 | each | 236 | 472 | Yes | 472 |
| Butte | DS-9 | Halvorsen DS-9 controller with probe and float switch | 1 | each | 1480 | 1480 | Yes | 1480 |
| Butte | LAB-F | Labor, fixed site | 1 | per well | 2150 | 2150 | Yes | 2150 |
| Butte | BT-30 | 30 ft bottomless steel rim tank, 3 ft | 1 | each | 6300 | 6300 | Yes | 6300 |
| Butte |   | Subtotal |   |   |   | 19073 |   | 19073 |
| Whole job | MOB | Mobilization, over 20 miles | 1 | per job | 1900 | 1900 | Yes | 1900 |
| Whole job |   | Subtotal |   |   |   | 1900 |   | 1900 |
| TOTAL JOB |   |   |   |   |   | 95319 |   | 82919 |

… (11 more rows in the original file)

**Sheet: Other options**

| What we looked at and set aside |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each block changes one thing about the recommended job and reworks the split. This backs up the answers in the letter. |   |   |   |   |   |   |
| 1. Every well with its own outfit, no trailer |   |   |   |   |   |   |
| Code | Item | Qty | Price | Amount | NRD eligible | Eligible |
| TR-6 | Trailer frame, holds 6 NF-545 or 8 NF-400 | -1 | 12400 | -12400 | No | 0 |
| SM-545 | Northfork NF-545 module | -6 | 236 | -1416 | Yes | -1416 |
| DS-20 | Halvorsen DS-20 controller with probe and float switch | -1 | 2390 | -2390 | Yes | -2390 |
| LAB-T | Labor, trailer site | -4 | 1050 | -4200 | Yes | -4200 |
| DP-1 | Docking post for trailer, 150 ft cable and plug | -4 | 740 | -2960 | Yes | -2960 |
| PM-3 | Pole mount, holds 3 NF-545 or 4 NF-400 | 3 | 3150 | 9450 | Yes | 9450 |
| PM-6 | Pole mount, holds 6 NF-545 or 8 NF-400 | 1 | 5450 | 5450 | Yes | 5450 |
| SM-545 | Northfork NF-545 module | 15 | 236 | 3540 | Yes | 3540 |
| DS-20 | Halvorsen DS-20 controller with probe and float switch | 4 | 2390 | 9560 | Yes | 9560 |
| LAB-F | Labor, fixed site | 4 | 2150 | 8600 | Yes | 8600 |
|   | Change to the job |   |   | 13234 |   |   |
|   | Total job would be |   |   | 108553 |   |   |
|   | NRD would pay |   |   | 36000 |   |   |
|   | Charles would pay |   |   | 72553 |   |   |
|   | Over (under) his limit |   |   | 12553 |   |   |
| Three modules each at North Table, Cottonwood and the Calving Ground, six at Sheep Draw (which also means digging poles into caliche at 3 ft). It is what Charles would like best, and it costs more than he has. |   |   |   |   |   |   |
| 2. Calving Ground with its own fixed outfit, trailer for the summer wells only |   |   |   |   |   |   |
| Code | Item | Qty | Price | Amount | NRD eligible | Eligible |
| LAB-T | Labor, trailer site | -1 | 1050 | -1050 | Yes | -1050 |
| DP-1 | Docking post for trailer, 150 ft cable and plug | -1 | 740 | -740 | Yes | -740 |
| PM-3 | Pole mount, holds 3 NF-545 or 4 NF-400 | 1 | 3150 | 3150 | Yes | 3150 |
| SM-545 | Northfork NF-545 module | 3 | 236 | 708 | Yes | 708 |
| DS-20 | Halvorsen DS-20 controller with probe and float switch | 1 | 2390 | 2390 | Yes | 2390 |
| LAB-F | Labor, fixed site | 1 | 2150 | 2150 | Yes | 2150 |
|   | Change to the job |   |   | 6608 |   |   |
|   | Total job would be |   |   | 101927 |   |   |
|   | NRD would pay |   |   | 36000 |   |   |
|   | Charles would pay |   |   | 65927 |   |   |
|   | Over (under) his limit |   |   | 5927 |   |   |
| The first place to put more money if there ever is any. The trailer would then do only the three summer wells and no controller settings would ever change. |   |   |   |   |   |   |
| 3. Calving Ground on the power line |   |   |   |   |   |   |
| Code | Item | Qty | Price | Amount | NRD eligible | Eligible |
| DR-18 | Halvorsen DR-18 | -1 | 2960 | -2960 | Yes | -2960 |
| DR-WP | Frost drain port, factory fitted | -1 | 85 | -85 | Yes | -85 |
| LAB-T | Labor, trailer site | -1 | 1050 | -1050 | Yes | -1050 |
| DP-1 | Docking post for trailer, 150 ft cable and plug | -1 | 740 | -740 | Yes | -740 |
| CT-5 | Cistern, buried, 5,000 gal | -1 | 8900 | -8900 | Yes | -8900 |
| AC-1 | AC submersible, 1 hp, with panel and controls | 1 | 4600 | 4600 | Yes | 4600 |
| LAB-AC | Labor, line power site | 1 | 1650 | 1650 | Yes | 1650 |
| LINE | Line extension contribution, estimate TC-26-0417 | 1 | 21400 | 21400 | No | 0 |
|   | Change to the job |   |   | 13915 |   |   |
|   | Total job would be |   |   | 109234 |   |   |
|   | NRD would pay |   |   | 36000 |   |   |
|   | Charles would pay |   |   | 73234 |   |   |
|   | Over (under) his limit |   |   | 13234 |   |   |
| On top of this: \$41.00 a month for 60 months, \$2,460, used or not. Line-powered wells need one day of storage, so the new cistern comes out. The line charge is not cost-share eligible. 20 to 26 weeks from signing, so September or October at best if signed this month. |   |   |   |   |   |   |
| 4. Batteries at Butte instead of the second tank |   |   |   |   |   |   |
| Code | Item | Qty | Price | Amount | NRD eligible | Eligible |
| BT-30 | 30 ft bottomless steel rim tank, 3 ft | -1 | 6300 | -6300 | Yes | -6300 |
| BK-10 | Battery night-run kit, 10 kWh, for DS-20 | 1 | 11900 | 11900 | Yes | 11900 |
| DS-9 | Halvorsen DS-9 controller with probe and float switch | -1 | 1480 | -1480 | Yes | -1480 |
| DS-20 | Halvorsen DS-20 controller with probe and float switch | 1 | 2390 | 2390 | Yes | 2390 |
| SM-545 | Northfork NF-545 module | 1 | 236 | 236 | Yes | 236 |
| PM-2 | Pole mount, holds 2 NF-545 or 2 NF-400 | -1 | 2750 | -2750 | Yes | -2750 |
| PM-3 | Pole mount, holds 3 NF-545 or 4 NF-400 | 1 | 3150 | 3150 | Yes | 3150 |
|   | Change to the job |   |   | 7146 |   |   |

… (25 more rows in the original file)

**Sheet: 180 pairs**

| If the A herd goes to 180 pairs |   |   |   |   |   |
|---|---|---|---|---|---|
| The B herd stays at 95. Only wells the A herd uses change. Same trailer, same dates. |   |   |   |   |   |
| A herd, pairs | 180 |   |   |   |   |
|   | North Table | Sheep Draw | Cottonwood | Calving Ground | How it is figured |
| Highest need, gal/day | 4860 | 4860 | 4860 | 5500 |   |
| Well and pump make, worst month at that rate, gal/day | 4896 | 4896 | 4176 | 5996.38 | At the 10 gpm setting. Sheep Draw in August is covered by taking the limit off (11.9 gpm) |
| Does the pump keep up? | Yes | Yes | No | Yes |   |
| Shortage for the stay, gal | 0 | 0 | 19656 | 0 | Cottonwood: 29 days in August and 15 in September at 27 gal |
| Storage needed, gal | 14580 | 14580 | 34236 | 16500 |   |
| Storage as built, gal | 12300 | 12800 | 12300 | 15000 |   |
| Short of storage, gal | 2280 | 1780 | 21936 | 1500 |   |
| Most A pairs as built, by pump | 181 | 181 | 154 | 204 |   |
| Most A pairs as built, by storage | 151 | 158 | 151 | 155 | The job as built carries the smallest number in these two rows |
| Most pairs the job carries as built | 151 |   |   |   |   |
| What it would take later, at today's prices |   |   |   |   |   |
| Where | Code | Qty | Price | Amount | Why |
| North Table | BT-24 | 1 | 4900 | 4900 | Second tank |
| Sheep Draw | BT-24 | 1 | 4900 | 4900 | Third tank. Or put the 30 ft in now for \$1,400 more |
| Calving Ground | TT-12 | 2 | 2250 | 4500 | Two more tire tanks |
| Cottonwood | PM-3 | 1 | 3150 | 3150 | Its own array: the trailer cannot get there early enough to fill this much storage |
| Cottonwood | SM-545 | 3 | 236 | 708 |   |
| Cottonwood | DS-20 | 1 | 2390 | 2390 |   |
| Cottonwood | LAB-F | 1 | 2150 | 2150 |   |
| Cottonwood | BT-30 | 2 | 6300 | 12600 | The well gives 10 gpm and no more, so the rest has to be stored |
| Tanks, not counting Cottonwood |   |   |   | 14300 |   |
| Cottonwood |   |   |   | 20998 |   |
| All together |   |   |   | 35298 |   |
| All of this would be on Charles. This job uses up the District's \$36,000 for five years. The cheap way around Cottonwood is to run the extra pairs somewhere else for those 49 days, if NRCS will agree. |   |   |   |   |   |

**Sheet: Notes**

| Assumptions, open items and sources |   |
|---|---|
| To settle before ordering |   |
| 1 | Sheep Draw, old steel tank. The field sheet says 20 ft across, 2 ft deep and 4,900 gal usable. That size holds 4,700 to the brim. The design needs 4,250 from it. If it holds less, use the 30 ft new tank: \$1,400 more, and Charles goes over \$60,000 (Other options, block 6). |
| 2 | Controller current. Two strings of NF-545 come to 27.8 A against the DS-20 limit of 30 A. These modules pick up light on the back, and over snow that can add several percent. Ask Halvorsen whether the 30 A is a nameplate figure. If not, eight NF-400 in two strings of four fit the same trailer … |
| 3 | Tank floats. Each controller comes with one float switch. The tanks at North Table (2,600 ft) and Sheep Draw (1,400 ft) are a long way from the controller and the price book has no float wire. Assumed here: those two run out their overflow when full, as under the engine or windmill, under 1,000 … |
| 4 | School Section. If this is leased state school land, the lessor may have to approve a pole mount. Ask Charles. |
| 5 | Delivery. The price book gives no lead time on the TR-6 trailer frame. It has to be at North Table by May 14. |
| 6 | The job leaves \$681 of Charles's money for surprises. |
| Assumptions |   |
| 1 | Charles has drawn nothing from this NRD program in the last five years. |
| 2 | Docking posts, mobilization, pulling old equipment, drain ports and storage count as eligible. If the docking posts do not, the NRD share does not change. |
| 3 | Tilts. One tilt per stop, so Charles handles it once per move. Calving Ground is at 60 all winter: best for December, sheds snow, and still passes March and April. |
| 4 | The trailer is moved in the evening after a full day's pumping, so the next morning is a full day at the new well. All tanks start dry in the Daily sheet, even where water would be left from the last time. |
| 5 | Record cold of -40 F is used for string voltage, not the -21 F average low, because the bulletin says any voltage over the limit destroys the controller. |
| 6 | Friction figured with Hazen-Williams, C = 150, with the pipe sizes on the field sheets. Fittings and the check valve not added; they are a foot or two at these flows. |
| 7 | Evaporation and spill are not in the NRD rates, so they are not in the base case. Set Evaporation on Inputs to 0.25 and North Table runs about 180 gal short at the end of June 21, roughly the last hour's drinking before the cattle leave. Everything else stays in the black; Butte ends July 27 with … |
| 8 | Frost drain ports let the line above the port run back down the well each time the pump stops. At North Table that is up to 200 gal of line, and the spare covers it. |
| 9 | New tank at Sheep Draw is 3 ft deep and the old one 2 ft. A float valve between them lets the new one fill to the top without running over the old one. |
| 10 | Charles builds his own cattle panels around the trailer parking spots and pole mounts. Not in the price. |
| Pumps that came up short |   |
| 1 | Cottonwood, DR-8: 8.0 gpm makes about 3,700 gal/day in August and 3,300 in September against 4,050. |
| 2 | Calving Ground, DR-12: 12.4 gpm makes 4,732 gal/day at best in March against 4,900. Close, but short, so DR-18. |
| 3 | School Section, DR-4: about 2,100 gal/day in June against 2,565. |
| 4 | Sheep Draw with three modules instead of six: about 3,800 gal/day in July against 4,050. Sheep Draw sets the size of the trailer. |
| 5 | Butte, anything bigger than DR-4: the well will not give it more than 3.5 gpm. |
| First season |   |
| 1 | By April 20: application to the NRD (due April 30, acted on within 7 days). Nothing starts before approval. |
| 2 | By May 14: North Table and School Section pumps set, trailer running at North Table. Three days of pumping before turnout on May 18. |
| 3 | By June 14: Butte pump, array and second tank. It must be pumping by June 26 at the very latest to be full enough on July 10. |
| 4 | By June 18: Sheep Draw pump, docking post and new tank. |
| 5 | By July 30: Cottonwood pump and docking post, parked 120 ft east of the well. |
| 6 | August: Calving Ground cistern, pump and docking post. Needed by October 19, but finishing early gets the inspection done and the NRD money paid sooner. |
| Sources |   |
| 1 | Field sheets, Job 26-031, April 6 to 8, 2026. Grazing plan 2026-27. C. Howell emails, March 30 and April 9, 2026. Program sheet SW-4, adopted November 18, 2025. Halvorsen Bulletin DR-410 rev F. Northfork NF-25-11. Stock water price book 2026. Sun hours Hemingford, pulled January 19, 2026. … |
| 2 | Grazing plan says the calves are weaned October 19 (A) and October 11 (B), so cows are counted as bred cows from those days. The rate switches back to pairs on March 1. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Yellow cells with blue type are typed in from the folder. All other cells in this workbook are formulas. Change a yellow cell and everything follows. |   |   |   |   |   |   |
| Herds and dates |   |   |   |   |   |   |
| Item | Value |   |   |   |   | Where it comes from |
| A herd, cows with calves at side | 150 |   |   |   |   | Grazing plan, Herds |
| B herd, first- and second-calf cows with calves | 95 |   |   |   |   | Grazing plan, Herds |
| All cows together, winter and calving | 245 |   |   |   |   | Grazing plan shows 245 |
| A herd weaned (counted as bred cows from this day) | 2026-10-19 |   |   |   |   | Grazing plan, Herds note |
| B herd weaned | 2026-10-11 |   |   |   |   | Grazing plan, Herds note |
| First day of calving (every cow counted as a pair from here) | 2027-03-01 |   |   |   |   | Grazing plan; SW-4 section 2 |
| NRD program SW-4 |   |   |   |   |   |   |
| Cow with calf, gal/day, June 1 to Sept 15 | 27 |   |   |   |   | SW-4 section 2 |
| Cow with calf, gal/day, rest of year | 20 |   |   |   |   | SW-4 section 2 |
| Bred or dry cow, gal/day, June 1 to Sept 15 | 18 |   |   |   |   | SW-4 section 2 |
| Bred or dry cow, gal/day, rest of year | 12 |   |   |   |   | SW-4 section 2 |
| Days of storage, solar well | 3 |   |   |   |   | SW-4 section 4 |
| NRD share of eligible cost | 0.5 |   |   |   |   | SW-4 section 1 |
| NRD cap, each operator, any five years | 36000 |   |   |   |   | SW-4 section 1. Assumes Charles has drawn nothing in the last five years |
| Charles's own money, most he can put in | 60000 |   |   |   |   | C. Howell email, April 9, 2026 |
| Pump and array rules |   |   |   |   |   |   |
| Watts at the pump, share of array nameplate | 0.8 |   |   |   |   | Bulletin DR-410 section 3 |
| Array at least this many times full-speed watts ... | 1.5 |   |   |   |   | Bulletin DR-410 section 3 |
| ... earns this multiplier on daily gallons | 1.2 |   |   |   |   | Bulletin DR-410 section 3 |
| Least water over the pump inlet, ft | 5 |   |   |   |   | Bulletin DR-410 section 5 |
| Pipe roughness C, Hazen-Williams | 150 |   |   |   |   | Assumed. Normal figure for poly pipe |
| Evaporation from open tanks, inches a day | 0 |   |   |   |   | SW-4 rates leave evaporation out, so 0 here. Try 0.25 to see a hot dry spell; see Notes |
| Temperatures for string voltage |   |   |   |   |   |   |
| Coldest on record, F | -40 |   |   |   |   | Weather notes. Used for voltage because too much voltage ruins the controller |
| Average of each year's lowest, F | -21 |   |   |   |   | Weather notes. Shown for comparison |
| Average of each year's highest, F | 100 |   |   |   |   | Weather notes |
| Modules (Northfork data sheet NF-25-11) |   |   |   |   |   |   |
| Module | Watts | Voc, V | Vmp, V | Isc, A |   | Note |
| NF-545 | 545 | 49.6 | 41.6 | 13.9 |   | Bifacial. No credit taken for the back side |
| NF-400 | 400 | 37.1 | 31 | 13.7 |   | Glass and backsheet |
| Voc change per deg C | -0.0027 |   |   |   |   | Both modules |
| Vmp change per deg C | -0.0032 |   |   |   |   | Both modules |
| Nominal operating cell temperature, C | 45 |   |   |   |   | Both modules |
| Hot cell temperature at full sun, C | 69.0278 |   |   |   |   | Air temperature plus the NOCT rise scaled to 1,000 W/m2 |
| Controllers (Bulletin DR-410 section 2) |   |   |   |   |   |   |
| Controller | Max volts | Full speed from, V | Full speed to, V | Max Isc, A | Max motor W | Note |
| DS-9 | 150 | 60 | 130 | 16 | 900 | DR-4 and DR-8 only |
| DS-20 | 200 | 100 | 170 | 30 | 1900 | All pumps. Carries a code for each pump model |
| Peak sun hours per day (Sun hours Hemingford.csv) |   |   |   |   |   |   |
| Month no. | 15 | 30 | 45 | 60 | Tracker |   |
| 1 | 3.1 | 3.8 | 4.4 | 4.7 | 5.5 | Jan |
| 2 | 3.9 | 4.5 | 5 | 5.1 | 6.1 | Feb |
| 3 | 4.9 | 5.2 | 5.3 | 5.2 | 6.5 | Mar |
| 4 | 5.5 | 5.6 | 5.3 | 4.8 | 7.1 | Apr |
| 5 | 6.1 | 5.8 | 5.4 | 4.7 | 7.8 | May |
| 6 | 6.8 | 6.4 | 5.8 | 5 | 8.9 | Jun |
| 7 | 6.9 | 6.6 | 6 | 5.2 | 9.1 | Jul |
| 8 | 6.4 | 6.3 | 5.9 | 5.2 | 8.3 | Aug |
| 9 | 5.5 | 5.8 | 5.7 | 5.4 | 7.4 | Sep |
| 10 | 4.4 | 4.9 | 5.3 | 5.3 | 6.5 | Oct |
| 11 | 3.2 | 3.9 | 4.4 | 4.6 | 5.5 | Nov |
| 12 | 2.7 | 3.5 | 4 | 4.3 | 5 | Dec |

**Sheet: Water need**

| Water need, pasture by pasture |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grazing plan dates with the NRD design rates. Cattle move first thing in the morning of the first day in; both end days count. |   |   |   |   |   |   |   |   |   |   |   |
| Herd | Where | First day in | Last day in | Days | Head | Entry day, gal/head | Highest, gal/head | Entry day, gal/day | Highest, gal/day | Whole stay, gal | Note |
| A | Creek meadow | 2026-05-06 | 2026-05-17 | 12 | 150 | other water | other water | other water | other water | other water | Start of the sheet, before turnout |
| A | North Table | 2026-05-18 | 2026-06-21 | 35 | 150 | 20 | 27 | 3000 | 4050 | 127050 |   |
| A | Sheep Draw | 2026-06-22 | 2026-08-02 | 42 | 150 | 27 | 27 | 4050 | 4050 | 170100 |   |
| A | Cottonwood | 2026-08-03 | 2026-09-20 | 49 | 150 | 27 | 27 | 4050 | 4050 | 193200 | Rate drops to 20 on Sept 16 |
| A | North Table | 2026-09-21 | 2026-10-18 | 28 | 150 | 20 | 20 | 3000 | 3000 | 84000 | Second time over |
| A | Dahl stalks | 2026-10-19 | 2026-11-22 | 35 | 150 | other water | other water | other water | other water | other water | Dahl's hydrant, not one of the six |
| A | Calving Ground | 2026-11-23 | 2027-05-05 | 164 | 150 | 12 | 20 | 1800 | 3000 | 374400 | 12 gal until Feb 28, 20 from Mar 1 |
| A | Creek meadow | 2027-05-06 | 2027-05-17 | 12 | 150 | other water | other water | other water | other water | other water | Creek |
| B | Creek meadow | 2026-05-06 | 2026-05-17 | 12 | 95 | other water | other water | other water | other water | other water | Start of the sheet, before turnout |
| B | School Section | 2026-05-18 | 2026-07-09 | 53 | 95 | 20 | 27 | 1900 | 2565 | 126635 |   |
| B | Butte | 2026-07-10 | 2026-07-27 | 18 | 95 | 27 | 27 | 2565 | 2565 | 46170 | 18 days, range plan limit |
| B | School Section | 2026-07-28 | 2026-10-10 | 75 | 95 | 27 | 27 | 2565 | 2565 | 175750 |   |
| B | Creek meadow | 2026-10-11 | 2026-11-22 | 43 | 95 | other water | other water | other water | other water | other water | Creek |
| B | Calving Ground | 2026-11-23 | 2027-05-05 | 164 | 95 | 12 | 20 | 1140 | 1900 | 237120 | With A herd |
| B | Creek meadow | 2027-05-06 | 2027-05-17 | 12 | 95 | other water | other water | other water | other water | other water | Creek |
| The plan lists A + B together at the Calving Ground and the Creek meadow. They are split by herd here so each head is counted once; at the Calving Ground add the two lines: 2,940 gal/day from Nov 23 and 4,900 from March 1. Heifers and bulls stay on the house well and are not in this job. |   |   |   |   |   |   |   |   |   |   |   |
| The range plan repeats the same pastures and dates each year through 2029, so this year stands for every year. |   |   |   |   |   |   |   |   |   |   |   |

… (4 more sheets in the original file: Well tests, Pump tables, Price book, Daily)

## Howell solar wells - letter to Charles.docx

[Open the file](output/Howell%20solar%20wells%20-%20letter%20to%20Charles.docx) · Word document, 43 KB

**Tableland Well & Windmill Co.**

Hemingford, Nebraska Job 26-031 April 15, 2026

Charles Howell  
Howell Land & Cattle

**Solar on your six stock wells**

Charles,

Yes, solar will work on all six wells, and it comes in under your \$60,000 without leaving any of them off. The whole job is **\$95,319**. The NRD pays **\$36,000** and you pay **\$59,319**.

We recommend one solar trailer and two outfits that stay put. The trailer runs the three summer wells for the A herd, then spends the winter at the calving ground. School Section and Butte each get their own panels on a pole. Every well gets a new pump, and three wells get more storage. Your grazing dates do not change.

#### What goes where, and what it costs

| **Where**                      | **New pump** | **Panels**                              | **Storage**                                       | **Cost**     |
|--------------------------------|--------------|-----------------------------------------|---------------------------------------------------|--------------|
| North Table                    | DR-12        | Trailer                                 | 30 ft tank you have                               | \$7,749      |
| Sheep Draw                     | DR-12        | Trailer                                 | Old 20 ft tank plus a new 24 ft                   | \$14,686     |
| Cottonwood                     | DR-12        | Trailer, parked 120 ft east of the well | 30 ft tank you have                               | \$7,605      |
| Calving Ground                 | DR-18        | Trailer                                 | What you have plus a new 5,000 gal buried cistern | \$15,951     |
| School Section                 | DR-8         | Two on a pole, set at 30 degrees        | 24 ft tank you have                               | \$12,149     |
| Butte                          | DR-4         | Two on a pole, set at 15 degrees        | 30 ft tank you have plus a second 30 ft           | \$19,073     |
| Trailer                        |              | Frame, six panels and the controller    |                                                   | \$16,206     |
| Getting the crew and rig there |              |                                         |                                                   | \$1,900      |
| **Whole job**                  |              |                                         |                                                   | **\$95,319** |
| **NRD pays**                   |              |                                         |                                                   | **\$36,000** |
| **You pay**                    |              |                                         |                                                   | **\$59,319** |

The NRD pays half of what is eligible, up to \$36,000 in any five years. The trailer frame is not eligible. The other \$82,919 is, and half of that is more than \$36,000, so you get the most they give. It also means anything added from here is all yours, and you have \$681 left for surprises. The District pays after the work is inspected and the bills are paid, so your bank will be carrying that \$36,000 until then.

#### Why we did it this way

**One trailer, because the A herd is only in one place at a time.** You told us you would like an outfit at every well. Priced out, that puts your share at \$72,553, which is \$12,553 more than you have. If you ever find more money, the calving ground is the first place to spend it. Its own outfit there would add \$6,608.

**Its own outfit at Butte,** because the B herd is there while the trailer is busy at Sheep Draw. Butte also needs about two weeks of pumping before the cattle come.

**Three days of water in every tank.** The NRD asks for it, and it matches the longest dark spell we have had in summer in ten years. It is what carries you through cloudy days and through the days the trailer is gone.

#### Where the trailer is, every year

| **Move it the evening of** | **From and to**               | **Miles** | **Set the panels at** | **Cattle come in** | **Change the controller?** |
|----------------------------|-------------------------------|-----------|-----------------------|--------------------|----------------------------|
| June 18                    | North Table to Sheep Draw     | 5.2       | 15 degrees            | June 22            | No                         |
| July 30                    | Sheep Draw to Cottonwood      | 3.4       | 30 degrees            | August 3           | No                         |
| September 17               | Cottonwood to North Table     | 3.5       | 30 degrees            | September 21       | No                         |
| October 19                 | North Table to Calving Ground | 3.9       | 60 degrees            | November 23        | Yes: DR-18, no flow limit  |
| May 6                      | Calving Ground to North Table | 3.9       | 15 degrees            | May 18             | Yes: DR-12, limit 10 gpm   |

This year it starts at North Table, set at 15 degrees and running by the morning of May 15. Through the winter it does not move at all.

You wanted it to go when the cattle go. In October and May it leaves the day the cattle do. The three summer moves have to be three days ahead of them. The new tank has to be full when they walk in, and the old tank will carry them three days without the trailer. In June and July a day early means the old tank runs dry, and a day late means the new one is not full.

#### What you will have to do

- **Move the trailer five times a year,** about 20 miles in all. Let the tank fill to the top before you unhook. Put the outriggers and anchors down, face it south, set the tilt, plug in, and see water at the tank before you leave. If you cannot go in the evening, be pumping by 10 the next morning. If three dark days are in the forecast, call us before you unhook.

- **Change the controller twice a year,** going into the calving ground and coming out. It has to be told which pump it is running. The wrong setting can stall a pump or run it too fast. Have us show you at start-up.

- **Turn Butte on by June 15.** Both tanks have to be full by July 10. Shut it off when the cattle leave July 27. School Section goes on May 15 and off October 10. Neither one needs its tilt changed.

- **Look at the water.** Every day at the calving ground, every second day elsewhere. You have five days of water there until March 1 and three days after that, so a pump that quits has to be caught early. When a tank is full and there are no cattle on it, switch the controller off.

- **Keep cattle off it.** Put stock panels around the trailer and the poles. That is not in our price.

- **Keep it clean and tied down.** Wipe off dust and snow. Check the anchors after a big wind.

- **Keep it going ten years.** You agree to that when you take the NRD money. The pumps and controllers carry a five-year warranty and the panels twelve. After that, repairs are yours. Save every bill.

#### Your questions

**Is 15 gallons a head still right?** Not for summer. The NRD figures 27 gallons a day for a cow with a calf from June 1 to September 15, 20 the rest of the year, and 12 for a bred cow in winter. At 15 gallons we would be a little over halfway there in July. We used the NRD numbers.

**Are batteries the answer at Butte?** No. The trouble is the well, not the night. It held 3.5 gallons a minute in Jeffrey's test and sucked air at 5. The herd needs 2,565 gallons a day and a summer day's pumping gives about 1,740. Over 18 days you come up about 14,900 gallons short, which is the hauling you have been doing. Pumping all night might cover it on paper, but batteries and what goes with them cost about \$7,100 more than a tank, they wear out, and nobody has tested that well around the clock. A second 30 ft tank, filled in June, covers the whole shortage and still leaves three days.

**Do I want trackers?** No. The fellow is about right that you get a third more in summer, but only about a sixth more in December. They cost \$5,500 more per well than a pole, the NRD will not pay on them, and they lie flat when it blows over 40. At Butte you would still come up short. More plain panels at \$236 each are a better buy.

**Should I put the calving ground on the power line and be done?** No. It would cost \$13,915 more than solar there, plus \$41 a month for five years whether you use it or not. Your share would be \$73,234, because the NRD does not pay on the line. It is also 20 to 26 weeks out. The calving ground worried us too, so the pump there makes at least 5,400 gallons on an average December day, when 245 bred cows need 2,940. From March 1 we count every cow as a pair at 4,900, and it still makes about 6,000 or better. The longest heavy overcast in ten winters was four days. Your five days of water covers that before March. After March 1 you have three, plus what the six panels make under cloud, so watch it then.

**Will I still be chopping ice?** A lot less, but not never. The cisterns and the line are underground and will not freeze, and the pump drains itself below frost. The water comes to the tire tanks from the ground, and 245 cows keep it moving. On the worst mornings you will still have a skin to break on the tire tanks.

**Will it carry 180 pairs in 2027?** Not as built. It carries 151. The pumps at North Table, Sheep Draw and the calving ground can keep up, but the tanks are too small, and more tanks would be about \$14,300. Cottonwood is the hard one. That well gives 10 gallons a minute and no more, and 30 more pairs would take about \$21,000 in tanks and panels. The cheap way is to run the extra pairs somewhere else from August 3 to September 20, if the range plan allows it. Your NRD money will be used up for five years, so this would all be yours. If you already know you are going to 180, a 30 ft tank at Sheep Draw now instead of the 24 ft costs \$1,400 more and saves buying another later. It puts you \$719 over your limit, so we left it out.

**Will North Table and School Section be ready May 18?** Yes, if the application goes in right away. We cannot start until the NRD approves it, and we need both wells pumping by the morning of May 15 to have three days of water ahead of the cattle.

**What do I leave off?** Nothing, at this price. If something we find down a hole pushes it past \$60,000, Butte is the one to put off. It is \$19,073 for 18 days a year. You would be hauling there as you do now until it was done.

#### What happens next

- Get your application to Brittany Drummond by **Monday, April 20**. The deadline is April 30 and she has 7 days to act, so waiting until then would leave us about a week before May 15. Send this letter, our workbook with the itemized cost, and your grazing plan.

- Before we order, we will measure the old steel tank at Sheep Draw. It has to hold 4,250 gallons and our field sheet does not settle it. If it will not, that well needs the 30 ft tank and we will bring you the \$1,400 question first.

- Tell us two things: whether you have had any money from this NRD program in the last five years, and whether School Section is leased from the state. If it is, they may want a say before we set a pole.

- After North Table and School Section we do Butte by June 14, Sheep Draw by June 18 and Cottonwood by July 30. The calving ground is last, in August, well ahead of the cattle.

#### Design figures for the NRD (program sheet SW-4)

|                                  | **North Table** | **Sheep Draw**  | **Cottonwood**  | **Calving Gr.** | **School Sec.** | **Butte**       |
|----------------------------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| Pump and controller              | DR-12, DS-20    | DR-12, DS-20    | DR-12, DS-20    | DR-18, DS-20    | DR-8, DS-9      | DR-4, DS-9      |
| Design flow / held in test, gpm  | 10 / 14         | 10 / 13         | 10 / 10         | 17.7 / 18       | 8 / 12          | 3.5 / 3.5       |
| Pumping level / total head, ft   | 197 / 322       | 378 / 451       | 192 / 205       | 118 / 147       | 180 / 208       | 271 / 292       |
| Array, watts (545 W modules)     | 3,270           | 3,270           | 3,270           | 3,270           | 1,090           | 1,090           |
| Strings                          | 2 of 3          | 2 of 3          | 2 of 3          | 2 of 3          | 1 of 2          | 1 of 2          |
| Tilt, degrees                    | 15, fall 30     | 15              | 30              | 60              | 30              | 15              |
| Highest need, gal/day            | 4,050           | 4,050           | 4,050           | 4,900           | 2,565           | 2,565           |
| Makes in tightest month, gal/day | 4,896 Jun       | 4,608 Aug       | 4,176 Sep       | 5,996 May       | 3,334 Sep       | 1,739 Jul       |
| Storage needed / provided, gal   | 12,150 / 12,300 | 12,150 / 12,800 | 12,150 / 12,300 | 14,700 / 15,000 | 7,695 / 7,900   | 22,567 / 24,600 |

One trailer unit (3,270 W array and DS-20) serves the first four wells. At Butte the 14,872 gallon shortage is added to three days of storage and filled before July 10. The day-by-day schedule and the working behind every number are in the workbook.

#### Itemized cost

|                                          | **North Table** | **Sheep Draw** | **Cottonwood** | **Calving Gr.** | **School Sec.** | **Butte**    | **Trailer**  |
|------------------------------------------|-----------------|----------------|----------------|-----------------|-----------------|--------------|--------------|
| Pump                                     | \$2,890         | \$2,890        | \$2,890        | \$2,960         | \$2,420         | \$2,180      | \-           |
| Frost drain port                         | \$85            | \$85           | \$85           | \$85            | \$85            | \$85         | \-           |
| Drop pipe, cable and rope, \$9.60 a foot | \$2,304         | \$4,176        | \$2,160        | \$1,536         | \$2,112         | \$2,976      | \-           |
| Pull what is in the hole                 | \$680           | \$680          | \$680          | \$680           | \$680           | \$680        | \-           |
| Labor                                    | \$1,050         | \$1,050        | \$1,050        | \$1,050         | \$2,150         | \$2,150      | \-           |
| Docking post or pole mount               | \$740           | \$740          | \$740          | \$740           | \$2,750         | \$2,750      | \-           |
| Trailer frame (not eligible)             | \-              | \-             | \-             | \-              | \-              | \-           | \$12,400     |
| Panels                                   | \-              | \-             | \-             | \-              | \$472           | \$472        | \$1,416      |
| Controller                               | \-              | \-             | \-             | \-              | \$1,480         | \$1,480      | \$2,390      |
| Storage and float valve                  | \-              | \$5,065        | \-             | \$8,900         | \-              | \$6,300      | \-           |
| **Total**                                | **\$7,749**     | **\$14,686**   | **\$7,605**    | **\$15,951**    | **\$12,149**    | **\$19,073** | **\$16,206** |

Add \$1,900 mobilization for the whole job: \$95,319. Less the \$12,400 trailer frame, eligible cost is \$82,919. Breakers, grounding and wire size are being worked out separately from this design.

For Tableland Well & Windmill Co. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
