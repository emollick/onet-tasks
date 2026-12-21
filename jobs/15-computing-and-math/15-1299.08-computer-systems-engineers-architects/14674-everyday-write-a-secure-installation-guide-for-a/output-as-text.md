# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SIG-26-011\_RevA\_Frenchman\_Creek\_Secure\_Installation\_Guide.docx

[Open the file](output/SIG-26-011_RevA_Frenchman_Creek_Secure_Installation_Guide.docx) · Word document, 83 KB

**Eastline Generation Cooperative, Frenchman Creek Station, Units 1 and 2**

| **Document** | **Job**    | **Product**                                  | **Customer contact for security**    |
|--------------|------------|----------------------------------------------|--------------------------------------|
| SIG-26-011   | FS-26-0417 | TC-400 turbine control system, Units 1 and 2 | Deepa Hollis, OT Security Supervisor |

| **Rev** | **Date**      | **By** | **Checked** | **Change**  |
|---------|---------------|--------|-------------|-------------|
| A       | 18 March 2026 |        |             | First issue |

#### Scope and who does what

This guide sets the security on the 26 devices Corwith supplies to Frenchman Creek, from bay 6 to handover. Do the stages in number order. The order is there so that no step wipes out an earlier one.

**Not in here:** mounting, wiring and loop checks. They are in the install manual, and the table below shows where they fall. **Not ours to touch:** Eastline's compressor PLC (FC-FGC-1), emissions logger (FC-CEMS-1), station RTU (FC-RTU-1) and everything past their plant firewall. We plug into them after Deepa signs. We do not log on to them, change them or scan them.

| **Who**                                       | **Does what here**                                                   |
|-----------------------------------------------|----------------------------------------------------------------------|
| **Otis Berry, Corwith, site lead**            | Holds the password list, walks the sign-off sheet. Laptop FS-LT-118. |
| **Patrick Fuller, Corwith, controls tech**    | Does most of the settings. Laptop FS-LT-131.                         |
| **Bruce Pruitt and crew, Sagebrush Electric** | Cabinets and cable. No logons, no laptops. They get Appendix F only. |
| **Deepa Hollis, Eastline, OT Security**       | Approves or refuses the exceptions. Signs Holds A, B and C.          |
| **Oscar Moretti, Eastline, Network**          | Turns on the Eastline network drop after Hold A.                     |
| **Alejandra Friedman, Eastline, Station I&C** | Takes over the controllers and Windows hosts at handover.            |

##### The job at a glance

[TABLE]

#### Before you start

| ☐   | **Have in hand**                                                                                                                                                                                                                                                                                                                                                                                                                           | **From, and by when**                                                                                     |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| ☐   | **Sealed password list.** Check it has every account in Table 1, plus the panel PINs, a UEFI password for each Windows host and the SNMPv3 user and keys. Check each password fits the device: at least 15 characters, but no more than 16 on UPS cards, 20 on server management ports, 32 on controllers and panel web pages. The clock takes 12 at most and the vibration monitors 8. Panel PINs are 8 digits, not repeated or counting. | Eastline to Otis, Fri Mar 20                                                                              |
| ☐   | **Kit drive** (encrypted USB): tc400_5.4.2.cwf, tp15_3.1.1.cwp, Windows baseline WB-2026.1, CwCert, Windows image tool, Eastline endpoint agent installer.                                                                                                                                                                                                                                                                                 | Otis, Fri Mar 20                                                                                          |
| ☐   | **Eastline drive:** a second company-owned encrypted USB drive. Backups, records and recovery keys go on it and Eastline keeps it. Put a copy of the image tool on it.                                                                                                                                                                                                                                                                     | Otis, Fri Mar 20                                                                                          |
| ☐   | **Documents.** The install manual, drawing NW-26-0417 Rev 2 and network list NL-26-0417 Rev 2. This guide is built on those two, port sheet PSR-400 Rev F, bulletin PSB-2026-03 and Eastline EGC-OT-SEC-004 Rev 3.                                                                                                                                                                                                                         | Otis, Fri Mar 20                                                                                          |
| ☐   | **On both laptops:** ToolLink, nmap 7.95, VM-Config. USB cable for the vibration monitors.                                                                                                                                                                                                                                                                                                                                                 | Patrick, Fri Mar 20                                                                                       |
| ☐   | **First-logon address** for the switches, clock, UPS cards and server management ports. It is not on the port sheet.                                                                                                                                                                                                                                                                                                                       | Mei White, Fri Mar 20                                                                                     |
| ☐   | **Eastline's CA certificate**, so FC-RLY-1 will trust their update server and SIEM.                                                                                                                                                                                                                                                                                                                                                        | Deepa, by Fri Mar 27                                                                                      |
| ☐   | **Six port locks:** four controllers, two firewalls.                                                                                                                                                                                                                                                                                                                                                                                       | Accessory bags                                                                                            |
| ☐   | **Form EGC-SEC-12**, the ten exceptions in Appendix D.                                                                                                                                                                                                                                                                                                                                                                                     | Otis to Eastline OT Security, Fri Apr 3. Mon Apr 13 is the last day that is 5 working days before Hold A. |
| ☐   | **Form EGC-SEC-08**, both laptops and both USB drives by serial number.                                                                                                                                                                                                                                                                                                                                                                    | Otis to Eastline, Fri Apr 3. Must be in before they come on site.                                         |
| ☐   | **Laptops ready for site.** Disk fully encrypted. VPN client uninstalled. Windows patches installed between Apr 8 and 12, which lasts past Apr 30. Virus definitions can be no more than 7 days old on any day you plug in, and there is no internet at the plant, so update them off site on Wed Apr 15, Sun Apr 19 and Sun Apr 26.                                                                                                       | Patrick and Otis                                                                                          |

##### Rules for the whole job

- Passwords come off the sealed list by hand. Do not write, photograph, email or label one.

- Accounts: make the new ones, log on as yourself, **then** remove the factory ones. Table 1 says which.

- Every device clock and log runs in UTC. Only the operator display shows local time.

- Type addresses. There is no DNS and no DHCP on this job.

- If a step does not do what "You should see" says, stop there. Go to "If something stops working".

**Table 1. Accounts.** "Our four" = dhollis-a, egc-emerg, cw-oberry, cw-pfuller, all administrators.

[TABLE]

If an accounts page offers a lockout, set 5 tries and 30 minutes. If it offers an idle log-off, set 15 minutes.

#### 1 Firmware

Bay 6. Target Mon Mar 23. Controllers and panels only. Switches (4.6.2) and firewalls (7.2.4) are not affected and stay as they are.

**CAUTION** Do this stage first. The update puts everything under Security, Comms and System on the controller, and Network and Access on the panel, back to factory. Anything set before it is lost. Logic and addresses are kept.

SHA-256 for the two files. Every character has to match.

| tc400_5.4.2.cwf | 662208cd76bfac02885c6f536375aecae499bb9e40bd61021220a9a5607e3114 |
|-----------------|------------------------------------------------------------------|
| tp15_3.1.1.cwp  | dc22a38e3d70aa82fb12aa7f84666731d8c10671d03714507130f06a0d94e80a |

[TABLE]

A controller on 5.4.2 will not take anything older than 5.4.0, so there is no going back.

#### 2 Clock, engineering workstation and certificates

Bay 6. Target Tue Mar 24. A certificate is refused by any device whose clock is behind, so time comes first.

[TABLE]

**The 18:** FC1-TC-A, FC1-TC-B, FC2-TC-A, FC2-TC-B, FC1-PNL, FC2-PNL, FC-SW-1, FC-SW-2, FC-SW-3, FC-SW-4, FC-FW-A, FC-FW-B, FC-OPS-1, FC-OPS-2, FC-EWS-1, FC-HIS-1, FC-HISR-1, FC-RLY-1. FC-JMP-1 and the server management ports only need the CA certificate loaded. The UPS cards and the clock keep their own.

#### 3 Switches

Bay 6. Target Wed Mar 25. One switch at a time: FC-SW-3, then -4, -1, -2. Port settings and commands are in Appendix B.

[TABLE]

**Logon notice,** word for word, on controllers, switches, firewalls, Windows hosts and server management ports:

"Eastline Generation Cooperative. Authorized users only. Activity on this system is monitored and recorded."

#### 4 Firewalls

Bay 6. Target Thu Mar 26. Work on FC-FW-A. It copies to FC-FW-B in about 30 seconds. Rules are in Appendix A.

[TABLE]

Ping between VLANs is dropped. That is normal and does not mean a cable is bad.

#### 5 Windows hosts

Bay 6. Target Fri Mar 27 to Mon Mar 30. Do FC-RLY-1 first, because the others report to it. Then FC-HIS-1, FC-HISR-1, FC-OPS-1, FC-OPS-2, FC-JMP-1. FC-EWS-1 had steps 5.1 to 5.3 in stage 2, so start it at 5.4.

[TABLE]

#### 6 Controllers

Bay 6. Target Tue Mar 31. Do 6.1 to 6.9 on one channel, then start again on the next: FC1-TC-B, FC1-TC-A, FC2-TC-B, FC2-TC-A. Nothing here copies from one channel to the other.

**CAUTION** Saving any page under Security restarts that channel. Units must be shut down. The one exception is Security \> Accounts.

[TABLE]

The second network port on each controller is not used on this job. Leave it empty.

#### 7 Panels and small devices

Bay 6. Target Wed Apr 1.

[TABLE]

#### 8 Lock OPC UA and check the whole system

Bay 6. Target Wed Apr 1. OPC UA goes last. Lock it before the clients have certificates and every screen goes dark.

[TABLE]

#### 9 Backup, port check and pack

Bay 6. Target Thu Apr 2 and Fri Apr 3. Back up first while rules 3 and 21 are still on.

[TABLE]

The sealed list, kit drive and Eastline drive travel with Otis, not in the cabinets.

#### 10 At site, before Hold A

Mon Apr 13 to Fri Apr 17. Cabinet setting, cable and power-up are in the install manual.

**WARNING** Both units are locked out from Apr 10. Put your own lock on. A firewall rule, a key in RUN or a dark panel is not a lockout.

[TABLE]

#### 11 Hold A and the Eastline drop

Mon Apr 20.

**HOLD POINT** **HOLD A.** Nothing of ours touches Eastline's network or an Eastline device until **Deepa Hollis** signs. She needs to see: the sign-off sheet walked device by device, the Hold A list at the end of Appendix E, and her decision on each of the ten exceptions.

[TABLE]

#### 12 Tie-ins

Tue Apr 21 to Fri Apr 24. One device at a time. Loop checks are in the install manual.

**WARNING** Once these are plugged in, our controllers can send the compressor a run request and dispatch can send a load setpoint. Before each one, confirm with the control room that the compressor and both units are locked out and people are clear.

**HOLD POINT** **Compressor modem.** Do not plug in the compressor PLC until you have looked in the compressor skid panel and the vendor's cell modem is gone. Eastline is to remove it by Apr 17. If it is still there, leave port 9 off, call Deepa, and go on with the CEMS and the RTU. Do not unplug it yourself.

[TABLE]

#### 13 Last lockdown and records

Fri Apr 24, after the last loop check, through the weekend. Has to be finished before Unit 1 fires.

**CAUTION** Never scan with a unit running or on turning gear. It can force a switchover or drop both channels. All port checks are finished before first fire on Apr 27. After that there are none, on either unit.

[TABLE]

**HOLD POINT** **HOLD B.** Unit 1 does not synchronize until **Deepa Hollis** has the nine records and signs. Allow list blocking has to be on first. Book her for first thing Mon Apr 27.

#### 14 Handover

Thu Apr 30. Both units are running. Give it the full day.

**CAUTION** Both units are on line. On the controllers open **Security \> Accounts and no other page under Security.** Any other save restarts the channel.

[TABLE]

**HOLD POINT** **HOLD C.** Nobody leaves until **Deepa Hollis and Otis Berry** both sign Appendix E. She needs to see our accounts gone from every device and the sealed list back in her hand.

#### If something stops working

**CAUTION** Never add an allow-everything rule, never delete rule 22, never turn off the allow list. Not for five minutes, not at 9 pm. Nobody can approve it.

1.  **Keep the unit safe first.** If the operator stations go dark, the skid panel still works. It talks to its own controllers without going through the firewall. Emergency stops and vibration trips are hardwired.

2.  **What did you change last?** Put that one setting back.

3.  **Look in Monitor \> Denied** on the firewall, with the time, source and destination. If it is there, compare it with Appendix A. On our list: a rule has a typing mistake, so fix that rule. Not on our list: it is not supposed to work. Go to "When somebody asks".

4.  **Nothing in Denied?** Then the firewall is not stopping it. Use the table below.

5.  **Still down after 30 minutes?** Leave it blocked and call. Priya Rogers for Corwith, Deepa Hollis for Eastline. Cell signal is poor, so use a landline if you can. To start a device over, load its last backup. Do not open it up.

| **You see**                                              | **Usual reason**                              | **Put it right**                                                                    |
|----------------------------------------------------------|-----------------------------------------------|-------------------------------------------------------------------------------------|
| BadSecurityPolicyRejected on a panel or operator station | Client is still set to None                   | Set the client to Basic256Sha256 Sign and Encrypt (5.11, 7.3)                       |
| BadSecurityChecksFailed                                  | Its certificate is in Rejected                | Security \> OPC UA \> Rejected on that channel. Check the name, move it to Trusted. |
| BadCertificateTimeInvalid                                | Clock is wrong on one end                     | Fix the time, then try again                                                        |
| Device dead after a swap, link light on                  | Switch port is locked to the old one          | clear port-security sticky interface N, then write memory                           |
| ToolLink finds no controllers                            | Discovery is off on purpose, or rule 3 is off | Type the address. Rule 3 on, with approval.                                         |
| Controller refuses a download                            | Key is in RUN                                 | PROG for the job, then RUN                                                          |
| No ToolLink at all and legacy is off                     | Secure was never tested                       | Go in by the SVC port and fix the certificate                                       |
| Ping fails between VLANs                                 | Firewall drops ping                           | Normal. Use Monitor \> Sessions and Monitor \> Denied.                              |
| Switch page will not open                                | You are not on FC-EWS-1                       | Manage from FC-EWS-1 only                                                           |
| Program will not start on a Windows host                 | Not on the allow list                         | Look in audit.csv, ask Deepa, add it. Leave the list on.                            |
| Logon refused after several tries                        | Locked out, 5 tries                           | Wait 30 minutes                                                                     |
| Remote support cannot get in                             | Key switch is off                             | Normal. It needs an Eastline work request and the control room.                     |

**Numbers to call.** Otis fills these in before the truck leaves.

| **Who**      | **For**                                      | **Phone** |
|--------------|----------------------------------------------|-----------|
| Priya Rogers | Anything in this guide that does not work    |           |
| Mei White    | Firmware, product settings                   |           |
| Logan Ryan   | Network list and drawing                     |           |
| Deepa Hollis | Any new device, port or rule. Exceptions.    |           |
| Control room | Remote access key, keys to cabinets, lockout |           |

#### When somebody asks

It happens every job. The answer is the same for everyone, including our own office.

| **They say**                                  | **You say**                                                          | **Then do**                                                                                                                                                                           |
|-----------------------------------------------|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "Can I plug my laptop in?"                    | "Not unless Eastline has it on form EGC-SEC-08. Deepa can tell you." | Spare ports are off and used ports are locked to their device. Nothing to undo. Tell Otis who asked.                                                                                  |
| "Can you open a port for us?"                 | "Not from here. It has to be on the network list first."             | Write down from, to, port and why. Otis sends it to Priya and Deepa. Deepa approves, Logan adds it to the list with a data flow number, then it becomes one rule. No number, no rule. |
| "Just turn on remote so the office can look." | "Eastline opens a work request and the control room turns the key."  | No hotspot, cell router, modem or remote-control program, on any machine.                                                                                                             |
| "I only need to charge my phone."             | "Wall outlet."                                                       | No phone goes in a USB port, for any reason.                                                                                                                                          |
| "The file is on this stick."                  | "We can only use our two registered drives."                         | Have them get the file to Otis. It goes on a registered drive, then through the lobby kiosk.                                                                                          |
| "What's the password?"                        | "Ask Deepa."                                                         | Nobody gets one from us. Not by phone, text or email.                                                                                                                                 |
| "Can you look at our PLC while you're here?"  | "That one is Eastline's. Ask Alejandra."                             | Do not log on to it.                                                                                                                                                                  |

#### Appendices

|     | **What it is**                           | **Used by**                            | **Page**                                                    |
|-----|------------------------------------------|----------------------------------------|-------------------------------------------------------------|
| A   | Firewall rules                           | Patrick, stage 4                       | [15](#appendix-a.-firewall-rules)                           |
| B   | Switch port settings, all four switches  | Patrick, stage 3                       | [18](#appendix-b.-switch-port-settings)                     |
| C   | What should still be open on each device | Patrick, stages 9 and 13. Deepa.       | [22](#appendix-c.-what-should-still-be-open-on-each-device) |
| D   | Exceptions to file with Eastline         | Otis files, Deepa decides              | [24](#appendix-d.-exceptions-to-file-with-eastline)         |
| E   | Sign-off sheet and Holds A, B, C         | Everyone who signs                     | [26](#appendix-e.-sign-off-sheet)                           |
| F   | Page for the electricians                | Bruce Pruitt. Hand him this page only. | [31](#appendix-f.-page-for-the-electricians)                |

#### Appendix A. Firewall rules

Key in on FC-FW-A in this order. First match wins. Log is ON for every rule. Anything in the "Comment" column is typed exactly as shown. Rules 3 and 21 are ON for bay 6 and for approved work only. As left they are OFF. Rule 22 always stays last. Rules 9 and 10 get the "Follow DI1" tick and are never turned on by hand.

[TABLE]

##### Flows that get no rule. They never pass through the firewall, so do not add one.

| **Flow**                                                                   | **Why there is no rule**                                            |
|----------------------------------------------------------------------------|---------------------------------------------------------------------|
| DF-04 panels to controllers; DF-06 controllers to vibration monitors       | Same VLAN (10 or 20)                                                |
| DF-05 controller A to B sync                                               | Direct fiber                                                        |
| DF-24 backup share on FC-HIS-1; DF-25 clock web page                       | Same VLAN (30)                                                      |
| DF-14 for hosts in VLAN 30; DF-15, DF-17, DF-18 for FC-JMP-1 and FC-HISR-1 | Same VLAN as the clock or the relay                                 |
| DF-14 and DF-15 for the firewalls themselves                               | Firewall's own traffic. Set under System \> Time and Log \> Remote. |

**For Deepa.** Every Eastline connection (rules 8, 9, 16, 17) ends in the DMZ, none in a control VLAN. The lamp and session log show when a vendor is on, the key cuts them off, and Detect on rules 9 and 10 watches the traffic. Rules 3 and 21 start at FC-EWS-1, where a remote session ends. They are off unless work is approved, and can be set to Detect too if you want it.

#### Appendix B. Switch port settings

##### B.1 All four switches

- **Device ports** are locked to the one device plugged in. A stranger is blocked and logged, and the port stays on (restrict, never shutdown).

- **Not locked:** trunks, and FC-SW-4 ports 21, 22 and 23 (Eastline drop and firewall outsides).

- **Trunks** carry only the VLANs listed. Native VLAN is 998, which has nothing on it.

- **Unused ports** are in VLAN 999 and shut. VLAN 999 is not on any trunk. Nothing is left in VLAN 1.

- **FC-SW-4 ports 9, 10, 11 and 21** are set up in bay 6 but stay shut until after Hold A.

- The port numbers come from NL-26-0417 Rev 2. SW-1 and SW-2 ports 5, SW-3 port 8 and SW-4 port 6 are borrowed for your laptop (B.2), so the command blocks skip them.

- **VLAN names:** 10 U1-CTRL, 20 U2-CTRL, 30 SUPV, 40 DMZ, 50 BOP, 90 MGMT, 99 EGC-XFER, 998 NATIVE, 999 PARK. In the command blocks, read down the left side first.

| **Setting**          | **FC-SW-1**      | **FC-SW-2**      | **FC-SW-3**                      | **FC-SW-4**                          |
|----------------------|------------------|------------------|----------------------------------|--------------------------------------|
| **Address, VLAN 90** | 10.62.90.11      | 10.62.90.12      | 10.62.90.13                      | 10.62.90.14                          |
| **Gateway**          | 10.62.90.1       | 10.62.90.1       | 10.62.90.1                       | 10.62.90.1                           |
| **VLANs made**       | 10, 90, 998, 999 | 20, 90, 998, 999 | 10, 20, 30, 40, 50, 90, 998, 999 | 10, 20, 30, 40, 50, 90, 99, 998, 999 |

| **Service**                                  | **As left on all four**                                |
|----------------------------------------------|--------------------------------------------------------|
| HTTPS 443, SSH 22                            | On, from 10.62.30.15 (FC-EWS-1) only                   |
| SNMPv3, udp 161                              | On, read-only, SHA-256 with AES-256. Used by FC-HIS-1. |
| HTTP, Telnet, SNMP v1/v2c, DHCP server, LLDP | Off                                                    |
| Time / logs                                  | 10.62.30.5, UTC / 10.62.40.30, tcp 6514, TLS           |

The port sheet shows the port commands. The vlan and no shutdown lines follow the same usual style. Try them on FC-SW-3 first, and if one is refused, make that setting on the web page.

##### B.2 Temporary test ports

For setting up the switch (VLAN 90) and for the port check. One VLAN at a time. Closed and parked before the truck leaves, and again after step 13.3. Once step 4.11 is done, type the commands from FC-EWS-1.

[TABLE]

These laptop addresses are not on the network list. Nothing in Rev 2 uses them. Example for FC-SW-1, VLAN 10:

[TABLE]

After closing, show interfaces status has to show the port disabled in VLAN 999.

##### B.3 FC-SW-1, Unit 1 control panel

| **Port** | **Connected to**        | **Mode** | **VLAN** | **Locked** | **State** |
|----------|-------------------------|----------|----------|------------|-----------|
| 1        | FC1-TC-A                | access   | 10       | Yes        | On        |
| 2        | FC1-TC-B                | access   | 10       | Yes        | On        |
| 3        | FC1-PNL                 | access   | 10       | Yes        | On        |
| 4        | FC1-VIB                 | access   | 10       | Yes        | On        |
| 5 to 24  | Nothing                 | access   | 999      | No         | **Shut**  |
| 25       | FC-SW-3 port 25 (fiber) | trunk    | 10, 90   | No         | On        |
| 26 to 28 | Nothing                 | access   | 999      | No         | **Shut**  |

[TABLE]

##### B.4 FC-SW-2, Unit 2 control panel

| **Port** | **Connected to**        | **Mode** | **VLAN** | **Locked** | **State** |
|----------|-------------------------|----------|----------|------------|-----------|
| 1        | FC2-TC-A                | access   | 20       | Yes        | On        |
| 2        | FC2-TC-B                | access   | 20       | Yes        | On        |
| 3        | FC2-PNL                 | access   | 20       | Yes        | On        |
| 4        | FC2-VIB                 | access   | 20       | Yes        | On        |
| 5 to 24  | Nothing                 | access   | 999      | No         | **Shut**  |
| 25       | FC-SW-3 port 26 (fiber) | trunk    | 20, 90   | No         | On        |
| 26 to 28 | Nothing                 | access   | 999      | No         | **Shut**  |

[TABLE]

##### B.5 FC-SW-3, control room rack 1

| **Port** | **Connected to**        | **Mode** | **VLAN**               | **Locked** | **State** |
|----------|-------------------------|----------|------------------------|------------|-----------|
| 1        | FC-OPS-1                | access   | 30                     | Yes        | On        |
| 2        | FC-OPS-2                | access   | 30                     | Yes        | On        |
| 3        | FC-EWS-1                | access   | 30                     | Yes        | On        |
| 4        | FC-HIS-1                | access   | 30                     | Yes        | On        |
| 5        | FC-CLK-1                | access   | 30                     | Yes        | On        |
| 6        | FC-HIS-1-BMC            | access   | 90                     | Yes        | On        |
| 7        | FC-UPS-1                | access   | 90                     | Yes        | On        |
| 8 to 23  | Nothing                 | access   | 999                    | No         | **Shut**  |
| 24       | FC-FW-A inside          | trunk    | 10, 20, 30, 40, 50, 90 | No         | On        |
| 25       | FC-SW-1 port 25 (fiber) | trunk    | 10, 90                 | No         | On        |
| 26       | FC-SW-2 port 25 (fiber) | trunk    | 20, 90                 | No         | On        |
| 27       | FC-SW-4 port 25 (fiber) | trunk    | 10, 20, 30, 40, 50, 90 | No         | On        |
| 28       | Nothing                 | access   | 999                    | No         | **Shut**  |

[TABLE]

##### B.6 FC-SW-4, control room rack 2

| **Port** | **Connected to**             | **Mode** | **VLAN**               | **Locked** | **State**         |
|----------|------------------------------|----------|------------------------|------------|-------------------|
| 1        | FC-JMP-1                     | access   | 40                     | Yes        | On                |
| 2        | FC-HISR-1                    | access   | 40                     | Yes        | On                |
| 3        | FC-RLY-1                     | access   | 40                     | Yes        | On                |
| 4        | FC-HISR-1-BMC                | access   | 90                     | Yes        | On                |
| 5        | FC-UPS-2                     | access   | 90                     | Yes        | On                |
| 6 to 8   | Nothing                      | access   | 999                    | No         | **Shut**          |
| 9        | FC-FGC-1 (Eastline)          | access   | 50                     | Yes        | Shut until Hold A |
| 10       | FC-CEMS-1 (Eastline)         | access   | 50                     | Yes        | Shut until Hold A |
| 11       | FC-RTU-1 (Eastline)          | access   | 50                     | Yes        | Shut until Hold A |
| 12 to 20 | Nothing                      | access   | 999                    | No         | **Shut**          |
| 21       | Eastline plant firewall drop | access   | 99                     | No         | Shut until Hold A |
| 22       | FC-FW-A outside              | access   | 99                     | No         | On                |
| 23       | FC-FW-B outside              | access   | 99                     | No         | On                |
| 24       | FC-FW-B inside               | trunk    | 10, 20, 30, 40, 50, 90 | No         | On                |
| 25       | FC-SW-3 port 27 (fiber)      | trunk    | 10, 20, 30, 40, 50, 90 | No         | On                |
| 26 to 28 | Nothing                      | access   | 999                    | No         | **Shut**          |

[TABLE]

#### Appendix C. What should still be open on each device

This is the finished state. Anything open that is not listed here is a fail: turn it off, or call Priya. "Off" ports are the ones that came on from the factory, so look for those first.

[TABLE]

##### How to run the check

**CAUTION** Both units shut down, and not on turning gear. One address at a time. Never both channels of a pair together. Never scan FC-FGC-1, FC-CEMS-1 or FC-RTU-1.

1.  Open the test port in the same VLAN as the target (B.2). Set the laptop address.

2.  nmap -sT -p 1-65535 --max-rate 200 -oN FC1-TC-A-tcp.txt 10.62.10.11

3.  nmap -sU -p 67,69,123,161,514,623,5353 --max-rate 50 -oN FC1-TC-A-udp.txt 10.62.10.11

4.  Compare with the table and save both files for the records. Change the name and address for each device.

5.  Firewall, all sides: from VLANs 10, 20, 30, 40, 50 and 99 run nmap -sT -p 22,80,443 10.62.x.1 (10.62.99.1 from VLAN 99). Nothing should be open. Do the same for 10.62.90.1 from VLAN 90.

6.  Close the test port.

**Reading it.** UDP "open\|filtered" means no answer came back. It is not a fail. "Open" on a UDP port that is not in the table is. On the switches, 443 and 22 may show closed or filtered from your laptop, because only FC-EWS-1 is let in. Check those two from FC-EWS-1.

#### Appendix D. Exceptions to file with Eastline

**For Deepa Hollis.** Ten lines, one per device per clause, for form EGC-SEC-12. Each is a limit of the product, not something we chose to skip. Please approve or refuse each one by **Hold A, Mon Apr 20, 2026**. If you expect to refuse one, please tell Otis before the truck leaves on Wed Apr 8, while the device is still in our shop. A refused device stays unplugged until you and Priya Rogers agree what replaces it. Otis sends the form by Fri Apr 3. The last day allowed is Mon Apr 13.

[TABLE]

##### Checked, and no exception needed

| **Item**                                                        | **Why it meets the document**                                                                       |
|-----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Panel PINs                                                      | Clause 3.3 leaves skid panel PINs out. 8 digits, not repeated or counting.                          |
| fieldsvc on the controllers                                     | Cannot be deleted. Clause 3.2 allows disabling. Password is changed as well.                        |
| Single accounts on panels, vibration monitors, clock            | Clauses 3.2 and 3.4: passwords changed. These devices do not support named accounts.                |
| Vibration monitors have no HTTPS and no NTP                     | Web page is off and setup is by direct cable (4.3). Time comes from the controller each hour (6.3). |
| Modbus TCP and DNP3 in clear text                               | Accepted between listed end points (4.3).                                                           |
| No logon notice on panels, vibration monitors, clock, UPS cards | Clause 3.11 asks for it where the device can.                                                       |
| Operator stations do not lock the screen or lock out fcoper     | Exempt (3.5, 3.6).                                                                                  |
| FC-SW-4 ports 21 to 23 and all trunks not locked to a device    | Exempt (4.2).                                                                                       |
| FC-FGC-1, FC-CEMS-1, FC-RTU-1                                   | Eastline's devices. Eastline files its own (1.3).                                                   |

#### Appendix E. Sign-off sheet

In walking order. Initials and date in each box. **Bay 6:** before the truck leaves. **Site:** after power-up, before Hold A. **Eastline:** Deepa, at Hold A. **Cleared:** cw-oberry and cw-pfuller are gone from it, at Hold C. Write what you found if it differs.

[TABLE]

##### Tie-ins, after Hold A

[TABLE]

##### HOLD A. Before anything touches Eastline's network or devices. Mon Apr 20.

| ☐   | **Deepa checks**                                                                                                                                          | **EGC-OT-SEC-004** |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| ☐   | Every row above has Bay 6, Site and Eastline initials. Unused services off, radios off, factory accounts gone.                                            | 3.1 to 3.6, 3.11   |
| ☐   | Sealed list is with Otis. No passwords on labels, screens or paper.                                                                                       | 3.7                |
| ☐   | BitLocker on FC-EWS-1 and FC-JMP-1. Recovery keys given to Eastline.                                                                                      | 3.9                |
| ☐   | Endpoint agent on all seven Windows hosts. Allow list in audit mode. Blocking comes before Hold B.                                                        | 3.10               |
| ☐   | 22 firewall rules, deny-all last. Unused switch ports shut. FC-SW-4 ports 9, 10, 11 and 21 still shut.                                                    | 4.1 to 4.3         |
| ☐   | REMOTE ACCESS key switch closes DI1 on both firewalls, lamp follows, key is OFF. Detect on rules 9 and 10. No modem, hotspot, VPN client or cloud portal. | 4.4 to 4.6         |
| ☐   | EGC-SEC-08 covers both laptops and both USB drives. Patches and definitions in date.                                                                      | 5.1 to 5.3         |
| ☐   | All 26 devices log to FC-RLY-1 and agree on UTC. Cabinets locked, six port locks on.                                                                      | 6.1 to 6.4         |

… (the rest is in the original file)
