# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VA-640\_filter\_wheel\_drive\_design.xlsx

[Open the file](output/VA-640_filter_wheel_drive_design.xlsx) · Excel workbook, 199 KB

**Sheet: Design**

| VA-640 filter wheel drive: chosen design |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Built to 640-2210 Rev B and 640-2200 Rev C. April 2026. Blue cells are the choices, and every check follows them. Written notes describe the design as issued. |   |   |   |   |   |   |   |
| If you change the pinion, also retype the center distance: 50 + (teeth - 20)/4 + 0.05 mm. To keep the same move time, multiply speed and acceleration by 20/teeth. |   |   |   |   |   |   |   |
| Gear center distance for the fixture (TF-121): |   |   | 50.05 mm ± 0.03 |   |   |   |   |
|   | Item | Choice | Unit | Why |   |   |   |
|   | Motor | H20-33-060 |   | Only approved motor that fits, has the torque at speed, and holds the wheel with no current |   |   |   |
|   | Pinion | DS-050-20-A |   | 20 teeth, acetal, runs dry. 9 : 1 ratio, exactly 360 full steps per position |   |   |   |
|   | Sensors, INDEX and HOME | HS-21U | 2 per drive | Hall switch, no light, 3.3 V, ignores the north field of the neighboring magnets |   |   |   |
|   | Magnets | NM-3020-42 | 6 per drive | Ø3 x 2, fills the pocket flush. South face out, toward the lens. Five at R37, one at R31 |   |   |   |
|   | Gear center distance | 50.05 | mm | 0.05 mm wider than standard, so the acetal pinion stays free at +60 °C |   |   |   |
|   | Coil current while moving | 0.6 | A rms | Rated current. Zero between changes |   |   |   |
|   | Speed | 54000 | microsteps/s | 3,375 full steps/s, 75% of the driver limit |   |   |   |
|   | Acceleration and deceleration | 540000 | microsteps/s² | 0.100 s ramp |   |   |   |
|   | Pinion on the shaft: front face 6.0 mm from the motor face, bonded with SC-38. Motor leads to J7: black 1, green 2, red 3, blue 4. |   |   |   |   |   |   |
| Check against R1 to R13 |   |   |   |   |   |   | All 13 pass on paper. R5 and R6 depend on open point 2, R8 on open point 1 |
| Req. | What is checked | Limit | Result | Unit | Headroom | Status | How it was found |
| R1 | Longest move, positions (either way, shorter path) | 2 of 5 | 2 | positions |   | PASS | All 20 from/to pairs are on the Firmware tab. Order follows 640-2230. |
| R2 | Change time, two positions | ≤ 0.40 | 0.3933 | s | 0.0167 | PASS | 0.313 s move + 0.080 s fixed shares. A one-position change takes 0.287 s. Calculations 5. |
| R3 | Pull-out torque margin, worst speed | ≥ 2.0 | 2.8739 | x | 0.4369 | PASS | At peak speed, 10.8 V, -20 °C with 7.92 mN·m friction. At +60 °C, with the 8 % loss, it is 3.45. Calculations 6. |
|   | Driver speed limit (section 3) | ≤ 4,500 | 3375 | full steps/s | 0.25 | PASS | Coil current 0.60 A is also inside the driver range and the motor rating. |
| R4 | Hold with coils off, 6 g | ≥ 1.5 | 1.8569 | x | 0.238 | PASS | Minimum detent 1.8 mN·m, worst filter masses, no credit for friction or mesh. Calculations 7. |
| R5 | Centering, worst-case sum | ≤ 0.25 | 0.2286 | mm | 0.0854 | PASS if point 2 is agreed | All section 4 terms, index rounding is zero. Needs the stored rotor phase (open point 2). One step off would make it 0.326 mm. Calculations 8 and 14. |
| R6 | Repeatability, either side | ≤ 0.10 | 0.0798 | mm | 0.2022 | PASS if point 2 is agreed | Half the maximum backlash + step accuracy + bearing play. Needs open point 2 too: one step off would make it 0.178 mm. Calculations 8 and 14. |
| R7 | Rail current at 10.8 V | ≤ 0.50 | 0.4231 | A | 0.1538 | PASS | Section 4 method. With the winding at +60 °C it is 0.48 A. Calculations 9. |
|   | Energy per change | ≤ 2.5 | 1.7973 | J | 0.2811 | PASS | Current counted for the full change time. |
| R8 | Motor length (width 20.0 in 23.0) | ≤ 35.0 | 33 | mm | 0.0571 | PASS if point 1 is cleared | Shaft, bore and the 16.0 mm hole pattern match. The opening in the plate still has to be cleared for the motor boss, open point 1. |
| R9 | INDEX field, pocket on axis | ≥ 17 mT | 87.8129 | mT | 4.1655 | PASS | Weakest case: 1.8 mm gap, +60 °C, all position errors. HOME at POS 1 is equally strong. |
|   | INDEX field, pocket 3.0 mm off | &lt; 8 mT | 2.4867 | mT | 0.6892 | PASS | Strongest case: -20 °C, all position errors. Below 8 mT the switch must read false. |
|   | HOME at POS 2 to 5: field from nearest magnets | &lt; 8 mT | -4.5 | mT |   | PASS | Negative = north pole, which HS-21U ignores. The only south magnet at R31 is at POS 1. |
|   | Homing from any angle | ≤ 3.0 | 1.7068 | s | 0.4311 | PASS | Almost a full turn, then a slow second pass over the edge. Calculations 11, steps on the Firmware tab. |
| R10 | Parts that emit light or need oil | 0 | 0 | parts |   | PASS | Hall sensors only. Acetal runs dry on the hard-anodized aluminum rim. |
| R11 | Motor running hours in 10 years | ≤ 10,000 | 457.78 | h | 0.9542 | PASS | 5.26 million changes. Pinion tooth load is 5% of its limit, but see open point 4 on wear. |
| R12 | Parts cost per drive, 25-piece prices | ≤ 55.00 | 44.47 | USD | 0.1915 | PASS | Parts list tab. Includes six magnets at the pack price. |
| R13 | Longest lead time | ≤ 4 | 1 | weeks | 0.75 | PASS | Stock covers the order on every line. |
| Open points to settle before the build |   |   |   |   |   |   |   |
| 1 | Plate opening | The motor has a Ø16 x 1.5 mm pilot boss on its face. 640-2200 draws the plate opening at about 5 x 9 mm, without a dimension. If plate 640-2203 is really cut that way, the motor cannot sit flush and the pinion cannot pass through, so R8 is not met. It needs a clearance hole over Ø16 at 50.05 mm. … |   |   |   |   |   |
| 2 | Second home number | Firmware should store the rotor phase (0 to 3) beside the home offset. 640-2210 section 3 allows one number only. Without it, homing can land one full step (0.098 mm) off on some cameras. Centering would then be 0.326 mm (R5 limit 0.25) and repeatability 0.178 mm (R6 limit 0.10). See Firmware, … |   |   |   |   |   |
| 3 | Centering reserve | R5 passes by 0.021 mm. Counting gear runout as position error and cold shrinkage as well brings the sum to 0.248 mm. So the home offset should be set by looking at all five pockets, not only POS 1. |   |   |   |   |   |
| 4 | Pinion wear | There is no wear data for dry acetal in the files, only a load limit. The load is light, but a life run on one of the spare drives would prove the 10 years. |   |   |   |   |   |
| 5 | Motor screws | M2 x 5 through the 2.5 mm plate leaves 2.5 mm, and the motor holes are only promised 2.5 mm deep. Please check on the first motor that the screws clamp before they touch bottom. |   |   |   |   |   |
| 6 | Motor leads | They leave the motor sideways, with 1.5 mm to the edge of the 23.0 mm envelope. Bend them flat along the body. |   |   |   |   |   |
| Where to look |   |   |   |   |   |   |   |
|   | Firmware | Tyler: constants, signed moves, J7 wiring, homing |   |   |   |   |   |
|   | Parts list | Donna: quantities, prices, lead times |   |   |   |   |   |
|   | Why this choice | Motor and tooth count against the alternatives |   |   |   |   |   |
|   | Calculations | Every number above, step by step |   |   |   |   |   |
|   | Inputs, Catalog, Friction | Source data |   |   |   |   |   |

**Sheet: Firmware**

| Firmware settings, moves, homing and J7 wiring |   |   |   |   |   |
|---|---|---|---|---|---|
| Plus = wheel clockwise, seen from the lens side. 1 full step = 16 microsteps. Values are live from the Design tab. |   |   |   |   |   |
| 1. Constants |   |   |   |   |   |
| Setting | Value | Unit | Note |   |   |
| Coil current while moving | 0.6 | A rms / phase | Equals 0.85 A at the sine peak, if your driver register wants peak |   |   |
| Coil current at rest | 0 | A | Off after settle. Keep the microstep count while the coils are off |   |   |
| Speed | 54000 | microsteps/s | Equals 3,375 full steps/s. Driver limit is 4,500 |   |   |
| Acceleration = deceleration | 540000 | microsteps/s² | Ramp takes 0.100 s |   |   |
| One position (72°) | 5760 | microsteps | Equals 360 whole full steps. Nothing to round, no error builds up |   |   |
| One full wheel turn | 28800 | microsteps | Use it to wrap the position count |   |   |
| Change time, one position | 0.2867 | s | Includes wake 0.010, settle 0.040, confirm 0.030 |   |   |
| Change time, two positions | 0.3933 | s | Same. Limit is 0.400 |   |   |
| 2. Signed microsteps for every move |   |   |   |   |   |
| From \\ To | POS 1 | POS 2 | POS 3 | POS 4 | POS 5 |
| From POS 1 | 0 | -5760 | -11520 | 11520 | 5760 |
| From POS 2 | 5760 | 0 | -5760 | -11520 | 11520 |
| From POS 3 | 11520 | 5760 | 0 | -5760 | -11520 |
| From POS 4 | -11520 | 11520 | 5760 | 0 | -5760 |
| From POS 5 | -5760 | -11520 | 11520 | 5760 | 0 |
| POS 2 sits 72° clockwise of POS 1, so the wheel turns counterclockwise (minus) to bring it to the axis. No pair is ever more than two positions apart. |   |   |   |   |   |
| Rule in code:  d = (to - from + 5) mod 5;   steps = -d × 5,760 if d ≤ 2, else (5 - d) × 5,760. |   |   |   |   |   |
| The + 5 matters: in C, % keeps the minus sign. Without it, POS 5 to POS 1 would go the long way round and take 0.61 s. |   |   |   |   |   |
| 3. J7 wiring |   |   |   |   |   |
| J7 pin | Signal | Connect to | Wire | Note |   |
| 1 | MOT\_A+ | Motor A+ | Black | Motor leads 28 AWG, 150 mm |   |
| 2 | MOT\_A- | Motor A- | Green |   |   |
| 3 | MOT\_B+ | Motor B+ | Red | If the first-power test below runs backward, |   |
| 4 | MOT\_B- | Motor B- | Blue | swap Red and Blue, nothing else |   |
| 5 | 3V3\_SNS | Sensor board supply | board tail | Both sensors share it. 5.7 mA of 10 mA |   |
| 6 | GND | Sensor board ground | board tail | Tail wire colors are not in the files. Go by signal |   |
| 7 | SNS1 (INDEX) | R37 sensor output | board tail | Low = magnet present = true |   |
| 8 | SNS2 (HOME) | R31 sensor output | board tail | Low = magnet present = true |   |
| Why straight-through gives plus: counting up drives A leading B, so the shaft turns clockwise seen from its end. |   |   |   |   |   |
| The motor is on the lens side and its shaft points to the image sensor. From the lens side that same turn is counterclockwise. |   |   |   |   |   |
| The gear mesh reverses it once more, so the wheel turns clockwise from the lens side. That is plus. |   |   |   |   |   |
| First-power test: from POS 1, command +5,760. POS 5 must arrive at the axis. If POS 2 arrives, the motor wiring is reversed. |   |   |   |   |   |
| 4. Homing |   |   |   |   |   |
| Step | Speed (microsteps/s) | Accel (microsteps/s²) | Distance (microsteps) | Longest time (s) | What to do |
| 1  Energize | - | - | 0 | 0.05 | Set count to 0, current to 0.60 A, wait 0.050 s. The rotor may jump up to 2 full steps (0.2 mm at the filter). That is normal. |
| 2  Lock the rotor | 3200 | 320000 | 64 | 0.02 | One electrical cycle. The rotor now follows the count. Never reset the count after this: its phase matters in step 6. Then read HOME. If false go to step 3a, if true go to step 3b. |
| 3a  Search plus | 32000 | 320000 | 30400 | 0.95 | Run plus until HOME reads true, note the count, then stop. If HOME is not found within this distance, stop and report a fault. |
| stop | - | 320000 | 1600 | 0.1 | Overshoot is expected. The wheel stops past the HOME window. |
| 3b  If HOME was true | 3200 | 320000 | -1600 | - | Run minus until HOME reads false, note the count, then stop. Shorter than 3a, so not in the total time. |
| 4  Back off | 32000 | 320000 | -2080 | 0.1612 | Go to the noted count minus 480. HOME must read false here. (Distance shown is from the stop in 3a. After 3b it is about -480.) |
| 5  Slow edge | 3200 | 320000 | 960 | 0.3 | Run plus, read HOME at every microstep. Store the count where it turns true as c\_edge. Always take the edge in the plus direction, so backlash is on the same side. No edge within this distance = fault. |
| 6  Go to POS 1 | 54000 | 540000 | 416 | 0.0555 | Target T = 64 × ROUND((c\_edge + 16·K - 16·P) / 64) + 16·P. ROUND means to the nearest whole number, also for negative counts. Move to T. Distance shown is the expected one, each camera differs a little. |
| 7  Settle, confirm | - | - | 0 | 0.07 | Wait 0.040 s, coils off, then INDEX and HOME must both read true within 0.030 s. This is POS 1. |
| Longest case |   |   |   | 1.7068 | Limit 3.0 s (R9) |
| The two numbers stored per camera |   |   |   |   |   |
| K, home offset (full steps) | 26 | Set at build. Typically 22 to 28, and 19 to 31 with every tolerance at its worst. This is a guide, not a reject limit. Find the edge 10 times without resetting the count and average c\_edge. Then step in whole full steps until all five pockets look best centered, not only POS 1. POS 1 is then at … |   |   |   |
| P, rotor phase at POS 1 (0 to 3) | 1 | New, not in 640-2210 section 3. P = (T / 16) mod 4, always 0 to 3. T can be negative, so in C write ((T / 16) % 4 + 4) % 4. P is the same at all five pockets, because 5,760 is a whole number of 64-microstep cycles. |   |   |   |
| Example: c\_edge reads | 12345 | then T = 12,752. An edge 10 microsteps later gives 12,752, the same place. (K and P here are examples.) |   |   |   |
| Why P is needed: the HOME edge can drift ±0.050 mm (±7.4 microsteps) with temperature. With the offset alone, an edge close to a rounding point could flip and put every filter one full step (0.098 mm) off. |   |   |   |   |   |
| With P the answer can only be wrong if the edge moves 24 microsteps (0.16 mm), three times the drift. |   |   |   |   |   |
| 5. After every change |   |   |   |   |   |
| 1. Wake the driver at the count it stopped on (a multiple of 16), then move by the signed steps above. |   |   |   |   |   |
| 2. Wait 0.040 s after the last step, then set the current to zero. The wheel rests on a full step, held by the motor alone. |   |   |   |   |   |
| 3. INDEX must read true. HOME must read true at POS 1 and false at POS 2 to 5. If not, home again. A second miss in a row = fault. |   |   |   |   |   |
| 4. INDEX stays true until a pocket is about 2 mm off. It catches a wrong position, but not a small slip. Lost motor steps normally come in fours, which is 0.39 mm at the filter. |   |   |   |   |   |
| So a slip from 0.25 mm (the R5 limit) to about 2 mm gives off-center pictures with no fault. |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Parts list**

| Parts list and order quantities |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For 25 pilot cameras + 2 spare drives = 27 drives. Prices and lead times from the approved list of 2026-04-10, USD. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order date | 2026-04-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| Drives to build | 27 |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Vendor | Qty per drive | Qty needed | Sold in | Qty to order | Pieces ordered | Unit price (USD) | Order cost (USD) | Stock (units) | Stock OK | Lead time (weeks) | At dock by |
| H20-33-060 | Stepper motor, 20 mm square, 33 long, 0.60 A, 1.8° | Kestrel Small Motors | 1 | 27 | each | 27 | 27 | 29.9 | 807.3 | 72 | Yes | 1 | 2026-04-24 |
| DS-050-20-A | Pinion, 20 teeth, module 0.5, acetal, 4 mm bore | Dunmore Gear Stock | 1 | 27 | each | 27 | 27 | 6.4 | 172.8 | 118 | Yes | 1 | 2026-04-24 |
| HS-21U | Hall switch, SOT-23 (INDEX and HOME) | Westport Components | 2 | 54 | each | 54 | 54 | 0.62 | 33.48 | 2400 | Yes | 1 | 2026-04-24 |
| NM-3020-42 | Magnet Ø3 x 2, N42 (5 index + 1 home) | Westport Components | 6 | 162 | 50 / pack | 4 | 200 | 11 | 44 | 60 | Yes | 1 | 2026-04-24 |
| BD-640-2217 | Sensor board 640-2217, bare, with 120 mm leads | In house | 1 | 27 | each | 27 | 27 | 4.1 | 110.7 | 60 | Yes | 1 | 2026-04-24 |
| CN-125-08H | J7 mating housing, 8 way | Westport Components | 1 | 27 | each | 27 | 27 | 0.41 | 11.07 | 900 | Yes | 1 | 2026-04-24 |
| CN-125-T | Crimp contact for CN-125-08H | Westport Components | 8 | 216 | each | 216 | 216 | 0.06 | 12.96 | 12000 | Yes | 1 | 2026-04-24 |
| SK-M2x5-A2 | Screw M2 x 5, motor to plate | Shop | 4 | 108 | each | 108 | 108 | 0.11 | 11.88 | 2000 | Yes | 0 | 2026-04-17 |
| SK-M2x4-A2 | Screw M2 x 4, sensor board to plate | Shop | 2 | 54 | each | 54 | 54 | 0.09 | 4.86 | 1500 | Yes | 0 | 2026-04-17 |
| Order total |   |   |   |   |   |   |   |   | 1209.05 |   |   | 1 | 2026-04-24 |
| By vendor (the screws are shop stock, the sensor board is in house, so three outside orders): |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kestrel Small Motors |   | 807.3 |   |   |   |   |   |   |   |   |   |   |   |
| Dunmore Gear Stock |   | 172.8 |   |   |   |   |   |   |   |   |   |   |   |
| Westport Components |   | 101.51 |   |   |   |   |   |   |   |   |   |   |   |
| In house |   | 110.7 |   |   |   |   |   |   |   |   |   |   |   |
| Shop |   | 16.74 |   |   |   |   |   |   |   |   |   |   |   |
| Three outside orders together |   | 1081.61 |   |   |   |   |   |   |   |   |   |   |   |
| Cost per drive (R12) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Basis |   | Qty | Price (USD) | Cost (USD) |   |   |   |   |   |   |   |   |
| H20-33-060 | 25-piece price |   | 1 | 29.9 | 29.9 |   |   |   |   |   |   |   |   |
| DS-050-20-A | 25-piece price |   | 1 | 6.4 | 6.4 |   |   |   |   |   |   |   |   |
| HS-21U | 25-piece price |   | 2 | 0.62 | 1.24 |   |   |   |   |   |   |   |   |
| NM-3020-42 | Pack price / pieces per pack |   | 6 | 0.22 | 1.32 |   |   |   |   |   |   |   |   |
| BD-640-2217 | 25-piece price |   | 1 | 4.1 | 4.1 |   |   |   |   |   |   |   |   |
| CN-125-08H | 25-piece price |   | 1 | 0.41 | 0.41 |   |   |   |   |   |   |   |   |
| CN-125-T | 25-piece price |   | 8 | 0.06 | 0.48 |   |   |   |   |   |   |   |   |
| SK-M2x5-A2 | 25-piece price |   | 4 | 0.11 | 0.44 |   |   |   |   |   |   |   |   |
| SK-M2x4-A2 | 25-piece price |   | 2 | 0.09 | 0.18 |   |   |   |   |   |   |   |   |
| Cost per drive |   |   |   |   | 44.47 |   |   |   |   |   |   |   |   |
| With the four whole magnet packs charged to the drives |   |   |   |   | 44.7796 |   |   |   |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Magnets: 27 drives need 162. Three packs hold 150, so order four. 38 are left over. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From shop stock, nothing to order: retaining compound SC-38 (pinion to shaft), epoxy SC-12 (magnets). Please check both are in date. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crimp contacts are the exact count. If the bench usually loses a few to bad crimps, round up to 250 for about 2 USD more. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HS-21U ×2 are soldered to each sensor board in house. The board comes without them. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Why this choice**

| Why this motor and this tooth count |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Motor: H20-33-060. It is the only approved motor that fits the space and also has the torque at speed and the detent torque to hold the wheel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pinion: 20 teeth, acetal. With this motor, 16, 20 and 24 teeth meet every torque, hold and position limit. Homing rules out 16, and 20 keeps more reserve than 24. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 teeth has a little more hold and centering reserve. But one wheel turn is 562.5 motor cycles, so POS 1 comes back in a different rotor phase after each turn. Even with a stored phase, homing then tolerates only 8.0 microsteps of shift at the HOME edge, which can drift 9.2. It could land on the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 teeth gives 450 whole cycles per turn and 90 per position, so the rotor rests in the same phase at every pocket, every time. With that phase stored (Design, open point 2), homing tolerates 24 microsteps against a drift of 7.4. With the home offset alone, no tooth count homes safely. 20 teeth … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 teeth homes well too, but leaves only 3 % hold reserve and 4 % centering reserve. It goes over 0.25 mm once gear runout is counted as position error. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. The three tooth counts that meet the torque, hold and position limits, with H20-33-060 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   | Limit | 16 teeth | 20 teeth | 24 teeth |   |   |   |   |   |   |   |   |   |
| R3 torque margin (x) |   | ≥ 2.0 | 2.768 | 2.8739 | 2.9201 |   |   |   |   |   |   |   |   |   |
| R4 hold margin (x) |   | ≥ 1.5 | 2.3212 | 1.8569 | 1.5474 |   |   |   |   |   |   |   |   |   |
| R5 centering (mm) |   | ≤ 0.25 | 0.2179 | 0.2286 | 0.2394 |   |   |   |   |   |   |   |   |   |
| R5 with runout added |   | ≤ 0.25 | 0.2335 | 0.2442 | 0.255 | Extra check: gear eccentricity also moves the pocket. 24 teeth goes over. |   |   |   |   |   |   |   |   |
| R6 repeatability (mm) |   | ≤ 0.10 | 0.0788 | 0.0798 | 0.0808 |   |   |   |   |   |   |   |   |   |
| Peak speed (full steps/s) |   | ≤ 4,500 | 4218.75 | 3375 | 2812.5 |   |   |   |   |   |   |   |   |   |
| Homing reserve (µsteps) |   | &gt; 0 | -1.2413 | 16.607 | 17.8392 | With the rotor phase stored: edge shift that homing tolerates, less the ±0.050 mm drift. Calculations 14. |   |   |   |   |   |   |   |   |
| Motor cycles per position |   | whole | 112.5 | 90 | 75 | Whole number = same rotor phase at every pocket. 16 teeth alternates, and a full turn is 562.5 cycles. |   |   |   |   |   |   |   |   |
| Pinion load limit (N) |   | high | 6 | 8 | 8 |   |   |   |   |   |   |   |   |   |
| Pinion stock |   | ≥ 27 | 60 | 118 | 82 |   |   |   |   |   |   |   |   |   |
| Pinion price 25+ (USD) |   | low | 6.2 | 6.4 | 6.7 |   |   |   |   |   |   |   |   |   |
| Step 2. Motors against the space, the mounting and the driver |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor | Width (mm) | Length (mm) | Fits 23.0 x 35.0 | 4x M2 on 16 sq | Dry pinion for the shaft | Rated A ≤ 0.70 | Lead ≤ 4 weeks | Price 25+ | Result |   |   |   |   |   |
| KS15P-050 | 20 | 13.5 | yes | NO | NO | yes | yes | 7.1 | Out |   |   |   |   |   |
| KS20P-050 | 26 | 18.5 | NO | NO | yes | yes | yes | 9.2 | Out |   |   |   |   |   |
| H20-28-050 | 20 | 28 | yes | yes | yes | yes | yes | 27.8 | Go to step 4 |   |   |   |   |   |
| H20-33-020 | 20 | 33 | yes | yes | yes | yes | yes | 29.9 | Go to step 4 |   |   |   |   |   |
| H20-33-060 | 20 | 33 | yes | yes | yes | yes | yes | 29.9 | Go to step 4 |   |   |   |   |   |
| H20-42-080 | 20 | 42 | NO | yes | yes | NO | yes | 35.6 | Out |   |   |   |   |   |
| H28-32-067 | 28.2 | 32 | NO | NO | NO | yes | yes | 24.6 | Out |   |   |   |   |   |
| H20-33-060-PG5 | 20 | 54.5 | NO | yes | yes | yes | NO | 78.5 | Out |   |   |   |   |   |
| Step 3. Pinions that fit the 4 mm shaft |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pinion | Teeth | Stock | Lead (weeks) | Runs dry (R10) | Lead ≤ 4 weeks | C-C (mm) | C-C in slot | Steps per position | Whole steps | Result |   |   |   |   |
| DS-050-16-A | 16 | 60 | 1 | yes | yes | 49.05 | yes | 450 | yes | Go to step 4 |   |   |   |   |
| DS-050-18-A | 18 | 0 | 7 | yes | NO | 49.55 | yes | 400 | yes | Out |   |   |   |   |
| DS-050-20-A | 20 | 118 | 1 | yes | yes | 50.05 | yes | 360 | yes | Go to step 4 |   |   |   |   |
| DS-050-22-A | 22 | 44 | 1 | yes | yes | 50.55 | yes | 327.273 | NO | Out |   |   |   |   |
| DS-050-24-A | 24 | 82 | 1 | yes | yes | 51.05 | yes | 300 | yes | Go to step 4 |   |   |   |   |
| DS-050-25-A | 25 | 36 | 1 | yes | yes | 51.3 | yes | 288 | yes | Go to step 4 |   |   |   |   |
| DS-050-28-A | 28 | 51 | 1 | yes | yes | 52.05 | NO | 257.143 | NO | Out |   |   |   |   |
| DS-050-30-A | 30 | 73 | 1 | yes | yes | 52.55 | NO | 240 | yes | Out |   |   |   |   |
| DS-050-36-A | 36 | 40 | 1 | yes | yes | 54.05 | NO | 200 | yes | Out |   |   |   |   |
| DS-050-16-B | 16 | 160 | 1 | NO | yes | 49.05 | yes | 450 | yes | Out |   |   |   |   |
| DS-050-18-B | 18 | 150 | 1 | NO | yes | 49.55 | yes | 400 | yes | Out |   |   |   |   |
| DS-050-20-B | 20 | 175 | 1 | NO | yes | 50.05 | yes | 360 | yes | Out |   |   |   |   |
| DS-050-24-B | 24 | 120 | 1 | NO | yes | 51.05 | yes | 300 | yes | Out |   |   |   |   |
| DS-050-25-B | 25 | 0 | 4 | NO | yes | 51.3 | yes | 288 | yes | Out |   |   |   |   |
| DS-050-30-B | 30 | 88 | 1 | NO | yes | 52.55 | NO | 240 | yes | Out |   |   |   |   |
| DS-050-16-S | 16 | 30 | 2 | NO | yes | 49.05 | yes | 450 | yes | Out |   |   |   |   |
| DS-050-20-S | 20 | 22 | 3 | NO | yes | 50.05 | yes | 360 | yes | Out |   |   |   |   |
| DS-050-24-S | 24 | 30 | 2 | NO | yes | 51.05 | yes | 300 | yes | Out |   |   |   |   |
| Brass and stainless need an oil or grease film, which R10 does not allow in the cavity. The 12, 14 and 15 tooth acetal pinions have 2 or 3 mm bores and do not fit the 4 mm shaft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4. Every remaining pairing, worked in full |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every pairing makes the same move in the same time (Calculations 15), each motor at its rated current. The small KS20P motor is included with the two pinions that fit its shaft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor | Teeth | Ratio | Steps per position | Peak speed (full steps/s) | Required torque (mN·m) | Pull-out, 10.8 V (mN·m) | One step at R28 (mm) | R4 hold (x) | R5 centering (mm) | R6 repeat (mm) | Homing reserve (µsteps) | R3 margin (x) | C-C (mm) | Fails |
| KS20P-050 | 12 | 15 | 144 | 1350 | 1.6514 | 3.5 | 0.2443 | 1.7194 | 0.3093 | 0.0871 | 21.0428 | 2.1194 | 48.05 | R5 fixings width |
| KS20P-050 | 14 | 12.8571 | 123.429 | 1153.12 | 1.8578 | 4.1562 | 0.2851 | 1.4738 | 0.4539 | 0.0891 | -2.5347 | 2.2372 | 48.55 | R4 R5 homing fixings width |
| H20-28-050 | 16 | 11.25 | 450 | 4218.75 | 2.1609 | 3.65 | 0.0782 | 1.6764 | 0.2179 | 0.0788 | -1.2413 | 1.6891 | 49.05 | R3 homing |
| H20-28-050 | 18 | 10 | 400 | 3750 | 2.3752 | 4.0667 | 0.088 | 1.4901 | 0.2233 | 0.0793 | 15.7856 | 1.7121 | 49.55 | R3 R4 supply |
| H20-28-050 | 20 | 9 | 360 | 3375 | 2.5945 | 4.5 | 0.0977 | 1.3411 | 0.2286 | 0.0798 | 16.607 | 1.7345 | 50.05 | R3 R4 |
| H20-28-050 | 22 | 8.1818 | 327.273 | 3065.62 | 2.8171 | 4.9313 | 0.1075 | 1.2192 | 0.2829 | 0.0803 | -6.7209 | 1.7505 | 50.55 | R3 R4 R5 homing |
| H20-28-050 | 24 | 7.5 | 300 | 2812.5 | 3.0457 | 5.325 | 0.1173 | 1.1176 | 0.2394 | 0.0808 | 17.8392 | 1.7484 | 51.05 | R3 R4 |

… (52 more rows in the original file)

**Sheet: Calculations**

| Calculations |   |   |   |   |
|---|---|---|---|---|
| Each line: what it is, the live value, and how it was found. The chosen parts and settings come from the Design tab. |   |   |   |   |
| 1. Chosen parts |   |   |   |   |
| Item | Value | Unit | How |   |
| Pinion teeth | 20 |   | Catalog |   |
| Motor full steps per rev | 200 |   | Catalog |   |
| Rated current | 0.6 | A rms | Catalog |   |
| Phase resistance at 20 °C | 5 | ohm | Catalog |   |
| Detent torque, minimum | 1.8 | mN·m | Catalog |   |
| Rotor inertia | 2.6 | g·cm² | Catalog |   |
| Motor life rating | 10000 | h | Catalog |   |
| Pinion inertia | 0.1 | g·cm² | Catalog |   |
| Pinion tooth load limit | 8 | N | Catalog |   |
| Gear ratio | 9 | : 1 | Wheel teeth / pinion teeth |   |
| Full steps for one position (72°) | 360 |   | Steps per rev x ratio / 5. Whole number = no rounding |   |
| Full steps for one position, as commanded | 360 |   | Rounded to whole full steps, so the wheel rests where detent holds it |   |
| Wheel angle per full step | 0.2 | deg |   |   |
| Travel at R28 per full step | 0.0977 | mm |   |   |
| 2. Inertia of the turning parts |   |   |   |   |
| Item | Value | Unit | How |   |
| Filter inertia = m·28² + ½·m·12.5² (solid disc) | Inertia | Unit |   |   |
| POS 1 filter | 3301.94 | g·mm² | Weighed mean mass |   |
| POS 2 filter | 3198.48 | g·mm² | Weighed mean mass |   |
| POS 3 filter | 3715.76 | g·mm² | Weighed mean mass |   |
| POS 4 filter | 7672.91 | g·mm² | Weighed mean mass. Treating this steel cell as a thin ring instead would add under 1 % to the wheel total |   |
| POS 5 filter | 3120.89 | g·mm² | Weighed mean mass |   |
| Six magnets | 858.66 | g·mm² | Not in the mass report, added here |   |
| Wheel inertia, complete | 849.626 | g·cm² | Wheel report + filters + magnets |   |
| 3. Wheel unbalance and gravity torque |   |   |   |   |
| Item | Value | Unit | How |   |
| Item (angle clockwise from POS 1, lens side) | X moment (g·mm) | Y moment | How |   |
| Wheel | -1.1222 | 2.2444 | Mass x center of mass |   |
| POS 1 filter at 0° | 0 | 107.24 | Mean mass x 28 mm |   |
| POS 2 filter at 72° | 98.7958 | 32.1007 | Mean mass x 28 mm |   |
| POS 3 filter at 144° | 70.9339 | -97.6322 | Mean mass x 28 mm |   |
| POS 4 filter at 216° | -146.476 | -201.607 | Mean mass x 28 mm |   |
| POS 5 filter at 288° | -96.3991 | 31.322 | Mean mass x 28 mm |   |
| Home magnet at 36° | 2.0043 | 2.7587 | The five index magnets balance each other |   |
| Sum, mean masses | -72.2634 | -123.573 |   |   |
| POS 1 mass spread | 0 | -1.12 | Heavy or light, whichever adds to the unbalance |   |
| POS 2 mass spread | -0.7989 | -0.2596 | Heavy or light, whichever adds to the unbalance |   |
| POS 3 mass spread | 0.4937 | -0.6796 | Heavy or light, whichever adds to the unbalance |   |
| POS 4 mass spread | -1.8104 | -2.4918 | Heavy or light, whichever adds to the unbalance |   |
| POS 5 mass spread | -0.5326 | 0.173 | Heavy or light, whichever adds to the unbalance |   |
| Sum, worst masses | -74.9115 | -127.951 |   |   |
| Unbalance, mean masses | 143.152 | g·mm |   |   |
| Unbalance, worst masses | 148.268 | g·mm |   |   |
| Gravity torque at the wheel, 1 g | 1.454 | mN·m | Worst angle: unbalance horizontal |   |
| 4. Wheel friction |   |   |   |   |
| Item | Value | Unit | How |   |
| Highest valid running friction at -20 °C | 7.92 | mN·m | From the Friction tab. Run 46 (12.46, frost) is void and left out |   |
| Highest valid running friction at 0 °C | 5.17 | mN·m | From the Friction tab |   |
| Highest valid running friction at 25 °C | 3.71 | mN·m | From the Friction tab |   |
| Highest valid running friction at 60 °C | 2.85 | mN·m | From the Friction tab |   |
| 5. Motion |   |   |   |   |
| Item | Value | Unit | How |   |
| Peak speed | 3375 | full steps/s | Setting / 16 |   |
| Acceleration | 33750 | full steps/s² | Setting / 16 |   |
| Ramp time | 0.1 | s |   |   |
| Move time, one position | 0.2067 | s | Steps/speed + speed/acceleration (triangle if the move is too short to reach speed) |   |

… (168 more rows in the original file)

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Every given number, with its source. Blue = typed from the source. Change a blue cell and the whole workbook follows. |   |   |   |
| Item | Value | Unit | Source |
| Requirement limits |   |   |   |
| Change time, maximum | 0.4 | s | 640-2210 Rev B R2 |
| Driver wake | 0.01 | s | 640-2210 Rev B R2 |
| Settle | 0.04 | s | 640-2210 Rev B R2 |
| Sensor confirm | 0.03 | s | 640-2210 Rev B R2 |
| Pull-out torque margin, minimum | 2 | x | 640-2210 Rev B R3 |
| Unpowered hold margin, minimum | 1.5 | x | 640-2210 Rev B R4 |
| Hold acceleration, gravity included | 6 | g | 640-2210 Rev B R4 (raised from 4 g in Rev B) |
| Centering limit | 0.25 | mm | 640-2210 Rev B R5 |
| Repeatability limit | 0.1 | mm | 640-2210 Rev B R6 |
| Rail current, maximum | 0.5 | A | 640-2210 Rev B R7 |
| Energy per change, maximum | 2.5 | J | 640-2210 Rev B R7 |
| INDEX must be false beyond this pocket offset | 3 | mm | 640-2210 Rev B R9, read as mm at R28 |
| Homing time, maximum | 3 | s | 640-2210 Rev B R9 |
| Life | 10 | years | 640-2210 Rev B R11 |
| Changes per day | 1440 |   | 640-2210 Rev B R11 |
| Parts cost per drive, maximum | 55 | USD | 640-2210 Rev B R12 |
| Lead time, maximum | 4 | weeks | 640-2210 Rev B R13 |
| Head board |   |   |   |
| 12 V rail, minimum | 10.8 | V | 640-2210 Rev B sec. 3 |
| Coil current, driver maximum | 0.7 | A rms | 640-2210 Rev B sec. 3 |
| Microsteps per full step | 16 |   | 640-2210 Rev B sec. 3. Count 0 = phase A full, phase B zero |
| Driver speed limit | 4500 | full steps/s | 640-2210 Rev B sec. 3 |
| Driver efficiency | 0.85 |   | 640-2210 Rev B sec. 3 |
| Sensor supply | 3.3 | V | 640-2210 Rev B sec. 3 |
| Sensor supply current, maximum | 10 | mA | 640-2210 Rev B sec. 3 |
| Pull-up on each sensor line | 10 | kohm | 640-2210 Rev B sec. 3 |
| Mesh efficiency | 0.9 |   | 640-2210 Rev B sec. 4 |
| Wheel and drive space |   |   |   |
| Wheel teeth | 180 |   | 640-2200 Rev C |
| Module | 0.5 | mm | 640-2200 Rev C |
| Pressure angle | 20 | deg | 640-2200 Rev C |
| Filter pocket radius | 28 | mm | 640-2200 Rev C |
| Index magnet radius | 37 | mm | 640-2200 Rev C |
| Home magnet radius | 31 | mm | 640-2200 Rev C |
| Pocket position tolerance | 0.1 | mm | 640-2200 Rev C |
| Tooth thinning per gear, minimum | 0.02 | mm | 640-2200 Rev C note 2 and pinion list (same for both gears) |
| Tooth thinning per gear, maximum | 0.05 | mm | 640-2200 Rev C note 2 and pinion list |
| Wheel rim runout to bore, TIR | 0.03 | mm | 640-2200 Rev C note 2 |
| Pinion runout to bore, TIR | 0.02 | mm | Approved parts, Pinions, note |
| Wheel bearing radial play, ± | 0.02 | mm | 640-2200 Rev C note 3 |
| Center distance setting tolerance, ± | 0.03 | mm | 640-2200 Rev C note 5, fixture TF-121 |
| Motor slot, minimum C-C | 48 | mm | 640-2200 Rev C note 5 |
| Motor slot, maximum C-C | 52 | mm | 640-2200 Rev C note 5 |
| Motor envelope, square | 23 | mm | 640-2200 Rev C |
| Motor envelope, length with lead exit | 35 | mm | 640-2200 Rev C |
| Mount plate thickness | 2.5 | mm | 640-2200 Rev C |
| Plate to wheel gap | 3.5 | mm | 640-2200 Rev C |
| Wheel thickness | 5 | mm | 640-2200 Rev C |
| Magnet to sensing element, minimum | 1.2 | mm | 640-2200 Rev C detail B, 1.5 ±0.3 |
| Magnet to sensing element, maximum | 1.8 | mm | 640-2200 Rev C detail B |
| General position tolerance, ± | 0.1 | mm | 640-2200 Rev C note 1, used for magnet pocket and for sensor board |
| General angle tolerance, ± | 0.1 | deg | 640-2200 Rev C note 1 |
| Motor shaft length from face, 20 mm hybrid | 12 | mm | KSM-26 p.16 |
| Motor step accuracy, fraction of one step | 0.05 |   | KSM-26 p.14 |
| Pull-out torque loss above +40 °C | 0.08 |   | KSM-26 p.15 |
| Supply voltage of the catalog curves | 12 | V | KSM-26 p.15 |

… (27 more rows in the original file)

**Sheet: Catalog**

| Catalog data used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Motors: KSM-26 pages 14-16. Prices, stock, lead times and all other parts: approved\_parts\_filter\_drive.xlsx (2026-04-10). Blue = typed from the source. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Width across (mm) | Length (mm) | Step angle (deg) | Full steps per rev | Rated current (A rms) | Phase resistance (ohm) | Holding torque (mN·m) | Detent torque, min (mN·m) | Rotor inertia (g·cm²) | Shaft dia (mm) | Life (h) | Fits 4x M2 on 16.0 sq (1 = yes) | Price 1-24 (USD) | Price 25+ (USD) | Stock |
| KS15P-050 | 20 | 13.5 | 18 | 20 | 0.25 | 20 | 4.5 | 0.35 | 0.06 | 1.5 | 2000 | 0 | 9.8 | 7.1 | 310 |
| KS20P-050 | 26 | 18.5 | 7.5 | 48 | 0.35 | 15 | 11 | 1 | 1.2 | 2 | 3000 | 0 | 12.4 | 9.2 | 185 |
| H20-28-050 | 20 | 28 | 1.8 | 200 | 0.5 | 6.6 | 14.5 | 1.3 | 1.8 | 4 | 10000 | 1 | 34.5 | 27.8 | 96 |
| H20-33-020 | 20 | 33 | 1.8 | 200 | 0.2 | 46 | 22 | 1.8 | 2.6 | 4 | 10000 | 1 | 37 | 29.9 | 40 |
| H20-33-060 | 20 | 33 | 1.8 | 200 | 0.6 | 5 | 22.5 | 1.8 | 2.6 | 4 | 10000 | 1 | 37 | 29.9 | 72 |
| H20-42-080 | 20 | 42 | 1.8 | 200 | 0.8 | 4.3 | 36 | 2.6 | 3.6 | 4 | 10000 | 1 | 43.2 | 35.6 | 55 |
| H28-32-067 | 28.2 | 32 | 1.8 | 200 | 0.67 | 5.6 | 60 | 4 | 9 | 5 | 10000 | 0 | 31 | 24.6 | 140 |
| H20-33-060-PG5 | 20 | 54.5 | 0.3475 | 1036 | 0.6 | 5 | 90 | 0 | 2.6 | 4 | 2500 | 1 | 92 | 78.5 | 12 |
| Widths: KS models carry their screw ears on 20.0 and 26.0 mm centers, so the width is at least that. PG5 holding torque is at the gearhead output and its detent torque is not given. The PG5 curve is at the motor shaft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module 0.5 stock pinions (face 5.0 mm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Teeth | Pitch dia (mm) | OD (mm) | Material | Bore (mm) | Inertia (g·cm²) | Tangential load limit (N) | Runs dry (1 = yes) | Price 1-24 (USD) | Price 25+ (USD) | Stock | Lead time (weeks) |   |   |   |
| DS-050-12-A | 12 | 6 | 7 | Acetal, brass bore insert | 2 | 0.02 | 6 | 1 | 7.97 | 5.9 | 140 | 1 |   |   |   |
| DS-050-14-A | 14 | 7 | 8 | Acetal, brass bore insert | 2 | 0.03 | 6 | 1 | 7.97 | 5.9 | 95 | 1 |   |   |   |
| DS-050-15-A | 15 | 7.5 | 8.5 | Acetal, brass bore insert | 3 | 0.05 | 6 | 1 | 8.23 | 6.1 | 0 | 6 |   |   |   |
| DS-050-16-A | 16 | 8 | 9 | Acetal, brass bore insert | 4 | 0.06 | 6 | 1 | 8.37 | 6.2 | 60 | 1 |   |   |   |
| DS-050-18-A | 18 | 9 | 10 | Acetal, brass bore insert | 4 | 0.08 | 6 | 1 | 8.37 | 6.2 | 0 | 7 |   |   |   |
| DS-050-20-A | 20 | 10 | 11 | Acetal, brass bore insert | 4 | 0.1 | 8 | 1 | 8.64 | 6.4 | 118 | 1 |   |   |   |
| DS-050-22-A | 22 | 11 | 12 | Acetal, brass bore insert | 4 | 0.13 | 8 | 1 | 8.78 | 6.5 | 44 | 1 |   |   |   |
| DS-050-24-A | 24 | 12 | 13 | Acetal, brass bore insert | 4 | 0.17 | 8 | 1 | 9.05 | 6.7 | 82 | 1 |   |   |   |
| DS-050-25-A | 25 | 12.5 | 13.5 | Acetal, brass bore insert | 4 | 0.19 | 8 | 1 | 9.05 | 6.7 | 36 | 1 |   |   |   |
| DS-050-28-A | 28 | 14 | 15 | Acetal, brass bore insert | 4 | 0.28 | 8 | 1 | 9.59 | 7.1 | 51 | 1 |   |   |   |
| DS-050-30-A | 30 | 15 | 16 | Acetal, brass bore insert | 4 | 0.35 | 8 | 1 | 9.86 | 7.3 | 73 | 1 |   |   |   |
| DS-050-36-A | 36 | 18 | 19 | Acetal, brass bore insert | 4 | 0.66 | 8 | 1 | 10.8 | 8 | 40 | 1 |   |   |   |
| DS-050-12-B | 12 | 6 | 7 | Brass C360 | 3 | 0.05 | 25 | 0 | 10.53 | 7.8 | 210 | 1 |   |   |   |
| DS-050-16-B | 16 | 8 | 9 | Brass C360 | 4 | 0.16 | 25 | 0 | 11.07 | 8.2 | 160 | 1 |   |   |   |
| DS-050-18-B | 18 | 9 | 10 | Brass C360 | 4 | 0.26 | 25 | 0 | 11.34 | 8.4 | 150 | 1 |   |   |   |
| DS-050-20-B | 20 | 10 | 11 | Brass C360 | 4 | 0.41 | 25 | 0 | 11.61 | 8.6 | 175 | 1 |   |   |   |
| DS-050-24-B | 24 | 12 | 13 | Brass C360 | 4 | 0.86 | 25 | 0 | 12.29 | 9.1 | 120 | 1 |   |   |   |
| DS-050-25-B | 25 | 12.5 | 13.5 | Brass C360 | 4 | 1.02 | 25 | 0 | 12.56 | 9.3 | 0 | 4 |   |   |   |
| DS-050-30-B | 30 | 15 | 16 | Brass C360 | 4 | 2.1 | 25 | 0 | 13.77 | 10.2 | 88 | 1 |   |   |   |
| DS-050-16-S | 16 | 8 | 9 | 303 stainless | 4 | 0.15 | 40 | 0 | 19.04 | 14.1 | 30 | 2 |   |   |   |
| DS-050-20-S | 20 | 10 | 11 | 303 stainless | 4 | 0.38 | 40 | 0 | 20.12 | 14.9 | 22 | 3 |   |   |   |
| DS-050-24-S | 24 | 12 | 13 | 303 stainless | 4 | 0.8 | 40 | 0 | 21.33 | 15.8 | 30 | 2 |   |   |   |
| Position sensors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Type | Min supply (V) | Operate, typ (mT) | Operate, max (mT) | Release, min (mT) | Supply current (mA) | Update interval (s) | Responds to south only (1 = yes) | Emits light (1 = yes) | Price 1-24 (USD) | Price 25+ (USD) | Stock | Lead time (weeks) |   |   |
| HS-21U | Hall switch, unipolar south | 2.7 | 12 | 17 | 8 | 2.5 | 0 | 1 | 0 | 0.84 | 0.62 | 2400 | 1 |   |   |
| HS-24L | Hall latch, bipolar | 2.7 | 3 | 5 | -5 | 2.5 | 0 | 0 | 0 | 0.8 | 0.59 | 1800 | 1 |   |   |
| HS-30U | Hall switch, unipolar south | 4.5 | 12 | 17 | 8 | 4 | 0 | 1 | 0 | 0.78 | 0.57 | 3100 | 1 |   |   |
| HS-08M | Hall switch, omnipolar, sampled | 1.8 | 3 | 3.5 | 1.5 | 0.005 | 0.05 | 0 | 0 | 0.66 | 0.48 | 5200 | 1 |   |   |
| OS-940 | Slotted interrupter, 940 nm LED | 3 | n/a | n/a | n/a | 18 | 0 | 0 | 1 | 1.95 | 1.52 | 860 | 1 |   |   |
| RS-850 | Reflective, 850 nm VCSEL | 3 | n/a | n/a | n/a | 9 | 0 | 0 | 1 | 2.6 | 2.1 | 400 | 2 |   |   |
| Sensing magnets: south-pole field at the sensing element (mT, 20 °C) against sideways offset (mm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Dia (mm) | Length (mm) | Mass each (g) | Gap (mm) | 0 | 1 | 2 | 2.5 | 3 | 3.5 | 4 | 5 | Pack size | Price per pack (USD) | Packs in stock |
| NM-3010-42 | 3 | 1 | 0.05 | 1.2 | 131 | 97.4 | 24.8 | 5.7 | -2 | -4.2 | -4.5 | -3.4 | 50 | 9.5 | 60 |
| NM-3010-42 | 3 | 1 | 0.05 | 1.5 | 97.8 | 73.4 | 24.5 | 9.3 | 1.6 | -1.6 | -2.7 | -2.7 | 50 | 9.5 | 60 |
| NM-3010-42 | 3 | 1 | 0.05 | 1.8 | 73.6 | 56.4 | 22.7 | 10.8 | 3.8 | 0.3 | -1.3 | -1.9 | 50 | 9.5 | 60 |
| NM-3020-42 | 3 | 2 | 0.11 | 1.2 | 182.5 | 138.2 | 44.4 | 16.8 | 3.5 | -2.2 | -4.2 | -4.5 | 50 | 11 | 60 |
| NM-3020-42 | 3 | 2 | 0.11 | 1.5 | 137.8 | 105.9 | 41.8 | 20 | 7.6 | 1.2 | -1.7 | -3.2 | 50 | 11 | 60 |
| NM-3020-42 | 3 | 2 | 0.11 | 1.8 | 105.3 | 82.7 | 37.8 | 20.8 | 10 | 3.7 | 0.4 | -2.1 | 50 | 11 | 60 |
| NM-2020-42 | 2 | 2 | 0.05 | 1.2 | 121.1 | 71.9 | 15.3 | 4.7 | 0.2 | -1.6 | -2.2 | -2.1 | 50 | 9 | 60 |
| NM-2020-42 | 2 | 2 | 0.05 | 1.5 | 84.2 | 54.8 | 16.2 | 6.9 | 2.2 | -0.1 | -1.1 | -1.5 | 50 | 9 | 60 |
| NM-2020-42 | 2 | 2 | 0.05 | 1.8 | 60.4 | 42.3 | 15.7 | 8 | 3.5 | 1.1 | -0.2 | -1 | 50 | 9 | 60 |
| Boards, connector, fixings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Description | Vendor | Price 1-24 (USD) | Price 25+ (USD) | Stock | Lead time (weeks) |   |   |   |   |   |   |   |   |   |
| BD-640-2217 | Sensor board 640-2217, bare, 2X SOT-23 + 2X 100 nF, 120 mm tail leads | In house | 5.2 | 4.1 | 60 | 1 |   |   |   |   |   |   |   |   |   |
| CN-125-08H | J7 mating housing, 8 way, 1.25 mm pitch | Westport Components | 0.52 | 0.41 | 900 | 1 |   |   |   |   |   |   |   |   |   |

… (3 more rows and more columns in the original file)

**Sheet: Friction**

| Wheel friction log FT-0412 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from FT-0412\_wheel\_friction\_log.csv. Torque at the wheel axis. Runs noted "void" are left out of the maximum. |   |   |   |   |   |   |   |   |   |
| Run | Date | Wheel | Temp (°C) | Direction | Speed (rpm) | Breakaway (mN·m) | Running (mN·m) | Note | Valid (1 = yes) |
| 1 | 2026-04-07 | W03 | 25 | CW | 20 | 3.4 | 2.88 | first run after 500 turn run-in | 1 |
| 2 | 2026-04-07 | W03 | 25 | CCW | 20 | 3.33 | 2.93 |   | 1 |
| 3 | 2026-04-07 | W03 | 25 | CW | 60 | 3.35 | 3 |   | 1 |
| 4 | 2026-04-07 | W03 | 25 | CCW | 60 | 3.37 | 3.05 |   | 1 |
| 5 | 2026-04-07 | W03 | 25 | CW | 120 | 3.34 | 3.41 |   | 1 |
| 6 | 2026-04-07 | W03 | 25 | CCW | 120 | 3.42 | 3.46 |   | 1 |
| 7 | 2026-04-07 | W05 | 25 | CW | 20 | 3.6 | 2.99 |   | 1 |
| 8 | 2026-04-07 | W05 | 25 | CCW | 20 | 3.54 | 3.01 |   | 1 |
| 9 | 2026-04-07 | W05 | 25 | CW | 60 | 3.57 | 3.26 |   | 1 |
| 10 | 2026-04-07 | W05 | 25 | CCW | 60 | 3.55 | 3.21 |   | 1 |
| 11 | 2026-04-07 | W05 | 25 | CW | 120 | 3.52 | 3.61 |   | 1 |
| 12 | 2026-04-07 | W05 | 25 | CCW | 120 | 3.66 | 3.5 |   | 1 |
| 13 | 2026-04-07 | W08 | 25 | CW | 20 | 3.9 | 3.16 |   | 1 |
| 14 | 2026-04-07 | W08 | 25 | CCW | 20 | 3.62 | 3.05 |   | 1 |
| 15 | 2026-04-07 | W08 | 25 | CW | 60 | 3.66 | 3.26 |   | 1 |
| 16 | 2026-04-07 | W08 | 25 | CCW | 60 | 3.73 | 3.23 |   | 1 |
| 17 | 2026-04-07 | W08 | 25 | CW | 120 | 3.8 | 3.7 |   | 1 |
| 18 | 2026-04-07 | W08 | 25 | CCW | 120 | 3.81 | 3.71 |   | 1 |
| 19 | 2026-04-07 | W03 | 0 | CW | 20 | 4.72 | 3.99 |   | 1 |
| 20 | 2026-04-07 | W03 | 0 | CCW | 20 | 4.56 | 4.04 |   | 1 |
| 21 | 2026-04-07 | W03 | 0 | CW | 60 | 4.78 | 4.33 |   | 1 |
| 22 | 2026-04-07 | W03 | 0 | CCW | 60 | 4.52 | 4.34 |   | 1 |
| 23 | 2026-04-07 | W03 | 0 | CW | 120 | 4.7 | 4.75 |   | 1 |
| 24 | 2026-04-07 | W03 | 0 | CCW | 120 | 4.77 | 4.91 |   | 1 |
| 25 | 2026-04-07 | W05 | 0 | CW | 20 | 4.89 | 4.15 |   | 1 |
| 26 | 2026-04-07 | W05 | 0 | CCW | 20 | 4.79 | 4.05 |   | 1 |
| 27 | 2026-04-07 | W05 | 0 | CW | 60 | 4.73 | 4.48 |   | 1 |
| 28 | 2026-04-07 | W05 | 0 | CCW | 60 | 4.91 | 4.39 |   | 1 |
| 29 | 2026-04-07 | W05 | 0 | CW | 120 | 4.76 | 5.11 |   | 1 |
| 30 | 2026-04-07 | W05 | 0 | CCW | 120 | 4.96 | 5.03 |   | 1 |
| 31 | 2026-04-07 | W08 | 0 | CW | 20 | 5.16 | 4.36 |   | 1 |
| 32 | 2026-04-07 | W08 | 0 | CCW | 20 | 5.07 | 4.26 |   | 1 |
| 33 | 2026-04-07 | W08 | 0 | CW | 60 | 5.19 | 4.74 |   | 1 |
| 34 | 2026-04-07 | W08 | 0 | CCW | 60 | 5.03 | 4.82 |   | 1 |
| 35 | 2026-04-07 | W08 | 0 | CW | 120 | 5.12 | 5.14 |   | 1 |
| 36 | 2026-04-07 | W08 | 0 | CCW | 120 | 5.21 | 5.17 |   | 1 |
| 37 | 2026-04-08 | W03 | -20 | CW | 20 | 6.84 | 5.65 |   | 1 |
| 38 | 2026-04-08 | W03 | -20 | CCW | 20 | 6.71 | 5.67 |   | 1 |
| 39 | 2026-04-08 | W03 | -20 | CW | 60 | 6.64 | 6.34 |   | 1 |
| 40 | 2026-04-08 | W03 | -20 | CCW | 60 | 6.69 | 6.29 |   | 1 |
| 41 | 2026-04-08 | W03 | -20 | CW | 120 | 6.68 | 7.18 |   | 1 |
| 42 | 2026-04-08 | W03 | -20 | CCW | 120 | 6.46 | 7.15 |   | 1 |
| 43 | 2026-04-08 | W05 | -20 | CW | 20 | 6.78 | 5.92 |   | 1 |
| 44 | 2026-04-08 | W05 | -20 | CCW | 20 | 6.85 | 6.02 |   | 1 |
| 45 | 2026-04-08 | W05 | -20 | CW | 60 | 7.04 | 6.44 |   | 1 |
| 46 | 2026-04-08 | W05 | -20 | CCW | 60 | 6.95 | 12.46 | void - frost on fixture, dried and repeated | 0 |
| 47 | 2026-04-08 | W05 | -20 | CCW | 60 | 6.95 | 6.56 | repeat of previous run | 1 |
| 48 | 2026-04-08 | W05 | -20 | CW | 120 | 7.26 | 7.58 |   | 1 |
| 49 | 2026-04-08 | W05 | -20 | CCW | 120 | 7.16 | 7.34 |   | 1 |
| 50 | 2026-04-08 | W08 | -20 | CW | 20 | 7.04 | 6.4 |   | 1 |
| 51 | 2026-04-08 | W08 | -20 | CCW | 20 | 7.55 | 6.33 |   | 1 |
| 52 | 2026-04-08 | W08 | -20 | CW | 60 | 7.21 | 6.67 |   | 1 |
| 53 | 2026-04-08 | W08 | -20 | CCW | 60 | 7.33 | 6.66 |   | 1 |
| 54 | 2026-04-08 | W08 | -20 | CW | 120 | 7.52 | 7.61 |   | 1 |
| 55 | 2026-04-08 | W08 | -20 | CCW | 120 | 7.23 | 7.92 |   | 1 |
| 56 | 2026-04-09 | W03 | 60 | CW | 20 | 2.82 | 2.16 |   | 1 |
| 57 | 2026-04-09 | W03 | 60 | CCW | 20 | 2.88 | 2.21 |   | 1 |

… (16 more rows in the original file)
