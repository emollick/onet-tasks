# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CT30\_charger\_bench\_data.xlsx

[Open the file](inputs/CT30_charger_bench_data.xlsx) · Excel workbook, 16 KB

**Sheet: Units**

| CT-30 charger study - units under test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bench: Engineering lab, E. Rivera. Sweeps run 30 Mar - 8 Apr 2026 per ES-014 rev C. |   |   |   |   |   |   |   |   |
| Option | Description | Make / model | Nameplate input | Nameplate output | Ports | Qty per CT-30 | Marking on label | Sample IDs |
| A | Current production adapter, silicon flyback, no PFC | Tarrant TA45-20C (our P/N 610-0452) | 100-240 V\~ 1.3 A | 20 V 2.25 A, 45 W | 1 | 30 | VI | A-1, A-2 |
| B | Value 65 W adapter, silicon, no PFC | Kelso K65V | 100-240 V\~ 1.7 A | 20 V 3.25 A, 65 W | 1 | 30 | VI | B-1, B-2 |
| C | 65 W adapter, GaN, no PFC | Voltreen GX65 | 100-240 V\~ 1.6 A | 20 V 3.25 A, 65 W | 1 | 30 | VI | C-1, C-2 |
| D | 6-port charger, GaN, active PFC front end | Harwick HM6-300 | 100-240 V\~ 3.6 A | 6 x 20 V 2.5 A, 300 W total, all ports at once | 6 | 5 | VI | D-1, D-2 |
| E | 48 V bus: one bulk supply (active PFC) feeding a USB-C PD module at each bay | Stratum PB1500-48 bulk supply | 100-240 V\~ 16 A | 48 V 31.25 A, 1500 W | - | 1 | none (built-in supply) | E-BULK |
| E | bay module for the above | Lumis DP45 module | 44-54 V DC | 20 V 2.25 A, 45 W | 1 | 30 | n/a | E-MOD1, E-MOD2 |

**Sheet: Sweeps**

| Run | Date | Option | Sample | Load % of nameplate | Vin (V) | Iin (A) | Pin (W) | PF | THD-I (%) | Vout (V) | Iout (A) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-03-30 | A | A-1 | 100 | 115.03 | 0.7468 | 50.313 | 0.586 | 135.1 | 19.871 | 2.2476 | OK |
| 1 | 2026-03-30 | A | A-1 | 75 | 115.04 | 0.5793 | 37.842 | 0.568 | 141.7 | 19.937 | 1.6874 | OK |
| 1 | 2026-03-30 | A | A-1 | 50 | 115.03 | 0.4012 | 25.445 | 0.551 | 148.2 | 19.996 | 1.1262 | OK |
| 1 | 2026-03-30 | A | A-1 | 25 | 115.01 | 0.219 | 12.912 | 0.513 | 163.9 | 20.055 | 0.5625 | OK |
| 1 | 2026-03-30 | A | A-1 | 10 | 114.89 | 0.1006 | 5.314 | 0.46 | 189.3 | 20.096 | 0.2249 | OK |
| 1 | 2026-03-30 | A | A-1 | 5 | 114.99 | 0.0545 | 2.685 | 0.428 |   | 20.103 | 0.1125 | OK |
| 1 | 2026-03-30 | A | A-1 | 2 | 114.98 | 0.0253 | 1.131 | 0.389 |   | 20.114 | 0.045 | OK |
| 1 | 2026-03-30 | A | A-1 | 1 | 115.03 | 0.015 | 0.6015 | 0.349 |   | 20.123 | 0.0225 | OK |
| 1 | 2026-03-30 | A | A-1 | 0 | 115.06 | 0.0077 | 0.062 | 0.07 |   | 20.128 | 0 | OK |
| 2 | 2026-03-30 | A | A-2 | 100 | 114.99 | 0.7464 | 50.389 | 0.587 | 134.8 | 19.891 | 2.2499 | OK |
| 2 | 2026-03-30 | A | A-2 | 75 | 115.03 | 0.5784 | 37.941 | 0.57 | 140.9 | 19.952 | 1.6888 | OK |
| 2 | 2026-03-30 | A | A-2 | 50 | 114.95 | 0.4036 | 25.518 | 0.55 | 148.6 | 20.018 | 1.127 | OK |
| 2 | 2026-03-30 | A | A-2 | 25 | 114.97 | 0.2204 | 12.905 | 0.509 | 165.7 | 20.08 | 0.5616 | OK |
| 2 | 2026-03-30 | A | A-2 | 10 | 114.94 | 0.1014 | 5.331 | 0.457 | 190.9 | 20.111 | 0.225 | OK |
| 2 | 2026-03-30 | A | A-2 | 5 | 115.02 | 0.0545 | 2.689 | 0.429 |   | 20.121 | 0.1126 | OK |
| 2 | 2026-03-30 | A | A-2 | 2 | 114.94 | 0.0254 | 1.134 | 0.388 |   | 20.136 | 0.045 | OK |
| 2 | 2026-03-30 | A | A-2 | 1 | 115.03 | 0.0149 | 0.6033 | 0.352 |   | 20.135 | 0.0225 | OK |
| 2 | 2026-03-30 | A | A-2 | 0 | 114.97 | 0.0077 | 0.062 | 0.07 |   | 20.142 | 0 | OK |
| 3 | 2026-03-31 | B | B-1 | 100 | 115.03 | 1.0897 | 75.409 | 0.602 | 129.5 | 19.766 | 3.2501 | VOID |
| 3 | 2026-03-31 | B | B-1 | 75 | 114.93 | 0.8315 | 55.809 | 0.584 | 135.8 | 19.858 | 2.4363 | VOID |
| 3 | 2026-03-31 | B | B-1 | 50 | 114.98 | 0.587 | 37.787 | 0.56 | 144.7 | 19.942 | 1.6252 | VOID |
| 3 | 2026-03-31 | B | B-1 | 25 | 115 | 0.3174 | 18.947 | 0.519 | 161.3 | 20.029 | 0.8125 | VOID |
| 3 | 2026-03-31 | B | B-1 | 10 | 115.02 | 0.1465 | 7.964 | 0.473 | 182.7 | 20.082 | 0.3251 | VOID |
| 3 | 2026-03-31 | B | B-1 | 5 | 114.99 | 0.0825 | 4.051 | 0.427 |   | 20.107 | 0.1626 | VOID |
| 3 | 2026-03-31 | B | B-1 | 2 | 115.01 | 0.0375 | 1.693 | 0.393 |   | 20.113 | 0.065 | VOID |
| 3 | 2026-03-31 | B | B-1 | 1 | 114.98 | 0.0226 | 0.9339 | 0.359 |   | 20.12 | 0.0325 | VOID |
| 3 | 2026-03-31 | B | B-1 | 0 | 114.98 | 0.0112 | 0.1283 | 0.1 |   | 20.119 | 0 | VOID |
| 4 | 2026-04-01 | B | B-1 | 100 | 114.96 | 1.0743 | 73.939 | 0.599 | 130.5 | 19.757 | 3.25 | OK |
| 4 | 2026-04-01 | B | B-1 | 75 | 114.93 | 0.8249 | 55.281 | 0.583 | 136.2 | 19.851 | 2.4381 | OK |
| 4 | 2026-04-01 | B | B-1 | 50 | 115.02 | 0.5743 | 36.962 | 0.56 | 144.7 | 19.945 | 1.6255 | OK |
| 4 | 2026-04-01 | B | B-1 | 25 | 114.99 | 0.3117 | 18.675 | 0.521 | 160.4 | 20.032 | 0.8119 | OK |
| 4 | 2026-04-01 | B | B-1 | 10 | 114.99 | 0.1441 | 7.8 | 0.471 | 183.7 | 20.083 | 0.325 | OK |
| 4 | 2026-04-01 | B | B-1 | 5 | 114.99 | 0.0801 | 3.944 | 0.428 |   | 20.095 | 0.1624 | OK |
| 4 | 2026-04-01 | B | B-1 | 2 | 114.84 | 0.0372 | 1.668 | 0.39 |   | 20.11 | 0.065 | OK |
| 4 | 2026-04-01 | B | B-1 | 1 | 115.02 | 0.0221 | 0.9138 | 0.359 |   | 20.118 | 0.0325 | OK |
| 4 | 2026-04-01 | B | B-1 | 0 | 115.05 | 0.0111 | 0.1276 | 0.1 |   | 20.119 | 0 | OK |
| 5 | 2026-04-01 | B | B-2 | 100 | 114.98 | 1.0642 | 73.933 | 0.604 | 128.8 | 19.784 | 3.2457 | OK |
| 5 | 2026-04-01 | B | B-2 | 75 | 114.99 | 0.8246 | 55.357 | 0.584 | 135.8 | 19.872 | 2.4379 | OK |
| 5 | 2026-04-01 | B | B-2 | 50 | 114.97 | 0.5779 | 37.059 | 0.558 | 145.5 | 19.963 | 1.6271 | OK |
| 5 | 2026-04-01 | B | B-2 | 25 | 115.03 | 0.3156 | 18.736 | 0.516 | 162.6 | 20.052 | 0.8134 | OK |
| 5 | 2026-04-01 | B | B-2 | 10 | 114.98 | 0.145 | 7.827 | 0.469 | 184.7 | 20.103 | 0.3255 | OK |
| 5 | 2026-04-01 | B | B-2 | 5 | 114.87 | 0.0801 | 3.946 | 0.429 |   | 20.121 | 0.1624 | OK |
| 5 | 2026-04-01 | B | B-2 | 2 | 114.97 | 0.0372 | 1.67 | 0.39 |   | 20.131 | 0.065 | OK |
| 5 | 2026-04-01 | B | B-2 | 1 | 115.11 | 0.0222 | 0.914 | 0.358 |   | 20.136 | 0.0325 | OK |
| 5 | 2026-04-01 | B | B-2 | 0 | 115.07 | 0.0111 | 0.1279 | 0.1 |   | 20.138 | 0 | OK |
| 6 | 2026-04-02 | C | C-1 | 100 | 115.05 | 1.0331 | 70.348 | 0.592 | 133 | 19.797 | 3.2524 | OK |
| 6 | 2026-04-02 | C | C-1 | 75 | 115.04 | 0.7949 | 52.703 | 0.576 | 138.7 | 19.876 | 2.4371 | OK |
| 6 | 2026-04-02 | C | C-1 | 50 | 114.92 | 0.5566 | 35.304 | 0.552 | 147.8 | 19.955 | 1.6255 | OK |
| 6 | 2026-04-02 | C | C-1 | 25 | 115.06 | 0.3091 | 17.925 | 0.504 | 167.9 | 20.042 | 0.8124 | OK |
| 6 | 2026-04-02 | C | C-1 | 10 | 115.07 | 0.145 | 7.478 | 0.448 | 195.8 | 20.089 | 0.3249 | OK |
| 6 | 2026-04-02 | C | C-1 | 5 | 115 | 0.079 | 3.79 | 0.417 |   | 20.102 | 0.1624 | OK |
| 6 | 2026-04-02 | C | C-1 | 2 | 114.91 | 0.0355 | 1.55 | 0.38 |   | 20.117 | 0.065 | OK |
| 6 | 2026-04-02 | C | C-1 | 1 | 115.03 | 0.0204 | 0.8005 | 0.341 |   | 20.117 | 0.0325 | OK |
| 6 | 2026-04-02 | C | C-1 | 0 | 115.07 | 0.0071 | 0.0411 | 0.05 |   | 20.128 | 0 | OK |
| 7 | 2026-04-02 | C | C-2 | 100 | 115.07 | 1.0305 | 70.385 | 0.594 | 132.3 | 19.813 | 3.2505 | OK |
| 7 | 2026-04-02 | C | C-2 | 75 | 114.99 | 0.7981 | 52.629 | 0.573 | 139.8 | 19.895 | 2.4334 | OK |
| 7 | 2026-04-02 | C | C-2 | 50 | 115.05 | 0.559 | 35.342 | 0.55 | 148.6 | 19.973 | 1.6262 | OK |
| 7 | 2026-04-02 | C | C-2 | 25 | 114.98 | 0.3097 | 17.905 | 0.503 | 168.4 | 20.056 | 0.8119 | OK |
| 7 | 2026-04-02 | C | C-2 | 10 | 114.89 | 0.1448 | 7.488 | 0.45 | 194.7 | 20.113 | 0.325 | OK |

… (49 more rows in the original file)

**Sheet: Cabinet temps**

| Cabinet temperature check, 9 Apr 2026. Closed CT-30 mock-up held at 40 C inside, each port loaded to 36 W for 3 h. |   |   |   |
|---|---|---|---|
| Option | Hottest outside surface (C) | Where | Remarks |
| A | 68.5 | Adapter top, mid shelf |   |
| B | 73 | Adapter top, mid shelf | Warm smell first hour, gone after |
| C | 66 | Adapter face by AC pins |   |
| D | 70.5 | Case top, over PFC stage | Needs the 1/2 in. standoff shown in maker instructions; tested with it |
| E | 64 | Bulk supply case near fan outlet | Bulk supply fan audible; bay modules 58 max |

**Sheet: Bench notes**

| 1 | Analyzer FCM asset 0318, cal due 11/2026. AC source at 115 V / 60 Hz. Electronic loads in constant current. |
|---|---|
| 2 | 30 min at 100% before each sweep, then stepped down. No-load figure is a 10 min average with the cable on and nothing attached. |
| 3 | Vout is at the far end of a 1 m USB-C cable, same cable lot for A to D and the E modules, so cable loss is in the numbers. |
| 4 | Run 3 (B-1) VOID. Pin channel was left on the 20 A range and not zeroed. Re-ran next morning as run 4, use that one. |
| 5 | Option D: all six ports loaded equally. Iout is the total of the six, Vout is the average of the six. |
| 6 | Option E: bulk supply and bay module swept separately. Runs 11 and 12 are DC in (Vin, Iin, Pin are the 48 V side), so no PF or THD. Only had one bulk supply to test. |
| 7 | THD not logged under 10% load, reading jumps around in burst mode. |
| 8 | CC-2 sequencer from stock measured by itself: 1.80 W, same with relays in or out. Draws that whenever the cart is plugged in. |

## CT30\_usage\_and\_costs.xlsx

[Open the file](inputs/CT30_usage_and_costs.xlsx) · Excel workbook, 7 KB

**Sheet: Usage**

| CT-30 typical year at a school |   |   |   |   |
|---|---|---|---|---|
| From the fall 2025 customer survey, 41 districts (AR, OK, MO, MS). Cart stays plugged into the wall all year. |   |   |   |   |
| Day type | Days per year | Hours docked per day | Hours empty per day | What is going on |
| School day | 178 | 16 | 8 | 30 laptops go in at 3:30 pm and come out at 7:30 am. Average battery at docking 35%. |
| Weekend or break, laptops in cart | 97 | 24 | 0 | Already charged, just sitting on the charger |
| Summer, cart empty | 90 | 0 | 24 | Plugged in, nothing docked |
| Total | 365 |   |   |   |
| Other figures |   |   |   |   |
| Laptops per cart | 30 |   |   |   |
| Average electric rate paid, \$ per kWh | 0.108 | Survey average, all-in |   |   |
| Service life we quote, years | 8 |   |   |   |
| CT-30 shipments, 2025 | 1140 | carts |   |   |
| Wall plug | NEMA 5-15 | One cord per cart |   |   |
| Dock log CB07 (24 Mar) was picked as the stand-in for every bay: started at 36%, same laptop model as most of the survey. |   |   |   |   |
| The sequencer only shifts when bank 2 starts. Everything is full long before morning either way, so ignore the shift when working out energy. |   |   |   |   |

**Sheet: Costs**

| Quoted cost, per piece, at 5,000 bays/yr volume. H. Castillo, 8 Apr 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Option | Item | Supplier | Qty per cart | Unit cost | Lead time (wk) | Quote ref |
| A | TA45-20C adapter | Tarrant | 30 | 14.2 | 6 | current PO 48817 |
| B | K65V adapter | Kelso | 30 | 11.85 | 9 | KQ-2291 |
| C | GX65 GaN adapter | Voltreen | 30 | 18.4 | 8 | VT26-0417 |
| D | HM6-300 6-port charger | Harwick | 5 | 109 | 10 | H-70356 |
| E | PB1500-48 bulk supply | Stratum | 1 | 298 | 14 | SP-10982 |
| E | DP45 bay module | Lumis | 30 | 11.4 | 12 | L-5530 |
| any | CC-2 two-bank sequencer | in house | 1 | 41.5 | - | std cost 2026, only if the cart needs two banks |
| AC outlet strips, cords and USB-C cables come out about even between options. Leave them out. |   |   |   |   |   |   |

## ES-014\_rev\_C\_Energy\_Screening.pdf

[Open the file](inputs/ES-014_rev_C_Energy_Screening.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Fourche Creek Mobile Products
ES-014 rev C
Engineering Standard. Printed copies are for reference only.
Page 1
ES-014 Energy Screening of Chargers and Power
Supplies
Rev
Date
Change
By
A
2019-08-12
First issue
B. Fisher
B
2022-02-03
Added multi-port chargers
B. Fisher
C
2025-10-20
Added DC bus systems (4.3) and yearly energy method (section 6)
S. Kaplan
1. Purpose
This standard sets how we test and compare chargers and power supplies that go into our carts and lockers. It
is a screening standard for choosing parts. It does not replace the maker's own DOE certification, and we do
not certify units here.
2. Test conditions
Input 115 V, 60 Hz. Warm up 30 minutes at full load. Test at 100, 75, 50, 25, 10, 5, 2 and 1 percent of
nameplate output current, then at no load. USB-C outputs are tested at 20 V with a 1 m cable, measured at the
far end of the cable. Multi-port chargers are tested with all ports loaded equally. Test two samples where
available and report the mean.
3. Measures
Average active efficiency is the plain average of the efficiencies at 100, 75, 50 and 25 percent load. 10%
efficiency is reported by itself. No-load power is the AC input with nothing connected to the output.
4. Limits
Every charger must meet the Required limits, which follow DOE Level VI. A new design should also meet the
Target limits. An existing part may stay in production if it meets Required only. Pn is nameplate output power in
watts.
4.1 Single-port chargers, 20 V output
Nameplate
Measure
Required
Target
Over 1 W to 49 W
Average active efficiency
0.071 x ln(Pn) - 0.0014 x Pn +
0.67
0.071 x ln(Pn) - 0.00115 x Pn +
0.67
10% efficiency
none
0.071 x ln(Pn) - 0.00115 x Pn +
0.57
No-load power
0.100 W
0.075 W
Over 49 W to 250 W
Average active efficiency
0.880
0.890
10% efficiency
none
0.790
No-load power
0.210 W
0.150 W

--- page 2 of 2 ---
Fourche Creek Mobile Products
ES-014 rev C
Engineering Standard. Printed copies are for reference only.
Page 2
4.2 Multi-port chargers, over 49 W total
Measure
Required
Target
Average active efficiency
0.860
0.890
10% efficiency
none
0.790
No-load power, per charger
0.300 W
0.300 W
4.3 DC bus systems
A built-in bulk supply with bay modules is not an external power supply, so Level VI does not apply and there is
no Required limit. Judge the whole chain, AC inlet to USB-C connector, with every bay of the cart loaded
equally. The load percentage is that of the bay module nameplate. Combine the two sweeps by calculation.
Measure
Target
Average active efficiency, whole chain
0.890
10% efficiency, whole chain
0.790
No-load power, whole cart, at the AC inlet
0.150 W per bay
5. Cart limits
5.1 Outlet current. A cart on a 15 A plug (NEMA 5-15) may draw no more than 12 A continuous at 115 V, with
all bays in the active bank at the highest steady charging load seen in the dock log. Add adapter input currents
directly. If the cart is over 12 A with all bays on, it needs the CC-2 sequencer, which splits the bays into two
equal banks.
5.2 Surface temperature. No more than 75 C on any outside surface of the charger, with the cabinet at 40 C
inside.
6. Yearly energy
6.1 Use a logged charging session for the bay load and apply the measured sweep to it minute by minute.
Between sweep points, interpolate input power against output power in a straight line. Use the mean of the
good samples.
6.2 Days when laptops stay docked and fully charged use the average power from the part of the log after the
battery reaches 100 percent. Hours when the cart is empty use no-load power.
6.3 Count everything that draws from the wall cord, including a sequencer where one is fitted. Report the
energy delivered to the laptops and the losses separately, then the total.
7. Reporting
A screening report gives the units tested, the efficiency curves, results against sections 4 and 5, the yearly
energy, the cost comparison where asked for, a recommendation, and what was not tested. Attach the
calculation workbook.
```

## Perkins\_greener\_CT-30.eml

[Open the file](inputs/Perkins_greener_CT-30.eml) · email, 1 KB

```
From: Peggy Perkins <pperkins@fourchecreekmobile.com>
To: Sandra Kaplan <skaplan@fourchecreekmobile.com>
Cc: Henry Castillo <hcastillo@fourchecreekmobile.com>
Date: Thu, 09 Apr 2026 10:42:00 -0500
Subject: Greener CT-30, what I need from engineering

Sandra,

Product review is Thursday the 23rd and the greener CT-30 is first on the list. I need to walk out with one charger option picked so Henry can place the sample order.

What I'd like to see from your side:

- Which option you would put in the cart, and why not the others
- What a school would save in a year, in kWh and dollars, and what the change does to our cost per cart. If it never pays back on the electric bill, just say so
- Whether the whole cart can charge at once from one regular 15 amp outlet. Schools complain about the two-bank wait more than anything else
- A number for the brochure. Marketing's draft says "uses up to 40% less energy." I would like to know what we can actually say and stand behind, compared with the cart we ship now

Samuel and Ronald will be in the room. They are not electrical people, so a page up front in plain language would help. The engineering can go behind it.

Usage figures and Henry's quotes are in the spreadsheet I sent over.

Thanks,
Peggy

Peggy Perkins
Product Manager, Carts and Lockers
Fourche Creek Mobile Products, Little Rock, AR
```

## dock\_log\_CB07\_2026-03-24.csv

[Open the file](inputs/dock_log_CB07_2026-03-24.csv) · CSV table, 50 KB

| # USB-C inline meter export | 1 min averages | meter between dock cable and laptop |   |   |   |   |
|---|---|---|---|---|---|---|
| # Device: CB07 | 11.6 in. Chromebook | 47.5 Wh battery | lid closed | docked 15:30 to 07:30 |   |   |
| timestamp | elapsed\_min | vbus\_V | ibus\_A | power\_W | energy\_Wh | battery\_pct |
| 2026-03-24 15:30 | 0 | 5.080 | 0.4100 | 2.083 | 0.035 | 36 |
| 2026-03-24 15:31 | 1 | 19.913 | 1.7989 | 35.821 | 0.632 | 37 |
| 2026-03-24 15:32 | 2 | 19.911 | 1.7960 | 35.760 | 1.228 | 38 |
| 2026-03-24 15:33 | 3 | 19.905 | 1.7897 | 35.624 | 1.821 | 39 |
| 2026-03-24 15:34 | 4 | 19.905 | 1.7964 | 35.757 | 2.417 | 40 |
| 2026-03-24 15:35 | 5 | 19.915 | 1.7942 | 35.731 | 3.013 | 41 |
| 2026-03-24 15:36 | 6 | 19.907 | 1.8089 | 36.010 | 3.613 | 42 |
| 2026-03-24 15:37 | 7 | 19.907 | 1.8038 | 35.908 | 4.212 | 43 |
| 2026-03-24 15:38 | 8 | 19.917 | 1.8093 | 36.036 | 4.812 | 44 |
| 2026-03-24 15:39 | 9 | 19.913 | 1.8020 | 35.883 | 5.410 | 46 |
| 2026-03-24 15:40 | 10 | 19.912 | 1.8135 | 36.110 | 6.012 | 47 |
| 2026-03-24 15:41 | 11 | 19.907 | 1.7997 | 35.827 | 6.609 | 48 |
| 2026-03-24 15:42 | 12 | 19.905 | 1.8047 | 35.923 | 7.208 | 49 |
| 2026-03-24 15:43 | 13 | 19.912 | 1.8103 | 36.047 | 7.809 | 50 |
| 2026-03-24 15:44 | 14 | 19.910 | 1.8106 | 36.049 | 8.409 | 51 |
| 2026-03-24 15:45 | 15 | 19.912 | 1.7991 | 35.824 | 9.007 | 52 |
| 2026-03-24 15:46 | 16 | 19.904 | 1.8200 | 36.225 | 9.610 | 53 |
| 2026-03-24 15:47 | 17 | 19.913 | 1.8126 | 36.094 | 10.212 | 55 |
| 2026-03-24 15:48 | 18 | 19.914 | 1.8017 | 35.879 | 10.810 | 56 |
| 2026-03-24 15:49 | 19 | 19.915 | 1.8088 | 36.022 | 11.410 | 57 |
| 2026-03-24 15:50 | 20 | 19.902 | 1.8198 | 36.218 | 12.014 | 58 |
| 2026-03-24 15:51 | 21 | 19.908 | 1.8073 | 35.980 | 12.614 | 59 |
| 2026-03-24 15:52 | 22 | 19.910 | 1.8092 | 36.021 | 13.214 | 60 |
| 2026-03-24 15:53 | 23 | 19.916 | 1.8050 | 35.948 | 13.813 | 61 |
| 2026-03-24 15:54 | 24 | 19.905 | 1.8087 | 36.002 | 14.413 | 62 |
| 2026-03-24 15:55 | 25 | 19.907 | 1.8106 | 36.044 | 15.014 | 64 |
| 2026-03-24 15:56 | 26 | 19.912 | 1.7966 | 35.774 | 15.610 | 65 |
| 2026-03-24 15:57 | 27 | 19.907 | 1.8152 | 36.135 | 16.212 | 66 |
| 2026-03-24 15:58 | 28 | 19.906 | 1.8191 | 36.211 | 16.816 | 67 |
| 2026-03-24 15:59 | 29 | 19.905 | 1.8014 | 35.857 | 17.413 | 68 |
| 2026-03-24 16:00 | 30 | 19.908 | 1.8119 | 36.071 | 18.015 | 69 |
| 2026-03-24 16:01 | 31 | 19.907 | 1.8097 | 36.026 | 18.615 | 70 |
| 2026-03-24 16:02 | 32 | 19.904 | 1.8164 | 36.154 | 19.218 | 71 |
| 2026-03-24 16:03 | 33 | 19.909 | 1.8121 | 36.077 | 19.819 | 73 |
| 2026-03-24 16:04 | 34 | 19.908 | 1.8152 | 36.137 | 20.421 | 74 |
| 2026-03-24 16:05 | 35 | 19.916 | 1.7975 | 35.799 | 21.018 | 75 |
| 2026-03-24 16:06 | 36 | 19.911 | 1.8049 | 35.937 | 21.617 | 76 |
| 2026-03-24 16:07 | 37 | 19.919 | 1.7970 | 35.794 | 22.213 | 77 |
| 2026-03-24 16:08 | 38 | 19.912 | 1.8064 | 35.969 | 22.813 | 78 |
| 2026-03-24 16:09 | 39 | 19.912 | 1.7943 | 35.728 | 23.408 | 79 |
| 2026-03-24 16:10 | 40 | 19.907 | 1.8037 | 35.906 | 24.007 | 80 |
| 2026-03-24 16:11 | 41 | 19.931 | 1.6135 | 32.159 | 24.543 | 81 |
| 2026-03-24 16:12 | 42 | 19.947 | 1.4226 | 28.377 | 25.016 | 82 |
| 2026-03-24 16:13 | 43 | 19.964 | 1.2625 | 25.205 | 25.436 | 83 |
| 2026-03-24 16:14 | 44 | 19.976 | 1.1473 | 22.918 | 25.818 | 84 |
| 2026-03-24 16:15 | 45 | 19.977 | 1.0560 | 21.096 | 26.169 | 84 |
| 2026-03-24 16:16 | 46 | 19.996 | 0.9732 | 19.460 | 26.494 | 85 |
| 2026-03-24 16:17 | 47 | 20.003 | 0.9068 | 18.139 | 26.796 | 85 |
| 2026-03-24 16:18 | 48 | 19.997 | 0.8483 | 16.963 | 27.079 | 86 |
| 2026-03-24 16:19 | 49 | 20.014 | 0.7959 | 15.929 | 27.344 | 86 |
| 2026-03-24 16:20 | 50 | 20.011 | 0.7478 | 14.964 | 27.594 | 87 |
| 2026-03-24 16:21 | 51 | 20.022 | 0.7138 | 14.292 | 27.832 | 87 |
| 2026-03-24 16:22 | 52 | 20.023 | 0.6823 | 13.662 | 28.059 | 88 |
| 2026-03-24 16:23 | 53 | 20.033 | 0.6513 | 13.047 | 28.277 | 88 |
| 2026-03-24 16:24 | 54 | 20.023 | 0.6257 | 12.528 | 28.486 | 88 |
| 2026-03-24 16:25 | 55 | 20.033 | 0.6020 | 12.060 | 28.687 | 89 |
| 2026-03-24 16:26 | 56 | 20.029 | 0.5666 | 11.348 | 28.876 | 89 |

… (903 more rows in the original file)
