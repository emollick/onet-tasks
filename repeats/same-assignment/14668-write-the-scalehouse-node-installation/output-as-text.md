# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IE-INS-063\_Scalehouse\_Node\_Installation\_RevA.docx

[Open the file](output/IE-INS-063_Scalehouse_Node_Installation_RevA.docx) · Word document, 394 KB

**Scalehouse node installation, wave 1 sites**

| Document no. | IE-INS-063                                                                                                                                                                                                                                             |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Revision     | A                                                                                                                                                                                                                                                      |
| Date         | 10/23/2026                                                                                                                                                                                                                                             |
| Applies to   | Corvane EB-310 node, Ubuntu Server 24.04.3 LTS, scaleticket 4.2.1-1, Epson TM-T88VI printer, Tolland HW-820 and HW-720 indicators. Wave 1 sites: Seagoville (SGV), Dallas Singleton (DSY), Bridgeport (BRG), Fort Worth (FWR), Chico (CHC), Waco (WCO) |
| Prepared by  | Infrastructure Engineering                                                                                                                                                                                                                             |
| Checked by   | Teresa Henderson, Field Services Signature / date:                                                                                                                                                                                                     |
| Approved by  | Virginia Wood, Infrastructure Engineering Signature / date:                                                                                                                                                                                            |

**Find it fast**

| **Where you are**                       | **What you need**                                                                                                                                                                                                                                                                                                              | **Section** | **Page**                                |
|-----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|-----------------------------------------|
| **It has gone wrong, or it is 9:00 PM** | **Back-out**                                                                                                                                                                                                                                                                                                                   | **8**       | [36](#back-out)                         |
| A screen does not look right            | Trouble table                                                                                                                                                                                                                                                                                                                  | 9           | [40](#if-something-does-not-look-right) |
| At the bench, Irving Blvd               | Part A                                                                                                                                                                                                                                                                                                                         | 5           | [5](#part-a-bench-work-at-irving-blvd)  |
| At the scalehouse                       | Part B                                                                                                                                                                                                                                                                                                                         | 6           | [18](#part-b-site-work)                 |
| Weight is on the node screen            | Acceptance tests                                                                                                                                                                                                                                                                                                               | 7           | [32](#acceptance-tests)                 |
| Before you leave                        | Installation record                                                                                                                                                                                                                                                                                                            | 10          | [42](#installation-record)              |
| All the time                            | Your site data sheet: SGV [44](#site-data-sheet-seagoville-sand-gravel-sgv), DSY [45](#site-data-sheet-dallas-singleton-yard-dsy), BRG [46](#site-data-sheet-bridgeport-quarry-brg), FWR [47](#site-data-sheet-fort-worth-rail-yard-fwr), CHC [48](#site-data-sheet-chico-quarry-chc), WCO [49](#site-data-sheet-waco-pit-wco) | App. A      | [43](#appendix-a.-site-data-sheets)     |

#### 1. Purpose and scope

This instruction tells you how to install one scalehouse node at each of the six wave 1 sites. The node is a small PC that reads the truck scale indicator and prints the tickets. It takes over from the WeighPoint PC. The instruction covers the bench work at 1140 Irving Blvd, the site work, the acceptance tests and the back-out to WeighPoint.

It does not cover the cabinet, UPS, conduit, 120 V circuit or switch setup (done by others before you arrive), scale calibration, removal of the WeighPoint PC, or any site outside wave 1.

It puts into steps the design in IE-DSN-118 Rev 1.2 and IE-DWG-207 Rev 2, and the indicator settings in Tolland TS-0820-04 Rev. F. You do not need those documents with you.

#### 2. Who does this and how long it takes

One Field Services technician does the bench work and takes the same node to site. You do not need to know Linux. The scale operator has to be at the scalehouse from the time the scale closes until the tests are signed. You also need a vehicle to stand on the scale. Your own truck will do.

| **Part**                              | **Where**                                            | **Allow**                                                                      |
|---------------------------------------|------------------------------------------------------|--------------------------------------------------------------------------------|
| A. Bench work                         | Irving Blvd shop, at most 14 days before the cutover | 3 hours                                                                        |
| B. Site work, before the scale closes | Scalehouse. Cabinet, network, printer, scale cable   | 1 hour 30 minutes                                                              |
| B. Site work, after the scale closes  | WeighPoint, indicator, first weight on the node      | 1 hour, or 1 hour 30 minutes with two scales. Add 1 hour at Waco for the cable |
| Acceptance tests                      | Scalehouse                                           | 1 hour 15 minutes                                                              |
| Back-out, only if needed              | Scalehouse                                           | 45 minutes                                                                     |

##### How to read the steps

- Print the whole document once for each site. Take your site data sheet out and keep it on top. It has every value that is different at your site.

- Do the steps in order. Tick each box as you finish the step. Where a step has two boxes, S1 and S2, do the whole block for scale S1 first, then again for S2. At a one-scale site, use S1 only.

- Text in a gray band is what you type. Type it exactly, then press Enter. Capitals, spaces and punctuation all count.

- If a gray line runs onto a second line on the paper, type it as one line, with one space where the paper breaks it. Press Enter only at the end.

- A name in angle brackets, such as \<HOST NAME\>, means: type the value with that name on your data sheet, without the brackets.

- "You should see" tells you what good looks like. If you see something else, do not go on. Go to Section 9.

##### Four things that look like faults and are not

- The password prompt shows nothing while you type. No dots, no stars. Type the password and press Enter.

- The first command that starts with sudo asks for a password: \[sudo\] password for shnadmin:. It is the same shnadmin password. It can ask again later.

- Many Linux commands say nothing when they work. The prompt just comes back.

- If LAN1 has no network when the node starts, it sits for about 2 minutes at "Wait for Network to be Configured". Do not pull the power. It carries on by itself.

#### 3. What you need

##### Get these beforehand

| **What**                                                            | **Who gives it**                                                                  | **When**                                         |
|---------------------------------------------------------------------|-----------------------------------------------------------------------------------|--------------------------------------------------|
| Enrollment token, \<TOKEN\>. Works once. Dead 72 hours after issue. | IE service desk, 214-555-0140. Give them the site code and the change number.     | Ask by noon the working day before the bench day |
| Access to the SHN folder in the vault                               | Field Services already has it. You make the entry yourself in step A2.            | Before the bench day                             |
| Cabinet, UPS and 120 V circuit in and live                          | Facilities. Your data sheet says if it was still to be done when this was issued. | Confirm the day before you travel                |
| Scale operator staying after closing                                | Scalehouse phone on your data sheet                                               | Confirm the day before you travel                |

##### Parts for one site (Irving Blvd cage, shelf 4)

| **Part**                                                                                                                                     | **Qty**     |
|----------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| Node, Corvane EB-310, with 24 V supply and cord (W1)                                                                                         | 1           |
| Ticket printer, Epson TM-T88VI, with power supply and a paper roll                                                                           | 1           |
| W2 patch cable, Cat6, blue, 25 ft                                                                                                            | 1           |
| W5 patch cable, Cat6, white, 25 ft                                                                                                           | 1           |
| Scale cable, W3 (scale S1) and W4 (scale S2, two-scale sites only). Type and length are on your data sheet: RS-232, 50 ft, or RS-485, 200 ft | 1 per scale |
| Cable label set, ferrules, tag "BACK-OUT - DO NOT REMOVE"                                                                                    | 1 set       |

##### Tools

[TABLE]

#### 4. Safety and stop conditions

##### Hazards

- Trucks and loaders move around the scalehouse after dark. Wear high-visibility clothing. Do not walk on or beside the scale deck until the scale is closed and the operator says the last truck is off.

- Do the site briefing or check-in on your data sheet before you go past the gate or near the scale. At Fort Worth a rail crew works next to the scale.

- The UPS and the outlet in the cabinet are 120 V. You only plug in a cord. Do not open the UPS, the outlet or the 24 V supply.

- Switch the indicator off at its power switch before you put in or take out a wire.

- Keep W3 and W4 away from the 120 V cord. If they have to cross, cross at right angles.

##### Stop conditions

STOP. The calibration plate is the small plate on the left side of the indicator, held by a lead-and-wire seal. Do not remove it and do not break the seal. A scale with a broken seal cannot be used for trade.

| **Stop if**                                                                      | **Do this**                                   | **Call**                        |
|----------------------------------------------------------------------------------|-----------------------------------------------|---------------------------------|
| A calibration seal is broken, or you break one                                   | Stop. Keep the scale out of use               | Scale Operations, 214-555-0150  |
| The cabinet, UPS or outlet is not there or not live                              | Do not start. Leave WeighPoint running        | IE on-call, 214-555-0144        |
| The data load date on the node label is more than 14 days ago                    | Do not start. Leave WeighPoint running        | IE on-call, 214-555-0144        |
| The hub is not connected or the printer is not ready when the scale closes       | Do not touch WeighPoint or the indicator      | IE on-call, 214-555-0144        |
| WeighPoint shows open tickets                                                    | Wait until they are all weighed out           | Nobody. Wait                    |
| You have worked on one fault for 15 minutes with Section 9 and it is still there | Stop trying things                            | IE on-call, 214-555-0144        |
| **It is 9:00 PM and AT-1 to AT-8 have not all passed**                           | **Back out, Section 8, page** [36](#back-out) | Tell IE on-call, 214-555-0144   |
| A live ticket has been issued on the node                                        | Do not back out on your own                   | IE on-call, 214-555-0144, first |

At the bench, call the IE service desk, 214-555-0140.

#### 5. Part A: Bench work at Irving Blvd

(picture: Front of the node: jacks LAN1, LAN2, COM1, COM2 from left to right. W2 from LAN1 to the site switch, W6 from LAN2 to the laptop, W3 from COM1 to the indicator of scale S1, W4 from COM2 to the indicator of scale S2, W5 from the printer to the switch.)

**Figure 1. Node jacks and cables (from IE-DWG-207 Rev 2)**

##### Get ready

STOP. Do not start before the date \<BENCH NOT BEFORE\> on the data sheet. The node has to be cut over within 14 days of the data load you do here.

A1 ☐ Compare today's date with \<BENCH NOT BEFORE\>.

You should see: today is that date or later, and before the cutover date.

A2 ☐ In the vault, make an entry named SHN/\<HOST NAME\> with user name shnadmin and a new password. Use only letters, digits and hyphens. Do not write the password on paper or on the node.

You should see: the saved entry in the SHN folder.

A3 ☐ Check that you have the token from the IE service desk and that it is less than 72 hours old.

You should see: the token and the time it was issued.

A4 ☐ Take the node with serial number \<NODE SN\> from the cage, shelf 4.

You should see: the same number on the node and the data sheet.

A5 ☐ Take the printer with serial number \<PRINTER SN\> from shelf 4. The site network knows this printer and no other.

You should see: the same number on the printer and the data sheet.

A6 ☐ Clip the node on the bench rail.

A7 ☐ Plug the HDMI monitor into the node.

A8 ☐ Plug the USB keyboard into the node.

A9 ☐ Plug a patch cable from node jack **LAN1**, first on the left, to bench drop **B-07**.

A10 ☐ Plug the stick UBUNTU-SHN into the node.

A11 ☐ Plug the 24 V supply into the node and then into the bench outlet.

You should see: the node has power. If it starts by itself, that is fine.

##### Setup screen

WARNING. These units ship with the wrong date and the wrong serial port type. If you skip this block, the software will not install and no weight will come through at site.

A12 ☐ Press the power button on the top face. If the node is already running, hold the button until it goes off and press it again.

You should see: the monitor come on.

A13 ☐ Straight away, tap **DEL** again and again until the setup screen opens.

You should see: the setup screen, with Main, Advanced and Power on the menu.

The clock is set in UTC, not Dallas time. Work out UTC from the clock on the wall:

| **Bench day**               | **Add to Dallas time** | **Example**                       |
|-----------------------------|------------------------|-----------------------------------|
| Through Saturday 10/31/2026 | 5 hours                | 2:30 PM in Dallas is 19:30:00 UTC |
| From Sunday 11/01/2026      | 6 hours                | 2:30 PM in Dallas is 20:30:00 UTC |

A14 ☐ Go to **Main**, then **System Date**, and set today's date. If the UTC time has gone past midnight, set tomorrow's date.

You should see: the right month, day and year. Check the year.

A15 ☐ Go to **System Time** and set the UTC time, 24-hour clock.

You should see: UTC, 5 or 6 hours ahead of the wall clock.

A16 ☐ Go to **Advanced**, then **Serial Port 1 Mode**, and set it to \<SERIAL PORT 1 MODE\>.

You should see: Serial Port 1 Mode: \<SERIAL PORT 1 MODE\>.

A17 ☐ Go to **Serial Port 2 Mode** and set it to \<SERIAL PORT 2 MODE\>.

You should see: Serial Port 2 Mode: \<SERIAL PORT 2 MODE\>.

A18 ☐ Go to **Power**, then **Restore on AC Power Loss**, and set it to **Power On**.

You should see: Restore on AC Power Loss: Power On.

A19 ☐ Press **F10** to save and leave. If it asks, answer yes.

You should see: the node restart.

##### Install Ubuntu

In the installer use the arrow keys or Tab to move, the space bar to tick a box, and Enter to choose. Go on from each screen with Done.

A20 ☐ While it restarts, tap **F11** again and again until the boot menu opens.

You should see: a list of things to start from.

A21 ☐ Choose the entry for the USB stick that starts with **UEFI:** and press Enter.

You should see: the Ubuntu installer start. If a short menu comes first, press Enter on the top line.

A22 ☐ Language: choose **English**.

You should see: an offer to update the installer, or the keyboard screen.

A23 ☐ Choose **Continue without updating**.

You should see: the keyboard screen.

A24 ☐ Keyboard: leave it at **English (US)**. Choose Done.

You should see: the type of installation screen.

A25 ☐ Type of installation: choose **Ubuntu Server**. Not the minimized one. Leave third-party drivers unticked.

You should see: the network screen.

A26 ☐ Network: change nothing.

You should see: enp1s0 with an address starting 10.1.90. and enp2s0 not connected.

A27 ☐ Choose Done.

You should see: the proxy screen.

A28 ☐ Proxy: leave it blank. Choose Done.

You should see: the mirror screen.

A29 ☐ Mirror: delete the address in the box and type this one.

http://mirror.corp.chalkhillmaterials.com/ubuntu

You should see: a message that the mirror location passed its tests. Then choose Done.

A30 ☐ Storage: tick **Use an entire disk** and **Set up this disk as an LVM group**. Leave LUKS encryption unticked.

You should see: disk /dev/sda, 223.570G.

A31 ☐ Choose Done.

You should see: a summary of the disk layout.

A32 ☐ Choose Done again.

You should see: a warning that the disk will be erased. The disk is new and empty.

A33 ☐ Choose **Continue**.

You should see: the profile screen.

A34 ☐ Your name: type this.

SHN Admin

You should see: SHN Admin in the first box.

WARNING. The next box is the name that goes into the node's security certificate. Type it exactly as on the data sheet, all lower case. With the wrong name here the node cannot be enrolled.

A35 ☐ Your server's name: type this.

\<HOST NAME\>

You should see: the host name, letter for letter as on the data sheet.

A36 ☐ Pick a username: type this.

shnadmin

You should see: shnadmin in the box.

A37 ☐ Type the password from your vault entry in both password boxes.

You should see: no message about the passwords not matching.

A38 ☐ Choose Done.

You should see: the Ubuntu Pro screen.

A39 ☐ Ubuntu Pro: choose **Skip for now**, then Continue.

You should see: the SSH screen.

A40 ☐ SSH: tick **Install OpenSSH server**. Do not import a key. Choose Done.

You should see: an X in the box before you choose Done, then a list of snaps.

A41 ☐ Snaps: tick nothing. Choose Done.

You should see: the installation run. It takes about 11 minutes.

A42 ☐ When the button changes to **Reboot Now**, choose it.

You should see: a message to remove the installation medium and press Enter.

A43 ☐ Pull the UBUNTU-SHN stick out.

A44 ☐ Press **Enter**.

You should see: the node restart and, in about 40 seconds, \<HOST NAME\> login:. If other lines have run over it, press Enter once.

##### First login

STOP. Look at the name in front of "login:". If it is not exactly \<HOST NAME\>, do not go on. Put the UBUNTU-SHN stick back in, press Ctrl+Alt+Delete, and do the installation again from step A20.

A45 ☐ At \<HOST NAME\> login: type this and press Enter.

shnadmin

You should see: Password:

A46 ☐ Type the password from the vault and press Enter. Nothing shows while you type.

You should see: shnadmin@\<HOST NAME\>:\~\$

A47 ☐ Check that you have the right unit and the right jack.

ip -br link

You should see: enp1s0 UP, with the \<LAN1 MAC\> on the data sheet. enp1s0 is jack LAN1. enp2s0 is jack LAN2.

> lo UNKNOWN 00:00:00:00:00:00 \<LOOPBACK,UP,LOWER_UP\>
>
> enp1s0 UP \<LAN1 MAC\> \<BROADCAST,...\>
>
> enp2s0 DOWN (the next address up) \<BROADCAST,...\>

A48 ☐ Check the clock.

date

You should see: today's date, the right year and the right UTC time, within a minute or so.

##### Company files and updates

A49 ☐ Plug the stick CHM-TOOLS into the node.

A50 ☐ Connect the tools stick to the node's file system.

sudo mount -L CHM-TOOLS /mnt

You should see: \[sudo\] password for shnadmin: Type the password and press Enter. Then no message, and the prompt comes back.

A51 ☐ Check that the stick can be read.

ls /mnt

You should see: these names, among others: apt chrony netplan pki rsyslog ssh ticket

A52 ☐ Copy the key for the company software store.

sudo install -m 644 /mnt/apt/chm-archive.gpg /etc/apt/keyrings/

You should see: no message. The prompt comes back.

A53 ☐ Copy the address of the company software store.

sudo install -m 644 /mnt/apt/chm.sources /etc/apt/sources.list.d/

You should see: no message. The prompt comes back.

A54 ☐ Read the list of software.

sudo apt update

You should see: lines with mirror.corp.chalkhillmaterials.com, some ending in /ubuntu and some in /chm, then "Reading package lists... Done" and no line starting with E:.

A55 ☐ Install the updates. About 4 minutes.

sudo apt full-upgrade -y

You should see: many lines go by, then the prompt, and no line starting with E:.

A56 ☐ Restart the node.

sudo reboot

You should see: \<HOST NAME\> login: in about 40 seconds.

A57 ☐ At \<HOST NAME\> login: type this and press Enter.

shnadmin

You should see: Password:

A58 ☐ Type the password from the vault and press Enter. Nothing shows while you type.

You should see: shnadmin@\<HOST NAME\>:\~\$

A59 ☐ Connect the tools stick to the node's file system. This has to be done again after every restart.

sudo mount -L CHM-TOOLS /mnt

You should see: \[sudo\] password for shnadmin: Type the password and press Enter. Then no message, and the prompt comes back.

A60 ☐ Check that the stick can be read.

ls /mnt

You should see: these names, among others: apt chrony netplan pki rsyslog ssh ticket

##### Time

A61 ☐ Set the time zone.

sudo timedatectl set-timezone America/Chicago

You should see: no message. The prompt comes back.

A62 ☐ Install the time service.

sudo apt install -y chrony

You should see: chrony being set up, and no line starting with E:. It removes systemd-timesyncd. That is expected.

A63 ☐ Copy the company time servers.

sudo install -m 644 /mnt/chrony/chm.sources /etc/chrony/sources.d/

You should see: no message. The prompt comes back.

A64 ☐ Turn off the public time servers. There is one space after each word pool.

sudo sed -i 's/^pool /#pool /' /etc/chrony/chrony.conf

You should see: no message. The prompt comes back.

A65 ☐ Restart the time service.

sudo systemctl restart chrony

You should see: no message. The prompt comes back.

A66 ☐ Wait 30 seconds, then check it.

chronyc sources

You should see: two servers only, ntp1 and ntp2, one of them with ^\* in front. If there is no ^\* yet, wait 30 seconds and type it again.

> MS Name/IP address Stratum Poll Reach LastRx Last sample
>
> ==================================================================
>
> ^\* ntp1.corp.chalkhillmater\> 2 6 17 4 +41us ...
>
> ^+ ntp2.corp.chalkhillmater\> 2 6 17 4 -203us ...

A67 ☐ Check the clock again.

date

You should see: Dallas time, with CDT (through 10/31) or CST (from 11/01).

##### Disk, certificate, remote access, logs

A68 ☐ Give the system the whole disk.

sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv

You should see: "Logical volume ubuntu-vg/ubuntu-lv successfully resized."

A69 ☐ Check the size.

df -h /

You should see: about 217G under Size. Not 98G.

A70 ☐ Copy the company root certificate.

sudo install -m 644 /mnt/pki/chm-root-ca.crt /usr/local/share/ca-certificates/

You should see: no message. The prompt comes back.

A71 ☐ Load it.

sudo update-ca-certificates

You should see: "1 added, 0 removed; done."

WARNING. The next command does not start with sudo. With sudo it puts the key in the wrong place and Dallas cannot get in.

A72 ☐ Copy the key that lets Infrastructure Engineering log in.

install -m 600 /mnt/ssh/ie_mgmt.pub \~/.ssh/authorized_keys

You should see: no message. The prompt comes back.

A73 ☐ Copy the log settings.

sudo install -m 644 /mnt/rsyslog/60-chm.conf /etc/rsyslog.d/

You should see: no message. The prompt comes back.

A74 ☐ Restart the log service.

sudo systemctl restart rsyslog

You should see: no message. The prompt comes back.

##### Ticket software

A75 ☐ Install the ticket software, this version only.

sudo apt install -y scaleticket=4.2.1-1

You should see: scaleticket 4.2.1-1 being set up, and no line starting with E:.

A76 ☐ Lock it at that version.

sudo apt-mark hold scaleticket

You should see: "scaleticket set on hold."

A77 ☐ Check that the software is allowed to use the serial ports.

id scaleticket

You should see: one line with (dialout) near the end. The numbers do not matter.

A78 ☐ Copy the settings file from the stick. \<TOML FILE\> is on the data sheet. It is different for one scale and two scales.

sudo install -m 640 -o root -g scaleticket /mnt/ticket/\<TOML FILE\> /etc/scaleticket/scaleticket.toml

You should see: no message. The prompt comes back.

A79 ☐ Open the copy in the editor (nano).

sudo nano /etc/scaleticket/scaleticket.toml

You should see: the file, with the file name on the top line. The mouse does nothing in here. Use the arrow keys.

A80 ☐ At each marker that starts and ends with @@, delete the marker with the Delete or Backspace key and type the value from table 3 of the data sheet. Delete the @@ at both ends. Leave quote marks, spaces and everything else alone.

You should see: every changed line reads the same as the finished line in table 3 of the data sheet, and no @@ is left.

A81 ☐ Press **Ctrl+O** to save.

You should see: "File Name to Write:" and the file name at the bottom.

A82 ☐ Press **Enter**.

You should see: "Wrote" and a number of lines.

A83 ☐ Press **Ctrl+X** to leave the editor.

You should see: the prompt.

A84 ☐ Look for markers you missed.

sudo grep @@ /etc/scaleticket/scaleticket.toml

You should see: nothing, and the prompt comes back. If a line prints, that marker is still in the file. Open the file again and fix it.

A85 ☐ Show the file and compare it, line by line, with table 3 of the data sheet.

sudo cat /etc/scaleticket/scaleticket.toml

You should see: the same values, quote marks included. Lines that are not on the data sheet stay as they came.

A86 ☐ Have the software check the file.

sudo scaleticketctl check-config

You should see: a line that starts OK: site \<CODE\> and gives the number of scales, then printer and hub. Example for a one-scale site: OK: site SGV, 1 scale, printer, hub

##### Enroll with the hub

STOP. The token works once, and the certificate takes the node's name as it is now. Check the name first. If it is wrong, do not enroll. Call the IE service desk, 214-555-0140.

A87 ☐ Check the name.

hostname

You should see: \<HOST NAME\>, letter for letter.

A88 ☐ Enroll the node. Type your token in place of \<TOKEN\>.

sudo scaleticketctl enroll --site \<CODE\> --token \<TOKEN\>

You should see:

> Requesting certificate for \<FULL NAME\> ... issued
>
> Valid until (a date one year from today)
>
> Hub registration: OK

A89 ☐ Write the "Valid until" date in the installation record, Section 10.

##### First data load

WARNING. Do this here, on the bench network. Over a site link it can take most of an hour.

A90 ☐ Load customers, products and orders. About 4 minutes.

sudo scaleticketctl sync --full

You should see: counts of customers, products, orders and tax tables, then "done in" and the time it took.

A91 ☐ Write today's date in the installation record as the data load date.

A92 ☐ Start the software and make it start by itself every time.

sudo systemctl enable --now scaleticket

You should see: a line starting "Created symlink", or no message. The prompt comes back.

A93 ☐ Check the status.

scaleticketctl status

You should see these lines. The times differ. The scale and printer are not connected yet, so ignore those lines.

> scaleticket 4.2.1 site \<CODE\> host \<HOST NAME\>
>
> service running
>
> hub connected last sync 6 s ago queue 0
>
> cert valid until (the date you wrote down)

##### Site address

STOP. After this block the node has its site address and the bench network no longer works for it. Do not start until step A93 shows the hub connected. Leave the LAN1 cable in drop B-07.

A94 ☐ Copy the network file from the stick.

sudo install -m 600 /mnt/netplan/60-shn.yaml /etc/netplan/60-shn.yaml

You should see: no message. The prompt comes back.

A95 ☐ Open the copy in the editor (nano).

sudo nano /etc/netplan/60-shn.yaml

You should see: the file, with the file name on the top line. The mouse does nothing in here. Use the arrow keys.

A96 ☐ At each marker that starts and ends with @@, delete the marker with the Delete or Backspace key and type the value from table 4 of the data sheet. Delete the @@ at both ends. Leave quote marks, spaces and everything else alone.

You should see: every changed line reads the same as the finished line in table 4 of the data sheet, and no @@ is left.

A97 ☐ Press **Ctrl+O** to save.

You should see: "File Name to Write:" and the file name at the bottom.

A98 ☐ Press **Enter**.

You should see: "Wrote" and a number of lines.

A99 ☐ Press **Ctrl+X** to leave the editor.

You should see: the prompt.

A100 ☐ Look for markers you missed.

sudo grep @@ /etc/netplan/60-shn.yaml

You should see: nothing, and the prompt comes back. If a line prints, that marker is still in the file. Open the file again and fix it.

A101 ☐ Show the file and compare it, line by line, with table 4 of the data sheet.

sudo cat /etc/netplan/60-shn.yaml

You should see: the same values, quote marks included. \<NODE CIDR\> includes the slash and the number after it.

A102 ☐ Stop the installer's own network file from coming back.

sudo install -m 644 /mnt/netplan/99-disable-network-config.cfg /etc/cloud/cloud.cfg.d/

You should see: no message. The prompt comes back.

A103 ☐ Delete the installer's network file.

sudo rm /etc/netplan/50-cloud-init.yaml

You should see: no message. The prompt comes back.

A104 ☐ Check that one network file is left.

ls /etc/netplan

You should see: 60-shn.yaml and nothing else.

A105 ☐ Apply it.

sudo netplan apply

You should see: the prompt come back, with no line that says error or "too open".

##### Firewall

A106 ☐ Block everything coming in.

sudo ufw default deny incoming

You should see: "Default incoming policy changed to 'deny'".

A107 ☐ Allow everything going out.

sudo ufw default allow outgoing

You should see: "Default outgoing policy changed to 'allow'".

A108 ☐ Allow remote support from Dallas.

sudo ufw allow from 10.1.20.0/24 to any port 22 proto tcp comment 'IE mgmt ssh'

You should see: "Rules updated".

A109 ☐ Allow the laptop on LAN2.

sudo ufw allow in on enp2s0 to any port 22 proto tcp comment 'service port ssh'

You should see: "Rules updated", twice. The second line ends (v6).

A110 ☐ Allow the operator PC to open the ticket screen. \<SUBNET\> is on the data sheet.

sudo ufw allow from \<SUBNET\> to any port 443 proto tcp comment 'operator UI'

You should see: "Rules updated".

A111 ☐ Turn the firewall on.

sudo ufw enable

You should see: a question that says it may disrupt existing ssh connections.

A112 ☐ Type this and press Enter.

y

You should see: "Firewall is active and enabled on system startup".

##### Restart and check through the laptop

A113 ☐ Restart the node. Leave the LAN1 cable in.

sudo reboot

You should see: \<HOST NAME\> login: on the monitor in about 40 seconds. Do the rest from the laptop.

WARNING. Use the jack marked LAN2 for the laptop. LAN1 and LAN2 look the same. LAN1 is the site network and the laptop will not get in through it.

A114 ☐ Plug one end of a patch cable (W6) into the laptop's Ethernet jack.

A115 ☐ Plug the other end into node jack **LAN2**, the second jack from the left (Figure 1).

You should see: a link light at the jack.

A116 ☐ On the laptop, press the **Windows** key and **R** together, type this, and press Enter.

ncpa.cpl

You should see: the Network Connections window.

A117 ☐ Right-click **Ethernet** (not Wi-Fi) and click **Properties**.

You should see: a list of items with tick boxes.

A118 ☐ Click **Internet Protocol Version 4 (TCP/IPv4)** once, then click **Properties**.

You should see: a window with two choices for the IP address.

A119 ☐ Click **Use the following IP address**.

You should see: the address boxes open for typing.

A120 ☐ In **IP address**, type:

192.168.250.2

You should see: 192.168.250.2 in the box.

A121 ☐ In **Subnet mask**, type:

255.255.255.0

You should see: 255.255.255.0 in the box. Leave Default gateway and both DNS boxes empty.

A122 ☐ Click **OK**, then **Close**.

You should see: both windows close.

A123 ☐ Press the **Windows** key and **R** together, type this, and press Enter.

cmd

You should see: the Command Prompt, a black window.

A124 ☐ Clear the laptop's memory of the last node it was plugged into. Every node uses the same service address, and without this the laptop can refuse to connect.

ssh-keygen -R 192.168.250.1

You should see: a line ending "updated", or a line saying the host or the known_hosts file was not found. Either is good.

A125 ☐ Connect to the node.

ssh shnadmin@192.168.250.1

You should see: "Are you sure you want to continue connecting (yes/no/\[fingerprint\])?"

A126 ☐ Type this and press Enter.

yes

You should see: shnadmin@192.168.250.1's password:

A127 ☐ Type the password from vault entry SHN/\<HOST NAME\> and press Enter. Nothing shows while you type.

You should see: shnadmin@\<HOST NAME\>:\~\$

A128 ☐ Check the addresses.

ip -br addr

You should see: \<NODE CIDR\> on enp1s0, and no second address there that starts with 10.1.90.

> lo UNKNOWN 127.0.0.1/8 ::1/128
>
> enp1s0 UP \<NODE CIDR\> fe80::...
>
> enp2s0 UP 192.168.250.1/24 fe80::...

A129 ☐ Check the firewall.

sudo ufw status verbose

It asks for the password first. Then you should see these lines, among others. There are four ALLOW IN lines.

> Status: active
>
> Default: deny (incoming), allow (outgoing), disabled (routed)
>
> 22/tcp ALLOW IN 10.1.20.0/24 \# IE mgmt ssh
>
> 22/tcp on enp2s0 ALLOW IN Anywhere \# service port ssh
>
> 443/tcp ALLOW IN \<SUBNET\> \# operator UI
>
> 22/tcp (v6) on enp2s0 ALLOW IN Anywhere (v6) \# service port ssh

A130 ☐ Check the software.

scaleticketctl status

You should see: scaleticket 4.2.1, site \<CODE\>, host \<HOST NAME\>, and service running. The hub, scale and printer lines are not good on the bench now. That is normal.

##### Pack

A131 ☐ Switch the node off.

sudo poweroff

You should see: the connection close. Wait until the node's light is off.

A132 ☐ Unplug the 24 V supply, the monitor, the keyboard, both patch cables and the CHM-TOOLS stick.

A133 ☐ Put a label on the front of the node with \<HOST NAME\>, \<NODE CIDR\> and "Data loaded" with today's date.

You should see: all three lines, easy to read.

A134 ☐ Box the node with its 24 V supply, the printer and its supply, W2, W5, the scale cable or cables on the data sheet, the label set, ferrules and the BACK-OUT tag.

You should see: every part in the Section 3 parts table in the box.

A135 ☐ Put the HDMI monitor and USB keyboard with the box.

##### Hold point A

Every box in Part A is ticked and the node is labeled. The node may go to site.

| **Name** | **Date** | **Time** |
|----------|----------|----------|
|          |          |          |

#### 6. Part B: Site work

##### Before the scale closes

WARNING. The site is still weighing trucks on WeighPoint. Do not touch the WeighPoint PC, its cables or the indicators until step B34.

STOP. If "Data loaded" on the node label is more than 14 days ago, do not install the node. Call IE on-call, 214-555-0144.

B1 ☐ Read the "Data loaded" date on the node label.

You should see: a date 14 days ago or less.

B2 ☐ Sign in and do the briefing or check-in on the Access line of the data sheet.

B3 ☐ Tell the scale operator what will happen tonight. Agree that the operator stays until the tests are signed.

STOP. If the cabinet, the UPS or the outlet is missing or dead, do not start. Call IE on-call, 214-555-0144.

B4 ☐ Open the cabinet and look at the UPS.

You should see: the UPS on, running from the outlet, with no alarm.

B5 ☐ Clip the node on the rail in the cabinet. Jacks facing you, as in Figure 1 on page [5](#part-a-bench-work-at-irving-blvd).

B6 ☐ Put a cable label on both ends of W2, W3 and W5, and of W4 at a two-scale site.

You should see: the same cable ID on both ends of each cable.

B7 ☐ Plug **W2** (blue) into node jack **LAN1**, the first jack on the left.

You should see: the jack marked LAN1, not LAN2.

B8 ☐ Plug the other end of W2 into switch \<SWITCH\>, port \<NODE PORT\>.

You should see: the port number on the switch match the data sheet.

B9 ☐ Set the printer on the counter with its power supply and a paper roll.

B10 ☐ Plug **W5** (white) into the LAN jack on the printer.

B11 ☐ Plug the other end of W5 into switch \<SWITCH\>, port \<PRINTER PORT\>.

You should see: the port number on the switch match the data sheet.

B12 ☐ Switch the printer on.


… (the rest is in the original file)
