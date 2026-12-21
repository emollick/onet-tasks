# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_TP-26-014\_RevC\_test\_plan.docx

[Open the file](inputs/01_TP-26-014_RevC_test_plan.docx) · Word document, 41 KB

**Test Plan TP-26-014, Revision C**

Brake lining temperature and line pressure comparison, 14,500 lb GVWR paratransit bus

| **Customer**        | Tidewater Coach & Mobility, Inc., Baltimore, MD (Martha Ortega, engineering manager)                                    |
|---------------------|-------------------------------------------------------------------------------------------------------------------------|
| **Test article**    | One Tidewater "Severn 22" paratransit bus on Granger G450 cutaway chassis, unit 22-0417                                 |
| **Laboratory job**  | 26-014                                                                                                                  |
| **Plan owner**      | Albert Hoffman, laboratory manager                                                                                      |
| **Test technician** | Tunde Tesfaye                                                                                                           |
| **Status**          | Rev C agreed with customer April 8, 2026. Replaces Rev B: restoration added (section 9), repeat runs added (section 3). |

#### 1. Purpose

Tidewater is considering a second source for brake linings on the Severn 22. The candidate lining has passed its dynamometer work. This test compares it with the current production lining on a complete bus, at full weight, for lining temperature, caliper fluid temperature, line pressure and pedal force. The test is comparative. It is not a certification test.

The customer has asked in particular for a full record of line pressure during panic applications, because the dynamometer work did not cover the pressure peak the hydraulic booster produces when the pedal is struck hard.

#### 2. Test article

The bus arrives with about 11,000 miles on its original brakes. It has four-wheel hydraulic disc brakes, a hydraulic power booster, dual rear wheels, and antilock. Wheelbase was extended 38 inches when the body was built, with new hydraulic lines run to the rear axle. Carl Perry of Tidewater surveyed the bus on April 6; his survey sheet gives identification, line and bleeder details at each measuring point, and brake hardware notes.

#### 3. Runs and dates

Two linings, two runs each, in alternating order. Every run starts with new linings on all four wheels, new rotors on all four wheels, and a complete change of brake fluid.

| **Step** | **Dates (2026)**         | **Lining**    | **What is fitted at the start**                                 |
|----------|--------------------------|---------------|-----------------------------------------------------------------|
| Install  | Mon May 18 to Fri May 22 |               | Instruments, taps and wiring. Run A1 linings and rotors fitted. |
| Run A1   | Tue May 26 to Fri May 29 | A, production | New linings, rotors, fluid                                      |
| Run B1   | Mon Jun 1 to Fri Jun 5   | B, candidate  | New linings, rotors, fluid                                      |
| Run A2   | Mon Jun 8 to Fri Jun 12  | A, production | New linings, rotors, fluid                                      |
| Run B2   | Mon Jun 15 to Fri Jun 19 | B, candidate  | New linings, rotors, fluid                                      |
| Restore  | Mon Jun 22 to Wed Jun 24 | A, production | See section 9                                                   |

No work on Memorial Day, Monday May 25. The track is booked for all four runs and the bus is promised to its owner, Harford Road Senior Transit, on Friday June 26. The run dates cannot move.

#### 4. Run content

Each run is a burnish of 500 snubs from 40 to 20 mph, a cold effectiveness series from 30 and 60 mph, two fade and recovery sequences, and six panic applications from 30 mph. Initial lining temperature before each effectiveness stop is 150 to 200 °F. The test technician rides with the laptop and calls the start of each stop from the live lining temperatures.

#### 5. Measurements

All channels are recorded at the same time, on one logger, on one time base. Channel names below are used in the report.

| **Channel** | **Measurement and place**                                                                                                                | **Expected range**                                                        | **Permitted error, whole channel**     |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|----------------------------------------|
| T1 to T8    | Lining temperature. One plug thermocouple in each pad, inboard and outboard, at each wheel. Junction 0.040 in below the rubbing surface. | 70 to 1,100 °F                                                            | ±15 °F                                 |
| T9 to T12   | Brake fluid temperature at each caliper, through the bleeder port                                                                        | 70 to 450 °F                                                              | ±3.0 °F over the full range            |
| T13         | Outside air                                                                                                                              | 20 to 110 °F                                                              | ±3 °F                                  |
| P1          | Line pressure, master cylinder front circuit outlet                                                                                      | 0 to 1,500 psi in normal stops. Peaks to 2,200 psi in panic applications. | ±40 psi, including temperature effects |
| P2          | Line pressure, master cylinder rear circuit outlet                                                                                       | As P1                                                                     | As P1                                  |
| P3          | Line pressure, left front, at the frame bracket where pipe meets hose                                                                    | As P1                                                                     | As P1                                  |
| P4          | Line pressure, right rear, at the axle end of the new rear line                                                                          | As P1                                                                     | As P1                                  |
| F1          | Pedal force                                                                                                                              | 0 to 150 lbf in test, 300 lbf capacity                                    | ±2 lbf                                 |
| X1          | Pedal travel                                                                                                                             | 0 to 6 in                                                                 | ±0.05 in                               |
| D1          | Deceleration                                                                                                                             | 0 to 1 g                                                                  | ±0.02 g                                |
| V1          | Speed and stopping distance, from GPS                                                                                                    | 0 to 65 mph                                                               | ±0.2 mph                               |

Thermocouples are Type K throughout. The bodies of the pressure sensors will see 40 to 220 °F, the upper figure being near the booster and steering pump. The pressure peaks must be recorded in full, not clipped.

Each lining plug thermocouple is used once. It is destroyed when the pad is removed. Fluid probes, pressure sensors and wiring stay on the bus for all four runs.

#### 6. Instruments and records

- The logger is the laboratory's Halden DL-4, with modules fitted as needed for this plan.

- Every measuring instrument must be in calibration from installation through the last day of Run B2. An instrument may not be recalibrated between runs, because the four runs are compared with each other.

- New or rented instruments need a NIST-traceable calibration certificate. Thermocouples need a certificate of conformance to the limits of error they were bought to.

#### 7. Brake parts

- Lining A is the current production lining, Hartwell compound SD-41. The pads used in runs A1 and A2 must come from one manufacturing lot at each axle, so that the repeat is a true repeat.

- Lining B is the candidate. Tidewater supplies it, two complete bus sets, drilled at the laboratory like the others. It is already in Carl Perry's parts cage.

- Rotors are the plain, uncoated production type, the same part number throughout at each axle.

#### 8. Brake fluid

Fluid is the grade marked on the bus reservoir. It comes from containers opened the same day. What is left in an opened container at the end of a fluid change is discarded, not held for the next run. Carl Perry's survey gives the quantity a complete change takes.

#### 9. Restoration

After Run B2 the laboratory removes all instruments, taps and wiring, refits the original pipe joints, and returns the bus to service condition for its owner: new production linings (Lining A) and new rotors on all four wheels, a complete change of fluid, and a road test. Pads for restoration may be from any lot.

#### 10. Responsibilities

| **Item**                                            | **Who**                                                               |
|-----------------------------------------------------|-----------------------------------------------------------------------|
| Purchase of parts, sensors, rentals and consumables | Laboratory orders. Customer pays, under the project purchasing terms. |
| Lining B                                            | Customer supplies                                                     |
| Test weights, fuel, track fees, labor               | Covered by the test fee, not a purchase                               |
| Approval of purchases                               | Martha Ortega                                                         |
| Release of purchase orders                          | Cheryl Moreno, office manager                                         |

## 02\_OP-07\_project\_purchasing.docx

[Open the file](inputs/02_OP-07_project_purchasing.docx) · Word document, 39 KB

**OP-07 Project purchasing**

For anything bought for a customer job. This copy has the dates and vendors for job 26-014 filled in. Questions to Cheryl Moreno, cheryl.moreno@curtiscreektest.com, ext. 11. The terms in section 5 are the same ones the customer signs with the test agreement.

#### 1. Before you order

- Use what is on the shelf first. The instrument room list shows what we have and what is promised to another job. Do not take promised stock.

- Sensors that are used up in the test: buy the number the plan uses plus 15 percent, rounded up to a whole sensor. Then take off usable stock, then go to the pack size.

- Sensors and parts that stay on for the whole job have no automatic spare. If you want one, say why to the customer and get it agreed.

- Buy only from the vendors already set up in the system. For job 26-014 those are Halden, Corrigan, Lakeland, Patuxent, Highlandtown and Piedmont.

#### 2. Dates

- Purchase orders are released on Friday mornings. For job 26-014 that is Friday April 17, 2026, if the customer has approved.

- Count business days, Monday to Friday, leaving out Memorial Day. The release date is day zero. A vendor that quotes five business days ships on the fifth business day after release. Add transit in business days from the ship date.

- Instruments, and the parts for the first run, must be on our dock three business days before installation starts. For installation on a Monday that is the Wednesday before. Parts for each later run, or for restoration, must be on the dock three business days before that step starts.

- One order may be delivered in parts if each part meets its own date. Put the dates on the order line by line.

#### 3. What a purchase order must show

One order per vendor. I send them exactly as you give them to me, so each one has to stand alone.

- Order number: job number, dash, two digits, starting at 01 (26-014-01, 26-014-02 and so on).

- Date, vendor name and address, vendor quote number if there is one, our ship-to address, your name as contact.

- For each line: the vendor's full part number, description, quantity, unit, unit price, extended price, date needed on our dock.

- Freight, tax, order total. Any instruction the vendor has to follow: certificates wanted, lot requirements, part shipments, rental start and end.

- A line for my signature.

Ship to: Curtis Creek Vehicle Test Laboratory, LLC, Receiving, 4655 Curtis Creek Road, Unit 6, Baltimore, MD 21226. Receiving is open 7:30 to 3:30.

#### 4. Tax and freight

- Use 6 percent Maryland sales tax on goods and on equipment rental. No tax on calibration services, or on freight shown as its own line.

- Use the vendor's published freight figure. One charge per shipment.

#### 5. What the customer pays

- Purchases, rentals, tax and freight at our cost, plus 4 percent of the total for handling.

- Stock we draw from our own shelf is covered by the test fee. It is not charged again.

- We keep our own instruments in calibration at our own expense, including freight to and from the calibration laboratory. If a job needs something more than the routine calibration, such as a special setup or a rush fee to meet the job's dates, the extra is charged to the job.

- Equipment bought for a job and charged to it belongs to the customer. We hand it over at the end.

- A not-to-exceed figure means the total after handling. We do not go over it without a written change.

#### 6. Sending our instruments out

Keisha Lucas packs and ships instruments for calibration. Allow one business day from the day something reaches the instrument room to the day it leaves. Calibration work goes on a purchase order like anything else. Show the part we pay and the part the job pays as separate lines.

## 03\_Bus\_22-0417\_survey\_C\_Perry.pdf

[Open the file](inputs/03_Bus_22-0417_survey_C_Perry.pdf) · PDF, 69 KB

```
--- page 1 of 2 ---
Tidewater Coach & Mobility, Inc.
Vehicle survey sheet   |   Form QA-12
Unit 22-0417   |   Surveyed April 6, 2026 by Carl Perry, shop foreman
Page 1
Survey before brake test
Item
Found
Unit / customer
22-0417, Harford Road Senior Transit
Model
Severn 22, 12 passenger + 2 wheelchair
Chassis
Granger G450 cutaway, 7.3 gas, dual rear wheels (DRW)
VIN (last 8)
PDA41877
Label, driver door jamb
Mfd by Tidewater Coach & Mobility 02/24 GVWR 14,500 lb
Label, door pillar behind it
Incomplete vehicle mfd by Granger Motor Co. 09/23
Odometer
11,046
Rear axle
Granger 80F, full floating, 4.56
Brake fluid, cast on cap
DOT 4 ONLY
Measuring points
M/C
FRONT
REAR
RF
LF
RR
LR
P1
P2
P3
P4
new rear line, +38 in wheelbase
Point
Pipe OD
Tube nut thread
End of pipe, as found
P1 M/C front circuit
1/4 in
7/16-24
Steel pipe, double flare, 45 deg seat
P2 M/C rear circuit
3/16 in
3/8-24
Steel pipe, double flare, 45 deg seat
P3 LF at frame bracket
3/16 in
3/8-24
Steel pipe, double flare, 45 deg seat
P4 RR, end of our new rear line
4.75 mm
M10 x 1.0
Our own line. Nickel-copper, bubble flare (button
shape), not folded over
There is room for an inline tee about 2-1/2 in long at all four points. No new pipe needed if the tee takes the pipe nut on one side
and has the same male end on the other.

--- page 2 of 2 ---
Tidewater Coach & Mobility, Inc.
Vehicle survey sheet   |   Form QA-12
Unit 22-0417   |   Surveyed April 6, 2026 by Carl Perry, shop foreman
Page 2
Calipers and bleeders
Axle
Caliper
Bleeder screw thread
Notes
Front, both sides
Twin piston slider
M10 x 1.0
One bleeder each
Rear, both sides
Twin piston slider
M8 x 1.25
One bleeder each. Smaller than the
fronts, checked twice
Rotors and hubs
Front
Rear
Measured outside diameter
13-21/32 in
13-3/4 in
Stamped minimum thickness
1.260 in
1.102 in
How it comes off
Slips off over the studs once caliper and
bracket are out
Rotor bolts to the back of the hub. Axle shaft
out, then hub and rotor come off together
Condition
Light rust, no cracks
Light rust, no cracks. Hub oil wet but not leaking
Fluids
Fluid
Spec
Quantity
Brake fluid, complete change
DOT 4
2-1/4 quarts last time we did one, all four corners
Rear axle lube
SAE 75W-140 synthetic
Figure one pint lost each time both hubs come off
Other notes
• Wheel sensor rings are on the hubs, not the rotors. They stay put.
• Pads all have the wear clips in the box, no separate hardware kit.
• Lining B pads: 2 front axle sets and 2 rear axle sets, in my cage, shelf 3. I will bring them over with the bus.
• Bus gets to Curtis Creek Friday May 15 in the afternoon.
• Owner wants it back clean. No holes in the body for wiring please. Use the hatch over the step well.
Signed: Carl Perry April 6, 2026
```

## 04\_Okafor\_email\_pedal\_sensor.eml

[Open the file](inputs/04_Okafor_email_pedal_sensor.eml) · email, 1 KB

```
From: Cheyenne Okafor <cheyenne.okafor@curtiscreektest.com>
To: Keisha Lucas <keisha.lucas@curtiscreektest.com>
Cc: Tunde Tesfaye <tunde.tesfaye@curtiscreektest.com>
Date: Mon, 13 Apr 2026 11:26:00 -0400
Subject: Re: Pedal sensor CC-118, when can I have it back?

Hi Keisha,

We finish with the pedal sensor on Wednesday April 29. I will carry it over
to you first thing Thursday April 30, with its cable. I cannot let it go
before then, the customer is at the track with us that Wednesday.

The leads and the M12 cables stay with us through June 30. Please leave the
six plug thermocouples in the bin for me too. We fit them in May.

Thanks,
Cheyenne


On Mon, Apr 13, 2026 at 8:52 AM, Keisha Lucas wrote:
> Morning Cheyenne,
>
> Tunde needs CC-118 for the Tidewater bus, job 26-014. Installation starts
> Monday May 18. When does 26-009 let go of it?
>
> I can get it packed the day after you bring it back.
>
> Keisha
```

## 05\_Highlandtown\_quote\_HT-22871\_and\_prices.xlsx

[Open the file](inputs/05_Highlandtown_quote_HT-22871_and_prices.xlsx) · Excel workbook, 11 KB

**Sheet: Quote HT-22871**

| Highlandtown Fleet Parts, quote HT-22871 |   |   |   |   |   |
|---|---|---|---|---|---|
| 3910 East Lombard Street, Baltimore, MD 21224, 410-555-0162 |   |   |   |   |   |
| April 10, 2026. Valid through May 22, 2026. |   |   |   |   |   |
| For Carl Perry, Tidewater Coach &amp; Mobility. Deliver to Curtis Creek Vehicle Test Laboratory. |   |   |   |   |   |
| Vehicle given: Granger G450 DRW, date 02/24 |   |   |   |   |   |
| Line | Part no. | Description | Quantity | Unit price | Extended |
| 1 | HR-55163 | Rotor, front, plain | 8 | 134.9 | 1079.2 |
| 2 | HR-56077 | Rotor, rear, DRW, plain | 8 | 163.8 | 1310.4 |
| 3 | HW-1411-41 | Pad set, front axle, SD-41 | 2 | 126.4 | 252.8 |
| 4 | HW-1502-41 | Pad set, rear axle, SD-41 | 2 | 109.2 | 218.4 |
| 5 | BF4-G | Brake fluid, DOT 4, gallon | 2 | 38.5 | 77 |
|   |   | Delivery on our truck, orders over \$250 |   |   | 0 |
|   |   | Total before tax |   |   | 2937.8 |
| Rear rotors HR-56077: 4 on the shelf in Baltimore today. A factory shipment of 24 is due here Monday June 1. Back orders go out on the truck the next morning. |   |   |   |   |   |
| Baltimore stock reaches you the business day after the order. Harrisburg stock takes two business days from the order. |   |   |   |   |   |
| We hold stock for later delivery dates at no charge if the order shows the dates. |   |   |   |   |   |
| Parts for other dates and axles are on the next sheet. Those prices hold for the same period. |   |   |   |   |   |
| Returns within 30 days, unopened, 15% restocking. |   |   |   |   |   |

**Sheet: G-series**

| Highlandtown Fleet Parts: stock and prices, Granger G-series |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sent with quote HT-22871, April 10, 2026. Stock as of that morning. SRW is single rear wheels, DRW is dual. Dates are production dates, month/year. |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Group | Fits | Dates | Wheels | Description | Diameter, in | Price | Unit | Baltimore | Balt. lot | Harrisburg | Hbg. lot |
| HR-54010 | Rotor, front | Granger G350 | 01/17 to date | SRW | Rotor, front, plain | 13.03 | 98.5 | each | 9 |   | 20 |   |
| HR-55120 | Rotor, front | Granger G450 | 06/18 to 11/23 | SRW, DRW | Rotor, front, plain | 13.66 | 121.4 | each | 14 |   | 31 |   |
| HR-55120CS | Rotor, front | Granger G450 | 06/18 to 11/23 | SRW, DRW | Rotor, front, coated, slotted | 13.66 | 168 | each | 6 |   | 8 |   |
| HR-55163 | Rotor, front | Granger G450 | 12/23 to date | SRW, DRW | Rotor, front, plain | 14.29 | 134.9 | each | 22 |   | 40 |   |
| HR-55163CS | Rotor, front | Granger G450 | 12/23 to date | SRW, DRW | Rotor, front, coated, slotted | 14.29 | 182.5 | each | 4 |   | 6 |   |
| HR-56012 | Rotor, rear | Granger G450 | 06/18 to date | SRW | Rotor, rear, plain | 13.39 | 142.2 | each | 8 |   | 12 |   |
| HR-56077 | Rotor, rear | Granger G450 | 06/18 to date | DRW | Rotor, rear, plain | 13.75 | 163.8 | each | 4 |   | 0 |   |
| HR-56077CS | Rotor, rear | Granger G450 | 06/18 to date | DRW | Rotor, rear, coated, slotted | 13.75 | 212 | each | 12 |   | 10 |   |
| HR-57140 | Rotor, front | Granger G550 | 01/19 to date | DRW | Rotor, front, plain | 14.53 | 158.75 | each | 5 |   | 9 |   |
| HR-57188 | Rotor, rear | Granger G550 | 01/19 to date | DRW | Rotor, rear, plain | 14.72 | 181.3 | each | 6 |   | 4 |   |
| HW-1290-41 | Pads, front | Granger G350 | 01/17 to date | SRW | Pad set, front axle, Hartwell SD-41, wear clips included |   | 94.2 | axle set | 5 | 2602 | 8 | 2602 |
| HW-1290-22 | Pads, front | Granger G350 | 01/17 to date | SRW | Pad set, front axle, Hartwell ST-22 economy, wear clips included |   | 58.4 | axle set | 9 | 2549 | 14 | 2549 |
| HW-1328-41 | Pads, front | Granger G450 | 06/18 to 11/23 | SRW, DRW | Pad set, front axle, Hartwell SD-41, wear clips included |   | 118.6 | axle set | 1 | 2531 | 2 | 2606 |
| HW-1328-22 | Pads, front | Granger G450 | 06/18 to 11/23 | SRW, DRW | Pad set, front axle, Hartwell ST-22 economy, wear clips included |   | 73.53 | axle set | 5 | 2549 | 8 | 2549 |
| HW-1411-41 | Pads, front | Granger G450 | 12/23 to date | SRW, DRW | Pad set, front axle, Hartwell SD-41, wear clips included |   | 126.4 | axle set | 6 | 2604 | 10 | 2604 |
| HW-1411-22 | Pads, front | Granger G450 | 12/23 to date | SRW, DRW | Pad set, front axle, Hartwell ST-22 economy, wear clips included |   | 78.37 | axle set | 10 | 2549 | 16 | 2549 |
| HW-1465-41 | Pads, rear | Granger G450 | 06/18 to date | SRW | Pad set, rear axle, Hartwell SD-41, wear clips included |   | 101.75 | axle set | 3 | 2540 | 4 | 2540 |
| HW-1465-22 | Pads, rear | Granger G450 | 06/18 to date | SRW | Pad set, rear axle, Hartwell ST-22 economy, wear clips included |   | 63.09 | axle set | 7 | 2549 | 10 | 2549 |
| HW-1502-41 | Pads, rear | Granger G450 | 06/18 to date | DRW | Pad set, rear axle, Hartwell SD-41, wear clips included |   | 109.2 | axle set | 4 | 2544 | 6 | 2544 |
| HW-1502-22 | Pads, rear | Granger G450 | 06/18 to date | DRW | Pad set, rear axle, Hartwell ST-22 economy, wear clips included |   | 67.7 | axle set | 8 | 2549 | 12 | 2549 |
| HW-1620-41 | Pads, front | Granger G550 | 01/19 to date | DRW | Pad set, front axle, Hartwell SD-41, wear clips included |   | 139.9 | axle set | 2 | 2512 | 5 | 2601 |
| HW-1620-22 | Pads, front | Granger G550 | 01/19 to date | DRW | Pad set, front axle, Hartwell ST-22 economy, wear clips included |   | 86.74 | axle set | 6 | 2549 | 11 | 2549 |
| HW-1633-41 | Pads, rear | Granger G550 | 01/19 to date | DRW | Pad set, rear axle, Hartwell SD-41, wear clips included |   | 131.6 | axle set | 3 | 2533 | 3 | 2533 |
| HW-1633-22 | Pads, rear | Granger G550 | 01/19 to date | DRW | Pad set, rear axle, Hartwell ST-22 economy, wear clips included |   | 81.59 | axle set | 7 | 2549 | 9 | 2549 |
| HS-60F | Axle | Granger 60F axle | all | SRW | Hub oil seal, rear, full floating |   | 18.9 | each | 14 |   | 22 |   |
| HS-80F | Axle | Granger 80F axle | all | DRW | Hub oil seal, rear, full floating |   | 22.35 | each | 26 |   | 40 |   |
| HS-M110 | Axle | Granger M110 axle | all | DRW | Hub oil seal, rear, full floating |   | 26.8 | each | 8 |   | 12 |   |
| AG-60F | Axle | Granger 60F axle | all | SRW | Axle shaft flange gasket |   | 5.1 | each | 30 |   | 60 |   |
| AG-80F | Axle | Granger 80F axle | all | DRW | Axle shaft flange gasket |   | 5.9 | each | 44 |   | 60 |   |
| AG-M110 | Axle | Granger M110 axle | all | DRW | Axle shaft flange gasket |   | 6.4 | each | 12 |   | 60 |   |
| BB-80F-I | Brake and hub | Granger 80F axle | 06/18 to date | DRW | Hub bearing, inner, cone and cup |   | 61.4 | each | 6 |   | 6 |   |
| BB-80F-O | Brake and hub | Granger 80F axle | 06/18 to date | DRW | Hub bearing, outer, cone and cup |   | 54.2 | each | 6 |   | 6 |   |
| HN-80F | Brake and hub | Granger 80F axle | 06/18 to date | DRW | Hub nut, reusable |   | 27.6 | each | 5 |   | 6 |   |
| CG-450F | Brake and hub | Granger G450 | 06/18 to date | SRW, DRW | Caliper, front, reman. Core charge \$60.00 |   | 148 | each | 4 |   | 6 |   |
| CG-450R | Brake and hub | Granger G450 | 06/18 to date | DRW | Caliper, rear, reman. Core charge \$60.00 |   | 139 | each | 4 |   | 6 |   |
| BH-450F | Brake and hub | Granger G450 | 06/18 to date | SRW, DRW | Brake hose, front |   | 24.3 | each | 10 |   | 6 |   |
| BH-450R | Brake and hub | Granger G450 | 06/18 to date | DRW | Brake hose, rear |   | 26.7 | each | 8 |   | 6 |   |
| MC-450 | Brake and hub | Granger G450 | 06/18 to date | SRW, DRW | Master cylinder, new |   | 212 | each | 2 |   | 6 |   |
| SR-80F | Brake and hub | Granger 80F axle | 06/18 to date | DRW | Antilock sensor ring, rear |   | 33.1 | each | 3 |   | 6 |   |
| AL90-Q | Fluids |   |   |   | Axle lube, SAE 75W-90 synthetic, quart |   | 15.4 | quart | 40 |   | 100 |   |
| AL140-Q | Fluids |   |   |   | Axle lube, SAE 75W-140 synthetic, quart |   | 20.75 | quart | 24 |   | 100 |   |
| AL140-G | Fluids |   |   |   | Axle lube, SAE 75W-140 synthetic, gallon |   | 74 | gallon | 6 |   | 100 |   |
| BF3-Q | Fluids |   |   |   | Brake fluid, DOT 3, quart |   | 8.2 | quart | 60 |   | 100 |   |
| BF4-Q | Fluids |   |   |   | Brake fluid, DOT 4, quart |   | 11.8 | quart | 48 |   | 100 |   |
| BF4-QC | Fluids |   |   |   | Brake fluid, DOT 4, case of 12 quarts |   | 124.8 | case | 7 |   | 100 |   |
| BF4-G | Fluids |   |   |   | Brake fluid, DOT 4, gallon |   | 38.5 | gallon | 12 |   | 100 |   |
| BF5-Q | Fluids |   |   |   | Brake fluid, DOT 5 silicone, quart |   | 27.9 | quart | 6 |   | 100 |   |
| BC-NC | Fluids |   |   |   | Brake cleaner, non-chlorinated, can |   | 5.95 | can | 96 |   | 100 |   |

## 06\_Halden\_DL-4\_system\_data\_and\_prices.pdf

[Open the file](inputs/06_Halden_DL-4_system_data_and_prices.pdf) · PDF, 55 KB

```
--- page 1 of 2 ---
HALDEN INSTRUMENTS
DL-4 vehicle data logger   |   System data and prices 2026
Halden Instruments, Inc.   |   2280 Enterprise Parkway, Twinsburg, OH 44087   |   Doc. H-4400-26A   |   Prices effective January 5, 2026
Page 1
DL-4 vehicle data logger
The DL-4 is a four-slot logger for track and road work. Any module works in any slot. All modules in one chassis share one
clock. The chassis runs on 9 to 36 Vdc from the vehicle. It has no accessory power outlet. Channels are viewed live on a
laptop over Ethernet, or on the IC-7 display.
Modules
Model
Function
Slots
Channels
GC-1
GPS speed and distance, 2 CAN ports
1
GPS + 2 CAN
AI-8
Voltage input
1
8
BR-4
Strain bridge input, mV/V sensors
1
4
TC-16N
Thermocouple input
1
16
TC-8I
Thermocouple input, isolated
1
8
TC-16I
Thermocouple input, isolated
1
16
EX-4
Expansion chassis. Adds four slots to one DL-4, same clock
none
n/a
AI-8 voltage input module
Item
Value
Inputs
8 differential, ±10 V or ±5 V by channel, 24 bit
Accuracy
±0.05% of range, -4 to 158 °F
Sample rate
Up to 10,000 samples per second per channel
Sensor supply
One regulated supply shared by all 8 channels. Set for the whole module at 5.000 V or 10.000 V. 120 mA
total.
Current loop sensors
External 250 ohm resistor across the input, supplied by user
Connection
Removable screw terminals
BR-4 strain bridge module
Item
Value
Inputs
4 full bridge, 120 to 1,000 ohm, ±4 mV/V or ±16 mV/V
Bridge supply
5 V, each channel
Accuracy
±0.05% of range
Thermocouple modules
Item
TC-16N
TC-8I
TC-16I
Channels
16
8
16
Types
B, E, J, K, N, R, S, T, set by
channel
Same
Same
Accuracy with Type K, module only
±0.8 °F
±1.0 °F
±1.0 °F
Sample rate, per channel
10 per second
50 per second
50 per second
Isolation, channel to chassis
None
250 Vrms
250 Vrms
Isolation, channel to channel
None. Inputs share one
common.
250 Vrms
250 Vrms
Common mode range, channel to channel
±1.4 V
±350 V
±350 V
Connection
Miniature sockets
Miniature sockets
Miniature sockets

--- page 2 of 2 ---
HALDEN INSTRUMENTS
DL-4 vehicle data logger   |   System data and prices 2026
Halden Instruments, Inc.   |   2280 Enterprise Parkway, Twinsburg, OH 44087   |   Doc. H-4400-26A   |   Prices effective January 5, 2026
Page 2
SA-1 inline strain gauge amplifier
A small sealed amplifier that fits in the cable of a strain gauge sensor and gives a voltage output for any voltage input.
Item
Value
Sensor
One full bridge, 350 ohm or higher, 2 mV/V or 3 mV/V nominal, by switch
Output
0 to 5 V at nominal sensor output
Supply
9 to 18 Vdc, 45 mA with a 350 ohm bridge
Span as shipped
Within ±1.0% of nominal. Span and zero trimmers under the cap.
Stability
±0.002% of span per °F
Size
0.9 x 3.1 in, IP67
IC-7 in-cab display
7 inch sunlight-readable screen on a suction mount. Shows up to 12 live channels with color limits. One cable to the DL-4
Ethernet port. 4 W, powered over the cable.
Prices and lead times
US dollars, FOB Twinsburg. Lead time is business days from receipt of order to shipment.
Model
Purchase price
Lead time
Rental, per week
DL-4 chassis
$3,950.00
15
$310.00
EX-4 expansion chassis
$1,290.00
20
Not rented
GC-1
$1,480.00
12
$125.00
AI-8
$1,320.00
10
$110.00
BR-4
$1,210.00
10
$105.00
TC-16N
$1,140.00
10
$95.00
TC-8I
$1,865.00
12
$150.00
TC-16I
$3,240.00
45
Not rented
SA-1 inline amplifier
$318.00
4
Not rented
IC-7 display
$640.00
5
$60.00
Calibration certificate, new modules
Included
Included
Rental terms
Four week minimum. Rental starts the day after delivery and ends the day the customer hands the unit to the carrier. Part
weeks are charged as full weeks. Rental units are kept in stock and ship on the date the customer asks for, with a current
NIST-traceable certificate good for at least six months. Damage is charged at purchase price. The IC-7 rental rate applies
only with a DL-4 chassis rental.
Freight to Maryland
Ground, two business days. Small parcel (SA-1, cables) $24.00. Modules and displays $38.00 per shipment. Customer pays
return freight on rentals, $38.00 on our label. Return transit does not count as rental time.
Account contact for Curtis Creek: Anthony Olson, 330-555-0148.
```

## 07\_Corrigan\_PX\_pressure\_sensors\_and\_quote.pdf

[Open the file](inputs/07_Corrigan_PX_pressure_sensors_and_quote.pdf) · PDF, 55 KB

```
--- page 1 of 2 ---
CORRIGAN PRESSURE PRODUCTS
PX series pressure sensors
Corrigan Pressure Products   |   915 Foundry Street, Rockford, IL 61104   |   PX-DS-14   |   Price list in effect through May 29, 2026
Page 1
PX310 and PX420 sensors
Compact stainless steel gauge pressure sensors for hydraulic and general service. Both models share ports, outputs and
connectors.
Performance
Item
PX310
PX420
Static accuracy (linearity, hysteresis, repeatability)
±0.5% of full scale
±0.25% of full scale
Total error band, all effects
±2.0% of full scale, 32 to 185 °F
±1.0% of full scale, -4 to 250 °F
Operating temperature, body and fluid
-4 to 185 °F
-40 to 257 °F
Proof pressure
2 x full scale
2 x full scale
Burst pressure
5 x full scale
5 x full scale
Response time
1 ms
1 ms
Output above full scale
Limited at 103% of full scale
Limited at 103% of full scale
Sealing
IP65
IP67 with M12 connector
Ordering code
PX420 - 3K0 - N2 - A - V - M - 0 is model, range, port, output, seal, connector, certificate, in that order.
Position
Code
Meaning
Added price, each
Model
PX310
See above
Base $238.00
PX420
See above
Base $398.00
Range
1K0
0 to 1,000 psi
none
2K0
0 to 2,000 psi
none
3K0
0 to 3,000 psi
none
5K0
0 to 5,000 psi
none
Port
N2
1/8-27 NPT male
none
N4
1/4-18 NPT male
none
S4
7/16-20 SAE J1926 male, O-ring of the seal material below
$9.00
Output
A
0.5 to 4.5 V, ratiometric. Supply 5.0 ±0.25 Vdc, 8 mA. Maximum supply 6.5
Vdc
none
B
1 to 5 V. Supply 8 to 30 Vdc, 10 mA
none
C
4 to 20 mA, two wire. 10 to 30 Vdc at the sensor
none
D
10 mV/V. Supply 5 to 10 Vdc
less $35.00
Seal
V
Internal seal FKM
none
N
Internal seal NBR
none
E
Internal seal EPDM
$22.00
W
Welded 17-4 PH diaphragm and port, no internal seal. Ranges 3K0 and 5K0
only, port N2 or N4
$68.00
Connector
M
M12, 4 pin
none
D
Sealed 3 pin automotive, with 12 in lead
$11.00
Certificate
0
None
none
C
NIST-traceable, 5 point up and down, with data
$62.00

--- page 2 of 2 ---
CORRIGAN PRESSURE PRODUCTS
PX series pressure sensors
Corrigan Pressure Products   |   915 Foundry Street, Rockford, IL 61104   |   PX-DS-14   |   Price list in effect through May 29, 2026
Page 2
Lead times
Business days from receipt of order to shipment, quantities to 10.
Build
PX310
PX420
Seal V or N
3
5
Seal W
n/a
10
Seal E
25
25
Certificate C
add 2
add 2
Ground freight to Maryland is four business days, $32.00 per shipment for up to 12 sensors. Air is not offered.
Minimum order, returns
No minimum. Sensors built to a customer code are not returnable once installed or pressurized. Repair or replacement of a
failed sensor takes the same lead time as a new one.
Quotation Q-60418
Date
To
Attention
Valid through
April 9, 2026
Tidewater Coach & Mobility, Baltimore, MD, for delivery to Curtis
Creek Vehicle Test Laboratory
Carl Perry
May 15, 2026
Line
Part number
Quantity
Unit
Extended
1
PX420-3K0-N2-A-V-M-0
4
$398.00
$1,592.00
Freight, ground
$32.00
Total before tax
$1,624.00
Carl, thank you for the call. These are our most popular build and I can ship them five business days from order. If the lab
would like another code, use the price list above, and the same freight holds. Put this quote number on the order either
way.
Donald Dominguez, inside sales, 815-555-0126
```

## 08\_Lakeland\_Thermal\_catalog\_pages.pdf

[Open the file](inputs/08_Lakeland_Thermal_catalog_pages.pdf) · PDF, 54 KB

```
--- page 1 of 2 ---
LAKELAND THERMAL SENSOR CO.
Catalog 31, section 6: Brake and fluid thermocouples
Lakeland Thermal Sensor Co.   |   60 Ridge Road, Buffalo, NY 14218   |   Prices effective March 2, 2026
Page 1
Brake lining plug thermocouples
Bare thermocouple junction silver soldered into a copper plug, 0.312 in diameter. The plug presses into a hole drilled from
the back of the lining and is set with cement. The plug stands level with the junction, so it wears with the lining. Glass braid
leads, bare ends.
Part number
Type
Lead
Limits of error
Pack of 10
LT-K-36
K
36 in
Standard
$228.00
LT-K-72
K
72 in
Standard
$262.00
LT-J-36
J
36 in
Standard
$214.00
LT-J-72
J
72 in
Standard
$247.00
Sold in packs of 10 only. Lead time 8 business days. Certificate of conformance to ASTM E230 with each pack.
FP fluid probes
Stainless sheathed, mineral insulated, 1/16 in diameter, with a 48 in flexible lead.
FP - K - 062 - 06 - G - 1 - M is series, type, diameter, length in inches, junction, limits, termination.
Position
Code
Meaning
Added price
Type
K or J
Thermocouple type
none
Diameter
062
1/16 in
Base $58.00
125
1/8 in
Base $54.00
Length
06, 12
6 in, 12 in
12 in adds $5.00
Junction
G
Grounded. Joined to the sheath tip. 0.3 s response
none
U
Ungrounded. Insulated from the sheath. 0.5 s response
none
Limits
1
Standard limits of error, ASTM E230
none
2
Special limits of error, ASTM E230
$14.00
Termination
M
Miniature plug
none
B
Bare ends
less $3.00
Lead time 10 business days. Special limits add 3 business days. Certificate of conformance included.

--- page 2 of 2 ---
LAKELAND THERMAL SENSOR CO.
Catalog 31, section 6: Brake and fluid thermocouples
Lakeland Thermal Sensor Co.   |   60 Ridge Road, Buffalo, NY 14218   |   Prices effective March 2, 2026
Page 2
BA bleeder port adapters
Replaces the bleeder screw of a hydraulic caliper and holds a fluid probe in the passage. Seats on the original bleeder
cone. Cross drilled so the caliper can still be bled. The probe is held by a gland nut and soft ring. Rated 3,000 psi.
Part number
Thread
Probe diameter
Price with FKM ring (-V)
Price with PTFE ring (-T)
BA-M8-062
M8 x 1.25
1/16 in
$31.00
$35.00
BA-M10-062
M10 x 1.0
1/16 in
$31.00
$35.00
BA-M10C-062
M10 x 1.5
1/16 in
$31.00
$35.00
BA-38-062
3/8-24
1/16 in
$31.00
$35.00
BA-14-062
1/4-28
1/16 in
$31.00
$35.00
BA-M10-125
M10 x 1.0
1/8 in
$33.00
$37.50
Add -V or -T to the part number. Either ring from stock, 5 business days.
Accessories
Part number
Item
Price
Lead time
KX-20M
Extension lead, Type K, 20 ft, miniature plug and socket, shielded
$31.00
5
JX-20M
Extension lead, Type J, 20 ft, miniature plug and socket, shielded
$31.00
5
MP-K
Miniature plug, Type K
$4.10
Stock
MS-K
Miniature socket, Type K
$4.60
Stock
CEM-31
Ceramic cement for plug thermocouples, 2 oz jar, sets about 50 plugs. Shelf
life 12 months
$26.00
5
DRL-312
Step drill for 0.312 plugs
$44.00
5
Ground freight to Maryland three business days, $28.00 per shipment. We ship complete unless the order asks otherwise.
Orders and questions: 716-555-0173
```

## 09\_Instrument\_room\_stock\_2026-04-13.xlsx

[Open the file](inputs/09_Instrument_room_stock_2026-04-13.xlsx) · Excel workbook, 11 KB

**Sheet: Stock**

| Instrument room and stores list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Checked Monday April 13, 2026, K. Lucas. "On hand" includes anything promised or out. |   |   |   |   |   |   |   |   |
| Asset / bin | Description | Maker part no. | On hand | Promised | Promised to | Calibration due | Location | Notes |
| CC-101 | Data logger, 4 slot | Halden DL-4 | 1 | 0 |   |   | Instrument room | See sheet Logger |
| CC-102 | GPS speed and CAN module | Halden GC-1 | 1 | 0 |   | 2027-01-20 | In CC-101 |   |
| CC-103 | Voltage input module, 8 ch | Halden AI-8 | 1 | 0 |   | 2026-11-17 | In CC-101 |   |
| CC-104 | Strain bridge module, 4 ch | Halden BR-4 | 1 | 0 |   | 2026-11-17 | In CC-101 | Only used for the pedal sensor lately |
| CC-105 | Thermocouple module, 16 ch | Halden TC-16N | 1 | 0 |   | 2027-02-09 | In CC-101 | Job 25-061 said pad temps jumped about on the bus. Bench check good, put back |
| CC-106 | Data logger, older, 8 ch | Halden DL-2 | 1 | 0 |   |   | Shelf 9 | Dead power supply. Parts only |
| CC-112 | Accelerometer, ±2 g, 0.5 to 4.5 V out, 8 to 30 Vdc supply, 8 mA | Sandow AC-2 | 1 | 0 |   | 2026-09-22 | Cabinet 1 | Holds its output over the full supply range |
| CC-115 | String potentiometer, 10 in, 5 kohm, 30 V max | Sandow SP-10 | 1 | 0 |   | 2026-10-06 | Cabinet 1 |   |
| CC-118 | Pedal force sensor, 300 lbf, 2 mV/V, 350 ohm | Merritt PF-300 | 1 | 1 | 26-009, see Cheyenne | 2026-06-05 | Out | mV/V output, goes to the bridge module |
| CC-121 | Air temperature probe, Type K, 1/8 in, ungrounded, special limits, own 20 ft lead | Lakeland | 2 | 0 |   | 2026-12-01 | Cabinet 2 |   |
| CC-125 | Surface probe, Type K, hand held | Lakeland | 1 | 0 |   | 2026-08-14 | Cabinet 2 |   |
| CC-128 | Pressure sensor, 0 to 1,000 psi, 0.5 to 4.5 V, FKM | Corrigan PX310-1K0-N2-A-V-M-C | 3 | 0 |   | 2026-07-30 | Cabinet 3 | From the fuel pump job |
| CC-131 | Load cell, 5,000 lbf | Merritt LC-5K | 1 | 0 |   | 2026-10-14 | Cabinet 1 |   |
| CC-133 | Infrared thermometer | Fenwick IR-9 | 2 | 0 |   | 2026-08-03 | Cabinet 2 |   |
| CC-137 | Multimeter | Fenwick M87 | 3 | 1 | 26-009 | 2026-12-15 | Bench |   |
| CC-140 | Torque sensor, 600 lbf-ft | Merritt TS-600 | 1 | 0 |   | 2027-02-03 | Cabinet 1 |   |
| CC-144 | Torque wrench, 50 to 250 lbf-ft | Ardmore | 2 | 0 |   | 2026-09-09 | Tool crib |   |
| CC-147 | Wheel scales, set of 4 | Intrepid WS-4 | 1 | 0 |   | 2026-10-28 | Bay 2 |   |
| CC-150 | Brake moisture tester | Fenwick BF-2 | 1 | 0 |   |   | Tool crib | Reference only |
| T-01 | Plug thermocouple, Type K, 36 in, standard limits | Lakeland LT-K-36 | 14 | 6 | 26-009 |   | Bin T1 |   |
| T-02 | Plug thermocouple, Type J, 36 in, standard limits | Lakeland LT-J-36 | 20 | 0 |   |   | Bin T2 | Left from 2023 trailer job |
| T-03 | Miniature plug, Type K | Lakeland MP-K | 22 | 0 |   |   | Bin T3 | Reusable, screw terminals |
| T-04 | Miniature socket, Type K | Lakeland MS-K | 9 | 0 |   |   | Bin T3 |   |
| T-05 | Miniature plug, Type J | Lakeland MP-J | 11 | 0 |   |   | Bin T4 |   |
| T-06 | Extension lead, Type K, 20 ft, miniature ends | Lakeland KX-20M | 14 | 4 | 26-009, through June 30 |   | Hook board | All tested March |
| T-07 | Extension lead, Type J, 20 ft, miniature ends | Lakeland JX-20M | 5 | 0 |   |   | Hook board |   |
| T-08 | Ceramic cement, 2 oz | Lakeland CEM-31 | 1 | 0 |   |   | Bin T5 | Opened 2024, gone hard |
| T-09 | Step drill, 0.312 plug | Lakeland DRL-312 | 2 | 0 |   |   | Tool crib | One new, one fair |
| T-10 | Fluid probe, Type K, 1/8 in, grounded, standard limits | Lakeland FP-K-125-06-G-1-M | 3 | 0 |   |   | Bin T6 |   |
| T-11 | Thermocouple wire, Type K, glass braid, 24 ga, ft | Lakeland | 120 | 0 |   |   | Bin T7 |   |
| E-01 | M12 cable, 4 pin, 15 ft, open end | Corbel M12-4-15 | 7 | 2 | 26-009 |   | Hook board | Fits the Corrigan M connector |
| E-02 | M12 cable, 4 pin, 30 ft, open end | Corbel M12-4-30 | 1 | 0 |   |   | Hook board |   |
| E-03 | Ethernet cable, 25 ft, industrial | Corbel | 3 | 0 |   |   | Hook board |   |
| E-04 | CAN cable, 10 ft, with terminator | Corbel | 4 | 1 | 26-009 |   | Hook board |   |
| E-05 | Hook-up wire, 20 ga, shielded pair, ft | Corbel | 310 | 0 |   |   | Bin E2 |   |
| E-06 | Ferrules, assorted, box |   | 2 | 0 |   |   | Bin E3 |   |
| E-07 | Split loom, 1/2 in, high temperature, ft |   | 85 | 0 |   |   | Bin E4 |   |
| E-08 | Cable ties, stainless, 8 in |   | 160 | 0 |   |   | Bin E4 |   |
| E-09 | Fuse tap, mini blade |   | 12 | 0 |   |   | Bin E5 |   |
| E-10 | Laptop, test, rugged | Corbel RT-14 | 2 | 1 | 26-009 |   | Instrument room |   |
| E-11 | Laptop mount, seat rail |   | 1 | 0 |   |   | Cabinet 4 |   |
| H-01 | Tee with gauge port, steel, -3 AN, 3/8-24, 37 deg, 1/8 NPT port | Patuxent BT-AN3-N2 | 6 | 0 |   |   | Bin H1 | Race car job |
| H-02 | Tee with gauge port, steel, -4 AN, 7/16-20, 37 deg, 1/8 NPT port | Patuxent BT-AN4-N2 | 2 | 0 |   |   | Bin H1 | Race car job |
| H-03 | Plug, 1/8 NPT, steel, hex socket |   | 18 | 0 |   |   | Bin H2 |   |
| H-04 | Thread sealant, anaerobic, hydraulic, 50 ml | Torval 545 | 2 | 0 |   |   | Cabinet 5 | Good to 2027. Brake fluid safe |
| H-05 | Test hose, 1/8 NPT, 5,000 psi, 24 in | Patuxent | 4 | 0 |   |   | Bin H3 | Used with hydraulic oil |
| H-06 | Pressure snubber, 1/8 NPT | Patuxent SN-N2 | 3 | 0 |   |   | Bin H3 |   |
| F-01 | Brake fluid, DOT 4, quart | Highlandtown BF4-Q | 4 | 0 |   |   | Cabinet 5 | Sealed, dated 01/26 |
| F-02 | Brake fluid, DOT 4, gallon | Highlandtown BF4-G | 1 | 0 |   |   | Cabinet 5 | Opened in February, about half left |
| F-03 | Brake fluid, DOT 3, quart | Highlandtown BF3-Q | 6 | 0 |   |   | Cabinet 5 | Sealed |
| F-04 | Axle lube, SAE 75W-90, quart | Highlandtown AL90-Q | 5 | 0 |   |   | Cabinet 5 |   |
| F-05 | Brake cleaner, non-chlorinated, can |   | 26 | 0 |   |   | Cabinet 5 |   |
| F-06 | Wheel bearing grease, tube |   | 7 | 0 |   |   | Cabinet 5 |   |
| F-07 | Silicone brake lubricant, tube |   | 5 | 0 |   |   | Cabinet 5 |   |
| F-08 | Waste fluid drum, 15 gal |   | 1 | 0 |   |   | Bay 3 | Pickup in May |
| M-01 | Pressure bleeder with Granger cap | Ardmore PB-5 | 1 | 0 |   |   | Tool crib | New hose March |
| M-02 | Hub nut socket, 80F axle | Ardmore | 1 | 0 |   |   | Tool crib |   |

… (4 more rows in the original file)

**Sheet: Logger**

| CC-101, how it is fitted today |   |   |   |
|---|---|---|---|
| Slot | Asset | Module | Last used for |
| 1 | CC-102 | GC-1 | Speed, 2 CAN |
| 2 | CC-103 | AI-8 | Set to 10 V supply since the March job. Can be changed |
| 3 | CC-104 | BR-4 | Pedal force |
| 4 | CC-105 | TC-16N | Temperatures |

**Sheet: Out and promised**

| Job 26-009, Cheyenne Okafor, through June 30, 2026 |   |   |   |
|---|---|---|---|
| Asset / bin | Quantity | Out since | Back |
| CC-118 | 1 | 2026-03-30 | See Cheyenne's email |
| CC-137 | 1 | 2026-03-30 | 2026-06-30 |
| T-01 | 6 |   | Will be used up |
| T-06 | 4 | 2026-03-30 | 2026-06-30 |
| E-01 | 2 | 2026-03-30 | 2026-06-30 |
| E-04 | 1 | 2026-03-30 | 2026-06-30 |
| E-10 | 1 | 2026-03-30 | 2026-06-30 |

## 10\_Piedmont\_calibration\_rates.pdf

[Open the file](inputs/10_Piedmont_calibration_rates.pdf) · PDF, 51 KB

```
PIEDMONT FORCE CALIBRATION
Rates and turnaround 2026
Piedmont Force Calibration   |   118 Monocacy Boulevard, Frederick, MD 21701   |   301-555-0119   |   ISO/IEC 17025 accredited
Page 1
Force and torque instruments
Code
Service
Price
F-100
Load cell or pedal force sensor to 2,000 lbf, sensor only, output in mV/V, certificate with data
$285.00
F-100S
Add to F-100: sensor calibrated together with the customer's own amplifier or indicator,
adjusted and reported as one system in output units
$95.00
F-110
Load cell 2,000 to 20,000 lbf, sensor only
$360.00
T-200
Torque sensor to 1,000 lbf-ft
$340.00
R-5
Rush, 5 business days
$160.00
R-REP
Repair or adjustment, per hour
$115.00
Turnaround
Standard turnaround is 10 business days. Rush is 5. The day we receive the instrument is day zero, and we ship on the last
day. Certificates travel with the instrument. Calibration interval is 12 months unless the customer asks for another.
Sending instruments
Send every part of a system in one box, with cables, and name the output range and supply voltage you use. Ground to
and from Baltimore is one business day, $22.00 each way.
Curtis Creek account
Asset
Instrument
Last calibrated
Due
CC-118
Pedal force sensor, 300 lbf, 2 mV/V, 350 ohm
June 5, 2025
June 5, 2026
CC-131
Load cell, 5,000 lbf
October 14, 2025
October 14, 2026
CC-140
Torque sensor, 600 lbf-ft
February 3, 2026
February 3, 2027
```

## 11\_Patuxent\_Brake\_Fittings\_prices\_2026-04.csv

[Open the file](inputs/11_Patuxent_Brake_Fittings_prices_2026-04.csv) · CSV table, 3 KB

| part\_no | description | end\_1\_female | end\_2\_male | seat | port | material | price\_each | stock | ship\_days |
|---|---|---|---|---|---|---|---|---|---|
| BT-IF316-N2 | Inline tee with gauge port, 3/16 in tube | 3/8-24 | 3/8-24 | SAE 45 deg inverted flare | 1/8-27 NPT female | steel | 31.75 | 38 | 1 |
| BT-IF14-N2 | Inline tee with gauge port, 1/4 in tube | 7/16-24 | 7/16-24 | SAE 45 deg inverted flare | 1/8-27 NPT female | steel | 34.50 | 22 | 1 |
| BT-IF516-N2 | Inline tee with gauge port, 5/16 in tube | 1/2-20 | 1/2-20 | SAE 45 deg inverted flare | 1/8-27 NPT female | steel | 37.25 | 9 | 1 |
| BT-AN3-N2 | Inline tee with gauge port, -3 AN, 3/16 in tube | 3/8-24 | 3/8-24 | 37 deg flare | 1/8-27 NPT female | steel | 29.90 | 41 | 1 |
| BT-AN4-N2 | Inline tee with gauge port, -4 AN, 1/4 in tube | 7/16-20 | 7/16-20 | 37 deg flare | 1/8-27 NPT female | steel | 31.90 | 33 | 1 |
| BT-BF10-N2 | Inline tee with gauge port, 4.75 mm tube | M10 x 1.0 | M10 x 1.0 | ISO bubble flare | 1/8-27 NPT female | steel | 36.25 | 17 | 1 |
| BT-BF12-N2 | Inline tee with gauge port, 6 mm tube | M12 x 1.0 | M12 x 1.0 | ISO bubble flare | 1/8-27 NPT female | steel | 39.50 | 12 | 1 |
| BT-DF10-N2 | Inline tee with gauge port, 4.75 mm tube | M10 x 1.0 | M10 x 1.0 | DIN 45 deg double flare | 1/8-27 NPT female | steel | 36.25 | 8 | 1 |
| UN-IF316 | Union, 3/16 in tube | 3/8-24 | 3/8-24 female | SAE 45 deg inverted flare |   | steel | 4.85 | 120 | 1 |
| UN-IF14 | Union, 1/4 in tube | 7/16-24 | 7/16-24 female | SAE 45 deg inverted flare |   | steel | 5.10 | 95 | 1 |
| UN-BF10 | Union, 4.75 mm tube | M10 x 1.0 | M10 x 1.0 female | ISO bubble flare |   | steel | 5.60 | 70 | 1 |
| AD-IF316-AN3 | Adapter, 3/16 in inverted flare to -3 AN | 3/8-24 | 3/8-24 | 45 deg to 37 deg |   | steel | 9.80 | 44 | 1 |
| AD-IF14-AN4 | Adapter, 1/4 in inverted flare to -4 AN | 7/16-24 | 7/16-20 | 45 deg to 37 deg |   | steel | 10.40 | 30 | 1 |
| AD-BF10-AN3 | Adapter, M10 bubble flare to -3 AN | M10 x 1.0 | 3/8-24 | ISO bubble to 37 deg |   | steel | 11.60 | 25 | 1 |
| TN-316 | Tube nut, 3/16 in |   | 3/8-24 | SAE 45 deg inverted flare |   | steel | 0.95 | 400 | 1 |
| TN-14 | Tube nut, 1/4 in |   | 7/16-24 | SAE 45 deg inverted flare |   | steel | 1.10 | 360 | 1 |
| TN-BF10 | Tube nut, 4.75 mm |   | M10 x 1.0 | ISO bubble flare |   | steel | 1.25 | 280 | 1 |
| TN-AN3 | Tube nut, -3 AN | 3/8-24 |   | 37 deg flare |   | steel | 2.40 | 150 | 1 |
| TS-AN3 | Tube sleeve, -3 AN |   |   | 37 deg flare |   | steel | 1.60 | 150 | 1 |
| NC-316-25 | Brake pipe, nickel-copper, 3/16 in, 25 ft coil |   |   |   |   | nickel-copper | 41.00 | 18 | 1 |
| NC-14-25 | Brake pipe, nickel-copper, 1/4 in, 25 ft coil |   |   |   |   | nickel-copper | 52.00 | 11 | 1 |
| PL-IF316 | Plug, inverted flare, 3/16 in |   | 3/8-24 | SAE 45 deg inverted flare |   | steel | 1.75 | 90 | 1 |
| PL-BF10 | Plug, bubble flare, 4.75 mm |   | M10 x 1.0 | ISO bubble flare |   | steel | 2.10 | 60 | 1 |
| PL-N2 | Pipe plug, 1/8 NPT, hex socket |   | 1/8-27 NPT |   |   | steel | 0.80 | 500 | 1 |
| SN-N2 | Pressure snubber, 1/8 NPT | 1/8-27 NPT | 1/8-27 NPT |   |   | stainless | 14.20 | 27 | 1 |
| GA-3K-N2 | Gauge, 0 to 3000 psi, 2.5 in, glycerin filled |   | 1/8-27 NPT |   |   | brass | 38.00 | 14 | 1 |
| EL-N2 | Street elbow, 90 deg, 1/8 NPT | 1/8-27 NPT | 1/8-27 NPT |   |   | steel | 4.20 | 85 | 1 |
| EX-N2-3 | Extension, 1/8 NPT, 3 in | 1/8-27 NPT | 1/8-27 NPT |   |   | steel | 5.30 | 40 | 1 |
| CW-10 | Copper washer, 10 mm |   |   |   |   | copper | 0.35 | 900 | 1 |
| CW-12 | Copper washer, 12 mm |   |   |   |   | copper | 0.40 | 800 | 1 |
| BS-M8 | Bleeder screw, M8 x 1.25 |   | M8 x 1.25 |   |   | steel | 2.30 | 130 | 1 |
| BS-M10 | Bleeder screw, M10 x 1.0 |   | M10 x 1.0 |   |   | steel | 2.30 | 145 | 1 |
| BS-38 | Bleeder screw, 3/8-24 |   | 3/8-24 |   |   | steel | 2.10 | 110 | 1 |
| VB-2 | Test valve block, 2 station, 5000 psi | 1/8-27 NPT | 1/8-27 NPT |   |   | steel | 126.00 | 3 | 1 |
| FRT-GRD | Ground freight to Maryland, per order up to 20 lb, 2 business days |   |   |   |   |   | 14.00 |   |   |
| VENDOR | Patuxent Brake Fittings, 2415 Old Washington Road, Waldorf, MD 20601, 301-555-0137. Prices April 2026, good through June 30, 2026 |   |   |   |   |   |   |   |   |

## 12\_Carl\_starting\_list.xlsx

[Open the file](inputs/12_Carl_starting_list.xlsx) · Excel workbook, 6 KB

**Sheet: List**

| Starting list for the brake test, bus 22-0417 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Carl Perry, April 10. Prices from quotes or catalogs, before tax and freight. |   |   |   |   |   |   |
| What | Part no. | Quantity | About, each | About, total | Where | Carl's notes |
| Rotors, front | HR-55163 | 8 | 134.9 | 1079.2 | Highlandtown | 4 runs, 2 each |
| Rotors, rear | HR-56077 | 8 | 163.8 | 1310.4 | Highlandtown | They only have 4 now, rest June 1 |
| Pads, front, production | HW-1411-41 | 2 | 126.4 | 252.8 | Highlandtown | Runs A1, A2. The B pads are in my cage |
| Pads, rear, production | HW-1502-41 | 2 | 109.2 | 218.4 | Highlandtown |   |
| Brake fluid DOT 4 | BF4-G | 2 | 38.5 | 77 | Highlandtown | Gallons are cheaper |
| Pressure sensors | PX420-3K0-N2-A-V-M-0 | 4 | 398 | 1592 | Corrigan, Q-60418 | Donald says most popular, ships in a week |
| Tees for the sensors | -3 AN, 3/8-24 | 4 | 0 | 0 | Curtis Creek shelf | You have six. Same thread as our lines |
| Pad thermocouples | LT-K-36 | 2 | 228 | 456 | Lakeland | Packs of 10. 8 per lining x 2 linings |
| Fluid probes | FP-K-062-06-G-1-M | 4 | 58 | 232 | Lakeland | Grounded reads faster |
| Bleeder adapters | BA-M10-062-V | 4 | 31 | 124 | Lakeland |   |
| Thermocouple module | TC-16N | 1 | 0 | 0 | Curtis Creek shelf | 16 channels, we need 13 |
| Pedal force sensor | CC-118 | 1 | 0 | 0 | Curtis Creek shelf |   |
| If there is room: |   |   |   |   |   |   |
| In-cab display | IC-7 | 1 | 640 | 640 | Halden | Martha would like this |
| Spare pressure sensor | PX420-3K0-N2-A-V-M-0 | 1 | 398 | 398 | Corrigan | I would like this |
