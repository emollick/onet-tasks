# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BJBT\_Schedule\_A\_Amendment\_4.pdf

[Open the file](inputs/BJBT_Schedule_A_Amendment_4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
BJBT / Tarryall  Schedule A, Amendment 4
Page 1 of 2
BIJOU BASIN TRANSPORT, LLC
SCAC BJBT    Brush, Colorado
Schedule A, Amendment 4: Truckload Rates
Transportation agreement BBT-1908 with Tarryall Livestock Nutrition, Inc. ("Shipper"). This amendment replaces
Amendment 3 in full. Effective August 1, 2026 through July 31, 2027.
1. Linehaul
Rate per billed mile, USD. One rate applies to all miles of the load, taken from the column the load's total billed miles
fall in. The minimum linehaul charge applies where miles times rate comes to less.
Origin
Minimum
1-250 mi
251-450 mi
451+ mi
GRE  Greeley, CO
$545.00
3.18
2.87
2.66
GCK  Garden City, KS
$535.00
3.13
2.79
2.61
SBF  Scottsbluff, NE
$560.00
3.27
2.92
2.74
2. Equipment and weight
Dry van or flatbed at carrier's option. Up to 48,000 lb gross cargo weight. Rates are per load and do not vary with
weight.
3. Fuel surcharge
Added per billed mile from the table on page 2, on every load, including loads moving at the minimum. Based on the
Rocky Mountain on-highway diesel price.
4. Accessorial charges
No change from Amendment 3.
Service
Code
Charge
Tarping
TRP
$60.00
Stop-off, each after the first
STP
$75.00
Appointment delivery
APT
$25.00
Detention, after 2 hours free
DET
As incurred
Redelivery
RDL
As incurred
For Bijou Basin Transport, LLC
For Tarryall Livestock Nutrition, Inc.
Pamela Castillo, Director of Pricing
Brian Simmons, Transportation Manager
Signed June 24, 2026
Signed June 26, 2026

--- page 2 of 2 ---
BJBT / Tarryall  Schedule A, Amendment 4
Page 2 of 2
Fuel surcharge table, USD per billed mile
Diesel price, USD/gal
Per mile
3.410 - 3.469
0.37
3.470 - 3.529
0.38
3.530 - 3.589
0.39
3.590 - 3.649
0.40
3.650 - 3.709
0.41
3.710 - 3.769
0.42
3.770 - 3.829
0.43
3.830 - 3.889
0.44
3.890 - 3.949
0.45
3.950 - 4.009
0.46
4.010 - 4.069
0.47
4.070 - 4.129
0.48
4.130 - 4.189
0.49
4.190 - 4.249
0.50
4.250 - 4.309
0.51
4.310 - 4.369
0.52
4.370 - 4.429
0.53
4.430 - 4.489
0.54
4.490 - 4.549
0.55
4.550 - 4.609
0.56
4.610 - 4.669
0.57
```

## LP-214\_Freight\_Adders\_Rev6.docx

[Open the file](inputs/LP-214_Freight_Adders_Rev6.docx) · Word document, 39 KB

#### LP-214 Delivered-Price Freight Adders

Owner: Manager, Freight and Pricing Systems. Revision 6, effective November 18, 2025.

##### 1. Purpose

Delivered prices to dealers are the plant price plus a freight adder in dollars per net ton. The adder recovers what the freight costs us, with no margin. Adders are reset February 1 and August 1 and whenever the Manager calls for it.

##### 2. Structure

There is one adder for each plant (GRE, GCK, SBF), zone (Z1 to Z5) and load class, 45 in all. The zone comes from the plant and the first three digits of the ship-to ZIP on the current zone chart.

| Load class | Net product weight  | Carrier schedule used |
|------------|---------------------|-----------------------|
| TL         | 40,000 lb and over  | BJBT truckload        |
| VOL        | 10,000 to 39,999 lb | MBFL                  |
| LTL        | Under 10,000 lb     | MBFL                  |

##### 3. Shipments used

Use the shipment register for the six full months before the reset. Use only shipments on delivered terms that were completed.

| TERMS | Meaning                       |
|-------|-------------------------------|
| DLV   | Delivered price, adder billed |
| CPU   | Customer pickup               |
| COL   | Collect, dealer's own carrier |
| IPT   | Transfer between plants       |

STATUS C is completed. STATUS V is a voided bill of lading; the order was reissued on another BOL.

##### 4. Calculation

**4.1** Re-rate each shipment at the carrier schedule that will be in force on the reset date. Use the schedule in section 2 for every shipment in the class, including those a backup carrier hauled. Use the billed miles and gross weight on the register.

**4.2** Add fuel from that carrier's table. Use one diesel price for all shipments: the average of the four most recent weekly prices in the fuel index log on the date of the request.

**4.3** For each of the 45 cells, divide total linehaul plus fuel by total net tons (2,000 lb).

**4.4** Where a cell has fewer than six shipments, rate one standard load from the table below instead, and divide by its net tons.

**4.5** Add the accessorial allowance. It is one figure per net ton for each load class, all plants together: actual accessorial charges on the shipments in section 3 divided by their net tons. Count LFT, LAD, STP, TRP and APT. Leave out DET and RDL, which are invoiced to the dealer separately.

**4.6** The sum is the calculated adder. Carry full precision to this point, then round to the cent.

**Standard loads for 4.4**

| Class | Net tons | Gross lb |
|-------|----------|----------|
| TL    | 22       | 45,500   |
| VOL   | 8        | 16,600   |
| LTL   | 2        | 4,150    |

| Zone           | Z1  | Z2  | Z3  | Z4  | Z5  |
|----------------|-----|-----|-----|-----|-----|
| Standard miles | 50  | 115 | 200 | 325 | 500 |

##### 5. From calculated to published adder

Compare the calculated adder with the adder now in force.

**5.1** Within 2 percent either way: keep the present adder.

**5.2** More than 15 percent above: publish the present adder times 1.15, rounded down to the quarter dollar. List the cell with the amount per ton the cap leaves uncovered. The VP Dealer Sales decides whether to release the rest.

**5.3** Anything else: publish the calculated adder rounded to the nearest quarter dollar. There is no limit on decreases.

##### 6. Pricing system load

Adders are held in the pricing system as condition type ZFRA and loaded by CSV. The load carries all 45 records, changed or not, because the old records expire. Keep the column order and formats of the last load. VALID_FROM is the reset date and VALID_TO is the day before the next reset, both YYYYMMDD. REF_TEXT is the procedure number and the cycle, for example LP-214 FEB26. Name the file ZFRA_load\_ and the reset date, YYYY-MM-DD.

##### 7. Revision history

| Rev | Date       | Change                                                                  |
|-----|------------|-------------------------------------------------------------------------|
| 4   | 05/2023    | Accessorial allowance pooled across plants                              |
| 5   | 11/2024    | Cap changed from 10 to 15 percent                                       |
| 6   | 11/18/2025 | Standard loads added for thin cells; DET and RDL removed from allowance |

## MBFL\_rate\_schedule\_2217-C.xlsx

[Open the file](inputs/MBFL_rate_schedule_2217-C.xlsx) · Excel workbook, 8 KB

**Sheet: Rates**

| MEDICINE BOW FREIGHT LINES (MBFL) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Contract rate schedule MBFL-2217-C   Shipper: Tarryall Livestock Nutrition, Inc.   Effective 08/01/2026 through 07/31/2027 |   |   |   |   |   |   |   |   |
| LTL and volume. Rates in USD per cwt of gross weight. Zones are shipper zone chart ZC-26. |   |   |   |   |   |   |   |   |
| Origin | Zone | Min charge | L1M<br>(under 1,000 lb) | 1M<br>(1,000) | 2M<br>(2,000) | 5M<br>(5,000) | 10M<br>(10,000) | 20M<br>(20,000) |
| GRE | Z1 | 112 | 10.86 | 8.14 | 5.98 | 3.96 | 2.51 | 1.56 |
| GRE | Z2 | 124 | 13.48 | 10.12 | 7.5 | 4.95 | 3.17 | 1.99 |
| GRE | Z3 | 139 | 16.12 | 12.5 | 9.27 | 6.14 | 4.08 | 2.48 |
| GRE | Z4 | 158 | 19.91 | 15.08 | 11.43 | 7.82 | 5.2 | 3.18 |
| GRE | Z5 | 182 | 23.95 | 18.57 | 14.02 | 9.81 | 6.62 | 4.23 |
| GCK | Z1 | 120 | 11.93 | 8.71 | 6.37 | 4.19 | 2.66 | 1.71 |
| GCK | Z2 | 133 | 14.47 | 10.78 | 7.91 | 5.36 | 3.45 | 2.11 |
| GCK | Z3 | 149 | 17.41 | 13.29 | 9.75 | 6.71 | 4.41 | 2.62 |
| GCK | Z4 | 170 | 21.22 | 16.14 | 12.31 | 8.35 | 5.61 | 3.49 |
| GCK | Z5 | 196 | 25.92 | 19.79 | 14.93 | 10.71 | 7.2 | 4.61 |
| SBF | Z1 | 116 | 11.5 | 8.28 | 6.24 | 4.15 | 2.56 | 1.64 |
| SBF | Z2 | 128 | 13.73 | 10.43 | 7.72 | 5.15 | 3.36 | 2.02 |
| SBF | Z3 | 144 | 16.81 | 12.79 | 9.47 | 6.32 | 4.21 | 2.52 |
| SBF | Z4 | 164 | 20.65 | 15.81 | 11.68 | 8.08 | 5.35 | 3.32 |
| SBF | Z5 | 188 | 24.62 | 19.44 | 14.4 | 10.26 | 6.86 | 4.44 |

**Sheet: Fuel**

| Fuel surcharge, percent of linehaul |   |   |
|---|---|---|
| Rocky Mountain on-highway diesel, USD/gal |   |   |
| From | To | Surcharge % |
| 3.4 | 3.449 | 19.5 |
| 3.45 | 3.499 | 20 |
| 3.5 | 3.549 | 20.5 |
| 3.55 | 3.599 | 21 |
| 3.6 | 3.649 | 21.5 |
| 3.65 | 3.699 | 22 |
| 3.7 | 3.749 | 22.5 |
| 3.75 | 3.799 | 23 |
| 3.8 | 3.849 | 23.5 |
| 3.85 | 3.899 | 24 |
| 3.9 | 3.949 | 24.5 |
| 3.95 | 3.999 | 25 |
| 4 | 4.049 | 25.5 |
| 4.05 | 4.099 | 26 |
| 4.1 | 4.149 | 26.5 |
| 4.15 | 4.199 | 27 |
| 4.2 | 4.249 | 27.5 |
| 4.25 | 4.299 | 28 |
| 4.3 | 4.349 | 28.5 |
| 4.35 | 4.399 | 29 |
| 4.4 | 4.449 | 29.5 |
| 4.45 | 4.499 | 30 |
| 4.5 | 4.549 | 30.5 |
| 4.55 | 4.599 | 31 |

**Sheet: Rules**

| Rules |   |
|---|---|
| 1 | Charges are figured on actual gross weight, including pallets and wrap. |
| 2 | Deficit weight applies: where the charge at the next weight break's minimum weight and rate is lower than the charge at actual weight, the lower charge applies. |
| 3 | The minimum charge applies after rule 2. |
| 4 | Fuel surcharge is a percent of the linehaul charge after rules 2 and 3. |
| 5 | Accessorial charges are unchanged from schedule MBFL-2217-B (liftgate 68.00, limited access 85.00, appointment 25.00, detention and redelivery as incurred). |
| 6 | Maximum 20 pallets or 40,000 lb net per shipment on this schedule. |

## ZFRA\_load\_2026-02-01.csv

[Open the file](inputs/ZFRA_load_2026-02-01.csv) · CSV table, 3 KB

| COND\_TYPE | PLANT | ZONE | LOAD\_CLASS | AMOUNT | CURR | PER | UOM | VALID\_FROM | VALID\_TO | REF\_TEXT |
|---|---|---|---|---|---|---|---|---|---|---|
| ZFRA | GRE | Z1 | TL | 25.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z1 | VOL | 46.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z1 | LTL | 118.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z2 | TL | 26.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z2 | VOL | 58.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z2 | LTL | 148.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z3 | TL | 34.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z3 | VOL | 71.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z3 | LTL | 198.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z4 | TL | 47.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z4 | VOL | 86.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z4 | LTL | 230.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z5 | TL | 66.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z5 | VOL | 130.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GRE | Z5 | LTL | 305.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z1 | TL | 25.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z1 | VOL | 47.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z1 | LTL | 122.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z2 | TL | 26.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z2 | VOL | 53.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z2 | LTL | 137.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z3 | TL | 36.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z3 | VOL | 66.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z3 | LTL | 171.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z4 | TL | 49.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z4 | VOL | 82.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z4 | LTL | 208.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z5 | TL | 65.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z5 | VOL | 129.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | GCK | Z5 | LTL | 290.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z1 | TL | 26.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z1 | VOL | 48.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z1 | LTL | 132.50 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z2 | TL | 31.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z2 | VOL | 55.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z2 | LTL | 151.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z3 | TL | 32.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z3 | VOL | 71.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z3 | LTL | 202.75 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z4 | TL | 49.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z4 | VOL | 97.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z4 | LTL | 232.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z5 | TL | 64.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z5 | VOL | 109.25 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |
| ZFRA | SBF | Z5 | LTL | 325.00 | USD | 1 | TN | 20260201 | 20260731 | LP-214 FEB26 |

## fuel\_index\_log\_2026.csv

[Open the file](inputs/fuel_index_log_2026.csv) · CSV table, 1 KB

| WEEK\_OF\_MON | DIESEL\_USD\_GAL | SERIES | ENTERED\_BY |
|---|---|---|---|
| 01/05/2026 | 3.612 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 01/12/2026 | 3.598 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 01/19/2026 | 3.604 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 01/26/2026 | 3.621 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 02/02/2026 | 3.647 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 02/09/2026 | 3.663 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 02/16/2026 | 3.689 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 02/23/2026 | 3.702 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 03/02/2026 | 3.731 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 03/09/2026 | 3.758 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 03/16/2026 | 3.749 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 03/23/2026 | 3.772 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 03/30/2026 | 3.791 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 04/06/2026 | 3.806 | Rocky Mtn on-hwy ULSD | CMORRIS |
| 04/13/2026 | 3.824 | Rocky Mtn on-hwy ULSD | CMORRIS |
| 04/20/2026 | 3.817 | Rocky Mtn on-hwy ULSD | CMORRIS |
| 04/27/2026 | 3.835 | Rocky Mtn on-hwy ULSD | CMORRIS |
| 05/04/2026 | 3.852 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 05/11/2026 | 3.871 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 05/18/2026 | 3.866 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 05/25/2026 | 3.884 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 06/01/2026 | 3.879 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 06/08/2026 | 3.893 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 06/15/2026 | 3.911 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 06/22/2026 | 3.902 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 06/29/2026 | 3.918 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 07/06/2026 | 3.934 | Rocky Mtn on-hwy ULSD | BSIMMONS |
| 07/13/2026 | 3.941 | Rocky Mtn on-hwy ULSD | BSIMMONS |

## shipment\_register\_2026H1.csv

[Open the file](inputs/shipment_register_2026H1.csv) · CSV table, 172 KB

| BOL\_NO | ORDER\_NO | SHIP\_DATE | PLANT | CUST\_NO | CUST\_NAME | CITY | ST | ZIP | TERMS | STATUS | LOAD\_CLASS | NET\_LB | GROSS\_LB | SCAC | BILLED\_MI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K520418 | 2260119 | 01/02/2026 | GCK | 102145 | Tumbling T Ranch Supply | Woodward | OK | 73801 | DLV | C | VOL | 28000 | 28910 | MBFL | 161 |
| K520419 | 2260127 | 01/02/2026 | GCK | 102171 | Meadowlark Ranch Supply | Elk City | OK | 73644 | DLV | C | TL | 46000 | 47495 | BJBT | 229 |
| K520420 | 2260128 | 01/02/2026 | GCK | 101807 | Harvest Moon Ag Center | Ulysses | KS | 67880 | DLV | C | LTL | 8000 | 8260 | MBFL | 46 |
| G410023 | 2260134 | 01/02/2026 | GRE | 100243 | Stockmen's Feed &amp; Supply | Fort Collins | CO | 80524 | DLV | C | VOL | 19750 | 20400 | MBFL | 25 |
| G410024 | 2260141 | 01/02/2026 | GRE | 100398 | Broken Wheel Ag Center | Brush | CO | 80723 | DLV | C | TL | 46000 | 47564 | BJBT | 68 |
| G410025 | 2260142 | 01/02/2026 | GRE | 100653 | Circle K Bar Livestock Supply | Trinidad | CO | 81082 | DLV | C | LTL | 4000 | 4130 | MBFL | 278 |
| G410027 | 2260147 | 01/02/2026 | GRE | 101137 | Windmill Farm &amp; Ranch | Laramie | WY | 82070 | DLV | C | VOL | 12000 | 12372 | MBFL | 94 |
| G410029 | 2260150 | 01/02/2026 | GRE | 100246 | North Fork Ag Center | Fort Collins | CO | 80524 | DLV | C | VOL | 33000 | 34105 | MBFL | 26 |
| G410030 | 2260153 | 01/02/2026 | GRE | 100840 | Circle K Bar Vet &amp; Ranch | Gunnison | CO | 81230 | DLV | C | VOL | 14000 | 14455 | MBFL | 212 |
| G410032 | 2260156 | 01/02/2026 | GRE | 100246 | North Fork Ag Center | Fort Collins | CO | 80524 | DLV | C | VOL | 18000 | 18585 | MBFL | 26 |
| G410033 | 2260160 | 01/02/2026 | GRE | 101671 | Dry Creek Farmers Elevator | Eaton | CO | 80615 | DLV | C | TL | 46000 | 47495 | BJBT | 9 |
| S630109 | 2260163 | 01/02/2026 | SBF | 103166 | Antler Livestock Supply | Philip | SD | 57567 | DLV | C | VOL | 24000 | 24780 | MBFL | 217 |
| K520421 | 2260172 | 01/05/2026 | GCK | 101740 | Bluestem Ranch Supply | Liberal | KS | 67901 | DLV | C | VOL | 22000 | 22748 | MBFL | 78 |
| G410034 | 2260175 | 01/05/2026 | GRE | 101533 | Bluestem Feed | Pocatello | ID | 83201 | DLV | C | TL | 43750 | 45180 | BJBT | 511 |
| G410035 | 2260182 | 01/05/2026 | GRE | 101273 | Grassland Ranch Supply | Rock Springs | WY | 82901 | DLV | C | TL | 44000 | 45430 | BJBT | 293 |
| G410036 | 2260189 | 01/05/2026 | GRE | 100398 | Broken Wheel Ag Center | Brush | CO | 80723 | DLV | C | TL | 44000 | 45364 | BJBT | 70 |
| G410037 | 2260194 | 01/05/2026 | GRE | 100558 | Two Rivers Ranch Supply | Pueblo | CO | 81003 | DLV | C | LTL | 6000 | 6195 | MBFL | 176 |
| S630110 | 2260195 | 01/05/2026 | SBF | 102904 | Grassland Farmers Elevator | Lusk | WY | 82225 | DLV | C | LTL | 5750 | 5945 | MBFL | 88 |
| S630111 | 2260197 | 01/05/2026 | SBF | 102975 | Iron Gate Feed &amp; Supply | Casper | WY | 82601 | DLV | C | VOL | 20000 | 20650 | MBFL | 185 |
| K520422 | 2260205 | 01/06/2026 | GCK | 102870 | Dry Creek Ranch Supply | Norfolk | NE | 68701 | DLV | C | TL | 46000 | 47495 | BJBT | 397 |
| K520423 | 2260213 | 01/06/2026 | GCK | 101968 | Sweetgrass Farm &amp; Ranch | Pratt | KS | 67124 | DLV | C | VOL | 34000 | 35105 | MBFL | 145 |
| K520424 | 2260214 | 01/06/2026 | GCK | 101794 | Wagon Road Livestock Supply | Scott City | KS | 67871 | DLV | C | LTL | 4000 | 4130 | MBFL | 44 |
| G410038 | 2260220 | 01/06/2026 | GRE | 100270 | North Fork Farmers Elevator | Longmont | CO | 80501 | DLV | C | LTL | 5250 | 5445 | MBFL | 33 |
| S630112 | 2260229 | 01/06/2026 | SBF | 102986 | Plum Creek Farm &amp; Ranch | Newcastle | WY | 82701 | DLV | C | TL | 42000 | 43302 | BJBT | 174 |
| S630113 | 2260236 | 01/06/2026 | SBF | 102904 | Grassland Farmers Elevator | Lusk | WY | 82225 | DLV | C | VOL | 20000 | 20650 | MBFL | 88 |
| S630114 | 2260244 | 01/06/2026 | SBF | 101137 | Windmill Farm &amp; Ranch | Laramie | WY | 82070 | DLV | C | LTL | 1750 | 1815 | MBFL | 132 |
| K520425 | 2260248 | 01/07/2026 | GCK | 101740 | Bluestem Ranch Supply | Liberal | KS | 67901 | DLV | C | TL | 46000 | 47495 | BJBT | 77 |
| G410039 | 2260256 | 01/07/2026 | GRE | 100398 | Broken Wheel Ag Center | Brush | CO | 80723 | DLV | C | VOL | 36000 | 37170 | MBFL | 69 |
| G410040 | 2260265 | 01/07/2026 | GRE | 100536 | Buckskin Farmers Elevator | Pueblo | CO | 81003 | DLV | C | LTL | 4000 | 4130 | MBFL | 178 |
| G410042 | 2260267 | 01/07/2026 | GRE | 101239 | Antler Farm &amp; Ranch | Rawlins | WY | 82301 | DLV | C | TL | 40000 | 41240 | BJBT | 197 |
| S630115 | 2260272 | 01/07/2026 | SBF | 103409 | Rafter J Ranch Supply | Great Falls | MT | 59401 | DLV | C | VOL | 20000 | 20650 | MBFL | 669 |
| S630116 | 2260276 | 01/07/2026 | SBF | 102963 | Broken Wheel Ranch Supply | Douglas | WY | 82633 | DLV | C | TL | 44000 | 45496 | BJBT | 131 |
| K520426 | 2260279 | 01/08/2026 | GCK | 101850 | Cottonwood Farmers Elevator | Goodland | KS | 67735 | DLV | C | TL | 46000 | 47495 | BJBT | 124 |
| K520427 | 2260284 | 01/08/2026 | GCK | 101937 | Circle K Bar Farmers Elevator | Pratt | KS | 67124 | DLV | C | VOL | 22000 | 22748 | MBFL | 144 |
| K520428 | 2260287 | 01/08/2026 | GCK | 100635 | Plum Creek Livestock Supply | Lamar | CO | 81052 | DLV | C | VOL | 26000 | 26845 | MBFL | 117 |
| K520429 | 2260292 | 01/08/2026 | GCK | 101937 | Circle K Bar Farmers Elevator | Pratt | KS | 67124 | DLV | C | LTL | 3600 | 3724 | MBFL | 139 |
| G410043 | 2260293 | 01/08/2026 | GRE | 101112 | Lazy R Ag Center | Kremmling | CO | 80459 | DLV | C | VOL | 28000 | 28868 | MBFL | 114 |
| G410045 | 2260294 | 01/08/2026 | GRE | 100500 | Broken Wheel Livestock Supply | Burlington | CO | 80807 | DLV | V | LTL | 7500 | 7760 | MBFL | 185 |
| G410046 | 2260294 | 01/08/2026 | GRE | 100500 | Broken Wheel Livestock Supply | Burlington | CO | 80807 | DLV | C | LTL | 7500 | 7760 | MBFL | 185 |
| G410048 | 2260301 | 01/08/2026 | GRE | 103122 | Circle K Bar Feed &amp; Supply | Belle Fourche | SD | 57717 | DLV | C | VOL | 34000 | 35054 | MBFL | 351 |
| G410049 | 2260309 | 01/08/2026 | GRE | 101406 | Cottonwood Farm &amp; Ranch | Elizabeth | CO | 80107 | DLV | C | TL | 44000 | 45496 | BJBT | 90 |
| S630117 | 2260312 | 01/08/2026 | SBF | 103191 | Two Rivers Ag Center | Winner | SD | 57580 | DLV | C | TL | 43750 | 45180 | BJBT | 273 |
| S630118 | 2260319 | 01/08/2026 | SBF | 102723 | Dry Creek Feed | Valentine | NE | 69201 | DLV | C | VOL | 26000 | 26845 | MBFL | 209 |
| S630120 | 2260325 | 01/08/2026 | SBF | 103252 | Iron Gate Livestock Supply | Mobridge | SD | 57601 | DLV | C | LTL | 3500 | 3630 | MBFL | 371 |
| K520431 | 2260330 | 01/09/2026 | GCK | 102298 | Rafter J Ag Center | Amarillo | TX | 79103 | DLV | C | TL | 44000 | 45430 | BJBT | 239 |
| K520432 | 2260339 | 01/09/2026 | GCK | 101807 | Harvest Moon Ag Center | Ulysses | KS | 67880 | DLV | C | LTL | 7750 | 7998 | MBFL | 45 |
| K520434 | 2260345 | 01/09/2026 | GCK | 100653 | Circle K Bar Livestock Supply | Trinidad | CO | 81082 | DLV | C | VOL | 14000 | 14455 | MBFL | 255 |
| K520435 | 2260353 | 01/09/2026 | GCK | 101757 | Chalk Bluff Ranch Supply | Liberal | KS | 67901 | DLV | C | VOL | 10000 | 10325 | MBFL | 77 |
| K520436 | 2260355 | 01/09/2026 | GCK | 102057 | Sandhill Livestock Supply | Emporia | KS | 66801 | DLV | C | TL | 43750 | 45114 | BJBT | 315 |
| K520437 | 2260363 | 01/09/2026 | GCK | 101841 | Grassland Livestock Supply | Colby | KS | 67701 | DLV | C | TL | 44000 | 45430 | BJBT | 122 |
| G410050 | 2260365 | 01/09/2026 | GRE | 101425 | Cottonwood Feed &amp; Supply | Castle Rock | CO | 80104 | DLV | C | LTL | 3600 | 3724 | MBFL | 87 |
| G410051 | 2260367 | 01/09/2026 | GRE | 100982 | Harvest Moon Feed | Craig | CO | 81625 | DLV | C | LTL | 7750 | 7998 | MBFL | 185 |
| S630121 | 2260368 | 01/09/2026 | SBF | 103429 | Two Rivers Feed &amp; Supply | Dickinson | ND | 58601 | DLV | C | VOL | 38000 | 39235 | MBFL | 411 |
| S630122 | 2260377 | 01/09/2026 | SBF | 102572 | Chalk Bluff Farm &amp; Ranch | Chadron | NE | 69337 | CPU | C | VOL | 24000 | 24780 | WCAL | 92 |
| K520438 | 2260385 | 01/12/2026 | GCK | 100615 | Dry Creek Vet &amp; Ranch | La Junta | CO | 81050 | DLV | C | TL | 44000 | 45364 | BJBT | 177 |
| K520439 | 2260391 | 01/12/2026 | GCK | 101366 | Lazy R Feed | Cortez | CO | 81321 | DLV | C | VOL | 20000 | 20650 | MBFL | 504 |
| K520440 | 2260399 | 01/12/2026 | GCK | 101850 | Cottonwood Farmers Elevator | Goodland | KS | 67735 | DLV | C | LTL | 3000 | 3130 | MBFL | 129 |
| K520441 | 2260405 | 01/12/2026 | GCK | 101841 | Grassland Livestock Supply | Colby | KS | 67701 | DLV | C | VOL | 22000 | 22715 | MBFL | 122 |
| K520443 | 2260410 | 01/12/2026 | GCK | 101937 | Circle K Bar Farmers Elevator | Pratt | KS | 67124 | DLV | C | LTL | 5600 | 5786 | MBFL | 143 |

… (1,214 more rows and more columns in the original file)

## zone\_chart\_ZC-26.xlsx

[Open the file](inputs/zone_chart_ZC-26.xlsx) · Excel workbook, 8 KB

**Sheet: ZC-26**

| Tarryall Livestock Nutrition - Freight Zone Chart ZC-26 |   |   |   |   |   |
|---|---|---|---|---|---|
| Delivery zone by ship-from plant and first three digits of ship-to ZIP. In force since 02/01/2026. NS = not served from that plant at delivered prices. |   |   |   |   |   |
| ZIP3 | Area | ST | From GRE (Greeley) | From GCK (Garden City) | From SBF (Scottsbluff) |
| 575 | Philip / Winner / Pierre | SD | Z4 | Z5 | Z4 |
| 576 | Mobridge | SD | Z5 | NS | Z4 |
| 577 | Rapid City / Belle Fourche / Hot Springs | SD | Z4 | Z5 | Z3 |
| 585 | Bismarck | ND | Z5 | NS | Z5 |
| 586 | Dickinson / Bowman | ND | Z5 | NS | Z4 |
| 591 | Billings | MT | Z5 | NS | Z5 |
| 593 | Miles City / Glendive | MT | Z5 | NS | Z5 |
| 594 | Lewistown / Great Falls | MT | NS | NS | Z5 |
| 665 | Manhattan | KS | Z5 | Z4 | Z5 |
| 668 | Emporia | KS | Z5 | Z4 | Z5 |
| 671 | Pratt | KS | Z5 | Z2 | Z5 |
| 674 | Salina / McPherson | KS | Z5 | Z3 | Z5 |
| 675 | Great Bend / Hutchinson | KS | Z5 | Z3 | Z5 |
| 676 | Hays | KS | Z4 | Z2 | Z4 |
| 677 | Colby / Goodland | KS | Z3 | Z2 | Z4 |
| 678 | Garden City / Dodge City / Scott City | KS | Z4 | Z1 | Z4 |
| 679 | Liberal | KS | Z4 | Z2 | Z5 |
| 687 | O'Neill / Norfolk | NE | Z5 | Z4 | Z4 |
| 688 | Broken Bow / Kearney / Grand Island | NE | Z4 | Z4 | Z4 |
| 690 | McCook | NE | Z4 | Z3 | Z3 |
| 691 | Sidney / Ogallala / North Platte | NE | Z3 | Z4 | Z2 |
| 692 | Valentine | NE | Z4 | Z5 | Z3 |
| 693 | Scottsbluff / Alliance / Chadron | NE | Z3 | Z4 | Z1 |
| 734 | Ardmore | OK | NS | Z5 | NS |
| 736 | Elk City | OK | Z5 | Z3 | NS |
| 737 | Enid | OK | Z5 | Z3 | Z5 |
| 738 | Woodward | OK | Z5 | Z3 | Z5 |
| 739 | Guymon | OK | Z4 | Z2 | Z5 |
| 746 | Ponca City | OK | Z5 | Z4 | NS |
| 769 | San Angelo | TX | NS | Z5 | NS |
| 790 | Dalhart / Perryton / Hereford | TX | Z5 | Z3 | Z5 |
| 791 | Amarillo | TX | Z5 | Z3 | Z5 |
| 794 | Lubbock | TX | Z5 | Z4 | NS |
| 796 | Abilene | TX | NS | Z5 | NS |
| 801 | Elizabeth / Castle Rock | CO | Z2 | Z4 | Z3 |
| 804 | Steamboat Springs / Walden / Kremmling | CO | Z2 | Z5 | Z3 |
| 805 | Fort Collins / Longmont | CO | Z1 | Z4 | Z3 |
| 806 | Eaton / Greeley | CO | Z1 | Z4 | Z2 |
| 807 | Fort Morgan / Sterling / Brush | CO | Z2 | Z4 | Z2 |
| 808 | Limon / Burlington / Calhan | CO | Z2 | Z3 | Z3 |
| 810 | Pueblo / La Junta / Lamar | CO | Z3 | Z3 | Z4 |
| 811 | Alamosa / Monte Vista | CO | Z4 | Z4 | Z4 |
| 812 | Salida / Gunnison / Canon City | CO | Z3 | Z4 | Z4 |
| 813 | Durango / Cortez | CO | Z4 | Z5 | Z5 |
| 814 | Montrose / Delta | CO | Z4 | Z5 | Z4 |
| 815 | Grand Junction | CO | Z4 | Z5 | Z4 |
| 816 | Craig | CO | Z3 | Z5 | Z4 |
| 820 | Cheyenne / Laramie | WY | Z2 | Z4 | Z2 |
| 822 | Wheatland / Torrington / Lusk | WY | Z3 | Z5 | Z1 |
| 823 | Rawlins | WY | Z3 | Z5 | Z3 |
| 825 | Riverton | WY | Z4 | NS | Z4 |
| 826 | Douglas / Casper | WY | Z3 | Z5 | Z3 |
| 827 | Gillette / Newcastle | WY | Z4 | Z5 | Z3 |
| 828 | Sheridan / Buffalo | WY | Z4 | NS | Z4 |
| 829 | Rock Springs | WY | Z4 | NS | Z4 |
| 832 | Pocatello | ID | Z5 | NS | Z5 |
| 833 | Twin Falls | ID | NS | NS | NS |

… (7 more rows in the original file)
