# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OSPWA\_2026-03\_Pre-Bid\_Security\_Criteria\_Outline.docx

[Open the file](output/OSPWA_2026-03_Pre-Bid_Security_Criteria_Outline.docx) · Word document, 59 KB

**Site Security Improvements, OSPWA Project No. 2026-03**

Otter Slough Public Water Authority (OSPWA). Issued at the pre-bid meeting, October 29, 2026.

[TABLE]

This outline is part of the Bidding Documents. It says what the finished system must do and how that will be tested. Equipment and layout are yours to propose. Site plans SP-1 and SP-2, handed out separately, show where things are. Schedules A and B, at the back, say what each opening and view must have.

**Questions.** Write to bids@ridgeanddelta.example by 5:00 pm, Thursday, November 5, 2026. Cite the criterion number, such as 2.1, or the schedule ID, such as PL-05. Answers come by addendum only, the last by November 12. Nothing said at the meeting or on the walk changes this document.

#### What is being bid

1.  **Bid items.** Price the Base Bid and each alternate separately. OSPWA will accept alternates in numerical order only.

| **Bid item**    | **Site**                 | **Card openings** | **Switch-only openings** | **Views** | **Duress buttons** | **SCADA signals** |
|-----------------|--------------------------|-------------------|--------------------------|-----------|--------------------|-------------------|
| **BASE BID**    | PL Treatment Plant       | 10                | 6                        | 8         | 0                  | 3                 |
|                 | OF Business Office       | 4                 | 0                        | 4         | 4                  | 0                 |
| **ALTERNATE 1** | BS Booster Station       | 2                 | 1                        | 1         | 0                  | 2                 |
|                 | W5 Well 5                | 1                 | 2                        | 1         | 0                  | 2                 |
| **ALTERNATE 2** | T1 Elevated Tank 1       | 0                 | 3                        | 1         | 0                  | 1                 |
|                 | T2 Ground Storage Tank 2 | 0                 | 4                        | 1         | 0                  | 1                 |
| **All**         | **Six sites**            | **17**            | **16**                   | **16**    | **4**              | **9**             |

2.  **One system.** An alternate that is awarded runs on the same software, the same credentials and the same alarm list as the Base Bid sites.

3.  **Room for the rest.** The Base Bid system must be able to take on all six sites later (17 card openings, 16 switch-only openings, 16 views) with nothing installed under the Base Bid replaced or upgraded. Equipment and licenses for an alternate's sites are priced in that alternate.

4.  **Complete price.** Each price covers everything needed to meet these criteria at its sites, including power circuits, conduit, trenching, poles, locks, door hardware and patching, except what Section 10 gives to others.

5.  **Not in the project.** Gates PL-G2 and T1-G1. Install nothing on either one.

6.  **Site conditions.** From field checks on October 1 and 2, 2026. Signal is the better of two carriers at the likely panel location. Confirm what you rely on.

| **Site**                                | **Power for security**                                                                                     | **Communications, LTE signal**                        | **Night lighting**                                      | **Other**                                                          |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|---------------------------------------------------------|--------------------------------------------------------------------|
| **PL 2140 County Road 333**             | Panel LP-1, filter room: 5 spare 20A/1P. 150 kW diesel generator, about 10 s transfer, carries whole plant | OSPWA fiber, 100/100 Mbps. −84 dBm                    | Pole lights at shop and front. West and north yard dark | Gas chlorine in use                                                |
| **OF 118 Cobb Street, Lake City**       | Panel A, back hall: 3 spare 20A/1P. No standby                                                             | OSPWA cable, 200/10 Mbps. −79 dBm                     | Street light in front, one wall pack at rear            | Existing alarm: 1 keypad, 3 contacts, 2 motion detectors           |
| **BS CR 505 at Hwy 18**                 | Panel in BS-02: 2 spare 20A/1P. Receptacle for portable generator only                                     | No wireline. −88 dBm                                  | Dusk-to-dawn wall pack                                  | None                                                               |
| **W5 CR 516**                           | Panel in well house: 2 spare 20A/1P. No standby                                                            | No wireline. −97 dBm                                  | None                                                    | 0.4 mi off pavement. Lane floods; park on the road if wet          |
| **T1 Cobb Street Extension, Lake City** | Panel on OSPWA pedestal: 1 spare 20A/1P. No standby for OSPWA                                              | No wireline for OSPWA. −81 dBm                        | Street light at gate                                    | 250,000 gal, multi-leg. Two wireless carriers on tank and at grade |
| **T2 CR 445**                           | None. Nearest pole about 1,900 ft                                                                          | SCADA radio only, not available to security. −101 dBm | None                                                    | 500,000 gal welded steel, 32 ft sidewall                           |

#### Doors, hatches and gates

7.  **Free exit.** No one may ever need a card, a code, a key, a button or electricity to get out of a room or building. The inside lever or exit device must open the door in one motion at all times, with power on or off.

8.  **Power failure.** Every reader door stays locked from outside when power fails.

9.  **Card openings.** The 17 openings marked Card or Card + PIN in Schedule A open from outside only to an authorized card, except as 2.5, 2.13 and Section 3 allow. PL-02, PL-06 and PL-07 need a card and a PIN every time. Each use or refusal is logged with the cardholder, opening and time.

10. **Forced and held.** Every card opening reports when it is forced (opened from outside without an authorized card, use of a key included) and when it is still open after 60 seconds. A person leaving must not set off a forced alarm. The main gate count is in 3.2.

11. **Key override.** Every reader door keeps a key override. OSPWA furnishes the cylinders. Confirm the type with OSPWA before ordering hardware, and fit the cylinders to it.

12. **Deadbolts.** PL-01, OF-01, OF-02, BS-01 and W5-01 have separate deadbolts. As finished, a deadbolt must not keep an authorized card out or keep anyone in. Any change to the hardware is in your price.

13. **Chlorine rooms, PL-06 and PL-07.** Both doors keep their exit devices and outward swing. No security equipment goes inside either room: no sensor, exit switch, sounder or wiring. A part built into the door or frame must have nothing exposed on the room side. These doors must still meet 2.1 and 2.4. Equipment outside them must withstand chlorine.

14. **Switch-only openings.** The 16 openings marked Switch only keep their present locks and get a position switch. Add no reader or electric lock.

15. **Overhead doors, PL-04 and PL-11.** These alarm only between 6:00 pm and 6:00 am. One left open at 6:00 pm alarms then.

16. **Hatches and ladder guards.** PL-H1, PL-H2, W5-H1, T1-L1, T1-H1, T1-VV, T2-L1, T2-H1 and T2-VV are armed at all times, whether or not the rest of the site is.

17. **Timed bypass.** An operator can bypass any one hatch or ladder guard for a set time from the app or a keypad. The operator's name and the times are logged, the rest stay armed, and the point re-arms by itself. If it is still open then, it alarms. Wireless carrier crews at T1-L1 call the standby operator, who sets the bypass.

18. **Other switch-only openings.** PL-09, PL-10, BS-G1, W5-G1 and T2-G1 alarm when opened while the site is armed. An operator arriving at any site must be able to disarm it by app or keypad before opening the gate, so that a routine visit raises no alarm.

19. **Public entry, OF-01.** Unlocked 8:00 am to 4:30 pm, Monday to Friday, but only after an office staff member or operator has used a card at the office that day. Until then, and at all other times, it stays locked. OSPWA can change the schedule itself.

20. **Attachment to tanks and hatches.** No holes through any tank, hatch cover or hatch curb. No welding or drilling on Tank 1, its legs, ladder or ladder guard (coating warranty runs through October 2031). Use clamps or bonded mounts only.

21. **Finished-water hatches, PL-H1, PL-H2, T1-H1 and T2-H1.** Anything that touches the hatch must be certified to NSF/ANSI/CAN 61. The gasket must seal as well after the work as before it.

#### Main gate, PL-G1

22. **Motorize or replace.** Motorize the existing 20 ft by 7 ft cantilever slide gate if you find it sound. If not, replace the leaf. Judge it on the walk: your price covers whichever it needs.

23. **Closed unless in use.** The gate stays closed except while a vehicle passes, and closes by itself. It reports held open if it has not closed within 60 seconds after the last vehicle clears it. Plan on 30 cycles a day.

24. **Safe closing.** The finished gate meets UL 325 and ASTM F2200. It must not close on a person or on any part of a 40 ft truck.

25. **Room to wait.** The gate is 45 ft from the edge of the road and the longest truck is 40 ft. A driver in a truck cab or a pickup must be able to reach the reader and the call station without getting out, with the whole vehicle off the road.

26. **Call station.** A driver can talk with the operator on the lab phone or the standby cell phone. The operator can open the gate from either one.

27. **Vehicles going out.** The gate opens by itself for a vehicle leaving. It must not be possible to trigger this from outside the fence.

28. **Fire department.** Provide a key switch outside the gate that opens it. The fire department will give the key standard.

29. **By hand.** With the gate operator dead or the power off, one person can open the gate by hand without tools. Nobody outside the fence can use the release without a key.

#### Video

30. **Views, not cameras.** Provide the 16 views in Schedule B. Arrows on SP-1 and SP-2 show direction only. You choose how many cameras each view takes and where they mount.

31. **What the picture must do.** The recorded picture must meet both columns below across the full scene width in Schedule B, day and night. Densities for the last four follow IEC 62676-4:2014, rounded.

| **Purpose**    | **Someone looking at the recording can**               | **Least pixels per foot** |
|----------------|--------------------------------------------------------|---------------------------|
| **Read plate** | read every character of the plate                      | 100                       |
| **Identify**   | say who it was, even a stranger, with the face visible | 76                        |
| **Recognize**  | tell whether it is one of OSPWA's people               | 38                        |
| **Observe**    | see what people are doing                              | 19                        |
| **Detect**     | see that someone is there                              | 8                         |

32. **Plates at the gate, PL-V1.** Arkansas passenger vehicles carry a plate on the rear only. The view must read the plate on every vehicle coming in, whichever end it is on, with headlights on and at up to 15 mph.

33. **Night.** All views at all six sites must work without the new yard lights in 10.1. Infrared is acceptable.

34. **Retention.** Keep at least 45 days of video from every view at every site, at the quality required in 4.2.

35. **Recording.** Record around the clock at PL and OF. Motion or event recording is acceptable at BS, W5, T1 and T2.

36. **Where it is kept.** Record on equipment OSPWA owns. An off-site copy is not required.

37. **No audio.** No device records or listens to sound at any site. The gate call station carries live voice only.

38. **Where cameras may not be.** None in, or looking into, the break area, restroom or lab.

39. **Remote viewing.** An operator away from the site can see live and recorded video from every awarded site on a phone, and can save a clip that plays on an ordinary computer.

#### Alarms

40. **Monitoring.** A UL-listed central station monitors every awarded site.

41. **Silent duress buttons at OF: four.** Pay counter 1, pay counter 2, the drive-up window, and the office manager's desk in the back office. Each goes from the central station straight to dispatch with no call-back. Nothing sounds or lights at the office.

42. **All other alarms.** The standby operator gets the alarm first, with a picture. The central station then works down OSPWA's call list.

43. **Time to the phone.** An alarm reaches the operator's phone within 60 seconds of the event at every site. A video clip or snapshot comes with it at PL and OF, and within 2 minutes of the event at BS, W5, T1 and T2.

44. **Which picture.** Schedule A names the view to send for each opening. For an interior motion alarm send PL-V3 at PL and OF-V1 at OF.

45. **Interior motion detection.** Two areas only: the office interior (OF), and the plant lab and control room (PL). The last person leaving arms the area and the first one back disarms it, by app or keypad, under that person's name.

46. **Trouble.** Loss of power, low battery, tamper and loss of communication report from every awarded site to the operator and the central station.

47. **Loss of communication.** Reported within 5 minutes at PL and OF, and within 30 minutes at BS, W5, T1 and T2.

#### Power and communications

48. **Doors and alarms: 24 hours.** At PL, OF, BS, W5 and T1, doors and alarms run at least 24 hours on battery with utility power off. This includes the gate reader and call station, and everything the alarms need to report out, OSPWA's modem or fiber equipment included. The plant generator does not count toward the 24 hours. The gate motor does not need battery; see 3.8.

49. **Video: 4 hours.** At the same five sites, cameras and recorders run at least 4 hours on battery.

50. **Tank 2: 5 days.** There is no utility power. All security equipment at T2, camera included, runs on its own solar panel and battery and carries on for 5 days without sun.

51. **Connections.** At PL and OF use OSPWA's internet service, which OSPWA pays for. At BS, W5, T1 and T2 furnish cellular service and show its monthly cost by site.

#### Signals to SCADA

52. **Nine signals.** Furnish these contacts. Each is priced with its site. OF has none.

[TABLE]

53. **Contacts.** Isolated dry contacts, closed when normal and open on alarm or loss of power. SCADA supplies 24 VDC. Hold each change at least 5 seconds.

54. **Kept apart.** No network connection of any kind between security and SCADA. Use separate switches, and a separate firewall port at the plant. Put nothing on the SCADA workstation and no security traffic on the SCADA radios. At T2, take no power from the SCADA solar panel or battery.

55. **Where your work stops.** Run the pair to the SCADA terminal strip, label it and stop. Bayou Ridge Controls lands the wires and programs SCADA at no charge to you. Give 10 working days' notice for each site.

56. **Back-up only.** These signals do not replace any alarm in Section 5.

#### Cardholders, credentials and data

57. **Size.** At least 100 cardholders. About 30 are expected at the start. Furnish 50 cards or fobs.

58. **Credentials.** Encrypted cards or fobs that consumer key-copying machines cannot copy. Readers must not accept a card on its serial number alone.

59. **Who goes where.** Operators: every card opening. Office staff and board members: the office and PL-01. Contractors and vendors: only the openings and hours they are given, on a card that stops working on a set date. OSPWA can change any of this itself.

60. **Canceled cards.** A canceled card stops working at every connected site within 15 minutes.

61. **If a site loses its connection.** Its doors keep working from the last card list and keep their own log. The log uploads when the connection returns.

62. **Control and ownership.** OSPWA holds the top administrator login and owns the data. Every user has a separate login.

63. **Changing service companies.** OSPWA can move monitoring or service to another company without replacing equipment. Hold back no code, key or license needed to do so.

64. **Prohibited equipment.** Nothing furnished may be covered by the prohibition in 2 CFR 200.216 (Advertisement item 8(c)).

#### Working at the sites

65. **Hours.** Plant: 7:00 am to 5:00 pm, Monday to Friday. Office: 7:30 am to 5:00 pm, Monday to Friday, with noisy work after 4:30 pm or by arrangement. BS, W5, T1 and T2: plant hours.

66. **Operator present.** Work on the outside of the chlorine rooms (PL-06, PL-07), work at any hatch, and all work at T1 and T2 is done only with an operator present. Give 2 working days' notice.

67. **Plant in service.** The plant stays in service throughout.

68. **Existing office alarm.** It stays live until OSPWA accepts the new one. OSPWA has paid for it through June 30, 2027. Remove it only when OSPWA tells you to in writing.

#### Work by others

69. **Do not price these.** They are being done outside this contract.

| **Work**                                            | **By**                                    | **What it means for your bid**                                  |
|-----------------------------------------------------|-------------------------------------------|-----------------------------------------------------------------|
| **Lock cylinders and rekeying**                     | OSPWA                                     | Fit the cylinders OSPWA furnishes (2.5)                         |
| **Plant fence repair**                              | OSPWA crew                                | None. Gate PL-G1 is yours                                       |
| **Internet at OF, fiber at PL**                     | OSPWA                                     | Use them. Cellular at the other four sites is yours (6.4)       |
| **New yard lights at PL and W5, solar light at T2** | Electric cooperative, by mid-January 2027 | Do not rely on them (4.4). Power for T2 security is yours (6.3) |
| **Landing SCADA wires, SCADA programming**          | Bayou Ridge Controls                      | Stop at the terminal strip (7.4)                                |
| **Fire department key standard**                    | Fire department                           | The key switch is yours (3.7)                                   |
| **Site plans SP-1 and SP-2**                        | Webb Civil & Water                        | Separate handout. Shop drawings are yours                       |

#### Testing and acceptance

70. **Every point.** OSPWA watches a test of every reader, switch, button, view and signal. Nothing is accepted on a sample. Anything that fails is fixed and tested again.

| **Test**                 | **How it is shown**                                                                                                                                                                                           | **Criteria**            |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| **Card openings**        | At each: good card, refused card, PIN where required, forced, held, key. Then with power off: locked outside, opens freely inside                                                                             | 2.1 to 2.6              |
| **Chlorine rooms**       | Both rooms checked for equipment inside; both exit devices worked                                                                                                                                             | 2.7                     |
| **Switch-only openings** | Each opened when it should alarm and when it should not. Each hatch and guard also bypassed, left to re-arm, and left open past the set time                                                                  | 2.8 to 2.12             |
| **Public entry**         | Schedule reached with no staff card used: stays locked. Staff card used: unlocks. 4:30 pm: locks                                                                                                              | 2.13                    |
| **Tanks and hatches**    | Mounts and gasket seals inspected                                                                                                                                                                             | 2.14, 2.15              |
| **Main gate**            | Card and call from a pickup and from a 40 ft truck, exit, key switch, obstruction, hand opening                                                                                                               | 3.1 to 3.8              |
| **Views**                | Each view recorded by day and by night with new yard lights off or masked. Pixels counted on a target of known width at the scene. A person walks through; at PL-V1, vehicles with front and with rear plates | 4.2 to 4.4, 4.6         |
| **Phone**                | Live and recorded video from each site opened off site; clip saved                                                                                                                                            | 4.10                    |
| **Duress**               | Each button, with dispatch told beforehand                                                                                                                                                                    | 5.2                     |
| **Alarms and motion**    | Each alarm timed to the phone, and its picture timed. Central station record checked                                                                                                                          | 5.1, 5.3 to 5.6         |
| **Trouble**              | Power, battery and tamper at each site. Connection cut at each site and timed                                                                                                                                 | 5.7, 5.8                |
| **Battery**              | Full run at each site with power to security off: 24 hours doors and alarms, 4 hours video. At T2, 5 days with the solar panel disconnected                                                                   | 6.1 to 6.3              |
| **SCADA**                | Each signal, with Bayou Ridge Controls watching the SCADA side                                                                                                                                                | 7.1 to 7.3              |
| **Cards**                | Card canceled and timed at each connected site. One site taken off line, used, then reconnected                                                                                                               | 8.2 to 8.5              |
| **Cameras and storage**  | Locations, absence of microphones and OSPWA-owned recording inspected. Retention is proved under 11.4                                                                                                         | 4.5, 4.7 to 4.9         |
| **Whole system**         | OSPWA logs in as top administrator, finds every awarded site on one alarm list, and changes a card's access and the OF-01 schedule itself. Capacity for all six sites and 100 cardholders shown               | 1.2, 1.3, 8.1, 8.3, 8.6 |

71. **Substantial completion.** Every test in 11.1 has been passed at every awarded site. It is due within 120 calendar days of Notice to Proceed.

72. **30-day run.** The system then runs 30 days in a row without a major fault. A major fault starts the 30 days again. A major fault is any of these: a card opening that will not secure or will not open; a duress button or hatch that does not report; a site that cannot report alarms; a view that is not recording; or loss of the software to all users.

73. **Proving 45 days.** The 30-day run is shorter than the retention period. At its end, show from storage used that 45 days will fit. On day 46 or later, show video from the oldest day at every site. If it falls short, correct it under warranty.

74. **Final acceptance.** OSPWA accepts the work in writing when the 30-day run is complete and everything due at closeout in 13.1 has been received.

#### Warranty and service

75. **Warranty.** Two years, parts and labor, starting at final acceptance.

76. **Response.** Answer by phone within 4 hours. Be on site the next business day, or the same day, weekends and holidays included, if the main gate, PL-02, PL-06 or PL-07 will not secure or will not open.

77. **Five-year recurring costs.** Show monitoring, software, cellular and service for each site for each of five years, separate from the installation prices. Year 1 starts at final acceptance; costs before then belong in the installation price. Charge nothing for warranty work in years 1 and 2.

#### What you owe, and when

78. **Deliverables.** The Advertisement governs what is due with the bid. Its items 6, 7 and 8 (licenses, bonds and funding conditions) apply to the Base Bid and both alternates.

[TABLE]

Schedule A. Openings

In the order of the walk. Existing conditions are as found October 1 and 2, 2026. Card and Card + PIN: 2.3. Switch only: 2.8. Alarms report as in Section 5. "Nearest" means no view covers the opening, so send the nearest one.

[TABLE]

Doors are shown in feet and inches (3-0 x 7-0 is 3 ft by 7 ft); overhead doors and gates in feet; hatches in inches. HM: hollow metal. FRP: fiberglass reinforced plastic. SS: stainless steel. LH, RH, RHR: door handing.

Schedule B. Views

In the order of the walk. Scene width is measured where the person or vehicle will be. Pixels across is scene width times the least pixels per foot in 4.2. All views are kept 45 days (4.5). One view may take more than one camera (4.1).

[TABLE]
