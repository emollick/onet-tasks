# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WO-2519\_Converter\_Specification\_Rev0.docx

[Open the file](output/WO-2519_Converter_Specification_Rev0.docx) · Word document, 388 KB

Purchase specification for quotation. Pumpkin Creek Wind, LLC, Banner County, Nebraska

| **Specification** | WO-2519, Rev 0, June 19, 2026                                          |
|-------------------|------------------------------------------------------------------------|
| **Issued by**     | Wood River Motor & Drive, LLC, Grand Island, Nebraska                  |
| **Owner**         | Pumpkin Creek Wind, LLC                                                |
| **Quotes due**    | July 17, 2026. Fixed price. Options in Section 13 priced apart         |
| **Questions**     | In writing to Natalie Little, natalie@wrmdrive.com                     |
| **Comes with**    | Terms and conditions and price form, sent separately by Natalie Little |

**Contents**

1 About this specification 2

2 Scope of supply 3

3 Site and service conditions 4

4 Ratings 5

5 Performance on the grid 6

6 Protection 7

7 Control and interfaces 8

8 Mechanical, access and safety 9

9 Standards 9

10 Tests and acceptance 10

11 Documents and models 11

12 Spares, training, support and warranty 11

13 Options, priced apart 12

14 Assumptions and open points 12

Appendix A Generator data and torque table 14

Appendix B Grid and site electrical data 15

Appendix C CANopen messages and fault codes 15

Appendix D Terminals, cables and space 16

Appendix E Duty profile 17

Appendix F Data sheet, to be filled in by the Supplier 18

Appendix G Deviations, to be filled in by the Supplier 21

#### 1 About this specification

We are buying 22 frequency converters to replace the original rotor converters in 22 doubly fed wind turbines (Halden W77/1500, 1,500 kW, commissioned 2009). The tower, generator, cables, switchboard and turbine controller stay. The wind farm has also signed a new grid agreement, and the new converters have to meet it.

**What will catch you out.** Five things at this site are not what a catalog assumes:

- **Low frequency.** The turbine we have data for ran 650 hours in a year within 3 Hz of synchronous speed, at about 400 A. Most failed modules came from there. Items 4.3, 4.4 and 4.11.

- **Two generators.** Thirteen turbines have one make, nine another. One sets the rotor current, the other sets the rotor voltage. Items 4.6, 7.10 and 6.5.

- **A 320 A line side.** Switch F3 cannot be changed. Reactive power has to be shared between stator and line side. Items 4.8 and 7.2.

- **The door.** 640 mm at the sill and no crane. The converter goes in as pieces. Items 8.5 and 8.6.

- **Hot, high, dusty.** 50 °C inlet air at 1,500 m, with every rating at the same time. Items 3.1, 3.2 and 3.7.

**How to read it.** Every requirement has a number, and "shall" is used only there. The "Check" column says how we verify it: factory test, site test, calculation, inspection or certificate. The "Basis" column says where the number comes from. "Sheet" means a sheet in our sizing workbook for this job, which we keep. "Site limit" marks a point where equipment that stays leaves no choice.

**Deviations.** List every item you cannot meet in Appendix G. Any item not listed there is taken as offered and met.

Table 1. Words used

| **Word**             | **Meaning here**                                                               |
|----------------------|--------------------------------------------------------------------------------|
| **Unit**             | One turbine generator with its converter, seen at the 575 V bus                |
| **POI**              | Point of interconnection, 115 kV side of the farm transformer                  |
| **Full duty**        | 1,500 kW net and 510 kvar delivered at 1,440 rpm, 584 V at the 575 V bus       |
| **Deliver / absorb** | Reactive power toward the grid (+) / from the grid (−)                         |
| **NXR, KRM**         | Generator types NXR-560-6 (Norrland) and WR-1500-6 (Kestrel Rotating Machines) |
| **X1, X2 and so on** | Terminals in Appendix D                                                        |
| **Event**            | A voltage excursion inside Table 5                                             |
| **First converter**  | The first one built to this order, or identical hardware                       |

Figure 1. One turbine, and the limits of supply

(picture: One-line diagram of a turbine with the converter between terminals X1 and X2)

#### 2 Scope of supply

What stays with Wood River Motor & Drive (WRM) and the Owner is in Table 2.

| **No.** | **Requirement**                                                                                                                                                                                             | **Check**  | **Basis**                    |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------------------------|
| **2.1** | The Supplier shall supply 22 frequency converters, each complete with rotor-side converter, line-side converter, DC link, line filter, rotor output filter, ride-through protection, controls and cabinets. | Inspection | Site data                    |
| **2.2** | All 22 converters shall have the same part number and the same hardware revision.                                                                                                                           | Inspection | Site data                    |
| **2.3** | The Supplier shall include every lug, busbar, adapter and gland needed to connect the existing cables and coolant hoses with no splice and no cable longer than it is today.                                | Inspection | Site survey; Cabinet drawing |
| **2.4** | If the offered converter needs more than the 41 l/min in 3.10, the Supplier shall include the pump, pipe and wiring changes in the base price.                                                              | Inspection | Sheet Climate                |
| **2.5** | The Supplier shall have at least one commissioning technician on site for assembly and start-up of every converter.                                                                                         | Inspection | Site survey                  |
| **2.6** | The Supplier shall include one set of every special tool, lifting gear and lead needed for assembly and for power module exchange.                                                                          | Inspection | Site survey                  |
| **2.7** | The first two converters shall reach site by June 15, 2027.                                                                                                                                                 | Inspection | Sheet Schedule               |
| **2.8** | The other 20 converters shall reach site by July 20, 2027.                                                                                                                                                  | Inspection | Sheet Schedule               |

Table 2. Who does what

| **Work or equipment**                                                                             | **Supplier** | **WRM** | **Owner**   |
|---------------------------------------------------------------------------------------------------|--------------|---------|-------------|
| Converters, adapters, special tools, spare set                                                    | Yes          |         |             |
| Delivery, packed, to Pumpkin Creek Wind                                                           | Yes          |         |             |
| Removal of old cabinets                                                                           |              | Yes     |             |
| Carrying in, bolting down, connecting cables and hoses                                            | Guides       | Yes     |             |
| Assembly of pieces, start-up, site tests                                                          | Yes          | Helps   |             |
| Turbine controller settings                                                                       |              | Yes     |             |
| Loop changes, only if more than 41 l/min is needed                                                | Yes          |         |             |
| F3, K1, Q1, cables, plinth, generator, outdoor heat exchanger, coolant loop, 480 V and UPS supply |              |         | Stays as is |
| Cap bank, farm transformer, facility controller                                                   |              |         | Yes         |
| Access: two turbines at a time, four working days each pair                                       |              |         | Yes         |

#### 3 Site and service conditions

Pumpkin Creek Wind is in Banner County, Nebraska. The converters stand inside the tower base. Every rating in Section 4 applies with all the conditions of this section present together.

| **No.**  | **Requirement**                                                                                                                                                                                    | **Check**                 | **Basis**              |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|------------------------|
| **3.1**  | The converter shall meet every rating at an altitude of 1,500 m.                                                                                                                                   | Calculation               | Sheet Climate          |
| **3.2**  | The converter shall meet every rating, with no time limit, with 50 °C air at the cabinet inlet.                                                                                                    | Factory test; Calculation | Sheet Climate          |
| **3.3**  | The converter shall come through 72 hours unpowered at −30 °C with no damage.                                                                                                                      | Factory test              | Sheet Climate          |
| **3.4**  | After that cold soak, the converter shall bring itself to "ready" within 6 hours of its 480 V supply returning, with no outside heat.                                                              | Factory test              | Sheet Climate          |
| **3.5**  | The converter shall withstand storage and transport in its packing from −40 °C to +60 °C.                                                                                                          | Certificate               | WRM choice             |
| **3.6**  | The converter shall hold relative humidity inside every cabinet at 80 % or less before it reports "ready", with condensation running down the tower wall.                                          | Factory test; Inspection  | Site survey            |
| **3.7**  | Every cabinet shall be Type 12 to NEMA 250-2020. The site has fine, gritty, wind-blown dust, and water drips on the cabinet roofs.                                                                 | Certificate               | Site survey            |
| **3.8**  | The converter shall run without time limit at any 575 V bus voltage from 490 V to 640 V.                                                                                                           | Factory test              | Sheet Network          |
| **3.9**  | The converter line terminals shall have a short-circuit rating of at least 50 kA rms symmetrical at 600 V, with the existing 400 A F3 fuses ahead of them.                                         | Certificate               | Sheet Fault_and_filter |
| **3.10** | The converter shall meet every rating with a coolant flow of 41 l/min of 50/50 water-glycol.                                                                                                       | Factory test; Calculation | Sheet Climate          |
| **3.11** | With 40 °C outside air, 41 l/min and full duty, the coolant temperature reported to the turbine controller shall stay below 60 °C. The outdoor heat exchanger is rated 60 kW at 40 °C outside air. | Calculation; Site test    | Sheet Climate          |
| **3.12** | Heat given off to the tower-base air at full duty shall be 9 kW or less.                                                                                                                           | Factory test; Calculation | Sheet Climate          |

#### 4 Ratings

These are the ratings needed at site, not catalog ratings. The Supplier works out the catalog size. "Full duty" means 1,500 kW net and 510 kvar delivered, at 1,440 rpm and 584 V on the 575 V bus. Table 3 and Figure 2 give the rotor-side current. The one margin used is 5 %, on rotor-side current below 11 Hz and on rotor voltage. No other margin is hidden in the numbers, and none is left at 11 Hz and above because the generator sets the limit there.

| **No.**  | **Requirement**                                                                                                                                                | **Check**                 | **Basis**           |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|---------------------|
| **4.1**  | The converter shall hold 1,500 kW net at the 575 V bus, without time limit, at 1,440 rpm and no more than 10.40 kNm air-gap torque.                            | Site test                 | Sheet Gen_duty      |
| **4.2**  | The converter shall run at every generator speed from 800 to 1,580 rpm on the torque table in Appendix A.                                                      | Site test; Calculation    | Sheet Gen_duty      |
| **4.3**  | The rotor-side converter shall carry the currents in Table 3 without time limit.                                                                               | Factory test              | Sheet Low_speed     |
| **4.4**  | At 0 Hz the rotor-side rating shall hold with the peak of the wave (665 A) standing in any one phase, without time limit.                                      | Factory test              | Sheet Low_speed     |
| **4.5**  | The rotor-side converter shall carry 110 % of Table 3 for 60 s once in every 10 minutes.                                                                       | Factory test              | Sheet Inputs        |
| **4.6**  | The rotor-side converter shall deliver at least 770 V rms line to line, fundamental, at 0 to 19 Hz, measured at the X2 terminals, at every bus voltage in 3.8. | Factory test              | Sheet Rotor_voltage |
| **4.7**  | The line-side converter shall carry 320 A rms at X1 without time limit.                                                                                        | Factory test              | Sheet Gen_duty      |
| **4.8**  | The converter shall keep the one-minute average current at X1 at or below 320 A, except during 4.9. Switch F3 stays and may not carry more (site limit).       | Factory test; Site test   | Sheet Gen_duty      |
| **4.9**  | The converter shall hold 10.40 kNm from 1,440 to 1,580 rpm for at least 10 s at every bus voltage in 3.8. About 385 kW then leaves the rotor circuit.          | Factory test; Calculation | Sheet Rotor_voltage |
| **4.10** | Total converter loss at full duty shall be 43 kW or less.                                                                                                      | Factory test              | Sheet Climate       |
| **4.11** | The calculated power-cycling life of every power module shall be at least 20 years on the duty profile in Appendix E at 50 °C inlet air.                       | Calculation               | Sheet Low_speed     |

Table 3. Rotor-side current without time limit

| **Rotor frequency** | **0 to 1 Hz**      | **3 Hz**          | **5 Hz**          | **11 Hz and above**        |
|---------------------|--------------------|-------------------|-------------------|----------------------------|
| **Generator speed** | 1,180 to 1,220 rpm | 1,140 / 1,260 rpm | 1,100 / 1,300 rpm | up to 980 / from 1,420 rpm |
| **Current, A rms**  | **470**            | **490**           | **510**           | **610**                    |

Straight line between the points. Below 11 Hz the values are the calculated need plus 5 %. The calculated need at full duty is 602 A; 610 A is the limit of the NXR generator, so a higher continuous rating has no use here.

(picture: Required rotor-side current against rotor frequency)

Figure 2. Rotor-side current, required and present

#### 5 Performance on the grid

These requirements carry Appendix G of the Owner's grid agreement with Lodgepole Creek Public Power District (the District) to the converter terminals. Reactive power is the total of generator stator and line-side converter, measured at the 575 V bus.

| **No.**  | **Requirement**                                                                                                                                                                                                                                                  | **Check**                 | **Basis**              |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|------------------------|
| **5.1**  | The converter shall deliver and absorb the reactive power in Table 4 without time limit.                                                                                                                                                                         | Factory test; Site test   | Sheet Network          |
| **5.2**  | The same reactive power shall be available at every active power from 150 to 1,500 kW.                                                                                                                                                                           | Calculation; Site test    | Sheet Network          |
| **5.3**  | The converter shall meet Table 4 with no reduction of active power.                                                                                                                                                                                              | Site test                 | Sheet Network          |
| **5.4**  | With an NXR-560-6 generator the rotor current shall not pass 610 A continuous or 670 A for 60 s.                                                                                                                                                                 | Factory test; Site test   | Sheet Gen_duty         |
| **5.5**  | With a WR-1500-6 generator the rotor current shall not pass 520 A continuous or 570 A for 60 s.                                                                                                                                                                  | Factory test; Site test   | Sheet Gen_duty         |
| **5.6**  | After a step in the reactive set point from −520 to +510 kvar, or back, the reactive power shall reach 90 % of its change within 0.20 s of the CANopen message.                                                                                                  | Factory test; Site test   | Sheet Controller       |
| **5.7**  | Steady reactive power shall be within ±10 kvar of the set point.                                                                                                                                                                                                 | Site test                 | WRM choice             |
| **5.8**  | The converter shall run without time limit from 58.8 to 61.2 Hz.                                                                                                                                                                                                 | Factory test              | Grid agreement G.4     |
| **5.9**  | The converter shall run for at least 299 s in any 600 s from 57.0 to 58.8 Hz and from 61.2 to 61.8 Hz.                                                                                                                                                           | Factory test              | Grid agreement G.4     |
| **5.10** | The converter shall stay connected at a rate of change of frequency up to 5.0 Hz/s, averaged over 0.1 s.                                                                                                                                                         | Factory test; Calculation | Grid agreement G.4     |
| **5.11** | The converter shall ride through every event in Table 5, balanced and unbalanced, with contactor K1 closed and current flowing.                                                                                                                                  | Factory test; Calculation | Grid agreement G.5     |
| **5.12** | The converter shall ride through any four events of Table 5 in 10 s and any six in 120 s, starting from full duty.                                                                                                                                               | Factory test; Calculation | Grid agreement G.5(a)  |
| **5.13** | After an event within 5.11 or 5.12 the converter shall run on without a stop or a restart.                                                                                                                                                                       | Factory test              | Grid agreement G.5(b)  |
| **5.14** | For POI voltage below 0.90 per unit the unit shall add reactive current of at least 32 A at 575 V for each 1 % of voltage drop, until either 670 A rotor current (570 A with a WR-1500-6) or 352 A at X1 is reached. 32 A is 2 % of rated unit current, 1,591 A. | Factory test; Calculation | Grid agreement G.5(b)  |
| **5.15** | That current shall reach 90 % of its final value within 60 ms of the start of the event.                                                                                                                                                                         | Factory test              | Grid agreement G.5(b)  |
| **5.16** | Active power shall be back to 90 % of its value before the event within 1.0 s after POI voltage returns above 0.90 per unit.                                                                                                                                     | Factory test; Calculation | Grid agreement G.5(c)  |
| **5.17** | Peak air-gap torque shall stay below 23 kNm, in either direction, in every event of Table 5 from full duty, with each generator type. The gearbox sets this limit (site limit).                                                                                  | Calculation; Factory test | Sheet Fault_and_filter |
| **5.18** | Steady air-gap torque shall be within ±0.10 kNm of the set point at 10.40 kNm, one-minute average.                                                                                                                                                               | Site test                 | Sheet Uprate           |
| **5.19** | After a step of 0.8 kNm in the torque set point, air-gap torque shall reach 90 % of its change within 20 ms.                                                                                                                                                     | Factory test              | WRM choice             |
| **5.20** | Phase lag from torque set point to air-gap torque shall be 15 degrees or less at 1.71 Hz, so that the turbine controller's drive-train damper keeps working.                                                                                                     | Factory test              | TCM-3 list P-109       |
| **5.21** | Harmonic current of each unit at the 575 V bus shall stay inside Table 6 from 10 % to 100 % of rated power.                                                                                                                                                      | Site test; Calculation    | Sheet Fault_and_filter |
| **5.22** | The Supplier shall show by calculation that 22 units meet IEEE Std 519-2022 at the POI with zero, one and two cap bank stages on, using Appendix B.                                                                                                              | Calculation               | Sheet Fault_and_filter |

Table 4. Reactive power at the 575 V bus, stator and line side together

| **Bus voltage, V** | **Active power, kW** | **Deliver, kvar** | **Absorb, kvar** |
|--------------------|----------------------|-------------------|------------------|
| 580 to 640         | 150 to 1,500         | 510               | 520              |
| 565 to 580         | 150 to 1,300         | 510               | 520              |
| 565 to 580         | 1,300 to 1,500       | 280               | 520              |
| 530 to 565         | 150 to 1,500         | 280               | 520              |
| 520 to 530         | 1,000 to 1,500       | 0                 | 520              |
| 490 to 530         | 150 to 1,000         | 280               | 520              |

The farm transformer, cables and cap bank sit between the units and the POI. With the POI at 0.95 per unit and full Mvar delivered, the 575 V bus is at 584 V. The low-voltage rows occur when the farm absorbs, or when the POI is at 0.90 per unit. At any other point inside 3.8, the unit stays connected at 0 kvar.

Table 5. Voltage events to ride through

| **POI voltage, per unit** | **Voltage at 575 V bus, per unit of 575 V** | **Minimum time, s** |
|---------------------------|---------------------------------------------|---------------------|
| above 1.20                | above 1.22                                  | may trip            |
| above 1.10 to 1.20        | above 1.11 to 1.22                          | 1.0                 |
| 0.90 to 1.10              | 0.85 to 1.11                                | no limit            |
| 0.70 to below 0.90        | 0.68 to below 0.85                          | 3.0                 |
| 0.50 to below 0.70        | 0.48 to below 0.68                          | 2.5                 |
| 0.25 to below 0.50        | 0.24 to below 0.48                          | 1.2                 |
| 0.00 to below 0.25        | 0.00 to below 0.24                          | 0.16                |

Lowest phase for low voltage, highest phase for high voltage. The terminal column allows for the pad transformer tap (35,363 V) and is used for settings and for tests.

Table 6. Harmonic current of one unit, percent of 1,591 A

| **Order** | **2 to 10**                 | **11 to 16** | **17 to 22** | **23 to 34** | **35 to 50** | **Total demand distortion** |
|-----------|-----------------------------|--------------|--------------|--------------|--------------|-----------------------------|
| Limit, %  | 2.0 (even orders to 6: 1.0) | 1.0          | 0.75         | 0.30         | 0.15         | 2.5                         |

These are the IEEE Std 519-2022 limits for over 69 kV to 161 kV, applied to each unit.

#### 6 Protection

| **No.**  | **Requirement**                                                                                                                                                        | **Check**                | **Basis**              |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|------------------------|
| **6.1**  | Peak voltage at the generator slip rings, line to line, shall be 2,000 V or less in every running state and every event of Table 5, with rotor cables up to 91 m long. | Factory test; Site test  | Sheet Fault_and_filter |
| **6.2**  | Rate of rise of voltage at the slip rings, 10 to 90 %, shall be 1,000 V/µs or less under the same conditions.                                                          | Factory test; Site test  | Sheet Fault_and_filter |
| **6.3**  | As delivered, every voltage and frequency trip in the converter shall be set no tighter than Table 5 (terminal values), 5.8, 5.9 and 5.10.                             | Inspection; Factory test | Grid agreement G.6     |
| **6.4**  | A WRM technician shall be able to widen or narrow every voltage and frequency trip from the service software, in steps of 0.01 per unit, 0.1 Hz and 0.01 s or finer.   | Factory test             | Grid agreement G.6     |
| **6.5**  | The converter shall refuse to close K1 when the selected generator set does not match the connected generator. The two open-circuit rotor voltages differ by 30 %.     | Factory test; Site test  | Sheet Gen_KRM          |
| **6.6**  | At an overspeed trip the converter shall hold torque until K1 is open.                                                                                                 | Factory test; Site test  | TCM-3 list P-104       |
| **6.7**  | The converter shall trip when the CANopen heartbeat counter stands still for 200 ms.                                                                                   | Factory test             | TCM-3 list             |
| **6.8**  | A short circuit at the X2 terminals at full duty shall be switched off with no failed power device.                                                                    | Factory test             | WRM choice             |
| **6.9**  | The DC link shall fall below 50 V within 5 minutes of isolation.                                                                                                       | Factory test             | WRM choice             |
| **6.10** | The converter shall store the last 50 trips and grid events with waveforms of at least 1 s before and 5 s after, sampled at 2 kHz or faster.                           | Factory test             | WRM choice             |

#### 7 Control and interfaces

The turbine controller is a Halden TCM-3. Nobody on the Owner's side holds its firmware source, so the converter has to fit the controller (site limit). Terminals are in Appendix D.

| **No.**  | **Requirement**                                                                                                                                         | **Check**               | **Basis**                          |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|------------------------------------|
| **7.1**  | The converter shall exchange every message in Appendix C with the same bytes, scaling, node number and timing as the present converter.                 | Factory test; Site test | TCM-3 list                         |
| **7.2**  | The converter shall accept one reactive set point for the whole unit and divide it between stator and line side by itself, inside 4.8, 5.4 and 5.5.     | Factory test; Site test | TCM-3 list; Sheet Gen_duty         |
| **7.3**  | Fault codes sent to the turbine controller shall be in the range F100 to F199 and keep the meanings listed in Appendix C.                               | Factory test            | TCM-3 list                         |
| **7.4**  | The converter shall work with the existing encoder: 2,048 pulses per revolution, HTL, two channels and zero.                                            | Factory test            | NXR data sheet; Old service manual |
| **7.5**  | The converter shall operate the existing stator contactor K1, of both makes on site, through X6 at 24 V DC.                                             | Site test               | Old service manual; Site survey    |
| **7.6**  | The converter shall use the existing stator voltage sensing (X8, 690 V class) and current transformers (X9, 2,000 : 5, class 0.5).                      | Site test               | Old service manual                 |
| **7.7**  | The converter shall draw no more than 12 kVA from the 480 V auxiliary supply, heaters included.                                                         | Factory test            | Old service manual                 |
| **7.8**  | The converter shall draw no more than 600 VA from the 120 V turbine UPS.                                                                                | Factory test            | Old service manual                 |
| **7.9**  | The converter shall meet 5.11 with its 480 V supply dipping to the same per-unit voltage for the same time.                                             | Factory test            | Grid agreement G.5                 |
| **7.10** | Every converter shall hold settings for both generator types.                                                                                           | Factory test            | Sheet Gen_KRM                      |
| **7.11** | Changing from one generator set to the other shall need no change of hardware and take 15 minutes or less.                                              | Factory test            | Sheet Gen_KRM                      |
| **7.12** | Service software shall run on a desktop operating system that still gets security updates from its maker, at delivery and for 10 years after.           | Certificate             | Site survey                        |
| **7.13** | Service software shall do every setting, log and firmware task with no internet connection and no license that expires.                                 | Factory test            | Site survey                        |
| **7.14** | The Supplier shall hand over at least four software licenses and the passwords for every setting a WRM technician needs to exchange parts and start up. | Inspection              | WRM choice                         |
| **7.15** | Remote access shall be off at delivery and possible only after a switch is turned at the cabinet.                                                       | Inspection              | WRM choice                         |

#### 8 Mechanical, access and safety

The tower door and the old plinth set these limits (site limit). See Figure 3 and Appendix D. Technicians work in the tower base with cabinet doors shut while the turbine runs.

| **No.**  | **Requirement**                                                                                                                         | **Check**    | **Basis**                           |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------|--------------|-------------------------------------|
| **8.1**  | The assembled converter shall stand on the existing 2,400 x 800 mm plinth with no overhang.                                             | Inspection   | Sheet Access                        |
| **8.2**  | The assembled converter shall be no more than 2,200 mm high above the plinth.                                                           | Inspection   | Sheet Access                        |
| **8.3**  | The assembled converter with coolant shall have a mass of 2,000 kg or less.                                                             | Inspection   | Sheet Access                        |
| **8.4**  | The converter shall bolt to the existing 12 x M12 plinth holes with no drilling or welding on the plinth or platform.                   | Inspection   | Site survey                         |
| **8.5**  | Every piece, as carried in, shall be no more than 600 mm wide, 1,750 mm high and 1,500 mm long.                                         | Inspection   | Sheet Access                        |
| **8.6**  | Every piece with its lifting gear shall have a mass of 500 kg or less.                                                                  | Inspection   | Sheet Access                        |
| **8.7**  | Installation shall need no main crane and no removal of a tower section, nacelle or rotor.                                              | Inspection   | Site survey                         |
| **8.8**  | Assembly of one converter, from pieces at the tower door to ready for cables, shall take no more than 16 working hours.                 | Site test    | Sheet Schedule                      |
| **8.9**  | The X1 terminals shall accept two 4/0 AWG copper cables per phase, and the X2 terminals two 350 kcmil shielded copper cables per phase. | Inspection   | Old service manual; Site survey     |
| **8.10** | All cables shall enter from below through the existing 300 x 250 mm openings.                                                           | Inspection   | Cabinet drawing                     |
| **8.11** | Coolant connections shall be 1.25 inch quick couplings that reach the existing hoses at the left side of C3, 250 mm above the plinth.   | Inspection   | Old service manual; Cabinet drawing |
| **8.12** | All service work shall be possible from the front with 1,050 mm of clear floor.                                                         | Inspection   | Cabinet drawing                     |
| **8.13** | Two technicians shall be able to exchange any one power module within 4 hours with the tools in 2.6.                                    | Factory test | WRM choice                          |
| **8.14** | Every cabinet door shall have a lock.                                                                                                   | Inspection   | Site survey                         |
| **8.15** | Every cabinet shall have a voltage-present light, visible with the door shut, that is on when X1, X2 or the DC link is above 50 V.      | Factory test | Site survey                         |
| **8.16** | With a door open, no live part over 50 V shall be open to touch by a finger (IP2X, IEC 60529:1989+A2:2013).                             | Inspection   | WRM choice                          |
| **8.17** | Sound pressure 1 m in front of the closed cabinets at full duty shall be 75 dB(A) or less.                                              | Factory test | WRM choice                          |

#### 9 Standards

Table 7 lists the only standards we mean, and what each one is for.

| **No.** | **Requirement**                                                                       | **Check**   | **Basis**    |
|---------|---------------------------------------------------------------------------------------|-------------|--------------|
| **9.1** | The converter shall comply with each standard in Table 7 for the purpose shown there. | Certificate | WRM practice |

Table 7. Standards

| **Standard**                                | **Used for**                                |
|---------------------------------------------|---------------------------------------------|
| UL 1741, Third Edition, 2021                | Product safety listing and dielectric test  |
| UL 508A, Third Edition, 2018, Supplement SB | Short-circuit rating, item 3.9              |
| NEMA 250-2020                               | Enclosure Type 12, item 3.7                 |
| IEC 60529:1989+A2:2013                      | Touch protection, item 8.16                 |
| IEEE Std 519-2022                           | Harmonics at the POI                        |

… (the rest is in the original file)

## WO-2519\_Reply\_to\_C\_Drummond.docx

[Open the file](output/WO-2519_Reply_to_C_Drummond.docx) · Word document, 39 KB

**Wood River Motor & Drive, LLC**

Grand Island, Nebraska

June 19, 2026

Christopher Drummond, Asset Manager, Pumpkin Creek Wind, LLC

**Your list for the new converters (WO-2519)**

Christopher,

The project works. One new converter fits all 22 turbines and can meet Amendment 3. But the turbines stay at 1,500 kW, the cap bank stays, and the job should go out for quotes. Here is your list, in your order.

| **You asked**                | **Answer**  | **Why**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|------------------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. More power, 1,620 kW**  | **No**      | Three separate things stop it. **Gearboxes:** the turbines already run right at the torque Peggy will sign for, and 1,620 kW needs about 8 percent more. Going faster instead would take about 1,555 rpm, and her limit is 1,450. **Grid:** 22 turbines at 1,620 kW would send out about 34.8 MW. Amendment 3 caps you at 33.0, and the line for a higher cap is about 26 months. **Generators:** the 13 original ones would run over their current limit. A bigger converter changes none of this.                                                                                                  |
| **2. Take out the cap bank** | **No**      | New converters do make vars, and we need all of them for the 10.8 Mvar the District wants. But at full output your transformers and cables use up almost 6 Mvar more on the way to the substation. Amendment 3 lets capacitors cover that loss and nothing else. Your bank makes about 5.4, so it has a real job, both halves of it. Without it each turbine would have to make about 760 kvar. The most they can make is 560 to 600.                                                                                                                                                                |
| **3. Drop-in**               | **Yes**     | Same spot, same F3 switch, same cables, no main crane. The catch is the tower door, which is 25 inches wide at the sill. The new converter comes in as pieces and is put together inside. The old one goes out in pieces.                                                                                                                                                                                                                                                                                                                                                                            |
| **4. One part number**       | **Yes**     | But they are not all the same machine. Thirteen turbines have the original generator. Nine have had a Kestrel replacement since 2017, and that one asks for about 30 percent more voltage from the converter. We are specifying one converter strong enough for both, with two stored settings. You keep one set of spares.                                                                                                                                                                                                                                                                          |
| **5. Amendment 3**           | **Yes, if** | Three things have to happen: the cap bank stays, we change settings in the turbine controllers (we will do that), and the substation has a controller that steers the whole farm. See page 2.                                                                                                                                                                                                                                                                                                                                                                                                        |
| **6. Buy the DFX-650 now**   | **No**      | 650 A is the catalog number for mild air at low altitude. On a hot day at your site it is good for about 525 A, and full output with vars takes just over 600. At middling wind, where most of your power modules have failed, it is good for about 340 and needs about 440. It also has the same 1,050 V link you have now, which is too low for the nine Kestrel machines. And its tallest section is 2.0 m, while the door is 1.88. Jamal is welcome to quote on our specification. Please do not promise him anything yet. His price holds to the end of August, and the quotes are due July 17. |

**One thing for Bradley.** The gusty-day trips are not the encoders. Of 81 trips of that kind last year, 79 were on the nine turbines with Kestrel generators, because the old converter runs out of voltage there. The new one is sized for it. He can stop changing encoders.

##### What we need from you

|     | **Please**                                                                                                                                                                                                                                                                                                                                            | **By**                                      |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| 1   | **Decide: renew the cap bank switches and controls, \$212,400.** You avoid the \$31,000 to remove it. Before you sign, have that bidder confirm the controls will take orders from a farm controller (next line).                                                                                                                                     | September 30, 2026, when the quote runs out |
| 2   | **Tell us if you have a farm controller at the substation.** Amendment 3 wants voltage held from there. We see none in the papers. If there is none, it is an extra cost for the board. It is not in the converter quotes.                                                                                                                            | July 17                                     |
| 3   | **Ask Soo-ah three things.** (a) Does she agree that the turbines make the 10.8 Mvar and both halves of the bank cover the losses? (b) What counts as "a generator of the same type" for the test papers? One of your two makers has left the business. (c) May the first two new converters run at full vars for their test, before all 22 are done? | July 10, so the makers can have the answers |
| 4   | **Decide and order by the end of August.** All 22 have to be done by December 31, 2027, so summer 2027 is the one light-wind season left. The District also wants models and test papers 120 days before the first start. For a start on July 6, 2027 that is March 8.                                                                                | August 31, 2026                             |
| 5   | **Have the District take its "before" harmonic measurement** while all the old converters are still running.                                                                                                                                                                                                                                          | Before July 2027                            |
| 6   | **Ask Bradley** for a photo of the generator nameplate in the 18 turbines we have not checked, a load test of the chain hoists (last tagged 2009), a working heater in T03, and clean cooler fins at T15. In 2027 we need two turbines at a time, four working days each, from July.                                                                  | Photos by July 17; the rest by spring 2027  |

The quotes are due back July 17, in time for your board at the end of July.

Arjun Schultz

Wood River Motor & Drive, LLC

## WO-2519\_Sizing\_Workbook.xlsx

[Open the file](output/WO-2519_Sizing_Workbook.xlsx) · Excel workbook, 2.4 MB

**Sheet: Summary**

| WO-2519 Pumpkin Creek converters: where the ratings come from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Internal file. Stays with the job (WR-Q-07). Issue 0, June 19, 2026. Every number below is a live link. |   |   |   |   |   |   |
| No. | Rating or limit | Value | Unit | Spec item | Set by | Sheet |
| 1 | Rotor-side current, 11 Hz and above | 610 | A | 4.3 | NXR generator limit. Need at rated output and full Mvar is in the next row | Gen\_duty, Low\_speed |
| 2 | calculated need there | 601.732 | A |   |   | Gen\_duty D1 |
| 3 | Rotor-side current, 5 Hz | 510 | A | 4.3 | Need + 5 % | Low\_speed |
| 4 | Rotor-side current, 3 Hz | 490 | A | 4.3 | Need + 5 % | Low\_speed |
| 5 | Rotor-side current, 0 to 1 Hz | 470 | A | 4.3 | Need + 5 %. Where the old modules fail | Low\_speed |
| 6 | Rotor-side voltage | 770 | V | 4.6 | KRM generator at 1,580 rpm + 5 % | Rotor\_voltage |
| 7 | Line-side current at X1 | 320 | A | 4.7 | F3 switch, 80 % of 400 A | Gen\_duty |
| 8 | Reactive power per turbine, deliver | 510 | kvar | 5.1 | Amendment 3 and the network, N1 | Network |
| 9 | Reactive power per turbine, absorb | 520 | kvar | 5.1 | N11 | Network |
| 10 | Continuous bus voltage, low | 490 | V | 3.8 | Absorbing at 0.95 pu, light load | Network N10 |
| 11 | Continuous bus voltage, high | 640 | V | 3.8 | Delivering at 1.05 pu | Network N6 |
| 12 | High-voltage event at terminals | 1.21 | pu | 5.11 | POI at 1.20 pu. Spec uses 1.22 | Network N15 |
| 13 | Slip-ring peak voltage | 2000 | V | 6.1 | NXR winding | Fault\_and\_filter |
| 14 | Slip-ring rate of rise | 1000 | V/µs | 6.2 | NXR winding | Fault\_and\_filter |
| 15 | Short-circuit rating | 50 | kA | 3.9 | Pad transformer and generator | Fault\_and\_filter |
| 16 | Inlet air | 50 | °C | 3.2 | T07 maximum | Climate |
| 17 | Altitude | 1500 | m | 3.1 | T22 | Climate |
| 18 | Total loss | 43 | kW | 4.10 | 1,500 kW net inside the torque limit | Climate |
| 19 | Heat to tower-base air | 9 | kW | 3.12 | As today | Climate |
| 20 | Piece width / height / length | 600 / 1750 / 1500 | mm | 8.5 | Tower door | Access |
| 21 | Total mass with coolant | 2000 | kg | 8.3 | Platform | Access |
| Answers to the Owner's list |   |   |   |   |   |   |
| 1 | 1,620 kW per turbine | NO |   |   | Gearbox, grid agreement, NXR generator and controller each stop it | Uprate |
| 2 | Take out the cap bank | NO |   |   | Both stages needed at 0.95 pu | Cap\_bank |
| 3 | Drop-in, keep F3 and cables | YES |   |   | In pieces through the door | Gen\_duty, Access |
| 4 | One part number | YES |   |   | Two stored settings | Gen\_KRM, Rotor\_voltage |
| 5 | Amendment 3 | YES |   |   | With the bank, settings changed, and a facility controller | Network, Controller |
| 6 | Buy DFX-650 now | NO |   |   | Too small hot, high and slow; same DC link; does not fit the door | Brochure\_check |
| How to read this workbook |   |   |   |   |   |   |
| Blue numbers are typed in from a source document (two-digit file number in the Inputs sheet). Yellow cells are our choices; change them on Inputs and everything follows. Black is formula. Green is a result. |   |   |   |   |   |   |
| Flow: Inputs &gt; Gen\_KRM &gt; Network &gt; Gen\_duty and Rotor\_voltage &gt; Low\_speed, Climate, Fault\_and\_filter, Access &gt; this page. |   |   |   |   |   |   |
| Not covered: a time simulation of a grid fault. The specification makes the maker prove fault torque, rotor voltage and ride-through. |   |   |   |   |   |   |
| Assumptions, paper conflicts and open points are on the Assumptions sheet. |   |   |   |   |   |   |

**Sheet: Assumptions**

| For Arjun: what we assumed, what did not agree, what is still open |   |   |   |   |
|---|---|---|---|---|
| Read this sheet first. Spec item numbers refer to the purchase specification, Rev 0. |   |   |   |   |
| A. Assumptions |   |   |   |   |
| No. | Assumed | Why, and what changes if it is wrong | Spec item | Who can confirm |
| A1 | G.3(c): the turbines alone must make 10.8 Mvar at their terminals; the bank is credited only up to the reactive loss, even when both stages make more than that (above about 0.96 pu POI). | Plain reading of G.3(c). If the District wants the second stage switched off instead, turbines would need about 580 kvar at 1.00 pu and up to about 620 near 0.96 pu. Rotor current at 1.00 pu still fits; near 0.96 pu neither the 600 kvar command limit nor 610 A holds. | 5.1 | S. Choi, through C. Drummond |
| A2 | One margin of 5 % on rotor-side current below 11 Hz and on rotor voltage. None at rated output. | The NXR generator stops at 610 A. Calculated need is about 601 A, and about 608 A after correcting for the model reading 1 % under T07. There is no real spare at this corner (POI 0.95 pu, full output, full Mvar). | 4.3 | Arjun |
| A3 | Design inlet air 50 °C, from one year at one turbine (max 48.7 °C). | T07 is not proven to be the hottest base. 50 °C is also the controller trip. | 3.2 | Arjun; B. Rios |
| A4 | −30 °C inside the base. | Reported once by B. Rios (T22, January 2024), not logged. | 3.3 | B. Rios |
| A5 | Every WR-1500-6 behaves like serial K204417. | Report says all were built to one winding specification, KWS-611 rev 2. Only one was type tested. X1 = X2 split is the IEEE 112 convention. | 4.6 | Kestrel |
| A6 | Generator list: 13 NXR and 9 KRM, from the Owner's sheet. | R. Kelly photographed only T03, T07, T15 and T22. F147 counts match the list on all 22. | 7.10 | B. Rios, nameplate photos |
| A7 | Door: 600 x 1,750 mm for any piece. | Sill 640 mm and height 1,880 mm were measured, the curve of the corners was not. | 8.5 | R. Kelly, template |
| A8 | WRM takes out the old cabinets, carries in, bolts down and connects cables. Maker assembles and starts up. | Job papers do not say. Moves cost between us and the maker. | 2.5 | Natalie / Arjun |
| A9 | Coolant pump sits outside the cabinets and stays. | Manual extract is silent. If the pump was in C3 the maker must supply one. | 2.4 | R. Kelly |
| A10 | Warranty 24 months, 60 months on power modules; 20-year module life; 15 years of spares. | No figure given to us. Chosen because the old maker walked away and modules are what failed. | 12.7, 12.8 | Arjun / Natalie |
| A11 | Order by August 31, 2026; first pair energized July 6, 2027. | Puts all 22 in the 2027 light-wind months and before December 31, 2027. Test evidence due March 1, 2027 is the critical path. | 2.7 | C. Drummond |
| A12 | Model formats PSS/E and PSCAD. | The District names none. | 11.3, 11.4 | S. Choi |
| A13 | Torque step 20 ms, phase lag 15°, noise 75 dB(A), door-open touch protection, DC discharge 5 minutes, log depth, reactive accuracy, storage range. | Normal practice for this size of machine; no source in the job file. | 5.19, 8.17 | Arjun |
| A14 | Air-gap torque stands in for shaft torque in the 23 kNm limit. | Fault torque pulses near 60 Hz are far above the 1.71 Hz shaft mode, so the shaft sees less. We have not simulated a fault. | 5.17 | P. Novak |
| A15 | "Rated unit current" in G.5(b) taken as 1,591 A: 1,500 kW and 510 kvar at 575 V. Voltage drop counted from the value before the event. | Amendment does not define either. | 5.14 | S. Choi |
| A16 | Spare set means rotor-side power modules with gate drivers, three phases. Further spares are options. | 11 of 14 module failures were there, and one gate driver. | 12.1 | Natalie |
| A17 | 50 kA short-circuit rating. | 575 V level was never studied. Our figure with an infinite 34.5 kV bus is 44 kA duty. The old converter, and perhaps the main switchboard, were rated 42 kA. Worth a look at the switchboard plate. | 3.9 | R. Kelly |
| B. Papers that did not agree |   |   |   |   |
| No. | What | What we did |   |   |
| B1 | C. Drummond says the 22 turbines are the same machine. The turbine sheet shows two generator makes, 2.52 and 3.29 open-circuit ratio. | One hardware for both, two stored settings. Current set by the NXR, voltage by the KRM. |   |   |
| B2 | J. Zhou uses 610 A as the rotor limit for the farm. The KRM limit is 520 A. | Separate limits per generator set. |   |   |
| B3 | Torque limit 10.5 kNm "generator-side" against a 10.40 kNm air-gap set point. | Friction adds about 0.11 kNm, so the shaft is already at 10.5. Set point must not go up, and the converter torque error is limited to 0.10 kNm. |   |   |
| B4 | Door 710 mm wide, but 640 mm at the sill. | Used 640. |   |   |
| B5 | Coolant flow 45 l/min in the manual and at T07, 41 at T22. | Used 41. |   |   |
| B6 | Cable assumed 88 m from T07; T22 is 91 m. | Used 91. Other 18 not measured. |   |   |
| B7 | NXR turns ratio: 2.609 on the sheet, 2.52 from 1,450 / 575 V. | No conflict. 2.609 is corrected for leakage. Same convention used for the KRM (3.398). |   |   |
| B8 | B. Rios suspects encoders. F147 is on the KRM machines only (79 of 81 trips). | Rotor voltage is the cause (Rotor\_voltage). New encoders will not help. |   |   |
| B9 | Capacitor "6 % inrush reactor". | 6 % is a detuning reactor, not an inrush reactor. If it is really small, the bank resonates at the 5th and 7th harmonic (Fault\_and\_filter). Nameplate needed. |   |   |
| C. Open, with an owner |   |   |   |   |
| No. | What | Why it matters | Spec item | Who |
| C1 | Is there a facility controller at the substation? None is in the papers. | G.3(d) wants voltage droop at the POI through one. It is outside the converter order. Cap bank controls must work with it. | none | C. Drummond |
| C2 | Does "a generator of the same type" in G.8(iii) mean the same model? | Makers need a generator of each make to test with. Norrland left the business in 2016. Option O-4 (test on site) is the fall-back. | 11.6 | S. Choi |
| C3 | District's consent to run two turbines at +510 and −520 kvar for the site test. | G.9 keeps replaced units at unity until the last one is in. | 10.15 | S. Choi |
| C4 | Full F100 to F199 fault list. | We hold chapters 2, 5 and 9 only. Four codes are known from the trip data. | 7.3 | WRM, before order |
| C5 | K1 coil data for both makes. | Needed by makers before drawings. | 7.5 | R. Kelly |
| C6 | Heat exchanger curve and loop pump data. | Only one point known: 60 kW at 40 °C. | 3.11 | R. Kelly |
| C7 | Capacitor reactor ohms. | Harmonic calculation. | 5.22 | B. Rios |
| C8 | Load test of the chain hoist beam, tagged 2009. | 500 kg lifts depend on it. | 8.6 | B. Rios |
| C9 | Is Nordvik one of the three makers? | Reply to C. Drummond says they are free to bid on this specification. | none | Natalie |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = copied from a source document. Yellow = assumed or chosen by us, reason in the note. Each value has a defined name (column E) used in the formulas. |   |   |   |   |
| Item | Value | Unit | Source / reason | Name |
| Grid agreement (Amendment 3, Appendix G) |   |   |   |   |
| Maximum Facility Output at POI | 33 | MW | 02, G.2 | G\_Pmax |
| Reactive capability at POI, deliver and absorb | 10.8 | Mvar | 02, G.3(a) | G\_Q |
| POI voltage range for reactive duty, low | 0.95 | pu | 02, G.3(a) | G\_VQlo |
| POI voltage range for reactive duty, high | 1.05 | pu | 02, G.3(a) | G\_VQhi |
| Continuous operation, low / high: low | 0.9 | pu | 02, G.4 | G\_Vlo |
| Continuous operation, low / high: high | 1.1 | pu | 02, G.4 | G\_Vhi |
| Site electrical system |   |   |   |   |
| Number of turbines | 22 |   | 03 Turbines | Nwtg |
| Turbine net rating at 575 V bus | 1500 | kW | 03 One-line data, after converter losses and auxiliaries | Pnet |
| Collector system nominal voltage | 34.5 | kV | 03 One-line data | Vcol |
| Turbine bus nominal voltage | 575 | V | 03 One-line data | Vbus |
| T1 base rating | 25 | MVA | 03 One-line data | T1\_MVA |
| T1 impedance on base | 0.09 | pu | 03 One-line data | T1\_Z |
| T1 X/R | 28 |   | 03 One-line data | T1\_XR |
| T1 tap (HV volts) | 115000 | V | 03 One-line data, tap 3 of 5, not moved since 2009 | T1\_tap |
| Collector equivalent R | 0.42 | ohm | 03 One-line data, at 34.5 kV, all 22 lumped | Rc |
| Collector equivalent X | 0.58 | ohm | 03 One-line data | Xc |
| Collector charging at 34.5 kV | 1.2 | Mvar | 03 One-line data, lumped at the substation bus | Qchg |
| Pad transformer rating | 1750 | kVA | 03 One-line data | Pad\_kVA |
| Pad transformer impedance, average | 0.0575 | pu | 03 One-line data | Pad\_Z |
| Pad transformer impedance, lowest of 22 | 0.0566 | pu | 03 One-line data. Used only for highest fault level | Pad\_Zmin |
| Pad transformer X/R | 7.5 |   | 03 One-line data | Pad\_XR |
| Pad transformer HV tap | 35363 | V | 03 One-line data rev 6, tap 2 of 5. Rev 5 had this wrong | Pad\_tap |
| Cap bank stage size at 34.5 kV | 2.7 | Mvar | 03 Cap bank, two stages | Qstage |
| Cap bank series reactor | 0.06 | pu | 03 Cap bank, "6 % inrush reactor" | Cap\_XL |
| POI fault level, minimum | 640 | MVA | 01, S. Choi Apr 30; 03 Short circuit | Smin |
| POI fault level, maximum | 1180 | MVA | same | Smax |
| 575 V bus, highest measured 2025 | 605 | V | 03 One-line data | Vbus\_max |
| Limits of equipment that stays |   |   |   |   |
| F3 switch rating | 400 | A | 09 Survey | F3\_A |
| F3 continuous loading allowed | 0.8 |   | 09 Survey, tag on switch | F3\_k |
| Rotor cable ampacity as laid | 640 | A | 09 Survey, 2 x 350 kcmil, 50 °C | Cab\_A |
| Longest rotor cable | 91 | m | 09 Survey, T22 (of four measured) | Cab\_m |
| Continuous generator-side torque limit | 10.5 | kNm | 01, P. Novak May 28 | Gear\_T |
| Continuous generator speed limit | 1450 | rpm | 01, P. Novak | Gear\_n |
| Peak torque limit at grid fault | 23 | kNm | 01, P. Novak | Gear\_Tpk |
| Coolant flow, lowest measured | 41 | l/min | 09 Survey, T22 | Flow\_min |
| Coolant flow, original | 45 | l/min | 06, 2.1; also T07 measured | Flow\_nom |
| Outdoor heat exchanger at 40 °C outside | 60 | kW | 06, 2.1 | HX\_kW |
| Present converter loss, total | 43 | kW | 06, 2.1 | Loss\_old |
| Present converter loss, to liquid | 34 | kW | 06, 2.1 | LossL\_old |
| Turbine controller TCM-3 (T07 export) |   |   |   |   |
| Rated generator speed | 1440 | rpm | 08, P-102 | n\_rat |
| Software overspeed trip; torque must hold to here | 1580 | rpm | 08, P-104 | n\_trip |
| Lowest running speed | 860 | rpm | 08, P-101 | n\_min |
| Maximum torque set point today | 10.4 | kNm | 08, P-209 / P-215 | T\_rat |
| Highest torque set point the firmware accepts | 11 | kNm | 08, P-215 max | T\_fw |
| Highest reactive command the firmware accepts | 600 | kvar | 08, P-417 / P-418 max | Q\_fw |
| Synchronous speed | 1200 | rpm | 04 | n\_syn |
| NXR-560-6 generator (data sheet 8814-60-US rev D) |   |   |   |   |
| Stator resistance | 0.0016 | ohm | 04, per phase wye, 115 °C | NXR\_R1 |
| Stator leakage reactance | 0.0215 | ohm | 04 | NXR\_X1 |
| Magnetizing reactance | 0.62 | ohm | 04, saturated at 575 V | NXR\_Xm |
| Rotor resistance, referred | 0.0015 | ohm | 04 | NXR\_R2 |
| Rotor leakage reactance, referred | 0.0245 | ohm | 04 | NXR\_X2 |
| Turns ratio rotor : stator | 2.609 |   | 04. Check: 1450/575 x (1+X1/Xm) on Gen\_KRM | NXR\_N |

… (27 more rows in the original file)

**Sheet: Network**

| Network: reactive power and voltage, from the POI back to the turbine terminals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Positive-sequence, 22 turbines lumped. POI voltage and Mvar are given; five passes settle the losses. Units: kV line to line, MVA, kA x root 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Impedances, ohm at 34.5 kV |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T1 resistance | 0.1529 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T1 reactance | 4.2822 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pad transformers, 22 in parallel, R | 0.2468 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pad transformers, 22 in parallel, X | 1.8513 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Unit | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 | N10 | N11 | N12 | N13 | N14 |
| What it is |   | Deliver, rated, 2 stages | Deliver, rated, 1 stage | Deliver, rated, no bank | Deliver, rated, 2 stages | Deliver, rated, 2 stages | Deliver, rated, no bank | Deliver, 1,200 rpm, 2 stages | Deliver, 10 % output, no bank | Absorb, rated | Absorb, 10 % output | Absorb, 10 % output | Unity at POI, rated | Unity at POI, 10 % output | Unity at POI, rated |
| POI voltage | pu | 0.95 | 0.95 | 0.95 | 1 | 1.05 | 1.05 | 0.95 | 0.95 | 0.95 | 0.95 | 1.05 | 0.9 | 0.9 | 1.1 |
| Reactive power at POI | Mvar | 10.8 | 10.8 | 10.8 | 10.8 | 10.8 | 10.8 | 10.8 | 10.8 | -10.8 | -10.8 | -10.8 | 0 | 0 | 0 |
| Active power per turbine | kW | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 800 | 150 | 1500 | 150 | 150 | 1500 | 150 | 1500 |
| Cap bank stages on |   | 2 | 1 | 0 | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Results (from pass 5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reactive power needed from each turbine | kvar | 502.42 | 630.321 | 759.426 | 443.853 | 387.739 | 691.899 | 301.081 | 470.986 | -209.623 | -497.613 | -514.967 | 280.268 | -40.7132 | 154.905 |
| Voltage at 575 V bus | pu | 1.0149 | 1.0201 | 1.0254 | 1.0568 | 1.0994 | 1.111 | 0.993 | 0.9893 | 0.9057 | 0.8647 | 0.9677 | 0.921 | 0.8786 | 1.1023 |
| Voltage at 575 V bus | V | 583.561 | 586.579 | 589.592 | 607.652 | 632.159 | 638.798 | 570.953 | 568.87 | 520.79 | 497.226 | 556.429 | 529.592 | 505.18 | 633.821 |
| 34.5 kV bus voltage | pu | 1.0025 | 1.0025 | 1.0025 | 1.0493 | 1.0964 | 1.0964 | 0.9953 | 0.9914 | 0.9217 | 0.9096 | 1.0135 | 0.9137 | 0.9006 | 1.1089 |
| Active power at POI | MW | 32.2087 | 32.1794 | 32.1424 | 32.2856 | 32.3519 | 32.2943 | 17.3493 | 3.2175 | 32.1149 | 3.1887 | 3.2059 | 32.1278 | 3.2902 | 32.4055 |
| Reactive loss, turbine terminals to POI, less cable charging | Mvar | 5.6806 | 5.7806 | 5.9074 | 4.9103 | 4.2221 | 4.4218 | 1.1734 | -0.4383 | 6.1883 | -0.1475 | -0.5293 | 6.1659 | -0.8957 | 3.4079 |
| Cap bank output | Mvar | 5.4273 | 2.7136 | 0 | 5.9456 | 6.4919 | 0 | 5.3496 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bank output is inside the loss it may cover, G.3(c)? |   | OK | OK | - | over, see note | over, see note | - | over, see note | - | - | - | - | - | - | - |
| Turbines alone, if bank only covers loss (10.8 / 22) | kvar | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 | 490.909 |
| Reactive duty per turbine: the larger | kvar | 502.42 | 630.321 | 759.426 | 490.909 | 490.909 | 691.899 | 490.909 | 490.909 | 209.623 | 497.613 | 514.967 | 280.268 | 40.7132 | 154.905 |
| Inside controller limit of 600 kvar? |   | OK | NO | NO | OK | OK | NO | OK | OK | OK | OK | OK | OK | OK | OK |
| Inside Maximum Facility Output? |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Closing error, active power | MW | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Note. Above about 0.96 pu POI voltage two stages make more Mvar than the loss. The bank is then counted only up to the loss; the turbines still need 10.8 / 22 = 491 kvar each of their own. That is why the duty row takes the larger number. Spec ratings are 510 deliver and 520 absorb (Inputs). N16 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Active power at POI | MW | 33 | 33 | 33 | 33 | 33 | 33 | 17.6 | 3.3 | 33 | 3.3 | 3.3 | 33 | 3.3 | 33 |
| Real part of current |   | 1.0069 | 1.0069 | 1.0069 | 0.9565 | 0.911 | 0.911 | 0.537 | 0.1007 | 1.0069 | 0.1007 | 0.0911 | 1.0628 | 0.1063 | 0.8696 |
| Imaginary part of current |   | -0.3295 | -0.3295 | -0.3295 | -0.313 | -0.2981 | -0.2981 | -0.3295 | -0.3295 | 0.3295 | 0.3295 | 0.2981 | 0 | 0 | 0 |
| 34.5 kV bus voltage, real | kV | 34.34 | 34.34 | 34.34 | 35.9868 | 37.641 | 37.641 | 34.2682 | 34.2015 | 31.5179 | 31.3793 | 34.9623 | 31.2125 | 31.0663 | 38.083 |
| 34.5 kV bus voltage, imaginary | kV | 4.2612 | 4.2612 | 4.2612 | 4.0481 | 3.8553 | 3.8553 | 2.2491 | 0.3808 | 4.362 | 0.4816 | 0.4357 | 4.5511 | 0.4551 | 3.7236 |
| 34.5 kV bus voltage squared | kV² | 1197.4 | 1197.4 | 1197.4 | 1311.44 | 1431.71 | 1431.71 | 1179.37 | 1169.88 | 1012.41 | 984.895 | 1222.55 | 994.935 | 965.319 | 1464.18 |
| P into 34.5 kV bus | MW | 33.1716 | 33.1716 | 33.1716 | 33.1549 | 33.1405 | 33.1405 | 17.6607 | 3.3182 | 33.1716 | 3.3182 | 3.3149 | 33.1727 | 3.3017 | 33.1156 |
| Q into T1 from 34.5 kV bus | Mvar | 15.6061 | 15.6061 | 15.6061 | 15.1375 | 14.7343 | 14.7343 | 12.4998 | 11.3084 | -5.9939 | -10.2916 | -10.3838 | 4.8369 | 0.0484 | 3.2379 |
| Collector charging | Mvar | 1.2072 | 1.2072 | 1.2072 | 1.3222 | 1.4434 | 1.4434 | 1.189 | 1.1795 | 1.0207 | 0.993 | 1.2326 | 1.0031 | 0.9732 | 1.4762 |
| Cap bank output | Mvar | 5.4324 | 2.7162 | 0 | 5.9498 | 6.4955 | 0 | 5.3506 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Q from feeders | Mvar | 8.9665 | 11.6827 | 14.3989 | 7.8656 | 6.7954 | 13.2908 | 5.9601 | 10.1289 | -7.0146 | -11.2846 | -11.6164 | 3.8338 | -0.9249 | 1.7618 |
| Feeder current, real |   | 0.9832 | 0.9929 | 1.0026 | 0.9341 | 0.8896 | 0.9071 | 0.5245 | 0.1003 | 1.0025 | 0.1002 | 0.0907 | 1.0582 | 0.1058 | 0.8658 |
| Feeder current, imaginary |   | -0.1391 | -0.217 | -0.2949 | -0.1135 | -0.0894 | -0.2602 | -0.1395 | -0.295 | 0.3613 | 0.3612 | 0.3334 | 0.0315 | 0.0313 | 0.0384 |
| Pad terminal voltage (34.5 kV side), real | kV | 35.3339 | 35.5297 | 35.7256 | 36.8856 | 38.4516 | 38.8785 | 34.9571 | 34.9857 | 31.308 | 30.5681 | 34.2122 | 31.8417 | 31.0607 | 38.567 |
| same, imaginary | kV | 6.559 | 6.5305 | 6.5021 | 6.2435 | 5.9586 | 5.8872 | 3.4314 | 0.4279 | 7.0402 | 0.966 | 0.8784 | 7.1449 | 0.7333 | 5.8543 |
| P at turbines | MW | 33.8292 | 33.8605 | 33.8999 | 33.7453 | 33.6736 | 33.7343 | 17.8571 | 3.3829 | 33.9288 | 3.4118 | 3.3945 | 33.9201 | 3.3098 | 33.6165 |
| Q at turbines | Mvar | 11.364 | 14.1941 | 17.0542 | 10.0182 | 8.7389 | 15.4559 | 6.6764 | 10.365 | -4.2539 | -10.943 | -11.3262 | 6.5589 | -0.8952 | 3.5879 |
| Pass 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Active power at POI | MW | 32.1708 | 32.1395 | 32.1001 | 32.2547 | 32.3264 | 32.2657 | 17.3429 | 3.2171 | 32.0712 | 3.1882 | 3.2055 | 32.0799 | 3.2902 | 32.3835 |
| Real part of current |   | 0.9816 | 0.9806 | 0.9794 | 0.9349 | 0.8924 | 0.8907 | 0.5291 | 0.0982 | 0.9785 | 0.0973 | 0.0885 | 1.0332 | 0.106 | 0.8533 |
| Imaginary part of current |   | -0.3295 | -0.3295 | -0.3295 | -0.313 | -0.2981 | -0.2981 | -0.3295 | -0.3295 | 0.3295 | 0.3295 | 0.2981 | 0 | 0 | 0 |
| 34.5 kV bus voltage, real | kV | 34.3362 | 34.336 | 34.3358 | 35.9835 | 37.6381 | 37.6379 | 34.267 | 34.2011 | 31.5136 | 31.3788 | 34.9619 | 31.208 | 31.0662 | 38.0805 |
| 34.5 kV bus voltage, imaginary | kV | 4.1528 | 4.1488 | 4.1436 | 3.9556 | 3.7757 | 3.7685 | 2.2155 | 0.3699 | 4.2406 | 0.4669 | 0.4245 | 4.4242 | 0.4538 | 3.6541 |
| 34.5 kV bus voltage squared | kV² | 1196.22 | 1196.17 | 1196.12 | 1310.46 | 1430.89 | 1430.81 | 1179.13 | 1169.85 | 1011.09 | 984.848 | 1222.51 | 993.513 | 965.315 | 1463.48 |
| P into 34.5 kV bus | MW | 32.3347 | 32.3032 | 32.2634 | 32.4033 | 32.4618 | 32.4006 | 17.4023 | 3.2352 | 32.2342 | 3.2062 | 3.2203 | 32.2431 | 3.2919 | 32.4949 |
| Q into T1 from 34.5 kV bus | Mvar | 15.3907 | 15.3827 | 15.3726 | 14.9626 | 14.5907 | 14.5779 | 12.464 | 11.3062 | -6.2348 | -10.2945 | -10.3858 | 4.5709 | 0.0481 | 3.1181 |
| Collector charging | Mvar | 1.206 | 1.206 | 1.2059 | 1.3212 | 1.4426 | 1.4425 | 1.1888 | 1.1794 | 1.0194 | 0.9929 | 1.2325 | 1.0017 | 0.9732 | 1.4755 |
| Cap bank output | Mvar | 5.4271 | 2.7134 | 0 | 5.9454 | 6.4917 | 0 | 5.3496 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Q from feeders | Mvar | 8.7576 | 11.4633 | 14.1667 | 7.696 | 6.6563 | 13.1353 | 5.9256 | 10.1268 | -7.2542 | -11.2874 | -11.6184 | 3.5693 | -0.9251 | 1.6426 |
| Feeder current, real |   | 0.9585 | 0.967 | 0.9752 | 0.913 | 0.8714 | 0.8869 | 0.5169 | 0.0978 | 0.9743 | 0.0968 | 0.0881 | 1.0287 | 0.1055 | 0.8496 |
| Feeder current, imaginary |   | -0.1391 | -0.217 | -0.2949 | -0.1135 | -0.0894 | -0.2602 | -0.1395 | -0.295 | 0.3613 | 0.3612 | 0.3334 | 0.0315 | 0.0313 | 0.0384 |

… (58 more rows and more columns in the original file)

**Sheet: Gen\_KRM**

| KRM WR-1500-6: equivalent circuit worked out from the test report |   |   |   |   |
|---|---|---|---|---|
| IEEE Std 112 method for a wound-rotor machine. Report gives test data only (section 6). Values are per phase, wye equivalent, referred to stator, 115 °C. |   |   |   |   |
| Test data (05, sections 2 to 5) |   |   |   |   |
| Item | U-V | V-W | W-U | Note |
| Stator resistance, line to line, 25 °C, ohm | 0.0022 | 0.0022 | 0.0022 |   |
| Rotor resistance, line to line, 25 °C, ohm | 0.0257 | 0.0258 | 0.0258 |   |
| Copper factor 25 to 115 °C | 1.3468 |   |   | Copper, 234.5 constant |
| Locked rotor | 49.0 V | 73.3 V | 97.5 V | Note |
| Volts | 49 | 73.3 | 97.5 |   |
| Amps | 653 | 977 | 1300 |   |
| Input, kW | 2.8 | 6.2 | 11 |   |
| Z per phase, ohm | 0.0433 | 0.0433 | 0.0433 |   |
| R per phase, ohm | 0.0022 | 0.0022 | 0.0022 |   |
| X1 + X2 per phase, ohm | 0.0433 | 0.0433 | 0.0432 |   |
| No-load at 1,200 rpm, rotor shorted | Value |   |   | Note |
| Volts | 575 |   |   |   |
| Amps | 487 |   |   |   |
| Input, kW | 11.2 |   |   |   |
| Friction and windage, kW | 9.4 |   |   |   |
| Open-circuit rotor volts at 575 V stator | 1892 |   |   | Report section 3 |
| Z0, ohm | 0.6817 |   |   |   |
| X0 = X1 + Xm, ohm | 0.6817 |   |   |   |
| Result | KRM | NXR | KRM / NXR | Note |
| Stator resistance R1, ohm | 0.0015 | 0.0016 | 0.9377 |   |
| Stator leakage X1, ohm | 0.0216 | 0.0215 | 1.006 | Split X1 = X2, IEEE 112 for wound rotor |
| Magnetizing Xm, ohm | 0.66 | 0.62 | 1.0646 | At 575 V |
| Turns ratio rotor : stator | 3.3983 | 2.609 | 1.3025 | Open-circuit ratio corrected for drop in X1 |
| Rotor resistance R2, referred, ohm | 0.0015 | 0.0015 | 1.001 |   |
| Rotor leakage X2, referred, ohm | 0.0216 | 0.0245 | 0.8828 |   |
| Open-circuit rotor volts at standstill, 575 V | 1892 | 1450 | 1.3048 | The difference that matters: about 30 % more rotor voltage, 23 % less rotor current |
| Check: NXR turns ratio from its 1,450 V | 2.6092 | 2.609 | 1.0001 | Same convention on both machines |
| Torque table check: KRM and NXR count on site | 9 | 13 |   | KRM, NXR |

**Sheet: Gen\_duty**

| Generator and converter duty at each operating point |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Steady-state doubly fed circuit. Three passes settle copper loss and line-side share. Line-side converter takes reactive power first, up to the F3 limit; the stator carries the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque table from TCM-3, P-201 to P-209 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Generator speed, rpm |   | 860 | 950 | 1050 | 1150 | 1200 | 1250 | 1350 | 1420 | 1440 |   |   |   |   |   |
| Air-gap torque, kNm |   | 3.39 | 4.14 | 5.05 | 6.06 | 6.6 | 7.16 | 8.35 | 9.24 | 10.4 |   |   |   |   |   |
| F3 continuous current limit at X1, A |   | 320 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Unit | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 | D13 | D14 |
| What it is |   | Deliver, 2 stages, NXR | Deliver, 2 stages, KRM | As D1, line side at unity (as today) | Deliver, 1 stage, NXR | Deliver, no bank, NXR | 0 Hz, NXR | 1 Hz, NXR | 3 Hz, NXR | 5 Hz, NXR | 11 Hz, NXR | 0 Hz, line side at unity | 3 Hz, KRM | Cut-in speed, NXR | POI 0.90, unity, rated |
| Generator |   | NXR | KRM | NXR | NXR | NXR | NXR | NXR | NXR | NXR | NXR | NXR | KRM | NXR | NXR |
| Speed | rpm | 1440 | 1440 | 1440 | 1440 | 1440 | 1200 | 1220 | 1260 | 1300 | 1420 | 1200 | 1260 | 860 | 1440 |
| Air-gap torque | kNm | 10.4 | 10.4 | 10.4 | 10.4 | 10.4 | 6.6 | 6.824 | 7.279 | 7.755 | 9.24 | 6.6 | 7.279 | 3.39 | 10.4 |
| Voltage at 575 V bus | V | 583.561 | 583.561 | 583.561 | 586.579 | 589.592 | 570.953 | 570.953 | 570.953 | 570.953 | 570.953 | 570.953 | 570.953 | 570.953 | 529.592 |
| Reactive power, total at 575 V bus, + deliver | kvar | 510 | 510 | 510 | 630.321 | 759.426 | 510 | 510 | 510 | 510 | 510 | 510 | 510 | 510 | 280.268 |
| Line-side converter shares reactive power? 1 = yes |   | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Results (from pass 3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rotor-side converter current | A | 601.732 | 456.318 | 653.138 | 625.252 | 653.024 | 435.254 | 443.633 | 461.518 | 481.524 | 554.715 | 525.784 | 348.149 | 341.23 | 607.155 |
| Rotor frequency | Hz | 12 | 12 | 12 | 12 | 12 | 0 | 1 | 3 | 5 | 11 | 0 | 3 | 17 | 12 |
| Generator continuous rotor limit | A | 610 | 520 | 610 | 610 | 610 | 610 | 610 | 610 | 610 | 610 | 610 | 520 | 610 | 610 |
| Inside generator limit? |   | OK | OK | NO | NO | NO | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Room left to generator limit |   | 0.0136 | 0.1225 | -0.0707 | -0.025 | -0.0705 | 0.2865 | 0.2727 | 0.2434 | 0.2106 | 0.0906 | 0.1381 | 0.3305 | 0.4406 | 0.0047 |
| Line-side current at X1 | A | 320 | 320 | 225.885 | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 28.7866 | 320 | 320 | 320 |
| Inside F3 limit? |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Active power at X1, + to grid | kW | 230.293 | 230.551 | 228.315 | 229.409 | 228.323 | -25.8027 | -11.7361 | 19.2113 | 54.1084 | 183.451 | -28.4676 | 19.4303 | -144.267 | 230.093 |
| Reactive power from line side | kvar | 227.112 | 226.85 | 0 | 230.372 | 233.789 | 315.4 | 316.236 | 315.87 | 311.794 | 257.855 | 0 | 315.857 | 281.656 | 182.255 |
| Reactive power from stator | kvar | 282.888 | 283.15 | 510 | 399.949 | 525.637 | 194.6 | 193.764 | 194.13 | 198.206 | 252.145 | 510 | 194.143 | 228.344 | 98.0137 |
| Stator current | A | 1314.92 | 1315.46 | 1379.54 | 1337.15 | 1371.21 | 857.972 | 885.289 | 941.35 | 1000.85 | 1194.74 | 980.576 | 941.613 | 487.738 | 1418.27 |
| Stator inside 1,600 A? |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Rotor voltage at slip rings, line to line | V | 326.8 | 421.127 | 336.383 | 333.252 | 340.013 | 7.6974 | 22.0633 | 74.8459 | 128.253 | 291.593 | 9.2984 | 96.4539 | 456.95 | 291.081 |
| Rotor cable inside 640 A? |   | OK | OK | NO | OK | NO | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| Net power at 575 V bus, after auxiliaries (20 kW loss) | kW | 1522.9 | 1523.67 | 1520.08 | 1521.73 | 1520.2 | 794.045 | 836.031 | 923.664 | 1017.82 | 1331.73 | 790.298 | 924.146 | 274.592 | 1521.34 |
| Model check against T07 (points D19, D20) | A | Model | Measured | Ratio |   | The model reads about 1 % under T07 at rated output. Put that 1 % on D1 and the NXR rotor runs at about 608 of its 610 A. It fits, with nothing to spare. D17 is a trial value set by hand so that the rotor sits just under 610 A. |   |   |   |   |   |   |   |   |   |
| Rated, unity power factor |   | 551.066 | 556.961 | 0.9894 |   |   |   |   |   |   |   |   |   |   |   |
| 0 Hz, unity power factor |   | 386.436 | 396.217 | 0.9753 |   |   |   |   |   |   |   |   |   |   |   |
| D1 raised by the rated-output ratio |   | 608.168 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit values picked by generator, and slip |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit value R1 | ohm | 0.0016 | 0.0015 | 0.0016 | 0.0016 | 0.0016 | 0.0016 | 0.0016 | 0.0016 | 0.0016 | 0.0016 | 0.0016 | 0.0015 | 0.0016 | 0.0016 |
| Circuit value X1 | ohm | 0.0215 | 0.0216 | 0.0215 | 0.0215 | 0.0215 | 0.0215 | 0.0215 | 0.0215 | 0.0215 | 0.0215 | 0.0215 | 0.0216 | 0.0215 | 0.0215 |
| Circuit value Xm | ohm | 0.62 | 0.66 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.66 | 0.62 | 0.62 |
| Circuit value R2 | ohm | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 | 0.0015 |
| Circuit value X2 | ohm | 0.0245 | 0.0216 | 0.0245 | 0.0245 | 0.0245 | 0.0245 | 0.0245 | 0.0245 | 0.0245 | 0.0245 | 0.0245 | 0.0216 | 0.0245 | 0.0245 |
| Circuit value N |   | 2.609 | 3.3983 | 2.609 | 2.609 | 2.609 | 2.609 | 2.609 | 2.609 | 2.609 | 2.609 | 2.609 | 3.3983 | 2.609 | 2.609 |
| Slip |   | -0.2 | -0.2 | -0.2 | -0.2 | -0.2 | 0 | -0.0167 | -0.05 | -0.0833 | -0.1833 | 0 | -0.05 | 0.2833 | -0.2 |
| Air-gap power (torque x synchronous speed) | kW | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 829.38 | 857.529 | 914.706 | 974.522 | 1161.13 | 829.38 | 914.706 | 426 | 1306.9 |
| Pass 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stator copper loss, from last pass | kW | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Rotor copper loss, from last pass | kW | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Stator active power | kW | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 829.38 | 857.529 | 914.706 | 974.522 | 1161.13 | 829.38 | 914.706 | 426 | 1306.9 |
| Active power at X1 (line side), + to grid | kW | 241.381 | 241.381 | 241.381 | 241.381 | 241.381 | -20 | -5.7078 | 25.7353 | 61.2102 | 192.874 | -20 | 25.7353 | -140.7 | 241.381 |
| Reactive power taken by line side | kvar | 215.291 | 215.291 | 0 | 217.797 | 220.281 | 315.822 | 316.403 | 315.406 | 310.478 | 250.884 | 0 | 315.406 | 283.455 | 167.018 |
| Reactive power left for stator | kvar | 294.709 | 294.709 | 510 | 412.524 | 539.144 | 194.179 | 193.597 | 194.594 | 199.522 | 259.116 | 510 | 194.594 | 226.545 | 113.25 |
| Stator current, real | A | 1292.99 | 1292.99 | 1292.99 | 1286.34 | 1279.77 | 838.674 | 867.138 | 924.955 | 985.442 | 1174.14 | 838.674 | 924.955 | 430.773 | 1424.76 |
| Stator current, imaginary | A | -291.573 | -291.573 | -504.573 | -406.034 | -527.95 | -196.354 | -195.767 | -196.774 | -201.758 | -262.02 | -515.715 | -196.774 | -229.083 | -123.463 |
| Air-gap voltage, real | V | 345.256 | 345.165 | 349.836 | 349.45 | 353.8 | 335.203 | 335.236 | 335.35 | 335.554 | 337.152 | 342.069 | 335.284 | 335.254 | 310.694 |
| Air-gap voltage, imaginary | V | 27.3329 | 27.5293 | 26.9921 | 27.0067 | 26.6703 | 17.7173 | 18.3302 | 19.5717 | 20.8642 | 24.8248 | 17.2063 | 19.7111 | 8.8951 | 30.4348 |
| Rotor current referred, real | A | 1337.08 | 1334.7 | 1336.53 | 1329.9 | 1322.78 | 867.25 | 896.703 | 956.523 | 1019.09 | 1214.18 | 866.426 | 954.819 | 445.12 | 1473.85 |
| Rotor current referred, imaginary | A | -848.438 | -814.517 | -1068.82 | -969.662 | -1098.59 | -737.005 | -736.47 | -737.662 | -742.974 | -805.813 | -1067.44 | -704.747 | -769.816 | -624.583 |
| Rotor current referred, size | A | 1583.55 | 1563.61 | 1711.34 | 1645.87 | 1719.5 | 1138.11 | 1160.37 | 1207.92 | 1261.17 | 1457.25 | 1374.82 | 1186.74 | 889.241 | 1600.73 |
| Pass 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stator copper loss, from last pass | kW | 8.4329 | 7.9077 | 9.2469 | 8.7338 | 9.1994 | 3.5613 | 3.7932 | 4.2925 | 4.8566 | 6.9469 | 4.6528 | 4.0251 | 1.1426 | 9.8169 |
| Rotor copper loss, from last pass | kW | 11.2843 | 11.0134 | 13.1791 | 12.1899 | 13.305 | 5.8288 | 6.0591 | 6.5659 | 7.1575 | 9.5561 | 8.5055 | 6.3442 | 3.5584 | 11.5305 |

… (25 more rows and more columns in the original file)

**Sheet: Rotor\_voltage**

| Rotor voltage, DC link and the F147 trips |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Torque held at 10.40 kNm to the 1,580 rpm trip (P-104). Same circuit as Gen\_duty, stator reactive power given directly. |   |   |   |   |   |   |   |   |   |
| Point | Unit | V1 | V2 | V3 | V4 | V5 | V6 | V7 | V8 |
| What it is |   | KRM, gust to 1,580 rpm, highest continuous voltage, deliver | NXR, same | KRM, today, 1,580 rpm, 605 V, unity | NXR, today, same | KRM, today, rated speed, 580 V | KRM, high-voltage event at 1,530 rpm (P-103) | KRM, high-voltage event at 1,580 rpm | KRM, cut-in speed, highest voltage, deliver |
| Generator |   | KRM | NXR | KRM | NXR | KRM | KRM | KRM | KRM |
| Speed | rpm | 1580 | 1580 | 1580 | 1580 | 1440 | 1530 | 1580 | 860 |
| Voltage at 575 V bus | V | 638.798 | 638.798 | 605 | 605 | 580 | 693.761 | 693.761 | 638.798 |
| Stator reactive power | kvar | 300 | 300 | 0 | 0 | 0 | 0 | 0 | 300 |
| Torque | kNm | 10.4 | 10.4 | 10.4 | 10.4 | 10.4 | 10.4 | 10.4 | 3.39 |
| Slip |   | -0.3167 | -0.3167 | -0.3167 | -0.3167 | -0.2 | -0.275 | -0.3167 | 0.2833 |
| Air-gap power | kW | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 1306.9 | 426 |
| Stator active power (copper loss at first-pass current) | kW | 1300.29 | 1299.85 | 1299.9 | 1299.44 | 1299.28 | 1301.58 | 1301.58 | 425.002 |
| Stator current, real | A | 1175.21 | 1174.82 | 1240.49 | 1240.05 | 1293.35 | 1083.18 | 1083.18 | 384.12 |
| Stator current, imaginary | A | -271.142 | -271.142 | 0 | 0 | 0 | 0 | 0 | -271.142 |
| Air-gap voltage, real | V | 376.438 | 376.519 | 351.158 | 351.281 | 336.804 | 402.168 | 402.168 | 375.251 |
| Air-gap voltage, imaginary | V | 25.0124 | 24.8247 | 26.8312 | 26.6611 | 27.9745 | 23.4286 | 23.4286 | 7.9015 |
| Rotor current referred, real | A | 1213.11 | 1214.86 | 1281.14 | 1283.05 | 1335.73 | 1118.67 | 1118.67 | 396.091 |
| Rotor current referred, imaginary | A | -841.466 | -878.432 | -532.024 | -566.582 | -510.276 | -609.307 | -609.307 | -839.668 |
| Rotor voltage needed, line to line | V | 732.117 | 567.619 | 673.101 | 521.156 | 404.038 | 667.525 | 770.052 | 659.895 |
| Rotor frequency | Hz | 19 | 19 | 19 | 19 | 12 | 16.5 | 19 | 17 |
| Rotor current | A | 434.452 | 574.616 | 408.215 | 537.594 | 420.769 | 374.852 | 374.852 | 273.199 |
| Power through line side (20 kW loss) | kW | 384.034 | 383.739 | 385.184 | 385 | 232.17 | 332.089 | 386.543 | -144.583 |
| Line-side current if all goes to grid, no reactive | A | 347.093 | 346.826 | 367.58 | 367.405 | 231.11 | 276.365 | 321.682 | 130.675 |
| Present converter, theoretical ceiling (DC link / root 2) | V | 742.462 | 742.462 | 742.462 | 742.462 | 742.462 | 742.462 | 742.462 | 742.462 |
| Share of present ceiling used |   | 0.9861 | 0.7645 | 0.9066 | 0.7019 | 0.5442 | 0.8991 | 1.0372 | 0.8888 |
| Ratings |   |   |   |   |   |   |   |   |   |
| Rotor voltage needed in service (V1) | 732.117 | V |   |   |   |   |   |   |   |
| with the one margin | 768.722 | V |   |   |   |   |   |   |   |
| Required rotor-side output voltage, rounded up to 10 V | 770 | V |   |   |   |   |   |   |   |
| Covers the high-voltage event at 1,530 rpm (V6)? | OK |   |   |   |   |   |   |   |   |
| and at 1,580 rpm (V7)? | OK |   |   |   |   |   |   |   |   |
| DC link a maker would need for this (guide only, not in spec) | 1146.26 | V |   |   |   |   |   |   |   |
| Present 1,050 V link gives, usable | 705.339 | V |   |   |   |   |   |   |   |
| Enough for the KRM machines? | NO |   |   |   |   |   |   |   |   |
| What it explains. F147 (rotor-side modulation limit) tripped 79 times on the nine KRM turbines and twice on the thirteen NXR turbines in a year (Failures). In a gust the KRM machines use about 90 % of the theoretical ceiling before filter drop, dead time, damper torque and control reserve; the NXR … |   |   |   |   |   |   |   |   |   |

**Sheet: Low\_speed**

| Time near synchronous speed, and the rotor-side rating curve |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Live count of T07 ten-minute records, State = RUN, June 1, 2025 to May 31, 2026. T07 has an NXR generator. |   |   |   |   |   |   |   |
| Generator speed, rpm | From | To | Hours per year | Rotor current, mean A | Bus voltage, mean V | Power, mean kW | Rotor frequency, Hz |
| 800 to 900 | 800 | 900 | 2421.33 | 236.412 | 578.376 | 131.918 | 15 to 20 |
| 900 to 1,000 | 900 | 1000 | 620.667 | 303.532 | 579.337 | 383.51 | 10 to 15 |
| 1,000 to 1,100 | 1000 | 1100 | 613.333 | 336.24 | 579.65 | 524.315 | 5 to 10 |
| 1,100 to 1,140 | 1100 | 1140 | 232.333 | 362.403 | 580.316 | 638.237 | 3 to 5 |
| 1,140 to 1,180 | 1140 | 1180 | 223.167 | 378.95 | 580.65 | 711.18 | 1 to 3 |
| 1,180 to 1,220 | 1180 | 1220 | 215.5 | 395.998 | 580.769 | 789.212 | 0 to 1 |
| 1,220 to 1,260 | 1220 | 1260 | 212.167 | 414.317 | 581.002 | 872.223 | 1 to 3 |
| 1,260 to 1,300 | 1260 | 1300 | 213.833 | 433.896 | 581.668 | 963.133 | 3 to 5 |
| 1,300 to 1,400 | 1300 | 1400 | 467.5 | 485.783 | 582.261 | 1182.42 | 5 to 10 |
| 1,400 to 1,500 | 1400 | 1500 | 2275.5 | 554.482 | 583.494 | 1494.36 | 10 to 15 |
| All running hours |   |   | 7495.33 |   |   |   |   |
| Lines used to check the generator model (Gen\_duty D19, D20) |   |   |   |   |   |   |   |
| 0 Hz, 1,195 to 1,205 rpm | 1195 | 1206 | 59.1667 | 396.217 | 581.031 | 789.713 |   |
| Rated, 1,430 to 1,450 rpm, over 1,490 kW | 1430 | 1451 | 1921.67 | 556.961 | 583.559 | 1504.21 |   |
| What the present converter sees near synchronous speed |   |   |   |   |   |   |   |
| Hours per year within 3 Hz (1,140 to 1,260 rpm) |   |   | 650.833 | h |   |   |   |
| Share of running hours |   |   | 0.0868 |   |   |   |   |
| Mean rotor current at 1,180 to 1,220 rpm, unity power factor |   |   | 395.998 | A |   |   |   |
| Present converter rating at 0 to 3 Hz |   |   | 380 | A |   |   |   |
| Loading on that rating today |   |   | 1.0421 |   |   |   |   |
| Loading if the new duty were put on the old design (D7) |   |   | 1.1675 |   |   |   |   |
| Highest ten-minute peak speed recorded |   |   | 1586 | rpm |   |   |   |
| Records with peak speed over 1,530 rpm (P-103) |   |   | 125 |   |   |   |   |
| Rotor-side continuous rating curve for the specification |   |   |   |   |   |   |   |
| Rotor frequency | Worst point (Gen\_duty) | Needed, A | With margin, A | Rating, A | Present converter, A |   |   |
| 0 to 1 Hz | D6, D7 | 443.633 | 465.814 | 470 | 380 |   |   |
| 3 Hz | D8 | 461.518 | 484.594 | 490 | 380 |   |   |
| 5 Hz | D9 | 481.524 | 505.6 | 510 | 560 |   |   |
| 11 Hz and above | D1, D10, D14 | 607.155 | 637.513 | 610 | 560 |   |   |
| Straight line between the points. At 11 Hz and above the rating stops at 610 A: with 5 % margin it would be more, but the NXR generator may not carry more, so a larger converter there buys nothing. Remaining room is shown on Gen\_duty D1. |   |   |   |   |   |   |   |
| Duty profile for the power-cycling life calculation (Appendix E of the specification) |   |   |   |   |   |   |   |
| Rotor frequency, Hz | Speed, rpm | Hours per year | Measured current, A | Current for life calc, A |   |   |   |
| 15 to 20 | 800 to 900 | 2421.33 | 236.412 | 260.053 | Allowance for reactive duty: | 0.1 | Our choice. The line side takes the first 300 kvar or so near synchronous speed, so the mean rises little. |
| 10 to 15 | 900 to 1,000 | 620.667 | 303.532 | 333.885 |   |   |   |
| 5 to 10 | 1,000 to 1,100 | 613.333 | 336.24 | 369.864 |   |   |   |
| 3 to 5 | 1,100 to 1,140 | 232.333 | 362.403 | 398.644 |   |   |   |
| 1 to 3 | 1,140 to 1,180 | 223.167 | 378.95 | 416.845 |   |   |   |
| 0 to 1 | 1,180 to 1,220 | 215.5 | 395.998 | 435.598 |   |   |   |
| 1 to 3 | 1,220 to 1,260 | 212.167 | 414.317 | 455.749 |   |   |   |
| 3 to 5 | 1,260 to 1,300 | 213.833 | 433.896 | 477.285 |   |   |   |
| 5 to 10 | 1,300 to 1,400 | 467.5 | 485.783 | 534.362 |   |   |   |
| 10 to 15 | 1,400 to 1,500 | 2275.5 | 554.482 | 609.931 |   |   |   |

**Sheet: Climate**

| Air temperature at the cabinet inlet, cold start, altitude and cooling |   |   |   |
|---|---|---|---|
| T07 SCADA. Tower-base sensor sits next to the C1 air inlet and read within 0.4 °C of a thermometer (09). |   |   |   |
| Item | Value | Unit | Note |
| Highest tower-base air, State = RUN | 48.7 | °C | July 13, 2025 |
| Sensor error | 0.4 | °C | 09 Survey |
| Sum | 49.1 | °C |   |
| Design inlet air | 50 | °C | Equal to controller trip P-607. Old converter was rated 40 °C |
| Design covers the sum? | OK |   |   |
| Hours per year above 40 °C, running | 158.667 | h | Outside the old converter's rating |
| Hours per year above 45 °C, running | 21.8333 | h |   |
| Highest outside air | 40.3 | °C |   |
| Lowest outside air | -25.8 | °C |   |
| Lowest tower-base air at T07 | -15 | °C |   |
| Lowest reported inside a tower base | -30 | °C | 09 Survey, T22, heater off, January 2024. Reported by B. Rios, not logged |
| Cold-soak temperature for specification | -30 | °C |   |
| Highest pad elevation, T22 | 4889 | ft | 03 Turbines |
| Same | 1490.17 | m |   |
| Design altitude | 1500 | m | Old converter 1,500 m; NXR generator 1,500 m |
| Covers T22? | OK |   |   |
| Cooling |   |   |   |
| Outdoor heat exchanger capacity at 40 °C | 60 | kW | 06 |
| Scaled to the lowest measured flow | 54.6667 | kW | Straight-line allowance, 41 of 45 l/min |
| Highest total loss that still gives 1,500 kW net at 10.40 kNm | 42.8983 | kW | Gearbox caps the torque, so a lossier converter would cost output |
| Limit for total loss in the specification | 43 | kW | Not worse than today |
| Limit for heat to tower-base air | 9 | kW | Today's figure, held so the base gets no hotter than measured |
| Heat to liquid at that limit | 34 | kW | Well inside the heat exchanger |
| Coolant temperature rise, 41 l/min | 14.0158 | K | 50/50 water-glycol, about 3.55 kJ per liter and K |

**Sheet: Fault\_and\_filter**

| Fault level at X1, rotor voltage peaks and crowbar limit |   |   |   |
|---|---|---|---|
| Fault level at 575 V was not in the 2019 study. |   |   |   |
| Item | Value | Unit | Note |
| Pad transformer impedance at 575 V (lowest of 22) | 0.0107 | ohm | Infinite 34.5 kV bus, safe side |
| Grid share, symmetrical | 31.0451 | kA |   |
| Own generator share, NXR | 7.2169 | kA | First cycle, locked-rotor reactance |
| Own generator share, KRM | 7.6742 | kA |   |
| Total at 605 V | 40.6552 | kA |   |
| Factor for X/R 7.5 against test X/R 4.9 | 1.0859 |   | Fused low-voltage equipment over 20 kA is tested at X/R 4.9 |
| Duty | 44.1462 | kA |   |
| Required short-circuit rating at 600 V | 50 | kA | Next standard value. Old converter was 42 kA, a little short |
| Voltage peaks at the slip rings without a filter |   |   |   |
| DC link, present | 1050 | V |   |
| Full reflection at open cable end | 2100 | V |   |
| NXR limit | 2000 | V | 04 |
| Inside limit with no filter, present DC link? | NO |   | Even 1,050 V doubles past the NXR limit |
| DC link, likely new | 1150 | V |   |
| Full reflection | 2300 | V | KRM limit is 2,800 V, NXR 2,000 V |
| Inside NXR limit with no filter? | NO |   | So a rotor filter is a must. NXR limits rule for the one part number |
| Cable length at which full reflection starts, 0.1 µs rise | 7.5 | m | 150 m/µs in cable. Cables are 86 to 91 m |
| Torque at a grid fault |   |   |   |
| Peak limit / rated torque | 2.2115 |   | The maker proves the 23 kNm by simulation and test (spec). We have not simulated it. Air-gap torque is used as a stand-in for shaft torque: the fault pulses are near 60 Hz, far above the 1.71 Hz shaft mode. |
| Harmonics at the POI, IEEE Std 519-2022, over 69 kV to 161 kV |   |   |   |
| Short-circuit ratio, minimum grid | 18.4319 |   | Under 20; and generation always uses the strictest row |
| Total demand distortion limit | 2.5 | % | h under 11: 2.0; 11 to 16: 1.0; 17 to 22: 0.75; 23 to 34: 0.3; 35 to 50: 0.15 |
| 34.5 kV fault level, minimum grid | 193.705 | MVA | Grid only |
| Bank resonance if the 6 % reactor is real, 2 stages | 3.3733 | x 60 Hz | Below the 5th: acceptable |
| Same, 1 stage | 3.6776 | x 60 Hz |   |
| Bank resonance if it is only a small inrush reactor, 2 stages | 5.4175 | x 60 Hz | Lands next to the 5th. Nameplate ohms needed |
| Same, 1 stage | 7.0475 | x 60 Hz | Lands on the 7th |

**Sheet: Access**

| Getting it in, and where it stands |   |   |   |
|---|---|---|---|
| Sources: 09 Survey, 10 drawing HW-GA-77-2204 rev C. |   |   |   |
| Item | Value | Unit | Note |
| Door, clear width at waist height | 710 | mm | 09 |
| Door, clear width at sill | 640 | mm | 09. This is the one that counts |
| Door, clear height | 1880 | mm | 09 |
| Longest item that makes the turn | 1500 | mm | 09 |
| Side clearance kept, each side | 20 | mm | Our choice |
| Limit: width of any piece | 600 | mm |   |
| Skate and tilt allowance | 130 | mm | Our choice. Door corners are rounded and were not measured |
| Limit: height of any piece as carried in | 1750 | mm |   |
| Limit: length of any piece | 1500 | mm |   |
| Limit: mass of any piece with its lifting gear | 500 | kg | 09, chain hoist beam. Tagged 2009, load test due |
| Present cabinet, depth and width | 800 | mm | 10. Wider than the door: old cabinets come out in pieces |
| Clear height, platform to flange platform | 2450 | mm | 10, note 6 |
| Air gap above cabinets | 150 | mm | 10, note 6 |
| Plinth, kept | 100 | mm | 10 |
| Limit: cabinet height on plinth | 2200 | mm |   |
| Limit: footprint width | 2400 | mm | 10, plinth |
| Limit: footprint depth | 800 | mm | 10; keeps 1,050 clear in front |
| Limit: total mass with coolant | 2000 | kg | 10, note 3. Today 1,650 kg |

**Sheet: Uprate**

| Request 1: 1,620 kW per turbine |   |   |   |   |
|---|---|---|---|---|
| Four separate limits. Any one of them stops it. |   |   |   |   |
| Item | 1,500 kW | 1,620 kW | Unit | Note |
| Net power per turbine | 1500 | 1620 | kW | 01, request 1 |
| Air-gap torque at 1,440 rpm (scaled from T07 set point) | 10.4 | 11.232 | kNm | Losses taken in proportion |
| Friction and windage torque | 0.1127 | 0.1127 | kNm | 04; includes a little core loss |
| Generator-side shaft torque | 10.5127 | 11.3447 | kNm |   |
| (Used by Gen\_duty D16) air-gap torque at 1,620 kW | 11.232 |   | kNm |   |
| Gearbox limit, continuous | 10.5 | 10.5 | kNm | 01, P. Novak. She will not sign for more |
| Gearbox | OK | NO |   | Today the shaft is already at the limit |
| Speed needed to keep torque at today's value | 1440 | 1555.2 | rpm |   |
| Gearbox speed limit | 1450 | 1450 | rpm |   |
| Faster instead of harder | OK | NO |   |   |
| Net output at POI | 32.2856 | 34.8132 | MW | Network N4, N16, at 1.00 pu and full Mvar |
| Maximum Facility Output | 33 | 33 | MW | 02, G.2. More needs a new request; queue about 26 months |
| Grid agreement | OK | NO |   |   |
| NXR rotor current, with the reactive duty | 601.732 | 640.696 | A |   |
| NXR rotor current limit | 610 | 610 | A |   |
| Generator | OK | NO |   |   |
| Controller torque ceiling | 11 | 11 | kNm | 08, P-215 max; firmware not held by owner |
| Controller | OK | NO |   |   |
| Power possible at the gearbox speed limit and today's torque | 1510.42 |   | kW | Under 1 %. Not worth a change |

… (6 more sheets in the original file: Cap\_bank, Brochure\_check, Controller, Failures, Schedule, T07\_data)
