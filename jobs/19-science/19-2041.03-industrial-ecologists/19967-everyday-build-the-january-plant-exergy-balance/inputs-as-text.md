# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EM-07\_exergy\_method\_rev2.docx

[Open the file](inputs/EM-07_exergy_method_rev2.docx) · Word document, 40 KB

| **Document**            | **EM-07 Rev. 2**                                                    |
|-------------------------|---------------------------------------------------------------------|
| Applies to              | Digestion and CHP plant, drawing PFD-100 Rev. C                     |
| Prepared by             | Agnieszka Reyes                                                     |
| Approved by             | Stephanie Abernathy                                                 |
| Change in this revision | Engine 2 added. Dump radiator and building heat metered separately. |

#### 1. Purpose

This method fixes the conventions for the monthly exergy balance, so that one month can be set against another. The balance states the maximum work obtainable from what enters the plant, how much of it leaves as power and useful heat, how much is rejected, and how much is destroyed inside each control volume.

#### 2. Control volumes

| **CV**           | **Covers**                                                                  | **In**                                 | **Out**                                        |
|------------------|-----------------------------------------------------------------------------|----------------------------------------|------------------------------------------------|
| 1 Digestion      | Feed heating, both digesters, gas holder, H2S media, gas chiller and blower | Feed, digester heating, power EQ-110   | Conditioned biogas, digestate                  |
| 2 CHP            | Engines 1 and 2 with jacket and exhaust heat exchangers                     | Biogas to engines, power EQ-250        | Gross power, CHP hot water, stack gas          |
| 3 Boiler         | Hot water boiler                                                            | Biogas to boiler                       | Boiler hot water                               |
| 4 Flare          | Enclosed flare                                                              | Biogas to flare                        | None                                           |
| 5 Hot water loop | Headers, pumps, dump radiator                                               | CHP and boiler hot water, power EQ-450 | Digester heating, building heat, dump radiator |

The plant boundary is the envelope of the five. The depackaging hall and offices (EQ-900) are outside it: their power is not an auxiliary, and building heat counts as a product at the meter.

#### 3. Reference environment

T0 = 55.0 °F (12.8 °C, 285.93 K), the long-run annual mean for the site, held fixed for every month. P0 = 1 atm. Chemical exergies are standard values at 25 °C and are not corrected to T0. The mixing term for gases is taken at 298.15 K.

#### 4. Time basis

- Calculate stream exergy day by day and sum to the month. Do not work from monthly mean temperatures.

- A lab composite applies to every day in its sampling period.

- Close the control volumes on monthly totals only. Digester holdup shifts too much between days for a daily balance to mean anything. Change in holdup over the month is taken as zero.

#### 5. Constants

| **Quantity**                                                   | **Value**                          |
|----------------------------------------------------------------|------------------------------------|
| Chemical exergy: CH4 / CO2 / N2 / O2                           | 831.6 / 19.87 / 0.72 / 3.97 kJ/mol |
| Lower heating value of CH4                                     | 802.3 kJ/mol                       |
| Chemical exergy of organic matter in slurry and digestate      | 13.6 kJ per g total COD            |
| COD of methane                                                 | 64 g/mol                           |
| Standard cubic foot (60 °F, 14.696 psia)                       | 1.1953 mol                         |
| Specific heat, feed slurry / digestate                         | 3.90 / 4.10 kJ/kg·K                |
| Hot water loop (30% propylene glycol): specific heat / density | 3.90 kJ/kg·K / 993 kg/m³           |
| Specific heat, stack gas                                       | 1.09 kJ/kg·K                       |
| Combustion air                                                 | Dry, 20.95% O2, 28.96 g/mol        |

#### 6. Stream rules

- Feed and digestate: chemical exergy from COD plus physical exergy at line temperature. Density is the lab specific gravity times 1.000 kg/L.

- Biogas: chemical exergy of the dry ideal mixture. Moisture, H2S after the media, and gas pressure (under 2 psig) are neglected. Conditioned biogas is the sum of the four user meters. The raw header FT-201 is a check only.

- Hot water services: the exergy given up or delivered between supply and return, at the service meter.

- Stack gas: flow is not metered. Derive it for each engine from the fuel gas and the dry stack O2 by combustion balance, assuming complete combustion. Count physical exergy only.

- Power: exergy equals energy.

#### 7. Terms

| **Term**         | **Meaning**                                                                                                                            |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Rejected         | Exergy that crosses the plant boundary unused: digestate, flare gas, stack gas of both engines, dump radiator heat                     |
| Destroyed        | The remainder of each control volume balance. Unmetered losses (engine aftercooler and radiation, boiler stack, pipe losses) fall here |
| Net power        | Gross generation less EQ-110, EQ-250 and EQ-450                                                                                        |
| CV-1 efficiency  | Biogas ÷ (feed − digestate + digester heating + EQ-110)                                                                                |
| CV-2 efficiency  | (Gross power + CHP hot water) ÷ (biogas to engines + EQ-250)                                                                           |
| CV-3 efficiency  | Boiler hot water ÷ biogas to boiler                                                                                                    |
| CV-5 efficiency  | (Digester heating + building heat) ÷ (CHP and boiler hot water + EQ-450)                                                               |
| Plant efficiency | (Net power + building heat) ÷ feed                                                                                                     |

#### 8. Checks

| **Check**                                                            | **Tolerance** |
|----------------------------------------------------------------------|---------------|
| Raw header FT-201 against the sum of the four gas user meters        | ± 2%          |
| COD out (methane + digestate) against COD in, month                  | ± 5%          |
| Heat to the three loop users against heat from CHP and boiler, month | ± 3%          |
| Sum of CV destruction against destruction from the plant envelope    | Exact         |

#### 9. Reporting

- Monthly figures in MWh to one decimal, with the mean rate in kW over all calendar hours of the month.

- For rejected streams other than digestate, show energy beside maximum work: LHV for gas, sensible heat above T0 for stack gas, metered heat for the radiator.

- Sensitivity: repeat the stack gas and dump radiator figures with T0 set to the month's mean outdoor temperature (mean of the daily TT-001 values). The balance itself stays at 55.0 °F.

- The exergy flow (Grassmann) diagram is one landscape page, band widths to scale, destruction shown at each control volume.

## PFD-100\_revC.pdf

[Open the file](inputs/PFD-100_revC.pdf) · PDF, 42 KB

```
Feed heating
HX
Digesters
D-1, D-2
2 × 1.0 MG
H2S media,
chiller, blower
Gas holder
Flare
Engine 1
1,060 kWe
Engine 2
1,060 kWe
Boiler
Building heat
(outside plant)
Dump radiator
P
CV-1 DIGESTION
Feed slurry
Digestate
Power
Biogas
CV-4 FLARE
CV-2 CHP
Stack 1
Power 1
Stack 2
Power 2
CHP auxiliaries
Jacket and exhaust HX on each engine
CV-3 BOILER
CV-5 HOT WATER LOOP
Supply header
Return header
CHP hot water
Digester heating
Pumps and fans
Slurry
Biogas
Hot water supply
Hot water return
Electric power
Stack gas
TT-001 outdoor air
on roof station
EQ-900 depackaging
hall and offices,
outside plant
HOWLAND HOOK ORGANICS RECOVERY, INC.
Process flow diagram, digestion and CHP plant, with exergy control volumes
PFD-100   Rev. C   08 Dec 2025   Drawn P. Wallace   Checked A. Reyes   Not to scale
FT
101
TT
101
FT
201
FT
180
TT
180
EQ
110
FT
240
FT
210
FT
220
HR
210
HR
220
TT
215
AT
215
EQ
210
TT
225
AT
225
EQ
220
EQ
250
FT
230
FT
400
TT
401
TT
402
FT
420
TT
421
TT
422
FT
430
TT
431
TT
432
FT
440
TT
441
TT
442
FT
450
TT
451
TT
452
EQ
450
TT
001
```

## Quote\_CF-26-0117\_ORC.pdf

[Open the file](inputs/Quote_CF-26-0117_ORC.pdf) · PDF, 3 KB

```
Cohoes Falls Heat Power, Inc.
41 Saratoga Street, Cohoes, NY 12047
Quotation
CF-26-0117
Date
29 January 2026, valid 90 days
To
Denise Robertson, Purchasing, Howland Hook Organics Recovery, Inc., Staten Island,
New York, NY
Subject
Organic Rankine cycle module for hot water heat recovery, model HP-85
Rated point
Heat source
30% propylene glycol loop, taken ahead of the dump radiator
Flow
210 US gpm
Inlet / outlet temperature
194 °F / 158 °F
Condenser cooling
Air cooled, 55 °F ambient
Gross electrical output
85 kW
Module pump and condenser fans
11 kW
Net electrical output
74 kW
Electrical service
480 V, 3 phase, 60 Hz
Minimum heat input to run
450 kW thermal
Price and delivery
HP-85 module, skid mounted, with controls
$318,400
Air-cooled condenser
$46,900
Commissioning, 5 days on site
$14,500
Total, excluding tax, rigging, piping and interconnection
$379,800
Delivery
26 weeks from approved
submittals
Output is stated at the rated point only and will vary with source temperature, heat input and ambient
temperature. Performance is tested at the factory within ±3% of net output. Terms are 30% with order,
60% on shipment, 10% on commissioning.
Applications Engineering
Cohoes Falls Heat Power, Inc.
```

## lab\_results\_2026-01.csv

[Open the file](inputs/lab_results_2026-01.csv) · CSV table, 7 KB

| sample\_id | period\_from | period\_to | stream | analyte | result | unit | method | qualifier |
|---|---|---|---|---|---|---|---|---|
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | COD, total | 186 | g/L | SM 5220 D |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Total solids | 12.8 | % w/w | SM 2540 G |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Volatile solids | 11.6 | % w/w | SM 2540 G |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Specific gravity | 1.041 | - | SM 2710 F |   |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | pH | 4.6 | s.u. | SM 4500-H |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | COD, total | 46.1 | g/L | SM 5220 D |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Total solids | 4.9 | % w/w | SM 2540 G |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Volatile solids | 3.2 | % w/w | SM 2540 G |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Specific gravity | 1.014 | - | SM 2710 F |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | pH | 7.8 | s.u. | SM 4500-H |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Ammonia as N | 3910 | mg/L | SM 4500-NH3 |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Volatile fatty acids | 1120 | mg/L as HAc | SM 5560 C |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Methane | 60.4 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Carbon dioxide | 38.3 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Nitrogen | 1.1 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Hydrogen sulfide | 25 | ppmv | ASTM D5504 |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | COD, total | 191 | g/L | SM 5220 D |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Total solids | 13.1 | % w/w | SM 2540 G |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Volatile solids | 11.9 | % w/w | SM 2540 G |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Specific gravity | 1.043 | - | SM 2710 F |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | pH | 4.4 | s.u. | SM 4500-H |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | COD, total | 46.8 | g/L | SM 5220 D |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Total solids | 5.0 | % w/w | SM 2540 G |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Volatile solids | 3.3 | % w/w | SM 2540 G |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Specific gravity | 1.015 | - | SM 2710 F |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | pH | 7.8 | s.u. | SM 4500-H |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Ammonia as N | 3980 | mg/L | SM 4500-NH3 |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Volatile fatty acids | 1060 | mg/L as HAc | SM 5560 C |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Methane | 60.9 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Carbon dioxide | 37.9 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Nitrogen | 1.0 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Hydrogen sulfide | 31 | ppmv | ASTM D5504 |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | COD, total | 194 | g/L | SM 5220 D |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Total solids | 13.3 | % w/w | SM 2540 G |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Volatile solids | 12.0 | % w/w | SM 2540 G |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Specific gravity | 1.044 | - | SM 2710 F |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | pH | 4.5 | s.u. | SM 4500-H |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | COD, total | 47.9 | g/L | SM 5220 D |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Total solids | 5.1 | % w/w | SM 2540 G |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Volatile solids | 3.4 | % w/w | SM 2540 G |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Specific gravity | 1.016 | - | SM 2710 F |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | pH | 7.7 | s.u. | SM 4500-H |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Ammonia as N | 4050 | mg/L | SM 4500-NH3 |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Volatile fatty acids | 1240 | mg/L as HAc | SM 5560 C |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Methane | 61.2 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Carbon dioxide | 37.5 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Nitrogen | 1.1 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Hydrogen sulfide | 40 | ppmv | ASTM D5504 |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | COD, total | 188 | g/L | SM 5220 D |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Total solids | 12.9 | % w/w | SM 2540 G |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Volatile solids | 11.7 | % w/w | SM 2540 G |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Specific gravity | 1.042 | - | SM 2710 F |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | pH | 4.4 | s.u. | SM 4500-H |   |
| L26-021 | 2026-01-19 | 2026-01-25 | Digestate (S-180) | COD, total | 47.2 | g/L | SM 5220 D |   |
| L26-021 | 2026-01-19 | 2026-01-25 | Digestate (S-180) | Total solids | 5.0 | % w/w | SM 2540 G |   |
| L26-021 | 2026-01-19 | 2026-01-25 | Digestate (S-180) | Volatile solids | 3.3 | % w/w | SM 2540 G |   |

… (26 more rows in the original file)

## plant\_log\_2026-01.xlsx

[Open the file](inputs/plant_log_2026-01.xlsx) · Excel workbook, 16 KB

**Sheet: Daily**

| Howland Hook Organics Recovery, Inc. \| Digestion and CHP plant |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Historian daily export, 1 to 31 January 2026, plant day 00:00 to 24:00. Exported 02 Feb 2026 07:40 by C. Henderson |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Totals are midnight to midnight. Temperatures are flow-weighted daily means. Blank = no flow. \* = see Remarks. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | TT-001 | FT-101 | TT-101 | FT-180 | TT-180 | FT-201 | FT-210 | FT-220 | FT-230 | FT-240 | HR-210 | EQ-210 | TT-215 | AT-215 | HR-220 |
|   | Outdoor air, daily mean | Feed slurry to digesters, total | Feed slurry temperature | Digestate out, total | Digestate temperature | Raw biogas header, total | Biogas to Engine 1, total | Biogas to Engine 2, total | Biogas to boiler, total | Biogas to flare, total | Engine 1 run hours | Engine 1 gross generation | Engine 1 stack, after exhaust HX | Engine 1 stack O2, dry | Engine 2 run hours |
|   | °F | gal | °F | gal | °F | scf | scf | scf | scf | scf | h | kWh | °F | % vol | h |
| 2026-01-01 | 29.2 | 51890 | 45.4 | 53420 | 100.6 | 742900 | 362100 | 368900 | 0 | 8500 | 24 | 23679 | 349 | 7.8 | 24 |
| 2026-01-02 | 30.6 | 68810 | 45.8 | 53910 | 101.1 | 759700 | 369000 | 374000 | 0 | 13600 | 24 | 23916 | 349 | 7.9 | 24 |
| 2026-01-03 | 30.1 | 68200 | 44.5 | 58560 | 100.7 | 782900 | 376800 | 385000 | 0 | 9700 | 24 | 24574 | 355 | 8.2 | 24 |
| 2026-01-04 | 33.4 | 61250 | 45.5 | 60710 | 100.6 | 762500 | 367400 | 377400 | 0 | 7000 | 24 | 23954 | 353 | 8 | 24 |
| 2026-01-05 | 36.3 | 67850 | 47.5 | 62020 | 100.9 | 771100 | 374900 | 383300 | 0 | 9400 | 24 | 24652 | 354 | 7.7 | 24 |
| 2026-01-06 | 39.3 | 66840 | 48 | 61220 | 100.6 | 792600 | 381800 | 388500 | 0 | 17800 | 24 | 25226 | 354 | 7.9 | 24 |
| 2026-01-07 | 40.9 | 68500 | 49.8 | 60510 | 100.5 | 804900 | 384900 | 389900 | 0 | 24700 | 24 | 25213 | 353 | 7.9 | 24 |
| 2026-01-08 | 43.7 | 63720 | 48.6 | 60950 | 100.8 | 793600 | 337800 | 388900 | 0 | 61400 | 21 | 22122 | 354 | 8 | 24 |
| 2026-01-09 | 46.7 | 68020 | 48 | 60700 | 100.7 | 804300 | 384200 | 389600 | 0 | 26400 | 24 | 25135 | 352 | 7.8 | 24 |
| 2026-01-10 | 42.9 | 64010 | 47.2 | 59270 | 100.6 | 800200 | 386400 | 392900 | 0 | 8800 | 24 | 25396 | 354 | 7.7 | 24 |
| 2026-01-11 | 36.2 | 62310 | 45.7 | 57490 | 100.6 | 775100 | 377400 | 383800 | 0 | 10300 | 24 | 24815 | 353 | 7.9 | 24 |
| 2026-01-12 | 31.9 | 63090 | 46.2 | 56540 | 100.7 | 772400 | 383700 | 153400 | 10300 | 216000 | 24 | 25345 | 353 | 8 | 9.5 |
| 2026-01-13 | 29.9 | 55670 | 46 | 56430 | 100.6 | 734300 | 385600 | 0 | 25900 | 319500 | 24 | 25294 | 359 | 7.9 | 0 |
| 2026-01-14 | 33.7 | 57920 | 46.9 | 59200 | 100.6 | 722700 | 383700 | 178700 | 8300 | 143900 | 24 | 25304 | 351 | 7.9 | 11 |
| 2026-01-15 | 30.7 | 72590 | 46.2 | 58800 | 100.4 | 776800 | 377900 | 384500 | 0 | 8400 | 24 | 25008 | 360 | 7.8 | 24 |
| 2026-01-16 | 27.6 | 63870 | 45.2 | 60650 | 100.7 | 782300 | 379900 | 384800 | 0 | 11700 | 24 | 24914 | 357 | 7.7 | 24 |
| 2026-01-17 | 29.6 | 68150 | 45.9 | 61470 | 100.4 | 803500 | 385500 | 389500 | 0 | 20500 | 24 | 25246 | 352 | 7.8 | 24 |
| 2026-01-18 | 33.2 | 61820 | 45.7 | 60380 | 100.6 | 791600 | 379800 | 386900 | 0 | 19400 | 24 | 25140 | 354 | 8 | 24 |
| 2026-01-19 | 28.8 | 68140 | 46.6 | 63290 | 100.4 | 809700 | 385300 | 389100 | 0 | 26300 | 24 | 25174 | 356 | 7.8 | 24 |
| 2026-01-20 | 22.3 | 68440 | 45.1 | 62610 | 100.7 | 809100 | 384900 | 395500 | 0 | 20400 | 24 | 25169 | 358 | 7.8 | 24 |
| 2026-01-21 | 20.9 | 70500 | 41.4 | 61610 | 100.3 | 823400 | 385100 | 391500 | 0 | 37600 | 24 | 25294 | 354 | 7.9 | 24 |
| 2026-01-22 | 27 | 64650 | 46.8 | 63490 | 100.8 | 809200 | 276900 | 268700 | 27200 | 224400 | 17.2 | 18101 | 356 | 7.9 | 16.4 |
| 2026-01-23 | 29.8 | 66490 | 50.4 | 56710 | 100.8 | 803200 | 383900 | 390200 | 0 | 20700 | 24 | 25129 | 358 | 8 | 24 |
| 2026-01-24 | 18.7 | 67780 | 47.1 | 49160 | 101 | 800200 | 388100 | 392800 | 0 | 16000 | 24 | 25204 | 357 | 7.8 | 24 |
| 2026-01-25 | 16.7 | 41280 | 42.8 | 47830 | 100.4 | 691000 | 335900 | 339000 | 0 | 10400 | 24 | 21829 | 356 | 7.8 | 24 |
| 2026-01-26 | 21.1 | 30820 | 45.2 | 49050 | 101 | 563000 | 273700 | 279700 | 0 | 6800 | 24 | 17544 | 358 | 7.9 | 24 |
| 2026-01-27 | 20.2 | 56650 | 44 | 50240 | 101 | 581800 | 282600 | 288600 | 0 | 7400 | 24 | 18131 | 354 | 7.9 | 24 |
| 2026-01-28 | 16.8 | 71970 | 44.1 | 55190 | 101 | 668900 | 325400 | 327500 | 0 | 10100 | 24 | 20886 | 355 | 7.8 | 24 |
| 2026-01-29 | 13.8 | 72530 | 44.6 | 62080 | 100.4 | 734300 | 357800 | 363700 | 0 | 8100 | 24 | 23028 | 361 | 7.9 | 24 |
| 2026-01-30 | 15 | 69120 | 42.2 | 66240 | 100.8 | 788300 | 379500 | 385200 | 0 | 11300 | 24 | 24423 | 359 | 7.8 | 24 |
| 2026-01-31 | 18.8 | 66190 | 43.6 | 63190 | 100.4 | 806900 | 389200 | 397400 | 0 | 10000 | 24 | 25130 | 357 | 8 | 24 |

… (more columns in the original file)

**Sheet: Tag list**

| Tag | Description | Unit | Basis |
|---|---|---|---|
| TT-001 | Outdoor air, daily mean | °F | 24 h mean, roof station |
| FT-101 | Feed slurry to digesters, total | gal | Magmeter, volume at line temperature |
| TT-101 | Feed slurry temperature | °F | Flow-weighted daily mean |
| FT-180 | Digestate out, total | gal | Magmeter, volume at line temperature |
| TT-180 | Digestate temperature | °F | Flow-weighted daily mean |
| FT-201 | Raw biogas header, total | scf | Dry, corrected to 60 °F and 14.696 psia |
| FT-210 | Biogas to Engine 1, total | scf | Dry, corrected to 60 °F and 14.696 psia |
| FT-220 | Biogas to Engine 2, total | scf | Dry, corrected to 60 °F and 14.696 psia |
| FT-230 | Biogas to boiler, total | scf | Dry, corrected to 60 °F and 14.696 psia |
| FT-240 | Biogas to flare, total | scf | Dry, corrected to 60 °F and 14.696 psia |
| HR-210 | Engine 1 run hours | h | Engine controller |
| EQ-210 | Engine 1 gross generation | kWh | Revenue-grade meter |
| TT-215 | Engine 1 stack, after exhaust HX | °F | Mean over run hours |
| AT-215 | Engine 1 stack O2, dry | % vol | Mean over run hours, dry basis |
| HR-220 | Engine 2 run hours | h | Engine controller |
| EQ-220 | Engine 2 gross generation | kWh | Revenue-grade meter |
| TT-225 | Engine 2 stack, after exhaust HX | °F | Mean over run hours |
| AT-225 | Engine 2 stack O2, dry | % vol | Mean over run hours, dry basis |
| FT-400 | CHP hot water, total | gal | Magmeter, volume at loop temperature, 30% propylene glycol |
| TT-401 | CHP hot water supply | °F | Flow-weighted daily mean |
| TT-402 | CHP hot water return | °F | Flow-weighted daily mean |
| FT-420 | Boiler hot water, total | gal | Magmeter, volume at loop temperature, 30% propylene glycol |
| TT-421 | Boiler hot water supply | °F | Flow-weighted daily mean |
| TT-422 | Boiler hot water return | °F | Flow-weighted daily mean |
| FT-430 | Digester heating, total | gal | Magmeter, volume at loop temperature, 30% propylene glycol |
| TT-431 | Digester heating supply | °F | Flow-weighted daily mean |
| TT-432 | Digester heating return | °F | Flow-weighted daily mean |
| FT-440 | Building heat, total | gal | Magmeter, volume at loop temperature, 30% propylene glycol |
| TT-441 | Building heat supply | °F | Flow-weighted daily mean |
| TT-442 | Building heat return | °F | Flow-weighted daily mean |
| FT-450 | Dump radiator, total | gal | Magmeter, volume at loop temperature, 30% propylene glycol |
| TT-451 | Dump radiator supply | °F | Flow-weighted daily mean |
| TT-452 | Dump radiator return | °F | Flow-weighted daily mean |
| EQ-110 | Digestion and gas conditioning power | kWh | Panel submeter |
| EQ-250 | CHP auxiliaries power | kWh | Panel submeter |
| EQ-450 | Hot water pumps and radiator fans power | kWh | Panel submeter |
| EQ-900 | Depackaging hall and offices power | kWh | Panel submeter |

**Sheet: Remarks**

| Date | Shift | Remark | Initials |
|---|---|---|---|
| 2026-01-01 | Day | Holiday, reduced receiving. Feed from equalization tank only until 14:00. | CH |
| 2026-01-08 | Day | Engine 1 oil and filter change, 3 h down. | CH |
| 2026-01-12 | Day | Engine 2 tripped 09:30, cylinder 6 misfire. Left down. Boiler started on biogas 10:15. | AG |
| 2026-01-13 | Day | Engine 2 down all day, waiting on valve seat kit. Boiler on. Dump radiator valved off. Excess gas to flare. | CH |
| 2026-01-14 | Day | Engine 2 back on line 13:00. Boiler off 15:30. | CH |
| 2026-01-15 | Day | Engine 2 exhaust HX tubes were brushed during the outage. Stack running cooler. | CH |
| 2026-01-19 | Night | TT-452 transmitter failed. Handheld at the return flange 157 °F for the day, entered by hand. | AG |
| 2026-01-20 | Day | TT-452 still out, handheld 158 °F entered by hand. New transmitter fitted 16:00. | AG |
| 2026-01-22 | Day | Utility feeder relay operated 06:50, both engines off. E1 back 13:40, E2 back 14:25. Boiler on biogas in between. | CH |
| 2026-01-25 | Day | Snow. Receiving closed at noon. | CH |
| 2026-01-26 | Day | Snow. No inbound loads, feed cut to stretch the equalization tank. Engines derated to hold gas holder level. | AG |
| 2026-01-28 | Day | Receiving back to normal, catching up on feed. | CH |
