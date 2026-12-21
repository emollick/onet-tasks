# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MS-07\_Rev0\_DC\_Power\_Plants\_and\_Batteries.docx

[Open the file](output/MS-07_Rev0_DC_Power_Plants_and_Batteries.docx) · Word document, 67 KB

**MS-07 DC Power Plants and Batteries**

| Standard no. | MS-07                              | Revision    | 0                            |
|--------------|------------------------------------|-------------|------------------------------|
| Effective    | 07/01/2026                         | Next review | 07/01/2029                   |
| Prepared by  |                                    | Reviewed by | Ama Hunter, Network Engineer |
| Approved by  | Cheryl Stewart, Operations Manager | Signature   |                              |

| **Rev** | **Date** | **Change**  |
|---------|----------|-------------|
| 0       | 07/2026  | First issue |

#### 1 Purpose

This standard sets the maintenance work, intervals and limits for the DC power plants and batteries at company sites, so that each site carries its load when the utility fails.

#### 2 Scope

It covers the 14 DC plants and 27 battery strings listed in Appendix A. It does not cover the generators and their start batteries (MS-03), the office UPS at HQ, air conditioning, or the radios the plants feed.

Work from the figures in this standard, not from the makers’ sheets. We run two makes of battery with different voltages, torques and limits.

#### 3 References

- Teldane NXP Series User Manual, UM-NXP-07 Issue 7, chapters 6 and 7 (plant)

- Corvane CFT Series manual, CB-4410 Rev F, sections 4 to 8 (CFT-100 and CFT-155 batteries)

- Nordhaven NG 12 manual, NG12-BA-EN 07.2018 (NG12-125 batteries: ORD, TWR and GLB)

- MS-03, Standby Generators and Transfer Switches

- NFPA 70E, Standard for Electrical Safety in the Workplace

- NFPA 70B, Standard for Electrical Equipment Maintenance

- Company Safety Manual, sections 4 (lockout) and 7 (remote sites)

- Copper State Medical Transport agreement, battery terms (Customer Accounts, K. Carr)

#### 4 Responsibilities

| **Role**                      | **Duty**                                                                                                                         |
|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Field supervisor (A. Coleman) | Schedules visits, stops and battery jobs. Books no battery work that breaks the contract rules in Section 7. Closes work orders  |
| Field technicians             | Do the tasks, record readings as found and as left, report anything out of limits the same day                                   |
| Monitoring desk (N. Daniels)  | Monthly remote check, alarm follow-up. Gives Copper State’s duty desk 48 hours’ notice before a string comes off line            |
| Network engineer (A. Hunter)  | Decides on anything left out of limits. Approves changes to Appendix A. Putting a controller back to Table A-2 needs no approval |

#### 5 Safety

- **Two people for any work on a battery string**, the AC compartment, or an energized bus. One person alone may change filters, look, and read or set the controller. On a cabinet stop, nothing else.

- Batteries cannot be switched off. A 48 V string floats above 50 V DC and can put several thousand amps into a fault. Take off rings, watches and metal badges. Never lay a tool on a battery.

- At battery terminals wear safety glasses with a face shield and 1000 V rated gloves, and use insulated tools. If NFPA 70E or the equipment label asks for more, wear more.

- Open the string disconnect before loosening any connection. Take off the middle block-to-block jumper first, then work outward.

- The AC terminals stay live with every module pulled. Lock out the feeder breaker and prove dead before opening the AC compartment. Wait 5 minutes after pulling a module before touching it inside.

- **Polarity.** The 48 V plants are positive ground. Oatman is 24 V and negative ground. Check with a meter before connecting a load bank or the battery cart.

- Open cabinet doors for 5 minutes before work. Never block a cabinet vent.

- Two people or a cart to lift: CFT-155 is 106 lb, NG12-125 is 101 lb, CFT-100 is 71 lb.

- Keep baking soda solution and eye wash at the work area. Acid gloves and apron for a cracked or leaking block.

- **Battery more than 10 °C hotter than the air around it, on float, with no recent discharge: possible thermal runaway.** Call the desk, open the string disconnect, stand clear and find out why. One person may open the disconnect for this. Go no further alone.

- Tell the monitoring desk before and after every visit and test.

#### 6 Tools and test equipment

Measuring equipment must be in calibration. Write the asset number on the field sheet. The shop items are not on the truck. Load them the day before.

| **Asset**       | **Item**                                    | **Used for task** | **Cal due** | **Kept**       |
|-----------------|---------------------------------------------|-------------------|-------------|----------------|
| TE-014          | Battery conductance tester                  | 6                 | 11/30/2026  | Truck 2        |
| TE-018 / TE-019 | Digital multimeter                          | 5, 12, 13, 17, 21 | 10/31/2026  | Truck 2 / Shop |
| TE-025          | DC clamp meter                              | 15, 21            | 10/31/2026  | Truck 2        |
| TE-027          | Contact thermometer                         | 5, 14, 21         | 10/31/2026  | Truck 2        |
| TE-022          | Insulated torque wrench, 20 to 150 in-lb    | 7                 | 01/31/2027  | Truck 2        |
| TE-017          | DC load bank, 5 to 100 A                    | 21                | 02/28/2027  | Shop           |
| TE-021          | Micro-ohmmeter                              | 7                 | 02/28/2027  | Shop           |
| TE-026          | Infrared camera                             | 18                | 03/31/2027  | Shop           |
| CART-1          | Temporary battery cart, 48 V, 100 A breaker | 21 at LAV and GLB | n/a         | Shop           |

Five items run out of calibration in the middle of the fall round. Send them out in September.

Carry: door filters 4800-FLT, three spare surge protector cartridges, terminal grease, vacuum, lockout kit. The same fan tray, NXP-FT2, fits all 14 plants.

#### 7 Maintenance schedule

Intervals: M = monthly, remote. C = cabinet stop, one person. S = semiannual, two people, in April or May and again in October or November. **A = annual, with the spring visit** (not the fall as in MS-03, because the generator load bank fills the fall day).

A task may run up to 30 days late without an engineer’s approval. **That allowance does not apply to door filters (task 2), fan tray and string replacement (tasks 10 and 22), or the longest test gap in Table A-4 (task 21).**

| **No.** | **Task**                                                                | **Interval**                                         | **Limit**                                                                                                                      | **If out of limit**                                                                                                            |
|---------|-------------------------------------------------------------------------|------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| 1       | Remote check: bus volts, battery temperature, load, string amps, alarms | M                                                    | Bus volts in the Table A-6 range for that battery temperature. Battery under 45 °C. Load not over Table A-1. No standing alarm | Work order the same day. Cabinet at 45 °C or more: change the filter first. Volts that do not move with temperature: do task 8 |
| 2       | Cabinet door filter                                                     | C and S                                              | New filter every time. **Never over 35 days from June 1 to the fall visit.** Never over 3 months the rest of the year          | Do not wash or turn. Missed stop: rebook inside the limit                                                                      |
| 3       | Cabinet look round and controller readings                              | C                                                    | No nests, leaks or swollen blocks. Fans turning. Surge flags green. Volts in Table A-6                                         | Do not touch the battery. Call the desk from site                                                                              |
| 4       | Walk round: cases, terminals, cabinet, rodents                          | S                                                    | No cracks, leaks, swelling, corrosion or nests. Knockouts plugged                                                              | Clean and plug. Corroded joint: 8.3. Cracked or leaking block: Section 9                                                       |
| 5       | Volts and negative terminal temperature, every block                    | S                                                    | CFT within 0.30 V of string average, NG12 within 0.25 V (Table A-8). Hottest to coolest 3 °C or less                           | Call A. Hunter. New CFT blocks may take 6 months to settle                                                                     |
| 6       | Conductance, every block                                                | S                                                    | At or above “test if below” in Table A-3                                                                                       | Read again. Still low: discharge test that string the same day. Below “failed”: Section 9                                      |
| 7       | Resistance, every battery joint                                         | A                                                    | Not more than 20 % above the average of like joints (Table A-8)                                                                | Open, clean, grease, remake: 8.3                                                                                               |
| 8       | Controller settings, clock, alarm log                                   | S, after a swap or reset, and at the July 2026 stops | All settings as Table A-2. Clock within 5 min. Log downloaded                                                                  | Set to Table A-2 before leaving                                                                                                |
| 9       | Fans and module grilles                                                 | S                                                    | All fans turning, no bearing noise. Grilles vacuumed                                                                           | Noisy or stopped: new fan tray. No compressed air with modules in                                                              |
| 10      | Replace fan tray                                                        | 5 yr cabinet, 8 yr indoors                           | Date in Table A-1                                                                                                              | Replace by age even if it runs well                                                                                            |
| 11      | Surge protector                                                         | S, and after lightning or its alarm                  | Green flag in every window                                                                                                     | Replace red cartridge                                                                                                          |
| 12      | AC input at the plant, under load                                       | A                                                    | 208 to 264 V                                                                                                                   | Call A. Hunter                                                                                                                 |
| 13      | Controller volts against meter at the bus                               | A                                                    | Within 0.26 V (48 V), 0.13 V (24 V)                                                                                            | Recalibrate, menu 5.2                                                                                                          |
| 14      | Temperature probe against contact thermometer                           | A. Check the strap at S                              | Within 2 °C on the same block. Strapped to the side of a middle block                                                          | Strap it back. Still out: replace probe                                                                                        |
| 15      | Module current sharing                                                  | A                                                    | Highest to lowest 3 A or less                                                                                                  | Call A. Hunter                                                                                                                 |
| 16      | Pull one module, then put it back                                       | A                                                    | The rest carry the load with no low voltage alarm. Module rejoins                                                              | Put it back at once. Call A. Hunter                                                                                            |
| 17      | Ripple at the bus, batteries connected                                  | A                                                    | 50 mV RMS or less                                                                                                              | Call A. Hunter                                                                                                                 |
| 18      | IR scan of bus, breakers and lugs at site load                          | A                                                    | Less than 10 °C above like connection                                                                                          | 10 to 30 °C: fix by next visit, 6 months at most. Over 30 °C: fix now                                                          |
| 19      | LVD self-test, menu 5.6                                                 | A                                                    | Pass. The load does not drop                                                                                                   | Call A. Hunter before leaving                                                                                                  |
| 20      | Force each alarm, menu 5.4                                              | A, and after any router or network change            | All 11 arrive at the desk as the right alarm                                                                                   | Fix before leaving                                                                                                             |
| 21      | Discharge test, one string per visit                                    | Table A-4                                            | Table A-4 percent, or Table A-7 minutes                                                                                        | 8.4 and Section 9                                                                                                              |
| 22      | Replace battery string                                                  | Table A-3                                            | Date in Table A-3, or a failed test, whichever is first                                                                        | Replace by age even if it tests good                                                                                           |

**The year**

| **When**                                       | **Who**  | **Where**                                               | **Work**                                                                   |
|------------------------------------------------|----------|---------------------------------------------------------|----------------------------------------------------------------------------|
| First week of each month                       | Desk     | All 14                                                  | Task 1                                                                     |
| January 1 to 14                                | 1 person | 7 cabinets                                              | Tasks 2 and 3                                                              |
| April 1 to 14                                  | 2 people | 7 cabinets                                              | All S and A tasks, one discharge test                                      |
| April 15 to May 31                             | 2 people | Shelters and HQ. ORD and TWR once the road opens        | All S and A tasks, one discharge test. No contract site test after June 14 |
| First half of June, July, August and September | 1 person | 7 cabinets, same order each round                       | Tasks 2 and 3                                                              |
| October 1 to 14                                | 2 people | 7 cabinets, same order again                            | All S tasks, one discharge test                                            |
| October 1 to November 30                       | 2 people | Shelters and HQ. ORD and TWR first, done by November 30 | All S tasks, one discharge test                                            |

That is two 2-person visits a year to every site and five 1-person stops a year to each cabinet. It does not count battery jobs, fan trays that fall due between visits, or collecting the battery cart the day after a test. Oatman is 2 h 15 each way, so a test day there runs about 9 hours before any generator work. The first one is fall 2027.

**Contract rules: South Mountain, White Tank, Mount Ord, Deer Valley, Queen Creek**

- **No string comes off line from June 15 to September 30.** Only an emergency repair or replacing a failed battery is excepted. Opening a joint or a discharge test counts as off line.

- Outside those dates, tell the desk in time for them to give Copper State 48 hours’ notice. No notice, no test.

- The batteries alone must carry these sites for 8 hours at normal load. The generator does not count. White Tank and Queen Creek need more than 80 % capacity to do it (Table A-4).

#### 8 Procedures

##### 8.1 Order of work on a two-person visit

1\. Call the desk. Do tasks 4, 5 and 6 first, with all strings on float.

2\. Do tasks 8, 13, 14, 16, 17, 19 and 20 before any string comes off line, or after it is back. Never while it is off.

3\. Pick the string to test. Use Table A-4, unless another string gave a confirmed low conductance today. Then test that one, and move the planned string to the next visit.

4\. Run the discharge test (8.4). One technician stays with the string and the load bank the whole time. The other does the remaining tasks or generator work.

5\. Do not run the MS-03 transfer test while a string is off line. Do it after the string is reconnected and bus volts are normal.

##### 8.2 Conductance (task 6)

1\. String on float, blocks between 15 and 40 °C. Use TE-014 and the same probe points every time, on the terminal and not the bolt head.

2\. Read every block. Compare with the two limits for that string in Table A-3.

3\. Below “test if below”: clean the probe points and read again. Write down both. If it is still low, discharge test the string today. If that cannot be done, test it within 3 months, before June 15 at a contract site and before mid-December at ORD and TWR.

4\. Below “failed below” on the second reading: the block has failed. Go to Section 9.

##### 8.3 Open and remake a battery joint (task 7)

1\. Only open a joint that reads more than 20 % high or is corroded. Do not re-torque good joints.

2\. Open the string disconnect. Confirm 0 A with the clamp meter.

3\. Take the joint apart, clean both faces, grease, and remake.

4\. Torque: **CFT blocks 85 in-lb. NG12 blocks (ORD, TWR, GLB) 71 in-lb, never over 80.** The NG12 insert is brass. At 100 in-lb it turned in the lid at Gila Bend and the block was scrap (WO 24-0187).

5\. Measure the joint again and record it. Close the disconnect. Confirm string volts are back in the Table A-6 range.

##### 8.4 Discharge test (task 21)

We use the 3 hour rate at every site. It is the longest run that fits the day. The load bank carries the test current for every battery we own.

1\. Call the desk. Confirm: 48 hours’ notice given (contract sites), no battery-on-discharge alarm in the last 72 hours, no storm expected. At a site with a generator, confirm it is in AUTO.

2\. At Laveen or Gila Bend, connect the battery cart first (8.5).

3\. Write down the battery temperature. Use the middle reading of the block temperatures. Below 10 °C, or above 40 °C (35 °C at ORD, TWR and GLB), do not test. Find the minutes to pass in Table A-7.

4\. Open the string disconnect. Confirm 0 A in the string and normal bus volts.

5\. Check polarity. Connect the load bank to the battery side of the disconnect. The second technician checks lugs and polarity.

6\. Set the current in Table A-4. Confirm it with the clamp meter. Start the stopwatch.

7\. Read string volts and every block at 0, 30, 60, 90 and 120 minutes, then every 10 minutes. Once the string is below 45.0 V (22.5 V at Oatman), keep reading until it ends.

8\. Stop at the first of these: **string at 43.2 V (21.6 V at Oatman), any block below 10.0 V, or 180 minutes.** Write down the minutes and which one it was.

9\. Compare with Table A-7. If it reached 180 minutes it has passed.

10\. Disconnect the load bank. Close the string disconnect. Read string amps straight away and again at 30 minutes, and bus volts.

11\. Leave the string on charge for at least 12 hours before any other string in that plant comes off. That means one string per visit. The desk checks string amps and bus volts the next morning.

##### 8.5 Battery cart at Laveen and Gila Bend

These sites have one string. Laveen went down for 22 minutes in 2024 when the utility blipped with its only string on the load bank (WO 24-0432).

1\. Charge the cart at the shop until the morning you leave. Check all four blocks with TE-014: at or above 840 S.

2\. On site, cart breaker open. Check polarity. Read cart volts and bus volts. **Connect only if they are within 1 V.** A cart that has stood off charge can read more than 1 V low. If so, call A. Hunter, who may have you lower the float (menu 2.1) to close the gap.

3\. Connect the leads, then close the cart breaker. If you lowered the float, set it back to Table A-2. Confirm no alarm, then open the site string.

4\. After the test, reconnect the site string and leave the cart connected overnight.

5\. Two people collect the cart the next day, after the string has had at least 12 hours on charge and bus volts are in the Table A-6 range. Open the cart breaker before taking off the leads.

6\. There is one cart. Do not book Laveen and Gila Bend on the same day or on days in a row.

##### 8.6 After a controller swap or reset (task 8)

1\. Every setting goes back to factory: 54.00 V or 27.00 V, compensation off, auto boost on. Buckeye ran that way from February to July 2024 (WO 24-0061, 24-0265).

2\. Enter all 12 settings for the site from Table A-2. The second technician, or the desk by phone, reads them back.

3\. Set the clock. Wait 10 minutes. Confirm bus volts against Table A-6 at the battery temperature shown.

4\. Force the alarms (task 20).

##### 8.7 After a string or block is replaced (task 22)

1\. First-time torque: CFT 100 in-lb, NG12 71 in-lb. Replace all blocks in a string together. One block alone may be swapped only up to the date in Table A-3. It does not change the age of the string.

2\. Write the install date on the string. Send used blocks for lead-acid recycling.

3\. Take the conductance baseline about 90 days later, or at the first two-person visit after that. Send the string average to A. Hunter. Until then use 1,050 S for CFT-100, 1,500 S for CFT-155 and 900 S for NG12-125.

4\. A. Hunter updates Appendix A with the new dates and limits.

#### 9 Out-of-limit findings

Fix it on the visit if parts and time allow, and record the as-found and as-left readings. If it stays out of limits, call the network engineer before leaving site and open a work order with a due date. A site whose battery may not carry its load is an outage risk. Tell the monitoring desk so they can post it.

| **Finding**                                                  | **Do this**                                                                                                                                                           |
|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Discharge test below the minimum in Table A-4                | Order the string the same day. Lead time is about 5 weeks. At a contract site, tell Customer Accounts as well                                                         |
| Discharge test at or above the minimum but below 90 %        | Leave in service. Test that string every year from now on                                                                                                             |
| Conductance below “failed”, or a cracked or leaking block    | Swap the block only if the Table A-3 date has not passed. After that, replace the string. Tell A. Hunter before leaving. She decides whether the string stays on line |
| A failed battery at a contract site, June 15 to September 30 | Replace it. The contract allows this. Tell the desk first                                                                                                             |
| Battery high temperature alarm, cabinet                      | Change the filter the same day, then check the fans. All ten of these alarms since 2023 were a blocked filter                                                         |
| Plant lug or breaker over 10 °C                              | Torque to the value marked on the breaker or lug. The battery torques do not apply                                                                                    |

#### 10 Records

Complete one field sheet (Appendix B) for each visit and each stop. File it within 3 working days in the site book on the shared drive under Power, named SITE_MS-07_YYYY-MM-DD. Keep battery readings for the life of the string and all sheets for at least 7 years. Warranty claims need them.

The field supervisor reviews intervals against work orders each January. At the same review the desk pulls each site’s 12-month average load and battery temperature, and A. Hunter checks them against Appendix A. A change in temperature can move a replacement date by years.

#### Appendix A Site data and settings

Dates and status are as of July 1, 2026. **PAST DUE** = past its date on July 1. Loads and temperatures are 12-month averages pulled 06/10/2026. Table A-5 is the buying list.

**Table A-1 Plants, loads and fan trays**

| **Site** | **Name**                 | **Plant, modules** | **Load, A** | **Call A. Hunter if load over, A** | **Avg battery temp, °C** | **Batteries**  | **8 h contract** | **Fan tray fitted** | **Fan tray replace by** | **July 1 status**  | **Fit it**                     |
|----------|--------------------------|--------------------|-------------|------------------------------------|--------------------------|----------------|------------------|---------------------|-------------------------|--------------------|--------------------------------|
| SMT      | South Mountain           | NXP-4800, 4        | 38          | 44.6                               | 24                       | 3 x 4 CFT-155  | Yes              | 03/16/2021          | 03/16/2029              | OK                 | Fall 2028 visit                |
| WTK      | White Tank               | NXP-4800, 3        | 31.6        | 31.6                               | 29                       | 2 x 4 CFT-155  | Yes              | 08/14/2018 \*       | 08/14/2026              | **Due 08/14/2026** | Own trip. See A-5              |
| ORD      | Mount Ord                | NXP-4800, 3        | 21          | 23.6                               | 22                       | 2 x 4 NG12-125 | Yes              | 09/24/2019 \*       | 09/24/2027              | OK                 | Spring 2027 visit              |
| TWR      | Towers Mountain          | NXP-4800, 2        | 17.4        | –                                  | 23                       | 2 x 4 NG12-125 | –                | 06/08/2022 \*       | 06/08/2030              | OK                 | Spring 2030 visit              |
| SHB      | Shaw Butte               | NXP-4800, 3        | 26.2        | –                                  | 25                       | 2 x 4 CFT-155  | –                | 10/03/2018 \*       | 10/03/2026              | **Due 10/03/2026** | Fall 2026 visit, on Oct 1 or 2 |
| OAT      | Oatman Mountain          | NXP-2400, 3        | 9.1         | –                                  | 28                       | 2 x 2 CFT-100  | –                | 10/25/2016 \*       | 10/25/2024              | **PAST DUE**       | With new batteries             |
| HQ       | Shop / network core room | NXP-4800, 3        | 29.5        | –                                  | 24                       | 2 x 4 CFT-155  | –                | 02/14/2023          | 02/14/2031              | OK                 | Fall 2030 visit                |
| DVL      | Deer Valley              | NXP-4800, 3        | 22          | 29.7                               | 33                       | 2 x 4 CFT-155  | Yes              | 04/20/2022 \*       | 04/20/2027              | OK                 | With new batteries             |
| QCK      | Queen Creek              | NXP-4800, 3        | 20.5        | 20.6                               | 34                       | 2 x 4 CFT-100  | Yes              | 10/11/2023          | 10/11/2028              | OK                 | Fall 2028 visit, by Oct 11     |
| TOL      | Tolleson                 | NXP-4800, 2        | 14.8        | –                                  | 35                       | 2 x 4 CFT-100  | –                | 08/19/2025          | 08/19/2030              | OK                 | Spring 2030 visit              |
| LAV      | Laveen                   | NXP-4800, 2        | 8.2         | –                                  | 34                       | 1 x 4 CFT-100  | –                | 03/06/2024 \*       | 03/06/2029              | OK                 | Fall 2028 visit                |
| BKY      | Buckeye                  | NXP-4800, 2        | 18.9        | –                                  | 35                       | 2 x 4 CFT-155  | –                | 05/18/2021 \*       | 05/18/2026              | **PAST DUE**       | With new batteries             |
| GLB      | Gila Bend                | NXP-4800, 2        | 7.6         | –                                  | 35                       | 1 x 4 NG12-125 | –                | 09/13/2022 \*       | 09/13/2027              | OK                 | With new battery, 03/2027      |
| CGR      | Casa Grande              | NXP-4800, 2        | 13.3        | –                                  | 32                       | 2 x 4 CFT-100  | –                | 08/10/2021 \*       | 08/10/2026              | **Due 08/10/2026** | With new string A              |

\* Original tray, dated from when the plant went into service. The load limit is the most the batteries can carry for 8 hours at the minimum capacity in Table A-4. White Tank is at its limit and Queen Creek is 0.1 A under, so neither can take more load on the present batteries without a new figure.

#### Appendix A (continued)

**Table A-2 Controller settings, SC-3**

Enter these exactly. The float figure is what the controller needs at 25 °C, which is its fixed reference. It differs from the figure printed in the Nordhaven manual because that manual works from 20 °C.

| **Site** | **Battery** | **2.1 Float at 25 °C, V** | **2.2 Comp slope, mV/°C** | **2.3 Comp upper, V** | **2.4 Comp lower, V** | **2.6 Auto boost** | **3.1 High volts, V** | **3.2 On discharge, V** | **3.3 Low volts, V** | **3.4 LVD open, V** | **3.5 LVD reconnect, V** | **3.7 Batt high temp** | **3.8 Probe fail** |
|----------|-------------|---------------------------|---------------------------|-----------------------|-----------------------|--------------------|-----------------------|-------------------------|----------------------|---------------------|--------------------------|------------------------|--------------------|
| SMT      | CFT-155     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| WTK      | CFT-155     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| ORD      | NG12-125    | **53.64**                 | **72**                    | **55.20**             | **52.08**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| TWR      | NG12-125    | **53.64**                 | **72**                    | **55.20**             | **52.08**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| SHB      | CFT-155     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| OAT      | CFT-100     | **27.24**                 | **40**                    | **27.96**             | **26.40**             | Off                | 28.5                  | 25.0                    | 23.0                 | 21.6                | 25.0                     | 45 °C                  | On                 |
| HQ       | CFT-155     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| DVL      | CFT-155     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| QCK      | CFT-100     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| TOL      | CFT-100     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| LAV      | CFT-100     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| BKY      | CFT-155     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| GLB      | NG12-125    | **53.64**                 | **72**                    | **55.20**             | **52.08**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |
| CGR      | CFT-100     | **54.48**                 | **79**                    | **55.92**             | **52.80**             | Off                | 57.0                  | 50.0                    | 46.0                 | 43.2                | 50.0                     | 45 °C                  | On                 |

Shaded rows differ from the rest: Oatman is the 24 V plant, and Mount Ord, Towers and Gila Bend have the gel battery. The slope takes voltage down as the battery warms. Setting is the same for every string at a site. Menus 2.5 and 3.6 are not in our copy of the plant manual. Write down what they read at the first visit and leave them alone.

#### Appendix A (continued)

**Table A-3 Battery strings: replacement and conductance**

| **Site** | **String** | **Blocks**   | **Installed** | **Life, years** | **Replace by** | **Order by** | **July 1 status**       | **One-block swap until** | **Baseline, S** | **Test if below, S** | **Failed below, S** | **Torque, in-lb, new / remake** |
|----------|------------|--------------|---------------|-----------------|----------------|--------------|-------------------------|--------------------------|-----------------|----------------------|---------------------|---------------------------------|
| SMT      | A          | 4 x CFT-155  | 03/16/2021    | 10              | 03/16/2031     | 02/09/2031   | OK                      | Passed                   | 1,520           | 1,216                | 1,064               | 100 / 85                        |
| SMT      | B          | 4 x CFT-155  | 03/16/2021    | 10              | 03/16/2031     | 02/09/2031   | OK                      | Passed                   | 1,495           | 1,196                | 1,047               | 100 / 85                        |
| SMT      | C          | 4 x CFT-155  | 03/16/2021    | 10              | 03/16/2031     | 02/09/2031   | OK                      | Passed                   | 1,510           | 1,208                | 1,057               | 100 / 85                        |
| WTK      | A          | 4 x CFT-155  | 05/12/2020    | 7               | 05/12/2027     | 04/07/2027   | OK                      | Passed                   | 1,480           | 1,184                | 1,036               | 100 / 85                        |

… (the rest is in the original file)
