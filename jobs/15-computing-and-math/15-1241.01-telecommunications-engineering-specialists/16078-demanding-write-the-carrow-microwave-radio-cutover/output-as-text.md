# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carrow\_location\_card.pdf

[Open the file](output/Carrow_location_card.pdf) · PDF, 35 KB

```
CARROW PHONES AND COMPUTERS
Look at the top right corner of any desk phone screen.
NO TRIANGLE: all is normal
Phones, scale tickets, email, internet, cameras and
dispatch all work. Do nothing.
10:42 AM
SMALL TRIANGLE: we are on backup
10:42 AM
Works: phones, scale tickets, bulk weigher.
Only 4 calls at a time. The fifth caller gets a fast busy.
Stops: email, internet, cameras, dispatch program.
Dispatch: use the dispatch tablet.
1 Keep working.
2 Call the Help Desk, 712-555-0120. Say "Carrow is on backup."
3 Phones go quiet for 2 to 3 minutes when backup starts and when it
ends. Wait. They come back by themselves.
PHONES DEAD FOR MORE THAN 5 MINUTES
Go to the south window with a cell phone. It is the only good spot.
Call the Help Desk, 712-555-0120.
DO NOT UNPLUG ANYTHING
Do not unplug, switch off or restart anything in the network cabinet.
Do not move the cable coil on the wall beside it.
Do not unplug a desk phone. On backup it may not start again.
EMERGENCY: dial 911 from any phone. Say:
"Carrow Elevator, 31874 Osage Avenue, Carrow, Ida County."
Say it every time, triangle or no triangle. Send someone to the gate on Osage.
Fast busy or dead phone? Use a cell phone at the south window.
HELP DESK, day or night
712-555-0120
Dwight Watkins, cell
712-555-0174
Network Services, Boyer Ridge Cooperative. Card for MOP-2026-031, July 2026. In use from July 23, 2026.
```

## MOP-2026-031.docx

[Open the file](output/MOP-2026-031.docx) · Word document, 923 KB

**Dunmore to Carrow: install the 11 GHz radio, cut over, remove the 5.8 GHz radio**

[TABLE]

##### People

| **Name**                     | **Role on this job**                                                            | **Reach**                          |
|------------------------------|---------------------------------------------------------------------------------|------------------------------------|
| **Carol Esposito**           | Director of Network Services. Approves. Files with the FCC                      | 712-555-0118                       |
| **Author, Network Services** | Runs the job. Dunmore Tue and Wed, Carrow Mon morning and Thu                   | Help desk, 712-555-0120            |
| **Eric Weber**               | Bench. Carrow end, all days. Carrow on cutover night                            | 712-555-0151                       |
| **Anthony Olson**            | Phones and 911 table. Dunmore on cutover night                                  | Help desk, 712-555-0120            |
| **Dwight Watkins**           | Carrow location manager. Lockout, permits, go/no-go, tests                      | 712-555-0174                       |
| **Lars Drummond**            | Drummond Tower Service. Crew A (3) at Carrow, crew B (2) at Dunmore Tue July 21 | 712-555-0186                       |
| **Donald OBrien**            | EHS. Orientation Mon 07:00. In Des Moines Wed and Thu, phone on                 | 712-555-0139                       |
| **Cynthia Perry**            | Vice President, Grain. Train July 21 and 22                                     | cynthia.perry@boyerridgecoop.com   |
| **Vincent Yazzie**           | Telvera, radio maker                                                            | vincent.yazzie@telverawireless.com |
| **Help desk**                | Answered 24 hours                                                               | 712-555-0120                       |

##### Signatures

[TABLE]

#### Decisions and deviations

|        | **What I chose. Initial to approve**                                                                                                                      | **Reason**                                                                                                                                                                                            | **Initial** |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| **1**  | **Deviation from 5.1 (keep the old path 7 days).** The old Carrow dish comes down Thu July 23, 09:45, about 12 hours after cutover.                       | The engineer allows two dishes on the mast for 72 hours and no longer. Lars is gone until August 31. From Thursday the fallback is LTE.                                                               |             |
| **2**  | **Deviation from 3.2 (no window with a train on the siding), only if needed.** If the train is released but the cars are still there at 21:30 Wed, we go. | After release nobody needs the line for the train. The old dish must come down Thursday either way.                                                                                                   |             |
| **3**  | **The radios trade crates.** Orange (high) goes to Dunmore, blue (low) to Carrow.                                                                         | The license has Dunmore on 11305 MHz. The crates, Telvera's settings and its 2024 report have it backwards.                                                                                           |             |
| **4**  | **Power fixed at 17.5 dBm. Receive target −42.5 dBm, not −37.**                                                                                           | 56.0 dBm is the license limit and the dish adds 38.3 (total 55.8). The −37 assumed a 4 ft dish and 21 dBm. The radio is accurate to 1 dB either way. I read the license limit as the nominal setting. |             |
| **5**  | **Carrow is fed from the scale house:** outside route, 56 V DC and fiber in one cable, switch port Gi1/1/1.                                               | The distributor floor is a Class II, Division 1 dust area. By the MCC room the copper is 434 ft, limit 328.                                                                                           |             |
| **6**  | **No Cadweld, grinder or powder gun.** Bolted lugs and clamps at both sites.                                                                              | Grain headhouse, no new holes allowed, and the ground bar already has the studs.                                                                                                                      |             |
| **7**  | **The prestaged switch ports are rebuilt.** Test network only until cutover, then spanning tree on.                                                       | As built in June, plugging in the new radio beside the old one would loop both sites.                                                                                                                 |             |
| **8**  | **Last start of a backout 02:50.**                                                                                                                        | 04:00 less twice the 35 minutes it took in 2022.                                                                                                                                                      |             |
| **9**  | **Weather: above 45 mph forecast, one dish comes down, even if the legs stop during the train.** The Author may call it.                                  | Condition in the engineer's letter. We cannot waive it.                                                                                                                                               |             |
| **10** | **The old Dunmore dish comes down Thu afternoon.** It can wait if Lars runs late.                                                                         | Not in Lars's hours. No time limit on that tower.                                                                                                                                                     |             |

##### What I need from you

| **Today, Fri July 10** | **911.** Have Anthony add the Carrow backup address (10.99.8.2) to the 911 table now, job or no job. **Today, a 911 call from Carrow on LTE sends 1200 Elevator Road, Dunmore, to Crawford County.**           |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Today, Fri July 10** | **Tell Donald** that the old radio's power box on the distributor floor is ordinary equipment in a Division 1 area. I leave it on until Thursday for the train. If he wants it off sooner, Carrow runs on LTE. |
| **Mon July 13**        | **Check the license** in the FCC system against section 4. Our copy is not the official one.                                                                                                                   |
| **Mon July 13**        | **Release the people and the parts:** Author on the days shown on page 1, Eric at the bench July 14 to 17, the purchases in Appendix A.                                                                        |
| **Mon July 27**        | **File the notification of construction.** If we back out, file for more time before **August 14**: the license ends if the link is not built, and Lars is not free until August 31.                           |

**Approved:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Carol Esposito **Date:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1 Which pages are yours

| **Section**                                      | **When**                   | **Who**               | **Steps** | **Page**                                         |
|--------------------------------------------------|----------------------------|-----------------------|-----------|--------------------------------------------------|
| **1 Which pages are yours**                      |                            |                       |           | [3](#which-pages-are-yours)                      |
| **2 Prerequisites**                              | To Fri July 17             | All                   |           | [4](#prerequisites)                              |
| **3 Timeline and hold points**                   | July 10 to 31              | All                   |           | [5](#timeline-and-hold-points)                   |
| **4 Final settings, by device**                  |                            | Eric, Anthony         |           | [7](#final-settings-by-device)                   |
| **5 Rules on the roof and tower**                | July 20 to 23              | Crews                 |           | [8](#rules-on-the-roof-and-tower)                |
| **6 Bench preparation**                          | Tue July 14, Wed July 15   | Eric                  | 1-76      | [9](#bench-preparation)                          |
| **7 Scale house check, before the crew arrives** | Fri July 17                | Eric                  | 77-93     | [15](#scale-house-check-before-the-crew-arrives) |
| **8 Carrow: cable and grounding**                | Mon July 20                | Crew A, Eric          | 94-132    | [17](#carrow-cable-and-grounding)                |
| **9 Carrow: new dish and radio**                 | Tue July 21, 07:00         | Crew A, Eric          | 133-160   | [22](#carrow-new-dish-and-radio)                 |
| **10 Dunmore: cable, new dish and radio**        | Tue July 21, 07:00         | Crew B                | 161-184   | [24](#dunmore-cable-new-dish-and-radio)          |
| **11 Pointing**                                  | Tue July 21, 12:30         | Both crews, Eric      | 185-214   | [26](#pointing)                                  |
| **12 24-hour acceptance test**                   | Tue July 21 to Wed July 22 | Author, Eric          | 215-236   | [28](#hour-acceptance-test)                      |
| **13 Cutover night**                             | Wed July 22, 21:00         | Eric, Anthony, Dwight | 237-289   | [30](#cutover-night)                             |
| **14 Backout**                                   | If needed                  | Eric, Anthony, Lars   | 290-325   | [35](#backout)                                   |
| **15 Old radio out**                             | Thu July 23                | Crew A, Author        | 326-350   | [38](#old-radio-out)                             |
| **16 Close-out**                                 | July 23 to 31              | Author, Carol         | 351-361   | [40](#close-out)                                 |
| **Appendix A Parts to buy**                      | By Thu July 16             | Eric                  |           | [42](#appendix-a-parts-to-buy)                   |
| **Appendix B Where the numbers come from**       |                            | Carol                 |           | [43](#appendix-b-where-the-numbers-come-from)    |

##### How to use a step

- Do the steps in number order. Say the number on the phone, not the page.

- **Expect** is the value you should see. Where it says **Write**, put the reading on the line. It goes into the workbook on the line with the same step number, and the workbook says PASS or FAIL.

- **If not** tells you what to do. If there is no "If not", stop and call the Author through the help desk, 712-555-0120.

- **HOLD** steps have a black bar. Nobody goes past one until the person named says yes.

- Text in a gray block is typed exactly as printed, one line at a time.

(picture: Figure 1. The finished link)

**Figure 1. The finished link**

#### 2 Prerequisites

No work starts with a line open. The Author closes the list at Hold 1, Friday July 17, 14:00.

|         | **What must be true**                                                                                                                                                                                                                                        | **Owner** | **By**             | **Done** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|--------------------|----------|
| **P1**  | This MOP is signed by Carol Esposito and Dwight Watkins.                                                                                                                                                                                                     | Carol     | Mon July 13, 12:00 | ☐        |
| **P2**  | 911 table: **10.99.8.2/32** = **ERL-014**, Carrow elevator, entered and published. Two working days' notice, so ask on Fri July 10.                                                                                                                          | Anthony   | Wed July 15, 17:00 | ☐        |
| **P3**  | Files px11-3.6.5.tvi and px11-4.2.1.tvi with their .sig files are on both laptops. The load command is written on page 1 of section 6: our guide extract does not print it. Eric also gets Telvera's support phone number.                                   | Eric      | Mon July 13, 17:00 | ☐        |
| **P4**  | Parts in Appendix A are in cage B.                                                                                                                                                                                                                           | Eric      | Thu July 16, 12:00 | ☐        |
| **P5**  | Lars agrees in writing: no Cadweld, grinder or powder gun; cable first on Monday; new dish on Tuesday; both crews bring voltmeter, compass, inclinometer, torque wrenches and a 6 AWG crimper; crew A sits orientation; old Dunmore dish Thursday afternoon. | Author    | Tue July 14, 12:00 | ☐        |
| **P6**  | Both dish mounts fit. Carrow mast is 4 1/2 in. outside, the top of the 2 3/8 to 4 1/2 in. range. Dunmore northwest leg at 108 ft is in the same range, read off the tower maker's drawing.                                                                   | Author    | Tue July 14, 12:00 | ☐        |
| **P7**  | Eric, Anthony and the Author hold logins for both switches, the LTE router and both radios. Logins are not in this document.                                                                                                                                 | Author    | Wed July 15, 12:00 | ☐        |
| **P8**  | License frequencies, power and antenna checked in the FCC system against section 4.                                                                                                                                                                          | Carol     | Mon July 13, 17:00 | ☐        |
| **P9**  | Donald knows about the old power box on the distributor floor and agrees it stays on until Thu July 23.                                                                                                                                                      | Carol     | Mon July 13, 17:00 | ☐        |
| **P10** | Dwight confirms: legs locked Mon all day, Tue to 16:00, Thu all day. He is in the scale house Wed 21:00. He can log in to a dispatch PC and print a test ticket that night.                                                                                  | Dwight    | Thu July 16, 17:00 | ☐        |
| **P11** | Cynthia Perry and the dispatch desk know: phones and computers may stop for minutes on Wed July 22 from 22:00. Nothing changes for the train.                                                                                                                | Author    | Fri July 17, 12:00 | ☐        |
| **P12** | Help desk has the job dates, and the direct numbers of the Author and Anthony, and puts calls through at any hour.                                                                                                                                           | Author    | Fri July 17, 12:00 | ☐        |
| **P13** | Bench test passed (section 6).                                                                                                                                                                                                                               | Eric      | Wed July 15, 11:00 | ☐        |
| **P14** | Scale house check passed (section 7).                                                                                                                                                                                                                        | Eric      | Fri July 17, 14:00 | ☐        |
| **P15** | License copy and the engineer's letter are in the scale house for the crew.                                                                                                                                                                                  | Eric      | Fri July 17, 14:00 | ☐        |

#### 3 Timeline and hold points

(picture: Figure 2. The week on site)

**Figure 2. The week on site**

| **Day**         | **Time**    | **What**                                                                     | **Steps**      |
|-----------------|-------------|------------------------------------------------------------------------------|----------------|
| **Fri July 10** | 12:00       | MOP to Carol. 911 entry asked for                                            |                |
| **Mon July 13** | 12:00       | MOP signed. Software files and license check by 17:00                        | P1, P3, P8, P9 |
| **Tue July 14** | 08:00-16:00 | Bench: crates, cable, switch, software, settings. Bench link starts at 16:00 |                |
| **Wed July 15** | 08:00-11:00 | Read bench run, pack. 911 entry live by 17:00                                | 1-76           |
| **Thu July 16** | 12:00       | Parts in cage B                                                              | P4, P10        |
| **Fri July 17** | 10:00-14:00 | Scale house check at Carrow                                                  | 77-93          |
|                 | 14:00       | **HOLD 1** Ready for the crew                                                | 93             |
| **Mon July 20** | 07:00-08:30 | Orientation. Legs locked all day                                             |                |
|                 | 08:45       | **HOLD 2** Crew may go up                                                    | 98             |
|                 | 09:15-14:45 | Pull the cable, mast to cabinet (30 min lunch inside)                        |                |
|                 | 14:45-17:00 | Grounds and cabinet. Out by 17:00                                            | 94-132         |
| **Tue July 21** | 07:15       | **HOLD 3** Forecast. Second dish may land                                    | 137            |
|                 | 07:30-12:00 | Carrow: dish lands about 08:45, then radio                                   | 133-160        |
|                 | 07:00-12:00 | Dunmore: crew B, dish, radio, cable                                          | 161-184        |
|                 | 12:30-15:30 | Pointing, a man at each dish                                                 | 185-214        |
|                 | 15:30       | **HOLD 4** Roof empty by 15:45. Legs run 16:00. Train placed 18:00           | 214            |
|                 | 17:00       | 24-hour test starts. Last possible start 21:00                               | 224            |
| **Wed July 22** | all day     | Crew A on standby on the ground, for weather only. Train released by 17:00   |                |
|                 | 17:30       | **HOLD 5** Radio passed                                                      | 236            |
|                 | 21:30       | **HOLD 6** Go or no-go                                                       | 248            |
|                 | 22:00       | Window opens. Cutover, tests, LTE backup test                                | 237-289        |
|                 | 23:30       | **HOLD 7** Stay or go back                                                   | 284            |
| **Thu July 23** | 02:50       | Last start of a backout. Full service by 04:00                               | 290-325        |
|                 | 07:00       | Legs locked all day. Overnight check. Card at 08:30                          |                |
|                 | 09:30       | **HOLD 8** Old radio may come out                                            | 333            |
|                 | 09:45-12:30 | Carrow: old dish and radio down                                              |                |
|                 | 13:00-15:30 | Dunmore: old dish and radio down                                             | 326-350        |
|                 | 16:30       | Switch clean-up                                                              | 351            |
| **Fri July 24** | 06:00       | Legs run again. 08:00 as-built record                                        |                |
| **Mon July 27** | 12:00       | Carol files with the FCC                                                     |                |
| **Thu July 30** | 10:00       | Seven-day check. Old parts released                                          |                |
| **Fri July 31** | 17:00       | MOP closed                                                                   | 351-361        |

#### 4 Final settings, by device

These are the settings when the job is closed. The steps give you the same lines at the moment you need them. Type only what the step says: the Carrow networks stay off the new ports until cutover. Router CAR-RTR-LTE is not changed. VLAN 199 is already on the core. **No BPDU filter and no portfast on either new radio port.**

| **Radio**                 | **Dunmore, DUN-PX11**              | **Carrow, CAR-PX11**                |
|---------------------------|------------------------------------|-------------------------------------|
| **Model, label, serial**  | PX11-H, orange, T611H-20388        | PX11-L, blue, T611L-20417           |
| **Software**              | 4.2.1                              | 4.2.1                               |
| **Transmits / receives**  | 11305.000 / 10815.000 MHz          | 10815.000 / 11305.000 MHz           |
| **Power, EIRP**           | fixed 17.5 dBm, 55.8 dBm           | fixed 17.5 dBm, 55.8 dBm            |
| **Dish**                  | HP3-11, H3-88213, vertical, 108 ft | HP3-11, H3-88219, vertical, 188 ft  |
| **True / compass / tilt** | 326.9 / 325.1 / −0.1 degrees       | 146.9 / 145.1 / 0.0 degrees         |
| **Receive level**         | −42.5 dBm (−45.5 to −39.5)         | −42.5 dBm (−45.5 to −39.5)          |
| **Power feed**            | INJ-90 on Cat 6A to P1             | PS-120 at 56.0 V DC on hybrid cable |
| **Switch port**           | DUN-CORE-01 Gi1/0/22               | CAR-ACC-01 Gi1/1/1, SFP-LX, to P2   |

##### Radios

[TABLE]

Power, ATPC and l2cp-stp are typed because 4.2.1 starts from other defaults than 3.8. The Carrow port is p2, not p1. Leave none of them out.

##### Switch DUN-CORE-01

[TABLE]

##### Switch CAR-ACC-01

[TABLE]

#### 5 Rules on the roof and tower

From EHS-CAR-07, the engineer's letter 25-0419 and this job. Nobody at Network Services can waive them.

| **Legs**            | Nobody on the headhouse roof or inside the headhouse while any bucket leg can run. Dwight locks and tags. Each person adds his own lock. **Roof closed: Tue July 21, 15:45 to Thu July 23, 07:00.** |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Orientation**     | 90 minutes, Mon July 20, 07:00. Good for 12 months. The crew's 2024 orientation has expired.                                                                                                        |
| **Sign in**         | At the scale house, in and out, every day.                                                                                                                                                          |
| **Permits**         | Lars asks Dwight each morning. Mon: roof access, lockout. Tue and Thu: roof access, lockout, crane and lift. Not transferable. There is no hot work on this job.                                    |
| **Wind and storm**  | No climbing above 25 mph sustained or 30 mph gusts, within 30 minutes of thunder, or after dark. Dunmore the same.                                                                                  |
| **Ladder**          | Contractors use the outside ladder with the cable climbing device. The manlift is for employees only. 100 percent tie-off above 4 ft.                                                               |
| **Dust areas**      | Within 5 ft of either leg vent and of the roof hatch: nothing electrical from this job, no phones, no battery tools. Same for the whole inside of the headhouse.                                    |
| **Sparks**          | No Cadweld, torch, grinder or powder gun. Lugs are crimped and bolted. Standoffs are clamped.                                                                                                       |
| **Mast**            | Two dishes for 72 hours at most, from landing. Forecast gusts 45 mph or less all that time. No hoist, rope, banner or person tied to it. No new holes in the mast or the ring beam.                 |
| **Siding and lane** | Nothing and nobody on the rail siding. Tag line on the east side. Dwight closes the truck lane for overhead work.                                                                                   |
| **Radio**           | The new radios send about 0.06 watt. There is no keep-out distance. Standing in front of a dish stops the link, so do not do it after pointing.                                                     |
| **Emergency**       | Call 911. Say **"Carrow Elevator, 31874 Osage Avenue, Carrow, Ida County"**. Send someone to the gate on Osage. Muster at the flagpole at the scale house. EHS 712-555-0139.                        |

#### 6 Bench preparation

| **When**  | Tuesday July 14, 08:00 to 16:00, and Wednesday July 15, 08:00 to 11:00                                     |
|-----------|------------------------------------------------------------------------------------------------------------|
| **Where** | Dunmore warehouse cage B, then the table beside rack 2 in the Dunmore network room                         |
| **Who**   | Eric Weber, Author                                                                                         |
| **Bring** | Two laptops with console cables and iperf3, voltmeter, red-light fiber tester, the two software files, MOP |

Load command for the radio software, from prerequisite P3 (Eric, July 13): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

[TABLE]

#### 7 Scale house check, before the crew arrives

| **When**  | Friday July 17, 10:00 to 14:00                                         |
|-----------|------------------------------------------------------------------------|
| **Where** | Carrow scale house. Nobody goes to the roof or into the headhouse      |
| **Who**   | Eric Weber                                                             |
| **Bring** | Carrow load from the warehouse, laptop 2 with console cable, voltmeter |

The new ports are empty and the radio stays muted, so the scale and phones are not touched.

[TABLE]

#### 8 Carrow: cable and grounding

| **When**  | Monday July 20, 07:00 to 17:00                                                                                                                                 |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where** | Carrow roof, north face, tray, messenger wire and scale house                                                                                                  |
| **Who**   | Crew A (Lars Drummond and two climbers), Eric Weber, Author until 10:00, Donald OBrien, Dwight Watkins                                                         |
| **Bring** | Crew A: lug crimper with 6 AWG die, hand wire brush, torque wrenches, fiber scope, voltmeter, own locks. No welding, grinding or powder-tool kit comes on site |

No new dish goes up today. The 72-hour limit for two dishes on the mast starts when the new one lands, and it lands Tuesday.

(picture: Figure 4. Cable route at Carrow. Follow the red line)

**Figure 4. Cable route at Carrow. Follow the red line**

[TABLE]

#### 9 Carrow: new dish and radio

| **When**  | Tuesday July 21, 07:00 to 12:00. Legs start at 16:00                                        |
|-----------|---------------------------------------------------------------------------------------------|
| **Where** | Carrow roof and scale house                                                                 |
| **Who**   | Crew A, Eric Weber, Dwight Watkins                                                          |
| **Bring** | Two slings, tag line, inclinometer, compass, torque wrenches, voltmeter, 16 AWG jumper wire |

Figure 5 in section 8 shows where everything goes on the mast.

[TABLE]

#### 10 Dunmore: cable, new dish and radio

| **When**  | Tuesday July 21, 07:00 to 12:00                                                                                    |
|-----------|--------------------------------------------------------------------------------------------------------------------|
| **Where** | Dunmore office tower and network room                                                                              |
| **Who**   | Crew B (two climbers), Author                                                                                      |
| **Bring** | Crew B: compass, inclinometer, torque wrenches, voltmeter, RJ-45 crimper, cable tester, lug crimper with 6 AWG die |

The old dish at 96 ft carries Carrow until Wednesday night. Climb past it without touching the dish or its cable.

(picture: Figure 7. Dunmore cable, surge protectors and grounds)

**Figure 7. Dunmore cable, surge protectors and grounds**

[TABLE]

#### 11 Pointing

| **When**  | Tuesday July 21, 12:30 to 15:30. The roof is empty by 15:45                 |
|-----------|-----------------------------------------------------------------------------|
| **Where** | One man at each dish, Eric at the scale house, Author at Dunmore            |
| **Who**   | Lars (Carrow dish), Crew B (Dunmore dish), Eric Weber, Author               |
| **Bring** | At each dish: voltmeter, BNC test lead, torque wrenches, charged cell phone |

Keep one group call open between both dishes, Eric and the Author. The Author starts it at 12:25. **Target at both dishes: 1.44 V.** More volts is more signal. One turn of the rod is 0.3 degree sideways or 0.35 degree up and down.

| **RSSI volts**         | 1.60 | 1.51  | **1.44**  | 1.36  | 1.25 | 1.12 | 1.00 | 0.75 |
|------------------------|------|-------|-----------|-------|------|------|------|------|
| **Receive level, dBm** | −36  | −39.5 | **−42.5** | −45.5 | −50  | −55  | −60  | −70  |

Green is the pass range. 0.1 V is 4 dB.

[TABLE]

#### 12 24-hour acceptance test

| **When**  | Tuesday July 21, 16:00 to Wednesday July 22, 17:30                                |
|-----------|-----------------------------------------------------------------------------------|
| **Where** | Dunmore network room and Carrow scale house                                       |
| **Who**   | Author at Dunmore, Eric Weber at Carrow until 17:00 Tuesday                       |
| **Bring** | Laptop 1 at Dunmore, laptop 2 at Carrow, both on wall power with sleep turned off |

Only test traffic is on the new radio. Carrow and the train stay on the old one. Nobody climbs at Carrow from Tuesday 15:45 to Thursday 07:00.

[TABLE]

#### 13 Cutover night

| **When**  | Wednesday July 22, 21:00 to Thursday July 23, 00:30. The window is 22:00 to 04:00                                                               |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **Where** | Carrow scale house and Dunmore network room                                                                                                     |
| **Who**   | Eric Weber and Dwight Watkins at Carrow, Anthony Olson at Dunmore, Author on the phone                                                          |
| **Bring** | Eric: laptop 2, console cable, this section, Backout 2, the location card. Anthony: laptop 1, login to the call server, this section, Backout 2 |

**Last moment to start a backout: Thursday 02:50.** Carrow must be in full service by 04:00. No one climbs tonight.

Cell phones work only at the south window of the scale house, and the desk phones go quiet during the change. Dwight stands at the south window on an open call with Anthony and passes words to Eric at the cabinet.

| **Which networks are on which port**             | **Now (test)** | **After cutover**  | **If you back out** |
|--------------------------------------------------|----------------|--------------------|---------------------|
| **Old radio: Dunmore Gi1/0/21, Carrow Gi1/0/23** | 110, 120, 130  | **shut**           | 110, 120, 130       |
| **New radio: Dunmore Gi1/0/22, Carrow Gi1/1/1**  | 199 only       | 110, 120, 130, 199 | 199 only            |
| **LTE router: Carrow Gi1/0/22**                  | 110, 120, 130  | 110, 120, 130      | 110, 120, 130       |

110 is office computers, cameras and dispatch. 120 is phones. 130 is scale and bulk weigher. 199 is radio management and test.

[TABLE]

#### 14 Backout

**Backout 1** before the cutover: the new radio is not ready.

**Backout 2** during the cutover window, or any time until the old radio is switched off on Thursday at step 334.

**Backout 3** after the old Carrow dish is down.

##### Backout 1. Before the cutover

[TABLE]

##### Weather: a gust above 45 mph enters the forecast while both dishes are on the mast

[TABLE]

##### Backout 2. During the cutover window

[TABLE]

##### Backout 3. After the old Carrow dish is down

[TABLE]

#### 15 Old radio out

| **When**  | Thursday July 23, 07:00 to 16:30                                                                                                     |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Where** | Carrow roof, distributor floor and scale house, then Dunmore tower                                                                   |
| **Who**   | Crew A, Author, Dwight Watkins. Eric Weber from 12:00                                                                                |
| **Bring** | Own locks, slings, tag line, torque wrench, breaker lock for circuit 9. **No phones, tablets or battery tools inside the headhouse** |

[TABLE]

#### 16 Close-out

| **When**  | Thursday July 23, 16:30 to Friday July 31         |
|-----------|---------------------------------------------------|
| **Where** | Dunmore network room and office                   |
| **Who**   | Author, Eric Weber, Carol Esposito, Anthony Olson |
| **Bring** | Turn-up record                                    |

[TABLE]

#### Appendix A Parts to buy

Not on packing list PL-61873. Owner Eric Weber, in cage B by Thursday July 16, 12:00.

| **Qty** | **Part**                                    | **For**                                                                         |
|---------|---------------------------------------------|---------------------------------------------------------------------------------|
| 50 ft   | 6 AWG stranded copper, green, outdoor       | Ground leads at the mast and at 108 ft. The kit leads are 5 ft and do not reach |
| 4       | Two-hole lug, 6 AWG, 3/8 in., 1 in. centers | Bus bar end of the leads (one spare)                                            |
| 4       | Ring lug, 6 AWG, M6 (1/4 in.)               | Radio and SPD end of the leads (one spare)                                      |
| 20 ft   | 2-conductor 16 AWG outdoor cable            | SPD-D to radio, SPD-D to PS-120                                                 |
| 6       | Roof support block, weighted, no fasteners  | Cable across the roof where there is no steel to clamp                          |
| 1       | Breakaway swivel, 180 lb                    | Cable pull                                                                      |
| 250 ft  | 3/8 in. pull rope                           | Cable pull                                                                      |
| 2       | BNC plug to banana test lead                | Voltmeter on the RSSI connector, one per dish                                   |
| 1       | Red-light fiber tester with LC adaptor      | Cable check                                                                     |
| 1       | LC fiber cleaner                            | Every fiber plug                                                                |
| 2       | Cat 6A patch cord, shielded, 7 ft           | INJ-90 to switch, one spare                                                     |
| 1 set   | Breaker lock and tag                        | Circuit 9 on Thursday                                                           |
| 1       | Red electrical tape                         | Marking + on the DC pair                                                        |

#### Appendix B Where the numbers come from

| **Number**                  | **How it is made**                                                                                                                                                                            | **Source**                                   |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| **Frequencies**             | Dunmore 11305, Carrow 10815 MHz. PX11-H sends 11215 to 11700, so it can only be Dunmore                                                                                                       | License, guide 2                             |
| **Power 17.5 dBm**          | 56.0 − 38.3 = 17.7. Next 0.5 dB step down is 17.5. 17.5 + 38.3 = 55.8 dBm EIRP. "Fixed" is needed: "auto" sends up to 25 dBm                                                                  | License, guide 2.1, 5.1                      |
| **Receive level −42.5 dBm** | 17.5 + 38.3 + 38.3 − 136.4 − 0.2 = −42.5                                                                                                                                                      | License, path report                         |

… (the rest is in the original file)

## MOP-2026-031\_turnup\_record.xlsx

[Open the file](output/MOP-2026-031_turnup_record.xlsx) · Excel workbook, 35 KB

**Sheet: Summary**

| MOP-2026-031  Turn-up record |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Dunmore to Carrow 11 GHz radio. Work July 14 to 31, 2026. Goes with MOP-2026-031 Rev 1. The completed workbook is the as-built record. |   |   |   |   |   |   |
| Hold point | When | What it releases | PASS | FAIL | OPEN | Status |
| Hold 1 | Fri July 17, 14:00 | Ready for the crew | 0 | 0 | 39 | NOT READY: 39 open |
| Hold 2 | Mon July 20, 08:45 | Crew may go up | 0 | 0 | 4 | NOT READY: 4 open |
| Hold 3 | Tue July 21, 07:15 | Second dish may go on the mast | 0 | 0 | 15 | NOT READY: 15 open |
| Hold 4 | Tue July 21, 15:30 | Roof empty, dishes pointed | 0 | 0 | 35 | NOT READY: 35 open |
| Hold 5 | Wed July 22, 17:30 | Radio passed 24 hours | 0 | 0 | 21 | NOT READY: 21 open |
| Hold 6 | Wed July 22, 21:30 | Go or no-go | 0 | 0 | 13 | NOT READY: 13 open |
| Hold 7 | Wed July 22, 23:30, latest Thu 02:50 | Stay or go back | 0 | 0 | 31 | NOT READY: 31 open |
| Hold 8 | Thu July 23, 09:30 | Old radio may come out | 0 | 0 | 10 | NOT READY: 10 open |
| Close | Fri July 31 | Job closed | 0 | 0 | 23 | NOT READY: 23 open |
| All lines |   |   | 0 | 0 | 191 | IN WORK |
| 72-hour clock, two dishes on the Carrow mast |   |   |   |   |   |   |
| New dish landed |   | not yet |   |   |   |   |
| One dish must be off by |   | landing + 72 h |   |   |   |   |
| Old dish off the mast |   | not yet |   |   |   |   |
| Hours with both up |   | not yet |   |   |   |   |
| How to use it |   |   |   |   |   |   |
| Fill in the yellow cells on sheet Record. Nothing else needs typing. Sheets are locked without a password (Review, Unprotect Sheet). |   |   |   |   |   |   |
| A hold point is released only when its status here reads READY and the person named in the MOP says yes. |   |   |   |   |   |   |
| FAIL or a yellow result: follow "If not" at that step in the MOP. |   |   |   |   |   |   |
| If the job backs out, save the file as it is. Lines never reached stay OPEN. |   |   |   |   |   |   |
| Record accepted |   |   |   |   |   |   |
| Carol Esposito, Director of Network Services |   |   | Signature |   |   | Date |

**Sheet: Record**

| MOP-2026-031  Test and turn-up record.  Dunmore to Carrow, 11 GHz radio, WRRD 417 / WRRD 418 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type what you read in the yellow READING cell. The Result fills itself in. Step numbers are the ones in the procedure. Times: type 7/21/2026 08:45 (24-hour clock). Levels in dBm are negative: type the minus sign. |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Reading or test | Where, who | Target | Lowest pass | Highest pass | Unit | READING | Result | Read by | Date, time | Remarks | Needed for |
| Bench preparation.  Tuesday July 14, 08:00 to 16:00, and Wednesday July 15, 08:00 to 11:00 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Blue radio serial (goes to CARROW) | Dunmore warehouse, Eric | T611L-20417 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 3 | Orange radio serial (goes to DUNMORE) | Dunmore warehouse, Eric | T611H-20388 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 5 | Hybrid cable reel tag | Dunmore warehouse, Eric | HY-5521 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 7 | Reel: red light through fiber 1 | Dunmore, rack 2, Eric | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 8 | Reel: red light through fiber 2 | Dunmore, rack 2, Eric | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 9 | Reel: resistance between DC tails, far end open (type 999 for OL) | Dunmore, rack 2, Eric | 1 or more | 1 | no limit | Mohm |   | OPEN |   |   |   | Hold 1 |
| 10 | Reel: DC loop resistance, far end joined | Dunmore, rack 2, Eric | 6.7 | 6 | 7.5 | ohm |   | OPEN |   |   |   | Hold 1 |
| 12 | DUN-CORE-01 configuration copy saved | Dunmore, rack 2, Author | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 13 | CAR-ACC-01 configuration copy saved | Dunmore, rack 2, Author | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 14 | CAR-RTR-LTE configuration copy saved | Dunmore, rack 2, Author | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 17 | DUN-CORE-01 Gi1/0/22 allowed VLANs before cutover | Dunmore, rack 2, Author | 199 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 23 | Orange radio: hardware revision | Dunmore, rack 2, Eric | C | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 24 | File px11-3.6.5.tvi size | Dunmore, rack 2, Eric | 96731136 | 96731136 | 96731136 | bytes |   | OPEN |   |   |   | Hold 1 |
| 26 | SHA-256, px11-3.6.5 on orange radio: all 64 characters same as the .sig file | Dunmore, rack 2, Eric | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 28 | Orange radio: software after first load | Dunmore, rack 2, Eric | 3.6.5 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 29 | File px11-4.2.1.tvi size | Dunmore, rack 2, Eric | 118402048 | 118402048 | 118402048 | bytes |   | OPEN |   |   |   | Hold 1 |
| 31 | SHA-256, px11-4.2.1 on orange radio: all 64 characters same as the .sig file | Dunmore, rack 2, Eric | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 34 | Orange radio: final software | Dunmore, rack 2, Eric | 4.2.1 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 40 | PS-120 output at test jacks, bench | Dunmore, rack 2, Eric | 56 | 55.5 | 56.5 | V DC |   | OPEN |   |   |   | Hold 1 |
| 45 | Blue radio terminal voltage through full reel, bench | Dunmore, rack 2, Eric | 50.5 | 48 | 53.5 | V DC |   | OPEN |   |   |   | Hold 1 |
| 48 | Blue radio: hardware revision | Dunmore, rack 2, Eric | C | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 50 | SHA-256, px11-4.2.1 on blue radio: all 64 characters same as the .sig file | Dunmore, rack 2, Eric | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 53 | Blue radio: final software | Dunmore, rack 2, Eric | 4.2.1 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 58 | Number of 30 dB attenuators in the bench line | Dunmore, rack 2, Eric | 2 | 2 | 2 | pcs |   | OPEN |   |   |   | Hold 1 |
| 62 | Bench receive level, orange radio | Dunmore, rack 2, Eric | -44 | -48.5 | -39.5 | dBm |   | OPEN |   |   |   | Hold 1 |
| 63 | Bench receive level, blue radio | Dunmore, rack 2, Eric | -44 | -48.5 | -39.5 | dBm |   | OPEN |   |   |   | Hold 1 |
| 64 | Bench modulation, both radios | Dunmore, rack 2, Eric | 1024QAM | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 65 | Ping blue radio across bench link, replies of 5 | Dunmore, rack 2, Eric | 5 | 5 | 5 | of 5 |   | OPEN |   |   |   | Hold 1 |
| 66 | Ping time server from VLAN 199, replies of 5 | Dunmore, rack 2, Eric | 5 | 5 | 5 | of 5 |   | OPEN |   |   |   | Hold 1 |
| 67 | Bench run: start | Dunmore, rack 2, Eric | 2026-07-14 16:00 | 2026-07-14 08:00 | 2026-07-15 10:00 | time |   | OPEN |   |   |   | Hold 1 |
| 68 | Bench run overnight: errored seconds, both radios added | Dunmore, rack 2, Eric | 0 | 0 | 0 | s |   | OPEN |   |   |   | Hold 1 |
| 69 | Bench run: active alarms, both radios | Dunmore, rack 2, Eric | None | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 72a | Orange radio transmit frequency after restart | Dunmore, rack 2, Eric | 11305 | 11305 | 11305 | MHz |   | OPEN |   |   |   | Hold 1 |
| 72b | Blue radio transmit frequency after restart | Dunmore, rack 2, Eric | 10815 | 10815 | 10815 | MHz |   | OPEN |   |   |   | Hold 1 |
| Scale house check, before the crew arrives.  Friday July 17, 10:00 to 14:00 |   |   |   |   |   |   |   |   |   |   |   |   |
| 79 | CAR-ACC-01 Gi1/1/1 allowed VLANs before cutover | Scale house, Eric | 199 | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 82 | CAR-ACC-01 accepts the SFP in Gi1/1/1 | Scale house, Eric | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| 88 | CAR-ACC-01 Gi1/1/1 with radio on full reel, status | Scale house, Eric | connected | same as target | same as target |   |   | OPEN |   |   |   | Hold 1 |
| 90 | Ping blue radio over fiber, replies of 4 | Scale house, Eric | 4 | 4 | 4 | of 4 |   | OPEN |   |   |   | Hold 1 |
| 93 | HOLD 1: all prerequisites closed | Dunmore, Author | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 1 |
| Carrow: cable and grounding.  Monday July 20, 07:00 to 17:00 |   |   |   |   |   |   |   |   |   |   |   |   |
| 95 | Crew A members oriented today | Carrow scale house, Donald | 3 | 3 | 3 | people |   | OPEN |   |   |   | Hold 2 |
| 96 | Permits for July 20 in hand: roof access, lockout | Scale house, Lars | Yes | Yes | Yes |   |   | OPEN |   |   |   | Hold 2 |
| 98a | Monday 08:45: sustained wind | Carrow ground, Lars | 25 or less | 0 | 25 | mph |   | OPEN |   |   |   | Hold 2 |
| 98b | Monday 08:45: highest gust | Carrow ground, Lars | 30 or less | 0 | 30 | mph |   | OPEN |   |   |   | Hold 2 |
| 99 | Shortest distance, new part to roof hatch or leg vent | Carrow roof, Crew A | 5 or more | 5 | no limit | ft |   | OPEN |   |   |   | Hold 3 |
| 100 | Mast anchor bolts, torque (lowest of 4) | Carrow roof, Crew A | 90 | 88 | 92 | ft-lb |   | OPEN |   |   |   | Hold 3 |
| 102 | Dish center mark to top rim of old dish | Carrow roof, Crew A | 18.5 or more | 18.5 | no limit | in. |   | OPEN |   |   |   | Hold 3 |
| 106 | Cable past the roof edge box | Carrow roof, Crew A | 30 | 29 | 33 | ft |   | OPEN |   |   |   | Hold 3 |
| 115 | Cable clearance over truck lane | Carrow ground, Crew A | 16 or more | 16 | no limit | ft |   | OPEN |   |   |   | Hold 3 |
| 118 | Spare cable coiled in scale house | Scale house, Crew A | 60 | 50 | 70 | ft |   | OPEN |   |   |   | Hold 3 |
| 119 | Fibers lit at mast end after the pull | Scale house, Eric, Crew A | 2 | 2 | 2 | of 2 |   | OPEN |   |   |   | Hold 3 |
| 120 | DC loop resistance after the pull | Scale house, Eric | 6.7 | 6 | 8 | ohm |   | OPEN |   |   |   | Hold 3 |
| 123 | Mast ground leads bolted to bar | Carrow roof, Crew A | 2 | 2 | 2 | of 2 |   | OPEN |   |   |   | Hold 3 |
| 124 | Ground lead to ring, higher of the two | Carrow roof, Crew A | 0.5 or less | 0 | 0.5 | ohm |   | OPEN |   |   |   | Hold 3 |
| 126 | PS-120 output at test jacks, Carrow cabinet | Scale house, Eric | 56 | 55.5 | 56.5 | V DC |   | OPEN |   |   |   | Hold 3 |

… (144 more rows in the original file)

**Sheet: Targets**

| Where the target values come from |   |   |   |
|---|---|---|---|
| Live formulas. The Record sheet takes the receive level and RSSI limits and the 72 hours from here. |   |   |   |
| Item | Value | Unit | Source or check |
| RADIO PATH |   |   |   |
| License limit, EIRP | 56 | dBm | License, both call signs |
| Dish gain, each end (HP3-11) | 38.3 | dBi | License, guide 4.1 |
| Highest power allowed | 17.7 | dBm | Limit less gain |
| Transmit power set (0.5 dB steps) | 17.5 | dBm | Guide 2.1 |
| EIRP as set | 55.8 | dBm | Must not be above the limit |
| Path length | 14.3 | km | License |
| Middle frequency | 11.06 | GHz | Path report |
| Free-space loss | 136.432 | dB | Path report says 136.4 |
| Air absorption | 0.2 | dB | Path report |
| Receive level, target | -42.5 | dBm | Both ends |
| Tolerance | 3 | dB | Transmit power 1.0 plus level reading 2.0, guide 2.1 |
| Receive level, lowest pass | -45.5 | dBm |   |
| Receive level, highest pass | -39.5 | dBm |   |
| RSSI target | 1.44 | V DC | Guide 7: 1.50 V at -40, 1.25 V at -50 |
| RSSI, lowest pass | 1.36 | V DC |   |
| RSSI, highest pass | 1.51 | V DC |   |
| Fade margin, 256QAM | 25 | dB | Threshold -67.5 |
| Fade margin, 1024QAM | 18.5 | dB | Threshold -61.0 |
| Bench level, two 30 dB attenuators | -44 | dBm | Less about 1.5 dB in the cables |
| DC FEED AT CARROW |   |   |   |
| Supply setting | 56 | V DC | PS-120, range 47.0 to 56.0 |
| Cable, one way | 500 | ft | HYB-18-500, used whole |
| 18 AWG, cool (68 F) | 6.385 | ohm per 1000 ft | Wire table |
| 18 AWG, hot (167 F) | 7.95 | ohm per 1000 ft | NEC Chapter 9, Table 8 |
| Radio voltage, 42 W typical, cool | 50.7 | V DC | Guide 2.2 |
| Radio voltage, 65 W most, hot | 44.3 | V DC | Must stay above 42.0 (alarm) and 40.5 (restart) |
| Same at the factory setting 48.0 V, cool | 36.7 | V DC | Why the supply is turned up |
| TIMES AND BEARINGS |   |   |   |
| Backout time proven March 2022 | 35 | minutes | A. Okafor, July 2 |
| Last start of a backout | 02:50 |   | TEL-STD-014 3.3 |
| Two dishes on the Carrow mast, limit | 72 | hours | Letter 25-0419 |
| Carrow compass bearing | 145.1 | degrees | Declination 1.8 east |
| Dunmore compass bearing | 325.1 | degrees | Declination 1.8 east |
| Carrow cable run | 430 | ft | Survey SS-2026-08 |
