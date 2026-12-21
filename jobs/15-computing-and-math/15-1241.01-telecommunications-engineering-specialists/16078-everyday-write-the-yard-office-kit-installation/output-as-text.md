# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LA-118\_Yard\_Staff\_Card.pdf

[Open the file](output/LA-118_Yard_Staff_Card.pdf) · PDF, 37 KB

```
Phones, Wi-Fi and 911
LA-118 Breaux Bridge Yard
Main number 337-555-0147
911
Pick up any phone in the trailer, dial 911, press Send. No 9 first.
In the briefing room: press Call, dial 911, press Send. Tell them where you are:
1480 Cane Haul Road, Trailer 1, Breaux Bridge, LA 70517
Phone dark, or its line key not steady green? Use a cell phone, and give the address yourself.
Never test with 911. Dial 933: a recording reads back the address 911 will get. Wrong address? Call the NOC.
Dialed 911 by mistake? Stay on the line and tell them.
Using the phones
Call
Lift the handset, dial, press Send. 10
digits for outside, 5 for company
extensions. No international calls.
Hold
Press Hold. To return, press the blinking
line key.
Transfer
Press Transfer, dial, wait for an answer,
press Transfer again.
Add a person Press Conf, dial, wait for an answer, press
Conf again.
Voicemail
Press Messages or dial *98. Red lamp on
top means a message is waiting. The first
time, it asks you to choose a PIN.
Line key
Green: ready. Blinking red: lost its
connection. It keeps trying by itself.
Extensions and Wi-Fi
20471
Superintendent
20472
Yard clerk
20473
Foremen’s room
20474
Safety
20475
Briefing room
10000
Lafayette office, Mon to Fri, 6 AM to 6 PM
Calls to the main number ring the yard clerk first, then
the superintendent after 3 rings.
Briefing room phone: press Call, dial, press Send. After
Hold, press Resume. Up to 5 people on one call.
Wi-Fi TRLC-Corp: company laptops.
Wi-Fi TRLC-Crew: personal phones. Internet only. Ask the
yard clerk for the passphrase. It changes every quarter;
the NOC sends the clerk the new one.
If the power goes out
• Phones, Wi-Fi and internet keep running on a battery
for about 45 minutes (30 at least). The lights,
computers and printer do not.
• A beep every 30 seconds is normal. It means “on
battery”. A steady beep means under 2 minutes left:
finish your call.
• When the battery is empty the phones are dead. Use a
cell phone, for 911 too.
• Power back? Wait 15 minutes. If a phone has no green
line key by then, call the NOC.
If the internet goes out
• Do nothing. The system switches to cellular by itself in
about 2 minutes. The call you are on will drop. When
the line key is green, dial again.
• Phones, 911 and TRLC-Corp then work as usual, maybe
slower. TRLC-Crew stays off until the cable internet is
back.
• When it comes back, the system waits 5 minutes, then
switches by itself.
• Phones still out after 10 minutes, or no TRLC-Crew for
an hour? Call the NOC.
Leave these alone
• The cabinet in the comm closet and everything in it. Do
not unplug or restart anything. Keep 2 ft clear in front.
• The outlet beside the cabinet and breaker 8, marked
COMM. Plug nothing else in there: no heater, printer or
tool.
• The antenna on the east end and the green wires along
the skirting. Watch them when mowing.
• The ceiling Wi-Fi unit, and each phone at its own desk.
Do not swap or move phones.
• Phone cords: wall to LAN, computer to PC.
Who to call
Phones, Wi-Fi, internet, anything on this card: the NOC help desk, day or night
Dial 14357     From a cell phone: 337-555-0142
Say “LA-118 Breaux Bridge.”
Trailer or power: Ngozi Esposito, 337-555-0148, Mon to Fri, 7 AM to 4 PM. Other times: NOC.
Teche Ridge Line Constructors, Inc., Network & Voice Engineering
Made for LA-118 with TP-231 Rev 0, June 2026
```

## TP-231\_YOK-3\_Installation\_Procedure\_Rev0.docx

[Open the file](output/TP-231_YOK-3_Installation_Procedure_Rev0.docx) · Word document, 526 KB

| Document    | TP-231                                     | Revision | 0                  |
|-------------|--------------------------------------------|----------|--------------------|
| Equipment   | YOK-3, engineering workbook rev 3          | Status   | Draft for approval |
| Prepared by | Layla Stevens, Network & Voice Engineering | Date     | 6/18/2026          |

##### Revision history

| **Rev** | **Date**  | **By**     | **Change**                                                                        |
|---------|-----------|------------|-----------------------------------------------------------------------------------|
| 0       | 6/18/2026 | L. Stevens | First issue. Built to workbook rev 3, SK-231 Rev 3 and base configurations rev 3. |

##### Approval

| **Role**                             | **Name**        | **Signature** | **Date** |
|--------------------------------------|-----------------|---------------|----------|
| Manager, Network & Voice Engineering | Angela Alvarez  |               |          |
| Safety (EHS)                         | Nicholas Gordon |               |          |

#### 1. Purpose and scope

This procedure puts one YOK-3 Yard Office Communications Kit into one yard trailer: a router with two cellular SIMs, a switch, a battery unit (UPS), a Wi-Fi access point and five phones. It starts with the requests made before the bench day and ends with a signed acceptance record.

It applies to every yard on the Yard plan sheet of the workbook. A BROADBAND yard uses the ISP circuit first and SIM 1, then SIM 2, as backup. A CELL-ONLY yard uses SIM 1 first and SIM 2 as backup. Steps for one type only start with **BROADBAND only** or **CELL-ONLY only**. All other steps are for both.

It does not cover electrical panel or receptacle work, the ISP’s own installation, setup of the printer (MFP) or office computers, or moving LA-104 to the rev 3 port map.

Work the steps in number order. The acceptance tests keep their workbook numbers (A1 to A17), which are **not** the order to run them. A name in angle brackets, such as \<net3\>, changes from yard to yard; its value is in Appendix A.

#### 2. References

If two of these disagree, the engineering workbook governs. For the shape of a particular trailer, the site survey governs over SK-231.

| **Document**                                             | **Revision**                           | **Use it for**                                                           |
|----------------------------------------------------------|----------------------------------------|--------------------------------------------------------------------------|
| YOK-3 engineering workbook                               | Rev 3, 6/8/2026                        | Port map, addresses, dial plan, tests, yard plan, kit register, contacts |
| SK-231, YOK-3 one-line and layout, sheets 1 and 2        | Rev 3, 6/8/2026                        | Wiring, bonding, cabinet and trailer layout                              |
| YOK3-RTR-BASE_rev3.cfg                                   | Rev 3, 6/8/2026                        | Router configuration                                                     |
| YOK3-SW-BASE_rev3.cfg                                    | Rev 3, 6/8/2026                        | Switch configuration                                                     |
| Yard site survey for \<yard ID\>, Form NV-14             | Form rev. 2; survey date in Appendix A | This trailer: signal, power, cable lengths, access                       |
| YOK-3 vendor install extracts                            | Compiled 5/18/2026                     | All vendor data below, in one file                                       |
| Norrvik CR-540 Hardware Installation Guide               | NV-540-HIG-07                          | Router hardware and lights                                               |
| Norrvik CR-540 Release Notes 7.4.3 and Command Reference | NV-RN-743; NV-540-CR-74                | Router software and commands                                             |
| Paxline P5M Series Installation Sheet                    | PX-1188 rev. D                         | Antenna and entry plate                                                  |
| Halden HS-1200 and HA-620 Quick Installation             | HLD-QI-1200-04; HLD-QI-620-02          | Switch; access point                                                     |
| Ostrava LI Series User Manual                            | OS-LI-UM-11                            | UPS                                                                      |
| Telmark T/C Series Quick Start                           | TM-QS-30                               | Phones                                                                   |

Do not work from the LA-104 pilot notes or any rev 2 file. The port map and one test limit changed after the pilot.

#### 3. Crew and time

Bench work takes one technician. Site work takes **two technicians for the whole visit**. Nobody works on the ladder or lifts the cabinet alone.

| **Person**        | **Must be able to**                                                                                                                                                         |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lead technician   | Use SSH and a web browser to load and check network equipment; read the vault entries in 6.8; measure voltage and resistance with a multimeter; sign the acceptance record. |
| Second technician | Terminate and test Cat 6 to T568B; crimp 6 and 10 AWG lugs.                                                                                                                 |
| Both              | Set up and work from an extension ladder; lift as a pair; use a drill.                                                                                                      |

| **Stage**                                        | **People** | **Working time**                                                     |
|--------------------------------------------------|------------|----------------------------------------------------------------------|
| Bench (6.6 to the end of section 6)              | 1          | 3 hr hands-on, plus UPS charging: 4 hr at least, overnight is better |
| Arrive, JSA, checks before drilling (7.1 to 7.9) | 2          | 0 hr 35 min                                                          |
| Cabinet, antenna, bonding (7.10 to 7.40)         | 2          | 1 hr 35 min                                                          |
| Seven cable drops (7.41 to 7.47)                 | 2          | 1 hr 30 min (3 hr for one person)                                    |
| Fit and connect equipment (7.48 to 7.60)         | 2          | 0 hr 20 min                                                          |
| Start-up (section 8)                             | 2          | 1 hr                                                                 |
| Remaining tests (section 9)                      | 2          | 0 hr 35 min                                                          |
| Close-out (section 11)                           | 2          | 0 hr 25 min                                                          |
| **Site total**                                   | **2**      | **6 hr**, not counting travel or lunch                               |

#### 4. Safety

- Hold a job safety analysis (JSA) with everyone on site before work starts and again if the work changes.

- Keep people, ladders, tools and materials at least 10 ft from overhead electric lines, including the service drop to the trailer.

- Set extension ladders on firm, level ground at 4 to 1, tied or held, 3 ft above the landing or support point. Three points of contact.

- Do not work outside on a ladder in lightning, rain or wind above 25 mph.

- Network technicians do not open electrical panels. Panel work is for a licensed electrician.

- Anyone can stop the job.

##### Hazards of this job

| **Hazard**                                     | **What the crew does**                                                                                                                                                                                          |
|------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fall from the ladder at the gable              | Use an extension ladder with a stabilizer. One climbs, the other holds the foot. Nobody goes on the roof. Assemble the antenna on the ground.                                                                   |
| Overhead electric lines                        | Find the service pole and every overhead line before the ladder comes off the truck. Keep ladder, bracket and conductor 10 ft away while carrying and raising them. Do not throw or whip the bonding conductor. |
| Hidden wiring or pipe behind a hole            | Use the stud and wire finder on every hole before drilling. If it shows a wire, do not drill.                                                                                                                   |
| Drill breaking through; metal skin edges; dust | Keep the second person clear of the outside face while drilling. Wear glasses and gloves. Vacuum before equipment goes in.                                                                                      |
| Lifting: cabinet 48 lb, UPS 37 lb              | Two people on the cabinet. Keep the UPS at waist height and fit it in the bottom of the cabinet first.                                                                                                          |
| Shock, or damage, from unbonded equipment      | Nothing is energized until both bonds and the receptacle pass (hold point 3). The UPS has a live battery: its outlets can be live with the plug out. Leave it off until 8.7.                                    |
| Radio energy from the antenna                  | Keep at least 8 in from any antenna while the router is powered.                                                                                                                                                |
| Heat, insects and snakes near the skirting     | Carry water and take breaks. Look before reaching under or behind the skirting.                                                                                                                                 |
| Yard traffic                                   | Set the ladder and vehicles clear of truck routes. Agree the work area with the yard superintendent in the JSA.                                                                                                 |

**PPE:** safety-toed boots, hard hat and high-visibility vest outside; safety glasses for all drilling, cutting and crimping; cut-resistant gloves for metal skin, raceway and lifting. Hard hat stays on for both people during ladder work.

**In an emergency on site,** call 911 from a cell phone until hold point 5 is initialed. Give this address: \<911 location\>. Then call Safety (EHS), Nicholas Gordon, 337-555-0146, on call 24 x 7.

#### 5. Tools, test equipment and materials

##### Tools

- Extension ladder with stabilizer, sized for \<antenna spot\>; step ladder for inside

- Drill; 1-1/4 in bit long enough for the wall (6 in or more); 1/2 in bit for the floor; pilot bits 3/16 in (5/16 lags) and 5/32 in (1/4 lags); drivers and sockets for the lags and \#12 screws

- Torque screwdriver or wrench with 8 in-lb SMA head; torque wrench set to 44 in-lb for the antenna stud nut

- Crimper for 6 and 10 AWG lugs; cable cutter; Cat 6 strippers and punch-down tool; fish tape

- Level, tape measure, pencil, stud and wire finder, label maker, vacuum

- Laptop with Ethernet port, SSH client, web browser and vault access; USB-C cable (console, fallback)

- Second company laptop and a cell phone, for tests A7, A9 and A16

- Camera (phone) and a printed copy of Appendix C

##### Test equipment

- Multimeter with a low-ohm range that can be zeroed, plus a 75 ft extension test lead (the bar and the IBT are at opposite ends of the trailer)

- Receptacle tester

- Cable tester that checks wiremap (including split pairs) and qualifies to 1000BASE-T

- Handheld cell signal meter that reads RSRP and SINR for Gulfwave and Meridian

- Stopwatch (phone)

##### Materials: one kit, one yard

| **BOM**                                            | **Item**                                                                                                                  | **Make / part**             | **Qty**                     |
|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-----------------------------|-----------------------------|
| 1                                                  | Wall cabinet, 9U, swing-out                                                                                               | Brandt WSC-9U18             | 1                           |
| 2                                                  | Plywood backer, 3/4 in fire-rated, 24 x 24 in                                                                             | TRLC stock 60-1142          | 1                           |
| 3                                                  | Wood screw, \#12 x 2-1/2 in                                                                                               | stock                       | 8                           |
| 4                                                  | Lag screw, 5/16 x 3 in, with washer                                                                                       | stock                       | 4                           |
| 5                                                  | Cellular router with supply, 4 stub antennas, USB-C cord                                                                  | Norrvik CR-540              | 1                           |
| 6                                                  | Antenna, five 15 ft leads                                                                                                 | Paxline P5M-15              | 1                           |
| 7                                                  | Eave bracket with ground stud and four 1/4 x 3 in lags                                                                    | TRLC ABR-2                  | 1                           |
| 8                                                  | Cable entry plate with boot                                                                                               | Paxline CEP-5               | 1                           |
| 9                                                  | Switch, 8 PoE+ and 2 x GE, with rack ears                                                                                 | Halden HS-1210P             | 1                           |
| 10                                                 | Patch panel, Cat 6, 12 port, 1U                                                                                           | Brandt PP6-12               | 1                           |
| 11                                                 | UPS, 1000 VA / 700 W, 2U, with network card                                                                               | Ostrava LI-1000R2N          | 1                           |
| 12                                                 | Wi-Fi 6 access point with mount plate                                                                                     | Halden HA-620               | 1                           |
| 13                                                 | IP desk phone                                                                                                             | Telmark T40                 | 4                           |
| 14                                                 | IP conference phone                                                                                                       | Telmark C60                 | 1                           |
| 15                                                 | SIM, Gulfwave Wireless (slot 1)                                                                                           | carrier                     | 1                           |
| 16                                                 | SIM, Meridian Mobile (slot 2)                                                                                             | carrier                     | 1                           |
| 17                                                 | Cable, Cat 6 UTP, CMR, blue, 500 ft                                                                                       | stock                       | 1 box                       |
| 18                                                 | Jack, Cat 6, with surface box (7 used, 1 spare)                                                                           | stock                       | 8                           |
| 19                                                 | Surface raceway, 1 in, 6 ft stick, with fittings                                                                          | stock                       | 20                          |
| 20                                                 | Patch cord, Cat 6, 1 ft                                                                                                   | stock                       | 7                           |
| 21                                                 | Patch cord, Cat 6, 3 ft                                                                                                   | stock                       | 3                           |
| 22                                                 | Patch cord, Cat 6, 7 ft                                                                                                   | stock                       | 7                           |
| 23                                                 | Shelf, vented, 2U                                                                                                         | Brandt VS-2U                | 1                           |
| 24                                                 | Horizontal cable manager, 1U                                                                                              | Brandt HM-1                 | 1                           |
| 25                                                 | Vented blank, 1U                                                                                                          | Brandt VB-1                 | 2                           |
| 26                                                 | Cabinet ground bar kit                                                                                                    | Brandt GB-6                 | 1                           |
| 27                                                 | Copper conductor, 6 AWG, green, stranded                                                                                  | stock                       | 60 ft (see note)            |
| 28                                                 | Copper conductor, 10 AWG, green                                                                                           | stock                       | 75 ft                       |
| 29                                                 | Compression lug: 2-hole 6 AWG, and ring 10 AWG                                                                            | stock                       | 2 of each                   |
| 30                                                 | Sealant, exterior, neutral-cure silicone                                                                                  | stock                       | 1 tube                      |
| 31                                                 | Label cartridge, 1/2 in, black on white                                                                                   | stock                       | 1                           |
| 32                                                 | USB drive, 16 GB, FAT32                                                                                                   | stock                       | 1                           |
| 33                                                 | Card holder, letter, wall mount                                                                                           | stock                       | 1                           |
| **Not numbered on the BOM. Draw from shop stock.** |                                                                                                                           |                             |                             |
| –                                                  | Bonding jumper, green copper, 14 AWG or larger, ring terminals: cabinet frame, router (M4 stud), switch, UPS, patch panel | stock                       | 5, less any in the GB-6 kit |
| –                                                  | Tag, “NO 911 - DO NOT USE”                                                                                                | stock                       | 5                           |
| –                                                  | Yard staff card for \<yard ID\>, laminated                                                                                | Network & Voice Engineering | 1                           |

**Note on item 27:** the 6 AWG runs in one piece from the cabinet to the IBT. Compare 60 ft with \<6 AWG route\> before the kit leaves the shop. If the margin is less than 5 ft, take a 75 ft length.

#### 6. Before the site visit

##### Requests

The lead technician makes these requests. All values are in Appendix A. “Business day” is Monday to Friday, not a holiday.

6.1 Send the **911 record** request to Alejandra Nelson, 911 records administrator, 337-555-0143, a.nelson@techeridgeline.com, **at least 2 business days before the install date**. Give the yard ID, the dispatchable location \<911 location\> and the five extensions: \<supt ext\>, \<clerk ext\>, \<foremen ext\>, \<safety ext\>, \<conference ext\>.

6.2 Send the **SIM activation** request for both SIMs to the NOC, 337-555-0142, noc@techeridgeline.com, **at least 1 business day before bench work**. Give \<SIM 1 ICCID\>, \<SIM 2 ICCID\> and \<router IMEI\>.

6.3 Send the **phone load** request to the NOC **at least 1 business day before the install date**. Give the yard ID and the five phone MACs with their roles, \<phone MACs\>.

6.4 Send the **Wi-Fi controller** request to the NOC **at least 1 business day before the install date**. Give \<AP name\> and \<AP MAC\>.

6.5 Get a copy of the trailer owner’s **written approval** from Yard facilities, Ngozi Esposito, 337-555-0148, n.esposito@techeridgeline.com, **before the kit leaves the shop**. It must cover one 1-1/4 in wall hole, one 1/2 in floor hole, and how the raceway passes through interior partitions.

##### Bench: unpack and check

6.6 Lay the kit out and check it against the materials list in section 5.

6.7 Compare the labels with the kit register row for \<kit\>: router serial and IMEI, both SIM ICCIDs, switch serial, AP MAC, UPS serial, and the MAC and role sticker on each phone.

**You should see:** every number matches Appendix A. If one does not, correct the register and send the right number to whoever got the request. The voice system matches each phone’s MAC to one extension, so phones cannot be swapped between rooms.

6.8 Check that you can open the vault entries below.

| **Vault entry**      | **Holds**                                   | **Used at**                         |
|----------------------|---------------------------------------------|-------------------------------------|
| YOK3-ADMIN           | Login for router and switch, user trlcadmin | 6.20, 6.45, 6.56, start-up          |
| YOK3-UPS             | UPS network card login                      | 6.15, if the label login is refused |
| YOK3-PSK-\<yard ID\> | Keys for the two tunnels                    | 6.20                                |
| YOK3-CREW-WIFI       | TRLC-Crew passphrase                        | 9.7                                 |

##### Bench: UPS, first thing

Do this first so the UPS charges while you do everything else.

6.9 With the UPS unplugged, remove the front panel (two screws).

6.10 Push the two halves of the red battery connector together until they click. A small spark is normal.

6.11 Refit the front panel.

6.12 Plug the UPS into a wall receptacle and press ON.

**You should see:** green, ON LINE. Red, REPLACE BATT means the red connector is not fully home.

6.13 Set the laptop’s Ethernet port to address 192.168.1.50, mask 255.255.255.0, no gateway.

6.14 Connect the laptop to the UPS network card with a patch cord and open this page:

https://192.168.1.3

6.15 Log in with the name and password on the card label. If they are refused, use vault entry YOK3-UPS.

6.16 Open Network \> IPv4 \> Static, enter these values, then select Apply:

Address \<net3\>.100

Mask 255.255.255.240

Gateway \<net3\>.97

The page stops answering because the address has changed. This is normal. The card’s software stays at release 2.0 as shipped.

6.17 Leave the UPS on charge for **at least 4 hours**, or overnight.

##### Bench: files

6.18 Copy these files from the share to the root of the kit’s USB drive (FAT32 only; the router reads nothing else). Copy the .sha256 file beside each image too.

\\trlc-files\telecom\YOK-3\software\cr540-7.3.2.img

\\trlc-files\telecom\YOK-3\software\cr540-7.4.3.img

6.19 Copy the switch image and both base configurations to the laptop:

\\trlc-files\telecom\YOK-3\software\hs1210p-3.2.1.bin

\\trlc-files\telecom\YOK-3\config\YOK3-RTR-BASE_rev3.cfg

\\trlc-files\telecom\YOK-3\config\YOK3-SW-BASE_rev3.cfg

**CAUTION:** The filled-in configurations contain the admin password and the tunnel keys. Keep them only on this laptop and this USB drive. Never email them or put them on the share.

6.20 In a plain text editor, replace every {{...}} value in both files, braces included:

| **In the file**            | **Replace with**                                           | **Router** | **Switch** |
|----------------------------|------------------------------------------------------------|------------|------------|
| {{HOSTNAME}}               | \<router hostname\> (3 places)                             | Yes        | –          |
| {{SW_HOSTNAME}}            | \<switch hostname\>                                        | –          | Yes        |
| {{YARD_ID}}, {{YARD_NAME}} | \<yard ID\>, \<yard name\>                                 | Yes        | –          |
| {{LOOPBACK}}               | \<loopback\>, without the /32 (the file already has it)    | Yes        | –          |
| {{NET3}}                   | \<net3\>. Built from the yard’s **index**, not its number. | Yes        | Yes        |
| {{AP_MAC}}                 | \<AP MAC\>                                                 | Yes        | –          |
| {{ADMIN_SECRET}}           | Vault entry YOK3-ADMIN                                     | Yes        | Yes        |
| {{PSK1}}, {{PSK2}}         | Vault entry YOK3-PSK-\<yard ID\>                           | Yes        | –          |

6.21 **CELL-ONLY only:** in the router file, under interface wan, add this line below route-metric 10:

shutdown

6.22 **CELL-ONLY only:** in the router file, under firewall, delete this line. If it stays, the crew Wi-Fi never works at a cell-only yard.

vlan 30 block-when-active cellular

At a BROADBAND yard make neither edit.

6.23 Search each file for {{.

**You should see:** one hit in each file, in the comment near the top that says “Replace every {{...}} value”. Any other hit is a value you missed.

6.24 Save the router file to the root of the USB drive as \<router hostname\>.cfg. Check that the editor did not add .txt.

6.25 Save the switch file on the laptop as \<switch hostname\>.cfg.

##### Bench: router

6.26 With the router unplugged, remove the two screws on the SIM door, front left.

6.27 Insert the Gulfwave SIM in **slot 1, the lower slot**: contacts down, clipped corner first, until it clicks.

6.28 Insert the Meridian SIM in **slot 2, the upper slot**, the same way.

6.29 Refit the SIM door. The modem does not start with the door off.

**CAUTION:** Never power the router with an ANT port open. It can destroy the transmitter. Remove power before you take an antenna off.

6.30 Screw the four stub antennas onto ANT1 to ANT4.

6.31 Set the laptop’s Ethernet port back to automatic address (DHCP).

6.32 Connect the laptop to router **LAN2**. Use LAN2 for all work on this router. The configuration shuts LAN3 and LAN4 and turns LAN1 into the switch trunk.

6.33 Connect the router supply and plug it in. Lock the barrel connector.

**You should see:** PWR blinks green for about 3 minutes, then stays green.

6.34 Log in. The password is on the router’s bottom label.

ssh admin@192.168.1.1

6.35 Check the running release:

show version

**You should see:** 7.2.6 as shipped, and serial \<router serial\>. From 7.0.x to 7.3.1, do every step below. From 7.3.2 or later, skip to 6.39. At 7.4.3, skip to 6.42.

6.36 Put the USB drive in the router and print the first image’s checksum:

verify usb:cr540-7.3.2.img sha256

**You should see:** the same value as in the .sha256 file for that image. If it differs, copy the file again. Do not install it.

**CAUTION:** Do not remove power during an install.

6.37 Install the first image. Going straight from 7.2.x to 7.4.3 stops with ERR 114.

firmware install usb:cr540-7.3.2.img

6.38 Restart the router:

reload

**You should see:** PWR blinks green, then stays green, in about 6 minutes for install and reload. Log in again: show version reports 7.3.2.

6.39 Print the second image’s checksum and compare it with its .sha256 file:

verify usb:cr540-7.4.3.img sha256

6.40 Install the second image:

firmware install usb:cr540-7.4.3.img

6.41 Restart the router:

reload

**You should see:** about 6 minutes, then show version reports 7.4.3.

6.42 Load the configuration:

copy usb:\<router hostname\>.cfg startup-config

**You should see:** 0 errors. If it gives a line number, open the file at that line, look for a brace or a missed value, save it and repeat this step.

6.43 Restart the router:

reload

**You should see:** about 3 minutes, PWR steady green. The SSH session drops because the router’s address has changed.

6.44 Renew the laptop’s address (Windows Command Prompt):

ipconfig /release

ipconfig /renew

**You should see:** an address from \<net3\>.105 to \<net3\>.110.

6.45 Log in with vault entry YOK3-ADMIN. The old admin login no longer exists. Accept the new host key if asked.

ssh trlcadmin@\<net3\>.97

6.46 Check the ports:

show interfaces brief

**You should see:** lan2 up; lan1 down (nothing is plugged in yet); lan3 and lan4 shut. WAN is down at a BROADBAND yard and **shut** at a CELL-ONLY yard. If WAN is wrong, go back to 6.21.

6.47 Check SIM 1:

cellular sim select 1

show cellular detail

**You should see:** CELL light green. SIM 1, Gulfwave, registered, ICCID \<SIM 1 ICCID\>. If CELL keeps blinking, the SIM is not active: call the NOC. There is no signal limit on the bench.

6.48 Check the tunnels on SIM 1:

show ipsec summary

**You should see:** Tunnel 1 UP, peer 198.51.100.10, and Tunnel 2 UP, peer 203.0.113.10. VPN light green.

6.49 Check SIM 2:

cellular sim select 2

show cellular detail

**You should see:** within about 2 minutes, CELL light amber. SIM 2, Meridian, registered, ICCID \<SIM 2 ICCID\>.

6.50 Check the tunnels on SIM 2:

show ipsec summary

**You should see:** one tunnel UP, then the other. VPN light amber, then green.

**CAUTION:** A manual SIM selection survives a reload. If you skip the next step, the yard goes into service stuck on SIM 2.

6.51 Give SIM control back to the router:

cellular sim select auto

**You should see:** CELL light goes back to green (SIM 1). Give it up to 5 minutes.

##### Bench: switch

6.52 Set the laptop’s Ethernet port to address 192.168.1.50, mask 255.255.255.0, no gateway.

6.53 Connect the laptop to any switch port. Nothing else is connected to the switch.

6.54 Plug in the switch and wait about 90 seconds.

6.55 Open this page and accept the certificate warning:

https://192.168.1.2

6.56 Log in as admin with the password on the rear label. When it asks for a new password, use the one in vault entry YOK3-ADMIN.

6.57 In a Windows Command Prompt, print the image’s checksum and compare it with its .sha256 file:

certutil -hashfile hs1210p-3.2.1.bin SHA256

6.58 Open Maintenance \> Software \> Install, choose hs1210p-3.2.1.bin and select Install.

**You should see:** the switch restarts itself in about 4 minutes. The Status page then shows release 3.2.1.

6.59 Open Maintenance \> Configuration \> Restore, choose \<switch hostname\>.cfg and select Replace and restart.

**You should see:** the page stops answering. This is normal. The switch address is now \<net3\>.98.

6.60 Set the laptop’s Ethernet port back to automatic address (DHCP) and connect it to router LAN2.

6.61 Connect router LAN1 to switch port 10 with a 3 ft patch cord.

6.62 Open this page and log in as trlcadmin with vault entry YOK3-ADMIN. Only https works.

https://\<net3\>.98

**You should see:** the Status page, with name \<switch hostname\> and release 3.2.1.

6.63 Connect the UPS network card to switch port 9 with a 3 ft patch cord and open this page:

https://\<net3\>.100

**You should see:** the UPS login page. If not, go back to the UPS steps and check the address, mask and gateway.

##### Bench: clean up and pack

6.64 Delete the filled-in configurations from the laptop and empty the recycle bin.

6.65 Delete \<router hostname\>.cfg from the USB drive.

6.66 Unplug the router, **then** take off the stub antennas. Leave both SIMs in.

6.67 Label the router, switch, access point and UPS with their names: \<router hostname\>, \<switch hostname\>, \<AP name\>, \<UPS name\>.

6.68 Check the UPS charge. Press the arrow key on its panel.

**You should see:** 100%. If it is lower, leave it on charge and pack it last.

6.69 Turn the UPS off and unplug it. Leave its battery connected. Pack it so nothing can press ON.

6.70 Read the \<hole approval\> and \<access\> rows of Appendix A and the survey notes, and load what they call for.

6.71 Check by phone or email that the four requests in 6.1 to 6.4 are done.

HOLD POINT 1. The kit does not leave the shop until: the written hole approval is in the truck; both SIMs, both tunnels, the switch and the UPS card passed on the bench; the UPS is charged; and the 911 record, phone load and Wi-Fi entry are confirmed done. Initial in Appendix C.

#### 7. Installation

(picture: Plan of a 12 by 44 ft trailer showing jacks J1 to J7, the cabinet in the comm closet at the east end, the antenna at the northeast corner, and both bonding conductors running along the south side to the IBT near the west end.)

*Figure 1. Usual trailer layout, after SK-231 Rev 3 sheet 2. Not to scale. Wall jacks are 18 in above the floor. Where the trailer differs, use the site survey.*

##### Arrive and check

7.1 Meet \<superintendent\> and follow \<access\>.

7.2 Hold the JSA with everyone on site. Cover section 4 and \<overhead lines\>. Agree where the ladder goes and where trucks stay out.

7.3 Walk the trailer with the survey and Figure 1. Find \<cabinet wall\>, \<antenna spot\>, \<receptacle\>, \<IBT location\> and all seven jack positions.

7.4 Check that existing phones or network, if there are any (\<existing service\>), stay in service until this kit passes all its tests.

7.5 Find and mark the studs at the cabinet wall. They must be 16 in on center.

7.6 Hold the cabinet in its planned place, two people, and open the door and swing the body all the way.

**You should see:** 24 in clear in front, and nothing in the way of door or body: door trim, light fixture, wall. If it hits, move the spot by one stud and check again **before** any hole is made.

**WARNING:** Fall and electrocution hazard. Keep the ladder 10 ft from overhead lines. Set it at 4 to 1 on firm ground, held by the second person. No ladder work in lightning, rain or wind above 25 mph.

7.7 Climb to the **exact** place the antenna will go (\<antenna spot\>) and read the handheld meter for both carriers. Nothing in the kit needs power for this.

**You should see:** for **each** carrier, RSRP –105 dBm or better (closer to zero) and SINR 5 dB or better. Compare with \<survey signal\>. If a carrier fails, try other places on the same gable that keep the limits in 7.8. If no place passes, stop and call the NOC. Do not drill.

7.8 Check the antenna place against these limits: top of antenna at \<antenna height\> or higher; at least 36 in from any A/C unit, motor or other antenna; not behind metal; within 13 ft of lead to the router by way of the entry hole.

7.9 Run the stud and wire finder over the entry hole position (below the bracket, inside the comm closet, above the cabinet) and the floor hole position.

**You should see:** no stud, wire or pipe at either one.

HOLD POINT 2. Do not drill until: the JSA is done; the written hole approval is in your hand and covers these holes; the cabinet swings clear; both carriers pass at the antenna spot; and the finder shows both hole positions clear. Initial in Appendix C.

##### Cabinet and UPS

7.10 Mark a level line 66 in above the floor. This is the top of the cabinet.

7.11 Hold the plywood backer level, centered on the two studs, at the height that puts the cabinet in the middle of it.

7.12 Fasten the backer to the studs with eight \#12 x 2-1/2 in wood screws, four to a stud.

7.13 Mark the four cabinet holes on the backer, 16 in on center and in line with the studs, with the cabinet top on the 66 in line.

7.14 Drill four 3/16 in pilot holes through the backer into the studs.

**WARNING:** Lifting hazard. The cabinet weighs 48 lb empty. One person holds each side until all four lags are in.

7.15 Lift the cabinet and fasten it with four 5/16 x 3 in lags and washers. Panel anchors will not hold it.

**You should see:** the cabinet does not move when you pull on it, and it swings fully open.

7.16 Vacuum the dust.

7.17 Fit the ground bar inside the cabinet, at the rear, left.

7.18 Fit the UPS in U1 and U2, before anything else goes in. Leave it **off and unplugged**.

7.19 Fit the patch panel in U9 and the cable manager in U8.

##### Antenna and cable entry

(picture: Side view: bracket on the gable corner with the antenna top 12 inches or more above the roof edge, leads dropping to a drip loop below the entry plate, then through a hole that slopes down to the outside, and to the cabinet inside.)

*Figure 2. Antenna bracket and cable entry, from the side. Not to scale.*

Do the next three steps on the ground.

7.20 Feed the five antenna leads through the bracket hole and seat the foam gasket flat.

7.21 Fit the washer and nut from below. Hold the housing still and tighten the nut to **44 in-lb**.

7.22 Crimp a 10 AWG ring lug on the end of the 10 AWG green conductor and bolt it to the bracket’s ground stud.


… (the rest is in the original file)
