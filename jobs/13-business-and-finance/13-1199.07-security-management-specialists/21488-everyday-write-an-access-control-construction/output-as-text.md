# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 28 10 00 - Access Control.docx

[Open the file](output/28%2010%2000%20-%20Access%20Control.docx) · Word document, 57 KB

**SECTION 28 10 00**

**ACCESS CONTROL**

#### GENERAL

##### SUMMARY

1.  Section includes:

    1.  Extension of the Owner’s existing LenelS2 OnGuard access control system to the new building, with one access control panel, ACP‑1, in MDF 114. ACP‑1 serves 20 controlled openings and 5 monitored openings.

    2.  Card readers, card readers with keypad, door position contacts, magnetic locks, request-to-exit devices, desk release buttons and local sounders.

    3.  24 VDC power, control, cable and terminations for the electrified hardware furnished under Section 08 71 00.

    4.  Software licenses, cards, programming, acceptance testing, training and spare parts.

    5.  The operation of every controlled and monitored opening. See Articles 3.10, 3.11 and 3.12.

2.  Not in this Contract:

    1.  A new access control server or a second access control software package.

    2.  Readers, panels, wiring or OnGuard records of the Owner’s San Antonio laboratory or current Houston laboratory (OnGuard prefix HOU1).

    3.  The alarm system on the standards cabinet inside Controlled Standards 122, which is by the Owner’s vendor.

##### RELATED REQUIREMENTS

3.  Section 07 84 00 - Firestopping.

4.  Section 08 11 13 - Hollow Metal Doors and Frames.

5.  Section 08 36 13 - Sectional Doors.

6.  Section 08 42 26 - All-Glass Entrances.

7.  Section 08 71 00 - Door Hardware.

8.  Section 26 05 33 - Raceways and Boxes for Electrical Systems.

9.  Section 27 05 26 - Grounding and Bonding for Communications Systems.

10. Section 27 05 28 - Pathways for Communications Systems.

11. Section 27 15 00 - Communications Horizontal Cabling.

12. Section 27 51 23 - Intercommunications and Program Systems.

13. Section 28 20 00 - Video Surveillance.

14. Section 28 46 00 - Fire Detection and Alarm.

##### REFERENCES

15. 2021 International Building Code (IBC), with City of Houston amendments.

16. 2012 Texas Accessibility Standards (TAS).

17. IEC 60529, Degrees of Protection Provided by Enclosures (IP Code).

18. NFPA 70, National Electrical Code, 2023 edition.

19. NFPA 72, National Fire Alarm and Signaling Code, 2019 edition.

20. NFPA 80, Standard for Fire Doors and Other Opening Protectives, 2019 edition.

21. SIA OSDP, Open Supervised Device Protocol, version 2.2.

22. Texas Occupations Code, Chapter 1702, Private Security.

23. UL 294, Access Control System Units.

##### DEFINITIONS

24. ACP‑1: The complete access control panel on one wall field in MDF 114. It includes the controller, reader interface modules, input and output modules, power supplies, batteries and enclosures.

25. Controlled opening: An opening with a card reader and an electrically operated lock.

26. Monitored opening: An opening with a door position contact and no reader or electrically operated lock.

27. Exterior openings: 100A, 100B, 101A, 109A, 115A, 115B, 130B, 137B and 137C.

28. Reader side: The side an opening is approached from, shown as FROM on Sheet A-601 and in Article 3.12. The opposite side is the exit side.

29. Request-to-exit signal: The signal from a switch in the lock or exit device, or from the motion sensor or exit push button at 101A, that tells ACP‑1 a person is leaving from the exit side.

30. Forced-door alarm: The alarm when a controlled opening opens with no valid card, remote release or request-to-exit signal.

31. Held-door alarm: The alarm when a controlled opening stays open longer than its time in Article 3.12.

32. Opening alarm: The alarm when a monitored opening is open at a time its sequence in Article 3.11 does not allow.

33. Extended-access cardholder: A cardholder flagged in OnGuard for longer unlock and held-open times.

##### SYSTEM DESCRIPTION

34. ACP‑1 connects through the Owner’s LAN and WAN to the Owner’s OnGuard 8.2 server in San Antonio. That server is the only access control server and OnGuard is the only access control software.

35. ACP‑1 makes every card, PIN, schedule, interlock, release and sounder decision itself. Every sequence in Articles 3.10 and 3.11 runs without the server or the WAN, except commands entered in OnGuard.

36. Sheet TY-101 shows device locations and the system riser. Every opening is home run to ACP‑1. Device quantities are those on Sheet TY-101 and in Article 3.12.

##### OWNER-FURNISHED ITEMS AND INFORMATION

37. The Owner furnishes and installs:

    1.  OnGuard 8.2 server and software, with a current support agreement.

    2.  Two OnGuard client workstations with client licenses, one at Receiving 110 and one in San Antonio.

    3.  WAN service, LAN switch in the MDF 114 data rack, one switch port for ACP‑1, and the rack UPS. The rack UPS is for IT equipment only. Do not connect ACP‑1 to it.

    4.  SMTP mail relay for alarm messages.

38. The Owner gives the Installer the following after award:

    1.  IP address settings for ACP‑1 and a temporary OnGuard programming account.

    2.  Point name suffix list.

    3.  Card start number, facility code and Corporate 1000 ordering authorization.

    4.  Cardholder groups and the openings each may use, the extended-access cardholders, the holiday list and the on-call e-mail address.

##### SUBMITTALS

39. Submit the following under Section 01 33 00.

40. Action submittals:

    1.  Product data for each product in Part 2, with the selected model and options marked.

    2.  Shop drawings:

        1.  System riser and ACP‑1 wall elevation to scale, showing every enclosure inside the 8'-0" by 8'-0" backboard.

        2.  Point-to-point wiring diagram for each opening type in Article 3.11, with cable types, terminal numbers and end-of-line resistors.

        3.  Complete 101A lock circuit, from fused output to magnetic locks, with the fire alarm contact, motion sensor and exit push button. Show the 28 46 00 terminals.

        4.  101A header and glass rail details: magnetic locks, armature brackets, door position contacts and cable path.

        5.  Module and port assignment for every reader, input and output, with spare ports marked.

    3.  Calculations:

        1.  24 VDC and 12 VDC power supply loads, with every connected device and the spare capacity.

        2.  Battery capacity for each power supply.

        3.  Voltage drop for each lock circuit, using the routed cable length.

    4.  Programming schedule: one line per opening with point names, reader mode, time schedule, unlock time, held-door time, alarm, e-mail and interlock settings.

41. Informational submittals:

    1.  Installer’s Texas license and LenelS2 authorization and certifications in Article 1.08.

    2.  Acceptance test procedure and blank record forms.

42. Closeout submittals, under Section 01 77 00:

    1.  Operation and maintenance data under Section 01 78 23.

    2.  Record drawings and the as-programmed version of the programming schedule.

    3.  Signed acceptance test records.

    4.  Turnover items in Article 3.09.

##### QUALITY ASSURANCE

43. Installer qualifications:

    1.  Holds a current company license from the Texas Department of Public Safety, Private Security Program, under Texas Occupations Code, Chapter 1702, that covers electronic access control. Persons doing the work hold the individual license that chapter requires.

    2.  Is authorized by LenelS2 to sell, install and support OnGuard.

    3.  Assigns a lead technician with current LenelS2 certification on OnGuard and its controllers to the programming and acceptance testing.

44. Have 120 V wiring done by an electrician licensed in Texas.

45. Provide controllers, modules, readers, power supplies and magnetic locks listed to UL 294.

##### COORDINATION

46. Work is divided as follows. “28” in the table means this Section.

| **Item**                                                                                                    | **Furnished by**                                             | **Installed by**                 | **Wired by**                                                | **Powered by** |
|-------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|----------------------------------|-------------------------------------------------------------|----------------|
| Electrified locks, exit devices, electric strike and through-wire hinges                                    | 08 71 00                                                     | 08 71 00                         | 28: cable from ACP‑1 and terminations at the frame box      | 28, 24 VDC     |
| Magnetic locks and armature brackets at 101A                                                                | 28                                                           | 28                               | 28                                                          | 28, 24 VDC     |
| Readers, motion sensor, exit push button, local sounders                                                    | 28                                                           | 28                               | 28                                                          | 28, 12 VDC     |
| Door position contacts, all 25 openings, and desk release buttons                                           | 28                                                           | 28                               | 28                                                          | None           |
| Factory preparation of hollow metal frames for contacts, boxes and conduit stubs                            | 08 11 13                                                     | 08 11 13                         | None                                                        | None           |
| Overhead door operator and controls at 137B                                                                 | 08 36 13                                                     | 08 36 13                         | 08 36 13                                                    | Not by 28      |
| 3/4 inch conduit from each frame to above the ceiling, device boxes and sleeves                             | 26 05 33                                                     | 26 05 33                         | None                                                        | None           |
| J-hooks                                                                                                     | 27 05 28                                                     | 27 05 28                         | None                                                        | None           |
| Two 20 A, 120 V circuits, LP-1/22 and LP-1/24, Sheet E-201                                                  | Division 26, to the junction box at the top of the backboard | Division 26, to the junction box | 28, from the junction box to the power supplies             | Division 26    |
| ACP‑1 and backboard                                                                                         | 28                                                           | 28                               | 28                                                          | 28             |
| Ground bar at the backboard                                                                                 | 27 05 26                                                     | 27 05 26                         | 28: bonding conductor from ACP‑1 to the bar                 | None           |
| Cat 6 cable, data rack to ACP‑1                                                                             | 27 15 00                                                     | 27 15 00                         | 27 15 00; 28 connects it to the controller                  | None           |
| Access control cable                                                                                        | 28                                                           | 28                               | 28                                                          | None           |
| Fire alarm relay module at ACP‑1                                                                            | 28 46 00                                                     | 28 46 00                         | 28 46 00: fire alarm side. 28: contact to 101A lock circuit | 28 46 00       |
| Video intercom door stations at 109A and 137C, and master station in Receiving 110                          | 27 51 23                                                     | 27 51 23                         | 27 51 23                                                    | 27 51 23       |
| Release contacts for 109A and 137C, one each, dry, momentary, normally open, at the intercom master station | 27 51 23                                                     | 27 51 23                         | 28: cable from the contacts to ACP‑1 inputs                 | None           |
| Camera call-up from door alarms                                                                             | 28 20 00                                                     | 28 20 00                         | None, by software                                           | None           |

47. Coordinate with Section 08 11 13 before frames are fabricated. Give the fabricator the contact and magnet sizes so that frames and doors arrive prepared for them.

48. Coordinate with Section 08 42 26 before the 101A header and rails are fabricated. Give the fabricator the weight, fastening pattern and cable entry of the magnetic locks, armature brackets and contacts.

49. Coordinate with Section 08 71 00 so that its installer has checked mechanical operation before the opening is powered, and attends the first power-up of each hardware set.

50. Meet with the Owner before programming starts. Review the programming schedule and the sequences in Articles 3.10 and 3.11, and record the Owner’s information listed in Article 1.06.

##### WARRANTY

51. Warrant the work of this Section, parts and labor, for two years from Substantial Completion.

52. Respond on site during the warranty period as follows:

    1.  Exterior openings, 122A and ACP‑1: within 4 hours of the Owner’s call, at any hour, any day of the year.

    2.  All other openings and equipment: the next business day.

#### PRODUCTS

##### GENERAL

53. Where a basis of design is named, products of the other listed manufacturers are acceptable if they have the stated characteristics. Submit any other product under Section 01 25 00.

54. Where “No substitutions” is written, the Owner has directed the product to match its existing system.

##### SOFTWARE LICENSES

55. Software: LenelS2 OnGuard, matching the Owner’s version 8.2. No substitutions.

56. Provide 16 OnGuard reader licenses, one block, added to the Owner’s existing system before ACP‑1 goes online.

    1.  Basis: the Owner has 64 reader licenses. San Antonio uses 38 and the current Houston laboratory uses 14 and keeps them, which leaves 12. The new building uses 21 readers.

    2.  Do not furnish licenses for spare reader ports.

    3.  Do not reassign licenses in use at San Antonio or at the current Houston laboratory.

##### CONTROLLER AND MODULES

57. Manufacturer: LenelS2 or Mercury Security, open-architecture Mercury hardware supported natively by OnGuard 8.2. No substitutions. Do not furnish hardware whose firmware, programming or replacement parts are limited to one dealer.

58. Intelligent system controller: LenelS2 LNL-X3300 or Mercury Security LP2500.

    1.  Stores at least 50,000 events while offline and sends them to OnGuard on reconnection.

    2.  Stores the cardholders, PINs, schedules, holidays and logic for all sequences in this Section, with capacity for at least 10,000 cardholders.

    3.  Communicates with the server through an encrypted TLS connection.

    4.  Keeps time and memory through a loss of power.

59. Reader interface modules: LenelS2 LNL-1320 Series 3 or Mercury Security MR52 Series 3, two readers each, with OSDP Secure Channel on both reader ports.

    1.  Provide 13 modules, 26 reader ports. The 21 readers use 21 ports, one reader per port, and 5 ports are spare. This is the 20 percent spare capacity the Owner requires, rounded up to a whole port.

    2.  Connect both readers at 122A to the same module.

60. Input and output modules: LenelS2 LNL-1100 and LNL-1200 Series 3, or Mercury Security MR16IN and MR16OUT Series 3.

61. Inputs: four-state supervised, with end-of-line resistors at the device. Provide a separate input for each of the following:

    1.  Door position at each opening. At 101A wire the contacts of both leaves in series to one input, so that the opening reads open when either leaf is open.

    2.  Request-to-exit signal at each controlled opening.

    3.  Each desk release button, each intercom release contact and each local sounder key switch.

    4.  Loss of 120 V power, low battery and blown fuse at each power supply, and enclosure tamper at ACP‑1.

##### READERS

62. Manufacturer: HID Global, Signo series, to match the Owner’s San Antonio laboratory. No substitutions.

    1.  Card reader (CR): Signo 40.

    2.  Card reader with keypad (CK): Signo 40K.

63. Characteristics:

    1.  Reads the Owner’s HID Seos cards, 13.56 MHz, Corporate 1000 48-bit format.

    2.  Configured to read Seos cards only. 125 kHz, Bluetooth and mobile credentials are turned off in every reader before it is put in service.

    3.  OSDP over RS-485 with Secure Channel. Wiegand connections are not acceptable.

    4.  Surface mounted, with tamper detection reported to ACP‑1.

    5.  Rated IP65 to IEC 60529 and for minus 20 to 140 degrees F.

    6.  Visible and audible indication of card accepted and card refused.

##### CARDS

64. Furnish 150 HID Seos cards, 13.56 MHz, Corporate 1000 48-bit format, with no 125 kHz component. No substitutions.

65. Number the cards in sequence from the start number given by the Owner, continuing from the Owner’s last block. Print the card number on each card.

66. Furnish cards with plain white faces that accept printing. The Owner prints and issues the cards.

##### DOOR POSITION CONTACTS

67. Swinging doors and 101A: concealed magnetic contact, 3/4 inch diameter, closed when the door is closed, with a 1/2 inch minimum make gap in steel doors and frames.

    1.  Basis of design: George Risk Industries 180 series.

    2.  Other acceptable manufacturers: Magnasphere, Nascom.

68. Overhead door 137B: track- or floor-mounted magnetic contact in a cast aluminum housing, with a 2 inch minimum make gap and 24 inches minimum of armored cable.

    1.  Basis of design: George Risk Industries 4400 series.

    2.  Other acceptable manufacturers: Magnasphere, Nascom.

69. Rate the contacts at 137A, 137B and 137C for the unconditioned Dock, 25 to 105 degrees F.

##### MAGNETIC LOCKS

70. Basis of design: Securitron M62. Other acceptable manufacturers: Dynalock, Security Door Controls.

71. Characteristics:

    1.  1,200 lbf holding force, one lock for each leaf.

    2.  24 VDC, not more than 0.30 A each.

    3.  Unlocked when de-energized, with no residual magnetism that holds the leaf.

    4.  Header mounted on the interior side, with an armature bracket made for the top rail of an all-glass door. No drilling of glass.

##### REQUEST-TO-EXIT DEVICES AT 101A

72. Motion sensor (MS):

    1.  Basis of design: Bosch DS160 series. Other acceptable manufacturers: Honeywell, Optex.

    2.  Passive infrared, with an adjustable pattern that covers the approach to both leaves.

    3.  Two sets of contacts rated at least 1.0 A at 30 VDC, one for the lock circuit and one for ACP‑1. The contacts go to the unlock position on detection and on loss of sensor power.

73. Exit push button (PB):

    1.  Basis of design: Securitron EEB series. Other acceptable manufacturers: Alarm Controls, Dortronics.

    2.  Illuminated button with a plate marked “PUSH TO EXIT”.

    3.  Two sets of contacts rated at least 2.0 A at 30 VDC, one for the lock circuit and one for ACP‑1.

    4.  Timer in the button assembly that holds the lock circuit open for at least 30 seconds after each push, without a signal from ACP‑1.

##### DESK RELEASE BUTTONS

74. Basis of design: Securitron PB series. Other acceptable manufacturers: Alarm Controls, Dortronics.

75. Momentary, normally open push button, one for each door, engraved with the door number it releases.

##### LOCAL SOUNDERS

76. Basis of design: Detex EAX-2500 series. Other acceptable manufacturers: Alarm Lock, Designed Security.

77. Characteristics:

    1.  Surface mounted, at least 85 dBA at 10 feet.

    2.  Integral key switch for reset. Key all sounders alike and furnish six keys.

    3.  Started and silenced by an ACP‑1 output. Operation of the key switch reports to ACP‑1.

    4.  Powered from ACP‑1.

##### POWER SUPPLIES AND BATTERIES

78. Basis of design: Altronix eFlow series power supplies with ACM series fused distribution, in Altronix Trove enclosures. Other acceptable manufacturers: LifeSafety Power, Securitron.

79. Lock power supply, 24 VDC:

    1.  Rated at least 9.0 A continuous at 24 VDC, not counting battery charging current.

    2.  Basis: every lock energized at once, with the three exit devices at inrush, plus 25 percent:

| **Hardware set**          | **Locks** | **Current each, A**      | **Holding total, A** | **Maximum total, A** |
|---------------------------|-----------|--------------------------|----------------------|----------------------|
| HW-01, magnetic locks     | 2         | 0.30                     | 0.60                 | 0.60                 |
| HW-02, exit devices       | 3         | 0.15 holding, 1.0 inrush | 0.45                 | 3.00                 |
| HW-04, mortise locks      | 10        | 0.22                     | 2.20                 | 2.20                 |
| HW-05, mortise locks      | 3         | 0.22                     | 0.66                 | 0.66                 |
| HW-06, mortise locks      | 2         | 0.22                     | 0.44                 | 0.44                 |
| HW-07, electric strike    | 1         | 0.25                     | 0.25                 | 0.25                 |
| **Total**                 | **21**    |                          | **4.60**             | **7.15**             |
| **Total plus 25 percent** |           |                          | **5.75**             | **8.94**             |

3.  If approved hardware draws more than the table, increase the rating to keep the 25 percent.

4.  Individually fused output for each controlled opening, and one spare fused output for each spare reader port. Do not serve two openings from one fuse.

&nbsp;

80. Controller and reader power supply, 12 VDC: serves the controller, modules, readers, motion sensor and local sounders. Size it for all 26 reader ports in use plus 25 percent.

81. Standby batteries: sealed lead-acid, to run ACP‑1, every reader and every lock in normal operation for 4 hours after loss of 120 V power. The building has no generator.

    1.  Size the lock batteries for every lock at holding current, 4.60 A, for the full 4 hours.

    2.  Size the controller and reader batteries for all connected equipment at maximum published current for the full 4 hours.

    3.  Add 25 percent to each result for aging. The lock battery is at least 23 ampere-hours at 24 VDC.

    4.  Recharge from fully discharged within 24 hours.

82. Monitoring: contacts for loss of 120 V power, low battery and blown fuse. Set the loss-of-power contact to report without delay.

##### ENCLOSURES AND BACKBOARD

83. Backboard: 3/4 inch fire-retardant-treated plywood, 8'-0" wide by 8'-0" high, with the treatment stamp left visible.

84. Enclosures: steel, hinged, with keyed locks and tamper switches. Key all enclosures alike and furnish four keys.

##### CABLE

85. Basis of design: Belden. Other acceptable manufacturers: West Penn Wire, Windy City Wire.

86. Listed under NFPA 70 for use in plenums, Type CMP, CL2P or CL3P. The space above ceilings is a return air plenum throughout.

87. Stranded copper, with these minimum conductors:

    1.  Readers: one shielded twisted pair, 22 AWG, for RS-485, and one pair, 18 AWG, for power.

    2.  Contacts, request-to-exit switches, buttons, sounders and intercom release contacts: 22 AWG.

    3.  Lock power at 100A, 109A and 137C: 14 AWG.

    4.  Lock power at 101A, including the conductors through the motion sensor and exit push button: 16 AWG.

    5.  Lock power at all other controlled openings: 18 AWG.

88. Voltage drop from ACP‑1 to each lock: not more than 5 percent at the lock’s inrush current. Increase the conductor size where the routed length needs it.

##### SPARE PARTS

89. Furnish the following in labeled original packaging:

    1.  One card reader.

    2.  One card reader with keypad.

    3.  One two-reader interface module.

    4.  One lock power fuse kit, with five fuses of each type and rating in ACP‑1.

#### EXECUTION

##### EXAMINATION

90. Check that frames, boxes, conduit, sleeves and cable supports are complete at each opening before pulling cable.

91. Check that each door closes, latches and opens freely by hand before connecting power. Report defects to the Contractor and do not power the opening until they are corrected.

##### DEVICE INSTALLATION

92. Mount readers on the reader side, at the strike side of the frame, where shown on Sheet TY-101, with the centerline 44 inches above the finished floor. Mount the second reader at 122A inside Controlled Standards 122 in the same way.

93. Seal exterior readers to the wall at the top and sides with a gasket or sealant and leave the bottom open to drain. Seal the conduit behind each exterior reader against air and water. Use tamper-resistant screws.

94. Mount the exit push button at 101A on the interior side with its centerline 44 inches above the finished floor and not more than 5 feet from the doors, with the clear floor space TAS requires.

95. Aim and mask the motion sensor at 101A so that it detects a person approaching either leaf from the Lobby and is not set off by movement outside the glass.

96. Install local sounders on the interior side of the opening, with the key switch not more than 48 inches above the finished floor.

97. Install desk release buttons at the Lobby 101 reception desk, where shown on Sheet TY-101 and within reach of the seated receptionist.

98. Install door position contacts in the factory preparations, concealed, at the strike side of the head. Where a wood door without a fire label has no preparation, drill the top edge for the magnet to the contact manufacturer’s template. Adjust each contact to report open before the door edge is 2 inches from the closed position.

99. Labeled openings 120A, 120B and 130A: use the factory preparations. Do not drill, cut or modify the door or frame in the field beyond what NFPA 80 and the label service allow.

##### ACP‑1 INSTALLATION

100. Install the backboard and all ACP‑1 equipment on the wall field shown on Sheet TY-101, with 36 inches clear in front. Do not install panels, modules or power supplies at any other location. Leave space on the backboard for the Section 28 46 00 relay module.

101. Extend 120 V wiring from the junction box at the top of the backboard to the power supplies. Connect the 12 VDC supply to circuit LP-1/22 and the 24 VDC supply to circuit LP-1/24. Hardwire both.

102. Bond each enclosure to the ground bar at the backboard with a 6 AWG green insulated copper conductor.

103. Label each module, power supply, fuse and terminal strip with the door number or function it serves. Label spare ports and fuses as spare. Put a laminated copy of the port and fuse assignments inside the enclosure door.

##### CABLE INSTALLATION

104. Run every cable in one continuous length from the opening to ACP‑1. Do not splice. Connect to lock and hinge leads only in the box at the frame.

105. Route cable in the conduit, sleeves and J-hooks provided by other Sections. Do not support cable from ceiling grid, ductwork or piping.

106. Ground cable shields at ACP‑1 only.

107. Label each cable with its door number and function within 6 inches of both ends.

108. Seal cable penetrations of the 1-hour fire barriers shown on Sheet TY-101 in accordance with Section 07 84 00.

##### LOCK CIRCUIT AND FIRE ALARM RELEASE AT 101A

109. Arrange 101A to comply with IBC Section 1010.2.12, sensor release of electrically locked egress doors.

110. Wire the following in series between the 101A fused output and the two magnetic locks, so that opening any one removes power from both locks:

     1.  The ACP‑1 output that unlocks 101A for cards and schedule.

     2.  The fire alarm relay contact.

     3.  The motion sensor contact.

     4.  The exit push button contact.

111. Fire alarm relay contact: Form C, rated 2 A at 30 VDC. It transfers on any general alarm, smoke, waterflow or manual pull and on loss of the fire alarm panel, and stays transferred until the fire alarm panel is reset.

     1.  Use the side of the contact that is closed when the fire alarm system is normal, so that a transfer or a broken wire unlocks the doors.

     2.  Run only the 101A lock circuit, 0.60 A, through this contact. Do not connect it to the main output of the lock power supply or to a power supply input that drops other openings.

112. The release acts directly on lock power. It does not pass through OnGuard, the controller or any programmed logic. The same is true of the motion sensor and the exit push button.

113. Provide a surge suppression diode at each magnetic lock to protect the contacts.

##### PROGRAMMING

114. Program ACP‑1 and the Houston records in the Owner’s OnGuard system to carry out Articles 3.07, 3.10 and 3.11.

115. Do not change San Antonio or HOU1 records. Do not restart the server or its services without the Owner’s written approval of the time.

116. Name every point HOU2, the door number, then the function, for example HOU2-110A-RDR. Use the Owner’s suffix list for the function. For points that belong to the panel use ACP1 in place of the door number.

117. Load a unique OSDP Secure Channel key in each reader. Leave no default keys, default passwords or installation-mode settings in any reader, controller or module. Turn off controller services that the system does not use.

118. Set up the cardholder groups and access levels given by the Owner. These are fixed:

     1.  114A: the IT group only.

     2.  Contract couriers: 109A and 109B only.

119. Give the Receiving 110 workstation permission to view and acknowledge Houston alarms, to reset local sounders and to mask and unmask 130B.

120. Make every alarm point in this Section available in OnGuard, under its final name, to the Section 28 20 00 installer, who programs the camera call-up.

##### ALARMS AND E-MAIL

121. Program a forced-door alarm and a held-door alarm at every controlled opening, and an opening alarm at every monitored opening. Program the exit-without-card alarm at 122A.

122. Program an alarm for loss of 120 V power, low battery, blown fuse and enclosure tamper at ACP‑1, for loss of communication with ACP‑1, and for tamper or loss of communication at each reader.

123. Show every alarm on the OnGuard workstations at Receiving 110 and in San Antonio.

124. Send an e-mail to the on-call address within 1 minute of each of these events:

     1.  A forced-door alarm or opening alarm at an exterior opening.

     2.  Any alarm or trouble at 122A, and any card or PIN refused there.

     3.  Loss of 120 V power or low battery at ACP‑1.

125. If the WAN is down when an event occurs, the alarm and its e-mail go out when ACP‑1 reconnects.

##### ACCEPTANCE TESTING

126. Test the complete system and correct all defects before the acceptance test. Give the Owner and the Architect the completed pre-test records and at least 7 days’ notice of the acceptance test.

127. Acceptance test: test every device and all 25 openings. Sampling is not acceptable. The Owner witnesses the test of every opening.

128. At each opening test and record, for the devices it has:

     1.  Every step of its sequence in Article 3.11, and the unlock and held-door times measured with a timer, for a standard and an extended-access cardholder.

     2.  A valid card, a refused card, and a wrong PIN where there is a keypad.

     3.  Free exit with the opening powered and with lock power removed, and no forced-door alarm on a normal exit.

     4.  Each alarm at both workstations, with the correct point name, time and e-mail.

     5.  Each reader reading a Seos card, with 125 kHz, Bluetooth and mobile credentials off and OSDP Secure Channel on.

     6.  Voltage at the lock while it is energized.

129. Test and record for the system:

     1.  WAN disconnected for at least 1 hour: run the sequence of each opening type, then reconnect and confirm that all events reach OnGuard in order.

     2.  120 V power off for 4 hours in normal operation: every opening works at the end of the 4 hours. Confirm the loss-of-power alarm and e-mail. Simulate a low battery at each power supply and confirm its alarm and e-mail.

     3.  Lock and controller batteries disconnected with 120 V power off: 101A unlocks, all other controlled openings stay locked from the reader side, and every opening is free to exit.

     4.  All locks energized at once, with the 24 VDC supply current measured.

130. 101A fire alarm release: test jointly with the Section 28 46 00 contractor, as part of the NFPA 72 acceptance test of the fire alarm system.

     1.  Test with a smoke, a waterflow and a manual pull alarm, and with the fire alarm panel powered down. Repeat one alarm with the ACP‑1 controller powered down.

     2.  Confirm that both leaves unlock each time, stay unlocked until the fire alarm panel is reset, and then return to the state scheduled for that time.

     3.  Confirm that no other opening unlocks or changes state, and that 120A, 120B and 130A stay closed and latched.

     4.  Confirm that the motion sensor, loss of sensor power and the exit push button each unlock both leaves with the ACP‑1 controller powered down, and that the push button holds them unlocked for at least 30 seconds.

131. Record: one form for each opening and one for the system, with the date, each result and measured value, the corrections made, and the signatures of the Installer and the Owner’s witness. The 101A form is also signed by the Section 28 46 00 contractor.

132. Correct each failure and repeat the whole test of that opening with the Owner present.

##### TURNOVER AND TRAINING

133. At turnover give the Owner, in a sealed package:

     1.  All passwords, OSDP Secure Channel keys and other encryption keys.

     2.  A backup of the ACP‑1 configuration and the as-programmed settings of every reader.

     3.  All enclosure and sounder keys.

134. Remove the Installer’s accounts and remote connections. The Installer keeps no remote access, including during the warranty period.

135. Train the Owner’s personnel in two sessions of 4 hours each, under Section 01 79 00, at the building with the system in operation:

     1.  Administrators: cardholders, access levels, schedules, holidays, reports, backup, and replacing readers, modules and fuses.

     2.  Receiving and reception: alarms, masking 130B, resetting sounders, desk releases, intercom releases and the courier interlock.

136. Record both sessions on video with sound and give the Owner the recordings.

##### OPERATION COMMON TO CONTROLLED OPENINGS

137. Locked state: every controlled opening stays locked on the reader side at all hours, except during a valid release and during the scheduled unlock of 101A.

138. Valid card: unlocks the opening for 5 seconds, or for 15 seconds for an extended-access cardholder. Where a PIN is also required, the time starts when both are accepted. A PIN alone never unlocks an opening.

139. Remote release: a desk release button or the intercom master unlocks its opening for 5 seconds each time it is pressed.

140. Relock: the opening relocks when it closes after being opened, or at the end of the unlock time, whichever comes first. Exit at 101A follows the Type 1 times instead.

141. Exit: the inside lever or push bar always opens the door mechanically, with no card, power or signal. The system never blocks or delays exit. The switch in the lock or exit device sends the request-to-exit signal, which prevents the forced-door alarm and does not energize the lock. Exit at 101A is by the Type 1 sequence.

142. Key: opening a door with a key from the reader side causes a forced-door alarm.

143. Held-door timing: starts when the door opens and ends when it closes. The time is doubled when an extended-access cardholder’s card opened the door.

144. Fire alarm: 101A unlocks under Article 3.05. No other opening changes state. All others stay locked on the reader side, latched, and free to exit.

145. Loss of 120 V power: every opening works normally on batteries. When the batteries are exhausted 101A unlocks, and all other controlled openings stay locked on the reader side and free to exit.

146. Loss of WAN: all openings continue to work as stated in Article 1.05. Events are stored in ACP‑1.

##### SEQUENCES OF OPERATION BY OPENING TYPE

147. Type 1 - Main Entry, 101A:

     1.  Scheduled unlock: Monday to Friday, 7:30 a.m. to 5:00 p.m., except the Owner’s holidays. Both leaves stay locked at 7:30 a.m. until the first valid card is used at the 101A reader at or after that time. That card unlocks both leaves for the rest of the period. Time alone never unlocks them.

     2.  At 5:00 p.m. both leaves lock. A leaf that is open locks when it closes. Its held-door timing starts at 5:00 p.m. and it does not cause a forced-door alarm.

     3.  At all other times both leaves are locked. A valid card unlocks both leaves.

     4.  Forced-door and held-door alarms are off during the scheduled unlock and on at all other times.

     5.  Exit by motion sensor: when the sensor detects a person approaching from the Lobby, both leaves unlock with no other action. They stay unlocked while the person is detected and for 5 seconds after.

     6.  Exit by push button: pushing the button cuts power to both locks directly, for at least 30 seconds, whatever the state of the sensor, the controller or the schedule.

     7.  The sensor and the button each send the request-to-exit signal to ACP‑1.

     8.  On fire alarm both leaves unlock and stay unlocked until the fire alarm panel is reset. They then return to the state scheduled for that time.

148. Type 2 - Staff Entry, 100A:

     1.  Monday to Friday, 6:00 a.m. to 6:00 p.m.: a valid card unlocks the door.

     2.  At all other times: a valid card and PIN unlock the door.

     3.  The Owner’s holidays do not change this schedule.

149. Type 3 - Interior Card Door:

     1.  A valid card on the reader side unlocks the door at all hours.

     2.  Passage from the exit side is free and needs no card.

150. Type 4 - Interior Card Door with Desk Release:

     1.  Operates as Type 3.

     2.  In addition, the button for that door at the Lobby 101 reception desk releases it at any hour. Each button releases one door only.

151. Type 5 - Courier Vestibule, 109A and 109B, Interlocked:

     1.  Each door is locked at all hours. A valid card on its reader side unlocks it only when the other door is closed and locked.

     2.  While either door is open or unlocked, for any reason, a card at the other door is refused and the refusal is logged. The doors return to normal when both are closed and locked.

     3.  Intercom release: a courier without a card calls Receiving at the door station, and Receiving can release 109A from the intercom master. The interlock applies, and the release is refused while 109B is open or unlocked.


… (the rest is in the original file)
