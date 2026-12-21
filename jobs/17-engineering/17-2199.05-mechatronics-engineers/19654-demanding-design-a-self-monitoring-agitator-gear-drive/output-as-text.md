# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HRA-7\_R-204\_monitoring\_design.docx

[Open the file](output/HRA-7_R-204_monitoring_design.docx) · Word document, 492 KB

Design document for Glenda Lawrence and Michelle Fisher, Nashaway Specialty Chemicals, 27 May 2026.  
Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Summary

- **The output shaft lower bearing in R-204 is already damaged.** Our reading of 28 April shows an inner race defect about 40 times the level of a new drive. Three earlier drives stopped 33 to 54 days after reaching this level. For R-204 that is 30 May to 21 June, before your July shutdown. The bearing has to be changed as soon as the parts arrive, about 3 June if ordered on 13 May.

- **Five years between overhauls: no.** The calculated bearing life is 1.5 years the way R-204 runs today, and 2.9 years with this package. We can stand behind a planned change of that bearing every second July, and about eight weeks' warning if one goes early.

- **Half speed on a warning: no.** At 34 rpm your solids settle, jacket cooling alone is not enough, and the gearbox runs short of oil. The drive stops itself only for loss of oil, and only in the phases where your agitation basis permits a stop.

- **The package is one monitoring node and eight sensors.** It finds bearing damage weeks ahead, loss of oil in 10 seconds, and loss of agitation in 5 to 60 seconds. It also holds the agitator at 58 rpm in cool-down and transfer, which nearly doubles the bearing life.

- **We need six decisions from Nashaway** before the controls can go live. They are in section 9.

#### 2. R-204 today

The 1.4 mm/s on your contractor's route is correct, and we measured the same. It is the wrong number to watch. On the three failed drives we have readings for, velocity stayed normal until the last week. Oil iron was little better: it did not clearly rise until the last few weeks. The defect shows in the high-frequency signal, as a line at 17.24 times shaft speed, which is the inner race of the lower bearing (item 21-4472). It is absent on a new drive.

(picture: Three charts: envelope spectrum of R-204 and a new drive, defect level and velocity of three failed drives against days before stop)

Figure 1. Left: R-204 against a new drive at 68 rpm. Center: the same signal on three drives that failed. Right: velocity on those drives.

Three histories is a small sample, so the dates are a range and not a forecast to the day. If the bearing is run on, rollers can break. In one case the shaft dropped 4 mm and the seal was lost. That must not happen in feed. Until the bearing is changed we propose:

- A hand-held reading at the same point every three days, starting now.

- 58 rpm in cool-down and transfer from the next batch, if Michelle agrees (section 5).

- At 0.20 g, or at 2.3 mm/s, finish the batch and do not start another. On past pattern R-204 reaches 0.20 g between 22 May and 1 June, so it **may have to stand until the parts arrive**.

- Change the bearing as soon as the kit is here. It takes three days on deck with the drive lifted. We would fit the monitoring at the same time if its parts are in, and set its baseline on the new bearing.

#### 3. What stops these drives, and what catches it

We have 27 returns and service calls from 2019 to 2026, with 214 drives now in service. Two causes make up 85% of the downtime: the lower bearing and loss of oil.

| **Cause**                            | **Returns** | **Downtime** | **What we watch**                                                                          | **Warning**                              |
|--------------------------------------|-------------|--------------|--------------------------------------------------------------------------------------------|------------------------------------------|
| **Output shaft lower bearing**       | 6           | 1,350 h      | Inner race signal (VT-1). Bending load (ZT-X, ZT-Y) to count the life used                 | 59 to 86 days on the three logged drives |
| **Loss of oil feed**                 | 4           | 388 h        | Manifold pressure against what it should be at that speed and oil temperature (PT-1, TT-1) | 10 s. Gears last 35 to 50 min            |
| **High speed bearings, bevel gears** | 5           | 214 h        | Vibration at the pinion bearing (VT-2)                                                     | Weeks to months                          |
| **Coupling, impeller**               | 2           | 50 h         | VFD torque against what it should be at that speed (from your DCS)                         | 5 to 60 s                                |
| **Output seal**                      | 10          | 51 h         | Sump level (LS-1)                                                                          | Days                                     |

All six lower bearing failures were on batch drives that pump out with the agitator running, as R-204 does. They came at 18 to 26 months. R-204 has run for 14.

#### 4. What we measure, and where

(picture: Sketch of the HRA-7 drive with the eight sensors and the monitoring node)

Figure 2. Sensor layout on the drive as built. Not to scale. The vibration and shaft sensors use the bosses and pads already cast in. The gearbox is not changed.

| **Sensor**                    | **Why it is there**                                                                                                                                                                                                            |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **VT-1, VT-2 vibration**      | Each takes a 20 second reading every 10 minutes. A short reading cannot tell the lower bearing from a normal gear train line close beside it. The node's factory setting is 1.3 seconds and would put a healthy drive in alarm |
| **ZT-X, ZT-Y shaft position** | The only affordable way to see the load that wears the bearing. Our April strain test on R-204 showed shaft movement follows bending within about 2%. Torque does not show it (Figure 3)                                       |
| **PT-1, TT-1, LS-1 oil**      | Pressure reacts at once when the pump fails. Temperature alone is too late, but it is needed to set the pressure limit, because hot oil reads lower                                                                            |
| **ST-1 speed**                | On the gearbox side of the coupling, so it shows which side has failed. It also lets the vibration readings follow the shaft speed                                                                                             |

We left out an oil debris counter and a chip plug because iron did not give early warning of this failure. We left out torque instruments because the VFD estimate agreed with the strain test within 1% at working loads. Everything on the list is quoted for Class I, Division 2. We will show T3 and Group C and D certificates for every item before installation.

#### 5. Heading it off: 58 rpm in cool-down and transfer

The bearing is worn out by bending, not torque. As the level falls to the impeller, the shaft bends three times as hard while the VFD shows the torque dropping. Transfer is a third of the running time and takes two thirds of the bearing life.

(picture: Chart of bearing load against level at 68 and 58 rpm, and bar chart of bearing life used by batch phase)

Figure 3. Left: bearing load from the April strain test. Right: bearing life used in an average batch (404 batches).

58 rpm is the only useful step down. The just-suspended speed is 57 rpm. Between 40 and 53 rpm the blades excite the shaft's own frequency, which is the knocking your operators reported in the three batches they tried at 45 rpm. Feed and digest stay at 68 rpm, because your feed rate is validated at 66 rpm or above.

Michelle's observation of 57 rpm was made at full level and at 1.5 m. Below that nobody has watched. We ask for one transfer at 58 rpm observed through the sight glass down to 0.6 m. If solids settle, 62 rpm gives a bearing life of 2.3 years in place of 2.9.

#### 6. How it decides something is wrong

These are the limits that matter most. The full set, with every delay, is in the node workbook.

| **Alarm**                   | **Limit**                                                  | **Must last**   | **Why that limit**                                                                                            |
|-----------------------------|------------------------------------------------------------|-----------------|---------------------------------------------------------------------------------------------------------------|
| **Bearing 1: order**        | 0.010 g at the inner race                                  | 2 h of readings | Healthy drives read 0.001 to 0.002 g. Leaves 59 days or more; parts take 21                                   |
| **Bearing 2: fix the date** | 0.050 g                                                    | 2 h             | Leaves 31 days or more                                                                                        |
| **Bearing 3: no new batch** | 0.20 g, or 2.3 mm/s                                        | 1 h             | Leaves 8 days or more. A batch takes one                                                                      |
| **Bearing 4: breaking up**  | 4.5 mm/s with the defect present, or shaft moved 0.5 mm    | 15 min          | The three drives read 6.5 to 6.7 mm/s on the day they stopped                                                 |
| **Oil lost**                | Pressure under half of expected (1.2 bar at 68 rpm, 60 °C) | 10 s            | A drive stopped within 4 minutes was undamaged                                                                |
| **Agitation lost**          | Torque under 25% of expected                               | 5 s             | Broken coupling or shaft                                                                                      |
| **Agitation low**           | Torque under 70% of expected                               | 60 s            | Lost blades gave 40%. R-204's lowest feed average in 404 batches was 83% of motor rating; about 85% is normal |
| **Bearing life used**       | 0.60 book, 0.70 change                                     | none            | The present bearing was already damaged at about 0.75                                                         |

Bearing readings count only at 66 to 70 rpm, at full level, in feed and digest, because the same damage reads a third lower at 58 rpm. Torque alarms are off below 2.3 m, where low torque is normal. The limits are set from the new drive and the early readings on the three logged drives, not from R-204's own April readings.

#### 7. What the drive does, phase by phase

| **Alarm**                                 | **10 / 20 Charge, heat**                                   | **30 Feed and 40 Digest**                                                                            | **50 Cool-down**                        | **60 Transfer**                                                                          |
|-------------------------------------------|------------------------------------------------------------|------------------------------------------------------------------------------------------------------|-----------------------------------------|------------------------------------------------------------------------------------------|
| **None**                                  | 68 rpm                                                     | 68 rpm                                                                                               | 58 rpm                                  | 58 rpm                                                                                   |
| **Oil lost**                              | Stops at 30 s. Next batch blocked                          | **Keeps running.** Feed closed, full cooling. 58 rpm once the feed valve is shut. Next batch blocked | Stops at 30 s. Next batch blocked       | Stops just under 4 min, time to shut the outlet and flush the nozzle. Next batch blocked |
| **Agitation lost or low**                 | Text. Feed cannot start. Next batch blocked                | Feed closed, full cooling. Motor left running. Next batch blocked                                    | Text. Next batch blocked                | Text above 2.3 m. Off below it                                                           |
| **Bearing 4**                             | Text. Feed cannot start. Next batch blocked                | **Keeps running.** Feed closed, full cooling. Next batch blocked                                     | Text. Next batch blocked                | Text: finish, then stop. Next batch blocked                                              |
| **Bearing 3**                             | Finish the batch. Next one blocked                         | Finish the batch. Next one blocked                                                                   | Finish the batch. Next one blocked      | Finish the batch. Next one blocked                                                       |
| **Bearing 1 and 2, gears, oil low, life** | Nothing moves. One "call maintenance" line after the batch | Nothing moves. One line after the batch                                                              | Nothing moves. One line after the batch | Nothing moves. One line after the batch                                                  |
| **Monitoring fault**                      | Text. Nothing stops                                        | Text. Nothing stops                                                                                  | Text. Nothing stops                     | Text. Nothing stops                                                                      |

**Why not half speed.** It suited a screw conveyor. Here almost every speed below 58 rpm breaks something, and half speed breaks three things at once:

| **Output speed**       | **What happens there**                                                                                                                                                                    |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **66 to 68 rpm**       | Feed rate is validated at 66 rpm and above. Needed in feed                                                                                                                                |
| **58 rpm**             | Solids stay up (57 observed). Oil flow 3.7 L/min against 3.15 needed. Lowest speed this design uses                                                                                       |
| **Under 57 rpm**       | Solids settle                                                                                                                                                                             |
| **40 to 53 rpm**       | The shaft shakes. The 45 rpm trials were here                                                                                                                                             |
| **Under 50 rpm**       | The oil pump turns with the gearbox and no longer feeds all four points                                                                                                                   |
| **34 rpm, half speed** | Solids down, under the 40 rpm that cooling alone needs, and oil flow only 2.1 L/min. In feed this leads towards the loss of agitation case in your HAZOP: 11 minutes to relief valve lift |

**Oil lost in feed or digest is the hard case.** Your document needs about 90 minutes of suspended running to react out the bromide. Without oil, three drives lasted 35, 40 and 50 minutes. Slowing to 58 rpm stretches the shortest of these to about 41. The design gives up the gearbox to protect the batch, but it cannot promise 90 minutes. So the shift lead needs a set time to decide on the quench. We suggest 25 minutes. That is Michelle's call.

**A gap you may want to take to your HAZOP.** I-204-7 acts when the VFD stops running. If a coupling or a blade fails, the VFD keeps running and I-204-7 does not act. This package closes the feed in that case. It is not a safety-rated system, so please do not take credit for it. Your three SIL 1 interlocks are not touched. Nothing in the package restarts the agitator. After the 28 August incident, restarting on settled solids is a step for your own procedure.

#### 8. Five years between overhauls

|                                                           | **L10 life of the lower bearing** | **Chance of failure within 5 years** |
|-----------------------------------------------------------|-----------------------------------|--------------------------------------|
| **As R-204 runs today**                                   | 1.5 years                         | 46%                                  |
| **58 rpm in cool-down and transfer (this design)**        | 2.9 years                         | 22%                                  |
| **If transfer cost no life at all**                       | 4.6 years                         | 11%                                  |
| **Catalog selection, at your 6,830 running hours a year** | 3.7 years                         | 15%                                  |

L10 is the life nine bearings in ten should reach. It comes from the April strain test, your 404 batches (351 a year), and the standard bearing life formula. Monitoring tells you when a bearing is failing. It does not make it last longer; only the lower speed does that.

**The real odds are worse than 22%.** At 1.4 m level the load goes above half the bearing's rating almost half the time at 68 rpm, and the formula is hopeful there. The field agrees. If the six failed drives had gained as much as this design gives R-204 (1.9 times), they would have failed at 34 to 48 months. The bearing now in R-204 would have failed at about 28. None reaches 60.

**What we can stand behind:**

- A planned change of the lower bearing and its seal every second July, three days on deck. At two years about 0.70 of an L10 life is used, and about 1 in 17 will fail earlier by the formula.

- If one does fail early, about eight weeks' notice from the first warning. The shortest of the three histories was 59 days.

- No fixed overhaul date for the rest of the gearbox. We have not calculated those parts. Bevel gears were returned at 71 and 80 months, but high speed bearings as early as 17. We watch them and act on what we see.

A five-year L10 at this duty needs a bearing rated at about 156 kN in place of 132, or less bending in transfer. Either is a gearbox or agitator change, outside this package. We can quote it separately.

#### 9. Nuisance stops, and what we need from you

**One nuisance stop a year.** Only one alarm can stop the agitator, and never in feed or digest. A false one needs the pressure transmitter to read low while still looking healthy. We assume that less than once in 50 years. A broken wire raises a text and stops nothing. A false feed hold should cost time and not the batch, once the shift lead resets it.

|       | **Decision needed**                                                                                                                                                                                     | **From** |
|-------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| **1** | Change the lower bearing in early June, not July, and stop starting batches at 0.20 g                                                                                                                   | Glenda   |
| **2** | Budget a lower bearing change every second July in place of five years                                                                                                                                  | Glenda   |
| **3** | 58 rpm in phases 50 and 60, after one observed transfer                                                                                                                                                 | Michelle |
| **4** | How long to run without oil in feed or digest before the quench decision                                                                                                                                | Michelle |
| **5** | DCS blocks: ignore a stop request in phases 30 and 40. Accept a speed limit only in 50 and 60, or with the feed held, and never under 58 rpm. Drop the limit and raise an alarm if the node goes silent | Michelle |
| **6** | Agreement that the node may stop the agitator in phase 60 on loss of oil, at the cost of a plugged nozzle. One reset button for the feed hold. A 24 V supply and network point on the deck              | Both     |

#### 10. Going live, and what we assumed

| **When**                            | **What**                                                                                                                                |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| **Now**                             | Order the bearing kit and the monitoring parts. Both take three weeks. Start the three-day readings                                     |
| **22 May to 1 June**                | R-204 reaches 0.20 g on past pattern. Finish the batch and stop there                                                                   |
| **About 3 June**                    | Change the bearing. Fit the sensors and the node in the same outage if the parts are in. If not, fit them in your 6 to 10 July shutdown |
| **From the first day**              | The node monitors and raises texts. It moves nothing                                                                                    |
| **After your management of change** | Speed limit, feed hold, stop and batch block go live, after a joint test of each on water                                               |
| **After 30 batches**                | Final limits for the high speed bearings, gears and shaft position. These need a baseline on the new bearing                            |

**We assumed:**

- The six failed drives had a duty like R-204's. All were in similar batch service, but we do not have their levels or hours.

- Level is 2.3 m through charge and rises steadily to full during feed. This changes the bearing life very little.

- Bearing lives scatter as the standard assumes (Weibull slope 1.5).

- The oil sensors fit the existing manifold and sump ports.

- The 15 °C cold-start block and the hot-oil pressure correction are our estimates. We will check both on R-204.

## HRA-7\_R-204\_VN-8\_node\_workbook.xlsx

[Open the file](output/HRA-7_R-204_VN-8_node_workbook.xlsx) · Excel workbook, 154 KB

**Sheet: Read me**

| HRA-7 self-monitoring package, R-204: node and purchasing workbook |   |   |
|---|---|---|
| Goes with the design document. Benjamin: Channels to DCS writes, and Commissioning. Joan: Parts. Rev A, for check 22 May 2026. Internal: has our prices and returns. |   |   |
| Main results |   |   |
| Item | Value | Where it comes from |
| L10 life as run today (years) | 1.5398 | Life counter. Shortest field return was 18 months |
| L10 life with this design (years) | 2.8708 | Life counter. 58 rpm in cool-down and transfer |
| Chance of failure inside 5 years, this design | 0.2151 | At least. The field has been harder than the formula |
| Planned bearing change (years) | 2.0096 | At 0.70 L10 lives used. In practice every second July |
| Life already used by R-204 | 0.7487 | 404 batches to 27 April 2026 |
| R-204 bearing: earliest likely stop | 2026-05-30 19:14 | Route trend, from the 28 April capture |
| R-204 bearing: latest of the three | 2026-06-21 00:16 | Before the 6 July shutdown |
| Parts per drive (USD) | 3740 | Parts. Target 4,000 |
| Sheets |   |   |
| Sheet | For | Content |
| Channels | Benjamin | What is wired to each input |
| Capture | Benjamin | Sample rate, length, gates, relays |
| Bands | Benjamin | Bearing and gear lines, and the bands |
| Signals | Benjamin | Maths, accumulators, look-up tables |
| Limits | Benjamin | Every limit with its delay, and the action rules |
| Actions | Benjamin, Nashaway | Alarm by batch phase, operator texts |
| DCS writes | Benjamin, Nashaway | Healthy values and what happens if the node dies |
| Strain data | Check | TR-2604 by burst |
| Batch history | Check | Life used, 404 batches |
| Life counter | Check | Bearing life and the five year answer |
| Route trend | Check | Three failures, and R-204 |
| Oil flow | Check | Pressure limit, lowest speed, time without oil |
| Parts | Joan | Parts, cost, order dates |
| Commissioning | Benjamin | Bench and site tests with expected values |
| Assumptions |   |   |
| No. | Confirm with | Assumption |
| 1 | Michelle Fisher | Solids stay suspended at 58 rpm below LT 1.5 m. She observed 57 rpm at full level and at 1.5 m. Below that has not been watched |
| 2 | Michelle Fisher | "Stop permitted on safety grounds" in phase 60 means the node may stop the agitator there. The cost is a plugged nozzle |
| 3 | Michelle Fisher | Level is 2.3 m through charge and rises evenly to full in the feed. The effect on life is small |
| 4 | Benjamin Le | VN-8 maths runs at the 100 Hz analog scan. If it runs at 1 s, use ACC2 as the life counter |
| 5 | Jesse Martin | The returned drives had a duty like R-204. The list does not say how many of the 214 drives pump out with the agitator on |
| 6 | Jesse Martin | R-204 has a shaft ground ring. RMA-2301 was lost without one |
| 7 | Silvia Schultz | k and c hold after the bearing change if the shaft goes back clocked as it was |
| 8 | Zachary Barnes | Weibull slope 1.5, viscosity data, and the limits marked as assumed in the Basis column (R03, R12) |
| 9 | Nashaway | 24 VDC and a network drop at the agitator deck |
| 10 | Joan Adams | Certificates for O3 (T-code) and K1 (gas groups) |
| Yellow cell = input or set point. Green cell = calculated. Change set points here first, then in the node, so the two agree. |   |   |

**Sheet: Channels**

| Channel list |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One VN-8. All four analog inputs, both dynamic inputs and both digital inputs are used. Everything else comes over Modbus TCP. |   |   |   |   |   |   |   |   |
| Tag | VN-8 input | Measures | Where | Part ref | Signal | Scaling | Set-up notes | Why this one |
| VT-1 | Dynamic 1 | Vibration, LS lower bearing | LS lower bearing housing, cast M6 boss, radial, gear side. Same spot as CAP-01 to 03 | A1 | IEPE 100 mV/g | 10.0 g/V | Stud in the spot-faced boss, 2 m max free cable. Do not use a magnet | The bearing that kills these drives. The 2 to 5 kHz band used for the route readings needs the A1. A2 stops at 2.5 kHz |
| VT-2 | Dynamic 2 | Vibration, HS bearings and bevel mesh | HS inner bearing housing (21-4401), cast M6 boss, radial, horizontal | A1 | IEPE 100 mV/g | 10.0 g/V | As VT-1 | Covers the HS bearings (3 returns) and bevel set (2 returns) |
| ZT-X | Analog 1 | Shaft position X, for bending moment | Tapped pad under the housing inside the pedestal, sighting the output shaft 210 mm below the LS lower bearing | P1 | 4-20 mA | 0 to 2000 um = 4 to 20 mA (125 um/mA) | Gap 1.10 mm +/-0.05 with the shaft hanging free. Same X and Y directions as TR-2604. Lock-wire the bracket | Bending is what loads the LS lower bearing. The VFD torque cannot see it: torque falls in the transfer while bending triples |
| ZT-Y | Analog 2 | Shaft position Y, for bending moment | Second pad, 90 degrees from ZT-X | P1 | 4-20 mA | 0 to 2000 um = 4 to 20 mA (125 um/mA) | As ZT-X | Two are needed for the size of the moment |
| PT-1 | Analog 3 | Oil manifold pressure | Tee at the manifold, with the existing pressure light | O1 | 4-20 mA | 0 to 6 bar = 4 to 20 mA (0.375 bar/mA) | Keep the pressure light. The operator uses it to confirm | Loss of oil destroys the bevel set in 35 to 50 min. Pressure shows it in seconds, temperature does not |
| TT-1 | Analog 4 | Sump oil temperature | Sump, below oil level, away from the LS gear | O2 | 4-20 mA | 0 to 150 C = 4 to 20 mA. CONFIRM range on the O2 as supplied |   | Corrects the pressure limit for oil viscosity, and blocks a cold start |
| ST-1 | DI-1 | HS shaft speed, 1 pulse/rev | GEARBOX half of the HS coupling | S1 | Pulse | Output rpm = pulses/min / 26.2255 | Must be on the gearbox half. On the motor half it cannot show a broken insert | Order tracking for VT-1 and VT-2. Shows whether a lost load is the coupling or the impeller |
| LS-1 | DI-2 | Sump oil level low | Sump side port | O3 | Contact, closed = level OK | Open = low, or wire broken |   | Ten of 27 returns are the output seal. Cheap repairs, but the same leak can run the pump and the LS lower bearing short of oil |
| Read over Modbus TCP (1 s) |   |   |   |   |   |   |   |   |
| Tag | Source | Use |   |   |   |   |   |   |
| PHASE\_204 | DCS | Selects the action column. Stale or not a listed value = treat as phase 30 |   |   |   |   |   |   |
| LT2043\_PV | DCS | Level, gates and load table |   |   |   |   |   |   |
| FV2041\_POS | DCS | Confirms the feed is shut before the speed is eased after oil loss |   |   |   |   |   |   |
| TT2046\_PV | DCS | Trend only |   |   |   |   |   |   |
| AG204\_SPD | DCS | Output rpm, speed gates |   |   |   |   |   |   |
| AG204\_TQ | DCS | VFD torque %, gives output torque and loss of agitation |   |   |   |   |   |   |

**Sheet: Capture**

| Capture settings |   |   |   |
|---|---|---|---|
| Load this profile before power is put to the relays. The factory default must not be left in: see the right-hand column. |   |   |   |
| Setting | Set to | Factory default | Reason |
| Sample rate, both dynamic inputs (Hz) | 12800 | 25600 | Usable bandwidth is 0.4 x rate = 5,120 Hz. Just covers the 2 to 5 kHz envelope band. 6,400 Hz does not |
| Samples per capture | 262144 | 32768 | The full memory. Length and resolution below follow from it |
| Capture length (s) | 20.48 | 1.28 | 23 turns of the output shaft. The default gives 1.5 turns |
| Line spacing (Hz) | 0.0488 | 0.7812 | LS lower inner race 19.5 Hz and 3 x INT shaft 20.2 Hz are 0.67 Hz apart. The default cannot split them |
| Hann main lobe width, 4 lines (Hz) | 0.1953 | 3.125 | Has to be well under 0.67 Hz |
| New, healthy drive (CAP-01) reads at BPFI (g) | 0.0011 | 0.018 to 0.023 | Read from CAP-01 both ways. On the default length a healthy drive would stand in BRG-1 alarm, fed by the 3 x INT line |
| R-204 on 28 April (CAP-02) reads at BPFI (g) | 0.0433 | 0.025 to 0.064 | Default length scatters by more than two to one between captures |
| Interval | 10 min | 10 min | Fine for a fault that doubles every 12 to 16 days. The fast faults use the analog channels |
| Envelope band-pass (Hz) | 2000 to 5000 | n/a | Same as the route sheet, so the three failure histories apply directly |
| Envelope window / amplitude | Hann, peak amplitude, g | n/a | Same as the route sheet |
| Order tracking | On, from DI-1. LS order = HS order x 26.2255 | Off | Speed wanders +/-0.2% |
| BPFI search band (LS orders) | 17.10 to 17.45 | n/a | Measured 17.24, calculated 17.29. Keeps out 3 x INT at 17.83 |
| Velocity overall | 10 to 1000 Hz rms, kept on both inputs | 10 to 1000 Hz rms | For comparison with the contractor route only. It moved in the last week of the three logged failures, no earlier |
| Gate for bearing and gear trends | 66 to 70 rpm, LT 2.8 m or above, PHASE 30 or 40 | None | The condition the route data was taken in. At 58 rpm the same defect reads 0.028 g instead of 0.043 g. Do not trend ungated captures |
| Analog inputs | 100 Hz scan, maths run on every scan | 100 Hz | CONFIRM the maths runs at scan rate, not at 1 s. See Signals, S08 |
| Raw capture store (40) | 1 per batch, first gated capture in phase 40, plus 1 on each new alarm | Last 40 | About six weeks of batches kept |
| Relay 1 and relay 2 | NOT WIRED, program cleared | 4.5 and 7.1 mm/s, no delay, relay 2 latched | The default would stop the agitator on one 1.28 s reading, in any phase. In feed that starts the 11 minute clock |

**Sheet: Bands**

| Bearing and gear lines, and the VN-8 bands |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. Orders are per turn of the output (LS) shaft. Change the speed in B4 to see Hz at another speed. |   |   |   |   |   |   |   |   |   |   |   |
| Output speed (rpm) | 68 |   | Ratio | 26.2255 |   | Bevel ratio | 4.4118 |   | Helical ratio | 5.9444 |   |
| Bearing | Rollers | Roller dia (mm) | Pitch dia (mm) | Angle (deg) | Shaft speed (LS orders) | BPFI (LS orders) | BPFO (LS orders) | BSF (LS orders) | BPFI (Hz) | BPFO (Hz) | BPFI (shaft orders) |
| HS inner 21-4401 | 22 | 15.5 | 112 | 14 | 26.2255 | 327.218 | 249.743 | 93.0417 | 370.847 | 283.042 | 12.4771 |
| HS outer 21-4403 | 19 | 14 | 96 | 15 | 26.2255 | 284.237 | 214.047 | 88.1318 | 322.136 | 242.587 | 10.8382 |
| INT upper 21-4430 | 21 | 19 | 128 | 15 | 5.9444 | 71.3659 | 53.4674 | 19.6118 | 80.8814 | 60.5964 | 12.0055 |
| INT lower 21-4432 | 23 | 17.5 | 131 | 14 | 5.9444 | 77.2221 | 59.5002 | 21.8754 | 87.5183 | 67.4335 | 12.9906 |
| LS upper 21-4461 | 29 | 15 | 168 | 15 | 1 | 15.7505 | 13.2495 | 5.5583 | 17.8506 | 15.0161 | 15.7505 |
| LS lower 21-4472 | 32 | 13 | 155 | 16.7 | 1 | 17.2853 | 14.7147 | 5.9231 | 19.59 | 16.6766 | 17.2853 |
| Bands to program |   |   |   |   |   |   |   |   |   |   |   |
| Band | Input | Spectrum | Center (LS orders) | Low (LS orders) | High (LS orders) | Center (Hz) | Used by | Note |   |   |   |
| 1 LS lower BPFI | VT-1 | Envelope | 17.24 | 17.1 | 17.45 | 19.5387 | R08 to R11 | Center is the measured line. Calculated value in G12 |   |   |   |
| 2 LS lower 2 x BPFI | VT-1 | Envelope | 34.48 | 34.2 | 34.9 | 39.0773 | Trend |   |   |   |   |
| 3 LS lower 3 x BPFI | VT-1 | Envelope | 51.72 | 51.3 | 52.35 | 58.616 | Trend |   |   |   |   |
| 4 LS lower BPFO | VT-1 | Envelope | 14.7147 | 14.5675 | 14.8618 | 16.6766 | R08 to R11 (higher of 1 and 4) |   |   |   |   |
| 5 LS upper BPFI | VT-1 | Envelope | 15.7505 | 15.593 | 15.908 | 17.8506 | R15 |   |   |   |   |
| 6 LS upper BPFO | VT-1 | Envelope | 13.2495 | 13.117 | 13.382 | 15.0161 | R15 |   |   |   |   |
| 7 3 x INT shaft (reference) | VT-1 | Envelope | 17.8333 | 17.7442 | 17.9225 | 20.2111 | Trend | Present on a healthy drive at 0.024 g. Not a fault. LS lower BSF (5.92) sits on 1 x INT (5.94) and cannot be used |   |   |   |
| 8 Helical mesh | VT-1 | Velocity | 107 | 105.5 | 108.5 | 121.267 | R16 |   |   |   |   |
| 1 HS inner BPFI | VT-2 | Envelope | 327.218 | 323.946 | 330.49 | 370.847 | R15 |   |   |   |   |
| 2 HS inner BPFO | VT-2 | Envelope | 249.743 | 247.245 | 252.24 | 283.042 | R15 |   |   |   |   |
| 3 HS outer BPFI | VT-2 | Envelope | 284.237 | 281.395 | 287.08 | 322.136 | R15 |   |   |   |   |
| 4 HS outer BPFO | VT-2 | Envelope | 214.047 | 211.906 | 216.187 | 242.587 | R15 |   |   |   |   |
| 5 Bevel mesh 17 x HS | VT-2 | Velocity | 445.833 | 393.382 | 498.284 | 505.278 | R16 | Includes the first two HS sidebands |   |   |   |
| 6 1 x HS | VT-2 | Velocity | 26.2255 | 25.701 | 26.75 | 29.7222 | Trend | Coupling and motor alignment |   |   |   |

**Sheet: Signals**

| Derived signals (VN-8 maths) |   |   |   |   |   |
|---|---|---|---|---|---|
| Write them in this order. Constants are linked to the calculation sheets. |   |   |   |   |   |
| No. | Signal | Formula for the node | Constant | Unit | Notes |
| S01 | x, y | x = ZT-X - mean60(ZT-X); y the same. Hold the mean when the agitator is below 30 rpm |   | um | Takes out gap setting and temperature drift |
| S02 | r | r = (x^2 + y^2)^0.5 |   | um |   |
| S03a | M | M = max(0, r / k - c)      k = | 11.186 | kNm | k from TR-2604: 11.19 um per kNm, the same within 2% in all 22 running bursts |
| S03b |   | c = | 2.3 | kNm | Target runout on this shaft is 31 um. Left in, it adds a quarter to three quarters to the life used. c takes it out to within 2% at 56 rpm and above and LT 0.8 m and above. It holds while the shaft stays clocked to the impeller as it was in April. Re-check by slow roll after the bearing change |
| S04a | T | T = m x AG204\_TQ + b      m = | 0.1271 | kNm | Fitted to TR-2604, residual under 0.01 kNm |
| S04b |   | b = | -0.2795 | kNm |   |
| S05 | P | P = 2.85 M + 0.60 T + 8 |   | kN | BC-HRA7-03 |
| S06 | Life rate | dD/dt = (P / C)^(10/3) x rpm / 60 / 1,000,000      C = | 132 | per s | On every 100 Hz scan. rpm from ST-1 |
| S07 | D (ACC1) | Accumulate S06. Reset to 0 when the LS lower bearing is changed. If the node goes in before the change, preload 0.75 and add the batches since 27 April |   | L10 lives | 1.00 = one L10 life |
| S08 | D shadow (ACC2) | Same, with P from table LUT-1 x speed correction instead of the probes |   | L10 lives | Takes over from S07 if a probe is BAD. Call maintenance if the two differ by more than 25% over 10 batches. If the maths only runs at 1 s, use ACC2 as the life counter: averaging M before the power loses up to 35% of the life used |
| S09 | Expected torque | T%exp = 84.75 x (rpm / 68)^2. Valid at LT 2.3 m and above |   | % | Below 2.3 m the torque falls with level (5% at 0.5 m). Not a fault |
| S10 | M expected | Mexp = LUT-2 x (rpm / 68)^2 |   | kNm rms | rms over 10 min |
| S11 | Expected oil pressure | Pexp = a f1 Q + b Q^2. Q from LUT-4, f1 = the smaller of 1 and f (LUT-3)      a = | 0.2989 | bar | Corrects for hot oil: at 75 C and 58 rpm healthy pressure is only about 1.4 bar. Below 60 C the 60 C curve is used, so thick oil at start-up cannot raise a false alarm |
| S11b |   | b = | 0.059 |   |   |
| S12 | Estimated oil flow | Qest = (-a f + (a^2 f^2 + 4 b PT-1)^0.5) / (2 b), with f from LUT-3 |   | L/min | Needed: 3.15 L/min for the four points |
| S13 | Coupling slip | Slip = 1 - (ST-1 rpm / 26.2255) / AG204\_SPD |   | - | Text only: over 0.1 with torque lost = coupling. Near 0 with torque lost = impeller or shaft |
| S14 | Shaft shift | Distance of the 60 min mean of ZT-X, ZT-Y from the baseline pair, in phase 40 |   | um | Shows the bearing opening up. Baseline set at commissioning |
| Accumulators (8 available) |   |   |   |   |   |
| No. | Name | Content |   |   |   |
| 1 | D\_LSlower | Life used, LS lower bearing, from the probes |   |   |   |
| 2 | D\_LSlower\_tbl | Life used, from the table |   |   |   |
| 3 | h\_oil | Running hours since oil change (limit 4,000 h) |   |   |   |
| 4 | rev\_LS | Output shaft turns since bearing change |   |   |   |
| 5 | h\_band | Hours at 40 to 53 rpm |   |   |   |
| 6 | n\_batch | Batches since bearing change |   |   |   |
| 7 | h\_xfer | Hours in phase 60 with the agitator on |   |   |   |
| 8 | spare |   |   |   |   |
| Look-up tables for the node |   |   |   |   |   |
| LUT-1 and LUT-2 at 68 rpm. Straight line between points. For another speed: P = 8 + (P68 - 8) x (rpm/68)^2 and M = M68 x (rpm/68)^2. Checked against bursts B20 to B22, within 2% on P. |   |   |   |   |   |
|   | Level LT-2043 (m) | LUT-1 equivalent load P at 68 rpm (kN) | LUT-2 M rms | Oil temp (C) | LUT-3 viscosity factor f |
|   | 0.5 | 16.859 | 2.997 | 15 | 18.9745 |
|   | 0.8 | 28.41 | 6.624 | 20 | 12.3748 |
|   | 1.1 | 57.656 | 15.625 | 30 | 5.7524 |
|   | 1.4 | 73.696 | 20.275 | 40 | 2.961 |
|   | 1.7 | 68.721 | 18.345 | 50 | 1.66 |
|   | 2 | 50.509 | 12.247 | 55 | 1.2778 |
|   | 2.3 | 36.848 | 7.722 | 60 | 1 |
|   | 2.6 | 34.328 | 6.86 | 65 | 0.7945 |
|   | 3.1 | 33.872 | 6.699 | 75 | 0.5224 |
|   |   |   |   | 82 | 0.4009 |
| LUT-4, pump delivery against motor speed: Oil flow sheet, rows 6 to 10. |   |   |   |   |   |

**Sheet: Limits**

| Limits and rules |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 29 of the 32 rules. R01 to R21 decide what is wrong. R22 to R29 decide what is done about it, by phase. Yellow cells are the set points. |   |   |   |   |   |   |   |   |   |   |
| Rule | Alarm | Signal | Enabled when | Limit | Unit | On delay | Clears at | Off delay / latch | Goes to | Basis |
| R01 | OIL-LOST | PT-1 / Pexp (S11), below limit | Over 30 rpm for more than 60 s, PT-1 not BAD | 0.5 | ratio | 10 s | - | Latched, reset at the node | R22 to R27, ALM\_DRV\_1 | 1.2 bar at 68 rpm and 60 C. Three drives ran on for 35 to 50 min and were damaged. RMA-2508 stopped in 4 min: gears fine |
| R02 | OIL-LOW | Qest (S12), below limit | 55 rpm or more, oil 45 C or more | 3.15 | L/min | 10 min | 3.3 | 10 min | Call maintenance | Sum of the four feed points. Normal at 68 rpm is 4.36. Blocked strainer or worn pump |
| R03 | OIL-COLD | TT-1, below limit | Agitator stopped | 15 | C | 60 s | 18 | 60 s | BATCH\_INH, ALM\_DRV\_4 | RMA-2339, pump cavitated at 4 C. 320 oil at 15 C is about 19 times as thick as at 60 C. 15 C is assumed, confirm with the pump maker |
| R04 | OIL-HOT | TT-1, above limit | Always | 82 | C | 15 min | 78 | 15 min | ALM\_DRV\_6, call maintenance | Normal 55 to 75 C. Back-up only, it is late |
| R05 | OIL-LEVEL | LS-1 open | Always | open | - | 10 min | closed | 10 min | ALM\_DRV\_6, call maintenance | Delay rides over sloshing and oil draining back |
| R06 | AGI-LOST | AG204\_TQ / T%exp (S09), below limit | 55 rpm or more, LT 2.3 m or above, tag fresh | 0.25 | ratio | 5 s | - | Latched, reset at the node | R22, R27, ALM\_DRV\_2 | Coupling insert (RMA-2105), shaft or impeller gone. VFD keeps running, so I-204-7 does not act |
| R07 | AGI-LOW | AG204\_TQ / T%exp (S09), below limit | as R06 | 0.7 | ratio | 60 s | - | Latched, reset at the node | R22, R27, ALM\_DRV\_2 | RMA-2430 ran at 40% with two blades gone. Lowest feed average in 404 batches is 83%, against 85% expected |
| R08 | BRG-1 | VT-1 band 1 or 4, 60 min mean, above limit | Capture gate | 0.01 | g | 2 h gated | 0.007 | 24 h | Call maintenance | Healthy 0.001 to 0.002. The three logged failures had 59, 70 and 86 days left from here. Kit lead time is 21 |
| R09 | BRG-2 | as R08 | Capture gate | 0.05 | g | 2 h gated | 0.035 | 24 h | Call maintenance | 31, 37 and 51 days left. Last point where a 21 day kit still arrives in time |
| R10 | BRG-3 | VT-1 band 1 or 4, 60 min mean, above limit, OR velocity 60 min mean at 2.3 mm/s or more | Capture gate | 0.2 | g | 1 h gated | - | Latched, reset by maintenance | R27, ALM\_DRV\_3 and 4 | 8, 11 and 19 days left, enough to finish any batch. Velocity 2.4 to 2.5 mm/s was seen one week before two of the stops. Healthy maximum 1.8 |
| R11 | BRG-4 | VT-1 velocity overall, above limit, AND last valid band 1 at 0.10 g or more; OR shaft shift (S14) at 500 um or more | Agitator over 55 rpm | 4.5 | mm/s | 15 min (2 captures) | - | Latched, reset by maintenance | R22, R27, ALM\_DRV\_3 | 6.5 to 6.7 mm/s on the day of the stop. RMA-2112: shaft dropped 4 mm. RMA-2533 ran 5 h after a 7 mm/s switch |
| R12 | SHIFT | Shaft shift S14, above limit | Phase 40, 66 to 70 rpm | 60 | um | 60 min | 40 | 24 h | Call maintenance | Burst means moved up to 8 um in TR-2604. 60 is assumed, confirm after 30 batches |
| R13 | BEND | M rms over 10 min / Mexp (S10), above limit | 55 rpm or more, LT 0.8 m or above | 1.5 | ratio | 10 min | 1.3 | 60 min | Call maintenance | 10 s values stayed within 15% of the burst rms at 56 rpm and above. Deposit, bent or damaged blade |
| R14 | SHAKE | AG204\_SPD between 40 and 53 rpm | LT 0.6 m or above | 40-53 | rpm | 60 s | outside | 5 s | ALM\_DRV\_5 | Blade passing (4 x rpm) meets the shaft frequency: 46 rpm full, about 50 rpm at 0.9 m. Three batches at 45 rpm: knocking, deck vibrating |
| R15 | HS-BRG | VT-2 bands 1 to 4, VT-1 bands 5 and 6, 60 min mean, above the higher of limit and 5 x baseline | Capture gate | 0.01 | g | 2 h gated | 70% of limit | 24 h | Call maintenance | HS failures gave 5 to 7 weeks on route vibration. No HS capture exists yet, so the baseline is set in the first 30 batches |
| R16 | GEAR | Bevel or helical mesh velocity / baseline, above limit | Capture gate | 2 | ratio | 2 h gated | 1.6 | 24 h | Call maintenance | Bevel pitting took months (RMA-2150, 2411). Baseline as R15 |
| R17 | LIFE-1 | ACC1, above limit | Always | 0.6 | L10 lives | none | reset | Latched | Call maintenance | Order the kit and book the change |
| R18 | LIFE-2 | ACC1, above limit | Always | 0.7 | L10 lives | none | reset | Latched | Call maintenance | Change the bearing. R-204 was already spalled with 0.74 used |
| R19 | OIL-CHG | ACC3, above limit | Always | 4000 | h | none | reset | Latched | Call maintenance | Data sheet. At 6,830 h a year this is every seven months |
| R20 | FAULT | Any analog BAD, IEPE bias out, no tach over 50 rpm, or DCS data older than 10 s | Always | any | - | 30 s | healthy | 60 s | ALM\_DRV\_8 | Never stops anything. The rule that uses the channel is switched off until it is healthy |
| R21 | PH-OK | PHASE\_204 is 10, 20, 30, 40, 50, 60 or 70, and data under 10 s old | Always | valid | - | 0 s | - | 0 s | R22 to R27 | If not true, act as phase 30: no stop, no speed limit |
| Action rules |   |   |   |   |   |   |   |   |   |   |
| Rule | Writes | Logic | Phase | Value |   | On delay | Clears |   | Note |   |
| R22 | FEED\_HOLD\_REQ | R01 OR R06 OR R07 OR R11 | 30, 40, or R21 false | 1 |   | 0 s | Shift lead reset | Latched | Closes feed, full cooling. A latch carried in from phase 20 holds the feed shut at the start of phase 30 |   |
| R23 | AG204\_STOP\_REQ | R01 AND R21 | 10, 20, 50 | 1 |   | 20 s | Reset at the node | Latched | 30 s after the pressure is lost |   |
| R24 | AG204\_STOP\_REQ | R01 AND R21 | 60 | 1 |   | 210 s | Reset at the node | Latched | Under 4 min in all. Gives the operator time to shut the outlet and flush the nozzle |   |
| R25 | AG204\_SPD\_LIM | R21 | 50, 60 | 58 | rpm | 0 s | Phase 70 or 10 |   | Step down 2 rpm every 10 s, so the VFD does not trip on overvoltage. Write 70 (no limit) in every other case |   |
| R26 | AG204\_SPD\_LIM | R01 AND R22 AND FV2041\_POS below 2% | 30, 40 | 58 | rpm | 30 s | with R01 |   | Oil lost with the feed shut. Stretches the drive from about 35 to 41 min. Never below 58: solids settle at 57 |   |
| R27 | BATCH\_INH | R01 OR R03 OR R06 OR R07 OR R10 OR R11 | all | 1 |   | 0 s | with the alarm |   | Next batch only. The one running carries on |   |
| R28 | ALM\_DRV\_7 | R02, R04, R05, R08, R09, R12, R13, R15 to R19 | 70 | 1 |   | 0 s | Acknowledge |   | One line at the end of the batch, so operators are not disturbed |   |
| R29 | ALM\_DRV\_5 | AG204\_SPD below 66 rpm AND NOT R22 | 30 | 66 | rpm | 60 s | 66 rpm | 5 s | Feed rate is validated at 66 rpm or above. Catches a speed limit that did not release |   |
| AG204\_STOP\_REQ is never written in phase 30 or 40, or when the phase is not known. No rule restarts the agitator. |   |   |   |   |   |   |   |   |   |   |
| All delays run in the node. "Gated" hours count only while the enabling condition is true. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Actions**

| What happens on each alarm in each batch phase |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Read across. Red = the node stops the agitator or shuts the feed. Orange = it limits speed or blocks the next batch. Every box not marked "AUTO" is information only. |   |   |   |   |   |   |   |
| Alarm | 10 / 20 Charge and heat | 30 Feed | 40 Digest | 50 Cool-down | 60 Transfer | 70 Heel and rinse | Who does what |
| No alarm | Recipe speed | Recipe speed, limit written as 70 (none) | Recipe speed, limit written as 70 (none) | AUTO speed limit 58 rpm | AUTO speed limit 58 rpm | Limit released to 70 | - |
| OIL-LOST | AUTO stop at 30 s. AUTO block next batch | AUTO feed hold and full cooling at once. Agitator KEEPS RUNNING. AUTO 58 rpm when the feed valve is shut. AUTO block next batch | AUTO feed hold and full cooling at once. Agitator KEEPS RUNNING. AUTO 58 rpm. AUTO block next batch | AUTO stop at 30 s. AUTO block next batch | AUTO stop just under 4 min. AUTO block next batch | Agitator is off. AUTO block next batch | Operator checks the pressure light. In 30 and 40 the shift lead decides on quench by the time Michelle Fisher sets (draft: 25 min). The drive may last only 35 min. In 60: shut the outlet, flush the nozzle |
| AGI-LOST / AGI-LOW | Text. AUTO block next batch. Latch holds the feed shut if phase 30 starts | AUTO feed hold and full cooling at once. Motor left running. AUTO block next batch | AUTO feed hold and full cooling at once. Motor left running. AUTO block next batch | Text. AUTO block next batch | Not active below LT 2.3 m: low torque is normal there | - | Operator: do NOT stop and restart. Restart only on the process safety procedure (IR-25-061) |
| BRG-4 | Text. AUTO block next batch. Latch holds the feed shut if phase 30 starts | AUTO feed hold and full cooling. Agitator KEEPS RUNNING. AUTO block next batch | AUTO feed hold and full cooling. Agitator KEEPS RUNNING. AUTO block next batch | Text: stop when cooled if transfer can wait. AUTO block next batch | Text: finish the transfer, then stop. AUTO block next batch | AUTO block next batch | Maintenance changes the bearing before the next batch |
| BRG-3 | Text: finish this batch. AUTO block next batch | Text: finish this batch. AUTO block next batch | Text: finish this batch. AUTO block next batch | Text: finish this batch. AUTO block next batch | Text: finish this batch. AUTO block next batch | AUTO block next batch | Maintenance changes the bearing before the next batch |
| BRG-2 | - | - | - | - | - | Call maintenance line | Fix the date of the change within three weeks |
| BRG-1 | - | - | - | - | - | Call maintenance line | Greendale ships a 21-4471 kit. Plan the change within six weeks |
| SHAKE (40 to 53 rpm) | Text: go to 58 or 68 rpm | Text | Text | Text | Text | - | Operator changes the speed |
| OIL-COLD | AUTO block start of the batch | - | - | - | - | AUTO block start of the batch | Site warms the drive. Clears itself at 18 C |
| OIL-HOT, OIL-LEVEL | Text | Text | Text | Text | Text | Call maintenance line | Operator looks for a leak or a blocked cooler face. Maintenance tops up after the batch |
| OIL-LOW | - | - | - | - | - | Call maintenance line | Clean the suction strainer before the next batch |
| SHIFT, BEND, HS-BRG, GEAR | - | - | - | - | - | Call maintenance line | Pull the stored raw capture and send it to Greendale |
| LIFE-1, LIFE-2, OIL-CHG | - | - | - | - | - | Call maintenance line | LIFE-1: order kit, book. LIFE-2: change bearing |
| FAULT | Text. No trip. Limit written as 70 if the phase is not known | Text. No trip. No speed limit | Text. No trip. No speed limit | Text. No trip | Text. No trip | Call maintenance line | Maintenance fixes the channel |
| Operator screen texts |   |   |   |   |   |   |   |
| Tag | Sent by | Text |   |   |   |   |   |
| ALM\_DRV\_1 | R01 | DRIVE OIL LOST. CHECK PRESSURE LIGHT. IN FEED OR DIGEST KEEP AGITATOR RUNNING, CALL SHIFT LEAD |   |   |   |   |   |
| ALM\_DRV\_2 | R06, R07 | AGITATION LOST. FEED HELD. DO NOT STOP AND RESTART AGITATOR |   |   |   |   |   |
| ALM\_DRV\_3 | R10, R11 | DRIVE BEARING: FINISH THIS BATCH, THEN MAINTENANCE |   |   |   |   |   |
| ALM\_DRV\_4 | R27 | NEXT BATCH BLOCKED BY DRIVE |   |   |   |   |   |
| ALM\_DRV\_5 | R14, R29 | AGITATOR SPEED WRONG: USE 58 OR 68 (68 IN FEED) |   |   |   |   |   |
| ALM\_DRV\_6 | R04, R05 | DRIVE OIL LEVEL OR TEMPERATURE: LOOK FOR LEAK |   |   |   |   |   |
| ALM\_DRV\_7 | R28 | DRIVE: CALL MAINTENANCE, NO OPERATOR ACTION |   |   |   |   |   |
| ALM\_DRV\_8 | R20 | DRIVE MONITORING FAULT, DRIVE NOT AFFECTED |   |   |   |   |   |

**Sheet: DCS writes**

| DCS writes: healthy value, last will, and the block we ask Nashaway to add |   |   |   |   |
|---|---|---|---|---|
| All need Michelle Fisher's sign-off through management of change. |   |   |   |   |
| Tag | Healthy value | If the node dies | Written by | Asked of Nashaway in the DCS |
| AG204\_SPD\_LIM | 70 | DCS uses 70 (no limit) | R25, R26 | Accept a value under 70 only in phase 50 or 60, or in 30 and 40 with FEED\_HOLD active. Never accept under 58 |
| AG204\_STOP\_REQ | 0 | DCS uses 0 | R23, R24 | Ignore in phases 30 and 40 |
| FEED\_HOLD\_REQ | 0 | DCS uses last value | R22 | One reset button for the shift lead |
| BATCH\_INH | 0 | DCS uses last value | R27 | Show the reason from ALM\_DRV\_4 |
| ALM\_DRV\_1 to 8 | 0 | Comms alarm after 10 s | See Actions | Comms time-out alarm on the VN-8 |

**Sheet: Life counter**

| LS lower bearing life, 21-4472 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. Yellow = inputs. Green = results. Change a speed, level or load and the answer follows. |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |
| Dynamic rating C (kN) |   | 132 | DS-HRA7 |   |   |   |   |   |   |   |   |   |
| Load: factor on M (kN per kNm) |   | 2.85 | BC-HRA7-03 |   |   |   |   |   |   |   |   |   |
| Load: factor on T (kN per kNm) |   | 0.6 | BC-HRA7-03 |   |   |   |   |   |   |   |   |   |
| Load: constant (kN) |   | 8 | BC-HRA7-03 |   |   |   |   |   |   |   |   |   |
| Life exponent, roller bearing |   | 3.3333 | ISO 281 |   |   |   |   |   |   |   |   |   |
| Weibull slope |   | 1.5 | ISO 281, assumed. Spread of life between bearings |   |   |   |   |   |   |   |   |   |
| Probe constant k (um per kNm) |   | 11.186 | TR-2604, all running bursts |   |   |   |   |   |   |   |   |   |
| Target runout, slow roll B00 (um) |   | 31.2 | TR-2604 B00 |   |   |   |   |   |   |   |   |   |
| Runout offset c (kNm) |   | 2.3 | Fitted so the probe counter matches the strain counter within 2% at 56 rpm, LT 0.8 m and above |   |   |   |   |   |   |   |   |   |
| Output torque from VFD: slope (kNm per %) |   | 0.1271 | TR-2604, 23 bursts |   |   |   |   |   |   |   |   |   |
| Output torque from VFD: offset (kNm) |   | -0.2795 | TR-2604 |   |   |   |   |   |   |   |   |   |
| Batches per year |   | 351.209 | R-204 history |   |   |   |   |   |   |   |   |   |
| Agitator hours per year |   | 6828.15 | R-204 history |   |   |   |   |   |   |   |   |   |
| Change bearing at (L10 lives used) |   | 0.7 | Limit R18 |   |   |   |   |   |   |   |   |   |
| LT at start of transfer (m) |   | 3.09 | Average |   |   |   |   |   |   |   |   |   |
| LT at agitator stop (m) |   | 0.5 | Average |   |   |   |   |   |   |   |   |   |
| LT through charge, and at feed start (m) |   | 2.3 | Assumed. Agitator starts above 2.3 m. Level not in the extract |   |   |   |   |   |   |   |   |   |
| Life used per hour at fixed levels, 68 rpm |   |   |   |   |   |   |   |   |   |   |   |   |
| At the charge level |   | 0.0001 |   |   |   |   |   |   |   |   |   |   |
| At full level |   | 0 |   |   |   |   |   |   |   |   |   |   |
| How long the bearing lasts |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | rpm in 10/20 | rpm in 30/40 | rpm in 50 | rpm in 60 | Life used: 10/20 | 30 | 40 | 50 | 60 | Total per batch | L10 life (batches) | L10 life (years) |
| As run today | 68 | 68 | 68 | 68 | 0.0001 | 0.0003 | 0.0001 | 0.0001 | 0.0012 | 0.0018 | 540.799 | 1.5398 |
| 62 rpm in cool-down and transfer (fallback) | 68 | 68 | 62 | 62 | 0.0001 | 0.0003 | 0.0001 | 0.0001 | 0.0007 | 0.0012 | 804.203 | 2.2898 |
| 60 rpm in cool-down and transfer | 68 | 68 | 60 | 60 | 0.0001 | 0.0003 | 0.0001 | 0 | 0.0005 | 0.0011 | 904.522 | 2.5755 |
| 58 rpm in transfer only | 68 | 68 | 68 | 58 | 0.0001 | 0.0003 | 0.0001 | 0.0001 | 0.0004 | 0.0011 | 950.801 | 2.7072 |
| 58 rpm in cool-down and transfer (THIS DESIGN) | 68 | 68 | 58 | 58 | 0.0001 | 0.0003 | 0.0001 | 0 | 0.0004 | 0.001 | 1008.25 | 2.8708 |
| Transfer took no life at all (limit case) | 68 | 68 | 68 | 0.001 | 0.0001 | 0.0003 | 0.0001 | 0.0001 | 0 | 0.0006 | 1605.17 | 4.5704 |
| Catalog selection: M = 6 kNm, rated torque, 68 rpm all the time |   |   |   | 68 |   |   |   |   |   | 0.0008 | 1285.95 | 3.6615 |
| What that means for five years |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Gain on today | Share of life used in transfer | Chance of failure inside 5 years | Bearing at change limit after (years) | Life used after 2 years | Chance it goes before 2 years |   |   |   |   |   |   |
| As run today | 1 | 0.6631 | 0.4602 | 1.0779 | 1.2989 | 0.1444 |   |   |   |   |   |   |
| 62 rpm in cool-down and transfer (fallback) | 1.4871 | 0.5326 | 0.2882 | 1.6029 | 0.8734 | 0.0824 |   |   |   |   |   |   |
| 58 rpm in cool-down and transfer (THIS DESIGN) | 1.8644 | 0.4323 | 0.2151 | 2.0096 | 0.6967 | 0.0594 |   |   |   |   |   |   |
| Transfer took no life at all (limit case) | 2.9681 | 0 | 0.1136 | 3.1993 | 0.4376 | 0.03 |   |   |   |   |   |   |
| Catalog selection: M = 6 kNm, rated torque, 68 rpm all the time | 2.3779 |   | 0.1548 | 2.5631 | 0.5462 | 0.0416 |   |   |   |   |   |   |
| Rating C needed for a 5 year L10 at 58 rpm in 50 and 60 (kN) | 155.906 |   |   |   |   |   |   |   |   |   |   |   |
| Check against the field |   |   |   |   |   |   |   |   |   |   |   |   |
| LS lower returns, months in service | RMA-2006 | RMA-2112 | RMA-2219 | RMA-2310 | RMA-2418 | RMA-2533 | Shortest | Longest |   |   |   |   |
| As returned (run at full speed in transfer) | 20 | 18 | 26 | 23 | 21 | 22 | 18 | 26 |   |   |   |   |
| Stretched by the gain of this design | 37.2876 | 33.5589 | 48.4739 | 42.8808 | 39.152 | 41.0164 | 33.5589 | 48.4739 |   |   |   |   |
| R-204: likely end of this bearing, months | 14.9081 | 15.6048 | stretched: | 27.7943 | 29.0934 |   |   |   |   |   |   |   |
| Assumes the returned drives had a duty like R-204. All six were in batch service, pumping out with the agitator on. None of the stretched figures reaches 60 months. |   |   |   |   |   |   |   |   |   |   |   |   |
| Load against level |   |   |   |   |   |   |   |   |   |   |   |   |
| P at 68 rpm, straight line between the strain bursts (LUT-1). Levels are the middle of 0.05 m steps. Sheet averages over this table assume the level falls at a steady rate in transfer (6 to 8 m3/h). |   |   |   |   |   |   |   |   |   |   |   |   |
| Level (m) | P at 68 rpm (kN) | P at 58 rpm (kN) | Life used per hour, 68 rpm | Life used per hour, 58 rpm |   |   |   |   |   |   |   |   |
| 0.425 | 16.859 | 14.445 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.475 | 16.859 | 14.445 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.525 | 17.8216 | 15.1453 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.575 | 19.7467 | 16.5459 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.625 | 21.6719 | 17.9464 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.675 | 23.5971 | 19.347 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.725 | 25.5222 | 20.7476 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.775 | 27.4474 | 22.1482 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.825 | 30.8472 | 24.6215 | 0 | 0 |   |   |   |   |   |   |   |   |
| 0.875 | 35.7215 | 28.1676 | 0.0001 | 0 |   |   |   |   |   |   |   |   |
| 0.925 | 40.5958 | 31.7138 | 0.0001 | 0 |   |   |   |   |   |   |   |   |

… (45 more rows in the original file)

(1 chart on this sheet)

**Sheet: Batch history**

| Life used by R-204 so far, batch by batch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times and levels from the DCS extract of 28 April. Hours and life used are live. 404 batches, 25-0061 to 26-0116. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 404 | Batches |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 420.152 | Days covered |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 351.209 | Batches per year |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 6828.15 | Agitator hours per year |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 0.7487 | Life used to 27 April 2026 (L10 lives) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | 3.0876 | Average | 0.5037 | 2.2341 | 5.5117 | 2.7281 | 2.2442 | 6.7239 |   |   |
| Batch | Agitator start | Feed start | Feed end | Digest end | Transfer start | LT start (m) | Agitator stop | LT stop (m) | Charge (h) | Feed (h) | Digest (h) | Cool (h) | Transfer (h) | Life used, batch | Life used, total |
| 25-0061 | 2025-03-03 07:20 | 2025-03-03 09:48 | 2025-03-03 14:58 | 2025-03-03 17:42 | 2025-03-03 19:48 | 3.04 | 2025-03-04 02:25 | 0.49 | 2.4667 | 5.1667 | 2.7333 | 2.1 | 6.6167 | 0.0018 | 0.0018 |
| 25-0062 | 2025-03-04 06:34 | 2025-03-04 08:38 | 2025-03-04 13:54 | 2025-03-04 16:50 | 2025-03-04 19:22 | 3.13 | 2025-03-05 02:37 | 0.49 | 2.0667 | 5.2667 | 2.9333 | 2.5333 | 7.25 | 0.0019 | 0.0038 |
| 25-0063 | 2025-03-05 05:38 | 2025-03-05 08:09 | 2025-03-05 13:30 | 2025-03-05 16:18 | 2025-03-05 18:49 | 3.06 | 2025-03-06 01:39 | 0.53 | 2.5167 | 5.35 | 2.8 | 2.5167 | 6.8333 | 0.0019 | 0.0057 |
| 25-0064 | 2025-03-06 05:22 | 2025-03-06 07:34 | 2025-03-06 12:48 | 2025-03-06 15:27 | 2025-03-06 17:55 | 3.07 | 2025-03-07 01:01 | 0.47 | 2.2 | 5.2333 | 2.65 | 2.4667 | 7.1 | 0.0019 | 0.0076 |
| 25-0065 | 2025-03-07 04:11 | 2025-03-07 06:39 | 2025-03-07 12:09 | 2025-03-07 14:53 | 2025-03-07 16:57 | 3.03 | 2025-03-08 00:39 | 0.53 | 2.4667 | 5.5 | 2.7333 | 2.0667 | 7.7 | 0.0021 | 0.0097 |
| 25-0066 | 2025-03-08 05:40 | 2025-03-08 07:57 | 2025-03-08 13:36 | 2025-03-08 16:26 | 2025-03-08 18:48 | 3.11 | 2025-03-09 01:36 | 0.5 | 2.2833 | 5.65 | 2.8333 | 2.3667 | 6.8 | 0.0019 | 0.0116 |
| 25-0067 | 2025-03-09 05:42 | 2025-03-09 07:52 | 2025-03-09 13:31 | 2025-03-09 16:06 | 2025-03-09 18:16 | 3.13 | 2025-03-10 01:19 | 0.49 | 2.1667 | 5.65 | 2.5833 | 2.1667 | 7.05 | 0.0019 | 0.0135 |
| 25-0068 | 2025-03-10 05:41 | 2025-03-10 08:09 | 2025-03-10 13:34 | 2025-03-10 16:23 | 2025-03-10 18:53 | 3.08 | 2025-03-11 02:02 | 0.5 | 2.4667 | 5.4167 | 2.8167 | 2.5 | 7.15 | 0.002 | 0.0154 |
| 25-0069 | 2025-03-11 04:14 | 2025-03-11 06:26 | 2025-03-11 11:55 | 2025-03-11 14:50 | 2025-03-11 17:23 | 3.07 | 2025-03-12 01:23 | 0.54 | 2.2 | 5.4833 | 2.9167 | 2.55 | 8 | 0.0022 | 0.0176 |
| 25-0070 | 2025-03-12 06:09 | 2025-03-12 08:38 | 2025-03-12 14:10 | 2025-03-12 16:54 | 2025-03-12 18:59 | 3.09 | 2025-03-13 02:23 | 0.5 | 2.4833 | 5.5333 | 2.7333 | 2.0833 | 7.4 | 0.002 | 0.0195 |
| 25-0071 | 2025-03-13 04:45 | 2025-03-13 06:39 | 2025-03-13 12:00 | 2025-03-13 14:39 | 2025-03-13 17:12 | 3.14 | 2025-03-13 23:54 | 0.5 | 1.9 | 5.35 | 2.65 | 2.55 | 6.7 | 0.0018 | 0.0214 |
| 25-0072 | 2025-03-14 04:29 | 2025-03-14 06:40 | 2025-03-14 11:54 | 2025-03-14 14:44 | 2025-03-14 16:59 | 3.11 | 2025-03-15 01:11 | 0.52 | 2.1833 | 5.2333 | 2.8333 | 2.25 | 8.2 | 0.0021 | 0.0235 |
| 25-0073 | 2025-03-15 03:32 | 2025-03-15 05:35 | 2025-03-15 11:14 | 2025-03-15 14:08 | 2025-03-15 16:17 | 3.07 | 2025-03-15 22:15 | 0.49 | 2.05 | 5.65 | 2.9 | 2.15 | 5.9667 | 0.0017 | 0.0252 |
| 25-0074 | 2025-03-16 02:34 | 2025-03-16 04:42 | 2025-03-16 10:28 | 2025-03-16 13:04 | 2025-03-16 15:35 | 3.09 | 2025-03-16 23:23 | 0.52 | 2.1333 | 5.7667 | 2.6 | 2.5167 | 7.8 | 0.0021 | 0.0272 |
| 25-0075 | 2025-03-17 03:10 | 2025-03-17 05:24 | 2025-03-17 10:40 | 2025-03-17 13:11 | 2025-03-17 15:28 | 3.09 | 2025-03-17 23:14 | 0.51 | 2.2333 | 5.2667 | 2.5167 | 2.2833 | 7.7667 | 0.002 | 0.0293 |
| 25-0076 | 2025-03-18 02:11 | 2025-03-18 04:28 | 2025-03-18 09:43 | 2025-03-18 12:18 | 2025-03-18 14:54 | 3.12 | 2025-03-18 21:29 | 0.54 | 2.2833 | 5.25 | 2.5833 | 2.6 | 6.5833 | 0.0018 | 0.0311 |
| 25-0077 | 2025-03-18 23:44 | 2025-03-19 01:48 | 2025-03-19 07:50 | 2025-03-19 10:24 | 2025-03-19 12:47 | 3.06 | 2025-03-19 19:46 | 0.47 | 2.0667 | 6.0333 | 2.5667 | 2.3833 | 6.9833 | 0.0019 | 0.033 |
| 25-0078 | 2025-03-19 23:20 | 2025-03-20 01:26 | 2025-03-20 06:43 | 2025-03-20 09:38 | 2025-03-20 11:40 | 3.12 | 2025-03-20 19:02 | 0.48 | 2.1 | 5.2833 | 2.9167 | 2.0333 | 7.3667 | 0.0019 | 0.035 |
| 25-0079 | 2025-03-20 22:20 | 2025-03-21 00:21 | 2025-03-21 05:51 | 2025-03-21 08:23 | 2025-03-21 10:26 | 3.08 | 2025-03-21 17:11 | 0.51 | 2.0167 | 5.5 | 2.5333 | 2.05 | 6.75 | 0.0018 | 0.0368 |
| 25-0080 | 2025-03-21 22:09 | 2025-03-22 00:07 | 2025-03-22 05:54 | 2025-03-22 08:35 | 2025-03-22 11:02 | 3.07 | 2025-03-22 17:24 | 0.51 | 1.9667 | 5.7833 | 2.6833 | 2.45 | 6.3667 | 0.0018 | 0.0386 |
| 25-0081 | 2025-03-22 21:03 | 2025-03-22 23:13 | 2025-03-23 05:01 | 2025-03-23 07:41 | 2025-03-23 10:12 | 3.08 | 2025-03-23 18:16 | 0.49 | 2.1667 | 5.8 | 2.6667 | 2.5167 | 8.0667 | 0.0021 | 0.0407 |
| 25-0082 | 2025-03-23 22:05 | 2025-03-24 00:18 | 2025-03-24 05:55 | 2025-03-24 08:29 | 2025-03-24 11:02 | 3.05 | 2025-03-24 17:55 | 0.49 | 2.2167 | 5.6167 | 2.5667 | 2.55 | 6.8833 | 0.0019 | 0.0426 |
| 25-0083 | 2025-03-24 20:10 | 2025-03-24 22:07 | 2025-03-25 03:26 | 2025-03-25 06:14 | 2025-03-25 08:19 | 3.09 | 2025-03-25 14:42 | 0.48 | 1.95 | 5.3167 | 2.8 | 2.0833 | 6.3833 | 0.0018 | 0.0444 |
| 25-0084 | 2025-03-25 17:27 | 2025-03-25 19:38 | 2025-03-26 01:22 | 2025-03-26 04:11 | 2025-03-26 06:13 | 3.07 | 2025-03-26 12:37 | 0.49 | 2.1833 | 5.7333 | 2.8167 | 2.0333 | 6.4 | 0.0018 | 0.0462 |
| 25-0085 | 2025-03-26 16:08 | 2025-03-26 18:05 | 2025-03-26 23:08 | 2025-03-27 02:04 | 2025-03-27 04:19 | 3.1 | 2025-03-27 12:24 | 0.51 | 1.95 | 5.05 | 2.9333 | 2.25 | 8.0833 | 0.0021 | 0.0482 |
| 25-0086 | 2025-03-27 16:06 | 2025-03-27 18:40 | 2025-03-28 00:07 | 2025-03-28 02:58 | 2025-03-28 05:12 | 3.09 | 2025-03-28 13:12 | 0.53 | 2.5667 | 5.45 | 2.85 | 2.2333 | 8 | 0.0021 | 0.0504 |
| 25-0087 | 2025-03-28 16:36 | 2025-03-28 19:03 | 2025-03-29 00:34 | 2025-03-29 03:31 | 2025-03-29 06:05 | 3.11 | 2025-03-29 14:11 | 0.48 | 2.45 | 5.5167 | 2.95 | 2.5667 | 8.1 | 0.0021 | 0.0525 |
| 25-0088 | 2025-03-29 16:51 | 2025-03-29 18:53 | 2025-03-30 00:39 | 2025-03-30 03:16 | 2025-03-30 05:45 | 3.03 | 2025-03-30 12:28 | 0.46 | 2.0333 | 5.7667 | 2.6167 | 2.4833 | 6.7167 | 0.0018 | 0.0544 |
| 25-0089 | 2025-03-30 17:28 | 2025-03-30 19:32 | 2025-03-31 00:59 | 2025-03-31 03:45 | 2025-03-31 05:48 | 3.15 | 2025-03-31 12:48 | 0.49 | 2.0667 | 5.45 | 2.7667 | 2.05 | 7 | 0.0019 | 0.0562 |
| 25-0090 | 2025-03-31 17:59 | 2025-03-31 20:18 | 2025-04-01 02:04 | 2025-04-01 04:56 | 2025-04-01 07:18 | 3.09 | 2025-04-01 13:38 | 0.51 | 2.3167 | 5.7667 | 2.8667 | 2.3667 | 6.3333 | 0.0018 | 0.058 |
| 25-0091 | 2025-04-01 17:36 | 2025-04-01 19:38 | 2025-04-02 01:07 | 2025-04-02 04:01 | 2025-04-02 06:20 | 3.06 | 2025-04-02 11:44 | 0.52 | 2.0333 | 5.4833 | 2.9 | 2.3167 | 5.4 | 0.0016 | 0.0597 |
| 25-0092 | 2025-04-02 15:41 | 2025-04-02 18:00 | 2025-04-02 23:41 | 2025-04-03 02:30 | 2025-04-03 04:46 | 3.09 | 2025-04-03 11:23 | 0.52 | 2.3167 | 5.6833 | 2.8167 | 2.2667 | 6.6167 | 0.0018 | 0.0615 |
| 25-0093 | 2025-04-03 14:21 | 2025-04-03 16:18 | 2025-04-03 21:34 | 2025-04-04 00:19 | 2025-04-04 02:15 | 3.06 | 2025-04-04 08:52 | 0.48 | 1.95 | 5.2667 | 2.75 | 1.9333 | 6.6167 | 0.0018 | 0.0633 |
| 25-0094 | 2025-04-04 12:23 | 2025-04-04 14:20 | 2025-04-04 19:57 | 2025-04-04 22:41 | 2025-04-05 00:51 | 3.12 | 2025-04-05 07:05 | 0.52 | 1.95 | 5.6167 | 2.7333 | 2.1667 | 6.2333 | 0.0017 | 0.0651 |
| 25-0095 | 2025-04-05 11:56 | 2025-04-05 13:55 | 2025-04-05 19:04 | 2025-04-05 21:52 | 2025-04-06 00:20 | 3.15 | 2025-04-06 08:26 | 0.46 | 1.9833 | 5.15 | 2.8 | 2.4667 | 8.1 | 0.002 | 0.0671 |
| 25-0096 | 2025-04-06 12:11 | 2025-04-06 14:15 | 2025-04-06 19:40 | 2025-04-06 22:26 | 2025-04-07 01:00 | 3.05 | 2025-04-07 08:01 | 0.47 | 2.0667 | 5.4167 | 2.7667 | 2.5667 | 7.0167 | 0.0019 | 0.069 |
| 25-0097 | 2025-04-07 12:20 | 2025-04-07 14:49 | 2025-04-07 20:18 | 2025-04-07 23:13 | 2025-04-08 01:11 | 3.07 | 2025-04-08 07:45 | 0.5 | 2.4833 | 5.4833 | 2.9167 | 1.9667 | 6.5667 | 0.0019 | 0.0708 |
| 25-0098 | 2025-04-08 10:38 | 2025-04-08 12:39 | 2025-04-08 18:04 | 2025-04-08 20:38 | 2025-04-08 23:11 | 3.13 | 2025-04-09 07:10 | 0.53 | 2.0167 | 5.4167 | 2.5667 | 2.55 | 7.9833 | 0.0021 | 0.0729 |
| 25-0099 | 2025-04-09 09:29 | 2025-04-09 11:51 | 2025-04-09 17:40 | 2025-04-09 20:36 | 2025-04-09 22:54 | 3.1 | 2025-04-10 05:32 | 0.53 | 2.3667 | 5.8167 | 2.9333 | 2.3 | 6.6333 | 0.0019 | 0.0748 |
| 25-0100 | 2025-04-10 08:11 | 2025-04-10 10:17 | 2025-04-10 15:29 | 2025-04-10 18:09 | 2025-04-10 20:17 | 3.06 | 2025-04-11 02:15 | 0.5 | 2.1 | 5.2 | 2.6667 | 2.1333 | 5.9667 | 0.0017 | 0.0765 |
| 25-0101 | 2025-04-11 06:15 | 2025-04-11 08:32 | 2025-04-11 14:05 | 2025-04-11 16:38 | 2025-04-11 18:56 | 3.15 | 2025-04-12 01:49 | 0.52 | 2.2833 | 5.55 | 2.55 | 2.3 | 6.8833 | 0.0019 | 0.0784 |
| 25-0102 | 2025-04-12 04:37 | 2025-04-12 07:11 | 2025-04-12 12:44 | 2025-04-12 15:36 | 2025-04-12 17:52 | 3.03 | 2025-04-13 01:33 | 0.5 | 2.5667 | 5.55 | 2.8667 | 2.2667 | 7.6833 | 0.0021 | 0.0804 |
| 25-0103 | 2025-04-13 03:53 | 2025-04-13 05:51 | 2025-04-13 11:24 | 2025-04-13 14:18 | 2025-04-13 16:19 | 3.13 | 2025-04-13 22:35 | 0.48 | 1.9667 | 5.55 | 2.9 | 2.0167 | 6.2667 | 0.0017 | 0.0822 |
| 25-0104 | 2025-04-14 03:23 | 2025-04-14 05:32 | 2025-04-14 11:10 | 2025-04-14 13:52 | 2025-04-14 16:26 | 3.08 | 2025-04-14 22:31 | 0.53 | 2.15 | 5.6333 | 2.7 | 2.5667 | 6.0833 | 0.0018 | 0.0839 |
| 25-0105 | 2025-04-15 01:56 | 2025-04-15 04:00 | 2025-04-15 09:37 | 2025-04-15 12:25 | 2025-04-15 14:43 | 3.06 | 2025-04-15 20:40 | 0.52 | 2.0667 | 5.6167 | 2.8 | 2.3 | 5.95 | 0.0017 | 0.0857 |
| 25-0106 | 2025-04-16 01:22 | 2025-04-16 03:31 | 2025-04-16 09:12 | 2025-04-16 12:07 | 2025-04-16 14:14 | 3.05 | 2025-04-16 22:05 | 0.49 | 2.15 | 5.6833 | 2.9167 | 2.1167 | 7.85 | 0.0021 | 0.0877 |
| 25-0107 | 2025-04-17 03:04 | 2025-04-17 05:17 | 2025-04-17 10:32 | 2025-04-17 13:14 | 2025-04-17 15:20 | 3.13 | 2025-04-17 21:05 | 0.5 | 2.2167 | 5.25 | 2.7 | 2.1 | 5.75 | 0.0016 | 0.0894 |
| 25-0108 | 2025-04-17 23:35 | 2025-04-18 02:06 | 2025-04-18 07:35 | 2025-04-18 10:25 | 2025-04-18 12:37 | 3.09 | 2025-04-18 18:51 | 0.51 | 2.5167 | 5.4833 | 2.8333 | 2.2 | 6.2333 | 0.0018 | 0.0912 |
| 25-0109 | 2025-04-18 21:03 | 2025-04-18 22:57 | 2025-04-19 04:44 | 2025-04-19 07:26 | 2025-04-19 09:34 | 3.04 | 2025-04-19 16:11 | 0.49 | 1.9 | 5.7833 | 2.7 | 2.1333 | 6.6167 | 0.0018 | 0.093 |
| 25-0110 | 2025-04-19 19:24 | 2025-04-19 21:39 | 2025-04-20 03:20 | 2025-04-20 06:05 | 2025-04-20 08:33 | 3.11 | 2025-04-20 14:52 | 0.47 | 2.25 | 5.6833 | 2.75 | 2.4667 | 6.3167 | 0.0018 | 0.0948 |
| 25-0111 | 2025-04-20 19:47 | 2025-04-20 22:23 | 2025-04-21 04:11 | 2025-04-21 06:54 | 2025-04-21 08:51 | 3.12 | 2025-04-21 15:38 | 0.51 | 2.6 | 5.8 | 2.7167 | 1.95 | 6.7833 | 0.0019 | 0.0966 |

… (353 more rows and more columns in the original file)

**Sheet: Strain data**

| Strain run TR-2604, worked up burst by burst |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| White columns are worked from the 34,200 samples in TR-2604\_strain\_bursts\_20Hz.csv. Green columns are live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Burst | Output rpm | LT-2043 (m) | M mean (kNm) | M rms (kNm) | M max (kNm) | T mean (kNm) | VFD torque (%) | P from means (kN) | Unsteady factor | P equivalent, from samples (kN) | Time with P over 0.5 C (%) | Life used per million turns | T from VFD (kNm) | Life used from probes / from strain |
| B00 | 5 | 3.1 | 0.056 | 0.064 | 0.16 | 0.058 | 2.65 | 8.1944 | 1.0002 | 8.196 | 0 | 0.0001 | 0.0573 | 1.77 |
| B01 | 30 | 3.1 | 1.138 | 1.258 | 2.76 | 2.04 | 18.26 | 12.4673 | 1.0178 | 12.689 | 0 | 0.0004 | 2.0411 | 1.22 |
| B02 | 36 | 3.1 | 1.699 | 1.879 | 4.2 | 2.94 | 25.34 | 14.6061 | 1.0283 | 15.02 | 0 | 0.0007 | 2.9409 | 1.13 |
| B03 | 40 | 3.1 | 2.341 | 2.6 | 5.97 | 3.634 | 30.79 | 16.8523 | 1.0421 | 17.562 | 0 | 0.0012 | 3.6336 | 1.02 |
| B04 | 43 | 3.1 | 3.411 | 3.739 | 7.54 | 4.203 | 35.25 | 20.2431 | 1.052 | 21.295 | 0 | 0.0023 | 4.2004 | 0.93 |
| B05 | 46 | 3.1 | 5.475 | 5.823 | 10.47 | 4.798 | 39.96 | 26.4825 | 1.0503 | 27.814 | 0 | 0.0056 | 4.799 | 0.82 |
| B06 | 49 | 3.1 | 4.001 | 4.424 | 9.21 | 5.448 | 45.04 | 22.6716 | 1.0629 | 24.098 | 0 | 0.0035 | 5.4446 | 0.93 |
| B07 | 52 | 3.1 | 3.774 | 4.18 | 9.98 | 6.14 | 50.51 | 22.4399 | 1.0591 | 23.766 | 0 | 0.0033 | 6.1398 | 1 |
| B08 | 56 | 3.1 | 4.176 | 4.593 | 11.48 | 7.125 | 58.28 | 24.1766 | 1.0575 | 25.566 | 0 | 0.0042 | 7.1273 | 1.02 |
| B09 | 60 | 3.1 | 4.707 | 5.163 | 15.52 | 8.169 | 66.5 | 26.3163 | 1.0608 | 27.917 | 0 | 0.0056 | 8.172 | 1.01 |
| B10 | 64 | 3.1 | 5.356 | 5.853 | 14.11 | 9.311 | 75.46 | 28.8512 | 1.062 | 30.64 | 0 | 0.0077 | 9.3107 | 1 |
| B11 | 68 | 3.1 | 6.119 | 6.699 | 16.94 | 10.49 | 84.75 | 31.7331 | 1.0674 | 33.872 | 0 | 0.0107 | 10.4913 | 1 |
| B12 | 68 | 2.6 | 6.287 | 6.86 | 17.16 | 10.496 | 84.8 | 32.2156 | 1.0656 | 34.328 | 0 | 0.0112 | 10.4977 | 1.01 |
| B13 | 68 | 2.3 | 7.096 | 7.722 | 16.78 | 10.354 | 83.66 | 34.436 | 1.07 | 36.848 | 0 | 0.0142 | 10.3528 | 0.99 |
| B14 | 68 | 2 | 11.223 | 12.247 | 28.33 | 9.756 | 78.97 | 45.8391 | 1.1019 | 50.509 | 8.1 | 0.0407 | 9.7568 | 0.99 |
| B15 | 68 | 1.7 | 16.811 | 18.345 | 46.13 | 8.515 | 69.18 | 61.0204 | 1.1262 | 68.721 | 39.7 | 0.1135 | 8.5126 | 0.99 |
| B16 | 68 | 1.4 | 18.55 | 20.275 | 54.57 | 6.609 | 54.2 | 64.8329 | 1.1367 | 73.696 | 46 | 0.1433 | 6.6087 | 0.99 |
| B17 | 68 | 1.1 | 14.317 | 15.625 | 36.91 | 3.782 | 31.97 | 51.0727 | 1.1289 | 57.656 | 20.6 | 0.0632 | 3.7835 | 0.99 |
| B18 | 68 | 0.8 | 6.047 | 6.624 | 15.67 | 1.05 | 10.47 | 25.8639 | 1.0984 | 28.41 | 0 | 0.006 | 1.0511 | 1 |
| B19 | 68 | 0.5 | 2.735 | 2.997 | 7.81 | 0.315 | 4.68 | 15.9838 | 1.0548 | 16.859 | 0 | 0.001 | 0.3153 | 1.09 |
| B20 | 58 | 2 | 8.229 | 9.027 | 19.46 | 7.106 | 58.11 | 35.7163 | 1.095 | 39.108 | 0.2 | 0.0173 | 7.1057 | 0.98 |
| B21 | 58 | 1.4 | 13.609 | 14.983 | 37.64 | 4.808 | 40.02 | 49.6705 | 1.1374 | 56.497 | 18.3 | 0.0591 | 4.8066 | 0.98 |
| B22 | 62 | 1.4 | 15.273 | 16.754 | 39.81 | 5.504 | 45.5 | 54.8304 | 1.1344 | 62.201 | 28.6 | 0.0814 | 5.5031 | 0.99 |
| P equivalent is the 10/3-power mean of P = 2.85 M + 0.60 T + 8 over every sample in the burst. Working from the mean of M instead would understate the life used by 20% at full level and 35% at 1.4 m. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bending peaks with the level at the impeller (center 1.35 m). Most of it turns with the shaft (1 x part is 15.5 of 18.6 kNm at 1.4 m), so the same patch of the inner ring carries it. That is why the returned inner rings were spalled in one zone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The bearing load formula is only trusted up to about half of C (66 kN). At LT 1.4 m the load is over that 46% of the time. The calculated life is therefore on the hopeful side. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Probe column: k, c and the VFD fit from the Life counter sheet, applied to the raw PX, PY and VFD columns. Below 56 rpm the figure is rougher, but little life is used there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Route trend**

| LS lower bearing: the three logged failures, and where R-204 is |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Route data from Jesse Martin's list. Days are live. |   |   |   |   |   |   |   |   |
| S/N | Date | Output rpm | Velocity (mm/s) | Env BPFI (g) | Days before shut-down | Housing (C) | Oil iron (ppm) | Note |
| 18-0266 | 2019-08-13 | 67.9 | 1.4 | 0.0009 | 182 | 58 | 71 |   |
| 18-0266 | 2019-09-11 | 68.7 | 1.4 | 0.0015 | 153 | 63 | 53 |   |
| 18-0266 | 2019-10-11 | 68.3 | 1.8 | 0.0017 | 123 | 61 | 55 |   |
| 18-0266 | 2019-11-11 | 67.6 | 1.6 | 0.0031 | 92 | 59 | 41 |   |
| 18-0266 | 2019-11-26 | 67.9 | 1.6 | 0.0063 | 77 | 61 | 55 | oil changed |
| 18-0266 | 2019-12-08 | 68.8 | 1.4 | 0.0134 | 65 | 61 | 51 |   |
| 18-0266 | 2019-12-22 | 67.5 | 1.6 | 0.0239 | 51 | 61 | 49 |   |
| 18-0266 | 2020-01-05 | 68.1 | 1.5 | 0.0511 | 37 | 60 | 96 |   |
| 18-0266 | 2020-01-19 | 67.9 | 1.4 | 0.0977 | 23 | 60 | 91 |   |
| 18-0266 | 2020-01-29 | 68 | 1.3 | 0.1841 | 13 | 60 | 84 |   |
| 18-0266 | 2020-02-04 | 68.2 | 2.5 | 0.2479 | 7 | 62 | 143 |   |
| 18-0266 | 2020-02-11 | 67.8 | 6.7 | 0.3517 | 0 | 73 | 155 | shut down |
| 19-0329 | 2020-10-06 | 67.8 | 1.8 | 0.0011 | 184 | 61 | 60 |   |
| 19-0329 | 2020-11-09 | 68 | 1.6 | 0.0015 | 150 | 61 | 53 |   |
| 19-0329 | 2020-12-09 | 68.7 | 1.3 | 0.0028 | 120 | 63 | 37 |   |
| 19-0329 | 2021-01-03 | 67 | 1.5 | 0.0068 | 95 | 59 | 69 |   |
| 19-0329 | 2021-01-18 | 68 | 1.5 | 0.0132 | 80 | 62 | 57 | oil changed |
| 19-0329 | 2021-02-05 | 67.6 | 1.6 | 0.0318 | 62 | 62 | 66 |   |
| 19-0329 | 2021-02-15 | 67.6 | 1.7 | 0.0468 | 52 | 61 | 40 |   |
| 19-0329 | 2021-03-04 | 68.1 | 1.6 | 0.1066 | 35 | 62 | 81 |   |
| 19-0329 | 2021-03-17 | 67.7 | 1.7 | 0.1756 | 22 | 62 | 88 |   |
| 19-0329 | 2021-03-26 | 68.1 | 1.6 | 0.2816 | 13 | 62 | 90 |   |
| 19-0329 | 2021-04-05 | 67.9 | 1.5 | 0.4265 | 3 | 61 | 149 |   |
| 19-0329 | 2021-04-08 | 66.6 | 6.5 | 0.4423 | 0 | 72 | 145 | shut down |
| 20-0344 | 2022-09-19 | 68.1 | 1.2 | 0.0016 | 184 | 62 | 64 |   |
| 20-0344 | 2022-10-22 | 67.4 | 1.6 | 0.001 | 151 | 59 | 68 |   |
| 20-0344 | 2022-11-22 | 67.4 | 1.5 | 0.001 | 120 | 62 | 54 |   |
| 20-0344 | 2022-12-17 | 67.4 | 1.6 | 0.0015 | 95 | 59 | 66 |   |
| 20-0344 | 2023-01-02 | 68.4 | 1.6 | 0.0032 | 79 | 61 | 50 | oil changed |
| 20-0344 | 2023-01-18 | 66.9 | 1.3 | 0.008 | 63 | 61 | 57 |   |
| 20-0344 | 2023-02-01 | 68.3 | 1.4 | 0.0172 | 49 | 61 | 63 |   |
| 20-0344 | 2023-02-14 | 68.3 | 1.5 | 0.0348 | 36 | 60 | 91 |   |
| 20-0344 | 2023-02-27 | 68.4 | 1.4 | 0.0846 | 23 | 62 | 101 |   |
| 20-0344 | 2023-03-10 | 68.6 | 1.1 | 0.1474 | 12 | 59 | 77 |   |
| 20-0344 | 2023-03-15 | 68.7 | 2.4 | 0.2181 | 7 | 64 | 160 |   |
| 20-0344 | 2023-03-22 | 68.6 | 6.6 | 0.3322 | 0 | 74 | 150 | shut down |
| Days left from each level of BPFI (log interpolation between readings) |   |   |   |   |   |   |   |   |
| Level (g) | 18-0266 | 19-0329 | 20-0344 | Shortest |   |   |   |   |
| 0.01 | 69.6535 | 86.2785 | 58.9188 | 58.9188 | BRG-1 |   |   |   |
| 0.0433 | 40.0515 | 54.0116 | 32.8019 | 32.8019 | R-204 on 28 April |   |   |   |
| 0.05 | 37.4009 | 50.6341 | 30.6964 | 30.6964 | BRG-2 |   |   |   |
| 0.1 | 22.6327 | 36.3199 | 19.6867 | 19.6867 |   |   |   |   |
| 0.2 | 11.3296 | 19.5206 | 8.1056 | 8.1056 | BRG-3 |   |   |   |
| R-204 |   |   |   |   |   |   |   |   |
| BPFI, CAP-02, 20.48 s, order tracked (g) | 0.0433 |   |   |   |   |   |   |   |
| Date of CAP-02 | 2026-04-28 |   |   |   |   |   |   |   |
| If R-204 follows | Days from CAP-02 to BRG-3 | BRG-3 reached (stop starting batches) |   | Days from CAP-02 to shut-down | Shut-down |   |   |   |
| 20-0344 (fastest) | 24.6963 | 2026-05-22 16:42 |   | 32.8019 | 2026-05-30 19:14 |   |   |   |
| 18-0266 | 28.7219 | 2026-05-26 17:19 |   | 40.0515 | 2026-06-07 01:14 |   |   |   |
| 19-0329 (slowest) | 34.491 | 2026-06-01 11:47 |   | 54.0116 | 2026-06-21 00:16 |   |   |   |
| July shutdown starts |   |   |   | 69 | 2026-07-06 |   |   |   |
| Kit here if ordered 13 May (3 weeks) |   |   |   | 36 | 2026-06-03 |   |   |   |
| Three histories is a small sample. The spread is 33 to 54 days. Re-read R-204 every three days and re-date from each new reading (change B51 and B52). |   |   |   |   |   |   |   |   |
| R-204 reads 0.043 g against 0.001 g on the new drive in CAP-01, with sidebands at one turn of the output shaft. At 58 rpm it reads 0.028 g at the same 17.24 orders, so it is the bearing and not a resonance. |   |   |   |   |   |   |   |   |
| CAP-02 and CAP-03 are therefore not a baseline for this bearing. The healthy reference in Limits is CAP-01 plus the early route readings. A new R-204 baseline is taken after the bearing is changed. |   |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Oil flow, Parts, Commissioning)
