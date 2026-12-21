# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## T26-0932\_As-Found\_Report.docx

[Open the file](output/T26-0932_As-Found_Report.docx) · Word document, 630 KB

#### As-found inspection report: No. 2 granulation scrubber fan motor

Motor 3420-FN-02M, 1,250 hp. Bayline job T26-0932, your PO 4500718826 (inspect and report only). August 12, 2026.  
To Leilani Edwards, P.E., Alafia Ridge Phosphates LLC. From Dana Hoffman, Quality Manager.

| **The motor can be repaired and does not need a rewind. It can be on your truck at 06:00 on Friday 8/21 if we have your written approval and repair PO by 12:00 noon on Wednesday 8/12.** There are no spare days in that schedule. If the PO comes after noon, the truck moves to Monday 8/24. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

[TABLE]

##### What we need from you by 12:00 noon on Wednesday 8/12

1.  **Approve the required repairs,** R1 to R9 (Section 5), with a repair PO.

2.  **Accept in writing bearing 6226/HC5C3** (ceramic balls, insulated) in place of the data sheet’s 6226 M/C3VL0241. The data sheet bearing is 15 working days away and would move the truck to September 8.

3.  **Pre-approve one fallback,** C1: a sleeve in the drive end housing, only if a re-check on 8/13 shows it is needed. We do not expect it. It would not move the date.

The approval form is in Section 9, at the end of this report, before the appendices.

#### 1. The motor and its condition as received

| **Nameplate**      |                       |                           |                   |
|--------------------|-----------------------|---------------------------|-------------------|
| Manufacturer, date | Corliss-Hale, 03/2011 | Serial                    | CH-5812-11-40773  |
| Output             | 1,250 hp              | Voltage, phase, frequency | 4,000 V, 3, 60 Hz |
| Poles, speed       | 6, 1,189 rpm          | Full load current         | 163 A             |
| Frame, enclosure   | 5812, WPII            | Insulation, SF, ambient   | F, 1.15, 40 C     |

The motor tripped at 02:14 on July 31 on drive end bearing temperature, 212 F. It stood outside under a tarp in rain from August 1 to 4 (your WO 2026-06790) and reached Tampa on August 4 at 10:35. In this report DE is the drive (fan) end and ODE is the opposite drive end. We found (record QF-07):

- **Shaft** turned by hand, rough, worse at DE. No grounding brush or ring was fitted.

- **Intake filters** loaded solid with product dust. About a cup of water stood in the conduit box.

- **DE bearing, 6228/C3:** ridges (fluting) round the full circle of both rings, two spalls at the bottom of the outer ring, balls frosted grey. The inner ring had been turning on the shaft. Grease black, hard and gritty.

- **ODE bearing, 6226/C3:** fluting round the full circle of both rings, balls frosted grey, no spalls. Grease black but soft. The outer ring was stuck in its housing: the bracket needed heat and a 10 ton puller.

- **Rotor:** no open bars, end rings tight, no contact with the stator. Fit to use.

- **Stator:** vents and end turns coated with oil and dust. Blocking tight, 0 of 90 wedges loose, no tracking or burns.

- **Accessories:** space heater 2 is open circuit. One of six winding temperature sensors (B2) is open circuit.

Full readings are in Appendix A. Photographs are being sent to you separately by link.

#### 2. What failed, and why

**What failed.** Evenly spaced ridges round all four rings, with frosted grey balls, are the mark of electric current passing through a bearing. The DE bearing got worse fastest at the end and caused the trip.

**Probable cause.** Two faults from our overhaul T24-1187, shipped September 12, 2024:

- **Wrong bearing at the ODE.** The data sheet calls for 6226 M/C3VL0241, which has an insulating coating. That type came out in 2024 with clean races. Our 2024 parts list shows we issued a plain 6226 C3, and “6226/C3” is etched on the ring we have just removed. With no insulation at either end, current driven by the motor’s own shaft voltage could circulate through both bearings. Our 2024 run test measured 0.71 V end to end on the shaft, on plain 60 Hz supply. We did not measure the current itself.

- **ODE housing too small.** The ODE bearing must slide in its housing as the shaft warms and grows, by 0.018 in. on the data sheet. Ours could not (Section 3). Figure 2 shows the result on the rings.

Our own 2024 run test also showed the ODE fault. After two hours the DE bearing had leveled off at 131 F, but the ODE bearing had reached 141 F and was still rising 3 F per half hour. MRS-07 7.2 calls for the run to continue until temperatures level off. Ours had not when we released the motor.

(picture: Line chart of high-frequency bearing readings from January 2023 to July 2026. Readings are flat before the 2024 overhaul, begin to climb in December 2024 and continue climbing at a similar rate after the drive started in June 2025.)

**Figure 1. The damage began six months before the drive.** Your route readings, horizontal points. On this scale a straight line means steady percentage growth, and there is no step when the drive starts. Source: ARP vibration route.

(picture: Cross sections of both bearings with the measured ball paths. At each end the outer ring path is outboard of center and the inner ring path is inboard, so the shaft was pushing outward at both ends.)

**Figure 2. The shaft was pushing outward at both ends.** A fan or coupling thrust would push both bearings the same way. Opposite loads mean a growing shaft held at both ends. Path positions to scale from sketch QF-21; the rest is schematic.

##### The theories you have been given

| **Theory**                | **What the records show**                                                                                                                                                                                                                                                                                                                               | **Finding**                                                                                                     |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **The drive did it**      | ODE readings left their 0.6 to 0.9 gE range on 12/10/2024 (1.2) and were at 3.3 on 6/10/2025, a week before the drive started. DE readings doubled about every four months both before and after. But your electrical contractor measured 11.4 V peak from shaft to frame on the drive (WO 2026-06004), and nothing on the motor was there to drain it. | Did not start it. May have added to it; the share is not known. Must be dealt with before the motor runs again. |
| **Lubrication**           | The right grease and amount, 2.0 oz of polyurea, is logged at about 2,200 h intervals. One greasing was late: due 2/17/2026, done 3/27. By 2/10 the readings were already 9.6 (DE) and 9.9 (ODE). An extra greasing on 5/20/2025 changed nothing: ODE 3.0 before, 3.3 after.                                                                            | Not the cause. The hard, black DE grease is a result of the failure.                                            |
| **The greasing was done** | Confirmed by the work orders, apart from the one late greasing.                                                                                                                                                                                                                                                                                         | Correct.                                                                                                        |

#### 3. Bearing fits

**Two fits need work: the DE shaft seat and the ODE housing.** The DE housing does not. Both housings were measured while still warm from washing and drying, against a setting ring at 75 F. Warm cast iron reads large, so the raw readings point to the wrong housing. We corrected both to a common temperature (method in Appendix C).

(picture: Two number lines showing housing bore readings as read and corrected against limits. The ODE bore corrects to 9.0546 inch, below the minimum. The DE bore corrects to 9.8431 inch, inside the limits.)

**Figure 3. Corrected for temperature, the two housings change places.** Bars show the range for any normal grade of cast iron (5.5 to 6.7 millionths per F). Neither finding changes within it. Source: QF-12, eight readings per bore.

| **Fit, inches**      | **Limits (data sheet)** | **As read, average of 8** | **Corrected**             | **Finding**                       |
|----------------------|-------------------------|---------------------------|---------------------------|-----------------------------------|
| **DE shaft seat**    | 5.5124 to 5.5131        | 5.5120                    | Not needed (both at 88 F) | **0.0004 under. Repair (R1)**     |
| **ODE shaft seat**   | 5.1187 to 5.1194        | 5.1190                    | Not needed (both at 88 F) | In limits. No work                |
| **DE housing bore**  | 9.8425 to 9.8436        | 9.8456 at 118 F           | 9.8431 (estimate)         | In limits. No work; re-check 8/13 |
| **ODE housing bore** | 9.0551 to 9.0562        | 9.0558 at 98 F            | 9.0546 (estimate)         | **0.0005 under. Repair (R2)**     |

The parts agree with the corrected figures. The ODE ring was bright all round and had to be pulled out of its housing; the DE ring had no creep marks and turned by hand. The DE housing measured 9.8430 in 2024, so it has not worn. In 2024 we finished the ODE sleeve and checked it on the mill at 9.0557, with no part temperature recorded. The likely explanation is that it was measured warm from cutting and shrank below size as it cooled.

The DE shaft seat was in limits in 2024 (5.5126). It wore when the inner ring began to turn on it. We do not know when that started. We treat it as a result of the failure, not a cause.

#### 4. The winding: no rewind

**The winding has not failed, and cleaning and drying brought it back.** MRS-07 paragraph 5.1 allows a rewind only when the report shows the opposite, so a rewind is not authorized on these results. You can use this section as the written statement you asked for.

| **Test**                                           | **Limit that applies**                            | **As received 8/5, wet and dirty** | **After wash and bake 8/6**               | **Finding**                          |
|----------------------------------------------------|---------------------------------------------------|------------------------------------|-------------------------------------------|--------------------------------------|
| **Insulation resistance, 1 min, 2,500 V, as read** | None until corrected                              | 62 megohm at 84 F                  | 96 megohm at 172 F                        | Do not compare raw readings          |
| **Same, corrected to 40 C (104 F)**                | 100 megohm minimum (IEEE 43)                      | 29 to 54 megohm                    | **412 to 1,317 megohm**                   | **Passes, by at least 4 times**      |
| **Polarization index**                             | 2.0 minimum (IEEE 43)                             | 1.19                               | **2.46**                                  | **Passes**                           |
| **Winding resistance, at 25 C**                    | No limit in MRS-07; 2024 was 0.1438 to 0.1441 ohm | 0.1440 to 0.1443 ohm               | 0.1440 to 0.1444 ohm                      | Balanced within 0.14 %, matches 2024 |
| **Surge comparison**                               | 8.6 kV peak (IEEE 522 maintenance level)          | 3.5 kV only, no breakdown          | 3.5 kV only, no breakdown, patterns match | Screening only. Full test not done   |
| **DC high potential**                              | 9.9 kV, 1 min (AR100, reconditioned)              | Not done                           | Not done                                  | To be done 8/13                      |

**Why you heard that it tested low.** The clean reading was 96 megohm, and the minimum is 100. But the winding was at 172 F, straight from the oven, and the minimum applies at 104 F. Insulation reads much lower when hot. IEEE 43 gives two ways to correct for this. The cautious one, for this type of insulation, gives 412 megohm; the older halving rule gives 1,317.

**What is still to be proved.** The 3.5 kV surge screen does not test the insulation between turns at the level MRS-07 and IEEE 522 call for. Repair R7 does that on 8/13, before anything is assembled, along with a cooled insulation reading and the dc high potential test. It falls under the present inspection PO. If the winding fails it, we will call you the same day with the failed result, which is the proof paragraph 5.1 asks for.

#### 5. Repairs

Nine repairs (R1 to R9) are required before the motor runs again. Two items (S1, S2) are only recommended. R3 and R5 are what stop the shaft current, and they depend on each other.

(picture: Three diagrams of shaft current. With plain bearings at both ends the loop is closed. With an insulated bearing at the ODE and a grounding ring at the DE the loop is open. With an insulated bearing at the DE and a ring at the DE the loop closes through the ring.)

**Figure 4. Why the insulated bearing goes at the ODE and the ring at the DE.** The two work as a pair. Insulating the DE instead leaves a path through the ring and the ODE bearing.

##### Required before the motor runs again

| **No.** | **Work**                                                                                                                                                                                                                                                                                                      | **Limit to meet**                                                                                                                             |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **R1**  | **DE shaft seat.** Undercut the 140 mm seat, thermal spray, finish grind. Measure with shaft and micrometer standard at the same temperature. No knurling, peening or adhesive (MRS-07 6.2). Weld build-up or chrome would miss the date.                                                                     | All 8 readings 5.5124 to 5.5131 in.; aim 5.5127. Shoulder face runout 0.0010 max. Shaft extension runout 0.0015 TIR max.                      |
| **R2**  | **ODE housing bore.** Stand the bracket, bore gage and setting ring R-902 together overnight. Confirm the bore reads below 9.0551 (we expect 9.0546); if it does not, stop and call Quality. Then open the existing steel sleeve to size. Accept the size only after the bracket has cooled, not on the mill. | All 8 readings 9.0551 to 9.0562 in.; aim 9.0557. Bracket and ring within 2 F of each other, both temperatures recorded.\* Sleeve still tight. |
| **R3**  | **ODE bearing, insulated.** Fit new 6226/HC5C3, **with your written acceptance** (MRS-07 6.4). Before fitting, check that the outer ring slides in the finished bore by hand. Check the insulation with the DE bracket off and the rotor end held in a fabric sling.                                          | Float 0.060 in. each way between caps. Shaft to ODE bracket 1 megohm min at 500 V dc.\*                                                       |
| **R4**  | **DE bearing.** Fit new 6228/C3, as on the data sheet. Clamp the outer ring with the caps.                                                                                                                                                                                                                    | Outer ring clamped, no float. DE housing bore re-checked (see C1).                                                                            |
| **R5**  | **Shaft grounding ring at DE.** Drill and tap the DE outer cap and bolt on ring GR-SGR-140. Confirm room behind the coupling hub first; we have not measured it. Ring seat and shaft track must be bare, clean metal, free of paint.                                                                          | Shaft diameter at ring 5.2 to 5.6 in. Fibers touch all round. Shaft-to-frame voltage recorded in the run test.                                |
| **R6**  | **Rotor balance,** two plane, complete rotor, after R1 (MRS-07 6.5).                                                                                                                                                                                                                                          | G2.5 at 1,200 rpm: 20.3 oz-in max residual per plane.                                                                                         |
| **R7**  | **Stator proof tests,** clean stator at shop temperature, before assembly. Do in this order: insulation resistance and PI, surge comparison, dc high potential. Stop at the first failure and call the customer.                                                                                              | 100 megohm min at 40 C. PI 2.0 min. Surge 8.6 kV peak, patterns match, no breakdown. DC 9.9 kV, 1 min, holds.                                 |
| **R8**  | **Filters and conduit box.** Fit new filter media in both intake hoods. Drain and dry the conduit box before leads are made up.                                                                                                                                                                               | No water, no loaded filters.                                                                                                                  |
| **R9**  | **Assemble, test, ship.** New cap gaskets, fresh polyurea NLGI 2 grease. No-load run until both bearing temperatures level off, readings every 30 min. Then repeat the electrical tests of MRS-07 7.1. Block the rotor and wrap against rain (8.1).                                                           | Air gap within 10 % of average. Run 1 hour min and until neither bearing has risen more than 2 F in 30 min.\* Vibration 0.10 ips peak max.    |

\* Our acceptance figure. Neither MRS-07 nor the data sheet gives one.

| **Fallback** | **Only if needed**                                                                                                                                                                                                                                                                  | **Limit**                              |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| **C1**       | **DE housing bore.** Re-measure on 8/13 with the bracket and ring R-988 within 2 F. Average in limits: no work. Average above 9.8436: bore and fit a steel sleeve (MRS-07 6.3), 2.5 days, starting 8/14. The R5 drilling then moves to the afternoon of 8/18, and 8/21 still holds. | 9.8425 to 9.8436 in. We expect 9.8431. |

##### Recommended, but the motor can run without them

- **S1. Replace space heater 2** (250 W, 120 V; in stock). One heater still works. The second helps keep the winding dry when the motor is idle. No effect on the date if approved with the PO.

- **S2. Hold one spare insulated ODE bearing** in your stores: 6226 M/C3VL0241 (15 working days) or 6226/HC5C3.

##### Not needed

Stator rewind; another dip and bake; seals (DE clearance 0.023 in. and ODE 0.021 in., limits 0.018 to 0.026); rotor bars; ODE shaft seat. Temperature sensor B2 sits in the stator slot and can be replaced only during a rewind. Phase B still has sensor B1, so leave B2 disconnected.

#### 6. Schedule

(picture: Bar chart of the repair schedule from August 12 to August 21. The shaft seat, balance, assembly and run test run back to back with no slack.)

**Figure 5. The repair fits the date with no day to spare.** Based on shop standard times and parts availability printed August 7, Monday to Friday, day shift. No Saturday crew is available before August 29.

| **If this happens**                                                    | **Truck leaves at 06:00 on**                                                                                            | **Days late** |
|------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|---------------|
| Everything below goes right                                            | **Friday 8/21**                                                                                                         | 0             |
| Approval and PO arrive after 12:00 on 8/12, but by 12:00 on 8/13       | Monday 8/24                                                                                                             | 3             |
| You require the data sheet bearing, 6226 M/C3VL0241                    | Tuesday 9/8 (Labor Day is 9/7)                                                                                          | 18            |
| The stator fails on 8/13 and a rewind PO arrives by 12:00 on 8/14      | About Wednesday 9/23                                                                                                    | 33            |
| The ODE bearing is later than 8/18, or R1, R6 or R9 has to be repeated | One working day later for each day lost                                                                                 | 3 or more     |
| The grounding ring is later than 8/18 (due that day)                   | Friday 8/21, with a carbon ground brush from stock fitted in its place; the split ring follows for fitting at your site | 0             |

#### 7. What we do not know

| **Not known**                                                                                                          | **Does it change the repair?**     | **How it is settled**               |
|------------------------------------------------------------------------------------------------------------------------|------------------------------------|-------------------------------------|
| Exact housing bores. Both are corrected estimates.                                                                     | Only through C1                    | Re-measured 8/13, before cutting    |
| Whether the insulation between turns holds at full test voltage                                                        | Yes: a failure means a rewind      | R7 on 8/13                          |
| How much the drive added to the damage                                                                                 | No. The ring is needed either way  | Cannot be settled from what we have |
| Bearing current in service. It was never measured; the cause rests on the bearing type, the ring damage and the timing | No                                 | Cannot be settled now               |
| Grease condition. Samples G-1 and G-2 were not sent out                                                                | No. Both bearings get fresh grease | Samples held on request             |
| Whether you accepted the plain ODE bearing in 2024. We have no record of it                                            | No                                 | Please tell us if you have one      |

Warranty is outside this report. Under section 9.3 of our terms it is decided by Bayline’s General Manager. All removed bearings and parts are held on shelf R-14 until you release them.

#### 8. What has to change

| **Who**                        | **Change**                                                                                                                                                                                                                  | **When**                           |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| **Bayline**                    | Check every bearing issued against the full data sheet designation. Any difference stops the job until the Owner accepts it in writing (MRS-07 6.4). Our 2024 record shows no such acceptance.                              | This job, at parts issue           |
| **Bayline**                    | Record part and setting ring temperatures for every bore. Reject any size taken more than 2 F apart.                                                                                                                        | This job, from 8/13                |
| **Bayline**                    | Correct insulation readings to 40 C on the test sheet before anyone judges them.                                                                                                                                            | This job, from 8/13                |
| **Bayline**                    | Do not release a motor while a bearing temperature is still rising.                                                                                                                                                         | This job, run test 8/20            |
| **Alafia Ridge**               | At start-up on the drive, measure shaft-to-frame voltage at the DE as on 7/9/2026 (11.4 V peak). Use it as the baseline and repeat it every 6 months. A reading back near 11.4 V means the ring is not working: replace it. | Start-up 8/22, then every 6 months |
| **Alafia Ridge**               | Set an alarm at 1.6 gE on the high-frequency reading, twice the pre-2024 ODE average. It would have tripped on 2/11/2025 (1.8), 17 months before the failure. Reset the baseline once the motor has run at normal speed.    | First route after restart          |
| **Alafia Ridge**               | Put the insulated ODE bearing and the DE ring on the asset record and on every future repair PO.                                                                                                                            | Before restart                     |
| **Alafia Ridge**               | Change intake filters every 6 months. The last change on record was 2/11/2025; the 2/10/2026 change was closed with no work. Keep greasing at 2.0 oz every 2,200 h.                                                         | Stock filters now                  |
| **Alafia Ridge**               | Check the fan bearings for the same ridges. The shaft voltage could reach them through the coupling, and we have not seen them.                                                                                             | Before restart 8/22                |
| **Alafia Ridge, drive vendor** | Get the drive’s peak and common-mode output voltage at the motor in writing. The data sheet says this motor was designed for 60 Hz sine wave supply.                                                                        | Within 30 days                     |

#### 9. Signature and approval

Issued for Bayline by Dana Hoffman, Quality Manager. Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_

| **Alafia Ridge approval. Return by 12:00 noon, Wednesday 8/12/2026**                                                                                         | **Yes** | **No** |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|--------|
| **A. Required repairs** R1 to R9. Repair PO no. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_                                                                 | ☐       | ☐      |
| **B. Bearing 6226/HC5C3** accepted at the ODE in place of 6226 M/C3VL0241 (MRS-07 6.4)                                                                       | ☐       | ☐      |
| **C. Fallback C1,** DE housing sleeve, only if the bore measures above 9.8436 in. on 8/13                                                                    | ☐       | ☐      |
| **D. Recommended:** S1 space heater                                                                                                                          | ☐       | ☐      |
| **E. Recommended:** S2 spare insulated ODE bearing. Type: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_                                                       | ☐       | ☐      |
| Name and signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date and time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |         |        |

#### Appendix A. Full readings

##### A1. Bearing fits as indicated, inches (QF-12, J. King)

| **Feature**          | **Plane** | **0 deg** | **45 deg** | **90 deg** | **135 deg** | **Avg. of 8** | **Date, time** | **Part / master F** |
|----------------------|-----------|-----------|------------|------------|-------------|---------------|----------------|---------------------|
| **DE shaft seat**    | A         | 5.5121    | 5.5122     | 5.5121     | 5.5120      | 5.5120        | 8/7 07:20      | 88 / 88             |
|                      | B         | 5.5119    | 5.5120     | 5.5118     | 5.5119      |               |                |                     |
| **ODE shaft seat**   | A         | 5.1190    | 5.1191     | 5.1190     | 5.1190      | 5.1190        | 8/7 07:35      | 88 / 88             |
|                      | B         | 5.1190    | 5.1189     | 5.1190     | 5.1190      |               |                |                     |
| **DE housing bore**  | A         | 9.8456    | 9.8457     | 9.8455     | 9.8456      | 9.8456        | 8/6 14:10      | 118 / 75            |
|                      | B         | 9.8457    | 9.8456     | 9.8455     | 9.8456      |               |                |                     |
| **ODE housing bore** | A         | 9.0558    | 9.0559     | 9.0558     | 9.0557      | 9.0558        | 8/6 15:25      | 98 / 75             |
|                      | B         | 9.0558    | 9.0559     | 9.0557     | 9.0558      |               |                |                     |

Plane A is inboard, B outboard. Instruments: outside micrometer with 5.5000 standard, CAL-0233; dial bore gage CAL-0307 with setting rings R-988 (9.8425) and R-902 (9.0551).

##### A2. Other mechanical checks

| **Check**             | **Limit**              | **Reading**    | **Check**            | **Limit**      | **Reading**                       |
|-----------------------|------------------------|----------------|----------------------|----------------|-----------------------------------|
| Shaft extension dia.  | 5.2490 to 5.2500       | 5.2497         | Rotor core runout    | 0.0050         | 0.0030                            |
| Extension runout, TIR | 0.0015                 | 0.0008         | DE seal clearance    | 0.018 to 0.026 | 0.023, light rub, usable          |
| DE shoulder runout    | 0.0010                 | 0.0004         | ODE seal clearance   | 0.018 to 0.026 | 0.021                             |
| ODE shoulder runout   | 0.0010                 | 0.0005         | Bracket registers    | metal to metal | Clean; not miked                  |
| Air gap, 8 places     | within 10 % of average | 0.066 to 0.071 | Endplay at shaft end | none given     | 0.004                             |
| Wedges loose          | none given             | 0 of 90        | ODE ring to cap gap  | 0.060 each way | 0.061 outer; inner about the same |

##### A3. Ball path positions, mm from inboard face (QF-21, J. Mendoza, caliper CAL-0418)

| **Ring**      | **Width** | **Path from / to** | **Path center** | **Ring center** | **Offset**   | **Flute pitch** |
|---------------|-----------|--------------------|-----------------|-----------------|--------------|-----------------|
| **DE outer**  | 42        | 21.9 / 29.3        | 25.6            | 21.0            | 4.6 outboard | about 5         |
| **DE inner**  | 42        | 12.8 / 20.2        | 16.5            | 21.0            | 4.5 inboard  | about 4         |
| **ODE outer** | 40        | 20.8 / 27.6        | 24.2            | 20.0            | 4.2 outboard | about 5         |
| **ODE inner** | 40        | 12.5 / 19.3        | 15.9            | 20.0            | 4.1 inboard  | about 4         |

DE outer ring: flutes deepest at 150 to 210 degrees, two spalls at 170 to 190 (bottom). Cages intact. No water found in either bearing.

##### A4. Insulation resistance, 2,500 V dc, three leads tied, to frame (analyzer MA-3, T. Woods)

| **Seconds**              | **15** | **30** | **45** | **60** | **120** | **180** | **240** |
|--------------------------|--------|--------|--------|--------|---------|---------|---------|
| 8/5 08:20, 84 F: megohm  | 56.0   | 59.1   | 60.3   | 62     | 65.3    | 67.6    | 68.7    |
| microamp                 | 44.6   | 42.3   | 41.5   | 40.3   | 38.3    | 37.0    | 36.4    |
| 8/6 14:05, 172 F: megohm | 55.6   | 73.3   | 86.1   | 96     | 127     | 148     | 165     |
| microamp                 | 45.0   | 34.1   | 29.0   | 26.0   | 19.7    | 16.9    | 15.2    |

| **Seconds**              | **300** | **360** | **420** | **480** | **540** | **600** |
|--------------------------|---------|---------|---------|---------|---------|---------|
| 8/5 08:20, 84 F: megohm  | 69.9    | 71.4    | 72.0    | 72.1    | 72.5    | 73.8    |
| microamp                 | 35.8    | 35.0    | 34.7    | 34.7    | 34.5    | 33.9    |
| 8/6 14:05, 172 F: megohm | 180     | 193     | 204     | 216     | 228     | 236     |
| microamp                 | 13.9    | 13.0    | 12.3    | 11.6    | 11.0    | 10.6    |

8/5: as received, rotor in, 86 F, 74 % humidity. 8/6: after wash and bake, rotor out, 91 F, 68 % humidity. Temperatures are the average of five winding sensors.

##### A5. Winding resistance, surge, rotor and accessories

| **Test**                                              | **As received, 8/5**                                                     | **After wash and bake, 8/6**      |
|-------------------------------------------------------|--------------------------------------------------------------------------|-----------------------------------|
| Winding resistance, ohm, 1-2 / 2-3 / 3-1              | 0.1462 / 0.1465 / 0.1463 at 84 F                                         | 0.1721 / 0.1725 / 0.1722 at 168 F |
| Surge, 3,500 V peak, wave difference A-B / B-C / C-A  | 14.8 / 5.2 / 20.0 %, rotor in and not turned between shots               | 4.3 / 1.8 / 2.6 %, rotor out      |
| Surge, largest pulse-to-pulse difference              | 0.9 %                                                                    | 1.0 %                             |
| Rotor, single phase, 415 V, 12 positions 0 to 165 deg | 48.4, 48.7, 48.3, 48.1, 48.5, 48.6, 48.0, 48.2, 48.5, 48.4, 47.9, 48.3 A | Growler and filings: no open bars |
| Winding sensors A1, A2, B1, B2, C1, C2, ohm           | 110.9, 111.0, 110.8, OPEN, 111.0, 110.9                                  | Not repeated                      |
| Bearing sensors DE, ODE, ohm                          | 111.1, 111.0                                                             | Not repeated                      |
| Space heaters 1, 2, ohm                               | 57.8, OPEN                                                               | Not repeated                      |

The large differences as received went away once the rotor was out. The rotor was in, and was not turned between shots; a rotor in place can unbalance the phases. The winding shows no turn fault at this voltage.

(picture: Surge waveforms for three phases after cleaning, overlapping almost exactly.)

**Figure A1. Surge patterns after cleaning, 3,500 V peak.** The three phases overlay. All points are in the MA-3 test export, test 8.

##### A6. Our 2024 job T24-1187, for comparison

| **Item**                                    | **2024 record**                                                                                                          |
|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **ODE bearing removed**                     | 6226 M/C3VL0241. Outer ring creeping; races clean, normal load path                                                      |
| **Bearings issued**                         | 6228 C3 and 6226 C3, Tampa stock                                                                                         |
| **Fits as left (averages only recorded)**   | DE seat 5.5126, ODE seat 5.1191, DE bore 9.8430, ODE bore 9.0557. ODE bore final cut 9/5/2024 15:40, checked on the mill |
| **Stator after cleaning**                   | 2,410 megohm at 90 F, PI 4.2. DC 9.9 kV held. Surge at IEEE 522 maintenance level, no breakdown                          |
| **Run test 9/11/2024, DE / ODE bearing, F** | 09:10 92/91; 09:40 118/117; 10:10 127/131; 10:40 130/138; 11:10 131/141                                                  |
| **Shaft voltage, 60 Hz supply**             | 0.71 V ac end to end; 0.08 V ac shaft to frame                                                                           |

#### Appendix B. Vibration route readings since the overhaul

[TABLE]

First five columns: high-frequency reading, gE peak. Last five: overall vibration, ips peak. H horizontal, V vertical, A axial. The drive started on 6/17/2025, so speed varies after that date.

#### Appendix C. How the corrected figures were worked out

- **Housing bores.** Corrected = reading − reading × 0.0000060 per F × (part F − ring F). DE: 9.8456 − 9.8456 × 0.0000060 × 43 = 9.8431. ODE: 9.0558 − 9.0558 × 0.0000060 × 23 = 9.0546. The 0.0000060 is a handbook value for grey cast iron; the bracket grade is not known. For 5.5 to 6.7 the results are 9.8428 to 9.8433 and 9.0544 to 9.0547. Correcting both part and ring to 68 F moves the results by less than 0.0001.

- **Insulation resistance to 40 C, IEEE 43.** Halving rule: multiply by 2^((T−40)/10). Formula for thermosetting insulation: multiply by exp(−B × (1/(T+273) − 1/313)), with B = 4,230 above 40 C and 1,245 below. At 172 F (77.8 C) the factors are 13.7 and 4.29, so 96 megohm becomes 1,317 and 412. At 84 F (28.9 C) they are 0.46 and 0.86, so 62 becomes 29 and 54. The winding’s rise in resistance from 0.1462 to 0.1721 ohm independently confirms it was hot.

- **Surge level.** IEEE 522 new-coil level is 3.5 × 4,000 × √(2/3) = 11.4 kV peak; maintenance level is 75 % of that, 8.6 kV.


… (the rest is in the original file)

## T26-0932\_Cover\_Note\_to\_D\_Hoffman.docx

[Open the file](output/T26-0932_Cover_Note_to_D_Hoffman.docx) · Word document, 38 KB

**To:** Dana Hoffman **From:** Madison Johnston **Date:** August 11, 2026  
**Subject:** T26-0932 as-found report, what to know before you sign

**The report says our 2024 overhaul is the probable cause. Please speak to the General Manager before it goes out.** I would not soften this. The evidence is in our own records and Leilani’s data.

##### Why it points to us

- **Wrong bearing.** We took out the insulated 6226 M/C3VL0241 and issued a plain 6226 C3 (T24-1187, parts line 2). MRS-07 6.4 needed the customer’s written approval. I found none in the folder.

- **Housing finished small.** The ODE bore was checked on the mill after the final cut. It now corrects to about 9.0546, 0.0005 under minimum.

- **Timing.** Their readings began to climb in December 2024. The drive started on June 17, 2025.

**Warranty runs to September 12, 2026,** so this motor is inside it. Section 9.2 excludes damage that results from a later change of supply. This damage began before the change. The drive may have added to it, and we cannot say how much. Under 9.3 the decision is the General Manager’s, and the report says only that.

##### Where I did not follow the folder

| **Suggested**                                              | **In the report**                    | **Why**                                                                                                                           |
|------------------------------------------------------------|--------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Delia: the drive caused it, our repair is not related      | Not used                             | The records contradict it. She has already told Arthur it looks like the drive; someone should correct that before he reads this. |
| Delia, Tuan: rewind                                        | No rewind                            | 96 megohm was read at 172 F. At 40 C it is at least 412, against 100. MRS-07 5.1 bars the rewind.                                 |
| Juan: sleeve the DE housing; ODE is good                   | DE in limits; ODE is the one to open | Both brackets were warm (118 F and 98 F) and the rings were at 75 F.                                                              |
| Delia: insulated 6228 at DE, plain 6226 at ODE, ring at DE | Insulated bearing at ODE, ring at DE | The ring would bypass the DE insulation and leave the current loop closed.                                                        |

##### What your signature commits us to

- **Truck at 06:00 on 8/21, with no spare day.** The PO must be in by 12:00 Wednesday, an hour before Leilani’s 13:00 meeting. I suggest sending the report Tuesday evening and calling her first thing Wednesday.

- **Bobby’s dates.** Please have him hold the two 6226/HC5C3 bearings in Atlanta and confirm the grounding ring for 8/18.

- **Four changes to how we work** (Section 8): bearing issue check, bore temperatures, insulation correction and run test release. Please confirm you accept them.

##### What could still change

- **The stator is not fully proved.** Tuan’s surge test was 3.5 kV; the level called for is 8.6 kV, and there was no high potential test. If it fails on 8/13, the truck moves to about 9/23. The test needs no PO, so ask Bobby whether the test bay can run it Wednesday morning, before she commits.

- **Both bore sizes are my corrections, not measurements.** They get re-measured on 8/13 before any cutting. If the DE bore is worn after all, the sleeve (C1) still makes 8/21.

- **Standards.** IEEE 43, IEEE 522 and AR100 are not in the folder. I used their limits from working knowledge, so please have Tuan check them against our copies. Three acceptance figures are my own and are starred in Section 5.

Keep the bearings and grease samples on shelf R-14; they are the evidence. The signature line is blank for you, and Jeffrey’s photo link has to go separately.
