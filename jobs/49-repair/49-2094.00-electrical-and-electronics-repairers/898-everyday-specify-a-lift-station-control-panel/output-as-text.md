# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ES-26-14\_Harding\_Meadow\_equipment\_spec.docx

[Open the file](output/ES-26-14_Harding_Meadow_equipment_spec.docx) · Word document, 328 KB

Duplex pump control panel, special, built on the DP-2-D frame. Harding Meadow lift station, Holden, MA.

| **Customer**    | Harding Meadow Condominium Trust                        | Job no.    | 26-0718                          |
|-----------------|---------------------------------------------------------|------------|----------------------------------|
| **Station**     | Sewage lift station, 2 pumps, 64 units                  | Revision   | Rev 0, July 17, 2026             |
| **Based on**    | TD-104 Rev F, TD-110 Rev D, parts list of July 13, 2026 | Survey     | FS-3, July 9, 2026 (B. Peterson) |
| **Prepared by** |                                                         | Checked by |                                  |

#### 1. Can the standard DP-2 do this?

**No. Harding Meadow needs a special.** The DP-2-D frame is right for both pumps, but with the options Crystal’s list calls for (L, S, C and B) it fails all four of the tests in TD-104 section 8. Failing one is enough.

| **TD-104 section 8 test**                                      | **What this job needs**                                                                                                                                                  | **Result** |
|----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| **Stays in the ENC-3024-10 with 10% of the control rail free** | 344.8 mm as it ships, plus 283.9 mm for L, S, C and B, is 628.7 mm. The rail is 508 mm. The 4 hour battery (BAT-7) also needs a 12 in deep enclosure; this one is 10 in. | Fails      |
| **No more than one expansion module**                          | Two: EX-4A for the level sensor, EX-8D for seal and temperature.                                                                                                         | Fails      |
| **Only section 3 functions and option codes**                  | One pump at a time on the generator (GEN-1P) and motor amps (AMP-2) are tested library blocks, but not option codes.                                                     | Fails      |
| **Meets the spare point and power rules**                      | Spare points pass. The 24 V load does not: about 1.8 A with the battery charging, on the standard 1.25 A supply.                                                         | Fails      |

Dropping a wish or two would not rescue it. The level sensor and the texts alone leave 45 mm of rail free, under the 51 mm minimum.

**What we build instead:** the DP-2-D power parts, controller, door and point numbers as they are, in the next enclosure up (ENC-3630-12, 36 x 30 x 12 in), with a larger 24 V supply and the added parts in section 4. It fits the existing rack between the posts. The parts and shop time fit an end of October startup (section 9).

#### 2. What Crystal asked for and what she gets

Seven of the nine are met in full. Items 4 and 5 each have one limit she should hear about before she buys.

| **Item** | **She asked for**                                                           | **She gets**                                                                                                                                                                                                                                                                                                                                                                                                  | **Met?**                        |
|----------|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| 1        | Texts that say what is wrong                                                | A separate text for each: high water, pump 1 quit, pump 2 quit, no power, and station on generator. The generator text goes out when the transfer switch puts the station on the generator. A test run that does not transfer the load will not send one.                                                                                                                                                     | Yes                             |
| 2        | Texts for 4 hours with the power out                                        | A battery sized for 4 hours, with allowance for cold and age. It carries the controller, level sensor, floats and modem, so the level still shows on the phone. It does not run the pumps. If the cell network itself is down, no text can leave the station; the portal sends “station not reporting” after 30 minutes.                                                                                      | Yes                             |
| 3        | Level and pump status on a phone, a month of history                        | Live level, pump running or stopped, and amps for each pump, on a phone or computer. 90 days of history.                                                                                                                                                                                                                                                                                                      | Yes                             |
| 4        | Warning before a pump fails: seal leak, hot motor, climbing amps, each pump | **Pump 1:** all three. **Pump 2:** hot motor and amps only. The 2009 pump has no seal probe and no leads for one in its cable. The panel ships with the relay, terminals and text ready, so it works once the new pump goes in, if that pump is bought with a seal probe. On either pump, the hot-motor text means the pump has already stopped to cool; it restarts by itself. Amps are the earlier warning. | Pump 1 yes. Pump 2 two of three |
| 5        | One pump at a time on the generator                                         | In Auto, the controller runs one pump only, waits 10 seconds after the transfer, and switches to the other pump if the first fails. **In Hand, a person at the panel can still start both.** A door label warns against it.                                                                                                                                                                                   | Yes in Auto. Not in Hand        |
| 6        | Level sensor, with floats taking over                                       | If the sensor signal fails, or the high float trips, the controller goes to the floats by itself and texts a sensor alarm. All four floats are new.                                                                                                                                                                                                                                                           | Yes                             |
| 7        | Monthly hours and starts                                                    | Counted for each pump and emailed every month. Also on the portal at any time.                                                                                                                                                                                                                                                                                                                                | Yes                             |
| 8        | Light, horn, silence button                                                 | Red light on top, horn on the side, silence button on the door. The light stays on until the problem clears. Both run on station power, so they are dark in an outage; the texts cover that.                                                                                                                                                                                                                  | Yes                             |
| 9        | No starting or stopping from a phone                                        | The modem can only read the controller. Phone users can look and acknowledge, nothing else.                                                                                                                                                                                                                                                                                                                   | Yes                             |

#### 3. Ratings and settings

##### 3.1 Ratings

| **Item**                        | **Value**                                     | **Check against the site**                                       |
|---------------------------------|-----------------------------------------------|------------------------------------------------------------------|
| **Supply**                      | 208 V, 3 phase, 60 Hz. No neutral needed      | 120/208 V wye, reads 209 / 211 / 210 V. Cap the incoming neutral |
| **Short-circuit rating**        | 10 kA at 240 V                                | 6.4 kA at the ATS, from a 2019 utility letter                    |
| **Full load current**           | 40.2 A: 19.2 + 18.6 + 2.4 for the transformer | 60 A main, 60 A breaker at ATS, \#6 Cu                           |
| **Enclosure**                   | ENC-3630-12, FRP, NEMA 4X, padlock hasp       | Outdoors, outside the hazardous area                             |
| **Ambient**                     | -20 to 104 °F with HTR-100                    | Heater covers this enclosure size                                |
| **Labels**                      | UL 508A and UL 698A                           | Every part is on the approved list                               |
| **Intrinsically safe circuits** | Four floats on IS-4, level sensor on ISO-1A   | Wet well is Class I Div 1 Group D                                |

##### 3.2 Motor settings

| **Setting**                                      | **Pump 1** | **Pump 2** | **Note**                                   |
|--------------------------------------------------|------------|------------|--------------------------------------------|
| **Motor protector MPC-23 dial**                  | **19.2 A** | **18.6 A** | Each pump’s own nameplate at 208 V         |
| **Amps when surveyed, highest leg**              | 17.4 A     | 18.4 A     | Pump 2 is already at 99% of nameplate      |
| **High amps text, 30 s delay**                   | 19.2 A     | 19.5 A     | Starting points. Trim at startup           |
| **Pump running**                                 | Over 5 A   | Over 5 A   | Drives the phone display, hours and starts |
| **Pump quit (called, but low amps), 10 s delay** | Under 9 A  | Under 9 A  | Starting point. Trim at startup            |
| **CTX-50 location**                              | T2 lead    | T2 lead    | The highest leg on both pumps              |
| **Seal relay trip**                              | 100 kohm   | Input open | Pump 1 reads over 1 megohm dry             |
| **Motor temperature reset**                      | Auto       | Auto       | Same as the standard DP-2                  |

Block the high amps alarm for 5 seconds after each start. At the next pump 2 service, look at its amps and insulation (38 megohm) again.

##### 3.3 Levels

The sensor hangs 6 in off the floor. Scale it 4 mA = 6 in and 20 mA = 283 in above the floor. Pump levels stay where the floats are now.

| **Level**        | **Inches above floor** | **Sensor, mA**        | **Action**                                               |
|------------------|------------------------|-----------------------|----------------------------------------------------------|
| **Off**          | 18                     | 4.69                  | Both pumps stop                                          |
| **Lead**         | 42                     | 6.08                  | Lead pump starts                                         |
| **Lag**          | 54                     | 6.77                  | Second pump joins (not on generator)                     |
| **High**         | 66                     | 7.46                  | High float: text, light, horn. Controller goes to floats |
| **Rim**          | 168                    | 13.35                 | Highest level the sensor must read                       |
| **Sensor fault** | \-                     | Below 3.6 or above 21 | Controller goes to floats, text                          |

##### 3.4 Timers

| **Timer**                           | **Set to** | **Why**                                                                                         |
|-------------------------------------|------------|-------------------------------------------------------------------------------------------------|
| **Restart after transfer (GEN-1P)** | 10 s       | Fixed by the block                                                                              |
| **No power text**                   | 60 s       | Lets a normal generator start finish without a false text. Check against the real transfer time |
| **Pump not in Auto text**           | 30 min     | Catches a switch left in Hand or Off, not normal service work                                   |
| **Text repeat until acknowledged**  | 10 min     | Starting point. Change in the CM-4G                                                             |
| **Station not reporting**           | 30 min     | Fixed by the portal                                                                             |

##### 3.5 Fit on the rack

| **Check**                                                             | **Panel** | **Available**                   | **Left over**                 |
|-----------------------------------------------------------------------|-----------|---------------------------------|-------------------------------|
| **Width with feet, between posts**                                    | 31.5 in   | 34 in                           | 2.5 in                        |
| **Height with feet**                                                  | 38.5 in   | 46 in                           | 7.5 in, less the light on top |
| **Clear space in front (rack face to fence 52 in, less 12 in depth)** | 40 in     | 36 in is the usual code minimum | 4 in                          |

There is only about 2 in between each side of the box and the post. **Do not drill for the side horn until its depth is checked against the posts.** Mount it near the front edge, forward of the strut; if it still fouls, put it on the door. The ENC-4836-12 does not fit this rack either way (37.5 in wide, 50.5 in tall).

#### 4. Main components

“Change” is against the standard DP-2-D. Every item is on the approved list of July 13. Quantities for hardware and field parts are in the materials list.

| **Component**                     | **Part**              | **Qty** | **Change** | **Note**                                                                                   |
|-----------------------------------|-----------------------|---------|------------|--------------------------------------------------------------------------------------------|
| **Enclosure**                     | ENC-3630-12           | 1       | Changed    | Was ENC-3024-10                                                                            |
| **Main disconnect**               | DSW-60                | 1       | Same       |                                                                                            |
| **Motor protector, trip contact** | MPC-23, AUX-T         | 2 each  | Same       | Set per 3.2                                                                                |
| **Contactor**                     | CTR-32                | 2       | Same       | 120 V coil                                                                                 |
| **Phase monitor**                 | PHM-240               | 1       | Same       | Second contact set now wired, to I16                                                       |
| **Surge protector**               | SPD-240               | 1       | Same       |                                                                                            |
| **Control transformer, breakers** | CPT-500, CBC-5        | 1, 3    | Same       |                                                                                            |
| **Controller**                    | CX-16                 | 1       | Same       | Ethernet port now used                                                                     |
| **Input module**                  | EX-8D                 | 1       | Added      | 8 inputs                                                                                   |
| **Analog module**                 | EX-4A                 | 1       | Added      | 4 inputs, 4-20 mA                                                                          |
| **24 V supply**                   | PS-24-2               | 1       | Changed    | Was PS-24-1                                                                                |
| **Backup and battery**            | UPS-24, BAT-7         | 1 each  | Added      | Battery on the panel floor, away from the heater                                           |
| **Float relay**                   | IS-4                  | 1       | Same       |                                                                                            |
| **Level barrier**                 | ISO-1A                | 1       | Added      | Not ZB-28: that needs a 1 ohm ground and the site has 7 ohm                                |
| **Level sensor, filter**          | PT-10-100, PT-VF      | 1 each  | Added      | 0-10 psi, 100 ft cable                                                                     |
| **Seal and temperature relay**    | SM-2                  | 2       | Added      | Pump 2 uses the temperature side only for now                                              |
| **Motor current transmitter**     | CTX-50                | 2       | Added      | Full load reads 38% and 37% of range                                                       |
| **Modem, antenna, SIM**           | CM-4G, ANT-P, SIM-V   | 1 each  | Added      | Verizon reads −96 dBm at worst; the limit is −105. AT&T reads −111 to −114 and will not do |
| **Switches, run lights, silence** | HOA-3, PLG-1, PBS-1   | 2, 2, 1 | Same       |                                                                                            |
| **Light, horn, heater**           | BCN-R, HRN-1, HTR-100 | 1 each  | Same       |                                                                                            |

**Wiring notes.**

- Feed the PS-24-2 from its own breaker, ahead of the phase monitor contact, so a phase fault stops the pumps but not the texts.

- SM-2 temperature: one contact stays in each contactor coil circuit, as standard. The second goes to the controller.

- Keep all blue wiring at least 2 in from everything else, in its own duct.

- Door label: “ON GENERATOR: ONE PUMP ONLY. DO NOT PUT BOTH SWITCHES IN HAND.”

(picture)

Figure 1. Arrangement. Control rail widths are to scale. Power row, floor and door positions are a guide. The blue wiring is shown on the left, assuming B and C come up on that side; check before cutting the hub holes.

(picture)

Figure 2. Power one-line. Motor temperature switches and control wiring left out.

#### 5. Controller points

I1 to I10 and Q1 to Q6 keep their DP-2 numbers. Shaded rows are spare.

| **Point** | **Signal**                             | **Device**               | **Normal state**            | **DP-2** |
|-----------|----------------------------------------|--------------------------|-----------------------------|----------|
| **I1**    | Off float                              | IS-4 ch 1                | Open when low               | Same     |
| **I2**    | Lead float                             | IS-4 ch 2                | Open when low               | Same     |
| **I3**    | Lag float                              | IS-4 ch 3                | Open when low               | Same     |
| **I4**    | High float                             | IS-4 ch 4                | Open when low               | Same     |
| **I5**    | P1 in Auto                             | HOA-3                    | Closed in Auto              | Same     |
| **I6**    | P2 in Auto                             | HOA-3                    | Closed in Auto              | Same     |
| **I7**    | P1 motor protector tripped             | AUX-T                    | Open                        | Same     |
| **I8**    | P2 motor protector tripped             | AUX-T                    | Open                        | Same     |
| **I9**    | Silence button                         | PBS-1                    | Open                        | Same     |
| **I10**   | Spare                                  | CX-16                    | \-                          | Same     |
| **I11**   | P1 motor temperature                   | SM-2 P1                  | Closed when cool            | New      |
| **I12**   | P1 seal leak                           | SM-2 P1                  | Open when dry               | New      |
| **I13**   | P2 motor temperature                   | SM-2 P2                  | Closed when cool            | New      |
| **I14**   | P2 seal leak (ready for the new pump)  | SM-2 P2                  | Open                        | New      |
| **I15**   | Battery alarm                          | UPS-24                   | Closed; opens on alarm      | New      |
| **I16**   | Station power good                     | PHM-240, 2nd contact     | Closed; opens on power loss | New      |
| **I17**   | Station on generator                   | ATS 14A / 14B            | Open; closes on generator   | New      |
| **I18**   | Spare                                  | EX-8D                    | \-                          | New      |
| **Q1**    | P1 contactor                           | CTR-32                   | Off                         | Same     |
| **Q2**    | P2 contactor                           | CTR-32                   | Off                         | Same     |
| **Q3**    | Alarm light                            | BCN-R                    | Off                         | Same     |
| **Q4**    | Alarm horn                             | HRN-1                    | Off                         | Same     |
| **Q5**    | Common alarm, dry contact to terminals | \-                       | Open                        | Same     |
| **Q6**    | Spare                                  | CX-16                    | \-                          | Same     |
| **AI1**   | Wet well level                         | PT-10-100 through ISO-1A | 4-20 mA = 6 to 283 in       | New      |
| **AI2**   | P1 motor current                       | CTX-50                   | 4-20 mA = 0 to 50 A         | New      |
| **AI3**   | P2 motor current                       | CTX-50                   | 4-20 mA = 0 to 50 A         | New      |
| **AI4**   | Spare                                  | EX-4A                    | \-                          | New      |

| **Type**            | **Available** | **Used** | **Spare** | **TD-104 minimum** |
|---------------------|---------------|----------|-----------|--------------------|
| **Digital inputs**  | 18            | 16       | 2         | 2                  |
| **Digital outputs** | 6             | 5        | 1         | 1                  |
| **Analog inputs**   | 4             | 3        | 1         | 1                  |

There is nothing to give away: one more input means a third module. The CX-16 has room for it and so does the rail. TD-110 does not give the SM-2 contact sense, so confirm I11 to I14 on the bench.

**Program:** FLT-2, LVL-BU, MAP-1, GEN-1P and AMP-2, all from the library. Four things to prove on the bench:

- GEN-1P counts a pump running in Hand (over 5 A) as the one pump, and holds the other off.

- GEN-1P still holds one pump when LVL-BU has gone to the floats.

- Hours and starts count from motor amps, so running in Hand is included.

- One fault sends one text. A protector trip, hot motor or power loss holds back the “low amps” text for the same pump.

#### 6. Sizing

##### 6.1 24 volt supply

| **Load**                               | **mA**    |
|----------------------------------------|-----------|
| CX-16 controller                       | 180       |
| EX-8D input module                     | 60        |
| EX-4A analog module                    | 90        |
| IS-4 float relay                       | 70        |
| ISO-1A level barrier, with sensor loop | 65        |
| SM-2, 2 at 35                          | 70        |
| CTX-50, 2 at 20                        | 40        |
| UPS-24 own use                         | 40        |
| Inputs in use, 16 at 5                 | 80        |
| Subtotal without the modem             | 695       |
| CM-4G modem at peak                    | 650       |
| UPS-24 charging the battery            | 500       |
| **Total**                              | **1,845** |

Limit is 80% of 2,500 mA, which is 2,000 mA. **PS-24-2 runs at 73.8%. Passes.** PS-24-1 would be limited to 1,000 mA.

##### 6.2 Battery

Average load is 695 + 250 for the modem = 945 mA. 0.945 A x 4 h x 1.6 = **6.05 Ah. Use BAT-7, 7.2 Ah.** By the same rule it lasts about 4¾ hours. BAT-3 would last about 2¼.

##### 6.3 Control transformer

| **120 V load**           | **VA**  |
|--------------------------|---------|
| Contactor coils, 2 at 12 | 24      |
| HTR-100 heater           | 100     |
| Light and horn           | 35      |
| PS-24-2 at full load     | 105     |
| **Total**                | **264** |

Limit is 80% of 500 VA, which is 400 VA. **CPT-500 runs at 52.8%. Passes.**

##### 6.4 Control rail

| **Rail 1**        | **mm**  | **Rail 2**        | **mm**    |
|-------------------|---------|-------------------|-----------|
| CX-16             | 90      | TB-5B, 11 at 5.2  | 57.2      |
| EX-8D             | 45      | IS-4              | 45        |
| EX-4A             | 45      | ISO-1A            | 17.5      |
| CM-4G             | 40      | SM-2, 2 at 22.5   | 45        |
| UPS-24            | 55      | TB-5, 12 at 5.2   | 62.4      |
| PS-24-2           | 45      | End stops, 2 at 9 | 18        |
| PHM-240           | 35      |                   |           |
| CBC-5, 3 at 18    | 54      |                   |           |
| End stops, 2 at 9 | 18      |                   |           |
| **Used**          | **427** | **Used**          | **245.1** |

Two rails of 640 mm give 1,280 mm. Used 672.1 mm, **free 607.9 mm or 47%. Passes the 10% rule.** Each rail passes alone too: 33% free on rail 1, and 54% on rail 2 after the 2 in (51 mm) blue wiring gap.

Gray terminals: motor temperature 4, common alarm 2, seal probes 4, generator contact 2. Blue terminals: floats 8, level sensor 3.

##### 6.5 Level sensor loop

| **Check**                      | **Working**                                                                                               | **Result**   |
|--------------------------------|-----------------------------------------------------------------------------------------------------------|--------------|
| **Range**                      | Full to the rim is 168 - 6 = 162 in, or 13.5 ft of water. 0-5 psi covers 11.5 ft; 0-10 psi covers 23.1 ft | PT-10        |
| **Sensor cable length**        | 14 ft well + 46 ft conduit + 10 ft = 70 ft. No splice allowed                                             | 100 ft cable |
| **Float cord length, longest** | 12.5 ft to the off float + 46 + 10 = 68.5 ft                                                              | FLS-80       |
| **Voltage at the sensor**      | 15.5 V at 20 mA, less 0.1 V in the cable (5.2 ohm) = 15.4 V. Needs 10 V                                   | Passes       |
| **Barrier output**             | EX-4A input is 250 ohm. ISO-1A can drive 500 ohm                                                          | Passes       |
| **Motor current loops**        | 24 V less 5 V across the 250 ohm input = 19 V. CTX-50 needs 12 V                                          | Passes       |

**Entity check, ISO-1A with PT-10-100 and its full 100 ft cable**

| **Rule**                   | **ISO-1A, Group D** | **Sensor plus cable**    | **Result** |
|----------------------------|---------------------|--------------------------|------------|
| **Voc no more than Vmax**  | 27.3 V              | 30 V                     | Passes     |
| **Isc no more than Imax**  | 88 mA               | 110 mA                   | Passes     |
| **Po no more than Pi**     | 0.60 W              | 0.80 W                   | Passes     |
| **Ca at least Ci + cable** | 2.2 µF              | 0.020 + 0.006 = 0.026 µF | Passes     |
| **La at least Li + cable** | 36 mH               | 0.10 + 0.02 = 0.12 mH    | Passes     |

It also passes for Groups A to C. The floats are simple devices on the IS-4, rated Class I Div 1 Groups A to D.

#### 7. Alarm list

Who gets each text, in call order: **1** Melissa Lopez 508-555-0142, **2** our on-call phone 508-555-0110, **3** Crystal Bishop 508-555-0167, **4** Bonnie Perry 508-555-0183.

| **Text says**                                 | **From**       | **Melissa** | **On-call** | **Crystal** | **Bonnie** | **At station** |
|-----------------------------------------------|----------------|-------------|-------------|-------------|------------|----------------|
| **High water**                                | I4             | 1           | 2           | 3           | 4          | LH             |
| **No power at station**                       | I16 open 60 s  | 1           | 2           | 3           |            | \-             |
| **Station on generator**                      | I17            | 1           | 2           |             |            | \-             |
| **Pump 1 quit: motor protector tripped**      | I7             | 1           | 2           |             |            | LH             |
| **Pump 2 quit: motor protector tripped**      | I8             | 1           | 2           |             |            | LH             |
| **Pump 1 quit: called but not running**       | AI2 low        | 1           | 2           |             |            | LH             |
| **Pump 2 quit: called but not running**       | AI3 low        | 1           | 2           |             |            | LH             |
| **Pump 1 motor hot, stopped**                 | I11 open       | 1           | 2           |             |            | L              |
| **Pump 2 motor hot, stopped**                 | I13 open       | 1           | 2           |             |            | L              |
| **Pump 1 seal leak**                          | I12            | 1           | 2           |             |            | L              |
| **Pump 2 seal leak (off until the new pump)** | I14            | 1           | 2           |             |            | L              |
| **Pump 1 amps high, may be clogging**         | AI2 high       | 1           | 2           |             |            | L              |
| **Pump 2 amps high, may be clogging**         | AI3 high       | 1           | 2           |             |            | L              |
| **Level sensor fault, running on floats**     | LVL-BU         | 1           | 2           |             |            | L              |
| **Panel battery low or failed**               | I15 open       | 1           | 2           |             |            | L              |
| **Pump 1 not in Auto**                        | I5 open 30 min | 1           | 2           |             |            | \-             |
| **Pump 2 not in Auto**                        | I6 open 30 min | 1           | 2           |             |            | \-             |
| **Station not reporting**                     | Portal, 30 min | 1           | 2           | 3           |            | \-             |

At station: **L** light, **LH** light and horn. Light, horn and common alarm (Q5) work as on the DP-2 for high water and a protector trip. “Called but not running” is treated the same as a trip. The other added warnings use the light only, to spare building 9.

- Everyone listed for an alarm gets the first text in call order, without waiting for someone above to acknowledge. It then repeats every 10 minutes until acknowledged.

- “No power” also covers a lost, reversed or unbalanced phase. The phase monitor cannot tell them apart.

- High water will also bring Melissa and on-call a sensor alarm text, because LVL-BU goes to the floats when the high float closes.

- “Pump not in Auto” is not on Crystal’s list. It uses points we already have and is easy to leave out.

- This is 17 alarm points and 4 phones. The modem holds 40 and 12. The portal itself sends “not reporting”.

- Portal access: Melissa, on-call and Crystal view and acknowledge. Bonnie views only. Monthly report by email to Crystal.

#### 8. Field work at the station

##### 8.1 Conduits

| **Conduit**                | **Holds**                                        | **Work**                                                                                                           |
|----------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **A, 2 in, from well**     | Pump cables, incl. temperature and P1 seal leads | Leave the cables and seal alone. Check the tails reach the new panel’s terminals before the old panel comes out    |
| **B, 1-1/4 in, from well** | Four float cords                                 | Cut out the old seal and cords. Pull four FLS-80 cords, unbroken. New seal SLF-125                                 |
| **C, 1 in, from well**     | Level sensor cable (was spare)                   | Pull PT-10-100 cable with the existing string, unbroken. New seal SLF-100; this conduit has none now               |
| **D, 1 in, from ATS**      | Four \#6 Cu plus ground                          | Reuse. Land three phases and ground, cap the neutral                                                               |
| **E, 3/4 in, from ATS**    | Generator contact (was empty)                    | Pull 35 ft of TC-14-2 from ATS 14A / 14B. Ground the shield at the panel only. Does not enter the well, so no seal |

##### 8.2 Wet well

- Replace all four floats, at the same heights: 18, 42, 54 and 66 in. Only the lag float has failed, but all four cords run through the one poured seal in B and date from 2009, and these floats are the backup the trustees are counting on.

- Hang the floats and the sensor on separate PT-HK kits from the hatch frame. Sensor on the north side, 6 in off the floor, clear of the pumps and about 2 ft from the inlet stream.

- The well is Class I Div 1 and not ventilated. Treat it as a permit-required confined space: gas test and lockout first, and no ordinary lamps or power tools inside.

##### 8.3 Changeover

- Keep the station pumping. Have a bypass pump or a tank truck on site before the old panel is dead. The survey has no inflow figure to plan around, so run the old panel until the new one is ready to land.

- Set the panel between the posts. Bring A, B, C, D and E in from below through NEMA 4X hubs.

- Fit the PT-VF filter to the vent tube inside the panel. Bond panel ground to the two rods at the rack. No separate intrinsic safety ground is needed with the ISO-1A.

##### 8.4 Tests

**In the shop:** every point and text; sensor fault to floats; GEN-1P in Auto and with one switch in Hand; a 4 hour run on the battery.

**At the station, with Melissa:**

- Rotation of both pumps; amps on all three legs; trim the high and low amps settings.

- Level on the phone against a tape measure. Lift each float. Pull the sensor lead and see the floats take over.

- Open the 60 A station breaker at the ATS: “no power” text after 60 seconds. Close it again.

- Run on the generator under load: “on generator” text, one pump only with both called, and no false “no power” text.

- Every phone gets only its own texts. Acknowledge from a phone and confirm there is no start or stop.

#### 9. Will it be running by the end of October?

**The parts and shop time fit.** With orders placed Monday, July 27, the panel leaves the shop about Monday, September 21. That leaves five and a half weeks to October 30 for delivery, installation and startup.

| **Date, 2026**   | **Step**                                                         |
|------------------|------------------------------------------------------------------|
| Mon, July 27     | Orders placed                                                    |
| Mon, Aug 3       | 1 week items: battery, second CTX-50, fourth float               |
| Mon, Aug 10      | 2 week items: modem, second SM-2                                 |
| Mon, Aug 17      | 3 week item: level sensor                                        |
| **Mon, Aug 31**  | **5 week item: enclosure. Last part in, and it sets the date**   |
| **Mon, Sept 21** | **Panel done. Three shop weeks for a special, TD-104 section 8** |
| Fri, Oct 30      | Crystal’s date                                                   |

Each week the order slips moves the finish a week. An order as late as August 24 still gives a panel on October 19. Field crew time is not in our documents, so it is not in these dates.

#### 10. Assumptions and open points

| **Point**                                  | **What this spec assumes**                                                                                                                                                                       | **Who settles it**         |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| **Both switches in Hand on the generator** | A door label and a Hand switch that feeds the coil direct. If the HOA-3’s closed contact opens in Hand, it could lock the two out, but then both could never run in Hand on utility power either | Michelle, Jeremy           |
| **Pump 2 replacement in 2027**             | The new pump comes with a seal probe and leads, and stays within 17 to 23 A                                                                                                                      | Crystal                    |
| **Transfer switch contact**                | 14A / 14B is a dry contact, as surveyed, and closes only on generator                                                                                                                            | Beatriz, at startup        |
| **Fault current**                          | The 2019 figure of 6.4 kA still holds. Anything over 10 kA changes the panel                                                                                                                     | Michelle, with the utility |

… (the rest is in the original file)

## ES-26-14\_Harding\_Meadow\_materials\_list.xlsx

[Open the file](output/ES-26-14_Harding_Meadow_materials_list.xlsx) · Excel workbook, 18 KB

**Sheet: Materials**

| Materials list, ES-26-14 Harding Meadow lift station panel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-0718. Rev 0, July 17, 2026. Finished panel plus field parts. Our cost before tax and freight. No labor. Costs, stock and lead times are from the approved parts list of July 13, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order date |   | 2026-07-27 | Change this date and the arrival dates and the schedule move with it. |   |   |   |   |   | Shaded lines have something to order. |   |   |   |   |   |   |
| Line | Part no. | Description | Maker | Used for | Against DP-2-D | Qty | Unit | Our cost, \$ | Extended, \$ | On hand | From shelf | To order | Lead, weeks | Cost to order, \$ | Arrives |
| Panel parts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | ENC-3630-12 | FRP NEMA 4X, 36H x 30W x 12D, w/ subpanel, padlock hasp | Penhallow | 12 in depth is needed for BAT-7. Replaces ENC-3024-10 | Was ENC-3024-10 | 1 | ea | 985 | 985 | 0 | 0 | 1 | 5 | 985 | 2026-08-31 |
| 2 | DSW-60 | Main disconnect breaker, 3P 60 A, 240 V, 10 kA, thru-door handle | Ostrand | Main | Same | 1 | ea | 248 | 248 | 2 | 1 | 0 | 1 | 0 | On shelf |
| 3 | MPC-23 | Motor protector, 3P, adj. 17-23 A | Ostrand | P1, P2 | Same | 2 | ea | 118 | 236 | 4 | 2 | 0 | 1 | 0 | On shelf |
| 4 | AUX-T | Trip contact for MPC, 1 NO | Ostrand | One on each MPC-23 | Same | 2 | ea | 19.5 | 39 | 9 | 2 | 0 | 1 | 0 | On shelf |
| 5 | CTR-32 | Contactor, 3P 32 A, 120 VAC coil | Ostrand | P1, P2 | Same | 2 | ea | 96 | 192 | 4 | 2 | 0 | 1 | 0 | On shelf |
| 6 | PHM-240 | Phase monitor, 208-240 V 3 ph, loss/reversal/unbalance, 2 C/O | Ostrand | Second contact set now wired to I16 | Same | 1 | ea | 84 | 84 | 3 | 1 | 0 | 1 | 0 | On shelf |
| 7 | SPD-240 | Surge protector, 208-240 V 3 ph, type 2 | Ostrand | Surge protection | Same | 1 | ea | 96 | 96 | 2 | 1 | 0 | 1 | 0 | On shelf |
| 8 | CPT-500 | Control transformer, 208/240 V to 120 V, 500 VA, fused | Ostrand | 120 V control | Same | 1 | ea | 142 | 142 | 2 | 1 | 0 | 2 | 0 | On shelf |
| 9 | CBC-5 | Control breaker, 1P 5 A, DIN | Ostrand | 120 V control, heater, 24 V supply | Same | 3 | ea | 14.8 | 44.4 | 16 | 3 | 0 | 1 | 0 | On shelf |
| 10 | CX-16 | Controller, 10 DI / 6 relay DO, display, Ethernet | Corvane | Controller | Same | 1 | ea | 468 | 468 | 2 | 1 | 0 | 2 | 0 | On shelf |
| 11 | EX-8D | Expansion module, 8 DI 24 VDC | Corvane | Inputs I11 to I18 | Added | 1 | ea | 138 | 138 | 2 | 1 | 0 | 2 | 0 | On shelf |
| 12 | EX-4A | Expansion module, 4 AI 4-20 mA | Corvane | Level, P1 amps, P2 amps, 1 spare | Added | 1 | ea | 246 | 246 | 2 | 1 | 0 | 2 | 0 | On shelf |
| 13 | PS-24-2 | Power supply, 120 VAC in, 24 VDC 2.5 A | Voltmark | Replaces PS-24-1 | Was PS-24-1 | 1 | ea | 92 | 92 | 2 | 1 | 0 | 1 | 0 | On shelf |
| 14 | UPS-24 | DC UPS module, 24 V 5 A, alarm contact | Voltmark | 24 V backup | Added | 1 | ea | 174 | 174 | 1 | 1 | 0 | 2 | 0 | On shelf |
| 15 | BAT-7 | Battery pack, 24 V 7.2 Ah, w/ fused lead | Voltmark | 4 hour backup | Added | 1 | ea | 96 | 96 | 0 | 0 | 1 | 1 | 96 | 2026-08-03 |
| 16 | IS-4 | Intrinsically safe switch relay, 4 ch | Tessaline | Four floats | Same | 1 | ea | 236 | 236 | 2 | 1 | 0 | 2 | 0 | On shelf |
| 17 | ISO-1A | Isolating barrier, 1 ch 4-20 mA, powers 2-wire transmitter | Tessaline | Level sensor barrier | Added | 1 | ea | 214 | 214 | 1 | 1 | 0 | 2 | 0 | On shelf |
| 18 | SM-2 | Pump seal leak / motor temperature relay, 1 pump | Tessaline | Seal and motor temperature, P1 and P2 | Added | 2 | ea | 127 | 254 | 1 | 1 | 1 | 2 | 127 | 2026-08-10 |
| 19 | CTX-50 | Current transmitter, split core, 0-50 A, loop powered 4-20 mA | Tessaline | Motor amps, P1 and P2 | Added | 2 | ea | 109 | 218 | 1 | 1 | 1 | 1 | 109 | 2026-08-03 |
| 20 | CM-4G | LTE alarm and logging modem, Ethernet, Modbus TCP | Lumeck | Texts, portal, history | Added | 1 | ea | 585 | 585 | 0 | 0 | 1 | 2 | 585 | 2026-08-10 |
| 21 | ANT-P | LTE puck antenna, through-wall, 3 ft lead, NEMA 4X | Lumeck | Modem antenna | Added | 1 | ea | 68 | 68 | 2 | 1 | 0 | 2 | 0 | On shelf |
| 22 | SIM-V | SIM and portal service, Verizon, first 12 months | Lumeck | Verizon, first 12 months | Added | 1 | ea | 216 | 216 | 3 | 1 | 0 | 1 | 0 | On shelf |
| 23 | HOA-3 | Selector, Hand-Off-Auto, NEMA 4X, 2 NO 1 NC | Ostrand | P1, P2 | Same | 2 | ea | 31 | 62 | 7 | 2 | 0 | 1 | 0 | On shelf |
| 24 | PLG-1 | Pilot light, green LED, 120 V, NEMA 4X | Ostrand | Pump run | Same | 2 | ea | 17.5 | 35 | 10 | 2 | 0 | 1 | 0 | On shelf |
| 25 | PBS-1 | Pushbutton, black, 1 NO, NEMA 4X (silence) | Ostrand | Horn silence | Same | 1 | ea | 22 | 22 | 5 | 1 | 0 | 1 | 0 | On shelf |
| 26 | BCN-R | Alarm beacon, red LED, 120 V, top mount, NEMA 4X | Ostrand | Alarm light | Same | 1 | ea | 64 | 64 | 2 | 1 | 0 | 1 | 0 | On shelf |
| 27 | HRN-1 | Alarm horn, 120 V, side mount, NEMA 4X | Ostrand | Alarm horn | Same | 1 | ea | 58 | 58 | 2 | 1 | 0 | 1 | 0 | On shelf |
| 28 | HTR-100 | Panel heater 100 W, 120 V, w/ thermostat | Voltmark | Panel heater | Same | 1 | ea | 73 | 73 | 3 | 1 | 0 | 1 | 0 | On shelf |
| 29 | TB-5 | Terminal, gray, 5.2 mm | Ostrand | Motor temp 4, common alarm 2, seal probes 4, generator 2 | Was 6 | 12 | ea | 1.9 | 22.8 | 180 | 12 | 0 | 1 | 0 | On shelf |
| 30 | TB-5B | Terminal, blue (intrinsically safe), 5.2 mm | Ostrand | Floats 8, level sensor 3 | Was 8 | 11 | ea | 2.3 | 25.3 | 60 | 11 | 0 | 1 | 0 | On shelf |
| 31 | ES-9 | End stop, DIN, 9 mm | Ostrand | Two on each of two control rails | Was 2 | 4 | ea | 1.1 | 4.4 | 75 | 4 | 0 | 1 | 0 | On shelf |
| 32 | DR-2M | DIN rail, 35 mm, 2 m length | Ostrand | One length for the two control rails, one for the power row | Was 1 | 2 | len | 7.5 | 15 | 12 | 2 | 0 | 1 | 0 | On shelf |
| 33 | WD-2M | Wire duct, 1.5 x 3 in, 2 m length w/ cover | Ostrand | Three rows plus sides in the larger enclosure | Was 2 | 3 | len | 14 | 42 | 9 | 3 | 0 | 1 | 0 | On shelf |
| 34 | GB-1 | Ground bar, 14 position | Ostrand | Ground bar | Same | 1 | ea | 12 | 12 | 6 | 1 | 0 | 1 | 0 | On shelf |
| 35 | WK-1 | Wire, ferrule and marker kit, one panel | Shop | Panel wiring | Same | 1 | kit | 85 | 85 | 5 | 1 | 0 | 1 | 0 | On shelf |
| 36 | LBL-U | UL label and nameplate set, one panel | Shop | UL 508A / 698A labels, nameplates | Same | 1 | set | 18 | 18 | 20 | 1 | 0 | 1 | 0 | On shelf |
|   |   | Panel parts subtotal |   |   |   |   |   |   | 5609.9 |   |   |   |   | 1902 |   |
| Field parts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 | PT-10-100 | Submersible level transmitter, 0-10 psi, 100 ft vented cable | Marlowe | Level sensor, conduit C | Field | 1 | ea | 688 | 688 | 0 | 0 | 1 | 3 | 688 | 2026-08-17 |
| 38 | PT-VF | Desiccant vent filter for PT cable, panel end | Marlowe | Vent filter, panel end of sensor cable | Field | 1 | ea | 38 | 38 | 2 | 1 | 0 | 3 | 0 | On shelf |
| 39 | PT-HK | Hanger kit, stainless, hatch frame mount, for PT or float cords | Marlowe | One for the sensor, one for the float cords | Field | 2 | ea | 46 | 92 | 2 | 2 | 0 | 3 | 0 | On shelf |
| 40 | FLS-80 | Float switch, NO, mercury free, 80 ft cord | Marlowe | Off, lead, lag, high. Conduit B | Field | 4 | ea | 79 | 316 | 3 | 3 | 1 | 1 | 79 | 2026-08-03 |
| 41 | SLF-100 | Conduit seal fitting, 1 in, w/ compound and fiber | Ostrand | Conduit C, has no seal now | Field | 1 | ea | 34 | 34 | 2 | 1 | 0 | 1 | 0 | On shelf |
| 42 | SLF-125 | Conduit seal fitting, 1-1/4 in, w/ compound and fiber | Ostrand | Conduit B, seal is broken to change the float cords | Field | 1 | ea | 45 | 45 | 1 | 1 | 0 | 1 | 0 | On shelf |
| 43 | TC-14-2 | Control cable, 2/C 14 AWG shielded, 600 V, direct burial | Ostrand | Generator contact, ATS to panel, conduit E (22 ft run plus tails) | Field | 35 | ft | 0.85 | 29.75 | 240 | 35 | 0 | 1 | 0 | On shelf |
|   |   | Field parts subtotal |   |   |   |   |   |   | 1242.75 |   |   |   |   | 767 |   |
|   |   | TOTAL MATERIALS, before tax, freight and labor |   |   |   |   |   |   | 6852.65 |   |   |   |   | 2669 |   |
|   |   | Of the total, value already on the shelf |   |   |   |   |   |   | 4183.65 |   |   |   |   |   |   |
| Not in the total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conduit hubs (2, 1-1/4, 1, 1 and 3/4 in, NEMA 4X), conduit fittings and strut hardware. Needed for the install but not on the approved parts list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bypass pumping or a tank truck during the changeover. Portal service after the first 12 months (SIM-V covers year one). Renewal price is not on the parts list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Float quantity: the survey failed only the lag float. All four are listed because they share one poured seal and date from 2009. Lag only would be FLS-80 x 1 and PT-HK x 1, if the old cords can be saved from the seal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: To order**

| To order, longest lead first |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities and dates are read from the Materials sheet. |   |   |   |   |   |   |   |
| Part no. | Description | Maker | Qty to order | Lead, weeks | Cost, \$ | Arrives | Note |
| ENC-3630-12 | FRP NEMA 4X, 36H x 30W x 12D, w/ subpanel, padlock hasp | Penhallow | 1 | 5 | 985 | 2026-08-31 | Sets the schedule. Order first. |
| PT-10-100 | Submersible level transmitter, 0-10 psi, 100 ft vented cable | Marlowe | 1 | 3 | 688 | 2026-08-17 | None on hand |
| SM-2 | Pump seal leak / motor temperature relay, 1 pump | Tessaline | 1 | 2 | 127 | 2026-08-10 | Need 2, have 1 |
| CM-4G | LTE alarm and logging modem, Ethernet, Modbus TCP | Lumeck | 1 | 2 | 585 | 2026-08-10 | None on hand |
| BAT-7 | Battery pack, 24 V 7.2 Ah, w/ fused lead | Voltmark | 1 | 1 | 96 | 2026-08-03 | None on hand |
| CTX-50 | Current transmitter, split core, 0-50 A, loop powered 4-20 mA | Tessaline | 1 | 1 | 109 | 2026-08-03 | Need 2, have 1 |
| FLS-80 | Float switch, NO, mercury free, 80 ft cord | Marlowe | 1 | 1 | 79 | 2026-08-03 | Need 4, have 3 |
|   | Total to order |   |   |   | 2669 |   |   |
|   | Check against Materials sheet |   |   |   | Agrees |   |   |
| Does it make the end of October? |   |   |   |   |   |   |   |
| Orders placed |   |   | 2026-07-27 |   |   |   |   |
| Last part in |   |   | 2026-08-31 |   | ENC-3630-12, 5 weeks |   |   |
| Shop time for a special, weeks |   |   | 3 |   | TD-104 section 8 |   |   |
| Panel done |   |   | 2026-09-21 |   |   |   |   |
| Crystal’s date |   |   | 2026-10-30 |   | Last Friday in October |   |   |
| Weeks left for delivery, install and startup |   |   | 5.5714 |   | Field crew time is not in our documents |   |   |
