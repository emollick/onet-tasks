# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Elk\_Saddle\_catalyst\_calcs.xlsx

[Open the file](output/Elk_Saddle_catalyst_calcs.xlsx) · Excel workbook, 143 KB

**Sheet: Start here**

| Elk Saddle nitrate pilot: catalyst sizing workbook |   |   |
|---|---|---|
| Goes with the design report. Live formulas throughout: change a yellow cell on Inputs and everything moves. |   |   |
| With the current inputs |   | Unit |
| Flow entered | 15 | gpm |
| Palladium charged | 50 | troy oz |
| Average Pd on the bead | 0.1392 | wt% |
| Most flow that holds the aim in the hardest month | 15.6453 | gpm |
| Highest monthly total inorganic nitrogen out | 5.2841 | mg/L (limit 6.0) |
| Highest monthly ammonia out | 3.3899 | mg/L (limit 3.6) |
| Least hydrogen left at the outlet | 0.3738 | mmol/L |
| Pd inside the metal layer | 0.4677 | wt% (limit 0.80) |
| Water treated over the season | 3.2832 | million gal |
| Nitrogen removed over the season | 630.661 | lb |
| VERDICT | WORKS ALL SEASON |   |
| Sheet | What is on it |   |
| Inputs | Every number you might want to change, with its source |   |
| Season | November to March: outlet at your flow, and the most flow each month can take |   |
| Ounces | What 40 to 120 oz would do in February |   |
| Options | Other particle sizes, depths, beads, and the October draft |   |
| What if | Sensitivities, good luck and bad luck |   |
| Hydrogen | Saturator pressure, blast-round water, bleach volume, acceptance test numbers |   |
| Batch fits | 36 batch runs fitted; activation energy; adit water penalty |   |
| In ratio | Indium per surface Pd, and ammonia against particle size |   |
| Bead model | How much of the metal is used, checked against basket and column runs on adit water |   |
| Columns | Columns A, B and C; aging; the sulfide estimate |   |
| Water | Monthly means and the yearly rise |   |
| TEM sizes / Batch data / Adit weekly | The raw data the fits read |   |
| Not proven by data in the folder |   |   |
| •  6 nm particles at In:Pd 0.076 have not been made or run. The rate comes from the curve on In ratio. |   |   |
| •  Guard bed removal (95%) is a design target. No guard has been tested. |   |   |
| •  Nitrate is assumed to keep rising 1 mg/L a year. |   |   |
| •  Rate is taken as independent of hydrogen while some hydrogen is left. No run tested this. |   |   |
| •  Chloride runs a little higher in February than in the tote water used for the adit-water factor. No correction made. |   |   |

**Sheet: Inputs**

| Inputs: change the yellow cells |   |   |   |
|---|---|---|---|
| Blue = typed in. Black = calculated. Everything else in the book follows from this sheet. |   |   |   |
| Design | Value | Unit | Where it comes from |
| Flow | 15 | gpm | Skid range 12 to 35. Walter asked for 30. |
| Palladium charged at the coater | 50 | troy oz | Set aside by Ed, 8 Dec 2026 |
| Colloid mean size | 6 | nm | Bannock grade C60. Grades are 3.0, 4.5, 6.0, 8.0. |
| In:Pd | 0.076 | atomic | In per total Pd. See sheet In ratio. |
| Metal depth | 100 | µm | EG-100. Options 50, 100, 200. |
| S-150 pressure | 90 | psig | Factory setpoint is 45. Can be run to 90. |
| Sulfide the guard bed takes out | 0.95 | share | ASSUMED, to be proven at the portal this winter |
| Total inorganic nitrogen to aim for | 5.5 | mg/L | Limit is 6.0. The 0.5 is working room. |
| Nitrate rise per year since winter 2025-26 | 1 | mg/L per yr | Measured rise is on sheet Water. ASSUMED to carry on for two more winters. |
| Rate multiplier (for what-ifs) | 1 | x | 1.0 = as fitted |
| Permit, Outfall 002, monthly averages |   |   |   |
| Total inorganic nitrogen | 6 | mg/L | Permit MT0099817 Part I.B |
| Ammonia, 1 Nov to 30 Apr | 3.6 | mg/L | Same |
| Skid and beads |   |   |   |
| Vessel inside diameter | 30 | in | PS-07-DS-001 rev 2 |
| Bed depth, each of two vessels | 60 | in | Must be filled to depth |
| Bed volume, both vessels | 1390 | L |   |
| Packed density | 0.75 | kg/L | S-18, Bannock CS-14 |
| Bead density | 1.21 | g/mL | S-18 |
| Bead diameter | 1800 | µm | S-18 |
| Beads to fill both vessels | 1042.5 | kg dry |   |
| Release and retain samples | 7.5 | kg dry | ASSUMED |
| Lot size | 1050 | kg dry | Bannock lot range 250 to 1,400 kg |
| Pd charged that ends up on the beads | 0.94 | share | Bannock CS-14 section 6. The other 6% comes back as filter cake. |
| Size spread of Bannock colloid | 0.15 | sd/mean | Bannock CS-14 section 3 |
| Surface worn off in the first season | 8 | µm | Bannock: 8, range 5 to 10, mostly in the first month |
| Pd limit inside the metal layer | 0.8 | wt% | Bannock CS-14 section 4 |
| Shallowest layer Bannock may deliver | 15 | µm less | EG-50 and EG-100 are ± 15; EG-200 is ± 30 (doubled in the formula) |
| Hydrogen |   |   |   |
| Air pressure at the portal | 12.1 | psia | Skid data sheet |
| Hydrogen in the gas | 0.98 | share | Skid data sheet |
| Saturation leaving S-150 | 0.9 | share | Factory test, 10 to 35 gpm |
| Money |   |   |   |
| Palladium | 1145 | \$/oz | Ed, 8 Dec 2026 |
| S-18 beads | 38 | \$/kg | Bannock CS-14 |
| Toll | 46 | \$/kg | Bannock CS-14 |
| Spare bare S-18 for topping up | 50 | kg | ASSUMED. Covers bed settling and wear. |
| Customer activity test | 650 | \$ | Bannock CS-14 |
| Cash cost of the lot (no metal) | 90750 | \$ | C60 carries no surcharge |
| Value of palladium tied up | 57250 | \$ | Most comes back when the beads are spent |

**Sheet: Season**

| The season, month by month, 1 November 2027 to 31 March 2028 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each column is the END of that month: worst day for aging, wear and sulfide. Water = monthly mean of winter 2025-26 plus the yearly rise (sheet Water). |   |   |   |   |   |   |
| Month | November 2027 | December 2027 | January 2028 | February 2028 | March 2028 |   |
| Palladium charged (oz) | 50 | 50 | 50 | 50 | 50 |   |
| Colloid mean size (nm) | 6 | 6 | 6 | 6 | 6 |   |
| In:Pd (atomic) | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 |   |
| Metal depth (µm) | 100 | 100 | 100 | 100 | 100 |   |
| Bead diameter (µm) | 1800 | 1800 | 1800 | 1800 | 1800 |   |
| Bead density (g/mL) | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 |   |
| Packed density (kg/L) | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 |   |
| Days on line | 30 | 61 | 92 | 121 | 152 |   |
| Water temperature (°C) | 8.475 | 6.8 | 5.2 | 4.825 | 5.35 |   |
| Nitrate-N in (mg/L) | 22.125 | 24.575 | 26.55 | 26.675 | 26.525 |   |
| Nitrite-N in (mg/L) | 0.16 | 0.185 | 0.195 | 0.2025 | 0.2 |   |
| Ammonia-N in (mg/L) | 1.495 | 1.8825 | 2.2425 | 2.285 | 2.0875 |   |
| Dissolved oxygen in (mg/L) | 9.6333 | 9.975 | 10.425 | 10.3 | 10.05 |   |
| Flow (gpm) | 15 | 15 | 15 | 15 | 15 |   |
| S-150 pressure (psig) | 90 | 90 | 90 | 90 | 90 |   |
| Sulfide removed by guard | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 |   |
| TIN to aim for (mg/L) | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 |   |
| Rate multiplier | 1 | 1 | 1 | 1 | 1 |   |
| Beads and metal |   |   |   |   |   |   |
| Beads in both vessels (kg) | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 |   |
| Lot (kg) | 1050 | 1050 | 1050 | 1050 | 1050 |   |
| Pd in the vessels (g) | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 |   |
| Average Pd on the bead (wt%) | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 |   |
| Metal layer, share of bead volume | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 |   |
| Pd inside the layer (wt%) | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 |   |
| Pd inside the layer if the depth comes in shallow (wt%) | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 |   |
| Rate |   |   |   |   |   |   |
| Surface-average size (nm) | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 |   |
| Share of Pd at the surface | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 |   |
| In per surface Pd | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 |   |
| Powder rate, 22 °C, DI (L/min per g Pd) | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 |   |
| Powder rate, adit water, this temperature | 0.3258 | 0.2914 | 0.2616 | 0.255 | 0.2642 |   |
| Diffusivity in bead (cm²/s) | 0 | 0 | 0 | 0 | 0 |   |
| Thiele number | 1.1085 | 1.077 | 1.0478 | 1.041 | 1.0505 |   |
| Share of the metal the water uses | 0.7249 | 0.7354 | 0.7453 | 0.7476 | 0.7444 |   |
| Ammonia share, powder | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 |   |
| Ammonia share, this bead | 0.0447 | 0.0445 | 0.0443 | 0.0442 | 0.0443 |   |
| What the season takes |   |   |   |   |   |   |
| Metal left after wear | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 |   |
| Rate left after normal aging | 0.8775 | 0.852 | 0.8372 | 0.8273 | 0.8191 |   |
| Loss per day if there were no guard | 0.0102 | 0.0102 | 0.0102 | 0.0102 | 0.0102 |   |
| Rate left after sulfide that gets past the guard | 0.9847 | 0.969 | 0.9532 | 0.9384 | 0.9226 |   |
| Bed strength at the end of the month (L/min) | 213.904 | 185.401 | 163.031 | 155.097 | 155.786 |   |
| Most flow |   |   |   |   |   |   |
| Nitrate-N out when TIN is at the aim (mg/L) | 2.8891 | 2.4154 | 1.9897 | 1.9443 | 2.1388 |   |
| MOST FLOW that holds the aim (gpm) | 27.7577 | 21.1125 | 16.6219 | 15.6453 | 16.3452 |   |
| Ammonia-N out at that flow (mg/L) | 2.3496 | 2.8662 | 3.3304 | 3.3799 | 3.1678 |   |
| Is that ammonia inside the limit? | OK | OK | OK | OK | OK |   |
| At the flow entered |   |   |   |   |   |   |
| H2 needed per mg/L N removed (mmol/L) | 0.1833 | 0.1832 | 0.1832 | 0.1832 | 0.1832 |   |
| H2 in the water leaving S-150 (mmol/L) | 5.4404 | 5.532 | 5.6253 | 5.648 | 5.6163 |   |
| Nitrate-N out if H2 is plentiful (mg/L) | 0.5115 | 0.9385 | 1.5035 | 1.7371 | 1.7065 |   |
| Nitrate-N out if H2 runs out first (mg/L) | 0 | 0 | 0 | 0 | 0 |   |
| NITRATE-N OUT at the flow above (mg/L) | 0.5115 | 0.9385 | 1.5035 | 1.7371 | 1.7065 |   |
| Nitrite-N out (mg/L) | 0.0462 | 0.0849 | 0.1359 | 0.1571 | 0.1543 |   |
| AMMONIA-N OUT (mg/L) | 2.4654 | 2.9378 | 3.3539 | 3.3899 | 3.1887 |   |
| TOTAL INORGANIC N OUT (mg/L) | 3.0231 | 3.9611 | 4.9934 | 5.2841 | 5.0495 |   |

… (10 more rows in the original file)

**Sheet: Ounces**

| What more palladium buys, in February (the hardest month) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Walter: this is the sheet to look at before signing for more than 50 oz. |   |   |   |   |   |   |   |   |
| Palladium charged | 40 oz | 50 oz | 60 oz | 70 oz | 80 oz | 85 oz | 100 oz | 120 oz |
| Palladium charged (oz) | 40 | 50 | 60 | 70 | 80 | 85 | 100 | 120 |
| Colloid mean size (nm) | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| In:Pd (atomic) | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 |
| Metal depth (µm) | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Bead diameter (µm) | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 |
| Bead density (g/mL) | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 |
| Packed density (kg/L) | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 |
| Days on line | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 |
| Water temperature (°C) | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 |
| Nitrate-N in (mg/L) | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 |
| Nitrite-N in (mg/L) | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 |
| Ammonia-N in (mg/L) | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 |
| Dissolved oxygen in (mg/L) | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 |
| Flow (gpm) | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| S-150 pressure (psig) | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 |
| Sulfide removed by guard | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 |
| TIN to aim for (mg/L) | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 |
| Rate multiplier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Beads and metal |   |   |   |   |   |   |   |   |
| Beads in both vessels (kg) | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 |
| Lot (kg) | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 |
| Pd in the vessels (g) | 1161.14 | 1451.42 | 1741.71 | 2031.99 | 2322.28 | 2467.42 | 2902.85 | 3483.41 |
| Average Pd on the bead (wt%) | 0.1114 | 0.1392 | 0.1671 | 0.1949 | 0.2228 | 0.2367 | 0.2785 | 0.3341 |
| Metal layer, share of bead volume | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 |
| Pd inside the layer (wt%) | 0.3742 | 0.4677 | 0.5613 | 0.6548 | 0.7484 | 0.7951 | 0.9354 | 1.1225 |
| Pd inside the layer if the depth comes in shallow (wt%) | 0.4327 | 0.5409 | 0.649 | 0.7572 | 0.8654 | 0.9195 | 1.0817 | 1.2981 |
| Rate |   |   |   |   |   |   |   |   |
| Surface-average size (nm) | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 |
| Share of Pd at the surface | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 |
| In per surface Pd | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 |
| Powder rate, 22 °C, DI (L/min per g Pd) | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 |
| Powder rate, adit water, this temperature | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 |
| Diffusivity in bead (cm²/s) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Thiele number | 0.9311 | 1.041 | 1.1404 | 1.2317 | 1.3168 | 1.3573 | 1.4722 | 1.6127 |
| Share of the metal the water uses | 0.7852 | 0.7476 | 0.7143 | 0.6845 | 0.6576 | 0.6452 | 0.6113 | 0.5727 |
| Ammonia share, powder | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 |
| Ammonia share, this bead | 0.0436 | 0.0442 | 0.0449 | 0.0455 | 0.0461 | 0.0464 | 0.0473 | 0.0485 |
| What the season takes |   |   |   |   |   |   |   |   |
| Metal left after wear | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 |
| Rate left after normal aging | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 |
| Loss per day if there were no guard | 0.0127 | 0.0102 | 0.0085 | 0.0073 | 0.0064 | 0.006 | 0.0051 | 0.0042 |
| Rate left after sulfide that gets past the guard | 0.923 | 0.9384 | 0.9487 | 0.956 | 0.9615 | 0.9638 | 0.9692 | 0.9743 |
| Bed strength at the end of the month (L/min) | 128.176 | 155.097 | 179.76 | 202.52 | 223.663 | 233.7 | 261.966 | 296.042 |
| Most flow |   |   |   |   |   |   |   |   |
| Nitrate-N out when TIN is at the aim (mg/L) | 1.9601 | 1.9443 | 1.9288 | 1.9137 | 1.8989 | 1.8917 | 1.8703 | 1.8428 |
| MOST FLOW that holds the aim (gpm) | 12.9697 | 15.6453 | 18.078 | 20.3062 | 22.3603 | 23.33 | 26.0399 | 29.264 |
| Ammonia-N out at that flow (mg/L) | 3.3627 | 3.3799 | 3.3968 | 3.4133 | 3.4294 | 3.4373 | 3.4606 | 3.4906 |
| Is that ammonia inside the limit? | OK | OK | OK | OK | OK | OK | OK | OK |
| At the flow entered |   |   |   |   |   |   |   |   |
| H2 needed per mg/L N removed (mmol/L) | 0.1831 | 0.1832 | 0.1833 | 0.1834 | 0.1834 | 0.1835 | 0.1836 | 0.1837 |
| H2 in the water leaving S-150 (mmol/L) | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 |
| Nitrate-N out if H2 is plentiful (mg/L) | 2.7909 | 1.7371 | 1.1251 | 0.7536 | 0.5193 | 0.4351 | 0.2645 | 0.1451 |
| Nitrate-N out if H2 runs out first (mg/L) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NITRATE-N OUT at the flow above (mg/L) | 2.7909 | 1.7371 | 1.1251 | 0.7536 | 0.5193 | 0.4351 | 0.2645 | 0.1451 |
| Nitrite-N out (mg/L) | 0.2523 | 0.1571 | 0.1017 | 0.0681 | 0.047 | 0.0393 | 0.0239 | 0.0131 |
| AMMONIA-N OUT (mg/L) | 3.3232 | 3.3899 | 3.4361 | 3.4708 | 3.4988 | 3.511 | 3.5435 | 3.5803 |
| TOTAL INORGANIC N OUT (mg/L) | 6.3664 | 5.2841 | 4.663 | 4.2925 | 4.065 | 3.9855 | 3.8319 | 3.7386 |

… (10 more rows in the original file)

(1 chart on this sheet)

**Sheet: Options**

| The other recipes on the same February water |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is a complete calculation, so you can retype its yellow cells. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recipe | CHOSEN: C60, EG-100 | C30, EG-100 | C45, EG-100 | C80, EG-100 | C60, EG-50 | C60, EG-50, 45 oz (its limit) | C60, EG-200 | C60, EG-200, 120 oz | C60, to the centre | C60, EG-100 on S-30 beads | Chosen beads pushed to 30 gpm | C60 at the old In:Pd of 0.115 | Noah's beads at 30 gpm, our guard and 90 psig | Noah's draft as written: 30 gpm, 45 psig, no guard, day 14 |
| Palladium charged (oz) | 50 | 50 | 50 | 50 | 50 | 45 | 50 | 120 | 50 | 50 | 50 | 50 | 50 | 50 |
| Colloid mean size (nm) | 6 | 3 | 4.5 | 8 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 4.5 | 4.5 |
| In:Pd (atomic) | 0.076 | 0.152 | 0.101 | 0.057 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.115 | 0.115 | 0.115 |
| Metal depth (µm) | 100 | 100 | 100 | 100 | 50 | 50 | 200 | 200 | 900 | 100 | 100 | 100 | 100 | 100 |
| Bead diameter (µm) | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 3000 | 1800 | 1800 | 1800 | 1800 |
| Bead density (g/mL) | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.19 | 1.21 | 1.21 | 1.21 | 1.21 |
| Packed density (kg/L) | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.74 | 0.75 | 0.75 | 0.75 | 0.75 |
| Days on line | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 14 |
| Water temperature (°C) | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 |
| Nitrate-N in (mg/L) | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 | 26.675 |
| Nitrite-N in (mg/L) | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 |
| Ammonia-N in (mg/L) | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 |
| Dissolved oxygen in (mg/L) | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 |
| Flow (gpm) | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 30 | 15 | 30 | 30 |
| S-150 pressure (psig) | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 45 |
| Sulfide removed by guard | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0 |
| TIN to aim for (mg/L) | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 |
| Rate multiplier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Beads and metal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Beads in both vessels (kg) | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1028.6 | 1042.5 | 1042.5 | 1042.5 | 1042.5 |
| Lot (kg) | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1036.1 | 1050 | 1050 | 1050 | 1050 |
| Pd in the vessels (g) | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1306.28 | 1451.42 | 3483.41 | 1451.42 | 1451.28 | 1451.42 | 1451.42 | 1451.42 | 1451.42 |
| Average Pd on the bead (wt%) | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1253 | 0.1392 | 0.3341 | 0.1392 | 0.1411 | 0.1392 | 0.1392 | 0.1392 | 0.1392 |
| Metal layer, share of bead volume | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.1576 | 0.1576 | 0.5295 | 0.5295 | 1 | 0.187 | 0.2977 | 0.2977 | 0.2977 | 0.2977 |
| Pd inside the layer (wt%) | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.8835 | 0.7952 | 0.2629 | 0.6311 | 0.1392 | 0.7547 | 0.4677 | 0.4677 | 0.4677 | 0.4677 |
| Pd inside the layer if the depth comes in shallow (wt%) | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 1.241 | 1.1169 | 0.2985 | 0.7165 | 0.1392 | 0.8788 | 0.5409 | 0.5409 | 0.5409 | 0.5409 |
| Rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Surface-average size (nm) | 6.2641 | 3.132 | 4.698 | 8.3521 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 4.698 | 4.698 |
| Share of Pd at the surface | 0.1788 | 0.3576 | 0.2384 | 0.1341 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.2384 | 0.2384 |
| In per surface Pd | 0.4251 | 0.4251 | 0.4237 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.6432 | 0.4824 | 0.4824 |
| Powder rate, 22 °C, DI (L/min per g Pd) | 1.0859 | 2.1718 | 1.4479 | 0.8144 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 0.6366 | 1.3944 | 1.3944 |
| Powder rate, adit water, this temperature | 0.255 | 0.5099 | 0.34 | 0.1912 | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 | 0.255 | 0.1495 | 0.3274 | 0.3274 |
| Diffusivity in bead (cm²/s) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Thiele number | 1.041 | 1.4722 | 1.2021 | 0.9015 | 0.7574 | 0.7186 | 1.3884 | 2.1509 | 1.9081 | 1.3727 | 1.041 | 0.7971 | 1.1797 | 1.1797 |
| Share of the metal the water uses | 0.7476 | 0.6113 | 0.694 | 0.7954 | 0.8444 | 0.8573 | 0.6358 | 0.4525 | 0.5015 | 0.6406 | 0.7476 | 0.831 | 0.7013 | 0.7013 |
| Ammonia share, powder | 0.0407 | 0.108 | 0.061 | 0.0272 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.061 | 0.061 |
| Ammonia share, this bead | 0.0442 | 0.1256 | 0.0679 | 0.0289 | 0.0426 | 0.0424 | 0.0467 | 0.0533 | 0.0511 | 0.0466 | 0.0442 | 0.0428 | 0.0677 | 0.0677 |
| What the season takes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Metal left after wear | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.8323 | 0.8323 | 0.9501 | 0.9501 | 0.9736 | 0.9149 | 0.9112 | 0.9112 | 0.9112 | 0.9112 |
| Rate left after normal aging | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.905 |
| Loss per day if there were no guard | 0.0102 | 0.0051 | 0.0076 | 0.0136 | 0.0102 | 0.0113 | 0.0102 | 0.0042 | 0.0102 | 0.0102 | 0.0204 | 0.0102 | 0.0153 | 0.0153 |
| Rate left after sulfide that gets past the guard | 0.9384 | 0.9692 | 0.9538 | 0.9179 | 0.9384 | 0.9316 | 0.9384 | 0.9743 | 0.9384 | 0.9384 | 0.8768 | 0.9384 | 0.9076 | 0.7862 |
| Bed strength at the end of the month (L/min) | 155.097 | 261.966 | 195.126 | 121.042 | 159.996 | 145.132 | 137.536 | 243.895 | 111.162 | 133.406 | 144.918 | 101.066 | 180.701 | 171.226 |
| Most flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrate-N out when TIN is at the aim (mg/L) | 1.9443 | -0.1684 | 1.367 | 2.3017 | 1.9821 | 1.9865 | 1.886 | 1.7266 | 1.7809 | 1.8889 | 1.9443 | 1.9774 | 1.3729 | 1.3729 |
| MOST FLOW that holds the aim (gpm) | 15.6453 | 0 | 17.3496 | 13.051 | 16.259 | 14.761 | 13.7145 | 23.5355 | 10.8497 | 13.3103 | 14.6184 | 10.2611 | 16.0901 | 15.2465 |
| Ammonia-N out at that flow (mg/L) | 3.3799 | n/a | 4.0093 | 2.9902 | 3.3387 | 3.3339 | 3.4435 | 3.6173 | 3.5581 | 3.4403 | 3.3799 | 3.3438 | 4.003 | 4.003 |
| Is that ammonia inside the limit? | OK | OVER | OVER | OK | OK | OK | OK | OVER | OK | OK | OK | OK | OVER | OVER |
| At the flow entered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| H2 needed per mg/L N removed (mmol/L) | 0.1832 | 0.1919 | 0.1858 | 0.1816 | 0.183 | 0.183 | 0.1835 | 0.1842 | 0.1839 | 0.1835 | 0.1832 | 0.1831 | 0.1857 | 0.1857 |
| H2 in the water leaving S-150 (mmol/L) | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 3.1587 |
| Nitrate-N out if H2 is plentiful (mg/L) | 1.7371 | 0.2645 | 0.8584 | 3.1645 | 1.5935 | 2.0704 | 2.3667 | 0.3636 | 3.7659 | 2.5453 | 7.4455 | 4.4988 | 5.4331 | 5.9059 |
| Nitrate-N out if H2 runs out first (mg/L) | 0 | 0.7379 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12.231 |
| NITRATE-N OUT at the flow above (mg/L) | 1.7371 | 0.7379 | 0.8584 | 3.1645 | 1.5935 | 2.0704 | 2.3667 | 0.3636 | 3.7659 | 2.5453 | 7.4455 | 4.4988 | 5.4331 | 12.231 |
| Nitrite-N out (mg/L) | 0.1571 | 0.0667 | 0.0776 | 0.2861 | 0.1441 | 0.1872 | 0.214 | 0.0329 | 0.3405 | 0.2301 | 0.6732 | 0.4068 | 0.4913 | 1.1059 |
| AMMONIA-N OUT (mg/L) | 3.3899 | 5.5595 | 4.047 | 2.963 | 3.3568 | 3.33 | 3.419 | 3.6965 | 3.4476 | 3.407 | 3.1146 | 3.2261 | 3.7033 | 3.2015 |
| TOTAL INORGANIC N OUT (mg/L) | 5.2841 | 6.3642 | 4.983 | 6.4136 | 5.0944 | 5.5876 | 5.9997 | 4.093 | 7.554 | 6.1825 | 11.2334 | 8.1316 | 9.6277 | 16.5385 |

… (7 more rows in the original file)

**Sheet: What if**

| How wrong could this be? February unless the heading says otherwise, one change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The last two columns stack the bad luck and the good luck. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | As designed | Rate 15% lower | Rate 15% higher | No more nitrate rise | Nitrate up 3 mg/L | Particles 5.5 nm | Particles 6.5 nm | Guard takes out 80% | No guard, end of November | No guard, end of December | S-150 left at 45 psig | Aim right at 6.0 | Bad luck: −15% rate, +3 mg/L, 90% guard | Good luck: +15% rate, no rise |
| Palladium charged (oz) | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 | 50 |
| Colloid mean size (nm) | 6 | 6 | 6 | 6 | 6 | 5.5 | 6.5 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| In:Pd (atomic) | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 | 0.076 |
| Metal depth (µm) | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Bead diameter (µm) | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 | 1800 |
| Bead density (g/mL) | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 | 1.21 |
| Packed density (kg/L) | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 |
| Days on line | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 30 | 61 | 121 | 121 | 121 | 121 |
| Water temperature (°C) | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 4.825 | 8.475 | 6.8 | 4.825 | 4.825 | 4.825 | 4.825 |
| Nitrate-N in (mg/L) | 26.675 | 26.675 | 26.675 | 24.675 | 27.675 | 26.675 | 26.675 | 26.675 | 22.125 | 24.575 | 26.675 | 26.675 | 27.675 | 24.675 |
| Nitrite-N in (mg/L) | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.2025 | 0.16 | 0.185 | 0.2025 | 0.2025 | 0.2025 | 0.2025 |
| Ammonia-N in (mg/L) | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 2.285 | 1.495 | 1.8825 | 2.285 | 2.285 | 2.285 | 2.285 |
| Dissolved oxygen in (mg/L) | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 10.3 | 9.6333 | 9.975 | 10.3 | 10.3 | 10.3 | 10.3 |
| Flow (gpm) | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| S-150 pressure (psig) | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 45 | 90 | 90 | 90 |
| Sulfide removed by guard | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.95 | 0.8 | 0 | 0 | 0.95 | 0.95 | 0.9 | 0.95 |
| TIN to aim for (mg/L) | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 6 | 5.5 | 5.5 |
| Rate multiplier | 1 | 0.85 | 1.15 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.85 | 1.15 |
| Beads and metal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Beads in both vessels (kg) | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 | 1042.5 |
| Lot (kg) | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 | 1050 |
| Pd in the vessels (g) | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 | 1451.42 |
| Average Pd on the bead (wt%) | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 | 0.1392 |
| Metal layer, share of bead volume | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 | 0.2977 |
| Pd inside the layer (wt%) | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 | 0.4677 |
| Pd inside the layer if the depth comes in shallow (wt%) | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 | 0.5409 |
| Rate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Surface-average size (nm) | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 5.7421 | 6.7861 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 | 6.2641 |
| Share of Pd at the surface | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1951 | 0.165 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 | 0.1788 |
| In per surface Pd | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.3896 | 0.4605 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 | 0.4251 |
| Powder rate, 22 °C, DI (L/min per g Pd) | 1.0859 | 0.923 | 1.2488 | 1.0859 | 1.0859 | 1.1689 | 0.9878 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 1.0859 | 0.923 | 1.2488 |
| Powder rate, adit water, this temperature | 0.255 | 0.2167 | 0.2932 | 0.255 | 0.255 | 0.2745 | 0.2319 | 0.255 | 0.3258 | 0.2914 | 0.255 | 0.255 | 0.2167 | 0.2932 |
| Diffusivity in bead (cm²/s) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Thiele number | 1.041 | 0.9598 | 1.1164 | 1.041 | 1.041 | 1.0801 | 0.9929 | 1.041 | 1.1085 | 1.077 | 1.041 | 1.041 | 0.9598 | 1.1164 |
| Share of the metal the water uses | 0.7476 | 0.7754 | 0.7223 | 0.7476 | 0.7476 | 0.7344 | 0.764 | 0.7476 | 0.7249 | 0.7354 | 0.7476 | 0.7476 | 0.7754 | 0.7223 |
| Ammonia share, powder | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.046 | 0.0364 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 | 0.0407 |
| Ammonia share, this bead | 0.0442 | 0.0437 | 0.0447 | 0.0442 | 0.0442 | 0.0503 | 0.0392 | 0.0442 | 0.0447 | 0.0445 | 0.0442 | 0.0442 | 0.0437 | 0.0447 |
| What the season takes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Metal left after wear | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 | 0.9112 |
| Rate left after normal aging | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8273 | 0.8775 | 0.852 | 0.8273 | 0.8273 | 0.8273 | 0.8273 |
| Loss per day if there were no guard | 0.0102 | 0.0102 | 0.0102 | 0.0102 | 0.0102 | 0.0093 | 0.011 | 0.0102 | 0.0102 | 0.0102 | 0.0102 | 0.0102 | 0.0102 | 0.0102 |
| Rate left after sulfide that gets past the guard | 0.9384 | 0.9384 | 0.9384 | 0.9384 | 0.9384 | 0.9435 | 0.9333 | 0.7536 | 0.6946 | 0.379 | 0.9384 | 0.9384 | 0.8768 | 0.9384 |
| Bed strength at the end of the month (L/min) | 155.097 | 136.725 | 172.31 | 155.097 | 155.097 | 164.899 | 143.398 | 124.559 | 150.881 | 72.5207 | 155.097 | 155.097 | 127.751 | 172.31 |
| Most flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrate-N out when TIN is at the aim (mg/L) | 1.9443 | 1.9561 | 1.9326 | 2.0291 | 1.9018 | 1.7997 | 2.062 | 1.9443 | 2.8891 | 2.4154 | 1.9443 | 2.424 | 1.9141 | 2.0185 |
| MOST FLOW that holds the aim (gpm) | 15.6453 | 13.824 | 17.3418 | 16.4009 | 15.3013 | 16.1573 | 14.7972 | 12.5648 | 19.5793 | 8.2583 | 15.6453 | 17.084 | 12.6339 | 18.1828 |
| Ammonia-N out at that flow (mg/L) | 3.3799 | 3.3671 | 3.3926 | 3.2874 | 3.4262 | 3.5376 | 3.2516 | 3.3799 | 2.3496 | 2.8662 | 3.3799 | 3.3568 | 3.4128 | 3.299 |
| Is that ammonia inside the limit? | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| At the flow entered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| H2 needed per mg/L N removed (mmol/L) | 0.1832 | 0.1832 | 0.1833 | 0.1832 | 0.1832 | 0.1839 | 0.1827 | 0.1832 | 0.1833 | 0.1832 | 0.1832 | 0.1832 | 0.1832 | 0.1833 |
| H2 in the water leaving S-150 (mmol/L) | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.648 | 5.4404 | 5.532 | 3.1587 | 5.648 | 5.648 | 5.648 |
| Nitrate-N out if H2 is plentiful (mg/L) | 1.7371 | 2.4008 | 1.2829 | 1.6069 | 1.8022 | 1.4617 | 2.1346 | 2.9744 | 1.5519 | 6.8519 | 1.7371 | 1.7371 | 2.9172 | 1.1867 |
| Nitrate-N out if H2 runs out first (mg/L) | 0 | 0 | 0 | 0 | 0.5179 | 0 | 0 | 0 | 0 | 0 | 12.0608 | 0 | 0.5106 | 0 |
| NITRATE-N OUT at the flow above (mg/L) | 1.7371 | 2.4008 | 1.2829 | 1.6069 | 1.8022 | 1.4617 | 2.1346 | 2.9744 | 1.5519 | 6.8519 | 12.0608 | 1.7371 | 2.9172 | 1.1867 |
| Nitrite-N out (mg/L) | 0.1571 | 0.2171 | 0.116 | 0.1453 | 0.163 | 0.1322 | 0.193 | 0.2689 | 0.1403 | 0.6195 | 1.0905 | 0.1571 | 0.2638 | 0.1073 |
| AMMONIA-N OUT (mg/L) | 3.3899 | 3.3459 | 3.4243 | 3.3078 | 3.431 | 3.5561 | 3.2485 | 3.3303 | 2.4147 | 2.6511 | 2.8921 | 3.3899 | 3.365 | 3.3396 |
| TOTAL INORGANIC N OUT (mg/L) | 5.2841 | 5.9637 | 4.8231 | 5.0599 | 5.3962 | 5.15 | 5.5761 | 6.5736 | 4.107 | 10.1226 | 16.0433 | 5.2841 | 6.5459 | 4.6335 |

… (6 more rows in the original file)

**Sheet: Hydrogen**

| Is there enough hydrogen in the water? |   |   |   |
|---|---|---|---|
| The only hydrogen the beds get is what S-150 dissolves. February water. |   |   |   |
| H2 to react the oxygen in the feed (mmol/L) | 0.6438 |   |   |
| H2 to take nitrate down to the design outlet (mmol/L) | 4.536 |   |   |
| Total needed (mmol/L) | 5.1798 |   |   |
| S-150 pressure (psig) | H2 leaving S-150 (mmol/L) | Left over (mmol/L) | Nitrate-N out if H2 is the limit (mg/L) |
| 45 | 3.1587 | -2.0211 | 12.0608 |
| 60 | 3.9884 | -1.1914 | 7.9074 |
| 75 | 4.8182 | -0.3616 | 3.7541 |
| 80 | 5.0948 | -0.085 | 2.3697 |
| 85 | 5.3714 | 0.1916 | 0.9852 |
| 90 | 5.648 | 0.4682 | 0 |
| Lowest pressure that covers the need (psig) | 81.5365 |   |   |
| H2 solubility: IUPAC fit for hydrogen in water (8.8 to 9.2e-4 mol/L per atm at our temperatures). 2.5 H2 per nitrate to N2, 4 to ammonia, 2 per O2. |   |   |   |
| After a 2 West round |   |   |   |
| Nitrate-N seen 4 h after a round, 13 Nov 2024 (mg/L) | 31.8 |   |   |
| Ammonia-N in the same sample (mg/L) | 3.9 |   |   |
| Most feed nitrate-N the hydrogen can carry to the design outlet (mg/L) | 29.2303 |   |   |
| TIN leaving the skid while that water runs through it (mg/L) | 9.7977 | Daily maximum is 9.0. Stop the feed and wait it out. |   |
| Bleach, if a bed has to be washed |   |   |   |
| Chlorine to give one vessel the dose column B got (g Cl2) | 702.511 |   |   |
| Volume of 20 mg/L solution that is (gal) | 9279.22 | The cart holds 60 gal. Bleach at the tested strength is not a working plan for the skid. |   |
| Acceptance test on finished beads |   |   |   |
| Basket test: 10.0 g beads, 400 mL DI + 2 mM NaHCO3, 22 °C, 25 mg/L nitrate-N, 45 psig |   |   |   |
| Thiele number at 22 °C, DI | 1.6584 |   |   |
| Expected rate (L/min per g Pd) | 0.609 |   |   |
| Expected k in the test (1/min) | 0.0212 |   |   |
| Nitrate left after 60 min, expected | 0.2803 |   |   |
| Pass mark: 85% of expected k (1/min) | 0.018 |   |   |
| Nitrate left after 60 min at the pass mark | 0.3393 |   |   |
| Ammonia share expected in the test | 0.0489 |   |   |
| CO uptake expected, finished beads (µmol/g) | 1.3276 |   |   |
| Indium on the beads (wt%) | 0.0114 |   |   |
| Acidity from the 2% CO2 in the gas |   |   |   |
| CO2 in the water leaving S-150 (mmol/L) | 7.941 | CO2 solubility 0.0635 mol/L per atm at 5 °C |   |
| Alkalinity in (mmol/L), winter | 2.48 |   |   |
| Alkalinity made by removing the nitrate (mmol/L) | 1.7804 |   |   |
| pH at SP-4, before T-160 blows the CO2 off | 6.3398 | Permit: 6.0 to 9.0 at the outfall. Feed is 7.6. |   |

**Sheet: Batch fits**

| First-order nitrate fits, one line per batch run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| k = minus the slope of ln(NO3-N) against time. Rate per gram = k x volume / grams Pd. B26-028 is listed but not used: the basket shaft slipped. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Catalyst | Form | Water | Temp (°C) | Catalyst (g) | Volume (mL) | Pd (wt%) | Promoter | Promoter (wt%) | Colloid lot | k (1/min) | Rate (L/min per g Pd) | R² | Promoter:Pd (atomic) | Promoter per surface Pd |
| B26-001 | TP-201 | Powder, &lt;45 µm | DI | 22 | 0.999 | 400 | 0.506 | - | 0 | PdC-02 | 0.0003 | 0.0198 | 0.5975 | 0 | 0 |
| B26-002 | TP-202 | Powder, &lt;45 µm | DI | 22 | 0.986 | 400 | 0.501 | In | 0.0162 | PdC-02 | 0.0043 | 0.3515 | 0.9986 | 0.03 | 0.1097 |
| B26-003 | TP-203 | Powder, &lt;45 µm | DI | 22.3 | 0.99 | 400 | 0.482 | In | 0.0319 | PdC-02 | 0.0125 | 1.0477 | 0.9997 | 0.0613 | 0.2246 |
| B26-004 | TP-204 | Powder, &lt;45 µm | DI | 22 | 0.991 | 400 | 0.511 | In | 0.0484 | PdC-02 | 0.0194 | 1.5349 | 0.9996 | 0.0878 | 0.3214 |
| B26-005 | TP-205 | Powder, &lt;45 µm | DI | 22.2 | 1.006 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0213 | 1.7113 | 0.9995 | 0.1159 | 0.4243 |
| B26-006 | TP-205 | Powder, &lt;45 µm | DI | 21.9 | 0.998 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0197 | 1.5965 | 0.9997 | 0.1159 | 0.4243 |
| B26-007 | TP-206 | Powder, &lt;45 µm | DI | 22 | 0.98 | 400 | 0.495 | In | 0.0798 | PdC-02 | 0.0164 | 1.3543 | 0.9995 | 0.1494 | 0.547 |
| B26-008 | TP-207 | Powder, &lt;45 µm | DI | 22.1 | 1.006 | 400 | 0.505 | In | 0.1113 | PdC-02 | 0.0064 | 0.507 | 0.9941 | 0.2043 | 0.7478 |
| B26-009 | TP-208 | Powder, &lt;45 µm | DI | 22.2 | 0.998 | 400 | 0.493 | In | 0.1525 | PdC-02 | -0 | -0.0007 | 0.0009 | 0.2867 | 1.0496 |
| B26-010 | TP-209 | Powder, &lt;45 µm | DI | 22 | 1.002 | 400 | 0.498 | In | 0.0606 | PdC-01 | 0.0243 | 1.9508 | 0.9998 | 0.1128 | 0.282 |
| B26-011 | TP-210 | Powder, &lt;45 µm | DI | 21.8 | 0.99 | 400 | 0.504 | In | 0.062 | PdC-03 | 0.0086 | 0.6878 | 0.999 | 0.114 | 0.6312 |
| B26-012 | TP-211 | Powder, &lt;45 µm | DI | 22.2 | 1.007 | 400 | 0.491 | In | 0.0603 | PdC-04 | 0.0011 | 0.0906 | 0.8856 | 0.1138 | 0.8436 |
| B26-013 | S-18 bare support | Powder, &lt;45 µm | DI | 21.9 | 1 | 400 |   |   |   |   | 0.0002 |   | 0.1507 |   |   |
| B26-014 | TP-205 | Powder, &lt;45 µm | DI | 22.1 | 1.006 | 400 | 0.495 | In | 0.0619 | PdC-02 | -0.0001 | -0.0112 | 0.2046 | 0.1159 | 0.4243 |
| B26-015 | TP-212 | Powder, &lt;45 µm | DI | 22 | 1.004 | 400 | 0.496 | In | 0.0164 | PdC-04 | 0.0067 | 0.5359 | 0.9994 | 0.0306 | 0.2271 |
| B26-016 | TP-213 | Powder, &lt;45 µm | DI | 21.8 | 1.006 | 400 | 0.48 | In | 0.0292 | PdC-04 | 0.01 | 0.8266 | 0.9989 | 0.0564 | 0.4179 |
| B26-017 | TP-214 | Powder, &lt;45 µm | DI | 22 | 1.002 | 400 | 0.499 | In | 0.0923 | PdC-01 | 0.0298 | 2.3878 | 0.9999 | 0.1714 | 0.4286 |
| B26-018 | TP-221 | Powder, &lt;45 µm | DI | 22 | 1.011 | 400 | 0.486 | Cu | 0.0348 | PdC-02 | 0.0149 | 1.2131 | 0.9994 | 0.1199 | 0.439 |
| B26-019 | TP-222 | Powder, &lt;45 µm | DI | 21.8 | 0.995 | 400 | 0.506 | Cu | 0.0757 | PdC-02 | 0.0236 | 1.8714 | 0.9998 | 0.2505 | 0.9172 |
| B26-020 | TP-205 | Powder, &lt;45 µm | DI | 5 | 1 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0069 | 0.5603 | 0.9962 | 0.1159 | 0.4243 |
| B26-021 | TP-205 | Powder, &lt;45 µm | DI | 12.1 | 0.999 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0109 | 0.8819 | 0.9989 | 0.1159 | 0.4243 |
| B26-022 | TP-205 | Powder, &lt;45 µm | DI | 35.2 | 1.002 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0441 | 3.5569 | 0.9993 | 0.1159 | 0.4243 |
| B26-023 | TP-231 | Sphere, 1.8 mm | DI | 22.1 | 10.16 | 400 | 0.153 | In | 0.0184 | PdC-02 | 0.0158 | 0.4072 | 0.9996 | 0.1115 | 0.408 |
| B26-024 | TP-231 | Crushed and sieved, \~0.5 mm | DI | 21.8 | 9.982 | 400 | 0.153 | In | 0.0184 | PdC-02 | 0.0401 | 1.0503 | 0.9998 | 0.1115 | 0.408 |
| B26-025 | TP-231 | Ground, &lt;45 µm | DI | 22 | 3.335 | 400 | 0.153 | In | 0.0184 | PdC-02 | 0.0211 | 1.6531 | 0.9995 | 0.1115 | 0.408 |
| B26-026 | TP-231 | Sphere, 1.8 mm | DI | 11.8 | 9.913 | 400 | 0.153 | In | 0.0184 | PdC-02 | 0.0096 | 0.2537 | 0.9979 | 0.1115 | 0.408 |
| B26-027 | TP-231 | Sphere, 1.8 mm | DI | 34.9 | 9.995 | 400 | 0.153 | In | 0.0184 | PdC-02 | 0.0292 | 0.7648 | 0.9998 | 0.1115 | 0.408 |
| B26-028 | TP-232 | Sphere, 1.8 mm | DI | 22.2 | 10.029 | 400 | 0.144 | In | 0.0183 | PdC-02 | 0.0132 | 0.3665 | 0.9993 | 0.1178 | 0.4312 |
| B26-029 | TP-232 | Sphere, 1.8 mm | DI | 21.9 | 9.948 | 400 | 0.144 | In | 0.0183 | PdC-02 | 0.0288 | 0.8033 | 0.9993 | 0.1178 | 0.4312 |
| B26-030 | TP-233 | Sphere, 1.8 mm | DI | 22.2 | 9.996 | 400 | 0.151 | In | 0.0186 | PdC-02 | 0.0228 | 0.6029 | 0.9998 | 0.1142 | 0.4179 |
| B26-031 | TP-234 | Granule, 12x40 mesh (\~1.0 mm) | DI | 22.1 | 10.133 | 400 | 0.152 | In | 0.0184 | PdC-02 | 0.031 | 0.805 | 0.9999 | 0.1122 | 0.4107 |
| B26-032 | TP-235 | Extrudate, 1.6 mm | DI | 22 | 9.908 | 400 | 0.148 | In | 0.0187 | PdC-02 | 0.0103 | 0.2813 | 0.9984 | 0.1171 | 0.4287 |
| B26-033 | TP-205 | Powder, &lt;45 µm | Adit | 21.8 | 1.006 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0148 | 1.1866 | 0.9998 | 0.1159 | 0.4243 |
| B26-034 | TP-205 | Powder, &lt;45 µm | Adit | 22 | 0.998 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0141 | 1.1409 | 0.9996 | 0.1159 | 0.4243 |
| B26-035 | TP-205 | Powder, &lt;45 µm | Adit | 21.9 | 1.005 | 400 | 0.495 | In | 0.0619 | PdC-02 | 0.0143 | 1.1496 | 0.9997 | 0.1159 | 0.4243 |
| B26-036 | TP-232 | Sphere, 1.8 mm | Adit | 4.7 | 10.111 | 400 | 0.144 | In | 0.0183 | PdC-02 | 0.009 | 0.2469 | 0.999 | 0.1178 | 0.4312 |
| What the runs give |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Powder temperature series (TP-205) |   |   |   | Temp (°C) | 1/T (1/K) | ln(rate) |   |   |   |   |   |   |   |   |   |
| B26-020 |   |   |   | 5 | 0.0036 | -0.5793 |   |   |   |   |   |   |   |   |   |
| B26-021 |   |   |   | 12.1 | 0.0035 | -0.1256 |   |   |   |   |   |   |   |   |   |
| B26-005 |   |   |   | 22.2 | 0.0034 | 0.5373 |   |   |   |   |   |   |   |   |   |
| B26-006 |   |   |   | 21.9 | 0.0034 | 0.4678 |   |   |   |   |   |   |   |   |   |
| B26-022 |   |   |   | 35.2 | 0.0032 | 1.2689 |   |   |   |   |   |   |   |   |   |
| Activation energy, powder (kJ/mol): the true one, used in the design |   |   |   |   |   |   |   |   |   |   |   | 43.7328 |   |   |   |
| TP-205 rate at 22 °C in DI water (L/min per g Pd) |   |   |   |   |   |   |   |   |   |   |   | 1.6513 |   |   |   |
| Bead temperature series (TP-231, metal to the centre) |   |   |   | Temp (°C) | 1/T (1/K) | ln(rate) |   |   |   |   |   |   |   |   |   |
| B26-026 |   |   |   | 11.8 | 0.0035 | -1.3714 |   |   |   |   |   |   |   |   |   |
| B26-023 |   |   |   | 22.1 | 0.0034 | -0.8986 |   |   |   |   |   |   |   |   |   |
| B26-027 |   |   |   | 34.9 | 0.0032 | -0.2682 |   |   |   |   |   |   |   |   |   |
| Activation energy, beads (kJ/mol): Noah's number, masked by slow diffusion into the bead |   |   |   |   |   |   |   |   |   |   |   | 34.9136 |   |   |   |
| Adit water rate / DI water rate (TP-205, three runs, at 22 °C) |   |   |   |   |   |   |   |   |   |   |   | 0.7062 |   |   |   |
| NO2-N left per NO3-N left (average of all active runs) |   |   |   |   |   |   |   |   |   |   |   | 0.0904 |   |   |   |

… (more columns in the original file)

**Sheet: In ratio**

| Where the indium optimum really is |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Divide the rate by exposed Pd and the indium by exposed Pd, and all four colloid sizes fall on one curve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Catalyst | Colloid size, surface average (nm) | In:Pd total (atomic) | In per surface Pd, x | Rate at 22 °C (L/min per g Pd) | Rate per g SURFACE Pd | x² | ln(rate per surface) | Curve | CO uptake: share of surface Pd still bare | Ammonia share of N removed | Used in curve? | x (fit helper) | x² (fit helper) |
| B26-003 | TP-203 | 4.1001 | 0.0613 | 0.2246 | 1.0289 | 3.7665 | 0.0504 | 1.3262 | 3.8934 | 0.7493 | 0.0747 | yes | 0.2246 | 0.0504 |
| B26-015 | TP-212 | 8.3003 | 0.0306 | 0.2271 | 0.5359 | 3.9717 | 0.0516 | 1.3792 | 3.9377 |   | 0.0274 | yes | 0.2271 | 0.0516 |
| B26-010 | TP-209 | 2.8 | 0.1128 | 0.282 | 1.9508 | 4.877 | 0.0795 | 1.5845 | 4.846 | 0.7383 | 0.1242 | yes | 0.282 | 0.0795 |
| B26-004 | TP-204 | 4.1001 | 0.0878 | 0.3214 | 1.5349 | 5.6187 | 0.1033 | 1.7261 | 5.3971 |   | 0.0751 | yes | 0.3214 | 0.1033 |
| B26-005 | TP-205 | 4.1001 | 0.1159 | 0.4243 | 1.6908 | 6.1896 | 0.18 | 1.8229 | 6.0734 | 0.558 | 0.0765 | yes | 0.4243 | 0.18 |
| B26-006 | TP-205 | 4.1001 | 0.1159 | 0.4243 | 1.6061 | 5.8797 | 0.18 | 1.7715 | 6.0734 | 0.558 | 0.0758 | yes | 0.4243 | 0.18 |
| B26-016 | TP-213 | 8.3003 | 0.0564 | 0.4179 | 0.8366 | 6.2002 | 0.1746 | 1.8246 | 6.0706 | 0.5882 | 0.0261 | yes | 0.4179 | 0.1746 |
| B26-017 | TP-214 | 2.8 | 0.1714 | 0.4286 | 2.3878 | 5.9695 | 0.1837 | 1.7867 | 6.0721 |   | 0.1238 | yes | 0.4286 | 0.1837 |
| B26-007 | TP-206 | 4.1001 | 0.1494 | 0.547 | 1.3543 | 4.9577 | 0.2992 | 1.6009 | 5.135 |   | 0.0766 | yes | 0.547 | 0.2992 |
| B26-011 | TP-210 | 6.2003 | 0.114 | 0.6312 | 0.6962 | 3.8541 | 0.3984 | 1.3491 | 3.7686 | 0.3518 | 0.0422 | yes | 0.6312 | 0.3984 |
| B26-002 | TP-202 | 4.1001 | 0.03 | 0.1097 | 0.3515 | 1.2866 | 0.012 | 0.252 | 2.0157 |   | 0.0761 | no (tail of curve) |   |   |
| B26-008 | TP-207 | 4.1001 | 0.2043 | 0.7478 | 0.504 | 1.8449 | 0.5592 | 0.6124 | 1.8914 | 0.26 | 0.0743 | no (tail of curve) |   |   |
| B26-009 | TP-208 | 4.1001 | 0.2867 | 1.0496 | -0.0007 | -0.0027 | 1.1016 |   | 0.0778 |   |   | no (tail of curve) |   |   |
| B26-012 | TP-211 | 8.3003 | 0.1138 | 0.8436 | 0.0895 | 0.6635 | 0.7116 | -0.4102 | 0.8559 | 0.1638 |   | no (tail of curve) |   |   |
| Best indium coverage (In per surface Pd) |   |   |   | 0.4243 | Peak of a parabola through ln(rate), ten runs with x from 0.22 to 0.63 |   |   |   |   |   |   |   |   |   |
| Width of the curve |   |   |   | 0.2118 |   |   |   |   |   |   |   |   |   |   |
| Rate per g surface Pd at the peak, 22 °C, DI |   |   |   | 6.0734 | L/min per g of surface Pd. Flat from 3 to 8 nm, so the big particles are not "wrong sites". |   |   |   |   |   |   |   |   |   |
| Ammonia against particle size (powders) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Colloid lot |   | Size (nm) | Ammonia share | ln(size) | ln(share) |   |   |   |   |   |   |   |   |   |
| PdC-01 |   | 2.8 | 0.124 | 1.0296 | -2.0876 |   |   |   |   |   |   |   |   |   |
| PdC-02 |   | 4.1001 | 0.0756 | 1.411 | -2.5825 |   |   |   |   |   |   |   |   |   |
| PdC-03 |   | 6.2003 | 0.0422 | 1.8246 | -3.1651 |   |   |   |   |   |   |   |   |   |
| PdC-04 |   | 8.3003 | 0.0268 | 2.1163 | -3.621 |   |   |   |   |   |   |   |   |   |
| Exponent: share = A x size^n |   |   |   | -1.4079 |   |   |   |   |   |   |   |   |   |   |
| A |   |   |   | 0.5391 |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Bead model**

| How much of the metal the water can reach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Slab (Thiele) model for a metal-bearing shell. One number is fitted: the diffusivity of nitrate inside the bead. It must explain all six bead and crushed-bead runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrate diffusivity in the bead at 22 °C (cm²/s) |   |   |   | 0 | Fitted: lowest sum of squared errors below. Re-run with Goal Seek or Solver if you change the data. |   |   |   |   |   |   |   |   |   |   |
| Extra ammonia from a diffusion-limited bead, slope a |   |   |   | 0.2555 | Bead share = powder share x (1 + a x (1/use − 1)). Fitted below through zero. |   |   |   |   |   |   |   |   |   |   |
| Run | Catalyst | Metal depth (µm) | Bead radius (µm) | Temp (°C) | Pd (wt%) | Shell share of bead volume | Powder rate at this temp (L/min/g) | Rate constant in shell (1/s) | Diffusivity at this temp (cm²/s) | Thiele number | Use of metal, model | Bead rate, model | Bead rate, measured | Model / measured | Squared log error |
| B26-023 | TP-231 | 900 | 900 | 22.1 | 0.153 | 1 | 1.6613 | 0.0513 | 0 | 3.9359 | 0.2539 | 0.4218 | 0.4072 | 1.0359 | 0.0012 |
| B26-026 | TP-231 | 900 | 900 | 11.8 | 0.153 | 1 | 0.8725 | 0.0269 | 0 | 3.3085 | 0.3014 | 0.263 | 0.2537 | 1.0365 | 0.0013 |
| B26-027 | TP-231 | 900 | 900 | 34.9 | 0.153 | 1 | 3.483 | 0.1075 | 0 | 4.8506 | 0.2061 | 0.718 | 0.7648 | 0.9388 | 0.004 |
| B26-030 | TP-233 | 200 | 900 | 22.2 | 0.151 | 0.5295 | 1.6714 | 0.0961 | 0 | 2.85 | 0.3485 | 0.5825 | 0.6029 | 0.9662 | 0.0012 |
| B26-029 | TP-232 | 100 | 900 | 21.9 | 0.144 | 0.2977 | 1.6414 | 0.1601 | 0 | 2.0764 | 0.4667 | 0.766 | 0.8033 | 0.9536 | 0.0023 |
| B26-024 | TP-231 | 250 | 250 | 21.8 | 0.153 | 1 | 1.6315 | 0.0503 | 0 | 1.0879 | 0.7318 | 1.1939 | 1.0503 | 1.1368 | 0.0164 |
| Sum of squared errors |   |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.0264 |
| Check on real water, not used in the fit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Catalyst | Metal depth (µm) | Bead radius (µm) | Temp (°C) | Pd (wt%) | Shell share of bead volume | Powder rate in adit water (L/min/g) | Rate constant in shell (1/s) | Diffusivity (cm²/s) | Thiele number | Use of metal, model | Bead rate, model | Rate, measured | Measured / model |   |
| Basket, adit water (B26-036) | TP-232 | 100 | 900 | 4.7 | 0.144 | 0.2977 | 0.3844 | 0.0375 | 0 | 1.3028 | 0.662 | 0.2545 | 0.2469 | 0.9702 |   |
| Column B at the portal, first reading | TP-232 | 100 | 900 | 5.4 | 0.144 | 0.2977 | 0.4032 | 0.0393 | 0 | 1.3186 | 0.6571 | 0.2649 | 0.2081 | 0.7857 |   |
| Column A in Missoula, first reading | TP-232 | 100 | 900 | 11.7 | 0.144 | 0.2977 | 0.6122 | 0.0597 | 0 | 1.4691 | 0.6122 | 0.3748 | 0.2995 | 0.7992 |   |
| Packed bed against stirred basket (average of columns A and B) |   |   |   |   |   |   |   |   |   |   |   |   |   | 0.7924 | Both columns give 0.8 |

… (more columns in the original file)

**Sheet: Columns**

| Column tests |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same beads (TP-232, 114 g at 0.144 wt% Pd), same water source. A saw tote water that stood open and stirred. B saw the adit line direct. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pd in each column (g) |   |   | 0.1642 |   |   |   |   |   |   |   |   |   |   |   |   |
| Column A, Missoula, tote water, 12 °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Temp (°C) | Flow (mL/min) | NO3-N in | NO3-N out | NO2-N in | NO2-N out | NH3-N in | NH3-N out | Hardness in | Hardness out | Remarks | Rate (L/min per g Pd) | Ammonia share of N removed | ln(day) |
| 2026-03-02 | 1 | 11.7 | 38.1 | 22.9 | 6.3 | 0.2 | 0.6 | 2.2 | 3.55 | 128 | 125 |   | 0.2995 | 0.0833 | 0 |
| 2026-03-05 | 4 | 12.2 | 38.1 | 23.7 | 6.6 | 0.16 | 0.61 | 2.21 | 3.47 | 135 | 127 |   | 0.2967 | 0.0757 | 1.3863 |
| 2026-03-08 | 7 | 12.2 | 37.3 | 23.6 | 6.7 | 0.16 | 0.6 | 2.21 | 3.71 | 130 | 133 |   | 0.2861 | 0.0911 | 1.9459 |
| 2026-03-11 | 10 | 11.7 | 37.9 | 23.8 | 7 | 0.17 | 0.62 | 2.16 | 3.62 | 131 | 130 |   | 0.2825 | 0.0893 | 2.3026 |
| 2026-03-14 | 13 | 12 | 37.7 | 23.4 | 6.9 | 0.17 | 0.64 | 2.17 | 3.57 | 131 | 131 |   | 0.2805 | 0.0873 | 2.5649 |
| 2026-03-17 | 16 | 11.9 | 38.2 | 23.8 | 7.1 | 0.11 | 0.63 | 2.25 | 3.62 | 127 | 126 |   | 0.2815 | 0.0847 | 2.7726 |
| 2026-03-20 | 19 | 12 | 37.7 | 23.5 | 7.1 | 0.15 | 0.66 | 2.23 | 3.58 | 134 | 131 |   | 0.2749 | 0.085 | 2.9444 |
| 2026-03-23 | 22 | 12.1 | 37.9 | 23.3 | 7.2 | 0.18 | 0.67 | 2.21 | 3.61 | 128 | 132 |   | 0.2711 | 0.0897 | 3.091 |
| 2026-03-26 | 25 | 12.1 | 37.8 | 23.4 | 7.2 | 0.19 | 0.65 | 2.18 | 3.57 | 130 | 129 | tote 3 finished, on tote 4 | 0.2714 | 0.0883 | 3.2189 |
| 2026-03-29 | 28 | 12.1 | 37.3 | 23.8 | 7.3 | 0.17 | 0.56 | 2.2 | 3.5 | 127 | 131 |   | 0.2685 | 0.0807 | 3.3322 |
| 2026-04-01 | 31 | 11.9 | 37.7 | 23.7 | 7.5 | 0.14 | 0.74 | 2.13 | 3.43 | 130 | 131 |   | 0.2642 | 0.0833 | 3.434 |
| 2026-04-04 | 34 | 12 | 37.9 | 23.9 | 7.4 | 0.17 | 0.64 | 2.12 | 3.55 | 132 | 135 |   | 0.2707 | 0.0892 | 3.5264 |
| 2026-04-07 | 37 | 11.9 | 38.3 | 23.7 | 7.6 | 0.17 | 0.72 | 2.2 | 3.5 | 133 | 127 |   | 0.2653 | 0.0836 | 3.6109 |
| 2026-04-10 | 40 | 12.1 | 38.8 | 24.2 | 7.9 | 0.19 | 0.63 | 2.25 | 3.68 | 129 | 124 |   | 0.2646 | 0.0902 | 3.6889 |
| 2026-04-13 | 43 | 12 | 37.9 | 23.8 | 7.4 | 0.19 | 0.64 | 2.2 | 3.64 | 126 | 123 |   | 0.2697 | 0.0903 | 3.7612 |
| 2026-04-16 | 46 | 11.8 | 37.8 | 24.2 | 7.8 | 0.14 | 0.72 | 2.22 | 3.62 | 134 | 133 |   | 0.2607 | 0.0885 | 3.8286 |
| 2026-04-19 | 49 | 12 | 38 | 23.4 | 7.4 | 0.18 | 0.63 | 2.2 | 3.54 | 128 | 125 |   | 0.2665 | 0.0862 | 3.8918 |
| 2026-04-22 | 52 | 11.9 | 38.4 | 23.4 | 7.5 | 0.15 | 0.67 | 2.19 | 3.59 | 125 | 128 | tote 5 | 0.2662 | 0.091 | 3.9512 |
| 2026-04-25 | 55 | 11.7 | 37.6 | 23.6 | 7.7 | 0.19 | 0.73 | 2.28 | 3.57 | 128 | 131 |   | 0.2565 | 0.084 | 4.0073 |
| 2026-04-28 | 58 | 11.8 | 38.4 | 23.2 | 7.5 | 0.13 | 0.69 | 2.2 | 3.6 | 129 | 122 |   | 0.2642 | 0.0925 | 4.0604 |
| 2026-05-01 | 61 | 12.1 | 37.1 | 24.3 | 7.8 | 0.16 | 0.75 | 2.07 | 3.47 | 129 | 133 |   | 0.2568 | 0.088 | 4.1109 |
| 2026-05-04 | 64 | 11.8 | 38.1 | 23.7 | 7.6 | 0.17 | 0.65 | 2.27 | 3.53 | 127 | 127 |   | 0.264 | 0.0807 | 4.1589 |
| 2026-05-07 | 67 | 12 | 38 | 23.3 | 7.3 | 0.14 | 0.65 | 2.3 | 3.67 | 125 | 130 |   | 0.2687 | 0.0884 | 4.2047 |
| 2026-05-10 | 70 | 12.3 | 37.9 | 23.7 | 7.6 | 0.16 | 0.64 | 2.16 | 3.46 | 132 | 132 |   | 0.2626 | 0.0832 | 4.2485 |
| 2026-05-13 | 73 | 11.9 | 37.4 | 23.3 | 7.7 | 0.16 | 0.68 | 2.19 | 3.46 | 132 | 127 |   | 0.2523 | 0.0842 | 4.2905 |
| 2026-05-16 | 76 | 12.3 | 37.5 | 23.4 | 7.5 | 0.14 | 0.6 | 2.23 | 3.51 | 122 | 130 |   | 0.2599 | 0.0829 | 4.3307 |
| Aging with clean water: rate = first-day rate x (1 − b x ln(day)).  b = |   |   |   |   |   |   |   |   |   |   |   |   | 0.036 |   |   |
| Column B, portal, straight off the adit line, about 5 °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Temp (°C) | Flow (mL/min) | NO3-N in | NO3-N out | NO2-N in | NO2-N out | NH3-N in | NH3-N out | Hardness in | Hardness out | Remarks | Rate (L/min per g Pd) | Ammonia share of N removed | ln(day) |
| 2026-02-09 | 0.2 | 5.4 | 33.4 | 24.2 | 8.7 | 0.15 | 0.78 | 2.32 | 3.57 | 131 | 136 |   | 0.2081 | 0.0841 |   |
| 2026-02-10 | 1 | 5 | 32.9 | 24.6 | 9.2 | 0.17 | 0.82 | 2.23 | 3.47 | 132 | 135 |   | 0.1971 | 0.0841 |   |
| 2026-02-11 | 2 | 5.3 | 33.7 | 24.4 | 9.3 | 0.19 | 0.85 | 2.31 | 3.65 | 136 | 134 |   | 0.198 | 0.0928 |   |
| 2026-02-12 | 3 | 5.3 | 33.6 | 24.9 | 9.8 | 0.18 | 0.92 | 2.32 | 3.58 | 134 | 134 |   | 0.1909 | 0.0877 |   |
| 2026-02-13 | 4 | 5.2 | 32.9 | 24.3 | 9.8 | 0.13 | 0.81 | 2.38 | 3.49 | 137 | 129 |   | 0.182 | 0.0803 |   |
| 2026-02-14 | 5 | 5.3 | 33.3 | 23.9 | 9.9 | 0.17 | 0.84 | 2.23 | 3.39 | 133 | 131 | feed pump air-locked 40 min, cleared | 0.1788 | 0.087 |   |
| 2026-02-15 | 6 | 4.9 | 33.4 | 24.4 | 10.2 | 0.18 | 0.87 | 2.33 | 3.48 | 131 | 134 |   | 0.1775 | 0.0851 |   |
| 2026-02-16 | 7 | 5.1 | 33.5 | 24.5 | 11.1 | 0.18 | 0.98 | 2.38 | 3.45 | 131 | 132 |   | 0.1616 | 0.0849 |   |
| 2026-02-17 | 8 | 4.7 | 32.8 | 24.5 | 11.5 | 0.15 | 1.06 | 2.36 | 3.4 | 134 | 133 |   | 0.1511 | 0.086 |   |
| 2026-02-18 | 9 | 4.9 | 33.2 | 24.5 | 11.6 | 0.15 | 1.1 | 2.26 | 3.31 | 133 | 129 |   | 0.1512 | 0.0879 |   |
| 2026-02-19 | 10 | 5.3 | 33.1 | 25.2 | 12.5 | 0.21 | 1.15 | 2.3 | 3.29 | 135 | 133 |   | 0.1414 | 0.0842 |   |
| 2026-02-20 | 11 | 5.1 | 33.3 | 24.1 | 12.5 | 0.19 | 1.12 | 2.33 | 3.25 | 137 | 132 |   | 0.1332 | 0.0862 |   |
| 2026-02-21 | 12 | 5.1 | 32.7 | 24.1 | 13.1 | 0.2 | 1.01 | 2.28 | 3.11 | 135 | 132 |   | 0.1214 | 0.0815 |   |
| 2026-02-22 | 13 | 5.1 | 32.5 | 25.1 | 14.4 | 0.18 | 1.31 | 2.26 | 3.15 | 135 | 131 | stopped, citric acid 1%, 2 h recirc, rinsed. Spent acid: Ca 11 mg/L, Fe 0.6 mg/L | 0.11 | 0.093 |   |
| 2026-02-23 | 14 | 4.6 | 32.3 | 25 | 14.1 | 0.19 | 1.27 | 2.3 | 3.17 | 135 | 134 | acid wash made no odds | 0.1127 | 0.0886 |   |
| 2026-02-24 | 15.2 | 5.1 | 33.4 | 24.2 | 9.3 | 0.2 | 0.86 | 2.36 | 3.56 | 136 | 131 | NaOCl 20 mg/L, 4 h once-through, rinsed to no chlorine, back on feed | 0.1946 | 0.0843 |   |
| 2026-02-25 | 16 | 5.2 | 32.6 | 24.1 | 9.4 | 0.18 | 0.95 | 2.29 | 3.43 | 129 | 132 |   | 0.187 | 0.0818 |   |
| 2026-02-26 | 17 | 5 | 32.8 | 24.5 | 9.9 | 0.16 | 0.99 | 2.29 | 3.35 | 136 | 138 |   | 0.1811 | 0.077 |   |
| 2026-02-27 | 18 | 5.1 | 32.7 | 25 | 10.6 | 0.21 | 0.97 | 2.29 | 3.45 | 140 | 126 |   | 0.1709 | 0.085 |   |
| 2026-02-28 | 19 | 5.4 | 33.4 | 23.7 | 10.1 | 0.18 | 0.91 | 2.31 | 3.43 | 134 | 127 |   | 0.1735 | 0.087 |   |
| 2026-03-01 | 20 | 4.8 | 33.5 | 24.2 | 10.8 | 0.2 | 0.96 | 2.32 | 3.42 | 135 | 127 | pulled, road closing | 0.1646 | 0.087 |   |
| What killed column B: the sulfide estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loss of rate per day, before the washes (share of the starting rate) |   |   |   |   |   |   |   |   |   |   |   |   | 0.0344 |   |   |
| Water treated up to the bleach (L) |   |   |   |   |   |   |   |   |   |   |   |   | 724.639 |   |   |
| Bleach wash: hours, sulfate picked up (mg/L). The notes do not give the wash flow; taken as the column flow. |   |   |   |   |   |   |   |   |   |   |   | 4 | 3 |   |   |
| Sulfur burned off the beads (mg S) |   |   |   |   |   |   |   |   |   |   |   |   | 7.9555 |   |   |

… (19 more rows and more columns in the original file)

**Sheet: Water**

| Monthly mean adit water |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Live averages of the weekly sheet. The permit averages are monthly, so the design is checked month by month. |   |   |   |   |   |   |   |   |
| Month | Samples | Temp (°C) | NO3-N (mg/L) | NO2-N (mg/L) | NH3-N (mg/L) | DO (mg/L) | Chloride (mg/L) | NO3-N change on same month a year earlier |
| 2024-10-01 | 5 | 10.3 | 17.66 | 0.128 | 1.024 | 9.18 | 13.1 |   |
| 2024-11-01 | 3 | 8.4667 | 19.1667 | 0.1533 | 1.4567 | 9.7667 | 16.6667 |   |
| 2024-12-01 | 4 | 6.65 | 21.175 | 0.1725 | 1.9425 | 10.075 | 18.525 |   |
| 2025-01-01 | 5 | 5.3 | 22.68 | 0.206 | 2.224 | 10.3 | 22.08 |   |
| 2025-02-01 | 4 | 4.775 | 23.9 | 0.1825 | 2.275 | 10.2 | 22.65 |   |
| 2025-03-01 | 4 | 5.575 | 22.775 | 0.1925 | 2.085 | 10.2 | 21.175 |   |
| 2025-04-01 | 5 | 7.04 | 20.44 | 0.158 | 1.64 | 10.08 | 18.44 |   |
| 2025-05-01 | 4 | 8.875 | 14.85 | 0.1325 | 0.88 | 9.55 | 14.45 |   |
| 2025-06-01 | 4 | 10.8 | 13 | 0.1075 | 0.545 | 9.25 | 14.5 |   |
| 2025-07-01 | 5 | 12.06 | 15.16 | 0.1 | 0.544 | 9 | 13.4 |   |
| 2025-08-01 | 4 | 12.55 | 15.125 | 0.07 | 0.4075 | 8.825 | 13.825 |   |
| 2025-09-01 | 4 | 12.15 | 16.65 | 0.11 | 0.615 | 8.975 | 14.125 |   |
| 2025-10-01 | 5 | 10.28 | 17.78 | 0.118 | 0.988 | 9.3 | 14.62 | 0.12 |
| 2025-11-01 | 4 | 8.475 | 20.125 | 0.16 | 1.495 | 9.6333 | 15.325 | 0.9583 |
| 2025-12-01 | 4 | 6.8 | 22.575 | 0.185 | 1.8825 | 9.975 | 17.875 | 1.4 |
| 2026-01-01 | 4 | 5.2 | 24.55 | 0.195 | 2.2425 | 10.425 | 22.15 | 1.87 |
| 2026-02-01 | 4 | 4.825 | 24.675 | 0.2025 | 2.285 | 10.3 | 23.45 | 0.775 |
| 2026-03-01 | 4 | 5.35 | 24.525 | 0.2 | 2.0875 | 10.05 | 20.525 | 1.75 |
| 2026-04-01 | 5 | 6.5 | 22.28 | 0.166 | 1.594 | 9.8 | 18.32 | 1.84 |
| 2026-05-01 | 4 | 8.85 | 16.125 | 0.14 | 0.97 | 9.5 | 13.925 | 1.275 |
| 2026-06-01 | 4 | 10.65 | 14.525 | 0.1125 | 0.5425 | 9.275 | 13.575 | 1.525 |
| 2026-07-01 | 5 | 12.28 | 15.4 | 0.102 | 0.434 | 8.9 | 13.46 | 0.24 |
| 2026-08-01 | 4 | 12.825 | 15.6 | 0.09 | 0.39 | 8.9 | 13.425 | 0.475 |
| 2026-09-01 | 5 | 11.94 | 16.38 | 0.094 | 0.678 | 9.02 | 14.28 | -0.27 |
| 2026-10-01 | 4 | 10.05 | 18.65 | 0.105 | 0.99 | 9.45 | 14.525 | 0.87 |
| 2026-11-01 | 4 | 8.4 | 20.675 | 0.1525 | 1.4575 | 9.625 | 14.6 | 0.55 |
| Mean year-on-year change in nitrate (mg/L per year) |   |   |   |   |   |   |   | 0.9556 |
| Nitrate is creeping up about 1 mg/L a year. Ammonia and temperature are not moving. The pilot season is two winters after the last full one we have measured. |   |   |   |   |   |   |   |   |
| Noah's draft used the whole-year averages: |   | 8.8027 | 19.1625 |   |   |   |   |   |

… (3 more sheets in the original file: TEM sizes, Batch data, Adit weekly)

## Elk\_Saddle\_catalyst\_design\_report.docx

[Open the file](output/Elk_Saddle_catalyst_design_report.docx) · Word document, 268 KB

For Danielle Rose, Process Technology. Copies: Walter Johnson, Beatriz Owens, Jennifer Lane. 12 December 2026.

**Order 1,050 kg of palladium-indium beads from Bannock Range using the 50 oz Ed has set aside, and run the skid at 15 gpm.** At that flow it should meet both monthly nitrogen limits for Outfall 002 from 1 November 2027 through 31 March 2028. It will not do 30 gpm through the winter. It also needs two changes on the skid: a sulfide guard in the pre-filter, and the hydrogen saturator at 90 psig instead of 45.

The recipe

| **Item**                 | **Choice**                                | **Why**                                                                        |
|--------------------------|-------------------------------------------|--------------------------------------------------------------------------------|
| **Metals**               | Palladium with indium, In:Pd 0.076 atomic | Copper leaches: 12 µg/L out of the test column against a limit of 5.2          |
| **Particle size**        | 6 nm (Bannock grade C60)                  | Smaller particles make too much ammonia; 8 nm gives up flow                    |
| **Where the metal sits** | Outer 100 µm of the bead (EG-100)         | Deeper metal is wasted; a thinner layer is over the coater’s loading limit     |
| **Bead**                 | S-18 alumina, 1.8 mm                      | Low wear, no fines, no broken ends. The bead our columns ran on                |
| **Loading and ounces**   | 0.139 wt% Pd; **50.0 oz charged**         | Fills both vessels. 47 oz ends up on the beads, 3 oz comes back as filter cake |

What comes out in February, the hardest month, at 15 gpm (monthly averages, mg/L as N)

|                              | **Adit water in** | **Skid outlet** | **Permit limit** |
|------------------------------|-------------------|-----------------|------------------|
| **Total inorganic nitrogen** | 29.2              | **5.3**         | 6.0              |
| **Ammonia**                  | 2.3               | **3.4**         | 3.6              |

**Walter:** you asked for 30 gpm. Fifty ounces gives 15. The range runs from about 12.5 gpm if the luck is bad to 18 if it is good. Each extra 10 oz (\$11,450) buys a little over 2 gpm. Bannock cannot safely put more than about 74 oz in this layer, and that tops out near 21 gpm. Stay at 50. The skid can take more in early winter, so a 25 gpm run in November would give you a higher number to show.

**Beatriz:** ammonia is the tight one. The adit brings in 2.3 mg/L of your 3.6 before the skid adds any. The plan uses no bleach. Your DEQ notice should name palladium, indium, alumina, manganese dioxide filter media, hydrogen and carbon dioxide.

**Four things have to be true:**

1.  The guard, in V-110, takes out at least 95% of the sulfide that comes with the 2 West water. No guard has been tested yet. Without one, the skid goes over the limit by mid-December.

2.  The hydrogen saturator (S-150) runs at 90 psig. At 45 there is not enough hydrogen in the water, at any flow or with any catalyst.

3.  The 6 nm beads perform as the lab curve predicts. That exact recipe has not been made yet.

4.  The feed stops after a 2 West round until the nitrate spike has passed.

The first and third can be checked this winter, before any palladium leaves the vault. The plan is in section 7.

#### 1. What it will do, month by month

The permit averages are monthly, so each month is checked on its own water. The water is last winter’s monthly average plus 2 mg/L of nitrate, because nitrate has been rising about 1 mg/L a year and the pilot is two winters on. Each column is the end of the month, after that much wear and aging.

Table 1. The season at 15 gpm and 50 oz

|                                        | **Nov** | **Dec** | **Jan** | **Feb** | **Mar** |
|----------------------------------------|---------|---------|---------|---------|---------|
| **Water temperature, °C**              | 8.5     | 6.8     | 5.2     | 4.8     | 5.3     |
| **Nitrate in, mg/L as N**              | 22.1    | 24.6    | 26.6    | 26.7    | 26.5    |
| **Ammonia in**                         | 1.5     | 1.9     | 2.2     | 2.3     | 2.1     |
| **Nitrate out**                        | 0.5     | 0.9     | 1.5     | 1.7     | 1.7     |
| **Nitrite out**                        | 0.05    | 0.08    | 0.14    | 0.16    | 0.15    |
| **Ammonia out** (limit 3.6)            | 2.5     | 2.9     | 3.4     | 3.4     | 3.2     |
| **Total inorganic N out** (limit 6.0)  | 3.0     | 4.0     | 5.0     | 5.3     | 5.0     |
| **Most flow with total N at 5.5, gpm** | 28      | 21      | 17      | 16      | 16      |

Over the season that is 3.3 million gallons treated and about 630 lb of nitrogen removed.

(picture: Two charts. Left, monthly maximum flow falls from 28 gpm in November to 16 in February. Right, February flow rises from 13 gpm at 40 oz to 23 at 85 oz.)

Figure 1. Left: most flow by month. Right: what more palladium buys in February. Tan is where Bannock’s layer limit starts to bite if the layer comes in shallow; red is past the limit at any depth they would deliver.

**Why not 30.** These beads pushed to 30 gpm in February would let 7.4 mg/L of nitrate through, for a total of 11. Reaching 30 inside the limits would take about 125 oz. Bannock’s limit of 0.80 wt% palladium inside the layer is reached at 86 oz, or 74 oz if the layer comes in at the shallow end of its tolerance. Putting the metal deeper makes room for more of it, but pushes ammonia over 3.6. Going the other way, 40 oz leaves February at 13 gpm, right on the pump’s 12 gpm floor. Fifty is not padded.

**How sure is 15.** If the rate comes in 15% low, 15 gpm still makes 6.0 in February, with nothing to spare. Stack a 15% shortfall, one more mg/L of nitrate and a guard that only takes out 90%, and flow has to drop to 12.6. Stack the good luck and it is 18. The online nitrate at SP-4 tells you which way it is going, and P-101 can follow it.

#### 2. How the recipe was settled

##### Metals: indium, not copper

Pd-Cu was a little faster per gram at its best (TP-222), but made twice the ammonia of Pd-In on the same 4 nm colloid (14% of the nitrogen removed against 7.6%). The Pd-Cu column then put out 9 to 14 µg/L of copper day after day, and 26 after a night without hydrogen. The limit is 5.2.

##### Ratio: set it by the surface, not the total

Indium sits only on the palladium, so what matters is how much of the palladium surface it covers. The October draft compared all four colloid sizes at the same In:Pd of 0.115. That is right for 4 nm, but it smothers bigger particles, which have less surface per gram. Figure 2 shows the same runs counted both ways. Per surface atom, 3, 4 and 8 nm particles all peak at the same rate, at about 0.42 indium per surface palladium. For a 6 nm particle that works out to **In:Pd 0.076**.

(picture: Two scatter charts of rate against indium ratio. The left is scattered by particle size; the right collapses onto one curve peaking at 0.42.)

Figure 2. The same 14 powder runs at 22 °C. Counted against surface palladium, four particle sizes fall on one curve.

CO uptake backs this up. On the bare palladium sample (TP-201) it gives 4.1 nm, which matches the microscope. On TP-210 and TP-211 it looks like huge particles, but CO cannot stick where indium sits. The same 8 nm colloid with half the indium (TP-213) takes up nearly four times as much. Those samples were over-covered, not sintered.

##### Size: 6 nm, because of ammonia

Small particles turn more of the nitrate into ammonia: 12% at 3 nm, 7.6% at 4 nm, 4.2% at 6 nm and 2.7% at 8 nm. Beads run slightly higher than powders. About 25 mg/L of nitrogen has to go in February, and the adit has already used 2.3 of the 3.6 mg/L ammonia limit. So only about 5% can become ammonia.

Table 2. Bannock’s four sizes on February water, 50 oz, each at its own best In:Pd

| **Grade**       | **In:Pd** | **Ammonia share, beads** | **Ammonia out, mg/L** | **Most flow, gpm** | **Verdict**                 |
|-----------------|-----------|--------------------------|-----------------------|--------------------|-----------------------------|
| **C30, 3.0 nm** | 0.152     | 12.6%                    | 5.6 (at 15 gpm)       | none               | Over on ammonia at any flow |
| **C45, 4.5 nm** | 0.101     | 6.8%                     | 4.0                   | 17                 | Over on ammonia             |
| **C60, 6.0 nm** | 0.076     | 4.4%                     | 3.4                   | 16                 | **Meets both limits**       |
| **C80, 8.0 nm** | 0.057     | 2.9%                     | 3.0                   | 13                 | Meets both, 17% less flow   |

##### Depth, bead and loading

Nitrate reacts faster than it can soak into the bead, so metal near the centre does little. Spread to the centre (TP-231), the palladium worked at a quarter of its powder rate. In a 100 µm layer (TP-232) it worked at half, and at February temperature that rises to three quarters. A 50 µm layer would use the metal better still. At 50 oz, though, it would hold 0.88 wt% palladium, over Bannock’s 0.80 limit, and the first season’s 8 µm of wear would take 17% of the metal instead of 9%.

S-18 is the bead all our column work was done on. The 3.0 mm S-30 loses 15% of the flow. Carbon (TP-234) matched it for rate but sheds fines, and would lose about a quarter of its layer to wear. Titania was slow, made 17% ammonia and breaks at the ends. The vessels have to be filled to depth, which takes 1,042 kg, and 50 oz spread over a 1,050 kg lot is 0.139 wt%.

#### 3. From the bench to February

The bench rate is about ten times what a gram of palladium will do at the end of February. Each step down comes from our own runs or from Bannock’s sheet.

Table 3. Rate per gram of palladium, L/min per g

| **Step**                                           | **Factor** | **Rate** | **Source**                           |
|----------------------------------------------------|------------|----------|--------------------------------------|
| 6 nm powder at the best indium, 22 °C, clean water |            | 1.09     | Curve in Figure 2                    |
| Our water instead of clean water                   | × 0.71     | 0.77     | TP-205 on tote 6, three runs         |
| 4.8 °C instead of 22                               | × 0.33     | 0.25     | Powder runs, 5 to 35 °C: 44 kJ/mol   |
| Beads instead of powder                            | × 0.75     | 0.19     | Bead model, fits six runs within 14% |
| Packed bed instead of stirred basket               | × 0.79     | 0.15     | Columns A and B, first readings      |
| First-season wear                                  | × 0.91     | 0.14     | Bannock: 8 µm                        |
| 120 days of aging on clean feed                    | × 0.83     | 0.11     | Column A trend, run on from 76 days  |
| Sulfide that slips past the guard                  | × 0.94     | 0.11     | 5% of the column B rate of loss      |

With 1,451 g of palladium in the vessels, 0.107 L/min per g makes a bed strength of 155 L/min. Taking nitrate from 26.7 to the 1.9 mg/L that leaves total nitrogen at 5.5 then allows 15.6 gpm. The bead model was fitted on clean-water runs only. It then came within 3% of the cold basket run on adit water (B26-036) and within 2% of column B’s ammonia, which is a fair test of it.

#### 4. What happened to column B, and the guard

(picture: Line chart. Column A holds about 85 percent of its starting rate over 76 days. Column B falls to about half in two weeks, ignores an acid wash, and recovers to 93 percent after bleach.)

Figure 3. Same beads, same tap. The one difference that matters is that column A’s water stood open to the air.

Column B was poisoned by sulfide. It was not scale: hardness in equalled hardness out, pressure drop never moved, and the acid wash did nothing. It was not cold: the temperature held at 5 °C while the rate fell by nearly half. Bleach, which burns sulfur off palladium, brought it back to 93%, and the spent bleach carried 3 mg/L of extra sulfate. Mason smelled rotten eggs at the tap, and Dwight’s crew dewaters 2 West into this line from November to April, which is our whole season.

The sulfate works out to about 8 mg of sulfur on the beads, or roughly **11 µg/L of sulfide** in the adit line. The weekly samples cannot see anything below 50 µg/L, so “non-detect” never ruled it out. Eleven is enough. Unguarded, the skid would lose about 1% of its rate a day and go over 6.0 in mid-December.

**The fix is in V-110.** Take out the sand and load 16 ft³ of manganese-dioxide-coated filter media, of a grade that backwashes at 15 gpm/ft² or less. It still filters, and it oxidizes sulfide using the oxygen already in the water. At 15 gpm the water gets 8 minutes in the bed. This is a standard approach, but nothing in the folder proves it on our water at these levels, so it gets tested first (section 7).

**Bleach is not the backup.** Matching column B’s dose on one vessel takes about 700 g of chlorine. At the 20 mg/L Mason used, that is 9,300 gallons to haul away, and the cart holds 60. It also strips a little indium (14 µg/L in the spent bleach). A stronger wash would have to be proven on a column first, and Beatriz would need to know.

#### 5. Hydrogen

S-150 is the only source of hydrogen, and it loads the water only once. February water needs 5.2 mmol/L: 4.5 for the nitrate and 0.6 for the dissolved oxygen. At the portal’s thinner air (12.1 psia), 45 psig supplies 3.2. Nitrate would stall at about 12 mg/L whatever the catalyst. At 90 psig the supply is 5.6. The break-even is 82, so there is 9% to spare and no more pressure to be had.

**For Jennifer:** set S-150 to 90 psig, alarm at 87 and stop the feed at 84. The data sheet does not give the S-150 relief setting or P-101’s head at that pressure, so please check both. Buy the dissolved hydrogen probe for SP-4. The higher pressure also dissolves more CO2, so expect a pH near 6.3 at SP-4. It rises again once T-160 has blown the CO2 off, but keep that aeration running, because the permit floor is 6.0.

#### 6. Where this differs from Noah’s draft

Noah had the metal pair, the bead, the 100 µm layer, the bed mass and the 50 oz right. The differences:

| **Noah’s draft**                                      | **This design**                                 | **Why**                                                                                                                                                             |
|-------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.5 nm, In:Pd 0.115                                   | 6 nm, In:Pd 0.076                               | His beads would put out 4.0 mg/L of ammonia. He checked ammonia only against the 6.0 total, not its own 3.6 limit. At 6 nm his ratio would cut the flow by a third. |
| Big particles are the wrong sites, maybe sintered     | Same rate per surface atom, 3 to 8 nm           | They had too much indium on them (section 2).                                                                                                                       |
| Sized at 8.8 °C and 19.2 mg/L nitrate                 | 4.8 °C and 26.7 mg/L                            | Those are whole-year averages. The pilot runs in winter.                                                                                                            |
| Clean-water bead rate, 35 kJ/mol                      | Adit water, 44 kJ/mol, with bed, wear and aging | The 35 came from beads limited by diffusion, which hides part of the temperature effect.                                                                            |
| Column B: scale and cold. Antiscalant and citric acid | Sulfide. Guard bed                              | Citric acid did nothing; bleach worked (section 4).                                                                                                                 |
| Saturator: nothing to do                              | 90 psig                                         | At 45, hydrogen runs out halfway (section 5).                                                                                                                       |
| 30 gpm with 2x to spare                               | 15 gpm                                          | As drafted, total nitrogen would be about 16.5 mg/L at 30 gpm in February, two weeks after a fresh start.                                                           |

#### 7. Before the palladium leaves the vault, and after

2 West drains into the adit line from November to April, so this winter is the only chance to test the guard on the real water before the pilot.

| **When**                  | **What**                                                                                                                                                                                                                                             | **Who**             |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| **January**               | Make and run one 6 nm powder at In:Pd 0.076. Go if it gives at least 0.95 L/min per g Pd at 22 °C in clean water (1.09 expected) with no more than 4.7% ammonia                                                                                      | Lab                 |
| **January**               | Sample the adit line for sulfide, preserved in the field, by a method that reads to 2 µg/L or close to it. Catch first flow and running flow                                                                                                         | Mason, Beatriz      |
| **11 Jan to 19 Mar 2027** | Portal column of TP-232 beads behind 8 minutes of guard media, fed straight off the line. Pass: at least 80% of the first-day rate after 28 days. Column B would have been finished by then. If it fails, try granular iron oxide in the same window | Mason               |
| **By 26 March**           | Both pass: signed specification and 50.0 oz go to Bannock. Their prices hold to 31 March                                                                                                                                                             | Danielle, Donna, Ed |
| **Mid-July**              | Beads arrive, 16 weeks later. The last workable sponge date is about 11 June                                                                                                                                                                         | Donna               |
| **By 31 August**          | DEQ notice, at least 60 days before any discharge                                                                                                                                                                                                    | Beatriz             |
| **September, October**    | Guard media and beads loaded, 90 psig proven, probe in                                                                                                                                                                                               | Jennifer            |

**Running it.** Start at 15 gpm. From January on, trim the flow to hold nitrate at SP-4 at or below 1.9 mg/L (2.9 in November, 2.4 in December).

- Stop the feed when SP-1 reads above 28 mg/L. After the round on 13 November 2024 the adit hit 31.8 nitrate and 3.9 ammonia. The hydrogen cannot carry that, and the outlet would run near 10 against a daily maximum of 9.0. Ask Dwight to call before each round.

- Stop the feed at once if hydrogen is lost.

- Catch the bed backwash in a tote or settling tank; do not send it to the outfall. Wear puts about 4 oz of palladium (\$4,800) in it, most of it in November, and the permit bars spent catalyst. A vessel backwash draws about 74 gpm, so T-160 holds five minutes of it.

- Top the beds up with bare S-18 as they settle, so the distributors stay on the bed.

#### 8. Assumptions and open points

- **Not yet made:** 6 nm at In:Pd 0.076. The one 6 nm sample we have (TP-210) carried too much indium. It gives the ammonia figure directly and sits on the curve in Figure 2.

- **Sulfide estimate:** assumes the bleach went through column B at the normal 33 mL/min, since the notes do not say. The skid’s loss rate is scaled from column B’s decline, so it does not depend on this.

- **Nitrate:** assumed to keep rising 1 mg/L a year. If it stops, February gains about 1 gpm.

- **Hydrogen:** no run tested whether the rate slows as hydrogen runs low near the outlet. The SP-4 probe will show it.

- **Aging:** column A ran 76 days and was never backwashed. The season is 152, so aging is extended and wear is added on top.

- **Samples:** 7.5 kg of the lot is allowed for tests and retains. The 50 kg of bare beads is a judgment.

- **Cost:** Bannock’s bill is about \$90,750 (beads, toll, spare beads, one activity test). The metal is \$57,250 at \$1,145/oz, mostly recovered later. Guard media, the probe and the winter tests are not priced.

The arithmetic is in Elk_Saddle_catalyst_calcs.xlsx. Change the flow or the ounces on the Inputs sheet and the season recalculates.

Catalyst specification: Pd-In on S-18 alumina beads

To: Bannock Range Catalyst Works, Pocatello, Idaho (customer 2207). From: Tenderfoot Palladium Company. Use: PS-07 water treatment skid. Rev 0, 12 December 2026. Based on your capability sheet CS-14 rev F.

**This is a new recipe. Do not repeat lot 2207-03.** The colloid size and the indium ratio are both different.

##### 1. Make

| **Item**                | **Requirement**                                                                                                                                    |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| **Support**             | S-18 gamma alumina sphere, 1.8 mm (1.7 to 1.9 mm)                                                                                                  |
| **Lot**                 | One recipe, one lot, 1,050 kg dry basis                                                                                                            |
| **Palladium to charge** | 50.0 troy oz (1,555 g) contained Pd, sponge supplied by Tenderfoot. At 94% yield: 1,462 g (47.0 oz) on the beads                                   |
| **Average Pd**          | 0.139 wt% of the dry bead                                                                                                                          |
| **Colloid**             | Grade C60, 6.0 nm mean diameter (TEM number average). Do not blend with another grade                                                              |
| **Metal depth**         | EG-100, 100 µm from the bead surface                                                                                                               |
| **Promoter**            | Indium only, by controlled surface reduction after the colloid is fixed. **In:Pd 0.076 atomic, to total Pd** (about 0.0114 wt% In on the dry bead) |
| **Keep out**            | No copper, tin or bismuth. No sulfur-bearing stabilizer, reagent or wash water at any step                                                         |
| **Also supply**         | 50 kg dry basis of bare S-18 from the same support batch, packed and marked separately                                                             |

##### 2. Release limits

Test a composite sample from across the lot. A result outside any limit rejects the lot unless Tenderfoot accepts it in writing.

| **Property**                          | **Target**    | **Accept**                | **Method**                          |
|---------------------------------------|---------------|---------------------------|-------------------------------------|
| **Average Pd, dry basis**             | 0.139 wt%     | 0.132 to 0.146 wt%        | ICP after aqua regia digestion      |
| **In:Pd, atomic**                     | 0.076         | 0.072 to 0.080            | ICP, same digestion                 |
| **Colloid mean diameter**             | 6.0 nm        | 5.5 to 6.5 nm             | TEM, 200 particles, before promoter |
| **Colloid spread (std. dev. / mean)** | 15%           | 20% or less               | Same count                          |
| **Metal depth, mean**                 | 100 µm        | 85 to 115 µm              | EPMA, 20 beads                      |
| **Pd inside the metal layer**         | 0.47 wt%      | 0.80 wt% or less          | From ICP Pd and mean EPMA depth     |
| **CO uptake, reduced bead**           | 1.3 µmol/g    | 1.1 to 1.6 µmol/g         | CO pulse, 35 °C                     |
| **Crush strength, mean**              | 48 N          | 43 N or more              | Single bead                         |
| **Fines below 0.5 mm**                | None          | 0.2 wt% or less           | Sieve, dry basis                    |
| **Rate constant, k**                  | 0.021 per min | **0.018 per min or more** | Activity test, section 3            |
| **Ammonia made**                      | 4.9%          | **5.7% or less**          | Activity test, section 3            |
| **Dry mass delivered**                | 1,050 kg      | 1,040 to 1,060 kg         | Weight and moisture                 |

**Hold point.** Measure the colloid before it goes on the beads. If the mean is outside 5.5 to 6.5 nm, stop and call us. The indium ratio is set for 6 nm and is wrong for any other grade.

##### 3. Activity test (customer test, one per lot)

Use 10.0 g (dry basis) of whole finished beads from the composite, kept wet, in a spinning basket at 800 rpm. Charge 400 mL of deionized water with 2 mM NaHCO3 and 25 mg/L nitrate-N as NaNO3; Tenderfoot will supply this water. Hold 22 °C (within 0.5 °C) under 98% H2 / 2% CO2 at a constant 45 psig. Sample at 0, 5, 10, 20, 30, 45 and 60 minutes for nitrate, nitrite and total ammonia.

k is minus the slope of ln(nitrate-N) against time. At the pass mark, 34% of the nitrate is left at 60 minutes. Ammonia made is the rise in ammonia-N divided by the fall in nitrate-N plus nitrite-N, from 0 to 60 minutes.

##### 4. Pack, ship and records

- Ship reduced and water-wet, in deionized water, in new lined and sealed drums with nitrogen in the headspace. Do not let the beads dry out or freeze.

- Mark each drum with lot number, net wet and dry mass, and “Pd-In on alumina, reduced, keep wet, do not freeze”. Include the safety data sheet.

- Send the certificate with every result above, the palladium balance in troy ounces, and the raw TEM and EPMA data. **Ship only after Tenderfoot releases the lot in writing.**

- Keep a retain sample for two years. Return the palladium left in filter cake to Tenderfoot’s account after refining.

- Any change to material, method or limit needs written approval first. Destination and delivery date are on the purchase order.

[TABLE]
