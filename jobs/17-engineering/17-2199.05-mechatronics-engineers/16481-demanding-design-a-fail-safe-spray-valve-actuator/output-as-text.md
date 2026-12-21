# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FV-3\_actuator\_design\_memo.docx

[Open the file](output/FV-3_actuator_design_memo.docx) · Word document, 249 KB

**FV-3 actuator: drive train design**

To: Gloria Howard From: Mechatronics engineering For the Friday, November 20, 2026 order Against FV3-REQ rev C

**The design meets every requirement except R4.** Full open takes 0.21 s on a 22 V battery and 0.17 s on a normal bus, not 0.15 s. No combination in the catalog makes 0.15 s without cooking the motor. At the angles Donald actually sprays, though, the valve is in position in 0.06 to 0.11 s even at 22 V. That is 12 to 23 feet at 145 mph, inside the 30 to 35 feet he asked for.

The order for two actuators is **\$2,111.00**, and everything is due on the dock by December 28. Parts for one actuator come to \$917.50.

#### What we are buying

| **Part**               | **Choice**                                    | **Why this one**                                                                                                                                                                                                                             |
|------------------------|-----------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Motor**              | KDC B35-24                                    | Fits the bore and the mass limit. The 24 V winding is the fastest of the three B35s. The B35-36 on our shelf would take 0.32 s with the same gearing.                                                                                        |
| **Gearhead**           | KDC P42-3-81 (81:1)                           | 66:1 is 0.03 s quicker but takes the winding to 124 °C. 100:1 is not available until February.                                                                                                                                               |
| **Return spring**      | TSW TS-23, wound **165°** with the valve shut | The only slot that works for this spring. 150° is too weak at the seat once it has to drag the motor round. 180° is over the fatigue rating.                                                                                                 |
| **Position feedback**  | GSE MAH-14, on the stem                       | 14-bit. The 12-bit on our shelf steps flow 0.9 % per count. A motor encoder makes the stack 153 mm in a 150 mm tunnel.                                                                                                                       |
| **Drive**              | Varden VMC-2420**Z**                          | The B version on our shelf shorts the motor when it dies, and the valve would take over 5 s to shut. The 1510Z cannot push enough current to break a dry seat.                                                                               |
| **Power-loss circuit** | Two RL-15C relays and a WR25 3.3 Ω resistor   | With no power, the relay puts the resistor across the motor. The spring shuts the valve and the resistor holds the speed down. With no resistor, the disc hits the stop hard enough to break the gearhead (94 N·m against a 22.5 N·m limit). |

KDC should ship the motor and gearhead assembled and run in, at no charge. The springs have a minimum order of 10. The order also has two spare relays, and 2.2 and 4.7 Ω resistors for trimming on the bench.

#### Where we land

|         | **Requirement**                            | **Needed**          | **We get**                                                                                                       | **Met** |
|---------|--------------------------------------------|---------------------|------------------------------------------------------------------------------------------------------------------|---------|
| **R1**  | Fits the tunnel                            | Ø46 × 150 mm        | Ø42 × 141 mm                                                                                                     | Yes     |
| **R2**  | Mass on the neck                           | 1.15 kg             | 0.97 kg                                                                                                          | Yes     |
| **R3**  | Supply                                     | 22.0 to 29.5 V      | Worst end used for every line here, with wire drop                                                               | Yes     |
| **R4**  | Full open, 0 to 75°                        | 0.15 s              | **0.21 s at 22 V, 0.17 s at 27.5 V, 0.16 s at 29.5 V**                                                           | **No**  |
| **R5**  | Margin over worst dry break-out            | 15 %                | 23 % at the 12.5 A setting                                                                                       | Yes     |
| **R6**  | Shut on loss of power                      | 1.0 s               | 0.87 s worst case (wide open, pump off). 0.23 s from job 3 with the pump on. Hardest landing 15 N·m against 22.5 | Yes     |
| **R7**  | Spring over wet seat torque, still coupled | 1.25 ×              | 1.30 ×, after 4.5 lbf·in of motor drag                                                                           | Yes     |
| **R8**  | Hold each job with no friction credit      | 4.15 A motor rating | 2.9, 2.6 and 3.5 A for jobs 1, 2 and 3                                                                           | Yes     |
| **R9**  | Winding on the reference day               | 115 °C              | 101 °C, on the long pasture runs (job 2)                                                                         | Yes     |
| **R10** | Flow change per feedback count             | 0.5 %               | 0.22 %. The spring and water always load the gears one way, so backlash cannot show at the stem                  | Yes     |
| **R11** | Life, no spring change                     | 227,000 cycles      | Rated for 1,000,000 at this stress                                                                               | Yes     |
| **R12** | Parts for one actuator                     | \$1,100             | \$917.50 (\$1,069.50 if these two carry all ten springs)                                                         | Yes     |

#### Why not 0.15 s

The motor has to hold the disc against the spring and the water for as long as Donald is spraying. Gearing for more speed means more holding current, and the heat rises with its square. At 43:1 the valve opens in 0.15 s, but the winding passes 300 °C and the dry seat needs more current than any of these drives can give. At 53:1 it is 0.16 s and 174 °C. At 66:1 it is 0.18 s and 124 °C.

One near miss is worth knowing about. 66:1 with the spring backed off to 150° reads 115 °C and 0.18 s. But the spring would then have only 1.20 times the seat torque, against the 1.25 in R7. You said R7 and R9 are not for trading, and it still misses 0.15 s.

**What I suggest for rev D:** 0.15 s to the working angle of each job at 22 V, and 0.22 s to full open. The disc sat at about 22°, 13° and 36° for the three jobs on August 19, and it only goes wide open if the pump cannot keep up.

#### A paragraph for Donald

| Donald, we can’t give you 0.15 of a second all the way to wide open. The motor that could do it would burn up holding the valve against the water on your long runs. Wide open will take about 0.17 with the generator up and 0.21 on battery. But you hardly ever spray wide open. On the day you sent us, the valve would have been less than half open on all three jobs, and it gets there in about a tenth of a second or less, even at 22 volts. At 145 that is 12 to 23 feet, inside your 30 to 35. The water in the line adds a little to that, and we’ll measure it on your airplane before we call it done. If the breaker pops, a spring shuts the valve with no power at all. That takes about a quarter of a second from where you normally spray with the pump turning, and under one second in the worst case. It is built to break loose on a Monday morning on battery, and your 7.5 amp breaker stays. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### What I assumed, and what is still open

- **Flow controller.** I assumed it steps straight to the last working angle at booms-on, and that it can drop spray enable at booms-off. If it ramps up from zero, Donald gets the ramp, not the valve. Lucas needs to confirm both. If it cannot drop enable, the drive must shut the valve, and Varden has to confirm it can take the energy first.

- **Ask Varden before wiring:** does ENABLE accept 28 V, and is there a fault output? If there is one, put it in series with W5 so a drive fault also drops K1. Neither answer changes the order.

- **Ask KDC, Varden and GSE before ordering:** will they hold the quantity-4 prices on two?

- **Not on the quote sheet:** the stem coupling (it must carry 22.5 N·m), connectors, two diodes and the small wire.

- **Heat limit in the field.** The 101 °C is for August 19. One full hopper of job 3 sprayed without a break, late on a day like that, would bring the winding to about 115 °C, right at the limit.

- **Relays.** Both cycle every pass, and the vendor sheet gives no life. Treat them as inspection items.

The workbook has the rest of the assumptions, all 84 motor and gearhead pairs, and live versions of the three simulations.

#### Wiring

(picture)

K1 pulls in only when there is 28 V at the drive and spray enable is on. Lose either one, or break W1, W2 or W5, and K1 drops out and the spring shuts the valve.

| **What happens**                                 | **K1**   | **Motor sees** | **Valve**                                   |
|--------------------------------------------------|----------|----------------|---------------------------------------------|
| **Breaker in, enable on**                        | In       | Drive          | Follows the command                         |
| **Enable drops (end of pass, or watchdog trip)** | Out      | 3.3 Ω          | Shuts in 0.12 to 0.21 s from the job angles |
| **Breaker pops, or W1 or W2 opens**              | Out      | 3.3 Ω          | Shuts in 0.87 s or less from anywhere       |
| **Drive faults with power and enable still on**  | Stays in | Open circuit   | Shuts, but too hard. Inspect the gearhead   |

- **End each pass by dropping spray enable**, then raise it again once the valve is shut. If the drive shut the valve itself, the spring would push about 1.5 J a pass back into it. This drive cannot pass that to the bus, and Varden’s sheet does not say what it does with it. It would likely trip.

- **Put K2 in the bus bay.** The side box has room for one relay only. W5 is one extra small wire.

- **Run the command return (CMD −) all the way back.** Do not tie it to W2 in the box. W2 drops about 0.8 V during an opening, which would read as 12° of command.

- **Keep enable off while the engine cranks.** The drive quits at 12 V, but K1 holds in down to 4 V. A deep sag with the valve open would let it slam.

- If the valve drives shut when told to open, swap the two motor leads at the motor.

#### Drive settings to load

| **Setting**                           | **Value**                                                | **Why**                                                                                                        |
|---------------------------------------|----------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| **Peak current**                      | 12.5 A                                                   | Needs 11.8 A to break a dry seat with 15 % in hand. Gearhead limit is reached at 13.2 A                        |
| **Time at peak / stall time-out**     | 0.8 s / 0.8 s, then wait 10 s                            | Gearhead takes this torque for 1 s in any 10                                                                   |
| **Continuous current**                | 4.5 A                                                    | Worst hold at any angle is 4.0 A with a hot motor                                                              |
| **Motor speed limit**                 | 7,800 rpm (578°/s at the stem)                           | Gearhead input limit is 8,000 rpm                                                                              |
| **Command and zero**                  | 0 V = 0°, 5 V = 75°. Zero the encoder on the closed stop | 15° per volt                                                                                                   |
| **Travel limits**                     | 0° and 74.5°                                             | Stays off the steel open stop. Costs almost no flow                                                            |
| **Slowing down when opening**         | 12,000°/s², arriving at 60°/s or less                    | Spring and water do the braking, so almost nothing comes back into the drive                                   |
| **Approach speed, closing**           | 120°/s inside the last 10°                               | Back-up only, for a 0 V command with enable still on                                                           |
| **Integrator**                        | Off below 0.5°                                           | Lets the spring seat the disc with no motor current between passes                                             |
| **Command time-out (if CAN is used)** | 0.1 s, then disable                                      | Spray enable covers this on the 0-5 V command                                                                  |
| **First opening of the day**          | Ramp the command over 2 s                                | A full step runs the rotor through the backlash into a stuck disc, up to 29 N·m. Set it in the flow controller |

#### What Abigail should prove first

Run 1 to 3 before anything else. They replace numbers KDC does not publish, and each has a fix ready.

|       | **Test**                                                                                                                        | **Pass**                                                         | **If it fails**                                       |
|-------|---------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|-------------------------------------------------------|
| **1** | Lock the output. Step the current up in pulses under 1 s                                                                        | 177 to 199 lbf·in at the gearhead at 12.5 A                      | Reset the peak current                                |
| **2** | Spring torque at 165° and 240°. Torque to turn the dead motor and gearhead with no spring                                       | 38.0 and 55.2 lbf·in. Drag 5.8 lbf·in or less                    | Order TS-34, wind it to 120° (108 °C, 3 weeks, \$410) |
| **3** | Pull the breaker at 5°, 13°, 22°, 36° and 75°, in that order, pump on and off. 20 pulls each                                    | 1.0 s or less. From 75° with the pump on, no quicker than 0.32 s | Too slow: 4.7 Ω. Too quick: 2.2 Ω                     |
| **4** | Open at 22, 27.5 and 29.5 V through 18 ft of 16 AWG and a real 7.5 A breaker. Log angle and flow. Then 20 openings back to back | 75° in 0.22, 0.18 and 0.17 s. Job angles in 0.12 s. No trip      | Send me the trace                                     |
| **5** | 72 h dry-out with residue, two weekends, ramped opening at 22 V                                                                 | Opens at 12.5 A or less. Log the amps                            | Check test 1                                          |
| **6** | 65 °C box, real tunnel, day cycle from the log. Winding temperature by resistance                                               | 115 °C or less. We expect 101                                    | Limit is about 1.5 times the catalog cooling figure   |
| **7** | End of pass on spray enable from each job angle                                                                                 | 0.25 s or less. Drive voltage never above 36 V                   | Check relay timing                                    |
| **8** | Boom set A at 38 gpm, 5 minutes on flow control                                                                                 | Flow steady within 0.5 %                                         | Widen the position deadband                           |

Then on the airplane in February: breaker pull on the ground, and time from switch to full boom pressure on each boom set.

## FV-3\_actuator\_sizing.xlsx

[Open the file](output/FV-3_actuator_sizing.xlsx) · Excel workbook, 1.8 MB

**Sheet: Summary**

| FV-3 actuator sizing: where we land |   |   |   |   |   |
|---|---|---|---|---|---|
| For the Nov 20, 2026 order. Requirements FV3-REQ rev C. All numbers on this page are live. |   |   |   |   |   |
|   | Chosen | B35-24 motor, P42-3-81 gearhead, TS-23 spring wound 165° shut, VMC-2420Z drive, MAH-14 on the stem, 2 × RL-15C, 3.3 Ω brake resistor |   |   |   |
| No. | Requirement | Needed | We get | Met? | How, and what to watch |
| R1 | Fits the tunnel | Ø46 × 150 mm | Ø42 × 141 mm | YES | 9 mm spare. A motor encoder would take 12, so feedback is on the stem |
| R2 | Mass on the neck | 1.15 kg | 0.97 kg | YES | Motor, gearhead, spring, encoder |
| R3 | Supply range | 22.0 to 29.5 V | Covered | YES | Worst end used for each line below. 18 ft of 16 AWG each way included |
| R4 | Full open, 0 to 75° | 0.15 s | 0.21 s at 22 V; 0.17 s at 27.5 V | NO | No catalog combination does this and also meets R7 and R9 (see Turned down). The lines below show the time to each job angle, which is what the pilot sees |
| R5 | Dry break-out margin | 15% | 23% | YES | 21.3 N·m at the gearhead against a 22.5 N·m ceiling. The window is narrow; bench test 1 sets it |
| R6 | Shut on loss of supply | 1.0 s | 0.87 s worst, from 75° | YES | Spring and resistor only. Hardest landing 15.1 N·m against 22.5. From job 3 with the pump on, 0.23 s |
| R7 | Spring over wet seat torque, coupled | 1.25 × | 1.30 × | YES | Motor drag of 4.5 lbf·in already taken off. Worst angle is the seat |
| R8 | Hold each job, no friction credit | 4.15 A rating | 2.92 / 2.59 / 3.48 A | YES | Jobs 1, 2, 3 at 22.5°, 13.3°, 35.7° |
| R9 | Winding temperature, reference day | 115 °C | 101.0 °C | YES | Jobs 1, 2, 3 peak at 93 / 101 / 98 °C. Long passes matter more than heavy ones. Housing cooling is the KDC figure, not measured in our tunnel |
| R10 | Flow per feedback count, lightest job | 0.5% | 0.22% | YES | Spring and water load the gears one way at all times, so the 1° of backlash never shows at the stem |
| R11 | Life, no spring change | 227,080 cycles | 1,000,000 cycles | YES | 55.2 lbf·in at full open against 58 allowed. Spring only; relay life is not on the vendor sheet |
| R12 | Parts for one actuator (goal) | \$1,100 | \$917.50 | YES | Order total for two: \$2,111.00 with minimum spring order, spares and trim resistors |
| What the pilot sees: step command to the valve at the job angle |   |   |   |   |   |
| Job | Case | Time to angle, s | Distance at line speed, ft |   |   |
| 1 | 22 V, hot motor | 0.0752 | 15.9841 |   | Valve motion only. Assumes the flow controller steps straight to the last working angle. Water in the line adds a little; we do not have the pipe lengths to say how much. Measured in bench test 4 and on the airplane. |
| 2 | 22 V, hot motor | 0.0566 | 12.0272 |   |   |
| 3 | 22 V, hot motor | 0.1064 | 22.6322 |   |   |
| 3 | Normal bus, hot motor | 0.0909 | 19.3242 |   |   |
| - | Wide open, 22 V | 0.2051 | 43.6139 |   |   |
| - | Wide open, normal bus | 0.1664 | 35.3933 |   |   |
| End of a pass: spray enable drops, spring and resistor shut the valve |   |   |   |   |   |
| Job | Case | Time to shut, s | Landing torque, N·m |   |   |
| 1 | Pump on, warm motor | 0.168 | 8.5081 |   |   |
| 2 | Pump on, warm motor | 0.117 | 9.0927 |   |   |
| 3 | Pump on, warm motor | 0.207 | 9.5149 |   |   |
| Colours |   |   |   |   |   |
|   | Yellow: an input you can change |   |   |   |   |
|   | Blue-grey: simulation result pasted in, does not move |   |   |   |   |
|   | White or green: live formula |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are yours to change. Everything except the blue-grey "pasted simulation" columns on Combos, Springs and Other choices follows. |   |   |   |
| Item | Value | Unit | Where it comes from / what to watch |
| Parts chosen |   |   |   |
| Motor | B35-24 |   | Pick from list |
| Gearhead | P42-3-81 |   | Pick from list. Reset the peak current below when you change it |
| Return spring | TS-23 |   | Pick from list |
| Spring wind with the valve shut | 165 | ° | 15° steps only (hub slots) |
| Drive | VMC-2420Z |   | Pick from list |
| Position feedback | MAH-14 |   | Pick from list |
| Brake resistor | 3.3 | Ω | Stocked WR25 value |
| Drive settings |   |   |   |
| Peak current limit | 12.5 | A | Must sit between the two limits on the next two rows |
| lowest that meets R5 | 11.838 | A | Break-out plus 15 % plus the spring, 25 °C motor |
| highest the gearhead allows | 13.2124 | A | Intermittent output torque, motor stalled |
| Motor speed limit | 7800 | rpm | Gearhead input limit is 8,000 rpm (6,000 for P42LB and P52, 4,000 for W40) |
| Arrival speed at the target | 60 | °/s | Speed at which the opening profile meets the commanded angle |
| Share of coast deceleration used | 0.9 |   | Slowing is done by spring, water and friction only, so the motor never pushes power back into the drive |
| Supply and wiring |   |   |   |
| Low bus at the breaker | 22 | V | R3 |
| Normal bus | 27.5 | V | Median of the recorder day with booms on |
| High bus | 29.5 | V | R3 |
| Wire run, one way | 18 | ft | Huang notes; supply and return both run back |
| 16 AWG resistance at 20 °C | 0.004 | Ω/ft | Standard copper wire table (not in the folder) |
| Wire temperature | 40 | °C | Assumed |
| Connectors and breaker | 0.015 | Ω | Huang, measured |
| Supply loop resistance | 0.1709 | Ω |   |
| Requirements |   |   |   |
| R4 full-open time | 0.15 | s | Rev C |
| R5 margin | 0.15 |   | Over worst dry break-out |
| R6 closing time | 1 | s |   |
| R7 ratio | 1.25 |   |   |
| R9 winding limit | 115 | °C |   |
| R9 air temperature | 65 | °C |   |
| R10 flow per count | 0.005 |   |   |
| R11 life | 6000 | flight h |   |
| R12 parts cost goal | 1100 | \$ |   |
| R2 mass limit | 1.15 | kg |   |
| R1 bore | 46 | mm |   |
| R1 length | 150 | mm |   |
| Physics and assumptions |   |   |   |
| lbf·in to N·m | 0.113 |   |   |
| Copper temperature coefficient | 0.0039 | 1/K | Standard |
| Magnet temperature coefficient | -0.0011 | 1/K | Typical NdFeB; KDC gives 25 °C values only |
| Back-driving efficiency, slow case | 0.6111 |   | Usual estimate from forward efficiency. KDC does not publish it. Type the bench value over it |
| Back-driving efficiency, hard-landing case | 0.72 |   | Taken higher so the disc arrives faster |
| Disc and stem inertia | 0.0001 | kg·m² | Estimate. Reflected rotor is about 460 times larger |
| Winding temperature, hot start | 100 | °C | About the peak of the reference day |
| Magnet temperature, hot start | 90 | °C |   |
| Relay release time with coil diode | 0.025 | s | RL-15C sheet. 0.008 without a diode |
| Resistor tolerance | 0.05 |   | WR25 |
| Ground speed over the line | 145 | mph | Perry |
| Looked up from the catalog (do not type here) |   |   |   |
| Motor resistance, 25 °C | 0.61 | Ω |   |
| Torque constant, 25 °C | 0.0292 | N·m/A |   |
| No-load current | 0.13 | A |   |
| Rotor inertia | 0 | kg·m² |   |
| Max continuous current, 25 °C air | 4.15 | A |   |
| Rth winding-housing | 2 | K/W |   |
| Rth housing-air | 6.2 | K/W |   |

… (39 more rows in the original file)

**Sheet: Turned down**

| Combinations turned down, and why |   |   |   |   |
|---|---|---|---|---|
| The near misses in words. Numbers here are pasted from simulation with TS-23 at 165° unless stated. All 84 motor and gearhead pairs are on Combos; springs, drives, sensors, relays and resistors have their own sheets. |   |   |   |   |
| Combination | Full open at 22 V, s | Peak winding, °C | R7 ratio | Why |
| CHOSEN: B35-24 + P42-3-81, TS-23 at 165° | 0.21 | 101 | 1.30 | Meets every requirement except the 0.15 s. Fastest of the combinations that do. |
| B35-24 + P42-3-66, TS-23 at 165° | 0.18 | 124 | 1.34 | 0.18 s at 22 V, but the winding reaches 124 °C (R9) and it needs 4.27 A to hold job 3 against a 4.15 A rating (R8). Faster by 0.026 s, still misses 0.15 s. |
| B35-24 + P42-3-66, TS-23 at 150° | 0.18 | 115 | 1.20 | The tempting one. 115 °C on paper, 0.18 s. The spring then shuts the valve with only 1.20 times the seat torque once it has to drag the motor and gearhead (R7 needs 1.25), and there is no temperature margin. R7 and R9 are not for trading. |
| B35-36 + P42-3-66 (winch job, on the shelf) | 0.29 | 124 | 1.33 | Free and here today. Same 124 °C, and the 36 V winding takes 0.29 s at 22 V. Worse than the 0.25 s in rev B. |
| B35-24 + P42-3-53 or -43 | 0.16 / 0.15 | 174 / 325 | 1.36 / 1.38 | 43:1 does touch 0.15 s at 22 V (0.149). It needs more current than any listed drive gives to break a dry seat, and the winding passes 300 °C. 53:1 takes 0.16 s and reaches 174 °C. |
| B35-24 + P42-3-100 or -150 | 0.24 / 0.34 | 87 / 75 | 1.26 / 1.03 | Cooler, but slower, and the factory date is February (12 and 11 weeks). |
| B35-24 + P42-4-126 | 0.29 | 79 | 1.10 | 84 mm gearhead makes a 155 mm stack in a 150 mm tunnel. 0.29 s. |
| B45-24, B50-24, any P52 gearhead | - | - | - | B45 fits the bore but is over 1.15 kg with any gearhead. B50 and P52 do not go in a 46 mm bore. |
| B30-24, any ratio | 0.23 at 81:1 | 317 | 1.36 | Half the torque per root-watt of the B35. Over 300 °C at 81:1. |
| P42LB low-backlash | 0.21 at 81:1 | 101 | 1.26 | 14 weeks, \$598, and its 18 N·m ceiling is under the dry break-out load. Backlash does not matter here because spring and water always load the gears one way. |
| W40-60 worm | 0.21 | 141 | 0.46 | Will not back-drive, so the spring cannot shut the valve with the power off. Fails R6 and R7 outright. |

**Sheet: Combos**

| Motor and gearhead combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 84, with the spring chosen on Inputs. White columns are live. Blue-grey columns are pasted from the Python simulation (TS-23 at 165°); to see any combination live, pick it on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No row passes all nine tests. Only the 81:1 gearhead on a B35 motor passes everything except the 0.15 s, and the 24 V winding is the fastest of the three. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor | Gearhead | Ratio | Fits bore | Length, mm | Mass, kg | A to break loose (R5) | A gearhead allows | Drive 20 A and gearhead OK | Power-off ratio (R7) | Hold A, worst job (R8) | Motor rating, A | Lead, wk | In by Jan 8 | Sim: full open 22 V, s | Sim: full open 27.5 V, s |
| B30-24 | P42-2-19 | 19 | yes | 123 | 0.77 | 50.1203 | 28.3492 | NO | 1.4545 | 16.7143 | 2.59 | 4 | yes | stalls | stalls |
| B30-24 | P42-2-26 | 26 | yes | 123 | 0.77 | 36.6533 | 20.7167 | NO | 1.4464 | 12.2143 | 2.59 | 4 | yes | stalls | stalls |
| B30-24 | P42-3-43 | 43 | yes | 138 | 0.87 | 24.9647 | 28.0596 | NO | 1.4139 | 7.3854 | 2.59 | 5 | yes | 0.405 | 0.156 |
| B30-24 | P42-3-53 | 53 | yes | 138 | 0.87 | 20.2733 | 22.7654 | NO | 1.3993 | 5.9919 | 2.59 | 5 | yes | 0.244 | 0.146 |
| B30-24 | P42-3-66 | 66 | yes | 138 | 0.87 | 16.2998 | 18.2813 | yes | 1.3803 | 4.8117 | 2.59 | 3 | yes | 0.222 | 0.152 |
| B30-24 | P42-3-81 | 81 | yes | 138 | 0.87 | 13.2998 | 14.8958 | yes | 1.3584 | 3.9206 | 2.59 | 5 | yes | 0.228 | 0.166 |
| B30-24 | P42-3-100 | 100 | yes | 138 | 0.87 | 10.7918 | 12.0656 | yes | 1.3307 | 3.1757 | 2.59 | 12 | NO | 0.248 | 0.188 |
| B30-24 | P42-4-126 | 126 | yes | 152 | 0.97 | 9.6463 | 10.7729 | yes | 1.2198 | 2.5204 | 2.59 | 5 | yes | 0.294 | 0.227 |
| B30-24 | P42-4-150 | 150 | yes | 152 | 0.97 | 8.1189 | 9.0492 | yes | 1.1708 | 2.1171 | 2.59 | 11 | NO | 0.328 | 0.265 |
| B30-24 | P42LB-3-66 | 66 | yes | 146 | 0.93 | 17.7725 | 15.9546 | NO | 1.3552 | 4.8117 | 2.59 | 14 | NO | 0.246 | 0.162 |
| B30-24 | P42LB-3-81 | 81 | yes | 146 | 0.93 | 14.4998 | 13 | NO | 1.3276 | 3.9206 | 2.59 | 14 | NO | 0.243 | 0.186 |
| B30-24 | P52-3-66 | 66 | NO | 146 | 1.18 | 15.6518 | 35.1 | yes | 1.3883 | 4.8117 | 2.59 | 5 | yes | not run | not run |
| B30-24 | P52-3-81 | 81 | NO | 146 | 1.18 | 12.7718 | 28.6 | yes | 1.3683 | 3.9206 | 2.59 | 5 | yes | not run | not run |
| B30-24 | W40-60 | 60 | yes | 132 | 1.02 | 24.7735 | 34.65 | NO | 0.7809 | 5.2929 | 2.59 | 3 | yes | 0.54 | 0.221 |
| B35-24 | P42-2-19 | 19 | yes | 126 | 0.87 | 44.4973 | 25.1453 | NO | 1.4442 | 14.8253 | 4.15 | 4 | yes | stalls | stalls |
| B35-24 | P42-2-26 | 26 | yes | 126 | 0.87 | 32.5523 | 18.3754 | NO | 1.4322 | 10.8339 | 4.15 | 4 | yes | 0.148 | 0.09 |
| B35-24 | P42-3-43 | 43 | yes | 141 | 0.97 | 22.1847 | 24.8885 | NO | 1.3847 | 6.5507 | 4.15 | 5 | yes | 0.149 | 0.109 |
| B35-24 | P42-3-53 | 53 | yes | 141 | 0.97 | 18.0234 | 20.1926 | yes | 1.3633 | 5.3147 | 4.15 | 5 | yes | 0.16 | 0.123 |
| B35-24 | P42-3-66 | 66 | yes | 141 | 0.97 | 14.499 | 16.2152 | yes | 1.3355 | 4.2679 | 4.15 | 4 | yes | 0.18 | 0.143 |
| B35-24 | P42-3-81 | 81 | yes | 141 | 0.97 | 11.838 | 13.2124 | yes | 1.3034 | 3.4775 | 4.15 | 5 | yes | 0.206 | 0.168 |
| B35-24 | P42-3-100 | 100 | yes | 141 | 0.97 | 9.6135 | 10.7021 | yes | 1.2627 | 2.8168 | 4.15 | 12 | NO | 0.241 | 0.199 |
| B35-24 | P42-4-126 | 126 | yes | 155 | 1.07 | 8.5974 | 9.5554 | yes | 1.1002 | 2.2356 | 4.15 | 5 | yes | 0.292 | 0.242 |
| B35-24 | P42-4-150 | 150 | yes | 155 | 1.07 | 7.2426 | 8.0265 | yes | 1.0284 | 1.8779 | 4.15 | 11 | NO | 0.336 | 0.285 |
| B35-24 | P42LB-3-66 | 66 | yes | 149 | 1.03 | 15.8052 | 14.1515 | NO | 1.2987 | 4.2679 | 4.15 | 14 | NO | 0.186 | 0.161 |
| B35-24 | P42LB-3-81 | 81 | yes | 149 | 1.03 | 12.9024 | 11.5308 | NO | 1.2583 | 3.4775 | 4.15 | 14 | NO | 0.212 | 0.196 |
| B35-24 | P52-3-66 | 66 | NO | 149 | 1.28 | 13.9242 | 31.1333 | yes | 1.3472 | 4.2679 | 4.15 | 5 | yes | not run | not run |
| B35-24 | P52-3-81 | 81 | NO | 149 | 1.28 | 11.3697 | 25.3678 | yes | 1.3178 | 3.4775 | 4.15 | 5 | yes | not run | not run |
| B35-24 | W40-60 | 60 | yes | 135 | 1.12 | 22.015 | 30.7341 | NO | 0.457 | 4.6947 | 4.15 | 4 | yes | 0.208 | 0.201 |
| B35-36 | P42-2-19 | 19 | yes | 126 | 0.87 | 30.0098 | 16.9571 | NO | 1.4433 | 9.9977 | 2.8 | 4 | yes | stalls | stalls |
| B35-36 | P42-2-26 | 26 | yes | 126 | 0.87 | 21.9544 | 12.3917 | NO | 1.4311 | 7.306 | 2.8 | 4 | yes | stalls | 0.205 |
| B35-36 | P42-3-43 | 43 | yes | 141 | 0.97 | 14.9629 | 16.7839 | yes | 1.3822 | 4.4176 | 2.8 | 5 | yes | 0.295 | 0.182 |
| B35-36 | P42-3-53 | 53 | yes | 141 | 0.97 | 12.1567 | 13.6172 | yes | 1.3603 | 3.5841 | 2.8 | 5 | yes | 0.279 | 0.192 |
| B35-36 | P42-3-66 | 66 | yes | 141 | 0.97 | 9.7799 | 10.935 | yes | 1.3317 | 2.8781 | 2.8 | 0 | yes | 0.292 | 0.213 |
| B35-36 | P42-3-81 | 81 | yes | 141 | 0.97 | 7.9855 | 8.91 | yes | 1.2988 | 2.3451 | 2.8 | 5 | yes | 0.32 | 0.241 |
| B35-36 | P42-3-100 | 100 | yes | 141 | 0.97 | 6.4854 | 7.2171 | yes | 1.257 | 1.8996 | 2.8 | 12 | NO | 0.363 | 0.28 |
| B35-36 | P42-4-126 | 126 | yes | 155 | 1.07 | 5.8001 | 6.4438 | yes | 1.0901 | 1.5076 | 2.8 | 5 | yes | 0.439 | 0.34 |
| B35-36 | P42-4-150 | 150 | yes | 155 | 1.07 | 4.8865 | 5.4128 | yes | 1.0165 | 1.2664 | 2.8 | 11 | NO | 0.498 | 0.39 |
| B35-36 | P42LB-3-66 | 66 | yes | 149 | 1.03 | 10.6608 | 9.5433 | NO | 1.294 | 2.8781 | 2.8 | 14 | NO | 0.309 | 0.221 |
| B35-36 | P42LB-3-81 | 81 | yes | 149 | 1.03 | 8.7033 | 7.776 | NO | 1.2524 | 2.3451 | 2.8 | 14 | NO | 0.333 | 0.248 |
| B35-36 | P52-3-66 | 66 | NO | 149 | 1.28 | 9.3923 | 20.9952 | yes | 1.3438 | 2.8781 | 2.8 | 5 | yes | not run | not run |
| B35-36 | P52-3-81 | 81 | NO | 149 | 1.28 | 7.6697 | 17.1072 | yes | 1.3136 | 2.3451 | 2.8 | 5 | yes | not run | not run |
| B35-36 | W40-60 | 60 | yes | 135 | 1.12 | 14.8485 | 20.726 | yes | 0.4298 | 3.1659 | 2.8 | 3 | yes | 0.405 | 0.249 |
| B35-48 | P42-2-19 | 19 | yes | 126 | 0.87 | 24.1504 | 13.6476 | NO | 1.4445 | 8.0465 | 2.25 | 4 | yes | stalls | stalls |
| B35-48 | P42-2-26 | 26 | yes | 126 | 0.87 | 17.6672 | 9.9733 | NO | 1.4326 | 5.8801 | 2.25 | 4 | yes | stalls | stalls |
| B35-48 | P42-3-43 | 43 | yes | 141 | 0.97 | 12.0402 | 13.5083 | yes | 1.3854 | 3.5554 | 2.25 | 5 | yes | 0.57 | 0.276 |
| B35-48 | P42-3-53 | 53 | yes | 141 | 0.97 | 9.7817 | 10.9595 | yes | 1.3642 | 2.8846 | 2.25 | 5 | yes | 0.433 | 0.268 |
| B35-48 | P42-3-66 | 66 | yes | 141 | 0.97 | 7.8688 | 8.8008 | yes | 1.3366 | 2.3164 | 2.25 | 4 | yes | 0.414 | 0.284 |
| B35-48 | P42-3-81 | 81 | yes | 141 | 0.97 | 6.4246 | 7.171 | yes | 1.3047 | 1.8874 | 2.25 | 5 | yes | 0.434 | 0.313 |
| B35-48 | P42-3-100 | 100 | yes | 141 | 0.97 | 5.2172 | 5.8086 | yes | 1.2644 | 1.5288 | 2.25 | 12 | NO | 0.478 | 0.356 |
| B35-48 | P42-4-126 | 126 | yes | 155 | 1.07 | 4.6657 | 5.1862 | yes | 1.1031 | 1.2134 | 2.25 | 5 | yes | 0.573 | 0.431 |
| B35-48 | P42-4-150 | 150 | yes | 155 | 1.07 | 3.9304 | 4.3564 | yes | 1.032 | 1.0192 | 2.25 | 11 | NO | 0.641 | 0.49 |
| B35-48 | P42LB-3-66 | 66 | yes | 149 | 1.03 | 8.5777 | 7.6807 | NO | 1.3001 | 2.3164 | 2.25 | 14 | NO | 0.452 | 0.299 |
| B35-48 | P42LB-3-81 | 81 | yes | 149 | 1.03 | 7.0022 | 6.2584 | NO | 1.26 | 1.8874 | 2.25 | 14 | NO | 0.459 | 0.325 |
| B35-48 | P52-3-66 | 66 | NO | 149 | 1.28 | 7.5568 | 16.8976 | yes | 1.3483 | 2.3164 | 2.25 | 5 | yes | not run | not run |
| B35-48 | P52-3-81 | 81 | NO | 149 | 1.28 | 6.1704 | 13.7684 | yes | 1.3191 | 1.8874 | 2.25 | 5 | yes | not run | not run |
| B35-48 | W40-60 | 60 | yes | 135 | 1.12 | 11.9481 | 16.681 | yes | 0.465 | 2.548 | 2.25 | 4 | yes | 0.774 | 0.379 |

… (28 more rows and more columns in the original file)

**Sheet: Springs**

| Return spring and wind |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| R7 at the worst angle (the seat): spring less motor-and-gearhead drag, over 25.7 lbf·in. Temperature column pasted from simulation (B35-24, 81:1). |   |   |   |   |   |   |   |   |   |
| Spring | Wind shut, ° | Torque shut, lbf·in | Torque at 75°, lbf·in | Limit at life, lbf·in | Within rating | R7 ratio | R7 OK | Sim: peak winding, °C | Verdict |
| TS-14 | 180 | 25.2 | 35.7 | 39 | yes | 0.8073 | NO | 84.1 | Too weak at the seat. |
| TS-14 | 195 | 27.3 | 37.8 | 39 | yes | 0.889 | NO | 85.6 | Too weak at the seat. |
| TS-14 | 210 | 29.4 | 39.9 | 39 | NO | 0.9707 | NO | 87.9 | Over the fatigue rating. Too weak at the seat. |
| TS-14 | 225 | 31.5 | 42 | 39 | NO | 1.0524 | NO | 90.3 | Over the fatigue rating. Too weak at the seat. |
| TS-14 | 240 | 33.6 | 44.1 | 39 | NO | 1.1341 | NO | 93 | Over the fatigue rating. Too weak at the seat. |
| TS-23 | 120 | 27.6 | 44.85 | 58 | yes | 0.9007 | NO | 88.3 | Too weak at the seat. |
| TS-23 | 135 | 31.05 | 48.3 | 58 | yes | 1.0349 | NO | 91.2 | Too weak at the seat. |
| TS-23 | 150 | 34.5 | 51.75 | 58 | yes | 1.1691 | NO | 95.7 | Too weak at the seat. |
| TS-23 | 165 | 37.95 | 55.2 | 58 | yes | 1.3034 | yes | 100.7 | CHOSEN |
| TS-23 | 180 | 41.4 | 58.65 | 58 | NO | 1.4376 | yes | 106.3 | Over the fatigue rating. |
| TS-23 | 195 | 44.85 | 62.1 | 58 | NO | 1.5719 | yes | 112.5 | Over the fatigue rating. |
| TS-34 | 90 | 30.6 | 56.1 | 76 | yes | 1.0174 | NO | 94.2 | Too weak at the seat. |
| TS-34 | 105 | 35.7 | 61.2 | 76 | yes | 1.2158 | NO | 99.5 | Too weak at the seat. |
| TS-34 | 120 | 40.8 | 66.3 | 76 | yes | 1.4143 | yes | 107.8 | Works, but runs the motor hotter. |
| TS-34 | 135 | 45.9 | 71.4 | 76 | yes | 1.6127 | yes | 117.4 | Motor too hot. |
| TS-34 | 150 | 51 | 76.5 | 76 | NO | 1.8112 | yes | 128.8 | Over the fatigue rating. Motor too hot. |
| TS-60 | 60 | 36 | 81 | 100 | yes | 1.2275 | NO | 110.1 | Too weak at the seat. |
| TS-60 | 75 | 45 | 90 | 100 | yes | 1.5777 | yes | 122.9 | Motor too hot. |
| TS-60 | 90 | 54 | 99 | 100 | yes | 1.9279 | yes | 146.5 | Motor too hot. |
| TS-60 | 105 | 63 | 108 | 100 | NO | 2.2781 | yes | 179.6 | Over the fatigue rating. Motor too hot. |
| 165° is the only slot where TS-23 works: 150° is too weak once coupled, 180° is over the 1,000,000 cycle rating. If the gearhead drags more than expected on the bench, TS-34 at 120° is the fallback (1.41, 108 °C, 3 week lead). |   |   |   |   |   |   |   |   |   |
| R7 at every angle, chosen spring |   |   |   |   |   |   |   |   |   |
| Lowest ratio, 0-75° |   | 1.3034 |   |   |   |   |   |   |   |
| Spare drag, lbf·in |   | 1.3718 |   |   |   |   |   |   |   |
| KDC does not publish unpowered drag. If bench test 2 finds more than this on top of the motor friction already counted, use the TS-34. |   |   |   |   |   |   |   |   |   |

**Sheet: Other choices**

| Drive, feedback, relay and resistor |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue-grey cells are pasted from simulation. |   |   |   |   |   |   |
| Drive |   |   |   |   |   |   |
| Drive | Peak A | Needs, A | Peak OK | Dead state | Sim: shut from 75°, pump off | Verdict |
| VMC-1510Z | 10 | 11.838 | NO | open | - | Turned down. 10 A will not break a dry seat with 15 % in hand, and it has no speed loop to keep the gearhead under 8,000 rpm. On the shelf, \$74 cheaper. |
| VMC-2420B | 20 | 11.838 | yes | shorted | 5.3 s | Turned down. It shorts the motor when it dies, so the valve creeps shut in 5.3 s. It also has no reverse blocking, so the turning motor can hold up the line that the relay coil is watching. |
| VMC-2420Z | 20 | 11.838 | yes | open | with resistor | Chosen. Goes open-circuit when it dies, so the relay and resistor set the closing speed. |
| Position feedback |   |   |   |   |   |   |
| Sensor | Degrees per count | Flow per count, lightest job | R10 OK | Mount | Adds length | Verdict |
| ENC-500 | 0.0022 | 0.0002 | yes | Motor | too long | Turned down. Stack is 153 mm in a 150 mm tunnel. It also sits behind 1° of backlash and does not know where it is at power-up. |
| MAH-12 | 0.0879 | 0.009 | NO | Stem | - | Turned down. Nearly twice the allowed flow step. On the shelf. |
| MAH-14 | 0.022 | 0.0022 | yes | Stem | - | Chosen. Absolute, on the stem, so it sees past the backlash. |
| CPP-340 | 0.083 | 0.0085 | NO | Stem | - | Turned down on resolution. It would also wear under constant trimming. |
| Relay |   |   |   |   |   |   |
| Relay | Contact | Rating, A | Works |   |   | Verdict |
| RL-15C | SPDT | 15 | yes |   |   | Chosen, two per actuator. Spring return puts the resistor across the motor with no power at all. Four on the shelf. |
| RL-30A | SPST-NO | 30 | NO |   |   | Turned down. Opens when it loses power, so it cannot connect a resistor. |
| RL-15L | SPDT latching | 15 | NO |   |   | Turned down. Stays where it was when the power goes, which is the one thing it must not do. |
| Brake resistor (simulated, B35-24, 81:1, TS-23 at 165°) |   |   |   |   |   |   |
| Resistor, Ω | Slowest shut, s | Hardest landing, °/s | Landing torque, N·m | Under 1.0 s | Under 22.5 N·m | Verdict |
| 1 | 2.12 | 21 | 2.3 | NO | yes | too slow |
| 1.5 | 1.62 | 36 | 3.8 | NO | yes | too slow |
| 2.2 | 1.21 | 69 | 7.3 | NO | yes | too slow |
| 3.3 | 0.87 | 142 | 15.1 | yes | yes | CHOSEN |
| 4.7 | 0.65 | 241 | 25.5 | yes | NO | breaks the gearhead |
| 6.8 | 0.48 | 363 | 38.5 | yes | NO | breaks the gearhead |
| 10 | 0.37 | 489 | 51.8 | yes | NO | breaks the gearhead |
| 15 | 0.3 | 602 | 63.7 | yes | NO | breaks the gearhead |
| 22 | 0.26 | 684 | 72.5 | yes | NO | breaks the gearhead |
| 33 | 0.24 | 749 | 79.3 | yes | NO | breaks the gearhead |
| 47 | 0.23 | 789 | 83.6 | yes | NO | breaks the gearhead |
| 0 (shorted) | 5.33 | 8 | 0.8 | NO | yes | too slow |
| none | 0.21 | 892 | 94.4 | yes | NO | breaks the gearhead |
| 3.3 Ω is the only stocked value inside both limits. 2.2 and 4.7 are on the order so the bench can trim if back-driving drag is not what we estimated. Slow case: −5 % resistor, 25 °C motor, pump off, most friction. Hard case: +5 % resistor, hot motor, pump on, least friction. |   |   |   |   |   |   |

**Sheet: Order**

| Order list: two actuators, place Friday Nov 20, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices from the 16 Nov quote sheet (quantity-4 pricing). Freight and tax not included. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Actuators | 2 | Order date |   | 2026-11-20 |   | Needed by |   | 2027-01-08 |   |   |   |
| Line | Part no. | Description | Source | Per actuator | Need | On shelf | Buy | Unit \$ | Ext \$ | On dock | In time | Note for Isabella |
| 1 | B35-24 | Motor | KDC | 1 | 2 | 0 | 2 | 189 | 378 | 2026-12-18 | yes | Order lines 1 and 2 as one assembled set. KDC fits the pinion, assembles and runs in at no charge |
| 2 | P42-3-81 | Gearhead 81:1 | KDC | 1 | 2 | 0 | 2 | 214 | 428 | 2026-12-25 | yes | Longest lead. Must be in by Friday or KDC moves us behind the holidays |
| 3 | TS-23 | Spiral return spring | TSW | 1 | 2 | 0 | 10 | 38 | 380 | 2026-12-11 | yes | Minimum order 10. Eight go to stock |
| 4 | VMC-2420Z | Servo drive | VMC | 1 | 2 | 0 | 2 | 310 | 620 | 2026-12-18 | yes | Must be the Z. The B version on our shelf is not a substitute |
| 5 | MAH-14 | Position feedback | GSE | 1 | 2 | 0 | 2 | 96 | 192 | 2026-12-11 | yes | Must be the 14-bit. The 12-bit on our shelf is not a substitute |
| 6 | RL-15C | Relay SPDT 15 A, 28 V coil | GSE | 2 | 4 | 4 | 0 | 31 | 0 | on shelf | yes | K1 and K2. Uses all four on the shelf |
| 7 | RL-15C | Spare relays | GSE | 0 | 0 | 0 | 2 | 31 | 62 | 2026-11-20 | yes | Shelf goes to zero otherwise |
| 8 | WR25-3.3 | Wirewound resistor 25 W, 3.3 Ω | GSE | 1 | 2 | 0 | 2 | 8.5 | 17 | 2026-11-27 | yes | Brake resistor |
| 9 | WR25-2.2 | Same, 2.2 Ω | GSE | 0 | 0 | 0 | 2 | 8.5 | 17 | 2026-11-27 | yes | Bench trim |
| 10 | WR25-4.7 | Same, 4.7 Ω | GSE | 0 | 0 | 0 | 2 | 8.5 | 17 | 2026-11-27 | yes | Bench trim |
|   |   |   |   |   |   |   |   | Total order | 2111 |   |   |   |
|   |   | Parts for one actuator (R12) |   |   |   |   |   |   | 917.5 |   |   |   |
|   |   | Same, if all ten springs are charged to these two |   |   |   |   |   |   | 1069.5 |   |   |   |
|   | Latest arrival is the KDC set: five weeks lands on Christmas Day, so expect it Monday Dec 28. That leaves 11 days. |   |   |   |   |   |   |   |   |   |   |   |
|   | We are buying two against quantity-4 prices. Isabella should confirm KDC, Varden and GSE hold them at two. |   |   |   |   |   |   |   |   |   |   |   |
|   | Not on the quote sheet and not priced here: two coil diodes (1N4007 or equal) and one 22 AWG shielded pair per actuator, connectors, and the stem coupling, which has to carry 22.5 N·m. |   |   |   |   |   |   |   |   |   |   |   |
|   | If bench test 2 fails, order TS-34 (min 10, \$410, three weeks). That still fits before March 1. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Jobs**

| Jobs: where the disc sits and what it takes to hold it there |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Flow set by rate × speed × swath, checked against the recorder. Pump curve and boom calibration are for water, scaled by mix weight. |   |   |   |   |   |   |   |
| Pump flow, gpm | 0 | 50 | 100 | 150 | 200 | 250 | 300 |
| Pump pressure rise, psi (water) | 61 | 60.5 | 59 | 56 | 51.5 | 45.5 | 37.5 |
| Plumbing Cv, everything but the valve | 150 |   |   |   |   |   |   |
|   | Job 1 | Job 2 | Job 3 |   |   |   |   |
| Boom set | B | A | C |   |   |   |   |
| Rate, gal/ac | 5 | 2 | 10 |   |   |   |   |
| Mix weight, lb/gal | 8.34 | 8.42 | 10.68 |   |   |   |   |
| Speed, mph | 145 | 145 | 145 |   |   |   |   |
| Swath, ft | 65 | 65 | 65 |   |   |   |   |
| Boom set flow at 40 psi on water, gpm | 118 | 62 | 210 |   |   |   |   |
| Set flow, gpm | 95.202 | 38.0808 | 190.404 |   |   |   |   |
| Recorder median flow, gpm | 95.2 | 38.1 | 190.3 |   | Booms-on seconds only, TPF log |   |   |
| Boom pressure predicted, psi | 26.0368 | 15.2347 | 42.1094 |   |   |   |   |
| Recorder median boom pressure, psi | 26 | 15.3 | 42 |   | Agrees with prediction to 1 %, so the hydraulic model is good |   |   |
| Pump pressure at that flow, psi (water) | 59.1439 | 60.6192 | 52.3636 |   |   |   |   |
| Pressure left for the valve, psi (water) | 32.7043 | 45.4648 | 17.8692 |   |   |   |   |
| Valve Cv needed | 16.6473 | 5.6477 | 45.0426 |   |   |   |   |
| Working angle, ° | 22.4982 | 13.2662 | 35.6809 |   | Interpolated in the R11 Cv table |   |   |
| Pressure across the valve, psi (mix) | 32.7043 | 45.9009 | 22.8828 |   |   |   |   |
| Spring torque at that angle, lbf·in | 43.1246 | 41.0012 | 46.1566 |   |   |   |   |
| Water torque at that angle, lbf·in | 18.0671 | 13.237 | 26.6417 |   |   |   |   |
| Holding torque, no friction credit, lbf·in | 61.1917 | 54.2383 | 72.7983 |   | R8: water and spring both push shut; friction would help us, so it is left out |   |   |
| Holding torque, N·m | 6.9137 | 6.1281 | 8.2251 |   |   |   |   |
| Holding current, 25 °C motor, A (R8) | 2.9231 | 2.5909 | 3.4775 |   | Must stay under the motor continuous rating (Inputs, "Max continuous current") |   |   |
| Holding current, hot magnet, A | 3.1482 | 2.7905 | 3.7453 |   |   |   |   |
| Flow change per degree, % of rate | 0.0507 | 0.1021 | 0.0197 |   | Slope across 0.75° either side of the working angle, whole system |   |   |
| Flow change per feedback count, % (R10) | 0.0011 | 0.0022 | 0.0004 |   |   |   |   |
| Worst hold anywhere 0-75°, lbf·in | 61.3383 | 55.7137 | 77.278 |   | Protects the choice of continuous current limit |   |   |
| Worst hold current, hot magnet, A | 3.1557 | 2.8664 | 3.9758 |   |   |   |   |
| Rate of use (R11) |   |   |   |   |   |   |   |
| Open-close cycles on the reference day | 116 |   |   |   | Counted in the log, including two on battery before start |   |   |
| Flight hours that day | 3.065 |   |   |   | Seconds with ground speed above 60 mph. Engine-running time was 5.03 h |   |   |
| Cycles per flight hour | 37.8467 |   |   |   |   |   |   |
| Cycles in the required life | 227080 |   |   |   | Over 100,000 on either count of hours, so the 1,000,000 cycle spring column applies |   |   |

**Sheet: Opening sim**

| Opening simulation (live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Step-by-step, 0.5 ms. Rotor and gearhead inertia, full backlash taken up first, wet break-out, spring, water, duty limit, wire drop, current limit, speed limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | 22 V, hot, full open |   |   |   | Normal bus, hot, full open |   |   |   | 29.5 V, hot, full open |   |   |   | 22 V, job 1 angle |   |   |
| Bus, V | 22 |   |   |   | 27.5 |   |   |   | 29.5 |   |   |   | 22 |   |   |
| Target, ° | 75 |   |   |   | 75 |   |   |   | 75 |   |   |   | 22.4982 |   |   |
| Job (water load) | 3 |   |   |   | 3 |   |   |   | 3 |   |   |   | 1 |   |   |
| R hot, Ω | 0.7898 |   |   |   | 0.7898 |   |   |   | 0.7898 |   |   |   | 0.7898 |   |   |
| kt hot | 0.0271 |   |   |   | 0.0271 |   |   |   | 0.0271 |   |   |   | 0.0271 |   |   |
| Decel, °/s² | 12423.5 |   |   |   | 12423.5 |   |   |   | 12423.5 |   |   |   | 12080.8 |   |   |
| TIME, s | 0.2051 |   |   |   | 0.1664 |   |   |   | 0.1593 |   |   |   | 0.0752 |   |   |
| Distance at line speed, ft | 43.6139 |   |   |   | 35.3933 |   |   |   | 33.8674 |   |   |   | 15.9841 |   |   |
| Arrival speed, °/s | 68.7059 |   |   |   | 73.5013 |   |   |   | 71.0209 |   |   |   | 69.1868 |   |   |
| Peak supply current, A | 10.6049 |   |   |   | 10.8897 |   |   |   | 11.0185 |   |   |   | 10.6049 |   |   |
| Copper heat, J | 5.4903 |   |   |   | 5.0209 |   |   |   | 4.9738 |   |   |   | 2.1724 |   |   |
| Average supply current, A | 4.6653 |   |   |   | 4.4902 |   |   |   | 4.3631 |   |   |   | 3.7691 |   |   |
| Time step, s | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Angle ° | ω motor rad/s | Load N·m | I motor A | Angle ° | ω motor rad/s | Load N·m | I motor A | Angle ° | ω motor rad/s | Load N·m | I motor A | Angle ° | ω motor rad/s | Load N·m |
| 0 | -1 | 0 | 0 | 12.5 | -1 | 0 | 0 | 12.5 | -1 | 0 | 0 | 12.5 | -1 | 0 | 0 |
| 0.0005 | -1 | 23.8842 | 0 | 12.5 | -1 | 23.8842 | 0 | 12.5 | -1 | 23.8842 | 0 | 12.5 | -1 | 23.8842 | 0 |
| 0.001 | -0.9916 | 47.7683 | 0 | 12.5 | -0.9916 | 47.7683 | 0 | 12.5 | -0.9916 | 47.7683 | 0 | 12.5 | -0.9916 | 47.7683 | 0 |
| 0.0015 | -0.9747 | 71.6525 | 0 | 12.5 | -0.9747 | 71.6525 | 0 | 12.5 | -0.9747 | 71.6525 | 0 | 12.5 | -0.9747 | 71.6525 | 0 |
| 0.002 | -0.9493 | 95.5367 | 0 | 12.5 | -0.9493 | 95.5367 | 0 | 12.5 | -0.9493 | 95.5367 | 0 | 12.5 | -0.9493 | 95.5367 | 0 |
| 0.0025 | -0.9155 | 119.421 | 0 | 12.5 | -0.9155 | 119.421 | 0 | 12.5 | -0.9155 | 119.421 | 0 | 12.5 | -0.9155 | 119.421 | 0 |
| 0.003 | -0.8733 | 143.305 | 0 | 12.5 | -0.8733 | 143.305 | 0 | 12.5 | -0.8733 | 143.305 | 0 | 12.5 | -0.8733 | 143.305 | 0 |
| 0.0035 | -0.8226 | 167.189 | 0 | 12.5 | -0.8226 | 167.189 | 0 | 12.5 | -0.8226 | 167.189 | 0 | 12.5 | -0.8226 | 167.189 | 0 |
| 0.004 | -0.7635 | 191.073 | 0 | 12.5 | -0.7635 | 191.073 | 0 | 12.5 | -0.7635 | 191.073 | 0 | 12.5 | -0.7635 | 191.073 | 0 |
| 0.0045 | -0.6959 | 214.958 | 0 | 12.5 | -0.6959 | 214.958 | 0 | 12.5 | -0.6959 | 214.958 | 0 | 12.5 | -0.6959 | 214.958 | 0 |
| 0.005 | -0.6199 | 238.842 | 0 | 12.5 | -0.6199 | 238.842 | 0 | 12.5 | -0.6199 | 238.842 | 0 | 12.5 | -0.6199 | 238.842 | 0 |
| 0.0055 | -0.5354 | 262.726 | 0 | 12.5 | -0.5354 | 262.726 | 0 | 12.5 | -0.5354 | 262.726 | 0 | 12.5 | -0.5354 | 262.726 | 0 |
| 0.006 | -0.4425 | 286.61 | 0 | 12.5 | -0.4425 | 286.61 | 0 | 12.5 | -0.4425 | 286.61 | 0 | 12.5 | -0.4425 | 286.61 | 0 |
| 0.0065 | -0.3411 | 310.494 | 0 | 12.5 | -0.3411 | 310.494 | 0 | 12.5 | -0.3411 | 310.494 | 0 | 12.5 | -0.3411 | 310.494 | 0 |
| 0.007 | -0.2313 | 334.378 | 0 | 12.2753 | -0.2313 | 334.378 | 0 | 12.5 | -0.2313 | 334.378 | 0 | 12.5 | -0.2313 | 334.378 | 0 |
| 0.0075 | -0.113 | 357.828 | 0 | 11.6158 | -0.113 | 358.263 | 0 | 12.5 | -0.113 | 358.263 | 0 | 12.5 | -0.113 | 357.828 | 0 |
| 0.008 | 0.0135 | 380.004 | 8.1882 | 10.9922 | 0.0137 | 382.147 | 8.1883 | 12.5 | 0.0137 | 382.147 | 8.1883 | 12.5 | 0.0135 | 380.004 | 8.1878 |
| 0.0085 | 0.1479 | 390.968 | 8.2131 | 10.6839 | 0.1488 | 396.024 | 8.2133 | 12.5 | 0.1488 | 396.024 | 8.2133 | 12.5 | 0.1479 | 390.968 | 8.2079 |
| 0.009 | 0.2862 | 401.305 | 8.1863 | 10.3932 | 0.2889 | 409.871 | 8.1829 | 12.5 | 0.2889 | 409.871 | 8.1829 | 12.5 | 0.2862 | 401.312 | 8.1763 |
| 0.0095 | 0.4281 | 411.113 | 8.0073 | 10.1173 | 0.4339 | 423.755 | 8 | 12.5 | 0.4339 | 423.755 | 8 | 12.5 | 0.4281 | 411.132 | 7.9924 |
| 0.01 | 0.5735 | 420.608 | 7.877 | 9.8503 | 0.5837 | 437.862 | 7.8715 | 12.5 | 0.5837 | 437.862 | 7.8715 | 12.5 | 0.5735 | 420.644 | 7.8571 |
| 0.0105 | 0.7223 | 429.745 | 7.797 | 9.5933 | 0.7386 | 452.126 | 7.7882 | 12.5 | 0.7386 | 452.126 | 7.7882 | 12.5 | 0.7223 | 429.803 | 7.7718 |
| 0.011 | 0.8743 | 438.484 | 7.687 | 9.3476 | 0.8985 | 466.492 | 7.6685 | 12.5 | 0.8985 | 466.492 | 7.6685 | 12.5 | 0.8743 | 438.57 | 7.6566 |
| 0.0115 | 1.0294 | 446.882 | 7.5858 | 9.1114 | 1.0635 | 481.005 | 7.5797 | 12.5 | 1.0635 | 481.005 | 7.5797 | 12.5 | 1.0294 | 447 | 7.5499 |
| 0.012 | 1.1874 | 454.947 | 7.5578 | 8.8846 | 1.2336 | 495.625 | 7.5497 | 12.5 | 1.2336 | 495.625 | 7.5497 | 12.5 | 1.1875 | 455.103 | 7.5165 |
| 0.0125 | 1.3483 | 462.609 | 7.4672 | 8.6691 | 1.4089 | 510.283 | 7.4181 | 12.5 | 1.4089 | 510.283 | 7.4181 | 12.5 | 1.3485 | 462.807 | 7.4201 |
| 0.013 | 1.5119 | 469.965 | 7.3374 | 8.4623 | 1.5894 | 525.102 | 7.2922 | 12.3314 | 1.5894 | 525.102 | 7.2922 | 12.5 | 1.5122 | 470.209 | 7.2846 |
| 0.0135 | 1.6782 | 477.079 | 7.2404 | 8.2622 | 1.7751 | 539.748 | 7.1872 | 11.9195 | 1.7751 | 540.074 | 7.1872 | 12.5 | 1.6785 | 477.375 | 7.1818 |
| 0.014 | 1.8469 | 483.926 | 7.1551 | 8.0696 | 1.966 | 553.727 | 7.1017 | 11.5264 | 1.9661 | 555.174 | 7.1016 | 12.5 | 1.8473 | 484.277 | 7.0906 |
| 0.0145 | 2.018 | 490.505 | 7.0727 | 7.8846 | 2.1618 | 567.051 | 6.9628 | 11.1517 | 2.1625 | 570.38 | 6.9623 | 12.5 | 2.0186 | 490.916 | 7.002 |
| 0.015 | 2.1915 | 496.827 | 6.9401 | 7.7068 | 2.3624 | 579.82 | 6.8399 | 10.7926 | 2.3642 | 585.755 | 6.839 | 12.5 | 2.1922 | 497.302 | 6.8632 |
| 0.0155 | 2.3672 | 502.967 | 6.8375 | 7.5342 | 2.5675 | 592.046 | 6.7479 | 10.4488 | 2.5714 | 601.281 | 6.7465 | 12.1598 | 2.3681 | 503.51 | 6.7546 |
| 0.016 | 2.5451 | 508.899 | 6.7559 | 7.3673 | 2.7768 | 603.72 | 6.6657 | 10.1205 | 2.784 | 616.263 | 6.6612 | 11.7385 | 2.5462 | 509.514 | 6.6668 |
| 0.0165 | 2.7251 | 514.609 | 6.6915 | 7.2068 | 2.9904 | 614.859 | 6.5314 | 9.8072 | 3.002 | 630.535 | 6.5241 | 11.3371 | 2.7264 | 515.299 | 6.5961 |
| 0.017 | 2.9071 | 520.087 | 6.5838 | 7.0527 | 3.2078 | 625.558 | 6.3946 | 9.5063 | 3.225 | 644.199 | 6.3838 | 10.9529 | 2.9086 | 520.856 | 6.4815 |
| 0.0175 | 3.0911 | 525.398 | 6.4681 | 6.9033 | 3.4291 | 635.842 | 6.2878 | 9.2171 | 3.4528 | 657.292 | 6.2772 | 10.5847 | 3.0929 | 526.251 | 6.3592 |
| 0.018 | 3.2769 | 530.563 | 6.356 | 6.7581 | 3.654 | 645.698 | 6.1452 | 8.9399 | 3.6853 | 669.804 | 6.1227 | 10.2328 | 3.279 | 531.503 | 6.2408 |
| 0.0185 | 3.4645 | 535.584 | 6.2719 | 6.6169 | 3.8823 | 655.193 | 6.0168 | 8.6729 | 3.9222 | 681.824 | 5.9989 | 9.8948 | 3.467 | 536.613 | 6.15 |
| 0.019 | 3.654 | 540.435 | 6.1453 | 6.4805 | 4.1141 | 664.328 | 5.9799 | 8.416 | 4.1633 | 693.343 | 5.9868 | 9.5708 | 3.6567 | 541.557 | 6.0157 |
| 0.0195 | 3.8451 | 545.177 | 6.0335 | 6.3471 | 4.349 | 673.012 | 6.0171 | 8.1718 | 4.4086 | 704.25 | 6.028 | 9.2641 | 3.8483 | 546.396 | 5.8979 |
| 0.02 | 4.0379 | 549.798 | 5.9693 | 6.2172 | 4.587 | 681.179 | 6.0649 | 7.9421 | 4.6576 | 714.514 | 6.0811 | 8.9754 | 4.0415 | 551.117 | 5.8288 |
| 0.0205 | 4.2324 | 554.246 | 5.9964 | 6.0921 | 4.828 | 688.844 | 6.099 | 7.7265 | 4.9103 | 724.156 | 6.0955 | 8.7043 | 4.2364 | 555.665 | 5.8491 |
| 0.021 | 4.4284 | 558.419 | 6.0317 | 5.9747 | 5.0716 | 696.05 | 6.1216 | 7.5239 | 5.1665 | 733.256 | 6.1612 | 8.4484 | 4.433 | 559.941 | 5.8778 |

… (757 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Closing sim**

| Closing simulation on spring and brake resistor (live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Step-by-step, 1 ms. Motor free until the relay has released, then shorted through the resistor. Landing torque = stem speed × √(reflected inertia × gearhead stiffness). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | R6 worst: from 75°, pump off |   |   | Hardest landing: from 75°, pump on |   |   | End of pass, job 1 |   |   | End of pass, job 2 |   |   | End of pass, job 3 |   |   |
| Start angle, ° | 75 |   |   | 75 |   |   | 22.4982 |   |   | 13.2662 |   |   | 35.6809 |   |   |
| Brake resistor, Ω | 3.135 |   |   | 3.465 |   |   | 3.3 |   |   | 3.3 |   |   | 3.3 |   |   |
| Winding, °C | 25 |   |   | 100 |   |   | 90 |   |   | 90 |   |   | 90 |   |   |
| Magnet, °C | 25 |   |   | 90 |   |   | 80 |   |   | 80 |   |   | 80 |   |   |
| Back-drive efficiency | 0.6111 |   |   | 0.72 |   |   | 0.6111 |   |   | 0.6111 |   |   | 0.6111 |   |   |
| Brake comes on at, s | 0.025 |   |   | 0.025 |   |   | 0.05 |   |   | 0.05 |   |   | 0.05 |   |   |
| Load column | 1 |   |   | 2 |   |   | 3 |   |   | 4 |   |   | 5 |   |   |
| TIME TO SHUT, s | 0.873 |   |   | 0.376 |   |   | 0.168 |   |   | 0.117 |   |   | 0.207 |   |   |
| Stem speed at the stop, °/s | 36.9608 |   |   | 142.287 |   |   | 80.3149 |   |   | 85.8337 |   |   | 89.8189 |   |   |
| Landing torque in gearhead, N·m | 3.9154 |   |   | 15.0731 |   |   | 8.5081 |   |   | 9.0927 |   |   | 9.5149 |   |   |
| Gearhead limit, N·m | 22.5 |   |   | 22.5 |   |   | 22.5 |   |   | 22.5 |   |   | 22.5 |   |   |
| Peak brake current, A | 1.1923 |   |   | 2.3243 |   |   | 1.9923 |   |   | 1.6525 |   |   | 2.5315 |   |   |
| Heat in resistor, J | 2.5211 |   |   | 4.4189 |   |   | 0.8084 |   |   | 0.3672 |   |   | 1.7399 |   |   |
| Time step, s | 0.001 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Angle ° | ω motor rad/s | I brake A | Angle ° | ω motor rad/s | I brake A | Angle ° | ω motor rad/s | I brake A | Angle ° | ω motor rad/s | I brake A | Angle ° | ω motor rad/s | I brake A |
| 0 | 75 | 0 | 0 | 75 | 0 | 0 | 22.4982 | 0 | 0 | 13.2662 | 0 | 0 | 35.6809 | 0 | 0 |
| 0.001 | 74.9963 | 5.2229 | 0 | 74.995 | 7.1146 | 0 | 22.4941 | 5.8912 | 0 | 13.2627 | 5.02 | 0 | 35.6757 | 7.3232 | 0 |
| 0.002 | 74.9889 | 10.4455 | 0 | 74.9849 | 14.2292 | 0 | 22.4857 | 11.7834 | 0 | 13.2556 | 10.04 | 0 | 35.6653 | 14.6467 | 0 |
| 0.003 | 74.9778 | 15.6675 | 0 | 74.9698 | 21.3437 | 0 | 22.4732 | 17.6779 | 0 | 13.2449 | 15.06 | 0 | 35.6498 | 21.9706 | 0 |
| 0.004 | 74.9631 | 20.8887 | 0 | 74.9497 | 28.4582 | 0 | 22.4566 | 23.5756 | 0 | 13.2307 | 20.0798 | 0 | 35.6291 | 29.2953 | 0 |
| 0.005 | 74.9446 | 26.1088 | 0 | 74.9245 | 35.5724 | 0 | 22.4357 | 29.4777 | 0 | 13.213 | 25.0988 | 0 | 35.6032 | 36.621 | 0 |
| 0.006 | 74.9224 | 31.3274 | 0 | 74.8943 | 42.6865 | 0 | 22.4107 | 35.3853 | 0 | 13.1917 | 30.1169 | 0 | 35.5721 | 43.948 | 0 |
| 0.007 | 74.8966 | 36.5444 | 0 | 74.8591 | 49.8004 | 0 | 22.3815 | 41.2994 | 0 | 13.1668 | 35.1339 | 0 | 35.5358 | 51.2764 | 0 |
| 0.008 | 74.867 | 41.7593 | 0 | 74.8188 | 56.914 | 0 | 22.3481 | 47.2211 | 0 | 13.1384 | 40.1495 | 0 | 35.4944 | 58.6065 | 0 |
| 0.009 | 74.8338 | 46.972 | 0 | 74.7735 | 64.0274 | 0 | 22.3105 | 53.1516 | 0 | 13.1065 | 45.1637 | 0 | 35.4477 | 65.9392 | 0 |
| 0.01 | 74.7969 | 52.1822 | 0 | 74.7232 | 71.1404 | 0 | 22.2687 | 59.092 | 0 | 13.071 | 50.1762 | 0 | 35.3959 | 73.2786 | 0 |
| 0.011 | 74.7563 | 57.3895 | 0 | 74.6679 | 78.25 | 0 | 22.2227 | 65.0433 | 0 | 13.0319 | 55.1869 | 0 | 35.3388 | 80.6257 | 0 |
| 0.012 | 74.712 | 62.5937 | 0 | 74.6075 | 85.3529 | 0 | 22.1724 | 70.996 | 0 | 12.9894 | 60.1955 | 0 | 35.2766 | 87.981 | 0 |
| 0.013 | 74.6641 | 67.7835 | 0 | 74.5421 | 92.4485 | 0 | 22.118 | 76.9421 | 0 | 12.9432 | 65.1992 | 0 | 35.2092 | 95.3454 | 0 |
| 0.014 | 74.6125 | 72.9555 | 0 | 74.4717 | 99.5362 | 0 | 22.0594 | 82.8812 | 0 | 12.8936 | 70.1891 | 0 | 35.1365 | 102.718 | 0 |
| 0.015 | 74.5572 | 78.1086 | 0 | 74.3963 | 106.62 | 0 | 21.9966 | 88.8127 | 0 | 12.8404 | 75.1641 | 0 | 35.0586 | 110.097 | 0 |
| 0.016 | 74.4984 | 83.2413 | 0 | 74.3158 | 113.708 | 0 | 21.9296 | 94.7365 | 0 | 12.7837 | 80.1231 | 0 | 34.9755 | 117.484 | 0 |
| 0.017 | 74.4359 | 88.3533 | 0 | 74.2304 | 120.8 | 0 | 21.8584 | 100.661 | 0 | 12.7236 | 85.065 | 0 | 34.8872 | 124.88 | 0 |
| 0.018 | 74.3697 | 93.4819 | 0 | 74.1399 | 127.892 | 0 | 21.783 | 106.587 | 0 | 12.6599 | 90.0003 | 0 | 34.7936 | 132.286 | 0 |
| 0.019 | 74.3 | 98.6279 | 0 | 74.0445 | 134.968 | 0 | 21.7034 | 112.514 | 0 | 12.5928 | 94.9441 | 0 | 34.6948 | 139.705 | 0 |
| 0.02 | 74.2265 | 103.792 | 0 | 73.944 | 142.026 | 0 | 21.6196 | 118.444 | 0 | 12.5221 | 99.8967 | 0 | 34.5907 | 147.119 | 0 |
| 0.021 | 74.1495 | 108.966 | 0 | 73.8385 | 149.077 | 0 | 21.5316 | 124.379 | 0 | 12.4479 | 104.859 | 0 | 34.4814 | 154.516 | 0 |
| 0.022 | 74.0687 | 114.126 | 0 | 73.7281 | 156.127 | 0 | 21.4394 | 130.319 | 0 | 12.3702 | 109.82 | 0 | 34.3669 | 161.905 | 0 |
| 0.023 | 73.9844 | 119.272 | 0 | 73.6127 | 163.179 | 0 | 21.3431 | 136.252 | 0 | 12.2891 | 114.776 | 0 | 34.2471 | 169.342 | 0 |
| 0.024 | 73.8964 | 124.407 | 0 | 73.4923 | 170.244 | 0 | 21.2425 | 142.173 | 0 | 12.2044 | 119.727 | 0 | 34.1221 | 176.827 | 0 |
| 0.025 | 73.8047 | 129.548 | 1.0101 | 73.3668 | 177.32 | 1.1299 | 21.1377 | 148.081 | 0 | 12.1162 | 124.678 | 0 | 33.9917 | 184.31 | 0 |
| 0.026 | 73.7124 | 130.488 | 1.0174 | 73.2395 | 180.019 | 1.1471 | 21.0288 | 153.994 | 0 | 12.0245 | 129.636 | 0 | 33.856 | 191.788 | 0 |
| 0.027 | 73.6195 | 131.402 | 1.0245 | 73.1103 | 182.646 | 1.1638 | 20.9157 | 159.913 | 0 | 11.9293 | 134.601 | 0 | 33.7151 | 199.237 | 0 |
| 0.028 | 73.5259 | 132.288 | 1.0315 | 72.9793 | 185.222 | 1.1803 | 20.7984 | 165.842 | 0 | 11.8306 | 139.548 | 0 | 33.5689 | 206.678 | 0 |
| 0.029 | 73.4317 | 133.147 | 1.0382 | 72.8465 | 187.743 | 1.1963 | 20.6769 | 171.782 | 0 | 11.7284 | 144.468 | 0 | 33.4174 | 214.179 | 0 |
| 0.03 | 73.337 | 133.97 | 1.0446 | 72.712 | 190.179 | 1.2118 | 20.5512 | 177.716 | 0 | 11.6227 | 149.364 | 0 | 33.2606 | 221.707 | 0 |
| 0.031 | 73.2416 | 134.755 | 1.0507 | 72.5758 | 192.549 | 1.2269 | 20.4213 | 183.632 | 0 | 11.5136 | 154.252 | 0 | 33.0984 | 229.231 | 0 |
| 0.032 | 73.1458 | 135.504 | 1.0565 | 72.4379 | 194.899 | 1.2419 | 20.2872 | 189.527 | 0 | 11.401 | 159.13 | 0 | 32.9309 | 236.796 | 0 |
| 0.033 | 73.0494 | 136.24 | 1.0623 | 72.2984 | 197.201 | 1.2566 | 20.149 | 195.402 | 0 | 11.285 | 164.003 | 0 | 32.7581 | 244.386 | 0 |
| 0.034 | 72.9525 | 136.964 | 1.0679 | 72.1573 | 199.423 | 1.2708 | 20.0066 | 201.315 | 0 | 11.1656 | 168.871 | 0 | 32.5798 | 251.972 | 0 |
| 0.035 | 72.8552 | 137.664 | 1.0734 | 72.0148 | 201.565 | 1.2844 | 19.86 | 207.287 | 0 | 11.0427 | 173.746 | 0 | 32.3962 | 259.554 | 0 |
| 0.036 | 72.7573 | 138.329 | 1.0786 | 71.8707 | 203.63 | 1.2976 | 19.7091 | 213.226 | 0 | 10.9163 | 178.633 | 0 | 32.2072 | 267.161 | 0 |
| 0.037 | 72.659 | 138.96 | 1.0835 | 71.7252 | 205.663 | 1.3105 | 19.5541 | 219.132 | 0 | 10.7865 | 183.5 | 0 | 32.0129 | 274.803 | 0 |
| 0.038 | 72.5603 | 139.572 | 1.0883 | 71.5783 | 207.678 | 1.3234 | 19.395 | 225.027 | 0 | 10.6533 | 188.328 | 0 | 31.8131 | 282.421 | 0 |
| 0.039 | 72.4612 | 140.166 | 1.0929 | 71.43 | 209.71 | 1.3363 | 19.2316 | 230.899 | 0 | 10.5167 | 193.154 | 0 | 31.6079 | 290.05 | 0 |
| 0.04 | 72.3616 | 140.739 | 1.0973 | 71.2803 | 211.704 | 1.349 | 19.0642 | 236.752 | 0 | 10.3766 | 197.991 | 0 | 31.3973 | 297.714 | 0 |
| 0.041 | 72.2617 | 141.285 | 1.1016 | 71.1292 | 213.598 | 1.3611 | 18.8925 | 242.666 | 0 | 10.2332 | 202.798 | 0 | 31.1813 | 305.419 | 0 |

… (1,458 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Thermal day**

| Motor temperature through the reference day (live) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Two-node model (winding, housing) stepped along every pass in the 19 Aug log. Steps are 5 s or less with booms on, 30 s or less with booms off. |   |   |   |   |   |   |   |   |   |   |
| Log time, s | Clock | Step, s | Job | New pass | Current, A | Copper loss, W | Winding, °C | Housing, °C | Winding heat capacity, J/K | 11 |
| 0 | 06:31:12 | 0 | 0 | 0 | 0 | 0 | 65 | 65 | Housing heat capacity, J/K | 122.581 |
| 24 | 06:31:36 | 24 | 0 | 0 | 0 | 0 | 65 | 65 | Heat per opening, J | 3.2298 |
| 48 | 06:32:00 | 24 | 0 | 0 | 0 | 0 | 65 | 65 |   |   |
| 71 | 06:32:23 | 23 | 0 | 0 | 0 | 0 | 65 | 65 | PEAK WINDING, °C | 101.043 |
| 95 | 06:32:47 | 24 | 0 | 0 | 0 | 0 | 65 | 65 | Peak housing, °C | 89.487 |
| 97 | 06:32:49 | 2 | 0 | 1 | 0 | 0 | 65.2681 | 65.0011 | Job 1 peak, °C | 93.4385 |
| 100 | 06:32:52 | 3 | 0 | 0 | 0 | 0 | 65.2341 | 65.0041 | Job 2 peak, °C | 101.043 |
| 102 | 06:32:54 | 2 | 0 | 1 | 0 | 0 | 65.4822 | 65.007 | Job 3 peak, °C | 97.8948 |
| 131 | 06:33:23 | 29 | 0 | 0 | 0 | 0 | 65.1342 | 65.0424 | Margin to limit, K | 13.9569 |
| 161 | 06:33:53 | 30 | 0 | 0 | 0 | 0 | 65.0659 | 65.0478 |   |   |
| 190 | 06:34:22 | 29 | 0 | 0 | 0 | 0 | 65.0526 | 65.0473 |   |   |
| 220 | 06:34:52 | 30 | 0 | 0 | 0 | 0 | 65.0487 | 65.0458 |   |   |
| 249 | 06:35:21 | 29 | 0 | 0 | 0 | 0 | 65.0466 | 65.0443 |   |   |
| 278 | 06:35:50 | 29 | 0 | 0 | 0 | 0 | 65.0449 | 65.0428 |   |   |
| 308 | 06:36:20 | 30 | 0 | 0 | 0 | 0 | 65.0433 | 65.0413 |   |   |
| 337 | 06:36:49 | 29 | 0 | 0 | 0 | 0 | 65.0418 | 65.0398 |   |   |
| 366 | 06:37:18 | 29 | 0 | 0 | 0 | 0 | 65.0404 | 65.0385 |   |   |
| 396 | 06:37:48 | 30 | 0 | 0 | 0 | 0 | 65.039 | 65.0371 |   |   |
| 425 | 06:38:17 | 29 | 0 | 0 | 0 | 0 | 65.0376 | 65.0358 |   |   |
| 454 | 06:38:46 | 29 | 0 | 0 | 0 | 0 | 65.0363 | 65.0346 |   |   |
| 484 | 06:39:16 | 30 | 0 | 0 | 0 | 0 | 65.035 | 65.0333 |   |   |
| 513 | 06:39:45 | 29 | 0 | 0 | 0 | 0 | 65.0338 | 65.0322 |   |   |
| 543 | 06:40:15 | 30 | 0 | 0 | 0 | 0 | 65.0326 | 65.0311 |   |   |
| 572 | 06:40:44 | 29 | 0 | 0 | 0 | 0 | 65.0315 | 65.03 |   |   |
| 601 | 06:41:13 | 29 | 0 | 0 | 0 | 0 | 65.0304 | 65.029 |   |   |
| 631 | 06:41:43 | 30 | 0 | 0 | 0 | 0 | 65.0293 | 65.0279 |   |   |
| 660 | 06:42:12 | 29 | 0 | 0 | 0 | 0 | 65.0283 | 65.027 |   |   |
| 690 | 06:42:42 | 30 | 0 | 0 | 0 | 0 | 65.0273 | 65.026 |   |   |
| 719 | 06:43:11 | 29 | 0 | 0 | 0 | 0 | 65.0263 | 65.0251 |   |   |
| 748 | 06:43:40 | 29 | 0 | 0 | 0 | 0 | 65.0254 | 65.0242 |   |   |
| 778 | 06:44:10 | 30 | 0 | 0 | 0 | 0 | 65.0245 | 65.0234 |   |   |
| 807 | 06:44:39 | 29 | 0 | 0 | 0 | 0 | 65.0237 | 65.0226 |   |   |
| 812 | 06:44:44 | 5 | 1 | 1 | 3.0577 | 6.6004 | 67.9411 | 65.0522 |   |   |
| 817 | 06:44:49 | 5 | 1 | 0 | 3.0578 | 6.6662 | 70.0642 | 65.1324 |   |   |
| 822 | 06:44:54 | 5 | 1 | 0 | 3.0581 | 6.7151 | 71.7919 | 65.2497 |   |   |
| 827 | 06:44:59 | 5 | 1 | 0 | 3.0585 | 6.7556 | 73.2087 | 65.396 |   |   |
| 832 | 06:45:04 | 5 | 1 | 0 | 3.059 | 6.7897 | 74.381 | 65.5647 |   |   |
| 837 | 06:45:09 | 5 | 1 | 0 | 3.0596 | 6.8186 | 75.3611 | 65.7508 |   |   |
| 842 | 06:45:14 | 5 | 1 | 0 | 3.0603 | 6.8435 | 76.1899 | 65.9503 |   |   |
| 859 | 06:45:31 | 17 | 0 | 0 | 0 | 0 | 70.6784 | 66.448 |   |   |
| 876 | 06:45:48 | 17 | 0 | 0 | 0 | 0 | 68.4014 | 66.63 |   |   |
| 880 | 06:45:52 | 4 | 1 | 1 | 3.0634 | 6.7009 | 70.5797 | 66.6681 |   |   |
| 884 | 06:45:56 | 4 | 1 | 0 | 3.0635 | 6.7505 | 72.1739 | 66.7361 |   |   |
| 888 | 06:46:00 | 4 | 1 | 0 | 3.0638 | 6.7874 | 73.5266 | 66.8267 |   |   |
| 892 | 06:46:04 | 4 | 1 | 0 | 3.0641 | 6.8193 | 74.6802 | 66.9358 |   |   |
| 896 | 06:46:08 | 4 | 0 | 0 | 0 | 0 | 73.3927 | 67.0415 |   |   |
| 900 | 06:46:12 | 4 | 1 | 1 | 3.0648 | 6.8196 | 74.8491 | 67.1463 |   |   |
| 904 | 06:46:16 | 4 | 1 | 0 | 3.0652 | 6.8541 | 75.8475 | 67.2688 |   |   |
| 908 | 06:46:20 | 4 | 1 | 0 | 3.0656 | 6.8785 | 76.7083 | 67.4038 |   |   |
| 912 | 06:46:24 | 4 | 1 | 0 | 3.0661 | 6.9 | 77.4557 | 67.5491 |   |   |
| 942 | 06:46:54 | 30 | 0 | 0 | 0 | 0 | 70.0825 | 68.2096 |   |   |
| 946 | 06:46:58 | 4 | 1 | 1 | 3.069 | 6.7633 | 72.2647 | 68.2411 |   |   |
| 949 | 06:47:01 | 3 | 1 | 0 | 3.0691 | 6.8131 | 73.4888 | 68.285 |   |   |
| 953 | 06:47:05 | 4 | 1 | 0 | 3.0692 | 6.8414 | 74.8984 | 68.3641 |   |   |
| 958 | 06:47:10 | 5 | 0 | 0 | 0 | 0 | 73.57 | 68.4617 |   |   |
| 962 | 06:47:14 | 4 | 1 | 1 | 3.0699 | 6.846 | 75.2418 | 68.5405 |   |   |
| 967 | 06:47:19 | 5 | 1 | 0 | 3.0701 | 6.885 | 76.6789 | 68.6685 |   |   |

… (1,420 more rows in the original file)

(1 chart on this sheet)

**Sheet: Load tables**

| Load tables: every 0.25° of stem angle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bench torque traces (lbf·in), flow solved through pump, plumbing, valve and booms, and the net stem torques the two simulations read. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open wet at 0° uses the 0.25° reading, because the bench trace starts from zero torque. Pump head and flow are solved in water terms; pressures are then scaled by mix weight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Angle, ° | Open wet max | Close wet max | Close wet min | Cv | Water torque /10 psi | J1 flow it1 | J1 flow it2 | J1 flow it3 | J1 flow it4 | J1 flow it5 | J1 flow it6 | J1 flow it7 | J1 flow it8 | J1 valve dp, psi | J1 water torque |
| 0 | 34.5 | 25.7 | 24.9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 61 | 0 |
| 0.25 | 34.5 | 25.1 | 23.9 | 0.045 | 0.045 | 0.3367 | 0.3515 | 0.3515 | 0.3515 | 0.3515 | 0.3515 | 0.3515 | 0.3515 | 60.9961 | 0.2745 |
| 0.5 | 31.3 | 23.9 | 23 | 0.09 | 0.09 | 0.6735 | 0.7029 | 0.7029 | 0.7029 | 0.7029 | 0.7029 | 0.7029 | 0.7029 | 60.9915 | 0.5489 |
| 0.75 | 29.7 | 22.5 | 21.7 | 0.135 | 0.135 | 1.0102 | 1.0543 | 1.0543 | 1.0543 | 1.0543 | 1.0543 | 1.0543 | 1.0543 | 60.9862 | 0.8233 |
| 1 | 27.6 | 21.7 | 20.7 | 0.18 | 0.18 | 1.3469 | 1.4056 | 1.4056 | 1.4056 | 1.4056 | 1.4056 | 1.4056 | 1.4056 | 60.9802 | 1.0976 |
| 1.25 | 26.8 | 20.1 | 19.9 | 0.225 | 0.225 | 1.6836 | 1.7569 | 1.7569 | 1.7569 | 1.7569 | 1.7569 | 1.7569 | 1.7569 | 60.9734 | 1.3719 |
| 1.5 | 24.6 | 19 | 18.6 | 0.27 | 0.27 | 2.0203 | 2.1082 | 2.1082 | 2.1082 | 2.1082 | 2.1082 | 2.1082 | 2.1082 | 60.966 | 1.6461 |
| 1.75 | 22.9 | 18 | 17.9 | 0.315 | 0.315 | 2.3569 | 2.4594 | 2.4594 | 2.4594 | 2.4594 | 2.4594 | 2.4594 | 2.4594 | 60.9578 | 1.9202 |
| 2 | 21.5 | 17.1 | 16.2 | 0.36 | 0.36 | 2.6935 | 2.8105 | 2.8105 | 2.8105 | 2.8105 | 2.8105 | 2.8105 | 2.8105 | 60.9489 | 2.1942 |
| 2.25 | 19.4 | 15.9 | 15.4 | 0.405 | 0.405 | 3.03 | 3.1616 | 3.1616 | 3.1616 | 3.1616 | 3.1616 | 3.1616 | 3.1616 | 60.9392 | 2.468 |
| 2.5 | 17.9 | 15 | 14.1 | 0.45 | 0.45 | 3.3665 | 3.5126 | 3.5126 | 3.5126 | 3.5126 | 3.5126 | 3.5126 | 3.5126 | 60.9289 | 2.7418 |
| 2.75 | 16.7 | 14.1 | 13.5 | 0.495 | 0.495 | 3.7029 | 3.8635 | 3.8635 | 3.8635 | 3.8635 | 3.8635 | 3.8635 | 3.8635 | 60.9178 | 3.0154 |
| 3 | 14.9 | 12.7 | 12.1 | 0.54 | 0.54 | 4.0393 | 4.2143 | 4.2143 | 4.2143 | 4.2143 | 4.2143 | 4.2143 | 4.2143 | 60.906 | 3.2889 |
| 3.25 | 13.1 | 11.6 | 11.3 | 0.585 | 0.585 | 4.3756 | 4.5651 | 4.565 | 4.565 | 4.565 | 4.565 | 4.565 | 4.565 | 60.8936 | 3.5623 |
| 3.5 | 11.7 | 10.4 | 10.3 | 0.63 | 0.63 | 4.7118 | 4.9157 | 4.9156 | 4.9156 | 4.9156 | 4.9156 | 4.9156 | 4.9156 | 60.8804 | 3.8355 |
| 3.75 | 9.7 | 9.5 | 8.6 | 0.675 | 0.675 | 5.0479 | 5.2662 | 5.2661 | 5.2661 | 5.2661 | 5.2661 | 5.2661 | 5.2661 | 60.8664 | 4.1085 |
| 4 | 8.3 | 8.5 | 8 | 0.72 | 0.72 | 5.3839 | 5.6167 | 5.6165 | 5.6165 | 5.6165 | 5.6165 | 5.6165 | 5.6165 | 60.8518 | 4.3813 |
| 4.25 | 8.2 | 8.4 | 7.8 | 0.765 | 0.765 | 5.7199 | 5.9669 | 5.9668 | 5.9668 | 5.9668 | 5.9668 | 5.9668 | 5.9668 | 60.8365 | 4.654 |
| 4.5 | 8.2 | 8.1 | 7.8 | 0.81 | 0.81 | 6.0557 | 6.3171 | 6.317 | 6.317 | 6.317 | 6.317 | 6.317 | 6.317 | 60.8204 | 4.9265 |
| 4.75 | 8.3 | 8.1 | 7.9 | 0.855 | 0.855 | 6.3914 | 6.6672 | 6.667 | 6.667 | 6.667 | 6.667 | 6.667 | 6.667 | 60.8037 | 5.1987 |
| 5 | 7.8 | 7.8 | 7.5 | 0.9 | 0.9 | 6.727 | 7.0171 | 7.0169 | 7.0169 | 7.0169 | 7.0169 | 7.0169 | 7.0169 | 60.7862 | 5.4708 |
| 5.25 | 8.2 | 8.3 | 8.1 | 1.01 | 0.96 | 7.5469 | 7.8718 | 7.8716 | 7.8716 | 7.8716 | 7.8716 | 7.8716 | 7.8716 | 60.7405 | 5.8311 |
| 5.5 | 8.5 | 8.1 | 7.7 | 1.12 | 1.02 | 8.366 | 8.7255 | 8.7253 | 8.7253 | 8.7253 | 8.7253 | 8.7253 | 8.7253 | 60.6907 | 6.1904 |
| 5.75 | 8.1 | 8.4 | 7.7 | 1.23 | 1.08 | 9.1842 | 9.5783 | 9.5779 | 9.5779 | 9.5779 | 9.5779 | 9.5779 | 9.5779 | 60.6366 | 6.5488 |
| 6 | 7.8 | 8.5 | 7.7 | 1.34 | 1.14 | 10.0015 | 10.4299 | 10.4295 | 10.4295 | 10.4295 | 10.4295 | 10.4295 | 10.4295 | 60.5784 | 6.9059 |
| 6.25 | 8.5 | 8.4 | 7.8 | 1.45 | 1.2 | 10.8177 | 11.2803 | 11.2798 | 11.2798 | 11.2798 | 11.2798 | 11.2798 | 11.2798 | 60.516 | 7.2619 |
| 6.5 | 8.4 | 8.4 | 8 | 1.56 | 1.26 | 11.6328 | 12.1294 | 12.1289 | 12.1289 | 12.1289 | 12.1289 | 12.1289 | 12.1289 | 60.4496 | 7.6166 |
| 6.75 | 8.5 | 8.4 | 7.8 | 1.67 | 1.32 | 12.4466 | 12.9771 | 12.9766 | 12.9766 | 12.9766 | 12.9766 | 12.9766 | 12.9766 | 60.379 | 7.97 |
| 7 | 8.3 | 8.7 | 8.2 | 1.78 | 1.38 | 13.2592 | 13.8234 | 13.8227 | 13.8228 | 13.8228 | 13.8228 | 13.8228 | 13.8228 | 60.3044 | 8.322 |
| 7.25 | 8.9 | 8.4 | 8.2 | 1.89 | 1.44 | 14.0703 | 14.6681 | 14.6674 | 14.6674 | 14.6674 | 14.6674 | 14.6674 | 14.6674 | 60.2257 | 8.6725 |
| 7.5 | 8.8 | 8.7 | 8.1 | 2 | 1.5 | 14.8801 | 15.5112 | 15.5104 | 15.5104 | 15.5104 | 15.5104 | 15.5104 | 15.5104 | 60.1431 | 9.0215 |
| 7.75 | 8.2 | 8.7 | 8.3 | 2.11 | 1.56 | 15.6882 | 16.3526 | 16.3517 | 16.3517 | 16.3517 | 16.3517 | 16.3517 | 16.3517 | 60.0565 | 9.3688 |
| 8 | 8.4 | 8.7 | 7.9 | 2.22 | 1.62 | 16.4948 | 17.1922 | 17.1912 | 17.1912 | 17.1912 | 17.1912 | 17.1912 | 17.1912 | 59.966 | 9.7145 |
| 8.25 | 8.7 | 8.5 | 8.3 | 2.33 | 1.68 | 17.2997 | 18.0298 | 18.0288 | 18.0288 | 18.0288 | 18.0288 | 18.0288 | 18.0288 | 59.8715 | 10.0584 |
| 8.5 | 8.5 | 8.6 | 8.2 | 2.44 | 1.74 | 18.1028 | 18.8656 | 18.8644 | 18.8644 | 18.8644 | 18.8644 | 18.8644 | 18.8644 | 59.7732 | 10.4005 |
| 8.75 | 8.4 | 8.6 | 8.2 | 2.55 | 1.8 | 18.904 | 19.6993 | 19.698 | 19.698 | 19.698 | 19.698 | 19.698 | 19.698 | 59.6711 | 10.7408 |
| 9 | 8.1 | 8.6 | 7.8 | 2.66 | 1.86 | 19.7033 | 20.5309 | 20.5295 | 20.5295 | 20.5295 | 20.5295 | 20.5295 | 20.5295 | 59.5652 | 11.0791 |
| 9.25 | 8.5 | 8.6 | 8.1 | 2.77 | 1.92 | 20.5006 | 21.3603 | 21.3588 | 21.3588 | 21.3588 | 21.3588 | 21.3588 | 21.3588 | 59.4556 | 11.4155 |
| 9.5 | 8.6 | 8.4 | 7.5 | 2.88 | 1.98 | 21.2958 | 22.1874 | 22.1858 | 22.1858 | 22.1858 | 22.1858 | 22.1858 | 22.1858 | 59.3423 | 11.7498 |
| 9.75 | 8.5 | 8.4 | 7.8 | 2.99 | 2.04 | 22.0889 | 23.0122 | 23.0104 | 23.0104 | 23.0104 | 23.0104 | 23.0104 | 23.0104 | 59.2253 | 12.082 |
| 10 | 8.6 | 8.6 | 8.2 | 3.1 | 2.1 | 22.8798 | 23.8345 | 23.8327 | 23.8327 | 23.8327 | 23.8327 | 23.8327 | 23.8327 | 59.1047 | 12.412 |
| 10.25 | 8.5 | 8.5 | 8.3 | 3.295 | 2.16 | 24.2761 | 25.2862 | 25.2841 | 25.2841 | 25.2841 | 25.2841 | 25.2841 | 25.2841 | 58.8822 | 12.7186 |
| 10.5 | 8.3 | 8.2 | 8 | 3.49 | 2.22 | 25.6648 | 26.7296 | 26.7273 | 26.7273 | 26.7273 | 26.7273 | 26.7273 | 26.7273 | 58.6488 | 13.02 |
| 10.75 | 8.4 | 8.6 | 8.3 | 3.685 | 2.28 | 27.0455 | 28.1645 | 28.1619 | 28.1619 | 28.1619 | 28.1619 | 28.1619 | 28.1619 | 58.4048 | 13.3163 |
| 11 | 8.5 | 8.2 | 7.6 | 3.88 | 2.34 | 28.418 | 29.5903 | 29.5875 | 29.5875 | 29.5875 | 29.5875 | 29.5875 | 29.5875 | 58.1504 | 13.6072 |
| 11.25 | 8.8 | 8.6 | 7.8 | 4.075 | 2.4 | 29.7817 | 31.0068 | 31.0037 | 31.0037 | 31.0037 | 31.0037 | 31.0037 | 31.0037 | 57.8859 | 13.8926 |
| 11.5 | 8.3 | 8.7 | 7.9 | 4.27 | 2.46 | 31.1364 | 32.4137 | 32.4103 | 32.4103 | 32.4103 | 32.4103 | 32.4103 | 32.4103 | 57.6116 | 14.1725 |
| 11.75 | 8.5 | 8.7 | 8.1 | 4.465 | 2.52 | 32.4818 | 33.8105 | 33.8068 | 33.8068 | 33.8068 | 33.8068 | 33.8068 | 33.8068 | 57.3279 | 14.4466 |
| 12 | 8.5 | 8.3 | 8 | 4.66 | 2.58 | 33.8176 | 35.197 | 35.193 | 35.193 | 35.193 | 35.193 | 35.193 | 35.193 | 57.035 | 14.715 |
| 12.25 | 8.6 | 8.6 | 7.8 | 4.855 | 2.64 | 35.1433 | 36.5729 | 36.5686 | 36.5686 | 36.5686 | 36.5686 | 36.5686 | 36.5686 | 56.7333 | 14.9776 |
| 12.5 | 8.5 | 8.6 | 8 | 5.05 | 2.7 | 36.4589 | 37.9378 | 37.9332 | 37.9332 | 37.9332 | 37.9332 | 37.9332 | 37.9332 | 56.4231 | 15.2342 |
| 12.75 | 8.4 | 9 | 7.7 | 5.245 | 2.76 | 37.7639 | 39.2916 | 39.2866 | 39.2866 | 39.2866 | 39.2866 | 39.2866 | 39.2866 | 56.1046 | 15.4849 |
| 13 | 8.5 | 8.5 | 8.4 | 5.44 | 2.82 | 39.0582 | 40.6339 | 40.6286 | 40.6286 | 40.6286 | 40.6286 | 40.6286 | 40.6286 | 55.7784 | 15.7295 |
| 13.25 | 8.5 | 8.5 | 8.3 | 5.635 | 2.88 | 40.3414 | 41.9644 | 41.9588 | 41.9588 | 41.9588 | 41.9588 | 41.9588 | 41.9588 | 55.4446 | 15.968 |
| 13.5 | 8.8 | 8.6 | 8.2 | 5.83 | 2.94 | 41.6135 | 43.2831 | 43.2771 | 43.2771 | 43.2771 | 43.2771 | 43.2771 | 43.2771 | 55.1036 | 16.2005 |
| 13.75 | 8.4 | 8.2 | 8.1 | 6.025 | 3 | 42.874 | 44.5896 | 44.5833 | 44.5833 | 44.5833 | 44.5833 | 44.5833 | 44.5833 | 54.7558 | 16.4267 |

… (245 more rows and more columns in the original file)

… (4 more sheets in the original file: Catalog, Bench data, Method &amp; checks, Assumptions)
