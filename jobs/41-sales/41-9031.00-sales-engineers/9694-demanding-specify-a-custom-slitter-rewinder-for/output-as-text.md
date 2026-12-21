# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Design\_Input\_Specification\_RFQ\_26-041.docx

[Open the file](output/1_Design_Input_Specification_RFQ_26-041.docx) · Word document, 54 KB

**Design input specification**

One slitter rewinder for Nashua River Facings, Inc., Bay 4, Fitchburg. RFQ 26-041

| **To**           | Piotr Boyd, Chief Engineer                                                                            |
|------------------|-------------------------------------------------------------------------------------------------------|
| **From**         | Emma Dixon, Sales Engineer                                                                            |
| **Copy**         | Kathryn Jenkins; Jonathan Romero                                                                      |
| **Date / issue** | 21 August 2026, issue A, for concept design                                                           |
| **Goes with**    | Calculation workbook (its sheets are named in square brackets below) and arrangement plan, revision A |

#### 1. The design basis

Design **one machine: U1 shafted unwind, C slitting section, R3 turret rewind with automatic doffer and core loader**. It is 41.5 ft long, runs at 1,200 ft/min, and has a regenerative unwind drive and slip-core rewind shafts. One operator runs it. It needs 3,592 of 4,000 scheduled hours in 2029 and leaves 10.2% free, against the 10% Oscar Garrett asks for.

Three facts decide this:

- **Unloading sets the output, not speed.** 74% of 2029 sets are tape, 150 ft long. Winding takes 0.45 min; unloading 20 rolls by hand takes 5.0 min, by doffer 1.3 min. With R1 or R2 the year does not hold the work at any speed.

- **The machine has 43 ft, not 62 ft.** The Division 2 area around the Laminator 2 pan reaches 11 ft into the bay and the egress aisle takes 8 ft. Of the six section combinations, U2 + C + R3 (47 ft) does not fit. U1 + C + R3 does, with 1.5 ft over.

- **U1 loads by the 3-ton crane.** Parent diameter is therefore limited by weight on four products. Glenda Perry says parents can be made to any length.

The customer has not yet agreed to this basis. It goes to him in Kathryn's letter of the same date, with a reply requested by 4 September. Section 12 says what may be drawn now and what should wait.

**How to read the marks**

**G** given by the customer, or read at site by Jonathan. **T** from AR-17 revision F. **W** worked out; the workbook sheet is named. **A** assumed by Sales Engineering, with the reason.

**Table 1. Main design figures**

| **Item**                  | **Value**                                                                   | **Mark** | **Source**                                            |
|---------------------------|-----------------------------------------------------------------------------|----------|-------------------------------------------------------|
| **Design speed**          | 1,200 ft/min (facings, tape); 1,000 planned for films, PET/PE, HB-5         | W / A    | \[Options\]; film speed is our fastest film record, T |
| **Web**                   | 62 in. parent, 60 in. finished, 1 in. trim each side                        | G        | SKU master                                            |
| **Parent, largest**       | 60 in. OD; heaviest 4,897 lb web (PEP-30 at 51 in.), 5,632 lb on the hook   | W        | \[Products\]                                          |
| **Parent, other limits**  | 45 in. metallized films; 51 in. PEP-30; 41 in. HB-5                         | W        | \[Products\]                                          |
| **Finished rolls**        | 3 to 60 in. wide, 1 to 20 across, up to 24 in. OD; 3 in. and 6 in. ID cores | G        | RFQ 2.3                                               |
| **Heaviest set**          | 675 lb (ASJ-60); R3 limit 1,000 lb                                          | W / T    | \[Products\]                                          |
| **Web tension to hold**   | Unwind 14 to 230 lb; rewind 10 to 230 lb                                    | W        | \[Tension\]                                           |
| **Unwind torque**         | 3.9 to 575 lb-ft holding; 1,190 lb-ft in emergency stop                     | W        | \[Unwind\]                                            |
| **Rewind torque**         | 1.5 to 230 lb-ft per shaft position                                         | W        | \[Rewind\]                                            |
| **Highest shaft speed**   | Unwind 679 rpm; rewind 1,310 rpm                                            | W        | \[Unwind\], \[Rewind\]                                |
| **Ramp / emergency stop** | 50 ft/min per s / 5 s or less from 1,200 ft/min                             | T        | AR-17 section 3                                       |
| **Footprint**             | 41.5 ft x 12 ft; 16.5 ft wide over R3                                       | T        | AR-17 section 1                                       |

#### 2. Where the basis departs from the RFQ

| **RFQ** | **Asked for**                         | **Basis**                       | **Reason**                                                                                                                                                                                                                        |
|---------|---------------------------------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2.1** | 1,500 ft/min                          | 1,200 ft/min                    | 1,000 on facings leaves 8.2% free and fails. 1,200 passes, and J-2240 ran paper at that speed. 1,500 on facings adds 2 points. Tape peaks at 671 ft/min whatever the rating: it would need 750 ft of web to reach 1,500 and stop. |
| **2.2** | 60 in. on all parents                 | 60 in. on 8 products, less on 4 | At 60 in. the films put 9,424 lb on the hook, PEP-30 7,546 lb and HB-5 11,114 lb, against a 6,000 lb crane.                                                                                                                       |
| **2.4** | Two-position turret, operator unloads | Turret with doffer (R3)         | R2 needs 5,500 to 5,700 h/yr, against 4,000 h.                                                                                                                                                                                    |
| **2.5** | Pneumatic disc brakes                 | Regenerative AC drive           | Holding torque spans 146 to 1, against about 20 to 1 for brakes (A). On films the web cannot start the roll at its own tension (section 6).                                                                                       |
| **2.6** | Plain air shafts, all rolls locked    | Slip-core (differential) shafts | Caliper profile leaves edge rolls 2 to 3% short on a locked shaft (section 8).                                                                                                                                                    |
| **2.9** | Within 62 x 28 ft                     | Within 43 ft of length          | Division 2 area and egress aisle (section 9).                                                                                                                                                                                     |

We accept RFQ items 2.3, 2.7, 2.8, 2.10 and 2.11 as written. PSK-60 is left out: it moves to Ohio on 1 January 2027 (G).

#### 3. Web and roll data

**Table 2. Web and finished rolls (G from the SKU master; density, OD and set weight W \[Products\])**

| **Product**    | **Caliper, mil** | **Basis wt, lb/1,000 sq ft** | **Density, lb/cu ft** | **Slit width, in.** | **Rolls across** | **Roll length, ft** | **Core ID / OD, in.** | **Finished OD, in.** | **Set weight, lb** |
|----------------|------------------|------------------------------|-----------------------|---------------------|------------------|---------------------|-----------------------|----------------------|--------------------|
| **FSK-30-60**  | 8.00             | 24                           | 36.0                  | 60                  | 1                | 4,500               | 3 / 3.5               | 23.7                 | 540                |
| **FSK-30-30**  | 8.00             | 24                           | 36.0                  | 30                  | 2                | 3,000               | 3 / 3.5               | 19.5                 | 360                |
| **FSK-30-12**  | 8.00             | 24                           | 36.0                  | 12                  | 5                | 4,500               | 3 / 3.5               | 23.7                 | 540                |
| **FSK-45-60**  | 9.50             | 31                           | 39.2                  | 60                  | 1                | 3,600               | 3 / 3.5               | 23.1                 | 558                |
| **ASJ-60**     | 11.50            | 45                           | 47.0                  | 60                  | 1                | 3,000               | 3 / 3.5               | 23.2                 | 675                |
| **FSK-T3**     | 13.00            | 52                           | 48.0                  | 3                   | 20               | 150                 | 3 / 3.5               | 6.5                  | 39                 |
| **FSK-T4**     | 13.00            | 52                           | 48.0                  | 4                   | 15               | 150                 | 3 / 3.5               | 6.5                  | 39                 |
| **ASJ-T3**     | 16.00            | 62                           | 46.5                  | 3                   | 20               | 150                 | 3 / 3.5               | 7.0                  | 46                 |
| **MPET-48-12** | 0.48             | 3.47                         | 86.8                  | 12                  | 5                | 12,000              | 3 / 3.5               | 10.0                 | 208                |
| **MPET-92-20** | 0.92             | 6.65                         | 86.7                  | 20                  | 3                | 10,000              | 3 / 3.5               | 12.4                 | 332                |
| **PEP-30-15**  | 3.00             | 17                           | 68.0                  | 15                  | 4                | 5,000               | 3 / 3.5               | 15.5                 | 425                |
| **HB-5-30**    | 5.15             | 44.5                         | 103.6                 | 30                  | 2                | 3,000               | 6 / 6.75              | 16.8                 | 668                |

**Table 3. Parents: 62 in. wide, 6 in. ID core, 6.75 in. OD (G). Weights, lengths and limits W \[Products\]**

| **Product**    | **OD today, in. (G)** | **Web weight at 60 in., lb** | **Hook load at 60 in., lb** | **Design OD, in.** | **Web weight, lb** | **Hook load, lb** | **Web length, ft** | **Inertia, slug-sq ft** |
|----------------|-----------------------|------------------------------|-----------------------------|--------------------|--------------------|-------------------|--------------------|-------------------------|
| **FSK-30-60**  | 50                    | 3,606                        | 4,341                       | **60**             | 3,606              | 4,341             | 29,080             | 355                     |
| **FSK-30-30**  | 50                    | 3,606                        | 4,341                       | **60**             | 3,606              | 4,341             | 29,080             | 355                     |
| **FSK-30-12**  | 50                    | 3,606                        | 4,341                       | **60**             | 3,606              | 4,341             | 29,080             | 355                     |
| **FSK-45-60**  | 50                    | 3,922                        | 4,657                       | **60**             | 3,922              | 4,657             | 24,488             | 386                     |
| **ASJ-60**     | 48                    | 4,703                        | 5,438                       | **60**             | 4,703              | 5,438             | 20,229             | 463                     |
| **FSK-T3**     | 48                    | 4,808                        | 5,543                       | **60**             | 4,808              | 5,543             | 17,895             | 473                     |
| **FSK-T4**     | 48                    | 4,808                        | 5,543                       | **60**             | 4,808              | 5,543             | 17,895             | 473                     |
| **ASJ-T3**     | 48                    | 4,658                        | 5,393                       | **60**             | 4,658              | 5,393             | 14,540             | 458                     |
| **MPET-48-12** | 36                    | 8,689                        | 9,424 \*                    | **45**             | 4,839              | 5,574             | 269,904            | 271                     |
| **MPET-92-20** | 36                    | 8,688                        | 9,423 \*                    | **45**             | 4,838              | 5,573             | 140,819            | 270                     |
| **PEP-30-15**  | 42                    | 6,811                        | 7,546 \*                    | **51**             | 4,897              | 5,632             | 55,751             | 350                     |
| **HB-5-30**    | new                   | 10,379                       | 11,114 \*                   | **41**             | 4,776              | 5,511             | 20,765             | 223                     |

\* Over the 6,000 lb crane. Hook load = web + core 60 lb + shaft 290 lb + spreader beam 385 lb (all G). The design OD keeps the hook at or under 95% of the crane rating (A, for weight variation). **Our unwind shaft must not weigh more than 290 lb**; every extra pound comes off the parent.

**HB-5 has never been made.** We built its figures up from Aisha Graham's construction \[HB-5\]: 5.15 mil, 44.5 lb per 1,000 sq ft, 104 lb/cu ft. Caliper and weight are W on assumed foil, LDPE and adhesive densities. Design for ±10% until a roll is weighed. At 41 in. the density could rise 10% before the crane is at its rating. The 6.75 in. finished core OD is A, taken from the parent core.

#### 4. Duty, sections and speed

**Volumes (W, \[Volumes\]).** 1,132 shipped order lines, 1 July 2025 to 30 June 2026, rounded up to full sets. 23 cancelled lines are left out. Growth to 2029 is from Glenda Perry (G): facings +12%, ASJ facing 0, tapes +40%, films and PET/PE +25%, HB-5 1,500 sets. The number of order lines stays as it is.

**Table 4. The 2029 duty on the basis machine (W, \[Duty\])**

| **Product**    | **Sets/yr** | **Order lines** | **Speed reached, ft/min** | **Winding, min** | **Doffing, min** | **Cycle, min** | **Sets per hour** | **Parents/yr** | **Hours/yr** |
|----------------|-------------|-----------------|---------------------------|------------------|------------------|----------------|-------------------|----------------|--------------|
| **FSK-30-60**  | 2,822       | 188             | 1,200                     | 4.15             | 0.92             | 4.85           | 12.4              | 437            | 366          |
| **FSK-30-30**  | 1,523       | 91              | 1,200                     | 2.90             | 0.94             | 3.60           | 16.7              | 157            | 145          |
| **FSK-30-12**  | 1,658       | 122             | 1,200                     | 4.15             | 1.00             | 4.85           | 12.4              | 257            | 217          |
| **FSK-45-60**  | 963         | 69              | 1,200                     | 3.40             | 0.92             | 4.10           | 14.6              | 142            | 112          |
| **ASJ-60**     | 1,270       | 83              | 1,200                     | 2.90             | 0.92             | 3.60           | 16.7              | 188            | 135          |
| **FSK-T3**     | 23,310      | 212             | 671                       | 0.45             | 1.30             | 2.00           | 30.0              | 195            | 873          |
| **FSK-T4**     | 8,190       | 108             | 671                       | 0.45             | 1.20             | 1.90           | 31.6              | 69             | 298          |
| **ASJ-T3**     | 4,060       | 71              | 671                       | 0.45             | 1.30             | 2.00           | 30.0              | 42             | 160          |
| **MPET-48-12** | 850         | 44              | 1,000                     | 12.33            | 1.00             | 13.03          | 4.6               | 38             | 204          |
| **MPET-92-20** | 725         | 39              | 1,000                     | 10.33            | 0.96             | 11.03          | 5.4               | 51             | 154          |
| **PEP-30-15**  | 1,100       | 58              | 1,000                     | 5.33             | 0.98             | 6.03           | 9.9               | 99             | 145          |
| **HB-5-30**    | 1,500       | 48              | 1,000                     | 3.33             | 0.94             | 4.03           | 14.9              | 217            | 161          |
| **Total**      | 47,971      | 1,133           |                           |                  |                  |                |                   | 1,891          | 2,972        |

Cycle = the longer of winding and doffing, plus 0.7 min index (T). Hours include parent changes at 14 min and order changes at 10 min (T). The model predicts all six AR-17 commissioning records within 3% \[CycleCheck\]; the average shortfall, 1.9%, is added to the winding hours.

**Hours.** 2 x 8 h x 5 x 50 = 4,000 h (G). Machine hours 2,972. Losses that a new slitter does not remove are carried at today's rate, 74.4 min per shift or 620 h/yr (W from the customer's log, \[Losses\]): meal relief, waiting, QA holds, clean-up, upkeep, web breaks, meetings. Free: 408 h, 10.2% of all scheduled hours. Measured against the hours left after those losses it is 12.1%. We use the stricter reading.

**Table 5. Why U1 + C + R3 (W, \[Options\])**

| **Sections**             | **Length, ft** | **Fits 43 ft?** | **Speed: facings / films** | **Hours needed** | **Free** | **Verdict**                  |
|--------------------------|----------------|-----------------|----------------------------|------------------|----------|------------------------------|
| **U1 + C + R3**          | 41.5           | yes             | 1,200 / 1,000              | 3,592            | 10.2%    | **Basis**                    |
| **U1 + C + R2 (as RFQ)** | 36.5           | yes             | 1,500 / 1,500              | 5,517            | −37.9%   | Not enough hours             |
| **U2 + C + R2**          | 42.0           | yes             | 1,500 / 1,500              | 5,247            | −31.2%   | Not enough hours             |
| **U1 + C + R1**          | 32.0           | yes             | 1,200 / 1,000              | 5,935            | −48.4%   | Not enough hours             |
| **U2 + C + R1**          | 37.5           | yes             | 1,200 / 1,000              | 5,666            | −41.6%   | Not enough hours             |
| **U2 + C + R3**          | 47.0           | **no**          | 1,200 / 1,000              | 3,322            | 17.0%    | Best on hours; 4 ft too long |

We looked at putting the first 4 ft of U2 inside Division 2. We advise against it: the AR-17 sections are not built for a classified area, the unwind is where film builds up static, and moving the boundary took five months and the insurer's consent last time (G, EHS-114).

**The margin is thin.** Table 6 shows what moves it. Treat 1,200 ft/min, the 1.3 min doffing time and the parent diameters as minimum requirements.

**Table 6. Free hours if one thing changes (W, \[Options\]; basis 10.2%)**

| **Helps**                               | **Free** | **Hurts**                                                                       | **Free** |
|-----------------------------------------|----------|---------------------------------------------------------------------------------|----------|
| Meal break covered by a relief operator | 16.5%    | Parents stay at today's diameters                                               | 5.4%     |
| Facings at 1,500 ft/min                 | 12.1%    | Waiting, QA and web breaks double per shift (one machine doing the work of two) | 6.1%     |
| Films at 1,200 ft/min                   | 12.0%    | Doffer 20% slower than AR-17                                                    | 6.3%     |
| Upkeep half of today's                  | 12.0%    | Volume 5% above the 2029 plan                                                   | 6.7%     |
|                                         |          | Films held to 800 ft/min                                                        | 7.4%     |
|                                         |          | Facings at 1,000 ft/min                                                         | 8.2%     |
|                                         |          | 17% more parent changes than calculated (log against order file)                | 8.3%     |

#### 5. Web tension

**The customer's tension figures are twice the web tension.** The run cards and the panel meters read the pull of the dancer cylinder. The web goes out to the dancer roll, half way round and straight back, so two strands share that pull (G, site notes). Web tension = meter / 2. The result agrees with practice: both metallized films come out at 0.6 lb/in. per mil. At the meter value they would be at 1.2.

**Table 7. Web tension by product, full width (W from 118 run cards, \[Tension\]; HB-5 A)**

| **Product**    | **Meter average, lb (G)** | **Web tension, lb** | **Lb per in. of web** | **Lb per in. per mil** | **Per slit roll, lb** |
|----------------|---------------------------|---------------------|-----------------------|------------------------|-----------------------|
| **FSK-30-60**  | 242                       | **121**             | 1.95                  | 0.24                   | 116.9                 |
| **FSK-30-30**  | 242                       | **121**             | 1.95                  | 0.24                   | 58.4                  |
| **FSK-30-12**  | 241                       | **120**             | 1.94                  | 0.24                   | 23.3                  |
| **FSK-45-60**  | 300                       | **150**             | 2.42                  | 0.25                   | 145.2                 |
| **ASJ-60**     | 360                       | **180**             | 2.90                  | 0.25                   | 174.2                 |
| **FSK-T3**     | 263                       | **131**             | 2.12                  | 0.16                   | 6.4                   |
| **FSK-T4**     | 265                       | **133**             | 2.14                  | 0.16                   | 8.6                   |
| **ASJ-T3**     | 311                       | **155**             | 2.51                  | 0.16                   | 7.5                   |
| **MPET-48-12** | 36                        | **18**              | 0.29                  | 0.61                   | 3.5                   |
| **MPET-92-20** | 70                        | **35**              | 0.57                  | 0.62                   | 11.3                  |
| **PEP-30-15**  | 108                       | **54**              | 0.87                  | 0.29                   | 13.1                  |
| **HB-5-30**    | none                      | **150** (92 to 200) | 2.42                  | 0.47                   | 72.6                  |

**Range to hold.** Unwind 14 to 230 lb: lowest product less 25%, highest product plus 25% (A, room to tune). Rewind 10 to 230 lb: the low end allows 40% taper on 48 ga film (A). HB-5 is taken at 150 lb within 92 to 200 lb, added up from usual ranges for PET, foil and LDPE (A). Accuracy ±5% at steady speed and ±10% on ramps (A; the customer gave none).

Unwind and rewind are set equal today. The draw roll in section C must separate the two, so that each can be set for its own purpose.

#### 6. Unwind (U1)

**Table 8. Unwind figures at the design parent (W, \[Unwind\])**

| **Product** | **Torque, full roll, lb-ft** | **Torque at core, lb-ft** | **Rpm, full / core** | **Web force to start roll, lb** | **Share of web tension** | **Normal stop, lb-ft** | **Emergency stop, lb-ft** | **Tension power, hp** |
|-------------|------------------------------|---------------------------|----------------------|---------------------------------|--------------------------|------------------------|---------------------------|-----------------------|
| **FSK-30**  | 302                          | 34.0                      | 76 / 679             | 47                              | 39%                      | 420                    | 870                       | 4.4                   |
| **ASJ-60**  | 450                          | 50.6                      | 76 / 679             | 62                              | 34%                      | 604                    | 1,190                     | 6.5                   |
| **FSK-T3**  | 328                          | 37.0                      | 76 / 679             | 63                              | 48%                      | 486                    | 1,085                     | 4.8                   |
| **MPET-48** | 34                           | 5.1                       | 85 / 566             | 64                              | 353%                     | 154                    | 611                       | 0.6                   |
| **MPET-92** | 66                           | 9.9                       | 85 / 566             | 64                              | 182%                     | 186                    | 643                       | 1.1                   |
| **PEP-30**  | 115                          | 15.2                      | 75 / 566             | 65                              | 120%                     | 252                    | 773                       | 1.6                   |
| **HB-5**    | 256                          | 42.2                      | 93 / 566             | 64                              | 42%                      | 365                    | 778                       | 4.5                   |

- **Control.** Regenerative AC drive on the unwind shaft, torque from calculated diameter, trimmed by a load-cell roll. It must drive the roll as well as hold it back. On the two films and PEP-30 the force needed to start the roll exceeds the web tension, up to 3.5 times on 48 ga. A brake would pull that through the web. It explains the snaps and wrinkles at speed change on the present machines.

- **Holding torque range.** 575 lb-ft (230 lb on a 60 in. roll) to 3.9 lb-ft (14 lb at the core): 146 to 1. Bearing and seal drag must stay well under 3.9 lb-ft.

- **Emergency stop.** 1,190 lb-ft at the shaft, ASJ-60 at 60 in., 1,200 ft/min to rest in 5 s, web tension included. Add a spring-applied brake of the same torque for loss of power. It is for stopping only, not for tension.

- **Power.** Tension power is 6.5 hp at most. Torque and speed range set the motor. Preliminary: 50 hp, 1,750/3,500 rpm, ratio about 5.15 (A). Normal stop then uses 78% of rated torque, emergency stop 154% for 5 s.

- **Lifting.** Hook at 15 ft (G). With 3 ft from hook to shaft center (A), the shaft center can be no higher than 12 ft in the lift. The loading cradle must suit, and the roll comes in from the west.

#### 7. Slitting section (C)

| **Product**                | **Method**                           | **Reason**                                                                                     |
|----------------------------|--------------------------------------|------------------------------------------------------------------------------------------------|
| **FSK, ASJ facings**       | Driven shear                         | Kraft with scrim; razors dull quickly and scrim snags (12 snags in the Q2 log)                 |
| **FSK-T3, FSK-T4, ASJ-T3** | Driven shear, release-coated blades  | Adhesive and liner. 3 in. slits: 20 across, 21 cuts, so blade holders must be under 3 in. wide |
| **MPET-48, MPET-92**       | Razor, in grooved roll               | Thin film: clean edge, no shear lift                                                           |
| **PEP-30**                 | Driven shear; razor as second choice | 3 mil laminate. To be confirmed at trial (A)                                                   |
| **HB-5**                   | Driven shear                         | 2 mil foil: burr and slivers decide. To be confirmed at trial (A)                              |

Build C with both methods. Knives position automatically from the order (G); order change 10 min including thread-up (T). Slit width tolerance is not given: assume ±1/32 in. (A).

Trim is 1 in. each side, removed by blower. Tape trim is tacky and HB-5 trim conducts, so ground the ducts and allow for build-up. Fit a splice detector that records footage and alerts the operator: four complaints are unflagged splices. Idlers on the tape path need a release surface; the log shows adhesive on idlers.

#### 8. Rewind (R3)

**Why slip-core shafts.** Scans of 24 parents show the web thinner at both edges \[Gauge\]. On a locked shaft every roll turns at the same rate, the thick center rolls set the web speed, and the outer wrap of the edge roll falls short by 2.8% on FSK-30-12, 2.0% on FSK-T3 and 1.7% on 48 ga film. Paper and PET stretch a few tenths of one per cent at running tension, so they cannot make it up. The complaints agree \[Complaints\]: 23 of 23 loose or soft rolls include an outside roll, none is on a one-across product, and all 3 crushed cores are on the center roll.

- **Shafts.** Slip-core in both turret positions, 3 in. for all products but HB-5, and one pair of 6 in. for HB-5. Every slit roll needs its own slip element; the narrowest core is 3 in. One-across products run with the slip locked out or set above winding torque.

- **Overspeed.** Shaft 4 to 8% faster than the rolls (A): it must exceed the 2.8% difference worked out above.

- **Lay-on roll.** Specify it. Films, PEP-30 and HB-5 carry air into the roll at 1,000 ft/min and are the products that telescope in transit. It must lift off for tape.

- **Torque per shaft.** 1.5 lb-ft (10 lb, 3.5 in. core) to 230 lb-ft (230 lb, 24 in. roll). Largest running product, ASJ-60: 174 lb-ft full roll, 183 with the ramp. Set inertia up to 10.0 slug-sq ft.

- **Emergency stop.** At normal tension the web alone stops the set, so the drive needs no added torque. It must still brake in step with the web.

- **Motor.** Preliminary 30 hp per position, 1,750/3,500 rpm, ratio about 2.67 (A).

- **Speed.** 1,310 rpm at a 3.5 in. core. Check critical speed and deflection of the 3 in. slip-core shaft with a 675 lb set. AR-17 records no R3 job above 1,000 ft/min and does not say that the core loader has worked with slip-core shafts. Please confirm both.

- **Doffer.** 0.9 min + 0.02 min per roll (T), 1,000 lb per set (T). On 3 in. tape it hands over 600 rolls an hour and takes as many cores. Core magazine and outfeed must match that rate.

**Table 9. Rewind figures, one shaft winding the full width, no taper (W, \[Rewind\])**

| **Product**   | **Torque at core, lb-ft** | **Torque, full roll, lb-ft** | **With normal ramp, lb-ft** | **Rpm, core / full** | **Set inertia, slug-sq ft** | **Tension power, hp** |
|---------------|---------------------------|------------------------------|-----------------------------|----------------------|-----------------------------|-----------------------|
| **FSK-30-12** | 17.5                      | 119                          | 126                         | 1,310 / 193          | 8.4                         | 4.4                   |
| **ASJ-60**    | 26.2                      | 174                          | 183                         | 1,310 / 197          | 10.0                        | 6.5                   |
| **FSK-T3**    | 19.2                      | 36                           | 36                          | 732 / 395            | 0.1                         | 2.7                   |
| **MPET-48**   | 2.6                       | 8                            | 9                           | 1,091 / 381          | 0.6                         | 0.6                   |
| **MPET-92**   | 5.1                       | 18                           | 21                          | 1,091 / 309          | 1.5                         | 1.1                   |
| **PEP-30**    | 7.9                       | 35                           | 39                          | 1,091 / 246          | 2.9                         | 1.6                   |
| **HB-5**      | 42.2                      | 105                          | 112                         | 566 / 228            | 5.9                         | 4.5                   |

#### 9. Arrangement in Bay 4

The arrangement plan is to scale. Positions are in feet east of column 5 and north of the south wall (line D).

| **Item**                | **Position**                                         | **Mark** | **Note**                                                                                                                         |
|-------------------------|------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------|
| **Division 2 boundary** | 0 to 11.0 ft                                         | W        | 20 ft from pan edge (G, EHS-114), less 9 ft from pan to column 5 (G, A-104). Floor to 10 ft. A-104 is older and does not show it |
| **Machine**             | 12.0 to 53.5 ft; 6.5 to 18.5 ft north, R3 to 23.0 ft | W        | U1 12.0 to 21.0; C to 34.5; R3 to 53.5. Clear 1.0 ft west, 0.5 ft east                                                           |
| **Egress aisle**        | 54.0 to 62.0 ft                                      | G        | Full width. Condition of the occupancy permit; nothing may stand in it                                                           |
| **Crane hook travel**   | 3 to 59 ft; 4 to 24 ft north                         | G        | Hook to 15 ft. Lights and mains at 17 ft. Machine up to 10.5 ft (T)                                                              |
| **Operator side**       | North                                                | W        | Faces the 12 x 12 ft door, 44 to 56 ft. 5.0 ft between R3 and the wall, 9.5 ft beside C for skids                                |
| **Control cabinet**     | 38 to 50 ft; 1 to 3 ft north                         | W        | 12 x 2 x 7 ft (T). 3.5 ft working space in front, as for DP-4 (A, NEC 110.26, 277 V to ground)                                   |
| **Blower, hydraulics**  | 22 to 27 ft; 0.5 to 4.5 ft north                     | W        | 4 x 5 ft (T)                                                                                                                     |
| **Parents waiting**     | 3 to 9 ft                                            | G        | On carts, inside Division 2; nothing electrical there                                                                            |

**Rig-in.** By the north door, level from the yard. C (13.5 x 12 ft) and R3 (19 x 16.5 ft) do not pass a 12 ft door whole. Design splits of 11 ft or less in width and height (A). The bay crane is not for machine sections; the rigger brings his own lift.

**Floor.** Slab on grade, thought to be 6 in., steel unknown, hairline cracks near Slitter 1 (G). Assume 6 in. unreinforced and spread the loads (A). We need your foot and anchor loads to ask for a slab check.

#### 10. Area and safety

- **No part of the machine, its drives, cabinet or auxiliaries west of the 11 ft line.** Then the machine can be built for an ordinary area. The area from 5 to 20 ft around the pan is Class I, Division 2, Group D, ethyl acetate (G). Do not plan on moving the line.

- **Static.** There are no static bars today and it can be felt on film (G). Fit bars at the unwind exit, after slitting and at both winding positions, with their power supplies on the rewind side. Bond and ground all rolls. HB-5 has foil between two plastic layers and can hold a charge; ground it through a conductive roll after the slit. Guide: NFPA 77.

- **Work inside the line.** Grinding, welding and battery tools west of 11 ft need the customer's permit (G). Plan anchors and assembly for this.

- **Guarding.** Interlocked guards or light curtains at the turret swing, doffer, core loader, lay-on rolls and knives, and at the unwind lift zone. The operator works alone, so stops must be within reach at the unwind, the slitting section and both ends of the rewind.

- **Codes (A; the customer names none).** NEC incl. Articles 500, 501 and 110.26; NFPA 79; NFPA 77; ANSI B11.0 and B11.19; OSHA 1910.147, .179 and .212. Noise at the operator 85 dBA or less.

#### 11. Utilities and proving

**Power.** 480Y/277 V, spare 225 A breaker in DP-4 (G). Preliminary demand 143 A against 180 A usable at 80% \[Power\]. Connected motors add up to 250 A, so please check the final list. **Air.** 90 psi at the drop (G). Dew point unknown: include our own filter and dryer (A).

**Table 10. What we have to prove (rates W, \[Acceptance\]; other limits A)**

| **Test**                                  | **Worcester**                       | **Fitchburg**                        | **Pass**                                                                                   |
|-------------------------------------------|-------------------------------------|--------------------------------------|--------------------------------------------------------------------------------------------|
| **FSK-T3, 20 across, 1 h, one operator**  | yes                                 | yes                                  | 29.0 sets/h                                                                                |
| **FSK-30-12, 5 across, 1 h**              | yes                                 | yes                                  | 11.9 sets/h; no loose edge roll, no crushed core; roll hardness within ±10% across the set |
| **ASJ-60, 1 h**                           | yes                                 | yes                                  | 16.1 sets/h at 180 lb web tension                                                          |
| **MPET-48-12, 1 h, from a 45 in. parent** | yes                                 | yes                                  | 4.4 sets/h at 18 lb; no break or wrinkle in 10 starts and stops                            |
| **HB-5**                                  | if material exists                  | yes                                  | 14.4 sets/h; edge burr limit to be agreed                                                  |
| **Tension**                               | 14, 18, 180, 230 lb against weights | 18 and 180 lb                        | ±5% steady, ±10% on ramps                                                                  |
| **Emergency stop**                        | 1,200 ft/min, full 60 in. parent    | repeat                               | 5 s or less; also on loss of power                                                         |

… (the rest is in the original file)

## 2\_Calculation\_Workbook\_RFQ\_26-041.xlsx

[Open the file](output/2_Calculation_Workbook_RFQ_26-041.xlsx) · Excel workbook, 222 KB

**Sheet: Summary**

| RFQ 26-041 Nashua River Facings - one slitter rewinder: design basis at a glance |   |   |   |
|---|---|---|---|
| All figures on this sheet are read from the calculation sheets. Change blue figures on Inputs, Products, Volumes, Options or Power and everything follows. |   |   |   |
| Result | Value | Unit | Where from |
| Machine | U1 + C + R3 |   | Options: the only section combination that fits the clear length and meets the 10% target |
| Machine length / clear length | 41.5 / 43.0 | ft | Layout |
| Design speed | 1200 | ft/min | Inputs, Options |
| Planned speed, films, PET/PE, HB-5 | 1000 | ft/min | Inputs |
| Sets in 2029 | 47971.4 | sets/yr | Volumes |
| of which tape | 0.7413 |   | Volumes |
| Hours needed, losses included | 3591.69 | h/yr | Duty |
| Hours scheduled | 4000 | h/yr | Inputs |
| Hours free in 2029 | 0.1021 | of scheduled | Duty. Target 10% |
| Same with hand-unloaded turret at 1,500 ft/min (as RFQ) | -0.3792 | of scheduled | Options case 3 |
| Slitters cutting web today | 0.2508 | of time | Losses, from the customer log |
| Slitters unloading today | 0.3472 | of time | Losses |
| Heaviest parent, web only | 4896.8 | lb | Products |
| Greatest hook load / crane rating | 5,632 / 6,000 | lb | Products |
| Web tension, lowest and highest product | 18 to 180 | lb | Tension. Half the panel meter |
| Tension range to hold, unwind | 14 to 230 | lb | Tension |
| Tension range to hold, rewind | 10 to 230 | lb | Tension |
| Unwind holding torque range | 3.9 to 575 | lb-ft | Unwind |
| Unwind emergency stop torque, worst product | 1190.23 | lb-ft | Unwind |
| Parent inertia, largest | 472.918 | slug-sq ft | Unwind |
| Rewind winding torque range, per shaft | 1.5 to 230 | lb-ft | Rewind |
| Highest shaft speed: unwind / rewind | 679 / 1,310 | rpm | Unwind, Rewind |
| Edge roll shortfall on a locked shaft, FSK-30-12 | 0.028 |   | Gauge |
| Electrical demand / usable on the spare breaker | 143 / 180 | A | Power |
| Marks and colors |   |   |   |
| G  Given by the customer, or read at site (blue fill) |   |   |   |
| T  Tatnuck reference AR-17 rev F (violet fill) |   |   |   |
| A  Assumed by Sales Engineering (yellow fill) |   |   |   |
| W  Worked out here (no fill); green fill = result used in the specification |   |   |   |
| Checks |   |   |   |
| Options case 1 equals Duty | ok |   |   |
| Order lines counted = lines in file | ok |   |   |
| Every log entry has a reason on Losses | ok |   |   |
| No set over the doffer limit | ok |   |   |
| No finished roll over 24 in. | ok |   |   |
| No hook load over the crane rating | ok |   |   |
| Machine clear of Division 2 and of the aisle | ok |   |   |
| Free hours meet target | ok |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = typed input. Fill shows the mark: blue G = given by customer or read at site; violet T = Tatnuck reference AR-17 rev F; yellow A = assumed by Sales Engineering. No fill = worked out (W). |   |   |   |   |
| Hours |   |   |   |   |
| Item | Value | Unit | Mark | Source / reason |
| Shifts per day | 2 |   | G | RFQ 3 |
| Hours per shift | 8 | h | G | RFQ 3 (lunch is inside the 8 h, site notes) |
| Days per week | 5 |   | G | RFQ 3 |
| Weeks per year | 50 |   | G | RFQ 3 |
| Scheduled hours per year | 4000 | h/yr | W | Product of the four above |
| Hours to be left free in 2029 | 0.1 | share | G | RFQ 3. Taken against all scheduled hours, the stricter reading |
| Web, cores and lifting |   |   |   |   |
| Item | Value | Unit | Mark | Source / reason |
| Parent web width | 62 | in | G | RFQ 2.2, SKU master |
| Finished width after trim | 60 | in | G | SKU master: 1 in. trim each side |
| Parent core OD | 6.75 | in | G | SKU master: 6 in. ID cores, 6.75 in. OD |
| Parent diameter asked for | 60 | in | G | RFQ 2.2 |
| Crane rated capacity | 6000 | lb | G | RFQ 2.10; 3 ton marked on bridge, hoist and runway (site notes) |
| Spreader beam | 385 | lb | G | Tag, site notes |
| Unwind shaft, left in the roll during the lift | 290 | lb | G | Scale weight, site notes. Our shaft must not be heavier (design limit) |
| Parent core | 60 | lb | G | Site notes |
| Share of crane rating used for parent design | 0.95 | share | A | 5% kept for roll weight variation (caliper, basis weight, HB-5 estimate) |
| Floor cart rating | 10000 | lb | G | Site notes |
| Pi / 4 | 0.7854 |   | W | Used in roll area formulas |
| Machine speed and motion |   |   |   |   |
| Item | Value | Unit | Mark | Source / reason |
| Design speed | 1200 | ft/min | W | Chosen from sheet Options: lowest speed that meets the 10% target and that we have already run on paper (AR-17 J-2240) |
| Planned running speed: films, PET/PE and foil | 1000 | ft/min | A | Fastest film job on record (AR-17 J-2274, 1,000 ft/min). HB-5 to be confirmed in trials |
| Normal acceleration and deceleration | 50 | ft/min per s | T | AR-17 section 3 |
| Emergency stop time from design speed | 5 | s | T | AR-17 section 3, maximum |
| Index, cut and transfer, per set (R2, R3) | 0.7 | min | T | AR-17 section 1 |
| Operator unload: fixed part | 2 | min | T | AR-17 section 2 |
| Operator unload: per roll across | 0.15 | min | T | AR-17 section 2 |
| Doffer unload: fixed part | 0.9 | min | T | AR-17 section 2 |
| Doffer unload: per roll across | 0.02 | min | T | AR-17 section 2 |
| Doffer limit per set | 1000 | lb | T | AR-17 section 1, R3 |
| Parent change, U1 | 14 | min | T | AR-17 section 1, splice included |
| Parent change, U2 | 6 | min | T | AR-17 section 1, splice included |
| Order change | 10 | min | T | AR-17 section 1, thread-up included |
| Tension |   |   |   |   |
| Item | Value | Unit | Mark | Source / reason |
| Strands pulling on the present dancer | 2 |   | G | Site notes: web goes out to the roll, half way round and straight back. The cylinder (which the meter reads) balances two strands |
| Low end allowance on lowest product tension | 0.75 | x | A | Room to tune 48 ga film downward |
| High end allowance on highest product tension | 1.25 | x | A | Room to tune ASJ upward, HB-5 uncertainty |
| Greatest rewind taper, start to full roll | 0.4 | share | A | Usual range for facings and films |
| Bay |   |   |   |   |
| Item | Value | Unit | Mark | Source / reason |
| Bay length, column 5 to column 8 | 62 | ft | G | A-104 rev C, confirmed by laser |
| Bay width | 28 | ft | G | A-104 rev C |
| East edge of adhesive pan to column 5 | 9 | ft | G | A-104 rev C |
| Division 2 reach from edge of pan | 20 | ft | G | EHS-114, floor to 10 ft, not interrupted by column lines |
| Egress aisle at east end | 8 | ft | G | A-104; condition of the occupancy permit (site notes) |
| Machine west face, distance from column 5 | 12 | ft | W | 1.0 ft clear of the Division 2 line |
| Section U1 length | 9 | ft | T | AR-17 section 1, guards and platforms included |
| Section U2 length | 14.5 | ft | T | AR-17 section 1, guards and platforms included |
| Section C length | 13.5 | ft | T | AR-17 section 1, guards and platforms included |
| Section R1 length | 9.5 | ft | T | AR-17 section 1, guards and platforms included |
| Section R2 length | 14 | ft | T | AR-17 section 1, guards and platforms included |
| Section R3 length | 19 | ft | T | AR-17 section 1, guards and platforms included |

**Sheet: Products**

| Web and roll data, parent and finished |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per product. Blue-filled figures are from the customer SKU master. Parent weights are web only unless stated. PSK-60 is shown for record; it is outside the duty. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Description | Class\* | Caliper (mil) | Basis wt (lb/ 1,000 sq ft) | Slit width (in) | Rolls across | Roll length (ft) | Finished core OD (in) | Parent OD today (in) | Density (lb/cu ft) | Finished roll OD (in) | Set weight, web (lb) | Parent web wt at 60 in (lb) | Hook load at 60 in (lb) | Crane at 60 in? |
| FSK-30-60 | FSK facing, 30 lb kraft | F | 8 | 24 | 60 | 1 | 4500 | 3.5 | 50 | 36 | 23.7126 | 540 | 3605.88 | 4340.88 | ok |
| FSK-30-30 | FSK facing, 30 lb kraft | F | 8 | 24 | 30 | 2 | 3000 | 3.5 | 50 | 36 | 19.4665 | 360 | 3605.88 | 4340.88 | ok |
| FSK-30-12 | FSK facing, 30 lb kraft | F | 8 | 24 | 12 | 5 | 4500 | 3.5 | 50 | 36 | 23.7126 | 540 | 3605.88 | 4340.88 | ok |
| FSK-45-60 | FSK facing, 45 lb kraft, HD scrim | F | 9.5 | 31 | 60 | 1 | 3600 | 3.5 | 50 | 39.1579 | 23.1255 | 558 | 3922.18 | 4657.18 | ok |
| ASJ-60 | All-service jacket | F | 11.5 | 45 | 60 | 1 | 3000 | 3.5 | 48 | 46.9565 | 23.2244 | 675 | 4703.32 | 5438.32 | ok |
| FSK-T3 | FSK tape, PSA + liner | T | 13 | 52 | 3 | 20 | 150 | 3.5 | 48 | 48 | 6.4841 | 39 | 4807.84 | 5542.84 | ok |
| FSK-T4 | FSK tape, PSA + liner | T | 13 | 52 | 4 | 15 | 150 | 3.5 | 48 | 48 | 6.4841 | 39 | 4807.84 | 5542.84 | ok |
| ASJ-T3 | ASJ tape, PSA + liner | T | 16 | 62 | 3 | 20 | 150 | 3.5 | 48 | 46.5 | 6.9942 | 46.5 | 4657.59 | 5392.59 | ok |
| MPET-48-12 | Metallized PET, 48 ga | L | 0.48 | 3.47 | 12 | 5 | 12000 | 3.5 | 36 | 86.75 | 10.0128 | 208.2 | 8689.17 | 9424.17 | OVER |
| MPET-92-20 | Metallized PET, 92 ga | L | 0.92 | 6.65 | 20 | 3 | 10000 | 3.5 | 36 | 86.7391 | 12.3619 | 332.5 | 8688.08 | 9423.08 | OVER |
| PEP-30-15 | PET/PE laminate, 3 mil | L | 3 | 17 | 15 | 4 | 5000 | 3.5 | 42 | 68 | 15.5381 | 425 | 6811.11 | 7546.11 | OVER |
| HB-5-30 | Foil barrier, PET/foil/LDPE | L | 5.1547 | 44.5117 | 30 | 2 | 3000 | 6.75 | new | 103.623 | 16.788 | 667.675 | 10379.2 | 11114.2 | OVER |
| PSK-60 | Metallized PP/scrim/kraft | F | 7 | 20 | 60 | 1 | 5000 | 3.5 | 50 | 34.2857 | 23.3883 | 500 | 3434.17 | 4169.17 | ok |
| \* Class sets the running speed: F = facing, T = tape (both at design speed, where the roll is long enough to reach it), L = film, laminate or foil (at the film speed on Inputs). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Roll area = pi/4 x (OD^2 - core^2). Length = area / caliper. Weight = area x width x density. Density = basis weight / caliper. Wound-in air is ignored, so real rolls weigh slightly less. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Extremes the machine is designed for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heaviest parent, web only (lb) |   |   | 4896.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Greatest hook load (lb) |   |   | 5631.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Crane rating not used (lb) |   |   | 368.204 |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest finished roll OD (in) |   |   | 23.7126 |   |   |   |   |   |   |   |   |   |   |   |   |
| Heaviest set, web only (lb) |   |   | 675 |   |   |   |   |   |   |   |   |   |   |   |   |
| Heaviest parent if all were 60 in (lb) |   |   | 10379.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Products over the crane at 60 in |   |   | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| HB-5 parent + core at 60 in (lb); cart rating is on Inputs |   |   | 10439.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| HB-5: density could rise by this share before the crane is at its rating |   |   | 0.1025 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: HB-5**

| HB-5 roll data, built up from the construction |   |   |   |   |
|---|---|---|---|---|
| Construction given by A. Graham through G. Perry, 12 Aug 2026. No measured weight or caliper exists; densities are handbook values. |   |   |   |   |
| Layer | Caliper (mil) | Density (lb/cu ft) | Weight (lb/1,000 sq ft) | Source |
| 48 ga PET | 0.48 | 86.75 | 3.47 | Weight and caliper as MPET-48 in SKU master (3.47 lb, 0.48 mil) |
| Adhesive 1 | 0.0873 | 68.7 | 0.5 | 1.5 lb per 3,000 sq ft dry (given); density 1.10 g/cc assumed |
| Aluminum foil, 2.0 mil | 2 | 168.5 | 28.0833 | 2.70 g/cc |
| Adhesive 2 | 0.0873 | 68.7 | 0.5 | As adhesive 1 |
| LDPE, 2.5 mil | 2.5 | 57.4 | 11.9583 | 0.92 g/cc |
| HB-5 laminate | 5.1547 | 103.623 | 44.5117 | Used on Products. Design for +/-10% until a roll is weighed |
| Adhesive, each layer (lb per 3,000 sq ft dry) | 1.5 |   |   |   |
| Web tension for HB-5 (no customer figure) |   |   |   |   |
| Layer | Caliper (mil) | Low (lb/in per mil) | High (lb/in per mil) | Basis |
| PET | 0.48 | 0.5 | 1 | Usual converting range for the material; layers added |
| Aluminum foil | 2 | 0.5 | 1 | Usual converting range for the material; layers added |
| LDPE | 2.5 | 0.1 | 0.3 | Usual converting range for the material; layers added |
| Laminate, lb per in. of width |   | 1.49 | 3.23 |   |
| Full width, lb |   | 92.38 | 200.26 | Range to design for |
| Design value, lb |   | 150 |   | Middle of the range, to the nearest 10 lb |

**Sheet: Volumes**

| Volumes: last twelve months and 2029 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sets from the order file, shipped lines only. Growth from G. Perry, 12 Aug 2026: bigger orders, same number of lines. |   |   |   |   |   |   |   |   |   |
| Product | Lines shipped | Lines cancelled (left out) | Rolls shipped | Sets shipped | Change to 2029 | Sets 2029 | Order lines 2029 | Web 2029 (million ft) | Source of 2029 figure |
| FSK-30-60 | 188 | 0 | 2520 | 2520 | 0.12 | 2822.4 | 188 | 12.7008 | G. Perry, item 1 |
| FSK-30-30 | 91 | 1 | 2720 | 1360 | 0.12 | 1523.2 | 91 | 4.5696 | G. Perry, item 1 |
| FSK-30-12 | 122 | 0 | 7400 | 1480 | 0.12 | 1657.6 | 122 | 7.4592 | G. Perry, item 1 |
| FSK-45-60 | 69 | 3 | 860 | 860 | 0.12 | 963.2 | 69 | 3.4675 | G. Perry, item 1 |
| ASJ-60 | 83 | 1 | 1270 | 1270 | 0 | 1270 | 83 | 3.81 | G. Perry, item 1 |
| FSK-T3 | 212 | 3 | 332955 | 16650 | 0.4 | 23310 | 212 | 3.4965 | G. Perry, item 1 |
| FSK-T4 | 108 | 4 | 87735 | 5850 | 0.4 | 8190 | 108 | 1.2285 | G. Perry, item 1 |
| ASJ-T3 | 71 | 4 | 57989 | 2900 | 0.4 | 4060 | 71 | 0.609 | G. Perry, item 1 |
| MPET-48-12 | 44 | 2 | 3400 | 680 | 0.25 | 850 | 44 | 10.2 | G. Perry, item 1 |
| MPET-92-20 | 39 | 2 | 1740 | 580 | 0.25 | 725 | 39 | 7.25 | G. Perry, item 1 |
| PEP-30-15 | 58 | 3 | 3520 | 880 | 0.25 | 1100 | 58 | 5.5 | G. Perry, item 1 |
| HB-5-30 | 0 | 0 | 0 | 0 | new | 1500 | 48 | 4.5 | G. Perry, item 3: 1,500 sets over 48 order lines |
| PSK-60 | 47 | 0 | 880 | 880 | -1 | 0 | 0 | 0 | G. Perry, item 2: moves to Ohio on 1 January, will not run here |
| Total | 1132 | 23 | 502989 | 35910 |   | 47971.4 | 1133 | 64.7911 |   |
| Tape share of 2029 sets |   |   | 0.7413 |   |   |   |   |   |   |
| Tape share of 2029 web length |   |   | 0.0823 |   |   |   |   |   |   |

**Sheet: Losses**

| Where the time goes today, and what carries over to the new machine |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 64 working days x 2 shifts x 2 slitters x 480 min, from the log. Losses that a new slitter does not remove are carried at today's rate per shift. |   |   |   |   |   |   |   |
| Working days in the log | 64 | Scheduled min | 122880 |   |   |   |   |
| Reason | Entries | Minutes | Share of time | Min per machine shift | Carry over? (1 = yes) | Carried, min per shift | Treatment |
| Doff / unload / re-core | 256 | 42668 | 0.3472 | 166.672 | 0 | 0 | Worked out from AR-17 in Duty |
| Parent roll change | 624 | 17381 | 0.1414 | 67.8945 | 0 | 0 | Worked out from AR-17 in Duty |
| Knife / slit width change | 290 | 12966 | 0.1055 | 50.6484 | 0 | 0 | Worked out from AR-17 in Duty |
| Break / lunch relief | 256 | 7680 | 0.0625 | 30 | 1 | 30 | Kept: one operator, machine stands during the break as it does now |
| Maintenance - mechanical | 95 | 2888 | 0.0235 | 11.2812 | 1 | 11.2812 | Kept at today's rate; a new machine should do better |
| Maintenance - electrical | 48 | 1536 | 0.0125 | 6 | 1 | 6 | Kept at today's rate; a new machine should do better |
| Waiting for material | 88 | 2458 | 0.02 | 9.6016 | 1 | 9.6016 | Kept: laminator, cores and pallets are not ours to cure |
| QA hold | 61 | 1720 | 0.014 | 6.7188 | 1 | 6.7188 | Kept; about 30% of it is loose-roll re-runs, which should fall |
| Clean-up / housekeeping | 120 | 1475 | 0.012 | 5.7617 | 1 | 5.7617 | Kept |
| Web break / re-thread | 46 | 860 | 0.007 | 3.3594 | 1 | 3.3594 | Kept |
| Safety / shift meeting | 26 | 430 | 0.0035 | 1.6797 | 1 | 1.6797 | Kept |
| All stops | 1910 | 92062 | 0.7492 | 359.617 |   | 74.4023 | Carried loss, min per shift |
| Machine cutting web |   | 30818 | 0.2508 |   |   |   |   |
| Carried loss per year (h) | 620.019 | Share | 0.155 |   |   |   |   |
| of which break relief (h) | 250 |   |   |   |   |   |   |
| If waiting, QA and web breaks ran at both slitters' combined rate, min per shift | 94.082 |   |   |   |   |   | One machine will do the work of two, so these three could double per shift. Tested on Options, not in the basis |
| Cross-check: does the order file agree with the log for the same quarter? |   |   |   |   |   |   |   |
| Product | Sets in quarter | Speed today (ft/min) | Running min | Accel/decel min\* | Parents used | Unload min at AR-17 rate |   |
| FSK-30-60 | 435 | 593.182 | 3300 | 86.0114 | 97.4835 | 935.25 |   |
| FSK-30-30 | 381 | 593.75 | 1925.05 | 75.4062 | 56.9214 | 876.3 |   |
| FSK-30-12 | 468 | 538.889 | 3908.04 | 84.0667 | 104.879 | 1287 |   |
| FSK-45-60 | 148 | 588.889 | 904.755 | 29.0519 | 31.5085 | 318.2 |   |
| ASJ-60 | 199 | 534.091 | 1117.79 | 35.428 | 46.4468 | 427.85 |   |
| FSK-T3 | 4845 | 387.5 | 1875.48 | 625.812 | 63.9163 | 24225 |   |
| FSK-T4 | 1093 | 383.333 | 427.696 | 139.661 | 14.4191 | 4645.25 |   |
| ASJ-T3 | 912 | 384.091 | 356.166 | 116.764 | 14.8078 | 4560 |   |
| MPET-48-12 | 246 | 336.111 | 8782.81 | 27.5611 | 17.3136 | 676.5 |   |
| MPET-92-20 | 92 | 445.454 | 2065.31 | 13.6606 | 10.342 | 225.4 |   |
| PEP-30-15 | 187 | 488.889 | 1912.5 | 30.4741 | 24.9397 | 486.2 |   |
| PSK-60 | 233 | 593.182 | 1963.98 | 46.0705 | 50.7649 | 500.95 |   |
| Worked out | 9239 |   | 28539.6 | 1309.97 | 533.742 | 39163.9 |   |
| Log |   |   | 30818 |   | 624 | 42668 |   |
| Worked out / log |   |   | 0.9686 |   | 0.8554 | 0.9179 |   |
| \* Old slitters assumed to ramp at 50 ft/min per s. Running time agrees closely, so the order file, the roll lengths and the log describe the same work. The log shows more parent changes and slower |   |   |   |   |   |   |   |
| unloading than worked out; the parent-change gap is tested as a case on Options. |   |   |   |   |   |   |   |

**Sheet: CycleCheck**

| Check of the cycle model against our six commissioning records |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AR-17 section 4: best sustained hour at site acceptance, one operator. Model: cycle = longer of (winding, unloading the idle side) + index; on R1 the two add. |   |   |   |   |   |   |   |   |   |   |   |
| Job | Sections | Product | Rolls across | Roll length (ft) | Speed (ft/min) | Recorded sets/h | Winding (min) | Unload (min) | Cycle (min) | Model sets/h | Recorded / model |
| J-2188 | U1 / R1 | 48 in. release liner | 6 | 2400 | 800 | 9.6 | 3.2667 | 2.9 | 6.1667 | 9.7297 | 0.9867 |
| J-2231 | U1 / R2 | 62 in. duct facing | 12 | 1000 | 900 | 13.1 | 1.4111 | 3.8 | 4.5 | 13.3333 | 0.9825 |
| J-2240 | U1 / R2 | 54 in. coated paper | 2 | 9000 | 1200 | 6.9 | 7.9 | 2.3 | 8.6 | 6.9767 | 0.989 |
| J-2274 | U2 / R2 | 60 in. printed PE film | 4 | 6000 | 1000 | 8.3 | 6.3333 | 2.6 | 7.0333 | 8.5308 | 0.9729 |
| J-2302 | U2 / R3 | 60 in. flashing membrane | 16 | 300 | 1000 | 30.3 | 0.6325 | 1.22 | 1.92 | 31.25 | 0.9696 |
| J-2317 | U1 / R3 | 50 in. tape stock | 10 | 600 | 900 | 32.8 | 0.9667 | 1.1 | 1.8 | 33.3333 | 0.984 |
| Average |   |   |   |   |   |   |   |   |   |   | 0.9808 |
| Lowest |   |   |   |   |   |   |   |   |   |   | 0.9696 |
| The model predicts all six records within 3%. The average ratio is applied to every winding hour in Duty and Options; the lowest is used for acceptance rates. |   |   |   |   |   |   |   |   |   |   |   |
| Winding time with ramps: length/speed + speed/acceleration if the roll is long enough to reach speed, otherwise 2 x sqrt(length/acceleration). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Duty**

| The 2029 duty on the chosen machine: U1 + C + R3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each product at its 2029 sets, design parent diameter and planned speed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Sets 2029 | Roll length (ft) | Planned speed (ft/min) | Highest speed reached (ft/min) | Winding (min) | Doffer (min) | Cycle (min) | Sets per hour | Winding + doffing (h/yr) | Parents per year | Parent change (h/yr) | Order change (h/yr) | Total (h/yr) |
| FSK-30-60 | 2822.4 | 4500 | 1200 | 1200 | 4.15 | 0.92 | 4.85 | 12.3711 | 232.614 | 436.759 | 101.91 | 31.3333 | 365.857 |
| FSK-30-30 | 1523.2 | 3000 | 1200 | 1200 | 2.9 | 0.94 | 3.6 | 16.6667 | 93.1825 | 157.141 | 36.6662 | 15.1667 | 145.015 |
| FSK-30-12 | 1657.6 | 4500 | 1200 | 1200 | 4.15 | 1 | 4.85 | 12.3711 | 136.614 | 256.509 | 59.8521 | 20.3333 | 216.8 |
| FSK-45-60 | 963.2 | 3600 | 1200 | 1200 | 3.4 | 0.92 | 4.1 | 14.6341 | 67.1081 | 141.6 | 33.04 | 11.5 | 111.648 |
| ASJ-60 | 1270 | 3000 | 1200 | 1200 | 2.9 | 0.92 | 3.6 | 16.6667 | 77.6929 | 188.34 | 43.9461 | 13.8333 | 135.472 |
| FSK-T3 | 23310 | 150 | 1200 | 670.82 | 0.4472 | 1.3 | 2 | 30 | 792.222 | 195.388 | 45.5905 | 35.3333 | 873.146 |
| FSK-T4 | 8190 | 150 | 1200 | 670.82 | 0.4472 | 1.2 | 1.9 | 31.5789 | 264.431 | 68.6498 | 16.0183 | 18 | 298.449 |
| ASJ-T3 | 4060 | 150 | 1200 | 670.82 | 0.4472 | 1.3 | 2 | 30 | 137.985 | 41.8849 | 9.7731 | 11.8333 | 159.591 |
| MPET-48-12 | 850 | 12000 | 1000 | 1000 | 12.3333 | 1 | 13.0333 | 4.6036 | 188.256 | 37.7912 | 8.818 | 7.3333 | 204.407 |
| MPET-92-20 | 725 | 10000 | 1000 | 1000 | 10.3333 | 0.96 | 11.0333 | 5.4381 | 135.931 | 51.4844 | 12.013 | 6.5 | 154.444 |
| PEP-30-15 | 1100 | 5000 | 1000 | 1000 | 5.3333 | 0.98 | 6.0333 | 9.9448 | 112.778 | 98.6529 | 23.019 | 9.6667 | 145.464 |
| HB-5-30 | 1500 | 3000 | 1000 | 1000 | 3.3333 | 0.94 | 4.0333 | 14.876 | 102.809 | 216.706 | 50.5647 | 8 | 161.374 |
| Total | 47971.4 |   |   |   |   |   |   |   | 2341.62 | 1890.91 | 441.211 | 188.833 | 2971.67 |
| Machine hours needed |   |   | 2971.67 |   |   |   |   |   |   |   |   |   |   |
| Carried losses (breaks, waiting, upkeep, QA) |   |   | 620.019 |   |   |   |   |   |   |   |   |   |   |
| Hours needed in all |   |   | 3591.69 |   |   |   |   |   |   |   |   |   |   |
| Scheduled hours |   |   | 4000 |   |   |   |   |   |   |   |   |   |   |
| Hours free |   |   | 408.312 |   |   |   |   |   |   |   |   |   |   |
| Free, share of scheduled hours |   |   | 0.1021 |   |   |   |   |   |   |   |   |   |   |
| Target |   |   | 0.1 |   |   |   |   |   |   |   |   |   |   |
| Meets target? |   |   | yes |   |   |   |   |   |   |   |   |   |   |
| Free, share of hours left after the carried losses (second reading) |   |   | 0.1208 |   |   |   |   |   |   |   |   |   |   |
| Same, if breaks were covered by a relief operator |   |   | 0.1646 |   |   |   |   |   |   |   |   |   |   |
| Web used to reach 1,500 ft/min and stop again (ft); a tape roll is 150 ft |   |   | 750 |   |   |   |   |   |   |   |   |   |   |
| Tape rolls to take away, and cores to load, per hour on FSK-T3 |   |   | 600 |   |   |   |   |   |   |   |   |   |   |
| Parents per year if diameters stayed as today |   |   | 2719.22 |   |   |   |   |   |   |   |   |   |   |
| Parents per working shift, design diameters |   |   | 3.7818 |   |   |   |   |   |   |   |   |   |   |
| Tape rolls per year in 2029 |   |   | 670250 |   |   |   |   |   |   |   |   |   |   |
| Operator unloading by hand, 20 rolls (min) |   |   | 5 |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Section choice, speed and sensitivity: hours in 2029 for each case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change any blue figure in rows 5 to 13. Case 1 is the design basis and takes its speeds from Inputs and must equal sheet Duty. Cases 2 to 8 compare sections and speeds, 9 to 18 test the basis; 19 completes the section combinations. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | 1 BASIS | 2 Turret, hand unload | 3 As RFQ: turret at 1,500 | 4 Shaftless + turret | 5 Duplex | 6 Shaftless + doffer | 7 Basis at 1,000 | 8 Basis at 1,500 | 9 Films at 800 | 10 Films at 1,200 | 11 Parents at today's OD | 12 Parent changes +17% (log) | 13 Waiting, QA, web breaks doubled | 14 Meal break covered | 15 Volume 5% over plan |
| Unwind section | U1 | U1 | U1 | U2 | U1 | U2 | U1 | U1 | U1 | U1 | U1 | U1 | U1 | U1 | U1 |
| Rewind section | R3 | R2 | R2 | R2 | R1 | R3 | R3 | R3 | R3 | R3 | R3 | R3 | R3 | R3 | R3 |
| Speed, facings and tape (ft/min) | 1200 | 1200 | 1500 | 1500 | 1200 | 1200 | 1000 | 1500 | 1200 | 1200 | 1200 | 1200 | 1200 | 1200 | 1200 |
| Speed, film, laminate, foil (ft/min) | 1000 | 1000 | 1500 | 1500 | 1000 | 1000 | 1000 | 1500 | 800 | 1200 | 1000 | 1000 | 1000 | 1000 | 1000 |
| Parent OD basis | CRANE | CRANE | CRANE | CART | CRANE | CART | CRANE | CRANE | CRANE | CRANE | TODAY | CRANE | CRANE | CRANE | CRANE |
| Volume factor on 2029 plan | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1.05 |
| Change in carried loss (min/shift) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19.6797 | -30 | 0 |
| Factor on number of parent changes | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1.17 | 1 | 1 | 1 |
| Factor on unload time | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Winding and unloading (h) | 2341.62 | 4486.99 | 4266.67 | 4266.67 | 4685.43 | 2341.62 | 2422.94 | 2121.31 | 2453.51 | 2268.61 | 2341.62 | 2341.62 | 2341.62 | 2341.62 | 2458.71 |
| Parent changes (h) | 441.211 | 441.211 | 441.211 | 171.371 | 441.211 | 171.371 | 441.211 | 441.211 | 441.211 | 441.211 | 634.485 | 516.217 | 441.211 | 441.211 | 463.272 |
| Order changes (h) | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 | 188.833 |
| Carried losses (h) | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 620.019 | 784.017 | 370.019 | 620.019 |
| Hours needed | 3591.69 | 5737.05 | 5516.74 | 5246.9 | 5935.5 | 3321.85 | 3673.01 | 3371.37 | 3703.57 | 3518.67 | 3784.96 | 3666.69 | 3755.69 | 3341.69 | 3730.83 |
| Hours free of scheduled | 408.312 | -1737.05 | -1516.74 | -1246.9 | -1935.5 | 678.152 | 326.992 | 628.629 | 296.426 | 481.326 | 215.038 | 333.306 | 244.314 | 658.312 | 269.17 |
| Free share | 0.1021 | -0.4343 | -0.3792 | -0.3117 | -0.4839 | 0.1695 | 0.0817 | 0.1572 | 0.0741 | 0.1203 | 0.0538 | 0.0833 | 0.0611 | 0.1646 | 0.0673 |
| Meets 10%? | yes | NO | NO | NO | NO | yes | NO | yes | NO | yes | NO | NO | NO | yes | NO |
| Machine length (ft) | 41.5 | 36.5 | 36.5 | 42 | 32 | 47 | 41.5 | 41.5 | 41.5 | 41.5 | 41.5 | 41.5 | 41.5 | 41.5 | 41.5 |
| Clear length between Division 2 line and aisle (ft) | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 | 43 |
| Fits? | yes | yes | yes | yes | yes | NO | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| VERDICT | WORKS | no | no | no | no | no | no | WORKS | no | WORKS | no | no | no | WORKS | no |
| Check: case 1 less Duty (h), must be 0 | 0 | CRANE = design OD from Products. CART = 60 in., or less where the 10,000 lb floor cart limits it (Layout). TODAY = OD in the SKU master. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Winding time per set (min) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FSK-30-60 | 4.15 | 4.15 | 3.5 | 3.5 | 4.15 | 4.15 | 4.8333 | 3.5 | 4.15 | 4.15 | 4.15 | 4.15 | 4.15 | 4.15 | 4.15 |
| FSK-30-30 | 2.9 | 2.9 | 2.5 | 2.5 | 2.9 | 2.9 | 3.3333 | 2.5 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 |
| FSK-30-12 | 4.15 | 4.15 | 3.5 | 3.5 | 4.15 | 4.15 | 4.8333 | 3.5 | 4.15 | 4.15 | 4.15 | 4.15 | 4.15 | 4.15 | 4.15 |
| FSK-45-60 | 3.4 | 3.4 | 2.9 | 2.9 | 3.4 | 3.4 | 3.9333 | 2.9 | 3.4 | 3.4 | 3.4 | 3.4 | 3.4 | 3.4 | 3.4 |
| ASJ-60 | 2.9 | 2.9 | 2.5 | 2.5 | 2.9 | 2.9 | 3.3333 | 2.5 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 | 2.9 |
| FSK-T3 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 |
| FSK-T4 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 |
| ASJ-T3 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 | 0.4472 |
| MPET-48-12 | 12.3333 | 12.3333 | 8.5 | 8.5 | 12.3333 | 12.3333 | 12.3333 | 8.5 | 15.2667 | 10.4 | 12.3333 | 12.3333 | 12.3333 | 12.3333 | 12.3333 |
| MPET-92-20 | 10.3333 | 10.3333 | 7.1667 | 7.1667 | 10.3333 | 10.3333 | 10.3333 | 7.1667 | 12.7667 | 8.7333 | 10.3333 | 10.3333 | 10.3333 | 10.3333 | 10.3333 |
| PEP-30-15 | 5.3333 | 5.3333 | 3.8333 | 3.8333 | 5.3333 | 5.3333 | 5.3333 | 3.8333 | 6.5167 | 4.5667 | 5.3333 | 5.3333 | 5.3333 | 5.3333 | 5.3333 |
| HB-5-30 | 3.3333 | 3.3333 | 2.5 | 2.5 | 3.3333 | 3.3333 | 3.3333 | 2.5 | 4.0167 | 2.9 | 3.3333 | 3.3333 | 3.3333 | 3.3333 | 3.3333 |
| B. Cycle per set: R1 adds unloading to winding; R2 and R3 take the longer of the two, plus index (min) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FSK-30-60 | 4.85 | 4.85 | 4.2 | 4.2 | 6.3 | 4.85 | 5.5333 | 4.2 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 |
| FSK-30-30 | 3.6 | 3.6 | 3.2 | 3.2 | 5.2 | 3.6 | 4.0333 | 3.2 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 |
| FSK-30-12 | 4.85 | 4.85 | 4.2 | 4.2 | 6.9 | 4.85 | 5.5333 | 4.2 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 |
| FSK-45-60 | 4.1 | 4.1 | 3.6 | 3.6 | 5.55 | 4.1 | 4.6333 | 3.6 | 4.1 | 4.1 | 4.1 | 4.1 | 4.1 | 4.1 | 4.1 |
| ASJ-60 | 3.6 | 3.6 | 3.2 | 3.2 | 5.05 | 3.6 | 4.0333 | 3.2 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 |
| FSK-T3 | 2 | 5.7 | 5.7 | 5.7 | 5.4472 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| FSK-T4 | 1.9 | 4.95 | 4.95 | 4.95 | 4.6972 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 |
| ASJ-T3 | 2 | 5.7 | 5.7 | 5.7 | 5.4472 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| MPET-48-12 | 13.0333 | 13.0333 | 9.2 | 9.2 | 15.0833 | 13.0333 | 13.0333 | 9.2 | 15.9667 | 11.1 | 13.0333 | 13.0333 | 13.0333 | 13.0333 | 13.0333 |
| MPET-92-20 | 11.0333 | 11.0333 | 7.8667 | 7.8667 | 12.7833 | 11.0333 | 11.0333 | 7.8667 | 13.4667 | 9.4333 | 11.0333 | 11.0333 | 11.0333 | 11.0333 | 11.0333 |
| PEP-30-15 | 6.0333 | 6.0333 | 4.5333 | 4.5333 | 7.9333 | 6.0333 | 6.0333 | 4.5333 | 7.2167 | 5.2667 | 6.0333 | 6.0333 | 6.0333 | 6.0333 | 6.0333 |
| HB-5-30 | 4.0333 | 4.0333 | 3.2 | 3.2 | 5.6333 | 4.0333 | 4.0333 | 3.2 | 4.7167 | 3.6 | 4.0333 | 4.0333 | 4.0333 | 4.0333 | 4.0333 |
| C. Winding and unloading (h/yr), including the average shortfall of records against the model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FSK-30-60 | 232.614 | 232.614 | 201.439 | 201.439 | 302.158 | 232.614 | 265.387 | 201.439 | 232.614 | 232.614 | 232.614 | 232.614 | 232.614 | 232.614 | 244.244 |
| FSK-30-30 | 93.1825 | 93.1825 | 82.8289 | 82.8289 | 134.597 | 93.1825 | 104.399 | 82.8289 | 93.1825 | 93.1825 | 93.1825 | 93.1825 | 93.1825 | 93.1825 | 97.8416 |
| FSK-30-12 | 136.614 | 136.614 | 118.305 | 118.305 | 194.359 | 136.614 | 155.862 | 118.305 | 136.614 | 136.614 | 136.614 | 136.614 | 136.614 | 136.614 | 143.445 |
| FSK-45-60 | 67.1081 | 67.1081 | 58.9242 | 58.9242 | 90.8415 | 67.1081 | 75.8377 | 58.9242 | 67.1081 | 67.1081 | 67.1081 | 67.1081 | 67.1081 | 67.1081 | 70.4635 |
| ASJ-60 | 77.6929 | 77.6929 | 69.0603 | 69.0603 | 108.986 | 77.6929 | 87.0448 | 69.0603 | 77.6929 | 77.6929 | 77.6929 | 77.6929 | 77.6929 | 77.6929 | 81.5775 |
| FSK-T3 | 792.222 | 2257.83 | 2257.83 | 2257.83 | 2157.7 | 792.222 | 792.222 | 792.222 | 792.222 | 792.222 | 792.222 | 792.222 | 792.222 | 792.222 | 831.833 |
| FSK-T4 | 264.431 | 688.912 | 688.912 | 688.912 | 653.731 | 264.431 | 264.431 | 264.431 | 264.431 | 264.431 | 264.431 | 264.431 | 264.431 | 264.431 | 277.652 |
| ASJ-T3 | 137.985 | 393.256 | 393.256 | 393.256 | 375.816 | 137.985 | 137.985 | 137.985 | 137.985 | 137.985 | 137.985 | 137.985 | 137.985 | 137.985 | 144.884 |

… (17 more rows and more columns in the original file)

**Sheet: Tension**

| Web tension by product, and the range the machine must hold |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The panel meter reads cylinder pull. Two strands of web balance the cylinder, so web tension = meter / 2. The rewind is set equal to the unwind today. |   |   |   |   |   |   |   |   |   |
| Product | Run cards | Meter, average (lb) | Meter, lowest (lb) | Meter, highest (lb) | WEB TENSION (lb) | Lb per in. of web | Lb per in. per mil | Tension per slit roll (lb) | Remark |
| FSK-30-60 | 11 | 241.636 | 228 | 252 | 120.818 | 1.9487 | 0.2436 | 116.921 | 2 lb/in: normal for 30 lb kraft facing |
| FSK-30-30 | 8 | 241.5 | 228 | 252 | 120.75 | 1.9476 | 0.2434 | 58.4274 |   |
| FSK-30-12 | 9 | 240.667 | 228 | 252 | 120.333 | 1.9409 | 0.2426 | 23.2903 |   |
| FSK-45-60 | 9 | 300 | 288 | 312 | 150 | 2.4194 | 0.2547 | 145.161 |   |
| ASJ-60 | 11 | 360 | 348 | 366 | 180 | 2.9032 | 0.2525 | 174.194 | Highest of the running products |
| FSK-T3 | 10 | 262.8 | 258 | 270 | 131.4 | 2.1194 | 0.163 | 6.3581 |   |
| FSK-T4 | 9 | 265.333 | 258 | 276 | 132.667 | 2.1398 | 0.1646 | 8.5591 |   |
| ASJ-T3 | 11 | 310.909 | 300 | 324 | 155.454 | 2.5073 | 0.1567 | 7.522 |   |
| MPET-48-12 | 9 | 36.3333 | 34 | 38 | 18.1667 | 0.293 | 0.6104 | 3.5161 | 0.6 lb/in per mil: normal for PET film. At the meter value it would be 1.2, above usual practice |
| MPET-92-20 | 11 | 70.3636 | 68 | 72 | 35.1818 | 0.5674 | 0.6168 | 11.349 | As above; same film, same stress, so the halving holds |
| PEP-30-15 | 9 | 108 | 100 | 112 | 54 | 0.871 | 0.2903 | 13.0645 | Low, as it should be with PE carrying part of the caliper |
| HB-5-30 | 0 | - | - | - | 150 | 2.4194 | 0.4694 | 72.5806 | No customer figure. Range and basis on sheet HB-5 |
| PSK-60 | 11 | 214.909 | 204 | 222 | 107.454 | 1.7331 | 0.2476 | 103.988 | Not in the duty |
| Lowest product tension (lb) |   |   |   |   | 18.1667 |   |   |   |   |
| Highest product tension (lb) |   |   |   |   | 180 |   |   |   |   |
| Range to hold at the unwind: low end (lb) |   |   |   |   | 14 |   |   |   |   |
| Range to hold at the unwind: high end (lb) |   |   |   |   | 230 |   |   |   |   |
| Range to hold at the rewind: low end, after taper (lb) |   |   |   |   | 10 |   |   |   |   |
| Range to hold at the rewind: high end (lb) |   |   |   |   | 230 |   |   |   |   |
| Turndown of web tension at the unwind (to 1) |   |   |   |   | 16.4286 |   |   |   |   |
| If the meter figure were taken as web tension, every torque and motor below would double and 48 ga film would be given twice the pull it runs at now. |   |   |   |   |   |   |   |   |   |

**Sheet: Unwind**

| Unwind: torque, speed, inertia, power and emergency stop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| At the design parent diameter. Parent treated as a hollow cylinder; shaft and core added on row 21. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Web tension (lb) | Parent OD (in) | Parent web wt (lb) | Speed (ft/min) | Torque to hold tension, full roll (lb-ft) | Torque, at core (lb-ft) | Rpm, full roll | Rpm, at core | Inertia, full roll (slug-sq ft) | Web force to start the roll without a drive (lb) | As share of web tension | Motor torque to start, web at set tension (lb-ft) | Torque in normal stop (lb-ft) | Torque in emergency stop (lb-ft) | Tension power (hp) |
| FSK-30-60 | 120.818 | 60 | 3605.88 | 1200 | 302.046 | 33.9801 | 76.3944 | 679.061 | 354.792 | 47.3056 | 0.3915 | 0 | 420.309 | 869.712 | 4.3934 |
| FSK-30-30 | 120.75 | 60 | 3605.88 | 1200 | 301.875 | 33.9609 | 76.3944 | 679.061 | 354.792 | 47.3056 | 0.3918 | 0 | 420.139 | 869.542 | 4.3909 |
| FSK-30-12 | 120.333 | 60 | 3605.88 | 1200 | 300.833 | 33.8438 | 76.3944 | 679.061 | 354.792 | 47.3056 | 0.3931 | 0 | 419.097 | 868.5 | 4.3758 |
| FSK-45-60 | 150 | 60 | 3922.18 | 1200 | 375 | 42.1875 | 76.3944 | 679.061 | 385.878 | 51.4504 | 0.343 | 0 | 503.626 | 992.404 | 5.4545 |
| ASJ-60 | 180 | 60 | 4703.32 | 1200 | 450 | 50.625 | 76.3944 | 679.061 | 462.646 | 61.6862 | 0.3427 | 0 | 604.215 | 1190.23 | 6.5455 |
| FSK-T3 | 131.4 | 60 | 4807.84 | 1200 | 328.5 | 36.9562 | 76.3944 | 679.061 | 472.918 | 63.0557 | 0.4799 | 0 | 486.139 | 1085.17 | 4.7782 |
| FSK-T4 | 132.667 | 60 | 4807.84 | 1200 | 331.667 | 37.3125 | 76.3944 | 679.061 | 472.918 | 63.0557 | 0.4753 | 0 | 489.306 | 1088.34 | 4.8242 |
| ASJ-T3 | 155.454 | 60 | 4657.59 | 1200 | 388.636 | 43.7216 | 76.3944 | 679.061 | 458.152 | 61.087 | 0.393 | 0 | 541.354 | 1121.68 | 5.6529 |
| MPET-48-12 | 18.1667 | 45 | 4838.93 | 1000 | 34.0625 | 5.1094 | 84.8826 | 565.884 | 270.516 | 64.1224 | 3.5297 | 86.1669 | 154.292 | 611.164 | 0.5505 |
| MPET-92-20 | 35.1818 | 45 | 4838.32 | 1000 | 65.9659 | 9.8949 | 84.8826 | 565.884 | 270.482 | 64.1143 | 1.8224 | 54.2485 | 186.18 | 642.995 | 1.0661 |
| PEP-30-15 | 54 | 51 | 4896.8 | 1000 | 114.75 | 15.1875 | 74.8964 | 565.884 | 349.784 | 64.5506 | 1.1954 | 22.42 | 251.92 | 773.166 | 1.6364 |
| HB-5-30 | 150 | 41 | 4775.58 | 1000 | 256.25 | 42.1875 | 93.1639 | 565.884 | 222.693 | 63.5887 | 0.4239 | 0 | 364.881 | 777.678 | 4.5455 |
| Extreme |   |   |   |   | 450 | 5.1094 | 74.8964 | 679.061 | 472.918 |   | 3.5297 | 86.1669 | 604.215 | 1190.23 | 6.5455 |
| Shaft and core inertia (slug-sq ft): shaft 6 in. solid equivalent, core as a ring |   |   | 0.4134 |   |   |   |   |   |   |   |   |   |   |   |   |
| Holding torque range: high end, top of tension range on a full 60 in. roll (lb-ft) |   |   |   |   |   |   |   | 575 |   |   |   |   |   |   |   |
| Holding torque range: low end, bottom of tension range at the core (lb-ft) |   |   |   |   |   |   |   | 3.9375 |   |   |   |   |   |   |   |
| Torque turndown (to 1) |   |   |   |   |   |   |   | 146.032 |   |   |   |   |   |   |   |
| Usual usable turndown of one set of pneumatic disc brakes (to 1) |   |   |   |   |   |   |   | 20 |   |   |   |   |   |   |   |
| Highest rpm at core, design speed |   |   |   |   |   |   |   | 679.061 |   |   |   |   |   |   |   |
| Motor base speed (rpm) |   |   |   |   |   |   |   | 1750 |   |   |   |   |   |   |   |
| Motor top speed, field weakened (rpm) |   |   |   |   |   |   |   | 3500 |   |   |   |   |   |   |   |
| Gear ratio |   |   |   |   |   |   |   | 5.1542 |   |   |   |   |   |   |   |
| Motor torque in normal stop, worst product (lb-ft) |   |   |   |   |   |   |   | 117.228 |   |   |   |   |   |   |   |
| Motor torque in emergency stop, worst product (lb-ft) |   |   |   |   |   |   |   | 230.926 |   |   |   |   |   |   |   |
| Preliminary motor (hp) |   |   |   |   |   |   |   | 50 |   |   |   |   |   |   |   |
| Its rated torque (lb-ft) |   |   |   |   |   |   |   | 150.057 |   |   |   |   |   |   |   |
| Normal stop, share of rated torque |   |   |   |   |   |   |   | 0.7812 |   |   |   |   |   |   |   |
| Emergency stop, share of rated torque (150 to 160% for 5 s is usual) |   |   |   |   |   |   |   | 1.5389 |   |   |   |   |   |   |   |
| Emergency stop if every parent were 60 in. (worst product, lb-ft) |   |   |   |   |   |   |   | 2007.07 |   |   |   |   |   |   |   |
| Holding torque = tension x radius. Inertia J = half of mass x (outer radius^2 + core radius^2). Start force = J x acceleration / radius^2. Emergency stop runs from design speed for every product. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Column L above 100% means the web alone cannot bring the roll up to speed at its set tension: a brake, which can only hold back, will snap or stretch it. That is the film products. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rewind**

| Rewind: torque, speed, inertia and power, per shaft position |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One shaft winds the full web width. Tension at start equals web tension; taper shown separately. |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Web tension (lb) | Core OD (in) | Finished OD (in) | Set weight (lb) | Torque at core, start (lb-ft) | Torque, full roll, no taper (lb-ft) | Rpm at core | Rpm, full roll | Inertia, full set (slug-sq ft) | Full roll + normal accel (lb-ft) | Emergency stop torque (lb-ft) | Tension power (hp) |
| FSK-30-60 | 120.818 | 3.5 | 23.7126 | 540 | 17.6193 | 119.372 | 1309.62 | 193.3 | 8.3638 | 126.426 | 0 | 4.3934 |
| FSK-30-30 | 120.75 | 3.5 | 19.4665 | 360 | 17.6094 | 97.9406 | 1309.62 | 235.465 | 3.7965 | 101.841 | 0 | 4.3909 |
| FSK-30-12 | 120.333 | 3.5 | 23.7126 | 540 | 17.5486 | 118.893 | 1309.62 | 193.3 | 8.3638 | 125.947 | 0 | 4.3758 |
| FSK-45-60 | 150 | 3.5 | 23.1255 | 558 | 21.875 | 144.534 | 1309.62 | 198.208 | 8.2289 | 151.651 | 0 | 5.4545 |
| ASJ-60 | 180 | 3.5 | 23.2244 | 675 | 26.25 | 174.183 | 1309.62 | 197.364 | 10.0377 | 182.827 | 0 | 6.5455 |
| FSK-T3 | 131.4 | 3.5 | 6.4841 | 39 | 19.1625 | 35.5006 | 732.099 | 395.172 | 0.0571 | 35.6766 | 0 | 2.6711 |
| FSK-T4 | 132.667 | 3.5 | 6.4841 | 39 | 19.3472 | 35.8428 | 732.099 | 395.172 | 0.0571 | 36.0188 | 0 | 2.6968 |
| ASJ-T3 | 155.454 | 3.5 | 6.9942 | 46.5 | 22.6705 | 45.3036 | 732.099 | 366.351 | 0.0767 | 45.5228 | 0 | 3.1601 |
| MPET-48-12 | 18.1667 | 3.5 | 10.0128 | 208.2 | 2.6493 | 7.5791 | 1091.35 | 381.483 | 0.6315 | 8.8405 | 0 | 0.5505 |
| MPET-92-20 | 35.1818 | 3.5 | 12.3619 | 332.5 | 5.1307 | 18.1214 | 1091.35 | 308.992 | 1.4796 | 20.5152 | 0 | 1.0661 |
| PEP-30-15 | 54 | 3.5 | 15.5381 | 425 | 7.875 | 34.9608 | 1091.35 | 245.829 | 2.9065 | 38.7019 | 0 | 1.6364 |
| HB-5-30 | 150 | 6.75 | 16.788 | 667.675 | 42.1875 | 104.925 | 565.884 | 227.527 | 5.8929 | 111.945 | 0 | 4.5455 |
| Extreme |   |   | 23.7126 | 675 | 2.6493 | 174.183 | 1309.62 | 193.3 | 10.0377 | 182.827 | 0 | 6.5455 |
| Winding torque range: high end, top of range on a 24 in. roll (lb-ft) |   |   |   |   |   |   | 230 |   |   |   |   |   |
| Winding torque range: low end, bottom of range at a 3.5 in. core (lb-ft) |   |   |   |   |   |   | 1.4583 |   |   |   |   |   |
| Torque turndown (to 1) |   |   |   |   |   |   | 157.714 |   |   |   |   |   |
| Highest shaft rpm (3.5 in. core at design speed) |   |   |   |   |   |   | 1309.62 |   |   |   |   |   |
| Same at 1,500 ft/min |   |   |   |   |   |   | 1637.02 |   |   |   |   |   |
| Motor base / top speed (rpm): base |   |   |   |   |   |   | 1750 |   |   |   |   |   |
| Motor top speed (rpm) |   |   |   |   |   |   | 3500 |   |   |   |   |   |
| Gear ratio |   |   |   |   |   |   | 2.6725 |   |   |   |   |   |
| Motor torque, worst product, full roll with acceleration (lb-ft) |   |   |   |   |   |   | 68.4095 |   |   |   |   |   |
| Motor torque at top of tension range, 24 in. roll (lb-ft) |   |   |   |   |   |   | 86.0606 |   |   |   |   |   |
| Preliminary motor, each position (hp) |   |   |   |   |   |   | 30 |   |   |   |   |   |
| Its rated torque (lb-ft) |   |   |   |   |   |   | 90.0343 |   |   |   |   |   |
| Top of range, share of rated torque |   |   |   |   |   |   | 0.9559 |   |   |   |   |   |
| In an emergency stop the web helps brake the roll; column L is the motor braking torque over and above web tension. Zero means web tension alone would do it. |   |   |   |   |   |   |   |   |   |   |   |   |

… (8 more sheets in the original file: Gauge, Power, Layout, Acceptance, Orders, Log, RunCards, Complaints)

## 3\_Arrangement\_Plan\_Bay\_4\_RFQ\_26-041.pdf

[Open the file](output/3_Arrangement_Plan_Bay_4_RFQ_26-041.pdf) · PDF, 9 KB

```
5
6
7
8
D
C
PAN
LAMINATOR 2
coating head
CLASS I DIV. 1
5 ft from pan
CLASS I, DIVISION 2, GROUP D
20 ft from edge of pan, floor to 10 ft (EHS-114)
LIMIT OF HOOK TRAVEL, 3 TON CRANE
U1  UNWIND
shafted, crane loaded
regenerative drive
60 in. max
C  GUIDE, SLITTING, DRAW ROLL
shear + razor, automatic knives
R3  TWO-POSITION TURRET REWIND
slip-core shafts
AUTOMATIC DOFFER AND CORE LOADER
projects 4.5 ft, operator side
DRIVE SIDE
OPERATOR SIDE
web travel
DP-4
CONTROL CABINET  12 x 2 x 7 ft high
3'-6" working space, doors open to the north
3'-6"
TRIM BLOWER,
HYDRAULIC UNIT
4 x 5 ft
PARENT ON
FLOOR CART
one waiting
outside machine
FINISHED ROLLS, SKIDS
take-away by customer (open)
to door
OVERHEAD DOOR 12'W x 12'H
EGRESS AISLE
KEEP CLEAR
EXIT
20'-0"
11'-0"
43'-0"  clear for the machine
8'-0"
62'-0"  Bay 4, column 5 to column 8
9'-0"
13'-6"
19'-0"
1'-0" clear
0'-6" clear
machine 41'-6" over all
28'-0"
12'-0"
6'-6"
16'-6"
5'-0"
Slitter rewinder in Bay 4, Fitchburg: arrangement plan
U1 unwind + C slitting section + R3 turret rewind with doffer. Preliminary, for concept design.
What limits the position
1. West: Division 2 reaches 11 ft into the bay (20 ft from the pan edge, 9 ft of it west of column 5). No part of the machine, its cabinet or its
    auxiliaries stands inside it. A-104 rev C (Oct 2024) is older than the change and does not show it.
2. East: the 8 ft egress aisle is a condition of the occupancy permit. Nothing may stand in it, at any time.
3. Parents wait on carts at the west end, inside Division 2: no electrical equipment or battery tools there.
4. Crane: hook to 15 ft, lights and mains at 17 ft, machine 10.5 ft at the highest. U1 lies fully under the hook.
5. Working space 3 ft 6 in. in front of the cabinet and DP-4 (480Y/277 V). Cabinet stands 12 in. off the wall to clear the column faces.
6. Rig-in by the north door, 12 x 12 ft. C and R3 must be split for shipping; the crane is not for machine sections.
7. Floor: slab on grade, thickness and steel not known. Foundation loads open. Slitters 1 and 2 removed before rig-in.
0
5
10
15
20 ft
Scale 3/16 in. = 1 ft-0 in. (1:64) on 11 x 17 in. Print at 100%.
N
TATNUCK WINDING MACHINERY, INC.   Worcester, MA
Nashua River Facings, Inc.   RFQ 26-041
Slitter rewinder, Bay 4: arrangement plan
DATE
21 August 2026
REVISION
A, preliminary
BASE DRAWING
NRF A-104 rev C, 16 Oct 2024
SITE CHECK
J. Romero, 4-5 Aug 2026, within about 1 in.
SCALE
3/16 in. = 1 ft-0 in. (1:64)
CHECKED
```

## 4\_Letter\_to\_Oscar\_Garrett\_RFQ\_26-041.docx

[Open the file](output/4_Letter_to_Oscar_Garrett_RFQ_26-041.docx) · Word document, 39 KB

**Tatnuck Winding Machinery, Inc.**

Worcester, Massachusetts

21 August 2026

Mr. Oscar Garrett  
Vice President, Operations  
Nashua River Facings, Inc.  
310 Airport Road, Fitchburg, Massachusetts 01420

**RFQ 26-041: how we see the machine, and where we differ**

Dear Mr. Garrett,

You asked for a plain answer. One machine can do your 2029 work in Bay 4, with one operator a shift and about ten per cent of the hours still free. It is not quite the machine in your RFQ. Built as written, that machine would need about 5,500 hours a year, and you have 4,000.

##### Why more speed does not solve it

Your downtime log shows the two slitters cutting web only one quarter of the time. They stand for a third of it while someone unloads rolls and loads cores. In 2029 three sets out of four will be tape. A tape roll is 150 ft: it winds in under half a minute and is finished before the machine reaches 700 ft/min, whatever its rated speed. One person needs five minutes to unload 20 rolls and load 20 cores. On a hand-unloaded turret the winding side would stand waiting, set after set.

##### What we propose, against your RFQ

| **Your RFQ**                         | **We propose**                                                                                    | **Why**                                                                                                                                                                                                                                                                              |
|--------------------------------------|---------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2.1 1,500 ft/min                     | 1,200 ft/min; films and foil planned at 1,000                                                     | 1,200 meets your target, and we have a machine running coated paper at that speed. Running the facings at 1,500 would free only 2% more of the year, and tape would gain nothing.                                                                                                    |
| 2.4 Turret, unloaded by the operator | The same turret, with an automatic unloader and core loader                                       | It clears and re-cores a tape set in 1.3 minutes instead of 5. No hand-unloaded machine we build meets your 2029 volume.                                                                                                                                                             |
| 2.2 60 in. parents on all products   | 60 in. on facings, jacket and tapes; 45 in. on metallized films, 51 in. on PET/PE, 41 in. on HB-5 | At 60 in. a metallized film roll weighs 8,700 lb and HB-5 about 10,400 lb. Your crane lifts 6,000 lb, and that includes the beam, shaft and core. You still make 30% fewer roll changes than at today's diameters.                                                                   |
| 2.5 Unwind with disc brakes          | Unwind with a motor                                                                               | A brake can only hold back. A full film roll takes about 64 lb of pull to get moving at a normal rate, and the film runs at about 18 lb. That is why your operators ease the brake right off to start, and why the film snaps.                                                       |
| 2.6 Rolls locked to plain shafts     | Shafts that let each roll turn at its own rate                                                    | Your web is thicker in the middle than at the edges. Locked together, the edge rolls wind 2 to 3% short and come off loose. All 23 loose or soft roll complaints in Aisha Graham's file involve an edge roll, and none is on a full-width roll. Retraining operators cannot cure it. |
| 2.9 Fit within the 62 ft bay         | 41 ft 6 in. long, set 12 ft in from column 5                                                      | The solvent area in Bradley Singh's March memo reaches 11 ft into the bay. The exit aisle takes 8 ft at the other end. That leaves 43 ft. A floor-loading unwind would save more time and spare the crane, but the machine would then be 4 ft too long.                              |

We accept the rest as you wrote it: roll widths, diameters and cores, automatic knives (shear for facings, tapes and foil; razor for thin film), one operator, the 3-ton crane and the 225 A breaker.

##### Ten per cent free is real, but there is little to spare

We count 3,590 hours against your 4,000. That allows for meal breaks, waiting, quality holds and upkeep at the rates in your log. If someone covers the machine during meal breaks, free time rises to about 16%. If parents stay at today's diameters, it falls to about 5%. Those two decisions are yours and matter more than rated speed.

##### What we need from you, by Friday, 4 September

1.  Your agreement to the six points above, above all the automatic unloader and the parent diameters. If you do not agree with one, tell us now; each is costly to change once drawings are under way.

2.  Who takes the rolls away. On 3 in. tape the machine will deliver up to 600 rolls an hour and use as many cores. One operator can run it, but cannot also pack by hand.

3.  From Bradley Singh: confirmation of the 11 ft line, and whatever can be found on the thickness and steel of the floor slab.

4.  From Aisha Graham: a date for HB-5 trial material in October, and a morning in September to check web tension on a running slitter with our own gauge. Until then our HB-5 figures are calculated, not measured.

##### How we will prove it

On your material, for one full hour with one operator, first at Worcester and again at Fitchburg: at least 29 sets an hour of 3 in. tape and 11.9 sets an hour of 12 in. facing, with no loose edge rolls. We will also run your lightest film and heaviest jacket, and HB-5 when there is material.

##### One matter that should not wait for the new machine

Neither present slitter has static bars, your people feel the static on film jobs, and both machines stand partly inside the solvent area. I suggest that Bradley Singh look at this now.

Our engineers begin concept work on this basis on Monday, 24 August. We will quote once we have your reply. I am glad to come to Fitchburg and go through it with you.

Yours sincerely,

Kathryn Jenkins  
Director of Sales Engineering
