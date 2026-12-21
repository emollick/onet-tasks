# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IG-014\_Rev\_C\_Unattended\_Lane\_Install.docx

[Open the file](output/IG-014_Rev_C_Unattended_Lane_Install.docx) · Word document, 238 KB

TicketLane 6.2 on Windows 11, networked scale input

| **Document** | **Revision** | **Date**          | **Written by** | **Approved by** |
|--------------|--------------|-------------------|----------------|-----------------|
| IG-014       | C            | November 16, 2026 | Ann Tesfaye    |                 |

**Contents**

[1 Purpose and scope [1](#purpose-and-scope)](#purpose-and-scope)

[2 Before you go [2](#before-you-go)](#before-you-go)

[3 Safety and sealing [3](#safety-and-sealing)](#safety-and-sealing)

[4 Equipment [3](#equipment)](#equipment)

[5 Shop build [5](#shop-build)](#shop-build)

[6 On-site install [12](#on-site-install)](#on-site-install)

[7 Settings [16](#settings)](#settings)

[8 Checkout [19](#checkout)](#checkout)

[9 Troubleshooting [20](#troubleshooting)](#troubleshooting)

[10 Site data sheet [22](#site-data-sheet)](#site-data-sheet)

[11 Revision history [22](#revision-history)](#revision-history)

#### 1 Purpose and scope

This guide covers one unattended lane (kiosk package ULP-6, TicketLane 6.2) at a customer scale, from parts on the bench through customer sign-off. It is written for our own service technicians. It does not cover the scale foundation, load cells, or calibration, and it does not fit the older ULP-5 kiosk.

**Section 5 is the shop part. Section 6 is the on-site part.** Each can be done by a different person. What passes between them is the kiosk, its FT-022 bench test, and the site data sheet (Section 10).

The lane takes its weight from a Rice Lake 920i with Port 3 free. If the site has another indicator, or Port 3 is in use, call the shop before you build.

Loading of products, customers, trucks and prices is done by the office after the install.

**How to read it**

| Lines on gray     | Type them exactly as shown and press Enter after each one.                                                                                                                  |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \<SITE\> \<LANE\> | Put in the site code (3 or 4 capital letters) and the lane number from the site data sheet. Leave off the \< \>. A single-lane site is lane 1.                              |
| E:                | The letter the LANE62 stick got on our bench PC. Look in File Explorer, and if yours is different use yours.                                                                |
| **Check:**        | What you ought to see. If you do not see it, stop there and go to Section 9.                                                                                                |
| (vault: ...)      | The password is in the vault, folder **Lane Standard**, under that name. Same list for every site. Never write a password in this guide, on the data sheet or on the kiosk. |

#### 2 Before you go

##### 2.1 Before the shop build

| **Item**                                                                                                                   | **Who**         | **Done** |
|----------------------------------------------------------------------------------------------------------------------------|-----------------|----------|
| Site data sheet (Section 10), top half filled out: site code, lane number, ticket header, gate or no gate, yard run length | Office          |          |
| License file for this lane, \<SITE\>-\<LANE\>.lic                                                                          | Office (Dennis) |          |
| Parts in Section 4, with a fiber converter pair for each yard run over 300 ft                                              | Shop            |          |
| LANE62 stick with TicketLane 6.2.1 (media folder has TicketLane-Lane-6.2.1.msi)                                            | Shop            |          |
| Demo cart: 920i with load cell simulator                                                                                   | Shop            |          |
| Blank FT-022, vault access, service laptop, USB keyboard, meter                                                            | Technician      |          |

##### 2.2 Before you go to the site

| **Item**                                                                                                                                                    | **Who**              | **Done** |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------|
| Site data sheet (Section 10) filled out                                                                                                                     | Office               |          |
| 120 V, 20 A circuit on its own breaker at the kiosk pad                                                                                                     | Customer electrician |          |
| Two conduits from scale house to kiosk, pull strings in                                                                                                     | Customer electrician |          |
| 120 V outlet near the indicator for the NPort adapter (and fiber converters, if used)                                                                       | Customer electrician |          |
| If there is a gate: dry-contact OPEN input and closed limit landed at the gate operator                                                                     | Customer electrician |          |
| Network jack live in the scale house                                                                                                                        | Customer IT          |          |
| OFFICE address, mask, gateway and DNS for the lane PC. A fixed address, and **not 10.20.30.x**. If their network is 10.20.30.x, call the shop before you go | Customer IT          |          |
| TCP 8443 let in to the lane PC. UDP 123 let out to the internet, or the address of their time server                                                        | Customer IT          |          |
| A shared folder for backups and a login for it, with **Modify** on both the share and the folder. Read is not enough                                        | Customer IT          |          |
| Kiosk bench tested, FT-022 in the job folder                                                                                                                | Shop                 |          |
| A technician registered with the state, to break and replace the seal                                                                                       | Shop                 |          |
| A loaded truck and driver for checkout                                                                                                                      | Customer             |          |
| LANE62 stick, service laptop, USB keyboard, vault access, meter, test cards, 2 rolls of paper, lead seals and wire                                          | Technician           |          |

#### 3 Safety and sealing

##### 3.1 Electrical

| **WARNING** 120 VAC is present inside the kiosk with the kiosk main switch off. Turn off and lock out the breaker at the panel, and prove it dead with a meter, before working on the AC side. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

The UPS keeps its outlets live after the breaker is off. Switch the UPS off as well. Work that needs a permit is done by the customer’s electrician.

| **WARNING** Keep people and trucks off the scale while anyone is working on or beside the deck. Cone both approaches and tell the scale house before you start. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **CAUTION** No welding on or near the scale with the indicator connected. If somebody has to weld, unplug the indicator and disconnect the load cell cable first, and clamp the weld ground next to the weld. |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 3.2 Sealed indicators

The indicator is legal for trade. Getting into setup mode means breaking the seal, even if only a serial port setting is changed. Only a technician registered with the state may break and replace a seal.

**1.** Write down the as-found seal number, zero, and the calibration values shown in setup. Photograph the screen.

**2.** Weigh a loaded truck, or use our test weights, and write down the reading.

**3.** Break the seal, press the setup switch, and change only what this guide calls for.

**4.** Leave setup mode. Compare the calibration values with step 1 and repeat the weighing in step 2.

> **Check:** Calibration values have not changed and the repeat weighing agrees within one division. If not, stop and call the shop. The scale has to be recalibrated before it goes back in trade use.

**5.** Install a new seal. Write the new seal number on the site data sheet.

**6.** Fill out the placed-in-service report and turn it in to the office the same day. The office files it with the Mississippi Department of Agriculture and Commerce, Weights and Measures.

#### 4 Equipment

| **TS P/N** | **Item**                                                                                        | **Qty**        | **Location** |
|------------|-------------------------------------------------------------------------------------------------|----------------|--------------|
| TS-6101    | Kiosk enclosure, NEMA 4, pedestal mount, with DIN rail, ground bar, 120 V duplex and heater/fan | 1              | Kiosk        |
| TS-6110    | Lane PC, fanless, two network ports, Windows 11 IoT Enterprise LTSC 2024                        | 1              | Kiosk        |
| TS-6115    | Touch display, 15 in                                                                            | 1              | Kiosk        |
| TS-6120    | Power supply PS1, 24 VDC 10 A                                                                   | 1              | Kiosk        |
| TS-6121    | Fuse block, 6 position, with fuses                                                              | 1              | Kiosk        |
| TS-6125    | PoE+ switch, 8 port, with its own supply. Nothing to configure                                  | 1              | Kiosk        |
| TS-6130    | Advantech ADAM-6060 I/O module                                                                  | 1              | Kiosk        |
| TS-6135    | Epson TM-T88VI ticket printer, Ethernet, with PS-180 supply and 2 rolls of 80 mm paper          | 1              | Kiosk        |
| TS-6140    | rf IDEAS pcProx Plus card reader, USB, with test cards 00001 and 00002                          | 1              | Kiosk        |
| TS-6150    | UPS, 750 VA                                                                                     | 1              | Kiosk base   |
| TS-6160    | Moxa NPort 5110 (puts the indicator on the network), with 12 VDC wall adapter                   | 1              | Scale house  |
| TS-6161    | Serial cable, DB9F to flying leads, 6 ft                                                        | 1              | Scale house  |
| TS-6170    | Plate camera, AXIS P1465-LE, with pole bracket                                                  | 1              | Field        |
| TS-6171    | Overhead camera, AXIS P3265-LVE, with arm bracket                                               | 1              | Field        |
| TS-6172    | Fiber converter pair, with supplies. Only for a yard run over 300 ft                            | 1 pair per run | Both ends    |
| TS-6180    | Traffic light, LED, red/green, 24 VDC                                                           | 1              | Field        |
| TS-6182    | Photo eye pair, thru-beam, 24 VDC, relay output                                                 | 2              | Field        |
| TS-6190    | Ethernet surge protector, outdoor, PoE rated                                                    | 6              | Both ends    |
| TS-6192    | Cat6, outdoor, gel-filled, shielded                                                             | As needed      | Field        |
| TS-6199    | USB stick LANE62, install media 6.2.1. **Comes back to the shop**                               | 1              | Technician   |
| By others  | Gate operator with dry-contact open input and closed limit                                      | If fitted      | Field        |

(picture: Block diagram SK-6201: scale house with 920i, NPort and customer switch; kiosk with PoE switch, lane PC, printer, ADAM-6060 and TB1; field devices)

Figure 1. How it connects. Blue is our LANE network, orange is the customer’s OFFICE network. Numbers are switch ports. (SK-6201)

#### 5 Shop build

Do Section 5 in order. Set every device address in the shop, not on the tailgate. Sections 5.2 through 5.9 take about 3-1/2 hours once the kiosk is wired. Wiring and the FT-022 bench test are on top of that.

##### 5.1 Assemble and wire the kiosk

| **WARNING** The kiosk is live at 120 VAC on the bench too. Section 3.1 applies: feed off, UPS off, and proved dead with a meter before you work on the AC side. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|

1.  Mount PS1, the fuse block, TB1, the PoE switch and the ADAM-6060 on the DIN rail. Mount the PC, display, printer and card reader. Set the UPS in the base.

2.  Wire the 24 VDC side from Section 7.2. Jumper RL0+ to RL1+. Leave F6 empty.

3.  Land the kiosk side of TB1 from Section 7.4.

4.  Plug PS1, the PoE switch supply and the printer supply into the UPS. Plug the UPS itself and the heater/fan into the 120 V duplex.

5.  Connect the display to the PC (HDMI and USB) and the card reader to a PC USB port. Patch the ADAM to switch port 3 and the printer to switch port 4. **Leave both PC network ports empty for now.**

6.  Looking at the back of the PC, label the **left** network port LANE and the **right** one OFFICE.

7.  Wire the traffic light and both pairs of photo eyes to the field side of TB1 (Section 7.4) and line the eyes up on the bench.

8.  If the job has a gate, put a jumper from TB1-6 to TB1-7 to stand in for the closed limit and tag it BENCH ONLY. Put a meter set to continuity across TB1-4 and TB1-5. If there is no gate, leave TB1-4 through TB1-7 empty.

9.  Meter the 24 V bus to the 0 V bus for a short. Then turn on the 120 V feed, the UPS, and the kiosk main switch, in that order.

**Check:** 24 VDC at fuses F1 through F5. The PC, display, PoE switch and ADAM light up.

##### 5.2 Set up the PC

10. With a USB keyboard plugged in, restart the PC and press **Del** as it powers up. Go to **Power \> Restore on AC Power Loss**, change Last State to **Power On**, and press **F10** to save.

**Check:** The setting reads Power On before you save. Without it, somebody has to open the kiosk and push the button after a long outage.

11. Go through the Windows first-run screens with **no network plugged in**. Make a local account named tssadmin (vault: Lane PC admin).

**Check:** You land on the Windows desktop. The clock is right and the time zone is the site’s. It ships as Central.

12. Run a patch cable from the **left** PC port (LANE) to switch port 1. Press Windows+R, type ncpa.cpl, press Enter.

**Check:** Two adapters. One now shows a connection and the other says the cable is unplugged. The connected one is the left port.

13. Right-click the connected adapter, pick Rename, and name it LANE. Name the other one OFFICE. All capitals.

**Check:** The window shows LANE and OFFICE. Both adapters start out called “Ethernet”, so do not guess.

14. Name the PC. **This has to be done before the install script**, because SQL Server keeps the name it was installed under. Open Start, type powershell, right-click **Windows PowerShell**, pick **Run as administrator**, and type:

Rename-Computer -NewName LANE-\<SITE\>-\<LANE\> -Restart

For example, site code BNCH, lane 1 is LANE-BNCH-1.

**Check:** The PC restarts. Open PowerShell again, type hostname, and it answers with the new name.

##### 5.3 Install the lane software

15. Plug in the LANE62 stick. Open Start, type powershell, right-click **Windows PowerShell** and pick **Run as administrator**. Type:

Set-ExecutionPolicy -Scope Process Bypass -Force

cd E:\LANE62

.\Install-TicketLane.ps1 -SiteCode \<SITE\> -LaneNumber \<LANE\>

For example: .\Install-TicketLane.ps1 -SiteCode BNCH -LaneNumber 1

**Check:** The first line says **Checks OK. Installing LANE-\<SITE\>-\<LANE\>.**

16. Leave it alone until it finishes, about 14 minutes. SQL Server is about 8 of that, and nothing much moves on the screen while it runs.

**Check:** The last line says **DONE (0) TicketLane 6.2.1 is installed and running.**

If it says **STOPPED** with a number, look the number up in Section 9.2, fix that one thing, and run the same line again. It is safe to run again. It skips what is already done.

17. Type ipconfig.

**Check:** LANE shows 10.20.30.10, mask 255.255.255.0, and the gateway is blank. That is on purpose. The script sets this, so do not change it by hand.

**Every time you open a new PowerShell window** to run one of our scripts, type the Set-ExecutionPolicy and cd lines again first. They only last until you close the window.

##### 5.4 Get the laptop ready for the devices

Each device ships on its own factory address. You put the laptop on that network, talk to the device, give it its lane address, then put the laptop back on 10.20.30.200.

18. Plug the service laptop into switch port 8. The setup tools are in the tools folder on the LANE62 stick.

19. To change the laptop’s address: Windows+R, ncpa.cpl, right-click the laptop’s wired adapter, **Properties**, **Internet Protocol Version 4**, **Properties**, **Use the following IP address**. The mask is always 255.255.255.0. Leave the gateway blank.

| **Device**                 | **Factory address** | **Put the laptop on** | **Use**                | **Change device to** |
|----------------------------|---------------------|-----------------------|------------------------|----------------------|
| NPort                      | 192.168.127.254     | 192.168.127.10        | Web browser            | 10.20.30.21          |
| ADAM-6060                  | 10.0.0.1            | 10.0.0.10             | Adam/Apax .NET Utility | 10.20.30.22          |
| Printer                    | 192.168.192.168     | 192.168.192.10        | EpsonNet Config        | 10.20.30.23          |
| Plate camera               | 192.168.0.90        | 192.168.0.10          | Web browser            | 10.20.30.31          |
| Overhead camera            | 192.168.0.90        | 192.168.0.10          | Web browser            | 10.20.30.32          |
| **All of them, when done** |                     | **10.20.30.200**      |                        |                      |

##### 5.5 NPort and scale signal

20. Plug in the NPort’s wall adapter and patch it to switch port 2. Put the laptop on 192.168.127.10 and browse to http://192.168.127.254.

21. Set the address to 10.20.30.21, mask 255.255.255.0, gateway blank. Save and restart the NPort. Put the laptop on 10.20.30.200 and browse to http://10.20.30.21.

**Check:** The NPort page opens at the new address.

22. Set these, then save and restart:

| **Setting**              | **Value**                                  | **Setting**       | **Value**   |
|--------------------------|--------------------------------------------|-------------------|-------------|
| Name                     | NPORT-LANE\<LANE\> (lane 1 is NPORT-LANE1) | Max connection    | 2           |
| Baud, data, stop, parity | 9600, 8, 1, None                           | Delimiter 1       | 0D, enabled |
| Flow control             | None                                       | Delimiter 2       | 0A, enabled |
| FIFO                     | On                                         | Delimiter process | Do nothing  |
| Interface                | RS-232                                     | Force transmit    | 0           |
| Operating mode           | TCP Server                                 | Local TCP port    | 4001        |
| TCP alive check          | 1 min                                      | Inactivity time   | 0           |

It ships at 115200 baud, with one connection and the delimiters off. All three have to be changed.

23. With the demo cart 920i, wire cable TS-6161 to **Port 3** from Section 7.3 and plug it into the NPort. In the indicator’s setup mode, SERIAL menu, PORT 3, set:

| **BAUD** | **BITS** | **TERMIN** | **EOLDLY** | **ECHO** | **STREAM** |
|----------|----------|------------|------------|----------|------------|
| 9600     | 8NONE    | CR/LF      | 0          | OFF      | LFT        |

Leave Port 1 alone so a laptop can still get on it.

24. On the laptop, run PuTTY from the tools folder. Connection type **Raw**, host 10.20.30.21, port 4001, **Open**. Put about 34,560 lb on the simulator.

**Check:** Lines like these roll by, about 4 a second, with the same weight as the indicator:

> 34560LG
>
> 34560LG
>
> 34540LGM

L is pounds and G is gross. Nothing after the G is a good reading, M is motion, I is invalid, O is over or under range. Close PuTTY when you are done.

##### 5.6 ADAM-6060

25. Put the laptop on 10.0.0.10. Open the Adam/Apax .NET Utility and find the module at 10.0.0.1. Change the address to 10.20.30.22, mask 255.255.255.0, no gateway. Leave Modbus at port 502, unit 1. Put the laptop back on 10.20.30.200.

**Check:** The utility finds the module at 10.20.30.22.

26. Set the fail-safe. **Do not skip this one.** Without it, the light stays green when the PC dies.

| **Host idle timeout** | **RL0 (red)** | **RL1 (green)** | **RL2 (gate)** |
|-----------------------|---------------|-----------------|----------------|
| 30 sec                | ON            | OFF             | OFF            |

**Check:** Read the settings back from the module. You will prove it works in Section 5.9.

##### 5.7 Ticket printer and card reader

27. Load the 80 mm paper. Hold **Feed** while you turn the printer on.

**Check:** It prints a sheet that shows its address, 192.168.192.168 out of the box.

28. Put the laptop on 192.168.192.10 and open EpsonNet Config. Set the printer to manual, 10.20.30.23, mask 255.255.255.0, no gateway. Put the laptop back on 10.20.30.200.

**Check:** Hold Feed at power on again. The sheet shows 10.20.30.23.

29. **On the lane PC**, install the Epson APD6 driver from the tools folder, with a TCP port to 10.20.30.23, port 9100. Name the printer exactly LANE_TICKET.

**Check:** Settings \> Printers lists LANE_TICKET, and a Windows test page comes out. With any other name the kiosk says the ticket printed and nothing comes out.

30. On the lane PC, open pcProxConfig from the tools folder. Load config\lane_prox.hwg+ from the stick and write it to the reader.

**Check:** Open Notepad and hold test card 1 to the reader. It types 00001 and drops to the next line. Test card 2 types 00002.

##### 5.8 Cameras

| **CAUTION** Both cameras come out of the box on the same address, so **plug in one at a time**. Do the plate camera all the way through, then plug in the overhead camera. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

31. Plug the plate camera into switch port 5. Put the laptop on 192.168.0.10 and browse to http://192.168.0.90. Set the root password (vault: Lane cameras).

32. In the camera’s pages, set:

| **Setting**             | **Value**                                                                             |
|-------------------------|---------------------------------------------------------------------------------------|
| Second user             | lanesnap, role Viewer (vault: Lane camera snapshot). TicketLane logs in with this one |
| Time                    | NTP server 10.20.30.10. Zone US Central, or the site’s zone. They ship on UTC         |
| Picture size            | 1280x720                                                                              |
| Address (set this last) | Plate 10.20.30.31, overhead 10.20.30.32. Mask 255.255.255.0, no router                |

33. Put the laptop back on 10.20.30.200 and browse to the new address. Label the camera PLATE or OVERHEAD.

**Check:** The camera page opens, and its clock matches the lane PC.

34. Do the same for the overhead camera on switch port 6, using 10.20.30.32.

**Check:** Both cameras open, one at each address.

##### 5.9 Site settings, license and backup

35. Open Start, type notepad, right-click it, **Run as administrator**. Open C:\ProgramData\TicketLane\lane.config.json. Change only these, and leave every comma, quote mark and bracket where it is:

| **Line**                           | **Put in**                                                                                                                 | **Looks like**               |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------|------------------------------|
| siteName                           | Site name from the data sheet                                                                                              | "Tombigbee Scale - Bench",   |
| scale.capacityLb, scale.divisionLb | Off the data plate of the indicator you are hooked to. In the shop that is the demo cart. The site’s numbers go in on site | 200000, and 20,              |
| gate.enabled                       | true if there is a gate, false if not. No quote marks                                                                      | true,                        |
| ticket.headerLines                 | Three lines: name, address, phone                                                                                          | "LINE 1", "LINE 2", "LINE 3" |

The site code, lane number and backup path are filled in by the scripts.

36. Copy \<SITE\>-\<LANE\>.lic to C:\ProgramData\TicketLane\License. Then, in PowerShell run as administrator, type:

Restart-Service TicketLaneSvc

Get-Service TicketLaneSvc

**Check:** Status says **Running**. If it will not start, look at the end of C:\ProgramData\TicketLane\Logs\lane.log. “config parse error, line nn” tells you which line has the typing mistake.

37. Plug the OFFICE port into the shop network. It ships set to pick up an address by itself. In PowerShell run as administrator, type:

Set-ExecutionPolicy -Scope Process Bypass -Force

cd E:\LANE62

.\Set-LaneBackup.ps1 -CopyTo \\SHOP-FS1\LaneBackup

It asks for a user and password. Use a login that has Modify on the share.

38. Open Start, type task scheduler, open it, and click **Task Scheduler Library**. Right-click **TicketLane Nightly Backup** and pick **Run**.

**Check:** A file named TicketLane\_ with today’s date, ending in .bak, shows up in C:\TicketLane\Backup **and** in \\SHOP-FS1\LaneBackup. Look in both.

39. Run C:\Program Files\TicketLane\TLDiag.exe.

**Check:** All six tiles are green, like Figure 2. The scale tile says Good and about 4.0 per sec. Both cameras’ clocks are within 2 sec.

(picture)

Figure 2. TLDiag with everything good and a truck on. On the I/O tile, DI 0 1 2 3 is entry eye, exit eye, gate closed, kiosk door. 1 is clear or closed, 0 is blocked or open. RL 0 1 2 is red, green, gate.

40. Press each test button: **Red**, **Green**, **Pulse gate**, **Print test ticket**, **Take pictures**.

**Check:** The red and green lights work. The meter on TB1-4 and TB1-5 closes once for about 3/4 second (gate jobs only). One ticket comes out with the right header and no UNLICENSED across the bottom. Both pictures come up.

41. Prove the fail-safe. In PowerShell run as administrator, type Stop-Service TicketLaneSvc and watch the light.

**Check:** Red within 35 seconds, and the gate contact does not move. Then type Start-Service TicketLaneSvc.

##### 5.10 Bench test, FT-022

42. From the desktop, do FT-022 tests **2 through 5, 15, 17 and 19**, and read the camera clocks for test 14. For test 19, browse from a shop PC to https://, the OFFICE address from ipconfig, then :8443. A certificate warning is normal here.

43. The rest need the kiosk screen, so lock the kiosk down for the test. In PowerShell run as administrator, type:

Set-ExecutionPolicy -Scope Process Bypass -Force

cd E:\LANE62

.\Set-LaneKiosk.ps1

It asks for a password for the lane user (vault: Lane kiosk user). Restart the PC when it finishes.

**Check:** The kiosk screen comes up by itself within 3 minutes.

44. Do FT-022 tests **1, 6 through 14, 16 and 18**. Fix and retest anything that fails. The kiosk does not leave the shop with a test failed.

45. Take the lockdown back off so the site crew has a desktop to work from. USB keyboard, **Ctrl+Alt+Del**, **Sign out**, hold **Shift** while it signs out, and log in as tssadmin. In PowerShell run as administrator, type:

Set-ExecutionPolicy -Scope Process Bypass -Force

cd E:\LANE62

.\Set-LaneKiosk.ps1 -Undo

Restart the PC.

**Check:** It comes up to Windows and not the kiosk screen. Log in as tssadmin.

##### 5.11 Pack it for the road

46. Shut Windows down. Turn off the kiosk main switch, the UPS, and the 120 V feed. Prove it dead.

47. **Take out the BENCH ONLY jumper on TB1-6 and TB1-7.** Left in, the lane thinks the gate is always closed. Take off the bench light, eyes, meter and NPort.

**Check:** The field side of TB1 is empty.

48. Leave the UPS switched off and **unplug its battery lead** for the truck ride. Tag it.

49. Write the kiosk and PC serial numbers on the site data sheet and put FT-022 in the job folder. Pack with the kiosk: NPort with adapter and serial cable, both labeled cameras and brackets, traffic light, two eye pairs, six surge protectors, fiber converters if needed, test cards, two rolls of paper, and the LANE62 stick.

#### 6 On-site install

This is a one-day job for two people if the conduit is in. The device addresses, software and license were done in the shop. Read Section 3 first. It applies to everything below.

##### 6.1 Look before you start

1.  Walk the site against Section 2.2. Check that the indicator is a 920i and nothing is wired to Port 3.

2.  Ask the customer’s IT person whether any of their network is 10.20.30.x.

**Check:** The answer is no. If it is yes, **stop and call the shop before you plug anything in.** Our side has to be renumbered, and that is done from the shop.

3.  Tell the scale house you are starting and cone both approaches.

##### 6.2 Mount and wire

4.  Set the kiosk on the anchor bolts, level it, and tighten.

5.  With the breaker locked out, land 120 V hot, neutral and ground on the kiosk inlet terminals.

6.  Pull two Cat6 runs from the scale house to the kiosk and **mark both ends of each, LANE and OFFICE**, before you pull. Pull one Cat6 from the kiosk to each camera. Seal the conduit openings.

7.  If a yard run is over 300 ft, use a fiber converter pair (TS-6172) on that run, one converter at each end. Plug the kiosk-end converter into the UPS.

8.  Put a surge protector on both ends of both yard runs and on the kiosk end of each camera cable. Six in all. Ground them to the kiosk ground bar or the scale house ground.

9.  Mount the traffic light where the driver can see it, one photo eye pair across the entry end and one across the exit end. A truck hanging off either end has to break that beam.

10. Mount the plate camera 4 to 5 ft off the ground, 20 to 30 ft from where the bumper stops. Mount the overhead camera looking down into the bed.

11. Land the light, the eyes and the gate on TB1 from Section 7.4. Ground the field cable shields at the kiosk ground bar, kiosk end only. If there is no gate, leave TB1-4 through TB1-7 empty.

| **CAUTION** The gate output is a dry contact. We never put voltage on the gate operator. |
|------------------------------------------------------------------------------------------|

12. Set the NPort beside the indicator and plug in its adapter. **Do not connect it to the indicator yet.** Connect the network cables:

| **Cable**       | **Scale house or field end** | **Kiosk end**         |
|-----------------|------------------------------|-----------------------|
| Yard run LANE   | NPort                        | Switch port 2         |
| Yard run OFFICE | Customer’s switch            | PC right port, OFFICE |
| Plate camera    | Plate camera                 | Switch port 5         |
| Overhead camera | Overhead camera              | Switch port 6         |

Switch ports 1, 3 and 4 (PC, ADAM, printer) were patched in the shop.

13. Plug the UPS battery lead back in. Turn on the breaker, then the UPS, then the kiosk main switch. Log in as tssadmin (vault: Lane PC admin).

**Check:** The Windows desktop comes up. In TLDiag (C:\Program Files\TicketLane\TLDiag.exe) every tile but SCALE is green. SCALE is red until Section 6.3.

##### 6.3 Connect the indicator

This breaks the seal. The registered technician does it, following Section 3.2.

14. Do Section 3.2 steps 1 through 3. Then, in the SERIAL menu, PORT 3, set these and nothing else:

| **BAUD** | **BITS** | **TERMIN** | **EOLDLY** | **ECHO** | **STREAM** |
|----------|----------|------------|------------|----------|------------|
| 9600     | 8NONE    | CR/LF      | 0          | OFF      | LFT        |

15. Wire cable TS-6161 to Port 3 from Section 7.3 and plug it into the NPort. The shield goes to the 920i ground stud, at that end only.

16. Leave setup mode and look at TLDiag **before you put the new seal on**.

**Check:** The SCALE tile is green and says Good, about 4.0 per sec, and the weight matches the indicator. If not, use Section 9.1 and fix it while the seal is still off.

17. Finish Section 3.2, steps 4 through 6.

**Check:** New seal on, new seal number on the site data sheet, placed-in-service report filled out.

##### 6.4 Site settings

18. Open Start, type notepad, right-click it, **Run as administrator**, and open C:\ProgramData\TicketLane\lane.config.json. Set scale.capacityLb and scale.divisionLb off the **site indicator’s data plate**. Numbers only, no commas inside them. Check that siteName, gate.enabled and the three ticket.headerLines match the data sheet. Touch nothing else. Save.

19. Open Start, type powershell, right-click **Windows PowerShell**, pick **Run as administrator**, and type:

Restart-Service TicketLaneSvc

Get-Service TicketLaneSvc

**Check:** Status says **Running**. If not, the end of C:\ProgramData\TicketLane\Logs\lane.log gives the line number with the mistake.

##### 6.5 Light, eyes, gate and cameras

| **WARNING** The next steps move the gate. Keep people and trucks clear of it, and have somebody watching it. |
|--------------------------------------------------------------------------------------------------------------|

20. In TLDiag, press **Red on / off** and **Green on / off**.

**Check:** The right color lights each time.

21. With the beams clear, look at the I/O tile. Then block the entry eye, and then the exit eye, with a piece of cardboard.

**Check:** DI 0 and DI 1 read 1 when clear. DI 0 goes to 0 for the entry eye, and DI 1 goes to 0 for the exit eye.

22. If there is a gate, start with it closed and press **Pulse gate** once.

**Check:** DI 2 reads 1 with the gate closed. The gate opens **once**, and DI 2 goes to 0 as it leaves the limit. If it does anything else, recheck TB1-4 through TB1-7 and which terminals they land on at the operator.

23. Park a truck on the scale where it will stop. Press **Take pictures** and aim the cameras.

**Check:** You can read the plate (a plate, not a grille) and see down into the bed. Both clocks are within 2 sec of the PC.

##### 6.6 Customer network

24. On the lane PC, press Windows+R, type ncpa.cpl, press Enter. Right-click **OFFICE**, **Properties**, **Internet Protocol Version 4**, **Properties**. Type in the address, mask, gateway and DNS from the customer’s IT. **Do not touch LANE.**

**Check:** Type ipconfig in PowerShell. OFFICE shows their numbers. LANE still shows 10.20.30.10 with no gateway.

25. From an office PC, in Edge or Chrome, go to https://\<office address\>:8443.

**Check:** It warns about the certificate. Go past the warning and the TicketLane login page opens.

26. Copy C:\ProgramData\TicketLane\Cert\lane.cer from the lane PC to each office PC that will use it. Double-click it, then **Install Certificate**, **Local Machine**, **Place all certificates in the following store**, **Trusted Root Certification Authorities**. It needs an administrator on that PC, so get their IT person.

**Check:** Close the browser and open the page again. No warning.

27. The PC takes its time from the internet. If the customer uses their own time server instead, type these in PowerShell run as administrator:

w32tm /config /manualpeerlist:"\<time server\>" /syncfromflags:manual /update

w32tm /resync

**Check:** Type w32tm /query /source. It names a time server and not “Local CMOS Clock”.

##### 6.7 Backup to the customer’s share

28. The shop set the backup to go to our server. Point it at the customer’s share. Plug in the LANE62 stick. Open Start, type powershell, right-click **Windows PowerShell** and pick **Run as administrator**. Type:

Set-ExecutionPolicy -Scope Process Bypass -Force

cd E:\LANE62

.\Set-LaneBackup.ps1 -CopyTo \\\<server\>\\share\>

It asks for the user and password the customer’s IT gave you. If the share name has a space in it, put quotes around the whole path. Do not type the path in the config file yourself.

29. Open Start, type task scheduler, open it, and click **Task Scheduler Library**. Right-click **TicketLane Nightly Backup** and pick **Run**.

**Check:** A TicketLane\_ file with today’s date is in C:\TicketLane\Backup **and** on the customer’s share. Look in both. After this it runs by itself at 1:30 AM and keeps the last 14.

##### 6.8 Checkout, lockdown and sign-off

30. Get the customer’s scale operator. Do **Part 1** of the checkout sheet (Section 8) from the desktop.

**Check:** Every Part 1 test is OK. Do not lock the kiosk down with one still open. You lose the desktop you need to fix it.

31. Lock it down. In PowerShell run as administrator, type:

Set-ExecutionPolicy -Scope Process Bypass -Force

cd E:\LANE62

.\Set-LaneKiosk.ps1

It asks for a password for the lane user (vault: Lane kiosk user). Restart the PC when it finishes, and unplug the keyboard.

**Check:** The kiosk screen comes up by itself within 3 minutes.

32. Do **Part 2** of the checkout sheet on the kiosk screen. To get back to the desktop if something fails, see Section 9.3.

33. Sign the sheet and have the customer sign it. Close and lock the kiosk, pull the cones, and call the office so they can load products, customers, trucks and prices.

34. Turn in the checkout sheet, the site data sheet and the placed-in-service report the same day. Bring the LANE62 stick back to the shop.

#### 7 Settings

##### 7.1 Lane network

Mask 255.255.255.0, no gateway on anything, same at every site. On a multi-lane site each lane has its own switch and its own copy of this network. Never tie two lanes together on the LANE side.


… (the rest is in the original file)

## IG-014\_Rev\_C\_Unattended\_Lane\_Install.pdf

[Open the file](output/IG-014_Rev_C_Unattended_Lane_Install.pdf) · PDF, 765 KB

```
--- page 1 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
Unattended Lane Installation Guide
TicketLane 6.2 on Windows 11, networked scale input
Document
Revision
Date
Written by
Approved by
IG-014
C
November 16, 2026
Ann Tesfaye
Contents
1  Purpose and scope...................................................................................................................................1
2  Before you go.......................................................................................................................................... 2
3  Safety and sealing.................................................................................................................................... 3
4  Equipment...............................................................................................................................................3
5  Shop build................................................................................................................................................ 5
6  On-site install.........................................................................................................................................12
7  Settings..................................................................................................................................................16
8  Checkout................................................................................................................................................19
9  Troubleshooting.....................................................................................................................................20
10  Site data sheet.....................................................................................................................................22
11  Revision history................................................................................................................................... 22
1  Purpose and scope
This guide covers one unattended lane (kiosk package ULP-6, TicketLane 6.2) at a customer scale, from 
parts on the bench through customer sign-off. It is written for our own service technicians. It does not 
cover the scale foundation, load cells, or calibration, and it does not fit the older ULP-5 kiosk.
Section 5 is the shop part. Section 6 is the on-site part. Each can be done by a different person. What 
passes between them is the kiosk, its FT-022 bench test, and the site data sheet (Section 10).
The lane takes its weight from a Rice Lake 920i with Port 3 free. If the site has another indicator, or Port 
3 is in use, call the shop before you build.
Loading of products, customers, trucks and prices is done by the office after the install.
How to read it
Lines on gray
Type them exactly as shown and press Enter after each one.
<SITE>  <LANE>
Put in the site code (3 or 4 capital letters) and the lane number from the site data sheet. 
Leave off the < >. A single-lane site is lane 1.
E:
The letter the LANE62 stick got on our bench PC. Look in File Explorer, and if yours is 
different use yours.
Check:
What you ought to see. If you do not see it, stop there and go to Section 9.
(vault: ...)
The password is in the vault, folder Lane Standard, under that name. Same list for every 
site. Never write a password in this guide, on the data sheet or on the kiosk.
Unattended Lane Installation Guide
Page 1 of 22

--- page 2 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
2  Before you go
2.1  Before the shop build
Item
Who
Done
Site data sheet (Section 10), top half filled out: site code, lane number, 
ticket header, gate or no gate, yard run length
Office
License file for this lane, <SITE>-<LANE>.lic
Office (Dennis)
Parts in Section 4, with a fiber converter pair for each yard run over 300 
ft
Shop
LANE62 stick with TicketLane 6.2.1 (media folder has TicketLane-
Lane-6.2.1.msi)
Shop
Demo cart: 920i with load cell simulator
Shop
Blank FT-022, vault access, service laptop, USB keyboard, meter
Technician
2.2  Before you go to the site
Item
Who
Done
Site data sheet (Section 10) filled out
Office
120 V, 20 A circuit on its own breaker at the kiosk pad
Customer electrician
Two conduits from scale house to kiosk, pull strings in
Customer electrician
120 V outlet near the indicator for the NPort adapter (and fiber 
converters, if used)
Customer electrician
If there is a gate: dry-contact OPEN input and closed limit landed at the 
gate operator
Customer electrician
Network jack live in the scale house
Customer IT
OFFICE address, mask, gateway and DNS for the lane PC. A fixed 
address, and not 10.20.30.x. If their network is 10.20.30.x, call the shop 
before you go
Customer IT
TCP 8443 let in to the lane PC. UDP 123 let out to the internet, or the 
address of their time server
Customer IT
A shared folder for backups and a login for it, with Modify on both the 
share and the folder. Read is not enough
Customer IT
Kiosk bench tested, FT-022 in the job folder
Shop
A technician registered with the state, to break and replace the seal
Shop
A loaded truck and driver for checkout
Customer
LANE62 stick, service laptop, USB keyboard, vault access, meter, test 
cards, 2 rolls of paper, lead seals and wire
Technician
Unattended Lane Installation Guide
Page 2 of 22

--- page 3 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
3  Safety and sealing
3.1  Electrical
WARNING  120 VAC is present inside the kiosk with the kiosk main switch off. Turn off and lock out 
the breaker at the panel, and prove it dead with a meter, before working on the AC side.
The UPS keeps its outlets live after the breaker is off. Switch the UPS off as well. Work that needs a 
permit is done by the customer’s electrician.
WARNING  Keep people and trucks off the scale while anyone is working on or beside the deck. Cone 
both approaches and tell the scale house before you start.
CAUTION  No welding on or near the scale with the indicator connected. If somebody has to weld, 
unplug the indicator and disconnect the load cell cable first, and clamp the weld ground next to the 
weld.
3.2  Sealed indicators
The indicator is legal for trade. Getting into setup mode means breaking the seal, even if only a serial 
port setting is changed. Only a technician registered with the state may break and replace a seal.
1.
Write down the as-found seal number, zero, and the calibration values shown in setup. 
Photograph the screen.
2.
Weigh a loaded truck, or use our test weights, and write down the reading.
3.
Break the seal, press the setup switch, and change only what this guide calls for.
4.
Leave setup mode. Compare the calibration values with step 1 and repeat the weighing in step 2.
Check: Calibration values have not changed and the repeat weighing agrees within one division. If 
not, stop and call the shop. The scale has to be recalibrated before it goes back in trade use.
5.
Install a new seal. Write the new seal number on the site data sheet.
6.
Fill out the placed-in-service report and turn it in to the office the same day. The office files it with 
the Mississippi Department of Agriculture and Commerce, Weights and Measures.
4  Equipment
TS P/N
Item
Qty
Location
TS-6101
Kiosk enclosure, NEMA 4, pedestal mount, with DIN rail, ground bar, 
120 V duplex and heater/fan
1
Kiosk
TS-6110
Lane PC, fanless, two network ports, Windows 11 IoT Enterprise LTSC 
2024
1
Kiosk
TS-6115
Touch display, 15 in
1
Kiosk
TS-6120
Power supply PS1, 24 VDC 10 A
1
Kiosk
Unattended Lane Installation Guide
Page 3 of 22

--- page 4 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
TS P/N
Item
Qty
Location
TS-6121
Fuse block, 6 position, with fuses
1
Kiosk
TS-6125
PoE+ switch, 8 port, with its own supply. Nothing to configure
1
Kiosk
TS-6130
Advantech ADAM-6060 I/O module
1
Kiosk
TS-6135
Epson TM-T88VI ticket printer, Ethernet, with PS-180 supply and 2 rolls 
of 80 mm paper
1
Kiosk
TS-6140
rf IDEAS pcProx Plus card reader, USB, with test cards 00001 and 
00002
1
Kiosk
TS-6150
UPS, 750 VA
1
Kiosk base
TS-6160
Moxa NPort 5110 (puts the indicator on the network), with 12 VDC 
wall adapter
1
Scale house
TS-6161
Serial cable, DB9F to flying leads, 6 ft
1
Scale house
TS-6170
Plate camera, AXIS P1465-LE, with pole bracket
1
Field
TS-6171
Overhead camera, AXIS P3265-LVE, with arm bracket
1
Field
TS-6172
Fiber converter pair, with supplies. Only for a yard run over 300 ft
1 pair per 
run
Both ends
TS-6180
Traffic light, LED, red/green, 24 VDC
1
Field
TS-6182
Photo eye pair, thru-beam, 24 VDC, relay output
2
Field
TS-6190
Ethernet surge protector, outdoor, PoE rated
6
Both ends
TS-6192
Cat6, outdoor, gel-filled, shielded
As needed
Field
TS-6199
USB stick LANE62, install media 6.2.1. Comes back to the shop
1
Technician
By others
Gate operator with dry-contact open input and closed limit
If fitted
Field
Figure 1. How it connects. Blue is our LANE network, orange is the customer’s OFFICE network. Numbers are switch 
ports. (SK-6201)
Unattended Lane Installation Guide
Page 4 of 22

--- page 5 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
5  Shop build
Do Section 5 in order. Set every device address in the shop, not on the tailgate. Sections 5.2 through 5.9 
take about 3-1/2 hours once the kiosk is wired. Wiring and the FT-022 bench test are on top of that.
5.1  Assemble and wire the kiosk
WARNING  The kiosk is live at 120 VAC on the bench too. Section 3.1 applies: feed off, UPS off, and 
proved dead with a meter before you work on the AC side.
1.
Mount PS1, the fuse block, TB1, the PoE switch and the ADAM-6060 on the DIN rail. Mount the 
PC, display, printer and card reader. Set the UPS in the base.
2.
Wire the 24 VDC side from Section 7.2. Jumper RL0+ to RL1+. Leave F6 empty.
3.
Land the kiosk side of TB1 from Section 7.4.
4.
Plug PS1, the PoE switch supply and the printer supply into the UPS. Plug the UPS itself and the 
heater/fan into the 120 V duplex.
5.
Connect the display to the PC (HDMI and USB) and the card reader to a PC USB port. Patch the 
ADAM to switch port 3 and the printer to switch port 4. Leave both PC network ports empty for 
now.
6.
Looking at the back of the PC, label the left network port LANE and the right one OFFICE.
7.
Wire the traffic light and both pairs of photo eyes to the field side of TB1 (Section 7.4) and line the 
eyes up on the bench.
8.
If the job has a gate, put a jumper from TB1-6 to TB1-7 to stand in for the closed limit and tag it 
BENCH ONLY. Put a meter set to continuity across TB1-4 and TB1-5. If there is no gate, leave TB1-4 
through TB1-7 empty.
9.
Meter the 24 V bus to the 0 V bus for a short. Then turn on the 120 V feed, the UPS, and the kiosk 
main switch, in that order.
Check: 24 VDC at fuses F1 through F5. The PC, display, PoE switch and ADAM light up.
5.2  Set up the PC
10.
With a USB keyboard plugged in, restart the PC and press Del as it powers up. Go to Power > 
Restore on AC Power Loss, change Last State to Power On, and press F10 to save.
Check: The setting reads Power On before you save. Without it, somebody has to open the kiosk 
and push the button after a long outage.
11.
Go through the Windows first-run screens with no network plugged in. Make a local account 
named tssadmin (vault: Lane PC admin).
Check: You land on the Windows desktop. The clock is right and the time zone is the site’s. It ships 
as Central.
Unattended Lane Installation Guide
Page 5 of 22

--- page 6 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
12.
Run a patch cable from the left PC port (LANE) to switch port 1. Press Windows+R, type 
ncpa.cpl, press Enter.
Check: Two adapters. One now shows a connection and the other says the cable is unplugged. 
The connected one is the left port.
13.
Right-click the connected adapter, pick Rename, and name it LANE. Name the other one OFFICE. 
All capitals.
Check: The window shows LANE and OFFICE. Both adapters start out called “Ethernet”, so do not 
guess.
14.
Name the PC. This has to be done before the install script, because SQL Server keeps the name it 
was installed under. Open Start, type powershell, right-click Windows PowerShell, pick Run as 
administrator, and type:
Rename-Computer -NewName LANE-<SITE>-<LANE> -Restart
For example, site code BNCH, lane 1 is LANE-BNCH-1.
Check: The PC restarts. Open PowerShell again, type hostname, and it answers with the new 
name.
5.3  Install the lane software
15.
Plug in the LANE62 stick. Open Start, type powershell, right-click Windows PowerShell and pick 
Run as administrator. Type:
Set-ExecutionPolicy -Scope Process Bypass -Force
cd E:\LANE62
.\Install-TicketLane.ps1 -SiteCode <SITE> -LaneNumber <LANE>
For example: .\Install-TicketLane.ps1 -SiteCode BNCH -LaneNumber 1
Check: The first line says Checks OK. Installing LANE-<SITE>-<LANE>.
16.
Leave it alone until it finishes, about 14 minutes. SQL Server is about 8 of that, and nothing much 
moves on the screen while it runs.
Check: The last line says DONE (0) TicketLane 6.2.1 is installed and running.
If it says STOPPED with a number, look the number up in Section 9.2, fix that one thing, and run 
the same line again. It is safe to run again. It skips what is already done.
17.
Type ipconfig.
Check: LANE shows 10.20.30.10, mask 255.255.255.0, and the gateway is blank. That is on 
purpose. The script sets this, so do not change it by hand.
Every time you open a new PowerShell window to run one of our scripts, type the Set-
ExecutionPolicy and cd lines again first. They only last until you close the window.
Unattended Lane Installation Guide
Page 6 of 22

--- page 7 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
5.4  Get the laptop ready for the devices
Each device ships on its own factory address. You put the laptop on that network, talk to the device, give 
it its lane address, then put the laptop back on 10.20.30.200.
18.
Plug the service laptop into switch port 8. The setup tools are in the tools folder on the LANE62 
stick.
19.
To change the laptop’s address: Windows+R, ncpa.cpl, right-click the laptop’s wired adapter, 
Properties, Internet Protocol Version 4, Properties, Use the following IP address. The mask is 
always 255.255.255.0. Leave the gateway blank.
Device
Factory address
Put the laptop on
Use
Change device to
NPort
192.168.127.254
192.168.127.10
Web browser
10.20.30.21
ADAM-6060
10.0.0.1
10.0.0.10
Adam/Apax .NET Utility
10.20.30.22
Printer
192.168.192.168
192.168.192.10
EpsonNet Config
10.20.30.23
Plate camera
192.168.0.90
192.168.0.10
Web browser
10.20.30.31
Overhead camera
192.168.0.90
192.168.0.10
Web browser
10.20.30.32
All of them, 
when done
10.20.30.200
5.5  NPort and scale signal
20.
Plug in the NPort’s wall adapter and patch it to switch port 2. Put the laptop on 192.168.127.10 
and browse to http://192.168.127.254.
21.
Set the address to 10.20.30.21, mask 255.255.255.0, gateway blank. Save and restart the NPort. 
Put the laptop on 10.20.30.200 and browse to http://10.20.30.21.
Check: The NPort page opens at the new address.
22.
Set these, then save and restart:
Setting
Value
Setting
Value
Name
NPORT-LANE<LANE> (lane 1 is 
NPORT-LANE1)
Max connection
2
Baud, data, stop, 
parity
9600, 8, 1, None
Delimiter 1
0D, enabled
Flow control
None
Delimiter 2
0A, enabled
FIFO
On
Delimiter process
Do nothing
Interface
RS-232
Force transmit
0
Operating mode
TCP Server
Local TCP port
4001
TCP alive check
1 min
Inactivity time
0
It ships at 115200 baud, with one connection and the delimiters off. All three have to be changed.
23.
With the demo cart 920i, wire cable TS-6161 to Port 3 from Section 7.3 and plug it into the NPort. 
In the indicator’s setup mode, SERIAL menu, PORT 3, set:
BAUD
BITS
TERMIN
EOLDLY
ECHO
STREAM
9600
8NONE
CR/LF
0
OFF
LFT
Unattended Lane Installation Guide
Page 7 of 22

--- page 8 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
Leave Port 1 alone so a laptop can still get on it.
24.
On the laptop, run PuTTY from the tools folder. Connection type Raw, host 10.20.30.21, port 
4001, Open. Put about 34,560 lb on the simulator.
Check: Lines like these roll by, about 4 a second, with the same weight as the indicator:
   34560LG
   34560LG
   34540LGM
L is pounds and G is gross. Nothing after the G is a good reading, M is motion, I is invalid, O is over 
or under range. Close PuTTY when you are done.
5.6  ADAM-6060
25.
Put the laptop on 10.0.0.10. Open the Adam/Apax .NET Utility and find the module at 10.0.0.1. 
Change the address to 10.20.30.22, mask 255.255.255.0, no gateway. Leave Modbus at port 502, 
unit 1. Put the laptop back on 10.20.30.200.
Check: The utility finds the module at 10.20.30.22.
26.
Set the fail-safe. Do not skip this one. Without it, the light stays green when the PC dies.
Host idle timeout
RL0 (red)
RL1 (green)
RL2 (gate)
30 sec
ON
OFF
OFF
Check: Read the settings back from the module. You will prove it works in Section 5.9.
5.7  Ticket printer and card reader
27.
Load the 80 mm paper. Hold Feed while you turn the printer on.
Check: It prints a sheet that shows its address, 192.168.192.168 out of the box.
28.
Put the laptop on 192.168.192.10 and open EpsonNet Config. Set the printer to manual, 
10.20.30.23, mask 255.255.255.0, no gateway. Put the laptop back on 10.20.30.200.
Check: Hold Feed at power on again. The sheet shows 10.20.30.23.
29.
On the lane PC, install the Epson APD6 driver from the tools folder, with a TCP port to 
10.20.30.23, port 9100. Name the printer exactly LANE_TICKET.
Check: Settings > Printers lists LANE_TICKET, and a Windows test page comes out. With any other 
name the kiosk says the ticket printed and nothing comes out.
30.
On the lane PC, open pcProxConfig from the tools folder. Load config\lane_prox.hwg+ from 
the stick and write it to the reader.
Check: Open Notepad and hold test card 1 to the reader. It types 00001 and drops to the next 
line. Test card 2 types 00002.
Unattended Lane Installation Guide
Page 8 of 22

--- page 9 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
5.8  Cameras
CAUTION  Both cameras come out of the box on the same address, so plug in one at a time. Do the 
plate camera all the way through, then plug in the overhead camera.
31.
Plug the plate camera into switch port 5. Put the laptop on 192.168.0.10 and browse to 
http://192.168.0.90. Set the root password (vault: Lane cameras).
32.
In the camera’s pages, set:
Setting
Value
Second user
lanesnap, role Viewer (vault: Lane camera snapshot). TicketLane logs in with 
this one
Time
NTP server 10.20.30.10. Zone US Central, or the site’s zone. They ship on UTC
Picture size
1280x720
Address (set this last)
Plate 10.20.30.31, overhead 10.20.30.32. Mask 255.255.255.0, no router
33.
Put the laptop back on 10.20.30.200 and browse to the new address. Label the camera PLATE or 
OVERHEAD.
Check: The camera page opens, and its clock matches the lane PC.
34.
Do the same for the overhead camera on switch port 6, using 10.20.30.32.
Check: Both cameras open, one at each address.
5.9  Site settings, license and backup
35.
Open Start, type notepad, right-click it, Run as administrator. Open C:\ProgramData\
TicketLane\lane.config.json. Change only these, and leave every comma, quote mark and 
bracket where it is:
Line
Put in
Looks like
siteName
Site name from the data sheet
"Tombigbee Scale - 
Bench",
scale.capacityLb, 
scale.divisionLb
Off the data plate of the indicator you are 
hooked to. In the shop that is the demo 
cart. The site’s numbers go in on site
200000,  and  20,
gate.enabled
true if there is a gate, false if not. No 
quote marks
true,
ticket.headerLines
Three lines: name, address, phone
"LINE 1",  "LINE 2",  
"LINE 3"
The site code, lane number and backup path are filled in by the scripts.
36.
Copy <SITE>-<LANE>.lic to C:\ProgramData\TicketLane\License. Then, in PowerShell 
run as administrator, type:
Restart-Service TicketLaneSvc
Get-Service TicketLaneSvc
Check: Status says Running. If it will not start, look at the end of C:\ProgramData\
TicketLane\Logs\lane.log. “config parse error, line nn” tells you which line has the typing 
mistake.
Unattended Lane Installation Guide
Page 9 of 22

--- page 10 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
37.
Plug the OFFICE port into the shop network. It ships set to pick up an address by itself. In 
PowerShell run as administrator, type:
Set-ExecutionPolicy -Scope Process Bypass -Force
cd E:\LANE62
.\Set-LaneBackup.ps1 -CopyTo \\SHOP-FS1\LaneBackup
It asks for a user and password. Use a login that has Modify on the share.
38.
Open Start, type task scheduler, open it, and click Task Scheduler Library. Right-click 
TicketLane Nightly Backup and pick Run.
Check: A file named TicketLane_ with today’s date, ending in .bak, shows up in C:\TicketLane\
Backup and in \\SHOP-FS1\LaneBackup. Look in both.
39.
Run C:\Program Files\TicketLane\TLDiag.exe.
Check: All six tiles are green, like Figure 2. The scale tile says Good and about 4.0 per sec. Both 
cameras’ clocks are within 2 sec.
Figure 2. TLDiag with everything good and a truck on. On the I/O tile, DI 0 1 2 3 is entry eye, exit eye, gate closed, kiosk 
door. 1 is clear or closed, 0 is blocked or open. RL 0 1 2 is red, green, gate.
40.
Press each test button: Red, Green, Pulse gate, Print test ticket, Take pictures.
Check: The red and green lights work. The meter on TB1-4 and TB1-5 closes once for about 3/4 
second (gate jobs only). One ticket comes out with the right header and no UNLICENSED across 
the bottom. Both pictures come up.
41.
Prove the fail-safe. In PowerShell run as administrator, type Stop-Service TicketLaneSvc 
and watch the light.
Check: Red within 35 seconds, and the gate contact does not move. Then type Start-Service 
TicketLaneSvc.
Unattended Lane Installation Guide
Page 10 of 22

--- page 11 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
5.10  Bench test, FT-022
42.
From the desktop, do FT-022 tests 2 through 5, 15, 17 and 19, and read the camera clocks for test 
14. For test 19, browse from a shop PC to https://, the OFFICE address from ipconfig, then 
:8443. A certificate warning is normal here.
43.
The rest need the kiosk screen, so lock the kiosk down for the test. In PowerShell run as 
administrator, type:
Set-ExecutionPolicy -Scope Process Bypass -Force
cd E:\LANE62
.\Set-LaneKiosk.ps1
It asks for a password for the lane user (vault: Lane kiosk user). Restart the PC when it finishes.
Check: The kiosk screen comes up by itself within 3 minutes.
44.
Do FT-022 tests 1, 6 through 14, 16 and 18. Fix and retest anything that fails. The kiosk does not 
leave the shop with a test failed.
45.
Take the lockdown back off so the site crew has a desktop to work from. USB keyboard, 
Ctrl+Alt+Del, Sign out, hold Shift while it signs out, and log in as tssadmin. In PowerShell run as 
administrator, type:
Set-ExecutionPolicy -Scope Process Bypass -Force
cd E:\LANE62
.\Set-LaneKiosk.ps1 -Undo
Restart the PC.
Check: It comes up to Windows and not the kiosk screen. Log in as tssadmin.
5.11  Pack it for the road
46.
Shut Windows down. Turn off the kiosk main switch, the UPS, and the 120 V feed. Prove it dead.
47.
Take out the BENCH ONLY jumper on TB1-6 and TB1-7. Left in, the lane thinks the gate is always 
closed. Take off the bench light, eyes, meter and NPort.
Check: The field side of TB1 is empty.
48.
Leave the UPS switched off and unplug its battery lead for the truck ride. Tag it.
49.
Write the kiosk and PC serial numbers on the site data sheet and put FT-022 in the job folder. 
Pack with the kiosk: NPort with adapter and serial cable, both labeled cameras and brackets, 
traffic light, two eye pairs, six surge protectors, fiber converters if needed, test cards, two rolls of 
paper, and the LANE62 stick.
Unattended Lane Installation Guide
Page 11 of 22

--- page 12 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
6  On-site install
This is a one-day job for two people if the conduit is in. The device addresses, software and license were 
done in the shop. Read Section 3 first. It applies to everything below.
6.1  Look before you start
1.
Walk the site against Section 2.2. Check that the indicator is a 920i and nothing is wired to Port 3.
2.
Ask the customer’s IT person whether any of their network is 10.20.30.x.
Check: The answer is no. If it is yes, stop and call the shop before you plug anything in. Our side 
has to be renumbered, and that is done from the shop.
3.
Tell the scale house you are starting and cone both approaches.
6.2  Mount and wire
4.
Set the kiosk on the anchor bolts, level it, and tighten.
5.
With the breaker locked out, land 120 V hot, neutral and ground on the kiosk inlet terminals.
6.
Pull two Cat6 runs from the scale house to the kiosk and mark both ends of each, LANE and 
OFFICE, before you pull. Pull one Cat6 from the kiosk to each camera. Seal the conduit openings.
7.
If a yard run is over 300 ft, use a fiber converter pair (TS-6172) on that run, one converter at each 
end. Plug the kiosk-end converter into the UPS.
8.
Put a surge protector on both ends of both yard runs and on the kiosk end of each camera cable. 
Six in all. Ground them to the kiosk ground bar or the scale house ground.
9.
Mount the traffic light where the driver can see it, one photo eye pair across the entry end and 
one across the exit end. A truck hanging off either end has to break that beam.
10.
Mount the plate camera 4 to 5 ft off the ground, 20 to 30 ft from where the bumper stops. Mount 
the overhead camera looking down into the bed.
11.
Land the light, the eyes and the gate on TB1 from Section 7.4. Ground the field cable shields at the 
kiosk ground bar, kiosk end only. If there is no gate, leave TB1-4 through TB1-7 empty.
CAUTION  The gate output is a dry contact. We never put voltage on the gate operator.
12.
Set the NPort beside the indicator and plug in its adapter. Do not connect it to the indicator yet. 
Connect the network cables:
Cable
Scale house or field end
Kiosk end
Yard run LANE
NPort
Switch port 2
Yard run OFFICE
Customer’s switch
PC right port, OFFICE
Plate camera
Plate camera
Switch port 5
Overhead camera
Overhead camera
Switch port 6
Switch ports 1, 3 and 4 (PC, ADAM, printer) were patched in the shop.
Unattended Lane Installation Guide
Page 12 of 22

--- page 13 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
13.
Plug the UPS battery lead back in. Turn on the breaker, then the UPS, then the kiosk main switch. 
Log in as tssadmin (vault: Lane PC admin).
Check: The Windows desktop comes up. In TLDiag (C:\Program Files\TicketLane\
TLDiag.exe) every tile but SCALE is green. SCALE is red until Section 6.3.
6.3  Connect the indicator
This breaks the seal. The registered technician does it, following Section 3.2.
14.
Do Section 3.2 steps 1 through 3. Then, in the SERIAL menu, PORT 3, set these and nothing else:
BAUD
BITS
TERMIN
EOLDLY
ECHO
STREAM
9600
8NONE
CR/LF
0
OFF
LFT
15.
Wire cable TS-6161 to Port 3 from Section 7.3 and plug it into the NPort. The shield goes to the 
920i ground stud, at that end only.
16.
Leave setup mode and look at TLDiag before you put the new seal on.
Check: The SCALE tile is green and says Good, about 4.0 per sec, and the weight matches the 
indicator. If not, use Section 9.1 and fix it while the seal is still off.
17.
Finish Section 3.2, steps 4 through 6.
Check: New seal on, new seal number on the site data sheet, placed-in-service report filled out.
6.4  Site settings
18.
Open Start, type notepad, right-click it, Run as administrator, and open C:\ProgramData\
TicketLane\lane.config.json. Set scale.capacityLb and scale.divisionLb off the 
site indicator’s data plate. Numbers only, no commas inside them. Check that siteName, 
gate.enabled and the three ticket.headerLines match the data sheet. Touch nothing else. 
Save.
19.
Open Start, type powershell, right-click Windows PowerShell, pick Run as administrator, and 
type:
Restart-Service TicketLaneSvc
Get-Service TicketLaneSvc
Check: Status says Running. If not, the end of C:\ProgramData\TicketLane\Logs\lane.log 
gives the line number with the mistake.
6.5  Light, eyes, gate and cameras
WARNING  The next steps move the gate. Keep people and trucks clear of it, and have somebody 
watching it.
20.
In TLDiag, press Red on / off and Green on / off.
Check: The right color lights each time.
Unattended Lane Installation Guide
Page 13 of 22

--- page 14 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
21.
With the beams clear, look at the I/O tile. Then block the entry eye, and then the exit eye, with a 
piece of cardboard.
Check: DI 0 and DI 1 read 1 when clear. DI 0 goes to 0 for the entry eye, and DI 1 goes to 0 for the 
exit eye.
22.
If there is a gate, start with it closed and press Pulse gate once.
Check: DI 2 reads 1 with the gate closed. The gate opens once, and DI 2 goes to 0 as it leaves the 
limit. If it does anything else, recheck TB1-4 through TB1-7 and which terminals they land on at 
the operator.
23.
Park a truck on the scale where it will stop. Press Take pictures and aim the cameras.
Check: You can read the plate (a plate, not a grille) and see down into the bed. Both clocks are 
within 2 sec of the PC.
6.6  Customer network
24.
On the lane PC, press Windows+R, type ncpa.cpl, press Enter. Right-click OFFICE, Properties, 
Internet Protocol Version 4, Properties. Type in the address, mask, gateway and DNS from the 
customer’s IT. Do not touch LANE.
Check: Type ipconfig in PowerShell. OFFICE shows their numbers. LANE still shows 10.20.30.10 
with no gateway.
25.
From an office PC, in Edge or Chrome, go to https://<office address>:8443.
Check: It warns about the certificate. Go past the warning and the TicketLane login page opens.
26.
Copy C:\ProgramData\TicketLane\Cert\lane.cer from the lane PC to each office PC that 
will use it. Double-click it, then Install Certificate, Local Machine, Place all certificates in the 
following store, Trusted Root Certification Authorities. It needs an administrator on that PC, so 
get their IT person.
Check: Close the browser and open the page again. No warning.
27.
The PC takes its time from the internet. If the customer uses their own time server instead, type 
these in PowerShell run as administrator:
w32tm /config /manualpeerlist:"<time server>" /syncfromflags:manual /update
w32tm /resync
Check: Type w32tm /query /source. It names a time server and not “Local CMOS Clock”.
Unattended Lane Installation Guide
Page 14 of 22

--- page 15 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
6.7  Backup to the customer’s share
28.
The shop set the backup to go to our server. Point it at the customer’s share. Plug in the LANE62 
stick. Open Start, type powershell, right-click Windows PowerShell and pick Run as 
administrator. Type:
Set-ExecutionPolicy -Scope Process Bypass -Force
cd E:\LANE62
.\Set-LaneBackup.ps1 -CopyTo \\<server>\<share>
It asks for the user and password the customer’s IT gave you. If the share name has a space in it, 
put quotes around the whole path. Do not type the path in the config file yourself.
29.
Open Start, type task scheduler, open it, and click Task Scheduler Library. Right-click 
TicketLane Nightly Backup and pick Run.
Check: A TicketLane_ file with today’s date is in C:\TicketLane\Backup and on the customer’s 
share. Look in both. After this it runs by itself at 1:30 AM and keeps the last 14.
6.8  Checkout, lockdown and sign-off
30.
Get the customer’s scale operator. Do Part 1 of the checkout sheet (Section 8) from the desktop.
Check: Every Part 1 test is OK. Do not lock the kiosk down with one still open. You lose the 
desktop you need to fix it.
31.
Lock it down. In PowerShell run as administrator, type:
Set-ExecutionPolicy -Scope Process Bypass -Force
cd E:\LANE62
.\Set-LaneKiosk.ps1
It asks for a password for the lane user (vault: Lane kiosk user). Restart the PC when it finishes, 
and unplug the keyboard.
Check: The kiosk screen comes up by itself within 3 minutes.
32.
Do Part 2 of the checkout sheet on the kiosk screen. To get back to the desktop if something fails, 
see Section 9.3.
33.
Sign the sheet and have the customer sign it. Close and lock the kiosk, pull the cones, and call the 
office so they can load products, customers, trucks and prices.
34.
Turn in the checkout sheet, the site data sheet and the placed-in-service report the same day. 
Bring the LANE62 stick back to the shop.
Unattended Lane Installation Guide
Page 15 of 22

--- page 16 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
7  Settings
7.1  Lane network
Mask 255.255.255.0, no gateway on anything, same at every site. On a multi-lane site each lane has its 
own switch and its own copy of this network. Never tie two lanes together on the LANE side.
Device
Address
Switch port
Factory address
Ports
Lane PC, LANE
10.20.30.10
1
Set by the install 
script
NTP for the cameras, UDP 
123
NPort 5110
10.20.30.21
2
192.168.127.254
TCP 4001, web page TCP 
80
ADAM-6060
10.20.30.22
3
10.0.0.1
Modbus TCP 502, unit 1
Ticket printer
10.20.30.23
4
192.168.192.168
TCP 9100
Plate camera
10.20.30.31
5 (PoE)
192.168.0.90
HTTP 80
Overhead camera
10.20.30.32
6 (PoE)
192.168.0.90
HTTP 80
Spare
7
Service laptop
10.20.30.200
8
Technician use only
Lane PC, OFFICE
From customer 
IT
Not on this switch. 
Goes to the 
customer’s switch
DHCP
TCP 8443 in. Has the only 
gateway
7.2  24 VDC wiring, inside the kiosk
From
To
Wire
Fuse
PS1 +24 V through F1
Lane PC
Red
5 A
PS1 +24 V through F2
Touch display
Red
3 A
PS1 +24 V through F3
ADAM-6060 +Vs
Red
1 A
PS1 +24 V through F4
ADAM RL0+ and RL1+, jumpered together (traffic light)
Red
1 A
PS1 +24 V through F5
TB1-8 and TB1-12 (photo eyes)
Red
1 A
F6
Spare
None fitted
PS1 0 V
0 V bus. PC, display, ADAM, TB1-3, TB1-9 and TB1-13 
return here
Blue
Door switch
ADAM DI3 and DI GND, factory wired
Violet
7.3  Scale cable TS-6161, at the indicator
920i Port 3
NPort DB9
Wire
TxD
Pin 2 (RxD)
White
RxD
Pin 3 (TxD)
Green
GND
Pin 5 (GND)
Black
Ground stud
No connection
Bare shield, indicator end only
Unattended Lane Installation Guide
Page 16 of 22

--- page 17 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
7.4  Field strip TB1
The kiosk side is landed in the shop. The field side is landed on site. Wire color is the field cable lead.
TB1
Field side: what it is
Field wire
Kiosk side
Traffic light
1
RED lead
Red
ADAM RL0-
2
GREEN lead
Green
ADAM RL1-
3
Common
White
0 V bus
Gate operator (leave empty if there is no gate)
4
OPEN input, dry contact
Black
ADAM RL2+
5
Operator common
White
ADAM RL2-
6
Gate closed limit
Red
ADAM DI2
7
Gate closed limit common
Green
ADAM DI GND
Entry eye
8
+24 V, emitter and receiver
Brown
F5
9
0 V, emitter and receiver
Blue
0 V bus
10
Receiver contact
Black
ADAM DI0
11
Receiver contact common
White
ADAM DI GND
Exit eye
12
+24 V, emitter and receiver
Brown
F5
13
0 V, emitter and receiver
Blue
0 V bus
14
Receiver contact
Black
ADAM DI1
15
Receiver contact common
White
ADAM DI GND
16 to 18
Spare
Field cable shields go to the kiosk ground bar, kiosk end only. Wire the eyes so the receiver contact is 
closed when the beam is clear. That way a broken wire looks like a blocked eye.
7.5  What the light does
When
Light
Nobody on the scale
Green
Weight goes over 1,000 lb
Red
Ticket printed
Stays red. Gate pulses open once, 0.75 sec
Under 500 lb and both eyes clear for 3 sec
Back to green
Any fault
Red
PC or service dead
Red, from the ADAM fail-safe, within 35 sec. Gate stays 
put
The lane takes a weight after 8 good readings in a row, about 2 seconds after the truck settles.
Unattended Lane Installation Guide
Page 17 of 22

--- page 18 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
7.6  Names, files and passwords
What
Where
Config file
C:\ProgramData\TicketLane\lane.config.json
Logs
C:\ProgramData\TicketLane\Logs (install.log for the install script, 
lane.log for the lane)
License folder
C:\ProgramData\TicketLane\License
Certificate for office PCs
C:\ProgramData\TicketLane\Cert\lane.cer
Backups
C:\TicketLane\Backup, 1:30 AM, keeps 14. Task name TicketLane Nightly 
Backup
TLDiag
C:\Program Files\TicketLane\TLDiag.exe
Service
TicketLaneSvc
Vault, folder Lane Standard
Lane PC admin (tssadmin), Lane kiosk user (lane), Lane cameras (root), Lane 
camera snapshot (lanesnap)
Unattended Lane Installation Guide
Page 18 of 22

--- page 19 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
8  Checkout
Do every test with the customer’s scale operator watching. Write the result in the box. Do not leave the 
site with a test failed.
Customer and site
Date
Site code and lane
Kiosk S/N
#
Test
Should do
Result
OK
Part 1. From the desktop with TLDiag, before lockdown
1
TLDiag
All six tiles green
2
Empty scale
TLDiag and indicator both read zero
3
Loaded truck
TLDiag weight is the same as the indicator (write 
both)
4
Pictures
Plate is readable, bed is in view, clocks within 2 
sec
5
Backup, run by hand
Today’s file is on the PC and on the customer’s 
share
6
Fail-safe: Stop-Service 
TicketLaneSvc
Red within 35 sec, gate does not move. Start-
Service TicketLaneSvc after
7
Office page
Login page opens from an office PC, no warning
Part 2. On the kiosk screen, after lockdown
8
Empty scale
Light is green
9
Loaded truck pulls on
Red over 1,000 lb. No weight taken while it is 
moving
10
Stop with tail in entry eye
Screen says PULL FORWARD, no weight taken
11
Stop with nose in exit eye
Screen says BACK UP, no weight taken
12
Centered, test card 00001
TEST TRUCK 1 comes up
13
Ticket
Prints once. Header, date, time, truck and number 
right, weight same as indicator, not UNLICENSED
14
Gate, if fitted
Opens once after the ticket
15
Truck leaves
Green about 3 sec after it clears both eyes
16
Unplug the NPort, then plug it in
SCALE OFFLINE within 10 sec and light red. Back 
by itself within 15 sec
17
Breaker off, 1 minute
Kiosk stays up on the UPS
18
UPS off too, wait for a dark 
screen, then breaker on, UPS on
Kiosk screen back by itself within 3 min
Notes and open 
items
Signed
Name
Signature
Date
Technician
Customer
Unattended Lane Installation Guide
Page 19 of 22

--- page 20 of 22 ---
Tombigbee Scale & Systems, Inc.
IG-014  Rev C
9  Troubleshooting
Open TLDiag first and find the tile that is red. Then read the last few lines of C:\ProgramData\
TicketLane\Logs\lane.log in Notepad. If the kiosk is locked down, Section 9.3 gets you to the 
desktop.
9.1  By what you see
What you see
Likely cause
What to do
Scale
Garbage characters in PuTTY
NPort is still at 115200 baud
Set the NPort to 9600, 8, 1, None (5.5). Check 
that Port 3 is 9600, 8NONE
Nothing at all in PuTTY
TxD and RxD swapped at the 
indicator, or STREAM is not LFT
White from 920i TxD goes to NPort pin 2 
(7.3). Check the Port 3 settings
SCALE tile red and the office 
page will not open
LANE and OFFICE yard runs are 
swapped
LANE goes to the NPort and switch port 2. 
OFFICE goes to the customer’s switch and the 
PC’s right port
SCALE OFFLINE
NPort has no power, or the LANE 
run is unplugged or cut
Check the NPort adapter, both ends of the 
LANE run, and any fiber converters
lane.log says “partial frame”
NPort delimiters are off
Turn on Delimiter 1 (0D) and Delimiter 2 (0A) 
(5.5)
Scale works in PuTTY but not on 
the lane
NPort Max connection is still 1, 
and PuTTY has it
Close PuTTY. Set Max connection to 2 (5.5)
Weight shows but the lane will 
not take it
Truck still moving (M), or an eye is 
blocked
Wait for the weight to settle. Look at DI 0 and 
DI 1 on the I/O tile
Light, eyes and gate
Screen stuck on PULL 
FORWARD or BACK UP
Entry eye (PULL FORWARD) or exit 
eye (BACK UP) is dirty, out of line, 
or has a broken wire
Clean and line it up. If both eyes read 0, check 
fuse F5. Then check TB1-8 to 15
Light stays red with nobody on
An eye reads blocked, weight is 
over 500 lb, or there is a fault
Check DI 0 and DI 1, the indicator zero, and 
the tiles
Neither light works
Fuse F4
Try the TLDiag buttons, then F4, then TB1-1 
to 3
I/O tile red
ADAM has no power or is off the 
network
Check fuse F3, switch port 3 and the address 
(5.6)

… (the rest is in the original file)
```
