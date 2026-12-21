# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LA-118\_site\_survey\_2026-06-09.pdf

[Open the file](inputs/LA-118_site_survey_2026-06-09.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
NV-14  LA-118  6/9/2026  L. Weaver
Page 1 of 2
YARD SITE SURVEY: COMMUNICATIONS
Teche Ridge Line Constructors, Inc.  |  Form NV-14 rev. 2
Yard
LA-118 Breaux Bridge
Survey date
6/9/2026, 1:15 PM
Surveyed by
Liam Weaver
Install date
Wed 6/24/2026
Address
1480 Cane Haul Road, Trailer 1, Breaux Bridge, LA 70517
Yard superintendent
Leilani Hunter
Cell
337-555-0118
Access
Gate code from Leilani. On site from 5:30 AM. Crews muster in the briefing room until 7:00
AM; start noisy work after that.
In use now
No. Yard opens 7/1/2026. No phones or network in the trailer today.
1. Trailer
Owner / unit
Pelican Modular Space, unit
PM-12447
Size
12 x 44 ft, laid out as SK-231
sheet 2
Outside skin
Painted steel over 7/16 in
OSB
Wall studs
2 x 4 at 16 in on center
Inside finish
1/4 in vinyl-faced panel
Roof edge height
11 ft 2 in above grade
Hole approval
Yes. One 1-1/4 in hole, east wall, comm closet, and one 1/2 in hole, closet floor, for the ground
conductor. Letter from Pelican dated 6/5/2026, Ngozi has it. Seal both. Patch at move-out.
Cabinet wall
North wall of comm closet. 6 ft clear in front. Cabinet body swings clear on the hinge side.
Light fixture clears the door.
2. Power and bonding
Receptacle
Dedicated 20 A, 120 V,
NEMA 5-20R, at U1 height
beside cabinet spot. Installed
6/5/2026.
Breaker
Panel A, breaker 8, marked
COMM
Reading at survey
121.4 VAC. Tester: correct.
Panel / IBT
South wall outside, 2 ft from SW
corner. IBT has 3 open
positions.
Overhead lines
Utility line ends at a service pole 26 ft southwest of the SW corner. Feed from pole to trailer is
underground. Nothing overhead within 35 ft of the east gable. Yard light pole 28 ft north of
trailer, fed underground.
3. Internet service
Type
BROADBAND
Provider
Cypress Cable Business
Ordered rate
100 Mbps down / 20 Mbps
up
Account
CCB-4471902
Handoff
ISP modem, bridge mode,
RJ-45, address by DHCP
Status
Installed 6/8/2026. Modem is on
the floor of the comm closet.
Link light on.
4. Cellular, handheld meter at east gable, 12 ft above grade
Carrier
Band
RSRP, dBm
SINR, dB
Gulfwave Wireless
B66
-92
12
Meridian Mobile
B13
-99
7

--- page 2 of 2 ---
NV-14  LA-118  6/9/2026  L. Weaver
Page 2 of 2
5. Cable drops, measured along raceway route, with 3 ft slack each end
Jack
Room
For
Length, ft
J1
Clerk / Safety area, ceiling, center
Access point
42
J2
Superintendent, north wall
Desk phone
61
J3
Clerk / Safety area, north wall, west desk
Desk phone
48
J4
Foremen's room, north wall
Desk phone
37
J5
Clerk / Safety area, north wall, east desk
Desk phone
41
J6
Briefing room, south wall
Conference phone
34
J7
Clerk / Safety area, south wall
MFP
52
6. Notes
•
A/C unit is wall hung on the west end. Clear of the antenna spot by the whole length of the trailer.
•
Ground outside the east gable is graded limestone, level, dry. 12 ft stepladder will not reach safely. Bring the extension
ladder.
•
Gable framing is doubled at the NE corner. Solid for the bracket lags. Nothing in the closet east wall at the hole location
(checked with stud and wire finder).
•
MFP is a lease unit, arrives 6/26. Test J7 with the cable tester on install day.
```

## Pilot\_notes\_LA-104\_E-James.docx

[Open the file](inputs/Pilot_notes_LA-104_E-James.docx) · Word document, 39 KB

#### YOK-3 pilot, LA-104 Carencro: install notes

Emeka James, field lead. Helper: Liam Weaver. Kit YOK3-0001. Bench Tue 5/26/2026, site Wed 5/27/2026. Built to workbook rev 2 and base configs rev 2.

##### Bench, Lafayette shop, 5/26

**8:05** Unboxed, checked against BOM. All there. Copied serials and MACs off the labels into the kit register.

**8:30** Router up on stub antennas, laptop on LAN1. Came with 7.2.6. Tried 7.4.3 straight off, ERR 114. Read the release note, loaded 7.3.2, reload, then 7.4.3, reload. Both fine, 6 min each.

**9:10** Loaded router config. First try said error line 13, I had left the braces around the secret. Fixed, 0 errors, reload. After that the laptop lost it. Config shuts LAN3 and LAN4 and LAN1 is a trunk. Moved laptop to LAN2, renewed the address, got .105, logged back in. **Next time:** Put the laptop on LAN2 from the start. Renew the address after the reload.

**9:30** No cell. SIMs were still in the envelope. Powered down, put them in, powered up. CELL light stayed blinking on SIM 2 when I forced it. **Next time:** SIMs go in first, before the router ever gets power.

**9:50** Meridian SIM was never activated. NOC fixed it at 10:55. An hour gone. **Next time:** Get both SIMs activated the day before bench.

**11:00** Both tunnels up on SIM 1 from the bench. Checked SIM 2 as well, one tunnel came up and then the other. Did cellular sim select auto when done.

**11:15** Switch software and config. Laptop straight into the switch, set to 192.168.1.50. After restore I plugged switch 10 to router LAN1, laptop on router LAN2, opened .98, good.

**11:40** UPS. Panel said REPLACE BATT. Battery lead is unplugged for shipping. Hooked it up, set the card address, left it charging overnight. 100% in the morning. **Next time:** Do the UPS first thing so it has all day.

**12:10** Pulled everything, boxed it, deleted the filled-in configs off the laptop and USB.

##### Site, 5/27

**7:40** On site. JSA with Liam and the yard super. Walked the trailer.

**8:00** Hung cabinet in the closet. Paneling only, no backer. Got it into two studs but it flexed with the UPS in it. Also the cabinet body would not swing all the way, hit the door trim. Took it down and moved it 9 in left. **Next time:** Plywood backer. Measure the swing, body and door, before the first hole. Two people on the lift. UPS goes in first, at the bottom.

**9:05** Plugged in UPS and turned things on to see lights. Should not have. Bonds were not made yet. Turned it all off. **Next time:** Bond and measure first. Then receptacle check. Then power.

**9:20** Antenna on the west gable because the ladder was already there. That is 2 ft from the A/C.

**10:00** 6 AWG and 10 AWG to the IBT. 0.2 ohm cabinet, 0.3 ohm bracket.

**10:30** Powered up. SIM 1 RSRP -103, SINR 2. Fails. Moved the antenna to the east gable, new hole. SIM 1 -91, SINR 11. SIM 2 -98, SINR 8. Cost us 1 hr 20 min plus patching the first hole. **Next time:** Use the spot the survey picked. Put the handheld meter at that exact spot, both carriers, before drilling. No need to power the kit for that.

**12:00** Lunch.

**12:30** Pulled cable and terminated. 7 drops. J4 failed wiremap, split pair, redid it. Labels both ends. Liam had started on this at 9:30, so call it 3 hours for one person.

**13:10** Phones plugged in while I still had the router rebooting. All five sat on "No provisioning server" and stayed there. Had to do the Mute + Volume down reset on every one, then 8 min each for the software. **Next time:** Do not plug in a phone until VPN is green. If VPN is green they come up by themselves.

**13:45** AP on port 8 per rev 2. Solid blue after about 9 min.

**14:05** Broadband in. WAN light green. 94/19 on a 100/20 service.

**14:12** Pulled the WAN cord. SIM 1 carrying in 38 s. Phones back by 70 s. The call I had up dropped. 61/12 on SIM 1.

**14:20** SIM 2. Took 95 s. 38/7. Forgot to set it back to auto, found it at 14:50 still on SIM 2. **Next time:** Put "select auto" right behind the SIM 2 test and check it again before leaving.

**14:55** WAN cord back in. Stayed on cell, thought it was broken. It waits 5 min on purpose. Back on broadband at 15:00.

**15:05** 933. Read back the old lot on Gloria Switch Road. 911 record had never been changed for the new yard. Alejandra fixed it, 40 min. All five good after. **Next time:** Get the 911 record in ahead of time. Test it as soon as the phones register, not last.

**15:50** UPS plug pulled for 20 min, the whole time fine. Runtime said 58 min at the start, 37 at the end.

**16:15** Photos, cleaned up, showed the clerk how to transfer. She asked what happens if the light is off. We need a card for them.

**16:40** Off site.

##### Tools I used or wished I had

Extension ladder and stabilizer, hard hat, glasses, gloves. Drill, 1-1/4 in bit long enough for the wall, 1/2 in bit for the floor, pilot bits, stud and wire finder, level, tape. Torque screwdriver with 8 in-lb SMA head, torque wrench for 44 in-lb. Crimper for 6 and 10 AWG lugs. Punch-down, strippers, cable tester that qualifies to gigabit. Multimeter, receptacle tester. Laptop with Ethernet port and SSH, USB-C cable. Label maker. Handheld cell signal meter. Stopwatch (phone). Fish tape. Vacuum.

##### Photos I sent the NOC

Cabinet front with door open. Ground bar. IBT with both conductors. Antenna from the ground. Entry plate outside. Router lights. Each label strip. UPS panel.

##### Time

Bench about 4 hr for one person, with the hour lost on the SIM. Site 9 hr for two, with about 3 hr of redo in it. Should be a 6 hr site day for two people.

## SK-231\_YOK-3\_one-line\_and\_layout.pdf

[Open the file](inputs/SK-231_YOK-3_one-line_and_layout.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
TECHE RIDGE LINE CONSTRUCTORS, INC.
Network & Voice Engineering, Lafayette, LA
YOK-3 one-line: signal, power and bonding
Drawn: A. Mendoza   6/8/2026   Scale: none
SK-231  Rev 3
Sheet 1 of 2
ONE-LINE DIAGRAM
ANTENNA P5M-15
on bracket ABR-2, outside
ISP MODEM
BROADBAND yards only
ROUTER CR-540
SIM 1 Gulfwave (lower slot)
SIM 2 Meridian (upper slot)
SWITCH HS-1210P
ports 1 to 10
PATCH PANEL
positions 1 to 7
UPS LI-1000R2N
network card
Laptop (service)
5 leads, 15 ft: C1-ANT1, C2-ANT2, C3-ANT3, C4-ANT4, G-GNSS
SMA 8 in-lb. Through entry plate CEP-5, 1-1/4 in hole.
WAN
LAN2
LAN1
Trunk: native 99, tagged 10, 20, 30
port 10
port 9
ports 1 to 7
Device
VLAN
J1
Access point HA-620, ceiling
10, 30, 99
J2
T40  Superintendent
10 / 20
J3
T40  Yard clerk
10 / 20
J4
T40  Foremen's room
10 / 20
J5
T40  Safety
10 / 20
J6
C60  Briefing room
10 / 20
J7
Printer / MFP
10
Cat 6, T568B, one run per jack, no splices
POWER
Dedicated 120 V, 20 A receptacle to UPS
UPS outlet 1: router.  Outlet 2: switch.
Outlet 3: ISP modem, if present.
Outlet 4: leave empty.  Outlets 5, 6: not used.
IBT at service
(intersystem bonding)
Cabinet ground bar
6 AWG Cu
10 AWG Cu, outside, bracket to IBT
Cabinet frame, router stud, switch, UPS, patch panel bond to bar
Both bonds made and measured (0.5 ohm or less) before anything is energized
Rev 3: AP to port 1. MFP to port 7. Port 8 shut. UPS card to port 9.
VLAN 10 DATA   20 VOICE   30 CREW   99 MGMT

--- page 2 of 2 ---
TECHE RIDGE LINE CONSTRUCTORS, INC.
Network & Voice Engineering, Lafayette, LA
YOK-3 cabinet elevation and typical 12 x 44 ft trailer
Drawn: A. Mendoza   6/8/2026   Scale: none
SK-231  Rev 3
Sheet 2 of 2
CABINET ELEVATION, FRONT
Patch panel PP6-12
Cable manager HM-1
Switch HS-1210P
Vented blank
Shelf VS-2U: router left, ISP modem right
Vented blank
UPS LI-1000R2N (37 lb, install first)
U1
U2
U3
U4
U5
U6
U7
U8
U9
Brandt WSC-9U18 on 24 x 24 x 3/4 in backer. Top of cabinet 66 in above floor.
Four 5/16 x 3 in lags, through backer into studs at 16 in on center.
Keep 24 in clear in front. Hinge side clear for swing-out.
Ground bar inside, rear, left. Antenna leads and Cat 6 enter at top rear, on opposite sides.
TYPICAL TRAILER PLAN, 12 x 44 ft (office end to the west)
SUPERINTENDENT
CLERK / SAFETY
(open area)
FOREMEN'S
ROOM
BRIEFING
ROOM
COMM
CLOSET
J2
J3
J5
J7
J4
J6
J1 (AP, ceiling)
CAB
Antenna, east gable, NE corner
A/C
Usual service: overhead line to a service pole,
then underground feed to the panel.
Stay 10 ft from anything overhead.
Panel, IBT
10 AWG Cu along skirting, bracket to IBT. 6 AWG from cabinet goes through a 1/2 in floor hole and follows the same route.
6 AWG
N
Jack heights: 18 in above floor. Raceway runs along the wall below the ceiling line.
ANTENNA BRACKET, SIDE VIEW NOTES
1. Bracket ABR-2 to gable corner framing, four 1/4 x 3 in lags. Set from a ladder. Nobody on the roof.
2. Top of antenna at least 12 in above roof edge. At least 36 in from the A/C unit.
3. Entry hole below bracket, inside the comm closet, above the cabinet. Slope down to the outside.
4. Drip loop below the plate. Seal top and sides only.
5. Plan shows the usual layout. Use the site survey where the trailer is different.
```

## TP\_template\_rev5.docx

[Open the file](inputs/TP_template_rev5.docx) · Word document, 40 KB

| Document    | TP-\[nnn\]                         | Revision | \[n\]                             |
|-------------|------------------------------------|----------|-----------------------------------|
| Equipment   | \[kit or system and its revision\] | Status   | \[Draft for approval / Approved\] |
| Prepared by | \[name, title\]                    | Date     | \[date\]                          |

##### Revision history

| **Rev** | **Date** | **By** | **Change** |
|---------|----------|--------|------------|
|         |          |        |            |

##### Approval

| **Role**                             | **Name**        | **Signature** | **Date** |
|--------------------------------------|-----------------|---------------|----------|
| Manager, Network & Voice Engineering | Angela Alvarez  |               |          |
| Safety (EHS)                         | Nicholas Gordon |               |          |

##### Writing rules for technical procedures

\[Delete this block before issue. Rev 0 is the first issued revision. Leave signatures blank until signed.\]

- Number the steps by section: 7.1, 7.2, 7.3. One action to a step. Start with the verb.

- Put a WARNING (people can be hurt) or CAUTION (equipment or service can be harmed) before the step it belongs to, never after.

- Use a HOLD POINT where the crew must not go on until a condition is met. Say what the condition is. Give a place to initial in Appendix C.

- Type commands, menu paths and file names exactly, in the TP Command style or Courier New.

- After each check, say what the crew should see. Give the number and unit.

- Where a value changes from yard to yard, put a name in angle brackets, such as \<hostname\>, and list it in Appendix A.

- No passwords, keys or PINs. Name the vault entry.

- Use the styles in this file: TP Step, TP Result, TP Command, TP Warning, TP Caution, TP Hold Point.

#### 1. Purpose and scope

\[What gets installed, where this applies, what it does not cover. Three to six lines.\]

#### 2. References

\[Drawings, workbooks, configs and vendor documents, each with its revision.\]

#### 3. Crew and time

\[How many people, what each must be able to do, and the working time for each stage.\]

#### 4. Safety

Standard text. Do not change.

- Hold a job safety analysis (JSA) with everyone on site before work starts and again if the work changes.

- Keep people, ladders, tools and materials at least 10 ft from overhead electric lines, including the service drop to the trailer.

- Set extension ladders on firm, level ground at 4 to 1, tied or held, 3 ft above the landing or support point. Three points of contact.

- Do not work outside on a ladder in lightning, rain or wind above 25 mph.

- Network technicians do not open electrical panels. Panel work is for a licensed electrician.

- Anyone can stop the job.

\[Add the hazards of this job and what the crew does about each. Include PPE.\]

#### 5. Tools, test equipment and materials

\[Three lists. Quantities for materials.\]

#### 6. Before the site visit

\[Requests to make, to whom, how far ahead. Then bench work.\]

#### 7. Installation

\[Physical work, in the order it is done.\]

#### 8. Start-up

\[First power, checks, devices in order.\]

#### 9. Acceptance tests

\[In the order to run them. Method, what passes, what to do if it fails. Say which tests do not apply at which sites.\]

#### 10. Back-out and escalation

\[When to stop, the safe condition to leave the site in, who to call and in what order.\]

#### 11. Close-out and records

Standard text. Do not change.

- Send the signed acceptance record and the photo set to telecom-records@techeridgeline.com within 1 business day.

- Name the files \<yard ID\>\_TP-\<nnn\>\_\<yyyymmdd\>.

- Update the kit register.

\[Add cleanup, handover to the site and anything else this job needs.\]

#### 12. Troubleshooting

\[Table: what you see, likely cause, what to do. Faults a crew can fix on site.\]

#### Appendix A. Site data sheet

\[Every angle-bracket value in this procedure, with the rule or source for it and the value for this site.\]

| **Item** | **Source or rule** | **Value for \<yard ID\>** |
|----------|--------------------|---------------------------|
|          |                    |                           |

#### Appendix B. Port and cable schedule

\[Every port in use and every drop.\]

#### Appendix C. Acceptance record

\[Blank form. Each hold point and test, space for the reading, pass/fail and initials. Signature lines for the lead technician and the site.\]

## YOK-3\_engineering\_workbook\_rev3.xlsx

[Open the file](inputs/YOK-3_engineering_workbook_rev3.xlsx) · Excel workbook, 26 KB

**Sheet: Rev log**

| YOK-3 Yard Office Communications Kit: engineering workbook |   |   |   |
|---|---|---|---|
| Teche Ridge Line Constructors, Inc.  \|  Network &amp; Voice Engineering  \|  Owner: Ashley Mendoza |   |   |   |
| Rev | Date | By | Change |
| 1 | 2026-04-20 | A. Mendoza | First issue for pilot at LA-104. |
| 2 | 2026-05-18 | A. Mendoza | Added Meridian as second SIM. Power budget redone with conference phone. |
| 3 | 2026-06-08 | A. Mendoza | After pilot: AP moved from switch port 8 to port 1 (port 8 now spare, shut). UPS network card moved from port 7 to port 9. MFP takes port 7. Plywood backer, lags and cabinet door clearance added. Acceptance test A13 limit raised from 90 s to 120 s. Base configs reissued to match. |

**Sheet: BOM**

| Kit bill of materials (one kit, one yard) |   |   |   |   |   |
|---|---|---|---|---|---|
| ISP modem, where there is one, belongs to the ISP and is not in the kit. |   |   |   |   |   |
| Item | Description | Make / part | Qty | Unit | Notes |
| 1 | Wall cabinet, 9U, swing-out, 18 in deep | Brandt WSC-9U18 | 1 | ea | 48 lb empty. Mounting holes 16 in on center. Rated 150 lb. Needs 24 in clear in front for door and body swing. |
| 2 | Plywood backer, 3/4 in fire-rated, 24 x 24 in | TRLC stock 60-1142 | 1 | ea | Painted. Added rev 3. |
| 3 | Wood screw, #12 x 2-1/2 in | stock | 8 | ea | Backer to studs |
| 4 | Lag screw, 5/16 x 3 in, with washer | stock | 4 | ea | Cabinet through backer into studs |
| 5 | Cellular router, 5G/LTE, dual SIM | Norrvik CR-540 | 1 | ea | 12 VDC supply, 4 stub antennas and USB-C console cord in box |
| 6 | Antenna, 5-lead (4 cellular + 1 GNSS), 15 ft leads | Paxline P5M-15 | 1 | ea | Ground-plane independent. Leads tagged C1 to C4 and G. |
| 7 | Eave bracket, galvanized, with ground stud | TRLC ABR-2 | 1 | ea | Four 1/4 x 3 in lags included |
| 8 | Cable entry plate with boot, 5-hole | Paxline CEP-5 | 1 | ea | Covers 1-1/4 in hole |
| 9 | Switch, 8 x PoE+ and 2 x GE | Halden HS-1210P | 1 | ea | Rack ears in box |
| 10 | Patch panel, Cat 6, 12 port, 1U | Brandt PP6-12 | 1 | ea | T568B |
| 11 | UPS, 1000 VA / 700 W, 2U, with network card | Ostrava LI-1000R2N | 1 | ea | 37 lb. Ships with battery disconnected. |
| 12 | Wi-Fi 6 access point, ceiling | Halden HA-620 | 1 | ea | Mount plate in box |
| 13 | IP desk phone | Telmark T40 | 4 | ea | Second jack on phone feeds the PC |
| 14 | IP conference phone | Telmark C60 | 1 | ea |   |
| 15 | SIM, Gulfwave Wireless | carrier | 1 | ea | Slot 1 |
| 16 | SIM, Meridian Mobile | carrier | 1 | ea | Slot 2 |
| 17 | Cable, Cat 6 UTP, CMR, blue, 500 ft box | stock | 1 | bx |   |
| 18 | Jack, Cat 6, with surface box | stock | 8 | ea | 7 used, 1 spare |
| 19 | Surface raceway, 1 in, 6 ft stick | stock | 20 | ea | With fittings |
| 20 | Patch cord, Cat 6, 1 ft | stock | 7 | ea | Panel to switch |
| 21 | Patch cord, Cat 6, 3 ft | stock | 3 | ea | Router LAN1 to switch 10; UPS card to switch 9; modem to router WAN |
| 22 | Patch cord, Cat 6, 7 ft | stock | 7 | ea | Jack to phones, AP, MFP |
| 23 | Shelf, vented, 2U | Brandt VS-2U | 1 | ea | Router and ISP modem |
| 24 | Horizontal cable manager, 1U | Brandt HM-1 | 1 | ea |   |
| 25 | Vented blank, 1U | Brandt VB-1 | 2 | ea |   |
| 26 | Cabinet ground bar kit | Brandt GB-6 | 1 | ea |   |
| 27 | Copper conductor, 6 AWG, green, stranded | stock | 60 | ft | Cabinet ground bar to IBT |
| 28 | Copper conductor, 10 AWG, green | stock | 75 | ft | Antenna bracket to IBT |
| 29 | Compression lug, 2-hole 6 AWG / ring 10 AWG | stock | 4 | ea | 2 of each |
| 30 | Sealant, exterior, neutral-cure silicone | stock | 1 | tube |   |
| 31 | Label cartridge, 1/2 in, black on white | stock | 1 | ea |   |
| 32 | USB drive, 16 GB, FAT32 | stock | 1 | ea | Router reads FAT32 only |
| 33 | Card holder, letter, wall mount | stock | 1 | ea | For the yard staff card |

**Sheet: Software**

| Approved software |   |   |   |   |   |
|---|---|---|---|---|---|
| Share: \\\\trlc-files\\telecom\\YOK-3\\software and \\\\trlc-files\\telecom\\YOK-3\\config. Compare SHA-256 with the .sha256 file beside each image before loading. |   |   |   |   |   |
| Device | Ships with | Approved | File(s), in load order | Where loaded | Notes |
| Router CR-540 | 7.2.6 | 7.4.3 | cr540-7.3.2.img, then cr540-7.4.3.img | Bench | Cannot go from 7.2.x straight to 7.4.x. Config base rev 3 needs 7.4. |
| Switch HS-1210P | 3.1.8 | 3.2.1 | hs1210p-3.2.1.bin | Bench | Direct load. |
| AP HA-620 | varies | 6.5.12 | none | Site | Pulled from the Wi-Fi controller after the AP joins. |
| Phones T40 / C60 | varies | 12.8.1 | none | Site | Pulled from the voice system on first boot. Needs a tunnel up. |
| UPS card LI-1000R2N | 2.0 | 2.0 | none | n/a | Leave as shipped. Set address only. |

**Sheet: Vault**

| Vault entries |   |   |
|---|---|---|
| Names only. Values stay in the vault. |   |   |
| Entry | What it holds | Used in |
| YOK3-ADMIN | Admin login for router and switch, {{ADMIN\_SECRET}} | Bench, start-up |
| YOK3-UPS | UPS network card login | Bench |
| YOK3-PSK-&lt;YARD ID&gt; | {{PSK1}} and {{PSK2}} for the two tunnels | Bench |
| YOK3-CREW-WIFI | TRLC-Crew passphrase. Changes each quarter; NOC sends it to the yard clerk. | Site, A16 |

**Sheet: Port map**

| Port map, rev 3 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Patch panel position n = jack Jn = switch port n for 1 to 7. Panel positions 8 to 12 are empty. |   |   |   |   |   |   |
| Device | Port | Patch panel / jack | Connects to | VLAN / mode | PoE | Max PoE W |
| Switch | 1 | J1 | Access point, ceiling | Trunk: native 99, tagged 10 and 30 | On | 21 |
| Switch | 2 | J2 | Desk phone, Superintendent (PC behind phone) | Access 10, voice 20 | On | 8.4 |
| Switch | 3 | J3 | Desk phone, Yard clerk (PC behind phone) | Access 10, voice 20 | On | 8.4 |
| Switch | 4 | J4 | Desk phone, Foremen's room (PC behind phone) | Access 10, voice 20 | On | 8.4 |
| Switch | 5 | J5 | Desk phone, Safety (PC behind phone) | Access 10, voice 20 | On | 8.4 |
| Switch | 6 | J6 | Conference phone, Briefing room | Access 10, voice 20 | On | 12.5 |
| Switch | 7 | J7 | Printer / MFP | Access 10 | Off |   |
| Switch | 8 | none | Spare, shut | Shut | Off |   |
| Switch | 9 | none | UPS network card | Access 99 | n/a |   |
| Switch | 10 | none | Router LAN1 | Trunk: native 99, tagged 10, 20, 30 | n/a |   |
| Router | WAN | none | ISP modem (BROADBAND yards). Empty at CELL-ONLY yards. | DHCP from ISP | n/a |   |
| Router | LAN1 | none | Switch port 10 | Trunk: native 99, tagged 10, 20, 30 | n/a |   |
| Router | LAN2 | none | Technician laptop (service port) | Access 99 | n/a |   |
| Router | LAN3, LAN4 | none | Shut | Shut | n/a |   |
| UPS | Outlet 1 | none | Router power supply | Battery | n/a |   |
| UPS | Outlet 2 | none | Switch | Battery | n/a |   |
| UPS | Outlet 3 | none | ISP modem, if present | Battery | n/a |   |
| UPS | Outlet 4 | none | Leave empty | Battery | n/a |   |
| UPS | Outlets 5, 6 | none | Not used | Surge only | n/a |   |

**Sheet: Power**

| Power budget, maximum draw |   |   |
|---|---|---|
| Load | Detail | W |
| PoE | AP 21.0 + four T40 at 8.4 + C60 12.5 (switch PoE budget is 124 W) | 67.1 |
| Switch | Without PoE load | 22 |
| Router |   | 18 |
| ISP modem | Allowance | 15 |
| UPS total |   | 122.1 |

**Sheet: VLAN-IP**

| VLANs and addressing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each yard has one /24: 10.71.&lt;index&gt;.0/24. Index is on the Yard plan sheet and is not the yard number. {{NET3}} in the configs is 10.71.&lt;index&gt;. |   |   |   |   |   |   |
| Router loopback: 10.255.71.&lt;index&gt;/32.   Names: yard ID without the hyphen, then -RTR01, -SW01, -AP01, -UPS01 (example LA104-RTR01). |   |   |   |   |   |   |
| Tunnel 1: Lafayette data center, 198.51.100.10.   Tunnel 2: Shreveport data center, 203.0.113.10.   Voice system 10.64.20.15.   Wi-Fi controller 10.64.8.20. |   |   |   |   |   |   |
| VLAN | Name | Subnet inside the yard /24 | Gateway (router) | DHCP range | Fixed addresses | Use |
| 10 | DATA | .0/26 | .1 | .11 to .62 |   | PCs, MFP, TRLC-Corp Wi-Fi |
| 20 | VOICE | .64/27 | .65 | .70 to .94 |   | Phones. Tag learned by LLDP-MED. DSCP 46. |
| 30 | CREW | 192.168.30.0/24 (same at every yard) | 192.168.30.1 | 192.168.30.20 to .250 |   | TRLC-Crew Wi-Fi. Internet only. Blocked while a BROADBAND yard is running on cellular. |
| 99 | MGMT | .96/28 | .97 | .105 to .110 | Switch .98, AP .99 (DHCP reservation by MAC), UPS card .100 | Equipment and technician laptop on LAN2 |

**Sheet: Dial plan**

| Dial plan and yard extensions |   |   |
|---|---|---|
| Dial | What it does | Notes |
| 5 digits | Any company extension |   |
| 10 digits | Local and long distance | No 9 first. Caller ID shows the yard main number. International is blocked. |
| 911 | Emergency | Dial 911 direct. No prefix. Also alerts the NOC. |
| 933 | Reads back the address 911 will get for this phone | Free, not a live dispatcher. Use this for all tests. Never test with a live 911 call. |
| 14357 | NOC help desk, 24 x 7 | From a cell phone: 337-555-0142 |
| 10000 | Lafayette main switchboard | 6:00 AM to 6:00 PM Central, Monday to Friday |
| \*98 | Voicemail | Same as the Messages key. First use asks for a new PIN. |
| Yard extension block: first extension = 20000 + (10 x index) |   |   |
| Offset | Phone | Notes |
| +0 | Yard main (hunt group) | Rings Yard clerk, then Superintendent after 3 rings. Yard main number lands here. |
| +1 | Superintendent |   |
| +2 | Yard clerk |   |
| +3 | Foremen's room |   |
| +4 | Safety |   |
| +5 | Briefing room (conference phone) |   |
| +6 to +9 | Spare |   |

**Sheet: Acceptance**

| Acceptance tests, rev 3 |   |   |   |   |   |
|---|---|---|---|---|---|
| Numbers identify the tests. They are not the order to run them in. A1 and A2 come before anything is energized. |   |   |   |   |   |
| Test | Item | Method | Pass | If it fails | Applies to |
| A1 | Receptacle | Multimeter and receptacle tester at the cabinet receptacle, UPS unplugged | 114 to 126 VAC, polarity and ground correct | Stop. Do not energize. Yard superintendent gets an electrician. | All |
| A2 | Bonding | Ohmmeter, leads zeroed: (a) cabinet ground bar to IBT, (b) antenna bracket to IBT | 0.5 ohm or less, each | Remake lugs. Do not energize. | All |
| A3 | SIM 1 signal | show cellular detail, roof antenna connected | RSRP -105 dBm or better; SINR 5 dB or better | Check SMA joints, then move antenna | All |
| A4 | SIM 2 signal | Select SIM 2, then as A3 | RSRP -105 dBm or better; SINR 5 dB or better | As A3 | All |
| A5 | Cabling | Cable tester on J1 to J7 | Wiremap T568B pass and 1000BASE-T pass on all 7 | Re-terminate | All |
| A6 | Tunnels | show ipsec summary | Tunnel 1 UP and Tunnel 2 UP | NOC | All |
| A7 | Addressing | show dhcp leases, with one PC, the phones and the AP connected | PC in VLAN 10, phones in VLAN 20, AP in VLAN 99, each in this yard's subnet | Check switch port against port map | All |
| A8 | Phones | Phone screens and NOC confirmation | 5 of 5 registered, each showing the right extension | See phone recovery in vendor data | All |
| A9 | Calls | Extension to extension; out to a cell phone; cell phone in to the yard main number | Two-way audio on all three; main number rings Yard clerk first | NOC | All |
| A10 | 911 address | Dial 933 from every phone | Readback matches the dispatchable location on the Yard plan, from 5 of 5 phones | Do not leave phones in service. Unplug and tag "NO 911 - DO NOT USE". Call the 911 records administrator. | All |
| A11 | Voice path | probe voice 10.64.20.15 duration 60, once on each path | One-way delay 150 ms or less, jitter 30 ms or less, loss 1.0% or less, on broadband and on SIM 1 | NOC | All (CELL-ONLY: SIM 1 only) |
| A12 | Failover to cellular | Pull the WAN cord. Time with a stopwatch. | SIM 1 active in 60 s or less; 5 of 5 phones registered in 120 s or less | Engineering | BROADBAND |
| A13 | SIM 1 to SIM 2 | Select SIM 2 while on cellular. Time it. | SIM 2 active and a tunnel up in 120 s or less. Return to auto afterward. | Engineering | All |
| A14 | Return to broadband | Put the WAN cord back | Broadband active again after the 300 s hold, within 6 minutes | Engineering | BROADBAND |
| A15 | UPS | Read the panel at full charge, then pull the UPS plug for 10 minutes | Estimated runtime 30 minutes or more at start; nothing drops or restarts | Check battery lead; replace UPS | All |
| A16 | Wi-Fi | Join TRLC-Corp with a company laptop and TRLC-Crew with a phone | Both connect and reach the internet. Crew cannot reach 10.64.20.15. | NOC | All |
| A17 | Throughput | speedtest wan; speedtest cellular on each SIM | Each SIM 25 Mbps down and 5 Mbps up or better. Broadband 80% of ordered rate or better. | Cellular: as A3. Broadband: ISP. | All (broadband part: BROADBAND) |

**Sheet: Yard plan**

| YOK-3 yards, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| WAN type: BROADBAND = ISP circuit first, SIM 1 then SIM 2 as backup. CELL-ONLY = SIM 1 first, SIM 2 as backup, no ISP circuit. |   |   |   |   |   |   |   |   |   |
| As of 6/12/2026. |   |   |   |   |   |   |   |   |   |
| Yard ID | Name | Index | Yard /24 | WAN type | Dispatchable location for 911 | Yard main number | Status | Install date | Notes |
| LA-104 | Carencro Yard | 33 | 10.71.33.0/24 | BROADBAND | 3305 Gin Lane, Trailer 1, Carencro, LA 70520 | 337-555-0133 | Complete (pilot) | 2026-05-27 | AP still on switch port 8. Move to rev 3 port map on next visit. |
| LA-118 | Breaux Bridge Yard | 47 | 10.71.47.0/24 | BROADBAND | 1480 Cane Haul Road, Trailer 1, Breaux Bridge, LA 70517 | 337-555-0147 | Surveyed | 2026-06-24 | Yard opens 7/1 |
| LA-097 | Crowley Yard | 29 | 10.71.29.0/24 | CELL-ONLY | 612 Rice Mill Spur, Trailer 1, Crowley, LA 70526 | 337-555-0150 | Surveyed | 2026-07-01 |   |
| LA-121 | Opelousas Yard | 50 | 10.71.50.0/24 | BROADBAND | 2290 Compress Road, Trailer 1, Opelousas, LA 70570 | 337-555-0154 | Survey due | 2026-07-08 |   |
| LA-088 | Jennings Yard | 21 | 10.71.21.0/24 | CELL-ONLY | 745 Derrick Road, Trailer 1, Jennings, LA 70546 | 337-555-0155 | Survey due | 2026-07-10 | Lease up 12/31 |
| LA-112 | Gray Yard | 41 | 10.71.41.0/24 | BROADBAND | 118 Shell Yard Court, Trailer 1, Gray, LA 70359 | 985-555-0112 | Survey due | 2026-07-15 |   |
| LA-125 | Hammond Yard | 54 | 10.71.54.0/24 | BROADBAND | 4410 Strawberry Siding, Trailer 1, Hammond, LA 70403 | 985-555-0159 | Survey due | 2026-07-17 |   |
| LA-091 | Pineville Yard | 24 | 10.71.24.0/24 | CELL-ONLY | 907 Sawmill Cutoff, Trailer 1, Pineville, LA 71360 | 318-555-0170 | Survey due | 2026-07-22 |   |
| LA-130 | Ruston Yard | 59 | 10.71.59.0/24 | BROADBAND | 3120 Peach Shed Road, Trailer 1, Ruston, LA 71270 | 318-555-0101 | Not started |   |   |
| LA-116 | Minden Yard | 45 | 10.71.45.0/24 | BROADBAND | 560 Ordnance Loop, Trailer 1, Minden, LA 71055 | 318-555-0191 | Not started |   |   |
| TX-031 | Vidor Yard | 62 | 10.71.62.0/24 | BROADBAND | 2815 Pine Knot Road, Trailer 1, Vidor, TX 77662 | 409-555-0120 | Survey due | 2026-07-24 |   |
| TX-027 | Lufkin Yard | 58 | 10.71.58.0/24 | CELL-ONLY | 1933 Log Deck Road, Trailer 1, Lufkin, TX 75901 | 936-555-0164 | Survey due | 2026-07-29 |   |
| TX-040 | Cleveland Yard | 71 | 10.71.71.0/24 | BROADBAND | 704 Transfer Yard Road, Trailer 1, Cleveland, TX 77327 | 281-555-0129 | Not started |   |   |
| TX-044 | Mount Pleasant Yard | 75 | 10.71.75.0/24 | CELL-ONLY | 6150 Switchrack Road, Trailer 1, Mount Pleasant, TX 75455 | 903-555-0117 | Not started |   |   |
| TX-019 | Victoria Yard | 37 | 10.71.37.0/24 | BROADBAND | 3377 Caliche Pit Road, Trailer 1, Victoria, TX 77901 | 361-555-0114 | Not started |   | Was TX-006 |
| MS-014 | Picayune Yard | 43 | 10.71.43.0/24 | BROADBAND | 211 Tung Oil Road, Trailer 1, Picayune, MS 39466 | 601-555-0194 | Survey due | 2026-07-31 |   |
| MS-009 | Brookhaven Yard | 28 | 10.71.28.0/24 | CELL-ONLY | 1860 Creosote Road, Trailer 1, Brookhaven, MS 39601 | 601-555-0113 | Not started |   |   |
| MS-017 | Batesville Yard | 56 | 10.71.56.0/24 | BROADBAND | 490 Gin Switch Road, Trailer 1, Batesville, MS 38606 | 662-555-0119 | Not started |   |   |
| MS-020 | Waynesboro Yard | 66 | 10.71.66.0/24 | CELL-ONLY | 3028 Pole Yard Lane, Trailer 1, Waynesboro, MS 39367 | 601-555-0189 | Not started |   |   |
| AL-012 | Atmore Yard | 39 | 10.71.39.0/24 | BROADBAND | 825 Turpentine Still Road, Trailer 1, Atmore, AL 36502 | 251-555-0132 | Not started |   |   |
| AL-015 | Demopolis Yard | 52 | 10.71.52.0/24 | CELL-ONLY | 1407 Chalk Bluff Road, Trailer 1, Demopolis, AL 36732 | 334-555-0137 | Not started |   |   |
| AL-021 | Cullman Yard | 73 | 10.71.73.0/24 | BROADBAND | 2680 Poultry House Road, Trailer 1, Cullman, AL 35055 | 256-555-0109 | Not started |   |   |
| FL-006 | Crestview Yard | 35 | 10.71.35.0/24 | BROADBAND | 3915 Naval Stores Road, Trailer 1, Crestview, FL 32539 | 850-555-0186 | Not started |   |   |
| FL-010 | Marianna Yard | 60 | 10.71.60.0/24 | CELL-ONLY | 1144 Lime Sink Road, Trailer 1, Marianna, FL 32446 | 850-555-0128 | Not started |   | Trailer swap in August; survey after |
| GA-008 | Bainbridge Yard | 48 | 10.71.48.0/24 | BROADBAND | 730 Peanut Mill Road, Trailer 1, Bainbridge, GA 39819 | 229-555-0157 | Not started |   |   |
| GA-013 | Waycross Yard | 68 | 10.71.68.0/24 | BROADBAND | 2055 Railcar Shop Road, Trailer 1, Waycross, GA 31501 | 912-555-0108 | Not started |   |   |
| AR-011 | El Dorado Yard | 44 | 10.71.44.0/24 | CELL-ONLY | 1611 Brine Plant Road, Trailer 1, El Dorado, AR 71730 | 870-555-0171 | Not started |   |   |
| AR-016 | Stuttgart Yard | 57 | 10.71.57.0/24 | CELL-ONLY | 3440 Grain Leg Road, Trailer 1, Stuttgart, AR 72160 | 870-555-0178 | Not started |   |   |
| AR-019 | Conway Yard | 70 | 10.71.70.0/24 | BROADBAND | 590 Line Shack Road, Trailer 1, Conway, AR 72032 | 501-555-0198 | Not started |   |   |
| OK-007 | McAlester Yard | 40 | 10.71.40.0/24 | BROADBAND | 2230 Strip Pit Road, Trailer 1, McAlester, OK 74501 | 918-555-0162 | Not started |   |   |
| OK-012 | Duncan Yard | 64 | 10.71.64.0/24 | CELL-ONLY | 1702 Tank Battery Road, Trailer 1, Duncan, OK 73533 | 580-555-0190 | Not started |   |   |
| TN-005 | Savannah Yard | 55 | 10.71.55.0/24 | CELL-ONLY | 845 Barge Landing Road, Trailer 1, Savannah, TN 38372 | 731-555-0197 | Not started |   |   |
| TN-009 | Columbia Yard | 72 | 10.71.72.0/24 | BROADBAND | 3166 Phosphate Road, Trailer 1, Columbia, TN 38401 | 931-555-0131 | Not started |   |   |

**Sheet: Kit register**

| Kits received |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each phone carries a sticker with its role. The voice system matches MAC to extension, so phones are not interchangeable. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kit | Yard | Router serial | Router IMEI | SIM 1 ICCID (Gulfwave) | SIM 2 ICCID (Meridian) | Switch serial | AP MAC | Phone MAC: Superintendent | Phone MAC: Yard clerk | Phone MAC: Foremen's room | Phone MAC: Safety | Phone MAC: Conference | UPS serial |
| YOK3-0001 | LA-104 | CR54-2666834 | 355389704992840 | 8901120938785846250 | 8901391881767564604 | HS12-744827 | 6C:2F:80:28:39:44 | 00:9D:4A:4C:C1:6E | 00:9D:4A:67:00:68 | 00:9D:4A:14:2D:B5 | 00:9D:4A:27:A1:59 | 00:9D:4A:68:90:E7 | LI10-64982 |
| YOK3-0002 | Lab (Engineering) | CR54-2664698 | 356211959468577 | 8901282518596191738 | 8901492797909751831 | HS12-546027 | 6C:2F:80:7E:54:6E | 00:9D:4A:B6:9F:42 | 00:9D:4A:EB:F2:A3 | 00:9D:4A:13:04:01 | 00:9D:4A:D7:40:32 | 00:9D:4A:17:31:8F | LI10-77802 |
| YOK3-0003 | Stock | CR54-2623043 | 358151811311565 | 8901175551724294264 | 8901246198196016075 | HS12-130642 | 6C:2F:80:FD:52:E4 | 00:9D:4A:4C:93:71 | 00:9D:4A:14:C3:AF | 00:9D:4A:3C:E8:B5 | 00:9D:4A:CE:A6:E2 | 00:9D:4A:C2:06:6F | LI10-77903 |
| YOK3-0004 | Stock | CR54-2695812 | 351259748136046 | 8901610487283743006 | 8901820625596019592 | HS12-838609 | 6C:2F:80:A8:5E:7B | 00:9D:4A:17:FB:35 | 00:9D:4A:64:6A:79 | 00:9D:4A:69:FB:5C | 00:9D:4A:27:1F:6F | 00:9D:4A:DE:53:DE | LI10-42744 |
| YOK3-0005 | Held: UPS damaged in shipping, RMA open | CR54-2683632 | 355637742790823 | 8901444179822815648 | 8901479924503742894 | HS12-382281 | 6C:2F:80:DA:2A:1C | 00:9D:4A:9E:F6:0C | 00:9D:4A:0D:6D:7E | 00:9D:4A:42:C1:58 | 00:9D:4A:95:A0:E2 | 00:9D:4A:03:03:89 | LI10-43897 |
| YOK3-0006 | Stock | CR54-2624392 | 353660318258853 | 8901861706128819036 | 8901022123539927178 | HS12-463113 | 6C:2F:80:24:E9:EA | 00:9D:4A:C3:9F:23 | 00:9D:4A:41:B4:5F | 00:9D:4A:38:01:90 | 00:9D:4A:6D:95:DB | 00:9D:4A:0A:BE:6C | LI10-21666 |
| YOK3-0007 | LA-118 | CR54-2649447 | 351459455920656 | 8901505884017947004 | 8901796893095983950 | HS12-933368 | 6C:2F:80:83:AC:E6 | 00:9D:4A:FB:07:68 | 00:9D:4A:D7:01:57 | 00:9D:4A:48:FD:E6 | 00:9D:4A:BF:5D:D7 | 00:9D:4A:44:1B:17 | LI10-64472 |
| YOK3-0008 | LA-097 | CR54-2649323 | 352239738933841 | 8901581370319446042 | 8901686827240996284 | HS12-113958 | 6C:2F:80:49:66:02 | 00:9D:4A:90:40:0C | 00:9D:4A:00:65:A0 | 00:9D:4A:57:F5:28 | 00:9D:4A:E3:33:C2 | 00:9D:4A:DC:B3:A2 | LI10-17061 |
| YOK3-0009 | Stock | CR54-2686410 | 359359196368390 | 8901361782420383829 | 8901883502055193582 | HS12-541483 | 6C:2F:80:46:DA:1F | 00:9D:4A:53:92:2E | 00:9D:4A:21:08:F2 | 00:9D:4A:C5:0B:2A | 00:9D:4A:29:99:AB | 00:9D:4A:3E:44:EC | LI10-81151 |

**Sheet: Contacts**

| Contacts and lead times |   |   |   |   |
|---|---|---|---|---|
| For | Who | Phone | Email | Hours |
| NOC: SIMs, tunnels, phones, Wi-Fi, all first calls | NOC duty technician | 337-555-0142 or ext. 14357 | noc@techeridgeline.com | 24 x 7 |
| 911 records administrator | Alejandra Nelson | 337-555-0143 | a.nelson@techeridgeline.com | 7:00 AM to 5:00 PM Central, Mon to Fri |
| Engineering: design, configs, failed A12 to A14 | Ashley Mendoza | 337-555-0144 | a.mendoza@techeridgeline.com | 7:00 AM to 5:00 PM Central, Mon to Fri |
| Field lead | Emeka James | 337-555-0145 | e.james@techeridgeline.com | 6:00 AM to 4:30 PM Central, Mon to Fri |
| Safety (EHS) | Nicholas Gordon | 337-555-0146 | n.gordon@techeridgeline.com | On call 24 x 7 |
| Yard facilities: trailers, landlords, power | Ngozi Esposito | 337-555-0148 | n.esposito@techeridgeline.com | 7:00 AM to 4:00 PM Central, Mon to Fri |
| Lead times before the install date |   |   |   |   |
| Request | To | Latest | What to send |   |
| 911 record for the five extensions | 911 records administrator | 2 business days before | Yard ID, dispatchable location, five extensions |   |
| SIM activation, both SIMs | NOC | 1 business day before bench work | Both ICCIDs and router IMEI |   |
| Phone load | NOC | 1 business day before install | Yard ID, five phone MACs with roles |   |
| Wi-Fi controller entry | NOC | 1 business day before install | AP name and MAC |   |
| Trailer owner approval for the wall and floor holes | Yard facilities | Before the kit leaves the shop | Yard ID. Approval must be in writing. |   |

## YOK-3\_vendor\_install\_extracts.pdf

[Open the file](inputs/YOK-3_vendor_install_extracts.pdf) · PDF, 17 KB

```
--- page 1 of 6 ---
YOK-3 vendor install extracts. Compiled by TRLC Network & Voice Engineering, 5/18/2026, for internal use with the YOK-3 kit.
Page 1
1. Norrvik CR-540 cellular router
From: Norrvik CR-540 Hardware Installation Guide, doc. NV-540-HIG-07, chapters 2 and 3
Electrical and environment
Item
Value
Input
12 VDC, 1.5 A max, locking barrel connector. Supply: 100 to 240 VAC.
Operating temperature
-4 to 140 °F (-20 to 60 °C)
Clearance
1 in each side for air. Do not stack equipment on top.
Ground
M4 stud, rear. 14 AWG or larger to rack ground.
Rear panel
Left to right: GNSS (SMA), ANT1, ANT2, ANT3, ANT4 (SMA), ground stud, LAN4, LAN3, LAN2, LAN1, WAN, USB-A,
CONSOLE (USB-C), RESET, power.
Antennas
•
Connect an antenna to all four ANT ports before applying power. Running the modem into an open port can damage
the transmitter. The supplied stub antennas are for bench use.
•
SMA torque: 8 in-lb (0.9 N·m). Use a torque wrench. Turn the nut, never the cable.
•
Keep antennas at least 8 in (20 cm) from people while the router is powered.
SIM cards
1. Remove power. SIMs are not hot-swappable.
2. Remove the two screws on the SIM door, front left.
3. Insert each nano-SIM contacts down, clipped corner first, until it clicks. Slot 1 is the lower slot. Slot 2 is the upper
slot.
4. Refit the door. The router does not start the modem with the door off.
One modem serves both SIMs. Only one SIM is attached at a time, and signal readings are for the attached SIM.
Front panel lights
Light
State
Meaning
PWR
Green / blinking green / red
Running / starting (about 3 minutes) / fault
WAN
Green / blinking green / off
Wired link in use / wired link up but not in use / no wired link or
port shut
CELL
Green / amber / blinking / off
SIM 1 attached / SIM 2 attached / searching / no SIM or modem
off
SIGNAL (4 bars)
1 to 4 bars
RSRP below -110 / -110 to -101 / -100 to -90 / better than -90
dBm
VPN
Green / amber / off
All configured tunnels up / some up / none up
Factory defaults
LAN1 to LAN4: 192.168.1.0/24, router 192.168.1.1, DHCP on. Login name admin; unique password on the bottom
label. RESET held 10 seconds with power on restores factory settings and erases the configuration. It does not change
the software release.

--- page 2 of 6 ---
YOK-3 vendor install extracts. Compiled by TRLC Network & Voice Engineering, 5/18/2026, for internal use with the YOK-3 kit.
Page 2
2. CR-540 software and command reference
From: CR-540 Release Notes 7.4.3, doc. NV-RN-743, and Command Reference, doc. NV-540-CR-74
Upgrade path
From
To reach 7.4.x
7.3.2 or later
Direct
7.0.x to 7.3.1
Install 7.3.2 first, reload, then install 7.4.x. Going direct stops with ERR 114 incompatible base
image. The running release is not harmed.
•
Copy images to the root of a FAT32 USB drive.
•
Each install and reload takes about 6 minutes. Do not remove power during an install. PWR blinks green, then stays
green.
•
Configuration is kept across an upgrade.
Access
Console: USB-C, 115200 8N1. SSH: from any LAN port at the router address. Commands below are entered at the #
prompt.
Commands
Command
What it does or shows
show version
Running release, serial number, uptime
verify usb:<file> sha256
Prints the SHA-256 of a file on the USB drive
firmware install usb:<file>
Checks and installs an image. Follow with reload.
copy usb:<file> startup-config
Checks the file line by line, then stores it. Prints 0 errors if good, or the line
number of the first error. Takes effect at reload.
copy running-config startup-config
Saves changes made at the prompt
reload
Restarts. About 3 minutes without an install.
show interfaces brief
Each port: up, down or shut; speed
show wan status
Active path (wan, cell-sim1 or cell-sim2), standby path, hold timer
show cellular detail
SIM in use, carrier, registration, band, RSRP, RSRQ, SINR, IMEI, ICCID
cellular sim select 1 | 2 | auto
Moves the modem to a SIM and holds it there. auto gives control back to the
configuration. A manual selection survives a reload.
show ipsec summary
Each tunnel: UP or DOWN, peer, time up
show dhcp leases
Address, MAC, VLAN, host name
probe voice <ip> duration <s>
Sends voice-sized packets marked DSCP 46 over the active path. Reports
one-way delay, jitter, loss.
speedtest wan | cellular
Down and up, Mbps. cellular tests the SIM in use.
Expected output, show wan status
active path : wan            since 00:14:22
standby     : cell-sim1      attached, signal ok
hold timer  : idle           (failback hold 300 s)

--- page 3 of 6 ---
YOK-3 vendor install extracts. Compiled by TRLC Network & Voice Engineering, 5/18/2026, for internal use with the YOK-3 kit.
Page 3
3. Paxline P5M-15 antenna and CEP-5 entry plate
From: Paxline P5M Series Installation Sheet, doc. PX-1188 rev. D
Item
Value
Leads
Five, 15 ft (4.6 m), SMA male. C1 to C4 cellular, G GNSS. Do not extend or cut.
Mounting hole in bracket
1-1/8 in (29 mm)
Stud nut
44 in-lb (5 N·m)
SMA
8 in-lb (0.9 N·m)
Minimum bend radius
1 in (25 mm)
Ground plane
Not needed
Wind rating
150 mph
Where to mount
•
Upright, with the top of the housing at least 12 in above the roof edge and a clear view of the sky.
•
At least 36 in from air-conditioning units, motors and other antennas.
•
Not behind metal siding, parapets or screens.
•
All five leads must reach the router with slack for a drip loop. Plan on 13 ft of usable route.
Mounting
1. Feed the five leads through the bracket hole. Seat the foam gasket flat.
2. Fit the washer and nut from below. Tighten to 44 in-lb. Do not turn the housing.
3. Connect leads: C1 to ANT1, C2 to ANT2, C3 to ANT3, C4 to ANT4, G to GNSS.
CEP-5 entry plate
1. Drill one 1-1/4 in hole, sloping down toward the outside about 1/4 in across the wall.
2. Pass the leads one at a time. Close the split boot around them.
3. Leave a drip loop so the lowest point of the leads is below the plate.
4. Run sealant around the top and both sides of the plate. Leave the bottom edge open so water can drain.
Grounding
Bond the mounting bracket to the building grounding system with copper conductor, 10 AWG or larger, run as straight
and short as practical, as required by the electrical code for outdoor antennas.

--- page 4 of 6 ---
YOK-3 vendor install extracts. Compiled by TRLC Network & Voice Engineering, 5/18/2026, for internal use with the YOK-3 kit.
Page 4
4. Halden HS-1210P switch
From: Halden HS-1200 Series Quick Installation, doc. HLD-QI-1200-04
Item
Value
Ports
1 to 8: 10/100/1000 PoE+ (IEEE 802.3at), 30 W per port max. 9 and 10: 10/100/1000, no PoE.
PoE budget
124 W total
Mounting
1U, rack ears supplied
Default address
192.168.1.2/24, reachable from any port. Web page https://192.168.1.2
Default login
admin; unique password on the rear label. A new password is asked for at first login.
Start time
About 90 seconds
Load software
1. Open Maintenance > Software > Install. Choose the .bin file on the computer. Select Install.
2. The switch restarts itself. About 4 minutes. Check the release on the Status page.
Load a configuration
1. Open Maintenance > Configuration > Restore. Choose the .cfg file. Select Replace and restart.
2. The computer loses its connection when the file changes the address of the switch. This is normal.
Port lights
Light
Meaning
Left, green
Link, 1000 Mbps
Left, amber
Link, 10 or 100 Mbps. Check the cable.
Right, green
PoE on
Right, blinking amber
PoE refused: over budget or faulty device
Both off
No link, or port shut
5. Halden HA-620 access point
From: Halden HA-620 Quick Installation, doc. HLD-QI-620-02
Light
Meaning
Solid amber
Starting, about 2 minutes
Blinking blue
Looking for controller
Blinking blue and amber
Loading software, about 5 minutes. Do not unplug.
Solid blue
In service
Power: PoE+ only, 21.0 W max. Ceiling mount, flat, at least 12 in from metal ducts and light fixtures. MAC is on the back
label; record it before mounting.

--- page 5 of 6 ---
YOK-3 vendor install extracts. Compiled by TRLC Network & Voice Engineering, 5/18/2026, for internal use with the YOK-3 kit.
Page 5
6. Ostrava LI-1000R2N UPS
From: Ostrava LI Series User Manual, doc. OS-LI-UM-11
Item
Value
Rating
1000 VA / 700 W, 120 VAC, 5-15P plug
Weight
37 lb (16.8 kg)
Outlets
1 to 4 battery backed; 5 and 6 surge only
Recharge
90% in 4 hours from empty
Connect the battery
The battery ships with the red lead disconnected.
1. With the UPS unplugged, remove the front panel (two screws).
2. Push the red connector together until it clicks. A small spark is normal.
3. Refit the panel. Plug in and press ON. Charge at least 4 hours before relying on battery power.
Runtime at full charge, new battery
Load, W
50
100
125
150
200
300
500
700
Minutes
112
58
46
37
26
15
7
4
Network card
Default 192.168.1.3/24, web page https://192.168.1.3, login and password on the card label. Set address, mask and
gateway under Network > IPv4 > Static, then Apply.
Panel and alarms
Panel
Meaning
Green, ON LINE
Normal. Press the arrow key for load %, charge % and estimated runtime.
Amber, beep every 30 s
On battery
Amber, steady beep
Less than 2 minutes left
Red, REPLACE BATT
Battery disconnected or failed
Do not plug in heaters, laser printers or power tools.

--- page 6 of 6 ---
YOK-3 vendor install extracts. Compiled by TRLC Network & Voice Engineering, 5/18/2026, for internal use with the YOK-3 kit.
Page 6
7. Telmark T40 desk phone and C60 conference phone
From: Telmark T/C Series Quick Start, doc. TM-QS-30
First start
The phone learns its voice VLAN from the switch, gets an address, then asks the server named by the network for its
settings. First start includes a software load and up to two restarts. Allow 8 minutes. Do not unplug.
Screen or lamp
Meaning
Extension number and time; line key green
Registered, ready
Updating
Loading software. Do not unplug.
No provisioning server
The phone started before the server could be reached. It stops trying after 3
attempts.
Registering for more than 2 minutes
Reached the server, not accepted. Check that the MAC is loaded.
Line key red, blinking
Lost registration; keeps trying by itself
Red lamp on top
Voicemail waiting
Phone recovery (factory reset)
1. Leave the phone powered.
2. Hold Mute and Volume down together for 10 seconds, until the top lamp blinks red.
3. Let go. The phone restarts and repeats its first start.
Cabling
T40: wall jack to the port marked LAN. Computer to the port marked PC. Swapping them leaves the phone dead or off
the voice VLAN. C60: one port only.
Using the phone
To do this
T40
C60
Make a call
Lift the handset or press Speaker, dial, press Send
Press Call, dial, press Send
Hold / resume
Press Hold; press the blinking line key
Press Hold; press Resume
Transfer
Press Transfer, dial, wait for an answer, press
Transfer
Press Transfer, dial, wait for an answer, press
Transfer
Add a third person
Press Conf, dial, wait for an answer, press Conf
Press Conf, dial, wait for an answer, press Conf.
Up to 5 people.
Mute
Mute key; key is red while muted
Any of three Mute keys; ring is red while muted
Voicemail
Messages key, or dial *98
Dial *98
Volume
+ and - during a call, or while ringing for the ringer
+ and - on top
```

## YOK3-RTR-BASE\_rev3.cfg

[Open the file](inputs/YOK3-RTR-BASE_rev3.cfg) · CFG file, 2 KB

```
! =====================================================================
! YOK3-RTR-BASE  rev 3   2026-06-08   A. Mendoza
! Norrvik CR-540, release 7.4.x only. 7.3 and earlier reject this file.
!
! Replace every {{...}} value. Save as <HOSTNAME>.cfg in the root of a
! FAT32 USB drive. Yard values: workbook, Yard plan and VLAN-IP sheets.
! AP_MAC: Kit register. ADMIN_SECRET, PSK1, PSK2: vault.
! Delete the filled-in file from the laptop and the USB drive after load.
!
! CELL-ONLY yards: make the two edits marked [CELL-ONLY].
! =====================================================================
hostname {{HOSTNAME}}
system location "{{YARD_ID}} {{YARD_NAME}}"
system timezone America/Chicago
system ntp server 10.64.8.11
username trlcadmin role admin secret {{ADMIN_SECRET}}
no username admin
!
interface loopback0
 ip address {{LOOPBACK}}/32
!
interface wan
 description ISP-HANDOFF
 ip address dhcp
 route-metric 10
 ! [CELL-ONLY] add the line:  shutdown
!
cellular
 sim 1 carrier GULFWAVE apn trlc.gwfleet
 sim 2 carrier MERIDIAN apn trlc.mmbiz
 sim select auto
 sim auto prefer 1 fail-after 45
 route-metric 20
!
path-monitor
 target 198.51.100.10 source wan interval 5 fail-count 6
 failback hold 300
!
vlan 10 name DATA
 ip address {{NET3}}.1/26
 dhcp range {{NET3}}.11 {{NET3}}.62
 dhcp dns 10.64.8.11 10.65.8.11
vlan 20 name VOICE
 ip address {{NET3}}.65/27
 dhcp range {{NET3}}.70 {{NET3}}.94
 dhcp dns 10.64.8.11 10.65.8.11
 dhcp option 66 "https://10.64.20.15/prov"
vlan 30 name CREW
 ip address 192.168.30.1/24
 dhcp range 192.168.30.20 192.168.30.250
 dhcp dns 9.9.9.9
vlan 99 name MGMT
 ip address {{NET3}}.97/28
 dhcp range {{NET3}}.105 {{NET3}}.110
 dhcp reserve {{AP_MAC}} {{NET3}}.99
 dhcp option 43 "10.64.8.20"
!
interface lan1
 description TO-SWITCH-PORT-10
 trunk native 99 tagged 10 20 30
interface lan2
 description SERVICE-LAPTOP
 access vlan 99
interface lan3
 shutdown
interface lan4
 shutdown
!
ipsec tunnel 1
 description LAFAYETTE-DC
 peer 198.51.100.10
 local-id {{HOSTNAME}}
 pre-shared-key {{PSK1}}
 protect vlan 10 20 99 loopback0
ipsec tunnel 2
 description SHREVEPORT-DC
 peer 203.0.113.10
 local-id {{HOSTNAME}}
 pre-shared-key {{PSK2}}
 protect vlan 10 20 99 loopback0
!
qos
 class VOICE match dscp 46 priority 2000 kbps
 class CREW match vlan 30 limit 10000 kbps
!
firewall
 vlan 30 deny 10.0.0.0/8
 vlan 30 deny 172.16.0.0/12
 vlan 30 permit any
 vlan 30 block-when-active cellular
 ! [CELL-ONLY] delete the "block-when-active cellular" line above
!
snmp v3 group NOC-RO
logging host 10.64.8.30
end
```

## YOK3-SW-BASE\_rev3.cfg

[Open the file](inputs/YOK3-SW-BASE_rev3.cfg) · CFG file, 1 KB

```
! =====================================================================
! YOK3-SW-BASE  rev 3   2026-06-08   A. Mendoza
! Halden HS-1210P, release 3.2.x
! Same for BROADBAND and CELL-ONLY yards.
! Replace every {{...}} value. Save as <SW_HOSTNAME>.cfg.
! Rev 3: AP to port 1, MFP to port 7, port 8 shut, UPS card to port 9.
! =====================================================================
hostname {{SW_HOSTNAME}}
username trlcadmin privilege 15 secret {{ADMIN_SECRET}}
!
vlan 10
 name DATA
vlan 20
 name VOICE
vlan 30
 name CREW
vlan 99
 name MGMT
!
interface vlan 99
 ip address {{NET3}}.98 255.255.255.240
ip default-gateway {{NET3}}.97
!
lldp med voice-vlan 20 dscp 46
spanning-tree mode rstp
!
interface 1
 description J1-AP
 switchport trunk native 99 allowed 10,30,99
 poe enable max 30
interface range 2-5
 description J2-J5-DESK-PHONES
 switchport access vlan 10
 switchport voice vlan 20
 spanning-tree portfast
 poe enable max 15
interface 6
 description J6-CONFERENCE-PHONE
 switchport access vlan 10
 switchport voice vlan 20
 spanning-tree portfast
 poe enable max 15
interface 7
 description J7-MFP
 switchport access vlan 10
 spanning-tree portfast
 no poe enable
interface 8
 description SPARE
 shutdown
 no poe enable
interface 9
 description UPS-CARD
 switchport access vlan 99
interface 10
 description TO-ROUTER-LAN1
 switchport trunk native 99 allowed 10,20,30,99
!
no ip http server
ip https server
logging host 10.64.8.30
end
```
