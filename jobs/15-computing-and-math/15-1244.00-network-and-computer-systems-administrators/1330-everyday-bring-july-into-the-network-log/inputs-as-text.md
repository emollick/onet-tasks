# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT\_notebook\_July\_2026.docx

[Open the file](inputs/IT_notebook_July_2026.docx) · Word document, 38 KB

#### IT notebook, July 2026

Shared page. Initial your lines. DL Deepa, CW Caleb.

###### Wed 7/1

- **CW:** Ruben's handheld not scanning. Dirty lens. Fine now.

###### Thu 7/2

- **CW:** AP-06 off in Cooler A, Ruben radioed a bit after 3. Water in the jack again, it's running down the cable. Cut back about 6 in, new shielded end, made a proper drip loop, grease and new boot. Back around 4. Parts from the drawer.

###### Sun 7/5

- **CW:** Storm. Lights blinked once about quarter to 10. MDF and dock rode through on UPS. Mezz went dark, UPS-03 dropped the load and sat there with its output off. Drove in. Held the power button, it came up on mains with the red battery light. SW-04, both cooler APs and the temp gateway came back. Logger had filled in the gap when I checked. Told Deepa batteries.

###### Mon 7/6

- **DL:** Ordered an RBC132 for UPS-03 from Kinzie. Put the bracket for AP-07 and a bag of shielded ends for the drawer on the same order.

###### Tue 7/7

- **DL:** Fiber down since before 5. LTE took over by itself, orders and phones fine. Opened a ticket with Lakeshore. Back a little after 9 and it fell back to fiber by itself. Waiting on their write-up.

###### Thu 7/9

- **DL:** Kinzie box in. Swapped the UPS-03 battery hot, nothing dropped. Reset the battery date on the card. Old pack goes back to Kinzie for recycling.

###### Fri 7/10

- **CW:** AP-04 in and out all night at door 6, 5 times. Found the D-12 cable crushed behind the bumper, looks like a forklift. Moved the AP to spare drop D-19 (Gi1/0/19) a little after 5 and it's held since. D-12 needs a new pull, too high for me. Deepa calling Wentworth.

- **DL:** UPS self-tests, all three pass. Est. runtime 38 / 27 / 34 min (03 is on the new pack).

###### Sat 7/11, window

- **DL:** Configs saved first, 6 of 6, in netcfg. FW-01 7.4.9 to 7.4.11. SW-01 17.12.4 to 17.12.5. VPN, VLANs and policies checked, APs all back before 18:00. That does the half-year firmware round. SW-02, 03 and 04 stay on 17.12.4 until August.

###### Mon 7/13

- **DL:** SW-02 Gi1/0/31 moved from VLAN 20 to VLAN 40 (scales and labels) for Jason's new pallet label printer. Port description updated.

- **DL:** Jason's laptop docking station, new driver.

###### Tue 7/14 into Wed 7/15

- **CW:** Dock lost everything about 11:20 pm. SW-03 boot looping. Pulled it, tried the outlet and another power supply, same. Put SPR-01 in its place, loaded last config from netcfg, same ports. Dock back about quarter to 2. Ruben ran paper tickets in between.

- **DL:** Case opened on SW-03 through Kinzie. Wanda says they'll RMA it.

###### Thu 7/16

- **CW:** Temp gateway offline this morning. Cleaning crew had unplugged it for the floor machine. Plugged back in, cord zip-tied, told the crew.

###### Fri 7/17

- **CW:** Brian from Wentworth here for the AP-04 cable. AP was off the wall while he ran it. New cable is D-12A, back on Gi1/0/5, D-19 free again and port shut. Paperwork scanned to the folder.

###### Sat 7/18, window

- **DL:** LTE failover test. Pulled the fiber, LTE took over in 35 sec, VPN re-formed, plugged back in. Pass.

- **DL:** July Windows updates on SRV-01 host and VMs, one reboot. Order entry checked.

###### Mon 7/20

- **DL:** New SW-03 arrived from Cisco. Came with 17.09.05, put it on 17.12.4 on the bench so it matches. Holding it for Saturday.

###### Tue 7/21

- **DL:** NAS bay 3 drive failed over the weekend. Array degraded but up, backups kept running. Pulled it, SPR-03 in, rebuild started. Old drive in the locked drawer for the next shred run.

###### Wed 7/22

- **DL:** NAS rebuild finished overnight, healthy.

- **CW:** Cleaned filters and fans, dock and mezz IDF. Lots of onion skin.

- **CW:** New bracket up for AP-07 in Cooler B, zip ties gone. Had to unplug it twice.

###### Thu 7/23

- **DL:** Restore test off the NAS. July price sheets and one VM disk, both opened fine.

###### Sat 7/25, window

- **DL:** RMA'd SW-03 in, config loaded, saved a fresh copy after. SPR-01 wiped and back on the shelf.

- **DL:** Old SW-03 boxed, return label on.

###### Mon 7/27

- **DL:** FedEx picked up the old SW-03.

###### Wed 7/29

- **CW:** Yard AP dead after the rain, about 1. Port shows a power fault. Too wet for the ladder, tomorrow.

###### Thu 7/30

- **CW:** AP-09 had water inside the case. Put up SPR-02, new gasket and boot, Deepa adopted it and set it to 6.6.77 like the rest. Up before 9. Old one on the e-waste shelf.

###### Fri 7/31

- **CW:** Ripening rooms dropped about 8:15 pm. Breaker 12 in panel R tripped, somebody had a floor heater on it. Unplugged the heater, reset the breaker, SW-05 came back with everything on it. Circuit's overloaded, shouldn't share. Earl Stone (building electrician) is coming 8/6 to give the switch its own.

- **DL:** Never got to the quarterly AP check in the coolers and yard. Set for Sat 8/8.

## Kinzie\_RMA\_SW-03\_2026-07-16.eml

[Open the file](inputs/Kinzie_RMA_SW-03_2026-07-16.eml) · email, 1 KB

```
From: Wanda Torres <wtorres@kinzienetworksupply.com>
To: Deepa Lindqvist <deepa@throopproduce.com>
Date: Thu, 16 Jul 2026 11:47:33 -0500
Subject: RMA approved: C9200L-24P-4X-E, serial JAE26512C7K

Hi Deepa,

Good news, Cisco approved it. Details for your records:

Cisco case:          SR 699482117
RMA:                 803114962
Failed unit:         C9200L-24P-4X-E, serial JAE26512C7K
Replacement unit:    C9200L-24P-4X-E, serial JAE29180KQ4
Fault accepted as:   Boot loop, stack_mgr process crash, not recovered by power supply swap
Charge:              None, covered under your support contract
Delivery:            Monday 07/20, FedEx, signature needed

Your support contract carries over to the new serial with the same end date, 02/24/2028.

Cisco wants the failed unit back by 07/30. The prepaid label is in the box with the new one. FedEx return tracking is 7745 1902 6638.

Let me know when it's in and I'll close my side.

Wanda Torres
Kinzie Network Supply
773-555-0118
```

## Kinzie\_invoice\_49630.pdf

[Open the file](inputs/Kinzie_invoice_49630.pdf) · PDF, 3 KB

```
Kinzie Network Supply
1420 W. Kinzie St., Chicago, IL 60642 | 773-555-0118
Invoice
49630
Invoice date
07/08/2026
Order date
07/06/2026
Customer PO
26-0188
Bill and ship to
Throop Street Produce Co., 2535 S. Throop St., Chicago, IL 60608, attn. Deepa Lindqvist
Terms
Net 30
Shipped
07/08/2026, UPS Ground, 1 carton
Ln
Item
Description
Qty
Unit
Amount
1
APCRBC132
APC replacement battery cartridge no. 132, for
SMT1000RM2U. Customer note: UPS-03
1
219.00
219.00
2
U6-PRO-MNT
Metal wall bracket for U6-Pro. Customer note: AP-07
1
24.00
24.00
3
C6A-STP-50
RJ45 plug, shielded, Cat6/6A, bag of 50. Customer note:
stock
1
38.50
38.50
Subtotal
281.50
Freight
14.95
Sales tax
28.85
Total due
$325.30
Spent battery cartridges can be returned to our counter for recycling at no charge. Returns within 30 days with this
invoice number.
```

## LMF\_outage\_report\_2026-07-09.eml

[Open the file](inputs/LMF_outage_report_2026-07-09.eml) · email, 1 KB

```
From: Austin Reed <austin.reed@lakeshoremetrofiber.com>
To: Deepa Lindqvist <deepa@throopproduce.com>
Cc: NOC <noc@lakeshoremetrofiber.com>
Date: Thu, 09 Jul 2026 15:22:10 -0500
Subject: Ticket LMF-2607-04418: reason for outage, circuit 60/LXGS/204417

Hi Deepa,

Here is the write-up you asked for.

Customer:         Throop Street Produce Co., 2535 S. Throop St.
Circuit:          60/LXGS/204417 (200/200 Mbps)
Our ticket:       LMF-2607-04418
Alarm received:   07/07/2026 04:41 CT
Your call logged: 07/07/2026 05:02 CT
Restored:         07/07/2026 09:06 CT
Ticket closed:    07/07/2026 10:30 CT

Cause: A water main contractor cut our 48-count cable near Cermak and Ashland. Eleven customers were affected.

Repair: Our crew pulled slack from the next vault, put in a new splice case and spliced your pair at 09:02. Light levels are back to where they were at turn-up.

You will see a one-day service credit of $21.60 on the August invoice.

One more thing while I have you. We have maintenance on your hub on Thursday 07/23 between 02:00 and 04:00 CT. Expect one short drop of under 10 minutes. No action needed on your side.

Austin Reed
Network Operations, Lakeshore Metro Fiber
312-555-0144
```

## Network\_Log\_2026.xlsx

[Open the file](inputs/Network_Log_2026.xlsx) · Excel workbook, 28 KB

**Sheet: How we log**

| Network log 2026: how we log |   |
|---|---|
| General | All times are Chicago time, 24 hour. The monitor export is already local. The syslog box stamps in UTC. |
|   | Months close at midnight local. A row belongs to the month it started in. |
|   | Numbers run straight through the year, oldest first: E26-nnn for Events, M26-nnn for Maintenance. |
|   | Helpdesk work (passwords, handhelds, PCs, printers) does not go in this book. |
| Events | One row per incident, not per alert. Anything down 5 minutes or more gets a row, planned or not. |
|   | Under 5 minutes gets no row, unless the same device drops 3 or more times in a day. Then it is one row: start = first drop, end = last recovery, Min down = the down minutes added up (typed over the formula). |
|   | If one fault takes out several devices, the row goes under the one nearest the core and the rest go in Also affected. Start, end and minutes are that device's own. |
|   | Start and end come from our monitor, not from the vendor or from memory. Vendor ticket number goes in Ref. |
|   | Planned = Y if we scheduled it. Our window is Saturday 16:00 to 22:00, other times by arrangement. |
|   | Sev 1 = whole building off the network or off the internet. Sev 2 = one area, or something everyone shares (server, NAS, the fiber even if LTE carried it). Sev 3 = one device. Planned rows get a Sev too. |
|   | Status stays Open until whatever caused it is dealt with. |
| Maintenance | Repair, Replace, Upgrade, Config: one row per asset per date. PM rounds: one row per round, list the assets and the P number. |
|   | A restart, reset or plugging something back in is not maintenance. It lives in the Events row. |
|   | A fault that caused no downtime goes here only. |
|   | Cost = what we paid outside for that job, before tax and freight. Our own time and drawer stock = 0. Things bought for the drawer are not logged. |
|   | Give the Event number where there is one, and put the Maintenance number on the Events row. |
|   | When a job finishes something left Open, log the new work as its own row, then set the old row to Closed with the date. |
| Register | Shows what is in place today. The ID belongs to the spot, the serial belongs to the box. Swap the box: change serial, in-service date and firmware on the same row. |
|   | Old boxes and drives go on Retired. Batteries and cables do not. |
|   | When a spare is used for good, take its SPR row off. If it was only on loan, leave it and make a note. |
| PM schedule | Update Last done when a round is done. Next due works itself out. If a round is missed, leave Last done alone and say so in Notes. |
| Month summary | Copy the formulas down to the new month once the rows are in. |
| Initials | DL = Deepa Lindqvist, CW = Caleb West. Contractors by name and company. |

**Sheet: Events**

| Events: outages and planned downtime, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Asset | Start | End | Min down | Planned (Y/N) | Sev | Also affected | What happened | Cause | Fix | Ref / ticket | Maint. No. | Status |
| E26-001 | FW-01 | 2026-01-10 17:04 | 2026-01-10 17:10 | 6 | Y | 1 | WAN-1, LTE-01 | Internet off for firewall reboot | FortiOS upgrade | Came back clean, VPN and policies checked |   | M26-002 | Closed |
| E26-002 | SW-01 | 2026-01-10 17:36 | 2026-01-10 17:47 | 11 | Y | 1 | Everything behind the core | Whole LAN off for core reload | IOS XE upgrade | All uplinks and APs back by 17:51 |   | M26-003 | Closed |
| E26-003 | AP-09 | 2026-01-14 02:40 | 2026-01-14 08:15 | 335 | N | 3 |   | Yard AP down overnight | Ice in the weather boot, connector shorted | New end and boot |   | M26-005 | Closed |
| E26-004 | WAN-1 | 2026-01-17 16:15 | 2026-01-17 16:25 | 10 | Y | 2 |   | Fiber pulled for quarterly failover test | LTE failover test | LTE took over in under a minute, plugged fiber back in |   | M26-006 | Closed |
| E26-005 | SRV-01 | 2026-01-17 16:45 | 2026-01-17 17:04 | 19 | Y | 2 |   | Server reboot | Monthly patching | VMs up, order entry checked |   | M26-007 | Closed |
| E26-006 | WAN-1 | 2026-02-03 11:08 | 2026-02-03 12:10 | 62 | N | 2 |   | Fiber circuit down, LTE carried the building | Carrier line card failure at their hub | Carrier replaced card | LMF-2602-01187 |   | Closed |
| E26-007 | AP-05 | 2026-02-12 00:32 | 2026-02-12 04:19 | 13 | N | 3 |   | Dropped 4 times on the night shift | Bad patch cord at the dock IDF | New patch cord |   | M26-012 | Closed |
| E26-008 | SRV-01 | 2026-02-21 16:40 | 2026-02-21 16:57 | 17 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-015 | Closed |
| E26-009 | AP-02 | 2026-03-05 09:20 | 2026-03-05 15:42 | 382 | N | 3 |   | Front office AP dead, no PoE draw | Radio board failed | Replaced with new U6-Pro |   | M26-017 | Closed |
| E26-010 | SRV-01 | 2026-03-21 16:42 | 2026-03-21 17:01 | 19 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-021 | Closed |
| E26-011 | SW-05 | 2026-03-24 06:10 | 2026-03-24 06:38 | 28 | N | 2 | AP-08, RRC-01 | Ripening rooms offline | Plug knocked out by a pallet jack | Plugged back in, cord rerouted behind the post |   |   | Closed |
| E26-012 | TGW-01 | 2026-04-08 04:55 | 2026-04-08 05:49 | 54 | N | 3 |   | Temp gateway stopped answering | Gateway hung | Power cycled, readings backfilled |   |   | Closed |
| E26-013 | WAN-1 | 2026-04-18 16:18 | 2026-04-18 16:30 | 12 | Y | 2 |   | Fiber pulled for quarterly failover test | LTE failover test | LTE took over, plugged fiber back in |   | M26-025 | Closed |
| E26-014 | SRV-01 | 2026-04-18 16:50 | 2026-04-18 17:08 | 18 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-026 | Closed |
| E26-015 | AP-03 | 2026-05-06 22:48 | 2026-05-06 23:51 | 63 | N | 3 |   | Dock door 2 AP down | Water in the jack after washdown | New shielded end, boot added |   | M26-030 | Closed |
| E26-016 | SRV-01 | 2026-05-16 16:41 | 2026-05-16 16:58 | 17 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-033 | Closed |
| E26-017 | WAN-1 | 2026-05-21 03:14 | 2026-05-21 03:49 | 35 | N | 2 |   | Fiber circuit down, LTE carried the building | Carrier maintenance ran past its window | Came back by itself | LMF-2605-03302 |   | Closed |
| E26-018 | SW-04 | 2026-06-04 01:25 | 2026-06-04 02:02 | 37 | N | 2 | AP-06, AP-07, TGW-01, UPS-03 | Mezz IDF cut off from the core | Fiber jumper to SW-01 pinched in the rack door | New LC jumper, moved to the side channel |   | M26-036 | Closed |
| E26-019 | AP-07 | 2026-06-17 05:22 | 2026-06-17 06:10 | 48 | N | 3 |   | AP fell off the wall and pulled its cable out | Mounting bracket cracked | Zip-tied to the unistrut and plugged back in |   | M26-039 | Closed |
| E26-020 | SRV-01 | 2026-06-20 16:39 | 2026-06-20 16:56 | 17 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-040 | Closed |

**Sheet: Maintenance**

| Maintenance and repair, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Date | Asset(s) | Type | Work done | Done by | Parts / serials | Vendor and ref | Cost | Event No. | Status | Closed |
| M26-001 | 2026-01-09 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 40/28/33 min | DL |   |   | 0 |   | Closed | 2026-01-09 |
| M26-002 | 2026-01-10 | FW-01 | Upgrade | FortiOS 7.4.8 to 7.4.9. Config saved first. (P-08) | DL |   |   | 0 | E26-001 | Closed | 2026-01-10 |
| M26-003 | 2026-01-10 | SW-01 | Upgrade | IOS XE 17.12.3 to 17.12.4. Config saved first. (P-08) | DL |   |   | 0 | E26-002 | Closed | 2026-01-10 |
| M26-004 | 2026-01-10 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-01-10 |
| M26-005 | 2026-01-14 | AP-09 | Repair | Cut back iced connector, new shielded end and weather boot | CW | Stock |   | 0 | E26-003 | Closed | 2026-01-14 |
| M26-006 | 2026-01-17 | LTE-01, FW-01 | PM | P-05 failover test. Pass, 40 sec to LTE, VPN re-formed | DL |   |   | 0 | E26-004 | Closed | 2026-01-17 |
| M26-007 | 2026-01-17 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-005 | Closed | 2026-01-17 |
| M26-008 | 2026-01-20 | AP-06, AP-07, AP-09 | PM | P-07 cooler and yard AP check. Boots, mounts and seals OK | CW |   |   | 0 |   | Closed | 2026-01-20 |
| M26-009 | 2026-01-21 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-01-21 |
| M26-010 | 2026-01-22 | NAS-01 | PM | P-06 restore test. AR folder and one VM file restored, opened OK | DL |   |   | 0 |   | Closed | 2026-01-22 |
| M26-011 | 2026-02-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 40/28/32 min | CW |   |   | 0 |   | Closed | 2026-02-10 |
| M26-012 | 2026-02-12 | AP-05 | Repair | Replaced patch cord, dock IDF panel to SW-03 Gi1/0/6 | CW | Stock |   | 0 | E26-007 | Closed | 2026-02-12 |
| M26-013 | 2026-02-14 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-02-14 |
| M26-014 | 2026-02-18 | SW-02 | Config | Gi1/0/14 moved to VLAN 20 (office) for new AR desk | DL |   |   | 0 |   | Closed | 2026-02-18 |
| M26-015 | 2026-02-21 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-008 | Closed | 2026-02-21 |
| M26-016 | 2026-02-24 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-02-24 |
| M26-017 | 2026-03-05 | AP-02 | Replace | Failed AP out, new U6-Pro in, adopted and set to fw 6.6.77 | DL | Out 28704E1A77C2, in 28704E9D31B4 | Kinzie Network Supply inv 48812 | 159 | E26-009 | Closed | 2026-03-05 |
| M26-018 | 2026-03-10 | NVR-01 | Repair | Bay 2 drive throwing SMART errors, replaced. No recording lost | DL | Out ZR50H8TX, in ZR52C1KV | Kinzie Network Supply inv 48871 | 208 |   | Closed | 2026-03-10 |
| M26-019 | 2026-03-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 39/28/32 min | DL |   |   | 0 |   | Closed | 2026-03-10 |
| M26-020 | 2026-03-14 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-03-14 |
| M26-021 | 2026-03-21 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-010 | Closed | 2026-03-21 |
| M26-022 | 2026-03-25 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-03-25 |
| M26-023 | 2026-04-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 39/27/31 min | CW |   |   | 0 |   | Closed | 2026-04-10 |
| M26-024 | 2026-04-11 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-04-11 |
| M26-025 | 2026-04-18 | LTE-01, FW-01 | PM | P-05 failover test. Pass, 35 sec to LTE | DL |   |   | 0 | E26-013 | Closed | 2026-04-18 |
| M26-026 | 2026-04-18 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-014 | Closed | 2026-04-18 |
| M26-027 | 2026-04-20 | AP-06, AP-07, AP-09 | PM | P-07 cooler and yard AP check. AP-06 boot reseated, others OK | CW |   |   | 0 |   | Closed | 2026-04-20 |
| M26-028 | 2026-04-22 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-04-22 |
| M26-029 | 2026-04-23 | NAS-01 | PM | P-06 restore test. Pricing share and order-entry DB restored OK | DL |   |   | 0 |   | Closed | 2026-04-23 |
| M26-030 | 2026-05-06 | AP-03 | Repair | New shielded end, strain relief and boot | CW | Stock |   | 0 | E26-015 | Closed | 2026-05-06 |
| M26-031 | 2026-05-09 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-05-09 |
| M26-032 | 2026-05-11 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 39/27/31 min | DL |   |   | 0 |   | Closed | 2026-05-11 |
| M26-033 | 2026-05-16 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-016 | Closed | 2026-05-16 |
| M26-034 | 2026-05-19 | SW-03 | Config | Spare dock drop D-19 tested and patched to Gi1/0/19, left shut | CW |   |   | 0 |   | Closed | 2026-05-19 |
| M26-035 | 2026-05-26 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-05-26 |
| M26-036 | 2026-06-04 | SW-04 | Repair | Replaced LC-LC jumper on uplink Te1/1/1 | CW | Stock |   | 0 | E26-018 | Closed | 2026-06-04 |
| M26-037 | 2026-06-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 38/27/30 min | CW |   |   | 0 |   | Closed | 2026-06-10 |
| M26-038 | 2026-06-13 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-06-13 |
| M26-039 | 2026-06-17 | AP-07 | Repair | Bracket cracked. Zip-tied for now, new bracket to be ordered | CW |   |   | 0 | E26-019 | Open |   |
| M26-040 | 2026-06-20 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-020 | Closed | 2026-06-20 |
| M26-041 | 2026-06-24 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-06-24 |

**Sheet: Register**

| Equipment register: what is in place now |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ID | What / where | Make and model | Serial (APs: MAC) | Mgmt IP | Firmware | In service | Support ends | Connects to | Battery date | Notes |
| FW-01 | Firewall, MDF | Fortinet FortiGate 80F | FGT80FTK22031847 | 10.24.1.1 | 7.4.9 | 2023-02-18 | 2027-02-17 | SW-01 Gi1/0/1, wan1 fiber, wan2 LTE |   | On UPS-01 |
| WAN-1 | Fiber internet, MDF wall | Lakeshore Metro Fiber 200/200 | Ckt 60/LXGS/204417 | 203.0.113.41 |   | 2023-02-18 |   | FW-01 wan1 |   | Carrier NOC 312-555-0144 |
| LTE-01 | Backup internet, MDF | Cradlepoint E300 | WA231900417729 | 10.24.1.9 | 7.24.40 | 2023-06-03 | 2028-06-02 | FW-01 wan2 |   | On UPS-01 |
| SW-01 | Core switch, MDF | Cisco C9200L-24T-4X-E | JAE26480T5M | 10.24.1.2 | 17.12.4 | 2023-02-18 | 2028-02-17 | Core |   | On UPS-01 |
| SW-02 | Office switch, MDF | Cisco C9200L-48P-4X-E | JAE26480T91 | 10.24.1.3 | 17.12.4 | 2023-02-18 | 2028-02-17 | SW-01 Te1/1/1 |   | On UPS-01 |
| SW-03 | Dock switch, dock IDF | Cisco C9200L-24P-4X-E | JAE26512C7K | 10.24.1.4 | 17.12.4 | 2023-02-25 | 2028-02-24 | SW-01 Te1/1/2 |   | On UPS-02 |
| SW-04 | Cooler switch, mezz IDF | Cisco C9200L-24P-4X-E | JAE26512CA3 | 10.24.1.5 | 17.12.4 | 2023-02-25 | 2028-02-24 | SW-01 Te1/1/3 |   | On UPS-03 |
| SW-05 | Ripening room switch | Cisco C1000-8FP-2G-L | PSZ27141F8R | 10.24.1.6 | 15.2(7)E9 | 2023-10-07 | 2028-10-06 | SW-01 Te1/1/4 |   | No UPS. Wall outlet, panel R ckt 12 |
| SRV-01 | Hyper-V host, MDF | Dell PowerEdge T350 | 7XK2LT3 | 10.24.1.10 | BIOS 1.10.2 | 2023-03-11 | 2028-03-10 | SW-01 Gi1/0/5, 6 |   | VMs: order entry, DC, file |
| NAS-01 | Backup NAS, MDF | Synology RS1221+ | 2230SBR7K41TE | 10.24.1.11 | DSM 7.2.2 | 2023-03-11 | 2028-03-10 | SW-01 Gi1/0/7 |   | 8 TB ST8000NE001. Bay 1 ZR51W0PD, bay 2 ZR51W0QA, bay 3 ZR51VZ8N, bay 4 ZR51W1C6 |
| NVR-01 | Camera recorder, MDF | Synology DVA1622 | 2280TQR93XY0B | 10.24.1.12 | DSM 7.2.2 | 2024-04-20 | 2027-04-19 | SW-01 Gi1/0/8 |   | Bay 2 drive replaced 03/10/2026 |
| MON-01 | Monitor and syslog box, MDF | Lenovo ThinkCentre M75q | PF4HL2ZK | 10.24.1.15 | Debian 12 | 2024-01-13 |   | SW-01 Gi1/0/10 |   | On UPS-01 |
| UPS-01 | MDF UPS | APC SMT2200RM2U, AP9640 card | AS2249170836 | 10.24.1.21 | NMC 2.5.2 | 2023-02-18 |   | SW-01 Gi1/0/11 | 2025-02-12 | Takes RBC43 |
| UPS-02 | Dock IDF UPS | APC SMT1000RM2U, AP9640 card | AS2251284417 | 10.24.1.22 | NMC 2.5.2 | 2023-02-25 |   | SW-03 Gi1/0/22 | 2025-02-19 | Takes RBC132 |
| UPS-03 | Mezz IDF UPS | APC SMT1000RM2U, AP9640 card | AS2251284460 | 10.24.1.23 | NMC 2.5.2 | 2023-02-25 |   | SW-04 Gi1/0/22 | 2023-10-14 | Takes RBC132 |
| AP-01 | Office, sales | Ubiquiti U6-Pro | 28704E1A7702 | 10.24.1.31 | 6.6.77 | 2023-03-04 |   | SW-02 Gi1/0/41 |   |   |
| AP-02 | Office, front | Ubiquiti U6-Pro | 28704E9D31B4 | 10.24.1.32 | 6.6.77 | 2026-03-05 |   | SW-02 Gi1/0/42 |   |   |
| AP-03 | Dock door 2 | Ubiquiti U6-Pro | 28704E1A7718 | 10.24.1.33 | 6.6.77 | 2023-03-04 |   | SW-03 Gi1/0/4, cable D-11 |   |   |
| AP-04 | Dock door 6 | Ubiquiti U6-Pro | 28704E1A772B | 10.24.1.34 | 6.6.77 | 2023-03-04 |   | SW-03 Gi1/0/5, cable D-12 |   |   |
| AP-05 | Dock door 10 | Ubiquiti U6-Pro | 28704E1A7731 | 10.24.1.35 | 6.6.77 | 2023-03-04 |   | SW-03 Gi1/0/6, cable D-13 |   |   |
| AP-06 | Cooler A | Ubiquiti U6-Pro | 28704E1A7749 | 10.24.1.36 | 6.6.77 | 2023-03-04 |   | SW-04 Gi1/0/4, cable M-04 |   |   |
| AP-07 | Cooler B | Ubiquiti U6-Pro | 28704E1A7750 | 10.24.1.37 | 6.6.77 | 2023-03-04 |   | SW-04 Gi1/0/5, cable M-05 |   | Zip-tied mount, see June |
| AP-08 | Ripening rooms | Ubiquiti U6-Pro | 28704E1A7766 | 10.24.1.38 | 6.6.77 | 2023-10-07 |   | SW-05 Gi1/0/2 |   |   |
| AP-09 | Yard pole | Ubiquiti U6-Mesh | E43883B20C15 | 10.24.1.39 | 6.6.77 | 2023-05-20 |   | SW-03 Gi1/0/11, cable D-21 |   |   |
| TGW-01 | Cooler temperature gateway, mezz | Monnit EGW4 | 981204 | 10.24.1.41 | 4.5.1 | 2024-08-10 |   | SW-04 Gi1/0/8 |   | Food safety reads from this |
| RRC-01 | Ripening room controller | Controls panel, room vendor's | RR-3350-07 | 10.24.1.42 |   | 2023-10-07 |   | SW-05 Gi1/0/4 |   | Vendor maintains the panel, we own the port |
| SPR-01 | Spare switch, MDF shelf | Cisco C9200L-24P-4X-E | JAE27090HW2 |   | 17.12.4 | 2023-10-07 | 2028-10-06 |   |   | Cold spare for SW-03 or SW-04 |
| SPR-02 | Spare AP, MDF shelf | Ubiquiti U6-Mesh | E43883D7419A |   |   |   |   |   |   | Cold spare for AP-09 |
| SPR-03 | Spare drive, MDF shelf | Seagate ST8000NE001 8 TB | ZR53M7JE |   |   |   |   |   |   | Cold spare for NAS-01 |

**Sheet: Retired**

| Retired equipment |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Serial | Was | Make and model | In service | Out | Why | Where it went |
| FGT60ETK19008812 | FW-01 | Fortinet FortiGate 60E | 2019-04-13 | 2023-02-18 | End of life | E-waste, Kinzie pickup 03/2023 |
| FDO1842B0QX | SW-01 | Cisco WS-C2960X-24TS-L | 2015-01-24 | 2023-02-18 | Replaced in refresh | E-waste, Kinzie pickup 03/2023 |
| FDO1842B1C4 | SW-03 | Cisco WS-C2960X-24PS-L | 2015-01-31 | 2023-02-25 | Replaced in refresh | E-waste, Kinzie pickup 03/2023 |
| 28704E1A77C2 | AP-02 | Ubiquiti U6-Pro | 2023-03-04 | 2026-03-05 | Radio board failed (M26-017) | E-waste, Kinzie pickup 04/2026 |
| ZR50H8TX | NVR-01 bay 2 | Seagate ST8000NE001 8 TB | 2024-04-20 | 2026-03-10 | SMART errors (M26-018) | Shredded 04/14/2026 |

**Sheet: PM schedule**

| Preventive maintenance schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PM | Job | Assets | Every (months) | Last done | Next due | Notes |
| P-01 | UPS self-test | UPS-01, UPS-02, UPS-03 | 1 | 2026-06-10 | 2026-07-10 |   |
| P-02 | Switch and firewall config backup | FW-01, SW-01 to SW-05 | 1 | 2026-06-13 | 2026-07-13 | To NAS-01 \\netcfg |
| P-03 | Clean filters and fans | Dock IDF, mezz IDF | 1 | 2026-06-24 | 2026-07-24 |   |
| P-04 | Server patching and reboot | SRV-01 | 1 | 2026-06-20 | 2026-07-20 | Saturday window |
| P-05 | LTE failover test | LTE-01, FW-01 | 3 | 2026-04-18 | 2026-07-18 |   |
| P-06 | Backup restore test | NAS-01 | 3 | 2026-04-23 | 2026-07-23 |   |
| P-07 | Cooler and yard AP check (boots, mounts, seals) | AP-06, AP-07, AP-09 | 3 | 2026-04-20 | 2026-07-20 |   |
| P-08 | Firewall and core firmware | FW-01, SW-01 | 6 | 2026-01-10 | 2026-07-10 |   |
| P-09a | UPS battery replacement | UPS-01 | 36 | 2025-02-12 | 2028-02-12 |   |
| P-09b | UPS battery replacement | UPS-02 | 36 | 2025-02-19 | 2028-02-19 |   |
| P-09c | UPS battery replacement | UPS-03 | 36 | 2023-10-14 | 2026-10-14 |   |

**Sheet: Month summary**

| Month summary 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Month | Unplanned incidents | Sev 1 | Sev 2 | Sev 3 | Unplanned min down | Planned events | Planned min down | Fiber (WAN-1) availability | Maintenance rows | Outside cost |
| 2026-01-01 | 1 | 0 | 0 | 1 | 335 | 4 | 46 | 1 | 10 | 0 |
| 2026-02-01 | 2 | 0 | 1 | 1 | 75 | 1 | 17 | 0.9985 | 6 | 0 |
| 2026-03-01 | 2 | 0 | 1 | 1 | 410 | 1 | 19 | 1 | 6 | 367 |
| 2026-04-01 | 1 | 0 | 0 | 1 | 54 | 2 | 30 | 1 | 7 | 0 |
| 2026-05-01 | 2 | 0 | 1 | 1 | 98 | 1 | 17 | 0.9992 | 6 | 0 |
| 2026-06-01 | 2 | 0 | 1 | 1 | 85 | 1 | 17 | 1 | 6 | 0 |
| 2026-07-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-08-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-01 |   |   |   |   |   |   |   |   |   |   |
| Sev counts are unplanned incidents only. Fiber availability leaves out planned work. |   |   |   |   |   |   |   |   |   |   |

## Wentworth\_service\_ticket\_7731.pdf

[Open the file](inputs/Wentworth_service_ticket_7731.pdf) · PDF, 3 KB

```
Wentworth Low Voltage, Inc.
3318 S. Wentworth Ave., Chicago, IL 60616 | 312-555-0173
SERVICE TICKET AND INVOICE 7731
Customer
Throop Street Produce Co., 2535 S. Throop St., Chicago, IL 60608
Service date
Friday 07/17/2026
On site
09:30 to 12:30
Technician
Brian Fields
Site contact
Caleb West
Customer PO
26-0194
Problem reported
Cable to access point over dock door 6 crushed behind dock bumper. Cable label D-12.
Work performed
Pulled new shielded Cat6 from dock IDF patch panel to access point AP-04 over door 6, routed above the door track
instead of behind the bumper. Put steel guard on the last 6 ft of the drop. Terminated both ends and labeled D-12A.
Landed on the panel position the old cable used. Removed old D-12 back to the tray. Access point remounted and
confirmed on line with site contact.
Cable
From
To
Length
Cat6 channel test
PoE load
D-12A
Dock IDF panel, pos. 5
AP-04, door 6
168 ft
PASS, margin 5.1 dB
PASS
Description
Qty
Unit
Amount
Labor, low voltage technician, with lift
3.0 hr
125.00
375.00
Cat6 F/UTP plenum cable
180 ft
0.62
111.60
Steel raceway guard, 6 ft
1
42.00
42.00
Terminate, test and label
1
35.00
35.00
Total, net 30
$563.60
Accepted by: Caleb West     Date: 07/17/2026
Workmanship guaranteed one year. Tax on materials is included in the unit prices.
```

## monitor\_alerts\_2026-07.csv

[Open the file](inputs/monitor_alerts_2026-07.csv) · CSV table, 9 KB

| Date Time (America/Chicago) | Device | Host | Sensor | Status | Message |
|---|---|---|---|---|---|
| 07/02/2026 03:12 | AP-06 | 10.24.1.36 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/02/2026 03:58 | AP-06 | 10.24.1.36 | Ping 60s | Up | OK. 2 ms |
| 07/05/2026 21:47 | AP-06 | 10.24.1.36 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/05/2026 21:47 | AP-07 | 10.24.1.37 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/05/2026 21:47 | SW-04 | 10.24.1.5 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/05/2026 21:47 | TGW-01 | 10.24.1.41 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/05/2026 21:48 | UPS-03 | 10.24.1.23 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/05/2026 22:31 | SW-04 | 10.24.1.5 | Ping 60s | Up | OK. 2 ms |
| 07/05/2026 22:32 | TGW-01 | 10.24.1.41 | Ping 60s | Up | OK. 1 ms |
| 07/05/2026 22:32 | UPS-03 | 10.24.1.23 | Ping 60s | Up | OK. 1 ms |
| 07/05/2026 22:34 | AP-06 | 10.24.1.36 | Ping 60s | Up | OK. 1 ms |
| 07/05/2026 22:34 | AP-07 | 10.24.1.37 | Ping 60s | Up | OK. 1 ms |
| 07/07/2026 04:36 | WAN-1 | 203.0.113.41 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/07/2026 09:14 | WAN-1 | 203.0.113.41 | Ping 60s | Up | OK. 8 ms |
| 07/08/2026 09:41 | AP-02 | 10.24.1.32 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/08/2026 09:44 | AP-02 | 10.24.1.32 | Ping 60s | Up | OK. 1 ms |
| 07/10/2026 01:14 | AP-04 | 10.24.1.34 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/10/2026 01:17 | AP-04 | 10.24.1.34 | Ping 60s | Up | OK. 3 ms |
| 07/10/2026 01:52 | AP-04 | 10.24.1.34 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/10/2026 01:56 | AP-04 | 10.24.1.34 | Ping 60s | Up | OK. 2 ms |
| 07/10/2026 02:33 | AP-04 | 10.24.1.34 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/10/2026 02:35 | AP-04 | 10.24.1.34 | Ping 60s | Up | OK. 3 ms |
| 07/10/2026 03:20 | AP-04 | 10.24.1.34 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/10/2026 03:24 | AP-04 | 10.24.1.34 | Ping 60s | Up | OK. 3 ms |
| 07/10/2026 04:41 | AP-04 | 10.24.1.34 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/10/2026 04:44 | AP-04 | 10.24.1.34 | Ping 60s | Up | OK. 3 ms |
| 07/11/2026 17:05 | FW-01 | 10.24.1.1 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:05 | LTE-01 | 10.24.1.9 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:05 | WAN-1 | 203.0.113.41 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:12 | FW-01 | 10.24.1.1 | Ping 60s | Up | OK. 1 ms |
| 07/11/2026 17:13 | LTE-01 | 10.24.1.9 | Ping 60s | Up | OK. 2 ms |
| 07/11/2026 17:13 | WAN-1 | 203.0.113.41 | Ping 60s | Up | OK. 6 ms |
| 07/11/2026 17:40 | AP-02 | 10.24.1.32 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | AP-04 | 10.24.1.34 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | AP-05 | 10.24.1.35 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | AP-07 | 10.24.1.37 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | FW-01 | 10.24.1.1 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | NVR-01 | 10.24.1.12 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | RRC-01 | 10.24.1.42 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | SRV-01 | 10.24.1.10 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | SW-01 | 10.24.1.2 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | SW-02 | 10.24.1.3 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | SW-03 | 10.24.1.4 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | SW-04 | 10.24.1.5 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | TGW-01 | 10.24.1.41 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | UPS-01 | 10.24.1.21 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:40 | UPS-03 | 10.24.1.23 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | AP-01 | 10.24.1.31 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | AP-03 | 10.24.1.33 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | AP-06 | 10.24.1.36 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | AP-08 | 10.24.1.38 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | AP-09 | 10.24.1.39 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | LTE-01 | 10.24.1.9 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | NAS-01 | 10.24.1.11 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | SW-05 | 10.24.1.6 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | UPS-02 | 10.24.1.22 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:41 | WAN-1 | 203.0.113.41 | Ping 60s | Down | Request timed out (ICMP error # 11010) |
| 07/11/2026 17:52 | SW-01 | 10.24.1.2 | Ping 60s | Up | OK. 3 ms |
| 07/11/2026 17:53 | FW-01 | 10.24.1.1 | Ping 60s | Up | OK. 3 ms |

… (71 more rows in the original file)

## syslog\_2026-07.log

[Open the file](inputs/syslog_2026-07.log) · log, 100 KB

```
# MON-01 syslog export  range=2026-07-01T05:00:00Z..2026-08-01T04:59:59Z  (UTC)  filter=all hosts
2026-07-01T05:03:09Z FW-01 date=2026-07-01 time=00:03:09 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=9 mem=48 totalsession=2337 msg="Performance statistics: average CPU: 2, memory: 41"
2026-07-01T05:18:55Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task started.
2026-07-01T06:28:55Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task finished successfully.
2026-07-01T08:15:17Z FW-01 date=2026-07-01 time=03:15:17 devname="FW-01" devid="FGT80FTK22031847" logid="0100041000" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="FortiGate update succeeded" status="update" msg="Fortigate scheduled update fcni=yes fdni=yes fsci=yes"
2026-07-01T11:02:08Z FW-01 date=2026-07-01 time=06:02:08 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=13 mem=43 totalsession=2124 msg="Performance statistics: average CPU: 3, memory: 47"
2026-07-01T11:55:21Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/1, changed state to up
2026-07-01T11:55:22Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/1, changed state to up
2026-07-01T12:48:22Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to up
2026-07-01T12:48:23Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/29, changed state to up
2026-07-01T17:02:24Z FW-01 date=2026-07-01 time=12:02:24 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=10 mem=47 totalsession=4064 msg="Performance statistics: average CPU: 3, memory: 44"
2026-07-01T20:06:15Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/29, changed state to down
2026-07-01T20:06:16Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to down
2026-07-01T21:25:56Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/1, changed state to down
2026-07-01T21:25:57Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/1, changed state to down
2026-07-01T23:01:25Z FW-01 date=2026-07-01 time=18:01:25 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=14 mem=47 totalsession=1289 msg="Performance statistics: average CPU: 3, memory: 43"
2026-07-02T05:01:42Z FW-01 date=2026-07-02 time=00:01:42 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=14 mem=45 totalsession=3380 msg="Performance statistics: average CPU: 9, memory: 41"
2026-07-02T05:24:26Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task started.
2026-07-02T06:16:26Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task finished successfully.
2026-07-02T08:11:20Z SW-04 %ILPOWER-5-IEEE_DISCONNECT: Interface Gi1/0/4: PD removed
2026-07-02T08:11:21Z SW-04 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to down
2026-07-02T08:11:22Z SW-04 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-07-02T08:15:11Z FW-01 date=2026-07-02 time=03:15:11 devname="FW-01" devid="FGT80FTK22031847" logid="0100041000" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="FortiGate update succeeded" status="update" msg="Fortigate scheduled update fcni=yes fdni=yes fsci=yes"
2026-07-02T08:29:17Z SW-04 %ILPOWER-3-CONTROLLER_PORT_ERR: Controller port error, Interface Gi1/0/4: Power Controller reports power Tstart error detected
2026-07-02T08:55:10Z SW-04 %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/4: Power granted
2026-07-02T08:55:14Z SW-04 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-07-02T08:55:15Z SW-04 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to up
2026-07-02T11:00:43Z FW-01 date=2026-07-02 time=06:00:43 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=10 mem=47 totalsession=4110 msg="Performance statistics: average CPU: 9, memory: 48"
2026-07-02T11:08:11Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
2026-07-02T11:08:12Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up
2026-07-02T11:22:28Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2026-07-02T11:22:29Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/9, changed state to up
2026-07-02T17:00:45Z FW-01 date=2026-07-02 time=12:00:45 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=2 mem=42 totalsession=1157 msg="Performance statistics: average CPU: 4, memory: 48"
2026-07-02T18:40:51Z FW-01 date=2026-07-02 time=13:40:51 devname="FW-01" devid="FGT80FTK22031847" logid="0100032001" type="event" subtype="system" level="information" vd="root" tz="-0500" logdesc="Admin login successful" user="dlindqvist" ui="https(10.24.10.22)" method="https" action="login" status="success" msg="Administrator dlindqvist logged in successfully from https(10.24.10.22)"
2026-07-02T20:23:52Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/9, changed state to down
2026-07-02T20:23:53Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2026-07-02T21:04:57Z SW-02 %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down
2026-07-02T21:04:58Z SW-02 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
2026-07-02T23:02:20Z FW-01 date=2026-07-02 time=18:02:20 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=14 mem=48 totalsession=2462 msg="Performance statistics: average CPU: 2, memory: 43"
2026-07-03T05:01:53Z FW-01 date=2026-07-03 time=00:01:53 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=9 mem=47 totalsession=3827 msg="Performance statistics: average CPU: 8, memory: 48"
2026-07-03T05:10:32Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task started.
2026-07-03T05:59:32Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task finished successfully.
2026-07-03T08:15:46Z FW-01 date=2026-07-03 time=03:15:46 devname="FW-01" devid="FGT80FTK22031847" logid="0100041000" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="FortiGate update succeeded" status="update" msg="Fortigate scheduled update fcni=yes fdni=yes fsci=yes"
2026-07-03T11:02:44Z FW-01 date=2026-07-03 time=06:02:44 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=7 mem=44 totalsession=1598 msg="Performance statistics: average CPU: 8, memory: 42"
2026-07-03T17:01:20Z FW-01 date=2026-07-03 time=12:01:20 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=3 mem=46 totalsession=3228 msg="Performance statistics: average CPU: 8, memory: 47"
2026-07-03T23:02:48Z FW-01 date=2026-07-03 time=18:02:48 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=3 mem=42 totalsession=2511 msg="Performance statistics: average CPU: 2, memory: 42"
2026-07-04T05:03:04Z FW-01 date=2026-07-04 time=00:03:04 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=13 mem=42 totalsession=3466 msg="Performance statistics: average CPU: 4, memory: 43"
2026-07-04T05:45:55Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task started.
2026-07-04T06:55:55Z NAS-01 Hyper Backup: [Local][SRV-01 nightly] Backup task finished successfully.
2026-07-04T08:15:16Z FW-01 date=2026-07-04 time=03:15:16 devname="FW-01" devid="FGT80FTK22031847" logid="0100041000" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="FortiGate update succeeded" status="update" msg="Fortigate scheduled update fcni=yes fdni=yes fsci=yes"
2026-07-04T11:03:53Z FW-01 date=2026-07-04 time=06:03:53 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=11 mem=45 totalsession=2248 msg="Performance statistics: average CPU: 4, memory: 43"
2026-07-04T12:20:40Z SW-04 %SW_MATM-4-MACFLAP_NOTIF: Host 48a4.9313.02fa in vlan 30 is flapping between port Gi1/0/4 and port Te1/1/1
2026-07-04T17:02:39Z FW-01 date=2026-07-04 time=12:02:39 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=3 mem=42 totalsession=3574 msg="Performance statistics: average CPU: 6, memory: 41"
2026-07-04T23:01:58Z FW-01 date=2026-07-04 time=18:01:58 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=11 mem=44 totalsession=3134 msg="Performance statistics: average CPU: 7, memory: 47"
2026-07-05T05:01:58Z FW-01 date=2026-07-05 time=00:01:58 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=5 mem=44 totalsession=1317 msg="Performance statistics: average CPU: 7, memory: 41"
2026-07-05T08:15:11Z FW-01 date=2026-07-05 time=03:15:11 devname="FW-01" devid="FGT80FTK22031847" logid="0100041000" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="FortiGate update succeeded" status="update" msg="Fortigate scheduled update fcni=yes fdni=yes fsci=yes"
2026-07-05T11:03:03Z FW-01 date=2026-07-05 time=06:03:03 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=3 mem=48 totalsession=3866 msg="Performance statistics: average CPU: 5, memory: 44"
2026-07-05T17:03:26Z FW-01 date=2026-07-05 time=12:03:26 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=8 mem=42 totalsession=2958 msg="Performance statistics: average CPU: 9, memory: 43"
2026-07-05T23:00:06Z FW-01 date=2026-07-05 time=18:00:06 devname="FW-01" devid="FGT80FTK22031847" logid="0100040704" type="event" subtype="system" level="notice" vd="root" tz="-0500" logdesc="System performance statistics" action="perf-stats" cpu=2 mem=42 totalsession=3460 msg="Performance statistics: average CPU: 8, memory: 42"

… (the rest is in the original file)
```
