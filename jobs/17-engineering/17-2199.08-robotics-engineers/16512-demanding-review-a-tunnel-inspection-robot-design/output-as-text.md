# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DRR-2631-02\_Design\_Review\_Report.docx

[Open the file](output/DRR-2631-02_Design_Review_Report.docx) · Word document, 128 KB

| Subject     | Long-tunnel ROV, Placer Fork power tunnel. DR-2631 Rev B, CALC-2631-01 Rev B, EST-2631 Rev 1 |
|-------------|----------------------------------------------------------------------------------------------|
| To          | Rosemary Sullivan, Engineering Manager. For action by Sharon Fisher, Project Manager         |
| Review date | 16 July 2026, under EP-07 Rev 5                                                              |
| Reviewer    | Name and signature:                                                                          |

#### 1. Disposition

**Code 3, Revise and resubmit. Do not release the package for construction.**

The vehicle as designed will not reach the rock trap. It runs out of thrust in the second bend, 7,250 ft in and 3,750 ft short. KMEC does not accept partial coverage, and the next outage is in May 2027.

The job can still be done on 22 September with the same vehicle. It needs a different tether that is already quoted, the sonar survey run on the way out instead of on the way back, and two crews. The cost is **\$700,060**, which is **\$45,060 over the approved AFE** of \$655,000.

**The deadline is Friday 17 July, 3:00 pm Alaska time.** The wrong tether (T-20S) is on order and goes into production on Monday 20 July. Until Friday at 3:00 pm the order can be changed or cancelled for \$15,001.50. After that the full \$100,010 is payable.

| **When**                    | **Who**                        | **Action**                                                                                                                                                                                                                                                                                      |
|-----------------------------|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thu 16 July, afternoon      | Rosemary Sullivan              | Withhold the release. Agree in writing, under EP-07 section 1, that the tether and winch orders may go ahead of the second review.                                                                                                                                                              |
| Thu 16 July, afternoon      | Sharon Fisher                  | Ask the President for an AFE supplement of \$45,060, with a decision by noon on Friday. Nothing may be committed before it is approved.                                                                                                                                                         |
| Fri 17 July, before 3:00 pm | Sharon Fisher, Maxine Lockhart | **If approved:** send Narragansett a signed change to PO 26-0894, from T-20S to T-23F (Q-61408 item 2), 3,650 m, with the weight limit in section 7. Get written receipt. The same day, order the winch with the wide drum (BW-3317 item 1 plus option WD) and book air freight for the tether. |
| Fri 17 July, before 3:00 pm | Sharon Fisher, Maxine Lockhart | **If refused or not decided:** cancel the T-20S in writing anyway. The charge is the same \$15,001.50 and it avoids paying the other \$85,008.50. Do not order the winch. The September date is then lost.                                                                                      |

#### 2. Why the package cannot be released

The review recalculated the design from the source documents. Numbers in the last column refer to the comment register in the workbook. Comments 9 to 12 cover the drum, the tether order, freight and cost, which are in sections 3 to 6.

| **Rev B says**                                      | **The review finds**                                                                                                                                                                          | **No.** |
|-----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| The tether is neutral in water and has no friction. | It is neutral in sea water. In this fresh water it sinks and drags along the concrete floor for two miles.                                                                                    | 1       |
| Friction coefficient is 0.20.                       | That is the supplier’s figure for steel. Our own Halibut Creek data for the same jacket on concrete gives 0.39.                                                                               | 2       |
| One pull calculation serves both directions.        | Going out, pull builds up towards the vehicle, so the sharpest bend multiplies almost all of it. Steady pull at the rock trap is 386 N, not 154 N.                                            | 3       |
| 559 V reaches the vehicle.                          | The current was worked out from the wrong voltage. The tether cannot carry the 2,469 W that Rev B needs. The limit is 2,048 W, and the vehicle would shut down.                               | 4       |
| 306 N of thrust is available.                       | That was measured on shop power. Through 3,650 m of tether it is 196 N. EP-07 requires 578 N for this plan, so the design has about a third of what it needs.                                 | 5       |
| Survey on the way back, 0.30 m/s out.               | 0.30 m/s is too fast for any tether quoted.                                                                                                                                                   | 6       |
| Sonar error is 14 mm.                               | The sonar is set for a sound speed of 1,500 m/s. In this cold fresh water it is about 1,423 m/s. Every radius would read 2.9 in too large, against a 1.0 in limit, and look like lining loss. | 7       |
| One crew of four works the outage.                  | The work takes 17.9 h. KMEC limits each person to 14 h in 24.                                                                                                                                 | 8       |

(picture)

Figure 1. The red line never drops below the dashed line, so the Rev B tether fails at any speed. Slowing down or buying more outage hours does not help.

#### 3. Configuration and operating plan supported

| **Item**                     | **Rev B**                        | **Supported**                                                                                                                     |
|------------------------------|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Tether                       | T-20S, 20 mm, on order           | **T-23F, 23 mm, 3,650 m.** Neutral in fresh water. Same conductors and fittings.                                                  |
| Winch drum                   | Standard, holds 3,800 m of 20 mm | **Wide drum, option WD.** The standard drum holds only about 2,870 m of T-23F. The wide drum holds about 3,890 m.                 |
| Way out                      | 0.30 m/s, video only             | **0.10 m/s, sonar and video together,** in one continuous pass. KMEC allows either direction, and the water is clearer going out. |
| Way back                     | 0.10 m/s, sonar                  | **0.40 m/s on the winch,** no survey. This is the EP-07 speed limit.                                                              |
| Sonar                        | 1,500 m/s, 3 m range             | **1,423 m/s, checked at the shaft bottom, and 2.5 m range.**                                                                      |
| Crew                         | One crew of four                 | **Two crews of four,** handover at 15:00 to 15:30.                                                                                |
| Vehicle, 800 V supply, entry | CSI-7, gate shaft                | No change.                                                                                                                        |

| **Check**                                             | **Supported plan**      | **Limit**       | **Result**            |
|-------------------------------------------------------|-------------------------|-----------------|-----------------------|
| Thrust needed at rock trap, 1.5 margin included       | 42 N                    | 196 N available | Pass                  |
| Voltage at vehicle                                    | 726 V                   | 420 V minimum   | Pass                  |
| Time, with the 15 per cent allowance                  | 19.7 h (17.1 h planned) | 21 h            | Pass, 1.3 h spare     |
| Longest duty for one person                           | 12 h in any 24          | 14 h            | Pass                  |
| Tether depth, lake at El. 1,196, 1.10 factor included | 71.6 m                  | 75 m            | Pass, narrow          |
| Distance between sonar profiles                       | 132 mm (5.2 in)         | 152 mm (6 in)   | Pass, to be confirmed |
| Pull on tether recovering a dead vehicle              | 413 N                   | 4,450 N         | Pass                  |

**Timetable for 22 September.** Start 05:00. Survey starts 07:15. Arrive at the rock trap 16:34, leave 17:19. Shaft clear 22:09, or 00:43 with the allowance. The window closes at 02:00. The vehicle must leave the rock trap by 20:25 at the latest.

#### 4. Options that do not work

| **Option**                           | **Why not**                                                                                                    |
|--------------------------------------|----------------------------------------------------------------------------------------------------------------|
| Keep T-20S and go slower             | Fails thrust at any speed (Figure 1).                                                                          |
| Raise the supply to 1,000 V (8.1)    | At light load the vehicle converter would see all 1,000 V. Its absolute maximum is 850 V. It would be damaged. |
| Floats on the tether (8.2)           | KMEC specification 5.2 bans anything attached to the tether. A lost float reached a wicket gate in 2009.       |
| Split entry by the surge shaft (8.3) | The opening at the bottom is 2 ft (610 mm) across. The vehicle is 780 x 620 mm and does not come apart.        |
| T-23F, but sonar on the way back     | Takes 22.4 h. Needs two extra outage hours at \$9,800 each and gains nothing.                                  |
| Heavier tether, T-26F (8.5)          | 14 weeks’ delivery, 23 October at best. It does not fit the wide drum either.                                  |

#### 5. Cost

| **Change from EST-2631 Rev 1**                                  | **US dollars** |
|-----------------------------------------------------------------|----------------|
| Rev 1 direct cost                                               | 535,236.00     |
| Tether: T-23F at \$127,020 in place of T-20S at \$100,010       | 27,010.00      |
| Charge for changing the T-20S order, 15 per cent                | 15,001.50      |
| Winch option WD, wide drum                                      | 18,900.00      |
| Air freight for tether at \$11,400 in place of ocean at \$3,650 | 7,750.00       |
| Second crew of four: travel, 14 h outage shift, per diem        | 21,156.00      |
| **Direct cost**                                                 | **625,053.50** |
| Contingency, 12 per cent                                        | 75,006.42      |
| **Total estimate**                                              | **700,059.92** |
| Approved, AFE 26-117                                            | 655,000.00     |
| **Supplement needed**                                           | **45,059.92**  |

No outage extension is included because none is needed. If Friday’s deadline is missed and T-23F is still bought, the total rises to about \$795,000.

#### 6. Schedule

| **Date**                | **Milestone**                                                                                             |
|-------------------------|-----------------------------------------------------------------------------------------------------------|
| Fri 17 July, 3:00 pm    | Tether change signed. Winch with wide drum ordered (Ballard’s last date for the drum choice is 24 July).  |
| Fri 24 July             | Victoria Diaz and Sergio Meyer resubmit as Rev C. Second review complete by Wed 29 July (proposed dates). |
| Mon 31 August           | Winch at Anchorage, latest.                                                                               |
| Fri 4 September         | Tether leaves Rhode Island. Ocean freight would arrive on 20 September or later, so it must fly.          |
| Tue 8 September         | Tether at Anchorage, latest. The need date is Wed 9 September. Operating plan due to KMEC.                |
| 10 to 16 September      | Spool, terminate and wet test. Equipment list due to KMEC on 15 September.                                |
| 18 to 21 September      | Truck to site on the 18th, rig on the 20th and 21st.                                                      |
| Tue 22 September, 05:00 | Outage. Shaft clear by 02:00 on the 23rd. Draft report due 23 October.                                    |

**The tether has one day of float, over the Labor Day weekend** (Monday 7 September), plus a spare day on 17 September. Each day lost on the order is a day lost here. Narragansett cannot expedite.

#### 7. Conditions and open points

Release needs all 12 class A comments closed and a second review. A further 11 class B comments must be closed before mobilization. These points also need attention:

- **Tether weight.** T-23F works because it neither sinks nor floats. Put this on the order: weight in fresh water within 0.40 kg per 100 m, heavy or light, with measured mass and diameter reported before shipping. The Halibut Creek tether came 0.19 kg over nominal. T-23F passes at up to about 0.49.

- **Air freight.** The quoted price covers up to 2,000 kg gross. The tether is about 1,530 kg. Ask Narragansett for the weight of the reel and packing before booking.

- **Other deliveries.** The package gives no delivery dates for the sonar, gyro, converters, supply or sheave. This review cannot confirm them. Maxine Lockhart should have dates in writing by 22 July.

- **Sonar accuracy and spacing.** The error budget does not state its confidence level and could fail at the 95 per cent KMEC requires. Prove it on a known diameter in the wet test. The supplier must confirm the 2.5 m range. If not, survey at 0.095 m/s, which takes 20.3 h with the allowance and still fits.

- **Lake level.** The tether’s depth limit is reached at El. 1,206. Do not launch above it. Expected level is El. 1,196.

#### 8. What to tell KMEC

Write after the order change is confirmed, not before. The letter can say:

- We will inspect the full tunnel from the gate shaft in the 21 hour window. We do not need extra hours or the surge shaft.

- Sonar and video will be recorded together on the way out, in one continuous pass, as clauses 4.1 and 4.2 allow. Two crews will work, to meet the 14 hour limit.

- Please warn us if the lake is forecast above the spillway crest, El. 1,197.

- The operating plan will arrive by 8 September and the equipment list by 15 September.

1 September is the last day to ask for extra hours. The plan does not need them, but that date falls before the tether arrives, so decide by then whether to buy insurance at \$9,800 an hour. That would need a further supplement. If the supplement is refused, tell KMEC at once that September is off and ask for May 2027.

#### 9. Assumptions

Halibut Creek friction and drag apply to this tunnel and to the T-23F, which has the same jacket material. Sound speed and water density are general engineering data for fresh water at 4 C. Step times at the shaft and rock trap are the originators’. The second crew costs the same as the first for travel, shift and per diem. Rework to Rev C and the second review fit the engineering hours already in the estimate. The sonar timing at 2.5 m range is inferred from the supplier’s 3 m figure. Nothing is credited for the leakage KMEC reports, and the valve is taken as closed throughout.

## DRR-2631-02\_Review\_Workbook.xlsx

[Open the file](output/DRR-2631-02_Review_Workbook.xlsx) · Excel workbook, 69 KB

**Sheet: Summary**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |   |
|---|---|---|---|---|---|
| Summary of check calculations |   |   |   |   |   |
| Figures here are linked to the check sheets. Blue = typed input with its source. Black = formula. Change an input on Sheet 1 and everything follows. Criteria are from EP-07 section 5 and KMEC-ROV-014. |   |   |   |   |   |
| Check | Rev B says | Review finds, Rev B design | Supported configuration | Limit | Where |
| Friction coefficient, jacket on concrete | 0.2 | 0.3909 | 0.3909 |   | Sheet 2, from FR-2419 |
| Tether weight in fresh water, N/m | 0 | 0.0769 | 0.0002 |   | Sheet 3 |
| Steady pull at rock trap, N | 154.42 | 385.509 | 28.2248 |   | Sheet 3 |
| Thrust needed with 1.5 margin, N | 231.63 | 578.263 | 42.3372 |   | Sheet 3 |
| Thrust available through the tether, N | 306.397 | 196.3 | 196.3 |   | Sheet 5. This is the limit for the line above |
| Result, thrust | OK | FAIL | PASS |   |   |
| Voltage at vehicle with margin load, V | 558.959 | none | 726.386 | 420 | Sheet 5. "none" = the voltage collapses |
| Time with 15 per cent allowance, h | 20.6054 | 20.6054 | 19.7129 | 21 | Sheet 8 |
| Longest duty, h | not checked | 17.9178 | 12 | 14 | Sheet 8. Two crews in supported plan |
| Radius error from speed of sound setting, mm | not checked | 74.2187 | 0 | 25.4 | Sheet 9. Set head to 1,423 m/s or the measured value |
| Profile spacing, mm | 150 | 157.792 | 132.493 | 152.4 | Sheet 9 |
| Head x 1.10, m | 66.2178 | 71.5823 | 71.5823 | 75 | Sheet 7. T-23F limit. T-20S limit is 300 m |
| Drum capacity for this tether, m | 3800 | 3800 | 3894.14 | 3650 | Sheet 6. Wide drum in supported plan |
| Recovery tension, dead vehicle, N | 154.42 | 157.083 | 412.668 | 4450 | Sheet 3 |
| Tether at Anchorage | by 9 Sept | n/a | 2026-09-08 | 2026-09-09 | Sheet 11 |
| Total estimate, \$ | 599464 | n/a | 700060 | 655000 | Sheet 10. Limit is AFE 26-117 |
| AFE supplement needed, \$ | 0 | n/a | 45059.9 |   | Sheet 10 |
| Class A comments | 12 |   |   |   |   |
| Class B comments | 11 |   |   |   |   |
| Class C comments | 9 |   |   |   |   |
| Disposition under EP-07 | Code 3, Revise and resubmit |   |   |   |   |

**Sheet: 1 Inputs**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |
|---|---|---|---|
| Sheet 1: Inputs, all from source documents |   |   |   |
| Quantity | Value | Unit | Source |
| Route |   |   |   |
| Feet to metres | 0.3048 | m/ft | definition |
| Gate shaft | 210 | ft | PF-C-201, Sta 2+10 |
| PI-1 station | 1840 | ft | PF-C-201, Sta 18+40 |
| PI-1 deflection | 21.5 | deg | PF-C-201, 21 deg 30 min |
| PI-2 station | 7460 | ft | PF-C-201, Sta 74+60 |
| PI-2 deflection | 38 | deg | PF-C-201 |
| PI-3 station | 9720 | ft | PF-C-201, Sta 97+20 |
| PI-3 deflection | 47.5 | deg | PF-C-201, 47 deg 30 min |
| Rock trap, upstream face | 11210 | ft | PF-C-201, Sta 112+10 |
| Tunnel run | 3352.8 | m | calc |
| Tunnel finished diameter | 9 | ft | PF-C-202, Section C |
| Water and constants |   |   |   |
| Density of fresh water | 1000 | kg/m3 | General engineering data, 4 C |
| Gravity | 9.8066 | m/s2 | General engineering data |
| Density of sea water | 1025 | kg/m3 | Q-61408 data sheet |
| Water temperature | 4 | C | KMEC email 8 July 2026, item 2 (39 F) |
| Lake level expected 22 September | 1196 | ft El. | KMEC email 8 July 2026, item 1 |
| Spillway crest | 1197 | ft El. | PF-C-201 |
| Normal maximum pool (used in Rev B) | 1180 | ft El. | PF-C-201 |
| Invert at rock trap | 982.5 | ft El. | PF-C-201 |
| Tethers |   |   |   |
| T-20S outside diameter | 20 | mm | Q-61408 data sheet |
| T-20S mass in air | 322 | kg/km | Q-61408 data sheet |
| T-20S conductor resistance at 20 C | 21.4 | ohm/km | Q-61408 data sheet, each conductor |
| T-20S maximum working depth | 300 | m | Q-61408 data sheet |
| T-20S minimum dynamic bend diameter | 700 | mm | Q-61408 data sheet |
| T-23F outside diameter | 23 | mm | Q-61408 data sheet |
| T-23F mass in air | 415.5 | kg/km | Q-61408 data sheet |
| T-23F conductor resistance at 20 C | 21.4 | ohm/km | Q-61408 data sheet, each conductor |
| T-23F maximum working depth | 75 | m | Q-61408 data sheet |
| T-23F minimum dynamic bend diameter | 800 | mm | Q-61408 data sheet |
| T-26F outside diameter | 26 | mm | Q-61408 data sheet |
| T-26F mass in air | 530.9 | kg/km | Q-61408 data sheet |
| T-26F conductor resistance at 20 C | 13.5 | ohm/km | Q-61408 data sheet, each conductor |
| T-26F maximum working depth | 75 | m | Q-61408 data sheet |
| T-26F minimum dynamic bend diameter | 900 | mm | Q-61408 data sheet |
| Tether length | 3650 | m | DR-2631 4.2. Checked on Sheet 6 |
| Conductors in parallel per leg | 2 |   | 4 conductors, two per leg |
| Safe working load, all three tethers | 4450 | N | Q-61408 data sheet |
| Vehicle and power |   |   |   |
| Vehicle drag coefficient | 1.1 |   | TR-2609 section 2 |
| Vehicle frontal area | 0.48 | m2 | TR-2609 section 2 (0.78 m x 0.62 m) |
| Thrust constant c, T = c x P^(2/3) | 1.6 | N/W^2/3 | TR-2609 section 1, P at thruster bus |
| Thruster drive rating | 2650 | W | TR-2609 section 1 |
| Hotel load | 480 | W | DR-2631 5.1, sum checked |
| Converter efficiency | 0.9 |   | DR-2631 App. A |
| Converter rated output | 3000 | W | DR-2631 App. A |
| Supply voltage | 800 | V | DR-2631 5.2 |
| Converter minimum input | 420 | V | DR-2631 App. A |
| Converter absolute maximum input | 850 | V | DR-2631 App. A, 100 ms |
| Thrust margin required | 1.5 |   | EP-07 section 5 |
| Values used in Rev B, kept for comparison |   |   |   |
| Friction coefficient in Rev B | 0.2 |   | CALC-2631-01 Sheet 1. Q-61408 value for wet STEEL |
| Tether drag coefficient in Rev B | 0.012 |   | CALC-2631-01 Sheet 1 |
| Speeds and limits |   |   |   |
| Outbound speed, Rev B | 0.3 | m/s | DR-2631 6 |

… (5 more rows in the original file)

**Sheet: 2 Field data**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |
|---|---|---|---|---|
| Sheet 2: Friction and drag from Halibut Creek (FR-2419) |   |   |   |   |
| EP-07 section 5 calls for Company field data where we hold it. FR-2419 section 2 gives tension at two speeds in a straight, level concrete tunnel with the same jacket material. The figures had not been reduced. The slope with distance removes the drag of the CSI-5 vehicle. The difference between … |   |   |   |   |
| Tether in tunnel, m | At 0.10 m/s, N | At 0.30 m/s, N | Breakaway, N |   |
| 300 | 11 | 36 | 11 |   |
| 600 | 20 | 53 | 20 |   |
| 900 | 29 | 69 | 29 |   |
| 1200 | 39 | 84 | 38 |   |
| 1500 | 47 | 102 | 49 |   |
| 1800 | 55 | 119 | 59 |   |
| Slope with distance, N/m | 0.0296 | 0.055 | 0.032 | Straight-line fit |
| Intercept (vehicle drag), N | 2.4 | 19.4667 | 0.7333 | Rises about as speed squared, as vehicle drag should |
| Fit quality, R squared | 0.9987 | 0.9994 | 0.9984 |   |
| Reduction | Value | Unit |   | Method |
| T-16S diameter | 16 | mm |   | FR-2419 |
| T-16S weight in water, measured, 100 m | 0.69 | kg |   | FR-2419 section 2, weighed in tank |
| T-16S weight in water | 0.0677 | N/m |   | calc |
| Speed-squared term k | 0.3167 | N/m per (m/s)2 |   | difference of the two slopes |
| Friction per metre | 0.0265 | N/m |   | slope at 0.10 m/s less drag at 0.10 m/s |
| Friction coefficient, jacket on wet concrete | 0.3909 |   |   | friction per metre / weight per metre. USED |
| Tangential drag coefficient | 0.0126 |   |   | k / (0.5 x density x pi x d). USED |
| Breakaway friction coefficient | 0.4729 |   |   | breakaway slope / weight. Information only: EP-07 margin covers it |
| T-16S weight if exactly neutral in sea water, 100 m | 0.5027 | kg |   | the "seawater series" basis on Q-61408 |
| Delivered mass above nominal | 0.0091 |   |   | shows real tether can come about 1 per cent heavy |

**Sheet: 3 Pull**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 3: Tether pull, worked along the route |   |   |   |   |   |   |   |   |   |   |
| OUT: tension starts at zero at the shaft bottom (winch feeds slack) and builds TOWARDS the vehicle, so the bends act in the order PI-1, PI-2, PI-3. IN: tension starts at the vehicle (its drag) and builds towards the shaft, so the order reverses. Each bend multiplies the tension by exp(friction x … |   |   |   |   |   |   |   |   |   |   |
| Case | Rev B as issued (reproduced) | T-20S, 0.30 m/s | T-20S, 0.10 m/s | T-20S, barely moving | T-23F, 0.30 m/s (Rev B speed) | T-23F, 0.20 m/s | T-23F, 0.10 m/s SUPPORTED | T-23F, 0.10 m/s, delivered 0.40 kg/100 m heavy | T-23F recovery at 0.40 m/s, dead vehicle | T-20S recovery at 0.10 m/s, dead vehicle |
| Tether | T-20S | T-20S | T-20S | T-20S | T-23F | T-23F | T-23F | T-23F | T-23F | T-20S |
| Outside diameter, mm | 20 | 20 | 20 | 20 | 23 | 23 | 23 | 23 | 23 | 20 |
| Weight in fresh water, N/m | 0 | 0.0769 | 0.0769 | 0.0769 | 0.0002 | 0.0002 | 0.0002 | 0.0395 | 0.0002 | 0.0769 |
| Friction coefficient | 0.2 | 0.3909 | 0.3909 | 0.3909 | 0.3909 | 0.3909 | 0.3909 | 0.3909 | 0.3909 | 0.3909 |
| Tether drag coefficient | 0.012 | 0.0126 | 0.0126 | 0.0126 | 0.0126 | 0.0126 | 0.0126 | 0.0126 | 0.0126 | 0.0126 |
| Speed, m/s | 0.3 | 0.3 | 0.1 | 0 | 0.3 | 0.2 | 0.1 | 0.1 | 0.4 | 0.1 |
| Direction | IN | OUT | OUT | OUT | OUT | OUT | OUT | OUT | IN | IN |
| Friction per metre, N/m | 0 | 0.0301 | 0.0301 | 0.0301 | 0.0001 | 0.0001 | 0.0001 | 0.0154 | 0.0001 | 0.0301 |
| Drag per metre, N/m | 0.0339 | 0.0356 | 0.004 | 0 | 0.041 | 0.0182 | 0.0046 | 0.0046 | 0.0728 | 0.004 |
| Total per metre, N/m | 0.0339 | 0.0657 | 0.034 | 0.0301 | 0.0411 | 0.0183 | 0.0046 | 0.02 | 0.0729 | 0.034 |
| Vehicle drag, N | 23.76 | 23.76 | 2.64 | 0 | 23.76 | 10.56 | 2.64 | 2.64 | 42.24 | 2.64 |
| Tension at start, N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 42.24 | 2.64 |
| Straight 1, m | 454.152 | 496.824 | 496.824 | 496.824 | 496.824 | 496.824 | 496.824 | 496.824 | 454.152 | 454.152 |
| Straight 2, m | 688.848 | 1712.98 | 1712.98 | 1712.98 | 1712.98 | 1712.98 | 1712.98 | 1712.98 | 688.848 | 688.848 |
| Straight 3, m | 1712.98 | 688.848 | 688.848 | 688.848 | 688.848 | 688.848 | 688.848 | 688.848 | 1712.98 | 1712.98 |
| Straight 4, m | 496.824 | 454.152 | 454.152 | 454.152 | 454.152 | 454.152 | 454.152 | 454.152 | 496.824 | 496.824 |
| Bend A, deg | 47.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 21.5 | 47.5 | 47.5 |
| Bend B, deg | 38 | 38 | 38 | 38 | 38 | 38 | 38 | 38 | 38 | 38 |
| Bend C, deg | 21.5 | 47.5 | 47.5 | 47.5 | 47.5 | 47.5 | 47.5 | 47.5 | 21.5 | 21.5 |
| End of straight 1, N | 15.409 | 32.6333 | 16.9006 | 14.934 | 20.4007 | 9.0928 | 2.308 | 9.9267 | 75.3598 | 18.089 |
| After bend A, N | 18.1879 | 37.7893 | 19.5708 | 17.2935 | 23.624 | 10.5294 | 2.6727 | 11.4951 | 104.206 | 25.0129 |
| End of straight 2, N | 41.56 | 150.304 | 77.8415 | 68.7836 | 93.9625 | 41.8799 | 10.6303 | 45.7207 | 154.441 | 48.4456 |
| After bend B, N | 47.4551 | 194.792 | 100.882 | 89.1426 | 121.774 | 54.2758 | 13.7768 | 59.2534 | 200.153 | 62.7848 |
| End of straight 3, N | 105.575 | 240.038 | 124.314 | 109.849 | 150.06 | 66.8829 | 16.9768 | 73.0168 | 325.075 | 121.055 |
| After bend C, N | 113.803 | 331.918 | 171.898 | 151.896 | 207.498 | 92.4838 | 23.4751 | 100.966 | 376.437 | 140.182 |
| End of straight 4, N | 130.66 | 361.749 | 187.347 | 165.547 | 226.147 | 100.796 | 25.5848 | 110.04 | 412.668 | 157.083 |
| Steady pull or winch tension, N | 154.42 | 385.509 | 189.987 | 165.547 | 249.907 | 111.356 | 28.2248 | 112.68 | 412.668 | 157.083 |
| With 1.5 margin, N | 231.63 | 578.263 | 284.981 | 248.32 | 374.86 | 167.033 | 42.3372 | 169.019 | n/a | n/a |
| Available (thrust, or tether SWL), N | 306.397 | 196.3 | 196.3 | 196.3 | 196.3 | 196.3 | 196.3 | 196.3 | 4450 | 4450 |
| Result | Rev B basis | FAIL | FAIL | FAIL | FAIL | PASS | PASS | PASS | PASS | PASS |
| How far does the issued design get? (T-20S outbound at 0.30 m/s) |   |   |   |   |   |   |   |   |   |   |
| Distance along run where the 1.5 margin is lost, ft | 5092.34 | Margin is lost on the straight between PI-1 and PI-2 |   |   |   |   |   |   |   |   |
| Pull on reaching PI-2, N | 174.064 |   |   |   |   |   |   |   |   |   |
| Pull on leaving PI-2, N | 218.552 |   |   |   |   |   |   |   |   |   |
| Thrust available, N | 196.3 |   |   |   |   |   |   |   |   |   |
| Where it stalls | in the second bend, PI-2 | No margin at all. Pull exceeds the thrust the tether can power |   |   |   |   |   |   |   |   |
| Distance from gate shaft to PI-2, ft | 7250 |   |   |   |   |   |   |   |   |   |
| Short of the rock trap by, ft | 3750 |   |   |   |   |   |   |   |   |   |
| Breakaway pull to restart T-20S at rock trap, N | 223.431 | Above the thrust available, so the issued vehicle could not restart if it stopped there |   |   |   |   |   |   |   |   |
| Same for T-23F delivered 0.40 kg/100 m heavy, N | 114.679 | Below the thrust available |   |   |   |   |   |   |   |   |

**Sheet: 4 Speed limits**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |   |
|---|---|---|---|---|---|
| Sheet 4: Thrust needed against speed, and the fastest allowable outbound speed |   |   |   |   |   |
| Outbound pull is proportional to the per-metre load, so the route reduces to one "effective length": each straight multiplied by the bends between it and the vehicle. |   |   |   |   |   |
| Quantity | T-20S | T-23F | T-26F | Unit |   |
| Weight in fresh water, N/m | 0.0769 | 0.0002 | -0.0003 | N/m |   |
| Effective length | 5507.42 | 5507.42 | 5507.42 | m |   |
| Friction part of pull | 165.547 | 0.5146 | 0.6156 | N |   |
| Speed-squared part, tether | 2180.02 | 2507.03 | 2834.03 | N per (m/s)2 |   |
| Speed-squared part, vehicle | 264 | 264 | 264 | N per (m/s)2 |   |
| Available thrust at rock trap | 196.3 | 196.3 | 289.597 | N |   |
| Allowable steady pull (available / 1.5) | 130.867 | 130.867 | 193.065 | N |   |
| Fastest outbound speed that meets EP-07 | none | 0.2169 | 0.2492 | m/s |   |
| Heaviest T-23F that still passes at survey speed, kg per 100 m in water |   | 0.4886 |   | kg/100 m | Acceptance limit set at 0.40, heavy or light. Halibut Creek tether came 0.19 over nominal. |
| Speed, m/s | T-20S needed with margin, N | T-23F needed with margin, N | T-26F needed with margin, N | Available, T-20S and T-23F, N |   |
| 0 | 248.32 | 0.7719 | 0.9235 | 196.3 |   |
| 0.05 | 257.485 | 11.1632 | 12.5411 | 196.3 |   |
| 0.1 | 284.981 | 42.3372 | 47.3939 | 196.3 |   |
| 0.15 | 330.806 | 94.294 | 105.482 | 196.3 |   |
| 0.2 | 394.962 | 167.033 | 186.805 | 196.3 |   |
| 0.25 | 477.447 | 260.555 | 291.364 | 196.3 |   |
| 0.3 | 578.263 | 374.86 | 419.157 | 196.3 |   |
| 0.35 | 697.409 | 509.948 | 570.186 | 196.3 |   |
| 0.4 | 834.886 | 665.818 | 744.45 | 196.3 |   |

(1 chart on this sheet)

**Sheet: 5 Power**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |   |
|---|---|---|---|---|---|
| Sheet 5: Power through the tether |   |   |   |   |   |
| The converter draws constant power, so line current is vehicle power divided by the voltage AT THE VEHICLE, not at the supply. Solving V x (Vs - V) / R = P gives a real answer only up to P = Vs^2 / 4R. All 3,650 m of tether carries the current whether paid out or not. |   |   |   |   |   |
| A. What thrust can the tether power at the rock trap? |   |   |   |   |   |
| Quantity | T-20S at 800 V | T-23F at 800 V | T-26F at 800 V | T-20S at 1,000 V | Note |
| Conductor resistance at 20 C, ohm/km | 21.4 | 21.4 | 13.5 | 21.4 |   |
| Loop resistance, ohm | 78.11 | 78.11 | 49.275 | 78.11 | out and back, two conductors per leg |
| Supply voltage, V | 800 | 800 | 800 | 1000 |   |
| Theoretical maximum power at vehicle, W | 2048.39 | 2048.39 | 3247.08 | 3200.61 | reached at half the supply voltage |
| Voltage at vehicle for best usable power, V | 420 | 420 | 420 | 500 | converter minimum is 420 V |
| Power at vehicle at that voltage, W | 2043.27 | 2043.27 | 3238.97 | 3200.61 |   |
| Line current, A | 4.8649 | 4.8649 | 7.7118 | 6.4012 |   |
| Power at 300 V bus after converter, W | 1838.95 | 1838.95 | 2915.07 | 2880.55 | limited by converter rating |
| Left for thrusters after hotel load, W | 1358.95 | 1358.95 | 2435.07 | 2400.55 |   |
| Used by thrusters (limited to drive rating), W | 1358.95 | 1358.95 | 2435.07 | 2400.55 |   |
| Voltage at vehicle with no load, V | 800 | 800 | 800 | 1000 | no current, no drop |
| Converter absolute maximum, V | 850 | 850 | 850 | 850 |   |
| Converter survives no-load voltage | PASS | PASS | PASS | FAIL | 1,000 V would damage the converter |
| THRUST AVAILABLE AT ROCK TRAP, N | 196.3 | 196.3 | 289.597 | 286.854 | TR-2609 fit |
| Allowable steady pull (available / 1.5), N | 130.867 | 130.867 | 193.065 | 191.236 | EP-07 section 5 |
| B. Can each operating point be reached? |   |   |   |   |   |
| Quantity | Rev B load as issued | T-20S, 0.10 m/s | T-23F, 0.10 m/s SUPPORTED | T-23F, 0.20 m/s | Note |
| Thrust with margin, N | 231.63 | 284.981 | 42.3372 | 167.033 | Sheet 3 |
| Thruster bus power, W | 1741.86 | 2377.08 | 136.114 | 1066.66 | inverse of TR-2609 fit. Extrapolated below 250 W |
| Power at vehicle, W | 2468.73 | 3174.53 | 684.572 | 1718.51 |   |
| Loop resistance, ohm | 78.11 | 78.11 | 78.11 | 78.11 | 18 AWG in both tethers |
| Discriminant, Vs^2 - 4RP | -131330 | -351850 | 426112 | 103069 | negative = no operating point exists |
| Voltage at vehicle, V | none | none | 726.386 | 560.522 |   |
| Line current, A | none | none | 0.9424 | 3.0659 |   |
| Result | FAIL, voltage collapses | FAIL, voltage collapses | PASS | PASS |   |
| Rev B method: current = P / Vs, A | 3.0859 | 3.9682 | 0.8557 | 2.1481 | shown for comparison only |
| Rev B method: voltage at vehicle, V | 558.959 | 490.047 | 733.16 | 632.209 | 559 V on Rev B Sheet 3. Not physical |
| C. Other points |   |   |   |   |   |
| Thrust if the converter delivers its full 3,000 W, N | 296.292 |   |   |   | Rev B claims 306 N at 2,650 W. 2,650 + 480 = 3,130 W is over the converter rating even with no tether |
| Lower supply setting that gives headroom, V | 750 |   |   |   | Trial value |
| Thrust available at that setting, N | 172.246 |   |   |   | Well above the supported need, so the supply can be set below the 800 V converter limit |
| Converter load in supported plan, share of rating | 0.2054 |   |   |   | Just under the 25 per cent where 0.90 efficiency is stated. Effect is negligible |

**Sheet: 6 Winch and tether**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |
|---|---|---|---|---|
| Sheet 6: Drum capacity, tether length, loads and handling |   |   |   |   |
| Drum capacity | T-20S | T-23F | T-26F | Note |
| Standard drum, quoted for 20 mm tether, m | 3800 |   |   | BW-3317, 50 mm freeboard |
| Wide drum (option WD), quoted for 20 mm tether, m | 5150 |   |   | BW-3317 |
| Standard drum capacity, scaled by area, m | 3800 | 2873.35 | 2248.52 | capacity varies as 1 / diameter squared |
| Wide drum capacity, scaled by area, m | 5150 | 3894.14 | 3047.34 |   |
| Length that may be delivered, m | 3686.5 | 3686.5 | 3686.5 | Q-61408: up to 1 per cent over, no charge |
| Standard drum | PASS | FAIL | FAIL |   |
| Wide drum | PASS | PASS | FAIL |   |
| Cross-check by layers and wraps, standard drum, m | 3800 | 2820.5 | 2085.29 | 300 mm build, 900 mm core, calibrated to the quoted 3,800 m |
| Cross-check by layers and wraps, wide drum, m | 5157.14 | 3854.69 | 2872.19 |   |
| Tether length | Value | Unit |   | Note |
| Winch to shaft | 12 | m |   | DR-2631 4.2 |
| Shaft, deck El. 1,210 to invert El. 1,010 | 60.96 | m |   | PF-C-202 |
| Tunnel | 3352.8 | m |   | Sheet 1 |
| Five per cent spare | 171.288 | m |   | DR-2631 4.2 |
| Twelve dead wraps | 34.7963 | m |   | on 900 mm core |
| Needed | 3631.84 | m |   |   |
| Ordered | 3650 | m |   |   |
| Result | PASS |   |   |   |
| Loads and handling, T-23F with wide drum | Value | Limit | Result | Note |
| Recovery tension, dead vehicle at rock trap, 0.40 m/s, N | 412.668 | 4450 | PASS | Tether safe working load. EP-07 section 5 |
| Winch line pull, first layer, N | 8800 | 4450 | FAIL unless limited | The winch can overload the tether unless its torque limit is set |
| Highest torque setting that protects the tether | 0.5057 |   |   | Set never above 50 per cent |
| Line pull at 15 per cent torque setting, first layer, N | 1320 |   |   | Suggested working setting: above recovery tension, far below SWL |
| Drum core against T-23F minimum bend, mm | 900 | 800 | PASS |   |
| Winch plus tether mass, kg | 3221.74 | 4535.93 | PASS | Gatehouse hoist, 5 short tons |
| Winch width through 10 ft door, m | 2.75 | 3.048 | PASS | 1.95 m side faces the hoist |
| Tether mass for air freight, kg | 1531.74 | 2000 | PASS | Limit is GROSS. Reel and packing must be under the difference. Confirm with Narragansett |

**Sheet: 7 Depth**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |
|---|---|---|---|---|
| Sheet 7: Static head and depth rating |   |   |   |   |
| Quantity | Rev B pool | Expected 22 Sept | At spillway crest | Note |
| Lake level, ft El. | 1180 | 1196 | 1197 | Rev B used normal maximum pool. KMEC is holding water at about El. 1,196 |
| Invert at rock trap, ft El. | 982.5 | 982.5 | 982.5 | PF-C-201 |
| Static head, m | 60.198 | 65.0748 | 65.3796 | valve closed, so no transient head |
| Head x 1.10, m | 66.2178 | 71.5823 | 71.9176 | EP-07 section 5 |
| T-23F (and T-26F) rating, m | 75 | 75 | 75 | Q-61408 |
| T-23F result | PASS | PASS | PASS |   |
| Vehicle and housings rating, m | 300 | 300 | 300 | TR-2609 |
| Vehicle result | PASS | PASS | PASS |   |
| Highest lake level at which T-23F meets the criterion, ft El. | 1206.19 |   |   | Stop-work level. About 9 ft above the spillway crest |

**Sheet: 8 Time and duty**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |   |
|---|---|---|---|---|---|
| Sheet 8: Time in the window and crew duty |   |   |   |   |   |
| Fixed step times are the originators' (L. Weaver) and are accepted. Cases differ only in which leg carries the sonar and at what speed. |   |   |   |   |   |
| Step, hours | Rev B as issued | T-23F, sonar on return | SUPPORTED: T-23F, sonar outbound | Fallback: survey at 0.095 m/s | Note |
| Outbound speed, m/s | 0.3 | 0.2 | 0.1 | 0.095 |   |
| Return speed, m/s | 0.1 | 0.1 | 0.4 | 0.4 |   |
| Rig, launch, shaft descent | 1.5 | 1.5 | 1.5 | 1.5 |   |
| Instrument checks at shaft bottom | 0.75 | 0.75 | 0.75 | 0.75 |   |
| Outbound | 3.1044 | 4.6567 | 9.3133 | 9.8035 |   |
| Rock trap inspection | 0.75 | 0.75 | 0.75 | 0.75 | KMEC-ROV-014 4.4 minimum is 45 minutes |
| Return | 9.3133 | 9.3133 | 2.3283 | 2.3283 |   |
| Shaft ascent and recovery | 1 | 1 | 1 | 1 |   |
| Clear equipment from shaft | 1.5 | 1.5 | 1.5 | 1.5 |   |
| Planned total | 17.9178 | 19.47 | 17.1417 | 17.6318 |   |
| With 15 per cent allowance | 20.6054 | 22.3905 | 19.7129 | 20.2766 | EP-07 section 5 |
| Window | 21 | 21 | 21 | 21 | KMEC-ROV-014 6.1 |
| Spare after allowance | 0.3946 | -1.3905 | 1.2871 | 0.7234 |   |
| Result on time only | PASS | FAIL | PASS | PASS | Rev B passes on time but cannot reach the rock trap (Sheet 3) |
| Extension hours needed | 0 | 2 | 0 | 0 | KMEC-ROV-014 6.2, up to six, request by 1 September |
| Extension cost, direct | 0 | 19600 | 0 | 0 | \$9,800 per hour or part |
| Crew duty, supported plan (clock from 05:00 on 22 September) |   |   |   |   |   |
| Milestone | Planned | With 15 per cent |   |   | Note |
| Clearance released | 05:00 | 05:00 |   |   |   |
| At shaft bottom, start checks | 06:30 | 06:44 |   |   |   |
| Leave shaft bottom, survey starts | 07:15 | 07:35 |   |   |   |
| Arrive rock trap | 16:34 | 18:18 |   |   |   |
| Leave rock trap | 17:19 | 19:10 |   |   |   |
| Back at shaft bottom | 19:39 | 21:50 |   |   |   |
| Vehicle on deck | 20:39 | 22:59 |   |   |   |
| Shaft clear | 22:09 | 00:43 |   |   | Window closes 02:00 on 23 September |
| Latest time to leave rock trap and still clear by 02:00 | 20:25 |   |   |   | Keeps 15 per cent on the steps that remain. Rounded down to 5 minutes |
| Duty check | Hours | Result |   |   | Note |
| Duty if one crew works Rev B plan, planned, h | 17.9178 | FAIL |   |   | FAIL against 14 h. Rev B and EST-2631 have one crew |
| Duty if one crew works supported plan, planned, h | 17.1417 | FAIL |   |   | Also over 14 h. Two crews needed in either case |
| Crew A: on 05:00, off 15:30, h | 10.5 | PASS |   |   | 30 min handover in the steady outbound run. 10 h rig-up on 21 Sept keeps any 24 h period under 14 h if it ends by 17:00 |
| Crew B: on 15:00, shaft clear by 02:00, h | 11 | PASS |   |   | Leaves 3 h for load-out before 14 h |
| Worst 24 h for Crew A, h | 12 | PASS |   |   | Rig-up 07:00 to 17:00 on 21 Sept plus the hours from 05:00 that fall in the same 24 h. 12 h for any start between 07:00 and 15:30 |

**Sheet: 9 Sonar**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |
|---|---|---|---|
| Sheet 9: Sonar speed of sound, profile spacing and accuracy |   |   |   |
| Speed of sound | Value | Unit | Basis |
| Head setting in Rev B | 1500 | m/s | CALC-2631-01 Sheet 7 |
| Fresh water at 4 C | 1421.63 | m/s | General engineering data: Marczak (1997) pure-water fit, first terms. Dissolved solids under 60 mg/L have no effect |
| Added for depth | 1.0607 | m/s | General engineering data, 0.0163 m/s per metre |
| Correct head setting | 1423 | m/s |   |
| Range reads long by | 0.0541 |   | Sonar multiplies travel time by the set speed |
| Nominal tunnel radius | 1371.6 | mm | PF-C-202 |
| Radius error if left at default | 74.2187 | mm |   |
| Same, in inches | 2.922 | in | Would be reported as uniform lining loss |
| Limit | 25.4 | mm | KMEC-ROV-014 4.3 |
| Default setting | FAIL |   |   |
| Error left after setting, for 2 F change in water temperature | 4.8996 | mm | KMEC email: moves by less than 2 F |
| Profile spacing | Value | Unit | Basis |
| Supplier time per profile | 1.5 | s | CALC-2631-01 Sheet 6: 1 degree step, 3 m range |
| Spacing at survey speed, supplier figure | 150 | mm |   |
| Limit, 6 in | 152.4 | mm | KMEC-ROV-014 4.2 |
| Result on supplier figure | PASS |   | Only 1.6 per cent in hand on speed |
| Travel time alone, 360 pings, 3 m, at 1,500 m/s | 1.44 | s | Leaves about 0.06 s for processing in the 1.5 s |
| Processing time inferred | 0.06 | s | Reviewer inference. Supplier to confirm |
| Time per profile in 4 C water, 3 m range | 1.5779 | s |   |
| Spacing at survey speed | 157.792 | mm |   |
| Result, 3 m range | FAIL |   | So range must be shortened or speed cut |
| Range setting recommended | 2.5 | m | Wall is 1.37 m from the axis. 2.5 m allows the vehicle to be 1.1 m off axis |
| Time per profile in 4 C water at that range | 1.3249 | s |   |
| Spacing at survey speed | 132.493 | mm |   |
| Result, 2.5 m range | PASS |   |   |
| Fastest speed at that range | 0.115 | m/s | About 15 per cent above plan |
| Fallback: spacing at 0.095 m/s and 3 m range | 149.902 | mm | Use if the supplier cannot confirm 2.5 m. Time is on Sheet 8 |
| Result, fallback | PASS |   |   |
| Error budget at 95 per cent confidence | Value | Unit | Basis |
| Rev B root sum square | 14.1067 | mm | CALC-2631-01 Sheet 7. Confidence level not stated |
| With residual sound speed error added | 14.9334 | mm |   |
| If those are one-sigma values, error at 95 per cent | 29.2694 | mm | Normal distribution |
| Result if one-sigma | FAIL |   | If they are already 95 per cent values the budget passes. To be shown |
| One-sigma error the wet test must show | 12.9592 | mm | Known-diameter target in the tank |

**Sheet: 10 Cost**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 10: Cost estimate for the supported configuration |   |   |   |   |   |   |   |   |   |   |
| EP-07 section 6 basis: direct cost plus 12 per cent contingency. Cancellation charges are direct cost. Rates and quotations are those in EST-2631 Rev 1, Q-61408 and BW-3317. Shaded lines are changed. |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Rev 1 qty | Unit | Rev 1 rate | Rev 1 amount | New qty | New rate | Supported amount | Change | Basis |
| 1 | Engineering |   |   |   |   |   |   |   |   |   |
| 1.1 | Mechanical and systems engineering | 320 | h | 128 | 40960 | 320 | 128 | 40960 | 0 | Unchanged. Rev C rework assumed inside these hours |
| 1.2 | Electrical engineering | 180 | h | 124 | 22320 | 180 | 124 | 22320 | 0 |   |
| 1.3 | Drafting | 90 | h | 92 | 8280 | 90 | 92 | 8280 | 0 |   |
| 1.4 | Independent review and release | 40 | h | 128 | 5120 | 40 | 128 | 5120 | 0 | Assumed to cover the second review |
| 2 | Purchased equipment |   |   |   |   |   |   |   |   |   |
| 2.1 | Tether T-20S, 3,650 m | 3650 | m | 27.4 | 100010 | 0 | 27.4 | 0 | -100010 | Cancelled, PO 26-0894 |
| 2.1a | Tether T-23F, 3,650 m | 0 | m | 34.8 | 0 | 3650 | 34.8 | 127020 | 127020 | Q-61408 item 2. Price confirmed to 31 July |
| 2.1b | Restocking charge on PO 26-0894, 15 per cent | 0 | lot | 15001.5 | 0 | 1 | 15001.5 | 15001.5 | 15001.5 | Narragansett email 10 July, if changed by 3:00 pm 17 July |
| 2.2 | Tether termination kit | 2 | ea | 3150 | 6300 | 2 | 3150 | 6300 | 0 | Fits any T series |
| 2.3 | Winch BW-40E with standard drum and slip ring | 1 | ea | 68500 | 68500 | 1 | 68500 | 68500 | 0 | BW-3317 item 1 |
| 2.3a | Option WD, wide drum | 0 | ea | 18900 | 0 | 1 | 18900 | 18900 | 18900 | BW-3317 item 2, added to item 1 |
| 2.4 | Shaft-bottom sheave and frame | 1 | ea | 11200 | 11200 | 1 | 11200 | 11200 | 0 | Confirm 800 mm or larger |
| 2.5 | DC converter, 800 V input | 2 | ea | 6850 | 13700 | 2 | 6850 | 13700 | 0 |   |
| 2.6 | Surface power supply, 0 to 1,000 V | 1 | ea | 21400 | 21400 | 1 | 21400 | 21400 | 0 | Budget quote |
| 2.7 | Profiling sonar | 1 | ea | 38750 | 38750 | 1 | 38750 | 38750 | 0 |   |
| 2.8 | Fibre-optic gyro | 1 | ea | 46200 | 46200 | 1 | 46200 | 46200 | 0 |   |
| 2.9 | Fibre multiplexer pair | 1 | ea | 14300 | 14300 | 1 | 14300 | 14300 | 0 |   |
| 2.10 | Cameras and lights | 1 | lot | 9860 | 9860 | 1 | 9860 | 9860 | 0 |   |
| 2.11 | Pressure housings and connectors | 1 | lot | 12400 | 12400 | 1 | 12400 | 12400 | 0 |   |
| 3 | Shop and test |   |   |   |   |   |   |   |   |   |
| 3.1 | Shop labour, assembly | 420 | h | 98 | 41160 | 420 | 98 | 41160 | 0 |   |
| 3.2 | Wet test tank | 5 | day | 1450 | 7250 | 5 | 1450 | 7250 | 0 |   |
| 4 | Freight |   |   |   |   |   |   |   |   |   |
| 4.1 | Winch, Seattle to Anchorage, barge | 1 | lot | 4900 | 4900 | 1 | 4900 | 4900 | 0 | Wide drum is 0.5 m longer. Forwarder to confirm |
| 4.2 | Tether reel, ocean via Tacoma, 16 to 19 days | 1 | lot | 3650 | 3650 | 0 | 3650 | 0 | -3650 | Too slow for a September date |
| 4.2a | Tether reel, air, 3 to 4 days | 0 | lot | 11400 | 0 | 1 | 11400 | 11400 | 11400 | EST-2631 Basis note 6, up to 2,000 kg gross |
| 4.3 | Truck, Anchorage to site and return | 1 | lot | 5400 | 5400 | 1 | 5400 | 5400 | 0 |   |
| 5 | Field work |   |   |   |   |   |   |   |   |   |
| 5.1 | Travel, first crew of four, 8 h each way | 64 | h | 112 | 7168 | 64 | 112 | 7168 | 0 |   |
| 5.2 | Rig-up and rig-down, 4 people, 2 days at 10 h | 80 | h | 112 | 8960 | 80 | 112 | 8960 | 0 |   |
| 5.3 | Outage shift, first crew, 14 h | 56 | h | 148 | 8288 | 56 | 148 | 8288 | 0 |   |
| 5.4 | Per diem, first crew, 5 days | 20 | day | 285 | 5700 | 20 | 285 | 5700 | 0 |   |
| 5.5 | Generator, vehicles, consumables | 1 | lot | 9300 | 9300 | 1 | 9300 | 9300 | 0 |   |
| 5.6 | Second crew: travel | 0 | h | 112 | 0 | 64 | 112 | 7168 | 7168 | Same allowance as item 5.1 |
| 5.7 | Second crew: outage shift, 14 h | 0 | h | 148 | 0 | 56 | 148 | 8288 | 8288 | Same as item 5.3. Hours after 02:00 cover load-out |
| 5.8 | Second crew: per diem, 5 days | 0 | day | 285 | 0 | 20 | 285 | 5700 | 5700 | Same as item 5.4 |
| 6 | Reporting |   |   |   |   |   |   |   |   |   |
| 6.1 | Data processing and final report | 120 | h | 118 | 14160 | 120 | 118 | 14160 | 0 |   |
|   | Direct cost |   |   |   | 535236 |   |   | 625054 | 89817.5 |   |
|   | Contingency rate |   |   |   | 0.12 |   |   | 0.12 |   | EP-07 section 6 |
|   | Contingency |   |   |   | 64228.3 |   |   | 75006.4 | 10778.1 |   |
|   | Total estimate |   |   |   | 599464 |   |   | 700060 | 100596 | Rev 1 total agrees with EST-2631, \$599,464.32 |
|   | AFE 26-117 approved |   |   |   | 655000 |   |   | 655000 | 0 |   |
|   | Remaining under AFE (negative = supplement needed) |   |   |   | 55535.7 |   |   | -45059.9 | -100596 |   |
| What if |   |   |   |   |   |   |   |   |   |   |
|   | Supplement needed |   |   |   |   |   |   | 45059.9 |   | To the President, EP-07 section 6 |
|   | T-20S charge avoided by acting before 3:00 pm on 17 July, direct |   |   |   |   |   |   | 85008.5 |   | After extrusion starts the order is payable in full |
|   | Total if the deadline is missed and T-23F is bought as well |   |   |   |   |   |   | 795269 |   | The September date would also be lost, or nearly so |
|   | Cost of stopping: cancel T-20S only, direct |   |   |   |   |   |   | 15001.5 |   | Same charge as changing. Excludes costs already spent |
|   | Cancel T-20S only, with 12 per cent contingency |   |   |   |   |   |   | 16801.7 |   |   |
|   | Option not taken: T-23F with sonar on return, two extension hours, total |   |   |   |   |   |   | 722012 |   | Adds cost and removes nothing |
|   | One extension hour as insurance, with contingency |   |   |   |   |   |   | 10976 |   | Not in estimate. KMEC must have the request by 1 September |

**Sheet: 11 Schedule**

| Review of DRR-2631-02, Placer Fork ROV package |   |   |   |
|---|---|---|---|
| Sheet 11: Dates for the supported configuration |   |   |   |
| Milestone | Date | Day | Basis |
| Signed tether change order at Narragansett | 2026-07-17 | Fri | By 3:00 pm Alaska time. Extrusion of T-20S starts 20 July |
| Winch order with option WD | 2026-07-17 | Fri | Drum choice must be fixed by 24 July. Order the same day as the tether |
| Rev C package resubmitted | 2026-07-24 | Fri | Proposed by reviewer |
| Second review complete, release if class A items are closed | 2026-07-29 | Wed | Proposed by reviewer |
| T-23F ex works, Rhode Island | 2026-09-04 | Fri | Q-61408: 7 weeks from signed change order |
| T-23F at Anchorage by air, latest | 2026-09-08 | Tue | 3 to 4 days door to door. Labor Day is 7 September. Book ahead |
| T-23F on dock, latest allowed | 2026-09-09 | Wed | DR-2631 section 9 |
| T-23F by ocean, earliest | 2026-09-20 | Sun | 16 to 19 days. Misses the need date |
| Winch ex works Seattle | 2026-08-21 | Fri | BW-3317: 5 weeks |
| Winch at Anchorage, latest | 2026-08-31 | Mon | Barge 7 to 10 days. DR-2631 allowed 4 September |
| Winch at Anchorage if drum is fixed only on 24 July | 2026-09-07 | Mon | Still before spooling on 10 September |
| Last day to ask KMEC for extension hours | 2026-09-01 | Tue | KMEC-ROV-014 6.2. Not needed in this plan |
| Operating plan to KMEC | 2026-09-08 | Tue | KMEC-ROV-014 8.1. Falls before the wet test |
| Spool, terminate and wet test, start | 2026-09-10 | Thu | DR-2631 section 9 |
| Wet test ends | 2026-09-16 | Wed | Five working days |
| Equipment list to KMEC | 2026-09-15 | Tue | KMEC-ROV-014 8.1 |
| Truck to site | 2026-09-18 | Fri | DR-2631 section 9. 17 September is spare |
| Rig at gatehouse, two days from | 2026-09-20 | Sun | DR-2631 section 9 |
| Outage starts 05:00 | 2026-09-22 | Tue | KMEC-ROV-014 6.1 |
| Shaft clear by 02:00 | 2026-09-23 | Wed | KMEC-ROV-014 6.1 |
| Draft report | 2026-10-23 | Fri | 30 days after the outage |
| T-26F ex works, if chosen | 2026-10-23 | Fri | 14 weeks. After the outage |
| Float, tether arrival to latest dock date, calendar days | 1 |   | One day, plus the spare day on 17 September |
| Tether by air | PASS |   |   |
| Tether by ocean | FAIL |   |   |
| T-26F before outage | FAIL |   |   |

… (3 more sheets in the original file: 12 Options, 13 Comment register, 14 Checked and accepted)
