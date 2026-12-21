# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IE-INS-063\_Rev\_A\_Scalehouse\_Node\_Installation.docx

[Open the file](output/IE-INS-063_Rev_A_Scalehouse_Node_Installation.docx) · Word document, 367 KB

**Scalehouse Node Installation**

| Document no. | IE-INS-063                                                                                                                                                                                                    |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Revision     | A                                                                                                                                                                                                             |
| Date         | 10/23/2026                                                                                                                                                                                                    |
| Applies to   | Scalehouse node (Corvane EB-310), Ubuntu Server 24.04.3 LTS, scaleticket 4.2.1-1, with Tolland HW-820 and HW-720 indicators. Wave 1 sites: Seagoville, Dallas Singleton, Bridgeport, Fort Worth, Chico, Waco. |
| Prepared by  | Infrastructure Engineering                                                                                                                                                                                    |
| Checked by   | Teresa Henderson, Field Services Signature / date:                                                                                                                                                            |
| Approved by  | Virginia Wood, Infrastructure Engineering Signature / date:                                                                                                                                                   |

| **Find it fast**                             | **Page**                                | **Site data sheet**      | **Page**                          |
|----------------------------------------------|-----------------------------------------|--------------------------|-----------------------------------|
| **BACK-OUT (Section 8)**                     | [**32**](#back-out)                     | Seagoville Sand & Gravel | [40](#seagoville-sand-gravel-sgv) |
| If something does not look right (Section 9) | [35](#if-something-does-not-look-right) | Dallas Singleton Yard    | [41](#dallas-singleton-yard-dsy)  |
| Part A: bench work (Section 5)               | [4](#part-a-bench-work-at-irving-blvd)  | Bridgeport Quarry        | [42](#bridgeport-quarry-brg)      |
| Part B: site work (Section 6)                | [17](#part-b-site-work)                 | Fort Worth Rail Yard     | [43](#fort-worth-rail-yard-fwr)   |
| Acceptance tests (Section 7)                 | [28](#acceptance-tests)                 | Chico Quarry             | [44](#chico-quarry-chc)           |
| Installation record (Section 10)             | [38](#installation-record)              | Waco Pit                 | [45](#waco-pit-wco)               |

#### 1. Purpose and scope

This instruction covers the installation of one scalehouse node at each of the six wave 1 sites. The node is a small PC in the scalehouse cabinet. It reads the truck scale, prints the ticket and sends it to TicketHub in Dallas. It replaces the WeighPoint PC.

It covers the bench work at 1140 Irving Blvd, the site work, the acceptance tests and back-out to WeighPoint. It does not cover the cabinet, UPS, conduit and 120 V circuit (Facilities), the switch ports (Network), or anything behind the calibration seal (licensed scale company only).

Design basis: IE-DSN-118 Rev 1.2, IE-DWG-207 Rev 2, Tolland TS-0820-04 Rev. F, and the SHN site register as updated 10/09/2026. Everything you need from them is printed here.

#### 2. Who does this and how long it takes

One Field Services technician. The same technician does the bench work and takes the unit to site. No Linux knowledge is needed.

| **Part**            | **Where**                         | **Time to allow**                                                                        |
|---------------------|-----------------------------------|------------------------------------------------------------------------------------------|
| A. Bench work       | Irving Blvd shop, bench drop B-07 | 4 hours, in one day                                                                      |
| B. Site work        | Site                              | 1 hour before the scale closes. After it closes: 1 hour with one scale, 2 hours with two |
| Acceptance tests    | Site                              | 1 hour. All eight passed by **9:00 PM**, or back out                                     |
| Back-out, if needed | Site                              | 45 minutes                                                                               |

##### How to read the steps

- Keep your own site data sheet (Appendix A) beside you. Leave the other five in the truck.

- Do the steps in order. Tick each box when the step is done.

- A name in angle brackets and capitals means: use the value with that name on your data sheet. Type the value only, without the \< and \> signs. Example: where a step says **\<HOST NAME\>**, at Seagoville you type shn-sgv-01.

- A shaded line in typewriter letters is a command. Type it exactly, then press Enter. Capitals, spaces and dots all count. If it runs onto a second printed line it is still one command: type one space where the line breaks and press Enter only at the very end.

- **“You should see” is how you know the step worked.** If you see something else, do not go on. Go to Section 9 (page [35](#if-something-does-not-look-right)).

- Commands that work often print nothing. The prompt comes back, ending in \$, and that is good.

##### Four things that look wrong and are not

- **A password shows nothing while you type it**, not even dots. The keyboard is working. Type it and press Enter.

- The first command that starts with sudo asks \[sudo\] password for shnadmin:. It is the same password. It may ask again later.

- **With no network cable in LAN1 the node sits for about 2 minutes** at “Wait for Network to be Configured” when it starts, then carries on. Do not pull the power.

- The text editor (nano) does not use the mouse. Move with the arrow keys, delete with Backspace, type. **To save and get out: hold Ctrl and press O, press Enter, then hold Ctrl and press X.** To get out without saving: Ctrl and X, then N.

#### 3. What you need

##### Get these beforehand

| **What**                                                                                                                                | **From**                            | **When**                                                      |
|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|---------------------------------------------------------------|
| Enrollment token for this node. Give the site code and change number from the data sheet. Works once. Dies 72 hours after it is issued. | IE service desk, 214-555-0140       | Ask by noon the working day before the bench day. Not earlier |
| Access to the SHN folder in the password vault, in the shop **and** from your phone or laptop at the site                               | Already set up for Field Services   | Check it before the bench day                                 |
| “Cabinet and UPS are in and live”                                                                                                       | Facilities                          | Before you load the truck                                     |
| A scale operator who stays until the tests are done, with the operator PC logged in                                                     | Scalehouse, phone on the data sheet | The day before                                                |
| A truck or pickup to stand on the scale                                                                                                 | Your own truck will do              | On the night                                                  |

##### Parts, one set per site

| **Part**                                                                                             | **Qty**     | **Where**                 |
|------------------------------------------------------------------------------------------------------|-------------|---------------------------|
| Node, Corvane EB-310, with 24 V supply. Use the serial number on the data sheet                      | 1           | Irving Blvd cage, shelf 4 |
| Ticket printer, Epson TM-T88VI, with power supply and paper. Use the serial number on the data sheet | 1           | Irving Blvd cage, shelf 4 |
| W2 patch cable, Cat6, blue, 25 ft                                                                    | 1           | Kit                       |
| W5 patch cable, Cat6, white, 25 ft                                                                   | 1           | Kit                       |
| Scale cable: the type and number on the data sheet, line **\<KIT\>**                                 | 1 per scale | Kit                       |
| Cable labels, ferrules, tag “BACK-OUT - DO NOT REMOVE”                                               | 1 set       | Kit                       |

##### Tools

- Laptop with a real Ethernet jack, and a spare patch cable

- HDMI monitor and USB keyboard. **Take them to site as well**

- Two USB sticks: UBUNTU-SHN (installer) and CHM-TOOLS (company files)

- 2.5 mm flat terminal driver, No. 2 Phillips, side cutters, wire stripper, ferrule crimper, multimeter

- Wire labels, pen, electrical tape, zip ties, flashlight, phone with camera

#### 4. Safety and stop conditions

- **Traffic.** Trucks and loaders move near the scale, and at Fort Worth trains do. Wear the site PPE. Do not walk onto the scale or to an outdoor indicator until the operator says it is clear.

- **Electricity.** The 120 V circuit and the UPS belong to Facilities. Plug into the UPS. Open nothing. Switch an indicator off before you touch its terminals.

- **Weather.** Do not handle the scale cable or an outdoor indicator during lightning.

- **Calibration seal.** The small plate on the left side of each indicator, with the lead-and-wire seal, stays shut. You work only under the comms cover at the rear.

| **STOP when**                                                             | **Do this**                                                         | **Call**                          |
|---------------------------------------------------------------------------|---------------------------------------------------------------------|-----------------------------------|
| A calibration seal is broken or missing, before or after you start        | Keep the scale out of use                                           | Scale Operations 214-555-0150     |
| WeighPoint shows an open ticket, or a truck is still on site to weigh out | Wait until it shows 0 open. Do not touch WeighPoint or an indicator | Nobody, just wait                 |
| The cabinet or UPS is not in or has no power                              | Do not start the site work                                          | Facilities, then Teresa Henderson |
| More than 14 days have passed since the full data load (A87)              | Do not cut over                                                     | IE on-call 214-555-0144           |
| One step has held you up for 15 minutes and Section 9 has not fixed it    | Stop trying things                                                  | IE on-call 214-555-0144           |
| **It is 9:00 PM on the cutover day and AT-1 to AT-8 have not all passed** | **Back out: Section 8, page [32](#back-out)**                       | IE on-call 214-555-0144           |
| A real customer ticket has been issued on the node                        | Do not back out on your own                                         | IE on-call 214-555-0144           |

#### 5. Part A: Bench work at Irving Blvd

You need your site data sheet, the installation record (Section 10) and the token. Nothing here touches the live site. Finish Part A in one day.

(picture: Front of the node: LAN1 at far left, then LAN2, COM1, COM2. Power button, HDMI and USB are on the top face.)

Figure 1. Node, front face. The two LAN jacks look the same.

##### Get ready

STOP. Do not stage the node early. The hub keeps only 14 days of changes, so the data load done here goes stale.

A1 ☐ Check that today is inside **\<BENCH WINDOW\>**.

You should see: today’s date between the two dates.

A2 ☐ Fill in the top block of the installation record: site, change number, your name.

You should see: the record in your hand names the same site as your data sheet.

WARNING. Never write the password or the token on this document, on a label or in an email.

A3 ☐ In the password vault, make a new entry named **\<VAULT ENTRY\>** with user name shnadmin and a new password that no other node has.

You should see: the entry listed in the SHN folder.

A4 ☐ Check that your token is for this site and was issued less than 72 hours ago.

You should see: the site code **\<SITE CODE\>** and a time inside the last 72 hours in what the service desk sent you.

A5 ☐ Take the node with serial number **\<NODE SERIAL\>** from the cage, shelf 4. Write the number on the record.

You should see: the same number on the node and on the data sheet.

WARNING. The site network knows this printer by its own hardware address. Another printer will not get the right address at site.

A6 ☐ Take the printer with serial number **\<PRINTER SERIAL\>**. Write the number on the record.

You should see: the same number on the printer and on the data sheet.

A7 ☐ Stick a wire label LAN1 beside the far-left jack and a label LAN2 beside the next one (Figure 1).

You should see: both jacks labeled.

A8 ☐ Clip the node to the bench rail.

You should see: the node sits firmly on the rail.

A9 ☐ Plug the monitor into HDMI and the keyboard into a USB port.

You should see: both plugs fully in.

A10 ☐ Run a patch cable from LAN1 to bench drop B-07.

You should see: a cable in LAN1. LAN2 stays empty.

WARNING. Leave the CHM-TOOLS stick out until a step asks for it.

A11 ☐ Put the UBUNTU-SHN stick into a USB port.

You should see: one stick in the node.

##### Setup screen

WARNING. Set the clock in UTC, not Dallas time. With a wrong clock the updates and the certificate fail.

Work out the UTC time first. The setup screen uses a 24-hour clock.

| **Bench day**               | **UTC is**            | **Example**      | **UTC date is tomorrow’s date from** |
|-----------------------------|-----------------------|------------------|--------------------------------------|
| Through Saturday 10/31/2026 | Dallas time + 5 hours | 9:15 AM is 14:15 | 7:00 PM Dallas time                  |
| From Sunday 11/01/2026      | Dallas time + 6 hours | 9:15 AM is 15:15 | 6:00 PM Dallas time                  |

A12 ☐ Plug the lead of the 24 V supply into the node.

You should see: the lead fully in.

A13 ☐ Plug the 24 V supply into the wall. If the node does not start, press the power button on its top face.

You should see: something on the monitor within a few seconds.

A14 ☐ Tap the DEL key about once a second until the setup screen opens.

You should see: a setup screen with menus that include Main, Advanced and Power.

Note. If it goes past, hold the power button until the node is off, press it again, and tap DEL sooner.

A15 ☐ Open Main \> System Date. Set today’s UTC date.

You should see: the UTC date, with the year 2026.

A16 ☐ Open Main \> System Time. Set the UTC time from the table above.

You should see: the UTC time, counting.

WARNING. The node ships with the wrong mode here. If this is missed, no weight will arrive at site.

A17 ☐ Open Advanced \> Serial Port 1 Mode. Set it to **\<COM1 MODE\>**.

You should see: Serial Port 1 Mode: **\<COM1 MODE\>**.

A18 ☐ Open Advanced \> Serial Port 2 Mode. Set it to **\<COM2 MODE\>**.

You should see: Serial Port 2 Mode: **\<COM2 MODE\>**.

A19 ☐ Open Power \> Restore on AC Power Loss. Set it to Power On.

You should see: Restore on AC Power Loss: Power On.

A20 ☐ Read the last three settings again. Tick them on the record.

You should see: **\<COM1 MODE\>**, **\<COM2 MODE\>** and Power On.

A21 ☐ Press F10 to save and leave. Confirm if it asks.

You should see: the node restarts.

A22 ☐ Straight away, tap F11 about once a second.

You should see: a boot menu.

A23 ☐ Choose the entry for the stick that starts with UEFI: and press Enter.

You should see: the Ubuntu installer, asking for a language. If a list with “Try or Install Ubuntu Server” comes first, press Enter on it.

##### Ubuntu installer

Move with the Tab and arrow keys. The space bar ticks or clears a box. Enter presses the marked button. On these screens a shaded line goes into a box: type it, then move on with Tab.

A24 ☐ Language: choose English. If it offers an installer update, choose “Continue without updating”.

You should see: the keyboard screen.

A25 ☐ Keyboard: leave English (US). Choose Done.

You should see: the “type of installation” screen.

A26 ☐ Type of installation: choose Ubuntu Server, **not** the minimized one. Leave the third-party drivers box empty. Choose Done.

You should see: the network screen.

STOP. If enp1s0 has no address, the cable is in the wrong jack. Move it to LAN1 and wait for the address.

A27 ☐ Network: read the line for enp1s0. Change nothing. Choose Done.

You should see: an address starting 10.1.90. on enp1s0 before you choose Done. enp2s0 not connected is normal.

A28 ☐ Proxy: leave it empty. Choose Done.

You should see: the mirror screen.

A29 ☐ Mirror: clear the address that is there and type this one.

http://mirror.corp.chalkhillmaterials.com/ubuntu

You should see: a message on the screen that the mirror passed its tests.

A30 ☐ Choose Done.

You should see: the storage screen.

A31 ☐ Storage: mark “Use an entire disk”. The disk is /dev/sda, 223.570G.

You should see: /dev/sda with 223.570G named as the disk.

A32 ☐ Storage: tick “Set up this disk as an LVM group”.

You should see: that box ticked.

A33 ☐ Storage: leave the LUKS encryption box empty. Choose Done.

You should see: a summary of the disk.

A34 ☐ Choose Done on the summary.

You should see: a warning that the disk will be erased.

A35 ☐ Choose Continue.

You should see: the profile screen.

A36 ☐ Profile, “Your name”: type this.

SHN Admin

You should see: SHN Admin in the box.

WARNING. This name goes into the node’s certificate. A wrong name cannot be put right later in this procedure.

A37 ☐ Profile, “Your server’s name”: type the host name from the data sheet.

\<HOST NAME\>

You should see: **\<HOST NAME\>**, all lower case, with two hyphens.

A38 ☐ Profile, “Pick a username”: type this.

shnadmin

You should see: shnadmin in the box.

A39 ☐ Profile, password: type the password from **\<VAULT ENTRY\>** in both password boxes.

You should see: both boxes filled and no error under them.

A40 ☐ Read the server’s name against the data sheet once more, letter by letter.

You should see: **\<HOST NAME\>**

A41 ☐ Choose Done.

You should see: the Ubuntu Pro screen.

A42 ☐ Ubuntu Pro: choose “Skip for now”, then Continue.

You should see: the SSH screen.

A43 ☐ SSH: tick “Install OpenSSH server”. Import no keys. Choose Done.

You should see: the box ticked, then the list of snaps.

A44 ☐ Snaps: tick nothing. Choose Done.

You should see: the install running. It takes about 11 minutes and ends with “Reboot Now”.

A45 ☐ Choose Reboot Now.

You should see: a message to remove the installation medium and press Enter.

A46 ☐ Pull the UBUNTU-SHN stick out.

You should see: no sticks in the node.

A47 ☐ Press Enter.

You should see: the node restarts. Within about a minute: \<HOST NAME\> login:

Note. If other text scrolls over the login line, wait half a minute and press Enter once.

##### First log-in

STOP. If the name is wrong, do not go on. Put the UBUNTU-SHN stick back in, switch the node off and on, and start again at step A22.

A48 ☐ Look at the name in front of login:.

You should see: **\<HOST NAME\>**, exactly as on the data sheet.

A49 ☐ Type the user name.

shnadmin

You should see: Password:

A50 ☐ Type the password from **\<VAULT ENTRY\>**. Nothing shows while you type. Press Enter.

You should see: the prompt:

shnadmin@\<HOST NAME\>:\~\$

A51 ☐ Check that the cable is in the right jack and this is the right unit.

ip -br link

You should see: enp1s0 is UP with the address **\<LAN1 MAC\>**, and enp2s0 is DOWN:

enp1s0 UP \<LAN1 MAC\> \<BROADCAST,MULTICAST,UP,LOWER_UP\>

A52 ☐ Set the time zone.

sudo timedatectl set-timezone America/Chicago

You should see: no message, just the prompt again.

STOP. If the time or date is wrong, switch the node off with its power button. Go back to A13, A14 and A15, set the UTC date and time again, press F10, log in and repeat this check.

A53 ☐ Check the clock.

date

You should see: today’s date and the right Dallas time, within a minute or two, marked CDT (through 10/31) or CST (from 11/01).

##### Company software source and updates

A54 ☐ Put the CHM-TOOLS stick into a USB port. Wait 5 seconds.

You should see: the stick in the node. A few lines of text may appear. Press Enter to get the prompt back.

A55 ☐ Open the stick.

sudo mount -L CHM-TOOLS /mnt

You should see: no message, just the prompt again.

A56 ☐ Copy the key for the company software source.

sudo install -m 644 /mnt/apt/chm-archive.gpg /etc/apt/keyrings/

You should see: no message, just the prompt again.

A57 ☐ Copy the address of the company software source.

sudo install -m 644 /mnt/apt/chm.sources /etc/apt/sources.list.d/

You should see: no message, just the prompt again.

A58 ☐ Read the software lists.

sudo apt update

You should see: Reading package lists... Done, then a line with the number of packages that can be upgraded. No line starts with E:.

A59 ☐ Install the updates. This takes about 4 minutes.

sudo apt full-upgrade -y

You should see: a long run of text, then the prompt. No line starts with E:.

A60 ☐ Restart the node. Leave the CHM-TOOLS stick in.

sudo reboot

You should see: \<HOST NAME\> login: again in about 40 seconds.

A61 ☐ Log in again as shnadmin with the password from **\<VAULT ENTRY\>**.

You should see: the prompt shnadmin@\<HOST NAME\>:\~\$

A62 ☐ Open the stick again. A restart always closes it.

sudo mount -L CHM-TOOLS /mnt

You should see: no message, just the prompt again.

##### Disk, certificate, support access and logs

A63 ☐ Let Ubuntu use the whole disk.

sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv

You should see: among the lines:

Logical volume ubuntu-vg/ubuntu-lv successfully resized.

A64 ☐ Check the disk size.

df -h /

You should see: a Size of about 217G. Not 98G.

A65 ☐ Copy the company certificate.

sudo install -m 644 /mnt/pki/chm-root-ca.crt /usr/local/share/ca-certificates/

You should see: no message, just the prompt again.

A66 ☐ Make Ubuntu trust it.

sudo update-ca-certificates

You should see: 1 added, 0 removed; done.

WARNING. This one command does not start with sudo. With sudo, Dallas cannot log in to the node.

A67 ☐ Copy the support key.

install -m 600 /mnt/ssh/ie_mgmt.pub \~/.ssh/authorized_keys

You should see: no message, just the prompt again.

A68 ☐ Copy the log settings.

sudo install -m 644 /mnt/rsyslog/60-chm.conf /etc/rsyslog.d/

You should see: no message, just the prompt again.

A69 ☐ Restart the log service.

sudo systemctl restart rsyslog

You should see: no message, just the prompt again.

##### Time service

A70 ☐ Install the time service.

sudo apt install -y chrony

You should see: a run of text, then the prompt. It says it removes systemd-timesyncd. That is right.

A71 ☐ Copy the list of company time servers.

sudo install -m 644 /mnt/chrony/chm.sources /etc/chrony/sources.d/

You should see: no message, just the prompt again.

A72 ☐ Switch off the public time servers.

sudo sed -i 's/^pool /#pool /' /etc/chrony/chrony.conf

You should see: no message, just the prompt again.

A73 ☐ Restart the time service.

sudo systemctl restart chrony

You should see: no message, just the prompt again.

A74 ☐ Wait 30 seconds, then check it.

chronyc sources

You should see: two lines, ntp1 and ntp2. One of them starts with ^\*. If neither does yet, wait 30 seconds and type the command again.

^\* ntp1.corp.chalkhillmater\> 2 6 17 4 +41us\[ +118us\] +/- 12ms

^+ ntp2.corp.chalkhillmater\> 2 6 17 4 -203us\[ -203us\] +/- 14ms

##### Ticket application

A75 ☐ Install the application, this version and no other.

sudo apt install -y scaleticket=4.2.1-1

You should see: a run of text, then the prompt. No line starts with E:.

A76 ☐ Lock the version.

sudo apt-mark hold scaleticket

You should see: scaleticket set on hold.

A77 ☐ Check that the application may use the COM ports.

id scaleticket

You should see: a line that ends with (dialout).

A78 ☐ Copy the settings file for your site from the stick to the node.

sudo install -m 640 -o root -g scaleticket /mnt/ticket/\<CONFIG FILE\> /etc/scaleticket/scaleticket.toml

You should see: no message, just the prompt again.

Note. This is one command, printed on two lines. There is one space in front of /etc.

WARNING. Edit the copy on the node, never the file on the stick.

A79 ☐ Open the copy in the editor.

sudo nano /etc/scaleticket/scaleticket.toml

You should see: the file, with \[site\] near the top and nano in the top line.

A80 ☐ Type over every value marked @@ with the value from the data sheet. Delete the @@ signs too. Leave the quote marks, the equals signs and everything else alone. Tick each row of the table below.

You should see: no @@ left on the screen. Scroll to the bottom with the Down arrow to be sure.

| **Done** | **Line starts with**                                       | **Type over**    | **With**                                   |
|----------|------------------------------------------------------------|------------------|--------------------------------------------|
| ☐        | code =                                                     | @@CODE@@         | **\<SITE CODE\>**                          |
| ☐        | number =                                                   | @@NUMBER@@       | **\<SITE NUMBER\>**                        |
| ☐        | name =                                                     | @@SITE_NAME@@    | **\<SITE NAME\>**                          |
| ☐        | id =                                                       | @@CODE@@         | **\<SITE CODE\>**. The -S1 behind it stays |
| ☐        | label =                                                    | @@S1_LABEL@@     | **\<S1 LABEL\>**                           |
| ☐        | direction =                                                | @@S1_DIRECTION@@ | **\<S1 DIRECTION\>**                       |
| ☐        | indicator =                                                | @@S1_MODEL@@     | **\<S1 MODEL\>**. No hyphen                |
| ☐        | capacity_lb =                                              | @@S1_CAPACITY@@  | **\<S1 CAPACITY\>**. No comma              |
| ☐        | division_lb =                                              | @@S1_DIVISION@@  | **\<S1 DIVISION\>**                        |
|          | **Second block: two-scale sites only (Bridgeport, Chico)** |                  |                                            |
| ☐        | id =                                                       | @@CODE@@         | **\<SITE CODE\>**. The -S2 behind it stays |
| ☐        | label =                                                    | @@S2_LABEL@@     | **\<S2 LABEL\>**                           |
| ☐        | direction =                                                | @@S2_DIRECTION@@ | **\<S2 DIRECTION\>**                       |
| ☐        | indicator =                                                | @@S2_MODEL@@     | **\<S2 MODEL\>**. No hyphen                |
| ☐        | capacity_lb =                                              | @@S2_CAPACITY@@  | **\<S2 CAPACITY\>**. No comma              |
| ☐        | division_lb =                                              | @@S2_DIVISION@@  | **\<S2 DIVISION\>**                        |
|          | **Last block: every site**                                 |                  |                                            |
| ☐        | host =                                                     | @@PRINTER_IP@@   | **\<PRINTER ADDRESS\>**                    |

A81 ☐ Save and get out: Ctrl and O, Enter, Ctrl and X.

You should see: “Wrote … lines” at the bottom for a moment, then the prompt.

A82 ☐ Look for values you missed.

sudo grep @@ /etc/scaleticket/scaleticket.toml

You should see: nothing, just the prompt. If a line shows, go back to step A79 and fix that line.

A83 ☐ Show the file and read every value against the data sheet.

sudo cat /etc/scaleticket/scaleticket.toml

You should see: each value exactly as on the data sheet, inside its quote marks where there were quote marks.

A84 ☐ Let the application check the file.

sudo scaleticketctl check-config

You should see: a line that starts OK: site \<SITE CODE\>, then the number of scales, printer and hub. One-scale site:

OK: site \<SITE CODE\>, 1 scale, printer, hub

##### Enroll the node and load the data

WARNING. The token works once. Look at the prompt first: it must read shnadmin@**\<HOST NAME\>**. If it does not, do not enroll. Call the IE service desk, 214-555-0140.

A85 ☐ Enroll the node. Type the token from the service desk where it says **\<TOKEN\>**.

sudo scaleticketctl enroll --site \<SITE CODE\> --token \<TOKEN\>

You should see: these lines. The name must be your host name:

Requesting certificate for \<HOST NAME\>.corp.chalkhillmaterials.com ... issued

Valid until (a date one year from now)

Hub registration: OK

A86 ☐ Write the “Valid until” date on the record.

You should see: the date written down.

WARNING. Do this here, not at site. At Chico it takes nearly an hour over the radio link.

A87 ☐ Load customers, products and open orders. This takes about 4 minutes.

sudo scaleticketctl sync --full

You should see: counts of customers, products, orders and tax tables, and at the end done in with a time.

A88 ☐ Write today’s date on the record as “Full data load”.

You should see: the date written down. The cutover must be no more than 14 days later.

A89 ☐ Start the application and make it start with the node.

sudo systemctl enable --now scaleticket

You should see: nothing, or a line that starts Created symlink.

A90 ☐ Check the application.

scaleticketctl status

You should see: these first three lines. On the bench the scale has no data and the printer is not ready. That is right for now.

scaleticket 4.2.1 site \<SITE CODE\> host \<HOST NAME\>

service running

hub connected last sync 6 s ago queue 0

##### Site address

WARNING. After these steps the node has its site address and can no longer reach anything from the bench. Do not start them until step A90 shows the hub connected.

A91 ☐ Copy the network file from the stick to the node.

sudo install -m 600 /mnt/netplan/60-shn.yaml /etc/netplan/60-shn.yaml

You should see: no message, just the prompt again.

WARNING. The spaces at the start of each line matter. Change only the two values marked @@.

A92 ☐ Open the copy in the editor.

sudo nano /etc/netplan/60-shn.yaml

You should see: the file, with network: at the top.

A93 ☐ Type **\<NODE ADDRESS\>** over @@NODE_CIDR@@, with the slash and the number behind it.

You should see: - \<NODE ADDRESS\>

A94 ☐ Type **\<GATEWAY\>** over @@GATEWAY@@.

You should see: via: \<GATEWAY\>

A95 ☐ Save and get out: Ctrl and O, Enter, Ctrl and X.

You should see: the prompt.

A96 ☐ Look for values you missed.

sudo grep @@ /etc/netplan/60-shn.yaml

You should see: nothing, just the prompt.

A97 ☐ Show the file and read both values against the data sheet.

sudo cat /etc/netplan/60-shn.yaml

You should see: **\<NODE ADDRESS\>** and **\<GATEWAY\>**, digit for digit, and 192.168.250.1/24 lower down.

A98 ☐ Stop the installer’s own network settings from coming back.

sudo install -m 644 /mnt/netplan/99-disable-network-config.cfg /etc/cloud/cloud.cfg.d/

You should see: no message, just the prompt again.

A99 ☐ Remove the installer’s network file.

sudo rm /etc/netplan/50-cloud-init.yaml

You should see: no message, just the prompt again.

A100 ☐ Switch to the site address. Leave the cable in LAN1.

sudo netplan apply

You should see: the prompt again. No line says “too open” or “Error”.

##### Firewall

A101 ☐ Block everything coming in.

sudo ufw default deny incoming

You should see: Default incoming policy changed to 'deny'

A102 ☐ Allow everything going out.

sudo ufw default allow outgoing

You should see: Default outgoing policy changed to 'allow'

A103 ☐ Allow support from Dallas.

sudo ufw allow from 10.1.20.0/24 to any port 22 proto tcp comment 'IE mgmt ssh'

You should see: Rules updated

Note. The marks around the last words are straight single quotes, the key next to Enter.

A104 ☐ Allow the laptop on LAN2.

sudo ufw allow in on enp2s0 to any port 22 proto tcp comment 'service port ssh'

You should see: Rules updated and Rules updated (v6)

A105 ☐ Allow the operator PC. This line is different at every site.

sudo ufw allow from \<SUBNET\> to any port 443 proto tcp comment 'operator UI'

You should see: Rules updated

A106 ☐ Switch the firewall on. If it asks “Proceed with operation (y\|n)?”, type y and press Enter.

sudo ufw enable

You should see: Firewall is active and enabled on system startup

##### Restart and check

A107 ☐ Close the CHM-TOOLS stick.

sudo umount /mnt

You should see: no message, just the prompt again.

A108 ☐ Pull the CHM-TOOLS stick out.

You should see: no sticks in the node.

A109 ☐ Restart the node. Leave the cable in LAN1.

sudo reboot

You should see: \<HOST NAME\> login: in about 40 seconds.

A110 ☐ Log in as shnadmin with the password from **\<VAULT ENTRY\>**.

You should see: the prompt shnadmin@\<HOST NAME\>:\~\$

A111 ☐ Check the addresses.

ip -br addr

You should see: **\<NODE ADDRESS\>** on enp1s0, and no second address starting 10.1.90. The long one starting fe80 is normal.

lo UNKNOWN 127.0.0.1/8 ::1/128

enp1s0 UP \<NODE ADDRESS\> fe80::...

enp2s0 DOWN

A112 ☐ Check the firewall.

sudo ufw status verbose

You should see: Status, Default and these four lines:

Status: active

Default: deny (incoming), allow (outgoing), disabled (routed)

22/tcp ALLOW IN 10.1.20.0/24 \# IE mgmt ssh

22/tcp on enp2s0 ALLOW IN Anywhere \# service port ssh

443/tcp ALLOW IN \<SUBNET\> \# operator UI

22/tcp (v6) on enp2s0 ALLOW IN Anywhere (v6) \# service port ssh

A113 ☐ Check that the application started by itself.

scaleticketctl status

You should see: service running. The hub is not connected from here any more. That is right.

##### Laptop on the service port

This is how you will get into the node at site. Set the laptop up now and leave it set until the site work is done.

A114 ☐ On the laptop, hold the Windows key and press R. Type this and press Enter.

ncpa.cpl

You should see: the Network Connections window.

A115 ☐ Right-click the wired Ethernet adapter and choose Properties.

You should see: a list that includes “Internet Protocol Version 4 (TCP/IPv4)”.

A116 ☐ Double-click “Internet Protocol Version 4 (TCP/IPv4)”.

You should see: the box with “Use the following IP address”.

A117 ☐ Choose “Use the following IP address”.

You should see: the address boxes open for typing.

A118 ☐ Enter the IP address **192.168.250.2**.

You should see: 192.168.250.2

A119 ☐ Enter the subnet mask **255.255.255.0**. Leave the default gateway and DNS empty.

You should see: 255.255.255.0, and nothing in the gateway box.

A120 ☐ Choose OK, then Close.

You should see: the windows close without an error.

A121 ☐ Run a patch cable from the laptop to LAN2 on the node.

You should see: laptop in LAN2, bench cable still in LAN1.

A122 ☐ On the laptop, open Command Prompt and type this. It makes the laptop forget the last node it talked to.

ssh-keygen -R 192.168.250.1

You should see: “updated”, “not found” or “No such file”. All three are fine.

A123 ☐ Connect to the node.

ssh shnadmin@192.168.250.1

You should see: Are you sure you want to continue connecting (yes/no/\[fingerprint\])?

A124 ☐ Type this.

yes

You should see: a request for the password.

A125 ☐ Type the password from **\<VAULT ENTRY\>**. Nothing shows while you type. Press Enter.

You should see: the prompt shnadmin@\<HOST NAME\>:\~\$ in the laptop window.

A126 ☐ Leave the node.

exit

You should see: the laptop’s own prompt again.

##### Find the wires, then pack

At site you cut the scale cable to length, so the far-end markings may be lost. Write down now which wire goes to which pin. Pin numbers are molded on the face of the plug.

A127 ☐ Find which wire is on each pin of the plug of **\<S1 CABLE\>**, and of **\<S2 CABLE\>** at a two-scale site, with the multimeter on ohms. Write the wire colors or marks in the cable table on the record. **RS-232 cable: pins 2, 3 and 5. RS-485 cable: pins 1, 2 and 5.**

You should see: less than 10 ohms on the right wire for each pin.

Note. In the RS-485 cable you also read about 120 ohms between pins 1 and 2. That is the resistor in the plug and it must be there.

A128 ☐ At the node’s own keyboard, shut the node down.

sudo poweroff

You should see: the screen goes blank and the node switches off.

A129 ☐ Unplug the supply, monitor, keyboard and both network cables.

You should see: nothing plugged into the node.

A130 ☐ Put a label on the front of the node with **\<HOST NAME\>** and **\<NODE ADDRESS\>**.

You should see: both lines readable from the front.

A131 ☐ Box the node with its 24 V supply, the printer, W2, W5, the scale cable or cables from **\<KIT\>**, the labels, the ferrules and the tag.

You should see: every line of the parts table in Section 3 in the box.

| **HOLD POINT A.** The node is staged. Full data load date, certificate date and wire colors are on the record.                                   |
|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

#### 6. Part B: Site work

**BACK-OUT is on page [32](#back-out).** If AT-1 to AT-8 have not all passed by 9:00 PM, you back out.

(picture: Cabling: W1 UPS to 24 V supply, W2 LAN1 to switch, W3 COM1 to indicator S1, W4 COM2 to indicator S2, W5 printer to switch, W6 LAN2 to laptop.)

Figure 2. What plugs into what at site.

##### Before you leave the shop

STOP. If the answer is not yes, do not travel. Tell Teresa Henderson.

B1 ☐ Ask Facilities whether the cabinet and UPS at **\<SITE NAME\>** are in and live.

You should see: a clear yes.

B2 ☐ The day before **\<CUTOVER DATE\>**, phone the scalehouse on **\<SCALEHOUSE PHONE\>**. Ask for an operator to stay until the tests are finished, with the operator PC logged in.

You should see: a yes, and a name for the record.

STOP. If it is more than 14 days, do not travel. Call IE on-call, 214-555-0144. The data has to be loaded again first.

B3 ☐ Check the “Full data load” date on the record against today.

You should see: 14 days or less.

B4 ☐ Open **\<VAULT ENTRY\>** on the phone or laptop you are taking, off the shop network.

You should see: the password for this node.

B5 ☐ Load the truck: the box from the bench, all the tools in Section 3, the monitor and the keyboard.


… (the rest is in the original file)
