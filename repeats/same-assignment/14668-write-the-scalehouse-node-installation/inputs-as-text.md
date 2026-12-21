# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IE-DSN-118\_Scalehouse\_Node\_Design\_Spec\_r1.2.docx

[Open the file](inputs/IE-DSN-118_Scalehouse_Node_Design_Spec_r1.2.docx) · Word document, 42 KB

**Scalehouse Node (SHN)  
Design Specification**

| Document | IE-DSN-118, Rev 1.2                                                                                                     |
|----------|-------------------------------------------------------------------------------------------------------------------------|
| Author   | Ryan Alexander, Systems Architecture                                                                                    |
| Approved | Virginia Wood, Infrastructure Engineering, 10/02/2026                                                                   |
| Related  | IE-DWG-207 cabinet and cabling; IE-TMP-03 installation instruction template; TS-0820-04 (Tolland) serial communications |

#### 1. Purpose

This document fixes the design of the scalehouse ticketing node that replaces the WeighPoint PCs at company truck scales. It is the reference for staging, installation and support. It does not give step-by-step instructions.

#### 2. Scope

One node per scalehouse, serving one or two truck scales. Wave 1 covers the six sites marked 1 in the site register. The operator PC, the site switch, the cabinet, the UPS and the 120 V circuit are existing or are provided by others.

#### 3. How it works

The scale indicator sends its displayed weight to the node over a serial line ten times a second. The scale operator works in a browser on the operator PC, which opens the ticket screen served by the node. The node prints the ticket on the counter printer, stores it locally and sends it to TicketHub in Dallas. If the WAN is down the site keeps weighing and printing, and the stored tickets go up when the link returns. The node never changes the weight: the indicator is the legal-for-trade display, and the node records what it shows.

#### 4. Equipment supplied per site

| **Item**                                                            | **Qty**                                 | **Remarks**                                                                           |
|---------------------------------------------------------------------|-----------------------------------------|---------------------------------------------------------------------------------------|
| Corvane EB-310 fanless PC with 24 V supply                          | 1                                       | 2 LAN, 2 COM (DB9 male), 8 GB, 240 GB SSD, DIN-rail clip                              |
| Epson TM-T88VI receipt printer, Ethernet, with power supply         | 1                                       | Customer and driver copies, 2 per ticket                                              |
| W2 patch cable, Cat6, blue, 25 ft                                   | 1                                       | Node LAN1 to switch                                                                   |
| W5 patch cable, Cat6, white, 25 ft                                  | 1                                       | Printer to switch                                                                     |
| RS-232 cable, shielded, 50 ft, DB9 female to ferrules               | 1 per scale with a run of 50 ft or less | Cut to length at the indicator end                                                    |
| RS-485 cable, shielded twisted pair, 200 ft, DB9 female to ferrules | 1 per scale with a run over 50 ft       | 120 ohm resistor already fitted in the plug shell. Cut to length at the indicator end |
| Cable label set, ferrules, tag "BACK-OUT - DO NOT REMOVE"           | 1                                       | Tag goes on the WeighPoint PC                                                         |

#### 5. Names and addresses

##### 5.1 Names

Host name: shn-\<site code\>-01, lower case. Full name: the host name followed by .corp.chalkhillmaterials.com. The host name is written into the certificate issued at enrollment, so it has to be right before the node is enrolled. Scale IDs are \<SITE CODE\>-S1 and \<SITE CODE\>-S2.

##### 5.2 Addresses

Each scalehouse has its own subnet, listed in the site register with its VLAN and gateway. Within that subnet the host part is fixed:

| **Device**                | **Host part**                  | **How it is set**                                              |
|---------------------------|--------------------------------|----------------------------------------------------------------|
| Node, LAN1                | .10                            | Static, on the node, with the prefix length of the site subnet |
| Ticket printer            | .20                            | DHCP reservation, entered by Network                           |
| Node, LAN2 (service port) | 192.168.250.1/24 at every site | Static. Not routed. Laptop uses 192.168.250.2/24, no gateway   |

DNS servers are 10.1.10.11 and 10.1.10.12 at every site. Search domain is corp.chalkhillmaterials.com.

#### 6. Scale interface

- Line settings at both ends, every scale: 9600 baud, 8 data bits, no parity, 1 stop bit, continuous output (STREAM), end of line CR LF.

- Cable run of 50 ft or less: RS-232, on HW-820 Port 1 or the HW-720 serial port.

- Cable run over 50 ft: RS-485, on HW-820 Port 2 with the port type set to RS485. Terminate at both ends: the resistor in the node plug, and jumper J4 in the indicator.

- COM1 is scale S1 (/dev/ttyS0). COM2 is scale S2 (/dev/ttyS1). Each COM port is set to RS-232 or RS-485 separately in the node setup screen. The application settings are the same for both.

- Set an unused COM port to RS-232 and leave it empty.

- Where the new cable goes to Port 2, leave Port 1, its settings and its old cable as they are. Only the plug at the WeighPoint PC is pulled.

- Use the user menu only. Nobody from this company opens the calibration plate or breaks the seal. If a seal is found broken, stop, keep the scale out of use and call Scale Operations, 214-555-0150.

#### 7. Node baseline

| **Item**           | **Setting**                                                                                                                                                             |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Setup screen (DEL) | Clock on UTC. Serial Port 1 and 2 Mode per section 6. Restore on AC Power Loss: Power On                                                                                |
| Operating system   | Ubuntu Server 24.04.3 LTS, standard install, whole disk with LVM, root volume extended to the full disk, OpenSSH server on                                              |
| Local account      | shnadmin. One password per node, kept in the vault as SHN/\<host name\>. The bench tech creates the entry before the install. Field Services has the SHN folder         |
| Time               | chrony against ntp1 and ntp2 (corp domain), time zone America/Chicago                                                                                                   |
| Application        | scaleticket 4.2.1-1 from the company repository, held at that version                                                                                                   |
| Enrollment         | One token per node from the IE service desk, 214-555-0140, single use, valid 72 hours. Give the desk the site code and the change number by noon the working day before |
| Logs               | Forwarded to loghost (corp domain)                                                                                                                                      |
| Firewall           | Deny incoming except the three rules in section 8                                                                                                                       |

#### 8. Network flows

| **From**                     | **To**               | **Port**   | **Use**                                      |
|------------------------------|----------------------|------------|----------------------------------------------|
| Node                         | tickethub 10.1.30.25 | TCP 8443   | Tickets, price and customer data, enrollment |
| Node                         | DNS 10.1.10.11, .12  | UDP/TCP 53 | Names                                        |
| Node                         | ntp1, ntp2           | UDP 123    | Time                                         |
| Node                         | loghost              | TCP 514    | Logs                                         |
| Node                         | mirror               | TCP 80     | Packages                                     |
| Node                         | Ticket printer       | TCP 9100   | Printing                                     |
| 10.1.20.0/24 (IE management) | Node                 | TCP 22     | Support. Allowed on the node                 |
| Service laptop on LAN2       | Node                 | TCP 22     | Field work. Allowed on the node              |
| Scalehouse subnet            | Node                 | TCP 443    | Ticket screen. Allowed on the node           |

The bench VLAN at Irving Blvd reaches the mirror, NTP, DNS, the hub and loghost. It does not route the site subnets, so a node holding its site address cannot reach anything from the bench.

#### 9. Ticket numbers

Tickets are numbered \<site number\>-\<six digits\>, one series per site whatever the number of scales. At cutover the node starts at the next whole thousand above the last WeighPoint ticket. Example: last WeighPoint ticket 418236, first node ticket 12-419000. If the last number is itself a whole thousand, go to the next one.

#### 10. Staging and cutover rules

- Nodes are staged on the bench at Irving Blvd and arrive at site needing only cables, the indicator settings and the starting ticket number.

- The first full data load is done on the bench. The hub keeps 14 days of changes, so stage a node no more than 14 days before its cutover. After that a full load is needed again.

- Cut over only when the scale is closed and WeighPoint shows no open tickets. Both scales of a two-scale site go in the same visit.

- Read and write down the Port 1 settings of every indicator before changing anything.

- The WeighPoint PC stays powered, in place and tagged for 14 days after cutover.

- If AT-1 to AT-8 have not all passed by 9:00 PM on the cutover day, back out. The site must open with one working system.

- After the first live ticket has been issued on the node, do not back out without the IE on-call engineer, 214-555-0144.

#### 11. Acceptance tests

Use customer 999999 (TEST - DO NOT BILL) for every test ticket and void them all on the ticket screen when finished.

| **Test**           | **What is done**                                                                          | **Pass**                                                                                         |
|--------------------|-------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| AT-1 Weight        | Each scale: empty platform, then a vehicle standing still on it                           | Ticket screen and indicator show the same weight both times, to the pound                        |
| AT-2 Print         | Issue a test ticket on each scale                                                         | Two copies print, readable, correct scale ID and weight, number in the new series                |
| AT-3 Ticket screen | Open https://\<full name\> on the operator PC                                             | Opens with no certificate warning                                                                |
| AT-4 Hub           | Issue a test ticket and run scaleticketctl status                                         | Hub connected and queue 0 within 60 seconds                                                      |
| AT-5 WAN loss      | sudo scaleticketctl offline on, issue a test ticket, then sudo scaleticketctl offline off | Ticket prints while offline and queue shows 1. Queue back to 0 within 60 seconds of going online |
| AT-6 Power loss    | UPS off at its own button, wait 10 seconds, UPS on                                        | Node starts by itself and status is normal within 4 minutes                                      |
| AT-7 Time          | chronyc tracking                                                                          | "Leap status : Normal" and "System time" within 1 second of NTP time                             |
| AT-8 Remote access | Phone IE on-call, 214-555-0144                                                            | Engineer logs in from Dallas and confirms log lines arriving from the node                       |

#### 12. Back-out

Back-out returns the site to WeighPoint. The node service is stopped, the indicator port goes back to the settings written down at the start (where Port 1 was changed), the old cable goes back on its terminals and into the WeighPoint PC, and a weight is checked against the indicator. WeighPoint continues its own number series. The node is left on the network so that IE can look at it. Tell the scalehouse and IE on-call, and note it on the change.

#### 13. Records

The completed and signed installation record for each site is scanned and attached to the change number in the site register, with three photos: cabinet open, indicator terminals with the comms cover off, and the calibration seal.

#### Revision history

| **Rev** | **Date**   | **By**       | **Change**                                                                                                          |
|---------|------------|--------------|---------------------------------------------------------------------------------------------------------------------|
| 1.0     | 07/20/2026 | R. Alexander | First issue                                                                                                         |
| 1.1     | 08/28/2026 | R. Alexander | RS-485 option for long runs; HW-720 added                                                                           |
| 1.2     | 10/02/2026 | R. Alexander | After the Midlothian pilot: application 4.2.1-1, setup-screen settings, 14-day staging limit, 9:00 PM back-out time |

## IE-DWG-207\_node\_cabling.pdf

[Open the file](inputs/IE-DWG-207_node_cabling.pdf) · PDF, 5 KB

```
CABINET, 20 x 16 x 8 in, wall-mounted (by Facilities)
NODE, Corvane EB-310, on DIN rail (front view)
LAN1
site
LAN2
service
COM1
scale S1
COM2
scale S2
USB x4, HDMI, power button: top face
24 V supply
UPS, 600 VA (by Facilities)
W1
24 V lead
SITE SWITCH
port per register
TICKET PRINTER
TM-T88VI, on counter
INDICATOR, SCALE S1
HW-820 or HW-720
INDICATOR, SCALE S2
two-scale sites only
OPERATOR PC
existing, browser only
WEIGHPOINT PC
left for back-out
W2
W3
W4
W5
existing patch
W6
CABLE SCHEDULE
ID
From
To
Cable
W1
UPS outlet
24 V supply
Supplied cord, 3 ft
W2
Node LAN1
Site switch, node port
Cat6 patch, blue, in kit
W3
Node COM1
Indicator, scale S1
RS-232 or RS-485 cable, by length
W4
Node COM2
Indicator, scale S2
RS-232 or RS-485 cable, by length
W5
Printer LAN
Site switch, printer port
Cat6 patch, white, in kit
W6
Node LAN2
Service laptop
Any patch cable. Leave empty, dust cap in
W3 / W4 as RS-232 (run 50 ft or less)
Node plug, DB9 F
Indicator
2 RXD
1 TX
3 TXD
2 RX
5 GND
3 GND
HW-820: TB3 (Port 1).  HW-720: J2.  Shield at indicator chassis stud only.
W3 / W4 as RS-485 (run over 50 ft)
Node plug, DB9 F
Indicator
1 D-
1 A (-)
2 D+
2 B (+)
5 GND
3 GND
120 ohm, in plug shell
HW-820: TB4 (Port 2), jumper J4 fitted.  Shield at indicator chassis stud only.
NOTES
1. COM1 is always scale S1 and COM2 is always scale S2. COM2 stays empty at one-scale sites.
2. Each COM port is set to RS-232 or RS-485 in the node setup screen, port by port.
3. Cabinet, UPS, conduit and 120 V circuit are installed and live before the cutover.
4. Label both ends of W2 to W5 with the cable ID.
5. Route W3 and W4 away from the 120 V cord. Cross at right angles.
CHALK HILL MATERIALS COMPANY
Scalehouse node: cabinet and cabling
IE-DWG-207   Rev 2   Sheet 1 of 1
R. Alexander   10/02/2026   Not to scale
```

## IE-TMP-03\_Installation\_Instruction\_r5.docx

[Open the file](inputs/IE-TMP-03_Installation_Instruction_r5.docx) · Word document, 39 KB

**How to use this template**

IE-TMP-03, Rev 5, 02/2026. Document Control: Fatima Jensen. Delete this page and all bracketed guidance before issue.

1.  One action per step. Number steps straight through each part with the part letter: A1, A2, A3, then B1, B2. Do not restart inside a part.

2.  A typed command sits on its own line in the CHM Command style, exactly as typed, with nothing around it that is not typed.

3.  After every command or setting, say what the reader should see, in the CHM Expected style.

4.  A warning or stop condition goes before the step it applies to, never after.

5.  A value that changes from site to site is written \<LIKE THIS\> in the steps and appears under the same name on the site data sheet. Work the value out and print it. Do not send the reader to another document for it.

6.  One site data sheet per site, one page each.

7.  Passwords, tokens and keys are never printed. Say where they are kept or who issues them.

8.  Give one way to do the job. No history, no alternatives that are not used.

9.  Every step has a tick box. Every part ends with a hold point: name, date, time.

10. The document is printed on letter paper in black and white. Nothing may depend on color.

11. Cite other documents by number and revision.

Styles supplied, as they print:

A1 ☐ Step text, one action.

command typed here

You should see: the line that shows it worked.

WARNING. What can go wrong, and what to do or not do.

Note. Something useful that is not an action.

**\[Title of installation instruction\]**

| Document no. | IE-INS-\[nnn\]                         |
|--------------|----------------------------------------|
| Revision     | \[A for first issue\]                  |
| Date         | \[mm/dd/yyyy\]                         |
| Applies to   | \[equipment, software version, sites\] |
| Prepared by  | Infrastructure Engineering             |
| Checked by   | \[name, department\] Signature / date: |
| Approved by  | \[name, department\] Signature / date: |

#### 1. Purpose and scope

*\[What gets installed, where, and what this document does not cover. Four or five lines.\]*

#### 2. Who does this and how long it takes

*\[Skill assumed, number of people, time for each part.\]*

#### 3. What you need

*\[Parts, tools, and things to obtain beforehand with who issues them and how far ahead.\]*

#### 4. Safety and stop conditions

*\[Hazards at the place of work. Conditions under which the reader stops, and who to call.\]*

#### 5. Part A: \[first part\]

*\[Steps. One heading per stage of the work if the part is long. Hold point at the end.\]*

#### 6. Part B: \[second part\]

*\[Steps. Add parts as the job needs.\]*

#### 7. Acceptance tests

*\[Test, action, pass criterion, result box.\]*

#### 8. Back-out

*\[When to back out and the steps. Starts on a new page.\]*

#### 9. If something does not look right

*\[Table: what you see, likely cause, what to do.\]*

#### 10. Installation record

*\[Readings taken, serial numbers, sign-off. One per site, fits on one page or two.\]*

#### Appendix A. Site data sheets

*\[One page per site.\]*

#### Revision history

| **Rev** | **Date**       | **By**       | **Change**  |
|---------|----------------|--------------|-------------|
| \[A\]   | \[mm/dd/yyyy\] | \[initials\] | First issue |

## RE\_Midlothian\_node\_what\_you\_needed.eml

[Open the file](inputs/RE_Midlothian_node_what_you_needed.eml) · email, 2 KB

```
From: Vincent Foster <vincent.foster@chalkhillmaterials.com>
To: Teresa Henderson <teresa.henderson@chalkhillmaterials.com>
Date: Wed, 07 Oct 2026 07:41:00 -0500
Subject: RE: Midlothian node - what would you have needed?

Teresa,

You asked what I would have needed if Hiroshi had not been standing there. From my notes that Saturday:

1. Which LAN jack is which. They look the same. I had my laptop in LAN1 for ten minutes.
2. What to set the laptop to. Hiroshi did it for me and I could not tell you the numbers.
3. The password prompt shows nothing while you type. I thought the keyboard was dead.
4. When it starts with the network unplugged it sits there about two minutes. I was ready to pull the power.
5. How you save and get out of that editor (nano). Ctrl+O, Enter, Ctrl+X. Put that in, the other guys
   have never seen it.
6. What the screen is supposed to say when a step worked. He would look at it and say "good". I did not
   know good from bad.
7. How to get into the comms menu on the indicator. There is a sheet from Tolland but it covers both
   models and the 720 is nothing like the 820.
8. When to give up. We had a 45 minute stretch with no weight coming through and I did not know if we had
   until 5 PM or midnight.

What I had out of the truck: laptop with a real Ethernet jack, spare patch cable, 2.5 mm flat terminal
driver, No. 2 Phillips, multimeter, wire labels, zip ties, flashlight. At the shop: HDMI monitor, USB
keyboard, both sticks. We ended up needing the monitor and keyboard on site too, so take them.

The laptops have the Windows ssh in them already, you just open Command Prompt.

Also please make it one sheet for the site stuff. I do not want to flip through six plants to find mine.

Vincent

Vincent Foster
Field Services, Chalk Hill Materials Company
1140 Irving Blvd, Dallas
```

## SHN\_pilot\_build\_log\_HYang.txt

[Open the file](inputs/SHN_pilot_build_log_HYang.txt) · text, 14 KB

```
SHN PILOT - BUILD LOG                                             H. Yang, Infrastructure Engineering
unit: shn-mid-01  (Midlothian Quarry, site 12)                    CHG0048817
Running notes, newest at the bottom. Not a procedure. Detours left in on purpose so we know why.
=====================================================================================================

Mon 09/14/2026  bench, Irving Blvd shop
---------------------------------------
09:10  Unit 1 out of the box. Corvane EB-310, s/n CV3107714. 2x LAN, 2x COM (DB9 male), 4x USB, HDMI.
       8 GB / 240 GB SSD. Clipped to bench rail with its 24 V supply. HDMI monitor + USB keyboard.
       LAN1 patched to bench drop B-07 (bench VLAN, DHCP 10.1.90.x, sees mirror / NTP / hub).

09:25  Boot menu is F11, setup is DEL. Made the installer stick from ubuntu-24.04.3-live-server-amd64.iso,
       label UBUNTU-SHN. Picked the "UEFI:" entry for the stick.

09:30  Installer answers:
         Language             English (it offers an installer update - "Continue without updating")
         Keyboard             English (US)
         Type of installation Ubuntu Server (not minimized), third-party drivers unticked
         Network              enp1s0 got 10.1.90.143 by DHCP, left alone. enp2s0 not connected, fine
         Proxy                blank
         Mirror               http://mirror.corp.chalkhillmaterials.com/ubuntu   (tests OK on screen)
         Storage              Use an entire disk, LVM ticked, LUKS not ticked, /dev/sda 223.570G
         Profile              Your name: SHN Admin   server name: shn-test   username: shnadmin
                              password: made an entry in the vault first, SHN/shn-mid-01, used that
         Ubuntu Pro           Skip for now
         SSH                  Install OpenSSH server TICKED, no key import
         Snaps                none
       11 min to "Reboot now". Pull the stick when it says remove the medium, Enter.

09:52  enp1s0 = LAN1 on the case. enp2s0 = LAN2. Checked with a cable, ip -br link:
         lo       UNKNOWN  00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
         enp1s0   UP       00:1b:e7:40:9a:12 <BROADCAST,MULTICAST,UP,LOWER_UP>
         enp2s0   DOWN     00:1b:e7:40:9a:13 <BROADCAST,MULTICAST>

10:00  Tools stick: label CHM-TOOLS.
         $ sudo mount -L CHM-TOOLS /mnt
         $ sudo install -m 644 /mnt/apt/chm-archive.gpg /etc/apt/keyrings/
         $ sudo install -m 644 /mnt/apt/chm.sources /etc/apt/sources.list.d/
         $ sudo apt update
         E: Release file for http://mirror.corp.chalkhillmaterials.com/ubuntu/dists/noble-updates/InRelease
            is not valid yet (invalid for another 1347d 9h 2min 14s). Updates for this repository will
            not be applied.
       date says 2023-01-05. Units ship with the clock in January 2023.
10:15  Rebooted into setup, Main > System Date / System Time, set to today, UTC not local
       (Ubuntu reads the hardware clock as UTC). F10 save. apt update clean after that:
         Reading package lists... Done
         37 packages can be upgraded. Run 'apt list --upgradable' to see them.
10:20    $ sudo apt full-upgrade -y        about 4 min
         $ sudo reboot
       up again in 40 s.

10:40  Time:
         $ sudo timedatectl set-timezone America/Chicago
         $ sudo apt install -y chrony          (takes out systemd-timesyncd, that is expected)
         $ sudo install -m 644 /mnt/chrony/chm.sources /etc/chrony/sources.d/
         $ sudo sed -i 's/^pool /#pool /' /etc/chrony/chrony.conf      (sites cannot reach the public pools)
         $ sudo systemctl restart chrony
         $ chronyc sources
         MS Name/IP address         Stratum Poll Reach LastRx Last sample
         ===============================================================================
         ^* ntp1.corp.chalkhillmater>     2   6    17     4    +41us[ +118us] +/-   12ms
         ^+ ntp2.corp.chalkhillmater>     2   6    17     4   -203us[ -203us] +/-   14ms
       the ^* takes maybe 30 s to turn up.

11:05  df -h / says 98G. The installer only gives the root volume 100G of the disk whatever you have.
         $ sudo lvextend -r -l +100%FREE /dev/ubuntu-vg/ubuntu-lv
         ... Logical volume ubuntu-vg/ubuntu-lv successfully resized.
         $ df -h /
         Filesystem                         Size  Used Avail Use% Mounted on
         /dev/mapper/ubuntu--vg-ubuntu--lv  217G  6.1G  202G   3% /

11:20  Company root CA (needed before anything talks to the hub):
         $ sudo install -m 644 /mnt/pki/chm-root-ca.crt /usr/local/share/ca-certificates/
         $ sudo update-ca-certificates
         1 added, 0 removed; done.

11:30  Management key for us, log forwarding:
         $ install -m 600 /mnt/ssh/ie_mgmt.pub ~/.ssh/authorized_keys        (no sudo on this one)
         $ sudo install -m 644 /mnt/rsyslog/60-chm.conf /etc/rsyslog.d/
         $ sudo systemctl restart rsyslog

13:15  Application.
         $ sudo apt install -y scaleticket=4.2.0-1
         $ sudo apt-mark hold scaleticket
         scaleticket set on hold.
       Config goes in /etc/scaleticket/scaleticket.toml, owner root:scaleticket mode 640.
       sudo scaleticketctl check-config  ->  OK: site MID, 1 scale, printer, hub

14:00  Token from the IE service desk (single use, dies after 72 h). Enrolled:
         $ sudo scaleticketctl enroll --site MID --token <from desk>
         Requesting certificate for shn-test.corp.chalkhillmaterials.com ... issued
       Damn. It takes the name from the OS hostname. I typed shn-test in the installer and forgot.

Tue 09/15/2026  bench
---------------------
08:20  Desk revoked the shn-test certificate and gave me a new token.
         $ sudo hostnamectl set-hostname shn-mid-01     + fixed the 127.0.1.1 line in /etc/hosts
         $ sudo scaleticketctl enroll --site MID --token <from desk>
         Requesting certificate for shn-mid-01.corp.chalkhillmaterials.com ... issued
         Valid until 2027-09-15 (renews itself 30 days before)
         Hub registration: OK
       Lesson: give the box its real name on the Profile screen, then none of this.

08:40  First load of customers / products / open orders:
         $ sudo scaleticketctl sync --full
         customers 3812  products 96  orders 1204  tax tables 41 ... done in 3m 48s
       On the bench that is gigabit. Over a plant WAN it is a different story (see 09/29, Chico). Do it here.
         $ sudo systemctl enable --now scaleticket

09:10  Site address. Edited /mnt/netplan/60-shn.yaml for Midlothian, copied to /etc/netplan, netplan apply.
       Warning: "Permissions for /etc/netplan/60-shn.yaml are too open" - needs mode 600.
       Looked right. Rebooted: both 10.12.40.10 AND a bench DHCP address on enp1s0. The installer leaves
       its own file, 50-cloud-init.yaml, and the two get merged.
         $ sudo install -m 644 /mnt/netplan/99-disable-network-config.cfg /etc/cloud/cloud.cfg.d/
         $ sudo rm /etc/netplan/50-cloud-init.yaml
         $ sudo netplan apply
       Rebooted again, one address only:
         $ ip -br addr
         lo       UNKNOWN  127.0.0.1/8 ::1/128
         enp1s0   UP       10.12.40.10/24 fe80::21b:e7ff:fe40:9a12/64
         enp2s0   DOWN
       From here the bench network is gone for this box (wrong subnet), so this has to be the LAST network
       thing you do on the bench. Leave the LAN1 cable in for the check: with no link the address
       does not show at all.

09:50  Firewall:
         $ sudo ufw default deny incoming
         $ sudo ufw default allow outgoing
         $ sudo ufw allow from 10.1.20.0/24 to any port 22 proto tcp comment 'IE mgmt ssh'
         $ sudo ufw allow in on enp2s0 to any port 22 proto tcp comment 'service port ssh'
         $ sudo ufw allow from 10.12.40.0/24 to any port 443 proto tcp comment 'operator UI'
         $ sudo ufw enable          (asks "may disrupt existing ssh connections" - y)
       Third allow is the scalehouse subnet, changes per site.

10:10  Service port: laptop on LAN2, laptop set by hand to 192.168.250.2 / 255.255.255.0, no gateway.
       ssh shnadmin@192.168.250.1 works. This is how we get in at site, no monitor needed there.
10:20  sudo poweroff. Label on the front: host name + address. Boxed with the supply.

Sat 09/19/2026  Midlothian, cutover.   With me: V. Foster (Field Services)
--------------------------------------------------------------------------
12:30  Scale closed at 12:00. Cabinet and UPS already up and live (Facilities). WeighPoint showed 2 open
       tickets - two trucks still in the pit. Waited for them to weigh out. 0 open at 12:55.
13:00  WeighPoint end-of-day run. Last ticket 418236.
13:10  Wrote down the indicator's Port 1 settings before touching them: 1200, 7 data, even, 1 stop, DEMAND.
       WeighPoint PC: pulled its serial plug, left it switched on where it is, tag "BACK-OUT - DO NOT REMOVE".
       Old cable: off the TB3 terminals, conductors tagged 1/2/3, coiled.
13:25  Node on the cabinet rail. W1 to the UPS, W2 LAN1 to switch port Gi1/0/11, W3 to COM1.
       Printer on the counter, W5 to Gi1/0/12. Its status sheet (button next to the LAN jack, 3 s) shows
       10.12.40.20, so Henry's DHCP reservation works.
13:40  Indicator Port 1 now 9600 / 8 / NONE / 1 / STREAM / CRLF. Comms menu only. Did not go near the
       calibration side, seal intact.
13:50  scaleticketctl status: hub connected, printer ready, scale "no data".
       Stopped the service (if it is running it eats half the characters and you see garbage), listened raw:
         $ sudo systemctl stop scaleticket
         $ sudo stty -F /dev/ttyS0 9600 cs8 -parenb -cstopb -crtscts raw -echo
         $ sudo timeout 5 cat -v /dev/ttyS0
       Nothing at all. COM1 = ttyS0, COM2 = ttyS1, so not that.
14:05  Swapped 2 and 3 on W3 in case. Still nothing. Swapped back.
14:20  Monitor and keyboard out of the truck. Setup > Advanced > Serial Port 1 Mode: ships as RS-485!
       Set to RS-232, F10. Should have been done on the bench. Same for Serial Port 2.
       While in there: Power > Restore on AC Power Loss was "Last State", set to "Power On".
14:35  Raw listen again:
         ^B      20LG ^M
         ^B       0LG ^M
         ^B       0LG ^M
       Good. STX, sign, 7 of weight, L, G, blank status, CR.
14:40  Started the service. status: scale "permission denied". Service account is not in the dialout group.
         $ sudo usermod -aG dialout scaleticket ; sudo systemctl restart scaleticket
       OK now. (Raised with the app team. FIXED in 4.2.1, see 09/28.)
14:50  Ticket number. 418236 -> next whole thousand:
         $ sudo scaleticketctl set-next-ticket 419000
         Next ticket for site 12: 12-419000
15:00    $ scaleticketctl status
         scaleticket 4.2.0   site MID   host shn-mid-01
         service    running
         hub        connected     last sync 6 s ago    queue 0
         scale      MID-S1  /dev/ttyS0   streaming      0 lb  stable
         printer    10.12.40.20:9100    ready
         cert       valid until 2027-09-15
         next       12-419000
15:10  Acceptance list, AT-1 to AT-8. Used Vincent's F-250 for AT-1: indicator 7,380, screen 7,380.
       Operator PC opened https://shn-mid-01.corp.chalkhillmaterials.com with no certificate warning.
       AT-5: scaleticketctl offline on / offline off. Queue went 0 - 1 - 0, about 20 s.
       AT-6: UPS off at its own button, 10 s, on. Back with no hands in under 2 min.
       Test tickets on customer 999999 (TEST - DO NOT BILL), voided all of them from the ticket screen after.
16:20  All pass. Scalehouse signed. First live ticket Monday 04:52, 12-419004.

Mon 09/28/2026  bench + remote
------------------------------
09:00  scaleticket 4.2.1-1 is in our repo. Puts the service account in dialout by itself.
       shn-mid-01 upgraded from here (unhold, install scaleticket=4.2.1-1, hold again). Clean.
11:00  Fresh bench unit 2 from nothing with 4.2.1-1: id scaleticket shows dialout, scale reads first time, no
       usermod. 4.2.1-1 is the version for wave 1.
13:30  Put the finished file templates on CHM-TOOLS. Site values are @@LIKE_THIS@@. Copied into the capture
       file as well. One-scale and two-scale versions of the toml.
         /mnt/apt/       chm-archive.gpg  chm.sources
         /mnt/chrony/    chm.sources
         /mnt/netplan/   60-shn.yaml  99-disable-network-config.cfg
         /mnt/pki/       chm-root-ca.crt
         /mnt/rsyslog/   60-chm.conf
         /mnt/ssh/       ie_mgmt.pub
         /mnt/ticket/    scaleticket-1scale.toml  scaleticket-2scale.toml
       Copy first, edit the copy, never the file on the stick:
         $ sudo install -m 640 -o root -g scaleticket /mnt/ticket/scaleticket-1scale.toml /etc/scaleticket/scaleticket.toml
         $ sudo nano /etc/scaleticket/scaleticket.toml
         $ sudo grep @@ /etc/scaleticket/scaleticket.toml       (prints nothing when you have got them all)
         $ sudo install -m 600 /mnt/netplan/60-shn.yaml /etc/netplan/60-shn.yaml

Tue 09/29/2026  bench, unit 2
-----------------------------
09:00  The long runs. 200 ft spool of the 485 cable, shop 820, Port 2 set TYPE RS485, 9600/8/NONE/1/STREAM/CRLF.
       Node Serial Port 2 Mode = RS-485. Wired A(-) to pin 1, B(+) to pin 2, 120 ohm in the plug shell
       across 1 and 2, J4 fitted at the indicator. Clean for an hour on ttyS1. Same stty and cat lines,
       just ttyS1. Nothing changes in the toml, the app does not care.
       A/B reversed gives rubbish characters, not silence. Silence = mode in setup, or the port is on DEMAND.
10:30  Shop 720 on COM1, RS-232. Came out as one endless line: default end-of-line is CR only. F24 = 1, good.
       toml wants indicator = "HW720" for that one.
11:15  Two-scale toml with both on at once: both streaming. ok.
13:00  Pulled LAN1 and rebooted to see. Sits about 2 minutes at "Wait for Network to be Configured", then
       carries on normally. With LAN1 connected, 40 s to login.
14:00  Chico: Henry throttled my port to the radio link figure. sync --full took 52 min. Bench it.

Tue 10/06/2026
--------------
10:00  Captured configs from shn-mid-01 (separate file). 17 days live, 4,106 tickets, queue never above 3.
       Handing over. I am out from the 9th.
```

## SHN\_site\_register.xlsx

[Open the file](inputs/SHN_site_register.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| Scalehouse node rollout - site register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wave | Site no. | Code | Site name | Address | Scale VLAN | Subnet | Gateway | Switch | Node port | Printer port | WAN | Network notes |
| Pilot | 12 | MID | Midlothian Quarry | 2201 Quarry Rd, Midlothian, TX 76065 | 40 | 10.12.40.0/24 | 10.12.40.1 | sw-mid-scale-01 | Gi1/0/11 | Gi1/0/12 | Fiber 100 Mb | Live 09/19/2026. |
| 1 | 14 | BRG | Bridgeport Quarry | 880 County Rd 3424, Bridgeport, TX 76426 | 40 | 10.14.40.0/24 | 10.14.40.1 | sw-brg-scale-01 | Gi1/0/14 | Gi1/0/15 | Fiber 50 Mb | Switch is in the closet behind the counter, not in the cabinet. |
| 1 | 15 | CHC | Chico Quarry | 415 FM 1810, Chico, TX 76431 | 40 | 10.15.40.0/24 | 10.15.40.1 | sw-chc-scale-01 | Gi1/0/7 | Gi1/0/8 | Radio 10 Mb | Radio link drops in heavy rain, comes back by itself. |
| 1 | 21 | SGV | Seagoville Sand &amp; Gravel | 2100 Simonds Rd, Seagoville, TX 75159 | 40 | 10.21.40.0/24 | 10.21.40.1 | sw-sgv-scale-01 | Gi1/0/5 | Gi1/0/6 | Cable 100 Mb |   |
| 1 | 24 | WCO | Waco Pit | 3550 Steinbeck Bend Dr, Waco, TX 76708 | 40 | 10.24.40.0/24 | 10.24.40.1 | sw-wco-scale-01 | Gi1/0/9 | Gi1/0/10 | Fiber 50 Mb |   |
| 1 | 31 | FWR | Fort Worth Rail Yard | 2600 Decatur Ave, Fort Worth, TX 76106 | 140 | 172.20.31.0/26 | 172.20.31.62 | sw-fwr-yard-02 | Gi0/18 | Gi0/19 | Fiber 100 Mb | Ex-Trinity Rock site. Still on their addressing and VLAN, renumber not before 2027. Gateway is the top address. |
| 1 | 33 | DSY | Dallas Singleton Yard | 4747 Singleton Blvd, Dallas, TX 75212 | 40 | 10.33.40.0/24 | 10.33.40.1 | sw-dsy-scale-01 | Gi1/0/11 | Gi1/0/12 | Fiber 100 Mb |   |
| 2 | 16 | PRH | Perch Hill Quarry | Wise County | 40 | 10.16.40.0/24 | 10.16.40.1 |   |   |   |   | Not surveyed |
| 2 | 22 | KAU | Kaufman Sand Pit | Kaufman County | 40 | 10.22.40.0/24 | 10.22.40.1 |   |   |   |   | Not surveyed |
| 2 | 35 | DEN | Denton Yard | Denton | 40 | 10.35.40.0/24 | 10.35.40.1 |   |   |   |   | Not surveyed |
| Maintained by H. Lewis, Network. Last update 10/09/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Node and printer addresses follow IE-DSN-118 section 5. DNS A records and printer DHCP reservations for wave 1 loaded 10/09/2026 on that basis. |   |   |   |   |   |   |   |   |   |   |   |   |
| Switch ports for wave 1 are patched through, set to the scale VLAN as access ports, and tested. Grey = not wave 1. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Scales**

| Scales and indicators |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Scale ID | Site | Label on screen | Direction | Indicator | Ind. s/n | Capacity (lb) | Division (lb) | Cable run (ft) | WeighPoint setting (Port 1) | Notes |
| MID-S1 | MID | Truck scale | both | HW-820 | 820-41877 | 120000 | 20 | 30 | 1200-7-E-1 demand |   |
| BRG-S1 | BRG | Inbound | in | HW-820 | 820-39204 | 120000 | 20 | 35 | 1200-7-E-1 demand |   |
| BRG-S2 | BRG | Outbound | out | HW-820 | 820-39205 | 120000 | 20 | 45 | 1200-7-E-1 demand |   |
| CHC-S1 | CHC | Inbound | in | HW-820 | 820-40618 | 120000 | 20 | 40 | 1200-7-E-1 demand |   |
| CHC-S2 | CHC | Outbound | out | HW-820 | 820-40622 | 120000 | 20 | 110 | 1200-7-E-1 demand | Indicator is in the outbound booth. Conduit to the scalehouse is in, pull string left in it. |
| SGV-S1 | SGV | Truck scale | both | HW-720 | 720-11356 | 120000 | 20 | 30 | 1200-7-E-1 demand | Last 720 in wave 1. |
| WCO-S1 | WCO | Truck scale | both | HW-820 | 820-42190 | 120000 | 20 | 180 | 1200-7-E-1 demand | Long run, indicator is at the scale deck. |
| FWR-S1 | FWR | Yard scale | both | HW-820 | 820-43751 | 200000 | 20 | 25 | 2400-7-E-1 demand | Trinity Rock had it at 2400. |
| DSY-S1 | DSY | Truck scale | both | HW-820 | 820-41030 | 120000 | 20 | 45 | 1200-7-E-1 demand |   |
| Cable run = indicator to cabinet along the conduit, slack included. Survey 09/21 - 10/02/2026. |   |   |   |   |   |   |   |   |   |   |
| WeighPoint setting is from the survey. Read it off the indicator again on the night. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Equipment**

| Equipment allocated to wave 1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Site | Node s/n (EB-310) | Node LAN1 MAC | Printer s/n (TM-T88VI) | Printer MAC | Cabinet + UPS in and live (Facilities) |
| BRG | CV3107801 | 00:1b:e7:40:9b:20 | X7FB004218 | 64:eb:8c:51:0a:31 | Y 10/02/2026 |
| CHC | CV3107802 | 00:1b:e7:40:9b:22 | X7FB004219 | 64:eb:8c:51:0a:35 | Y 10/08/2026 |
| SGV | CV3107803 | 00:1b:e7:40:9b:24 | X7FB004223 | 64:eb:8c:51:0a:4c | Y 09/30/2026 |
| WCO | CV3107804 | 00:1b:e7:40:9b:26 | X7FB004224 | 64:eb:8c:51:0a:4f | Sched. 10/28/2026 |
| FWR | CV3107805 | 00:1b:e7:40:9b:28 | X7FB004227 | 64:eb:8c:51:0a:58 | Sched. 10/26/2026 |
| DSY | CV3107806 | 00:1b:e7:40:9b:2a | X7FB004230 | 64:eb:8c:51:0a:63 | Y 09/29/2026 |
| All units in the Irving Blvd cage, shelf 4. Two spare EB-310 (CV3107807, CV3107808) and one spare printer on shelf 5. |   |   |   |   |   |

**Sheet: Cutover**

| Wave 1 cutover dates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Site | Cutover | Scale closes | Opens next day | Change no. | Field tech | Scalehouse phone | Access |
| SGV | 2026-11-03 | 16:30 | 06:00 | CHG0049102 | V. Foster | 214-555-0161 | Sign in at the plant office. |
| DSY | 2026-11-05 | 17:00 | 05:00 | CHG0049103 | V. Foster | 214-555-0163 |   |
| BRG | 2026-11-10 | 17:00 | 05:00 | CHG0049104 | TBA | 940-555-0118 | MSHA site hazard briefing at the office before you go past the gate. Allow 20 min. |
| FWR | 2026-11-12 | 16:00 | 05:30 | CHG0049105 | TBA | 817-555-0172 | Rail crew working next to the scale. Check in with the yardmaster. |
| CHC | 2026-11-17 | 17:00 | 05:00 | CHG0049106 | TBA | 940-555-0126 | MSHA site hazard briefing at the office. Allow 20 min. |
| WCO | 2026-11-19 | 16:30 | 05:30 | CHG0049107 | TBA | 254-555-0139 | MSHA site hazard briefing at the office. Allow 20 min. |
| Dates agreed with E. Watkins, Scale Operations, 10/08/2026. |   |   |   |   |   |   |   |

## Tolland\_TS-0820-04\_serial\_comms.pdf

[Open the file](inputs/Tolland_TS-0820-04_serial_comms.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
TOLLAND WEIGHING INSTRUMENTS
HW-720 / HW-820 Serial Communications
Technical Sheet TS-0820-04   Rev. F   03/2024
Page 1
Serial communications: wiring, menu settings and
output string
Applies to HW-820 firmware 3.0 and later and HW-720 firmware 1.8 and later.
1. Before you begin
Serial settings are in the user menu. They can be changed without opening the sealed calibration switch and do not
affect calibration or the event counter. The calibration switch and its lead-and-wire seal are behind the small plate
on the left side of both models. Do not remove that plate. If the seal is broken, the scale may not be used for trade
until a licensed service company has inspected and resealed it.
Serial terminals are under the separate comms cover at the rear, held by two No. 2 Phillips screws. Terminals are
2.5 mm slotted, 24 to 16 AWG. Switch the indicator off at its power switch before landing or removing conductors.
2. Terminals
Model
Port
Terminal block
1
2
3
Electrical type
HW-820
Port 1
TB3
TX (out)
RX (in)
GND
RS-232
HW-820
Port 2
TB4
A (-)
B (+)
GND
RS-422 or RS-485, set in menu
HW-720
Single port
J2
TX (out)
RX (in)
GND
RS-232 only
Shield: land the drain wire on the chassis stud under the comms cover, at the indicator end only. Cut it back and
insulate it at the other end.
Termination (HW-820 Port 2): fit jumper J4, beside TB4, when the indicator is at the end of the RS-485 line. J4
places 120 ohm across A and B. Factory position: not fitted (parked on one pin).
Cable length: RS-232, 50 ft maximum at 9600 baud. RS-485, 4,000 ft maximum.
3. HW-820 menu
Hold MENU for 3 seconds until USER shows. Arrow keys move, ENTER selects. Go to PORTS, then PORT 1 or
PORT 2. Each port keeps its own settings. To store, press MENU once; SAVED shows for one second and the
display returns to weight. Leaving without SAVED discards the changes.
Parameter
Choices
Factory setting
Notes
TYPE
RS422, RS485
RS422
Port 2 only
BAUD
1200, 2400, 4800, 9600, 19200
1200
DATA
7, 8
7
PARITY
NONE, EVEN, ODD
EVEN
STOP
1, 2
1
OUTPUT
DEMAND, STREAM
DEMAND
STREAM sends 10 strings a second.
DEMAND sends one string for each ENQ
(05h) received.
EOL
CR, CRLF
CRLF

--- page 2 of 2 ---
TOLLAND WEIGHING INSTRUMENTS
HW-720 / HW-820 Serial Communications
Technical Sheet TS-0820-04   Rev. F   03/2024
Page 2
4. HW-720 function codes
The HW-720 has no text menu. Hold ZERO and PRINT together for 5 seconds until F-- shows. Key the function
number, press PRINT, and the present value shows. Key the new value and press PRINT to store it. Press ZERO to
leave. Each value is stored as it is entered.
Code
Function
Values
Factory
F21
Baud rate
2 = 1200, 3 = 2400, 4 = 4800, 5 = 9600
2
F22
Data bits, parity, stop bits
0 = 8-N-1, 1 = 7-E-1, 2 = 7-O-1
1
F23
Output
0 = demand, 1 = stream
0
F24
End of line
0 = CR, 1 = CR LF
0
Codes F01 to F19 are calibration functions. They are locked while the seal is in place and show LOC.
5. Output string (both models, demand and stream)
Position
Characters
Content
1
1
STX (02h)
2
1
Polarity: space = positive, - = negative
3 to 9
7
Displayed weight, right-justified, leading spaces
10
1
Unit: L = pounds, K = kilograms
11
1
G = gross, N = net
12
1
Status: space = valid, M = in motion, O = over or under range, I = invalid
13
1 or 2
End of line: CR, or CR LF
Example, 73,420 lb gross, platform at rest:
<STX>   73420LG <CR><LF>
6. If the receiving device shows no weight
What the receiver gets
Look at
Nothing
OUTPUT (F23) still on DEMAND; TX and GND conductors; port type at the
receiving device
Unreadable characters
Baud rate, data bits and parity; on RS-485, A and B reversed
Readable, all on one line
EOL (F24) set to CR only
Weight correct but status M does not clear
Platform not at rest: wind, debris under the deck, or a vehicle partly on the
scale
```

## shn-mid-01\_config\_capture.txt

[Open the file](inputs/shn-mid-01_config_capture.txt) · text, 6 KB

```
# shn-mid-01 configuration capture, 2026-10-06 10:04 CDT, H. Yang
# PART 1: files as running on shn-mid-01 (tail -n +1).  PART 2: templates on the CHM-TOOLS stick.
# Keys and certificates left out.

########## PART 1 - shn-mid-01 ##########

==> /etc/hostname <==
shn-mid-01

==> /etc/hosts <==
127.0.0.1 localhost
127.0.1.1 shn-mid-01

# The following lines are desirable for IPv6 capable hosts
::1     ip6-localhost ip6-loopback
fe00::0 ip6-localnet
ff00::0 ip6-mcastprefix
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters

==> /etc/netplan/60-shn.yaml <==
network:
  version: 2
  renderer: networkd
  ethernets:
    enp1s0:                      # LAN1 - scalehouse VLAN
      dhcp4: false
      dhcp6: false
      addresses:
        - 10.12.40.10/24
      routes:
        - to: default
          via: 10.12.40.1
      nameservers:
        search: [corp.chalkhillmaterials.com]
        addresses: [10.1.10.11, 10.1.10.12]
    enp2s0:                      # LAN2 - service port, laptop only
      dhcp4: false
      addresses:
        - 192.168.250.1/24
      optional: true

==> /etc/cloud/cloud.cfg.d/99-disable-network-config.cfg <==
network: {config: disabled}

==> /etc/apt/sources.list.d/chm.sources <==
Types: deb
URIs: http://mirror.corp.chalkhillmaterials.com/chm
Suites: noble
Components: main
Signed-By: /etc/apt/keyrings/chm-archive.gpg

==> /etc/chrony/sources.d/chm.sources <==
server ntp1.corp.chalkhillmaterials.com iburst
server ntp2.corp.chalkhillmaterials.com iburst

==> /etc/rsyslog.d/60-chm.conf <==
# forward everything to the Dallas log host, hold on disk if the WAN is down
*.* action(type="omfwd" target="loghost.corp.chalkhillmaterials.com" port="514" protocol="tcp"
           queue.type="LinkedList" queue.filename="chm_fwd" queue.maxDiskSpace="500m"
           queue.saveOnShutdown="on" action.resumeRetryCount="-1")

==> /etc/scaleticket/scaleticket.toml <==
# /etc/scaleticket/scaleticket.toml
[site]
code = "MID"
number = 12
name = "Midlothian Quarry"
timezone = "America/Chicago"

[hub]
url = "https://tickethub.corp.chalkhillmaterials.com:8443"
ca = "/usr/local/share/ca-certificates/chm-root-ca.crt"
cert = "/etc/scaleticket/pki/client.crt"
key = "/etc/scaleticket/pki/client.key"
sync_interval_s = 15

[[scale]]
id = "MID-S1"
label = "Truck scale"
direction = "both"            # in, out or both
indicator = "HW820"          # HW820 or HW720
device = "/dev/ttyS0"
baud = 9600
format = "8N1"
capacity_lb = 120000
division_lb = 20

[printer]
host = "10.12.40.20"
port = 9100
copies = 2

==> command: ls -l /etc/netplan /etc/scaleticket <==
/etc/netplan:
total 4
-rw------- 1 root root 517 Sep 15 09:24 60-shn.yaml

/etc/scaleticket:
total 8
drwxr-x--- 2 root scaleticket 4096 Sep 15 08:22 pki
-rw-r----- 1 root scaleticket  631 Sep 14 13:31 scaleticket.toml

==> command: sudo ufw status verbose <==
Status: active
Logging: on (low)
Default: deny (incoming), allow (outgoing), disabled (routed)
New profiles: skip

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW IN    10.1.20.0/24               # IE mgmt ssh
22/tcp on enp2s0           ALLOW IN    Anywhere                   # service port ssh
443/tcp                    ALLOW IN    10.12.40.0/24              # operator UI
22/tcp (v6) on enp2s0      ALLOW IN    Anywhere (v6)              # service port ssh

==> command: dpkg -l scaleticket chrony | tail -2 ; apt-mark showhold ; id scaleticket <==
ii  chrony         4.5-1ubuntu4.2 amd64        Versatile implementation of the Network Time Protocol
hi  scaleticket    4.2.1-1        amd64        Scalehouse ticketing node service and operator UI
scaleticket
uid=997(scaleticket) gid=985(scaleticket) groups=985(scaleticket),20(dialout)

==> command: scaleticketctl status <==
scaleticket 4.2.1   site MID   host shn-mid-01
service    running
hub        connected     last sync 11 s ago    queue 0
scale      MID-S1  /dev/ttyS0   streaming  48260 lb  stable
printer    10.12.40.20:9100    ready
cert       valid until 2027-09-15
next       12-423110


########## PART 2 - CHM-TOOLS templates ##########

==> /mnt/netplan/60-shn.yaml <==
network:
  version: 2
  renderer: networkd
  ethernets:
    enp1s0:                      # LAN1 - scalehouse VLAN
      dhcp4: false
      dhcp6: false
      addresses:
        - @@NODE_CIDR@@
      routes:
        - to: default
          via: @@GATEWAY@@
      nameservers:
        search: [corp.chalkhillmaterials.com]
        addresses: [10.1.10.11, 10.1.10.12]
    enp2s0:                      # LAN2 - service port, laptop only
      dhcp4: false
      addresses:
        - 192.168.250.1/24
      optional: true

==> /mnt/ticket/scaleticket-1scale.toml <==
# /etc/scaleticket/scaleticket.toml
[site]
code = "@@CODE@@"
number = @@NUMBER@@
name = "@@SITE_NAME@@"
timezone = "America/Chicago"

[hub]
url = "https://tickethub.corp.chalkhillmaterials.com:8443"
ca = "/usr/local/share/ca-certificates/chm-root-ca.crt"
cert = "/etc/scaleticket/pki/client.crt"
key = "/etc/scaleticket/pki/client.key"
sync_interval_s = 15

[[scale]]
id = "@@CODE@@-S1"
label = "@@S1_LABEL@@"
direction = "@@S1_DIRECTION@@"            # in, out or both
indicator = "@@S1_MODEL@@"          # HW820 or HW720
device = "/dev/ttyS0"
baud = 9600
format = "8N1"
capacity_lb = @@S1_CAPACITY@@
division_lb = @@S1_DIVISION@@

[printer]
host = "@@PRINTER_IP@@"
port = 9100
copies = 2

==> /mnt/ticket/scaleticket-2scale.toml <==
# /etc/scaleticket/scaleticket.toml
[site]
code = "@@CODE@@"
number = @@NUMBER@@
name = "@@SITE_NAME@@"
timezone = "America/Chicago"

[hub]
url = "https://tickethub.corp.chalkhillmaterials.com:8443"
ca = "/usr/local/share/ca-certificates/chm-root-ca.crt"
cert = "/etc/scaleticket/pki/client.crt"
key = "/etc/scaleticket/pki/client.key"
sync_interval_s = 15

[[scale]]
id = "@@CODE@@-S1"
label = "@@S1_LABEL@@"
direction = "@@S1_DIRECTION@@"            # in, out or both
indicator = "@@S1_MODEL@@"          # HW820 or HW720
device = "/dev/ttyS0"
baud = 9600
format = "8N1"
capacity_lb = @@S1_CAPACITY@@
division_lb = @@S1_DIVISION@@

[[scale]]
id = "@@CODE@@-S2"
label = "@@S2_LABEL@@"
direction = "@@S2_DIRECTION@@"            # in, out or both
indicator = "@@S2_MODEL@@"          # HW820 or HW720
device = "/dev/ttyS1"
baud = 9600
format = "8N1"
capacity_lb = @@S2_CAPACITY@@
division_lb = @@S2_DIVISION@@

[printer]
host = "@@PRINTER_IP@@"
port = 9100
copies = 2

# All other files on the stick are identical to the running copies in Part 1.
```
