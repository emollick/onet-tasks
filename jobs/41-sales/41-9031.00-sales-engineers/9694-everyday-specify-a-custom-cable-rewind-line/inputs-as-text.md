# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ED-07\_Winding\_Calculation\_Practice\_Rev4.pdf

[Open the file](inputs/ED-07_Winding_Calculation_Practice_Rev4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Henry Fork Winding Machinery, Inc.   ED-07 Rev 4
Page 1
HENRY FORK WINDING MACHINERY, INC.
ED-07 Winding Calculation Practice for Application Data Sheets    Rev 4    11-Sep-2024    Owner: B. Torres
1. Purpose
These are the conventions behind the numbers on form EF-12, so that Sales and Engineering get the same answer
from the same customer data. Figures are calculated loads. Do not add service factors, friction or drive losses.
Engineering does that when components are selected.
2. Symbols
L
length on reel, ft
F, D, T
flange dia., drum dia., inside traverse, in
h, w
cable height (radial) and width (axial), in.
Round: h = w = OD
B
build diameter over the wound cable, in
V
line speed, fpm
P
line tension, lbf
W
weight, lb
N
reel speed, rpm
WK²
inertia, lb-ft²
t
ramp or stop time, s
3. Reel build and capacity
Level-wound cable is taken as square-stacked with a winding efficiency of 0.90.
L = (π/4)(B² - D²) × T × 0.90 / (12 × h × w)
Solve the same equation for B to get the build diameter at a given put-up. For maximum capacity use B = F - 2c,
where the flange clearance c is 1.0 in or one cable width, whichever is greater.
4. Reel speed
N = 12 V / (π × dia.)
Highest at the empty drum (D), lowest at full build (B).
5. Tension torque and horsepower
Torque (lb-ft) = P × dia. / 24      Running HP = P × V / 33,000
Corner HP is what sizes a center-driven take-up without gear changes:
Corner HP = full-reel tension torque × empty-drum rpm / 5252
Report it two ways: the highest for any single put-up, and the envelope (highest torque anywhere in the range with
highest rpm anywhere in the range). The gap between them tells Engineering whether a gear change pays.
6. Inertia
WK² = W(cable) × (B² + D²) / (8 × 144) + W(tare) × (0.35 F / 12)²
Arbor, chuck and drive inertia is added by Engineering.
7. Acceleration and stopping
Torque (lb-ft) = WK² × ∆N / (308 × t)
Use the full reel at full-reel rpm for that put-up. The line can be stopped and restarted at any point, so a full reel must
be able to ramp.
Take-up: report ramp torque, and the combined figure (full-reel tension torque + ramp torque, same put-up). Report
E-stop torque as inertia only.
Payoff: the brake holds back-tension while it stops the reel, so report tension torque + E-stop inertia torque, full
master, same product. Until the concept settles how payoff tension is isolated, use the rewind tension for the payoff
as well.

--- page 2 of 2 ---
Henry Fork Winding Machinery, Inc.   ED-07 Rev 4
Page 2
8. Traverse
Lead per reel turn = 1.03 × w. Traverse speed = lead × N at the empty drum, in/min.
9. Rolls, sheaves and drums
Anything the cable bends around under line tension: root diameter at least 2 × loaded minimum bend radius. Ship
reel drums: at least 2 × unloaded minimum bend radius. Use the axis the cable actually bends on.
10. Production hours
For each put-up, round reels per year up to whole reels.
Hours = footage / (60 V) + reels × (one ramp time + ship reel change) + masters × master change
One ramp time per reel covers the speed lost in ramping up and down together. Ignore master remnants. Compare
the total with the customer's available hours.
11. Governing cases
State the product and reel that sets each extreme. Different products usually set different ones. Leave out products
the customer has dropped, and include announced new ones.
```

## EF-12\_Application\_Data\_Sheet\_Rev6\_BLANK.docx

[Open the file](inputs/EF-12_Application_Data_Sheet_Rev6_BLANK.docx) · Word document, 41 KB

**APPLICATION DATA SHEET**

Winding and reeling machinery. Completed by Sales Engineering and released to Engineering before concept work starts. Add rows where the job needs them. Write N/A where an item does not apply.

Src column: C = stated by customer, K = calculated per ED-07, H = HFW standard or recommendation, O = open (list it in Section 13).

##### 1. Project

| **No.** | **Item**                                 | **Value** | **Src** |
|---------|------------------------------------------|-----------|---------|
| 1.1     | Customer and site                        |           |         |
| 1.2     | Customer contacts and roles              |           |         |
| 1.3     | HFW sales engineer / date of this sheet  |           |         |
| 1.4     | Machine type and quantity                |           |         |
| 1.5     | Equipment being replaced                 |           |         |
| 1.6     | Customer budget and what it covers       |           |         |
| 1.7     | Proposal due / order expected            |           |         |
| 1.8     | Runoff / installation / production dates |           |         |

##### 2. Application

| **No.** | **Item**                               | **Value** | **Src** |
|---------|----------------------------------------|-----------|---------|
| 2.1     | Present process and problems to solve  |           |         |
| 2.2     | Machine functions, in cable-path order |           |         |
| 2.3     | Outside our scope                      |           |         |

##### 3. Product range

| **No.** | **Item**                                          | **Value** | **Src** |
|---------|---------------------------------------------------|-----------|---------|
| 3.1     | Number of products and put-ups covered            |           |         |
| 3.2     | Products left out and why                         |           |         |
| 3.3     | Cable size range, round                           |           |         |
| 3.4     | Cable size range, flat, and winding orientation   |           |         |
| 3.5     | Weight range                                      |           |         |
| 3.6     | Rewind tension range and turndown                 |           |         |
| 3.7     | Tension tolerance and upper limit                 |           |         |
| 3.8     | Line speed range                                  |           |         |
| 3.9     | Put-up length range                               |           |         |
| 3.10    | Master length range                               |           |         |
| 3.11    | Min bend: largest loaded and unloaded requirement |           |         |
| 3.12    | Constructions the cutter must handle              |           |         |

##### 4. Reels

4.1 Ship reels (take-up)

| **Code** | **Flange dia.** | **Drum dia.** | **Inside trav.** | **Overall width** | **Arbor / pin / pin radius** | **Tare (lb)** | **Max loaded (lb)** | **By P/N** |
|----------|-----------------|---------------|------------------|-------------------|------------------------------|---------------|---------------------|------------|
|          |                 |               |                  |                   |                              |               |                     |            |
|          |                 |               |                  |                   |                              |               |                     |            |
|          |                 |               |                  |                   |                              |               |                     |            |
|          |                 |               |                  |                   |                              |               |                     |            |
|          |                 |               |                  |                   |                              |               |                     |            |
|          |                 |               |                  |                   |                              |               |                     |            |

4.2 Master reels (payoff)

| **Code** | **Flange dia.** | **Drum dia.** | **Inside trav.** | **Overall width** | **Arbor / pin / pin radius** | **Tare (lb)** | **Max loaded (lb)** | **By P/N** |
|----------|-----------------|---------------|------------------|-------------------|------------------------------|---------------|---------------------|------------|
|          |                 |               |                  |                   |                              |               |                     |            |
|          |                 |               |                  |                   |                              |               |                     |            |

| **No.** | **Item**                                              | **Value** | **Src** |
|---------|-------------------------------------------------------|-----------|---------|
| 4.3     | Reel variation to allow for                           |           |         |
| 4.4     | Put-ups that do not fit, and longest length that does |           |         |
| 4.5     | Drum diameter check against min bend                  |           |         |

##### 5. Take-up duty (calculated, no service factor)

| **No.** | **Quantity**                                 | **Value** | **Governing P/N and reel** | **Basis** |
|---------|----------------------------------------------|-----------|----------------------------|-----------|
| 5.1     | Max loaded reel weight (lb)                  |           |                            |           |
| 5.2     | Reel speed, max at empty drum (rpm)          |           |                            |           |
| 5.3     | Reel speed, min at full reel (rpm)           |           |                            |           |
| 5.4     | Tension torque, max at full reel (lb-ft)     |           |                            |           |
| 5.5     | Tension torque, min at empty drum (lb-ft)    |           |                            |           |
| 5.6     | Running HP, max                              |           |                            |           |
| 5.7     | Corner HP, highest single put-up             |           |                            |           |
| 5.8     | Corner HP, envelope                          |           |                            |           |
| 5.9     | Reel inertia, max WK² (lb-ft²)               |           |                            |           |
| 5.10    | Ramp torque, max (lb-ft)                     |           |                            |           |
| 5.11    | Full-reel tension + ramp torque, max (lb-ft) |           |                            |           |
| 5.12    | E-stop inertia torque, max (lb-ft)           |           |                            |           |

##### 6. Payoff duty (calculated, no service factor)

| **No.** | **Quantity**                                    | **Value** | **Governing P/N and reel** | **Basis** |
|---------|-------------------------------------------------|-----------|----------------------------|-----------|
| 6.1     | Max loaded master weight (lb)                   |           |                            |           |
| 6.2     | Reel speed, max at empty drum (rpm)             |           |                            |           |
| 6.3     | Back-tension torque, max at full master (lb-ft) |           |                            |           |
| 6.4     | Back-tension torque, min at empty drum (lb-ft)  |           |                            |           |
| 6.5     | Reel inertia, max WK² (lb-ft²)                  |           |                            |           |
| 6.6     | E-stop brake torque incl. tension, max (lb-ft)  |           |                            |           |

##### 7. Line components

| **No.** | **Item**                                | **Value** | **Src** |
|---------|-----------------------------------------|-----------|---------|
| 7.1     | Sheave / dancer roll root diameter, min |           |         |
| 7.2     | Traverse stroke range                   |           |         |
| 7.3     | Traverse lead range                     |           |         |
| 7.4     | Traverse speed, max, and governing P/N  |           |         |
| 7.5     | Winding quality and flange trim         |           |         |
| 7.6     | Length counter and cut tolerance        |           |         |
| 7.7     | Cutter                                  |           |         |
| 7.8     | Inside cable end (tail)                 |           |         |
| 7.9     | Customer-supplied equipment             |           |         |

##### 8. Production duty

| **No.** | **Item**                                                        | **Value** | **Src** |
|---------|-----------------------------------------------------------------|-----------|---------|
| 8.1     | Planned annual footage                                          |           |         |
| 8.2     | Ship reels per year / master reels per year                     |           |         |
| 8.3     | Change times: ship reel / master                                |           |         |
| 8.4     | Acceleration, normal stop, E-stop times                         |           |         |
| 8.5     | Hours needed: running, ship reel changes, master changes, total |           |         |
| 8.6     | Hours available                                                 |           |         |
| 8.7     | Loading of the line (%)                                         |           |         |

##### 9. Reel handling and operation

| **No.** | **Item**                                     | **Value** | **Src** |
|---------|----------------------------------------------|-----------|---------|
| 9.1     | Master loading                               |           |         |
| 9.2     | Ship reel loading and unloading              |           |         |
| 9.3     | Operators per shift and manual lifting limit |           |         |

##### 10. Site and utilities

| **No.** | **Item**                                    | **Value** | **Src** |
|---------|---------------------------------------------|-----------|---------|
| 10.1    | Max machine envelope L x W x H              |           |         |
| 10.2    | Flow direction, seen from the operator side |           |         |
| 10.3    | Floor, anchors, pits                        |           |         |
| 10.4    | Rig-in path                                 |           |         |
| 10.5    | Electrical supply                           |           |         |
| 10.6    | Compressed air: nominal / design pressure   |           |         |
| 10.7    | Ambient, area classification, noise         |           |         |

##### 11. Controls and safety

| **No.** | **Item**                                   | **Value** | **Src** |
|---------|--------------------------------------------|-----------|---------|
| 11.1    | PLC / HMI / drives                         |           |         |
| 11.2    | Recipes and data logging                   |           |         |
| 11.3    | MES and label printer                      |           |         |
| 11.4    | Electrical standards and enclosure         |           |         |
| 11.5    | Safety circuit, guarding, E-stops, lockout |           |         |
| 11.6    | Paint                                      |           |         |

##### 12. Runoff at HFW

Date and acceptance conditions:

| **P/N** | **Why this product** | **Ship reel and put-up** | **Reels** | **Footage needed** | **Speed / tension** |
|---------|----------------------|--------------------------|-----------|--------------------|---------------------|
|         |                      |                          |           |                    |                     |
|         |                      |                          |           |                    |                     |
|         |                      |                          |           |                    |                     |

##### 13. Open items

| **No.** | **Open item** | **Affects** | **Assumed until answered** | **Who** | **Due** |
|---------|---------------|-------------|----------------------------|---------|---------|
|         |               |             |                            |         |         |
|         |               |             |                            |         |         |
|         |               |             |                            |         |         |
|         |               |             |                            |         |         |
|         |               |             |                            |         |         |

##### 14. Release

|                                   | **Name** | **Signature** | **Date** |
|-----------------------------------|----------|---------------|----------|
| Sales Engineering                 |          |               |          |
| Engineering, accepted for concept |          |               |          |

## Email\_Mendez\_2026-04-15.eml

[Open the file](inputs/Email_Mendez_2026-04-15.eml) · email, 4 KB

```
From: Heather Mendez <hmendez@lylecreekcable.com>
To: Paul Myers <pmyers@henryforkwinding.com>
Cc: Roger Vega <rvega@lylecreekcable.com>, Earl Marquez <emarquez@henryforkwinding.com>
Date: Wed, 15 Apr 2026 08:47:12 -0400
Subject: RE: New rewind line, follow-up questions (Q26-0417)

Paul, Earl,

Good to have you both here last week. Answers to your questions below. Files go with this: PE-0588 Rev C (product list), RS-114 Rev F (reels), and Roger's bay plan LCC-F-207.

1. Product list. I cleaned it up after your visit. The speed, tension and put-up columns are what we want the new line to run, not what the old ones do. Plan column is 2027 for this line only. Two products are marked OBS. Please don't design around those, they are gone.

2. Ramp. 15 seconds from zero to full speed and the same for a normal stop. Emergency stop in 5 seconds. Those times hold at every speed on the list. Faster than 5 and we have seen the cable jump off the sheave.

3. RB-432-D. This is the new 432 ribbon for launch in Q1 2027 and the machine must take it. Marketing wants 5,000 ft on an R54. I am not sure it fits. Would you work it out? If it doesn't, take the longest length that does fit, rounded down to the nearest 100 ft, and use that as the put-up for the machine. The OD and weight are from the design sheet. We will have measured numbers from the first trial run, which is set for the week of August 10.

4. Tension. Hold the set value within +/-10% at steady speed and +/-20% while ramping, from the first wrap to the full reel. Never above the max allowable column.

5. Length. Counter good to +/-0.2%. We sell at -0 / +1% on put-up length, so the cut has to land inside that. Feet on the screen and on the label, meters as a second line.

6. Winding. Level wound, no crossovers, no gap at the flange bigger than half a cable width. Reel widths vary (see the note on RS-114), so the operator needs a way to trim the turnaround points at each flange while running.

7. Label printer and MES. We want length, part number and reel number to go to our MES and to a label printer at the line. IT is still choosing between OPC UA and a flat file drop. They told me I will have an answer by May 8.

8. Paint. Corporate is changing the machine color standard this spring. Marcus Alexander will send it when it is out, he thinks end of May. Safety yellow guards either way.

9. Runoff. We would like to see it run at your shop before it ships, the week of November 2. Three of our cables. Please pick the ones that work the machine hardest at its different ends and tell me the footage you need on each. I will send masters and empty reels. Two full ship reels of each, at list speed, is what we would sign off on. I can't promise 432 ribbon by then because the launch stock is made in December.

Call if anything is unclear.

Heather

Heather Mendez
Process Engineering Manager
Lyle Creek Cable, LLC   Claremont, NC


-----Original Message-----
From: Paul Myers
Sent: Friday, April 10, 2026 2:15 PM
To: Heather Mendez
Cc: Roger Vega; Earl Marquez
Subject: New rewind line, follow-up questions (Q26-0417)

Heather, Roger,

Thank you for the tour and for lunch. So our engineers can start on a concept, could you help with a few items: your product list with tensions and speeds, the reel drawing, a plan of the bay, ramp and stop times, tension and length tolerance, what you need on labels and MES, paint, and what you would like to see at runoff. And anything new coming that the machine should be ready for.

Thanks,
Paul

Paul Myers
Vice President, Sales
Henry Fork Winding Machinery, Inc.   Hickory, NC
```

## LCC-F-207\_Rewind\_Bay\_Plan.pdf

[Open the file](inputs/LCC-F-207_Rewind_Bay_Plan.pdf) · PDF, 4 KB

```
FORKLIFT AISLE  12'-0"
(operator side of new line faces this aisle)
D3
D4
D5
NEW REWIND LINE
Max envelope incl. guarding, panel and foot traffic gates
36'-0" x 13'-0"
20'-0"
20'-0"
36'-0"
13'-0"
4'-0"
1'-0" to aisle line
DP-3, 480 V. Keep 3'-6" clear
in front at all times
Air drop 3/4 in,
data drop (2) RJ45
MASTER REEL
STAGING
from jacketing (east)
TEST / STRETCH
WRAP
finished reels to
shipping (west)
Rig-in door, west wall, full aisle width: 12'-0" W x 12'-0" H
N
NOTES
1. Floor: 6 in slab on grade, 4,000 psi, no pits or trenches allowed. Anchors 4 in max embedment.
2. Lowest overhead obstruction over the bay: sprinkler main, bottom of pipe 13'-8" AFF. No bridge crane.
3. DP-3: 480Y/277 V, 3 ph, 60 Hz. One 100 A breaker space reserved. Available fault current 18 kA.
4. Compressed air: 95 psi nominal at the drop, as low as 80 psi on summer afternoons. Dry, not lubricated.
5. Bay is not air conditioned. 55 to 98 °F over the year.
6. RW-2 and RW-5 come out of this bay before installation, by LCC.
LYLE CREEK CABLE, LLC   Claremont, NC
REWIND BAY PLAN, COLUMNS D3 TO D5
Dwg LCC-F-207   Rev 2
Drawn: R. Vega  09-Apr-2026
Scale 3/16" = 1'-0"   11 x 17
```

## PE-0588\_Rewind\_Product\_List\_RevC.xlsx

[Open the file](inputs/PE-0588_Rewind_Product_List_RevC.xlsx) · Excel workbook, 9 KB

**Sheet: Rewind products**

| LYLE CREEK CABLE, LLC   Claremont, NC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rewind product list for new cut-to-length line (replaces RW-2 and RW-5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PE-0588 Rev C   14-Apr-2026   H. Mendez, Process Engineering |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LCC P/N | Description | OD / minor axis (mm) | Major axis, flat only (mm) | Weight (lb/kft) | Rewind tension set (lbf) | Max allowable tension (lbf) | Min bend radius, loaded (x OD) | Min bend radius, unloaded (x OD) | Line speed wanted (fpm) | Put-up length (ft) | Ship reel | Master reel | Master length (ft) | 2027 plan, this line (kft) | Status |
| DT-006-S | 6F tight-buffered distribution, OFNR | 5.1 |   | 15 | 10 | 150 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 2850 | Active |
| DT-006-P | 6F tight-buffered distribution, OFNP | 5 |   | 16 | 10 | 150 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 1900 | Active |
| DT-012-S | 12F tight-buffered distribution, OFNR | 6.2 |   | 22 | 12 | 220 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 5600 | Active |
| DT-012-P | 12F tight-buffered distribution, OFNP | 6.1 |   | 24 | 12 | 220 | 20 | 10 | 1000 | 5000 | R24 | M72 | 40000 | 4700 | Active |
| DT-012-P1 | 12F tight-buffered distribution, OFNP, 1 kft put-up | 6.1 |   | 24 | 12 | 220 | 20 | 10 | 1000 | 1000 | R24 | M72 | 40000 | 950 | Active |
| DT-024-S | 24F tight-buffered distribution, OFNR | 8.4 |   | 40 | 18 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 30000 | 3400 | Active |
| DT-024-P | 24F tight-buffered distribution, OFNP | 8.2 |   | 43 | 18 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 30000 | 2600 | Active |
| DT-048-P | 48F distribution, subunitized, OFNP | 13.4 |   | 108 | 35 | 500 | 20 | 10 | 800 | 3280 | R36 | M72 | 20000 | 1150 | Active |
| DT-072-P | 72F distribution, subunitized, OFNP | 16.6 |   | 158 | 50 | 600 | 20 | 10 | 800 | 3280 | R42 | M72 | 13500 | 820 | Active |
| BO-006-S | 6F breakout, 2.0 mm subunits, OFNR | 8.9 |   | 46 | 20 | 300 | 20 | 10 | 800 | 3000 | R30 | M72 | 25000 | 560 | Active |
| BO-012-S | 12F breakout, 2.0 mm subunits, OFNR | 12.6 |   | 92 | 30 | 450 | 20 | 10 | 800 | 3000 | R36 | M72 | 20000 | 740 | Active |
| BO-024-S | 24F breakout, 2.0 mm subunits, OFNR | 18.2 |   | 171 | 60 | 600 | 20 | 10 | 600 | 3000 | R42 | M72 | 12500 |   | OBS |
| TC-002 | 2F tactical, polyurethane | 4.8 |   | 14 | 8 | 400 | 10 | 5 | 1000 | 3280 | R24 | M72 | 40000 | 1480 | Active |
| TC-004 | 4F tactical, polyurethane | 5.5 |   | 18 | 10 | 400 | 10 | 5 | 1000 | 3280 | R24 | M72 | 40000 | 2300 | Active |
| TC-012 | 12F tactical, polyurethane | 7.4 |   | 32 | 15 | 400 | 10 | 5 | 1000 | 3280 | R30 | M72 | 30000 | 980 | Active |
| FD-001-D | 1F flat drop, dielectric | 4.5 | 8.1 | 24 | 20 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 35000 | 5200 | Active |
| FD-001-D2 | 1F flat drop, dielectric, 2 kft put-up | 4.5 | 8.1 | 24 | 20 | 300 | 20 | 10 | 1000 | 2000 | R24 | M72 | 35000 | 2400 | Active |
| FD-002-T | 2F flat drop, toneable (24 AWG tracer) | 4.6 | 9.4 | 33 | 20 | 300 | 20 | 10 | 1000 | 5000 | R36 | M72 | 30000 | 2100 | Active |
| RD-012-D | 12F round drop, dielectric | 7.9 |   | 35 | 25 | 300 | 20 | 10 | 1000 | 5000 | R30 | M72 | 30000 | 3300 | Active |
| LT-012-D | 12F loose tube, all-dielectric | 10.2 |   | 56 | 50 | 600 | 20 | 10 | 800 | 6000 | R42 | M84 | 36000 | 2600 | Active |
| LT-024-D | 24F loose tube, all-dielectric | 10.4 |   | 58 | 50 | 600 | 20 | 10 | 800 | 6000 | R42 | M84 | 36000 | 2250 | Active |
| LT-072-D | 72F loose tube, all-dielectric | 11.4 |   | 72 | 60 | 600 | 20 | 10 | 800 | 6000 | R48 | M84 | 36000 | 1900 | Active |
| LT-096-D | 96F loose tube, all-dielectric | 13.2 |   | 96 | 70 | 600 | 20 | 10 | 600 | 6000 | R48 | M84 | 30000 | 1080 | Active |
| LT-144-D | 144F loose tube, all-dielectric | 15.8 |   | 138 | 80 | 600 | 20 | 10 | 600 | 6000 | R54 | M84 | 24000 | 1320 | Active |
| LT-072-A | 72F loose tube, single armor | 13 |   | 122 | 70 | 600 | 20 | 10 | 600 | 6000 | R48 | M84 | 30000 | 960 | Active |
| LT-096-A | 96F loose tube, single armor | 14.9 |   | 154 | 80 | 600 | 20 | 10 | 600 | 6000 | R54 | M84 | 24000 | 540 | Active |
| LT-144-A | 144F loose tube, single armor | 17.6 |   | 208 | 90 | 600 | 20 | 10 | 600 | 6000 | R54 | M84 | 18000 | 720 | Active |
| LT-144-DA | 144F loose tube, double armor | 21.3 |   | 318 | 100 | 600 | 20 | 10 | 500 | 4000 | R54 | M84 | 12000 |   | OBS |
| RB-288-D | 288F ribbon in loose tube, all-dielectric | 19.6 |   | 207 | 100 | 600 | 20 | 10 | 500 | 4000 | R48 | M84 | 16000 | 480 | Active |
| RB-432-D | 432F ribbon in loose tube, all-dielectric | 22.4 |   | 262 | 120 | 600 | 20 | 10 | 500 | 5000 TBC | R54 | M84 | 14000 | 370 | New |
|   |   |   |   |   |   |   |   |   |   |   |   |   | Total | 55250 |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. ODs are nominal from the jacketing spec. Tolerance is +/-0.2 mm round, +/-0.3 mm flat. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Flat drop bends on the minor axis only. Bend radius multiple applies to the minor axis. It lies flat on the reel, minor axis radial. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. One line per put-up. Suffix -P1 / -D2 is the same cable at a shorter put-up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. OBS = no longer sold. Left on the list until the next full revision. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Reel codes per RS-114. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## RS-114\_Reel\_Schedule\_RevF.pdf

[Open the file](inputs/RS-114_Reel_Schedule_RevF.pdf) · PDF, 4 KB

```
LYLE CREEK CABLE, LLC
RS-114  Reel Schedule   Rev F   02-Feb-2026   Dimensions in inches, weights in lb
Code
A
Flange
dia.
B
Drum
dia.
C
Traverse
(inside)
D
Overall
width
E
Arbor
hole
F
Drive pin
hole
G
Pin hole
radius
Tare
Max
gross
Max
rpm
Material
Used for
R20
20
10
12
14.00
2.06
0.69
3.5
22
350
450
Plywood
Spooling dept. (patch cord) only
R24
24
12
18
20.25
3.06
1.06
4.5
38
600
400
Plywood
Rewind
R30
30
14
18
20.50
3.06
1.06
4.5
61
900
350
Plywood
Rewind
R36
36
18
24
27.50
3.06
1.06
6.0
114
1,500
300
Wood
Rewind
R42
42
22
26
30.00
3.06
1.06
6.0
172
2,000
250
Wood
Rewind
R48
48
24
30
34.50
3.06
1.06
7.5
246
3,000
250
Wood
Rewind
R54
54
28
32
37.00
3.06
1.06
7.5
338
4,000
200
Wood
Rewind
R60
60
32
36
41.50
3.06
1.06
9.0
465
5,000
200
Wood
Conduit-in-place; wound at jacketing line 3
M72
72
36
40
46.00
5.06
1.31
10.0
790
8,000
150
Fab. steel
Master
M84
84
42
42
48.50
5.06
1.31
10.0
1,160
10,000
120
Fab. steel
Master
A
B
C
D
E  arbor hole
F  drive pin hole, one per flange
G
1. Tare and width are averages. Wood and plywood reels vary: tare +/-8%, overall width +/-0.5 in, traverse +/-0.25 in.
2. Every ship reel has a 1 in x 3 in slot at the drum, left flange, for the inside cable end. Masters have the same slot, both flanges.
3. Max rpm is the reel supplier's limit for a reel in good condition.
4. Max gross includes the reel.
RS-114 Rev F   Sheet 1 of 1
```

## Visit\_Notes\_Lyle\_Creek\_2026-04-08.docx

[Open the file](inputs/Visit_Notes_Lyle_Creek_2026-04-08.docx) · Word document, 38 KB

**Visit notes: Lyle Creek Cable, Claremont**

Wed April 8, 2026, 9:00 to 1:30. Quote no. Q26-0417  
HFW: Paul Myers, Earl Marquez (typed by Earl)  
LCC: Heather Mendez (process eng. mgr, our main contact), Roger Vega (maintenance and facilities), Marcus Alexander (EHS)

**What they do now**

- Fiber cable comes off jacketing on steel master reels. Rewind dept. cuts it down to ship lengths on wood/ply reels.

- Two old rewinders, RW-2 (1994) and RW-5 (1998, bought used). Manual dancer weights, DC drives, no parts left for either drive.

- Complaints: crossovers and gaps at the flanges, tension all over the place when the reel fills, guide set by eye. Heather showed us a 72F reel with a dive at the left flange that a contractor sent back.

- Ship reel change is about 7 min today, master change about 25. Two people per machine.

- Both machines go away. One new line has to carry all of it with one operator per shift.

**What the line has to do, start to finish**

- Master on payoff \> dancer \> length counter \> cutter \> traverse guide \> take-up on ship reel. They are open on how we arrange it and on whether a capstan goes in to isolate payoff tension. They just don't want the cable pinched by a belt puller with no limit on squeeze.

- Rewind only. No respooling onto masters, no jacket print, no inspection besides a lump/neckdown detector (they own a spare Zumbach 2-axis gauge, want a bracket and a stop input for it).

- Inside end: they need 12 ft of tail out through the drum slot, coiled on the outside of the left flange, because both ends get OTDR tested after. That tail turns with the reel. Today it is taped and it flaps. They want it held in something and behind the guard.

- Outside end: tape to the reel by hand, fine as is.

- Stretch wrap and OTDR test happen at the next station west, not ours.

- Cutter has to go through everything on the list in one stroke, square, no crushing back down the cable. Aramid yarn, glass rod strength members, steel tape armor on the LT-xxx-A types. Roger says yarn is what kills their blades. Wants blade swap under 10 min without tools bigger than a hex key.

**Reels and handling**

- Reel sizes are on RS-114 (attached to Heather's email). Both ends of the size range run every day, so quick change of width and arbor matters.

- All ship reels on one arbor size, masters another. Drive pin on both.

- Masters by forklift from the aisle, Toyota 8,000 lb at 24 in. They set the master on the floor and want the payoff to pick it up from the floor. No crane and they don't want one.

- EHS rule from Marcus: nobody lifts over 50 lb by hand. Full reels get rolled off or lifted out by the machine and lowered to the floor. No drop.

- Empty R24 is hand placed. R30 and up is rolled in on the flange.

- Targets: 3 min ship reel change (cut, tape, out, empty in, tail through slot, start). 12 min master change.

**Shifts**

- 2 shifts, 5 days, 250 days a year. About 7.0 h real run time per shift after breaks, meetings and handover. Heather plans at 85% of that for downtime.

**Site**

- Bay D3 to D5, Roger is sending a drawing. Masters come from the east, finished reels leave to the west, operator stands on the aisle side.

- Wood dust and jacket shavings, nothing hazardous. Not a washdown area. Pretty quiet, they want to keep it under 80 dBA at the operator.

**Controls and safety**

- Plant is Allen-Bradley. CompactLogix and PanelView Plus, PowerFlex drives, no exceptions. Marvin should like that.

- Recipe by LCC part number: tension, speed, OD, lead, length, reel code. About 60 recipes. Operator scans a barcode on the work order.

- Tension shown in lbf on the screen and logged per reel with length, date, operator.

- Guarding: interlocked gates around take-up and payoff, light curtain is OK at the load side if it stops in time. Cat. 3 / PL d safety circuit, that is in their corporate spec. Lockout points at one height on the operator side. E-stops at payoff, take-up and panel.

- NFPA 79 panel, UL 508A label. NEMA 12.

**Commercial**

- Heather has \$340k in the 2026 capital plan for machine, freight, install and training. Capital committee is June 18. They would place the order right after.

- They want our proposal by May 15.

- Install in the Christmas shutdown, Dec 21 to 31. In production Jan 11, 2027.

- Good people. Heather knows her cable. Biscuits were excellent.
