# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SMD-PS-0058\_revA\_DW8\_Power\_Budget.xlsx

[Open the file](output/SMD-PS-0058_revA_DW8_Power_Budget.xlsx) · Excel workbook, 256 KB

**Sheet: Summary**

| DW8 power supply: power budget behind SMD-PS-0058 rev A |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live = calculated now from the sheets behind. Issued = printed in SMD-PS-0058 rev A. If a new load list pushes a live figure past the issued one, the status turns red and the spec needs a new revision. Before rounding shows how close each one is to the next step. |   |   |   |   |   |   |
| Overall |   | Spec rev A covers the load list in this workbook |   |   |   |   |
| Load list used |   | r5, 9 January 2026 |   |   |   |   |
| Figure | Unit | Live | Issued in rev A | Before rounding | Status | Where it comes from |
| Continuous ratings |   |   |   |   |   |   |
| 12V | A | 8 | 8 | 7.677 | OK | Rails row 8. Loads with contingency x 1.20 |
| 5V | A | 6 | 6 | 5.7474 | OK | Rails row 8. Loads with contingency x 1.20 |
| 54V | A | 3.5 | 3.5 | 3.0723 | OK | Rails row 8. Loads with contingency x 1.20 |
| 24V | A | 0.5 | 0.5 | 0.4038 | OK | Rails row 8. Loads with contingency x 1.20 |
| 5V\_SB | A | 0.2 | 0.2 | 0.147 | OK | Rails row 8. Loads with contingency x 1.20 |
| Surge |   |   |   |   |   |   |
| 12V surge | A | 10 | 10 | 9.87 | OK | Rails row 14. Satellite transmit burst |
| 5V surge | A | 7.5 | 7.5 | 7.08 | OK | Rails row 14. Both drives spinning up, from the capture |
| 12V surge time | s | 1.5 | 1.5 |   | OK | Load list L05, 15 % duty |
| 5V surge time | s | 3 | 3 | 2.545 | OK | Capture sheet, 2.5 s rounded up |
| Total output, 24 V boats | W | 300 | 300 | 297.193 | OK | Rails row 21. 8 cameras |
| Total output, 12 V boats | W | 220 | 220 | 213.369 | OK | Rails row 22. 4 cameras |
| Input |   |   |   |   |   |   |
| Operating input, 12 V boats low end | V | 10 | 10 | 10.4 | OK | Survey. 12 V boats |
| Operating input, 24 V boats low end | V | 20 | 20 | 20.9 | OK | Survey. 24 V boats |
| Operating input, high end | V | 32 | 32 | 31.2 | OK | Survey and IEC 60945 |
| Efficiency, 24 V boats |   | 0.89 | 0.89 | 0.8833 | OK | Heat &amp; input row 11, at 20 V |
| Efficiency, 12 V boats |   | 0.85 | 0.85 | 0.8445 | OK | Heat &amp; input row 11, at 10 V |
| Input current, 24 V boats | A | 17.7 | 17.7 | 17.4462 | OK | Heat &amp; input row 26, at 20 V |
| Input current, 12 V boats | A | 27.4 | 27.4 | 26.6022 | OK | Heat &amp; input row 26, at 10 V |
| Breaker, 24 V boats | A | 25 | 25 | 21.8078 | OK | Heat &amp; input row 21 |
| Breaker, 12 V boats | A | 40 | 40 | 33.2528 | OK | Heat &amp; input row 21 |
| Stored energy |   |   |   |   |   |   |
| Ride-through | s | 2 | 2 |   | OK | Survey. Longest dip 1.60 s x 1.25 |
| Shutdown load | W | 53.98 | 54 | 53.98 | OK | Energy row 13 |
| Usable energy, end of life | J | 3300 | 3300 | 3249.36 | OK | Energy row 18. Exact need is in row 17 |
| Usable energy, new | J | 4750 | 4750 | 4641.94 | OK | Energy row 20. Exact need is in row 19 |
| Charger input power | W | 15 | 15 | 12.4183 | OK | Energy row 25 |
| Voltage and ripple |   |   |   |   |   |   |
| 12V ripple | mVpp | 120 | 120 |   | OK | Voltages row 15. Tightest load |
| 5V ripple | mVpp | 50 | 50 |   | OK | Voltages row 15. Tightest load |
| 54V ripple | mVpp | 150 | 150 |   | OK | Voltages row 15. Tightest load |
| 24V ripple | mVpp | 250 | 250 |   | OK | Voltages row 15. Tightest load |
| 5V\_SB ripple | mVpp | 100 | 100 |   | OK | Voltages row 15. Tightest load |
| Set points keep every load in limits |   | 7 | 7 |   | OK | Voltages rows 13, 20 and 23. Number of checks that pass |
| Start-up capacitance |   |   |   |   |   |   |
| 12V capacitance | uF | 2100 | 2100 | 1710 | OK | Rails row 29 |
| 5V capacitance | uF | 1100 | 1100 | 899 | OK | Rails row 29 |
| 54V capacitance | uF | 120 | 120 | 100 | OK | Rails row 29 |
| 24V capacitance | uF | 10 | 10 | 2 | OK | Rails row 29 |
| 5V\_SB capacitance | uF | 40 | 40 | 31.4 | OK | Rails row 29 |
| Connectors |   |   |   |   |   |   |
| J2 positions used |   | 16 | 16 |   | OK | Connectors |

**Sheet: Decisions**

| Calls made, and what still needs an answer |   |   |   |   |
|---|---|---|---|---|
| These are the places where the inputs left room, disagreed with each other, or disagreed with the DW4 spec. |   |   |   |   |
| No. | Subject | What I did | Why | Who can confirm |
| 1 | Two power ratings | 300 W with 20 V or more at the input, 220 W from 10 V up. | The 8-camera build is only sold for 24 V boats. Asking for 300 W at 10 V would mean more than 35 A in and a bigger, dearer supply that no boat needs. SRD PWR-01 takes the low end separately for each bus. | Emma |
| 2 | Two efficiency figures | 89 % at 20 V input for the 8-camera load, 85 % at 10 V for the 4-camera load. | Each build has to meet the 95 W box limit at its own lowest voltage (THM-02). One figure for both would either fail the 24 V boats or overcharge for the 12 V end. The DW4 figure of 84 % fails both. | Joe |
| 3 | Input isolated from the outputs | Every output comes through an isolated converter, and the block diagram shows the barrier. | The DW4 supply was not isolated from input to output. SRD section 3 now needs 500 V DC there, because the 12V/5V return is bonded to the chassis and many boats float their DC. | Emma |
| 4 | Overvoltage recovers by itself | The affected output shuts down and retries. The DW4 wording (latched until PS\_ON# is cycled) is gone. | SRD STD-04 asks for recovery without help, and the box runs unattended. | Emma |
| 5 | 5V set at 5.10 V +/-2.5 % | DW4 used 5.05 V +/-3 %. | At spin-up the drives pull 2.6 A through the caddy contacts and the harness drop grows from 120 to 208 mV. At the DW4 setting they could see 4.69 V against a 4.75 V limit. The new setting leaves 4.76 V. See Voltages rows 17 to 21. | Joe |
| 6 | Which surges overlap | On 12V I used the satellite burst (largest). On 5V, the drive spin-up. Nothing added together. | The compute module jumps at 2.2 s and the drives at 3 s after power-on. Both modems are held off until 90 s, and the drives only spin up at power-on. | Emma |
| 7 | Reading the capture | Peak values used as they are, basis M. The 5V channel is already both drives, so it is not doubled. | Limits of the capture: one unit, 5 C start, bench supplies, 5 ms averaging. A box started at -15 C may spin the drives up more slowly. 5V has 0.4 A spare in the surge rating after the rounding. A cold repeat would be worth doing. | Pamela |
| 8 | PoE current | Solved exactly for a 60 m run, with contingency on the current: 2.56 A on 54V for 8 cameras. | HDG-07 s5. The 54V result with growth is 3.07 A, so it rounds up to 3.5 A. | Joe |
| 9 | Stored energy rounding | 3,300 J at end of life and 4,750 J new. The exact needs are 3,249 J and 4,642 J. | HDG-07 gives no rounding step for joules. Next 100 J and next 50 J keep a small change in the camera figure from moving the storage. It costs about 2 % more capacitance. | Joe |
| 10 | Storage charger | 15 W at most from the input. | Nobody gives a charger figure, and HDG-07 needs one for the breaker. I assumed filling from completely empty, 75 % of the stored energy usable and an 85 % efficient charger, which comes to 12.4 W. The breaker sizes are the same with no charger at all. | Joe |
| 11 | Dips on 24 V boats that do not go to zero | Between 10 and 20 V the supply may take the difference from storage, and it says so on PWR\_FAIL#. | On 24 V boats only generator transfers go to zero. Every other dip stays at 12.6 V or more. Without this the supply would need 300 W capability at 10 V after all. | Emma |
| 12 | Voltage spikes | Outputs stay up through the 50 V, 400 ms transient. | SRD PWR-02 only asks for survival. Pacific Harrier sees 46.2 V every time the hydraulic clutch lets go, and the stored energy is there to carry the box through. | Emma |
| 13 | Undervoltage point | Changes to storage below 9.0 V, back to the input above 9.8 V, as on DW4. | Keeps the whole 10 V operating range on vessel power. Dips on 12 V boats bottom out between 6.8 and 9.8 V, and all are shorter than the ride-through time. | Emma |
| 14 | 54V overvoltage window | 57.5 to 60 V, instead of 115 to 125 % like the other rails. | 115 to 125 % would be 62 to 67.5 V. The switch board is limited to 57 V in use, and 60 V DC is the IEC 62368-1 limit for touchable circuits. | Joe |
| 15 | Breakers | 40 A on 12 V boats, 25 A on 24 V boats. DW4 was 20 A and 10 A. | HDG-07 s6. A DW4 boat getting a DW8 needs a new breaker and almost certainly heavier cable. On the weakest 12 V boat in the survey, battery and cable together can be no more than about 33 milliohm or the box sees less than 10 V. See Heat &amp; input rows 32 to 35. | Raymond |
| 16 | Growth is electrical, not thermal | Nothing changed in the spec. Flagged here. | Both builds sit within about 2 W of the 95 W limit with today's loads. If all 20 % growth were used inside the box at +55 C, the heat would be about 112 W. New loads inside the box need their own heat check. | Emma |
| 17 | Start-up capacitance | Load list total plus 20 %, rounded up. | No rule in HDG-07. Same growth allowance as the currents. The modem capacitors are counted even though they are behind load switches. | Joe |
| 18 | Pin order | J2 and J3 as on the Connectors sheet. Each feed sits directly opposite its return. | J2 comes out at exactly 16 positions. J3 leaves the middle column empty, which puts two pitches between 54V and 24V. | Joe |
| 19 | No minimum load | 0 A on every output. DW4 allowed 0.2 A on 12V. | HDG-07 s9 wants limits held at no load. | Joe |
| 20 | Off-state power | Measured with 0.125 A on 5V\_SB. | PWR-08 says 5V\_SB is loaded but gives no figure. 0.1225 A is the load with contingency, which leaves the supply 0.9 W for its own losses. | Emma |
| 21 | Carried over from DW4 | Storage temperature, damp heat and vibration levels, overcurrent window, overtemperature points, burn-in, J1 polarity, ripple probe set-up. | The SRD does not cover these or only names the standard. | Joe |
| 22 | Compute step | 1.5 A at 1 A/us on 12V, staying between 11.55 and 12.6 V. | The step is in the load list note for L01. The window is the compute module's own limits with harness drop. DW4 said 1 A and 4 %. | Joe |
| 23 | Deleted AIS receiver | L19 left in the list with quantity 0. It adds nothing. | Deleted at the 11 December review. | Emma |
| Still open |   |   |   |   |
| No. | Subject | What is missing | What it could change | Who |
| 1 | Stereo camera power | 21.5 W is a preliminary supplier figure. | The spec holds up to 22.3 W as an estimate, or 25.1 W once it is a datasheet maximum. Above that the total goes past 300 W. Try figures on the Stereo camera sheet. | Emma |
| 2 | Estimated loads | Alarm beacon and radio tag parts not chosen. Sensor I/O board layout not done. | Small. Watch the sensor I/O board, because its heat stays in the box. | Omar, Emma |
| 3 | J2 and J3 housing part numbers | The SRD says the harness housing is tooled but does not name it. | The suppliers will ask which header it mates with. | Emma |
| 4 | Supervisor timing | The energy budget assumes shutdown starts 2.0 s after PWR\_FAIL# goes low, and that the box shuts down at once if a second loss comes while STOR\_OK is low. | If the firmware waits longer, the storage runs short. Each extra second at operating load costs about 275 J. | Emma |
| 5 | Outline drawing | No drawing number was given for 310-0058, so the spec asks the supplier for an outline drawing instead. | Add the number in section 2 if there is one. | Kimberly |
| 6 | Prepared, date and approval | Left blank in the spec title block and revision history. | Joe signs. The date goes in two places. | Kimberly, Joe |

**Sheet: Rules**

| Rules and requirements used by every other sheet |   |   |   |   |
|---|---|---|---|---|
| Yellow cell, blue text: copied from a source document. Orange cell, red text: my call, see Decisions. |   |   |   |   |
| Item | Value | Unit | Source | Used for / note |
| Contingency by basis |   |   |   |   |
| M  measured | 1.05 | x | HDG-07 s1 |   |
| D  datasheet | 1.1 | x | HDG-07 s1 |   |
| E  estimate or preliminary | 1.25 | x | HDG-07 s1 |   |
| L  our own current limit | 1 | x | HDG-07 s1 |   |
| Ratings |   |   |   |   |
| Growth factor | 1.2 | x | HDG-07 s2, s4 | Rail ratings, total power, input current and breaker. Not heat, not stored energy |
| Rail rounding step | 0.5 | A | HDG-07 s2 |   |
| Rail rounding step, result under 1 A | 0.1 | A | HDG-07 s2 |   |
| Total power rounding step | 10 | W | HDG-07 s4 |   |
| Connector contact rating | 5 | A | HDG-07 s9 | 4.2 mm series, continuous at 85 C |
| Nominal rail voltage |   |   |   |   |
| 12V | 12 | V | DW8-SRD-012, load list r5 |   |
| 5V | 5 | V | DW8-SRD-012, load list r5 |   |
| 54V | 54 | V | DW8-SRD-012, load list r5 |   |
| 24V | 24 | V | DW8-SRD-012, load list r5 |   |
| 5V\_SB | 5 | V | DW8-SRD-012, load list r5 |   |
| PoE cabling |   |   |   |   |
| Longest camera run | 60 | m | Load list r5, Cameras |   |
| Loop resistance of powered pairs | 12.5 | ohm/100 m | Load list r5, Cameras |   |
| Voltage at the port | 54 | V | HDG-07 s5 |   |
| Vessel input |   |   |   |   |
| IEC 60945 low limit | -0.1 | of nominal | PWR-01 |   |
| IEC 60945 high limit | 0.3 | of nominal | PWR-01 |   |
| Breaker loading limit | 0.8 |   | HDG-07 s6 |   |
| Breaker size carried: 10 A | 10 | A | HDG-07 s6 |   |
| Breaker size carried: 15 A | 15 | A | HDG-07 s6 |   |
| Breaker size carried: 20 A | 20 | A | HDG-07 s6 |   |
| Breaker size carried: 25 A | 25 | A | HDG-07 s6 |   |
| Breaker size carried: 30 A | 30 | A | HDG-07 s6 |   |
| Breaker size carried: 40 A | 40 | A | HDG-07 s6 |   |
| Breaker size carried: 50 A | 50 | A | HDG-07 s6 |   |
| Off-state input power limit | 1.5 | W | PWR-08 |   |
| Stored energy |   |   |   |   |
| Margin on the longest dip | 1.25 | x | PWR-03 |   |
| Shutdown time | 45 | s | PWR-04 | Worst of ten bench runs was 38 s |
| Storage to outputs, path efficiency | 0.9 |   | HDG-07 s8 |   |
| Capacitance left at end of life | 0.7 |   | HDG-07 s8 |   |
| Recharge time, empty to ready | 10 | min | PWR-06 |   |
| Share of bank energy that is usable | 0.75 |   | Call 10 | Discharge to half voltage. Charging from truly empty must also fill the other 25 % |
| Charger efficiency | 0.85 |   | Call 10 | Small constant-current charger |
| Charger power rounding step | 5 | W | Call 10 |   |
| End-of-life energy rounding step | 100 | J | Call 9 | HDG-07 gives no step for joules |
| New energy rounding step | 50 | J | Call 9 |   |
| Heat |   |   |   |   |
| Heat the box can shed at +55 C | 95 | W | THM-02 | PSU losses included, no recharging |
| Output set points (as specified) |   |   |   |   |
| 12V set point | 12.1 | V | Voltages sheet | DW4 value |
| 12V regulation, +/- | 0.03 |   | Voltages sheet |   |
| 5V set point | 5.1 | V | Call 5 |   |
| 5V regulation, +/- | 0.025 |   | Call 5 |   |
| 54V set point | 54 | V | Voltages sheet | DW4 value |
| 54V regulation, +/- | 0.03 |   | Voltages sheet |   |
| 24V set point | 24 | V | Voltages sheet |   |
| 24V regulation, +/- | 0.05 |   | Voltages sheet |   |
| 5V\_SB set point | 5 | V | Voltages sheet |   |
| 5V\_SB regulation, +/- | 0.05 |   | Voltages sheet |   |

… (2 more rows in the original file)

**Sheet: Loads**

| DC loads: load list r5 with contingency |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to R are Emma's layout, unchanged, so a new revision can be pasted straight over the yellow cells (rows 24 to 31 are spare). Columns S onward calculate. Amps unless stated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Assembly | Supplier / part | Rail | Qty, 8-camera build | Qty, 4-camera build | Typical (A) | Max continuous (A) | Surge peak (A) | Surge duration | Shutdown mode (A) | Basis | V min at load | V max at load | Ripple max (mVpp) | Input capacitance (uF) |
| L01 | Compute module (video + detection) | Kestrel Compute KC-7740 | 12V | 1 | 1 | 1.75 | 2.9 | see capture | see capture | 2.1 | M | 11.4 | 12.6 | 120 | 470 |
| L02 | PoE switch board, logic side | Norvane NS-810P | 12V | 1 | 1 | 0.35 | 0.5 |   |   | 0 | D | 11 | 13 | 150 | 220 |
| L03 | PoE switch board, PSE bias | Norvane NS-810P | 54V | 1 | 1 | 0.04 | 0.06 |   |   | 0 | D | 50.5 | 57 | 150 | 100 |
| L04 | Wheelhouse touch display, 10 in | Arden Marine AM-10T | 12V | 1 | 1 | 0.8 | 1.25 |   |   | 0.8 | D | 10.8 | 13.2 | 200 | 330 |
| L05 | Satellite terminal | Polaris SatLink 220 | 12V | 1 | 1 | 0.35 | 0.9 | 2.6 | 1.5 s max, 15 % duty | 0 | D | 10.5 | 16 | 200 | 680 |
| L06 | Alarm beacon / sounder | TBD, Omar picking | 12V | 1 | 1 | 0 | 0.35 |   |   | 0.35 | E | 10 | 15 | 250 | 10 |
| L07 | Removable drive, 2.5 in 4 TB HDD | Halden HD25-4T in SMD caddy | 5V | 2 | 2 | 0.45 | 0.75 | see capture | see capture | 0.75 | D | 4.75 | 5.25 | 100 | 100 |
| L08 | LTE modem | Teralink TL-M14 | 5V | 1 | 1 | 0.25 | 0.7 | 1.5 | 10 ms | 0 | D | 4.75 | 5.5 | 50 | 330 |
| L09 | GNSS receiver | Novaris N9 | 5V | 1 | 1 | 0.09 | 0.12 |   |   | 0.12 | D | 4.5 | 5.5 | 50 | 22 |
| L10 | Sensor I/O board | SMD 210-0663 (new) | 5V | 1 | 1 | 0.25 | 0.35 |   |   | 0.35 | E | 4.7 | 5.3 | 100 | 47 |
| L11 | USB 3 port, front panel | SMD 210-0660 | 5V | 2 | 2 | 0.05 | 0.9 |   |   | 0 | L | 4.6 | 5.25 | 120 | 150 |
| L12 | Hydraulic pressure transducer | Brandt P40, 4-20 mA | 24V | 3 | 2 | 0.018 | 0.025 |   |   | 0 | D | 12 | 30 | 250 | 0 |
| L13 | Drum rotation sensor | Brandt R12 | 24V | 2 | 1 | 0.03 | 0.04 |   |   | 0 | D | 15 | 30 | 250 | 1 |
| L14 | Hatch / door prox switch | M18 PNP | 24V | 4 | 2 | 0.01 | 0.015 |   |   | 0 | D | 10 | 30 | 500 | 0 |
| L15 | Spare sensor channel | - | 24V | 4 | 4 | 0 | 0.02 |   |   | 0 | E | 12 | 30 | 250 | 0 |
| L16 | Supervisor MCU | on SMD 210-0658 | 5V\_SB | 1 | 1 | 0.04 | 0.06 |   |   | 0.06 | M | 4.5 | 5.5 | 100 | 22 |
| L17 | RTC, ignition sense, wake logic | on SMD 210-0658 | 5V\_SB | 1 | 1 | 0.015 | 0.02 |   |   | 0.02 | D | 4.5 | 5.5 | 100 | 4.7 |
| L18 | Tamper / lid switch radio tag | TBD | 5V\_SB | 1 | 1 | 0.01 | 0.03 |   |   | 0.03 | E | 4.5 | 5.5 | 100 | 4.7 |
| L19 | AIS receiver | - | 5V | 0 | 0 | 0.18 | 0.25 |   |   | 0 | D | 4.75 | 5.25 | 100 | 47 |
| Surge figures for L01 and L07 come from the Capture sheet. L07 in the capture is both drives together. The table below says when each surge can happen. Surges in the same window on the same rail are added, and a surge not in the table is treated as possible at any time. The drives spin up at … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L19 has quantity 0 (deleted at the 11 December review), so it counts for nothing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| When each surge happens |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | When | Time (s) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L01 | Start-up | 0.15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L07 | Start-up | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L05 | After 90 s | 1.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L08 | After 90 s | 0.01 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cameras**

| PoE cameras on the 54V rail |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Watts are at the camera. The port supplies the camera plus the cable loss, with 54 V at the port (HDG-07 s5). Rows 7 to 10 are spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Camera | Supplier / part | Qty, 8-camera build | Qty, 4-camera build | Typical (W) | Max continuous (W) | Basis | Notes | Watts at the port | Amps at the port | Contin-gency | Amps with contingency, each | Cable loss each (W) | 54V amps, 8 cam | 54V amps, 4 cam |
| C1 | Fixed deck camera, IR + window heater | Orvane D340-H | 6 | 3 | 6.2 | 11.4 | D | 802.3af, class 3. Max = IR on and heater on (winter night) | 11.7554 | 0.2177 | 1.1 | 0.2395 | 0.3554 | 1.4368 | 0.7184 |
| C2 | Stereo measuring camera | Orvane S2 (pre-production) | 2 | 1 | 14 | 21.5 | E | 802.3at, class 4. Supplier's preliminary figure, heater included | 22.842 | 0.423 | 1.25 | 0.5287 | 1.342 | 1.0575 | 0.5287 |
|   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   |   |   |   |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All cameras |   |   | 8 | 4 |   |   |   |   |   |   |   |   |   | 2.4943 | 1.2471 |
| Port current I solves 54 x I = camera watts + I squared x loop resistance. Loop is 60 m at 12.5 ohm per 100 m = 7.5 ohm. The cable loss turns to heat outside the box. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Harness**

| Harness drop, PSU connector to load |   |   |
|---|---|---|
| From load list r5, Harness sheet. Feed plus return, at maximum current. |   |   |
| Rail | Worst drop (mV) | Where |
| 12V | 150 | Display cable pigtail and satellite terminal branch. 110 mV to the compute module |
| 5V | 120 | Drive backplane, through the caddy contacts. 80 mV to the LTE modem |
| 54V | 200 | To the PoE switch board input |
| 24V | 300 | Sensor terminal strip |
| 5V\_SB | 50 | Supervisor board |
| Loads with their own figure |   |   |
| Ref | Drop (mV) | Note |
| L01 | 110 | Compute module, from the 12V row |
| L08 | 80 | LTE modem, from the 5V row |

**Sheet: Rails**

| Rail ratings and total output power |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| HDG-07 s2, s3 and s4. |   |   |   |   |   |   |   |
|   | 12V | 5V | 54V | 24V | 5V\_SB | All rails | How |
| Load with contingency, 8 cameras (A) | 6.3975 | 4.7895 | 2.5603 | 0.3365 | 0.1225 |   | Loads column U, plus cameras on 54V |
| Load with contingency, 4 cameras (A) | 6.3975 | 4.7895 | 1.3131 | 0.232 | 0.1225 |   | Loads column V, plus cameras on 54V |
| Fullest build x growth (A) | 7.677 | 5.7474 | 3.0723 | 0.4038 | 0.147 |   | HDG-07 s2 |
| Continuous rating (A) | 8 | 6 | 3.5 | 0.5 | 0.2 |   | Rounded up to the next 0.5 A, or 0.1 A under 1 A |
| Surge increment at start-up (A) | 1.2884 | 1.08 | 0 | 0 | 0 |   | Surges in the same window are added (HDG-07 s3) |
| Surge increment after 90 s (A) | 1.87 | 0.88 | 0 | 0 | 0 |   | Modems are held off by firmware until 90 s after boot |
| Larger of the two (A) | 1.87 | 1.08 | 0 | 0 | 0 |   | The windows cannot overlap |
| Continuous rating + increment (A) | 9.87 | 7.08 | 0 | 0 | 0 |   |   |
| Surge rating (A) | 10 | 7.5 | 0 | 0 | 0 |   | Rounded up to the next 0.5 A |
| Surge time (s) | 1.5 | 3 | 0 | 0 | 0 |   | 12V: satellite transmit burst, 15 % duty. 5V: both drives spinning up |
| Watts, 8 cameras | 76.77 | 23.9475 | 138.255 | 8.076 | 0.6125 | 247.661 | Contingency in, growth out |
| Watts, 4 cameras | 76.77 | 23.9475 | 70.9094 | 5.568 | 0.6125 | 177.807 |   |
| Watts with growth, 8 cameras | 92.124 | 28.737 | 165.906 | 9.6912 | 0.735 | 297.193 | HDG-07 s4 |
| Watts with growth, 4 cameras | 92.124 | 28.737 | 85.0912 | 6.6816 | 0.735 | 213.369 |   |
| Total output rating, 24 V boats (W) |   |   |   |   |   | 300 | 8 cameras, 20 V input and up. Rounded up to the next 10 W |
| Total output rating, 12 V boats (W) |   |   |   |   |   | 220 | 4 cameras, 10 V input and up. Rounded up to the next 10 W |
| Continuous ratings in watts | 96 | 30 | 189 | 12 | 1 | 328 | More than the total, so the total governs (HDG-07 s4) |
| Surge on top of the total (W) |   |   |   |   |   | 24 | 12V surge above its continuous rating. The 12V and 5V surges come at different times |
| Short-term total, 24 V boats (W) |   |   |   |   |   | 330 | Rounded up to the next 10 W |
| Short-term total, 12 V boats (W) |   |   |   |   |   | 250 | Rounded up to the next 10 W |
| Load capacitance, all units (uF) | 1710 | 899 | 100 | 2 | 31.4 |   | Load list column P x quantity. Modem capacitors counted even though they sit behind load switches |
| Start-up capacitance for the spec (uF) | 2100 | 1100 | 120 | 10 | 40 |   | Plus 20 %, rounded up to the next 100 uF, or 10 uF for the small ones (call 17) |

**Sheet: Voltages**

| Set point, regulation and ripple |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HDG-07 s9. Each load must stay inside its limits after harness drop at full load, and with no drop at no load. |   |   |   |   |   |   |
|   | 12V | 5V | 54V | 24V | 5V\_SB | How |
| Lowest voltage the loads allow at the PSU (V) | 11.51 | 4.87 | 50.7 | 15.3 | 4.55 | Highest of (load minimum + its harness drop) |
| Highest voltage the loads allow (V) | 12.6 | 5.25 | 57 | 30 | 5.5 | Lowest load maximum, no drop at no load |
| Set point (V) | 12.1 | 5.1 | 54 | 24 | 5 | Rules sheet |
| Regulation, +/- | 0.03 | 0.025 | 0.03 | 0.05 | 0.05 | Line, load, temperature and setting error together |
| Lowest output (V) | 11.737 | 4.9725 | 52.38 | 22.8 | 4.75 |   |
| Highest output (V) | 12.463 | 5.2275 | 55.62 | 25.2 | 5.25 |   |
| Margin at the low end (V) | 0.227 | 0.1025 | 1.68 | 7.5 | 0.2 |   |
| Margin at the high end (V) | 0.137 | 0.0225 | 1.38 | 4.8 | 0.25 |   |
| Check | OK | OK | OK | OK | OK |   |
| Ripple limit, tightest load (mVpp) | 120 | 50 | 150 | 250 | 100 | HDG-07 s9, 20 MHz bandwidth |
| During the start-up surge |   |   |   |   |   |   |
| 5V drop to the drives during spin-up (V) |   | 0.208 |   |   |   | 120 mV is quoted at 1.5 A. Spin-up is 2.6 A, so the drop grows with it |
| 5V at the drives, worst case (V) |   | 4.7645 |   |   |   | Load limit is V min for L07 on Loads |
| Check |   | OK |   |   |   | At the DW4 setting (5.05 V +/-3 %) the drives would see 4.69 V here, under their 4.75 V limit |
| DW4 setting for comparison (V at the drives) |   | 4.6905 |   |   |   |   |
| 12V at the compute module during its surge (V) | 11.5805 |   |   |   |   | 110 mV is quoted at 2.9 A |
| Check | OK |   |   |   |   | Load limit is V min for L01 on Loads |

**Sheet: Energy**

| Stored energy and recharge |   |   |   |   |
|---|---|---|---|---|
| HDG-07 s8, PWR-03 to PWR-06. Contingency in, growth and surges out. |   |   |   |   |
|   | 8 cameras, 24 V | 4 cameras, 12 V | Unit | How |
| Ride-through time | 2 | 2 | s | Longest dip in the survey x 1.25 (PWR-03) |
| Output power during ride-through | 247.661 | 177.807 | W | Everything on, cameras included |
| Ride-through energy at the outputs | 495.322 | 355.615 | J |   |
| Shutdown load on 12V | 42.27 | 42.27 | W | Load list shutdown column with contingency |
| Shutdown load on 5V | 11.0975 | 11.0975 | W |   |
| Shutdown load on 54V | 0 | 0 | W |   |
| Shutdown load on 24V | 0 | 0 | W |   |
| Shutdown load on 5V\_SB | 0.6125 | 0.6125 | W |   |
| Shutdown load, total | 53.98 | 53.98 | W | Compute module, display, beacon, drives, GNSS, sensor board, supervisor |
| Shutdown time | 45 | 45 | s | PWR-04 |
| Shutdown energy at the outputs | 2429.1 | 2429.1 | J |   |
| Total at the outputs | 2924.42 | 2784.71 | J |   |
| Usable energy needed at the storage | 3249.36 | 3094.13 | J | 90 % path (HDG-07 s8) |
| End-of-life energy to specify | 3300 | 3300 | J | Larger build governs. Rounded up to the next 100 J |
| Exact energy when new | 4641.94 | 4420.18 | J | 70 % of capacitance left at end of life |
| New energy to specify | 4750 | 4750 | J | From the rounded end-of-life figure, rounded up to the next 50 J |
| Recharge |   |   |   |   |
| Energy to fill a new bank from empty | 6333.33 | 6333.33 | J | Includes the part below the converter cutoff |
| Charger input power needed | 12.4183 | 12.4183 | W | In 10 minutes (PWR-06) |
| Charger input power allowed | 15 | 15 | W | Rounded up to the next 5 W. Goes into input current and breaker |
| Off state (PS\_ON# released, storage full) |   |   |   |   |
| 5V\_SB load with contingency | 0.6125 | 0.6125 | W |   |
| Input power limit | 1.5 | 1.5 | W | PWR-08 |
| Left for conversion loss, storage leakage and housekeeping | 0.8875 | 0.8875 | W | Tight but workable. The supplier should confirm it in the quote |

**Sheet: Heat &amp; input**

| Box heat, efficiency, input current and breaker |   |   |   |   |
|---|---|---|---|---|
| HDG-07 s6 and s7, THM-02. Each build at the lowest steady voltage on its own bus. |   |   |   |   |
|   | 8 cameras, 24 V | 4 cameras, 12 V | Unit | How |
| Efficiency the box heat allows |   |   |   |   |
| Lowest steady input | 20 | 10 | V | Survey sheet |
| Output power | 247.661 | 177.807 | W | Contingency in, growth out (HDG-07 s7) |
| Load heat that stays in the box | 62.264 | 62.264 | W | Loads marked Y. The same in both builds, because the cameras are outside |
| PSU loss allowed | 32.736 | 32.736 | W | 95 W less the load heat (THM-02) |
| Efficiency needed | 0.8833 | 0.8445 |   | Loss = output x (1/efficiency - 1) |
| Efficiency to specify | 0.89 | 0.85 |   | Next whole percent |
| Box heat at that efficiency | 92.8738 | 93.6418 | W |   |
| Margin to 95 W | 2.1262 | 1.3582 | W | Thin in both builds. See call 16 |
| Input current and breaker (HDG-07 s6) |   |   |   |   |
| Output power with growth | 297.193 | 213.369 | W |   |
| Divided by the specified efficiency | 333.925 | 251.022 | W |   |
| Storage charger | 15 | 15 | W |   |
| Input current at the lowest steady voltage | 17.4462 | 26.6022 | A |   |
| Smallest breaker at 80 % loading | 21.8078 | 33.2528 | A |   |
| Breaker | 25 | 40 | A | Next size the installers carry |
| Breaker loading | 0.6978 | 0.6651 |   |   |
| Input current limit printed in the spec |   |   |   |   |
| Rated output | 300 | 220 | W | The supplier tests at the rounded rating, so the printed limit uses it |
| Input current at rated output, storage charging | 17.7 | 27.4 | A |   |
| Breaker on that basis | 25 | 40 | A | Same answer either way |
| If all the growth were used at +55 C outside |   |   |   |   |
| Box heat with growth on every load | 111.448 | 112.37 | W | Over 95 W. The growth factor is electrical headroom only, not thermal (call 16) |
| 12 V boats: how much wiring resistance is left |   |   |   |   |
| Current in the survey on the weakest 12 V boat |   | 14.4231 | A | Survey ran the old box or a 150 W dummy load. Sea Pilgrim |
| Extra current the DW8 can draw there |   | 12.1791 | A |   |
| Most source and cable resistance that still holds 10 V |   | 32.843 | milliohm | Battery, cable and joints, out and back |

**Sheet: Load cases**

| Test load on each rail |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The rail ratings add up to more than the total, so the spec says exactly what "full load" means. Same table as section 5 of the spec. |   |   |   |   |   |   |
| Rail | Full load, 24 V vessel | Full load, 12 V vessel | Operating load, 24 V vessel | Operating load, 12 V vessel | Shutdown load | How |
| 12V (A) | 7.7495 | 7.9156 | 6.3975 | 6.3975 | 3.5225 | Full load: operating load scaled up to the total rating |
| 5V (A) | 5.8017 | 5.926 | 4.7895 | 4.7895 | 2.2195 | Operating load: every load at maximum with contingency |
| 54V (A) | 3.1013 | 1.6247 | 2.5603 | 1.3131 | 0 | Shutdown load: shutdown column with contingency |
| 24V (A) | 0.4076 | 0.2871 | 0.3365 | 0.232 | 0 |   |
| 5V\_SB (A) | 0.1484 | 0.1516 | 0.1225 | 0.1225 | 0.1225 |   |
| Total (W) | 300 | 220 | 247.661 | 177.807 | 53.98 |   |
| Check: no rail over its rating | OK | OK | OK | OK | OK |   |

**Sheet: Connectors**

| Contact count for J2 and J3 |   |   |   |   |   |
|---|---|---|---|---|---|
| HDG-07 s9: 5 A per contact, and a matching return for every feed contact. |   |   |   |   |   |
| Connector | Rail | Continuous (A) | Surge (A) | Feed contacts | Note |
| J2 | 12V | 8 | 10 | 2 | Same number of return contacts |
| J2 | 5V | 6 | 7.5 | 2 | Same number of return contacts |
| J2 | 5V\_SB | 0.2 | 0 | 1 | Same number of return contacts |
| J3 | 54V | 3.5 | 0 | 1 | Same number of return contacts |
| J3 | 24V | 0.5 | 0 | 1 | Same number of return contacts |
| J2, 16 positions |   |   |   |   |   |
| Feeds |   | 5 |   |   |   |
| Matching returns |   | 5 |   |   | 12V, 5V and 5V\_SB share one return |
| Control signals |   | 5 |   |   | PS\_ON#, POE\_EN, PWR\_OK, PWR\_FAIL#, STOR\_OK |
| Signal return |   | 1 |   |   | Quiet reference for the logic |
| Total |   | 16 |   |   | Fits in 16 |
| J2 is full. If 12V or 5V grows past 10 A there is no spare position for another pair, and the tooled housing would have to change. |   |   |   |   |   |
| J2 pin order (each feed sits opposite its return) |   |   |   |   |   |
| Position | Signal | Position | Signal |   |   |
| 1 | 12V | 9 | 12V/5V return |   |   |
| 2 | 12V | 10 | 12V/5V return |   |   |
| 3 | 5V | 11 | 12V/5V return |   |   |
| 4 | 5V | 12 | 12V/5V return |   |   |
| 5 | 5V\_SB | 13 | 12V/5V return |   |   |
| 6 | PS\_ON# | 14 | Signal return |   |   |
| 7 | POE\_EN | 15 | PWR\_FAIL# |   |   |
| 8 | PWR\_OK | 16 | STOR\_OK |   |   |
| J3 pin order (empty column between 54V and 24V) |   |   |   |   |   |
| Position | Signal | Position | Signal |   |   |
| 1 | 54V | 4 | 54V return |   |   |
| 2 | Not fitted | 5 | Not fitted |   |   |
| 3 | 24V | 6 | 24V return |   |   |

… (4 more sheets in the original file: Stereo camera, Survey, Dips, Capture)

## SMD-PS-0058\_revA\_DW8\_Power\_Supply\_Spec.docx

[Open the file](output/SMD-PS-0058_revA_DW8_Power_Supply_Spec.docx) · Word document, 255 KB

| **Document** | **Revision** | **Date** | **Prepared** | **Approved** |
|--------------|--------------|----------|--------------|--------------|
| SMD-PS-0058  | A            |          |              |              |

#### 1. Scope

This specification covers the internal DC-DC power supply for the DeckWatch 8 control box, SMD part number 310-0058. The supply takes vessel DC and makes five outputs. Backup power is stored in supercapacitors inside the supply, and there is no external UPS. One part number serves both builds of the box: 8 cameras on 24 V vessels and 4 cameras on 12 V vessels.

#### 2. Reference documents

IEC 60945, Maritime navigation and radiocommunication equipment. IEC 62368-1. FCC 47 CFR Part 15. IEEE 802.3.

#### 3. Configuration

One wide-range input for 12 V and 24 V vessels, with no jumpers or settings. The input and the supercapacitor bank both feed an internal bus, and separate isolated converters feed the outputs from it, so a fault on the camera or sensor rail does not take down the computer. 12V, 5V and 5V_SB share one return. 54V and 24V each have their own isolated return. Figure 1 shows the functions. The circuit inside is the supplier's choice, provided every requirement here is met.

(picture: Block diagram. J1 input passes through protection to an internal bus. A charger, supercapacitor bank and storage converter also feed the bus. Five isolated converters make 12V, 5V and 5V_SB on J2, and 24V and 54V on J3.)

Figure 1. Supply configuration

#### 4. Input

| **Parameter**                  | **Min** | **Nominal** | **Max** | **Unit** | **Notes**                                       |
|--------------------------------|---------|-------------|---------|----------|-------------------------------------------------|
| Operating voltage, 12 V vessel | 10      | 12          | 16      | V        | Up to 220 W output                              |
| Operating voltage, 24 V vessel | 20      | 24          | 32      | V        | Up to 300 W output                              |
| Survival voltage               | -36     |             | 36      | V        | Continuous, no damage                           |
| Transient                      |         |             | 50      | V        | 400 ms, outputs stay in regulation              |
| Input current, 12 V vessel     |         |             | 27.4    | A        | At 10 V, full load, storage charging            |
| Input current, 24 V vessel     |         |             | 17.7    | A        | At 20 V, full load, storage charging            |
| Inrush                         |         |             | 40      | A        | Peak, ignoring first 100 us                     |
| Off-state input power          |         |             | 1.5     | W        | PS_ON# released, storage full, 5V_SB at 0.125 A |

Vessel breaker: 40 A for 12 V boats, 25 A for 24 V boats.

The 220 W rating applies from 10 V up to 20 V, and the 300 W rating from 20 V up to 32 V. On a 24 V vessel an input between 10 and 20 V is a dip. The supply then carries the 24 V vessel operating load (section 5) through the dip and may take the part above 220 W from storage. After any condition in the table it goes back to normal work without anyone touching the box.

#### 5. Outputs

| **Output** | **Set point** | **Regulation** | **Min load** | **Continuous** | **Surge**                | **Ripple** |
|------------|---------------|----------------|--------------|----------------|--------------------------|------------|
| 12V        | 12.1 V        | +/-3 %         | 0 A          | 8.0 A          | 10.0 A, 1.5 s, 15 % duty | 120 mVpp   |
| 5V         | 5.10 V        | +/-2.5 %       | 0 A          | 6.0 A          | 7.5 A, 3 s               | 50 mVpp    |
| 54V        | 54 V          | +/-3 %         | 0 A          | 3.5 A          | None                     | 150 mVpp   |
| 24V        | 24 V          | +/-5 %         | 0 A          | 0.5 A          | None                     | 250 mVpp   |
| 5V_SB      | 5.0 V         | +/-5 %         | 0 A          | 0.2 A          | None                     | 100 mVpp   |

Total output power is 300 W continuous at 20 V input and above, and 220 W continuous from 10 to 20 V. The continuous ratings add up to 328 W. The total governs. During a 12V or 5V surge the total may reach 330 W at 20 V and above, or 250 W below 20 V. The 12V and 5V surges do not happen together.

Regulation covers line, load, temperature and setting error together. Ripple is measured at the connector with 20 MHz bandwidth, 10 uF and 0.1 uF across the probe.

The supply starts into 2,100 uF on 12V, 1,100 uF on 5V, 120 uF on 54V, 10 uF on 24V and 40 uF on 5V_SB. During a 1.5 A step at 1 A/us, 12V stays between 11.55 and 12.6 V and settles in 1 ms.

The loads named in this specification are:

| **Output** | **Full load, 24 V vessel** | **Full load, 12 V vessel** | **Operating load, 24 V vessel** | **Operating load, 12 V vessel** | **Shutdown load** |
|------------|----------------------------|----------------------------|---------------------------------|---------------------------------|-------------------|
| 12V        | 7.75 A                     | 7.92 A                     | 6.40 A                          | 6.40 A                          | 3.52 A            |
| 5V         | 5.80 A                     | 5.93 A                     | 4.79 A                          | 4.79 A                          | 2.22 A            |
| 54V        | 3.10 A                     | 1.62 A                     | 2.56 A                          | 1.31 A                          | 0 A               |
| 24V        | 0.41 A                     | 0.29 A                     | 0.34 A                          | 0.23 A                          | 0 A               |
| 5V_SB      | 0.15 A                     | 0.15 A                     | 0.12 A                          | 0.12 A                          | 0.12 A            |
| Total      | 300 W                      | 220 W                      | 248 W                           | 178 W                           | 54 W              |

#### 6. Hold-up and stored energy

| **Item**                   | **Requirement**                                                                                                                                                                                            |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Ride-through               | Complete loss of input for 2.0 s at the operating load for either vessel, at any operating temperature. Every output stays in regulation                                                                   |
| Shutdown                   | A further 45 s at shutdown load, straight after the ride-through                                                                                                                                           |
| Usable energy, end of life | 3,300 J or more after seven years in service, powered all year                                                                                                                                             |
| Usable energy, new         | 4,750 J or more                                                                                                                                                                                            |
| Definition                 | Usable energy is measured at the storage, from full voltage down to the cutoff of its converter. End of life is 70 % of original capacitance. The path from storage to outputs is 90 % efficient or better |
| Storage type               | Supercapacitors only. No lithium of any kind, lithium-ion capacitors included, and no lead-acid. The supply must be cleared to ship by air                                                                 |
| Recharge                   | Empty to ready in 10 minutes or less at any operating voltage, with full load on the outputs. The charger takes 15 W or less from the input                                                                |
| Start with empty storage   | The outputs start and carry full load without waiting for the storage                                                                                                                                      |
| Changeover                 | No output leaves regulation in either direction                                                                                                                                                            |
| Input returns              | The supply goes back to the input. Outputs stay up until PS_ON# is released                                                                                                                                |
| Storage exhausted          | Outputs turn off cleanly in the order in section 8, 5V_SB last. They restart when the input returns if PS_ON# is low                                                                                       |

The choice of cells is the supplier's. The quotation states cell type, number, voltage per cell, the seven-year life calculation and the transport classification.

#### 7. Protection

| **Fault**          | **Response**                                                                                                                                              |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Output overcurrent | Limit at 120 to 150 % of surge rating, or of continuous rating where there is no surge. Hiccup, recovers by itself                                        |
| Output short       | No damage for any duration. A short on 54V or 24V does not disturb 12V, 5V or 5V_SB. Recovers by itself                                                   |
| Output overvoltage | Shut down the affected output at 115 to 125 % of set point. For 54V, at 57.5 to 60 V. Retries and recovers by itself when the fault clears, with no latch |
| Overtemperature    | Shut down above 90 C base plate, restart by itself below 80 C                                                                                             |
| Input undervoltage | Change to stored energy below 9.0 V, return to input above 9.8 V. Outputs stay in regulation down to the changeover                                       |
| Reverse input      | No damage, no fuse replacement, for as long as it lasts                                                                                                   |

#### 8. Control and sequencing

| **Signal** | **Type**            | **Function**                                                                                                                      |
|------------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| PS_ON#     | Input, 3.3 V logic  | Low turns the outputs on. Driven by open drain, pull-up in the supply. 5V_SB ignores it                                           |
| POE_EN     | Input, 3.3 V logic  | High turns 54V on. 54V is off if the pin is open                                                                                  |
| PWR_OK     | Output, 3.3 V logic | High when 12V and 5V are in regulation. 100 to 500 ms delay                                                                       |
| PWR_FAIL#  | Output, 3.3 V logic | Low when running on stored energy, in full or in part. Low within 5 ms of changeover, high again once input has been good for 1 s |
| STOR_OK    | Output, 3.3 V logic | High when the storage holds enough for the full ride-through and shutdown in section 6                                            |

All signals are referred to the 12V/5V return and are valid whenever 5V_SB is up. PWR_OK goes high 2 s or less after PS_ON# goes low.

| **Output** | **Turn-on and turn-off**                                                                                 |
|------------|----------------------------------------------------------------------------------------------------------|
| 5V_SB      | Up before anything else. Present whenever there is vessel power or stored energy                         |
| 12V        | First after PS_ON#. 2 to 20 ms from 10 to 90 %, monotonic                                                |
| 5V         | Starts 5 to 50 ms after 12V is in regulation and never leads it. At turn-off 5V falls before or with 12V |
| 24V        | Starts after 12V is in regulation, no more than 500 ms after                                             |
| 54V        | On only with 12V in regulation and POE_EN high. Below 10 V within 500 ms of POE_EN going low             |

#### 9. Efficiency and cooling

| **Build**   | **Input**  | **Output**                    | **Efficiency** |
|-------------|------------|-------------------------------|----------------|
| 24 V vessel | 20 to 32 V | 248 W operating load to 300 W | 89 % minimum   |
| 12 V vessel | 10 to 16 V | 178 W operating load to 220 W | 85 % minimum   |

Efficiency is measured at 70 C base plate with the storage full and not charging. No fan. The supply is cooled through its base plate and gives full output from -15 C up to 70 C base plate, with air around it at 70 C.

#### 10. Isolation

| **Between**                    | **Requirement**           |
|--------------------------------|---------------------------|
| Input and chassis              | 500 V DC, 10 Mohm or more |
| Input and all outputs          | 500 V DC, 10 Mohm or more |
| Any output and chassis         | 500 V DC, 10 Mohm or more |
| 24V and the 12V/5V/5V_SB group | 500 V DC, 10 Mohm or more |
| 54V and everything else        | 1500 V AC for 60 s        |

Neither input pole and no output return is connected to the chassis inside the supply. SMD bonds the 12V/5V return to the chassis outside it. Control signals belong to the 12V/5V group.

#### 11. Environment, EMC and safety

| **Item**                  | **Requirement**                                                           |
|---------------------------|---------------------------------------------------------------------------|
| Operating temperature     | -15 to +70 C base plate                                                   |
| Storage temperature       | -40 to +85 C                                                              |
| Dry heat, cold, damp heat | IEC 60945 protected equipment. Damp heat at 40 C, 93 % RH                 |
| Vibration                 | IEC 60945, 2 to 13.2 Hz at +/-1 mm, 13.2 to 100 Hz at 7 m/s2              |
| Emissions and immunity    | IEC 60945 protected equipment, FCC Part 15 Class A, tested in the DW8 box |
| Safety                    | IEC 62368-1                                                               |
| Service life              | Seven years, powered all year                                             |
| Reliability               | 200,000 h MTBF at 40 C base plate                                         |
| Coating                   | Conformal coat, both sides of every board                                 |

#### 12. Mechanical and connectors

Envelope 260 x 180 x 60 mm including connectors, 2.6 kg maximum. Four M4 clearance holes on 245 x 165 mm. J1 input is two M5 studs with a cover, positive on the left seen from the connector side, with an M4 chassis stud. The supplier sends an outline drawing for SMD approval before the first article.

J2 is a 16-position, 4.2 mm, two-row latching header. Positions 1 to 8 are one row and 9 to 16 the other, with 9 opposite 1. Contacts are rated 5 A continuous at 85 C.

| **J2 position** | **Signal** | **J2 position** | **Signal**    |
|-----------------|------------|-----------------|---------------|
| 1               | 12V        | 9               | 12V/5V return |
| 2               | 12V        | 10              | 12V/5V return |
| 3               | 5V         | 11              | 12V/5V return |
| 4               | 5V         | 12              | 12V/5V return |
| 5               | 5V_SB      | 13              | 12V/5V return |
| 6               | PS_ON#     | 14              | Signal return |
| 7               | POE_EN     | 15              | PWR_FAIL#     |
| 8               | PWR_OK     | 16              | STOR_OK       |

J3 is a 6-position header of the same series. Positions 1 to 3 are one row and 4 to 6 the other, with 4 opposite 1. Positions 2 and 5 have no contacts, which keeps 54V and 24V apart.

| **J3 position** | **Signal** | **J3 position** | **Signal** |
|-----------------|------------|-----------------|------------|
| 1               | 54V        | 4               | 54V return |
| 2               | Not fitted | 5               | Not fitted |
| 3               | 24V        | 6               | 24V return |

#### 13. Verification

| **Requirement**                       | **Method**                                                                              | **When**       |
|---------------------------------------|-----------------------------------------------------------------------------------------|----------------|
| Output voltage, regulation, ripple    | Test at 10, 20 and 32 V input, no load and full load                                    | Every unit     |
| Surge load                            | Test at 10 and 20 V input                                                               | First article  |
| Efficiency                            | Section 9 loads at 10, 20 and 28 V, 70 C base plate                                     | First article  |
| Input current and inrush              | Test at 10 and 20 V, full load. Inrush at 32 V                                          | First article  |
| Off-state input power                 | Test at 12 and 24 V                                                                     | Every unit     |
| Transient and reverse input           | Apply section 4 limits, then check normal work                                          | First article  |
| Usable stored energy, new             | Measure discharge to cutoff                                                             | Every unit     |
| Ride-through and shutdown             | 2.0 s then 45 s, with storage reduced to its end-of-life capacitance. Both vessel loads | First article  |
| Dip to 12 V on a 24 V vessel          | 2.0 s at 24 V vessel operating load                                                     | First article  |
| Recharge and start with empty storage | Test at 10 and 20 V, full load                                                          | First article  |
| Sequencing and signals                | Scope capture supplied                                                                  | First article  |
| Isolation                             | Hipot and insulation resistance                                                         | Every unit     |
| Protection                            | Test each fault, with recovery                                                          | First article  |
| Burn-in                               | 8 h at 50 C, full load                                                                  | Every unit     |
| MTBF and storage life                 | Calculation supplied                                                                    | With quotation |
| IEC 60945                             | SMD tests in the box. Supplier supports                                                 | Qualification  |

#### 14. Revision history

| **Rev** | **Date** | **Change**    |
|---------|----------|---------------|
| A       |          | First release |
